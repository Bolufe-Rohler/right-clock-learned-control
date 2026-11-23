"""Benchmark suites behind one integer function id (fid), so that the rest of the pipeline keeps
passing (algo, fid, dim) around unchanged.

  fid 1-24        BBOB (ioh), test instances 1-15 x 4 runs, train/tune instances 1001-2000.
  fid 1001-1012   CEC 2022 F1-F12 (mhrl/cec2022.py, official code ported incl. its quirks),
                  test = the official instance (iid 0) x 60 seeded runs (seed = r),
                  train/tune = regenerated instances 1001-2000 (Antonio, 2026-11-02).
                  Bound handling (CEC rule: search range [-100, 100]^D): a point outside the box
                  is evaluated as f(clip(x)) + |x - clip(x)|^2, so no algorithm can report an
                  infeasible point better than a feasible one; DE algorithms repair before
                  evaluating and never see the penalty.

  fid 2001-2003   synthetic ablation ladder of BBOB f3 (mhrl/synth.py, 2026-11-06): separable
                  Rastrigin with the BBOB transforms stripped; box [-5, 5]^D, f_opt = 0; BBOB's
                  protocol (test instances 1-15 x 4 runs, train/tune 1001-2000).
  fid 2004-2007   ladder extension (2026-11-08): 2004 f3 with CEC'13's T_osz rule (first/last
                  coordinate only); 2005-2007 rotated Rastrigin rungs between CEC'22 F4 and BBOB f15.

Cell / model directory tags: BBOB "f15" (unchanged), CEC 2022 "cec22_f01", synth "synth_f01".
"""
import numpy as np

from .bbob import FUNCTION_NAMES as BBOB_NAMES
from .bbob import TARGET, Problem as BBOBProblem  # noqa: F401  (TARGET re-exported)
from .bbob import TEST_INSTANCES as BBOB_TEST
from .bbob import TRAIN_INSTANCES as BBOB_TRAIN

CEC22_BASE = 1000
SYNTH_BASE = 2000
SYNTH_N = 7


def suite_of(fid):
    fid = int(fid)
    if 1 <= fid <= 24:
        return "bbob"
    if CEC22_BASE + 1 <= fid <= CEC22_BASE + 12:
        return "cec22"
    if SYNTH_BASE + 1 <= fid <= SYNTH_BASE + SYNTH_N:
        return "synth"
    raise ValueError(f"unknown function id {fid}")


def local_fid(fid):
    return int(fid) - {"bbob": 0, "cec22": CEC22_BASE, "synth": SYNTH_BASE}[suite_of(fid)]


def tag(fid):
    s = suite_of(fid)
    return f"f{int(fid):02d}" if s == "bbob" else f"{s}_f{local_fid(fid):02d}"


def function_name(fid):
    s = suite_of(fid)
    if s == "bbob":
        return BBOB_NAMES[int(fid)]
    if s == "synth":
        from .synth import NAMES as SN
        return f"SYN-{SN[local_fid(fid)]}"
    from .cec2022 import NAMES
    return f"CEC22-{NAMES[local_fid(fid)]}"


def test_pairs(fid, runs=None):
    """(instance, seed) pairs of the held-out test set."""
    if suite_of(fid) in ("bbob", "synth"):
        runs = 4 if runs is None else int(runs)
        return [(iid, 100_000 * iid + r) for iid in BBOB_TEST for r in range(runs)]
    runs = 60 if runs is None else int(runs)
    return [(0, r) for r in range(runs)]


def train_instances(fid):
    if suite_of(fid) in ("bbob", "synth"):
        return BBOB_TRAIN
    from .cec2022 import TRAIN_INSTANCES
    return TRAIN_INSTANCES


class CECProblem:
    """Same interface as bbob.Problem (lb, ub, fopt, __call__ on (n, D), error)."""

    def __init__(self, fid, iid, dim):
        from .cec2022 import CEC2022Function
        self.fid, self.iid, self.dim = int(fid), int(iid), int(dim)
        self._f = CEC2022Function(local_fid(fid), iid, dim)
        self.lb = np.full(self.dim, -100.0)
        self.ub = np.full(self.dim, 100.0)
        self.fopt = float(self._f.bias)

    def __call__(self, X):
        X = np.atleast_2d(np.asarray(X, dtype=float))
        Xc = np.clip(X, self.lb, self.ub)
        pen = np.sum((X - Xc) ** 2, axis=1)
        return self._f(Xc) + pen

    def error(self, f):
        return max(f - self.fopt, 0.0)


class SynthProblem:
    """Same interface as bbob.Problem; box [-5, 5]^D (BBOB's), f_opt = 0, no penalty needed
    (like ioh's BBOB, points outside the box are evaluated as they are)."""

    def __init__(self, fid, iid, dim):
        from .synth import SynthFunction
        self.fid, self.iid, self.dim = int(fid), int(iid), int(dim)
        self._f = SynthFunction(local_fid(fid), iid, dim)
        self.lb = np.full(self.dim, -5.0)
        self.ub = np.full(self.dim, 5.0)
        self.fopt = 0.0

    def __call__(self, X):
        return self._f(X)

    def error(self, f):
        return max(f - self.fopt, 0.0)


def make_problem(fid, iid, dim):
    s = suite_of(fid)
    if s == "bbob":
        return BBOBProblem(fid, iid, dim)
    if s == "synth":
        return SynthProblem(fid, iid, dim)
    return CECProblem(fid, iid, dim)
