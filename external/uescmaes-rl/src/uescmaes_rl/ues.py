"""Unbiased Exploratory Search — corrected and parameterised.

This is the exploration half of the UES-CMA-ES hybrid, rewritten from the
published algorithm (Bolufe-Rohler & Tamayo-Vera, CEC 2021; Bolufe-Rohler &
Chen, CEC 2020) with the Phase-0 rulings applied.

WHAT CHANGED FROM THE PUBLISHED / REFERENCE VERSION, AND WHY
------------------------------------------------------------
1.  Orthogonalisation.  The reference implementation subtracted the SCALAR
    (g . dir) from every coordinate of g instead of the VECTOR (g . dir) * dir.
    That removes a component along (1,...,1) rather than along dir, so the
    "orthogonal" step is neither orthogonal to dir nor rotation-invariant: it
    aligns with the main diagonal at |cos| ~ 0.5 INDEPENDENT of dimension.
    Both are implemented here behind `orth_mode`; `corrected` is the default
    and the algorithm of record.  `published` exists only to reproduce the
    numbers in the papers, and is recorded in provenance.

2.  Threshold schedule.  The published schedule is
        minStep = alpha * D * (remaining_fraction) ** gamma
    floored at an ABSOLUTE 1e-5, which is a scale-invariance leak: the same
    action means different things on differently scaled domains.  Replaced by
    a three-parameter form that makes the floor a knob and relative:
        minStep = D * [a_end + (a_start - a_end) * remaining_fraction ** gamma]
    a_end is a fraction of the DIAMETER, not of a_start, so that a_start and
    a_end are orthogonal actions (raising the initial scale must not silently
    coarsen the final lock).  a_end = 0 recovers the published schedule.

3.  First-iteration centroid.  With the follower slots initialised to zeros,
    iteration 1's centroid is exactly the origin, so every leader's search axis
    is radial.  The published algorithm draws followers uniformly, whose
    centroid is only APPROXIMATELY the box centre -- so this is a small
    difference, not a large one, but it is deterministic where the published
    one is stochastic.  Fixed for free: those slots are never selected on at
    iteration 1 (their fitness is +inf; they only define the centroid), so a
    uniform draw costs ZERO function evaluations.  The residual radial bias is
    exposed as the knob `first_iteration_direction`.

4.  Merge bar.  The reference sets the comparison bar to the followers' quantile
    at merge time and never recomputes it from the new leaders, so the bar is
    never raised.  That produces ~4x more merges than the published rule and
    measured BETTER, so it is kept as the default and exposed as a knob.

5.  Population sizing.  Population size was previously a side effect of an
    observation-logging parameter.  It is now a first-class budget-relative
    action: the controller sets c_rel in [0.05, 1], which is scaled by the
    largest population the budget can sustain at >= min_iterations sweeps.

6.  Restart radius vs threshold scale.  The reference conflated these in one
    `restart_range` parameter, so "restart tightly but explore widely" was
    inexpressible.  They are now separate (`init_radius`, `threshold_scale`).

Everything the controller may set is a field of `UESParams`.  Nothing else in
this module is tunable, by design: a value that is fixed should be fixed
deliberately and visibly.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field, asdict

import numpy as np

_EPS = 1e-12

# The CMA-ES default population formula, reused as the dimension-invariant unit
# for the UES population too.  Antonio's own published settings fit this shape
# with nearly the same multiplier at dimensions 50x apart (c = 20.2 at d=1000,
# c = 23.1 at d=20), which is why the log form is used rather than a linear one.
def cma_default_lambda(d: int) -> float:
    return 4.0 + 3.0 * math.log(d)


# ----------------------------------------------------------------- parameters

@dataclass(frozen=True)
class UESParams:
    """One UES configuration: everything a controller action can set.

    Field names match the knob IDs in actions.py.
    """

    # -- threshold schedule -------------------------------------------------
    alpha_start: float = 0.10        # U1  initial threshold, fraction of diameter
    gamma: float = 2.0               # U2  decay exponent
    alpha_end: float = 0.0           # U13 terminal threshold, fraction of DIAMETER
    step_ratio: float = 2.0          # U7  maxStep / minStep (2.0 = published)

    # -- population ---------------------------------------------------------
    c_rel: float = 0.5               # U3  population as a fraction of budget-afforded max
    leader_follower_ratio: float = 1.0   # U4  |leaders| / |followers|

    # -- sampling -----------------------------------------------------------
    orth_scale: float = 1.0          # U8  orthogonal step scale; 0.0 disables it
    direction_source: str = "follower_centroid"   # U9
    first_iteration_direction: str = "radial"     # U15

    # -- merge --------------------------------------------------------------
    merge_quantile: float = 0.5      # U10 0.5 = the published median rule
    merge_bar_update: str = "static_at_merge"     # U14
    follower_reinit: str = "retain_points"        # U11

    # -- restart geometry (S3/S4, split) ------------------------------------
    init_radius: float = 1.0         # S3  spread of new leaders, fraction of range
    threshold_scale: float = 1.0     # S4  step diameter, fraction of full diagonal

    # -- fixed-but-deliberate ------------------------------------------------
    boundary_policy: str = "clip"    # U12
    orth_mode: str = "corrected"     # provenance-recorded; see module docstring

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class UESResult:
    """Outcome of one UES run, plus the observation features the rulings imply."""

    best_x: np.ndarray
    best_f: float
    leaders: np.ndarray
    leader_f: np.ndarray

    evaluations_used: int
    evaluations_allocated: int
    evaluations_returned: int      # leftover -> GLOBAL pool, never to CMA-ES

    population_size: int           # realised n (followers)
    n_leaders: int
    c_max: float                   # budget-afforded population multiplier ceiling
    c_absolute: float              # the c actually used
    iterations: int                # realised sweep resolution
    merges: int

    min_step_first: float
    min_step_last: float

    leader_spread: float           # std of leader fitness
    leader_mean_distance: float    # mean pairwise distance

    # Block C telemetry.  `follower_update_rate` is the closest online estimate
    # we have of the papers' own successful-exploration / failed-exploration
    # taxonomy: the share of trials that beat the incumbent follower median.
    follower_update_rate: float = 0.0
    terminal_threshold_frac: float = 0.0
    leader_turnover: float = 0.0

    corrections: list = field(default_factory=list)

    def observation(self) -> dict:
        """The four features the Phase-0 rulings require the policy to see."""
        return {
            "ues_budget": self.evaluations_allocated,
            "c_max": self.c_max,
            "iterations": self.iterations,
            "leader_spread": self.leader_spread,
            "leader_mean_distance": self.leader_mean_distance,
            "follower_update_rate": self.follower_update_rate,
            "terminal_threshold_frac": self.terminal_threshold_frac,
            "leader_turnover": self.leader_turnover,
        }


# ------------------------------------------------------------ population size

def budget_afforded_c_max(ues_budget: int, d: int, min_iterations: int = 20) -> float:
    """Largest population multiplier this budget can sustain.

    One UES iteration costs n evaluations, plus n to evaluate the initial
    leaders, so `ues_budget >= n * (min_iterations + 1)`.  With
    n = c * (4 + 3 ln d) that caps c at

        c_max = ues_budget / ((min_iterations + 1) * (4 + 3 ln d))

    This is why the population action is expressed RELATIVE to c_max: on an
    absolute scale most of the range would be infeasible at realistic segment
    budgets and the feasibility layer would clamp almost every action, which is
    a badly specified action space rather than a safety net.
    """
    return ues_budget / ((min_iterations + 1) * cma_default_lambda(d))


def min_ues_budget(params: "UESParams") -> int:
    """The smallest budget `run_ues` can execute at all.

    UES evaluates every leader once before its first iteration, and the
    population projection in `run_ues` stops at two followers, so the floor is
    one evaluation per leader of that smallest population.  Below it the run is
    infeasible, not merely short: `_Counter` raises.  The caller owns the
    budget split, so the caller (`hybrid.run_segment`) must not ask for less.
    Both leader formulas are covered -- `resolve_population` floors and the
    projection rounds -- so this holds for any `leader_follower_ratio`.
    """
    r = float(params.leader_follower_ratio)
    return max(2, int(2 * r), int(round(2 * r)))


def resolve_population(params: UESParams, ues_budget: int, d: int,
                       min_iterations: int = 20) -> tuple[int, int, float, float]:
    """c_rel -> (n_followers, n_leaders, c_absolute, c_max).

    Returns at least 2 of each so the algorithm is always runnable; a budget too
    small for that is a caller error, not something to silently paper over.
    """
    c_max = budget_afforded_c_max(ues_budget, d, min_iterations)
    c_abs = float(np.clip(params.c_rel, 0.0, 1.0)) * c_max
    # FLOOR, not round.  Rounding up at c_rel = 1 can push n * (min_iterations+1)
    # just past the budget and cost a full sweep -- verified: at d=30 with a
    # 6000 FE budget, rounding gave 19 iterations instead of the required 20.
    n_followers = max(2, int(c_abs * cma_default_lambda(d)))
    n_leaders = max(2, int(n_followers * params.leader_follower_ratio))
    return n_followers, n_leaders, c_abs, c_max


# ----------------------------------------------------------------- internals

def _row_normalise(v: np.ndarray) -> np.ndarray:
    return v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), _EPS)


def _orthogonal_component(g: np.ndarray, direction: np.ndarray, mode: str) -> np.ndarray:
    """Component of g orthogonal to `direction`, per row.

    `corrected`  -- true Gram-Schmidt: g - (g.dir) dir.
    `published`  -- the defect: subtracts the SCALAR (g.dir) from every
                    coordinate, i.e. g - (g.dir) * ones.  Kept bit-for-bit so
                    the published results can be reproduced on demand.
    """
    proj = np.sum(g * direction, axis=1, keepdims=True)
    if mode == "corrected":
        return _row_normalise(g - proj * direction)
    if mode == "published":
        return _row_normalise(g - proj)          # broadcast scalar over all coords
    raise ValueError(f"unknown orth_mode {mode!r}")


def _threshold(params: UESParams, remaining_fraction: float, diameter: float) -> float:
    """Three-parameter schedule.  alpha_end is a fraction of the DIAMETER."""
    f = float(np.clip(remaining_fraction, 0.0, 1.0))
    span = params.alpha_start - params.alpha_end
    return diameter * (params.alpha_end + span * (f ** params.gamma))


def _apply_bounds(x: np.ndarray, lo: float, hi: float, policy: str,
                  rng: np.random.Generator) -> np.ndarray:
    if policy == "clip":
        return np.clip(x, lo, hi)
    if policy == "reflect":
        span = hi - lo
        y = (x - lo) % (2.0 * span)
        y = np.where(y > span, 2.0 * span - y, y)
        return lo + y
    if policy == "resample":
        bad = (x < lo) | (x > hi)
        if bad.any():
            x = x.copy()
            x[bad] = rng.uniform(lo, hi, size=int(bad.sum()))
        return x
    raise ValueError(f"unknown boundary_policy {policy!r}")


class _Counter:
    """Vectorised objective wrapper that counts evaluations."""

    def __init__(self, fn, cap: int):
        self.fn = fn
        self.cap = cap
        self.used = 0

    def __call__(self, X: np.ndarray) -> np.ndarray:
        X = np.atleast_2d(np.asarray(X, dtype=np.float64))
        if self.used + X.shape[0] > self.cap:
            raise RuntimeError("UES tried to exceed its allocated budget")
        self.used += X.shape[0]
        return np.asarray(self.fn(X), dtype=np.float64).ravel()

    @property
    def remaining(self) -> int:
        return self.cap - self.used


# --------------------------------------------------------------------- driver

def run_ues(objective, **kw) -> "UESResult":
    """Run UES (see `_run_ues_g`).  2026-11-19 (campaign 3, in-run knobs): the body became the
    generator `_run_ues_g` so a controller can act at in-run checkpoints; without a
    checkpointer it never yields and this wrapper returns exactly what run_ues returned."""
    from uescmaes_rl.inrun import drain
    return drain(_run_ues_g(objective, **kw))


def _run_ues_g(objective,
            *,
            ck=None,
            dimension: int,
            bound: float,
            budget: int,
            params: UESParams | None = None,
            start_point: np.ndarray | None = None,
            rng: np.random.Generator | None = None,
            min_iterations: int = 20,
            on_merge=None,
            clock_budget: int | None = None,
            external_used_fn=None) -> UESResult:
    """Run UES for at most `budget` evaluations of ITS OWN.

    `objective` takes an (m, d) array and returns (m,) fitness values.

    Leftover evaluations (from a fractional iteration count) are REPORTED, not
    spent: they return to the caller's global pool.  Spilling them into the
    exploitation phase of the same segment would silently change the executed
    fe_fraction_ues, which is the most important dial in the hybrid.

    INTERRUPTION (H2).  `on_merge(leaders, leader_f, rng) -> (leaders, leader_f)`
    is called at every merge point.  This is the whole mechanism by which the
    exploitation cadence becomes the HYBRID's concern rather than UES's: with no
    callback UES is the published standalone algorithm, and with a callback that
    runs CMA-ES on some leaders it is MP-EEH.  UES itself does not know which.

    THRESHOLD CLOCK (H8).  By default the clock runs on UES's own budget, so
    exploitation evaluations do not advance it (`pauses`).  Passing
    `clock_budget` (the whole segment) together with `external_used_fn` (a
    callable returning exploitation evaluations spent so far) makes the clock
    advance during exploitation instead.
    """
    p = params or UESParams()
    rng = rng or np.random.default_rng()
    d = int(dimension)
    lo, hi = -float(bound), float(bound)
    rng_range = hi - lo

    corrections: list[str] = []

    n_fol, n_lead, c_abs, c_max = resolve_population(p, budget, d, min_iterations)
    # A budget too small for the requested population is projected down rather
    # than failing: the controller sees the correction in the trace.
    while n_fol > 2 and budget < n_lead * (min_iterations + 1):
        n_fol = max(2, n_fol // 2)
        n_lead = max(2, int(round(n_fol * p.leader_follower_ratio)))
        corrections.append("population_reduced_for_min_iterations")

    counter = _Counter(objective, budget)

    # ---- geometry: init radius (S3) and threshold scale (S4) are independent
    full_diagonal = math.sqrt(d) * rng_range
    step_diameter = full_diagonal * float(np.clip(p.threshold_scale, _EPS, 1.0))

    if start_point is None:
        leaders = rng.uniform(lo, hi, size=(n_lead, d))
    else:
        s = np.asarray(start_point, dtype=np.float64).reshape(d)
        radius = float(np.clip(p.init_radius, 0.0, 1.0)) * rng_range * 0.5
        leaders = s + rng.uniform(-radius, radius, size=(n_lead, d))
        leaders = _apply_bounds(leaders, lo, hi, p.boundary_policy, rng)

    leader_f = counter(leaders)

    # ---- follower slots.
    # Positions are drawn uniformly rather than zeroed.  At iteration 1 these
    # slots are never selected on -- their fitness is +inf and they serve only
    # to define the centroid -- so this costs ZERO evaluations and matches the
    # published algorithm instead of putting the first centroid exactly at the
    # origin.  See module docstring note 3.
    pool = n_fol + n_lead
    population = rng.uniform(lo, hi, size=(pool, d))
    population_f = np.full(pool, np.inf)

    bar = float(np.quantile(leader_f, p.merge_quantile))

    merges = 0
    iteration = 0
    follower_updates = 0
    trials_total = 0
    leader_replacements = 0
    min_step_first = min_step_last = float("nan")

    while counter.remaining >= n_lead:
        # -- merge test ------------------------------------------------------
        finite = np.isfinite(population_f)
        if finite.any():
            follower_bar = float(np.quantile(population_f[finite], p.merge_quantile))
            if follower_bar < bar:
                merged = np.vstack((population[finite], leaders))
                merged_f = np.concatenate((population_f[finite], leader_f))
                keep = np.argsort(merged_f)[:n_lead]
                leader_replacements += int(np.sum(keep >= finite.sum()) == 0) * 0 + \
                    int(np.sum(keep < finite.sum()))
                leaders, leader_f = merged[keep].copy(), merged_f[keep].copy()
                merges += 1

                if p.merge_bar_update == "static_at_merge":
                    # The bar is set from the FOLLOWERS and never raised to the
                    # new (better) leaders.  Deviates from both papers; measured
                    # better; kept as default and exposed as U14.
                    bar = follower_bar
                elif p.merge_bar_update == "recompute_from_leaders":
                    bar = float(np.quantile(leader_f, p.merge_quantile))
                else:
                    raise ValueError(f"unknown merge_bar_update {p.merge_bar_update!r}")

                if p.follower_reinit == "uniform_box":
                    population = rng.uniform(lo, hi, size=(pool, d))
                elif p.follower_reinit != "retain_points":
                    raise ValueError(f"unknown follower_reinit {p.follower_reinit!r}")
                population_f = np.full(pool, np.inf)

                # H2: the exploitation hook.  UES does not know what happens
                # here; it only knows the leaders may come back improved.
                if on_merge is not None:
                    leaders, leader_f = on_merge(leaders, leader_f, rng)

        # -- threshold -------------------------------------------------------
        if clock_budget is None:
            remaining_fraction = counter.remaining / budget
        else:
            ext = external_used_fn() if external_used_fn is not None else 0
            remaining_fraction = (clock_budget - counter.used - ext) / clock_budget
        min_step = _threshold(p, remaining_fraction, step_diameter)
        if ck is not None:  # X5 in-run threshold knob: a multiplier on the schedule
            min_step = min_step * ck.thr_mult
        max_step = p.step_ratio * min_step
        if iteration == 0:
            min_step_first = min_step
        min_step_last = min_step

        # -- direction -------------------------------------------------------
        order = np.argsort(population_f)
        followers = population[order[:n_fol]]

        if iteration == 0 and p.first_iteration_direction != "radial":
            if p.first_iteration_direction == "isotropic":
                direction = _row_normalise(rng.normal(size=(n_lead, d)))
            elif p.first_iteration_direction == "leader_centroid_excl_self":
                total = leaders.sum(axis=0, keepdims=True)
                excl = (total - leaders) / max(1, n_lead - 1)
                direction = _row_normalise(excl - leaders)
            else:
                raise ValueError(
                    f"unknown first_iteration_direction {p.first_iteration_direction!r}")
        else:
            if p.direction_source == "follower_centroid":
                target = followers.mean(axis=0, keepdims=True)
            elif p.direction_source == "best_k_centroid":
                k = max(1, n_fol // 4)
                target = population[order[:k]].mean(axis=0, keepdims=True)
            elif p.direction_source == "random_follower":
                pick = rng.integers(0, n_fol, size=n_lead)
                target = followers[pick]
            else:
                raise ValueError(f"unknown direction_source {p.direction_source!r}")
            direction = _row_normalise(np.broadcast_to(target, (n_lead, d)) - leaders)

        # -- two-step move ---------------------------------------------------
        forward = rng.uniform(-max_step, max_step, size=n_lead)
        step = forward[:, None] * direction

        if p.orth_scale > 0.0:
            g = _row_normalise(rng.normal(size=(n_lead, d)))
            orth = _orthogonal_component(g, direction, p.orth_mode)
            # min/max orthogonal magnitudes keep the trial inside the
            # [minStep, maxStep] annulus around its parent.
            lo_o = np.sqrt(np.maximum(min_step ** 2 - forward ** 2, 0.0))
            hi_o = np.sqrt(np.maximum(max_step ** 2 - forward ** 2, 0.0))
            scale = rng.uniform(lo_o, hi_o) * p.orth_scale
            step = step + scale[:, None] * orth

        trials = _apply_bounds(leaders + step, lo, hi, p.boundary_policy, rng)
        trial_f = counter(trials)

        # followers <- bestSolutions(followers, trials), in place: the worst
        # n_lead slots are the write targets.
        # Share of trials that beat the incumbent LEADER median -- the online
        # proxy for "successful exploration" in the papers' taxonomy.
        #
        # Measured against the leaders, not the followers: under the default
        # `static_at_merge` bar a merge fires on ~40 of 41 iterations, which
        # refills the follower fitnesses with +inf, so a follower-referenced
        # metric reads exactly 0.0 for the whole run.  The leader median is
        # always finite, persistent, and a better question anyway -- "did this
        # trial beat the incumbent elite?"
        follower_updates += int(np.sum(trial_f < float(np.median(leader_f))))
        trials_total += trial_f.size

        write = order[n_fol:]
        population[write] = trials
        population_f[write] = trial_f
        iteration += 1
        if ck is not None and ck.due():  # X5: in-run checkpoint (UES phase)
            yield from ck.checkpoint("ues", {
                "thr_frac": (min_step / step_diameter) if step_diameter > 0 else 0.0,
                "ues_remaining": float(remaining_fraction),
                "follower_updates": follower_updates, "trials": trials_total,
                "merges": merges, "iterations": iteration})

    # -- final merge so the reported best includes the last generation --------
    finite = np.isfinite(population_f)
    if finite.any():
        merged = np.vstack((population[finite], leaders))
        merged_f = np.concatenate((population_f[finite], leader_f))
        keep = np.argsort(merged_f)[:n_lead]
        leaders, leader_f = merged[keep].copy(), merged_f[keep].copy()

    best = int(np.argmin(leader_f))
    # Mean pairwise leader distance -- an H4 observation feature, computed every
    # segment, so it must not be O(n^2 d).  A subsample of 64 leaders estimates
    # it to well within the noise of the quantity itself; the full computation
    # at n = 1714, d = 30 allocates ~700 MB and dominates the run.
    if n_lead > 1:
        cap = min(n_lead, 64)
        idx = rng.choice(n_lead, size=cap, replace=False) if n_lead > cap else np.arange(n_lead)
        sub = leaders[idx]
        dists = np.linalg.norm(sub[:, None, :] - sub[None, :, :], axis=2)
        mean_dist = float(dists[np.triu_indices(cap, k=1)].mean())
    else:
        mean_dist = 0.0

    return UESResult(
        best_x=leaders[best].copy(),
        best_f=float(leader_f[best]),
        leaders=leaders,
        leader_f=leader_f,
        evaluations_used=counter.used,
        evaluations_allocated=budget,
        evaluations_returned=counter.remaining,
        population_size=n_fol,
        n_leaders=n_lead,
        c_max=c_max,
        c_absolute=c_abs,
        iterations=iteration,
        merges=merges,
        min_step_first=min_step_first,
        min_step_last=min_step_last,
        leader_spread=float(np.std(leader_f)),
        leader_mean_distance=mean_dist,
        follower_update_rate=(follower_updates / trials_total) if trials_total else 0.0,
        terminal_threshold_frac=(min_step_last / step_diameter) if step_diameter > 0 else 0.0,
        leader_turnover=(leader_replacements / max(1, merges * n_lead)) if merges else 0.0,
        corrections=corrections,
    )

