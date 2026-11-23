"""CMA-ES behind a narrow interface, with the Tier-1 C-layer knobs exposed.

Two implementations sit behind `LocalOptimizer`:

  * `PyCMAAdapter` -- `pycma`.  **The campaign backend** (ruled 2026-09-13); see
                     `default_local_optimizer()` at the foot of this module.
  * `NumpyCMAES`  -- a faithful implementation of Hansen's tutorial (arXiv:1604.00772).
                     Written when the sandbox had no PyPI access; now the second
                     implementation of the seam and the no-pycma fallback.  It is
                     NOT a drop-in substitute -- see docs/06 §3b.

The interface is what matters.  The hybrid never touches a CMA-ES internal; it
hands over a start point, a budget and a `CMAParams`, and gets back a result.
That is what lets the campaign swap implementations without touching the
environment, and what will later let the covariance model (C11) become a knob.

KNOBS IMPLEMENTED
    C1  sigma0_k        sigma0 = (range) / k, log-scaled.  A RANGE FRACTION,
                        never an absolute number -- the published catalogs used
                        absolute sigma, which silently changes meaning when the
                        box changes and breaks a multi-function policy.
    C2  lambda_mult     lambda = c * (4 + 3 ln d).  Likewise dimension-relative.
    C8  c0_source       identity | retained | ues_population_empirical
    C9  on_convergence  return_budget | restart_next_leader | restart_perturbed
"""

from __future__ import annotations

import math
from dataclasses import dataclass, asdict

import numpy as np

_EPS = 1e-300


@dataclass(frozen=True)
class CMAParams:
    sigma0_k: float = 30.0            # C1  sigma0 = range / k   (papers: 30 and 200)
    lambda_mult: float = 1.0          # C2  multiplier on 4 + 3 ln d
    mu_ratio: float = 0.5             # C3  (Tier 2)
    c0_source: str = "identity"       # C8
    on_convergence: str = "return_budget"   # C9
    shrinkage: float = 0.2            # C8: (1-s) * empirical + s * I when n < d
    tol_x_rel: float = 1e-12          # C10 (Tier 2), relative to sigma0
    # C10 (Tier 2).  RULED 0 on 2026-09-13, was 1e-12.  This tolerance is
    # measured against the FIRST generation's fitness spread, so it is not a
    # precision target at all -- on the d=30 ellipsoid that spread is 3.4e+08,
    # making 1e-12 an effective absolute floor of 3.4e-04, and that is exactly
    # where CMA-ES stopped.  At 0 the same runs reach ~1e-21.  TolX (relative to
    # sigma0, hence exactly invariant to rescaling f or the box) is the precision
    # criterion; the backend's stagnation criteria hand budget back.
    # Measured trade-off and the six options considered: docs/06.
    tol_fun: float = 0.0
    # C10, the rest of the standard restart battery (docs/08).  pycma's
    # defaults, so the two backends stop on the same rules.
    tol_fac_up_x: float = 1e3         # divergence: sigma * max(D) > this * sigma0
    tol_condition_cov: float = 1e14   # cond(C) ceiling
    tol_stagnation: bool = True       # the long-window no-progress test
    # The battery costs ~140us/generation if run every generation -- +53% per
    # evaluation at d=30, which at Stage 1's ~3e9 evaluations is real core-hours.
    # Every criterion in it is about long-window behaviour, so checking every
    # few generations loses nothing and brings the overhead back under 10%.
    stop_check_every: int = 5

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class LocalResult:
    best_x: np.ndarray
    best_f: float
    evaluations_used: int
    stopped_early: bool
    stop_reason: str
    restarts: int
    final_sigma: float
    final_C: np.ndarray | None        # for C8 `retained` across segments
    generations: int = 0
    sigma0: float = 1.0
    log_cond_C: float = 0.0           # log10 condition number -- ill-conditioning signal


def unit_determinant(C: np.ndarray) -> np.ndarray:
    """Normalise a covariance to unit determinant.

    CMA-ES expects the overall scale to live in sigma, not in C, so an empirical
    covariance handed in as C0 must be scale-stripped or it double-counts with
    sigma0.  Uses the log-determinant via eigenvalues for numerical safety.
    """
    w = np.linalg.eigvalsh(C)
    w = np.maximum(w, 1e-14 * float(np.max(w)) if np.max(w) > 0 else 1e-14)
    log_det = float(np.sum(np.log(w)))
    return C / math.exp(log_det / C.shape[0])


def covariance_from_population(X: np.ndarray, shrinkage: float) -> np.ndarray:
    """C8 `ues_population_empirical`: the leaders' shape, handed to CMA-ES free.

    Neither published hybrid does this, and it costs zero evaluations -- the
    leaders are already evaluated.  With n <~ d the sample covariance is
    rank-deficient, so it is shrunk toward the identity before use; the
    shrinkage coefficient is itself a sub-knob.
    """
    n, d = X.shape
    C = np.cov(X, rowvar=False)
    C = np.atleast_2d(C)
    s = float(np.clip(shrinkage, 0.0, 1.0))
    if n <= d:                      # rank-deficient: shrink harder, proportionally
        s = max(s, 1.0 - (n - 1) / (d + 1.0))
    C = (1.0 - s) * C + s * np.eye(d) * float(np.trace(C) / d if np.trace(C) > 0 else 1.0)
    C = 0.5 * (C + C.T)
    return unit_determinant(C)


def _restart_criteria(*, sigma, sigma0, B, D, C, mean, gen, lam, d,
                      f_best_hist, f_med_hist, params: "CMAParams") -> str | None:
    """The standard CMA-ES restart battery (Auger & Hansen 2005), minus TolX and
    TolFun, which the caller checks.  Returns a stop reason, or None to continue.

    WHY THIS EXISTS (added 2026-09-15).  With `tol_fun` frozen at 0, the only
    criterion `NumpyCMAES` had left was TolX -- and on a multimodal landscape
    sigma does not collapse, so nothing fired and a segment consumed its entire
    CMA allocation.  That is not a performance nuance: it makes C9
    `return_budget` a no-op on this backend, leaves `d_budget_returned` with no
    signal to carry, and means the two implementations of the seam are not
    running the same algorithm.  See docs/08.

    Every criterion is scale-free by construction, which is what lets it live
    under the invariance contract:

      * TolXUp and ConditionCov are ratios;
      * EqualFunValues and Stagnation compare f values to other f values, so
        they survive any monotone rescaling of f;
      * NoEffectAxis and NoEffectCoord are floating-point representation tests
        on the mean, and the perturbation they add scales with sigma, hence
        with the domain.
    """
    if sigma * float(np.max(D)) > params.tol_fac_up_x * sigma0:
        return "diverged"

    dmax, dmin = float(np.max(D)), float(np.min(D))
    if dmin <= 0.0 or (dmax / dmin) ** 2 > params.tol_condition_cov:
        return "numerical"

    # NoEffectAxis: one principal axis per check, cycled.  Indexed by the CHECK
    # counter, not by `gen`: with a stride of 5 and d = 30, `gen % d` would only
    # ever visit 6 of the 30 axes.
    i = (gen // max(1, params.stop_check_every)) % d
    if np.all(mean == mean + 0.1 * sigma * D[i] * B[:, i]):
        return "numerical"

    # NoEffectCoord: any single coordinate that sigma can no longer move.
    if np.any(mean == mean + 0.2 * sigma * np.sqrt(np.maximum(np.diag(C), 0.0))):
        return "numerical"

    # EqualFunValues: the best value has not changed at all for a while.
    k = 10 + int(30 * d / lam)
    if len(f_best_hist) >= k and max(f_best_hist[-k:]) == min(f_best_hist[-k:]):
        return "stagnation"

    # Stagnation: over the last 0.2*gen + 120 + 30d/lam generations, neither the
    # best nor the median history improved from its oldest 20 to its newest 20.
    if params.tol_stagnation:
        w = int(0.2 * gen + 120 + 30 * d / lam)
        if w >= 40 and len(f_best_hist) >= w:
            hb, hm = f_best_hist[-w:], f_med_hist[-w:]
            if (np.median(hb[-20:]) >= np.median(hb[:20]) and
                    np.median(hm[-20:]) >= np.median(hm[:20])):
                return "stagnation"
    return None


class LocalOptimizer:
    """Interface the hybrid depends on.  Implementations must not leak internals."""

    def run(self, objective, x0, *, sigma0, budget, params, rng,
            c0=None, next_starts=None) -> LocalResult:
        raise NotImplementedError


class NumpyCMAES(LocalOptimizer):
    """(mu/mu_w, lambda)-CMA-ES with rank-one and rank-mu updates."""

    def run(self, objective, x0, *, sigma0, budget, params: CMAParams, rng,
            c0=None, next_starts=None) -> LocalResult:
        d = int(np.asarray(x0).size)
        budget = int(budget)
        if budget < 4:
            return LocalResult(np.array(x0, dtype=float), float("inf"), 0,
                               True, "budget_too_small", 0, sigma0, None,
                               generations=0, sigma0=float(sigma0))

        lam = max(4, int(round(params.lambda_mult * (4.0 + 3.0 * math.log(d)))))
        mu = max(1, int(params.mu_ratio * lam))
        w = np.log(mu + 0.5) - np.log(np.arange(1, mu + 1))
        w /= w.sum()
        mueff = 1.0 / np.sum(w ** 2)

        cs = (mueff + 2.0) / (d + mueff + 5.0)
        ds = 1.0 + 2.0 * max(0.0, math.sqrt((mueff - 1.0) / (d + 1.0)) - 1.0) + cs
        cc = (4.0 + mueff / d) / (d + 4.0 + 2.0 * mueff / d)
        c1 = 2.0 / ((d + 1.3) ** 2 + mueff)
        cmu = min(1.0 - c1, 2.0 * (mueff - 2.0 + 1.0 / mueff) / ((d + 2.0) ** 2 + mueff))
        chiN = math.sqrt(d) * (1.0 - 1.0 / (4.0 * d) + 1.0 / (21.0 * d * d))

        starts = list(next_starts or [])
        used = 0
        restarts = 0
        best_x = np.array(x0, dtype=float)
        best_f = float("inf")
        stop_reason = "budget"
        stopped_early = False
        sigma = float(sigma0)
        C = None

        while True:
            mean = np.array(x0, dtype=float)
            sigma = float(sigma0)
            C = (np.eye(d) if c0 is None else np.array(c0, dtype=float)).copy()
            ps = np.zeros(d)
            pc = np.zeros(d)
            gen = 0
            eig_gen = 0
            B = np.eye(d)
            D = np.ones(d)
            invsqrtC = np.eye(d)
            f_history: list[float] = []
            f_med_history: list[float] = []   # for the Stagnation criterion
            f_span0 = 0.0     # first generation's fitness spread: the scale unit
            reason = "budget"

            while budget - used >= lam:
                # lazy eigendecomposition -- the O(d^3) step, amortised
                if gen - eig_gen > lam / (10.0 * d * (c1 + cmu) + _EPS):
                    eig_gen = gen
                    C = np.triu(C) + np.triu(C, 1).T
                    Dsq, B = np.linalg.eigh(C)
                    Dsq = np.maximum(Dsq, 1e-20)
                    D = np.sqrt(Dsq)
                    invsqrtC = B @ np.diag(1.0 / D) @ B.T

                z = rng.normal(size=(lam, d))
                y = z @ (B * D).T
                X = mean + sigma * y
                f = np.asarray(objective(X), dtype=float).ravel()
                used += lam
                gen += 1

                order = np.argsort(f)
                if f[order[0]] < best_f:
                    best_f = float(f[order[0]])
                    best_x = X[order[0]].copy()
                f_history.append(float(f[order[0]]))
                f_med_history.append(float(np.median(f)))
                if gen == 1:
                    # TolFun must be RELATIVE or it is a scale-invariance leak:
                    # with an absolute threshold, f -> 1000*f makes CMA-ES run
                    # longer and the observation vector changes.  The first
                    # generation's spread is the natural, comparison-based unit.
                    f_span0 = float(np.max(f) - np.min(f))

                y_w = w @ y[order[:mu]]
                mean = mean + sigma * y_w

                ps = (1.0 - cs) * ps + math.sqrt(cs * (2.0 - cs) * mueff) * (invsqrtC @ y_w)
                hsig = (np.linalg.norm(ps) /
                        math.sqrt(1.0 - (1.0 - cs) ** (2 * gen)) / chiN
                        ) < (1.4 + 2.0 / (d + 1.0))
                pc = (1.0 - cc) * pc + (hsig * math.sqrt(cc * (2.0 - cc) * mueff)) * y_w

                ymu = y[order[:mu]]
                delta = (1 - hsig) * cc * (2.0 - cc)
                C = ((1.0 - c1 - cmu) * C
                     + c1 * (np.outer(pc, pc) + delta * C)
                     + cmu * (ymu.T * w) @ ymu)

                sigma *= math.exp((cs / ds) * (np.linalg.norm(ps) / chiN - 1.0))

                # termination -- TolX relative to sigma0, never absolute
                if sigma * float(np.max(D)) < params.tol_x_rel * sigma0:
                    reason = "tol_x"
                    break
                if len(f_history) > 10 + int(30 * d / lam):
                    window = f_history[-(10 + int(30 * d / lam)):]
                    unit = f_span0 if f_span0 > 0.0 else 1.0
                    if max(window) - min(window) < params.tol_fun * unit:
                        reason = "tol_fun"
                        break
                if not np.all(np.isfinite(C)):
                    reason = "numerical"
                    break
                if gen % max(1, params.stop_check_every) == 0:
                    extra = _restart_criteria(
                        sigma=sigma, sigma0=sigma0, B=B, D=D, C=C, mean=mean,
                        gen=gen, lam=lam, d=d, f_best_hist=f_history,
                        f_med_hist=f_med_history, params=params)
                    if extra is not None:
                        reason = extra
                        break

            if reason == "budget" or budget - used < lam:
                stop_reason = reason
                stopped_early = reason != "budget"
                break

            # C9: converged with budget left
            if params.on_convergence == "return_budget":
                stop_reason, stopped_early = reason, True
                break
            if params.on_convergence == "restart_next_leader" and starts:
                x0 = starts.pop(0)
                restarts += 1
                continue
            if params.on_convergence == "restart_perturbed":
                x0 = best_x + rng.normal(size=d) * sigma0
                restarts += 1
                continue
            stop_reason, stopped_early = reason, True
            break

        try:
            w = np.linalg.eigvalsh(C) if C is not None else np.ones(1)
            w = np.maximum(w, 1e-30)
            log_cond = float(math.log10(float(np.max(w) / np.min(w))))
        except Exception:
            log_cond = 0.0
        return LocalResult(best_x, best_f, used, stopped_early, stop_reason,
                           restarts, sigma, C, generations=gen, sigma0=float(sigma0),
                           log_cond_C=log_cond)


# The shared stop vocabulary, so a reason means the same thing on both backends:
#   budget | tol_x | tol_fun | stagnation | diverged | numerical | budget_too_small
_STOP_ALIASES = {
    "tolx": "tol_x",
    "tolfun": "tol_fun", "tolfunhist": "tol_fun", "tolfunrel": "tol_fun",
    "tolstagnation": "stagnation", "tolxstagnation": "stagnation",
    "tolflatfitness": "stagnation", "equalfunvalues": "stagnation",
    "maxfevals": "budget", "maxiter": "budget",
    "tolfacupx": "diverged",
    "tolconditioncov": "numerical", "conditioncov": "numerical",
    "noeffectaxis": "numerical", "noeffectcoord": "numerical",
}


def _stop_reason(stop_dict) -> str:
    """Map pycma's stop dictionary onto `NumpyCMAES`'s vocabulary.

    Both implementations must report the same reasons or the observation vector
    is not comparable across backends, and a contract test that passes on one
    says nothing about the other.
    """
    for key in stop_dict:
        alias = _STOP_ALIASES.get(str(key).lower())
        if alias:
            return alias
    return ",".join(str(k) for k in stop_dict) if stop_dict else "budget"


class PyCMAAdapter(LocalOptimizer):
    """Production path: `pycma` behind the same interface as `NumpyCMAES`.

    Four things this adapter has to do that a naive `cma.fmin` wrapper does not.
    All four were found by running it for the first time against the contract
    suites (2026-09-12); before that it silently degraded the algorithm.

      * **Inject a full C0.**  pycma exposes no option for a full covariance --
        `CMA_stds` and `CMA_teststds` are per-coordinate factors only -- so C0
        is written onto the sampler and the eigendecomposition forced.  Without
        this, C8 `retained` (the REF default) and `ues_population_empirical`
        are silently no-ops and the run is identical to `identity`.

      * **Return the whole `LocalResult`.**  `final_C` is what carries C8
        `retained` to the next segment; `log_cond_C` is `d_log_condition`, the
        strongest function-discriminating feature in the observation vector
        (docs/04); `generations` is `d_generations_used`.  Returning None/0 for
        these leaves the controller blind on the production path.

      * **Terminate scale-invariantly.**  pycma's `tolfun` is ABSOLUTE, so
        f -> 1000*f changes the trajectory and breaks invariance contract test 1,
        which must hold exactly.  `tolfunrel` measures the same quantity against
        the first generation's fitness spread -- the comparison-based unit
        `NumpyCMAES` already uses -- so the two backends stop on the same rule.

      * **Implement C9 `on_convergence`.**  Converging with budget left is the
        common case, and what happens next is a controller-owned decision.
    """

    def run(self, objective, x0, **kw) -> LocalResult:
        """See `run_g`.  2026-11-19 (X5): without a checkpointer the generator never
        yields and this returns exactly what `run` returned before."""
        from uescmaes_rl.inrun import drain
        return drain(self.run_g(objective, x0, **kw))

    def run_g(self, objective, x0, *, sigma0, budget, params: CMAParams, rng,
              c0=None, next_starts=None, ck=None):
        import cma  # deferred: the package is optional for the numpy-only path

        d = int(np.asarray(x0).size)
        budget = int(budget)
        lam = max(4, int(round(params.lambda_mult * (4.0 + 3.0 * math.log(d)))))
        if budget < lam:
            return LocalResult(np.array(x0, dtype=float), float("inf"), 0,
                               True, "budget_too_small", 0, float(sigma0), None,
                               generations=0, sigma0=float(sigma0))

        starts = list(next_starts or [])
        x_start = np.array(x0, dtype=float)
        best_x = np.array(x0, dtype=float)
        best_f = float("inf")
        used = 0
        gens = 0
        restarts = 0
        es = None
        reason = "budget"

        while True:
            opts = {
                "popsize": lam,
                "CMA_mu": max(1, int(params.mu_ratio * lam)),
                "maxfevals": budget - used,
                "verbose": -9, "verb_log": 0, "verb_disp": 0,
                # TolX relative to sigma0, TolFun relative to the first
                # generation's spread.  The absolute forms are scale leaks.
                "tolx": params.tol_x_rel * float(sigma0),
                "tolfun": 0.0,
                "tolfunhist": 0.0,
                "tolfunrel": params.tol_fun,
                # pycma's tolxstagnation threshold is an ABSOLUTE movement of the
                # mean, so it must be expressed in units of sigma0 or the
                # domain-rescaling contract (test 2) leaks through it.
                "tolxstagnation": [1e-9 * float(sigma0), 20, 0.1],
                # NO silent rescaling.  By default pycma moves conditioning out of
                # the sampler once cond(C) >= 1e12 (into es.gp) or a diagonal
                # ratio >= 1e8 (into es.sigma_vec).  Three consequences, all
                # measured 2026-09-22: (1) with a retained C0 already past 1e12,
                # the FIRST ask() calls it before mean_old exists and raises
                # AttributeError (BBOB f8 d=2 seed 900001, cma 4.4.4 and 4.5.0);
                # (2) after a mid-run rescale, es.sm.C -- what we read back as
                # final_C and log_cond_C -- is no longer the search covariance, so
                # C8 `retained` hands on the wrong shape and d_log_condition reads
                # low; (3) NumpyCMAES has no such mechanism, so the M8 backend
                # comparison would differ for a reason that is not the backend.
                # Off, pycma stops at cond(C) > 1e14 instead (`tolconditioncov`,
                # the Auger-Hansen ConditionCov rule) -- exactly NumpyCMAES's
                # `tol_condition_cov`.  REF never triggered it: 0 of 960 CMA-ES
                # runs on the eight most ill-conditioned functions at d=20.
                "conditioncov_alleviate": False,
                "seed": int(rng.integers(1, 2 ** 31 - 1)),
            }
            es = cma.CMAEvolutionStrategy(list(x_start), float(sigma0), opts)

            if c0 is not None:
                C = np.array(c0, dtype=float)
                C = 0.5 * (C + C.T)
                es.sm.C = C
                es.sm._decompose_C()      # no public setter; B and D must follow C

            if ck is not None:  # X5 in-run tolerance knob: scales the stopping tolerances
                base_tol = (opts["tolx"], opts["tolfunrel"], opts["tolxstagnation"][0])
                ck.set_tolerances(es, base_tol)

            while used + lam <= budget and not es.stop():
                X = es.ask()
                f = np.asarray(objective(np.asarray(X)), dtype=float).ravel()
                es.tell(X, list(f))
                used += len(X)
                gens += 1
                i = int(np.argmin(f))
                if f[i] < best_f:
                    best_f = float(f[i])
                    best_x = np.asarray(X[i], dtype=float).copy()
                if ck is not None and ck.due():  # X5: in-run checkpoint (CMA-ES phase)
                    try:
                        lc = float(math.log10(float(es.sm.condition_number)))
                    except (ValueError, OverflowError, ZeroDivisionError):
                        lc = 0.0
                    a = yield from ck.checkpoint("cma", {
                        "log_sigma_ratio": math.log10(max(float(es.sigma), 1e-300)
                                                      / max(float(sigma0), 1e-300)),
                        "log_cond": lc, "generations": gens,
                        "cma_used_frac": used / max(1, budget)})
                    if a.get("kick", 0.0) != 0.0:
                        es.sigma *= 2.0 ** float(a["kick"])
                    ck.set_tolerances(es, base_tol)

            stop = es.stop()
            reason = _stop_reason(stop) if stop else "budget"

            if not stop or budget - used < lam:
                break

            # C9: converged with budget left.
            if params.on_convergence == "restart_next_leader" and starts:
                x_start = np.asarray(starts.pop(0), dtype=float)
                restarts += 1
                continue
            if params.on_convergence == "restart_perturbed":
                x_start = best_x + rng.normal(size=d) * float(sigma0)
                restarts += 1
                continue
            break   # return_budget, or restart_next_leader with no leaders left

        final_C = np.array(es.sm.covariance_matrix, dtype=float)
        final_C = 0.5 * (final_C + final_C.T)
        try:
            log_cond = float(math.log10(float(es.sm.condition_number)))
        except (ValueError, OverflowError, ZeroDivisionError):
            log_cond = 0.0

        return LocalResult(best_x, best_f, used,
                           stopped_early=(reason != "budget"),
                           stop_reason=reason, restarts=restarts,
                           final_sigma=float(es.sigma), final_C=final_C,
                           generations=gens, sigma0=float(sigma0),
                           log_cond_C=log_cond)


def default_local_optimizer() -> LocalOptimizer:
    """The campaign's CMA-ES.  RULED 2026-09-13: `pycma`, not `NumpyCMAES`.

    `NumpyCMAES` exists because the sandbox that built Phase A had no PyPI
    access.  That reason is gone, and the two are not interchangeable: on the
    d = 30 ellipsoid with `c0_source = retained`, `PyCMAAdapter` reaches 5.9e-13
    where `NumpyCMAES` reaches 1.6e+02 -- about fourteen orders of magnitude, and
    `NumpyCMAES` is insensitive to `tol_fun` there, so the cause is elsewhere
    (docs/06 §3b).  A campaign run on `NumpyCMAES` cannot see the conditioning
    effect that motivates the whole adaptive-segment hypothesis.

    `NumpyCMAES` keeps two jobs: the second implementation of the seam, which is
    what makes the seam testable, and the fallback where `cma` is unavailable.
    Results from the two backends are NOT comparable and the provenance record
    must say which one ran.
    """
    try:
        import cma  # noqa: F401
    except ImportError:
        import warnings
        warnings.warn(
            "pycma is not installed, falling back to NumpyCMAES. These backends "
            "are NOT interchangeable (docs/06 §3b): on ill-conditioned problems "
            "NumpyCMAES is orders of magnitude behind. Install with "
            "`pip install -e '.[cma]'` before running anything you intend to "
            "report.", RuntimeWarning, stacklevel=2)
        return NumpyCMAES()
    return PyCMAAdapter()

