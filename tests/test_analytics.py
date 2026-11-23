"""Paired bootstrap and the budget-matched k of mhrl/analytics.py."""
import numpy as np

from mhrl import analytics, ledger


def test_bootstrap_paired_and_by_instance():
    keys = [(iid, 100000 * iid + r) for iid in range(101, 151) for r in range(2)]
    zero = np.zeros(len(keys))
    d, ci, s, cis = analytics.bootstrap(keys, zero, zero, "t")
    assert d == 0 and ci == (0.0, 0.0) and s == 0 and cis == (0.0, 0.0)
    shift = np.full(len(keys), 0.5)
    d, ci, _, _ = analytics.bootstrap(keys, shift, zero, "t")
    assert d == 0.5 and np.allclose(ci, (0.5, 0.5))
    rng = np.random.default_rng(0)
    noisy = rng.normal(0.3, 1.0, len(keys))
    d, (lo, hi), _, _ = analytics.bootstrap(keys, noisy, zero, "t")
    assert lo < d < hi
    # reproducible: same key -> same interval
    assert analytics.bootstrap(keys, noisy, zero, "t")[1] == (lo, hi)
    # one instance (CEC'22 official): runs are the units
    k1 = [(0, 600000000 + r) for r in range(60)]
    d1, (lo1, hi1), _, _ = analytics.bootstrap(k1, noisy[:60], np.zeros(60), "u")
    assert lo1 < d1 < hi1


def test_budget_matched_k():
    chain = analytics.STATIC_RUNS + 32 * 9 + 3136  # one default sched3 chain = 4,456 runs
    assert chain == 4456
    assert analytics.training_episodes("ppo_g12") // chain == 6
    assert analytics.training_episodes("ppo_res_e10") // chain == 4
    assert analytics.training_episodes("ppo_res_lstm") // chain == 4
    assert len(ledger.cell_list()) == 43
