"""L-SHADE (Tanabe & Fukunaga, CEC 2014) as a steppable, RL-controllable optimizer.

Control interface
-----------------
Action a in [-1, 1]^4. The zero action reproduces standard L-SHADE exactly:
    a[0] -> p (pbest fraction)        p      = 0.11 * 3**a0      in [0.037, 0.33]
    a[1] -> shift of F location       dF     = 0.3 * a1          added to M_F[r]
    a[2] -> shift of CR mean          dCR    = 0.3 * a2          added to M_CR[r]
    a[3] -> LPSR curve exponent       gamma  = 3**a3             in [0.33, 3]
            N_target(t) = N_init + (N_min - N_init) * progress**gamma   (never grows)
"""
import numpy as np

from .base import ControllableOptimizer


class LSHADE(ControllableOptimizer):
    name = "lshade"
    ACTION_DIM = 4
    ALGO_OBS_DIM = 3

    def __init__(self, problem, budget, rng):
        super().__init__(problem, budget, rng)
        D = self.D
        self.N_init = int(round(18 * D))
        self.N_min = 4
        self.H = 6
        self.arc_rate = 2.6
        self.MF = np.full(self.H, 0.5)
        self.MCR = np.full(self.H, 0.5)  # -1 marks the "terminal" value
        self.k = 0
        self.set_action(np.zeros(self.ACTION_DIM))

        self.X = self.lb + self.rng.random((self.N_init, D)) * (self.ub - self.lb)
        self.f = self.evaluate(self.X)
        self.archive = np.empty((0, D))
        self._init_common_stats()

    # ------------------------------------------------------------------ control
    def set_action(self, a):
        a = np.clip(np.asarray(a, dtype=float), -1.0, 1.0)
        self.last_action = a.copy()
        self.p_best = 0.11 * 3.0 ** a[0]
        self.dF = 0.3 * a[1]
        self.dCR = 0.3 * a[2]
        self.gamma = 3.0 ** a[3]

    def algo_features(self):
        mcr = self.MCR[self.MCR >= 0]
        return np.array([
            self.MF.mean(),
            mcr.mean() if len(mcr) else 0.0,
            len(self.X) / self.N_init,
        ])

    # --------------------------------------------------------------- iteration
    def _sample_F_CR(self, N):
        rng = self.rng
        r = rng.integers(0, self.H, N)
        mcr = self.MCR[r]
        CR = np.clip(rng.normal(np.clip(mcr + self.dCR, 0.0, 1.0), 0.1), 0.0, 1.0)
        CR[mcr < 0] = 0.0
        loc = np.clip(self.MF[r] + self.dF, 0.05, 1.0)
        F = loc + 0.1 * rng.standard_cauchy(N)
        bad = F <= 0
        while bad.any():
            F[bad] = loc[bad] + 0.1 * rng.standard_cauchy(bad.sum())
            bad = F <= 0
        return np.minimum(F, 1.0), CR

    def _distinct_indices(self, N, NA):
        rng = self.rng
        idx = np.arange(N)
        r1 = rng.integers(0, N, N)
        while True:
            bad = r1 == idx
            if not bad.any():
                break
            r1[bad] = rng.integers(0, N, bad.sum())
        r2 = rng.integers(0, N + NA, N)
        while True:
            bad = (r2 == idx) | (r2 == r1)
            if not bad.any():
                break
            r2[bad] = rng.integers(0, N + NA, bad.sum())
        return r1, r2

    def iterate(self):
        rng = self.rng
        X, f = self.X, self.f
        N, D = X.shape
        F, CR = self._sample_F_CR(N)

        n_p = max(2, int(round(self.p_best * N)))
        order = np.argsort(f)
        pb = order[rng.integers(0, n_p, N)]
        r1, r2 = self._distinct_indices(N, len(self.archive))
        PA = np.vstack([X, self.archive]) if len(self.archive) else X

        V = X + F[:, None] * (X[pb] - X) + F[:, None] * (X[r1] - PA[r2])
        lo, hi = V < self.lb, V > self.ub
        V = np.where(lo, (self.lb + X) / 2, V)
        V = np.where(hi, (self.ub + X) / 2, V)

        mask = rng.random((N, D)) < CR[:, None]
        mask[np.arange(N), rng.integers(0, D, N)] = True
        U = np.where(mask, V, X)

        # respect the evaluation budget (last generation may be partial)
        rem = self.budget - self.nfe
        m = min(N, rem)
        if m <= 0:
            return
        fu = np.full(N, np.inf)
        fu[:m] = self.evaluate(U[:m])

        imp = fu < f
        beq = fu <= f
        self.stat_trials += m
        self.stat_success += int(imp.sum())

        if imp.any():
            SF, SCR = F[imp], CR[imp]
            w = f[imp] - fu[imp]
            w = w / w.sum() if w.sum() > 0 else np.full(len(w), 1 / len(w))
            self.archive = np.vstack([self.archive, X[imp]])
            self.MF[self.k] = np.sum(w * SF**2) / max(np.sum(w * SF), 1e-30)
            if self.MCR[self.k] < 0 or SCR.max() == 0:
                self.MCR[self.k] = -1.0
            else:
                self.MCR[self.k] = np.sum(w * SCR**2) / max(np.sum(w * SCR), 1e-30)
            self.k = (self.k + 1) % self.H

        X[beq] = U[beq]
        f[beq] = fu[beq]

        # linear (gamma-shaped) population size reduction
        prog = self.nfe / self.budget
        target = int(round(self.N_init + (self.N_min - self.N_init) * prog**self.gamma))
        N_new = min(N, max(self.N_min, target))
        if N_new < N:
            keep = np.argsort(f)[:N_new]
            self.X, self.f = X[keep], f[keep]
        A_max = int(round(self.arc_rate * len(self.X)))
        if len(self.archive) > A_max:
            sel = rng.choice(len(self.archive), A_max, replace=False)
            self.archive = self.archive[sel]

    def population(self):
        return self.X, self.f
