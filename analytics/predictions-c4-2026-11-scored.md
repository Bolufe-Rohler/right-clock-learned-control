# Campaign 4: predictions scored (2026-11-23)

Predictions: `analytics/predictions-c4-2026-11.md` (commit 40d1d74, before the runs). Data:
`analytics/results4/` (Nibi, commit 99cff5d; 0 expected evaluations missing). Script:
`analytics/score_c4.py`. Confirmation band; "cell shows X" = two of three seeds with the 95 %
interval on that side. 22 cells (BIPOP, BIPOP-aCMA).

| | Prediction | e10 (MLP) | LSTM | ressched (MLP on R2bm) |
|---|---|---|---|---|
| P6a | restart clock beats index clock in a majority of feedback cells; R4 - R3ev <= half the feedback | **held** (5 of 8; 0.46 <= 0.56) | **held** (4 of 6; 0.14 <= 0.41) | **failed** by one cell (5 of 10, not a majority; 0.27 <= 0.28 holds) |
| P6b | restart-level knobs on the restart clock: at most one cell loses (falsifier >= 2) | **failed**: bipop f15, f23; bipopa f20 | **failed**: bipop f20, f23 | **failed**: bipop CEC f4, f20, f23; bipopa f15, f20 |
| P6c | where feedback survives the restart clock, the in-run knobs carry it | **held** (4 of 4) | **held** (3 of 3) | **held** (3 of 3) |

Reading:
- The restart clock removes much of the apparent feedback. In the feedback cells, the mean gain
  of the policy over the replay drops from 1.13 to 0.46 (e10), 0.82 to 0.14 (LSTM) and 0.57 to
  0.27 (ressched).
- What survives is concentrated in bipop f20, bipop f23 and bipopa f20 (all three recipes), plus
  bipop f15 (e10). There the policy beats every replay, and replaying either knob group on the
  restart clock loses: the two groups act together within a restart.
- For the residual around a schedule, replaying the restart-level knobs on the restart clock is
  worse than on the index clock (5 cells against 1). Those knobs follow the base schedule's
  budget phases, so their right clock is budget time, not restart count (exploratory reading).
