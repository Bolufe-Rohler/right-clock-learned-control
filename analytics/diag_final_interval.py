"""Diagnostic (2026-11-23, external review): how much do the campaign-4 restart-clock tables change
if a restart that begins in the final decision interval is counted?

event_tables() reads the restart count from the observations that precede each decision
(obs[:, 0..T-1]). A restart that begins after the last decision is visible only in the terminal
observation obs[:, T], so its restart-level settings (the last action's) never enter table_rs.
This script rebuilds the tables of every campaign-4 source both ways (the original builder,
frozen below as event_tables_v1, and the fixed mhrl.replay.event_tables) and reports, per source,
how many extraction runs had a final-interval restart and whether table_rs (or table_in) changes.
Nothing is evaluated or written to the run tree.

    export MHRL_RESULTS=$SCRATCH/mhrl-analytics/results MHRL_MODELS=$SCRATCH/mhrl-analytics/models
    python analytics/diag_final_interval.py            # -> diag_final_interval.csv + summary
"""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # the repository root
from mhrl import ledger  # noqa: E402
from mhrl.cluster import _rl, _x3_rl  # noqa: E402
from mhrl.replay import _load_source, event_tables, restart_count, unpad  # noqa: E402


def terminal_count(obs, i, L):
    """Restart count in the terminal observation of run i (None if it was not recorded)."""
    if L < obs.shape[1] and np.all(np.isfinite(obs[i, L])):
        return restart_count(obs[i, L])
    return None


def event_tables_v1(obs, act64, in_idx, rs_idx):
    """The table builder campaign 4 ran with (mhrl.replay.event_tables before 2026-11-23),
    frozen here: restart counts read only from the observations preceding decisions."""
    cells, rs = {}, {}
    for i, a in enumerate(unpad(act64)):
        r_prev, c = None, 0
        rt = [restart_count(obs[i, t]) for t in range(len(a))]
        for t in range(len(a)):
            c = 0 if rt[t] != r_prev else c + 1
            r_prev = rt[t]
            cells.setdefault((rt[t], c), []).append(a[t][in_idx])
        for k in range(1, max(rt) + 1 if rt else 1):
            before = [t for t in range(len(a)) if rt[t] < k]
            if before:
                rs.setdefault(k, []).append(a[before[-1]][rs_idx])
    table_in = {}
    for (r, c) in sorted(cells):
        table_in.setdefault(str(r), []).append(np.median(np.stack(cells[(r, c)]), axis=0).tolist())
    allrs = [a[t][rs_idx] for a in unpad(act64) for t in range(len(a))]
    table_rs = [np.median(np.stack(allrs), axis=0).tolist() if allrs else []]
    for k in range(1, max(rs) + 1 if rs else 1):
        table_rs.append(np.median(np.stack(rs[k]), axis=0).tolist() if k in rs else table_rs[-1])
    return table_in, table_rs


def main():
    rows = []
    for algo, fid in ledger.EVENT_CELLS:
        g = ledger.KNOB_GROUPS[algo]
        srcs = [l for _, _, l in _rl(algo, False)] + [l for _, _, l in _x3_rl(algo, fid, False)]
        for src in srcs:
            data, _ = _load_source(algo, fid, ledger.DIM, src)
            obs, act = data["obs"], data["act64"]
            runs = unpad(act)
            n_final, n_unknown = 0, 0
            for i, a in enumerate(runs):
                r_end = terminal_count(obs, i, len(a))
                if r_end is None:
                    n_unknown += 1
                elif r_end > restart_count(obs[i, len(a) - 1]):
                    n_final += 1
            ti0, tr0 = event_tables_v1(obs, act, g["in"], g["rs"])
            ti1, tr1 = event_tables(obs, act, g["in"], g["rs"])   # the fixed builder
            n = min(len(tr0), len(tr1))
            changed = [k for k in range(n) if not np.allclose(tr0[k], tr1[k], rtol=0, atol=0)]
            maxdiff = max((float(np.max(np.abs(np.subtract(tr0[k], tr1[k])))) for k in range(n)),
                          default=0.0)
            rows.append({"algo": algo, "fid": fid, "source": src, "runs": len(runs),
                         "final_interval_restarts": n_final, "terminal_obs_missing": n_unknown,
                         "table_rs_len_old": len(tr0), "table_rs_len_new": len(tr1),
                         "table_rs_entries_changed": len(changed) + abs(len(tr1) - len(tr0)),
                         "table_rs_max_abs_diff": round(maxdiff, 6),
                         "table_in_unchanged": ti0 == ti1})
    with open("diag_final_interval.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    aff = [r for r in rows if r["table_rs_entries_changed"]]
    runs = sum(r["runs"] for r in rows)
    fin = sum(r["final_interval_restarts"] for r in rows)
    print(f"sources: {len(rows)}; extraction runs: {runs}; runs with a final-interval restart: "
          f"{fin} ({100 * fin / max(runs, 1):.1f}%); terminal observation missing: "
          f"{sum(r['terminal_obs_missing'] for r in rows)}")
    print(f"sources whose table_rs changes: {len(aff)} of {len(rows)}; table_in changes: "
          f"{sum(not r['table_in_unchanged'] for r in rows)}")
    by_cell = {}
    for r in aff:
        by_cell.setdefault(f"{r['algo']}_f{r['fid']}", []).append(r["source"])
    for cell, s in sorted(by_cell.items()):
        print(f"  {cell}: {len(s)} source(s) -> {', '.join(s)}")
    print("per-source detail: diag_final_interval.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
