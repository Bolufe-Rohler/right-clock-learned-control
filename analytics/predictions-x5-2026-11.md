# Campaign 3 (X5): pre-registered predictions (committed 2026-11-19, before any X5 run)

Plan: `claude/analytics-paper-extension-plan-2026-11.md`; decisions of 19 Nov (Antonio): the
three in-run knobs (UES threshold multiplier, CMA-ES step-size kick, CMA-ES tolerance scale),
one checkpoint clock (2 % of the budget), bars re-tuned over all knobs, recipe `ppo_g13` =
`ppo_g12`'s parameters, partial and event-clock replays. Code: this commit (engine `ues13`,
`external/uescmaes-rl/src/uescmaes_rl/inrun.py`, `mhrl/ues_inrun.py`).

**Why rewritten.** Campaign 2 failed the original hypothesis H (knob type predicts feedback;
`analytics/predictions-2026-11-scored.md`). These predictions test the refined hypothesis:

**H'.** A learned controller needs state feedback where the engine has state-dependent events
(restarts, stops) that the controller's decision clock does not see. A replay indexed by the
right event clock recovers what a replay indexed by decision count misses.

In `ues13` the decisions mix segment starts and in-run checkpoints. The number of checkpoints
per segment varies from run to run (CMA-ES hands budget back when it converges), so the decision
index no longer lines up with segment starts; the event clock (segment, checkpoint within the
segment) does.

**Units** as before: paired differences in mean R on the confirmation bands (CEC'22 cells:
confirmation and confirmation_regen reported separately; predictions scored on confirmation),
95 % paired bootstrap intervals, training seeds 3, 4, 5; "a cell shows X" = two of three seeds
with the interval on that side. 19 cells (campaign 1's UES cells).

## P5a: the event clock recovers what the index clock misses

In the cells that show `feedback_det` (R4det - R3a) > 0, a majority show `event_clock`
(R3ev - R3a) > 0, and averaged over those cells and seeds, `feedback_event_det`
(R4det - R3ev) <= 0.5 x `feedback_det`. If no cell shows `feedback_det` > 0, P5a is void and
reported as such.

## P5b: on the event clock, the structural knobs need no feedback

`partial_rs_event_det` (R4det - PRrsev: structural knobs replayed on the event clock, in-run
knobs closed-loop) shows > 0 in at most one cell. **Falsifier:** two or more cells.

## P5c: the in-run knobs carry feedback in some cells, not everywhere

`partial_in_event_det` (R4det - PRinev) shows > 0 in at least one cell and in fewer than ten of
the 19. Among the cells that show it, f21-f24 (the functions where the useful search scale is
most likely to change within a run) are over-represented relative to their share of the 19
(4/19).

## P5d (descriptive, not a test of H')

`x5_vs_g12.csv`: ues13/`ppo_g13` against ues/`ppo_g12`, per function and seed, and the two
engines' budget-matched and best-of-ten bars. H' does not predict whether the in-run knobs
improve UES-CMA-ES; the result is reported either way.

## Reporting

Every prediction is reported as held, failed or void, with the cells. Analyses not listed here
are exploratory and labelled so.
