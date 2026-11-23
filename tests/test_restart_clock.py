"""Campaign 4 (2026-11-20): restart-clock replay for BIPOP / BIPOP-aCMA (H').

    MHRL_WORKERS=1 python -m pytest -q tests/test_restart_clock.py
"""
import numpy as np
import pytest

from mhrl import jobs, replay
from mhrl.evaluate import run_tasks
from mhrl.ledger import KNOB_GROUPS

from test_replay import KEYS, ev


def _obs(rs):
    o = np.zeros((len(rs), 12), np.float32)
    o[:, replay.RESTART_FEATURE] = np.array(rs, np.float32) / 20.0
    return o


def test_event_tables_synthetic():
    # run 0 restarts after decisions 1 and 3; run 1 never restarts
    obs = np.stack([_obs([0, 0, 1, 1, 2, 2]), _obs([0, 0, 0, 0, 0, 0])])
    act = np.zeros((2, 5, 4))
    act[0, :, 0] = [0.1, 0.2, 0.3, 0.4, 0.5]          # in-run knob 0
    act[0, :, 2] = [-0.1, -0.2, -0.3, -0.4, -0.5]     # restart-level knob 2
    act[1, :, 0] = [0.5, 0.6, 0.7, 0.8, 0.9]
    tin, trs = replay.event_tables(obs, act, [0, 1], [2, 3])
    np.testing.assert_allclose([r[0] for r in tin["0"]], [0.3, 0.4, 0.7, 0.8, 0.9])  # c = 0..4
    np.testing.assert_allclose([r[0] for r in tin["1"]], [0.3, 0.4])
    np.testing.assert_allclose([r[0] for r in tin["2"]], [0.5])
    assert trs[1][0] == -0.2 and trs[2][0] == -0.4   # value in effect when restart k began
    ev_ = {}
    o = {"clock": "event", "in_idx": [0, 1], "rs_idx": [2, 3], "table_in": tin, "table_rs": trs}
    a = replay.apply_override(np.zeros(4), o, 0, _obs([1])[0], ev_)
    assert a[0] == 0.3 and a[2] == -0.4               # restart 1, c = 0; next restart reads k = 2
    a = replay.apply_override(np.zeros(4), o, 1, _obs([1])[0], ev_)
    assert a[0] == 0.4 and ev_["c"] == 1


@pytest.mark.parametrize("policy", ["mlp", "lstm"])
def test_restart_clock_reproduces_its_source_run(policy):
    """Tables from one recorded run, replayed on that run's instance and seed, reproduce it
    exactly: in-run knobs at the same (restart, decision) positions, restart-level knobs at
    every restart. Also checks that a2/a3 really act only at restarts."""
    var = f"smkev_{policy}_tf"
    jobs.run({"kind": "train_tf", "params": {"algo": "bipop", "fid": 16, "dim": 20, "variant": var,
                                             "updates": 0, "policy": policy, "workers": 1}})
    e, t = ev("bipop", 16, var)
    g = KNOB_GROUPS["bipop"]
    spec = jobs.resolve_controller("bipop", 16, 20, var)
    tasks, refs = [], []
    for i in range(len(e["runs"])):
        tin, trs = replay.event_tables(t["obs"][i:i + 1], t["act64"][i:i + 1], g["in"], g["rs"])
        o = {"clock": "event", "in_idx": g["in"], "rs_idx": g["rs"], "table_in": tin,
             "table_rs": trs}
        tasks.append(("bipop", 16, int(t["iid"][i]), 20, int(t["seed"][i]),
                      {**spec, "override": o}, 200, 50, True))
        refs.append(e["runs"][i])
    for r, ref in zip(run_tasks(tasks, 1), refs):
        assert [r[k] for k in KEYS] == [ref[k] for k in KEYS]
    for lab in ("rpev", "prinev", "prrsev"):
        e2, _ = ev("bipop", 16, f"{lab}_{var}")
        assert e2["controller"]["type"] == "restart_clock_replay"
        assert np.isfinite(e2["score_mean"])


@pytest.mark.parametrize("algo", ["bipop", "bipopa"])
def test_restart_clock_exact_with_many_restarts(algo):
    """Engine-level check with restarts actually happening: a source run with varying actions
    (loose tolerance -> frequent restarts), replayed from its own restart-clock tables while
    the 'policy' outputs different random actions everywhere, is reproduced exactly."""
    from mhrl.env import Episode

    def run(act_fn, seed=7):
        ep = Episode(algo, 16, 1, 20, seed, 1500, 50)
        o = ep.reset()
        O, A, done, t, ev_ = [o], [], False, 0, {}
        while not done:
            a = act_fn(t, o, ev_)
            o, _, done, info = ep.step(a)
            O.append(o); A.append(np.asarray(a, float)); t += 1
        return np.array(O), np.array(A), list(ep.curve), info

    def src(t, o, ev_):
        u = np.random.default_rng([1, t]).uniform(-1, 1, 4)
        return np.array([0.3 * u[0], 0.6 + 0.3 * u[1], u[2], u[3]])
    O, A, curve, info = run(src)
    assert replay.restart_count(O[-2]) >= 2, "the source run should restart several times"
    g = KNOB_GROUPS[algo]
    tin, trs = replay.event_tables(O[None], A[None], g["in"], g["rs"])
    ov = {"clock": "event", "in_idx": g["in"], "rs_idx": g["rs"], "table_in": tin,
          "table_rs": trs}

    def rep(t, o, ev_):
        other = np.random.default_rng([2, t]).uniform(-1, 1, 4)
        return replay.apply_override(other, ov, t, o, ev_)
    O2, A2, curve2, info2 = run(rep)
    assert curve2 == curve and info2["log_err"] == info["log_err"]
    np.testing.assert_array_equal(A2[:, g["in"]], A[:, g["in"]])
