"""`run_metadata.json` — the single authoritative record of a job.

Adapted from de-rl2's `run_metadata.py`, whose design is better than anything
written cold. Three of its decisions are copied deliberately:

1. **Written at start with `exit_status: "running"`, rewritten at finish.** A run
   killed by a SLURM timeout is labelled `timeout`, not left looking
   half-finished. The finish record is written from a shell trap, so a crash in
   the middle still flips the status.
2. **`resolved_config` is the config AFTER overrides.** The record, not the
   on-disk config file, is what actually ran -- which matters the moment a smoke
   mode scales the dimension and budget down.
3. **The seed bands are written into the record itself**, so the methods section
   can state without reading source that training, learning-curve and
   final-evaluation rollouts never share a seed.

Three fields are ours rather than de-rl2's, and each exists because Phase A
found it mattered:

    backend      PyCMAAdapter | NumpyCMAES.  The two are NOT interchangeable
                 (knob-enumeration section 0.9: fourteen orders of magnitude on
                 an ill-conditioned function), so a result without this field
                 cannot be interpreted.
    dimension    three campaign dimensions now (20 campaign, 30 publication,
                 40 scalability); a z-score is only comparable within one.
    orth_mode    corrected | legacy_port, ruled a provenance field 2026-09-11.

SHARDING. One arm is one directory, but a SLURM array splits that arm across
many tasks, and every task would write the same `run_metadata.json`. Last writer
wins -- so a task that died leaves the arm labelled `completed` by whichever
sibling finished after it, and the report's provenance section, whose whole job
is to say "this job died", says the opposite. Sharded jobs therefore write
`run_metadata.task<NN>.json`, and `load` merges them: the arm's status is the
WORST status present, never the last one written.
"""

from __future__ import annotations

import hashlib
import json
import os
import platform
import socket
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

METADATA_FILE = "run_metadata.json"
SHARD_GLOB = "run_metadata.task*.json"
_TS = "%Y-%m-%dT%H:%M:%SZ"

# How bad each terminal status is.  A merged arm reports the WORST of its
# shards: one dead task out of twenty-eight makes the arm incomplete, and no
# amount of siblings writing "completed" afterwards changes that.
_SEVERITY = {"completed": 0, "running": 1, "interrupted": 2,
             "timeout": 3, "unknown": 4, "failed": 5}

# Reserved seed bands.  Recorded so the separation is a documented fact rather
# than a claim about source code.  The evaluation bands match the methodology
# plan section 2.4: 25 common seeds for internal comparisons, 51 for the
# CEC-protocol table at d = 30.
SEED_BANDS = {
    "train_episode": "run_seed * 1_000_000 + episode_index",
    "train_eval_rollout": 800_000,
    "final_eval_25": 900_000,
    "final_eval_51_cec": 950_000,
}

_ORDER = [
    "arm", "kind", "mode", "git_commit", "git_dirty", "git_untracked",
    "suite", "suite_version", "dimension", "budget", "backend", "orth_mode",
    "slurm_job_id", "slurm_array_task_id", "shard", "n_shards",
    "hostname", "cpu_count",
    "started_at", "finished_at", "wall_seconds", "exit_status",
    "python_version", "library_versions", "config_sha256", "seed_bands",
    "resolved_config",
]


def _git(*args, cwd=None):
    try:
        return subprocess.check_output(["git", *args], cwd=cwd,
                                       stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return ""


def _library_versions():
    out = {}
    for mod in ("numpy", "scipy", "cma", "ioh", "opfunu", "cocoex", "tensorflow", "pandas"):
        try:
            if mod == "tensorflow":
                # Version lookup must not initialize a DL runtime in baseline jobs.
                from importlib.metadata import PackageNotFoundError, version
                try:
                    out[mod] = version("tensorflow-cpu")
                except PackageNotFoundError:
                    out[mod] = version("tensorflow")
            else:
                out[mod] = __import__(mod).__version__
        except Exception:
            out[mod] = None
    return out


def config_sha256(config: dict) -> str:
    """Hash of the RESOLVED config, for the pre-registration record."""
    blob = json.dumps(config, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(blob).hexdigest()


def path_for(out_dir, shard=None) -> Path:
    """The record this task owns.  `shard` is the SLURM array task id."""
    if shard is None:
        return Path(out_dir) / METADATA_FILE
    return Path(out_dir) / f"run_metadata.task{int(shard):03d}.json"


def start(out_dir, *, arm, kind, resolved_config, suite, dimension, budget,
          backend, orth_mode="corrected", suite_version="", mode="full",
          repo_root=None, shard=None, n_shards=None, extra=None) -> dict:
    """Write the start record.  `exit_status` is "running" until `finish`.

    `extra` is merged in AFTER `config_sha256` is computed, which is what makes
    it the right home for a shard's own slice of the work: every task of an
    array must share one config hash, or the merge in `load` reports MIXED and
    condemns a perfectly good arm.
    """
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    rec = {
        "arm": arm,
        "kind": kind,                       # train | evaluate | static | gate
        "mode": mode,                       # full | smoke
        "git_commit": _git("rev-parse", "HEAD", cwd=repo_root),
        # TRACKED changes only.  `--porcelain` alone also lists untracked files,
        # and on Narval `00-setup.sh` writes an untracked
        # `requirements-narval-lock.txt` into the repo -- so every one of the 14
        # REF tasks (2026-09-22) and all 300 Stage-1 tasks would be stamped
        # `dirty: True` by a file that cannot change what the run did.  A flag
        # that is always on tells you nothing the one time it matters.  The
        # untracked names are still recorded, just not as "the code was edited".
        "git_dirty": bool(_git("status", "--porcelain", "--untracked-files=no",
                               cwd=repo_root)),
        "git_untracked": [l[3:] for l in
                          _git("status", "--porcelain", cwd=repo_root).splitlines()
                          if l.startswith("?? ")][:20],
        "suite": suite,
        "suite_version": suite_version,
        "dimension": int(dimension),
        "budget": int(budget),
        "backend": backend,
        "orth_mode": orth_mode,
        "slurm_job_id": os.environ.get("SLURM_JOB_ID"),
        "slurm_array_task_id": os.environ.get("SLURM_ARRAY_TASK_ID"),
        "hostname": socket.gethostname(),
        "cpu_count": os.cpu_count(),
        "started_at": datetime.now(timezone.utc).strftime(_TS),
        "finished_at": None,
        "wall_seconds": None,
        "exit_status": "running",
        "python_version": sys.version.split()[0],
        "library_versions": _library_versions(),
        "config_sha256": config_sha256(resolved_config),
        "seed_bands": SEED_BANDS,
        "resolved_config": resolved_config,
    }
    if shard is not None:
        rec["shard"] = int(shard)
        rec["n_shards"] = int(n_shards) if n_shards else None
    if extra:
        rec.update(extra)
    _write(out_dir, rec, shard)
    return rec


def finish(out_dir, status="completed", shard=None) -> dict:
    """Rewrite the record with a terminal status.  Call from a trap."""
    p = path_for(out_dir, shard)
    rec = json.loads(p.read_text()) if p.exists() else {"exit_status": "unknown"}
    now = datetime.now(timezone.utc)
    rec["finished_at"] = now.strftime(_TS)
    if rec.get("started_at"):
        t0 = datetime.strptime(rec["started_at"], _TS).replace(tzinfo=timezone.utc)
        rec["wall_seconds"] = round((now - t0).total_seconds(), 3)
    rec["exit_status"] = status
    _write(Path(out_dir), rec, shard)
    return rec


def load(out_dir) -> dict | None:
    """The arm's record: the single file, or the merge of its shards.

    A sharded arm has no single truth to read, so the merge takes the worst
    status, the earliest start, the latest finish, and the union of the
    distinct config hashes -- more than one hash means the array tasks did not
    all run the same configuration, which invalidates the arm.
    """
    out_dir = Path(out_dir)
    p = path_for(out_dir)
    shards = sorted(out_dir.glob(SHARD_GLOB))
    if p.exists() and not shards:
        return json.loads(p.read_text())
    if not shards:
        return None
    recs = []
    for s in shards:
        try:
            recs.append(json.loads(s.read_text()))
        except Exception:
            recs.append({"exit_status": "unknown", "shard": None})
    if p.exists():
        # A STRAY UNSHARDED RECORD DOES NOT ERASE THE SHARDS.  Returning it
        # early -- which is what this did -- is exactly the "last writer wins"
        # failure sharding exists to prevent: one unsharded rerun, or the shell
        # trap invoked without `--shard` (its default is None), and a failed
        # task, a missing task and the MIXED-hash check all vanish behind a
        # record that reads `completed`.
        try:
            recs.append(json.loads(p.read_text()))
        except Exception:
            recs.append({"exit_status": "unknown", "shard": None})
    return _merge(recs)


def _merge(recs: list[dict]) -> dict:
    statuses = [r.get("exit_status", "unknown") for r in recs]
    worst = max(statuses, key=lambda s: _SEVERITY.get(s, 4))
    base = dict(next((r for r in recs if r.get("exit_status") == worst), recs[0]))
    counts = {}
    for s in statuses:
        counts[s] = counts.get(s, 0) + 1
    base["exit_status"] = worst
    base["shard_statuses"] = counts
    base["n_shards_present"] = len(recs)
    expected = {r.get("n_shards") for r in recs if r.get("n_shards")}
    # An int when the shards agree, else the MAX -- `report.build` guards with
    # isinstance(int) and silently skipped its missing-task check when this came
    # back as a list, printing "13/[14, 28]".  Disagreement is itself reported.
    base["n_shards_expected"] = (sorted(expected)[0] if len(expected) == 1
                                 else (max(expected) if expected else None))
    if len(expected) > 1:
        base["n_shards_disagree"] = sorted(expected)
    starts = [r["started_at"] for r in recs if r.get("started_at")]
    fins = [r["finished_at"] for r in recs if r.get("finished_at")]
    base["started_at"] = min(starts) if starts else None
    base["finished_at"] = max(fins) if fins else None
    base["wall_seconds"] = sum(r.get("wall_seconds") or 0 for r in recs) or None
    base["git_dirty"] = any(r.get("git_dirty") for r in recs)

    # EVERY FIELD THAT MUST AGREE IS CHECKED, not just the config hash.  `base`
    # is copied from the WORST shard, so without this a failed task running the
    # wrong backend or dimension donates them to the merged record -- and the
    # realistic case is quieter still: fix a bug, re-queue the three dead tasks,
    # `resolved_config` is unchanged so the hash matches, and 25 of 28 tasks ran
    # the old code with nothing to say so.  `report.build` only compares
    # backends ACROSS arms, never across shards of one.
    mixed = {}
    for field in ("config_sha256", "backend", "dimension", "orth_mode",
                  "git_commit", "suite"):
        vals = sorted({str(r.get(field)) for r in recs if r.get(field) is not None})
        if len(vals) > 1:
            mixed[field] = vals
            base[field] = "MIXED:" + ",".join(
                v[:8] if field in ("config_sha256", "git_commit") else v
                for v in vals)
    base["mixed_fields"] = mixed or None
    base.pop("shard", None)
    return base


ATTEST_FILE = "equivalence_attestation.json"


def attest(out_dir, *, note, checked_by, fields=("git_commit",)) -> dict:
    """Record that a flagged disagreement between shards was CHECKED and is benign.

    An arm assembled over hours spans commits, and `_merge` rightly flags that.
    But "flagged" must not become permanent noise that readers learn to skip --
    that is how a real mismatch gets ignored.  So a disagreement can be closed,
    by someone stating what they checked, in a file that sits beside the records.

    This is deliberately NOT automatic.  Nothing here decides that two commits
    are equivalent; a person (or an agent that read the diff) says so and signs
    it, and the report prints the note verbatim next to the flag so a reader can
    judge the claim rather than the absence of a warning.
    """
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    rec = {"note": str(note), "checked_by": str(checked_by),
           "fields": list(fields),
           "attested_at": datetime.now(timezone.utc).strftime(_TS)}
    (out_dir / ATTEST_FILE).write_text(json.dumps(rec, indent=2))
    return rec


def attestation(out_dir) -> dict | None:
    p = Path(out_dir) / ATTEST_FILE
    return json.loads(p.read_text()) if p.exists() else None


def shard_report(out_dir) -> list[dict]:
    """Per-shard status, for naming exactly which array tasks died."""
    out_dir = Path(out_dir)
    rows = []
    for s in sorted(out_dir.glob(SHARD_GLOB)):
        try:
            r = json.loads(s.read_text())
        except Exception:
            rows.append({"shard": s.name, "exit_status": "unreadable"})
            continue
        fns = r.get("shard_functions")
        rows.append({"shard": r.get("shard"), "exit_status": r.get("exit_status"),
                     "wall_seconds": r.get("wall_seconds"),
                     "functions": ",".join(str(x) for x in fns) if fns else ""})
    return rows


def _write(out_dir: Path, rec: dict, shard=None) -> None:
    ordered = {k: rec[k] for k in _ORDER if k in rec}
    ordered.update({k: v for k, v in rec.items() if k not in ordered})
    target = path_for(out_dir, shard)
    tmp = target.with_suffix(".tmp")
    tmp.write_text(json.dumps(ordered, indent=2))
    tmp.replace(target)


if __name__ == "__main__":       # the shell-trap interface
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=("finish",))
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--status", default="completed")
    ap.add_argument("--shard", default="")
    a = ap.parse_args()
    sh = int(a.shard) if a.shard else None
    print(json.dumps(finish(a.out_dir, a.status, sh)["exit_status"]))

