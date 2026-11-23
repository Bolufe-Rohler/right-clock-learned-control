# Campaign 4: restart-clock replay for BIPOP and BIPOP-aCMA, pre-registered predictions

Committed 2026-11-20, before any campaign-4 run. Code: this commit (`mhrl/replay.py`
`event_tables` / `apply_override` clock "event", labels `rpev_`, `prinev_`, `prrsev_`;
cluster stage C4; `mhrl.analytics --campaign4`). Evaluation only, on the policies trained in
campaigns 1 and 2 and their recorded extraction-band runs.

**H'** (formed after campaign 2, held in X5, `analytics/predictions-x5-2026-11-scored.md`): a
learned controller needs state feedback where the engine has state-dependent events its
decision clock does not see; a replay on the right event clock recovers what a replay indexed by
decision count misses.

**The restart clock.** BIPOP and BIPOP-aCMA decide every 2 % of the budget, but restart at
state-dependent times. From each source's deterministic extraction runs:
- in-run knobs (a0 step-size kick, a1 tolerance scale): median over runs at (restart r,
  decision c within restart r);
- restart-level knobs (a2 population scale, a3 regime ratio): median over runs of the value in
  effect when restart k began, played at every decision as the value for the next restart
  (r + 1), so the next restart reads it whenever it happens.
Restart counts come from the observation (`min(n_restarts / 20, 1)`), capped at 20. Tests:
tables built from a single run, replayed on that run's instance and seed while the policy
outputs other actions, reproduce it exactly (both engines, runs with restarts).

**Arms:** `rpev_<src>` all knobs from the tables (R3ev); `prinev_<src>` in-run knobs from the
tables, restart-level knobs closed-loop (PRinev); `prrsev_<src>` restart-level knobs from the
tables, in-run closed-loop (PRrsev). Sources: `ppo_res_e10_s{3,4,5}_tf`,
`ppo_res_lstm_s{3,4,5}_tf`, `ppo_ressched_e10_s{3,4,5}_tf`; 22 cells.

**Units** as before: confirmation band, paired 95 % bootstrap intervals, three training seeds;
"a cell shows X" = two of three seeds with the interval on that side.

**Feedback cells** (feedback_det = R4det - R3a > 0, `analytics/results2/`):
- e10 (MLP): bipop f15, f18, f20, f23; bipopa f15, f16, f18, f20 (8)
- LSTM: bipop f16, f20, f23; bipopa f15, f20, f23 (6)
- ressched (MLP around R2bm): bipop f15, f16, f18, f20, f23; bipopa f15, f16, f18, f20, f24 (10)

## P6a: the restart clock recovers what the index clock misses

For each recipe, in its feedback cells: a majority show `event_clock` (R3ev - R3a) > 0, and
averaged over those cells and seeds, `feedback_event_det` (R4det - R3ev) <= 0.5 x
`feedback_det`.

## P6b: on the restart clock, the restart-level knobs need no feedback

`partial_rs_event_det` (R4det - PRrsev) shows > 0 in at most one cell per recipe (against 5 MLP
and 2 LSTM cells for the index-clock replay of the same knobs in campaign 2).
**Falsifier:** two or more cells for any recipe.

## P6c: feedback that survives the restart clock is carried by the in-run knobs

In every cell where `feedback_event_det` shows > 0, `partial_in_event_det` (R4det - PRinev)
shows > 0 too, for the same recipe. (The tolerance scale decides when a run stops, so H' does
not ask it to be replayable.)

## Reporting

Every prediction is reported as held or failed, per recipe, with the cells. Anything else is
exploratory and labelled so.
