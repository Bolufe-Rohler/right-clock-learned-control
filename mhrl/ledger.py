"""Seed ledger of the analytics paper (2026-11-16; the study plan, campaign 1).

Every seed the cluster campaign uses, fixed in code and written to analytics/seed_ledger.json,
which is committed before launch. The manifest generator refuses to build if the committed file
differs from this module (so nothing can be re-seeded silently after launch).

    python -m mhrl.ledger --write     # (re)write analytics/seed_ledger.json from this module
    python -m mhrl.ledger --check     # file == module, and every disjointness check below

Checks: (1) the extraction, confirmation and confirmation_regen pairs of every cell are disjoint
from each other and from every (instance, seed) in the repository's evaluation files (eval_*,
xeval_*), and the confirmation instances appear in none of them; (2) extraction instances lie in
the training range, confirmation instances outside it and outside the development instances;
(3) no extraction seed occurs in the episode-seed stream of any cluster training seed (TF arms:
default_rng([seed, n, 7]); UES: rollout.episode_seed(seed, n)), for the full training length.
Tuner draws are 31-bit random seeds on training instances; they cannot touch the confirmation
bands (other instances), and a collision with the 60 extraction pairs has probability ~1e-5.
"""
import argparse
import json
import sys

import numpy as np

from . import bands
from .config import ROOT
from .suites import suite_of, tag, test_pairs, train_instances

LEDGER_FILE = ROOT / "analytics" / "seed_ledger.json"

# ------------------------------------------------------------------ the 43 engine-cells (§1, §3)
CELLS = {
    "ues": [15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 1002, 1004, 1006, 1007, 1008, 1009, 1010,
            1011, 1012],
    "bipop": [15, 16, 18, 19, 20, 21, 22, 23, 24, 1004, 1011],
    "bipopa": [15, 16, 18, 19, 20, 21, 22, 23, 24, 1007, 1008],
    "lshade": [1010],
    "jso": [1006],
}
DIM = 20


def cell_list():
    return [(a, f) for a, fs in CELLS.items() for f in fs]


# ------------------------------------------------------------------ tuner seeds (E2, K = 10)
# t0 = the original tuner stream (labels "static", "sched3"; tune_seed None). Existing desktop
# tuned configurations are reused (only their evaluation is repeated on the cluster).
K_TUNE = 10
TUNER_SEEDS_DESKTOP = {"ues": [0], "mhrl": [0, 1, 2]}
TUNER_SEEDS_CLUSTER = {"ues": list(range(1, 10)), "mhrl": list(range(3, 10))}


def tuned_labels(n=K_TUNE):
    """R1 and R2 labels in tuner-seed order t0..t(n-1)."""
    r1 = ["static"] + [f"static_t{i}" for i in range(1, n)]
    r2 = ["sched3"] + [f"sched3_t{i}" for i in range(1, n)]
    return r1, r2


# ------------------------------------------------------------------ training (E3)
TRAIN_SEEDS_DESKTOP = [0, 1, 2]
TRAIN_SEEDS_CLUSTER = [3, 4, 5]  # fresh seeds; also an independent replication
G12 = ("segment_budget_frac,fe_fraction_ues,c_rel,alpha_start,step_ratio,gamma,sigma0_k,"
       "lambda_mult,init_radius,c0_source")
RECIPES = {
    # UES: ppo_g12 as provided (inbox 009/016/017/018, identical parameters)
    "ppo_g12": {"engines": ["ues"], "kind": "train_ues",
                "label": "ppo_g12_s{seed}",
                "params": {"authority": G12, "depth": 2, "det_eval_every": 50,
                           "det_eval_seeds": 16, "entropy_coef": 0.01,
                           "episodes_per_update": 32, "explore": "anneal",
                           "final_segment": "rest", "init": "ref", "lr": 0.0003,
                           "updates": 900, "width": 128}},
    # residual engines: the e10 MLP recipe (inbox 021/025/030) ...
    "ppo_res_e10": {"engines": ["bipop", "bipopa", "lshade", "jso"], "kind": "train_tf",
                    "label": "ppo_res_e10_s{seed}_tf",
                    "params": {"action_scale": 1.0, "base": "static", "entropy_coef": 0.0,
                               "episodes_per_update": 32, "epochs": 10, "log_std_init": -1.0,
                               "reward_mode": "score", "updates": 600}},
    # ... and the LSTM recipe (inbox 028)
    "ppo_res_lstm": {"engines": ["bipop", "bipopa", "lshade", "jso"], "kind": "train_tf",
                     "label": "ppo_res_lstm_s{seed}_tf",
                     "params": {"action_scale": 1.0, "base": "static", "depth": 2,
                                "entropy_coef": 0.0, "episodes_per_update": 32, "epochs": 10,
                                "log_std_init": -1.0, "lstm_units": 64,
                                "minibatch_episodes": 8, "policy": "lstm",
                                "reward_mode": "score", "updates": 600, "width": 64}},
}


def recipes_for(algo):
    return [r for r, d in RECIPES.items() if algo in d["engines"]]


def rl_labels(algo):
    """(recipe, seed, deterministic label) of every cluster-trained arm of an engine."""
    return [(r, s, RECIPES[r]["label"].format(seed=s))
            for r in recipes_for(algo) for s in TRAIN_SEEDS_CLUSTER]


# ------------------------------------------------------------------ replay (E1)
# UES budget-clock sensitivity check: the three UES cells with the largest development-band gain
# in success rate of ppo_g12 over its own sched3 on the desktop (computed 2026-11-16 from
# results/cells/ues_*/eval_{ppo_g12,sched3}.json: F4 +0.77, f15 +0.55, f23 +0.27).
UES_BUDGET_CLOCK_FIDS = [1004, 15, 23]

# ------------------------------------------------------------------ campaign 2 (2026-11-18)
# Campaign 2 plan: X1 knob-level partial replay, X3 residual
# around the budget-matched tuned schedule (MLP only), X4 L-SHADE on BBOB f15-f24. Frozen here
# before any campaign-2 run; predictions in analytics/predictions-2026-11.md.
CELLS_X4 = {"lshade": [15, 16, 17, 18, 19, 20, 21, 22, 23, 24]}
TUNER_SEEDS_X4 = list(range(1, 10))  # t0 (static_best, sched3) exists from the desktop
KNOB_GROUPS = {  # X1: knob index groups; in-run = read while a local run is in progress
    "bipop": {"in": [0, 1], "rs": [2, 3]},   # sigma kick, tolerance scale | pop scale, regime
    "bipopa": {"in": [0, 1], "rs": [2, 3]},
}
# X3 base per cell: the budget-matched tuned schedule (R2bm) the first campaign's analysis chose
# on the extraction band (analytics/results/costs.csv; identical for both residual recipes).
X3_BASES = {
    ("bipop", 1004): "sched3", ("bipop", 1011): "sched3", ("bipop", 15): "sched3_t2",
    ("bipop", 16): "sched3_t2", ("bipop", 18): "sched3", ("bipop", 19): "sched3",
    ("bipop", 20): "sched3_t1", ("bipop", 21): "sched3_t1", ("bipop", 22): "sched3_t2",
    ("bipop", 23): "sched3_t2", ("bipop", 24): "sched3_t2",
    ("bipopa", 1007): "sched3_t2", ("bipopa", 1008): "sched3_t3", ("bipopa", 15): "sched3_t3",
    ("bipopa", 16): "sched3_t2", ("bipopa", 18): "sched3_t3", ("bipopa", 19): "sched3_t2",
    ("bipopa", 20): "sched3_t1", ("bipopa", 21): "sched3_t1", ("bipopa", 22): "sched3_t2",
    ("bipopa", 23): "sched3", ("bipopa", 24): "sched3_t3",
    ("jso", 1006): "sched3_t2", ("lshade", 1010): "sched3_t1",
}
X3_RECIPE = "ppo_ressched_e10"
RECIPES2 = {
    X3_RECIPE: {"engines": ["bipop", "bipopa", "lshade", "jso"], "kind": "train_tf",
                "label": "ppo_ressched_e10_s{seed}_tf",
                "params": {**RECIPES["ppo_res_e10"]["params"], "base": "schedule:<X3_BASES>"}},
}


# ------------------------------------------------------------------ campaign 3 (X5, 2026-11-19)
# UES-CMA-ES with in-run knobs ("ues13", mhrl/ues_inrun.py, uescmaes_rl/inrun.py): the threshold
# multiplier (UES), step-size kick and tolerance scale (CMA-ES), at checkpoints every 2 % of the
# budget, plus the g12 structural knobs at segment starts. Same 19 cells as campaign 1's UES;
# bars re-tuned over all knobs (t0 = tune_seed None, t1-t9); recipe = ppo_g12's parameters.
CELLS_X5 = {"ues13": list(CELLS["ues"])}
TUNER_SEEDS_X5 = list(range(1, 10))
KNOB_GROUPS["ues13"] = {"in": [9, 10, 11], "rs": list(range(9))}  # z: 9 g12 continuous + 3
X5_RECIPE = "ppo_g13"
RECIPES3 = {
    X5_RECIPE: {"engines": ["ues13"], "kind": "train_ues", "label": "ppo_g13_s{seed}",
                "params": {**RECIPES["ppo_g12"]["params"], "algo": "ues13"}},
}


# ------------------------------------------------------------------ campaign 4 (2026-11-20)
# H' for BIPOP / BIPOP-aCMA: restart-clock replays (mhrl/replay.py event_tables) of campaign 1's
# e10 and LSTM arms and campaign 2's ppo_ressched_e10 arms. Evaluation only.
EVENT_CELLS = [(a, f) for a in ("bipop", "bipopa") for f in CELLS[a]]
EVENT_LABELS = ("rpev", "prinev", "prrsev")


def x5_cell_list():
    return [(a, f) for a, fs in CELLS_X5.items() for f in fs]


def x4_cell_list():
    return [(a, f) for a, fs in CELLS_X4.items() for f in fs]


def all_cell_list():
    """Both campaigns' engine-cells (43 + the ten X4 cells)."""
    return cell_list() + x4_cell_list()


def all_cell_list3():
    """Campaigns 1-3: 43 + 10 (X4) + 19 (X5, engine ues13)."""
    return all_cell_list() + x5_cell_list()


def rl_labels3(algo):
    if algo not in CELLS_X5:
        return []
    return [(X5_RECIPE, s, RECIPES3[X5_RECIPE]["label"].format(seed=s)) for s in TRAIN_SEEDS_CLUSTER]


def rl_labels2(algo, fid):
    """Campaign-2 trained arms of a cell (X3), (recipe, seed, deterministic label)."""
    if (algo, fid) not in X3_BASES:
        return []
    return [(X3_RECIPE, s, RECIPES2[X3_RECIPE]["label"].format(seed=s)) for s in TRAIN_SEEDS_CLUSTER]


def all_rl_labels(algo, fid):
    return rl_labels(algo) + rl_labels2(algo, fid) + rl_labels3(algo)


def all_recipes_for(algo, fid):
    return (recipes_for(algo) + ([X3_RECIPE] if (algo, fid) in X3_BASES else [])
            + ([X5_RECIPE] if algo in CELLS_X5 else []))


def recipe_params(recipe):
    return (RECIPES.get(recipe) or RECIPES2.get(recipe) or RECIPES3[recipe])["params"]


# ------------------------------------------------------------------ analysis
BOOTSTRAP_SEED = 20261117
BOOTSTRAP_REPS = 10_000


def build():
    return {
        "doc": "claude/analytics-paper-experiments-2026-11.md (v3, 2026-11-16); mhrl/ledger.py",
        "dimension": DIM,
        "cells": {a: list(fs) for a, fs in CELLS.items()},
        "n_engine_cells": len(cell_list()),
        "bands": {
            "development": "mhrl.suites.test_pairs: BBOB 1-15 x 4 (seed 100000*iid + r); CEC'22 "
                           "official instance x 60 (seeds 0-59). Desktop results; supplement.",
            "extraction": {"runs": bands.EXTRACTION_RUNS,
                           "instance_draw": f"default_rng([{bands.EXTRACTION_DRAW_SEED}, fid])"
                                            ".choice(training instances 1001-2000, 60, no replacement)",
                           "seed": f"{bands.EXTRACTION_SEED_BASE} + k"},
            "confirmation": {"bbob": {"instances": [bands.CONF_BBOB_INSTANCES[0],
                                                    bands.CONF_BBOB_INSTANCES[-1]],
                                      "runs": bands.CONF_BBOB_RUNS, "seed": "100000*iid + r"},
                             "cec22": {"instance": 0, "runs": bands.CONF_CEC_RUNS,
                                       "seed": f"{bands.CONF_CEC_SEED_BASE} + r"}},
            "confirmation_regen": {"cec22": {"instances": [bands.REGEN_CEC_INSTANCES[0],
                                                           bands.REGEN_CEC_INSTANCES[-1]],
                                             "runs": bands.REGEN_CEC_RUNS,
                                             "seed": "100000*iid + r"}},
        },
        "tuners": {
            "K": K_TUNE, "desktop": TUNER_SEEDS_DESKTOP, "cluster": TUNER_SEEDS_CLUSTER,
            "labels": "t0 = static / sched3 (tune_seed None); tN = static_tN / sched3_tN",
            "derivation": "static: default_rng([1234+fid, N]), Sobol seed fid + 100003 N; "
                          "sched3: default_rng([4321+97 fid+K, N]), CMA seed 10 fid + K + 100003 N, "
                          "warm start static_tN",
        },
        "training": {
            "desktop_seeds": TRAIN_SEEDS_DESKTOP, "cluster_seeds": TRAIN_SEEDS_CLUSTER,
            "recipes": RECIPES,
            "episode_streams": "TF arms: episode n of seed s draws (instance, seed) from "
                               "default_rng([s, n, 7]); UES: rollout.episode_seed(s, n) = "
                               "(s*1000003 + n*2654435761) mod (2^31 - 1)",
        },
        "replay": {"extraction": "deterministic <src> and sampled <src>_stoch on the extraction band",
                   "arms": {"rpmed": "R3a median", "rpyoke": "R3b yoked (test run i <- extraction run i mod 60)",
                            "rpmean": "R1' pooled time-average", "rpmedb": "R3a, budget clock (UES)"},
                   "ues_budget_clock_fids": UES_BUDGET_CLOCK_FIDS},
        "budget_matched_bar": "k = floor(training episodes / mean evaluation runs of one tuning "
                              "chain (static + sched3)); among the static and sched3 arms of tuner "
                              "seeds t0..t(k-1), the one with the lowest mean portfolio score on the "
                              "extraction band; reported on the confirmation bands",
        "campaign2": {
            "doc": "claude/analytics-paper-extension-plan-2026-11.md; analytics/predictions-2026-11.md",
            "x4_cells": {a: list(fs) for a, fs in CELLS_X4.items()},
            "x4_tuner_seeds": TUNER_SEEDS_X4,
            "x1_knob_groups": KNOB_GROUPS,
            "x1_arms": {"prin": "det policy, in-run knobs replaced by their median replay",
                        "prrs": "det policy, restart-level knobs replaced by their median replay",
                        "prinyk": "sampled policy, in-run knobs yoked to extraction run i mod n",
                        "prrsyk": "sampled policy, restart-level knobs yoked"},
            "x3_recipe": RECIPES2,
            "x3_bases": {f"{a}/{tag(f)}": v for (a, f), v in sorted(X3_BASES.items())},
            "training_seeds": TRAIN_SEEDS_CLUSTER,
        },
        "campaign3": {
            "doc": "claude/analytics-paper-extension-plan-2026-11.md (X5); analytics/predictions-x5-2026-11.md",
            "x5_cells": {a: list(fs) for a, fs in CELLS_X5.items()},
            "x5_tuner_seeds": [None] + TUNER_SEEDS_X5,
            "x5_knob_groups": KNOB_GROUPS["ues13"],
            "x5_recipe": RECIPES3,
            "inrun": {"interval_frac": 0.02, "thr": "4**z x threshold schedule",
                      "kick": "sigma *= 2**z at a CMA-ES checkpoint",
                      "tol": "tolx, tolfunrel, tolxstagnation x 10**(6z)"},
            "x5_arms": ["rpmed", "rpev", "rpyoke", "rpmean", "prin", "prrs", "prinyk",
                        "prrsyk", "prinev", "prrsev"],
        },
        "campaign4": {
            "doc": "analytics/predictions-c4-2026-11.md",
            "cells": [f"{a}/{tag(f)}" for a, f in EVENT_CELLS],
            "sources": ["ppo_res_e10_s{3,4,5}_tf", "ppo_res_lstm_s{3,4,5}_tf",
                        "ppo_ressched_e10_s{3,4,5}_tf"],
            "arms": {"rpev": "every knob from the restart-clock tables",
                     "prinev": "in-run knobs from table_in[restart][decision in restart]",
                     "prrsev": "restart-level knobs from table_rs[next restart]"},
            "restart_cap": 20,
        },
        "analysis": {"bootstrap_seed": BOOTSTRAP_SEED, "bootstrap_reps": BOOTSTRAP_REPS,
                     "resampling_unit": "instance (multi-instance bands), run (CEC'22 official)"},
    }


def ledger_matches_file():
    if not LEDGER_FILE.exists():
        return False
    return json.loads(LEDGER_FILE.read_text()) == json.loads(json.dumps(build()))


# ------------------------------------------------------------------ checks
def _existing_pairs():
    """{suite: set((iid, seed))} over every eval/xeval file of the repository's results."""
    out = {"bbob": set(), "cec22": set(), "synth": set()}
    for f in (ROOT / "results" / "cells").glob("*/*eval_*.json"):
        try:
            e = json.loads(f.read_text())
        except Exception:
            continue
        s = suite_of(e["fid"])
        for r in e.get("runs", []):
            out[s].add((int(r["iid"]), int(r["seed"])))
    return out


def _tf_stream(seed, n_episodes, iids):
    pairs = set()
    for n in range(n_episodes):
        rng = np.random.default_rng([seed, n, 7])
        iid = int(iids[int(rng.integers(len(iids)))])
        pairs.add((iid, int(rng.integers(0, 2**31 - 1))))
    return pairs


def _ues_stream(seed, n_episodes):
    idx = np.arange(n_episodes, dtype=np.uint64)
    M = np.uint64(2**31 - 1)
    return set(((np.uint64(seed * 1_000_003 % (2**31 - 1)) + (idx * np.uint64(2_654_435_761 % (2**31 - 1))) % M) % M)
               .astype(np.int64).tolist())


def check(verbose=True):
    problems = []
    existing = _existing_pairs()
    used_iids = {s: {i for i, _ in p} for s, p in existing.items()}
    fids = sorted({f for _, f in all_cell_list3()})
    for fid in fids:
        s = suite_of(fid)
        dev = set(test_pairs(fid))
        sets = {b: set(bands.band_pairs(fid, b)) for b in bands.bands_for(fid) + ["extraction"]}
        names = list(sets)
        for i, a in enumerate(names):
            if sets[a] & dev:
                problems.append(f"{tag(fid)}: {a} overlaps the development band")
            if sets[a] & existing[s]:
                problems.append(f"{tag(fid)}: {a} reuses (instance, seed) pairs of existing results")
            for b in names[i + 1:]:
                if sets[a] & sets[b]:
                    problems.append(f"{tag(fid)}: {a} and {b} overlap")
        for b in bands.bands_for(fid):
            iids = {i for i, _ in sets[b]}
            if s != "cec22" or b == "confirmation_regen":
                if iids & used_iids[s]:
                    problems.append(f"{tag(fid)}: {b} instances already used {sorted(iids & used_iids[s])[:5]}")
                if iids & set(train_instances(fid)) or iids & {i for i, _ in dev}:
                    problems.append(f"{tag(fid)}: {b} instances overlap training or development")
        if not {i for i, _ in sets["extraction"]} <= set(train_instances(fid)):
            problems.append(f"{tag(fid)}: extraction instances outside the training range")
    ext_seeds = {s for _, s in bands.band_pairs(15, "extraction")}
    for name, rec in {**RECIPES, **RECIPES2, **RECIPES3}.items():
        n_ep = rec["params"]["updates"] * rec["params"]["episodes_per_update"]
        for seed in TRAIN_SEEDS_CLUSTER:
            if rec["kind"] == "train_ues":
                hit = _ues_stream(seed, n_ep + 1000) & ext_seeds
            else:
                hit = {sd for _, sd in _tf_stream(seed, n_ep, list(range(1001, 2001)))} & ext_seeds
            if hit:
                problems.append(f"{name} seed {seed}: training stream contains extraction seeds {sorted(hit)}")
    if not ledger_matches_file():
        problems.append(f"{LEDGER_FILE.relative_to(ROOT)} is missing or differs from mhrl/ledger.py "
                        "(python -m mhrl.ledger --write, then commit)")
    if verbose:
        n_pairs = sum(len(v) for v in existing.values())
        print(f"ledger: {len(cell_list())} engine-cells, {len(fids)} functions; checked against "
              f"{n_pairs} existing (instance, seed) pairs")
        print("ledger OK" if not problems else "ledger PROBLEMS:\n  " + "\n  ".join(problems))
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.write:
        LEDGER_FILE.parent.mkdir(parents=True, exist_ok=True)
        LEDGER_FILE.write_text(json.dumps(build(), indent=1) + "\n")
        print(f"wrote {LEDGER_FILE.relative_to(ROOT)}")
    if a.check or not a.write:
        sys.exit(1 if check() else 0)


if __name__ == "__main__":
    main()
