"""One UES -> CMA-ES segment.  Simplified to the restart design (2026-09-11).

WHAT THIS IS NOW
    UES explores for phi of the segment budget.  CMA-ES then runs ONCE, from the
    single best solution UES found, with the rest.  That is the whole segment.

WHY IT IS ONLY THIS
    Antonio's ruling, and the reasoning is the algorithm's core: the segment goes
    DEEP -- UES locates an attraction basin, CMA-ES converges inside it -- and
    the RESTART, not a second local run, is what escapes.  Because the restart
    lands near the previous optimum, the depth-first character continues across
    segments.  The structure is Iterated Local Search: perturb, locally optimise,
    accept or reject.  With a controller varying the segment's parameters it
    becomes ILS crossed with Variable Neighbourhood Search, since what changes
    between rounds is the search's scale rather than a combinatorial
    neighbourhood.

REMOVED, deliberately (all were confounded with each other and unmeasurable
alone at these budgets):
    H2 exploitation_cadence -- always end-of-segment
    H3 local_sol            -- always 1
    H4 leader_selection     -- always the UES best.  All leaders have done a
                               similar amount of unbiased exploration, so none
                               carries information about which basin is better;
                               the best is as good a guess as any, and better
                               than most.
    H5 local_fes_fraction   -- there is no reason to truncate a local search,
                               least of all right after exploration finished
    H6 follower_isolation, H7 writeback, H8 ues_clock -- meaningless with one run
    C9 on_convergence       -- collapses to `return_budget`; there is no next
                               leader to restart from

    MP-EEH is parked as a separate project.  The `on_merge` hook stays in
    `ues.py`, unused: keep the seam, not the layer.

CMA-ES KEEPS ITS CONVERGENCE CRITERIA.  Stopping early is correct behaviour, and
the unspent evaluations return to the GLOBAL budget -- never to UES, and never
silently into the next segment's exploitation share.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field, asdict

import numpy as np

from uescmaes_rl.ues import UESParams, _run_ues_g, min_ues_budget, run_ues
from uescmaes_rl.cmaes import (CMAParams, LocalOptimizer, NumpyCMAES, PyCMAAdapter,
                               covariance_from_population, default_local_optimizer)


@dataclass(frozen=True)
class HybridParams:
    """All that survives of the H layer."""

    fe_fraction_ues: float = 0.6     # H1, [0, 1] INCLUSIVE; endpoints are mode switches

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class SegmentResult:
    best_x: np.ndarray
    best_f: float
    leaders: np.ndarray
    leader_f: np.ndarray

    evaluations_used: int
    evaluations_allocated: int
    evaluations_returned: int
    ues_used: int
    cma_used: int
    ues_allocated: int
    cma_allocated: int

    merges: int
    ues_iterations: int
    population_size: int
    ues_layer_live: bool
    cma_layer_live: bool

    ues_best_f: float
    cma_improved: bool
    retained_C: np.ndarray | None

    observation: dict = field(default_factory=dict)
    corrections: list = field(default_factory=list)


class _Pool:
    def __init__(self, cap):
        self.cap, self.used = int(cap), 0

    @property
    def remaining(self):
        return self.cap - self.used


def run_segment(objective, **kw) -> "SegmentResult":
    """One segment (see `_run_segment_g`).  2026-11-19 (X5): the body became a generator
    so in-run checkpoints can reach the controller; without a checkpointer it never
    yields and this returns exactly what run_segment returned before."""
    from uescmaes_rl.inrun import drain
    return drain(_run_segment_g(objective, **kw))


def _run_segment_g(objective, *, ck=None, dimension: int, bound: float, budget: int,
                ues_params: UESParams | None = None,
                hybrid_params: HybridParams | None = None,
                cma_params: CMAParams | None = None,
                local_optimizer: LocalOptimizer | None = None,
                start_point: np.ndarray | None = None,
                retained_C: np.ndarray | None = None,
                rng: np.random.Generator | None = None,
                min_iterations: int = 20) -> SegmentResult:
    up = ues_params or UESParams()
    hp = hybrid_params or HybridParams()
    cp = cma_params or CMAParams()
    opt = local_optimizer or default_local_optimizer()
    rng = rng or np.random.default_rng()
    d, B = int(dimension), int(budget)
    sigma0 = (2.0 * float(bound)) / max(1e-9, cp.sigma0_k)
    corrections: list[str] = []

    phi = float(np.clip(hp.fe_fraction_ues, 0.0, 1.0))
    ues_alloc = int(round(phi * B))
    # INFEASIBLE ALLOCATION -> pure CMA-ES (found 2026-10-01, Stage 2).  The
    # controller sets phi anywhere in [0, 1] and a segment can be as small as
    # 200 FE, so phi a hair above zero rounds to ues_alloc = 1: too few to
    # evaluate even UES's smallest leader population, and `run_ues` raised.
    # Static arms never come near it; a learning policy pushing phi toward zero
    # crashed both Stage 2 training runs, deterministically on every resume.
    # Projected to phi = 0, the nearest action that means anything (a UES run
    # of two random points does not), and recorded.  Allocations UES CAN run
    # are untouched, so every episode that completed before this fix replays
    # bit-identically after it.
    if 0 < ues_alloc < min_ues_budget(up):
        ues_alloc = 0
        corrections.append("ues_allocation_below_minimum_moved_to_cma")
    cma_alloc = B - ues_alloc
    ues_live, cma_live = ues_alloc > 0, cma_alloc > 0

    counted = _Pool(B)

    def wrapped(X):
        X = np.atleast_2d(X)
        counted.used += X.shape[0]
        f = np.asarray(objective(X), dtype=float).ravel()
        if ck is not None:
            ck.observe(f)
        return f

    # ------------------------------------------------------------- exploration
    if ues_live:
        r = yield from _run_ues_g(wrapped, ck=ck, dimension=d, bound=bound, budget=ues_alloc,
                                  params=up, start_point=start_point, rng=rng,
                                  min_iterations=min_iterations)
        leaders, leader_f = r.leaders, r.leader_f
        ues_used, ues_best_f = r.evaluations_used, r.best_f
        best_x, best_f = r.best_x.copy(), r.best_f
        obs = r.observation()
        corrections += r.corrections
        n_pop, iters, merges = r.population_size, r.iterations, r.merges
    else:
        base = (np.asarray(start_point, dtype=float).reshape(d)
                if start_point is not None else rng.uniform(-bound, bound, size=d))
        leaders = base[None, :].copy()
        leader_f = wrapped(leaders).copy()
        ues_used, ues_best_f = int(counted.used), float(leader_f[0])
        best_x, best_f = base.copy(), float(leader_f[0])
        obs = {"ues_budget": 0, "c_max": 0.0, "iterations": 0, "leader_spread": 0.0,
               "leader_mean_distance": 0.0, "follower_update_rate": 0.0,
               "terminal_threshold_frac": 0.0, "leader_turnover": 0.0}
        n_pop, iters, merges = 0, 0, 0

    # ------------------------------------------------------------ exploitation
    cma_used = 0
    cma_res = None
    if cma_live:
        if cp.c0_source == "identity":
            c0 = None
        elif cp.c0_source == "retained":
            c0 = retained_C
        elif cp.c0_source == "ues_population_empirical":
            c0 = covariance_from_population(leaders, cp.shrinkage) if len(leaders) > 2 else None
        else:
            raise ValueError(f"unknown c0_source {cp.c0_source!r}")

        before = counted.used
        if ck is None:
            cma_res = opt.run(wrapped, best_x, sigma0=sigma0, budget=cma_alloc,
                              params=cp, rng=rng, c0=c0)
        else:
            if not hasattr(opt, "run_g"):
                raise ValueError("in-run checkpoints need the pycma local optimizer")
            cma_res = yield from opt.run_g(wrapped, best_x, sigma0=sigma0, budget=cma_alloc,
                                           params=cp, rng=rng, c0=c0, ck=ck)
        cma_used = counted.used - before
        if cma_res.best_f < best_f:
            best_f, best_x = float(cma_res.best_f), cma_res.best_x.copy()

    obs = dict(obs)
    obs.update({
        "phi_executed": (ues_used / counted.used) if counted.used else 0.0,
        "log_sigma_ratio": (math.log10(max(cma_res.final_sigma, 1e-300) /
                                       max(cma_res.sigma0, 1e-300)) if cma_res else 0.0),
        "log_cond_C": (cma_res.log_cond_C if cma_res else 0.0),
        "generations_frac": ((cma_used / max(1, cma_alloc)) if cma_res else 0.0),
        # Early convergence with budget left is a cheap, strong signal that the
        # basin was easy; it costs nothing now that the remainder goes back.
        "cma_returned_frac": (((cma_alloc - cma_used) / max(1, cma_alloc))
                              if cma_live else 0.0),
    })

    return SegmentResult(
        best_x=best_x, best_f=float(best_f), leaders=np.asarray(leaders),
        leader_f=np.asarray(leader_f),
        evaluations_used=int(counted.used), evaluations_allocated=B,
        evaluations_returned=B - int(counted.used),
        ues_used=int(ues_used), cma_used=int(cma_used),
        ues_allocated=ues_alloc, cma_allocated=cma_alloc,
        merges=merges, ues_iterations=iters, population_size=n_pop,
        ues_layer_live=ues_live, cma_layer_live=cma_live,
        ues_best_f=float(ues_best_f),
        cma_improved=bool(cma_res is not None and cma_res.best_f < ues_best_f),
        retained_C=(cma_res.final_C if cma_res else None),
        observation=obs, corrections=corrections)

