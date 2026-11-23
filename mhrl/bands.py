"""Evaluation bands (2026-11-16, analytics paper; study plan, campaign 1).

A band is a fixed list of (instance, seed) pairs. Every arm evaluated on a band sees the same
pairs, so every comparison on a band is paired.

  development         the existing test set (mhrl.suites.test_pairs): BBOB/synth instances 1-15 x 4
                      runs, seed 100000*iid + r; CEC'22 official instance x 60 seeds (0-59).
                      Results stay where they always were (cells/<cell>/eval_<label>.json).
  extraction          training-distribution runs with fresh seeds: 60 distinct instances drawn
                      from the suite's training range (1001-2000) by a fixed generator per function,
                      one run each, seed 700000000 + k. Used to extract the replay schedules (R3)
                      and to select the budget-matched tuned bar (E2). Never a test set.
  confirmation        BBOB/synth: instances 101-150 x 2 runs (100 runs), seed 100000*iid + r.
                      CEC'22: the official instance with 60 fresh seeds, 600000000 + r.
  confirmation_regen  CEC'22 only: regenerated instances 6001-6020 x 5 runs, seed 100000*iid + r;
                      reported separately from the official instance.

Results of a non-development band go to cells/<cell>/<band>/eval_<label>.json and traj_<label>.npz.
The portfolio report reads cells/*/eval_*.json only, so no band result can enter the portfolio.
None of these instances or seeds had been used when the bands were defined (checked by
`python -m mhrl.ledger --check` against every eval and xeval file in results/cells).
"""
import numpy as np

from .suites import suite_of, test_pairs, train_instances

BANDS = ("development", "extraction", "confirmation", "confirmation_regen")

EXTRACTION_RUNS = 60
EXTRACTION_DRAW_SEED = 20261116        # instance draw: default_rng([EXTRACTION_DRAW_SEED, fid])
EXTRACTION_SEED_BASE = 700_000_000     # run k of the extraction band uses seed base + k

CONF_BBOB_INSTANCES = list(range(101, 151))
CONF_BBOB_RUNS = 2
CONF_CEC_SEED_BASE = 600_000_000       # official CEC'22 instance, run r: seed base + r
CONF_CEC_RUNS = 60
REGEN_CEC_INSTANCES = list(range(6001, 6021))
REGEN_CEC_RUNS = 5


def band_pairs(fid, band, runs=None):
    """(instance, seed) pairs of a band, in a fixed order (the order the runs are stored in)."""
    s = suite_of(fid)
    if band == "development":
        return test_pairs(fid, runs)
    if band == "extraction":
        n = EXTRACTION_RUNS if runs is None else int(runs)
        pool = list(train_instances(fid))
        if n > len(pool):
            raise ValueError(f"extraction band has at most {len(pool)} runs")
        rng = np.random.default_rng([EXTRACTION_DRAW_SEED, int(fid)])
        iids = rng.choice(pool, size=n, replace=False)
        return [(int(i), EXTRACTION_SEED_BASE + k) for k, i in enumerate(iids)]
    if band == "confirmation":
        if s in ("bbob", "synth"):
            r = CONF_BBOB_RUNS if runs is None else int(runs)
            return [(iid, 100_000 * iid + j) for iid in CONF_BBOB_INSTANCES for j in range(r)]
        n = CONF_CEC_RUNS if runs is None else int(runs)
        return [(0, CONF_CEC_SEED_BASE + j) for j in range(n)]
    if band == "confirmation_regen":
        if s != "cec22":
            raise ValueError("confirmation_regen exists for CEC'22 only")
        r = REGEN_CEC_RUNS if runs is None else int(runs)
        return [(iid, 100_000 * iid + j) for iid in REGEN_CEC_INSTANCES for j in range(r)]
    raise ValueError(f"unknown band {band!r}; one of {BANDS}")


def bands_for(fid):
    """The test bands of a function for the analytics paper (confirmation first)."""
    return ["confirmation", "confirmation_regen"] if suite_of(fid) == "cec22" else ["confirmation"]


def band_dir(cell, band):
    """cells/<cell>/<band>/ for a non-development band; the cell dir itself for development."""
    if band == "development":
        return cell
    if band not in BANDS:
        raise ValueError(f"unknown band {band!r}")
    d = cell / band
    d.mkdir(parents=True, exist_ok=True)
    return d
