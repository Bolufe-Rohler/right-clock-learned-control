"""The restart layer: an episode of segments, in Iterated Local Search form.

    initial segment (fixed)          <- ILS GenerateInitialSolution
    repeat:
        choose segment parameters    <- the controller's action
        UES perturbs from the restart point   <- ILS Perturbation
        CMA-ES converges                      <- ILS LocalSearch
        accept or reject the result           <- ILS AcceptanceCriterion  [NEW]

THE ACCEPTANCE CRITERION (new knob, from the ILS mapping)
    `restart_source` says WHERE the next segment starts.  Acceptance is a
    different decision: whether the local optimum just found BECOMES the
    incumbent.  Always restarting from the global best -- what we did implicitly
    until now -- is the most exploitative choice on the menu, and the ILS
    literature is clear that this choice drives the diversification/
    intensification balance.  Four modes, matching the ILS vocabulary:
        better_only  accept only improvements (the implicit default so far)
        always       random-walk acceptance: always move to the new optimum
        threshold    accept within eps of the incumbent, in units of s0
        annealing    Metropolis-style, temperature decaying over the episode

THE INITIAL SEGMENT
    Not an action -- there are no prior observations to condition on -- so it is
    an ENVIRONMENT HYPERPARAMETER, swept in Stage 1's learning-free grid and
    then frozen into REF.  It does two jobs: it produces the first observation,
    and it sets the scale unit s0 for every scale-free feature afterwards.  The
    second job is why its size must be fixed for the whole campaign; if it
    varied, the measuring unit would vary with it.

    The trade to measure: a longer warm-up gives a better first observation but
    leaves less budget under the controller's authority -- shrinking exactly the
    headroom the campaign is trying to detect.

BASELINE POLICIES
    `StaticPolicy` is REF.  `VNSPolicy` is the one that matters: a hand-coded
    Variable Neighbourhood Search schedule over the same action space -- on
    improvement reset the perturbation scale to its smallest, on failure grow
    it.  It is adaptive WITHOUT learning, so it is a far harder and far more
    informative bar than the best static configuration.  If the learned
    controller cannot beat it, the adaptivity hypothesis is in trouble; if it
    can, the claim is much stronger than "beats a constant".
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field, replace

import numpy as np

from uescmaes_rl.ues import UESParams
from uescmaes_rl.cmaes import CMAParams
from uescmaes_rl.hybrid import HybridParams, SegmentResult, _run_segment_g, run_segment
from uescmaes_rl.observations import EpisodeState, build_observation, to_vector, windowed


@dataclass(frozen=True)
class Action:
    """One controller decision: the parameters of the next segment."""

    segment_budget_frac: float = 0.08      # S1, share of the REMAINING budget
    fe_fraction_ues: float = 0.6           # H1
    alpha_start: float = 0.10              # U1
    gamma: float = 2.0                     # U2
    alpha_end: float = 0.0                 # U13
    c_rel: float = 0.5                     # U3
    step_ratio: float = 2.0                # U7
    init_radius: float = 0.2               # S3
    threshold_scale: float = 0.5           # S4
    sigma0_k: float = 100.0                # C1
    lambda_mult: float = 1.0               # C2
    restart_source: str = "global_incumbent"   # S2
    acceptance: str = "better_only"        # NEW (ILS)
    acceptance_eps: float = 0.0            # for `threshold` / `annealing`
    # C8.  RULED `retained` (docs/04 rec. 2, confirmed docs/06 §3a).  The code
    # default had been left at `identity`, contradicting the ruling: on the d=30
    # ellipsoid that is 1.17e+04 against 5.93e-13, and a tighter tolerance does
    # nothing for `identity` because it never gets far enough to bind.
    c0_source: str = "retained"

    def to_flat(self) -> dict:
        """Numeric fields only, for the action-history observation block."""
        return {k: float(v) for k, v in self.__dict__.items()
                if isinstance(v, (int, float))}


@dataclass
class EpisodeConfig:
    """Environment hyperparameters.  NOT actions -- frozen into REF."""

    total_budget: int = 300_000
    initial_segment_frac: float = 0.05
    # The warm-up preset frozen into REF by docs/04 rec. 1 and 3: 5% of the
    # budget, `balanced` (phi = 0.6, alpha = 0.15, c_rel = 0.4), global geometry
    # (the loop passes start = None for segment 0).  This was ruled on
    # 2026-09-11 but had never been encoded -- the default Action carries
    # alpha_start = 0.10 and c_rel = 0.5.
    initial_action: Action = field(
        default_factory=lambda: Action(fe_fraction_ues=0.6, alpha_start=0.15,
                                       c_rel=0.4))
    window: int = 3
    min_iterations: int = 20
    max_segments: int = 60
    # What happens at the segment cap (ruled by Antonio 2026-10-07).
    #   "cap"  -- the episode ends after `max_segments` segments, whatever budget
    #             is left.  Everything up to Stage 2b/2c ran this way: REF hits
    #             the cap in every Stage 1 run with ~0.6% of the budget unused;
    #             the 2a f5 specialists left 20-40% unused.
    #   "rest" -- the last controller decision (segment max_segments - 1) gets
    #             ALL the remaining budget.  If that segment converges and hands
    #             budget back, its action is held and re-run on what remains, so
    #             the full budget is always spent and no extra decision is made.
    # "cap" stays the default so Stage 1 and every existing checkpoint reproduce
    # exactly; new training runs opt in (train.py --final-segment).
    final_segment: str = "cap"
    # The Tier-2 CMA-ES constants -- `tol_fun` above all.  These are NOT actions
    # (the controller does not set them), but they are experimental factors:
    # Stage 1's I10 block crosses `tol_fun` with `segment_budget_frac`, which is
    # a MEASURED crossover (docs/06 section 2).  Without this slot `to_params`
    # rebuilds `CMAParams()` from defaults on every segment and the I10 block
    # silently runs three identical levels -- a factor the runner cannot set is
    # a factor the sweep does not test.
    cma_base: CMAParams | None = None


@dataclass
class EpisodeResult:
    best_f: float
    best_x: np.ndarray
    segments: list
    observations: list
    evaluations_used: int
    accepted_count: int


# ------------------------------------------------------------------ policies

class Policy:
    def reset(self, cfg: EpisodeConfig) -> None:
        pass

    def act(self, obs_vec, obs, state: EpisodeState) -> Action:
        raise NotImplementedError


class StaticPolicy(Policy):
    """REF: the same action every segment."""

    def __init__(self, action: Action | None = None):
        self.action = action or Action()

    def act(self, obs_vec, obs, state):
        return self.action


class VNSPolicy(Policy):
    """Variable Neighbourhood Search over the perturbation scale.

    k indexes a ladder of perturbation strengths.  On improvement, reset to
    k = 0 (intensify around the new optimum); on failure, k += 1 (diversify).
    Nothing is learned -- which is the point.
    """

    def __init__(self, base: Action | None = None,
                 radius_ladder=(0.05, 0.15, 0.35, 0.7, 1.0),
                 alpha_ladder=(0.03, 0.08, 0.15, 0.3, 0.5)):
        self.base = base or Action()
        self.radius_ladder = tuple(radius_ladder)
        self.alpha_ladder = tuple(alpha_ladder)
        self.k = 0

    def reset(self, cfg):
        self.k = 0

    def act(self, obs_vec, obs, state):
        if state.segments > 0:
            if state.improved_flags and state.improved_flags[-1]:
                self.k = 0
            else:
                self.k = min(self.k + 1, len(self.radius_ladder) - 1)
        return replace(self.base,
                       init_radius=self.radius_ladder[self.k],
                       alpha_start=self.alpha_ladder[self.k],
                       threshold_scale=max(0.1, self.radius_ladder[self.k]))


class ConditioningPolicy(Policy):
    """The hand-coded control for the mechanism `docs/04` uncovered.

    That sweep found the single most interesting result in Phase A: on a rotated
    ellipsoid the segment size is worth **eight orders of magnitude**, and on
    rotated Rastrigin it makes no difference at all.  The optimal segment size is
    strongly function-dependent and the function is unknown a priori -- which is
    the whole case for a learned controller.

    So the learned controller has to beat the obvious hand-coded exploitation of
    that same mechanism, not merely beat REF.  This policy IS that obvious
    exploitation: read `d_log_condition`, spend a long segment when the landscape
    looks ill-conditioned (CMA-ES needs generations to learn the metric) and a
    short one when it does not (evaluations are better spent exploring).

    `d_log_condition` is `squash(log10(cond C) / 6)`, so it saturates towards 1
    and a condition number of 1e6 sits at 0.5.  The map is deliberately the
    dumbest monotone one: linear interpolation between two endpoints.  A
    baseline that needed tuning would not be a baseline.

    NOT A CEILING.  This reacts to conditioning alone, on the last segment only,
    with no memory and no other knob.  If the learned controller cannot beat it,
    the interesting question is whether it found anything beyond this one
    mechanism.
    """

    def __init__(self, base: Action | None = None, *,
                 frac_low: float = 0.06, frac_high: float = 0.45,
                 key: str = "d_log_condition"):
        self.base = base or Action()
        self.frac_low = float(frac_low)
        self.frac_high = float(frac_high)
        self.key = key

    def act(self, obs_vec, obs, state):
        # Segment 0 has no CMA-ES covariance to read yet: start at the low end
        # rather than guessing, so the first segment is a probe.
        c = float((obs or {}).get(self.key, 0.0))
        c = min(max(c, 0.0), 1.0)
        frac = self.frac_low + c * (self.frac_high - self.frac_low)
        return replace(self.base, segment_budget_frac=frac)


class RandomPolicy(Policy):
    """Baseline 4 from the methodology plan: uniform random over the action space.

    The control for "is the ACTION SPACE doing the work, or the POLICY?"  A rich
    action space can improve results through sampling diversity alone, with no
    learning at all, and de-rl2 had no such control.  It also makes the
    action-history observation features non-constant, which a static or a
    partially-varying policy cannot.
    """

    def __init__(self, rng: np.random.Generator | None = None):
        self.rng = rng or np.random.default_rng(0)

    def act(self, obs_vec, obs, state):
        u = self.rng.uniform
        return Action(segment_budget_frac=float(u(0.04, 0.25)),
                      fe_fraction_ues=float(u(0.0, 1.0)),
                      alpha_start=float(10 ** u(-2, -0.3)),
                      gamma=float(u(0.5, 5.0)),
                      alpha_end=float(10 ** u(-4, -1.3)),
                      c_rel=float(u(0.05, 1.0)),
                      step_ratio=float(u(1.0, 4.0)),
                      init_radius=float(u(0.0, 1.0)),
                      threshold_scale=float(u(0.1, 1.0)),
                      sigma0_k=float(10 ** u(1, 2.7)),
                      lambda_mult=float(u(0.5, 4.0)),
                      acceptance=str(self.rng.choice(
                          ["better_only", "always", "threshold", "annealing"])),
                      acceptance_eps=float(u(0.0, 0.3)))


# -------------------------------------------------------------------- episode

def _accept(mode: str, new_f: float, incumbent_f: float, s0: float,
            eps: float, progress: float, rng) -> bool:
    if not math.isfinite(incumbent_f):
        return True
    if mode == "better_only":
        return new_f < incumbent_f
    if mode == "always":
        return True
    if mode == "threshold":
        return new_f < incumbent_f + eps * s0
    if mode == "annealing":
        if new_f < incumbent_f:
            return True
        T = max(1e-9, eps * s0 * (1.0 - progress))     # temperature decays
        return bool(rng.random() < math.exp(-(new_f - incumbent_f) / T))
    raise ValueError(f"unknown acceptance {mode!r}")


def episode_steps(objective, *, dimension: int, bound: float,
                  config: EpisodeConfig | None = None,
                  rng: np.random.Generator | None = None,
                  local_optimizer=None, inrun=None):
    """The episode loop, inverted: a generator that ASKS for each action.

    2026-11-19 (campaign 3, in-run knobs): with `inrun` (an `inrun.InRun`), every segment after
    the first also yields `inrun.CheckpointRequest`s at a fixed budget clock while UES or
    CMA-ES runs, and a segment decision is sent as `(Action, level)` where `level` holds
    the in-run knobs' values for the segment start.  Without it nothing changes.

    `run_episode` drives it with a `Policy`; the RL environment drives it with
    `send()` from `step()`.  One loop, two callers -- which is the point.  Every
    rule that makes the segment economy work (the initial segment's fixed
    action, the decode order, acceptance versus reporting, budget return) lives
    here once and cannot drift between the two.

    Yields a `StepRequest` before every controller decision -- so segment 0,
    which uses `config.initial_action`, produces no yield -- and returns an
    `EpisodeResult` (available as `StopIteration.value`).
    """
    cfg = config or EpisodeConfig()
    rng = rng or np.random.default_rng()
    d = int(dimension)
    diagonal = math.sqrt(d) * 2.0 * float(bound)

    state = EpisodeState(cfg.total_budget, d, diagonal, window=cfg.window)
    state.expected_segments = cfg.max_segments

    segments, observations = [], []
    incumbent_x, incumbent_f = None, math.inf
    last_local_x, last_local_f = None, math.inf
    archive: list = []
    retained_C = None
    accepted_count = 0

    cma_base = cfg.cma_base or CMAParams()

    def to_params(a: Action):
        return (UESParams(alpha_start=a.alpha_start, gamma=a.gamma,
                          alpha_end=a.alpha_end, c_rel=a.c_rel,
                          step_ratio=a.step_ratio, init_radius=a.init_radius,
                          threshold_scale=a.threshold_scale),
                HybridParams(fe_fraction_ues=a.fe_fraction_ues),
                # The action owns sigma0_k, lambda_mult, c0_source and C9; every
                # other CMA-ES constant comes from `cfg.cma_base`, so an
                # experimental factor like `tol_fun` survives the rebuild.
                replace(cma_base, sigma0_k=a.sigma0_k, lambda_mult=a.lambda_mult,
                        c0_source=a.c0_source, on_convergence="return_budget"))

    if cfg.final_segment not in ("cap", "rest"):
        raise ValueError(f"final_segment must be 'cap' or 'rest', got {cfg.final_segment!r}")
    rest = cfg.final_segment == "rest"
    level = None                                  # X5: in-run knob levels (segment start)
    idx = 0
    while True:
        remaining = cfg.total_budget - state.used
        if remaining < 200:
            break
        # Past the cap: "cap" stops; "rest" keeps spending the budget with the
        # last decision's action held (only reached if that segment converged
        # and handed budget back).
        if idx >= cfg.max_segments and not rest:
            break

        if idx == 0:
            action = cfg.initial_action
            seg_budget = int(cfg.initial_segment_frac * cfg.total_budget)
            start = None                          # first segment explores globally
        else:
            if idx < cfg.max_segments:
                action = yield StepRequest(windowed(state, observations[-1]),
                                           observations[-1], state)
                if inrun is not None:
                    action, level = action
            if rest and idx >= cfg.max_segments - 1:
                seg_budget = remaining            # the final segment takes the rest
            else:
                seg_budget = max(200, int(action.segment_budget_frac * remaining))
            if action.restart_source == "global_incumbent":
                start = incumbent_x
            elif action.restart_source == "last_local_optimum":
                start = last_local_x
            elif action.restart_source == "random":
                start = None
            elif action.restart_source == "archive_sample" and archive:
                start = archive[int(rng.integers(0, len(archive)))]
            else:
                start = incumbent_x
        seg_budget = min(seg_budget, remaining)

        up, hp, cp = to_params(action)
        ck = (inrun.segment(state.used, incumbent_f, level, state)
              if inrun is not None and idx > 0 else None)
        seg = yield from _run_segment_g(objective, ck=ck, dimension=d, bound=bound,
                                        budget=seg_budget,
                                        ues_params=up, hybrid_params=hp, cma_params=cp,
                                        local_optimizer=local_optimizer, start_point=start,
                                        retained_C=retained_C, rng=rng,
                                        min_iterations=cfg.min_iterations)
        state.used += seg.evaluations_used
        retained_C = seg.retained_C

        if idx == 0:
            # The initial segment sets the measuring unit for the whole episode.
            state.set_scale_unit_from(list(seg.leader_f) + [seg.best_f, seg.ues_best_f])

        restart_dist = (float(np.linalg.norm(seg.best_x - start))
                        if start is not None else 0.0)
        progress = state.used / max(1, cfg.total_budget)
        accepted = _accept(action.acceptance, seg.best_f, incumbent_f,
                           state.scale_unit, action.acceptance_eps, progress, rng)

        obs = build_observation(state, seg, action=action.to_flat(),
                                restart_distance=restart_dist, accepted=accepted)

        gain = ((incumbent_f - seg.best_f) / max(state.scale_unit, 1e-12)
                if math.isfinite(incumbent_f) else 0.0)
        improved = seg.best_f < incumbent_f
        state.gains.append(gain if improved else 0.0)
        state.improved_flags.append(1 if improved else 0)
        state.segments_since_improvement = 0 if improved else state.segments_since_improvement + 1

        # The incumbent is the best EVER seen -- acceptance governs where the
        # search continues from, never what is reported.  Conflating the two is
        # how a random-walk acceptance criterion silently loses the best result.
        if improved:
            incumbent_f, incumbent_x = float(seg.best_f), seg.best_x.copy()
        # The observation builder reads the incumbent off `state`; forgetting to
        # mirror it there made every block-B gain feature read exactly 0.0.
        state.incumbent_f, state.incumbent_x = incumbent_f, incumbent_x
        last_local_f, last_local_x = float(seg.best_f), seg.best_x.copy()
        if accepted:
            accepted_count += 1
            archive.append(seg.best_x.copy())
            if not improved and action.acceptance != "better_only":
                incumbent_x = seg.best_x.copy()   # move the search, keep the record

        state.history.append(obs)
        state.segments += 1
        segments.append(seg)
        observations.append(obs)
        idx += 1
        if idx > cfg.max_segments and seg.evaluations_used <= 0:
            break                                 # a held tail segment must make progress

    return EpisodeResult(best_f=float(incumbent_f), best_x=incumbent_x,
                         segments=segments, observations=observations,
                         evaluations_used=state.used, accepted_count=accepted_count)


@dataclass
class StepRequest:
    """What the loop hands the controller before each decision."""
    window: np.ndarray          # the k-segment windowed observation vector
    observation: dict           # the most recent single-segment observation
    state: "EpisodeState"


def run_episode(objective, *, dimension: int, bound: float,
                policy: Policy, config: EpisodeConfig | None = None,
                rng: np.random.Generator | None = None,
                local_optimizer=None) -> EpisodeResult:
    """Drive `episode_steps` with a `Policy`.  The original entry point."""
    cfg = config or EpisodeConfig()
    policy.reset(cfg)
    gen = episode_steps(objective, dimension=dimension, bound=bound, config=cfg,
                        rng=rng, local_optimizer=local_optimizer)
    try:
        request = next(gen)
        while True:
            action = policy.act(request.window, request.observation, request.state)
            request = gen.send(action)
    except StopIteration as stop:
        return stop.value

