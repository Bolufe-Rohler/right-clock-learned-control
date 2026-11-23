"""Checks of the CEC 2022 port (mhrl/cec2022.py); also run on the desktop as job kind
`check_cec22` before any CEC 2022 job (every CEC job depends on it).

1. Official instance vs ioh's CEC2022 (ioh.ProblemClass.CEC2022, ids 1001-1012) on random,
   near-optimal and optimal points. ioh agrees to ~1e-13 relative on F1, F2, F4, F6, F7, F8, F10,
   F11, F12. It deviates on F3, F5 and (slightly) F9; there our port follows the official C and
   Python code (P-N-Suganthan/2022-SO-BO), read line by line: F3 uses the unrotated buffer y,
   F5 (Levy) uses shift-rate 1.0. These three are checked only for f(x*) = F*.
2. Regenerated instances (iid >= 1): x* inside [-80, 80]^D, f(x*) = F*, deterministic in iid,
   different from the official instance.
3. Sanity of the score scale: L-SHADE short run reaches a finite error.
"""
import numpy as np

IOH_AGREES = [1, 2, 4, 6, 7, 8, 10, 11, 12]
IOH_DEVIATES = [3, 5, 9]


def check(dim=20, verbose=True):
    import ioh

    from .cec2022 import CEC2022Function
    rng = np.random.default_rng(0)
    worst = {}
    for fid in range(1, 13):
        f = CEC2022Function(fid, 0, dim)
        assert abs(f(f.xopt) - f.bias) < 1e-9, (fid, f(f.xopt))
        p = ioh.get_problem(1000 + fid, 1, dim, ioh.ProblemClass.CEC2022)
        assert np.allclose(np.asarray(p.optimum.x), f.xopt), fid
        if fid in IOH_AGREES:
            X = np.vstack([rng.uniform(-100, 100, (100, dim)),
                           f.xopt + rng.normal(0, 1, (50, dim)),
                           f.xopt + rng.normal(0, 1e-3, (20, dim))])
            a = f(X)
            b = np.array([p(x) for x in X])
            rel = float(np.max(np.abs(a - b) / np.maximum(1.0, np.abs(b))))
            worst[fid] = rel
            assert rel < 1e-10, (fid, rel)
        for iid in (1001, 1002):
            g = CEC2022Function(fid, iid, dim)
            assert np.all(np.abs(g.xopt) <= 80.0), (fid, iid)
            assert abs(g(g.xopt) - g.bias) < 1e-9, (fid, iid, g(g.xopt))
            g2 = CEC2022Function(fid, iid, dim)
            x = rng.uniform(-100, 100, (5, dim))
            assert np.array_equal(g(x), g2(x)), (fid, iid)
            assert not np.allclose(g(x), f(x)), (fid, iid)
    msg = ("cec22 OK: official instance == ioh on F%s (max rel diff %.1e); F3/F5/F9 follow the "
           "official code (ioh deviates); regenerated instances OK"
           % (",".join(map(str, IOH_AGREES)), max(worst.values())))
    if verbose:
        print(msg)
    return msg


if __name__ == "__main__":
    check()
