"""Real benchmark suites behind one interface.

`benchmarks.py` holds four hand-written probes for local verification. This
module is what the campaign actually runs on: BBOB (for the published-algorithm
archive) and the 28-function CEC'13 (for function-class count, hence
statistical power).

THE INTERFACE is the same one `benchmarks.Problem` presents, because that is
what `run_episode` already consumes:

    obj(X)      -> ndarray of f values, X of shape (n, d)
    obj.name    -> str
    obj.d       -> int
    obj.bound   -> float, half-width of the symmetric box
    obj.optimum -> float, f(x*)   (TRAINING-TIME ONLY -- reward, never observation)

`optimum` is non-zero on both real suites (BBOB carries a per-instance f_opt
shift; CEC'13 uses -1400, -1300, ...), unlike the hand-written probes where it
is 0. That is fine and is worth stating: the observation vector's scale unit is
an *interquartile range*, so it is shift-invariant by construction, and every
block-B quantity is a ratio in units of it. `test_suites.py` asserts this rather
than assuming it.

WHICH LIBRARY PROVIDES WHAT -- and a correction to the methodology plan.

    BBOB (24 classes)      ioh      ProblemClass.BBOB, ids 1..24
    CEC 2022 (12)          ioh      ProblemClass.CEC2022, ids 1001..1012
    CEC 2013 (28)          opfunu   cec_based.cec2013.F1..F28
    BBOB, archive-parity   cocoex   the COCO implementation itself

**`ioh.ProblemClass.CEC2013` is NOT the CEC'13 the plan means.** It carries 20
problems named FivePeaks, EqualMaxima, UnevenEqualMaxima ... -- the CEC 2013
*niching* competition, not the 28-function real-parameter single-objective
suite. The methodology plan (§7) assumed one dependency covered both; it does
not. `opfunu` is the source for CEC'13, and it costs ~10x more per evaluation
(see `measure_overhead`).

**Never compare `ioh`'s BBOB against COCO archive data.** IOH's BBOB is an
independent implementation and does not claim numerical parity. The headline
comparison against published algorithms goes through `cocoex`; the campaign may
run on either, which is why both sit behind this interface.
"""

from __future__ import annotations

import time
import numpy as np


class SuiteProblem:
    """Adapter from a library's problem object to the environment's interface."""

    def __init__(self, name, d, bound, optimum, evaluate_batch, source, fid=None):
        self.name = str(name)
        # The suite's OWN function number.  Records key on this, not on the
        # name: "f7" sorts and joins across suites and dimensions, "Schaffers
        # F7" does not, and a published table is indexed by number.
        self.fid = str(fid) if fid is not None else str(name)
        self.d = int(d)
        self.bound = float(bound)
        self.optimum = float(optimum)
        self._evaluate_batch = evaluate_batch
        self.source = source            # provenance: which library produced this

    def __call__(self, X):
        X = np.atleast_2d(np.asarray(X, dtype=float))
        return np.asarray(self._evaluate_batch(X), dtype=float).ravel()

    def __repr__(self):
        return f"<{self.source}:{self.name} d={self.d} bound={self.bound} f*={self.optimum:.4g}>"


# ----------------------------------------------------------------------- ioh

def _ioh_problem(problem_id, d, instance, problem_class):
    import ioh
    p = ioh.get_problem(problem_id, instance=instance, dimension=d,
                        problem_class=problem_class)
    lb, ub = float(p.bounds.lb[0]), float(p.bounds.ub[0])
    if not np.allclose(p.bounds.lb, lb) or not np.allclose(p.bounds.ub, ub):
        raise ValueError(f"{p.meta_data.name}: non-symmetric box, not supported")
    bound = 0.5 * (ub - lb)
    if abs(ub + lb) > 1e-12:
        raise ValueError(f"{p.meta_data.name}: box is not centred on the origin")
    # ioh takes a matrix and returns a list -- verified equal to per-row calls
    # in test_suites, and ~1.5x faster than looping.
    return SuiteProblem(p.meta_data.name, d, bound, float(p.optimum.y),
                        lambda X: p(X), f"ioh/{problem_class.name.lower()}",
                        fid=problem_id)


def bbob_suite(d=30, ids=range(1, 25), instance=1):
    """The 24 BBOB classes through `ioh`.  For the archive comparison use `coco_suite`."""
    import ioh
    return [_ioh_problem(i, d, instance, ioh.ProblemClass.BBOB) for i in ids]


def cec2022_suite(d=20, ids=range(1001, 1013), instance=1):
    import ioh
    return [_ioh_problem(i, d, instance, ioh.ProblemClass.CEC2022) for i in ids]


# -------------------------------------------------------------------- opfunu

def cec2013_suite(d=30, ids=range(1, 29)):
    """The real 28-function CEC'13.  ~23 us/evaluation -- see the module docstring."""
    import opfunu.cec_based.cec2013 as c13
    out = []
    for i in ids:
        F = getattr(c13, f"F{i}2013")(ndim=d)
        lb, ub = float(F.lb[0]), float(F.ub[0])
        out.append(SuiteProblem(
            f"F{i}: {F.name.split(':', 1)[-1].strip()}", d, 0.5 * (ub - lb),
            float(F.f_global),
            lambda X, F=F: [F.evaluate(x) for x in X],
            "opfunu/cec2013", fid=i))
    return out


# -------------------------------------------------------------------- cocoex

COCO_DIMENSIONS = (2, 3, 5, 10, 20, 40)


def _coco_problem(i, d, instance):
    """One COCO problem, in its own Suite.

    Iterating a `cocoex.Suite` FREES the previous problem -- calling an earlier
    one then raises `InvalidProblemException`.  A suite per function sidesteps
    that entirely, and the objects stay valid for the life of the caller.
    """
    import cocoex
    if d not in COCO_DIMENSIONS:
        raise ValueError(
            f"COCO's bbob suite has no d={d}; it ships {COCO_DIMENSIONS}. "
            "This matters for the campaign: the archive comparison can only run "
            "at a COCO dimension, so d=30 -- de-rl2's setting and CEC'13's -- is "
            "NOT available for it. Use d=20 or d=40 for the archive claim, and "
            "keep d=30 for CEC'13, or standardise both on d=20.")
    suite = cocoex.Suite(
        "bbob", "",
        f"dimensions:{d} instance_indices:{instance} function_indices:{i}")
    return suite, suite.get_problem(0)


def coco_suite(d=30, instance=1, ids=range(1, 25)):
    """COCO's own BBOB -- the only implementation comparable to the archive."""
    out = []
    for i in ids:
        suite, p = _coco_problem(i, d, instance)
        lb, ub = float(p.lower_bounds[0]), float(p.upper_bounds[0])
        prob = SuiteProblem(
            p.id, d,                    # e.g. "bbob_f001_i01_d10"
            0.5 * (ub - lb), 0.0,       # COCO reports error directly, not f*
            lambda X, p=p: [p(x) for x in X], "cocoex/bbob", fid=i)
        prob._keepalive = (suite, p)    # the Suite must outlive the problem
        out.append(prob)
    return out


# ------------------------------------------------------------------ the checks

def measure_overhead(d=10, n=20_000, seed=1):
    """The five-minute test the methodology plan (§7) asks for on day one.

    At Stage 1's ~3e9 evaluations, 1 us/evaluation is ~0.8 core-hours, so the
    spread below is real but not decisive -- which is what the plan predicted.
    """
    import ioh
    rng = np.random.default_rng(seed)
    out = {}

    p = ioh.get_problem(2, instance=1, dimension=d, problem_class=ioh.ProblemClass.BBOB)
    X = rng.uniform(-5, 5, size=(n, d))
    t = time.perf_counter(); p(X); out["ioh_batch"] = (time.perf_counter() - t) / n
    t = time.perf_counter()
    for x in X[:2000]:
        p(list(x))
    out["ioh_loop"] = (time.perf_counter() - t) / 2000

    import opfunu.cec_based.cec2013 as c13
    F = c13.F22013(ndim=d)
    Y = rng.uniform(-100, 100, size=(2000, d))
    t = time.perf_counter()
    for x in Y:
        F.evaluate(x)
    out["opfunu_loop"] = (time.perf_counter() - t) / 2000

    from uescmaes_rl.benchmarks import make_suite
    hand = make_suite(d=d)[3]
    Z = rng.uniform(-hand.bound, hand.bound, size=(n, d))
    t = time.perf_counter(); hand(Z); out["handwritten_vectorised"] = (time.perf_counter() - t) / n
    return out


def cross_check_bbob(d=10, ids=range(1, 25), instance=1, n_points=32, seed=0):
    """Do `ioh`'s BBOB and COCO's BBOB agree numerically?

    The methodology plan flags this as "the worst possible bug" if they differ
    silently, because results produced through one must then never be compared
    against archive data produced by the other.  This measures the disagreement
    instead of assuming it.
    """
    import ioh
    rng = np.random.default_rng(seed)
    X = rng.uniform(-5, 5, size=(n_points, d))
    rows = []
    for i in ids:
        a = np.asarray(ioh.get_problem(i, instance=instance, dimension=d,
                                       problem_class=ioh.ProblemClass.BBOB)(X), dtype=float)
        _suite, cp = _coco_problem(i, d, instance)
        b = np.array([cp(x) for x in X], dtype=float)
        scale = max(1.0, float(np.max(np.abs(b))))
        rows.append(dict(f=i, max_abs_diff=float(np.max(np.abs(a - b))),
                         max_rel_diff=float(np.max(np.abs(a - b)) / scale),
                         rank_agreement=float(np.mean(
                             np.argsort(np.argsort(a)) == np.argsort(np.argsort(b))))))
    return rows

