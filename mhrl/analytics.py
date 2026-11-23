"""Analysis of the analytics campaign (2026-11-16; experiments doc §5.5, §6, §7.7).
Committed before stage C: every comparison, bar and statistic below is fixed before any
confirmation-band result exists.

    python -m mhrl.analytics [--out DIR] [--smoke]       # default DIR: $MHRL_RUN/analysis

Reads $MHRL_RESULTS/cells/<cell>/{extraction,confirmation,confirmation_regen}/eval_<label>.json.

Scoring (design §4): per run R = -log10(max(error, 1e-8)) (= -final_log_err, so 8 = solved),
success = error <= 1e-8, evaluations-to-target (ETT) = evaluations used when solved (tie-break).
The portfolio score (with the speed bonus) is used only where the tuners and RL used it: to
select the budget-matched bars on the extraction band.

Rungs: R0 default; R1 static, static_t1..t9; R2 sched3, sched3_t1..t9; per trained arm <src>
(recipe x training seed 3-5): R4 det <src>, R4 sampled <src>_stoch, R3a rpmed_<src>,
R3b rpyoke_<src>, R1' rpmean_<src> (+ R3a budget clock rpmedb_<src>, UES F4, f15, f23).

Bars (selected on the EXTRACTION band, by mean portfolio score, never on a test band):
  R1bm / R2bm   best static / best sched3 among tuner seeds t0..t(k-1)
  Tbm           best of those 2k configurations (the budget-matched tuned bar, E2)
  T10           best of all 20 tuned configurations (ten chains: the strongest bar)
  k = floor(training episodes of one RL training / mean evaluation runs of one tuning chain),
  per engine-cell; capped at the tuner seeds present.
The tuned bars are also reported as distributions (condition 1): min / median / max over the
10 static and the 10 sched3 arms, and the rank of every RL arm within the 20 tuned arms.

Comparisons (each a paired difference on the band's (instance, seed) pairs, mean R and success
rate, 95% percentile intervals from a paired bootstrap that resamples instances (runs on the
single official CEC'22 instance), B = 10,000, seed ledger.BOOTSTRAP_SEED):
  configuration     R1bm - R0
  schedule_tuned    R2bm - R1bm
  schedule_replay   R3a  - R1bm
  discovery         R3a  - R2bm
  feedback_det      R4det - R3a
  feedback_sampled  R4sampled - R3b
  noise             R3b  - R3a
  policy_mean       R1'  - R1bm
  beyond_mean       R4det - R1'
  vs_bar_det        R4det - Tbm          vs_bar_sampled  R4sampled - Tbm
  vs_best10_det     R4det - T10          total_det       R4det - R0
  clock             R3a(budget clock) - R3a          (UES F4, f15, f23)
Outputs: runs.csv.gz, arms.csv, tuned_bars.csv, gains.csv, costs.csv, ladder.md.

Campaign 2 (--campaign2; 2026-11-18, campaign 2 plan; committed
before any campaign-2 run, predictions in analytics/predictions-2026-11.md). Adds the X4 cells
(L-SHADE, BBOB f15-f24), the X3 recipe ppo_ressched_e10 (residual around the R2bm schedule) and:
  partial_in_det      R4det - PRin       (in-run knobs replayed: what feedback on them buys)
  partial_rs_det      R4det - PRrs       (restart-level knobs replayed)
  partial_in_sampled  R4sampled - PRinyk     partial_rs_sampled  R4sampled - PRrsyk
  vs_schedule_det     R4det - R2bm       vs_schedule_sampled  R4sampled - R2bm
and time_dependence.csv (X2): per trained arm and knob, on its deterministic extraction-band
runs, the share of the applied action's variance that lies between decision indices (a pure
function of time would be 1) and within them (what depends on the run's state and instance).
Without the flag the output is exactly the first campaign's.

Campaign 3 (--campaign3, implies --campaign2; X5, 2026-11-19): adds engine ues13 (UES-CMA-ES
with in-run knobs) on campaign 1's 19 UES cells, recipe ppo_g13, and
  event_clock           R3ev - R3a      (does a segment/checkpoint clock replay better)
  feedback_event_det    R4det - R3ev    (feedback beyond the event-clock replay)
  partial_in_event_det  R4det - PRinev  partial_rs_event_det  R4det - PRrsev
plus x5_vs_g12.csv: per function and training seed, ues13/ppo_g13 minus ues/ppo_g12
(deterministic), and the two engines' T10 and budget-matched bars, paired on the same runs.
"""
import argparse
import csv
import gzip
import json
import math
import os
import zlib
from pathlib import Path

import numpy as np

from . import ledger
from .bands import bands_for
from .config import CELLS
from .suites import function_name, suite_of, tag

COMPARISONS = [  # (name, arm a, arm b): a - b; per trained arm unless the arms are tuned only
    ("configuration", "R1bm", "R0"),
    ("schedule_tuned", "R2bm", "R1bm"),
    ("schedule_replay", "R3a", "R1bm"),
    ("discovery", "R3a", "R2bm"),
    ("feedback_det", "R4det", "R3a"),
    ("feedback_sampled", "R4sampled", "R3b"),
    ("noise", "R3b", "R3a"),
    ("policy_mean", "R1p", "R1bm"),
    ("beyond_mean", "R4det", "R1p"),
    ("vs_bar_det", "R4det", "Tbm"),
    ("vs_bar_sampled", "R4sampled", "Tbm"),
    ("vs_best10_det", "R4det", "T10"),
    ("total_det", "R4det", "R0"),
    ("clock", "R3a_budget", "R3a"),
]
TUNED_ONLY = {"configuration", "schedule_tuned"}
COMPARISONS2 = [
    ("partial_in_det", "R4det", "PRin"),
    ("partial_rs_det", "R4det", "PRrs"),
    ("partial_in_sampled", "R4sampled", "PRinyk"),
    ("partial_rs_sampled", "R4sampled", "PRrsyk"),
    ("vs_schedule_det", "R4det", "R2bm"),
    ("vs_schedule_sampled", "R4sampled", "R2bm"),
]
CAMPAIGN2 = False  # set by main(--campaign2)
CAMPAIGN3 = False  # set by main(--campaign3)
CAMPAIGN4 = False  # set by main(--campaign4): restart-clock rungs for BIPOP / BIPOP-aCMA too


def event_algos():
    return ({"ues13"} if CAMPAIGN3 else set()) | ({"bipop", "bipopa"} if CAMPAIGN4 else set())
COMPARISONS3 = [
    ("event_clock", "R3ev", "R3a"),
    ("feedback_event_det", "R4det", "R3ev"),
    ("partial_in_event_det", "R4det", "PRinev"),
    ("partial_rs_event_det", "R4det", "PRrsev"),
]
EVENT_RUNGS = (("rpev_", "R3ev"), ("prinev_", "PRinev"), ("prrsev_", "PRrsev"))
PARTIAL_RUNGS = (("prinyk_", "PRinyk"), ("prrsyk_", "PRrsyk"), ("prin_", "PRin"), ("prrs_", "PRrs"))


def comparisons():
    return COMPARISONS + (COMPARISONS2 if CAMPAIGN2 else []) + (COMPARISONS3 if CAMPAIGN3 else [])
STATIC_RUNS = (128 + 1) * 8  # tune_static screening with the default parameters; + 32 per refined


# ------------------------------------------------------------------ loading
def load_eval(cell, band, label):
    f = CELLS / cell / band / f"eval_{label}.json"
    return json.loads(f.read_text()) if f.exists() else None


def run_arrays(ev):
    """Runs of an eval sorted by (iid, seed): keys, R, success, ETT (nan if unsolved), score."""
    runs = sorted(ev["runs"], key=lambda r: (r["iid"], r["seed"]))
    keys = [(int(r["iid"]), int(r["seed"])) for r in runs]
    R = np.array([-float(r["final_log_err"]) for r in runs])
    S = np.array([bool(r["solved"]) for r in runs], dtype=float)
    E = np.array([float(r["nfe"]) if r["solved"] else np.nan for r in runs])
    return keys, R, S, E, np.array([float(r["score"]) for r in runs])


def chain_runs(cell, n):
    """Evaluation runs spent by tuning chain t<n> (static + sched3), from the tuner outputs."""
    st = CELLS / cell / ("static_best.json" if n == 0 else f"static_t{n}.json")
    sc = CELLS / cell / ("schedule_sched3.json" if n == 0 else f"schedule_sched3_t{n}.json")
    if not (st.exists() and sc.exists()):
        return None
    s, c = json.loads(st.read_text()), json.loads(sc.read_text())
    return STATIC_RUNS + 32 * len(s.get("refine", [])) + int(c.get("train_runs_used", 0))


def training_episodes(recipe):
    p = ledger.recipe_params(recipe)
    n = p["updates"] * p["episodes_per_update"]
    if p.get("det_eval_every"):
        n += (p["updates"] // p["det_eval_every"]) * p.get("det_eval_seeds", 0)
    return n


# ------------------------------------------------------------------ statistics
def bootstrap(keys, d, s, key_name, reps=None):
    """Paired bootstrap of mean(d) and mean(s) over units (instances; runs if one instance)."""
    reps = reps or ledger.BOOTSTRAP_REPS
    iids = np.array([k[0] for k in keys])
    units = np.unique(iids)
    if len(units) == 1:  # single instance: the run is the unit
        u = np.arange(len(keys))
    else:
        u = np.searchsorted(units, iids)
    U = int(u.max()) + 1
    cnt = np.bincount(u, minlength=U).astype(float)
    sd = np.bincount(u, weights=d, minlength=U)
    ss = np.bincount(u, weights=s, minlength=U)
    rng = np.random.default_rng([ledger.BOOTSTRAP_SEED, zlib.crc32(key_name.encode())])
    idx = rng.integers(0, U, size=(reps, U))
    n = cnt[idx].sum(1)
    bd, bs = sd[idx].sum(1) / n, ss[idx].sum(1) / n
    q = lambda x: (float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5)))  # noqa: E731
    return float(d.mean()), q(bd), float(s.mean()), q(bs)


# ------------------------------------------------------------------ one cell
def analyse_cell(algo, fid, smoke, writers):
    cell = f"{algo}_{tag(fid)}_d{ledger.DIM}"
    r1, r2 = ledger.tuned_labels()
    if smoke:  # the smoke campaign tunes t0 and one cluster seed only
        from .cluster import SMOKE2_X4, _tuned_labels, _x4_tuned_labels
        s1, s2 = (_x4_tuned_labels(True) if (algo, fid) in SMOKE2_X4 or algo == "ues13"
                  else _tuned_labels(algo, True))
        r1 = [l if l in s1 else None for l in r1]
        r2 = [l if l in s2 else None for l in r2]
    rl = ledger.all_rl_labels(algo, fid) if CAMPAIGN2 else ledger.rl_labels(algo)
    if smoke and CAMPAIGN2:  # the smoke trains X3 on its own two cells only
        from .cluster import SMOKE2_X3
        rl = (ledger.rl_labels(algo) + ledger.rl_labels3(algo)
              + (ledger.rl_labels2(algo, fid) if (algo, fid) in SMOKE2_X3 else []))
    if smoke:
        rl = [a for a in rl if a[1] == ledger.TRAIN_SEEDS_CLUSTER[0]]
    costs = {n: chain_runs(cell, n) for n in range(ledger.K_TUNE)}
    have = [n for n in range(ledger.K_TUNE) if r1[n] and r2[n]
            and load_eval(cell, "extraction", r1[n]) and load_eval(cell, "extraction", r2[n])]
    r1, r2 = [l for l in r1 if l], [l for l in r2 if l]
    r1_all, r2_all = ledger.tuned_labels()
    mean_chain = np.mean([c for c in costs.values() if c]) if any(costs.values()) else None
    out = {"cell": cell, "algo": algo, "fid": fid, "bands": {}, "missing": []}
    # ---- bars, selected on the extraction band
    ext = {l: load_eval(cell, "extraction", l) for l in r1 + r2}
    r1, r2 = r1_all, r2_all  # indexable by tuner seed below; absent labels are skipped
    bars = {}
    for recipe in (ledger.all_recipes_for(algo, fid) if CAMPAIGN2 else ledger.recipes_for(algo)):
        k = max(1, int(training_episodes(recipe) // mean_chain)) if mean_chain else 1
        k = min(k, len(have))
        pick = lambda labels: min(labels, key=lambda l: ext[l]["score_mean"]) if labels else None  # noqa: E731
        seeds_k = have[:k]
        bars[recipe] = {
            "k": k, "R1bm": pick([r1[n] for n in seeds_k]), "R2bm": pick([r2[n] for n in seeds_k]),
            "Tbm": pick([r1[n] for n in seeds_k] + [r2[n] for n in seeds_k]),
            "T10": pick([r1[n] for n in have] + [r2[n] for n in have])}
        writers["costs"].writerow({
            "cell": cell, "recipe": recipe, "training_episodes": training_episodes(recipe),
            "mean_chain_runs": None if mean_chain is None else round(float(mean_chain)),
            "k_budget_matched": k, "chains_available": len(have),
            "R1bm": bars[recipe]["R1bm"], "R2bm": bars[recipe]["R2bm"],
            "Tbm": bars[recipe]["Tbm"], "T10": bars[recipe]["T10"]})
    for band in bands_for(fid):
        evs = {}
        labels = ["default"] + r1 + r2
        for _, _, src in rl:
            labels += [src, src + "_stoch", f"rpmed_{src}", f"rpyoke_{src}", f"rpmean_{src}",
                       f"rpmedb_{src}"]
            if CAMPAIGN2 and algo in ledger.KNOB_GROUPS:
                labels += [f"{p}{src}" for p, _ in PARTIAL_RUNGS]
            if algo in event_algos():
                labels += [f"{p}{src}" for p, _ in EVENT_RUNGS]
        ref_keys = None
        for l in labels:
            ev = load_eval(cell, band, l)
            if ev is None:
                expected = (not l.startswith("rpmedb_")
                            or (algo == "ues" and fid in ledger.UES_BUDGET_CLOCK_FIDS))
                if smoke and (l in r1 or l in r2) and l not in ext:
                    expected = False
                if expected:
                    out["missing"].append(f"{band}/{l}")
                continue
            keys, R, S, E, P = run_arrays(ev)
            if ref_keys is None:
                ref_keys = keys
            elif keys != ref_keys:
                out["missing"].append(f"{band}/{l} (different pairs; skipped)")
                continue
            evs[l] = (R, S, E, P)
            for (iid, sd), rr, ss, ee in zip(keys, R, S, E):
                writers["runs"].writerow([cell, algo, fid, band, l, iid, sd, f"{rr:.6g}", int(ss),
                                          "" if math.isnan(ee) else int(ee)])
        if ref_keys is None:
            continue

        def rung_of(l):
            if l == "default":
                return "R0"
            if l in r1:
                return "R1"
            if l in r2:
                return "R2"
            for p, r in (("rpmedb_", "R3a_budget"), ("rpmed_", "R3a"), ("rpyoke_", "R3b"),
                         ("rpmean_", "R1p")) + PARTIAL_RUNGS + EVENT_RUNGS:
                if l.startswith(p):
                    return r
            return "R4sampled" if l.endswith("_stoch") else "R4det"

        for l, (R, S, E, P) in evs.items():
            writers["arms"].writerow({
                "cell": cell, "algo": algo, "fid": fid, "function": function_name(fid),
                "band": band, "label": l, "rung": rung_of(l), "n": len(R),
                "success": round(float(S.mean()), 4), "R_mean": round(float(R.mean()), 4),
                "R_median": round(float(np.median(R)), 4),
                "ETT_median": None if np.all(np.isnan(E)) else int(np.nanmedian(E)),
                "score_mean": round(float(P.mean()), 4)})
        # ---- tuned distributions + rank of each RL arm
        dist = {}
        for name, labs in (("R1", r1), ("R2", r2)):
            m = [float(evs[l][0].mean()) for l in labs if l in evs]
            sr = [float(evs[l][1].mean()) for l in labs if l in evs]
            dist[name] = m
            if m:
                writers["bars"].writerow({
                    "cell": cell, "band": band, "rung": name, "K": len(m),
                    "R_min": round(min(m), 4), "R_median": round(float(np.median(m)), 4),
                    "R_max": round(max(m), 4), "success_min": round(min(sr), 4),
                    "success_median": round(float(np.median(sr)), 4),
                    "success_max": round(max(sr), 4), "label": "", "rank_in_tuned": ""})
        tuned_means = dist["R1"] + dist["R2"]
        for _, _, src in rl:
            for l in (src, src + "_stoch"):
                if l in evs and tuned_means:
                    m = float(evs[l][0].mean())
                    writers["bars"].writerow({
                        "cell": cell, "band": band, "rung": rung_of(l), "label": l,
                        "K": len(tuned_means), "R_median": round(m, 4),
                        "success_median": round(float(evs[l][1].mean()), 4),
                        "rank_in_tuned": round(float(np.mean([t < m for t in tuned_means])), 4)})
        # ---- paired comparisons
        bres = {}
        for recipe, seed, src in [("-", None, None)] + rl:
            names = {"R0": "default", "R3a": f"rpmed_{src}", "R3b": f"rpyoke_{src}",
                     "R1p": f"rpmean_{src}", "R3a_budget": f"rpmedb_{src}", "R4det": src,
                     "R4sampled": f"{src}_stoch"}
            names.update({r: f"{p}{src}" for p, r in PARTIAL_RUNGS + EVENT_RUNGS})
            b = bars[recipe if recipe != "-" else (ledger.recipes_for(algo) or ledger.all_recipes_for(algo, fid))[0]]
            names.update({x: b[x] for x in ("R1bm", "R2bm", "Tbm", "T10")})
            for comp, a, c in comparisons():
                if (recipe == "-") != (comp in TUNED_ONLY):
                    continue
                la, lc = names.get(a), names.get(c)
                if la not in evs or lc not in evs:
                    continue
                key = f"{cell}|{band}|{comp}|{recipe}|{seed}"
                dR, ciR, dS, ciS = bootstrap(ref_keys, evs[la][0] - evs[lc][0],
                                             evs[la][1] - evs[lc][1], key)
                row = {"cell": cell, "algo": algo, "fid": fid, "band": band,
                       "comparison": comp, "recipe": recipe, "training_seed": seed,
                       "arm": la, "minus": lc, "dR": round(dR, 4), "dR_lo": round(ciR[0], 4),
                       "dR_hi": round(ciR[1], 4), "dSuccess": round(dS, 4),
                       "dSuccess_lo": round(ciS[0], 4), "dSuccess_hi": round(ciS[1], 4),
                       "n": len(ref_keys)}
                writers["gains"].writerow(row)
                bres.setdefault((comp, recipe), []).append(row)
        out["bands"][band] = {"arms": {l: (rung_of(l), float(v[1].mean()), float(v[0].mean()))
                                       for l, v in evs.items()}, "gains": bres}
    return out


# ------------------------------------------------------------------ X2: time dependence
def knob_group(algo, j):
    if algo in ledger.KNOB_GROUPS:
        return next(g for g, idx in ledger.KNOB_GROUPS[algo].items() if j in idx)
    return "rs" if algo == "ues" else "in"  # UES g12: restart-level; L-SHADE / jSO: in-run


def variance_shares(seqs):
    """seqs: list of (T_i, A) action arrays. Per knob: (total variance over every decision,
    between-index share, within-index share); shares sum to 1 (nan if the knob is constant)."""
    X = np.concatenate(seqs)
    t = np.concatenate([np.arange(len(s)) for s in seqs])
    tot = X.var(axis=0)
    mu = np.array([X[t == k].mean(axis=0) for k in range(t.max() + 1)])
    between = ((mu[t] - X.mean(axis=0)) ** 2).mean(axis=0)
    with np.errstate(invalid="ignore", divide="ignore"):
        b = np.where(tot > 0, between / tot, np.nan)
    return tot, b, 1 - b


def _shares_live(arr, kinds):
    """ues13: per knob, variance shares over the decisions where that knob acts, the knob's
    own decision count as the index (structural: segment decisions; thr: segment + UES
    checkpoints; kick: CMA-ES checkpoints; tol: segment + CMA-ES checkpoints)."""
    live = {0: set(range(9)) | {9, 11}, 1: {9}, 2: {10, 11}}
    A = arr.shape[2]
    tot, b, w = np.full(A, np.nan), np.full(A, np.nan), np.full(A, np.nan)
    for j in range(A):
        seqs = []
        for i in range(arr.shape[0]):
            rows = [arr[i, t, j] for t in range(arr.shape[1])
                    if kinds[i, t] >= 0 and j in live[int(kinds[i, t])]]
            if rows:
                seqs.append(np.array(rows, dtype=float)[:, None])
        if seqs:
            t_, b_, w_ = variance_shares(seqs)
            tot[j], b[j], w[j] = t_[0], b_[0], w_[0]
    return tot, b, w


def x5_vs_g12(runs_path, out_path, smoke):
    """ues13/ppo_g13 vs ues/ppo_g12 per function and training seed (deterministic), and the
    engines' T10 / budget-matched bars, paired on (iid, seed): same band pairs."""
    import pandas as pd
    df = pd.read_csv(runs_path)
    rows = []
    for fid in sorted(ledger.CELLS_X5["ues13"]):
        for band in sorted(df[df.fid == fid].band.unique()):
            d = df[(df.fid == fid) & (df.band == band)]
            for s in ledger.TRAIN_SEEDS_CLUSTER[:1] if smoke else ledger.TRAIN_SEEDS_CLUSTER:
                a = d[(d.algo == "ues13") & (d.label == f"ppo_g13_s{s}")]
                c = d[(d.algo == "ues") & (d.label == f"ppo_g12_s{s}")]
                m = a.merge(c, on=["iid", "seed"], suffixes=("_a", "_c"))
                if m.empty:
                    continue
                keys = list(zip(m.iid, m.seed))
                dm, (lo, hi), _, _ = bootstrap(keys, (m.R_a - m.R_c).to_numpy(),
                                               (m.solved_a - m.solved_c).to_numpy(float),
                                               f"x5/{fid}/{band}/{s}")
                rows.append({"fid": fid, "band": band, "training_seed": s,
                             "arm": f"ues13/ppo_g13_s{s}", "minus": f"ues/ppo_g12_s{s}",
                             "dR": round(dm, 4), "dR_lo": round(lo, 4), "dR_hi": round(hi, 4),
                             "n": len(m)})
    with open(out_path, "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]) if rows else ["fid"])
        wr.writeheader()
        wr.writerows(rows)
    return rows


def time_dependence(cells, smoke, path):
    from .replay import unpad
    rows = []
    for algo, fid in cells:
        cell = f"{algo}_{tag(fid)}_d{ledger.DIM}"
        rl = ledger.all_rl_labels(algo, fid)
        if smoke:
            rl = [x for x in rl if x[1] == ledger.TRAIN_SEEDS_CLUSTER[0]]
        for recipe, seed, src in rl:
            f = CELLS / cell / "extraction" / f"traj_{src}.npz"
            if not f.exists():
                continue
            with np.load(f) as z:
                arr = z["act64"] if "act64" in z.files else z["act"]
                kinds = z["act_kind"] if "act_kind" in z.files else None
            if kinds is not None:  # ues13: each knob on the decisions where it acts
                tot, b, w = _shares_live(arr, kinds)
                seqs = [None] * int(np.sum(kinds[:, 0] >= 0))
            else:
                seqs = [s for s in unpad(arr) if len(s)]
                if not seqs:
                    continue
                tot, b, w = variance_shares(seqs)
            for j in range(len(tot)):
                rows.append({"cell": cell, "algo": algo, "fid": fid, "recipe": recipe,
                             "training_seed": seed, "label": src, "knob": j,
                             "group": knob_group(algo, j), "n_runs": len(seqs),
                             "variance": round(float(tot[j]), 6),
                             "between_index_share": None if np.isnan(b[j]) else round(float(b[j]), 4),
                             "within_index_share": None if np.isnan(w[j]) else round(float(w[j]), 4)})
    with open(path, "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]) if rows else ["cell"])
        wr.writeheader()
        wr.writerows(rows)
    return rows


# ------------------------------------------------------------------ report
def _fmt(rows):
    """'+0.12* / -0.03 / ...' over training seeds (* = interval excludes 0)."""
    return " / ".join(f"{r['dR']:+.2f}{'*' if r['dR_lo'] > 0 or r['dR_hi'] < 0 else ''}"
                      for r in rows)


def ladder_md(results, smoke):
    L = ["# Attribution ladder" + (" (SMOKE: mini budget, not results)" if smoke else ""), "",
         "Mean R = -log10(max(error, 1e-8)) (8 = solved) and success rate per rung; gains are "
         "paired differences in mean R per training seed (3/4/5), * = 95% bootstrap interval "
         "excludes 0. Full numbers: gains.csv, arms.csv, tuned_bars.csv.", ""]
    count = {}
    for res in results:
        for band, b in res["bands"].items():
            arms = b["arms"]
            L += [f"## {res['cell']} ({function_name(res['fid'])}), {band}", "",
                  "| rung | arm | success | mean R |", "|---|---|---|---|"]
            for l in sorted(arms, key=lambda x: (0 if x == "default" else 1 if x.startswith("static")
                                                 else 2 if x.startswith("sched") else 3, x)):
                g, s, r = arms[l]
                L.append(f"| {g} | {l} | {s:.2f} | {r:.2f} |")
            L += ["", "| comparison | recipe | dR per seed |", "|---|---|---|"]
            for (comp, recipe), rows in sorted(b["gains"].items(),
                                               key=lambda x: ([c[0] for c in comparisons()].index(x[0][0]), x[0][1])):
                L.append(f"| {comp} | {recipe} | {_fmt(rows)} |")
                if comp in ("feedback_det", "feedback_sampled", "vs_bar_det", "discovery",
                            "partial_in_det", "partial_rs_det", "partial_in_sampled",
                            "partial_rs_sampled", "vs_schedule_det", "event_clock",
                            "feedback_event_det", "partial_in_event_det",
                            "partial_rs_event_det"):
                    c = count.setdefault((comp, recipe, band if band != "confirmation_regen" else band),
                                         [0, 0, 0])
                    for r in rows:
                        c[0] += 1
                        c[1] += r["dR_lo"] > 0
                        c[2] += r["dR_hi"] < 0
            if res["missing"]:
                L += ["", f"Missing: {', '.join(res['missing'][:12])}" +
                      (" ..." if len(res["missing"]) > 12 else "")]
            L.append("")
    L[4:4] = ["## Summary", "", "| comparison | recipe | band | arms (cell x seed) | interval > 0 | interval < 0 |",
              "|---|---|---|---|---|---|"] + [
        f"| {c} | {r} | {b} | {v[0]} | {v[1]} | {v[2]} |" for (c, r, b), v in sorted(count.items())] + [""]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=None)
    ap.add_argument("--smoke", action="store_true", help="the preflight's smoke cells only")
    ap.add_argument("--campaign2", action="store_true", help="both campaigns (X1-X4)")
    ap.add_argument("--campaign3", action="store_true", help="campaigns 1-3 (X1-X5)")
    ap.add_argument("--campaign4", action="store_true",
                    help="campaigns 1-4 (+ restart-clock replays for BIPOP / BIPOP-aCMA)")
    a = ap.parse_args()
    global CAMPAIGN2, CAMPAIGN3, CAMPAIGN4
    CAMPAIGN4 = a.campaign4
    CAMPAIGN3 = a.campaign3 or a.campaign4
    CAMPAIGN2 = a.campaign2 or CAMPAIGN3
    out = Path(a.out) if a.out else Path(os.environ.get("MHRL_RUN", ".")) / "analysis"
    out.mkdir(parents=True, exist_ok=True)
    if a.smoke:
        from .cluster import SMOKE_CELLS
        from .cluster import SMOKE2_X4
        from .cluster import SMOKE3
        cells = (SMOKE_CELLS + SMOKE2_X4 if CAMPAIGN4 else
                 SMOKE3 if CAMPAIGN3 else SMOKE_CELLS + (SMOKE2_X4 if CAMPAIGN2 else []))
    else:
        cells = (ledger.all_cell_list3() if CAMPAIGN3 else
                 ledger.all_cell_list() if CAMPAIGN2 else ledger.cell_list())
    fields = {
        "arms": ["cell", "algo", "fid", "function", "band", "label", "rung", "n", "success",
                 "R_mean", "R_median", "ETT_median", "score_mean"],
        "bars": ["cell", "band", "rung", "label", "K", "R_min", "R_median", "R_max", "success_min",
                 "success_median", "success_max", "rank_in_tuned"],
        "gains": ["cell", "algo", "fid", "band", "comparison", "recipe", "training_seed", "arm",
                  "minus", "dR", "dR_lo", "dR_hi", "dSuccess", "dSuccess_lo", "dSuccess_hi", "n"],
        "costs": ["cell", "recipe", "training_episodes", "mean_chain_runs", "k_budget_matched",
                  "chains_available", "R1bm", "R2bm", "Tbm", "T10"],
    }
    files = {"arms": "arms.csv", "bars": "tuned_bars.csv", "gains": "gains.csv", "costs": "costs.csv"}
    handles, writers = [], {}
    for k, name in files.items():
        fh = open(out / name, "w", newline="")
        handles.append(fh)
        writers[k] = csv.DictWriter(fh, fieldnames=fields[k])
        writers[k].writeheader()
    gz = gzip.open(out / "runs.csv.gz", "wt", newline="")
    handles.append(gz)
    writers["runs"] = csv.writer(gz)
    writers["runs"].writerow(["cell", "algo", "fid", "band", "label", "iid", "seed", "R", "solved",
                              "ett"])
    results = [analyse_cell(al, f, a.smoke, writers) for al, f in cells]
    for fh in handles:
        fh.close()
    (out / "ladder.md").write_text(ladder_md(results, a.smoke))
    if CAMPAIGN2:
        time_dependence(cells, a.smoke, out / "time_dependence.csv")
    if CAMPAIGN3:
        x5_vs_g12(out / "runs.csv.gz", out / "x5_vs_g12.csv", a.smoke)
    n_missing = sum(len(r["missing"]) for r in results)
    print(f"analysis: {len(results)} engine-cells -> {out} "
          f"({n_missing} expected evaluations missing)")


if __name__ == "__main__":
    main()
