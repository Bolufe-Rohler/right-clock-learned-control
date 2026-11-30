# On the Right Clock: When Learned Control of Metaheuristics Needs Feedback

Code, pre-registered predictions and result tables for the paper of that title by
Antonio Bolufé-Röhler (University of Prince Edward Island), in preparation for submission to
*Analytics* (MDPI).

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
| `inputs/cells/` | The tuned configurations each cell's tuning started from (as of 2026-11-16, before campaign 1); cluster initialisation copies them into the run tree. |
| `analytics/seed_ledger.json` | Every seed the campaigns used, fixed before the runs (`mhrl/ledger.py` writes it). |
| `analytics/predictions-*.md` | The pre-registered predictions of campaigns 2, 3 and 4, each committed before its runs, with the scored versions (`*-scored.md`) and the scripts that score them (`score_*.py`). |
| `analytics/results{,2,3,4}/` | Result tables after campaigns 1, 2, 3 and 4. `results4/` covers all four, includes the campaign-4 correction (below), and is the one the paper uses. |
| `analytics/diag_final_interval*`, `analytics/requeue_c4.py`, `analytics/predictions-c4-2026-11-scored-corrected.md` | The campaign-4 correction: which replay tables changed, which evaluations were re-run, and the rescoring. |
| `PROVENANCE.md` | Dated commits, in the development repository, of the predictions, the ledger, the scoring and the result tables. |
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

python -m pytest -q tests                 # 34 tests, about 4 minutes; run from the repository root
python paper/scripts/stats_figures.py     # the paper's numbers -> paper/generated/, figures -> paper/figures/
python analytics/score_predictions.py     # campaign 2's predictions, scored
python analytics/score_x5.py              # campaign 3
python analytics/score_c4.py              # campaign 4 (after the correction)
python paper/scripts/two_runs.py          # Figure 1 from the engine (about a minute)
```

To build the paper: `cd paper && latexmk -pdf main.tex`.

## Pre-registration

Before each of campaigns 2 to 4, its predictions, each with the rule that decides it, and the analysis
code that computes the compared quantities were committed to the development repository. The short
scripts that apply the rules to the result tables (`score_*.py`) were committed with the scores.
`PROVENANCE.md` lists the dated commits. The predictions files and the seed ledger here are
byte-identical to the committed versions:

| Campaign | File | Committed | sha256 (first 16) |
|---|---|---|---|
| 2 | `analytics/predictions-2026-11.md` | `272c1e6`, 2026-11-18 | `2af9f7b5cbecabd0` |
| 3 | `analytics/predictions-x5-2026-11.md` | `b963c19`, 2026-11-19 | `a3ff827b1d79ecf5` |
| 4 | `analytics/predictions-c4-2026-11.md` | `40d1d74`, 2026-11-20 | `09871f796bc510ad` |

The predictions files and the seed ledger are kept exactly as written, including their references to
the planning documents of the time.

## The campaign-4 correction (23-24 November 2026)

An external review of the first release found that the restart-clock replay missed restarts that
began after a run's last decision: such a restart is visible only in the final observation, so its
restart-level settings never entered the replay table. `mhrl/replay.py` was fixed, and the reviewer's
regression cases are in `tests/test_clock_final_interval.py`. In 994 of 11,880 extraction runs (8.4%)
a restart began after the last decision; the restart-level table changed for 114 of 198 policies, and
no in-run table changed. The 264 affected evaluations were re-run with unchanged policies and runs,
and the tables in `analytics/results4/` rebuilt. The original scoring
(`predictions-c4-2026-11-scored.md`) is kept beside the corrected one; the correction changed one
registered outcome (P6a for the MLP recipe) and left the map of genuine feedback unchanged.

## Rerunning the campaigns

On a Slurm cluster of the Digital Research Alliance of Canada (the scripts ran on Nibi; details and
options in `slurm/narval/README.md`):

```bash
bash slurm/narval/00-setup.sh                                  # environment; copies inputs/cells into the run tree
ACCOUNT=<cpu-account> bash slurm/narval/01-preflight.sh --campaign4   # one node; read the report first
ACCOUNT=<cpu-account> THEN="B C D" bash slurm/narval/submit.sh A      # campaign 1
ACCOUNT=<cpu-account> THEN="B2 C2 D2" bash slurm/narval/submit.sh A2  # campaign 2
ACCOUNT=<cpu-account> THEN="B3 C3 D3" bash slurm/narval/submit.sh A3  # campaign 3
ACCOUNT=<cpu-account> THEN="D4" bash slurm/narval/submit.sh C4        # campaign 4 (uses campaigns 1-2's policies)
```

Each stage builds its job manifest once and skips finished jobs, so a stage can be resubmitted after
failures. Stage D runs `python -m mhrl.analytics` with the campaign's flag and writes the tables to
`$MHRL_RUN/analysis/`. The campaigns took about 25,000 core-hours (24,597 by Slurm job accounting,
including the preflights, the campaign-4 re-run and the release checks).

## Rebuilding the tables from the run archive

The trained controllers, the source trajectories and the raw outputs of every stage (about 3.8 GB
unpacked) are in the Zenodo archive `right-clock-runs-2026-11-24.tar.gz` (3.3 GB; sha256
`2f19b6a00d874c69ef1840d2ceaa7aa148cc05debbb26d754da48a4b8612122f`), Zenodo DOI
[10.5281/zenodo.24473179](https://doi.org/10.5281/zenodo.24473179). It unpacks to:

```
results/cells/<engine>_<function>_d20/   tuned constants and schedules (every tuner seed), and per band
                                         (extraction/, confirmation/, confirmation_regen/) one evaluation
                                         file per arm, with the recorded trajectories of the sources
models/<engine>_<function>_d20/<recipe>_s<seed>_tf/   trained controllers (checkpoint, training log)
campaign/<stage>/                        job manifests, slice plans, completion marks, job logs;
                                         campaign/C4/superseded-2026-11-23/: marks of the re-run evaluations
```

To rebuild `analytics/results4/` from it:

```bash
mkdir -p $SCRATCH/rcl && tar xzf right-clock-runs-2026-11-24.tar.gz -C $SCRATCH/rcl
# on a cluster:
ACCOUNT=<cpu-account> MHRL_RUN=$SCRATCH/rcl bash slurm/narval/submit.sh D4      # -> $SCRATCH/rcl/analysis/
# or anywhere (one process, under an hour on 8 cores):
MHRL_RESULTS=$SCRATCH/rcl/results MHRL_MODELS=$SCRATCH/rcl/models \
    python -m mhrl.analytics --campaign4 --out $SCRATCH/rcl/analysis
diff -r -x runs.csv.gz $SCRATCH/rcl/analysis analytics/results4 && echo TABLES-IDENTICAL
cmp <(zcat $SCRATCH/rcl/analysis/runs.csv.gz) <(zcat analytics/results4/runs.csv.gz) && echo RUNS-IDENTICAL
```

On Nibi, this check on the archive as uploaded to Zenodo printed both `TABLES-IDENTICAL` and
`RUNS-IDENTICAL` (30 November). The same check on the archive made before the campaign-4 correction
(23 November) reproduced that archive's tables exactly.

## Tests

34 tests, a few minutes on one core: `python -m pytest -q tests` from the repository root.

- `test_ues13.py`: with neutral in-run knobs, a UES-CMA-ES episode is bit-identical to the
  original engine's; a table built from one recorded run, replayed on the segment-and-checkpoint
  clock, reproduces that run; the tuners and the ladder run end to end.
- `test_replay.py`, `test_campaign2.py`: replays and partial replays; a residual policy with
  zero scale is exactly its schedule.
- `test_restart_clock.py`, `test_clock_final_interval.py`: a replay indexed by the restart clock
  reproduces its source run exactly (curve, final population and fitness), including runs with
  many restarts and with restarts after the last decision; edge cases of the table builder; the
  table-only player (`mhrl.replay.play_table`, no network) gives the evaluator's runs on identical seeds.

## License

Code: MIT (`LICENSE`). Result tables, predictions and paper text: CC BY 4.0. The files
in `paper/Definitions/` are MDPI's official LaTeX template (class v6.5e) and follow MDPI's terms.

## Acknowledgments

Supported by the Natural Sciences and Engineering Research Council of Canada (NSERC),
RGPIN-2021-03205. Computations were enabled in part by ACENET and the Digital Research
Alliance of Canada.

## Citation

See `CITATION.cff`. The paper's reference will be added on publication.
