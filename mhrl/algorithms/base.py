"""Common interface for RL-controllable metaheuristics.

Every algorithm in the zoo subclasses ControllableOptimizer and implements:
    iterate()          one generation/iteration (must respect self.budget)
    set_action(a)      map an action in [-1,1]^ACTION_DIM to parameters; a = 0 must
                       reproduce the algorithm's published default configuration
    algo_features()    ALGO_OBS_DIM algorithm-specific state features
    population()       (X, f) of the current population (for diversity features)

Common observation features (fitness-offset invariant, never use f_opt):
    progress, best-improvement magnitude in the last interval, improved flag,
    success rate, diversity, fitness spread, stagnation.
"""
import numpy as np

COMMON_OBS_DIM = 7


class ControllableOptimizer:
    name = "base"
    ACTION_DIM = 0
    ALGO_OBS_DIM = 0

    def __init__(self, problem, budget, rng):
        self.problem = problem
        self.D = problem.dim
        self.lb, self.ub = problem.lb, problem.ub
        self.budget = int(budget)
        self.rng = rng
        self.nfe = 0
        self.best_f = np.inf
        self.best_x = None
        self.last_action = np.zeros(self.ACTION_DIM)

    # ---------------------------------------------------------------- helpers
    def cma_start_geometry(self):
        """Hansen's BBOB setting scaled to the problem's box: x0 ~ U of the central 80 % of the
        box, sigma0 = 0.2 x the box width. BBOB [-5, 5]: exactly U[-4, 4] and sigma0 = 2.0
        (the published BIPOP setting, bit-identical to the pre-2026-11-04 code);
        CEC [-100, 100]: U[-80, 80], sigma0 = 40."""
        c = 0.5 * (self.lb + self.ub)
        h = 0.5 * (self.ub - self.lb)
        lo, hi = c - 0.8 * h, c + 0.8 * h
        if np.all(lo == lo[0]) and np.all(hi == hi[0]):
            lo, hi = float(lo[0]), float(hi[0])
        return lo, hi, 0.2 * float(np.mean(self.ub - self.lb))

    def evaluate(self, X):
        fx = self.problem(X)
        self.nfe += len(X)
        i = int(np.argmin(fx))
        if fx[i] < self.best_f:
            self.best_f = float(fx[i])
            self.best_x = X[i].copy()
        return fx

    def _init_common_stats(self):
        X, f = self.population()
        self.f_std0 = max(float(np.std(f)), 1e-300)
        self.div0 = max(self._diversity(X), 1e-300)
        self.interval_best_start = self.best_f
        self.stat_trials = 0
        self.stat_success = 0
        self.stagnation = 0

    def _diversity(self, X):
        c = X.mean(axis=0)
        return float(np.mean(np.linalg.norm(X - c, axis=1))) / (
            float(np.mean(self.ub - self.lb)) * np.sqrt(self.D))

    # ------------------------------------------------------------- run control
    def run_until(self, nfe_target, stop_f=None):
        nfe_target = min(nfe_target, self.budget)
        while self.nfe < nfe_target:
            if stop_f is not None and self.best_f <= stop_f:
                break
            self.iterate()

    def observe(self, n_intervals):
        """Observation for the interval that just finished; resets interval stats."""
        X, f = self.population()
        delta = self.interval_best_start - self.best_f
        improved = delta > 0
        imp_mag = (np.log10(delta / self.f_std0) / 15.0) if improved else -1.0
        succ = self.stat_success / max(self.stat_trials, 1)
        div = np.log10(max(self._diversity(X), 1e-300) / self.div0) / 15.0
        spread = np.log10(max(float(np.std(f)), 1e-300) / self.f_std0) / 15.0
        self.stagnation = 0 if improved else self.stagnation + 1
        common = np.array([
            self.nfe / self.budget,
            np.clip(imp_mag, -1.0, 1.0),
            float(improved),
            succ,
            np.clip(div, -1.0, 0.5),
            np.clip(spread, -1.0, 0.5),
            min(self.stagnation / n_intervals, 1.0),
        ])
        self.interval_best_start = self.best_f
        self.stat_trials = 0
        self.stat_success = 0
        return np.concatenate([common, self.algo_features(), self.last_action]).astype(np.float32)

    @classmethod
    def obs_dim(cls):
        return COMMON_OBS_DIM + cls.ALGO_OBS_DIM + cls.ACTION_DIM

    # ---------------------------------------------------------- to implement
    def iterate(self):
        raise NotImplementedError

    def set_action(self, a):
        raise NotImplementedError

    def algo_features(self):
        raise NotImplementedError

    def population(self):
        raise NotImplementedError
