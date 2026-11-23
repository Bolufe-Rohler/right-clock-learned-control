"""The observation vector: six blocks, every feature invariance-tested.

THE DISCIPLINE
    Every feature must survive three tests, which `verify_obs.py` runs:
      1. rescale f by 1000       -> the number must not change
      2. rescale the domain by 1000 -> the number must not change
      3. double d                -> the vector's LENGTH and NAMES must not change
    Algorithm-specific is fine and expected (the contract only excludes
    objective-function and dimension specificity).  Nothing here may touch
    f(x*), function identity, or analytic structure.

    Tests 1 and 2 are exact, not approximate: UES and CMA-ES are both
    comparison-based, so rescaling f leaves the trajectory identical and every
    observation must be bit-for-bit the same.  Any feature that moves is a leak.

THE SCALE UNIT
    We cannot use f(x*), so scale-free progress features need some unit.  The
    INITIAL SEGMENT provides it: s0 = IQR of the fitnesses it evaluated.  This
    is a second reason the initial segment's size is fixed for the whole
    campaign -- if it varied, the unit itself would move.

BLOCK NAMES matter: ablation studies zero a whole block, so every feature is
prefixed a_ b_ c_ d_ e_ f_ and `block_of()` recovers the grouping.
"""

from __future__ import annotations

import math
from collections import OrderedDict

import numpy as np

_EPS = 1e-12


def _knob_table() -> dict:
    """name -> Knob, imported lazily: `actions` imports `restart`, which imports
    this module, so a top-level import would be circular."""
    global _KNOBS
    if _KNOBS is None:
        from uescmaes_rl.actions import CONTINUOUS
        _KNOBS = {k.name: k for k in CONTINUOUS}
    return _KNOBS


_KNOBS = None


OBSERVATION_MODES = ("state",)


def controller_input(window, observation, state, mode="state"):
    """What the network sees: the full observation window.  Shared by training
    and evaluation, so a checkpoint is always run on the inputs it was trained
    on.  Only the "state" mode exists in this copy."""
    if mode != "state":
        raise ValueError(f"unknown observation mode {mode!r}")
    return np.asarray(window, dtype=float)


def squash(x: float) -> float:
    """Bounded, sign-preserving, monotone.  Keeps unbounded ratios in [-1, 1]."""
    if not np.isfinite(x):
        return 0.0
    return float(x / (1.0 + abs(x)))


def safe_log10(x: float, floor: float = 1e-12) -> float:
    return float(math.log10(max(abs(x), floor)))


def dispersion_shape(values: np.ndarray) -> float:
    """A scale-free dispersion statistic: (q75-q25) / (q90-q10).

    Ratios of quantile spreads are invariant to both scale AND location, which
    an IQR or a coefficient of variation is not -- CV divides by the mean, and
    the mean of a fitness array is neither sign-stable nor meaningful when the
    optimum is unknown.  This is a shape measure: ~0.5 for a Gaussian, lower for
    heavy tails, higher for a compact core.
    """
    v = np.asarray(values, dtype=float)
    v = v[np.isfinite(v)]
    if v.size < 4:
        return 0.0
    q10, q25, q75, q90 = np.percentile(v, [10, 25, 75, 90])
    denom = q90 - q10
    return float((q75 - q25) / denom) if denom > _EPS else 0.0


class EpisodeState:
    """Everything the observation builder needs that outlives one segment."""

    def __init__(self, total_budget: int, dimension: int, diagonal: float,
                 window: int = 3):
        self.total_budget = int(total_budget)
        self.d = int(dimension)
        self.diagonal = float(diagonal)
        self.window = int(window)

        self.scale_unit = 1.0          # s0, set by the initial segment
        self.segments = 0
        self.used = 0
        self.incumbent_f = math.inf
        self.incumbent_x = None
        self.segments_since_improvement = 0
        self.improved_flags: list[int] = []
        self.gains: list[float] = []    # per-segment gain, in units of s0
        self.history: list[OrderedDict] = []
        self.expected_segments = 20     # for normalising the segment counter

    def set_scale_unit_from(self, fitnesses) -> None:
        s = dispersion_raw(fitnesses)
        self.scale_unit = s if s > _EPS else 1.0


def dispersion_raw(values) -> float:
    v = np.asarray(list(values), dtype=float)
    v = v[np.isfinite(v)]
    if v.size < 2:
        return 0.0
    q25, q75 = np.percentile(v, [25, 75])
    return float(q75 - q25)


# --------------------------------------------------------------------- blocks

def build_observation(state: EpisodeState, seg, *, action=None,
                      restart_distance: float = 0.0,
                      accepted: bool = True) -> OrderedDict:
    """One segment's observation.  `seg` is a SegmentResult."""
    o: OrderedDict[str, float] = OrderedDict()
    s0 = max(state.scale_unit, _EPS)
    remaining = max(0, state.total_budget - state.used)

    # -- A: budget state -----------------------------------------------------
    # Load-bearing, not decorative: c_rel is budget-conditioned, so a policy
    # that cannot see its budget cannot interpret its own population action.
    o["a_budget_consumed"] = state.used / max(1, state.total_budget)
    o["a_segments_elapsed"] = min(1.0, state.segments / max(1, state.expected_segments))
    o["a_segment_share_of_remaining"] = (seg.evaluations_allocated /
                                         max(1, remaining + seg.evaluations_allocated))
    o["a_log_evals_per_dim"] = safe_log10(max(1, remaining) / state.d) / 6.0

    # -- B: progress ---------------------------------------------------------
    # Every quantity is a RATIO in units of s0.  Raw fitness never appears.
    gain = (state.incumbent_f - seg.best_f) / s0 if math.isfinite(state.incumbent_f) else 0.0
    o["b_gain_this_segment"] = squash(gain)
    o["b_log_gain"] = squash(safe_log10(1.0 + max(0.0, gain)))
    o["b_improved"] = 1.0 if gain > 0 else 0.0
    o["b_stagnation"] = squash(state.segments_since_improvement / 5.0)
    recent = state.gains[-state.window:] if state.gains else [0.0]
    o["b_gain_window"] = squash(float(np.sum(recent)))
    o["b_improve_rate"] = (float(np.mean(state.improved_flags))
                           if state.improved_flags else 0.0)

    # -- C: what UES saw -----------------------------------------------------
    it = max(1, seg.ues_iterations)
    o["c_iterations"] = squash(it / 20.0)
    # NOT merge count: under the default `static_at_merge` bar a merge fires on
    # ~97% of iterations regardless of function or budget, so merge rate is a
    # constant and carries no signal.  Leader TURNOVER -- the share of leader
    # slots actually displaced by followers -- stays live.
    o["c_leader_turnover"] = min(1.0, seg.observation.get("leader_turnover", 0.0))
    o["c_leader_dispersion"] = dispersion_shape(seg.leader_f)
    o["c_leader_distance"] = min(1.0, seg.observation.get("leader_mean_distance", 0.0)
                                 / max(state.diagonal, _EPS))
    o["c_follower_update_rate"] = min(1.0, seg.observation.get("follower_update_rate", 0.0))
    o["c_terminal_threshold"] = min(1.0, seg.observation.get("terminal_threshold_frac", 0.0))

    # -- D: what CMA-ES saw --------------------------------------------------
    # Confirmed admissible: CMA-ES internals are algorithm-specific, which the
    # contract permits, and dimension-invariant by construction.
    o["d_sigma_contraction"] = squash(seg.observation.get("log_sigma_ratio", 0.0) / 6.0)
    o["d_log_condition"] = squash(seg.observation.get("log_cond_C", 0.0) / 6.0)
    o["d_generations_used"] = min(1.0, seg.observation.get("generations_frac", 0.0))
    # Early convergence is a cheap, strong signal that the basin was easy -- and
    # it is free now that unspent budget returns to the global pool.
    o["d_budget_returned"] = min(1.0, seg.observation.get("cma_returned_frac", 0.0))
    # WAS `d_cma_improved`, a boolean.  Freezing REF at tol_fun = 0 (2026-09-13)
    # killed it: CMA-ES now always improves on the UES best, so the flag reads
    # 1.0 on every segment of every function and the contract suite flagged it as
    # dead.  The live form of the same question is the SIZE of the exploitation
    # half's contribution, in units of s0 -- which is strictly more informative
    # and is what a policy deciding `fe_fraction_ues` actually needs.  Same
    # treatment as `merge_rate` -> `leader_turnover` in increment 3.
    cma_gain = (seg.ues_best_f - seg.best_f) / s0 if math.isfinite(seg.ues_best_f) else 0.0
    o["d_cma_gain"] = squash(max(0.0, cma_gain))

    # -- E: restart geometry -------------------------------------------------
    o["e_restart_distance"] = min(1.0, restart_distance / max(state.diagonal, _EPS))
    o["e_accepted"] = 1.0 if accepted else 0.0
    o["e_phi_executed"] = float(seg.observation.get("phi_executed", 0.0))

    # -- F: action history ---------------------------------------------------
    # de-rl2 logged feasibility corrections but never fed them back; LCC-CMAES
    # spends 6 of its 58 state dimensions on action history.
    #
    # ENCODED, NOT RAW (fixed 2026-10-01).  These used to be the raw knob values
    # -- sigma0_k up to ~470, step_ratio/gamma/lambda_mult up to ~5 -- next to 32
    # features squashed to [-1, 1].  Three window copies of them saturated ~80%
    # of the first tanh layer of BOTH trunks (mean tanh' 0.065 against 0.78
    # without them), so the critic could not tell functions apart, the policy
    # could not condition on state, and Stage 2's first 5,888 episodes left
    # every exploration width and categorical head exactly at initialisation.
    # Each knob is now given in the policy's own [-1, 1] coordinates
    # (`Knob.encode`, log-scaled where the knob is): what the policy emitted.
    if action is not None:
        knobs = _knob_table()
        for k, v in action.items():
            o[f"f_prev_{k}"] = knobs[k].encode(v) if k in knobs else squash(float(v))

    # REMOVED: `f_was_corrected`.  It can never fire.  Because U3 is expressed as
    # c_rel -- a fraction of the budget-afforded maximum -- every action is
    # feasible by construction, so the feasibility layer never projects anything.
    # That was the point of the reparameterisation, and it leaves a permanently
    # zero input that would only waste network capacity and later show up in an
    # ablation as "no effect".  The projection code stays in `run_ues` as a
    # defence against pathological budgets; it just has nothing to report.
    #
    # CORRECTION 2026-10-01: "feasible by construction" holds for c_rel, NOT for
    # fe_fraction_ues.  A phi just above zero gave UES one evaluation, which no
    # population can use, and crashed Stage 2 training.  `run_segment` now
    # projects that case to phi = 0 and records it in `SegmentResult.corrections`.
    # Still not fed back as an input: the projected segment is identical to an
    # explicit phi = 0, so `e_phi_executed` already shows it (~1/B, the start-
    # point evaluation) next to the requested phi in `f_prev_fe_fraction_ues`,
    # and a separate flag would add nothing.

    return o


def block_of(name: str) -> str:
    return name.split("_", 1)[0]


def to_vector(obs: OrderedDict) -> np.ndarray:
    return np.asarray(list(obs.values()), dtype=float)


def windowed(state: EpisodeState, current: OrderedDict) -> np.ndarray:
    """Concatenate the last `window` observations, zero-padded at episode start.

    A fixed-length Markov approximation.  The long-horizon quantities a
    recurrent net would have to LEARN (stagnation counter, improvement rate)
    are already explicit in block B, so the window only has to carry short-range
    structure -- which is the argument for preferring engineered memory over
    learned memory and making recurrence earn its place against this.
    """
    rows = (state.history + [current])[-state.window:]
    width = len(current)
    out = np.zeros(width * state.window, dtype=float)
    for i, row in enumerate(reversed(rows)):
        out[i * width:(i + 1) * width] = to_vector(row)
    return out

