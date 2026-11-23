"""MH-RL portfolio: RL-controlled continuous metaheuristics, per-function specialists."""
import os as _os
import sys as _sys

# TensorFlow is needed only by UES-CMA-ES (algo "ues", external/uescmaes-rl). Since it was
# installed (2026-10-30), every process that imports stable-baselines3 also imported it
# (SB3 logger -> torch.utils.tensorboard -> tensorboard.compat -> tensorflow), and torch + TF in
# one process crashed all train_rl jobs on the desktop (rc=-11, 2026-11-02). run_job sets
# MHRL_NO_TF=1 for non-UES jobs; spawned workers (env/eval pools) import this package first
# and inherit the variable, so TF stays out of them and tensorboard uses its stub.
if _os.environ.get("MHRL_NO_TF") == "1":
    _sys.modules.setdefault("tensorflow", None)
