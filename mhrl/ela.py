"""Exploratory landscape analysis (ELA) features, own numpy/scipy implementation (2026-11-14).

Why own code: pflacco is not in the desktop venv and the agent cannot install packages there; the
feature sets below follow flacco/pflacco's definitions (Mersmann et al. 2011; Kerschke et al. 2015
for nbc; Munoz et al. 2015 for ic) but are NOT bit-compatible with pflacco. Deliberate choices,
so that features compare across suites (BBOB box [-5,5], CEC [-100,100]) and stay offset/scale
invariant (brief, design rule (c)):
  * X is mapped to [0,1]^D by the problem's box before any distance or model is computed;
  * y is z-scored (mean 0, sd 1) before meta-models, ic and distribution features;
  * f* is never used (fdc-like features use the best *sample* as the reference point).

Sample: scrambled Sobol, n = n_per_dim * D points (default 50 D) uniformly in the box; the sample
depends only on (dim, iid, rep), never on the function, so every function is probed at the same
points (common random numbers across the portfolio).

Job "ela": params fid, dim, n_per_dim (50), reps (3), n_test (all), n_train (15).
  BBOB/synth: split "test" = instances 1-15, split "train" = 1001-1000+n_train.
  CEC 2022:   split "test" = the official instance (iid 0), "train" = regenerated 1001-...
Writes results/ela/ela_<tag>_d<dim>.csv (one row per instance x rep) and rebuilds
results/ela_features.csv (mean and sd over instances x reps, per function and split).
"""
import csv
import time

import numpy as np

FEATURE_VERSION = "ela_v1"


# ----------------------------------------------------------------- sampling
def sobol_unit(n, dim, seed):
    from scipy.stats import qmc
    m = int(np.ceil(np.log2(max(n, 2))))
    U = qmc.Sobol(dim, scramble=True, seed=seed).random_base2(m)
    return U[:n]


def _z(y):
    s = y.std()
    return (y - y.mean()) / (s if s > 0 else 1.0)


# ------------------------------------------------------------- feature sets
def f_distr(yz):
    from scipy.stats import gaussian_kde, kurtosis, skew
    out = {"distr.skewness": float(skew(yz)), "distr.kurtosis": float(kurtosis(yz))}
    try:
        grid = np.linspace(yz.min(), yz.max(), 512)
        dens = gaussian_kde(yz)(grid)
        thr = 0.01 * dens.max()
        inner = (dens[1:-1] > dens[:-2]) & (dens[1:-1] >= dens[2:]) & (dens[1:-1] > thr)
        out["distr.n_peaks"] = int(inner.sum() + (dens[0] > dens[1] and dens[0] > thr)
                                   + (dens[-1] > dens[-2] and dens[-1] > thr))
    except Exception:
        out["distr.n_peaks"] = np.nan
    return out


def _adj_r2(Phi, y):
    n, p = Phi.shape
    coef, *_ = np.linalg.lstsq(Phi, y, rcond=None)
    res = y - Phi @ coef
    ss_res, ss_tot = float(res @ res), float(((y - y.mean()) ** 2).sum())
    r2 = 1 - ss_res / ss_tot if ss_tot > 0 else 1.0
    adj = 1 - (1 - r2) * (n - 1) / max(n - p, 1)
    return float(adj), coef


def f_meta(U, yz):
    n, D = U.shape
    Xc = 2 * U - 1  # [-1, 1]^D
    one = np.ones((n, 1))
    out = {}
    adj, c = _adj_r2(np.hstack([one, Xc]), yz)
    a = np.abs(c[1:])
    out.update({"meta.lin_simple.adj_r2": adj, "meta.lin_simple.intercept": float(c[0]),
                "meta.lin_simple.coef_min": float(a.min()), "meta.lin_simple.coef_max": float(a.max()),
                "meta.lin_simple.coef_max_by_min": float(a.max() / max(a.min(), 1e-12))})
    iu = np.triu_indices(D, 1)
    inter = (Xc[:, :, None] * Xc[:, None, :])[:, iu[0], iu[1]]
    out["meta.lin_w_interact.adj_r2"] = _adj_r2(np.hstack([one, Xc, inter]), yz)[0]
    adj, c = _adj_r2(np.hstack([one, Xc, Xc ** 2]), yz)
    q = np.abs(c[1 + D:])
    out.update({"meta.quad_simple.adj_r2": adj,
                "meta.quad_simple.cond": float(q.max() / max(q.min(), 1e-12))})
    if n > 1 + 2 * D + len(iu[0]) + 10:
        out["meta.quad_w_interact.adj_r2"] = _adj_r2(np.hstack([one, Xc, Xc ** 2, inter]), yz)[0]
    else:
        out["meta.quad_w_interact.adj_r2"] = np.nan
    return out


def _pdist(U):
    from scipy.spatial.distance import pdist
    return pdist(U)


def f_disp(U, y):
    out = {}
    order = np.argsort(y, kind="stable")
    d_all = _pdist(U)
    m_all, md_all = d_all.mean(), np.median(d_all)
    D = U.shape[1]
    for q in (0.02, 0.05, 0.10, 0.25):
        k = max(int(round(q * len(y))), 2)
        d = _pdist(U[order[:k]])
        t = f"{int(q * 100):02d}"
        out[f"disp.ratio_mean_{t}"] = float(d.mean() / m_all)
        out[f"disp.ratio_median_{t}"] = float(np.median(d) / md_all)
        # diff in units of the unit-cube diagonal, so it compares across D
        out[f"disp.diff_mean_{t}"] = float((d.mean() - m_all) / np.sqrt(D))
    return out


def _dist_matrix(U):
    from scipy.spatial.distance import cdist
    Dm = cdist(U, U)
    np.fill_diagonal(Dm, np.inf)
    return Dm


def f_nbc(Dm, y):
    n = len(y)
    nn_d = Dm.min(axis=1)
    order = np.argsort(y, kind="stable")
    rank = np.empty(n, int)
    rank[order] = np.arange(n)
    better = rank[None, :] < rank[:, None]  # better[i, j]: j is better than i
    Db = np.where(better, Dm, np.inf)
    nb_idx = Db.argmin(axis=1)
    nb_d = Db.min(axis=1)
    ok = np.isfinite(nb_d)  # the best point has no better neighbour
    nn, nb = nn_d[ok], nb_d[ok]
    indeg = np.bincount(nb_idx[ok], minlength=n).astype(float)
    r = nn / nb
    with np.errstate(invalid="ignore"):
        return {
            "nbc.nn_nb.sd_ratio": float(nn.std(ddof=1) / nb.std(ddof=1)),
            "nbc.nn_nb.mean_ratio": float(nn.mean() / nb.mean()),
            "nbc.nn_nb.cor": float(np.corrcoef(nn, nb)[0, 1]),
            "nbc.dist_ratio.coeff_var": float(r.std(ddof=1) / r.mean()),
            "nbc.nb_fitness.cor": float(np.corrcoef(indeg, y)[0, 1]),
        }


def _nn_walk(Dm, start):
    n = Dm.shape[0]
    seen = np.zeros(n, bool)
    path = [start]
    seen[start] = True
    cur = start
    for _ in range(n - 1):
        row = np.where(seen, np.inf, Dm[cur])
        cur = int(row.argmin())
        seen[cur] = True
        path.append(cur)
    return np.array(path)


def f_ic(U, yz, Dm, rng):
    path = _nn_walk(Dm, int(rng.integers(len(yz))))
    dx = np.linalg.norm(np.diff(U[path], axis=0), axis=1)
    slope = np.diff(yz[path]) / np.maximum(dx, 1e-12)
    eps_grid = np.concatenate([[0.0], 10 ** np.linspace(-5, 5, 1001)])

    def symbols(eps):
        return np.where(np.abs(slope) <= eps, 0, np.sign(slope)).astype(int)

    def H(s):
        a, b = s[:-1], s[1:]
        m = a != b
        if len(a) == 0:
            return 0.0
        h = 0.0
        for p in (-1, 0, 1):
            for q in (-1, 0, 1):
                if p == q:
                    continue
                pr = np.mean((a == p) & (b == q))
                if pr > 0:
                    h -= pr * np.log(pr) / np.log(6)
        return h if m.any() else 0.0

    def M(s):
        s = s[s != 0]
        if len(s) == 0:
            return 0.0
        changes = np.count_nonzero(s[1:] != s[:-1])
        return changes / max(len(slope) - 1, 1)

    Hs = np.array([H(symbols(e)) for e in eps_grid])
    Ms = np.array([M(symbols(e)) for e in eps_grid])
    i_max = int(Hs.argmax())
    zero = np.flatnonzero(np.abs(slope).max() <= eps_grid)
    eps_s = eps_grid[zero[0]] if len(zero) else eps_grid[-1]
    m0 = Ms[0]
    half = np.flatnonzero(Ms <= 0.5 * m0)
    eps_half = eps_grid[half[0]] if len(half) else eps_grid[-1]
    lg = lambda e: float(np.log10(e)) if e > 0 else -6.0  # noqa: E731
    return {"ic.h_max": float(Hs[i_max]), "ic.eps_max": lg(eps_grid[i_max]),
            "ic.eps_s": lg(eps_s), "ic.eps_ratio": lg(eps_half), "ic.m0": float(m0)}


def f_misc(U, y, Dm):
    from scipy.stats import spearmanr
    best = int(np.argmin(y))
    db = np.linalg.norm(U - U[best], axis=1)
    k = max(U.shape[1], 2)
    nbr = np.argsort(Dm, axis=1)[:, :k]
    local_min = (y[:, None] < y[nbr]).all(axis=1)
    return {"fdcb.pearson": float(np.corrcoef(db, y)[0, 1]),
            "fdcb.spearman": float(spearmanr(db, y).statistic),
            "knn_minima.frac": float(local_min.mean())}


def features(U, y, rng):
    y = np.asarray(y, float)
    if not np.all(np.isfinite(y)):
        raise ValueError("non-finite function values in the ELA sample")
    yz = _z(y)
    Dm = _dist_matrix(U)
    out = {}
    out.update(f_distr(yz))
    out.update(f_meta(U, yz))
    out.update(f_disp(U, y))
    out.update(f_nbc(Dm, y))
    out.update(f_ic(U, yz, Dm, rng))
    out.update(f_misc(U, y, Dm))
    return out


# --------------------------------------------------------------------- job
def _instances(fid, n_train, n_test):
    from .suites import suite_of
    from .bbob import TEST_INSTANCES
    if suite_of(fid) in ("bbob", "synth"):
        test = TEST_INSTANCES[: n_test or len(TEST_INSTANCES)]
    else:
        test = [0]
    train = list(range(1001, 1001 + int(n_train)))
    return [("test", i) for i in test] + [("train", i) for i in train]


def compute_cell(fid, dim, n_per_dim=50, reps=3, n_train=15, n_test=None):
    from .suites import function_name, make_problem, suite_of, tag
    n = int(n_per_dim) * int(dim)
    rows = []
    for split, iid in _instances(fid, n_train, n_test):
        prob = make_problem(fid, iid, dim)
        lb, ub = np.asarray(prob.lb, float), np.asarray(prob.ub, float)
        for rep in range(int(reps)):
            seed = 7_919 * int(dim) + 104_729 * rep + int(iid)  # function-independent
            U = sobol_unit(n, dim, seed)
            X = lb + U * (ub - lb)
            y = np.asarray(prob(X), float).reshape(-1)
            t0 = time.time()
            feats = features(U, y, np.random.default_rng(seed))
            rows.append({"fid": int(fid), "tag": tag(fid), "suite": suite_of(fid),
                         "function": function_name(fid), "dim": int(dim), "split": split,
                         "iid": int(iid), "rep": rep, "n": n, "version": FEATURE_VERSION,
                         **feats, "seconds": round(time.time() - t0, 2)})
    return rows


def rebuild_summary():
    import pandas as pd
    from .config import RESULTS
    files = sorted((RESULTS / "ela").glob("ela_*.csv"))
    if not files:
        return None
    df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    keys = ["fid", "tag", "suite", "function", "dim", "split", "version"]
    feat = [c for c in df.columns if c not in keys + ["iid", "rep", "n", "seconds"]]
    g = df.groupby(keys)[feat]
    mean = g.mean().add_suffix("")
    sd = g.std().add_suffix("__sd")
    out = mean.join(sd).reset_index()
    out.insert(len(keys), "n_rows", g.size().values)
    out.to_csv(RESULTS / "ela_features.csv", index=False, float_format="%.6g")
    return out


def job_ela(p):
    from .config import RESULTS
    from .suites import tag
    fid, dim = int(p["fid"]), int(p.get("dim", 20))
    rows = compute_cell(fid, dim, p.get("n_per_dim", 50), p.get("reps", 3),
                        p.get("n_train", 15), p.get("n_test"))
    d = RESULTS / "ela"
    d.mkdir(parents=True, exist_ok=True)
    f = d / f"ela_{tag(fid)}_d{dim}.csv"
    with open(f, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    rebuild_summary()
    return f"ela {tag(fid)} d{dim}: {len(rows)} samples x {len(rows[0]) - 11} features"
