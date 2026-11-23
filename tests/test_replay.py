"""Replay controllers (mhrl/replay.py): a replay of a policy's recorded actions on the same
(instance, seed) reproduces that policy's runs exactly; constant sources give the constant back.

    MHRL_WORKERS=1 python -m pytest -q tests/test_replay.py
"""
import json
import shutil

import numpy as np
import pytest

from mhrl import jobs, replay
from mhrl.config import CELLS, ROOT, cell_dir

KEYS = ("iid", "seed", "score", "final_log_err", "solved", "nfe")


def _copy_tuned(algo, fid):
    from mhrl.suites import tag
    # tuned constants and schedules of the cell, as the first tuning stage wrote them
    src = ROOT / "tests" / "fixtures" / f"{algo}_{tag(fid)}_d20"
    dst = cell_dir(algo, fid, 20)
    for f in list(src.glob("static*.json")) + list(src.glob("schedule_*.json")):
        shutil.copy(f, dst / f.name)


def ev(algo, fid, label, band="extraction", runs=3):
    jobs.run({"kind": "eval", "params": {"algo": algo, "fid": fid, "dim": 20, "label": label,
                                         "band": band, "runs": runs}})
    d = cell_dir(algo, fid, 20) / band
    e = json.loads((d / f"eval_{label}.json").read_text())
    with np.load(d / f"traj_{label}.npz") as z:
        t = {k: z[k] for k in z.files}
    return e, t


def assert_same_runs(a, b):
    (ea, ta), (eb, tb) = a, b
    assert [[r[k] for k in KEYS] for r in ea["runs"]] == [[r[k] for k in KEYS] for r in eb["runs"]]
    np.testing.assert_array_equal(ta["curve"], tb["curve"])


# ------------------------------------------------------------------ pure functions
def test_label_grammar():
    assert replay.parse("rpmed_ppo_res_e10_s3_tf") == ("rpmed", "ppo_res_e10_s3_tf")
    assert replay.parse("rpyoke_ppo_g12_s4") == ("rpyoke", "ppo_g12_s4")
    assert replay.parse("rpmedb_ppo_g12") == ("rpmedb", "ppo_g12")
    for lab in ("default", "static_t3", "sched3_t1", "ppo_g12", "xfer16_ppo_res_e10_tf", "rpmed_"):
        assert not replay.is_replay(lab)


def test_tables():
    a = np.array([[0.0, 1.0], [0.2, 1.0], [0.4, 1.0]])
    b = np.array([[1.0, -1.0]])
    c = np.array([[0.5, 0.0], [0.6, 0.0]])
    m = replay.median_table([a, b, c])
    np.testing.assert_allclose(m, [[0.5, 0.0], [0.4, 0.5], [0.4, 1.0]])  # support shrinks
    np.testing.assert_allclose(replay.mean_row([a, b, c]), [[(0 + .2 + .4 + 1 + .5 + .6) / 6,
                                                            (3 - 1 + 0) / 6]])
    cats = [np.array([[2], [0]]), np.array([[1], [0]]), np.array([[1]])]
    assert replay.mode_table(cats, [3]).tolist() == [[1], [0]]
    assert replay.mode_table([np.array([[2]]), np.array([[1]])], [3]).tolist() == [[1]]  # tie -> low
    assert replay.mode_row(cats, [3]).tolist() == [[0]]
    padded = np.full((2, 3, 2), np.nan)
    padded[0, :2] = 1.0
    padded[1, :3] = 2.0
    assert [len(s) for s in replay.unpad(padded)] == [2, 3]


# ------------------------------------------------------------------ mhrl engines
def test_mhrl_constant_source_replays_exactly():
    _copy_tuned("bipop", 15)
    src = ev("bipop", 15, "static_t1")
    for lab in ("rpmed_static_t1", "rpmean_static_t1"):
        rep = ev("bipop", 15, lab)
        assert_same_runs(src, rep)
        np.testing.assert_array_equal(src[1]["act64"], rep[1]["act64"])
    e = json.loads((cell_dir("bipop", 15, 20) / "extraction" / "eval_rpmed_static_t1.json")
                   .read_text())
    assert e["controller"]["source"]["label"] == "static_t1"


@pytest.mark.parametrize("policy", ["mlp", "lstm"])
def test_mhrl_tf_policy_replays_exactly(policy):
    from mhrl.evaluate import run_tasks
    var = f"smk_{policy}_tf"
    jobs.run({"kind": "train_tf", "params": {"algo": "bipop", "fid": 16, "dim": 20, "variant": var,
                                             "updates": 0, "policy": policy, "workers": 1}})
    det = ev("bipop", 16, var)
    sto = ev("bipop", 16, var + "_stoch")
    # R3b: test run i replays extraction run i (same pairs) -> the sampled runs, exactly
    assert_same_runs(sto, ev("bipop", 16, f"rpyoke_{var}"))
    # each deterministic run, replayed on its own (instance, seed), is reproduced exactly
    seqs = replay.unpad(det[1]["act64"])
    tasks = [("bipop", 16, int(i), 20, int(s), {"type": "replay", "table": q.tolist()},
              200, 50, True) for i, s, q in zip(det[1]["iid"], det[1]["seed"], seqs)]
    for r, e in zip(run_tasks(tasks, 1), det[0]["runs"]):
        assert [r[k] for k in KEYS] == [e[k] for k in KEYS]
    # the median and mean arms run and record what they played
    med = ev("bipop", 16, f"rpmed_{var}")
    tab = np.asarray(med[0]["controller"]["table"])
    np.testing.assert_array_equal(med[1]["act64"][0, :len(tab)], tab[:med[1]["act64"].shape[1]])
    mean = ev("bipop", 16, f"rpmean_{var}")
    assert len(mean[0]["controller"]["table"]) == 1
    with pytest.raises(ValueError):
        ev("bipop", 16, f"rpmedb_{var}")


def test_replay_needs_extraction_source():
    with pytest.raises(FileNotFoundError):
        ev("bipop", 15, "rpmed_no_such_tf", band="confirmation", runs=1)


# ------------------------------------------------------------------ UES-CMA-ES
@pytest.fixture(scope="module")
def ues_policy():
    jobs.run({"kind": "train_ues", "params": {
        "fid": 15, "dim": 20, "variant": "smk_ues", "updates": 1, "episodes_per_update": 2,
        "det_eval_every": 0, "workers": 1,
        "authority": "segment_budget_frac,fe_fraction_ues,c_rel,alpha_start,step_ratio,gamma,"
                     "sigma0_k,lambda_mult,init_radius,c0_source"}})
    return "smk_ues"


def test_ues_policy_replays_exactly(ues_policy):
    from mhrl.ues_bridge import _run_one
    from mhrl.env import BUDGET_FACTOR
    det = ev("ues", 15, ues_policy)
    sto = ev("ues", 15, ues_policy + "_stoch")
    assert det[1]["act_cats"].shape[2] == 1  # c0_source is stored now
    assert_same_runs(sto, ev("ues", 15, f"rpyoke_{ues_policy}"))
    authority, fs = replay.ues_checkpoint_config(15, 20, ues_policy)
    z, cats, frac = replay._ues_seqs(det[1], ues_policy)
    for k, (iid, seed) in enumerate(zip(det[1]["iid"], det[1]["seed"])):
        spec = {"type": "replay", "authority": authority, "final_segment": fs, "clock": "index",
                "z": z[k].astype(float).tolist(), "cats": cats[k].tolist(),
                "frac": frac[k].astype(float).tolist()}
        r = _run_one((15, int(iid), 20, int(seed), spec, BUDGET_FACTOR * 20))
        assert [r[x] for x in KEYS] == [det[0]["runs"][k][x] for x in KEYS]
        np.testing.assert_array_equal(r["act"], z[k])
    for lab in ("rpmed", "rpmedb", "rpmean"):
        e, t = ev("ues", 15, f"{lab}_{ues_policy}")
        assert e["controller"]["clock"] == ("budget" if lab == "rpmedb" else "index")
        assert t["act"].shape[0] == 3


def test_ues_constant_replay_equals_static(ues_policy):
    from mhrl.ues_bridge import _ensure_path, _run_one
    from mhrl.env import BUDGET_FACTOR
    _ensure_path()
    from uescmaes_rl.actions import ActionSpec
    from dataclasses import asdict
    authority, fs = replay.ues_checkpoint_config(15, 20, ues_policy)
    sp = ActionSpec(authority=authority)
    zc = np.linspace(-0.7, 0.6, sp.n_continuous)
    action = sp.decode(zc, [np.eye(3)[2]])
    fields = {k: v for k, v in asdict(action).items() if k in authority}
    budget = BUDGET_FACTOR * 20
    for iid, seed in ((3, 300001), (1004, 777)):
        a = _run_one((15, iid, 20, seed, {"type": "static", "fields": fields,
                                           "final_segment": fs}, budget))
        b = _run_one((15, iid, 20, seed, {"type": "replay", "authority": authority,
                                           "final_segment": fs, "clock": "index",
                                           "z": [zc.tolist()], "cats": [[2]], "frac": [0.0]},
                      budget))
        assert [a[k] for k in KEYS + ("segments",)] == [b[k] for k in KEYS + ("segments",)]
