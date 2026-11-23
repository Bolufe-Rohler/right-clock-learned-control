"""Synthetic ablation functions (suite "synth", fid 2001+), added 2026-11-06.

Purpose (agreed with Antonio 2026-11-04): explain *why* the same nominal function behaves
differently across suites. UES-CMA-ES + PPO solves CEC'13 F11 (separable Rastrigin) but not
BBOB f3; every CMA-type default fails f3/f4 while DE solves them. BBOB f3 is

    f3(x) = 10 (D - sum cos(2 pi z_i)) + |z|^2 + f_opt,   z = Lambda^10 T_asy^0.2( T_osz(x - x_opt) )

(Hansen et al., BBOB function definitions, 2009). The ladder strips the transforms:

    2001  RastPlain   z = x - x_opt                              (plain shifted separable Rastrigin)
    2002  RastCond    z = Lambda^10 (x - x_opt)                  (+ conditioning only)
    2003  RastOszAsy  z = T_asy^0.2( T_osz(x - x_opt) )          (+ oscillation/asymmetry only)
    (BBOB f3 = both; `bbob_f3` below reimplements it and selftest_synth checks it against ioh,
     so the ladder differs from f3 only by the stripped transforms.)

Extension 2026-11-08 (two cross-suite questions):

  (a) CEC'13 F11 vs BBOB f3. The CEC'13 C lineage (and opfunu 1.0.4's F112013, checked in the cloud)
      applies T_osz only to the FIRST and LAST coordinate; BBOB applies it to all coordinates.
      Otherwise F11 = Lambda^10 T_asy^0.2(T_osz(.)) at the same scale (x * 5.12/100 on [-100,100]).
    2004  RastCEC13   z = Lambda^10 T_asy^0.2( T_osz_ends(x - x_opt) )   (f3 with CEC'13's T_osz rule)

  (b) BBOB f15 vs CEC'22 F4 (rotated Rastrigin; bipop/sched3 solves 97 % of f15 but 33 % of F4).
      BBOB f15: z = R Lambda^10 Q T_asy^0.2( T_osz( R (x - x_opt) ) ).
    2005  RastRot      z = R (x - x_opt)                        (plain rotated: CEC'22 F4's structure)
    2006  RastRotCond  z = R Lambda^10 Q (x - x_opt)             (f15 without T_osz / T_asy)
    2007  RastRotFull  full f15 structure, own random rotations  (control: should behave like f15)
    R, Q: Haar-random orthogonal matrices drawn from the instance id (not ioh's BBOB generator, so
    2007 is f15 "in distribution", not instance-for-instance).

2001-2003 are unchanged (same random stream; the new functions draw R, Q after x_opt).

All functions: box [-5, 5]^D, x_opt ~ U[-4, 4]^D drawn from the instance id (same range as BBOB),
f_opt = 0 (error = f). Protocol = BBOB's: test instances 1-15 x 4 runs (seed 100000*iid + r),
tune/train instances 1001-2000. Cells "<algo>_synth_fNN_d20". Not part of the BBOB or CEC tables.
"""
import numpy as np

SYNTH_BASE = 2000
NAMES = {1: "RastPlain", 2: "RastCond", 3: "RastOszAsy", 4: "RastCEC13", 5: "RastRot",
         6: "RastRotCond", 7: "RastRotFull"}
TRANSFORMS = {1: (False, False), 2: (False, True), 3: (True, False)}  # (osz+asy, Lambda^10)
N_FUNCTIONS = len(NAMES)
TEST_INSTANCES = list(range(1, 16))
TRAIN_INSTANCES = list(range(1001, 2001))


def t_osz(x):
    xh = np.where(x != 0, np.log(np.abs(np.where(x != 0, x, 1.0))), 0.0)
    c1 = np.where(x > 0, 10.0, 5.5)
    c2 = np.where(x > 0, 7.9, 3.1)
    return np.sign(x) * np.exp(xh + 0.049 * (np.sin(c1 * xh) + np.sin(c2 * xh)))


def t_asy(x, beta):
    d = x.shape[-1]
    e = np.arange(d) / max(d - 1, 1)
    pos = x > 0
    xp = np.where(pos, x, 0.0)
    return np.where(pos, xp ** (1.0 + beta * e * np.sqrt(xp)), x)


def t_osz_ends(x):
    """CEC'13/'14 C-code rule (oszfunc: `if (i==0 || i==nx-1)`): T_osz on the first and last
    coordinate only; opfunu 1.0.4 tosz_func does the same."""
    y = np.array(x, dtype=float, copy=True)
    y[..., 0] = t_osz(y[..., 0])
    y[..., -1] = t_osz(y[..., -1])
    return y


def haar_orthogonal(rng, d):
    a = rng.standard_normal((d, d))
    q, r = np.linalg.qr(a)
    return q * np.sign(np.diag(r))


def lam(alpha, d):
    return alpha ** (0.5 * np.arange(d) / max(d - 1, 1))


def rastrigin(z):
    d = z.shape[-1]
    return 10.0 * (d - np.sum(np.cos(2 * np.pi * z), axis=-1)) + np.sum(z * z, axis=-1)


def transform(x, xopt, oszasy, cond):
    z = x - xopt
    if oszasy:
        z = t_asy(t_osz(z), 0.2)
    if cond:
        z = z * lam(10.0, z.shape[-1])
    return z


def bbob_f3(x, xopt, fopt):
    """Reimplementation of BBOB f3 (both transforms) for the check against ioh."""
    return rastrigin(transform(np.atleast_2d(x), xopt, True, True)) + fopt


class SynthFunction:
    def __init__(self, lfid, iid, dim):
        self.lfid, self.iid, self.dim = int(lfid), int(iid), int(dim)
        rng = np.random.default_rng([3003, self.lfid, self.iid, self.dim])
        self.xopt = rng.uniform(-4.0, 4.0, self.dim)
        if self.lfid not in NAMES:
            raise ValueError(f"unknown synth function {self.lfid}")
        if self.lfid in TRANSFORMS:
            self.oszasy, self.cond = TRANSFORMS[self.lfid]
        if self.lfid >= 5:
            self.R = haar_orthogonal(rng, self.dim)
            self.Q = haar_orthogonal(rng, self.dim)
        self.L = lam(10.0, self.dim)

    def z(self, x):
        y = x - self.xopt
        if self.lfid in TRANSFORMS:
            return transform(x, self.xopt, self.oszasy, self.cond)
        if self.lfid == 4:
            return t_asy(t_osz_ends(y), 0.2) * self.L
        if self.lfid == 5:
            return y @ self.R.T
        if self.lfid == 6:
            return ((y @ self.Q.T) * self.L) @ self.R.T
        # 7: BBOB f15 structure
        u = t_asy(t_osz(y @ self.R.T), 0.2)
        return ((u @ self.Q.T) * self.L) @ self.R.T

    def __call__(self, X):
        x = np.atleast_2d(np.asarray(X, dtype=float))
        return rastrigin(self.z(x))
