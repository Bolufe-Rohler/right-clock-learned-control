"""Campaign 2 (2026-11-18): X1 knob-level partial replay and X3 residual around a tuned schedule.

    MHRL_WORKERS=1 python -m pytest -q tests/test_campaign2.py
"""
import json

import numpy as np
import pytest

from mhrl import jobs, ledger, replay
from mhrl.config import cell_dir
from mhrl.evaluate import run_tasks
from mhrl.policies import SchedulePolicy

from test_replay import KEYS, assert_same_runs, ev

EXACT = [[0.5, -0.25, 0.0, 0.75], [-0.5, 0.25, 0.125, -0.75], [0.0, 0.5, -0.5, 0.25]]


def test_partial_grammar_and_masks():
    assert replay.parse("prinyk_ppo_res_e10_s3_tf") == ("prinyk", "ppo_res_e10_s3_tf")
    assert replay.parse("prrs_ppo_res_lstm_s4_tf") == ("prrs", "ppo_res_lstm_s4_tf")
    assert replay.partial_mask("bipop", "prin").tolist() == [True, True, False, False]
    assert replay.partial_mask("bipopa", "prrsyk").tolist() == [False, False, True, True]
    with pytest.raises(ValueError):
        replay.partial_mask("lshade", "prin")


def test_base_at_is_the_schedule_rule():
    base = np.array(EXACT)
    pol = SchedulePolicy(EXACT, 50)
    pol.reset()
    for t in range(60):
        np.testing.assert_array_equal(replay.base_at(base, t, 50), pol.act(None))
    np.testing.assert_array_equal(replay.base_at(base[0], 7, 50), base[0])
    a = np.array([0.1, 0.2, 0.3, 0.4])
    o = {"mask": [True, False, False, True], "table": [[9, 9, 9, 9], [8, 8, 8, 8]]}
    assert replay.apply_override(a, o, 5).tolist() == [8, 0.2, 0.3, 8]
    assert replay.apply_override(a, None, 5) is a


def _tasks(src_eval, spec, mask, tables):
    e, t = src_eval
    return [("bipop", 16, int(i), 20, int(s),
             {**spec, "override": {"mask": mask, "table": tables[k].tolist()}}, 200, 50, True)
            for k, (i, s) in enumerate(zip(t["iid"], t["seed"]))]


@pytest.mark.parametrize("policy", ["mlp", "lstm"])
def test_partial_replay_extremes(policy):
    var = f"smkp_{policy}_tf"
    jobs.run({"kind": "train_tf", "params": {"algo": "bipop", "fid": 16, "dim": 20, "variant": var,
                                             "updates": 0, "policy": policy, "workers": 1}})
    det, sto = ev("bipop", 16, var), ev("bipop", 16, var + "_stoch")
    med = ev("bipop", 16, f"rpmed_{var}")
    tab = np.asarray(med[0]["controller"]["table"])
    spec = jobs.resolve_controller("bipop", 16, 20, var)
    n = len(det[0]["runs"])
    # nothing replayed = the policy; everything replayed = the median replay (R3a)
    for mask, ref in (([False] * 4, det), ([True] * 4, med)):
        for r, e in zip(run_tasks(_tasks(det, spec, mask, [tab] * n), 1), ref[0]["runs"]):
            assert [r[k] for k in KEYS] == [e[k] for k in KEYS]
    # sampled: everything yoked = the yoked replay (R3b)
    yoke = ev("bipop", 16, f"rpyoke_{var}")
    seqs = replay.unpad(sto[1]["act64"])
    sspec = jobs.resolve_controller("bipop", 16, 20, var + "_stoch")
    for r, e in zip(run_tasks(_tasks(sto, sspec, [True] * 4, seqs), 1), yoke[0]["runs"]):
        assert [r[k] for k in KEYS] == [e[k] for k in KEYS]
    # the four labels run end to end; masked knobs carry the recorded values
    for kind in ("prin", "prrs", "prinyk", "prrsyk"):
        e, t = ev("bipop", 16, f"{kind}_{var}")
        m = replay.partial_mask("bipop", kind)
        assert e["controller"]["type"] == "partial_replay" and e["controller"]["mask"] == m.tolist()
        if kind in ("prin", "prrs"):
            L = min(len(tab), t["act64"].shape[1])
            np.testing.assert_array_equal(t["act64"][0, :L][:, m], tab[:L][:, m])
        else:
            L = min(len(seqs[0]), t["act64"].shape[1])
            np.testing.assert_array_equal(t["act64"][0, :L][:, m], seqs[0][:L][:, m])


def test_residual_on_schedule_with_zero_scale_is_the_schedule():
    d = cell_dir("bipop", 16, 20)
    (d / "schedule_sched3_tst.json").write_text(json.dumps({"actions": EXACT}))
    sched = ev("bipop", 16, "sched3_tst")
    var = "smk_rs_tf"
    jobs.run({"kind": "train_tf", "params": {"algo": "bipop", "fid": 16, "dim": 20, "variant": var,
                                             "updates": 0, "action_scale": 0.0, "workers": 1,
                                             "base": "schedule:sched3_tst"}})
    assert_same_runs(sched, ev("bipop", 16, var))
    # and the schedule base trains (collection path) with the X3 recipe's parameters
    p = {**ledger.recipe_params(ledger.X3_RECIPE), "algo": "bipop", "fid": 16, "dim": 20,
         "variant": "smk_rs2_tf", "updates": 1, "episodes_per_update": 2, "workers": 1,
         "base": "schedule:sched3_tst"}
    jobs.run({"kind": "train_tf", "params": p})
    e, t = ev("bipop", 16, "smk_rs2_tf")
    assert np.isfinite(e["score_mean"])
