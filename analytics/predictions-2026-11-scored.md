# Campaign 2: predictions scored (2026-11-19)

Predictions: `analytics/predictions-2026-11.md` (commit 272c1e6, before the runs). Data:
`analytics/results2/` (Nibi, commit 9933784). Script: `analytics/score_predictions.py`. Band:
confirmation (the CEC'22 regenerated band shows almost nothing either way and is reported in the
script's output). "Cell shows X" = two of three seeds with the 95 % interval on that side.

| | Prediction | Outcome |
|---|---|---|
| P1a | replaying the restart-level knobs costs nothing (falsifier: >= 2 cells per recipe where it loses) | **Failed.** partial_rs_det > 0 in 5 MLP cells (bipop f15, f18, f23; bipopa f15, f18) and 2 LSTM cells (bipop f20, f23); never < 0 |
| P1b | replaying the in-run knobs loses in a majority of feedback cells; mean loss >= half the feedback gain | **MLP failed** (4 of 8 cells; ratio 0.58 holds). **LSTM held** (5 of 6; ratio 1.02) |
| P2 | between-index share higher for UES and BIPOP restart-level knobs than for BIPOP in-run and DE knobs | **Failed for DE.** Medians: UES 0.87, DE 0.88, BIPOP restart-level 0.54, BIPOP in-run 0.48 |
| P3a | residual around R2bm never below R2bm | **Held.** 0 of 24 cells below, 5 above |
| P3b | it beats T10 in >= 5 of the 8 MLP feedback cells | **Failed.** 2 of 8 (bipop f20, f23). Over all 24 cells: above T10 in 6, below in 1 |
| P4 | L-SHADE BBOB: no cell with discovery > 0 and no feedback; wherever R4 beats its bar, the gain is feedback | **First part held, second failed** at f19 (both recipes beat the bar by about 0.1 with no feedback gain). No cell shows a feedback gain at all |

Exploratory (not predicted): on the same 24 cells, the residual around the schedule
(`ppo_ressched_e10`) beats its budget-matched bar in 6 cells and loses in 0 (mean +0.26); the
residual around the constant (`ppo_res_e10`) 6 up / 5 down (mean -0.14), the LSTM 4 up / 2 down
(mean -0.04). Its discovery credit is never positive: everything it adds to the schedule is feedback.
