"""Portfolio tables built from results/cells/*/eval_*.json.

results/all_evals.csv   one row per (cell, controller)
results/portfolio.csv   one row per (function, dim): the winning algorithm+controller
results/portfolio.md    human-readable version

A candidate replaces the default in the portfolio only if it is better by
mean score AND a one-sided Mann-Whitney U test vs. the same algorithm's default
gives p < 0.05. Otherwise the cell keeps the best default configuration.
"""
import csv
import json
import re
import time

import numpy as np

from .suites import function_name, suite_of
from .config import CELLS, RESULTS


def _load():
    rows = []
    for f in sorted(CELLS.glob("*/eval_*.json")):
        try:
            rows.append(json.loads(f.read_text()))
        except Exception:
            pass
    return rows


def _p_less(a, b):
    from scipy.stats import mannwhitneyu
    a, b = np.asarray(a), np.asarray(b)
    if np.allclose(a, a[0]) and np.allclose(b, b[0]) and np.isclose(a[0], b[0]):
        return 1.0
    try:
        return float(mannwhitneyu(a, b, alternative="less").pvalue)
    except ValueError:
        return 1.0


SPEED_FIDS = set(range(1, 15))


def group_of(fid):
    """Reporting groups (Antonio, 2026-10-29): f1-f14 are solved by (almost) every algorithm at
    D=20 / 10^4 D, so their ranking is about speed; f15-f24 are about reliability/precision.
    Other suites get one group each (e.g. "cec22")."""
    s = suite_of(fid)
    if s != "bbob":
        return s
    return "speed" if int(fid) in SPEED_FIDS else "hard"


def _ert(e):
    """Expected running time to 1e-8 (Hansen et al.): evaluations spent over all runs (budget
    for unsolved runs) divided by the number of successes; inf if nothing solved."""
    runs = e.get("runs", [])
    budget = e.get("budget_factor", 10_000) * e["dim"]
    succ = sum(1 for r in runs if r["solved"])
    if not succ:
        return float("inf")
    spent = sum(r["nfe"] if r["solved"] else budget for r in runs)
    return round(spent / succ, 1)


def build():
    evals = _load()
    if not evals:
        return
    fields = ["fid", "function", "dim", "algo", "label", "score_mean", "score_median",
              "success_rate", "final_log_err_mean", "final_log_err_median", "n_runs",
              "p_vs_default", "finished", "ert", "group", "best_tuned", "p_vs_best_tuned"]
    defaults = {(e["algo"], e["fid"], e["dim"]): e for e in evals if e["label"] == "default"}
    # 2026-11-16: the "tuned bar" of a cell = the best (by mean) of the same algorithm's tuned
    # non-RL arms over all tuner seeds (static, sched<K>, static_t<N>, sched<K>_t<N>; 11-14 rule).
    # Every other non-default arm gets a one-sided MW p against it (informative column; the
    # portfolio rule below is unchanged).
    tuned_re = re.compile(r"^(static|sched\d+)(_t\d+)?$")
    best_tuned = {}
    for e in evals:
        if tuned_re.match(e["label"]):
            k = (e["algo"], e["fid"], e["dim"])
            if k not in best_tuned or e["score_mean"] < best_tuned[k]["score_mean"]:
                best_tuned[k] = e
    table = []
    for e in evals:
        d = defaults.get((e["algo"], e["fid"], e["dim"]))
        p = (_p_less([r["score"] for r in e["runs"]], [r["score"] for r in d["runs"]])
             if d is not None and e["label"] != "default" else float("nan"))
        bt = best_tuned.get((e["algo"], e["fid"], e["dim"]))
        pbt = (_p_less([r["score"] for r in e["runs"]], [r["score"] for r in bt["runs"]])
               if bt is not None and e["label"] != "default" and not tuned_re.match(e["label"])
               else float("nan"))
        table.append({**{k: e.get(k) for k in fields}, "function": function_name(e["fid"]),
                      "p_vs_default": p, "ert": _ert(e), "group": group_of(e["fid"]),
                      "best_tuned": bt["label"] if bt is not None else "",
                      "p_vs_best_tuned": pbt})
    table.sort(key=lambda r: (r["dim"], r["fid"], r["score_mean"]))
    with open(RESULTS / "all_evals.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(table)

    # Portfolio (multi-algorithm since 2026-10-29): the cell's reference is the best
    # *default* configuration over all algorithms (by mean score). A challenger (any
    # algorithm, any controller) must beat that reference by mean AND by a one-sided
    # Mann-Whitney test against the reference's runs. With a single algorithm this is
    # identical to the original rule.
    runs_of = {(e["algo"], e["fid"], e["dim"], e["label"]): [r["score"] for r in e["runs"]]
               for e in evals}
    cells = {}
    for r in table:
        cells.setdefault((r["fid"], r["dim"]), []).append(r)
    port = []
    for (fid, dim), rs in sorted(cells.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        base = [r for r in rs if r["label"] == "default"]
        best_default = min(base, key=lambda r: r["score_mean"]) if base else None
        ok = []
        if best_default is not None:
            ref = runs_of[(best_default["algo"], fid, dim, "default")]
            for r in rs:
                if r is best_default or r["score_mean"] >= best_default["score_mean"]:
                    continue
                p_ref = (r["p_vs_default"] if r["algo"] == best_default["algo"]
                         and r["label"] != "default"
                         else _p_less(runs_of[(r["algo"], fid, dim, r["label"])], ref))
                if p_ref < 0.05:
                    ok.append({**r, "p_vs_default": p_ref})
        winner = min(ok, key=lambda r: r["score_mean"]) if ok else best_default
        if winner is None:
            continue
        port.append({
            "fid": fid, "function": function_name(fid), "dim": dim,
            "algo": winner["algo"], "controller": winner["label"],
            "score_mean": round(winner["score_mean"], 4),
            "success_rate": winner["success_rate"],
            "default_score_mean": round(best_default["score_mean"], 4),
            "p_vs_default": winner["p_vs_default"],
            "candidates_tested": len(rs),
            "default_algo": best_default["algo"],
            "ert": winner["ert"], "group": group_of(fid),
        })
    with open(RESULTS / "portfolio.csv", "w", newline="") as f:
        if port:  # (2026-11-17) a tree with no default evaluation (cluster preflight) has no rows
            w = csv.DictWriter(f, fieldnames=list(port[0].keys()))
            w.writeheader()
            w.writerows(port)

    lines = [f"# MH-RL portfolio  (updated {time.strftime('%Y-%m-%d %H:%M')})", "",
             "Score: lower is better. Unsolved runs score their final log10 error; runs that "
             "reach 1e-8 score between -9 and -8 (faster = lower).", "",
             "| f | function | D | algorithm | controller | score | default | success | ERT | p |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    head = lines[-2:]
    lines = lines[:-2]
    titles = {"speed": "## Speed group (f1-f14): solved by nearly everything; ranking = how fast",
              "hard": "## Hard group (f15-f24): ranking = reliability and final precision",
              "cec22": "## CEC 2022 (fid 1001-1012 = F1-F12), official instance, 60 runs; "
                       "error = f - official F*",
              "synth": "## Synthetic ablations (fid 2001-2004: BBOB f3 rungs; 2005-2007: rotated-Rastrigin rungs f15 / CEC22 F4; "
                       "mhrl/synth.py), test instances 1-15 x 4 runs"}
    for g in ("speed", "hard", "cec22", "synth"):
        rows = [r for r in port if group_of(r["fid"]) == g]
        if not rows:
            continue
        lines += ["", titles[g], ""] + head
        for r in rows:
            p = "" if r["p_vs_default"] != r["p_vs_default"] else f"{r['p_vs_default']:.3g}"
            lines.append(f"| {r['fid']} | {r['function']} | {r['dim']} | {r['algo']} | "
                         f"{r['controller']} | {r['score_mean']:.3f} | {r['default_score_mean']:.3f} ({r['default_algo']}) | "
                         f"{r['success_rate']:.2f} | {r['ert']:.0f} | {p} |")
    (RESULTS / "portfolio.md").write_text("\n".join(lines) + "\n")
