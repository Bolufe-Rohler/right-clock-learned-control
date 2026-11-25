# Campaign 4: predictions rescored after the restart-clock correction (2026-11-24)

Predictions: `analytics/predictions-c4-2026-11.md` (commit 40d1d74, before the runs), unchanged.
Original scoring: `analytics/predictions-c4-2026-11-scored.md` (tables at 99cff5d), kept as it was.

**The correction.** The restart-clock table builder read restart counts only from the observations that
precede each decision. When a restart began after a run's last decision, it was visible only in the terminal
observation. Its restart-level setting therefore never entered the table, and through the medians across
runs other entries could shift. An external review found the defect on 23 Nov 2026. It was fixed in
`mhrl/replay.py` (cfe3d8b), with regression tests including the reviewer's own (5c6dedf).

**Scope.**
- On the campaign-4 sources, 994 of 11,880 extraction runs (8.4%) had such a restart.
- 114 of 198 sources got a different restart-level table; no in-run table changed
  (`analytics/diag_final_interval-2026-11-23.csv`).
- The 264 affected evaluations (`rpev`, `prrsev` of those sources, on each band) were re-run on Nibi with
  the fixed code, unchanged policies and unchanged run pairs. `prinev` reads only the in-run table and was
  not re-run.
- Stage D4 rebuilt `analytics/results4/` (ad17d7d). Script: `analytics/score_c4.py`, unchanged. Confirmation
  band; "cell shows X" = two of three seeds with the 95% interval on that side.

| | Prediction | e10 (MLP) | LSTM | ressched (MLP on R2bm) |
|---|---|---|---|---|
| P6a, original | restart clock beats index clock in a majority of feedback cells; R4 - R3ev <= half the feedback | held (5 of 8; 0.46 <= 0.56) | held (4 of 6; 0.14 <= 0.41) | failed by one cell (5 of 10; 0.27 <= 0.28) |
| **P6a, corrected** | same | **failed** by one cell (4 of 8; 0.48 <= 0.56 holds) | **held** (4 of 6; 0.14 <= 0.41) | **failed** by one cell (5 of 10; 0.25 <= 0.28 holds) |
| P6b, original | restart-level knobs on the restart clock: at most one cell loses | failed: bipop f15, f23; bipopa f20 | failed: bipop f20, f23 | failed: bipop CEC f4, f20, f23; bipopa f15, f20 |
| **P6b, corrected** | same | **failed**: bipop f15, f23; bipopa f15 | **failed**: bipop f20, f23; bipopa f20 | **failed**: unchanged (5 cells) |
| P6c, original | where feedback survives the restart clock, the in-run knobs carry it | held (4 of 4) | held (3 of 3) | held (3 of 3) |
| **P6c, corrected** | same | **held** (4 of 4) | **held** (3 of 3) | **held** (3 of 3) |

**What changed:**
- The map of genuine feedback is unchanged: bipop f20, f23 and bipopa f20 for all three recipes, plus
  bipop f15 for e10. `paper/generated/map.tex` regenerates byte for byte.
- For e10, the restart clock no longer significantly beats the index clock on bipop f23 (mean event-clock
  gain 0.53 -> 0.35 decades), so P6a drops to 4 of 8 cells and fails by one.
- Apparent feedback explained by the restart clock in the selected feedback cells:

  | Recipe | Original | Corrected |
  |---|---|---|
  | e10 | 59% (1.128 -> 0.464) | 58% (1.128 -> 0.479) |
  | LSTM | 83% (0.817 -> 0.135) | 83% (0.817 -> 0.142) |
  | ressched | 53% (0.565 -> 0.265) | 55% (0.565 -> 0.252) |

  Over all 22 BIPOP cells, the corrected figures are 66.3%, 76.1% and 52.2% (the original: 66.3%, 79.0%
  and 46.8%).
- Katsuura (bipop f23, ressched): the policy is 1.74 decades better than the event replay (originally 1.86).
  Per seed: 1.68, 1.48 and 2.07, all three with the interval above zero. It is 1.77 decades better than the
  budget-matched bar (unchanged; no replay involved).
- Rastrigin (bipop f15, e10): the policy is 0.58 decades better than the event replay (originally 0.67).
  Per seed: 0.89, 1.11 and -0.26; two of three with the interval above zero. It is 1.02 decades worse than
  the budget-matched bar (unchanged).
- The reading of the original scoring stands. The restart clock removes most of the apparent feedback in
  the cells that had shown it (55-83%; 52-76% over all 22 BIPOP cells). What survives is an advantage
  over the restart clock, concentrated in bipop f20, f23 and bipopa f20 (plus bipop f15 for e10). In
  those 10 cell x recipe pairs, replaying the in-run knobs on the restart clock loses in 10 and
  replaying the restart-level knobs in 8 (the exceptions: e10 on f20, both engines). Partial replays
  change later states, so these counts locate sensitivity; they do not estimate an interaction between
  the knob groups.
