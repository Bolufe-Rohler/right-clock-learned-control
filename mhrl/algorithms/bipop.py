"""BIPOP-CMA-ES (Hansen, GECCO BBOB workshop 2009) as a steppable, RL-controllable optimizer.

Zero action = standard BIPOP-CMA-ES:
  * CMA-ES with default strategy parameters (Hansen's tutorial), lambda_def = 4 + floor(3 ln D),
    x0 ~ U[-4, 4]^D, sigma0 = 2 (0.2 x the [-5, 5] box width), unconstrained search.
  * Restart on the usual termination criteria (TolFun 1e-12, TolHistFun 1e-12, TolX 1e-12*sigma0,
    NoEffectAxis, NoEffectCoord, ConditionCov 1e14, Stagnation).
  * Two interlaced regimes. Large: lambda = lambda_def * 2^n_large, sigma0 (IPOP).
    Small: lambda = floor(lambda_def * (0.5 * lambda_large / lambda_def)^(U^2)),
    sigma = sigma0 * 10^(-2U), U ~ U(0,1). The first run is the large regime with n_large = 0;
    afterwards the small regime runs whenever its spent budget is below the large regime's.

Control interface, action a in [-1, 1]^4 (applied at the start of every control interval):
    a[0] -> sigma kick         sigma *= 2**a0, applied once when the action is set
    a[1] -> restart tolerance  TolFun/TolHistFun/TolX scaled by 10**(6*a1)  (a1 > 0: restart sooner)
    a[2] -> restart popsize    lambda of the *next* restart scaled by 4**a2 (>= 4)
    a[3] -> regime bias        small regime chosen when budget_small < budget_large * 4**a3
"""
import numpy as np

from .base import ControllableOptimizer


class BIPOPCMAES(ControllableOptimizer):
    name = "bipop"
    ACTION_DIM = 4
    ALGO_OBS_DIM = 4

    SIGMA0 = 2.0
    TOLFUN = 1e-12
    TOLX = 1e-12
    MAX_COND = 1e14

    def __init__(self, problem, budget, rng):
        super().__init__(problem, budget, rng)
        D = self.D
        self.x0_lo, self.x0_hi, self.SIGMA0 = self.cma_start_geometry()
        self.lam_def = 4 + int(3 * np.log(D))
        self.n_large = 0
        self.budget_large = 0
        self.budget_small = 0
        self.n_restarts = 0
        self.regime = "large"
        self.set_action(np.zeros(self.ACTION_DIM))
        self._start_run(self.lam_def, self.SIGMA0)
        # one generation so population()/stats are defined
        self.stat_trials = self.stat_success = 0
        self.iterate()
        self._init_common_stats()

    # ------------------------------------------------------------------ control
    def set_action(self, a):
        a = np.clip(np.asarray(a, dtype=float), -1.0, 1.0)
        self.last_action = a.copy()
        self.tol_scale = 10.0 ** (6.0 * a[1])
        self.pop_scale = 4.0 ** a[2]
        self.regime_ratio = 4.0 ** a[3]
        if a[0] != 0.0 and hasattr(self, "sigma"):
            self.sigma *= 2.0 ** a[0]

    def algo_features(self):
        cond = (self.Dg.max() / max(self.Dg.min(), 1e-300)) ** 2
        return np.array([
            np.clip(np.log10(max(self.sigma, 1e-300) / self.SIGMA0) / 10.0, -1.5, 1.0),
            np.log2(self.lam / self.lam_def) / 10.0,
            min(self.n_restarts / 20.0, 1.0),
            min(np.log10(max(cond, 1.0)) / 14.0, 1.0),
        ])

    def population(self):
        return self.X, self.f

    # -------------------------------------------------------------- run set-up
    def _start_run(self, lam, sigma):
        n = self.D
        self.lam = lam = int(max(4, lam))
        self.mu = mu = lam // 2
        w = np.log(mu + 0.5) - np.log(np.arange(1, mu + 1))
        self.w = w / w.sum()
        self.mueff = mueff = 1.0 / np.sum(self.w ** 2)
        self.cc = (4 + mueff / n) / (n + 4 + 2 * mueff / n)
        self.cs = (mueff + 2) / (n + mueff + 5)
        self.c1 = 2 / ((n + 1.3) ** 2 + mueff)
        self.cmu = min(1 - self.c1, 2 * (mueff - 2 + 1 / mueff) / ((n + 2) ** 2 + mueff))
        self.damps = 1 + 2 * max(0.0, np.sqrt((mueff - 1) / (n + 1)) - 1) + self.cs
        self.chiN = np.sqrt(n) * (1 - 1 / (4 * n) + 1 / (21 * n * n))
        self.eigen_every = max(1, int(1.0 / ((self.c1 + self.cmu) * n * 10)))
        self.mean = self.rng.uniform(self.x0_lo, self.x0_hi, n)
        self.sigma = float(sigma)
        self.sigma_start = float(sigma)
        self.pc = np.zeros(n)
        self.ps = np.zeros(n)
        self.C = np.eye(n)
        self.B = np.eye(n)
        self.Dg = np.ones(n)
        self.gen = 0
        self.run_nfe0 = self.nfe
        self.hist_best = []
        self.hist_median = []
        self.run_best = np.inf
        if not hasattr(self, "X"):
            self.X = self.mean[None, :].copy()
            self.f = np.array([np.inf])

    def _restart(self):
        spent = self.nfe - self.run_nfe0
        if self.regime == "large":
            self.budget_large += spent
        else:
            self.budget_small += spent
        self.n_restarts += 1
        lam_large = self.lam_def * 2 ** self.n_large
        if self.budget_small < self.budget_large * self.regime_ratio:
            self.regime = "small"
            u = self.rng.random()
            lam = int(np.floor(self.lam_def * (0.5 * lam_large / self.lam_def) ** (u * u)))
            sigma = self.SIGMA0 * 10.0 ** (-2.0 * u)
        else:
            self.regime = "large"
            self.n_large += 1
            lam = self.lam_def * 2 ** self.n_large
            sigma = self.SIGMA0
        lam = max(4, int(round(lam * self.pop_scale)))
        # never start a run that cannot finish one generation within the budget
        lam = min(lam, max(4, self.budget - self.nfe))
        self._start_run(lam, sigma)

    # ----------------------------------------------------------- termination
    def _should_stop(self, fx):
        n = self.D
        tol = self.tol_scale
        g = self.gen
        hist_len = 10 + int(np.ceil(30 * n / self.lam))
        hb = self.hist_best
        if g > hist_len:
            recent = hb[-hist_len:]
            if (max(recent) - min(recent) < self.TOLFUN * tol) and \
                    (np.ptp(fx) < self.TOLFUN * tol):
                return "tolfun"
            if max(recent) - min(recent) < self.TOLFUN * tol:
                return "tolhistfun"
        sd = self.sigma * np.sqrt(np.diag(self.C))
        if np.all(sd < self.TOLX * tol * self.sigma_start) and \
                np.all(self.sigma * np.abs(self.pc) < self.TOLX * tol * self.sigma_start):
            return "tolx"
        if (self.Dg.max() / max(self.Dg.min(), 1e-300)) ** 2 > self.MAX_COND:
            return "conditioncov"
        i = g % n
        if np.all(self.mean == self.mean + 0.1 * self.sigma * self.Dg[i] * self.B[:, i]):
            return "noeffectaxis"
        if np.any(self.mean == self.mean + 0.2 * sd):
            return "noeffectcoord"
        if not np.isfinite(self.sigma) or self.sigma > 1e8 * self.sigma_start:
            return "tolupsigma"
        # stagnation (Hansen): median of the last 20 gens no better than 20 gens 30% back
        stag_min = 120 + int(30 * n / self.lam)
        if g > stag_min and len(hb) > 40:
            k = max(20, int(0.2 * len(hb)))
            old = int(0.3 * len(hb))
            hm = self.hist_median
            if (np.median(hb[-20:]) >= np.median(hb[old - k:old] if old >= k else hb[:k])
                    and np.median(hm[-20:]) >= np.median(hm[old - k:old] if old >= k else hm[:k])):
                return "stagnation"
        return None

    # --------------------------------------------------------------- iteration
    def iterate(self):
        rem = self.budget - self.nfe
        if rem <= 0:
            return
        n, lam = self.D, self.lam
        Z = self.rng.standard_normal((lam, n))
        Y = (Z * self.Dg) @ self.B.T
        X = self.mean + self.sigma * Y
        m = min(lam, rem)
        fx = np.full(lam, np.inf)
        prev_best = self.run_best
        fx[:m] = self.evaluate(X[:m])
        self.X, self.f = X[:m], fx[:m]
        self.stat_trials += m
        self.stat_success += int(np.sum(fx[:m] < prev_best)) if np.isfinite(prev_best) else 0
        if m < lam:
            return  # budget exhausted mid-generation

        order = np.argsort(fx)
        self.run_best = min(self.run_best, float(fx[order[0]]))
        self.hist_best.append(float(fx[order[0]]))
        self.hist_median.append(float(np.median(fx)))

        idx = order[: self.mu]
        Ysel = Y[idx]
        yw = self.w @ Ysel
        self.mean = self.mean + self.sigma * yw
        invsqrtC = (self.B / self.Dg) @ self.B.T
        self.ps = (1 - self.cs) * self.ps + np.sqrt(self.cs * (2 - self.cs) * self.mueff) * (
            invsqrtC @ yw)
        self.gen += 1
        hsig = (np.linalg.norm(self.ps) / np.sqrt(1 - (1 - self.cs) ** (2 * self.gen))
                / self.chiN) < (1.4 + 2 / (n + 1))
        self.pc = (1 - self.cc) * self.pc + hsig * np.sqrt(
            self.cc * (2 - self.cc) * self.mueff) * yw
        rank_mu = (Ysel.T * self.w) @ Ysel
        self.C = ((1 - self.c1 - self.cmu) * self.C
                  + self.c1 * (np.outer(self.pc, self.pc)
                               + (1 - hsig) * self.cc * (2 - self.cc) * self.C)
                  + self.cmu * rank_mu)
        self.sigma *= np.exp(min(1.0, (self.cs / self.damps)
                                 * (np.linalg.norm(self.ps) / self.chiN - 1)))
        if self.gen % self.eigen_every == 0:
            self.C = np.triu(self.C) + np.triu(self.C, 1).T
            ev, B = np.linalg.eigh(self.C)
            if np.all(np.isfinite(ev)):
                self.B = B
                self.Dg = np.sqrt(np.maximum(ev, 1e-30))

        if self._should_stop(fx) is not None:
            self._restart()
