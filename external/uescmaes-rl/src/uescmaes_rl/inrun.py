"""In-run knobs for UES-CMA-ES (campaign 3 of the paper, 2026-11-19; not in upstream uescmaes-rl).

Design:

* Three in-run knobs, read while a segment's local search is running:
    thr   UES threshold multiplier   min_step = 4**z * schedule(remaining)   (x[1/4, 4];
                                     max_step keeps its ratio to min_step)
    kick  CMA-ES step-size kick      sigma *= 2**z, applied at the checkpoint (x[1/2, 2])
    tol   CMA-ES tolerance scale     tolx, tolfunrel and the tolxstagnation threshold
                                     times 10**(6 z) (BIPOP's a1 range; z > 0 stops sooner)
  z in [-1, 1]; z = 0 is today's UES-CMA-ES exactly.
* One clock: a checkpoint every `interval_frac` (2 %) of the total budget, in whichever
  phase is running, from the second segment on (the first segment is the fixed initial
  action, as before).  At a UES checkpoint only `thr` is live; at a CMA-ES checkpoint
  `kick` and `tol`.  A segment decision carries the ten structural knobs plus the levels
  of `thr` and `tol` for the segment start (`kick` has nothing to act on there).
* `thr` and `tol` are levels (non-cumulative): each setting replaces the previous one and
  holds until the next decision; a new segment starts from the segment decision's level.

Bit-identity: with every z = 0 an episode is identical to the same structural actions run
without `inrun` (tests/test_ues13.py).
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

KNOBS = ("thr", "kick", "tol")
LIVE = {"segment": ("thr", "tol"), "ues": ("thr",), "cma": ("kick", "tol")}
FEATURES = ("is_checkpoint", "phase_ues", "phase_cma", "budget_frac", "segment_frac",
            "gain_interval", "thr_frac_log", "ues_remaining", "update_rate", "merge_rate",
            "log_sigma_ratio", "log_cond", "cma_used_frac", "thr_z", "tol_z")


def drain(gen):
    """Run a checkpoint-capable generator that has no controller attached."""
    try:
        next(gen)
    except StopIteration as stop:
        return stop.value
    raise RuntimeError("in-run checkpoint requested without a controller")


def thr_mult(z):
    return 4.0 ** float(np.clip(z, -1.0, 1.0))


def tol_mult(z):
    return 10.0 ** (6.0 * float(np.clip(z, -1.0, 1.0)))


@dataclass
class CheckpointRequest:
    """What the loop hands the controller at an in-run checkpoint."""
    phase: str                 # "ues" or "cma"
    features: np.ndarray       # FEATURES, fixed length
    info: dict                 # raw values (for traces)


class InRun:
    """Episode-level clock for the in-run checkpoints."""

    def __init__(self, total_budget: int, interval_frac: float = 0.02):
        self.total = int(total_budget)
        self.interval = max(1, int(round(interval_frac * self.total)))
        self.next_at = None
        self.n_checkpoints = 0

    def segment(self, base_used, incumbent_f, level, state):
        if self.next_at is None or self.next_at <= base_used:
            self.next_at = (int(base_used) // self.interval + 1) * self.interval
        return Checkpointer(self, int(base_used), float(incumbent_f), level or {},
                            float(getattr(state, "scale_unit", 1.0)))


class Checkpointer:
    """One segment's view of the clock and of the in-run knobs."""

    def __init__(self, parent: InRun, base_used, incumbent_f, level, scale_unit):
        self.parent = parent
        self.base_used = base_used
        self.seg_used = 0
        self.best_f = math.inf
        self.incumbent_f = incumbent_f
        self.scale = max(scale_unit, 1e-12)
        self.thr_z = float(level.get("thr", 0.0))
        self.tol_z = float(level.get("tol", 0.0))
        self.thr_mult = thr_mult(self.thr_z)
        self.last_best = incumbent_f
        self.last_ues = None

    # ------------------------------------------------------------ clock
    def observe(self, f):
        self.seg_used += f.size
        m = float(np.min(f)) if f.size else math.inf
        if m < self.best_f:
            self.best_f = m

    def used(self):
        return self.base_used + self.seg_used

    def due(self):
        return self.used() >= self.parent.next_at

    def best_so_far(self):
        return min(self.incumbent_f, self.best_f)

    # ------------------------------------------------------------ knobs
    def set_tolerances(self, es, base):
        m = tol_mult(self.tol_z)
        es.opts["tolx"] = base[0] * m
        es.opts["tolfunrel"] = base[1] * m
        stag = list(es.opts["tolxstagnation"])
        stag[0] = base[2] * m
        es.opts["tolxstagnation"] = stag

    def _features(self, phase, info):
        b = self.best_so_far()
        gain = ((self.last_best - b) / self.scale
                if math.isfinite(self.last_best) and math.isfinite(b) else 0.0)
        v = dict.fromkeys(FEATURES, 0.0)
        v.update(is_checkpoint=1.0, phase_ues=float(phase == "ues"),
                 phase_cma=float(phase == "cma"),
                 budget_frac=self.used() / max(1, self.parent.total),
                 segment_frac=self.seg_used / max(1, self.parent.total),
                 gain_interval=math.log1p(max(gain, 0.0)), thr_z=self.thr_z, tol_z=self.tol_z)
        if phase == "ues":
            prev = self.last_ues or {"follower_updates": 0, "trials": 0, "merges": 0,
                                     "iterations": 0}
            dt = info["trials"] - prev["trials"]
            di = info["iterations"] - prev["iterations"]
            v.update(thr_frac_log=math.log10(max(info["thr_frac"], 1e-12)),
                     ues_remaining=info["ues_remaining"],
                     update_rate=(info["follower_updates"] - prev["follower_updates"]) / dt
                     if dt > 0 else 0.0,
                     merge_rate=(info["merges"] - prev["merges"]) / di if di > 0 else 0.0)
            self.last_ues = dict(info)
        else:
            v.update(log_sigma_ratio=info["log_sigma_ratio"], log_cond=info["log_cond"] / 14.0,
                     cma_used_frac=info["cma_used_frac"])
        self.last_best = b
        return np.array([v[k] for k in FEATURES], dtype=float)

    def checkpoint(self, phase, info):
        """Generator: yield one CheckpointRequest, apply the reply, return it."""
        while self.due():                         # skip checkpoints a long batch jumped over
            self.parent.next_at += self.parent.interval
        self.parent.n_checkpoints += 1
        info = dict(info, best_so_far=self.best_so_far())
        reply = yield CheckpointRequest(phase, self._features(phase, info), info)
        reply = dict(reply or {})
        if phase == "ues" and "thr" in reply:
            self.thr_z = float(reply["thr"])
            self.thr_mult = thr_mult(self.thr_z)
        if phase == "cma" and "tol" in reply:
            self.tol_z = float(reply["tol"])
        if phase != "cma":
            reply.pop("kick", None)
        return reply


SEGMENT_FEATURES = np.zeros(len(FEATURES))


def segment_features(level):
    """The FEATURES block at a segment decision: zeros but the current levels."""
    v = np.zeros(len(FEATURES))
    v[FEATURES.index("thr_z")] = float((level or {}).get("thr", 0.0))
    v[FEATURES.index("tol_z")] = float((level or {}).get("tol", 0.0))
    return v


def run_episode_inrun(objective, *, dimension, bound, policy, config, rng,
                      local_optimizer, interval_frac=0.02):
    """Drive `episode_steps` with in-run checkpoints.  `policy` implements
    `act(window, observation, state) -> (Action, level)` and `act_inrun(request) -> dict`."""
    from uescmaes_rl.restart import episode_steps
    policy.reset(config)
    gen = episode_steps(objective, dimension=dimension, bound=bound, config=config, rng=rng,
                        local_optimizer=local_optimizer,
                        inrun=InRun(config.total_budget, interval_frac))
    try:
        req = next(gen)
        while True:
            if isinstance(req, CheckpointRequest):
                req = gen.send(policy.act_inrun(req))
            else:
                req = gen.send(policy.act(req.window, req.observation, req.state))
    except StopIteration as stop:
        return stop.value


class NeutralInRun:
    """Wraps a structural Policy: neutral in-run knobs everywhere (the bit-identity check)."""

    def __init__(self, policy):
        self.policy = policy

    def reset(self, cfg):
        self.policy.reset(cfg)

    def act(self, window, observation, state):
        return self.policy.act(window, observation, state), {"thr": 0.0, "tol": 0.0}

    def act_inrun(self, req):
        return {"thr": 0.0, "kick": 0.0, "tol": 0.0}


# ====================================================================== RL side
def _features_at(req, level):
    return req.features if isinstance(req, CheckpointRequest) else segment_features(level)


def live_mask(kind, n_struct, n_heads):
    """1 for the action dimensions that act at this decision: [n_struct + 3 continuous,
    n_heads categorical].  PPO's log-probability and entropy count only these."""
    m = np.zeros(n_struct + len(KNOBS) + n_heads, dtype=np.float32)
    if kind == "segment":
        m[:n_struct] = 1.0
        m[n_struct + len(KNOBS):] = 1.0
    for k in LIVE[kind]:
        m[n_struct + KNOBS.index(k)] = 1.0
    return m


class InRunSpec:
    """ActionSpec of the ten (or `authority`) structural knobs plus the three in-run knobs."""

    def __init__(self, base):
        self.base = base
        self.n_struct = base.n_continuous

    @property
    def n_continuous(self):
        return self.n_struct + len(KNOBS)

    @property
    def continuous(self):  # for train.py's knob summaries; in-run knobs reported as z
        from uescmaes_rl.actions import Knob
        return tuple(self.base.continuous) + tuple(Knob(f"inrun_{k}", -1.0, 1.0) for k in KNOBS)

    @property
    def categorical(self):
        return self.base.categorical

    @property
    def logit_sizes(self):
        return self.base.logit_sizes

    def ref_init_biases(self, p_ref: float = 0.8):
        mu, cats = self.base.ref_init_biases(p_ref)
        return tuple(mu) + (0.0,) * len(KNOBS), cats   # in-run knobs start neutral

    def split(self, z):
        z = np.asarray(z, dtype=float).ravel()
        return z[:self.n_struct], {k: float(z[self.n_struct + i]) for i, k in enumerate(KNOBS)}

    def decode_segment(self, z, logits=None):
        zs, zi = self.split(z)
        return self.base.decode(zs, logits), {"thr": zi["thr"], "tol": zi["tol"]}


def make_inrun_env(base_cls):
    """Subclass of `env.UESCMAESEnv` whose steps include the in-run checkpoints."""
    from uescmaes_rl.observations import controller_input
    from uescmaes_rl.restart import episode_steps
    from uescmaes_rl.rewards import REWARDS, Terminal

    class UESInRunEnv(base_cls):
        interval_frac = 0.02

        def __init__(self, problem_sampler, config=None):
            super().__init__(problem_sampler, config)
            self.spec = InRunSpec(self.spec)
            self._level = None

        @property
        def observation_shape(self):
            return (super().observation_shape[0] + len(FEATURES),)

        def reset(self, seed=None):
            rng = np.random.default_rng(seed)
            self.problem = self.sample_problem(rng)
            self._reward = REWARDS[self.cfg.reward]()
            self._gen = episode_steps(
                self.problem, dimension=self.problem.d, bound=self.problem.bound,
                config=self.cfg.episode, rng=rng, local_optimizer=self.cfg.local_optimizer,
                inrun=InRun(self.cfg.episode.total_budget, self.interval_frac))
            self._result, self._level = None, None
            try:
                self._request = next(self._gen)
            except StopIteration as stop:
                self._result = stop.value
                return np.zeros(1), {"terminated_immediately": True}
            self._last_step = self._request
            state = self._request.state
            self._reward.reset(state.incumbent_f if np.isfinite(state.incumbent_f)
                               else self._request.observation and float("inf"),
                               self.problem.optimum)
            self._last_f = float(state.incumbent_f)
            self._names = list(self._request.observation.keys())
            return self._input(), self._info()

        def _input(self):
            s = self._last_step
            base = controller_input(s.window, s.observation, s.state,
                                    self.cfg.observation_mode)
            return np.concatenate([base, _features_at(self._request, self._level)])

        def kind(self):
            return self._request.phase if isinstance(self._request, CheckpointRequest) \
                else "segment"

        def live_mask(self):
            return live_mask(self.kind(), self.spec.n_struct, len(self.spec.logit_sizes))

        def step(self, z, logits=None):
            if self._gen is None:
                raise RuntimeError("call reset() first")
            if isinstance(self._request, CheckpointRequest):
                _, reply = self.spec.split(z)
            else:
                action, level = self.spec.decode_segment(z, logits)
                self._level = level
                reply = (action, level)
            try:
                self._request = self._gen.send(reply)
            except StopIteration as stop:
                self._result = stop.value
                reward = self._reward.step(self._result.best_f, self.problem.optimum)
                if isinstance(self._reward, Terminal):
                    reward = self._reward.final()
                obs = np.zeros(self.observation_shape, dtype=float)
                return obs, float(reward), True, False, self._info(final=True)
            if isinstance(self._request, CheckpointRequest):
                f = float(self._request.info["best_so_far"])
            else:
                self._last_step = self._request
                f = float(self._request.state.incumbent_f)
            reward = self._reward.step(f, self.problem.optimum)
            self._last_f = f
            return (self._input(), float(reward), False, False, self._info())

    UESInRunEnv.__name__ = "UESInRunEnv"
    return UESInRunEnv


class LearnedInRun:
    """A trained in-run controller for evaluation (deterministic or sampled).  Builds the
    same inputs as `UESInRunEnv` and records every decision for replay:
    trace = [{kind, z (all dims), cats, budget_frac, segment, checkpoint}]."""

    def __init__(self, net, spec, stochastic=False, seed=0, observation_mode="state"):
        self.net, self.spec = net, spec
        self.stochastic, self.seed = stochastic, int(seed)
        self.mode = observation_mode

    def reset(self, cfg):
        self.step, self.trace, self.level = 0, [], None
        self.base_input, self.segment, self.ck_in_segment, self.total = None, 0, 0, cfg.total_budget

    def _z(self, x):
        o = np.asarray(x, dtype=np.float32)[None, :]
        if self.stochastic:
            z, cats, _, _, _ = self.net.act(o, deterministic=False, seed=(self.seed, self.step))
        else:
            z, cats, _, _, _ = self.net.act(o, deterministic=True)
        self.step += 1
        return z.numpy()[0], [int(c.numpy()[0]) for c in cats]

    def act(self, window, observation, state):
        from uescmaes_rl.observations import controller_input
        self.base_input = controller_input(window, observation, state, self.mode)
        self.segment += 1
        self.ck_in_segment = 0
        z, ci = self._z(np.concatenate([self.base_input, segment_features(self.level)]))
        self.trace.append(dict(kind="segment", z=[float(v) for v in z], cats=ci,
                               budget_frac=state.used / max(1, self.total),
                               segment=self.segment, checkpoint=0))
        logits = [np.eye(n)[c] for c, n in zip(ci, self.spec.logit_sizes)] or None
        action, self.level = self.spec.decode_segment(z, logits)
        return action, self.level

    def act_inrun(self, req):
        z, ci = self._z(np.concatenate([self.base_input, req.features]))
        self.ck_in_segment += 1
        self.trace.append(dict(kind=req.phase, z=[float(v) for v in z], cats=ci,
                               budget_frac=float(req.features[FEATURES.index("budget_frac")]),
                               segment=self.segment, checkpoint=self.ck_in_segment))
        return self.spec.split(z)[1]
