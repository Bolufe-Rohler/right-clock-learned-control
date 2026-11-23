# Vendored: UES-CMA-ES with TensorFlow PPO

The UES-CMA-ES engine and its PPO controller, by Antonio Bolufé-Röhler, copied on
2026-10-29 from the `uescmaes-rl` research code (archive sha256
`cac8ffab6aeacdbbb3c24c55a96b75fec6ede9fa14d91ef64ed94c2be55d4a4b`). The engine descends from
the multi-restart environment of Bolufé-Röhler and Xu (International Transactions in
Operational Research, 2026, doi:10.1111/itor.70215).

Only what this study runs is included: the modules of `src/uescmaes_rl/` that the pipeline
imports, `experiments/train.py` (training) and `experiments/run_arm.py` (loading a trained
controller). The pipeline uses them through `mhrl/ues_bridge.py` (engine `ues`) and
`mhrl/ues_inrun.py` (engine `ues13`).

## Changes made for this study

**In-run knobs (campaign 3, engine `ues13`, 2026-11-19).** Every change is inert unless a
checkpointer is attached; the tests (`tests/test_ues13.py`) check that episodes without one
are bit-identical to the original code.

- `inrun.py` (new): the checkpoint clock, the three in-run knobs (UES threshold multiplier,
  CMA-ES step-size kick, CMA-ES tolerance scale), `UESInRunEnv`, `LearnedInRun`,
  `run_episode_inrun`.
- `ues.py`, `hybrid.py`, `cmaes.py` (`PyCMAAdapter`): the bodies became generators
  (`_run_ues_g`, `_run_segment_g`, `run_g`) that yield at checkpoints; the original functions
  drain them and return exactly what they returned before.
- `restart.py`: `episode_steps(..., inrun=None)`.
- `policy_net.py`, `ppo.py`, `rollout.py`: per-decision action masks (`act_masked`,
  `evaluate_masked`, `_minibatch_masked`), used only when the environment has `live_mask`.

**Removed for this release (2026-11-23).** The upstream code carries options for other
studies that none of this study's runs used: alternative observation modes, per-function
advantage normalisation, warm-starting from another checkpoint, and an imitation term with
its teacher registry (`teachers.py`, `distill.py`). They are removed here, together with
modules the pipeline never imports (`report.py`, `stats.py`). The defaults this study ran
with are unchanged: `observation_mode` accepts only `"state"` and `adv_norm` only `"batch"`,
both kept so that checkpoints written by the original code load. A training run and an
evaluation run were compared before and after the removal and are bit-identical.

Runs on Python 3.12 with tensorflow-cpu 2.20.0 and cma 4.5.0.
