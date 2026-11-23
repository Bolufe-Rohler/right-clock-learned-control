"""A Gym-style environment around the episode loop.

This is an adapter, not a rewrite. `restart.episode_steps` is the same loop
`run_episode` drives; it yields a `StepRequest` before each controller decision
and takes the action back through `send()`. So the environment and the baseline
policies run **identical** code, and every rule that makes the segment economy
work lives in one place.

    obs, info = env.reset(seed=...)
    obs, reward, terminated, truncated, info = env.step(z)     # z in [-1,1]^n

No `gymnasium` dependency: the API shape is the convention, the package is not
required to follow it, and the campaign runs on a cluster where one fewer pinned
dependency is worth having. `spaces` are reported as plain shapes.

WHAT THE CONTROLLER SEES is `windowed(...)` -- k = 3 segments of the 36-feature
vector, 108 inputs -- and nothing else. `f(x*)` reaches the reward and never the
observation; that separation is the whole invariance contract, so the objective's
`optimum` is read here and nowhere near `build_observation`.

TRAINING SET vs EVALUATION SET.  `problem_sampler` draws a fresh problem per
episode, which is what generalisation-first needs: the policy never sees one
function often enough to memorise it. Pass a one-element sampler for a
per-function specialist baseline.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from uescmaes_rl.actions import ActionSpec
from uescmaes_rl.observations import OBSERVATION_MODES, controller_input, to_vector
from uescmaes_rl.restart import Action, EpisodeConfig, episode_steps
from uescmaes_rl.rewards import REWARDS, Terminal


@dataclass
class EnvConfig:
    episode: EpisodeConfig = None
    reward: str = "log_improvement"
    authority: tuple = None            # M1: which knobs the controller owns
    local_optimizer: object = None     # None -> default_local_optimizer()
    observation_mode: str = "state"    # the only mode in this copy

    def __post_init__(self):
        if self.episode is None:
            self.episode = EpisodeConfig()
        if self.observation_mode not in OBSERVATION_MODES:
            raise ValueError(f"observation_mode must be one of {OBSERVATION_MODES}")


class UESCMAESEnv:
    """One episode = one optimization run; one step = one segment decision."""

    def __init__(self, problem_sampler, config: EnvConfig | None = None):
        self.cfg = config or EnvConfig()
        self.sample_problem = problem_sampler
        self.spec = ActionSpec(authority=self.cfg.authority)
        self._gen = None
        self._result = None
        self.problem = None

    # ---------------------------------------------------------------- spaces
    @property
    def observation_shape(self):
        return (len(self._probe_names()) * self.cfg.episode.window,)

    @property
    def action_shape(self):
        return (self.spec.n_continuous,)

    @property
    def logit_sizes(self):
        return self.spec.logit_sizes

    def _probe_names(self):
        if getattr(self, "_names", None) is None:
            self._names = None
        return self._names or []

    # ----------------------------------------------------------------- api
    def reset(self, seed=None):
        rng = np.random.default_rng(seed)
        self.problem = self.sample_problem(rng)
        self._reward = REWARDS[self.cfg.reward]()
        self._gen = episode_steps(
            self.problem, dimension=self.problem.d, bound=self.problem.bound,
            config=self.cfg.episode, rng=rng,
            local_optimizer=self.cfg.local_optimizer)
        self._result = None
        try:
            self._request = next(self._gen)
        except StopIteration as stop:      # an episode with no decision in it
            self._result = stop.value
            return np.zeros(1), {"terminated_immediately": True}
        state = self._request.state
        self._reward.reset(state.incumbent_f if np.isfinite(state.incumbent_f)
                           else self._request.observation and float("inf"),
                           self.problem.optimum)
        self._last_f = float(state.incumbent_f)
        self._names = list(self._request.observation.keys())
        return self._input(), self._info()

    def _input(self):
        return controller_input(self._request.window, self._request.observation,
                                self._request.state, self.cfg.observation_mode)

    def step(self, z, logits=None):
        if self._gen is None:
            raise RuntimeError("call reset() first")
        action = self.spec.decode(z, logits) if not isinstance(z, Action) else z
        try:
            self._request = self._gen.send(action)
        except StopIteration as stop:
            self._result = stop.value
            reward = self._reward.step(self._result.best_f, self.problem.optimum)
            if isinstance(self._reward, Terminal):
                reward = self._reward.final()
            obs = np.zeros(self.observation_shape, dtype=float)
            return obs, float(reward), True, False, self._info(final=True)
        f = float(self._request.state.incumbent_f)
        reward = self._reward.step(f, self.problem.optimum)
        self._last_f = f
        return (self._input(), float(reward), False, False, self._info())

    def _info(self, final=False):
        info = {"problem": getattr(self.problem, "name", "?"),
                "source": getattr(self.problem, "source", "handwritten")}
        if final and self._result is not None:
            info.update(best_f=self._result.best_f,
                        error=self._result.best_f - self.problem.optimum,
                        segments=len(self._result.segments),
                        evaluations_used=self._result.evaluations_used)
        return info

    @property
    def result(self):
        return self._result


def suite_sampler(problems):
    """Uniform over a list of problems -- the training-subset sampler."""
    problems = list(problems)
    return lambda rng: problems[int(rng.integers(0, len(problems)))]


@dataclass
class EnvFactory:
    """A PICKLABLE environment builder.

    `rollout.ParallelCollector` uses `spawn`, not `fork` -- pycma and the BLAS
    libraries do not all survive being forked after use -- and spawn pickles the
    factory to send it to each worker.  A closure cannot be pickled, so the
    factory has to be a module-level object carrying only plain configuration
    and building the problems inside the worker.  That is also what we want: the
    benchmark objects are constructed once per worker rather than shipped.
    """

    suite: str = "bbob"
    d: int = 20
    functions: tuple = (1, 2, 8, 15, 20)
    budget: int = 0                 # 0 -> 10000*d, the CEC convention
    reward: str = "log_improvement"
    authority: tuple = None
    local_optimizer: object = None
    final_segment: str = "cap"      # EpisodeConfig.final_segment: "cap" | "rest"
    observation_mode: str = "state"  # the only mode in this copy

    def problem_ids(self):
        """{problem name: function id} for this factory's problems, so that an
        episode's `info["problem"]` can be traced back to its function
        (per-function statistics).  Built exactly as __call__ does."""
        return {p.name: f for f, p in zip(self.functions, self._problems())}

    def _problems(self, ids=None):
        from uescmaes_rl import suites
        ids = list(self.functions if ids is None else ids)
        if self.suite == "bbob":
            return suites.bbob_suite(d=self.d, ids=ids)
        if self.suite == "cec2013":
            return suites.cec2013_suite(d=self.d, ids=ids)
        if self.suite == "handwritten":
            from uescmaes_rl.benchmarks import make_suite
            allp = make_suite(d=self.d)
            return [allp[f - 1] for f in ids]
        raise ValueError(f"unknown suite {self.suite!r}")

    def __call__(self):
        from uescmaes_rl import suites
        if self.suite == "bbob":
            probs = suites.bbob_suite(d=self.d, ids=list(self.functions))
        elif self.suite == "cec2013":
            probs = suites.cec2013_suite(d=self.d, ids=list(self.functions))
        elif self.suite == "handwritten":
            from uescmaes_rl.benchmarks import make_suite
            wanted = set(self.functions)
            probs = [p for i, p in enumerate(make_suite(d=self.d)) if i + 1 in wanted]
        else:
            raise ValueError(f"unknown suite {self.suite!r}")
        cfg = EnvConfig(episode=EpisodeConfig(total_budget=self.budget or 10_000 * self.d,
                                              final_segment=self.final_segment),
                        reward=self.reward, authority=self.authority,
                        local_optimizer=self.local_optimizer,
                        observation_mode=self.observation_mode)
        return UESCMAESEnv(suite_sampler(probs), cfg)

