"""Running many episodes in parallel and scoring them.

Per-run score (lower is better), one number that covers both regimes:
    not solved:  score = final log10 error                (>= -8)
    solved:      score = -8 - (1 - nfe_at_solve / budget) (in [-9, -8))
so methods that solve are ranked by speed, the rest by final precision.
"""
import os
from multiprocessing import get_context

import numpy as np

from .algorithms import get_algorithm
from .env import BUDGET_FACTOR, N_INTERVALS, Episode
from .policies import ConstantPolicy, make_policy


def run_score(final_log_err, solved, nfe, budget):
    if solved:
        return -8.0 - (1.0 - nfe / budget)
    return final_log_err


def _run_one(args):
    algo, fid, iid, dim, seed, spec, budget_factor, n_intervals, keep_traj = args
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    if spec["type"] == "tfppo":  # TensorFlow arms (mhrl/tfppo.py, 2026-11-09)
        from .tfppo import eval_one
        return eval_one(algo, fid, iid, dim, seed, spec, budget_factor, n_intervals, keep_traj)
    if spec["type"] == "tflstm":  # TensorFlow LSTM arm (mhrl/tflstm.py, 2026-11-16)
        from .tflstm import eval_one
        return eval_one(algo, fid, iid, dim, seed, spec, budget_factor, n_intervals, keep_traj)
    if spec["type"] == "replay":  # open-loop replay of recorded actions (mhrl/replay.py, 2026-11-16)
        from .replay import eval_one
        return eval_one(algo, fid, iid, dim, seed, spec, budget_factor, n_intervals, keep_traj)
    if spec["type"] == "default":
        policy = ConstantPolicy(np.zeros(get_algorithm(algo).ACTION_DIM))
    else:
        policy = make_policy(spec, n_intervals)
        if spec["type"] == "rppo" and not spec.get("deterministic", True):
            import torch
            torch.manual_seed(int(seed))  # reproducible stochastic evaluation
    ep = Episode(algo, fid, iid, dim, seed, budget_factor, n_intervals)
    obs = ep.reset()
    policy.reset()
    O, A, R = [obs], [], []
    done, info = False, {"solved": False, "log_err": ep.cur_log_err, "nfe": 0}
    while not done:
        a = np.asarray(policy.act(obs), dtype=np.float32)
        obs, r, done, info = ep.step(a)
        A.append(a); R.append(r); O.append(obs)
    out = {
        "fid": fid, "iid": iid, "seed": seed,
        "final_log_err": info["log_err"], "solved": bool(info["solved"]),
        "nfe": int(info["nfe"]), "budget": ep.budget,
        "score": run_score(info["log_err"], info["solved"], info["nfe"], ep.budget),
        "curve": np.array(ep.curve, dtype=np.float64),
    }
    if keep_traj:
        out["obs"] = np.array(O, dtype=np.float32)
        out["act"] = np.array(A, dtype=np.float32)
        out["rew"] = np.array(R, dtype=np.float32)
        out["act64"] = np.array(A, dtype=np.float64)  # 2026-11-16: band evals (exact replay)
    return out


_THREAD_VARS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
                "NUMEXPR_NUM_THREADS")


def run_tasks(tasks, workers):
    """Pool workers are single-threaded (BLAS/OpenMP): `workers` processes each running
    a multi-threaded BLAS oversubscribed the 14-core desktop badly (lq-CMA-ES's surrogate
    fits are BLAS-heavy; lqcma/f01 eval took 362 s vs ~20 s expected, f02 ran > 11 h).
    The variables must be set before the spawned workers import numpy, so they are put
    in the parent's environment while the pool starts (spawned children inherit it)."""
    if workers <= 1:
        return [_run_one(t) for t in tasks]
    saved = {k: os.environ.get(k) for k in _THREAD_VARS}
    try:
        for k in _THREAD_VARS:
            os.environ[k] = "1"
        with get_context("spawn").Pool(workers) as pool:
            return pool.map(_run_one, tasks, chunksize=1)
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def run_many(algo, fid, dim, spec, instance_seed_pairs, workers,
             budget_factor=BUDGET_FACTOR, n_intervals=N_INTERVALS, keep_traj=False):
    tasks = [(algo, fid, iid, dim, seed, spec, budget_factor, n_intervals, keep_traj)
             for iid, seed in instance_seed_pairs]
    return run_tasks(tasks, workers)
