"""Stage 1: the static characterisation design, and what it costs.

Stage 1 is learning-free and embarrassingly parallel, which makes it the stage
where a design can quietly become unaffordable without anyone noticing: every
cell is cheap, and there is no training loop whose wall time forces the question.
So this module enumerates the cells AND prices them, and `experiments/stage1.py`
prints the price before it submits anything.

WHAT STAGE 1 HAS TO DELIVER (methodology plan section 3):

  1. a defensible default optimizer configuration -- so the RL campaign is not
     built on inherited constants;
  2. the static-oracle baselines, the C06 equivalent: the best fixed
     configuration per function, chosen with hindsight.  That is the bar the
     controller must beat, and it is a hard one, because the oracle is allowed
     the per-function adaptation the controller is supposed to provide;
  3. the training-subset selection -- the functions on which static
     configurations most disagree.

OFAT PLUS TWO FACTORIAL BLOCKS, NOT A GRID OVER EVERYTHING.  The decomposition
review's central finding is that only two hypotheses need factorial cells here
(I2 and I10); the rest resolve as cheap one-at-a-time grids or are Type B, where
the requirement is that the POLICY can express the coupling rather than that we
measure it.  A full grid over eight knobs at three levels would be 6561 cells to
learn what 25 cells and two blocks learn.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass, field, asdict, replace

# Per-run wall time at d = 20, budget 2e5, one core.  MEASURED ON NARVAL from
# the REF re-run's own `wall_seconds` column (700 runs, 2026-09-24) -- the
# hardware the campaign runs on.
#
# The previous table was measured in an ephemeral container and under-priced
# Narval by a median of 1.48x; the whole 75-cell campaign is 919 CPU-hours here,
# not the 622 that table implied.  Two entries were worse than the median:
# f16 is 513 s/run, not 347, and f25-f28 -- which had no measurement at all and
# inherited the highest measured composition cost, 98.6 -- are 101 to 162 s.
# Under-estimating a slow function is precisely what puts an array's wall clock
# in one task, so re-measure this table on any new cluster before trusting a
# submission estimate.
#
# THE AVERAGE IS A LIE ON THIS SUITE.  An early estimate of 7.4 s/run came from
# timing the first few functions; the true mean over CEC'13 is ~30 s and the
# distribution is dominated by one function:
#
#     f16  Rotated Katsuura      347 s/run    52% of the whole suite's cost
#     f9   Rotated Weierstrass    63 s/run
#     f23  Composition 3          37 s/run
#     ...                       ~5-15 s/run
#
# Both outliers are series-sum functions -- `opfunu` evaluates a 32-term sum per
# dimension per call for Katsuura, ~20 for Weierstrass -- so this is a property
# of the benchmark implementation, not of the optimizer.
#
# Two things follow, and the second is the one that bites:
#   * Stage 1 costs ~4x what a flat average suggested.  Still affordable.
#   * A SLURM array that strides functions across tasks puts f16 in exactly ONE
#     task, which then runs for hours while its siblings finish in minutes.  The
#     array's wall clock is that one task.  Hence `balance()` below.
SECONDS_PER_RUN_D20 = {
    "1": 6.4, "2": 9.4, "3": 10.7, "4": 8.1, "5": 8.0, "6": 9.2, "7": 19.1,
    "8": 15.5, "9": 112.1, "10": 11.9, "11": 14.9, "12": 17.7, "13": 22.4,
    "14": 18.9, "15": 20.2, "16": 512.7, "17": 11.2, "18": 11.1, "19": 10.4,
    "20": 53.2, "21": 31.1, "22": 52.7, "23": 57.3, "24": 149.8, "25": 146.7,
    "26": 161.5, "27": 160.3, "28": 100.9,
}
# Functions not in the table fall back to this.  Kept deliberately close to the
# suite median rather than the mean, so an unmeasured function does not inherit
# f16's outlier.
SECONDS_PER_RUN_FALLBACK = 12.0

# REF, frozen 2026-09-13 (docs/07): tol_fun = 0, PyCMAAdapter, and the default
# `Action`.  Named here so a cell can be compared against it.
REF_TOL_FUN = 0.0
REF_BACKEND = "PyCMAAdapter"
REF_ARM = "REF"


def _REF_RESOLVED():
    return Cell(name=REF_ARM, block="ref").resolved()


@dataclass(frozen=True)
class Cell:
    """One arm of the sweep: a name, Action overrides, and non-Action settings.

    `overrides` are `Action` fields.  `tol_fun` and `backend` are NOT Action
    fields -- they live in `CMAParams` and in the choice of local optimizer --
    which is exactly why they need explicit slots rather than being smuggled in
    with the rest: a factor the runner cannot actually set is a factor the
    sweep silently does not test.

    `aliases` records the other block-and-level names that resolve to this same
    configuration.  See `build`.
    """
    name: str
    block: str
    overrides: dict = field(default_factory=dict)
    tol_fun: float | None = None
    backend: str | None = None
    aliases: tuple = ()

    def resolved(self) -> tuple:
        """The configuration itself, independent of which block named it.

        Every field of REF's action, plus tol_fun and backend, with the cell's
        overrides applied.  Two cells with the same `resolved()` ARE the same
        experiment however differently they are named.
        """
        from uescmaes_rl.restart import Action
        base = {k: v for k, v in Action().__dict__.items()}
        base.update(self.overrides)
        base["__tol_fun__"] = REF_TOL_FUN if self.tol_fun is None else self.tol_fun
        base["__backend__"] = REF_BACKEND if self.backend is None else self.backend
        return tuple(sorted((k, repr(v)) for k, v in base.items()))

    def is_ref(self) -> bool:
        return self.resolved() == _REF_RESOLVED()

    def cli(self) -> list[str]:
        out = []
        for k, v in sorted(self.overrides.items()):
            out += ["--set", f"{k}={v}"]
        if self.tol_fun is not None:
            out += ["--tol-fun", repr(self.tol_fun)]
        if self.backend is not None:
            out += ["--backend", self.backend]
        return out


def _fmt(v) -> str:
    if isinstance(v, float):
        s = f"{v:g}".replace(".", "p").replace("-", "m").replace("+", "")
        return s
    return str(v)


def _ofat(block: str, knob: str, levels) -> list[Cell]:
    return [Cell(name=f"{block}_{knob}_{_fmt(v)}", block=block, overrides={knob: v})
            for v in levels]


# --------------------------------------------------------------- the design

# The eight static-grid candidates (knob-enumeration section 7).  Levels bracket
# the REF value and stay inside each Knob's declared range, so no cell is
# projected onto a bound -- a clipped cell reports the bound's performance under
# the requested cell's name, which is the quiet way a sweep lies.
OFAT_LEVELS = {
    "alpha_start":        (0.03, 0.10, 0.30),          # U1   REF 0.10
    "gamma":              (1.0, 2.0, 4.0),             # U2   REF 2.0
    "c_rel":              (0.15, 0.5, 1.0),            # U3   REF 0.5
    "step_ratio":         (1.25, 2.0, 3.5),            # U7   REF 2.0
    "fe_fraction_ues":    (0.3, 0.6, 0.85),            # U8/H1 REF 0.6
    "alpha_end":          (0.0, 0.01, 0.04),           # U13  REF 0.0
    "sigma0_k":           (20.0, 100.0, 400.0),        # C1   REF 100
    "lambda_mult":        (1.0, 2.0, 3.5),             # C2   REF 1.0
}

# I2: alpha x gamma x n x alpha_end.  The threshold sets a MINIMUM step; whether
# that step is productive depends on how many points are drawn from the shell
# and how far the schedule runs, so the four cannot be read one at a time.
I2_GRID = {
    "alpha_start": (0.03, 0.10, 0.30),
    "gamma":       (1.0, 2.0, 4.0),
    "c_rel":       (0.15, 0.5, 1.0),
    "alpha_end":   (0.0, 0.04),
}

# I10: tol_fun (or patience) x segment_budget_frac.  A MEASURED crossover
# (docs/06 section 2), not a suspicion: the stopping rule decides how much
# budget a segment hands back, and segment size decides how much there was to
# hand back.  Crossed, never swept alone.
I10_GRID = {
    "tol_fun":             (0.0, 1e-12, 1e-9),
    "segment_budget_frac": (0.04, 0.08, 0.15, 0.30),
}

# M8: the backend.  NumpyCMAES is BETTER than pycma on the multimodal probes
# (30.8 vs 35.8-39.8) while being fourteen orders worse on the ill-conditioned
# one.  `local_optimizer` is injectable, so measuring this is nearly free, and
# assuming it is exactly the untested inheritance the plan exists to prevent.
BACKENDS = ("PyCMAAdapter", "NumpyCMAES")
BACKEND_PROBES = (0.04, 0.15)      # segment sizes at which to cross it


def build(blocks=("ofat", "i2", "i10", "backend")) -> list[Cell]:
    """The Stage-1 cells.  REF itself is not included by default: it is already run.

    Pass "ref" in `blocks` to get REF as an explicit cell -- for re-running the
    reference on the campaign's own hardware (2026-09-22: the Stage-0 CEC'13 REF
    was assembled by hand in an ephemeral container and 26 of 28 functions had no
    provenance record).  It is added AFTER dedupe, because dedupe's job is to drop
    everything that reduces to REF; REF's own cell must survive it.  Its `cli()`
    is empty, so the task runs run_arm's defaults, which are REF by construction.
    """
    cells: list[Cell] = []
    if "ofat" in blocks:
        for knob, levels in OFAT_LEVELS.items():
            cells += _ofat("ofat", knob, levels)
    if "i2" in blocks:
        keys = list(I2_GRID)
        for combo in itertools.product(*(I2_GRID[k] for k in keys)):
            ov = dict(zip(keys, combo))
            cells.append(Cell(name="i2_" + "_".join(_fmt(v) for v in combo),
                              block="i2", overrides=ov))
    if "i10" in blocks:
        for tf, sbf in itertools.product(I10_GRID["tol_fun"],
                                         I10_GRID["segment_budget_frac"]):
            cells.append(Cell(name=f"i10_tf{_fmt(tf)}_sbf{_fmt(sbf)}", block="i10",
                              overrides={"segment_budget_frac": sbf}, tol_fun=tf))
    if "backend" in blocks:
        for be, sbf in itertools.product(BACKENDS, BACKEND_PROBES):
            cells.append(Cell(name=f"m8_{be}_sbf{_fmt(sbf)}", block="backend",
                              overrides={"segment_budget_frac": sbf}, backend=be))
    # Two arms sharing a NAME would silently pool: a real ambiguity, so an error.
    seen = {}
    for c in cells:
        if c.name in seen:
            raise ValueError(f"duplicate cell name {c.name!r} "
                             f"({seen[c.name]} and {c.block})")
        seen[c.name] = c.block
    ref = [Cell(name=REF_ARM, block="ref")] if "ref" in blocks else []
    return ref + _dedupe(cells)


def _dedupe(cells: list[Cell]) -> list[Cell]:
    """Collapse cells that are the SAME EXPERIMENT under different names.

    Two ways this happens, and both are easy to miss when reading the design:

      * **The centre of every OFAT ladder is REF.**  `alpha_start = 0.10` *is*
        the REF action, and so are the centres of the other seven ladders -- so
        a naive build re-runs REF eight times under eight names.
      * **The OFAT ladders live inside the I2 grid.**  I2 at (0.03, 2.0, 0.5,
        0.0) is exactly `ofat_alpha_start_0p03`.

    Left alone, each duplicate enters the analysis as an independent arm.  The
    paired tests are over functions with one value per arm, so a configuration
    present three times contributes three times -- inflating n, narrowing every
    confidence interval, and making a multiplicity correction over arms count
    experiments that were never run.  It also spends budget re-measuring what is
    already measured.

    So dedupe on `resolved()`, keep the first name, record the rest as aliases,
    and drop anything that reduces to REF -- REF is already run and is the
    centre point every ladder is read against.
    """
    out, by_config = [], {}
    ref = _REF_RESOLVED()
    for c in cells:
        key = c.resolved()
        if key == ref:
            continue                       # REF is already run; not a new cell
        if key in by_config:
            i = by_config[key]
            out[i] = replace(out[i], aliases=out[i].aliases + (c.name,))
            continue
        by_config[key] = len(out)
        out.append(c)
    return out


def seconds_for(fid, table=None) -> float:
    t = SECONDS_PER_RUN_D20 if table is None else table
    return float(t.get(str(fid), SECONDS_PER_RUN_FALLBACK))


def balance_work(function_ids, n_seeds: int, n_tasks: int,
                 table=None) -> list[list[tuple]]:
    """Split (function, seed_index) WORK ITEMS across tasks by cost.

    Function-level balancing cannot help when one function dominates: f16's 25
    seeds are 2.4 hours however they are grouped, so the array's wall clock is
    2.4 hours and thirteen of fourteen tasks idle through it. Splitting a
    function's SEEDS is what shortens the makespan -- to ~0.44 h here -- and it
    is safe because each sharded task writes its own record file.

    Still longest-processing-time-first, now over (function, seed) pairs. Every
    item of one function costs the same, so LPT reduces to dealing the expensive
    function's seeds round-robin across tasks and filling in around them.
    """
    fids = [str(f) for f in function_ids]
    n = max(1, int(n_tasks))
    items = [(f, i) for f in fids for i in range(int(n_seeds))]
    items.sort(key=lambda it: -seconds_for(it[0], table))
    tasks = [[] for _ in range(n)]
    load = [0.0] * n
    for it in items:
        k = min(range(n), key=lambda j: load[j])
        tasks[k].append(it)
        load[k] += seconds_for(it[0], table)
    return tasks


def balance(function_ids, n_tasks: int, table=None) -> list[list[str]]:
    """Split functions across array tasks by COST, not by position.

    Longest-processing-time-first: sort by cost descending, give each function to
    the least-loaded task.  On a suite where one function is half the total work,
    a stride (or a contiguous block) makes the array's wall clock equal to
    whichever task drew that function; LPT puts it alone and fills the others
    around it.  Classic makespan scheduling, and with one dominant job the best
    any split can do is that job's own runtime -- but the other tasks stop idling.
    """
    fids = [str(f) for f in function_ids]
    n = max(1, int(n_tasks))
    order = sorted(fids, key=lambda f: -seconds_for(f, table))
    tasks = [[] for _ in range(n)]
    load = [0.0] * n
    for f in order:
        i = min(range(n), key=lambda k: load[k])
        tasks[i].append(f)
        load[i] += seconds_for(f, table)
    return [sorted(t, key=lambda x: (len(x), x)) for t in tasks]


def cost(cells, *, n_functions=None, n_seeds: int, function_ids=None,
         table=None, array_tasks: int | None = None) -> dict:
    """CPU-hours, and -- separately -- the WALL CLOCK an array actually takes.

    These are different numbers and conflating them is how a sweep that looks
    like an overnight job turns out to be a three-day one.  CPU-hours is the
    allocation question; wall clock under an array is the "when do I get the
    answer" question, and on a suite with one dominant function the two diverge
    badly.
    """
    fids = ([str(f) for f in function_ids] if function_ids is not None
            else [str(i) for i in range(1, (n_functions or 28) + 1)])
    per_seed = sum(seconds_for(f, table) for f in fids)
    cpu_seconds = len(cells) * n_seeds * per_seed
    out = {"cells": len(cells), "functions": len(fids), "seeds": n_seeds,
           "runs": len(cells) * len(fids) * n_seeds,
           "cpu_hours": round(cpu_seconds / 3600.0, 1),
           "seconds_per_run_mean": round(per_seed / len(fids), 1),
           "by_block": {b: sum(1 for c in cells if c.block == b)
                        for b in sorted({c.block for c in cells})}}
    costs = sorted(((seconds_for(f, table), f) for f in fids), reverse=True)
    out["slowest"] = [{"function_id": f, "seconds_per_run": s,
                       "share_of_suite": round(s / per_seed, 3)}
                      for s, f in costs[:5]]
    if array_tasks:
        work = balance_work(fids, n_seeds, array_tasks, table)
        loads = [sum(seconds_for(f, table) for f, _ in g) for g in work]
        out["array_tasks"] = array_tasks
        out["wall_hours_per_cell"] = round(max(loads) / 3600.0, 2)
        # The two splits this one has to beat, kept in the output because the
        # gap is the whole argument for sharding work items rather than
        # functions -- 0.41 h against 2.41 h on CEC'13 at d = 20.
        fgroups = balance(fids, array_tasks, table)
        out["wall_hours_if_function_balanced"] = round(
            max(n_seeds * sum(seconds_for(f, table) for f in g)
                for g in fgroups) / 3600.0, 2)
        out["wall_hours_if_strided"] = round(
            max(n_seeds * sum(seconds_for(f, table) for f in fids[i::array_tasks])
                for i in range(array_tasks)) / 3600.0, 2)
        out["task_balance"] = [round(x / 3600.0, 2) for x in sorted(loads, reverse=True)]
    return out

