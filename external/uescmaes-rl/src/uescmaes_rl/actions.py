"""From a network's output to an `Action`.

`Action` was always the interface; what was missing is the map from a policy
head's continuous output to it. Three rules come straight from the rulings, and
the spec below exists so none of them can be violated by accident:

**1. Every action is feasible by construction -- no projection layer.**
Nothing here is an absolute quantity. `c_rel` is a fraction of what the budget
affords, sigma0 is a range fraction, lambda is a multiplier on `4 + 3 ln d`,
`segment_budget_frac` is a share of what remains. That is why increment 3 could
delete the `f_was_corrected` observation: with these parameterisations the
feasibility layer has nothing to report. The projector stays as a defence, but
a decode that produced infeasible actions would be a bug in this file.

**2. The decode order S1 -> H1 -> U3 is honoured by construction, not by care.**
`c_rel` is budget-conditioned -- the same value means a different population
under a different segment budget. Because it is expressed *relatively*, the
resolution happens inside `run_segment` after the budget is known, so no
ordering constraint survives up here. If a future knob is ever added in
absolute units, that changes and this comment stops being true.

**3. Log-scaled knobs are decoded in log space.** `alpha_start`, `sigma0_k` and
`c_rel` span more than a decade; a policy emitting a uniform variate in linear
space would spend most of its range on the top decade.

The input is a vector in **[-1, 1]** -- the natural output of a `tanh` head, and
the natural support of a squashed Gaussian. Categorical fields take logits.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np

from uescmaes_rl.restart import Action


@dataclass(frozen=True)
class Knob:
    name: str
    low: float
    high: float
    log: bool = False

    def decode(self, z: float) -> float:
        u = 0.5 * (float(np.clip(z, -1.0, 1.0)) + 1.0)          # [-1,1] -> [0,1]
        if self.log:
            return float(math.exp(math.log(self.low) + u * (math.log(self.high) - math.log(self.low))))
        return float(self.low + u * (self.high - self.low))

    def encode(self, value: float) -> float:
        """Inverse, for seeding a policy at REF or for open-loop replay (Z01)."""
        v = float(np.clip(value, self.low, self.high))
        if self.log:
            u = (math.log(v) - math.log(self.low)) / (math.log(self.high) - math.log(self.low))
        else:
            u = (v - self.low) / (self.high - self.low)
        return float(2.0 * u - 1.0)


@dataclass(frozen=True)
class Categorical:
    name: str
    choices: tuple

    def decode(self, logits) -> str:
        return self.choices[int(np.argmax(np.asarray(logits, dtype=float)))]


# Ranges are the knob document's, not invented here.
CONTINUOUS = (
    Knob("segment_budget_frac", 0.02, 0.60),          # S1
    Knob("fe_fraction_ues", 0.0, 1.0),                # H1, endpoints reachable
    Knob("alpha_start", 0.01, 0.5, log=True),         # U1
    Knob("gamma", 0.5, 5.0),                          # U2
    Knob("alpha_end", 0.0, 0.05),                     # U13, fraction of D
    Knob("c_rel", 0.05, 1.0, log=True),               # U3
    Knob("step_ratio", 1.0, 4.0),                     # U7
    Knob("init_radius", 0.0, 1.0),                    # S3
    Knob("threshold_scale", 0.1, 1.0),                # S4
    Knob("sigma0_k", 10.0, 500.0, log=True),          # C1
    Knob("lambda_mult", 0.5, 4.0),                    # C2
    Knob("acceptance_eps", 0.0, 0.2),                 # ILS
)

CATEGORICAL = (
    Categorical("restart_source",
                ("global_incumbent", "last_local_optimum", "random", "archive_sample")),
    Categorical("acceptance", ("better_only", "always", "threshold", "annealing")),
    Categorical("c0_source", ("retained", "identity", "ues_population_empirical")),
)


class ActionSpec:
    """The action space: `n_continuous` values in [-1,1] plus one logit head per
    categorical field.

    `authority` implements M1 (control-authority level), which hypothesis I1
    crosses with network capacity: a knob outside the authority set is held at
    REF instead of being decoded, so the same network shape can drive a minimal
    or a full action space.
    """

    def __init__(self, authority=None, reference: Action | None = None):
        self.reference = reference or Action()
        names = None if authority is None else set(authority)
        # A typo here used to be silent: an unknown name simply matched nothing,
        # so "segment_budget_fraq" trained a controller with one knob fewer and
        # nothing said so.  Reduced-authority specialists (2026-10-01) made this
        # the normal path rather than a corner, so it now refuses.
        if names is not None:
            unknown = names - {k.name for k in CONTINUOUS} - {c.name for c in CATEGORICAL}
            if unknown:
                raise ValueError(f"unknown knob(s) in authority: {sorted(unknown)}")
        self.continuous = tuple(k for k in CONTINUOUS if names is None or k.name in names)
        self.categorical = tuple(c for c in CATEGORICAL if names is None or c.name in names)

    @property
    def n_continuous(self) -> int:
        return len(self.continuous)

    @property
    def logit_sizes(self) -> tuple:
        return tuple(len(c.choices) for c in self.categorical)

    def decode(self, z, logits=None) -> Action:
        z = np.asarray(z, dtype=float).ravel()
        if z.size != self.n_continuous:
            raise ValueError(f"expected {self.n_continuous} continuous values, got {z.size}")
        fields = {k.name: k.decode(z[i]) for i, k in enumerate(self.continuous)}
        if self.categorical:
            if logits is None:
                raise ValueError(f"{len(self.categorical)} categorical heads expected")
            for c, lg in zip(self.categorical, logits):
                fields[c.name] = c.decode(lg)
        return replace(self.reference, **fields)

    def ref_init_biases(self, p_ref: float = 0.8):
        """Output-layer biases that start a policy AT REF (train.py --init ref).

        Continuous heads: pre-tanh mean atanh(encode(REF)), clipped off +-1 so a
        REF value at a range end (alpha_end, acceptance_eps) stays finite.
        Categorical heads: logit b on REF's choice, 0 elsewhere, so REF is taken
        with probability p_ref and every other choice is still explored.  The
        heads' kernels have gain 0.01, so these biases ARE the initial policy
        to within ~1e-2, whatever the observation.
        """
        z = np.clip(self.encode(self.reference), -0.995, 0.995)
        mu = tuple(float(x) for x in np.arctanh(z))
        cats = []
        for c in self.categorical:
            n = len(c.choices)
            b = math.log(p_ref * (n - 1) / (1.0 - p_ref)) if n > 1 else 0.0
            i = c.choices.index(getattr(self.reference, c.name))
            cats.append(tuple(b if j == i else 0.0 for j in range(n)))
        return mu, tuple(cats)

    def encode(self, action: Action):
        """The continuous half of `action` as a [-1,1] vector.

        Used to seed a policy at REF, and by the Z01 open-loop replay audit,
        which needs the action sequence in the policy's own coordinates.
        """
        return np.array([k.encode(getattr(action, k.name)) for k in self.continuous],
                        dtype=float)

