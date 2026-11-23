"""Minimal (mu/mu_w, lambda)-CMA-ES with ask/tell (Hansen's tutorial defaults).

Used as the outer tuner for non-RL baselines (e.g. piecewise schedules). Small
dimension (<= ~40), so a full eigendecomposition every generation is fine.
"""
import numpy as np


class CMAES:
    def __init__(self, x0, sigma0, popsize=None, seed=0):
        self.n = n = len(x0)
        self.mean = np.asarray(x0, dtype=float).copy()
        self.sigma = float(sigma0)
        self.lam = int(popsize or 4 + int(3 * np.log(n)))
        self.mu = self.lam // 2
        w = np.log(self.mu + 0.5) - np.log(np.arange(1, self.mu + 1))
        self.w = w / w.sum()
        self.mueff = 1.0 / np.sum(self.w ** 2)
        self.cc = (4 + self.mueff / n) / (n + 4 + 2 * self.mueff / n)
        self.cs = (self.mueff + 2) / (n + self.mueff + 5)
        self.c1 = 2 / ((n + 1.3) ** 2 + self.mueff)
        self.cmu = min(1 - self.c1,
                       2 * (self.mueff - 2 + 1 / self.mueff) / ((n + 2) ** 2 + self.mueff))
        self.damps = 1 + 2 * max(0.0, np.sqrt((self.mueff - 1) / (n + 1)) - 1) + self.cs
        self.chiN = np.sqrt(n) * (1 - 1 / (4 * n) + 1 / (21 * n * n))
        self.pc = np.zeros(n)
        self.ps = np.zeros(n)
        self.C = np.eye(n)
        self.B = np.eye(n)
        self.Dg = np.ones(n)
        self.gen = 0
        self.rng = np.random.default_rng(seed)

    def ask(self):
        Z = self.rng.standard_normal((self.lam, self.n))
        self._Y = (Z * self.Dg) @ self.B.T
        return self.mean + self.sigma * self._Y

    def tell(self, fvals):
        n = self.n
        idx = np.argsort(fvals)[: self.mu]
        Y = self._Y[idx]
        yw = self.w @ Y
        self.mean = self.mean + self.sigma * yw
        invsqrtC = (self.B / self.Dg) @ self.B.T
        self.ps = (1 - self.cs) * self.ps + np.sqrt(self.cs * (2 - self.cs) * self.mueff) * (
            invsqrtC @ yw)
        self.gen += 1
        hsig = (np.linalg.norm(self.ps) / np.sqrt(1 - (1 - self.cs) ** (2 * self.gen))
                / self.chiN) < (1.4 + 2 / (n + 1))
        self.pc = (1 - self.cc) * self.pc + hsig * np.sqrt(
            self.cc * (2 - self.cc) * self.mueff) * yw
        rank_mu = (Y.T * self.w) @ Y
        self.C = ((1 - self.c1 - self.cmu) * self.C
                  + self.c1 * (np.outer(self.pc, self.pc)
                               + (1 - hsig) * self.cc * (2 - self.cc) * self.C)
                  + self.cmu * rank_mu)
        self.sigma *= np.exp((self.cs / self.damps) * (np.linalg.norm(self.ps) / self.chiN - 1))
        self.C = np.triu(self.C) + np.triu(self.C, 1).T
        ev, self.B = np.linalg.eigh(self.C)
        self.Dg = np.sqrt(np.maximum(ev, 1e-20))
