import json
import os
import sys
import time
import traceback

from . import jobs, jobqueue as queue
from .config import STATE


def _uses_tf(job):
    """TF may load only in jobs that need it and never import torch: UES jobs and, since
    2026-11-09, the TF arms of the other engines (kind train_tf, eval labels "*_tf[_stoch]")."""
    p = job["params"]
    if p.get("algo") in ("ues", "ues13") or job["kind"] in ("train_ues", "setup_ues", "train_tf"):
        return True
    lab = str(p.get("label", ""))
    return lab.endswith("_tf") or lab.endswith("_tf_stoch")


def main(key):
    j = queue.get(key)
    if j is None:
        print(f"no job {key}")
        return 2
    job = {"kind": j["kind"], "params": json.loads(j["params"])}
    return _execute(key, job)


def main_file(path):
    """(2026-11-16) The cluster runner (mhrl/cluster.py) passes one manifest job as a JSON file
    {"key", "kind", "params"} instead of a queue key; same TF guard, same execution."""
    j = json.loads(open(path).read())
    return _execute(j["key"], {"kind": j["kind"], "params": j["params"]})


def _execute(key, job):
    if not _uses_tf(job):
        os.environ["MHRL_NO_TF"] = "1"  # keep TensorFlow out of torch processes (mhrl/__init__.py)
        sys.modules.setdefault("tensorflow", None)
    print(f"[job] {key} kind={job['kind']} params={job['params']}", flush=True)
    t0 = time.time()
    try:
        msg = jobs.run(job) or ""
    except Exception:
        traceback.print_exc()
        return 1
    (STATE / "last_message.txt").write_text(str(msg))
    print(f"[job] finished in {time.time() - t0:.0f}s: {msg}", flush=True)
    return 0


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--job-file":
        sys.exit(main_file(sys.argv[2]))
    sys.exit(main(sys.argv[1]))
