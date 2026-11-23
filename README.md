# On the Right Clock: When Learned Control of Metaheuristics Needs Feedback

Code, pre-registered predictions and result tables for the paper of that title by
Antonio Bolufé-Röhler (University of Prince Edward Island), submitted to *Analytics* (MDPI).

The paper asks what a learned controller of a metaheuristic has actually learned: a better
configuration, a better schedule, or a response to the state of the search. An attribution
ladder answers it per cell (engine × function). The ladder compares the policy with tuned
constants, tuned schedules and open-loop replays of its own actions, each replay indexed by a
different clock. Four campaigns on 72 cells cover six engines: UES-CMA-ES with and without
in-run knobs, BIPOP-CMA-ES, BIPOP-aCMA-ES, L-SHADE and jSO. The functions are BBOB f15–f24
and nine CEC'22 functions, all at D = 20.

## What is here

| Path | Contents |
|---|---|
| `mhrl/` | Engines, benchmarks (BBOB through IOHexperimenter; CEC'22 with its official data files), tuners, PPO and LSTM training in TensorFlow, replay on each clock, the ladder analysis, the cluster stages. |
| `external/uescmaes-rl/` | The UES-CMA-ES engine and its PPO controller, with the in-run knobs added for campaign 3. `VENDORED.md` lists every change. |
| `analytics/seed_ledger.json` | Every seed the campaigns used, fixed before the runs (`mhrl/ledger.py` writes it). |
| `analytics/predictions-*.md` | The pre-registered predictions of campaigns 2, 3 and 4, each committed before its runs, with the scored versions (`*-scored.md`) and the scripts that score them (`score_*.py`). |
| `analytics/results{,2,3,4}/` | Result tables after campaigns 1, 2, 3 and 4. `results4/` covers all four and is the one the paper uses. |
| `paper/` | The LaTeX source (MDPI template). `paper/scripts/stats_figures.py` computes every count and mean in the results section, and both figures, from `analytics/results4/`. |
| `slurm/narval/` | Scripts that ran the campaigns on the Digital Research Alliance of Canada clusters (Nibi). |
| `tests/` | Bit-identity and replay tests (see below). |

### The result tables

| File | One row per |
|---|---|
| `runs.csv.gz` | run: cell, engine, function, band, arm, instance, seed, R = −log10(max(error, 1e-8)), solved, evaluations to target |
| `arms.csv` | arm and band: success rate, mean and median R |
| `tuned_bars.csv` | tuned bar (constant, schedule, budget-matched, best of 20) |
| `gains.csv` | comparison and training seed: paired difference in R and in success, with 95% bootstrap intervals (B = 10,000) |
| `costs.csv` | cell and recipe: training episodes against tuning runs |
| `time_dependence.csv`, `x5_vs_g12.csv` | the time-dependence measures of campaign 2; the in-run engine against the original |
| `ladder.md` | the full ladder, cell by cell, in readable form |

## Quick start

Python 3.12.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

pytest tests                              # replay, clocks and bit-identity tests (a few minutes)
python paper/scripts/stats_figures.py     # the paper's numbers -> paper/generated/, figures -> paper/figures/
python analytics/score_predictions.py     # campaign 2's predictions, scored
python analytics/score_x5.py              # campaign 3
python analytics/score_c4.py              # campaign 4
```

To build the paper: `cd paper && latexmk -pdf main.tex`.

## Pre-registration

Each campaign's predictions, and the code that scores them, were committed before its runs.
This repository is a release snapshot, so those commits are in the development repository's
history. The files here are byte-identical to the committed ones:

| Campaign | File | Committed | sha256 (first 16) |
|---|---|---|---|
| 2 | `analytics/predictions-2026-11.md` | `272c1e6`, 2026-11-18 | `2af9f7b5cbecabd0` |
| 3 | `analytics/predictions-x5-2026-11.md` | `b963c19`, 2026-11-19 | `a3ff827b1d79ecf5` |
| 4 | `analytics/predictions-c4-2026-11.md` | `40d1d74`, 2026-11-20 | `09871f796bc510ad` |

The predictions files and the seed ledger are kept exactly as written, including their
references to the planning documents of the time.

## Rerunning the campaigns

`slurm/narval/README.md` gives the commands: setup, a preflight on one node, then stages A
(tuning), B (training), C (evaluation) and D (analysis) for each campaign. Stage D runs
`python -m mhrl.analytics --campaign4`, which builds every table in `analytics/results4/`
from the raw evaluation outputs. The campaigns took roughly 20,000 core-hours.

The trained controllers and the raw outputs of every stage (about 170 MB) are not in git.
They will be deposited on Zenodo with this release.

## Tests

- `test_ues13.py`: with neutral in-run knobs, a UES-CMA-ES episode is bit-identical to the
  original engine's; the tuners and the ladder run end to end.
- `test_replay.py`, `test_campaign2.py`: replays and partial replays; a residual policy with
  zero scale is exactly its schedule.
- `test_restart_clock.py`: a replay indexed by the restart clock reproduces its source run
  exactly, including runs with many restarts.

## License

Code: MIT (`LICENSE`). Result tables, predictions and paper text: CC BY 4.0. The files
`paper/mdpi.cls`, `paper/mdpi.bst` and the logos are MDPI's template and follow MDPI's terms.

## Acknowledgments

Supported by the Natural Sciences and Engineering Research Council of Canada (NSERC),
RGPIN-2021-03205. Computations were enabled in part by ACENET and the Digital Research
Alliance of Canada.

## Citation

See `CITATION.cff`. The paper's reference will be added on publication.
