"""BBOB problems via IOHexperimenter (ioh). Instances are any positive integer.

Protocol: TEST_INSTANCES are the standard BBOB instances 1-15 (never used for
training or tuning). Training/tuning draws from TRAIN_INSTANCES.
"""
import ioh
import numpy as np

TEST_INSTANCES = list(range(1, 16))
TRAIN_INSTANCES = list(range(1001, 2001))

FUNCTION_NAMES = {
    1: "Sphere", 2: "Ellipsoid", 3: "Rastrigin", 4: "BuecheRastrigin", 5: "LinearSlope",
    6: "AttractiveSector", 7: "StepEllipsoid", 8: "Rosenbrock", 9: "RosenbrockRotated",
    10: "EllipsoidRotated", 11: "Discus", 12: "BentCigar", 13: "SharpRidge",
    14: "DifferentPowers", 15: "RastriginRotated", 16: "Weierstrass", 17: "Schaffers10",
    18: "Schaffers1000", 19: "GriewankRosenbrock", 20: "Schwefel", 21: "Gallagher101",
    22: "Gallagher21", 23: "Katsuura", 24: "LunacekBiRastrigin",
}

TARGET = 1e-8  # precision at which a run counts as solved (BBOB convention)


class Problem:
    def __init__(self, fid, iid, dim):
        self._p = ioh.get_problem(int(fid), int(iid), int(dim), ioh.ProblemClass.BBOB)
        self.fid, self.iid, self.dim = int(fid), int(iid), int(dim)
        self.lb = np.asarray(self._p.bounds.lb, dtype=float)
        self.ub = np.asarray(self._p.bounds.ub, dtype=float)
        self.fopt = float(self._p.optimum.y)

    def __call__(self, X):
        return np.asarray(self._p(np.asarray(X)), dtype=float)

    def error(self, f):
        return max(f - self.fopt, 0.0)
