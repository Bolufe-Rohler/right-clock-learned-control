"""X5 (2026-11-19): UES-CMA-ES with in-run knobs, engine "ues13".

    MHRL_WORKERS=1 python -m pytest -q tests/test_ues13.py
"""
import json

import numpy as np
import pytest

from mhrl import jobs, ues_inrun
from mhrl.config import cell_dir
from mhrl.evaluate import run_tasks  # noqa: F401  (imports mhrl's TF guard first)
from mhrl.ues_bridge import _ensure_path

from test_replay import KEYS, ev

FID = 15


def test_neutral_inrun_is_ues_exactly():
    """REF with neutral in-run knobs (ues13 "default") = UES-CMA-ES REF (ues "default")."""
    a, b = ev("ues", FID, "default"), ev("ues13", FID, "default")
    assert [[r[k] for k in KEYS] for r in a[0]["runs"]] == \
           [[r[k] for k in KEYS] for r in b[0]["runs"]]
    np.testing.assert_array_equal(a[1]["curve"], b[1]["curve"])


def test_live_mask_and_spec():
    _ensure_path()
    from uescmaes_rl.inrun import live_mask
    m = live_mask("segment", 9, 1).tolist()
    assert m == [1] * 9 + [1, 0, 1] + [1]
    assert live_mask("ues", 9, 1).tolist() == [0] * 9 + [1, 0, 0] + [0]
    assert live_mask("cma", 9, 1).tolist() == [0] * 9 + [0, 1, 1] + [0]


def test_tuners_train_and_ladder():
    small = {"algo": "ues13", "fid": FID, "dim": 20}
    jobs.run({"kind": "tune_static", "params": dict(small, n_candidates=3, screen_runs=2,
                                                     top_k=1, refine_runs=2)})
    st = json.loads((cell_dir("ues13", FID, 20) / "static_best.json").read_text())
    assert set(st["fields"]["inrun"]) == {"thr", "kick", "tol"}
    jobs.run({"kind": "tune_schedule", "params": dict(small, label="sched3", phases=3,
                                                       generations=1, runs=2, popsize=4,
                                                       refine_runs=2)})
    sc = json.loads((cell_dir("ues13", FID, 20) / "schedule_sched3.json").read_text())
    assert len(sc["phases"]) == 3 and "inrun" in sc["phases"][0]
    for lab in ("static", "sched3"):
        e, t = ev("ues13", FID, lab)
        assert np.isfinite(e["score_mean"])

    var = "ppo_g13_s3"
    jobs.run({"kind": "train_ues", "params": dict(small, variant=var, updates=1,
                                                   episodes_per_update=2, det_eval_every=0,
                                                   authority=jobs_g12(), workers=1)})
    det, sto = ev("ues13", FID, var), ev("ues13", FID, var + "_stoch")
    k = det[1]["act_kind"]
    assert (k == 1).any() or (k == 2).any(), "no in-run checkpoint reached the controller"
    assert det[1]["act"].shape[2] == 12  # 9 continuous g12 knobs + 3 in-run (c0_source is a head)

    med = ev("ues13", FID, f"rpmed_{var}")
    # all-closed partial replay = the policy; all-replayed = the median replay (as X1)
    spec, tasks = ues_inrun.replay_tasks(FID, 20, f"prin_{var}", [
        (int(i), int(s)) for i, s in zip(det[1]["iid"], det[1]["seed"])], 200 * 20)
    from mhrl.ues_inrun import run_one
    for mask, ref in (([False] * 12, det), ([True] * 12, med)):
        for (f, i, d, s, sp, b), e in zip(tasks, ref[0]["runs"]):
            if all(mask):  # cats come from the table too when the structural group is replayed
                sp = dict(sp, mask=mask)
            else:
                sp = dict(sp, mask=mask)
            r = run_one((f, i, d, s, sp, b))
            assert [r[k] for k in KEYS] == [e[k] for k in KEYS]
    for lab in ("rpev", "rpyoke", "rpmean", "prin", "prrs", "prinyk", "prrsyk"):
        e, t = ev("ues13", FID, f"{lab}_{var}")
        assert np.isfinite(e["score_mean"]), lab


def jobs_g12():
    from mhrl.ledger import G12
    return G12


def test_ues_tuners_unchanged_path():
    """Regression (found 2026-11-20): the campaign-1 UES tuners (no in-run knobs) still run
    end to end, the schedule tuner warm-starting from a tuned constant."""
    small = {"algo": "ues", "fid": 16, "dim": 20, "tune_seed": 1}
    jobs.run({"kind": "tune_static", "params": dict(small, n_candidates=3, screen_runs=2,
                                                     top_k=1, refine_runs=2)})
    jobs.run({"kind": "tune_schedule", "params": dict(small, label="sched3_t1", phases=3,
                                                       generations=1, runs=2, popsize=4,
                                                       refine_runs=2)})
    sc = json.loads((cell_dir("ues", 16, 20) / "schedule_sched3_t1.json").read_text())
    assert len(sc["phases"]) == 3 and "inrun" not in sc["phases"][0]


def test_event_replay_of_one_run_reproduces_it():
    """2026-11-24 (external review): the paper states that a table built from one recorded run
    and replayed on the segment-and-checkpoint clock reproduces that run; this checks it.
    The source is a controller with state-dependent actions; the replay is table-only."""
    _ensure_path()
    from uescmaes_rl.ppo import PPOTrainer
    var = "ppo_g13_s9"
    jobs.run({"kind": "train_ues", "params": {"algo": "ues13", "fid": FID, "dim": 20,
                                               "variant": var, "updates": 1,
                                               "episodes_per_update": 2, "det_eval_every": 0,
                                               "authority": jobs_g12(), "workers": 1}})
    spec = ues_inrun.resolve(FID, 20, var)
    authority = (PPOTrainer.load(spec["checkpoint"]).run_config or {}).get("authority")
    sizes = list(ues_inrun._base_spec(authority).logit_sizes)
    budget = 20 * 600
    for iid, seed in ((1, 11), (2, 12)):
        src = ues_inrun.run_one((FID, iid, 20, seed, dict(spec, stochastic=False), budget))
        assert (np.asarray(src["act_kind"]) > 0).any(), "the source run reached no checkpoint"
        runs = [(src["act"].astype(float), src["act_cats"], np.asarray(src["act_kind"]),
                 np.asarray(src["act_seg"]), np.asarray(src["act_ck"]))]
        table = ues_inrun._event_table(runs, sizes)
        rep = ues_inrun.run_one((FID, iid, 20, seed, {
            "type": "table", "inrun": True, "authority": authority, "clock": "event",
            "table": table, "final_segment": spec["final_segment"]}, budget))
        for k in ("final_log_err", "nfe", "segments", "solved"):
            assert rep[k] == src[k], k
        np.testing.assert_array_equal(rep["curve"], src["curve"])
        np.testing.assert_array_equal(rep["act"], src["act"])
        assert rep["act_seg"] == src["act_seg"] and rep["act_ck"] == src["act_ck"]
