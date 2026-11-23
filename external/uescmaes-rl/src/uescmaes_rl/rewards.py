"""The reward.  Settled by inheritance; kept small on purpose.

Two prior projects (PSO-RL and de-rl2) independently reached the same
conclusion, across two learners and two action spaces: **the log transform is
what does the work.** Everything else -- the stagnation penalty, tau, scaling,
discounting -- is second-order. de-rl2's own ruling for the successor framework
was "don't over-engineer: a sparse terminal reward ties the elaborate one on
short episodes; spend the complexity budget on observations."

So this module implements the inherited default and one comparator, and the
design decision is that the reward gets a **limited ablation once at Stage 2
and is never revisited**.

    log_improvement   r_t = log10(e_{t-1}) - log10(e_t)        <- REF
    log_stagnation    log_improvement, minus lambda when stagnating
    terminal          -log10(e_final) at the last step, else 0  <- the honest baseline

THE -e0 CONSTANT, which is easy to get wrong.  The published spec REPLACES the
step-1 reward with -log10(e_0), which silently drops the first segment's
improvement from the return -- the agent gets no credit for its first restart.
de-rl2 found this and **adds** it as a one-off constant instead, making the
telescoping exact:

    sum_t r_t = [log10(e_0) - log10(e_T)] + [-log10(e_0)] = -log10(e_T)

i.e. maximising the return is exactly minimising the final error, and shaping
only redistributes credit across segments without moving the optimum.

THE FLOOR (2026-10-15).  Everything trained up to Stage 2e used the inherited
floor 1e-12, so refining an already-solved run from 1e-8 to 1e-12 still earned
four decades of return.  CEC'13 counts any error below 1e-8 as zero, and Antonio
ruled to follow the official rule: `log_improvement_cec13` is the same reward
with the floor at 1e-8 (the return telescopes to -log10(max(e_T, 1e-8)), at most
8).  The old name keeps the
old floor, so every existing checkpoint resumes and evaluates unchanged.

`f(x*)` IS ALLOWED HERE.  The reward is a training-time signal only; deployed
policies infer and need no reward.  It must never reach an observation.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

_EPS = 1e-12          # the inherited floor: every run trained up to Stage 2e
CEC13_ZERO = 1e-8     # CEC'13: errors below this count as zero (ruled 2026-10-15)


def error(f: float, optimum: float, floor: float = _EPS) -> float:
    """e_t, floored so the log is finite (and, at 1e-8, so that what CEC'13
    counts as zero earns nothing more)."""
    return max(float(f) - float(optimum), floor)


@dataclass
class LogImprovement:
    """REF.  A pure potential-based shaping of Phi = log10(error).

    Ng-Harada-Russell (1999) says such a shaping provably has the same optimal
    policy as the sparse terminal reward -- no bias, only credit redistribution.
    de-rl2 measured log_improvement and log_stagnation as a photo finish
    (PPO 1.95 vs 1.82), so the trustworthy claim is log-family >> normalised
    family, not one over the other.  This is the cleanest well-posed member.
    """

    lambda_: float = 0.0        # stagnation penalty; 0 = log_improvement
    tau: int = 3                # stagnant steps before the penalty applies
    add_initial_constant: bool = True
    floor: float = _EPS         # CEC13_ZERO for log_improvement_cec13

    def reset(self, f0: float, optimum: float) -> None:
        self._e_prev = error(f0, optimum, self.floor)
        self._e0 = self._e_prev
        self._stagnant = 0
        self._first = True

    def step(self, f: float, optimum: float) -> float:
        e = min(error(f, optimum, self.floor), self._e_prev)   # best-so-far is monotone
        r = math.log10(self._e_prev) - math.log10(e)
        self._stagnant = 0 if r > 0 else self._stagnant + 1
        if self.lambda_ and self._stagnant >= self.tau:
            r -= self.lambda_
        if self._first and self.add_initial_constant:
            r += -math.log10(self._e0)               # ADD, never replace
            self._first = False
        self._e_prev = e
        return float(r)


@dataclass
class Terminal:
    """The honest baseline: the return IS the objective, with no shaping at all.

    de-rl2's surprise was that this TIED the fully shaped reward (rank 1.45 vs
    1.55) on ~20-decision episodes -- short enough for PPO to back-propagate a
    single terminal signal.  Worth carrying precisely because it is the control
    for whether the shaping apparatus earns its place.
    """

    floor: float = _EPS

    def reset(self, f0: float, optimum: float) -> None:
        self._e = error(f0, optimum, self.floor)

    def step(self, f: float, optimum: float) -> float:
        self._e = min(self._e, error(f, optimum, self.floor))
        return 0.0

    def final(self) -> float:
        return float(-math.log10(self._e))


REWARDS = {
    "log_improvement": lambda: LogImprovement(lambda_=0.0),
    "log_stagnation": lambda: LogImprovement(lambda_=0.1, tau=3),
    "terminal": Terminal,
    # the official CEC'13 zero rule: errors below 1e-8 count as zero
    "log_improvement_cec13": lambda: LogImprovement(lambda_=0.0, floor=CEC13_ZERO),
}

