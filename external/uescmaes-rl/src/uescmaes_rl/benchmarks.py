"""A small vectorised benchmark set for local verification only.

NOT the campaign benchmark.  Phase B uses BBOB via `ioh` plus CEC'13 from a
real implementation, with `cocoex` for the published-algorithm archive; those
are unavailable in this sandbox (no PyPI access), so these hand-written
functions exist purely to verify the kernel's behaviour.

Every function is shifted so its optimum is NOT at the box centre -- otherwise
the first-iteration radial bias would flatter the algorithm rather than being
measurable, which is exactly the effect knob U15 exists to probe.  Rotated
variants exist because the orthogonalisation defect is a rotation-invariance
defect and only shows up when the coordinate system is not privileged.
"""

from __future__ import annotations

import numpy as np


def _rotation(d: int, seed: int) -> np.ndarray:
    """A random orthonormal matrix (QR of a Gaussian, sign-fixed for determinism)."""
    rng = np.random.default_rng(seed)
    q, r = np.linalg.qr(rng.normal(size=(d, d)))
    return q * np.sign(np.diag(r))


class Problem:
    def __init__(self, name, d, bound, shift, rotation=None):
        self.name = name
        self.d = d
        self.bound = bound
        self.shift = shift
        self.rotation = rotation
        self.optimum = 0.0

    def _z(self, X):
        Z = np.atleast_2d(X) - self.shift
        if self.rotation is not None:
            Z = Z @ self.rotation.T
        return Z

    def __call__(self, X):
        raise NotImplementedError


class Sphere(Problem):
    def __call__(self, X):
        Z = self._z(X)
        return np.sum(Z * Z, axis=1)


class Ellipsoid(Problem):
    """Condition number 1e6, the standard ill-conditioned probe."""

    def __call__(self, X):
        Z = self._z(X)
        d = Z.shape[1]
        w = 10.0 ** (6.0 * np.arange(d) / max(1, d - 1))
        return np.sum(w * Z * Z, axis=1)


class Rastrigin(Problem):
    def __call__(self, X):
        Z = self._z(X)
        return np.sum(Z * Z - 10.0 * np.cos(2.0 * np.pi * Z) + 10.0, axis=1)


class Rosenbrock(Problem):
    def __call__(self, X):
        Z = self._z(X)
        a = Z[:, :-1]
        b = Z[:, 1:]
        return np.sum(100.0 * (b - a * a) ** 2 + (a - 1.0) ** 2, axis=1)


def make_suite(d: int = 30, bound: float = 100.0, seed: int = 7):
    """Four probes chosen to match what the separate UES analysis measured."""
    rng = np.random.default_rng(seed)
    shift = rng.uniform(-0.6 * bound, 0.6 * bound, size=d)
    rot = _rotation(d, seed + 1)
    return [
        Sphere("shifted_sphere", d, bound, shift),
        Rastrigin("shifted_rastrigin", d, bound, shift),
        Rastrigin("rotated_rastrigin", d, bound, shift, rotation=rot),
        Ellipsoid("ellipsoid", d, bound, shift, rotation=rot),
    ]

