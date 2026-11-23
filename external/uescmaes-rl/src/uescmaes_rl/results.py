"""Evaluation records, and the loader that reads them.

ONE ROW PER EVALUATION RUN. That is the atom the whole analysis is built on:

    arm, suite, function_id, dimension, seed, error, best_f,
    evaluations_used, segments, backend, wall_seconds

`error` is `best_f - f(x*)` and is the only quantity the statistics touch. It is
stored raw; the `q = -log10(error + 1e-8)` transform happens in `stats.py`, so
the records survive a change of metric.

TWO LAYOUTS, ONE LOADER. The native layout is

    <root>/<arm>/run_metadata.json
    <root>/<arm>/f<id>/records.csv

and the loader also reads **de-rl2's** layout

    <root>/<exp>/train_eval/f<id>/eval_results.csv     (seed, agent_best, ...)

so the Stage-0 gate is a real end-to-end run of THIS pipeline over de-rl2's own
records, rather than a bespoke script that proves nothing about the pipeline.
The methodology plan's gate is "reproduces a known de-rl2 result end to end";
reading its files with our loader is what makes that sentence true.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass, asdict, field
from pathlib import Path

import numpy as np
import pandas as pd

RECORD_FILE = "records.csv"
FIELDS = ["arm", "suite", "function_id", "dimension", "seed", "error", "best_f",
          "evaluations_used", "segments", "backend", "wall_seconds"]


@dataclass
class RunRecord:
    arm: str
    suite: str
    function_id: str
    dimension: int
    seed: int
    error: float
    best_f: float
    evaluations_used: int
    segments: int
    backend: str
    wall_seconds: float = 0.0

    def row(self):
        return {k: getattr(self, k) for k in FIELDS}


class RecordWriter:
    """Append-only, one file per (arm, function) -- or per (arm, function, shard).

    Append-only because a Stage-1 sweep is thousands of jobs and a partially
    written arm must still be readable: the loader takes what is on disk. A run
    that dies mid-function leaves valid rows for the seeds it finished, and the
    `run_metadata.json` status says the arm is incomplete.

    `shard` exists because ONE FUNCTION CAN DOMINATE A SUITE. At d = 20, CEC'13's
    f16 (rotated Katsuura) costs 347 s per run against a ~12 s median, so its 25
    seeds alone are 2.4 hours -- and no split at function granularity can shorten
    that. Splitting a function's SEEDS across array tasks does, but then several
    tasks would append to one file concurrently. Each sharded task therefore
    writes `records.task<NN>.csv`, and the loader reads them all.
    """

    def __init__(self, root, arm, shard=None):
        self.dir = Path(root) / arm
        self.dir.mkdir(parents=True, exist_ok=True)
        self.shard = shard
        self._name = (RECORD_FILE if shard is None
                      else f"records.task{int(shard):03d}.csv")
        self._files = {}

    def write(self, rec: RunRecord) -> None:
        fid = str(rec.function_id)
        if fid not in self._files:
            d = self.dir / f"f{fid}"
            d.mkdir(parents=True, exist_ok=True)
            p = d / self._name
            new = not p.exists()
            f = p.open("a", newline="")
            w = csv.DictWriter(f, fieldnames=FIELDS)
            if new:
                w.writeheader()
            self._files[fid] = (f, w)
        f, w = self._files[fid]
        w.writerow(rec.row())
        f.flush()

    def close(self):
        for f, _ in self._files.values():
            f.close()
        self._files.clear()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


# ------------------------------------------------------------------- loading

def _read_native(arm_dir: Path) -> list[dict]:
    """Every record file under each function -- `records.csv` AND the per-shard
    `records.task<NN>.csv` that seed-sharded array tasks write."""
    rows = []
    for fdir in sorted(arm_dir.glob("f*")):
        for p in sorted(fdir.glob("records*.csv")):
            with p.open() as f:
                for r in csv.DictReader(f):
                    rows.append(r)
    return rows


def _read_derl2(arm_dir: Path) -> list[dict]:
    """de-rl2's `train_eval/f<id>/eval_results.csv`.

    Columns are `seed, function_id, agent_best, agent_evals, <baseline>_best,
    <baseline>_evals`.  `agent_best` is already the ERROR: CEC'13 scoring is
    f(x) - f(x*) and de-rl2 stores the scored value, which is why its f10/f11
    entries are exactly 0 (below the 1e-8 "solved" floor).
    """
    rows = []
    base = arm_dir / "train_eval"
    if not base.is_dir():
        return rows
    for fdir in sorted(base.glob("f*")):
        p = fdir / "eval_results.csv"
        if not p.exists():
            continue
        fid = fdir.name[1:]
        with p.open() as f:
            for r in csv.DictReader(f):
                if not r.get("agent_best"):
                    continue
                rows.append({
                    "arm": arm_dir.name, "suite": "cec13",
                    "function_id": r.get("function_id") or fid,
                    "dimension": 30, "seed": r["seed"],
                    "error": r["agent_best"], "best_f": r["agent_best"],
                    "evaluations_used": r.get("agent_evals") or 0,
                    "segments": 0, "backend": "derl2", "wall_seconds": 0.0,
                })
    return rows


READERS = {"native": _read_native, "derl2": _read_derl2}


def load(root, arms=None, layout="native", dedupe=True, suite=None) -> pd.DataFrame:
    """Every record under `root`, as one tidy frame.

    DEDUPED ON (arm, function, dimension, seed), LAST WINS, because the records
    are append-only and the documented recovery procedure re-queues a dead array
    task.  A shard that wrote seeds 0-1, hit the wall clock, and was re-queued
    writes those two seeds a SECOND time; `completeness` counts distinct seeds
    and so reports the cell as clean.  Measured on that exact case: seven rows
    for five seeds moved `q_median` from 1.00 to 7.96 -- eight decades, which on
    a low-`s_f` function is ~140 sigma, from following the instructions.

    The same applies to an arm run unsharded and later re-run sharded: the glob
    reads `records.csv` and `records.task*.csv` together and would pool both.

    Last wins because a re-run is the correction, not the thing corrected.
    """
    root = Path(root)
    reader = READERS[layout]
    if arms:
        missing = [a for a in arms if not (root / a).is_dir()]
        if missing:
            # A typo in an arm list silently became a missing paired data point.
            raise FileNotFoundError(
                f"no directory for arm(s) {missing} under {root}; "
                f"present: {sorted(d.name for d in root.iterdir() if d.is_dir())}")
        dirs = [root / a for a in arms]
    else:
        dirs = sorted(d for d in root.iterdir() if d.is_dir())
    rows = []
    for d in dirs:
        if d.is_dir():
            rows.extend(reader(d))
    if not rows:
        return pd.DataFrame(columns=FIELDS)
    df = pd.DataFrame(rows)
    for c in ("error", "best_f", "wall_seconds"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    for c in ("dimension", "seed", "evaluations_used", "segments"):
        df[c] = pd.to_numeric(df[c], errors="coerce").astype("Int64")
    df["function_id"] = df["function_id"].astype(str)
    df = df[FIELDS]
    # ONE SUITE, when asked.  `function_id` is only meaningful within a suite --
    # CEC'13 f4 is a rotated discus, BBOB f4 is Buche-Rastrigin -- and nothing
    # downstream (z, the paired tests, the static oracle, `disagreement`) carries
    # a suite key.  Filtering here rather than in each caller is the point: the
    # 2026-09-22 pilot report fixed the suite in `report.build` and the ORACLE
    # still picked `COND_bbob` as the best configuration for 14 of 28 CEC'13
    # functions, because `stage1.py` loaded the frame itself.
    if suite is not None:
        df = df[df["suite"] == suite].reset_index(drop=True)
    if dedupe:
        key = ["arm", "function_id", "dimension", "seed"]
        n0 = len(df)
        df = df.drop_duplicates(subset=key, keep="last").reset_index(drop=True)
        df.attrs["duplicates_dropped"] = n0 - len(df)
    return df


def duplicate_records(root, arms=None, layout="native") -> pd.DataFrame:
    """The (arm, function, seed) cells that appear more than once on disk.

    Not a warning to bury: a duplicated cell means a job ran twice, and the two
    runs may not agree -- a re-queue after a code change produces two different
    answers under one seed.  The loader keeps the last, and this says where it
    had to choose.
    """
    df = load(root, arms=arms, layout=layout, dedupe=False)
    if df.empty:
        return pd.DataFrame(columns=["arm", "function_id", "seed", "copies",
                                     "distinct_errors"])
    key = ["arm", "function_id", "dimension", "seed"]
    g = (df.groupby(key)["error"]
           .agg(copies="size", distinct_errors="nunique").reset_index())
    return (g[g["copies"] > 1]
            .sort_values(["arm", "function_id", "seed"]).reset_index(drop=True))


def coverage_gaps(df: pd.DataFrame) -> pd.DataFrame:
    """Which (arm, function) cells are MISSING ENTIRELY.

    The seed-count check below cannot see this: an arm that never ran f17 has no
    row for f17, so every row it does have looks complete.  That is exactly how
    de-rl2's campaign report ends up defining its function set as "anything else
    = missing data" -- a coverage gap reading as a scientific choice.  The unit
    of analysis is the function, so a missing function is a missing DATA POINT
    in every paired test, not a cosmetic hole.
    """
    if df.empty:
        return pd.DataFrame(columns=["arm", "n_missing", "missing"])
    all_f = sorted(df["function_id"].unique(), key=lambda x: (len(x), x))
    rows = []
    for arm, g in df.groupby("arm"):
        missing = [f for f in all_f if f not in set(g["function_id"])]
        if missing:
            rows.append({"arm": arm, "n_missing": len(missing),
                         "missing": ",".join(missing)})
    return pd.DataFrame(rows)


def completeness(df: pd.DataFrame) -> pd.DataFrame:
    """Seeds present per (arm, function) -- read this before any statistic.

    de-rl2's own campaign report opens by defining its function set as
    "anything else = missing data", which is how an 11-function set ends up
    looking like a scientific choice.  Print completeness first, always.
    """
    g = (df.groupby(["arm", "function_id"])["seed"]
           .agg(seeds="nunique", missing_error=lambda s: 0)
           .reset_index())
    nan = (df.assign(bad=df["error"].isna())
             .groupby(["arm", "function_id"])["bad"].sum().reset_index(name="nan_errors"))
    return g.merge(nan, on=["arm", "function_id"])

