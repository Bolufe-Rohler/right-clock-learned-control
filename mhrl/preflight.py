"""Cluster preflight of the analytics campaign (2026-11-16; experiments doc §7, "Preflight").

    python -m mhrl.preflight --write-reference   # once, in the desktop's versions (ioh 0.4.0,
                                                  # numpy 2.5.4): analytics/reference_fvals.json
    python -m mhrl.preflight [--skip-tests] [--skip-smoke] [--skip-timing]
                                                  # on the cluster, inside slurm/narval/01-preflight.sh

Steps (report: $MHRL_RUN/campaign/preflight/report.md and .json; exit 1 if any step fails):
  1. versions; the seed ledger (python -m mhrl.ledger --check)
  2. function values of every campaign function (BBOB through ioh, CEC'22 through mhrl.cec2022)
     at fixed points, on development, extraction, confirmation and regenerated instances,
     against the reference values computed in the desktop's versions
  3. unit tests (tests/, a throw-away tree at a mini budget)
  4. smoke run of every job kind through the real runner: stages A, B, C from the smoke manifests
     (five cells, one tuner seed, one training seed, MHRL_BUDGET_FACTOR=200), in
     $MHRL_RUN/preflight/smoke, then the analysis script on its output
  5. timing pilot = development-band re-evaluation: five existing tuned arms (one per engine
     family, two UES) at the full budget, 12 workers each as on the desktop, five at once; every
     run compared with the repository's desktop result; the median ratio of cluster to desktop
     wall time becomes the speed factor of the slices ($MHRL_RUN/campaign/timing.json)
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

from .config import ROOT

REF_FILE = ROOT / "analytics" / "reference_fvals.json"
PILOT_ARMS = [("bipop", 16, "static"), ("bipopa", 1008, "sched3"), ("lshade", 1010, "static"),
              ("ues", 19, "static"), ("ues", 1004, "sched3")]
DESKTOP_WORKERS = 12


def _versions():
    import cma
    import ioh
    import scipy
    from importlib.metadata import version
    out = {"python": sys.version.split()[0], "numpy": np.__version__, "scipy": scipy.__version__,
           "cma": cma.__version__, "ioh": getattr(ioh, "__version__", None) or version("ioh")}
    try:
        import tensorflow as tf
        out["tensorflow"] = tf.__version__
    except Exception as e:  # noqa: BLE001
        out["tensorflow"] = f"import failed: {e}"
    try:
        import torch  # noqa: F401
        out["torch"] = "INSTALLED (must not be on the cluster: TF/PyTorch clash)"
    except Exception:
        pass
    return out


# ------------------------------------------------------------------ function values
def _ref_points(fid, iid, prob):
    rng = np.random.default_rng([7, int(fid), int(iid)])
    X = prob.lb + (prob.ub - prob.lb) * rng.random((4, prob.dim))
    return np.vstack([X, np.zeros(prob.dim)])


def _ref_instances(fid):
    from . import bands
    from .suites import suite_of
    ext = [i for i, _ in bands.band_pairs(fid, "extraction")][:2]
    if suite_of(fid) == "cec22":
        return [0, bands.REGEN_CEC_INSTANCES[0], bands.REGEN_CEC_INSTANCES[-1]] + ext
    return [1, 15, bands.CONF_BBOB_INSTANCES[0], bands.CONF_BBOB_INSTANCES[-1]] + ext


def compute_fvals():
    from .ledger import DIM, cell_list
    from .suites import make_problem, tag
    out = {}
    for fid in sorted({f for _, f in cell_list()}):
        for iid in _ref_instances(fid):
            p = make_problem(fid, iid, DIM)
            X = _ref_points(fid, iid, p)
            out[f"{tag(fid)}/i{iid}"] = {"f": [float(v) for v in p(X)], "fopt": p.fopt}
    return out


def write_reference():
    REF_FILE.parent.mkdir(parents=True, exist_ok=True)
    REF_FILE.write_text(json.dumps({"versions": _versions(), "dim": 20,
                                    "values": compute_fvals()}, indent=1) + "\n")
    print(f"wrote {REF_FILE.relative_to(ROOT)}")


def check_fvals(rtol=1e-10):
    ref = json.loads(REF_FILE.read_text())
    got = compute_fvals()
    bad, worst = [], 0.0
    for k, v in ref["values"].items():
        g = got.get(k)
        if g is None:
            bad.append(f"{k}: missing")
            continue
        a, b = np.array(v["f"] + [v["fopt"]]), np.array(g["f"] + [g["fopt"]])
        rel = np.max(np.abs(a - b) / np.maximum(1.0, np.abs(a)))
        worst = max(worst, float(rel))
        if rel > rtol:
            bad.append(f"{k}: max relative difference {rel:.2e}")
    return {"ok": not bad, "n": len(ref["values"]), "worst_rel_diff": worst,
            "reference_versions": ref["versions"], "problems": bad[:20]}


# ------------------------------------------------------------------ helpers
def _run(cmd, env, log, timeout=None):
    t0 = time.time()
    with open(log, "a") as fh:
        fh.write(f"\n$ {' '.join(map(str, cmd))}\n")
        fh.flush()
        rc = subprocess.run(cmd, cwd=str(ROOT), env=env, stdout=fh, stderr=subprocess.STDOUT,
                            timeout=timeout).returncode
    return rc, time.time() - t0


def _tail(path, n=25):
    try:
        return "\n".join(Path(path).read_text().splitlines()[-n:])
    except FileNotFoundError:
        return ""


def _tree_env(root, budget_factor=None):
    env = dict(os.environ, MHRL_RUN=str(root), MHRL_RESULTS=str(root / "results"),
               MHRL_MODELS=str(root / "models"), MHRL_STATE=str(root / "state"))
    if budget_factor:
        env["MHRL_BUDGET_FACTOR"] = str(budget_factor)
    else:
        env.pop("MHRL_BUDGET_FACTOR", None)
    return env


# ------------------------------------------------------------------ smoke pipeline
SMOKE_STAGES = ("A", "B", "C", "A2", "B2", "C2")  # campaign 2 (2026-11-18) builds on A-C
SMOKE_ANALYSIS = "--campaign2"                      # --campaign3: A3-C3 only (X5)


def smoke(base, log, cores):
    root = base / "smoke"
    if root.exists():
        shutil.rmtree(root)
    env = _tree_env(root, budget_factor=200)
    env["MHRL_NODE_CORES"] = str(cores)
    py = [sys.executable, "-m"]
    steps = [py + ["mhrl.cluster", "init", "--smoke"]]
    for s in SMOKE_STAGES:
        steps += [py + ["mhrl.cluster", "manifest", "--stage", s, "--smoke"],
                  py + ["mhrl.cluster", "slices", "--stage", s, "--node-cores", str(cores)]]
    t0 = time.time()
    for cmd in steps:
        if _run(cmd, env, log)[0] != 0:
            return {"ok": False, "failed": " ".join(cmd[2:])}
    stages = {}
    for s in SMOKE_STAGES:
        n = len(json.loads((root / "campaign" / s / "slices.json").read_text())["tasks"])
        for t in range(n):
            e = dict(env, MHRL_DEADLINE=str(time.time() + 3000), MHRL_TASK_SECONDS="3300")
            _run(py + ["mhrl.cluster", "run", "--stage", s, "--task", str(t)], e, log)
        rc, _ = _run(py + ["mhrl.cluster", "status", "--stage", s], env, log)
        stages[s] = rc == 0
        if rc != 0:
            return {"ok": False, "stages": stages, "failed": f"stage {s} incomplete",
                    "seconds": round(time.time() - t0)}
    rc, _ = _run(py + ["mhrl.analytics", "--smoke", SMOKE_ANALYSIS], env, log)
    out = root / "analysis"
    ok = rc == 0 and (out / "ladder.md").exists()
    return {"ok": ok, "stages": stages, "analysis": ok, "seconds": round(time.time() - t0),
            "tree": str(root)}


# ------------------------------------------------------------------ timing pilot
def timing(base, log):
    from .suites import tag
    root = base / "dev"
    if root.exists():
        shutil.rmtree(root)
    env = _tree_env(root)
    env["MHRL_WORKERS"] = str(DESKTOP_WORKERS)
    procs = []
    for algo, fid, label in PILOT_ARMS:
        cell = f"{algo}_{tag(fid)}_d20"
        dst = root / "results" / "cells" / cell
        dst.mkdir(parents=True, exist_ok=True)
        src = ROOT / "results" / "cells" / cell
        for f in list(src.glob("static*.json")) + list(src.glob("schedule_*.json")):
            shutil.copy2(f, dst / f.name)
        jf = root / f"pilot_{cell}_{label}.json"
        jf.write_text(json.dumps({"key": f"preflight/{cell}/{label}", "kind": "eval",
                                  "params": {"algo": algo, "fid": fid, "dim": 20,
                                             "label": label}}))
        fh = open(root / f"pilot_{cell}_{label}.log", "w")
        procs.append((algo, fid, label, cell, fh, subprocess.Popen(
            [sys.executable, "-m", "mhrl.run_job", "--job-file", str(jf)], cwd=str(ROOT),
            env=env, stdout=fh, stderr=subprocess.STDOUT)))
    arms, ratios, ok = [], [], True
    for algo, fid, label, cell, fh, p in procs:
        rc = p.wait()
        fh.close()
        mine = root / "results" / "cells" / cell / f"eval_{label}.json"
        desk = ROOT / "results" / "cells" / cell / f"eval_{label}.json"
        if rc != 0 or not mine.exists():
            ok = False
            arms.append({"arm": f"{cell}/{label}", "error": _tail(fh.name, 15)})
            continue
        a, b = json.loads(mine.read_text()), json.loads(desk.read_text())
        ra = {(r["iid"], r["seed"]): r for r in a["runs"]}
        same = sum(1 for r in b["runs"] if (r["iid"], r["seed"]) in ra
                   and ra[(r["iid"], r["seed"])]["final_log_err"] == r["final_log_err"]
                   and ra[(r["iid"], r["seed"])]["nfe"] == r["nfe"])
        R = lambda e: -float(np.mean([r["final_log_err"] for r in e["runs"]]))  # noqa: E731
        ratio = a["seconds"] / b["seconds"]
        ratios.append(ratio)
        arms.append({"arm": f"{cell}/{label}", "runs": a["n_runs"],
                     "identical_runs": same, "success_cluster": a["success_rate"],
                     "success_desktop": b["success_rate"], "R_cluster": round(R(a), 3),
                     "R_desktop": round(R(b), 3), "seconds_cluster": round(a["seconds"], 1),
                     "seconds_desktop": round(b["seconds"], 1), "wall_ratio": round(ratio, 3)})
    speed = float(np.median(ratios)) if ratios else None
    return {"ok": ok and speed is not None, "speed_factor": None if speed is None else
            round(max(0.5, speed), 3), "arms": arms,
            "note": "speed factor = median over arms of cluster / desktop wall time, both with "
                    "12 workers (five arms at once on the node); identical_runs counts runs "
                    "whose final error and evaluations-used match the desktop bit for bit"}


# ------------------------------------------------------------------ report
def _report_md(rep):
    L = [f"# Preflight report ({rep['finished']})", "", f"Overall: **{'PASS' if rep['ok'] else 'FAIL'}**", ""]
    L += ["## Versions", "", "| package | version |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in rep["versions"].items()]
    L += ["", f"Seed ledger: {'OK' if rep['ledger']['ok'] else 'PROBLEMS'}"]
    L += [x for x in ("  " + p for p in rep["ledger"].get("problems", []))]
    if "fvals" in rep:
        f = rep["fvals"]
        L += ["", f"## Function values: {'OK' if f['ok'] else 'MISMATCH'}", "",
              f"{f['n']} (function, instance) sets, worst relative difference {f['worst_rel_diff']:.2e} "
              f"against the reference computed with {f['reference_versions']}"]
        L += ["- " + p for p in f["problems"]]
    for k, title in (("tests", "Unit tests"), ("smoke", "Smoke pipeline (stages A-C, A2-C2 + analysis)")):
        if k in rep:
            L += ["", f"## {title}: {'OK' if rep[k]['ok'] else 'FAILED'}", "",
                  "```", json.dumps({x: y for x, y in rep[k].items() if x != "tail"}, indent=1),
                  "```"]
            if not rep[k]["ok"] and rep[k].get("tail"):
                L += ["```", rep[k]["tail"], "```"]
    if "timing" in rep:
        t = rep["timing"]
        L += ["", f"## Timing pilot and development-band re-evaluation: speed factor "
                  f"{t['speed_factor']}", "", t["note"], "",
              "| arm | runs | identical | success cluster | success desktop | R cluster | R desktop | wall ratio |",
              "|---|---|---|---|---|---|---|---|"]
        for a in t["arms"]:
            if "error" in a:
                L.append(f"| {a['arm']} | ERROR | | | | | | |")
            else:
                L.append(f"| {a['arm']} | {a['runs']} | {a['identical_runs']} | "
                         f"{a['success_cluster']:.2f} | {a['success_desktop']:.2f} | "
                         f"{a['R_cluster']} | {a['R_desktop']} | {a['wall_ratio']} |")
        errs = [a for a in t["arms"] if "error" in a]
        if errs:  # the first failure in full (the others are in report.json)
            L += ["", f"Error of {errs[0]['arm']} (tail of its log):", "```", errs[0]["error"], "```"]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write-reference", action="store_true")
    ap.add_argument("--skip-tests", action="store_true")
    ap.add_argument("--skip-smoke", action="store_true")
    ap.add_argument("--skip-timing", action="store_true")
    ap.add_argument("--campaign4", action="store_true",
                    help="smoke = stages A-C, A2-C2, C4 + analysis --campaign4 (restart clock)")
    ap.add_argument("--campaign3", action="store_true",
                    help="smoke = stages A3-C3 only (X5, engine ues13) + analysis --campaign3")
    a = ap.parse_args()
    global SMOKE_STAGES, SMOKE_ANALYSIS
    if a.campaign3:
        SMOKE_STAGES, SMOKE_ANALYSIS = ("A3", "B3", "C3"), "--campaign3"
    if a.campaign4:
        SMOKE_STAGES = ("A", "B", "C", "A2", "B2", "C2", "C4")
        SMOKE_ANALYSIS = "--campaign4"
    if a.write_reference:
        write_reference()
        return
    from . import ledger
    from .cluster import node_cores_default, run_dir
    base = run_dir() / "preflight"
    out = run_dir() / "campaign" / "preflight"
    base.mkdir(parents=True, exist_ok=True)
    out.mkdir(parents=True, exist_ok=True)
    log = out / "preflight.log"
    log.write_text("")
    rep = {"started": time.strftime("%Y-%m-%d %H:%M:%S"), "versions": _versions()}
    problems = ledger.check(verbose=False)
    rep["ledger"] = {"ok": not problems, "problems": problems}
    rep["fvals"] = check_fvals()
    print("fvals:", "OK" if rep["fvals"]["ok"] else "MISMATCH", flush=True)
    if not a.skip_tests:
        tlog = out / "tests.log"
        tlog.write_text("")
        rc, sec = _run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"],
                       dict(os.environ), tlog)
        rep["tests"] = {"ok": rc == 0, "seconds": round(sec), "log": str(tlog),
                        "tail": _tail(tlog, 30)}
        print("tests:", "OK" if rc == 0 else "FAILED", flush=True)
    if not a.skip_smoke:
        rep["smoke"] = smoke(base, log, node_cores_default())
        if not rep["smoke"]["ok"]:
            rep["smoke"]["tail"] = _tail(log, 40)
        print("smoke:", "OK" if rep["smoke"]["ok"] else "FAILED", flush=True)
    if not a.skip_timing:
        rep["timing"] = timing(base, log)
        print("timing: speed factor", rep["timing"]["speed_factor"], flush=True)
        if rep["timing"]["speed_factor"] is not None:
            (run_dir() / "campaign" / "timing.json").write_text(json.dumps(
                {"speed_factor": rep["timing"]["speed_factor"], "measured": rep["started"],
                 "arms": rep["timing"]["arms"]}, indent=1))
    rep["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
    rep["ok"] = all(rep[k]["ok"] for k in ("ledger", "fvals", "tests", "smoke", "timing") if k in rep)
    (out / "report.json").write_text(json.dumps(rep, indent=1))
    (out / "report.md").write_text(_report_md(rep))
    print(_report_md(rep))
    sys.exit(0 if rep["ok"] else 1)


if __name__ == "__main__":
    main()
