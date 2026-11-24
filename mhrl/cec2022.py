"""CEC 2022 single-objective bound-constrained suite (12 functions), vectorised numpy port.

Port of the official C code (cec22_test_func.cpp, P-N-Suganthan/2022-SO-BO, CEC2022.zip),
INCLUDING its quirks, because the official code defines the competition functions:
  * F3 (schaffer_F7_func) reads the global buffer `y` (shifted, *unrotated* x), not z: the
    rotation has no effect on F3.  In HF10 (F7) the same function reads y[0:n_sub] of the
    shuffled vector (the first n_sub entries), not its own segment.
  * F4 (step_rastrigin_func) rounds `y` *before* sr_func overwrites it, so the step has no
    effect: F4 == shifted-rotated Rastrigin.
  * Composition weights use the unscaled distance |x - o_i|; INF = 1e99 (a finite number).
Official data (D=20) are vendored in mhrl/data/cec2022 (CRLF stripped; numerically identical
to the official files and to ioh's copies).  Validated against ioh 0.4.0 (ioh.ProblemClass.CEC2022)
point by point: see mhrl/selftest_cec22.py.

Instances:
  iid 0       = the official instance (official shift / matrix / shuffle data). TEST ONLY.
  iid >= 1    = regenerated instance, drawn deterministically from iid: shifts ~ U[-80, 80]^D
                (every composition component too), matrices U diag(s) V^T with U, V Haar-random
                and s = the singular values of the official matrix of the same function/component
                (official F1-F7 matrices are orthogonal; F8 and the composition matrices have
                condition number 2, which is kept), shuffle = random permutation.
                Training / tuning use iid 1001-2000 (cec22.TRAIN_INSTANCES).
Error = f - bias (the official F* = 300, 400, 600, 800, 900, 1800, 2000, 2200, 2300, 2400, 2600,
2700), as in the competition.  Every function, the compositions F9-F12 included, has zero error
at its official optimum (checked 2026-11-24; an earlier note here said otherwise).
"""
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parent / "data" / "cec2022"
INF = 1.0e99
E = 2.7182818284590452353602874713526625
PI = 3.1415926535897932384626433832795029

BIAS = {1: 300.0, 2: 400.0, 3: 600.0, 4: 800.0, 5: 900.0, 6: 1800.0, 7: 2000.0, 8: 2200.0,
        9: 2300.0, 10: 2400.0, 11: 2600.0, 12: 2700.0}
NAMES = {1: "Zakharov", 2: "Rosenbrock", 3: "SchafferF7", 4: "StepRastrigin", 5: "Levy",
         6: "HF02", 7: "HF10", 8: "HF06", 9: "CF01", 10: "CF02", 11: "CF06", 12: "CF07"}
N_COMP = {9: 5, 10: 3, 11: 5, 12: 6}
TEST_INSTANCES = [0]
TRAIN_INSTANCES = list(range(1001, 2001))
FLOOR_NOTE = ("F9-F12: error relative to the official bias, which each function attains at its "
              "official optimum; errors that stay constant in practice are a property of the search.")


# ----------------------------------------------------------------- base functions (batch)
def _sr(x, o, M, rate, s, r):
    """x: (n, d). Returns (y, z): y = (x - o) * rate (or x * rate), z = y @ M.T if r."""
    y = (x - o) * rate if s else x * rate
    z = y @ M.T if r else y.copy()
    return y, z


def ellips(z):
    d = z.shape[1]
    return np.sum(10.0 ** (6.0 * np.arange(d) / (d - 1)) * z * z, axis=1)


def bent_cigar(z):
    return z[:, 0] ** 2 + 1e6 * np.sum(z[:, 1:] ** 2, axis=1)


def discus(z):
    return 1e6 * z[:, 0] ** 2 + np.sum(z[:, 1:] ** 2, axis=1)


def rosenbrock(z):
    z = z + 1.0
    t1 = z[:, :-1] ** 2 - z[:, 1:]
    t2 = z[:, :-1] - 1.0
    return np.sum(100.0 * t1 * t1 + t2 * t2, axis=1)


def ackley(z):
    d = z.shape[1]
    s1 = -0.2 * np.sqrt(np.sum(z * z, axis=1) / d)
    s2 = np.sum(np.cos(2.0 * PI * z), axis=1) / d
    return E - 20.0 * np.exp(s1) - np.exp(s2) + 20.0


def griewank(z):
    d = z.shape[1]
    return 1.0 + np.sum(z * z, axis=1) / 4000.0 - np.prod(np.cos(z / np.sqrt(1.0 + np.arange(d))), axis=1)


def rastrigin(z):
    return np.sum(z * z - 10.0 * np.cos(2.0 * PI * z) + 10.0, axis=1)


def schwefel(z):
    d = z.shape[1]
    z = z + 4.209687462275036e+002
    f = np.zeros(len(z))
    hi, lo = z > 500, z < -500
    mid = ~(hi | lo)
    m = np.fmod(z, 500.0)
    a = 500.0 - m
    f -= np.sum(np.where(hi, a * np.sin(np.sqrt(np.abs(a))) - (z - 500.0) ** 2 / 1e4 / d, 0.0), axis=1)
    ma = np.fmod(np.abs(z), 500.0)
    f -= np.sum(np.where(lo, (-500.0 + ma) * np.sin(np.sqrt(500.0 - ma)) - (z + 500.0) ** 2 / 1e4 / d, 0.0),
                axis=1)
    f -= np.sum(np.where(mid, z * np.sin(np.sqrt(np.abs(z))), 0.0), axis=1)
    return f + 4.189828872724338e+002 * d


def grie_rosen(z):
    z = z + 1.0
    zn = np.roll(z, -1, axis=1)  # pairs (i, i+1) and the wrap-around (d-1, 0)
    t1 = z * z - zn
    t2 = z - 1.0
    t = 100.0 * t1 * t1 + t2 * t2
    return np.sum(t * t / 4000.0 - np.cos(t) + 1.0, axis=1)


def escaffer6(z):
    zn = np.roll(z, -1, axis=1)
    s = z * z + zn * zn
    t1 = np.sin(np.sqrt(s)) ** 2
    t2 = 1.0 + 0.001 * s
    return np.sum(0.5 + (t1 - 0.5) / (t2 * t2), axis=1)


def happycat(z):
    d = z.shape[1]
    z = z - 1.0
    r2 = np.sum(z * z, axis=1)
    sz = np.sum(z, axis=1)
    return np.abs(r2 - d) ** 0.25 + (0.5 * r2 + sz) / d + 0.5


def hgbat(z):
    d = z.shape[1]
    z = z - 1.0
    r2 = np.sum(z * z, axis=1)
    sz = np.sum(z, axis=1)
    return np.abs(r2 ** 2 - sz ** 2) ** 0.5 + (0.5 * r2 + sz) / d + 0.5


def schaffer_f7(yv, d):
    """Official schaffer_F7_func on the first d entries of the global y buffer."""
    yv = yv[:, :d]
    zz = np.sqrt(yv[:, :-1] ** 2 + yv[:, 1:] ** 2)
    t = np.sin(50.0 * zz ** 0.2)
    f = np.sum(zz ** 0.5 + zz ** 0.5 * t * t, axis=1)
    return f * f / (d - 1) / (d - 1)


def levy(z):
    w = 1.0 + z / 4.0
    t1 = np.sin(PI * w[:, 0]) ** 2
    t3 = (w[:, -1] - 1) ** 2 * (1 + np.sin(2 * PI * w[:, -1]) ** 2)
    s = np.sum((w[:, :-1] - 1) ** 2 * (1 + 10 * np.sin(PI * w[:, :-1] + 1) ** 2), axis=1)
    return t1 + s + t3


def zakharov(z):
    d = z.shape[1]
    s1 = np.sum(z * z, axis=1)
    s2 = np.sum(0.5 * np.arange(1, d + 1) * z, axis=1)
    return s1 + s2 ** 2 + s2 ** 4


def katsuura(z):
    d = z.shape[1]
    p = 2.0 ** np.arange(1, 33)
    t = z[:, :, None] * p
    temp = np.sum(np.abs(t - np.floor(t + 0.5)) / p, axis=2)
    f = np.prod((1.0 + np.arange(1, d + 1) * temp) ** (10.0 / d ** 1.2), axis=1)
    c = 10.0 / d / d
    return f * c - c


# -------------------------------------------------------------- hybrid / composition
def _groups(d, gp):
    gn = [int(np.ceil(g * d)) for g in gp[:-1]]
    gn.append(d - sum(gn))
    st = np.concatenate([[0], np.cumsum(gn)[:-1]]).astype(int)
    return list(zip(st, gn))


def _hybrid(x, o, M, S, gp, comps):
    _, z = _sr(x, o, M, 1.0, 1, 1)
    yv = z[:, S]  # y[i] = z[S[i]-1]  (S already 0-based)
    f = np.zeros(len(x))
    for (st, n), fn in zip(_groups(x.shape[1], gp), comps):
        seg = yv[:, st:st + n]
        if fn == "schaffer_f7":  # official quirk: reads y[0:n], not the segment
            f += schaffer_f7(yv, n)
        else:
            rate = {"bent_cigar": 1.0, "hgbat": 0.05, "rastrigin": 0.0512, "katsuura": 0.05,
                    "ackley": 1.0, "schwefel": 10.0, "happycat": 0.05, "grie_rosen": 0.05}[fn]
            f += globals()[fn](seg * rate)
    return f


HYBRID = {
    6: ([0.4, 0.4, 0.2], ["bent_cigar", "hgbat", "rastrigin"]),
    7: ([0.1, 0.2, 0.2, 0.2, 0.1, 0.2], ["hgbat", "katsuura", "ackley", "rastrigin", "schwefel",
                                         "schaffer_f7"]),
    8: ([0.3, 0.2, 0.2, 0.1, 0.2], ["katsuura", "happycat", "grie_rosen", "schwefel", "ackley"]),
}

# component: (function, shift-rate, rotate?, scale applied after) ; per composition: delta, bias
COMPOSITION = {
    9: ([("rosenbrock", 2.048 / 100, 1, 10000 / 1e4), ("ellips", 1.0, 1, 10000 / 1e10),
         ("bent_cigar", 1.0, 1, 10000 / 1e30), ("discus", 1.0, 1, 10000 / 1e10),
         ("ellips", 1.0, 0, 10000 / 1e10)], [10, 20, 30, 40, 50], [0, 200, 300, 100, 400]),
    10: ([("schwefel", 10.0, 0, 1.0), ("rastrigin", 0.0512, 1, 1.0), ("hgbat", 0.05, 1, 1.0)],
         [20, 10, 10], [0, 200, 100]),
    11: ([("escaffer6", 1.0, 1, 10000 / 2e7), ("schwefel", 10.0, 1, 1.0),
          ("griewank", 6.0, 1, 1000 / 100), ("rosenbrock", 2.048 / 100, 1, 1.0),
          ("rastrigin", 0.0512, 1, 10000 / 1e3)], [20, 20, 30, 30, 20], [0, 200, 300, 400, 200]),
    12: ([("hgbat", 0.05, 1, 10000 / 1000), ("rastrigin", 0.0512, 1, 10000 / 1e3),
          ("schwefel", 10.0, 1, 10000 / 4e3), ("bent_cigar", 1.0, 1, 10000 / 1e30),
          ("ellips", 1.0, 1, 10000 / 1e10), ("escaffer6", 1.0, 1, 10000 / 2e7)],
         [10, 20, 30, 40, 50, 60], [0, 300, 500, 100, 400, 200]),
}


def _composition(x, O, Ms, comps, delta, bias):
    n, d = x.shape
    fit = np.empty((n, len(comps)))
    w = np.empty((n, len(comps)))
    for i, (fn, rate, rot, scale) in enumerate(comps):
        _, z = _sr(x, O[i], Ms[i], rate, 1, rot)
        fit[:, i] = globals()[fn](z) * scale + bias[i]
        w2 = np.sum((x - O[i]) ** 2, axis=1)
        with np.errstate(divide="ignore", over="ignore", under="ignore"):
            wi = np.where(w2 != 0, (1.0 / np.where(w2 != 0, w2, 1.0)) ** 0.5
                          * np.exp(-w2 / 2.0 / d / delta[i] ** 2), INF)
        w[:, i] = wi
    wsum = w.sum(axis=1)
    wmax = w.max(axis=1)
    zero = wmax == 0
    w[zero] = 1.0
    wsum = np.where(zero, len(comps), wsum)
    return np.sum(w / wsum[:, None] * fit, axis=1)


# -------------------------------------------------------------------------- data
def _official(fid, dim):
    if dim != 20:
        raise ValueError("only D=20 data are vendored")
    M = np.loadtxt(DATA / f"M_{fid}_D{dim}.txt")
    rows = [l.split() for l in (DATA / f"shift_data_{fid}.txt").read_text().splitlines() if l.strip()]
    if fid < 9:
        O = np.array(rows[0][:dim], dtype=float)
        S = (np.loadtxt(DATA / f"shuffle_data_{fid}_D{dim}.txt").astype(int) - 1
             if fid in HYBRID else None)
        return O, M.reshape(dim, dim), S
    k = N_COMP[fid]
    O = np.array([r[:dim] for r in rows[:k]], dtype=float)
    Ms = M[: k * dim].reshape(k, dim, dim)
    return O, Ms, None


def _haar(rng, d):
    q, r = np.linalg.qr(rng.standard_normal((d, d)))
    return q * np.sign(np.diag(r))


def _like(rng, M):
    """Random matrix with the same singular values as M (U, V Haar)."""
    s = np.linalg.svd(M, compute_uv=False)
    d = len(s)
    return _haar(rng, d) @ np.diag(s) @ _haar(rng, d).T


def instance_data(fid, iid, dim):
    O, M, S = _official(fid, dim)
    if iid == 0:
        return O, M, S
    rng = np.random.default_rng([2022, int(fid), int(iid), int(dim)])
    if fid < 9:
        O = rng.uniform(-80, 80, dim)
        M = _like(rng, M)
        if S is not None:
            S = rng.permutation(dim)
        return O, M, S
    O = rng.uniform(-80, 80, O.shape)
    M = np.stack([_like(rng, m) for m in M])
    return O, M, None


class CEC2022Function:
    def __init__(self, fid, iid, dim):
        self.fid, self.iid, self.dim = int(fid), int(iid), int(dim)
        self.O, self.M, self.S = instance_data(self.fid, self.iid, self.dim)
        self.bias = BIAS[self.fid]

    @property
    def xopt(self):
        return self.O if self.fid < 9 else self.O[0]

    def raw(self, X):
        x = np.atleast_2d(np.asarray(X, dtype=float))
        f = self.fid
        if f == 1:
            return zakharov(_sr(x, self.O, self.M, 1.0, 1, 1)[1])
        if f == 2:
            return rosenbrock(_sr(x, self.O, self.M, 2.048 / 100, 1, 1)[1])
        if f == 3:
            yv, _ = _sr(x, self.O, self.M, 1.0, 1, 1)
            return schaffer_f7(yv, x.shape[1])
        if f == 4:
            return rastrigin(_sr(x, self.O, self.M, 0.0512, 1, 1)[1])
        if f == 5:
            return levy(_sr(x, self.O, self.M, 1.0, 1, 1)[1])
        if f in HYBRID:
            gp, comps = HYBRID[f]
            return _hybrid(x, self.O, self.M, self.S, gp, comps)
        comps, delta, bias = COMPOSITION[f]
        return _composition(x, self.O, self.M, comps, delta, bias)

    def __call__(self, X):
        x = np.asarray(X, dtype=float)
        out = self.raw(x) + self.bias
        return out if x.ndim == 2 else float(out[0])
