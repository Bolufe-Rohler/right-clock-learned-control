# Provenance: dated commits from the development repository

This release is a snapshot. The files below were committed, in the development repository
(`Bolufe-Rohler/mh_rl_portfolio`, branch `analytics-paper`), at the commits listed, before or
after the runs as stated. Hashes are the development repository's; dates are commit dates (UTC-5
on the cluster, local otherwise). The release's copies of the predictions files and the seed
ledger are byte-identical to the committed versions (sha256 in README.md).

## `analytics/seed_ledger.json`

- `40d1d74` 2026-11-20 09:18:36 Campaign 4: restart-clock replay for BIPOP / BIPOP-aCMA (H'), predictions; tuner fix
- `b963c19` 2026-11-19 10:19:13 X5: UES-CMA-ES with in-run knobs (engine ues13), campaign 3 stages, predictions
- `272c1e6` 2026-11-18 09:55:29 Campaign 2 (X1, X2, X3, X4): partial replay, schedule base, L-SHADE BBOB, predictions
- `44412eb` 2026-11-16 15:28:13 Analytics paper §7.4: seed ledger, committed before launch

## `analytics/predictions-2026-11.md`

- `272c1e6` 2026-11-18 09:55:29 Campaign 2 (X1, X2, X3, X4): partial replay, schedule base, L-SHADE BBOB, predictions

## `analytics/score_predictions.py`

- `c893627` 2026-11-19 09:25:08 Campaign 2: predictions scored (P1a failed, P1b split, P2 failed for DE, P3a held, P4 mixed)

## `analytics/predictions-2026-11-scored.md`

- `c893627` 2026-11-19 09:25:08 Campaign 2: predictions scored (P1a failed, P1b split, P2 failed for DE, P3a held, P4 mixed)

## `analytics/predictions-x5-2026-11.md`

- `b963c19` 2026-11-19 10:19:13 X5: UES-CMA-ES with in-run knobs (engine ues13), campaign 3 stages, predictions

## `analytics/score_x5.py`

- `daea5c5` 2026-11-20 08:22:58 X5: predictions scored (P5a, P5b held; P5c held on one cell; P5d descriptive)

## `analytics/predictions-x5-2026-11-scored.md`

- `daea5c5` 2026-11-20 08:22:58 X5: predictions scored (P5a, P5b held; P5c held on one cell; P5d descriptive)

## `analytics/predictions-c4-2026-11.md`

- `40d1d74` 2026-11-20 09:18:36 Campaign 4: restart-clock replay for BIPOP / BIPOP-aCMA (H'), predictions; tuner fix

## `analytics/score_c4.py`

- `39dea1b` 2026-11-23 10:03:12 Campaign 4: predictions scored (P6a held for e10 and LSTM, P6b failed, P6c held)

## `analytics/predictions-c4-2026-11-scored.md`

- `39dea1b` 2026-11-23 10:03:12 Campaign 4: predictions scored (P6a held for e10 and LSTM, P6b failed, P6c held)

## `analytics/predictions-c4-2026-11-scored-corrected.md`

- `05ee5c2` 2026-11-24 09:03:43 Campaign 4 rescored after the restart-clock correction; paper numbers regenerated

## Result tables (`analytics/results*`) and the campaign-4 correction

- `ad17d7d` 2026-11-24 08:00:46 -0500 Campaign 4 re-run after the restart-clock fix (cfe3d8b): stage D4 tables
- `cfe3d8b` 2026-11-23 14:45:43 -0400 replay: restart-clock tables include restarts after the last decision
- `99cff5d` 2026-11-23 09:01:36 -0500 Campaign 4: stage D4 tables (Nibi)
- `40d1d74` 2026-11-20 09:18:36 -0400 Campaign 4: restart-clock replay for BIPOP / BIPOP-aCMA (H'), predictions; tuner fix
- `fd77055` 2026-11-20 07:21:20 -0500 Campaign 3 (X5): stage D3 tables (Nibi)
- `b963c19` 2026-11-19 10:19:13 -0400 X5: UES-CMA-ES with in-run knobs (engine ues13), campaign 3 stages, predictions
- `9933784` 2026-11-19 08:16:56 -0500 Campaign 2: stage D2 tables (Nibi)
- `272c1e6` 2026-11-18 09:55:29 -0400 Campaign 2 (X1, X2, X3, X4): partial replay, schedule base, L-SHADE BBOB, predictions
- `3e51739` 2026-11-18 07:48:19 -0500 Analytics campaign: stage D tables (Nibi)
- `698226d` 2026-11-16 15:26:49 -0400 Analytics paper §7.3: replay controllers (R3a, R3b, R1') with unit tests
- `2b67a6e` 2026-11-16 15:21:53 -0400 Analytics paper §7.1: evaluation bands (development, extraction, confirmation)
