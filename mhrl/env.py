"""Episode logic shared by RL training (gymnasium env) and evaluation.

An episode = one run of an algorithm on one BBOB instance with budget
BUDGET_FACTOR * D evaluations, split into N_INTERVALS equal control intervals.
The controller picks an action at the start of every interval.

Reward per interval = decrease of log10(error), with error floored at 1e-8,
so the episode return = log10(initial error) - log10(final error).
(The optimum is only used for the reward, never in the observation.)
"""
import os

import gymnasium as gym
import numpy as np

from .algorithms import get_algorithm
from .bbob import TARGET
from .suites import make_problem, train_instances

# MHRL_BUDGET_FACTOR (2026-11-16) exists only for the cluster preflight's mini-budget smoke
# tests; every result file records the budget_factor it ran with. Unset = 10,000 (the protocol).
BUDGET_FACTOR = int(os.environ.get("MHRL_BUDGET_FACTOR", 10_000))
N_INTERVALS = 50


def log_err(err):
    return float(np.log10(max(err, TARGET)))


class Episode:
    def __init__(self, algo, fid, iid, dim, seed,
                 budget_factor=BUDGET_FACTOR, n_intervals=N_INTERVALS):
        self.cls = get_algorithm(algo)
        self.problem = make_problem(fid, iid, dim)
        self.budget = budget_factor * dim
        self.n_intervals = n_intervals
        self.rng = np.random.default_rng(seed)

    def reset(self):
        self.opt = self.cls(self.problem, self.budget, self.rng)
        self.k = 0
        self.cur_log_err = log_err(self.problem.error(self.opt.best_f))
        self.curve = [(self.opt.nfe, self.cur_log_err)]
        return self.opt.observe(self.n_intervals)

    def step(self, action):
        self.opt.set_action(action)
        self.k += 1
        target_nfe = int(round(self.budget * self.k / self.n_intervals))
        stop_f = self.problem.fopt + TARGET
        self.opt.run_until(target_nfe, stop_f=stop_f)
        new = log_err(self.problem.error(self.opt.best_f))
        reward = self.cur_log_err - new
        self.cur_log_err = new
        self.curve.append((self.opt.nfe, new))
        solved = self.opt.best_f <= stop_f
        done = solved or self.k >= self.n_intervals or self.opt.nfe >= self.budget
        obs = self.opt.observe(self.n_intervals)
        return obs, reward, done, {"log_err": new, "nfe": self.opt.nfe, "solved": solved}


class MHEnv(gym.Env):
    """Gymnasium env: random training instance each episode.

    Options (added 2026-10-28; defaults reproduce the v1 env exactly):
      reward_mode  "logerr" (v1): reward = decrease of log10 error per interval.
                   "score": same, plus a terminal bonus (1 - nfe/budget) when the run
                   reaches 1e-8, so the undiscounted return equals
                   log10(initial error) - evaluation score (RL objective == eval score).
      base_action, action_scale: residual control, applied action =
                   clip(base_action + action_scale * a, -1, 1). base 0, scale 1 = v1.
    """

    metadata = {"render_modes": []}

    def __init__(self, algo, fid, dim, instances=None, budget_factor=BUDGET_FACTOR,
                 n_intervals=N_INTERVALS, reward_mode="logerr", base_action=None,
                 action_scale=1.0):
        super().__init__()
        cls = get_algorithm(algo)
        self.algo, self.fid, self.dim = algo, fid, dim
        self.instances = list(instances or train_instances(fid))
        self.budget_factor, self.n_intervals = budget_factor, n_intervals
        if reward_mode not in ("logerr", "score"):
            raise ValueError(f"unknown reward_mode {reward_mode}")
        self.reward_mode = reward_mode
        self.base_action = (np.zeros(cls.ACTION_DIM) if base_action is None
                            else np.asarray(base_action, dtype=float))
        self.action_scale = float(action_scale)
        self.observation_space = gym.spaces.Box(-np.inf, np.inf, (cls.obs_dim(),), np.float32)
        self.action_space = gym.spaces.Box(-1.0, 1.0, (cls.ACTION_DIM,), np.float32)
        self.ep = None

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        iid = int(self.np_random.choice(self.instances))
        s = int(self.np_random.integers(0, 2**31 - 1))
        self.ep = Episode(self.algo, self.fid, iid, self.dim, s,
                          self.budget_factor, self.n_intervals)
        return self.ep.reset(), {"iid": iid}

    def step(self, action):
        a = np.clip(self.base_action + self.action_scale * np.asarray(action, dtype=float),
                    -1.0, 1.0)
        obs, r, done, info = self.ep.step(a)
        if self.reward_mode == "score" and info["solved"]:
            r += 1.0 - info["nfe"] / self.ep.budget
        return obs, float(r), bool(done), False, info
