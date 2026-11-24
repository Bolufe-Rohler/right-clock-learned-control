"""Regression cases for the final action interval in BIPOP restart-clock replay.

Contributed with the external review of 23 November 2026 (written against release commit
bc54460, where all three cases fail). Hand-specified actions on the released engines; no
trained checkpoints or campaign data are needed. The fix is in mhrl/replay.py (2026-11-23).
Unchanged from the reviewer's file apart from this docstring.
"""
import numpy as np
import pytest

from mhrl import replay
from mhrl.env import Episode


def rollout(algo, fid, iid, seed, budget_factor, intervals, override=None):
    ep = Episode(algo, fid, iid, 20, seed, budget_factor, intervals)
    observation = ep.reset()
    observations = [observation]
    actions = []
    event_state = {}
    done = False
    while not done:
        t = len(actions)
        if override is None:
            u = np.random.default_rng([1, t]).uniform(-1, 1, 4)
            action = np.array([0.3 * u[0], 0.6 + 0.3 * u[1], u[2], u[3]])
        else:
            action = replay.apply_override(np.zeros(4), override, t, observation, event_state)
        observation, _, done, _ = ep.step(action)
        actions.append(action)
        observations.append(observation)
    population, fitness = ep.opt.population()
    return np.array(observations), np.array(actions), np.array(ep.curve), population.copy(), fitness.copy()


@pytest.mark.parametrize(
    "algo,fid,iid,seed,budget_factor,intervals",
    [
        ("bipop", 16, 1, 6, 1500, 3),
        ("bipopa", 16, 1, 6, 1500, 3),
        ("bipop", 20, 101, 4, 10000, 50),
    ],
)
def test_final_interval_restart_replays_its_source(algo, fid, iid, seed, budget_factor, intervals):
    args = (algo, fid, iid, seed, budget_factor, intervals)
    obs, act, curve, population, fitness = rollout(*args)
    before, after = [replay.restart_count(o) for o in obs[-2:]]
    assert before < after < replay.RESTART_CAP
    in_knobs, restart_knobs = [0, 1], [2, 3]
    in_table, restart_table = replay.event_tables(obs[None], act[None], in_knobs, restart_knobs)
    override = {
        "clock": "event",
        "in_idx": in_knobs,
        "rs_idx": restart_knobs,
        "table_in": in_table,
        "table_rs": restart_table,
    }
    _, _, replay_curve, replay_population, replay_fitness = rollout(*args, override=override)
    np.testing.assert_array_equal(replay_curve, curve)
    np.testing.assert_array_equal(replay_population, population)
    np.testing.assert_array_equal(replay_fitness, fitness)
