# Campaign 3 (X5): predictions scored (2026-11-20)

Predictions: `analytics/predictions-x5-2026-11.md` (commit b963c19, before the runs). Data:
`analytics/results3/` (Nibi, commit fd77055; 0 expected evaluations missing). Script:
`analytics/score_x5.py`. Confirmation band; "cell shows X" = two of three seeds with the 95 %
interval on that side. 19 cells, engine ues13 (UES-CMA-ES with in-run knobs), recipe ppo_g13.

| | Prediction | Outcome |
|---|---|---|
| P5a | where feedback shows (R4 - R3a > 0), the event-clock replay recovers it: event_clock > 0 in a majority, R4 - R3ev <= half the feedback | **Held.** Feedback cells f16, f23; event_clock > 0 in both; mean R4 - R3ev = 0.15 against half the feedback = 0.81. No cell shows feedback beyond the event-clock replay |
| P5b | structural knobs replayed on the event clock cost nothing (falsifier: >= 2 cells) | **Held.** 0 cells. On the index clock the same replay loses in 4 cells (CEC f2, f7; f16, f23) |
| P5c | in-run knobs carry feedback in 1-9 cells, f21-f24 over-represented | **Held, thinly.** One cell: f23 (Katsuura) |
| P5d | descriptive: ppo_g13 vs ppo_g12 | ues13 better in f21, f22, f23 and CEC f7, worse in none (mean +0.00). The best tuned arm improves too (mean +0.13; f15 +0.84, f23 +0.54, CEC f7 +0.59, CEC f11 +0.56, CEC f4 +0.44) |

Reading: adding in-run checkpoints made UES-CMA-ES's decision index misaligned with its
segment starts; the apparent feedback that appeared (f16, f23) is almost entirely that
misalignment, and a replay on the event clock removes it. Real feedback through the in-run
knobs shows in one cell (f23). The in-run knobs mostly help open-loop (as tuned constants or
schedules), and the learned controller's gain over ppo_g12 sits where Antonio expected the
critical scale to move (f21-f23).
