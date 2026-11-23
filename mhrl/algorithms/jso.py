"""jSO (Brest, Maucec, Boskovic, CEC 2017; 2nd place CEC 2017) as a steppable,
RL-controllable optimizer. Own port, written from the paper's Algorithm 1 and the
authors' public C++ code conventions (2026-11-02).

jSO = iL-SHADE + weighted current-to-pBest mutation. Default configuration (zero action):
    N_init = round(25 * ln(D) * sqrt(D)), N_min = 4, linear population size reduction
    H = 5 memory slots, M_F = 0.3, M_CR = 0.8 initially; the last slot is fixed at 0.9 / 0.9
    archive size = 1.0 * N
    p linear in nfe from p_min = 0.125 to p_max = 0.25
    F ~ Cauchy(M_F[r], 0.1), regenerated if <= 0, truncated at 1; F <= 0.7 while nfe < 0.6 max
    CR ~ N(M_CR[r], 0.1) clipped to [0, 1]; CR = 0 for a terminal slot;
         CR >= 0.7 while nfe < 0.25 max, CR >= 0.6 while nfe < 0.5 max
    mutation DE/current-to-pBest-w/1: v = x + Fw (x_pbest - x) + F (x_r1 - x~_r2),
         Fw = 0.7 F (nfe < 0.2 max), 0.8 F (nfe < 0.4 max), 1.2 F otherwise
    memory update: M_k = (weighted Lehmer mean of successes + M_k) / 2  (iL-SHADE)
    bound handling: midpoint between the violated bound and the parent (as L-SHADE)

Control interface: same meaning as `lshade` so the two DEs are comparable.
Action a in [-1, 1]^4, zero = jSO exactly:
    a[0] p scale            p(t) * 3**a0 (the linear p ramp is kept, scaled), capped at 0.5
    a[1] F location shift   +0.3 * a1 added to M_F[r] (location clipped to [0.05, 1] when shifted)
    a[2] CR mean shift      +0.3 * a2 added to M_CR[r] (clipped to [0, 1])
    a[3] LPSR exponent      N_target(t) = N_init + (N_min - N_init) * progress**(3**a3)
"""
import numpy as np

from .base import ControllableOptimizer


class JSO(ControllableOptimizer):
    name = "jso"
    ACTION_DIM = 4
    ALGO_OBS_DIM = 3

    P_MAX = 0.25
    P_MIN = 0.125

    def __init__(self, problem, budget, rng):
        super().__init__(problem, budget, rng)
        D = self.D
        self.N_init = int(round(25.0 * np.log(D) * np.sqrt(D)))
        self.N_min = 4
        self.H = 5
        self.arc_rate = 1.0
        self.MF = np.full(self.H, 0.3)
        self.MCR = np.full(self.H, 0.8)  # -1 marks the terminal value
        self.MF[-1] = 0.9
        self.MCR[-1] = 0.9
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
        self.p_scale = 3.0 ** a[0]
        self.dF = 0.3 * a[1]
        self.dCR = 0.3 * a[2]
        self.gamma = 3.0 ** a[3]

    def algo_features(self):
        mcr = self.MCR[:-1][self.MCR[:-1] >= 0]
        return np.array([
            self.MF[:-1].mean(),
            mcr.mean() if len(mcr) else 0.0,
            len(self.X) / self.N_init,
        ])

    def population(self):
        return self.X, self.f

    # --------------------------------------------------------------- iteration
    def _sample_F_CR(self, N, prog):
        rng = self.rng
        r = rng.integers(0, self.H, N)
        mcr = self.MCR[r]
        mu_cr = mcr if self.dCR == 0.0 else np.clip(mcr + self.dCR, 0.0, 1.0)
        CR = np.clip(rng.normal(mu_cr, 0.1), 0.0, 1.0)
        CR[mcr < 0] = 0.0
        if prog < 0.25:
            CR = np.maximum(CR, 0.7)
        elif prog < 0.5:
            CR = np.maximum(CR, 0.6)

        loc = self.MF[r] if self.dF == 0.0 else np.clip(self.MF[r] + self.dF, 0.05, 1.0)
        F = loc + 0.1 * rng.standard_cauchy(N)
        bad = F <= 0
        while bad.any():
            F[bad] = loc[bad] + 0.1 * rng.standard_cauchy(bad.sum())
            bad = F <= 0
        F = np.minimum(F, 1.0)
        if prog < 0.6:
            F = np.minimum(F, 0.7)
        return F, CR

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
        prog = self.nfe / self.budget
        F, CR = self._sample_F_CR(N, prog)

        p = (self.P_MAX - self.P_MIN) * prog + self.P_MIN
        p = min(0.5, p * self.p_scale)
        n_p = max(2, int(round(p * N)))
        order = np.argsort(f)
        pb = order[rng.integers(0, n_p, N)]
        r1, r2 = self._distinct_indices(N, len(self.archive))
        PA = np.vstack([X, self.archive]) if len(self.archive) else X

        if prog < 0.2:
            Fw = 0.7 * F
        elif prog < 0.4:
            Fw = 0.8 * F
        else:
            Fw = 1.2 * F
        V = X + Fw[:, None] * (X[pb] - X) + F[:, None] * (X[r1] - PA[r2])
        lo, hi = V < self.lb, V > self.ub
        V = np.where(lo, (self.lb + X) / 2, V)
        V = np.where(hi, (self.ub + X) / 2, V)

        mask = rng.random((N, D)) < CR[:, None]
        mask[np.arange(N), rng.integers(0, D, N)] = True
        U = np.where(mask, V, X)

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
            mf_new = np.sum(w * SF**2) / max(np.sum(w * SF), 1e-30)
            self.MF[self.k] = 0.5 * (mf_new + self.MF[self.k])
            if self.MCR[self.k] < 0 or SCR.max() == 0:
                self.MCR[self.k] = -1.0
            else:
                mcr_new = np.sum(w * SCR**2) / max(np.sum(w * SCR), 1e-30)
                self.MCR[self.k] = 0.5 * (mcr_new + self.MCR[self.k])
            self.k = (self.k + 1) % (self.H - 1)  # the last slot stays at 0.9 / 0.9

        X[beq] = U[beq]
        f[beq] = fu[beq]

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
