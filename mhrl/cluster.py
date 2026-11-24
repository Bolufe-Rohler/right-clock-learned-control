"""Cluster campaign of the analytics paper: manifests, slices, the slice runner, status
(2026-11-16; study plan, campaign 1).

Stages (each one array of whole-node tasks; a stage starts only when the previous is complete):
  A  tuner repetitions (static + sched3 chains, tuner seeds of mhrl/ledger.py) and trainings
     (3 cluster seeds x recipe x cell)
  B  extraction band: every trained arm, deterministic and sampled (replay sources), and every
     tuned arm (selection of the budget-matched bar)
  C  confirmation bands: every rung - R0, 10 x R1, 10 x R2, and per trained arm R4 det and
     sampled, R3a, R3b, R1' (+ R3a budget clock on three UES cells)
  D  aggregation (mhrl/analytics.py), one job

Run directory $MHRL_RUN (scratch). slurm/narval/lib.sh points MHRL_RESULTS / MHRL_MODELS /
MHRL_STATE into it.
  campaign/<stage>/manifest.jsonl  one line per unit of work:
                                   {"id", "stage", "cores", "resumable", "cost", "jobs": [...]}
                                   jobs run in order (a sched3 chain needs its static first)
  campaign/<stage>/slices.json     array task -> line ids, cost-balanced
  campaign/<stage>/done/<sha>.ok   one mark per finished job (a line is done when all its jobs are)
  campaign/<stage>/failed/<id>.txt last failure of a line (tail of its log)
  campaign/<stage>/logs/<id>.log   output of every job of the line
  campaign/timing.json             speed factor (cluster core-seconds per desktop core-second),
                                   written by the preflight timing pilot

    python -m mhrl.cluster manifest --stage A [--smoke]
    python -m mhrl.cluster slices   --stage A [--target-hours 2.0]
    python -m mhrl.cluster run      --stage A --task 7      # inside an array task
    python -m mhrl.cluster status   --stage A               # exit 0 = complete, 3 = not yet

A line runs through `python -m mhrl.run_job --job-file` (one process per job: the TF guard of
run_job applies), with MHRL_WORKERS = its cores. The runner keeps up to node_cores / cores lines
running at once, never starts a non-resumable line that cannot finish before the deadline, and
before the deadline stops resumable ones (SIGTERM: UES train.py finishes the update and saves;
TF trainings save every update) so a resubmitted task resumes them. Finished jobs are skipped.
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import math
import os
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

from . import ledger
from .bands import band_pairs, bands_for
from .config import ROOT
from .suites import tag

STAGES = ("A", "B", "C", "A2", "B2", "C2", "A3", "B3", "C3", "C4")  # C4: 2026-11-20
# A2-C2: campaign 2 (X1, X3, X4; 2026-11-18); A3-C3: campaign 3 (X5, engine ues13; 2026-11-19)
UES13_OVERHEAD = 1.3  # ues13 cost = ues cost x this (checkpoints, ~50 more network calls/run)
NODE_EFF = 0.7          # parallel efficiency assumed when converting core-seconds to wall time
EVAL_OVERHEAD = 100.0   # core-seconds per evaluation job (pool start-up, imports)
STOP_S = 240            # stop resumable lines this long before the deadline
TERM_GRACE = 90         # then SIGKILL the process group after this many seconds

TARGET_HOURS = {"A": 2.0, "B": 1.0, "C": 1.0, "A2": 2.0, "B2": 1.0, "C2": 1.0,
                "A3": 2.0, "B3": 1.0, "C3": 1.0, "C4": 1.0}
SMOKE3 = [("ues13", 15), ("ues13", 1004)]  # campaign-3 smoke cells  # shorter slices = more nodes = faster B, C

SMOKE_CELLS = [("ues", 15), ("ues", 1004), ("bipop", 16), ("bipopa", 1007), ("lshade", 1010)]
SMOKE_PARAMS = {
    "tune_static": {"n_candidates": 4, "screen_runs": 2, "top_k": 2, "refine_runs": 2},
    "tune_schedule": {"generations": 2, "runs": 2, "refine_runs": 2, "popsize": 4},
    "train_ues": {"updates": 2, "episodes_per_update": 4, "det_eval_every": 1, "det_eval_seeds": 2},
    "train_tf": {"updates": 2, "episodes_per_update": 4},
}
SMOKE2_X4 = [("lshade", 15)]                     # campaign-2 smoke: X4 cell
SMOKE2_X3 = [("bipop", 16), ("bipopa", 1007)]     # X3 + X1 cells (X3 base: sched3, t0)
SMOKE_RUNS = {"extraction": 6, "confirmation_bbob": 1, "confirmation_cec": 6, "confirmation_regen": 1}


def run_dir():
    r = os.environ.get("MHRL_RUN")
    if not r:
        raise SystemExit("MHRL_RUN is not set (slurm/narval/lib.sh sets it)")
    return Path(r)


def stage_dir(stage):
    d = run_dir() / "campaign" / stage
    for sub in ("done", "failed", "logs"):
        (d / sub).mkdir(parents=True, exist_ok=True)
    return d


def _sha(key):
    return hashlib.sha1(key.encode()).hexdigest()[:20]


# ------------------------------------------------------------------ desktop costs
_Q = None


def _queue():
    """{key: desktop wall seconds} of finished desktop jobs (results/queue_status.csv)."""
    global _Q
    if _Q is None:
        _Q = {}
        f = ROOT / "results" / "queue_status.csv"
        if f.exists():
            for r in csv.DictReader(f.open()):
                if r["status"] != "done" or not r["started"] or not r["finished"]:
                    continue
                t = (dt.datetime.strptime(r["finished"], "%Y-%m-%d %H:%M")
                     - dt.datetime.strptime(r["started"], "%Y-%m-%d %H:%M")).total_seconds()
                _Q[r["key"]] = max(t, 30.0)
    return _Q


def _median(xs, default):
    xs = sorted(xs)
    return xs[len(xs) // 2] if xs else default


def _desktop_workers():
    return 12  # settings.json on the desktop


def chain_cost(algo, fid):
    if algo == "ues13":
        return UES13_OVERHEAD * chain_cost("ues", fid)
    q, pre = _queue(), f"{algo}/{tag(fid)}/d20/"
    own = [q[k] for k in q if k.startswith(pre + "tune_static")]
    own += [q[k] for k in q if k.startswith(pre + "tune_schedule/sched3")]
    alg = [v for k, v in q.items() if k.startswith(algo + "/") and "/tune_s" in k]
    per_job = _median(own, _median(alg, 600.0))
    return 2 * per_job * _desktop_workers()


DESKTOP_RL = {"ppo_g12": ["ppo_g12", "ppo_g12_s1", "ppo_g12_s2"],
              "ppo_res_e10": ["ppo_res_e10_tf", "ppo_res_e10_s1_tf"],
              "ppo_res_lstm": ["ppo_res_lstm_tf"],
              "ppo_ressched_e10": ["ppo_res_e10_tf", "ppo_res_e10_s1_tf"]}  # X3: e10's cost


def train_cost(algo, fid, recipe):
    if algo == "ues13":
        return UES13_OVERHEAD * train_cost("ues", fid, "ppo_g12")
    q, pre = _queue(), f"{algo}/{tag(fid)}/d20/train/"
    own = [q[pre + v] for v in DESKTOP_RL[recipe] if pre + v in q]
    if own:
        return _median(own, 0) * _desktop_workers()
    if recipe == "ppo_res_lstm":
        return 1.15 * train_cost(algo, fid, "ppo_res_e10")
    alg = [v for k, v in q.items() if k.startswith(algo + "/") and
           any(k.endswith("/train/" + d) for d in DESKTOP_RL[recipe])]
    return _median(alg, 3 * 3600.0) * _desktop_workers()


def run_cost(algo, fid, label):
    """Desktop core-seconds per evaluation run of an arm (from the development-band evals)."""
    if algo == "ues13":
        lab = label.replace("ppo_g13", "ppo_g12")
        if lab.startswith(("rpev_", "prinev_", "prrsev_")):
            lab = "rpmed_" + lab.split("_", 1)[1]
        return UES13_OVERHEAD * run_cost("ues", fid, lab)
    d = ROOT / "results" / "cells" / f"{algo}_{tag(fid)}_d20"

    def per_run(lab):
        f = d / f"eval_{lab}.json"
        if f.exists():
            e = json.loads(f.read_text())
            return e["seconds"] * _desktop_workers() / max(1, e["n_runs"])
        return None

    stoch = label.endswith("_stoch")
    base = label.split("_", 1)[1] if label.startswith(("rp", "pr")) else label
    if base.startswith("static") or base.startswith("sched") or base == "default":
        cand = ["static" if base.startswith("static") else
                "sched3" if base.startswith("sched") else "default"]
    elif algo == "ues":
        cand = ["ppo_g12_stoch" if stoch else "ppo_g12"]
    else:
        lstm = "lstm" in base
        cand = ([f"ppo_res_lstm_tf{'_stoch' if stoch else ''}"] if lstm else []) + \
               [f"ppo_res_e10_tf{'_stoch' if stoch else ''}"]
    for c in cand + ["static", "default"]:
        v = per_run(c)
        if v is not None:
            return v
    return 5.0


# ------------------------------------------------------------------ manifests
def _eval(algo, fid, label, band, smoke):
    p = {"algo": algo, "fid": fid, "dim": ledger.DIM, "label": label, "band": band}
    if smoke:
        k = band if band != "confirmation" else (
            "confirmation_cec" if fid > 1000 else "confirmation_bbob")
        p["runs"] = SMOKE_RUNS[k]
    n = len(band_pairs(fid, band, p.get("runs")))
    job = {"key": f"{algo}/{tag(fid)}/eval/{band}/{label}", "kind": "eval", "params": p}
    return job, EVAL_OVERHEAD + n * run_cost(algo, fid, label)


def _line(stage, lid, jobs_costs, cores, resumable):
    return {"id": lid, "stage": stage, "cores": cores, "resumable": resumable,
            "cost": round(sum(c for _, c in jobs_costs), 1), "jobs": [j for j, _ in jobs_costs]}


def _tuner_seeds(algo, smoke):
    s = ledger.TUNER_SEEDS_CLUSTER["ues" if algo == "ues" else "mhrl"]
    return s[:1] if smoke else s


def _tuned_labels(algo, smoke):
    r1, r2 = ledger.tuned_labels()
    if smoke:
        keep = {0} | set(_tuner_seeds(algo, smoke))
        r1 = [l for i, l in enumerate(r1) if i in keep]
        r2 = [l for i, l in enumerate(r2) if i in keep]
    return r1, r2


def _rl(algo, smoke):
    arms = ledger.rl_labels(algo)
    return [a for a in arms if a[1] == ledger.TRAIN_SEEDS_CLUSTER[0]] if smoke else arms


def x3_base(algo, fid, smoke):
    return "sched3" if smoke else ledger.X3_BASES[(algo, fid)]


def _x3_cells(smoke):
    return SMOKE2_X3 if smoke else sorted(ledger.X3_BASES)


def _x1_cells(smoke):
    return [c for c in _x3_cells(smoke) if c[0] in ledger.KNOB_GROUPS]


def _x3_rl(algo, fid, smoke):
    arms = ledger.rl_labels2(algo, fid) or [
        (ledger.X3_RECIPE, s, ledger.RECIPES2[ledger.X3_RECIPE]["label"].format(seed=s))
        for s in ledger.TRAIN_SEEDS_CLUSTER]
    return arms[:1] if smoke else arms


def _x4_tuned_labels(smoke):
    r1, r2 = ledger.tuned_labels()
    keep = {0, ledger.TUNER_SEEDS_X4[0]} if smoke else set(range(len(r1)))
    return ([l for i, l in enumerate(r1) if i in keep], [l for i, l in enumerate(r2) if i in keep])


def _tune_line(stage, algo, fid, n, smoke):
    t, D = tag(fid), ledger.DIM
    ps = {"algo": algo, "fid": fid, "dim": D, "tune_seed": n}
    pr = {**ps, "label": f"sched3_t{n}", "phases": 3}
    if smoke:
        ps.update(SMOKE_PARAMS["tune_static"])
        pr.update(SMOKE_PARAMS["tune_schedule"])
    c = chain_cost(algo, fid) / 2
    return _line(stage, f"{stage}-tune-{algo}-{t}-t{n}", [
        ({"key": f"{algo}/{t}/tune_static/t{n}", "kind": "tune_static", "params": ps}, c),
        ({"key": f"{algo}/{t}/tune_schedule/sched3_t{n}", "kind": "tune_schedule",
          "params": pr}, c)], cores=32, resumable=False)


def _train_line(stage, algo, fid, recipe, seed, label, smoke):
    r = ledger.RECIPES.get(recipe) or ledger.RECIPES2[recipe]
    p = {**r["params"], "fid": fid, "dim": ledger.DIM, "variant": label, "seed": seed}
    if recipe == ledger.X3_RECIPE:
        p["base"] = "schedule:" + x3_base(algo, fid, smoke)
    if r["kind"] == "train_tf":
        p.update(algo=algo, save_every=1)
    if smoke:
        p.update(SMOKE_PARAMS[r["kind"]])
    return _line(stage, f"{stage}-train-{algo}-{tag(fid)}-{label}", [
        ({"key": f"{algo}/{tag(fid)}/train/{label}", "kind": r["kind"], "params": p},
         train_cost(algo, fid, recipe))], cores=32, resumable=True)


def _rl_labs(algo, fid, label, partial):
    labs = [label, label + "_stoch", f"rpmed_{label}", f"rpyoke_{label}", f"rpmean_{label}"]
    return labs + (_pr_labs(label) if partial and algo in ledger.KNOB_GROUPS else [])


def _pr_labs(label):
    return [f"{k}_{label}" for k in ("prin", "prrs", "prinyk", "prrsyk")]


def build_lines2(stage, smoke=False):
    """Campaign 2: A2 = X4 tuning chains
    t1-t9 and X4 trainings (e10, LSTM) + X3 trainings; B2 = extraction band of the new trained
    arms (det + sampled) and of X4's tuned arms; C2 = X4 ladder on the confirmation bands, X3
    arms with their replays and partial replays, and X1 partial replays of campaign 1's e10 and
    LSTM arms on the BIPOP / BIPOP-aCMA cells."""
    x4 = SMOKE2_X4 if smoke else ledger.x4_cell_list()
    lines = []
    for algo, fid in x4:
        t = tag(fid)
        rl = _rl(algo, smoke)
        if stage == "A2":
            seeds = ledger.TUNER_SEEDS_X4[:1] if smoke else ledger.TUNER_SEEDS_X4
            lines += [_tune_line("A2", algo, fid, n, smoke) for n in seeds]
            lines += [_train_line("A2", algo, fid, rc, s, l, smoke) for rc, s, l in rl]
        elif stage == "B2":
            for _, _, label in rl:
                lines.append(_line("B2", f"B2-ext-{algo}-{t}-{label}", [
                    _eval(algo, fid, label, "extraction", smoke),
                    _eval(algo, fid, label + "_stoch", "extraction", smoke)], cores=32,
                    resumable=False))
            r1, r2 = _x4_tuned_labels(smoke)
            lines.append(_line("B2", f"B2-tuned-{algo}-{t}",
                               [_eval(algo, fid, l, "extraction", smoke) for l in r1 + r2],
                               cores=32, resumable=False))
        else:
            r1, r2 = _x4_tuned_labels(smoke)
            for band in bands_for(fid):
                lines.append(_line("C2", f"C2-rungs-{algo}-{t}-{band}",
                                   [_eval(algo, fid, l, band, smoke) for l in ["default"] + r1 + r2],
                                   cores=32, resumable=False))
                for _, _, label in rl:
                    lines.append(_line("C2", f"C2-rl-{algo}-{t}-{label}-{band}",
                                       [_eval(algo, fid, l, band, smoke)
                                        for l in _rl_labs(algo, fid, label, False)],
                                       cores=32, resumable=False))
    for algo, fid in _x3_cells(smoke):
        t = tag(fid)
        for rc, s, label in _x3_rl(algo, fid, smoke):
            if stage == "A2":
                lines.append(_train_line("A2", algo, fid, rc, s, label, smoke))
            elif stage == "B2":
                lines.append(_line("B2", f"B2-ext-{algo}-{t}-{label}", [
                    _eval(algo, fid, label, "extraction", smoke),
                    _eval(algo, fid, label + "_stoch", "extraction", smoke)], cores=32,
                    resumable=False))
            else:
                for band in bands_for(fid):
                    lines.append(_line("C2", f"C2-rl-{algo}-{t}-{label}-{band}",
                                       [_eval(algo, fid, l, band, smoke)
                                        for l in _rl_labs(algo, fid, label, True)],
                                       cores=32, resumable=False))
    if stage == "C2":  # X1 on campaign 1's residual arms (their extraction runs exist)
        for algo, fid in _x1_cells(smoke):
            for _, _, label in _rl(algo, smoke):
                for band in bands_for(fid):
                    lines.append(_line("C2", f"C2-pr-{algo}-{tag(fid)}-{label}-{band}",
                                       [_eval(algo, fid, l, band, smoke) for l in _pr_labs(label)],
                                       cores=32, resumable=False))
    return lines


X5_RL_ARMS = ("", "_stoch", "rpmed_", "rpev_", "rpyoke_", "rpmean_", "prin_", "prrs_",
              "prinyk_", "prrsyk_", "prinev_", "prrsev_")


def _x5_label(prefix, label):
    return label + prefix if prefix.startswith("_") or prefix == "" else prefix + label


def build_lines3(stage, smoke=False):
    """Campaign 3 = X5: engine ues13 on
    campaign 1's 19 UES cells. A3 = tuning chains t0-t9 over all knobs (t0 = tune_seed None,
    labels static / sched3) + ppo_g13 trainings; B3 = extraction band (trained arms det +
    sampled, 20 tuned arms); C3 = confirmation bands: default + tuned rungs, and per trained
    arm the full ladder with the event-clock replays and the partial replays."""
    cells = SMOKE3 if smoke else ledger.x5_cell_list()
    seeds = [0] + (ledger.TUNER_SEEDS_X5[:1] if smoke else ledger.TUNER_SEEDS_X5)
    lines = []
    for algo, fid in cells:
        t, D = tag(fid), ledger.DIM
        rl = ledger.rl_labels3(algo)
        if smoke:
            rl = [a for a in rl if a[1] == ledger.TRAIN_SEEDS_CLUSTER[0]]
        r1 = ["static" if n == 0 else f"static_t{n}" for n in seeds]
        r2 = ["sched3" if n == 0 else f"sched3_t{n}" for n in seeds]
        if stage == "A3":
            for n in seeds:
                ps = {"algo": algo, "fid": fid, "dim": D}
                pr = {**ps, "label": "sched3" if n == 0 else f"sched3_t{n}", "phases": 3}
                if n:
                    ps["tune_seed"] = pr["tune_seed"] = n
                if smoke:
                    ps.update(SMOKE_PARAMS["tune_static"])
                    pr.update(SMOKE_PARAMS["tune_schedule"])
                c = chain_cost(algo, fid) / 2
                lines.append(_line("A3", f"A3-tune-{algo}-{t}-t{n}", [
                    ({"key": f"{algo}/{t}/tune_static/t{n}", "kind": "tune_static",
                      "params": ps}, c),
                    ({"key": f"{algo}/{t}/tune_schedule/{pr['label']}", "kind": "tune_schedule",
                      "params": pr}, c)], cores=32, resumable=False))
            for rc, s, label in rl:
                lines.append(_train_line3(algo, fid, rc, s, label, smoke))
        elif stage == "B3":
            for _, _, label in rl:
                lines.append(_line("B3", f"B3-ext-{algo}-{t}-{label}", [
                    _eval(algo, fid, label, "extraction", smoke),
                    _eval(algo, fid, label + "_stoch", "extraction", smoke)], cores=32,
                    resumable=False))
            lines.append(_line("B3", f"B3-tuned-{algo}-{t}",
                               [_eval(algo, fid, l, "extraction", smoke) for l in r1 + r2],
                               cores=32, resumable=False))
        else:
            for band in bands_for(fid):
                lines.append(_line("C3", f"C3-rungs-{algo}-{t}-{band}",
                                   [_eval(algo, fid, l, band, smoke) for l in ["default"] + r1 + r2],
                                   cores=32, resumable=False))
                for _, _, label in rl:
                    lines.append(_line("C3", f"C3-rl-{algo}-{t}-{label}-{band}",
                                       [_eval(algo, fid, _x5_label(p, label), band, smoke)
                                        for p in X5_RL_ARMS], cores=32, resumable=False))
    return lines


def _train_line3(algo, fid, recipe, seed, label, smoke):
    r = ledger.RECIPES3[recipe]
    p = {**r["params"], "fid": fid, "dim": ledger.DIM, "variant": label, "seed": seed}
    if smoke:
        p.update(SMOKE_PARAMS[r["kind"]])
    return _line("A3", f"A3-train-{algo}-{tag(fid)}-{label}", [
        ({"key": f"{algo}/{tag(fid)}/train/{label}", "kind": r["kind"], "params": p},
         train_cost(algo, fid, recipe))], cores=32, resumable=True)


def build_lines4(smoke=False):
    """Campaign 4 (H' for BIPOP / BIPOP-aCMA): restart-clock replays rpev / prinev / prrsev of
    every residual arm on the confirmation bands. Evaluation only; needs B and B2 done."""
    cells = SMOKE2_X3 if smoke else ledger.EVENT_CELLS
    lines = []
    for algo, fid in cells:
        srcs = [l for _, _, l in _rl(algo, smoke)] + [l for _, _, l in _x3_rl(algo, fid, smoke)]
        for label in srcs:
            for band in bands_for(fid):
                lines.append(_line("C4", f"C4-ev-{algo}-{tag(fid)}-{label}-{band}",
                                   [_eval(algo, fid, f"{k}_{label}", band, smoke)
                                    for k in ledger.EVENT_LABELS], cores=32, resumable=False))
    return lines


def build_lines(stage, smoke=False):
    if stage == "C4":
        return _finish(build_lines4(smoke), smoke)
    if stage in ("A3", "B3", "C3"):
        return _finish(build_lines3(stage, smoke), smoke)
    if stage in ("A2", "B2", "C2"):
        return _finish(build_lines2(stage, smoke), smoke)
    cells = SMOKE_CELLS if smoke else ledger.cell_list()
    D = ledger.DIM
    lines = []
    for algo, fid in cells:
        t = tag(fid)
        if stage == "A":
            for n in _tuner_seeds(algo, smoke):
                ps = {"algo": algo, "fid": fid, "dim": D, "tune_seed": n}
                pr = {**ps, "label": f"sched3_t{n}", "phases": 3}
                if smoke:
                    ps.update(SMOKE_PARAMS["tune_static"])
                    pr.update(SMOKE_PARAMS["tune_schedule"])
                c = chain_cost(algo, fid) / 2
                lines.append(_line("A", f"A-tune-{algo}-{t}-t{n}", [
                    ({"key": f"{algo}/{t}/tune_static/t{n}", "kind": "tune_static", "params": ps}, c),
                    ({"key": f"{algo}/{t}/tune_schedule/sched3_t{n}", "kind": "tune_schedule",
                      "params": pr}, c)], cores=32, resumable=False))
            for recipe, seed, label in _rl(algo, smoke):
                r = ledger.RECIPES[recipe]
                p = {**r["params"], "fid": fid, "dim": D, "variant": label, "seed": seed}
                if r["kind"] == "train_tf":
                    p.update(algo=algo, save_every=1)
                if smoke:
                    p.update(SMOKE_PARAMS[r["kind"]])
                lines.append(_line("A", f"A-train-{algo}-{t}-{label}", [
                    ({"key": f"{algo}/{t}/train/{label}", "kind": r["kind"], "params": p},
                     train_cost(algo, fid, recipe))], cores=32, resumable=True))
        elif stage == "B":
            for _, _, label in _rl(algo, smoke):
                lines.append(_line("B", f"B-ext-{algo}-{t}-{label}", [
                    _eval(algo, fid, label, "extraction", smoke),
                    _eval(algo, fid, label + "_stoch", "extraction", smoke)],
                    cores=32, resumable=False))
            r1, r2 = _tuned_labels(algo, smoke)
            lines.append(_line("B", f"B-tuned-{algo}-{t}",
                               [_eval(algo, fid, l, "extraction", smoke) for l in r1 + r2],
                               cores=32, resumable=False))
        elif stage == "C":
            r1, r2 = _tuned_labels(algo, smoke)
            for band in bands_for(fid):
                lines.append(_line("C", f"C-rungs-{algo}-{t}-{band}",
                                   [_eval(algo, fid, l, band, smoke) for l in ["default"] + r1 + r2],
                                   cores=32, resumable=False))
                for _, _, label in _rl(algo, smoke):
                    labs = [label, label + "_stoch", f"rpmed_{label}", f"rpyoke_{label}",
                            f"rpmean_{label}"]
                    if algo == "ues" and fid in ledger.UES_BUDGET_CLOCK_FIDS:
                        labs.append(f"rpmedb_{label}")
                    lines.append(_line("C", f"C-rl-{algo}-{t}-{label}-{band}",
                                       [_eval(algo, fid, l, band, smoke) for l in labs],
                                       cores=32, resumable=False))
        else:
            raise ValueError(f"unknown stage {stage}")
    return _finish(lines, smoke)


def _finish(lines, smoke):
    if smoke:  # mini budgets: the desktop costs do not apply
        for l in lines:
            l["cost"] = 60.0 * len(l["jobs"])
    ids = [l["id"] for l in lines]
    assert len(ids) == len(set(ids)), "duplicate line ids"
    keys = [j["key"] for l in lines for j in l["jobs"]]
    assert len(keys) == len(set(keys)), "duplicate job keys"
    return lines


def write_manifest(stage, smoke=False, force=False):
    if not smoke and not ledger.ledger_matches_file():
        raise SystemExit("analytics/seed_ledger.json differs from mhrl/ledger.py: the ledger must "
                         "be committed before launch (python -m mhrl.ledger --check)")
    d = stage_dir(stage)
    f = d / "manifest.jsonl"
    lines = build_lines(stage, smoke)
    text = "".join(json.dumps(l, sort_keys=True) + "\n" for l in lines)
    if f.exists() and f.read_text() != text and not force:
        raise SystemExit(f"{f} exists and differs; a manifest is never rewritten under a running "
                         "campaign (FORCE=1 / --force only if nothing has run from it)")
    f.write_text(text)
    meta = {"stage": stage, "smoke": smoke, "lines": len(lines),
            "jobs": sum(len(l["jobs"]) for l in lines),
            "cost_core_hours_desktop": round(sum(l["cost"] for l in lines) / 3600, 1),
            "commit": _git_commit(), "written": time.strftime("%Y-%m-%d %H:%M:%S")}
    (d / "manifest.meta.json").write_text(json.dumps(meta, indent=1))
    return lines, meta


def _git_commit():
    try:
        return subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                              capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception:
        return "unknown"


def load_lines(stage):
    f = stage_dir(stage) / "manifest.jsonl"
    if not f.exists():
        raise SystemExit(f"no manifest for stage {stage}: python -m mhrl.cluster manifest --stage {stage}")
    return [json.loads(x) for x in f.read_text().splitlines() if x.strip()]


# ------------------------------------------------------------------ slices
def speed_factor():
    f = run_dir() / "campaign" / "timing.json"
    if f.exists():
        return float(json.loads(f.read_text())["speed_factor"])
    return 1.5  # until the preflight has measured it


def node_cores_default():
    return int(os.environ.get("SLURM_CPUS_PER_TASK") or os.environ.get("MHRL_NODE_CORES") or 64)


def line_wall(line, speed, node_cores):
    return line["cost"] * speed / (min(line["cores"], node_cores) * NODE_EFF)


def make_slices(stage, target_hours=2.0, node_cores=None, walltime_hours=3.0):
    node_cores = node_cores or node_cores_default()
    # every round slices only what is left: incomplete lines that are not stuck
    lines = [l for l in load_lines(stage)
             if not line_done(stage, l) and fail_count(stage, l["id"]) < MAX_FAILS]
    speed = speed_factor()
    target = target_hours * 3600
    if not lines:
        out = {"stage": stage, "tasks": [], "predicted_hours": [], "speed_factor": speed,
               "node_cores": node_cores, "target_hours": target_hours, "multi_round_lines": [],
               "written": time.strftime("%Y-%m-%d %H:%M:%S")}
        (stage_dir(stage) / "slices.json").write_text(json.dumps(out, indent=1))
        return out
    ns = {l["id"]: l["cost"] * speed / (node_cores * NODE_EFF) for l in lines}
    n = max(1, min(len(lines), math.ceil(sum(ns.values()) / target)))
    bins = [[] for _ in range(n)]
    load = [0.0] * n
    for l in sorted(lines, key=lambda l: -ns[l["id"]]):
        i = min(range(n), key=lambda k: load[k])
        bins[i].append(l["id"])
        load[i] += ns[l["id"]]
    walls = {l["id"]: line_wall(l, speed, node_cores) for l in lines}
    pred = [max(load[i], max((walls[x] for x in b), default=0)) / 3600 for i, b in enumerate(bins)]
    long_lines = sorted((x, round(w / 3600, 2)) for x, w in walls.items()
                        if w > walltime_hours * 3600 * 0.9)
    out = {"stage": stage, "tasks": bins, "predicted_hours": [round(p, 2) for p in pred],
           "speed_factor": speed, "node_cores": node_cores, "target_hours": target_hours,
           "multi_round_lines": long_lines, "written": time.strftime("%Y-%m-%d %H:%M:%S")}
    (stage_dir(stage) / "slices.json").write_text(json.dumps(out, indent=1))
    return out


# ------------------------------------------------------------------ completion
MAX_FAILS = 2  # a line that fails (not at the deadline) twice is stuck: not retried


def fail_count(stage, line_id):
    f = stage_dir(stage) / "failed" / f"{line_id}.count"
    return int(f.read_text()) if f.exists() else 0


def job_done(stage, job):
    return (stage_dir(stage) / "done" / f"{_sha(job['key'])}.ok").exists()


def line_done(stage, line):
    return all(job_done(stage, j) for j in line["jobs"])


def status(stage, verbose=True):
    d = stage_dir(stage)
    lines = load_lines(stage)
    todo = [l for l in lines if not line_done(stage, l)]
    sl = d / "slices.json"
    tasks = []
    if sl.exists():
        ids = {l["id"] for l in todo}
        tasks = [i for i, b in enumerate(json.loads(sl.read_text())["tasks"]) if ids & set(b)]
    failed = sorted(p.stem for p in (d / "failed").glob("*.txt")
                    if p.stem in {l["id"] for l in todo})
    stuck = [l["id"] for l in todo if fail_count(stage, l["id"]) >= MAX_FAILS]
    if verbose:
        n_jobs = sum(len(l["jobs"]) for l in lines)
        n_done = sum(job_done(stage, j) for l in lines for j in l["jobs"])
        print(f"stage {stage}: {len(lines) - len(todo)}/{len(lines)} lines, {n_done}/{n_jobs} jobs done")
        if todo:
            print(f"  incomplete tasks: {','.join(map(str, tasks)) or '(no slices yet)'}")
            for x in failed[:20]:
                print(f"  failed{' (STUCK, not retried)' if x in stuck else ''}: {x}  "
                      f"({d / 'failed' / (x + '.txt')})")
    return todo, tasks, failed


# ------------------------------------------------------------------ the runner
class LineRunner(threading.Thread):
    def __init__(self, stage, line, cores, env):
        super().__init__(daemon=True)
        self.stage, self.line, self.cores, self.env = stage, line, cores, env
        self.proc, self.stopping, self.ok = None, False, False
        self.lock = threading.Lock()

    def run(self):
        d = stage_dir(self.stage)
        log = d / "logs" / f"{self.line['id']}.log"
        for job in self.line["jobs"]:
            if job_done(self.stage, job):
                continue
            with self.lock:
                if self.stopping:
                    return
                jf = d / "logs" / f".{_sha(job['key'])}.job.json"
                jf.write_text(json.dumps(job))
                with open(log, "a") as fh:
                    fh.write(f"\n=== {time.strftime('%Y-%m-%d %H:%M:%S')} {job['key']} "
                             f"(workers {self.cores}, host {os.uname().nodename})\n")
                    fh.flush()
                    self.proc = subprocess.Popen(
                        [sys.executable, "-m", "mhrl.run_job", "--job-file", str(jf)],
                        cwd=str(ROOT), env=self.env, stdout=fh, stderr=subprocess.STDOUT,
                        start_new_session=True)
            t0 = time.time()
            rc = self.proc.wait()
            if rc == 0:
                (d / "done" / f"{_sha(job['key'])}.ok").write_text(json.dumps(
                    {"key": job["key"], "seconds": round(time.time() - t0, 1),
                     "finished": time.strftime("%Y-%m-%d %H:%M:%S")}))
                continue
            tail = log.read_text().splitlines()[-40:] if log.exists() else []
            if not self.stopping:
                cf = d / "failed" / f"{self.line['id']}.count"
                cf.write_text(str(fail_count(self.stage, self.line["id"]) + 1))
            (d / "failed" / f"{self.line['id']}.txt").write_text(
                f"{job['key']} exit {rc}{' (stopped at the deadline)' if self.stopping else ''}\n"
                + "\n".join(tail) + "\n")
            return
        self.ok = True
        (d / "failed" / f"{self.line['id']}.txt").unlink(missing_ok=True)

    def stop(self):
        """SIGTERM the running job (UES train.py: finish the update, save, exit)."""
        with self.lock:
            self.stopping = True
            if self.proc is not None and self.proc.poll() is None:
                try:
                    os.kill(self.proc.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass

    def kill(self):
        if self.proc is not None and self.proc.poll() is None:
            try:
                os.killpg(self.proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass


def run_task(stage, task, node_cores=None, deadline=None):
    node_cores = node_cores or node_cores_default()
    deadline = deadline or float(os.environ.get("MHRL_DEADLINE", 0)) or None
    # the length of a whole task: a non-resumable line predicted longer than that would never
    # fit in any round, so it is started anyway rather than deferred for ever
    task_s = float(os.environ.get("MHRL_TASK_SECONDS", 3 * 3600))
    d = stage_dir(stage)
    slices = json.loads((d / "slices.json").read_text())
    if not 0 <= task < len(slices["tasks"]):
        raise SystemExit(f"task {task} out of range (0-{len(slices['tasks']) - 1})")
    by_id = {l["id"]: l for l in load_lines(stage)}
    lines = [by_id[x] for x in slices["tasks"][task]]
    speed = speed_factor()
    pending = [l for l in lines if not line_done(stage, l)]
    pending.sort(key=lambda l: -l["cost"])  # longest first (the critical path of the task)
    print(f"[runner] stage {stage} task {task}: {len(pending)}/{len(lines)} lines to do, "
          f"{node_cores} cores, speed {speed}, deadline "
          f"{time.strftime('%H:%M:%S', time.localtime(deadline)) if deadline else 'none'}", flush=True)
    base_env = dict(os.environ)
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS",
              "TF_NUM_INTRAOP_THREADS", "TF_NUM_INTEROP_THREADS"):
        base_env[k] = "1"
    running, free, deferred = [], node_cores, []
    stopping_since = None
    while pending or running:
        now = time.time()
        if deadline and stopping_since is None and now > deadline - STOP_S:
            stopping_since = now
            print(f"[runner] deadline near: stopping {len(running)} running lines", flush=True)
            for r in running:
                r.stop()
            deferred += pending
            pending = []
        if stopping_since is not None and now > stopping_since + TERM_GRACE:
            for r in running:
                r.kill()
        for l in list(pending) if stopping_since is None else []:
            need = min(l["cores"], node_cores)
            if need > free:
                continue
            w = line_wall(l, speed, node_cores)
            if (deadline and not l["resumable"] and w <= task_s - 2 * STOP_S
                    and now + w > deadline - STOP_S):
                pending.remove(l)
                deferred.append(l)
                continue
            env = dict(base_env, MHRL_WORKERS=str(need))
            r = LineRunner(stage, l, need, env)
            r.start()
            running.append(r)
            free -= need
            pending.remove(l)
            print(f"[runner] {time.strftime('%H:%M:%S')} start {l['id']} ({need} cores)", flush=True)
        time.sleep(2)
        for r in list(running):
            if not r.is_alive():
                running.remove(r)
                free += r.cores
                print(f"[runner] {time.strftime('%H:%M:%S')} {'done' if r.ok else 'NOT done'} "
                      f"{r.line['id']}", flush=True)
    left = [l["id"] for l in lines if not line_done(stage, l)]
    print(f"[runner] task {task}: {len(lines) - len(left)}/{len(lines)} lines done"
          + (f"; left for a later round: {', '.join(left[:10])}" if left else ""), flush=True)
    return 0 if not left else 3


# ------------------------------------------------------------------ results tree
def init_results(smoke=False):
    """Copy the repository's tuned configurations of the campaign's cells into MHRL_RESULTS.
    Existing files are never overwritten (cluster tuner outputs stay). Reused as they are:
    static_best.json (t0; also the residual RL arms' base action), static_t1/t2.json,
    schedule_sched3*.json."""
    import shutil
    from .config import CELLS
    if CELLS.resolve() == (ROOT / "results" / "cells").resolve():
        raise SystemExit("MHRL_RESULTS points at the repository's results; refusing")
    n = 0
    cells = (SMOKE_CELLS + SMOKE2_X4) if smoke else ledger.all_cell_list()
    # the release ships them (as of 2026-11-16, before campaign 1) under inputs/cells; the
    # development tree keeps them under results/cells
    base = ROOT / "inputs" / "cells"
    if not base.exists():
        base = ROOT / "results" / "cells"
    for algo, fid in cells:
        src = base / f"{algo}_{tag(fid)}_d20"
        dst = CELLS / src.name
        dst.mkdir(parents=True, exist_ok=True)
        for f in sorted(list(src.glob("static*.json")) + list(src.glob("schedule_sched3*.json"))):
            if not (dst / f.name).exists():
                shutil.copy2(f, dst / f.name)
                n += 1
    return f"copied {n} tuned configuration files into {CELLS}"


# ------------------------------------------------------------------ CLI
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("manifest")
    m.add_argument("--stage", required=True, choices=STAGES)
    m.add_argument("--smoke", action="store_true")
    m.add_argument("--force", action="store_true")
    s = sub.add_parser("slices")
    s.add_argument("--stage", required=True, choices=STAGES)
    s.add_argument("--target-hours", type=float, default=None,
                   help="node-hours per task (default: A 2.0, B and C 1.0)")
    s.add_argument("--walltime-hours", type=float, default=3.0)
    s.add_argument("--node-cores", type=int, default=None)
    r = sub.add_parser("run")
    r.add_argument("--stage", required=True, choices=STAGES)
    r.add_argument("--task", type=int, required=True)
    r.add_argument("--node-cores", type=int, default=None)
    i = sub.add_parser("init", help="copy the tuned configurations (static*.json, schedule_*.json) "
                                    "of the ledger cells from the repository into MHRL_RESULTS")
    i.add_argument("--smoke", action="store_true")
    st = sub.add_parser("status")
    st.add_argument("--stage", required=True, choices=STAGES)
    st.add_argument("--tasks-only", action="store_true",
                    help="print only the incomplete task ids, comma-separated (for sbatch --array)")
    a = ap.parse_args()
    if a.cmd == "manifest":
        _, meta = write_manifest(a.stage, a.smoke, a.force)
        print(json.dumps(meta))
    elif a.cmd == "slices":
        th = a.target_hours or TARGET_HOURS[a.stage]
        out = make_slices(a.stage, th, a.node_cores, a.walltime_hours)
        ph = out["predicted_hours"]
        if not ph:
            print(f"stage {a.stage}: nothing left to run")
            return
        print(f"stage {a.stage}: {len(out['tasks'])} tasks, predicted {min(ph):.2f}-{max(ph):.2f} h "
              f"per task (speed factor {out['speed_factor']}); lines needing several 3 h rounds: "
              f"{len(out['multi_round_lines'])}")
    elif a.cmd == "init":
        print(init_results(a.smoke))
    elif a.cmd == "run":
        sys.exit(run_task(a.stage, a.task, a.node_cores))
    elif a.cmd == "status":
        todo, tasks, _ = status(a.stage, verbose=not a.tasks_only)
        if a.tasks_only:
            print(",".join(map(str, tasks)))
        sys.exit(0 if not todo else 3)


if __name__ == "__main__":
    main()
