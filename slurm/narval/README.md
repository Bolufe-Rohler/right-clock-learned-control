# The campaigns on Narval, Fir or Nibi (Digital Research Alliance of Canada)

Code: `mhrl/bands.py`, `mhrl/replay.py`, `mhrl/ledger.py` (+ `analytics/seed_ledger.json`),
`mhrl/cluster.py`, `mhrl/preflight.py`, `mhrl/analytics.py`.

## Commands

```bash
# once, login node
cd ~ && git clone https://github.com/Bolufe-Rohler/right-clock-learned-control.git
cd ~/right-clock-learned-control
bash slurm/narval/00-setup.sh

# preflight: one node, ~45 min; read the report before going on
ACCOUNT=<cpu-account> bash slurm/narval/01-preflight.sh
cat $SCRATCH/mhrl-analytics/campaign/preflight/report.md

# the campaign: A, then B, C, D, each when the previous is complete
ACCOUNT=<cpu-account> THEN="B C D" bash slurm/narval/submit.sh A

# progress
python -m mhrl.cluster status --stage A        # after: source slurm/narval/lib.sh && mhrl_activate
squeue -u $USER -o "%.18i %.12j %.8T %.10M %.6D %R"
```

Stages may also be submitted one at a time (`submit.sh B`, `submit.sh C`, `submit.sh D`); each
refuses to start before its predecessor is complete (`FORCE=1` overrides).

## Other clusters (Fir, Nibi, Rorqual)

The scripts run unchanged on any Alliance cluster (same module stack); `lib.sh` reads
`CC_CLUSTER`. Every task is 64 cores: a whole node on Narval (`--mem=0`), a third of a
192-core node elsewhere (`--mem=128G`). Run setup and the preflight on the cluster that will
run the campaign: the preflight measures that cluster's speed factor, which sizes the slices.
Keep all stages of the campaign on one cluster. The CPU account name differs by cluster
(Narval: `def-bolufe_cpu`); setup prints it.

## Layout

| Where | What |
|---|---|
| `~/right-clock-learned-control` | the code (this repository) |
| `~/venvs/mhrl_portfolio` | Python 3.12 venv (built per cluster by setup), tensorflow-cpu 2.20.0, cma 4.5.0, ioh 0.4.0, numpy 2.5.4; no PyTorch |
| `$SCRATCH/mhrl-analytics/results/cells/<cell>/` | tuned configurations (copied from the repository by `init`; cluster tuner outputs added); `extraction/`, `confirmation/`, `confirmation_regen/` hold the band evaluations |
| `$SCRATCH/mhrl-analytics/models/` | cluster-trained policies (seeds 3-5) |
| `$SCRATCH/mhrl-analytics/campaign/<stage>/` | manifest, slices, completion marks, per-line logs, failures |
| `$SCRATCH/mhrl-analytics/logs/` | Slurm logs |
| `$SCRATCH/mhrl-analytics/analysis/` | stage D tables |

## How a stage runs

`submit.sh X` builds the stage's manifest once (one line per unit of work; never rewritten),
slices the lines still to do into whole-node tasks of about 2 h (A) or 1 h (B, C) at the speed
factor measured by the preflight, and submits an array (`--time=3:00:00`, 64 cores, `--mem=0`)
plus a gate (`afterany`); on 192-core clusters each task is 64 cores and 128 GB. Each task runs its lines two at a time (32 workers each, one thread
per process), skips finished jobs, does not start a tuner or evaluation it cannot finish, and
stops trainings 4 minutes before the limit (they checkpoint every update). The gate resubmits
what is left until the stage is complete (at most 8 rounds; the longest UES trainings need 2-3);
a line that fails twice for a reason other than the time limit is reported as stuck and not
retried. When the stage is complete the gate submits the next stage of `THEN`.

| Stage | Work | Lines / jobs | Desktop core-hours |
|---|---|---|---|
| A | 339 tuning chains (static + sched3; residual t3-t9, UES t1-t9) and 201 trainings (3 seeds x recipe x cell) | 540 / 879 | about 6,000 |
| B | extraction band: each trained arm deterministic and sampled; each of the 20 tuned arms per cell | 244 / 1,262 | about 110 |
| C | confirmation bands: R0, 10 x R1, 10 x R2; per trained arm R4 det and sampled, R3a, R3b, R1' (+ R3a budget clock on UES F4, f15, f23) | 322 / 2,550 | about 335 |
| D | aggregation (`python -m mhrl.analytics`) | 1 job | minutes |
