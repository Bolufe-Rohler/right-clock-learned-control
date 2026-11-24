"""Re-queue the campaign-4 replays whose restart-clock tables change with the 2026-11-23 fix.

Reads diag_final_interval.csv (written by analytics/diag_final_interval.py) and, for every
source whose table_rs changes, removes the completion marks of its two affected evaluations,
rpev_<source> (every knob from the tables) and prrsev_<source> (restart-level knobs from the
tables), on each of its bands. prinev_<source> reads only table_in, which the fix does not
touch, so it is left alone. The marks are moved, not deleted, to campaign/C4/superseded-2026-11-23/.
Their old outputs stay in place until the re-run overwrites them (the run archive of
23 Nov 2026 keeps the originals).

    export MHRL_RUN=$SCRATCH/mhrl-analytics
    python analytics/requeue_c4.py diag_final_interval.csv            # dry run: counts only
    python analytics/requeue_c4.py diag_final_interval.csv --apply    # move the marks
    ACCOUNT=def-bolufe_cpu THEN="D4" bash slurm/narval/submit.sh C4
"""
import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # the repository root
from mhrl.bands import bands_for  # noqa: E402
from mhrl.cluster import _sha, stage_dir  # noqa: E402
from mhrl.suites import tag  # noqa: E402

AFFECTED = ("rpev", "prrsev")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("diag_csv")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    rows = [r for r in csv.DictReader(open(a.diag_csv)) if int(r["table_rs_entries_changed"]) > 0]
    d = stage_dir("C4")
    keep = d / "superseded-2026-11-23"
    keys, missing = [], []
    for r in rows:
        algo, fid, src = r["algo"], int(r["fid"]), r["source"]
        for band in bands_for(fid):
            for kind in AFFECTED:
                key = f"{algo}/{tag(fid)}/eval/{band}/{kind}_{src}"
                mark = d / "done" / f"{_sha(key)}.ok"
                (keys if mark.exists() else missing).append((key, mark))
    print(f"sources with changed tables: {len(rows)}; evaluations to re-run: {len(keys)}"
          f" (marks already absent: {len(missing)})")
    if not a.apply:
        print("dry run: nothing moved (add --apply)")
        return 0
    keep.mkdir(exist_ok=True)
    for key, mark in keys:
        mark.rename(keep / mark.name)
    (keep / "requeued.json").write_text(json.dumps(
        {"reason": "restart-clock tables: final-interval restarts (mhrl/replay.py fix of 2026-11-23)",
         "keys": [k for k, _ in keys]}, indent=1))
    print(f"moved {len(keys)} marks to {keep}; now submit stage C4 (then D4)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
