import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# (2026-11-16, analytics paper) The cluster keeps results, models and state on scratch:
# MHRL_RESULTS / MHRL_MODELS / MHRL_STATE relocate them. Unset (the desktop) = the paths below,
# exactly as before.
RESULTS = Path(os.environ["MHRL_RESULTS"]) if os.environ.get("MHRL_RESULTS") else ROOT / "results"
CELLS = RESULTS / "cells"
MODELS = Path(os.environ["MHRL_MODELS"]) if os.environ.get("MHRL_MODELS") else ROOT / "models"
STATE = Path(os.environ["MHRL_STATE"]) if os.environ.get("MHRL_STATE") else ROOT / "state"
LOGS = ROOT / "logs"
INBOX = ROOT / "inbox"

for _d in (RESULTS, CELLS, MODELS, STATE, LOGS, INBOX, INBOX / "processed"):
    _d.mkdir(parents=True, exist_ok=True)


def settings():
    s = {"workers": 12, "poll_seconds": 60, "max_attempts": 3}
    f = ROOT / "settings.json"
    if f.exists():
        try:
            s.update(json.loads(f.read_text()))
        except Exception:
            pass
    if "MHRL_WORKERS" in os.environ:
        s["workers"] = int(os.environ["MHRL_WORKERS"])
    return s


def _tag(fid):
    from .suites import tag  # BBOB "f15" (unchanged), CEC 2022 "cec22_f01"
    return tag(fid)


def cell_dir(algo, fid, dim):
    d = CELLS / f"{algo}_{_tag(fid)}_d{int(dim)}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def model_dir(algo, fid, dim, variant):
    d = MODELS / f"{algo}_{_tag(fid)}_d{int(dim)}" / variant
    d.mkdir(parents=True, exist_ok=True)
    return d
