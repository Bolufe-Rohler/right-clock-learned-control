"""BIPOP-aCMA-ES and lq-CMA-ES (BIPOP restarts) on top of pycma, steppable and controllable.

The CMA-ES engine is Hansen's pycma (cma 4.5.0, the reference implementation) with its
default options, which include active covariance matrix adaptation (CMA_active=True):
  * "bipopa": BIPOP-aCMA-ES (cf. Loshchilov et al. 2012, BBOB archive entry BIPOP-aCMA)
  * "lqcma":  lq-CMA-ES (Hansen 2019, pycma's SurrogatePopulation: linear-quadratic global
              surrogate, true evaluations only where the model is not trusted) inside the same
              BIPOP restart scheme. Very evaluation-efficient on unimodal functions, but the
              model costs CPU time (~50 s for 4k evaluations at D=20), so it is evaluated
              only where runs end early (the speed group f1-f14).

Restart scheme and zero action are the same as our own BIPOPCMAES (Hansen 2009): x0 ~
U[-4,4]^D, sigma0 = 2, lambda_def = 4 + floor(3 ln D); large regime lambda_def * 2^n_large,
small regime lambda_def * (0.5 lambda_large/lambda_def)^(U^2) with sigma0 * 10^(-2U); small runs
while budget_small < budget_large. A run ends on pycma's own termination criteria
(es.stop(), defaults). Unconstrained search, like BBOB practice for CMA-ES.

Control (action in [-1,1]^4, zero = the default above), identical in meaning to `bipop`
so that "same control, stronger engine" is a clean comparison:
    a[0] sigma kick         es.sigma *= 2**a0 at the start of the interval
    a[1] restart tolerance  tolfun, tolfunhist, tolx scaled by 10**(6*a1)
    a[2] restart popsize    lambda of the next restart scaled by 4**a2 (>= 4)
    a[3] regime bias        small regime while budget_small < budget_large * 4**a3
"""
import numpy as np

from .base import ControllableOptimizer


class _BudgetOut(Exception):
    pass


class BIPOPaCMA(ControllableOptimizer):
    name = "bipopa"
    ACTION_DIM = 4
    ALGO_OBS_DIM = 4
    SURROGATE = False

    SIGMA0 = 2.0
    TOLS = {"tolfun": 1e-11, "tolfunhist": 1e-12, "tolx": 1e-11}  # pycma defaults

    def __init__(self, problem, budget, rng):
        super().__init__(problem, budget, rng)
        import cma  # noqa: F401  (fail early if pycma is missing)
        D = self.D
        self.x0_lo, self.x0_hi, self.SIGMA0 = self.cma_start_geometry()
        self.lam_def = 4 + int(3 * np.log(D))
        self.n_large = 0
        self.budget_large = 0
        self.budget_small = 0
        self.n_restarts = 0
        self.regime = "large"
        self.es = None
        self.set_action(np.zeros(self.ACTION_DIM))
        self._start_run(self.lam_def, self.SIGMA0)
        self.stat_trials = self.stat_success = 0
        while self.nfe == 0:
            self.iterate()
        self._init_common_stats()

    # ------------------------------------------------------------------ control
    def set_action(self, a):
        a = np.clip(np.asarray(a, dtype=float), -1.0, 1.0)
        self.last_action = a.copy()
        self.tol_scale = 10.0 ** (6.0 * a[1])
        self.pop_scale = 4.0 ** a[2]
        self.regime_ratio = 4.0 ** a[3]
        if self.es is not None:
            self._apply_tols()
            if a[0] != 0.0:
                self.es.sigma *= 2.0 ** a[0]

    def _apply_tols(self):
        for k, v in self.TOLS.items():
            self.es.opts[k] = v * self.tol_scale

    def algo_features(self):
        es = self.es
        try:
            cond = float(es.sm.condition_number)
        except Exception:
            cond = 1.0
        return np.array([
            np.clip(np.log10(max(es.sigma, 1e-300) / self.SIGMA0) / 10.0, -1.5, 1.0),
            np.log2(self.lam / self.lam_def) / 10.0,
            min(self.n_restarts / 20.0, 1.0),
            min(np.log10(max(cond, 1.0)) / 14.0, 1.0),
        ])

    def population(self):
        return self.X, self.f

    # -------------------------------------------------------------- run set-up
    def _start_run(self, lam, sigma):
        import cma
        self.lam = lam = int(max(4, lam))
        x0 = self.rng.uniform(self.x0_lo, self.x0_hi, self.D)
        opts = {"popsize": lam, "verbose": -9, "seed": int(self.rng.integers(1, 2**31 - 1)),
                "maxfevals": np.inf}
        self.es = cma.CMAEvolutionStrategy(x0, float(sigma), opts)
        self._apply_tols()
        self.run_nfe0 = self.nfe
        self.run_best = np.inf
        if self.SURROGATE:
            from cma.fitness_models import SurrogatePopulation
            self.surrogate = SurrogatePopulation(self._eval_one)
        if not hasattr(self, "X"):
            self.X = x0[None, :].copy()
            self.f = np.array([np.inf])

    def _eval_one(self, x):
        if self.nfe >= self.budget:
            raise _BudgetOut()
        fx = float(self.evaluate(np.asarray(x, dtype=float)[None, :])[0])
        self._gen_true.append((np.asarray(x, dtype=float), fx))
        return fx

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
        lam = min(lam, max(4, self.budget - self.nfe))
        self._start_run(lam, sigma)

    # --------------------------------------------------------------- iteration
    def iterate(self):
        rem = self.budget - self.nfe
        if rem <= 0:
            return
        es = self.es
        prev_best = self.run_best
        X = np.asarray(es.ask(), dtype=float)
        if self.SURROGATE:
            self._gen_true = []
            try:
                F = np.asarray(self.surrogate(list(X)), dtype=float)
            except _BudgetOut:
                F = None
            if self._gen_true:
                Xt = np.array([t[0] for t in self._gen_true])
                ft = np.array([t[1] for t in self._gen_true])
                self.X, self.f = Xt, ft
                self.stat_trials += len(ft)
                if np.isfinite(prev_best):
                    self.stat_success += int(np.sum(ft < prev_best))
                self.run_best = min(self.run_best, float(ft.min()))
            if F is None:
                return
        else:
            m = min(len(X), rem)
            fx = self.evaluate(X[:m])
            self.X, self.f = X[:m], fx
            self.stat_trials += m
            if np.isfinite(prev_best):
                self.stat_success += int(np.sum(fx < prev_best))
            self.run_best = min(self.run_best, float(fx.min()))
            if m < len(X):
                return  # budget exhausted mid-generation
            F = fx
        es.tell(list(X), list(F))
        stop = {k: v for k, v in es.stop().items() if k not in ("maxfevals", "ftarget")}
        if stop and self.nfe < self.budget:
            self._restart()


class LQCMA(BIPOPaCMA):
    name = "lqcma"
    SURROGATE = True
