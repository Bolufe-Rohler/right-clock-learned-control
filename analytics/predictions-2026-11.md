# Campaign 2: pre-registered predictions (committed 2026-11-18, before any campaign-2 run)

Plan: `claude/analytics-paper-extension-plan-2026-11.md` (Research Program project). Code: this
commit (`mhrl/ledger.py` campaign 2, `mhrl/replay.py` partial replay, `mhrl/tfppo.py` schedule
base, `mhrl/cluster.py` stages A2-C2, `mhrl/analytics.py --campaign2`). X5 (UES-CMA-ES with
in-run knobs) is not part of this campaign; its predictions (P5) are in the plan and will be
committed with its code.

**Hypothesis H.** A learned controller of a restart metaheuristic needs state feedback only
through knobs that act on a running local search (in-run knobs: read while a local run is in
progress). Knobs read only when a new run starts (restart-level) can be replaced by an
open-loop schedule without loss.

Knob groups (`ledger.KNOB_GROUPS`): BIPOP and BIPOP-aCMA in-run = {a0 step-size kick, a1
tolerance scale}, restart-level = {a2 population scale, a3 regime ratio}. L-SHADE and jSO: all
four in-run. UES-CMA-ES `g12`: all ten restart-level.

**Units.** As in the first campaign: paired differences in mean R = -log10(max(error, 1e-8)) on
the confirmation bands (BBOB: confirmation; CEC'22: confirmation and confirmation_regen, each
reported), 95 % paired bootstrap intervals (`analytics.bootstrap`, B = 10,000), three training
seeds (3, 4, 5). **"A cell shows X"** = at least two of the three seeds have the interval on that
side of zero. Arms (labels in `mhrl/replay.py`): PRin / PRrs = deterministic policy with the
in-run / restart-level knobs replaced by their median replay; PRinyk / PRrsyk = sampled policy
with that group yoked to extraction run i mod n.

**Feedback cells of the first campaign** (feedback_det = R4det - R3a, interval > 0, confirmation):
MLP (`ppo_res_e10`) bipop f15, f18, f20, f23; bipopa f15, f16, f18, f20.
LSTM (`ppo_res_lstm`) bipop f16, f20, f23; bipopa f15, f20, f23.

## P1 (X1, BIPOP and BIPOP-aCMA, 22 cells, MLP and LSTM)

- (a) `partial_rs_det` = R4det - PRrs: no cell shows it > 0 (replaying the restart-level knobs
  costs nothing). Same for `partial_rs_sampled` = R4sampled - PRrsyk.
- (b) `partial_in_det` = R4det - PRin: in a majority of each recipe's feedback cells (at least
  5 of 8 MLP, 4 of 6 LSTM) the cell shows it > 0; averaged over those cells and seeds,
  partial_in_det >= 0.5 x feedback_det.
- **Falsifier:** two or more cells per recipe that show `partial_rs_det` > 0.

## P2 (X2, descriptive; `time_dependence.csv`, deterministic extraction-band actions)

The between-decision-index share of a knob's action variance has a higher median over the UES
knobs and over the BIPOP / BIPOP-aCMA restart-level knobs than over the BIPOP / BIPOP-aCMA
in-run knobs and the L-SHADE / jSO knobs. Not a test of H by itself.

## P3 (X3, `ppo_ressched_e10`: MLP residual around the cell's R2bm schedule, 24 cells)

- (a) `vs_schedule_det` = R4det - R2bm: no cell shows it < 0.
- (b) In a majority of the MLP feedback cells (at least 5 of 8), `vs_best10_det` = R4det - T10
  shows > 0.

## P4 (X4, L-SHADE on BBOB f15-f24, MLP and LSTM, 10 new cells)

No cell has the UES pattern: `discovery` (R3a - R2bm) > 0 together with `feedback_det`
containing zero, for the same recipe. Wherever an L-SHADE arm beats its budget-matched tuned bar
(`vs_bar_det` > 0), `feedback_det` > 0 in the same cell.

## Reporting

Every prediction is reported as held or failed, with the cells, whatever the outcome. Analyses
not listed here are exploratory and labelled so.
