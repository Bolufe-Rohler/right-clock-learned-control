"""CPU TensorFlow/Keras actor-critic with mixed continuous/categorical actions.

Two 128-unit trunks, orthogonal initialization and the pre-squash entropy
proxy preserve the original PPO design. Sampling accepts an explicit stateless
seed so episode trajectories do not depend on the worker that executes them.
"""
from __future__ import annotations

import math
import os
from dataclasses import dataclass, asdict

# Configure before TensorFlow/BLAS initialization, including in spawned workers.
os.environ.setdefault("CUDA_VISIBLE_DEVICES", "")
os.environ.setdefault("TF_NUM_INTRAOP_THREADS", "1")
os.environ.setdefault("TF_NUM_INTEROP_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("TF_ENABLE_ONEDNN_OPTS", "0")

import numpy as np
import tensorflow as tf


def set_cpu_threads(n: int = 1) -> None:
    """Idempotent CPU configuration; call before creating any tensors."""
    n = int(n)
    if n < 1:
        raise ValueError("thread count must be positive")
    try:
        tf.config.set_visible_devices([], "GPU")
        tf.config.threading.set_intra_op_parallelism_threads(n)
        tf.config.threading.set_inter_op_parallelism_threads(1)
    except RuntimeError:
        # TF cannot change configuration once initialized. Never silently
        # accept a different configuration requested by an embedding program.
        if (tf.config.get_visible_devices("GPU") or
                tf.config.threading.get_intra_op_parallelism_threads() != n or
                tf.config.threading.get_inter_op_parallelism_threads() != 1):
            raise RuntimeError("Configure TensorFlow CPU threads before initialization")


set_cpu_threads()
tf.config.experimental.enable_op_determinism()


@dataclass
class NetConfig:
    width: int = 128
    depth: int = 2
    activation: str = "tanh"
    log_std_init: float = -0.5
    log_std_bounds: tuple = (-5.0, 1.0)
    # Pre-tanh mean the continuous heads start from.  None = zeros, i.e. every
    # knob at the middle of its range (the original behaviour).  train.py
    # `--init ref` sets atanh(encode(REF)) so the untrained policy is REF plus
    # exploration noise -- learning is then movement away from REF, toward
    # targets Stage 1 has already measured.
    mu_bias_init: tuple | None = None
    # One bias vector per categorical head (same order as logit_sizes); None =
    # zeros, i.e. uniform.  `--init ref` puts REF's choice at p = 0.8.
    cat_bias_init: tuple | None = None


class ActorCritic(tf.keras.Model):
    def __init__(self, obs_dim: int, n_continuous: int, logit_sizes=(),
                 cfg: NetConfig | None = None, seed: int = 0):
        super().__init__(name="actor_critic")
        self.cfg = cfg or NetConfig()
        if self.cfg.depth < 1 or self.cfg.width < 1:
            raise ValueError("network width and depth must be positive")
        if self.cfg.activation not in ("tanh", "relu", "elu"):
            raise ValueError("unsupported activation")
        self.obs_dim = int(obs_dim)
        self.n_continuous = int(n_continuous)
        self.logit_sizes = tuple(int(n) for n in logit_sizes)
        self.seed = int(seed)
        layer_seed = self.seed

        def dense(size, gain, activation=None):
            nonlocal layer_seed
            layer_seed += 1
            return tf.keras.layers.Dense(
                size, activation=activation, bias_initializer="zeros",
                kernel_initializer=tf.keras.initializers.Orthogonal(gain, seed=layer_seed))

        def trunk():
            return tf.keras.Sequential([
                tf.keras.layers.Input(shape=(self.obs_dim,)),
                *[dense(self.cfg.width, math.sqrt(2), self.cfg.activation)
                  for _ in range(self.cfg.depth)]])

        self.trunk = trunk()
        self.value_trunk = trunk()
        self.mu = dense(self.n_continuous, 0.01) if self.n_continuous else None
        self.log_std = self.add_weight(
            name="log_std", shape=(self.n_continuous,),
            initializer=tf.keras.initializers.Constant(self.cfg.log_std_init))
        self.cat_heads = [dense(n, 0.01) for n in self.logit_sizes]
        self.value = dense(1, 1.0)
        self(tf.zeros((1, self.obs_dim), tf.float32))  # materialize weights/slots
        if self.cfg.mu_bias_init is not None:
            b = np.asarray(self.cfg.mu_bias_init, dtype=np.float32).reshape(-1)
            if self.mu is None or b.size != self.n_continuous:
                raise ValueError(f"mu_bias_init has {b.size} values for "
                                 f"{self.n_continuous} continuous heads")
            # The head's kernel has gain 0.01, so the initial mean is this bias
            # to within ~1e-2 for any observation.
            self.mu.bias.assign(b)
        if self.cfg.cat_bias_init is not None:
            if len(self.cfg.cat_bias_init) != len(self.cat_heads):
                raise ValueError(f"cat_bias_init has {len(self.cfg.cat_bias_init)} heads for "
                                 f"{len(self.cat_heads)} categorical heads")
            for head, cb, n in zip(self.cat_heads, self.cfg.cat_bias_init, self.logit_sizes):
                cb = np.asarray(cb, dtype=np.float32).reshape(-1)
                if cb.size != n:
                    raise ValueError(f"categorical bias of size {cb.size} for a {n}-way head")
                head.bias.assign(cb)

    def architecture(self):
        return dict(obs_dim=self.obs_dim, n_continuous=self.n_continuous,
                    logit_sizes=list(self.logit_sizes), cfg=asdict(self.cfg), seed=self.seed)

    @classmethod
    def from_architecture(cls, arch):
        args = dict(arch)
        args["cfg"] = NetConfig(**args["cfg"])
        return cls(**args)

    def call(self, obs, training=False):
        obs = tf.convert_to_tensor(obs, tf.float32)
        h = self.trunk(obs, training=training)
        mu = self.mu(h) if self.mu is not None else tf.zeros((tf.shape(obs)[0], 0))
        lo, hi = self.cfg.log_std_bounds
        log_std = tf.broadcast_to(tf.clip_by_value(self.log_std, lo, hi), tf.shape(mu))
        logits = [head(h) for head in self.cat_heads]
        v = tf.squeeze(self.value(self.value_trunk(obs, training=training)), -1)
        return mu, log_std, logits, v

    def act(self, obs, deterministic=False, seed=None):
        """Return (tanh(u), categorical indices, logp, value, u).

        Stochastic calls require a two-integer seed. The collector derives it
        from episode seed and decision index; no process-global RNG is used.
        """
        mu, log_std, logits, v = self(obs, training=False)
        if deterministic:
            u = mu
        else:
            if seed is None:
                raise ValueError("stochastic actions require an explicit seed")
            seeds = tf.random.experimental.stateless_split(seed, len(logits) + 1)
            u = mu + tf.random.stateless_normal(tf.shape(mu), seeds[0]) * tf.exp(log_std)
        z = tf.tanh(u)
        logp = self._logp_continuous(mu, log_std, u)
        cats = []
        for i, lg in enumerate(logits):
            c = (tf.argmax(lg, axis=-1, output_type=tf.int64) if deterministic else
                 tf.squeeze(tf.random.stateless_categorical(lg, 1, seeds[i + 1]), -1))
            cats.append(c)
            logp -= tf.nn.sparse_softmax_cross_entropy_with_logits(labels=c, logits=lg)
        return z, cats, logp, v, u

    def evaluate(self, obs, u, cats):
        mu, log_std, logits, v = self(obs, training=True)
        logp = self._logp_continuous(mu, log_std, u)
        ent = self._entropy_continuous(log_std)
        for i, lg in enumerate(logits):
            logp -= tf.nn.sparse_softmax_cross_entropy_with_logits(labels=cats[:, i], logits=lg)
            log_probs = tf.nn.log_softmax(lg)
            ent -= tf.reduce_sum(tf.exp(log_probs) * log_probs, axis=-1)
        return logp, ent, v

    # ---- 2026-11-19 (campaign 3, in-run knobs): per-decision action masks.  At an in-run
    # checkpoint only the in-run dimensions act, so only they enter the log-probability and
    # the entropy.  mask = [B, n_continuous + n_heads] of 0/1.  Unused by every other path.
    def act_masked(self, obs, mask, deterministic=False, seed=None):
        mu, log_std, logits, v = self(obs, training=False)
        if deterministic:
            u = mu
        else:
            if seed is None:
                raise ValueError("stochastic actions require an explicit seed")
            seeds = tf.random.experimental.stateless_split(seed, len(logits) + 1)
            u = mu + tf.random.stateless_normal(tf.shape(mu), seeds[0]) * tf.exp(log_std)
        z = tf.tanh(u)
        mask = tf.convert_to_tensor(mask, tf.float32)
        n = self.n_continuous
        logp = self._logp_continuous_masked(mu, log_std, u, mask[:, :n])
        cats = []
        for i, lg in enumerate(logits):
            c = (tf.argmax(lg, axis=-1, output_type=tf.int64) if deterministic else
                 tf.squeeze(tf.random.stateless_categorical(lg, 1, seeds[i + 1]), -1))
            cats.append(c)
            logp -= mask[:, n + i] * tf.nn.sparse_softmax_cross_entropy_with_logits(
                labels=c, logits=lg)
        return z, cats, logp, v, u

    def evaluate_masked(self, obs, u, cats, mask):
        mu, log_std, logits, v = self(obs, training=True)
        n = self.n_continuous
        logp = self._logp_continuous_masked(mu, log_std, u, mask[:, :n])
        ent = tf.reduce_sum(mask[:, :n] * (log_std + 0.5 * math.log(2 * math.pi * math.e)),
                            axis=-1)
        for i, lg in enumerate(logits):
            logp -= mask[:, n + i] * tf.nn.sparse_softmax_cross_entropy_with_logits(
                labels=cats[:, i], logits=lg)
            log_probs = tf.nn.log_softmax(lg)
            ent -= mask[:, n + i] * tf.reduce_sum(tf.exp(log_probs) * log_probs, axis=-1)
        return logp, ent, v

    @staticmethod
    def _logp_continuous_masked(mu, log_std, u, m):
        gauss = -0.5 * ((u - mu) ** 2 / tf.exp(2 * log_std)
                        + 2 * log_std + math.log(2 * math.pi))
        jac = 2 * (math.log(2) - u - tf.nn.softplus(-2 * u))
        return tf.reduce_sum(m * (gauss - jac), axis=-1)

    @staticmethod
    def _logp_continuous(mu, log_std, u):
        # Correct transformed density. In a PPO ratio evaluated at the SAME
        # stored u, this fixed tanh Jacobian cancels between old and new policies.
        gauss = -0.5 * ((u - mu) ** 2 / tf.exp(2 * log_std)
                        + 2 * log_std + math.log(2 * math.pi))
        jac = 2 * (math.log(2) - u - tf.nn.softplus(-2 * u))
        return tf.reduce_sum(gauss - jac, axis=-1)

    @staticmethod
    def _entropy_continuous(log_std):
        # Deliberately retain the original PRE-squash entropy proxy.
        return tf.reduce_sum(log_std + 0.5 * math.log(2 * math.pi * math.e), axis=-1)
