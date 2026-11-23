"""TensorFlow PPO, complete episodes, CPU-parallel environments.

The clipped objective, gamma=1, GAE, value MSE and pre-squash entropy proxy
match the original learner. Checkpoints are single atomic, pickle-free NPZ
archives containing Keras weights, Adam slots and all continuation state.
"""
from __future__ import annotations

import json
import os
import tempfile
from dataclasses import dataclass, asdict
from pathlib import Path

import numpy as np
from uescmaes_rl.policy_net import ActorCritic, NetConfig, set_cpu_threads, tf


@dataclass
class PPOConfig:
    episodes_per_update: int = 16
    epochs: int = 4
    minibatch_size: int = 256
    lr: float = 3e-4
    clip: float = 0.2
    value_coef: float = 0.5
    entropy_coef: float = 0.01
    max_grad_norm: float = 0.5
    gamma: float = 1.0
    gae_lambda: float = 0.95
    target_kl: float | None = 0.03
    normalise_advantage: bool = True
    seed: int = 0
    # Advantages are standardised over the whole batch.  The field is kept so
    # that checkpoints written by the upstream package load unchanged; this copy
    # accepts only "batch".
    adv_norm: str = "batch"
    adv_scale_decay: float = 0.9


def compute_gae(rewards, values, gamma, lam):
    """GAE over a complete episode, with zero terminal bootstrap."""
    adv = np.zeros(len(rewards), dtype=np.float64)
    last = 0.0
    for t in reversed(range(len(rewards))):
        next_v = values[t + 1] if t + 1 < len(rewards) else 0.0
        delta = rewards[t] + gamma * next_v - values[t]
        last = delta + gamma * lam * last
        adv[t] = last
    return adv, adv + np.asarray(values, dtype=np.float64)


class PPOTrainer:
    def __init__(self, obs_dim, n_continuous, logit_sizes=(),
                 cfg: PPOConfig | None = None, net_cfg: NetConfig | None = None):
        set_cpu_threads(1)
        self.cfg = cfg or PPOConfig()
        self.rng = np.random.default_rng(self.cfg.seed)
        self.net = ActorCritic(obs_dim, n_continuous, logit_sizes, net_cfg, seed=self.cfg.seed)
        self.opt = tf.keras.optimizers.Adam(learning_rate=self.cfg.lr, epsilon=1e-5)
        self.opt.build(self.net.trainable_variables)
        # A VARIABLE, not the Python float: the minibatch step is a traced
        # tf.function, which would freeze a float at its first trace and ignore
        # an exploration schedule (Stage 2d).  Same value, same arithmetic, so a
        # constant schedule is bit-identical to the float it replaces.
        self.entropy_coef = tf.Variable(float(self.cfg.entropy_coef), trainable=False,
                                        dtype=tf.float32, name="entropy_coef")
        # Fix the batch dimension as dynamic from the first trace. Otherwise
        # fresh and resumed runs may trace different specialized shapes and
        # use slightly different reduction arithmetic on their first update.
        self._minibatch = tf.function(self._minibatch, autograph=False, input_signature=[
            tf.TensorSpec((None, obs_dim), tf.float32),
            tf.TensorSpec((None, n_continuous), tf.float32),
            tf.TensorSpec((None, len(logit_sizes)), tf.int64),
            *[tf.TensorSpec((None,), tf.float32) for _ in range(3)]])
        # 2026-11-19 (campaign 3, in-run knobs): the masked minibatch, used only when the
        # episodes carry per-decision action masks (in-run checkpoints).
        n_mask = n_continuous + len(logit_sizes)
        self._minibatch_masked = tf.function(self._minibatch_masked_py, autograph=False,
                                             input_signature=[
            tf.TensorSpec((None, obs_dim), tf.float32),
            tf.TensorSpec((None, n_continuous), tf.float32),
            tf.TensorSpec((None, len(logit_sizes)), tf.int64),
            *[tf.TensorSpec((None,), tf.float32) for _ in range(3)],
            tf.TensorSpec((None, n_mask), tf.float32)])
        if self.cfg.adv_norm != "batch":
            raise ValueError(f"adv_norm must be 'batch' in this copy, got {self.cfg.adv_norm!r}")
        self.adv_scale = {}          # always empty here; kept for the checkpoint format
        self.updates = 0
        self.episodes_seen = 0
        self.history = []
        self.collector_state = None
        self.run_config = None

    def _minibatch(self, obs, u, cats, old, adv, ret):
        with tf.GradientTape() as tape:
            lp, ent, v = self.net.evaluate(obs, u, cats)
            log_ratio = lp - old
            ratio = tf.exp(log_ratio)
            pg = -tf.reduce_mean(tf.minimum(ratio * adv,
                tf.clip_by_value(ratio, 1 - self.cfg.clip, 1 + self.cfg.clip) * adv))
            vl = tf.reduce_mean(tf.square(v - ret))
            ent_m = tf.reduce_mean(ent)
            loss = pg + self.cfg.value_coef * vl - self.entropy_coef * ent_m
        grads = tape.gradient(loss, self.net.trainable_variables)
        pairs = [(g, w) for g, w in zip(grads, self.net.trainable_variables) if g is not None]
        tf.debugging.assert_all_finite(loss, "non-finite PPO loss")
        for g, _ in pairs:
            tf.debugging.assert_all_finite(g, "non-finite PPO gradient")
        clipped_grads, _ = tf.clip_by_global_norm([g for g, _ in pairs], self.cfg.max_grad_norm)
        self.opt.apply_gradients(zip(clipped_grads, [w for _, w in pairs]))
        kl = tf.reduce_mean(tf.maximum(tf.math.expm1(log_ratio) - log_ratio, 0.0))
        clipped = tf.reduce_mean(tf.cast(tf.abs(ratio - 1) > self.cfg.clip, tf.float32))
        return pg, vl, ent_m, kl, clipped

    def _minibatch_masked_py(self, obs, u, cats, old, adv, ret, mask):
        with tf.GradientTape() as tape:
            lp, ent, v = self.net.evaluate_masked(obs, u, cats, mask)
            log_ratio = lp - old
            ratio = tf.exp(log_ratio)
            pg = -tf.reduce_mean(tf.minimum(ratio * adv,
                tf.clip_by_value(ratio, 1 - self.cfg.clip, 1 + self.cfg.clip) * adv))
            vl = tf.reduce_mean(tf.square(v - ret))
            ent_m = tf.reduce_mean(ent)
            loss = pg + self.cfg.value_coef * vl - self.entropy_coef * ent_m
        grads = tape.gradient(loss, self.net.trainable_variables)
        pairs = [(g, w) for g, w in zip(grads, self.net.trainable_variables) if g is not None]
        tf.debugging.assert_all_finite(loss, "non-finite PPO loss")
        for g, _ in pairs:
            tf.debugging.assert_all_finite(g, "non-finite PPO gradient")
        clipped_grads, _ = tf.clip_by_global_norm([g for g, _ in pairs], self.cfg.max_grad_norm)
        self.opt.apply_gradients(zip(clipped_grads, [w for _, w in pairs]))
        kl = tf.reduce_mean(tf.maximum(tf.math.expm1(log_ratio) - log_ratio, 0.0))
        clipped = tf.reduce_mean(tf.cast(tf.abs(ratio - 1) > self.cfg.clip, tf.float32))
        return pg, vl, ent_m, kl, clipped

    def _normalise(self, adv):
        if self.cfg.normalise_advantage and adv.size > 1:
            # PyTorch's original std() used the sample standard deviation.
            return (adv - adv.mean()) / (adv.std(ddof=1) + 1e-8)
        return adv

    def set_exploration(self, entropy_coef=None, log_std_cap=None):
        """Exploration schedule hook (Stage 2d): set the entropy coefficient and
        project the continuous noise widths onto log_std <= cap.  Called before
        each collection, so it is a pure function of the update number and a
        resumed run re-applies exactly what the uninterrupted run did."""
        if entropy_coef is not None:
            self.entropy_coef.assign(float(entropy_coef))
        if log_std_cap is not None and self.net.n_continuous:
            self.net.log_std.assign(tf.minimum(self.net.log_std, float(log_std_cap)))

    def update(self, episodes):
        """One PPO update on a batch of complete episodes."""
        if not episodes or any(len(ep["reward"]) == 0 for ep in episodes):
            raise ValueError("PPO needs non-empty, complete episodes")
        obs, u, cats, old, adv, ret = [], [], [], [], [], []
        for ep in episodes:
            a, r = compute_gae(ep["reward"], ep["value"], self.cfg.gamma, self.cfg.gae_lambda)
            obs.append(np.asarray(ep["obs"], np.float32))
            u.append(np.asarray(ep["u"], np.float32))
            cats.append(np.asarray(ep["cats"], np.int64).reshape(len(a), len(self.net.logit_sizes)))
            old.append(np.asarray(ep["logp"], np.float32))
            adv.append(a.astype(np.float32))
            ret.append(r.astype(np.float32))
        obs, u, cats, old, adv, ret = map(np.concatenate, (obs, u, cats, old, adv, ret))
        masked = all("mask" in ep for ep in episodes)
        if masked:
            mask = np.concatenate([np.asarray(ep["mask"], np.float32) for ep in episodes])
        adv = self._normalise(adv)
        idx = np.arange(len(obs))
        keys = ("policy_loss", "value_loss", "entropy", "approx_kl", "clip_frac")
        stats = dict.fromkeys(keys, 0.0)
        stats["n_minibatch"] = 0
        stopped = False
        for _ in range(self.cfg.epochs):
            self.rng.shuffle(idx)
            for start in range(0, len(idx), self.cfg.minibatch_size):
                b = idx[start:start + self.cfg.minibatch_size]
                if len(b) < 2:
                    continue
                values = (self._minibatch_masked(obs[b], u[b], cats[b], old[b], adv[b], ret[b],
                                                 mask[b]) if masked else
                          self._minibatch(obs[b], u[b], cats[b], old[b], adv[b], ret[b]))
                for k, v in zip(keys, values):
                    stats[k] += float(v.numpy())
                stats["n_minibatch"] += 1
                if self.cfg.target_kl is not None and float(values[3]) > 1.5 * self.cfg.target_kl:
                    stopped = True
                    break
            if stopped:
                break
        for k in keys:
            stats[k] /= max(1, stats["n_minibatch"])
        stats.update(stopped_early=stopped, transitions=len(obs))
        self.updates += 1
        self.episodes_seen += len(episodes)
        return stats

    def save(self, path, collector=None, run_config=None):
        """Atomically replace one archive after fsync; keep the old file on failure."""
        if collector is not None:
            self.collector_state = collector.state_dict()
        if run_config is not None:
            self.run_config = run_config
        weights = self.net.get_weights()
        opt = [v.numpy() for v in self.opt.variables]
        meta = dict(format="uescmaes-tensorflow-v1", tensorflow_version=tf.__version__,
                    keras_version=tf.keras.version(), numpy_version=np.__version__,
                    cfg=asdict(self.cfg), arch=self.net.architecture(),
                    updates=self.updates, episodes_seen=self.episodes_seen, history=self.history,
                    rng=self.rng.bit_generator.state, collector=self.collector_state,
                    run_config=self.run_config, n_weights=len(weights), n_optimizer=len(opt))
        if self.adv_scale:
            meta["adv_scale"] = self.adv_scale
        arrays = {f"net_{i}": a for i, a in enumerate(weights)}
        arrays.update({f"opt_{i}": a for i, a in enumerate(opt)})
        arrays["metadata"] = np.array(json.dumps(meta))
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
        try:
            with os.fdopen(fd, "wb") as f:
                np.savez_compressed(f, **arrays)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, path)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)

    @classmethod
    def load(cls, path):
        if Path(path).suffix in (".pt", ".pth"):
            raise ValueError("Legacy PyTorch checkpoints cannot be resumed in TensorFlow; start a new run")
        with np.load(path, allow_pickle=False) as blob:
            meta = json.loads(str(blob["metadata"]))
            if meta.get("format") != "uescmaes-tensorflow-v1":
                raise ValueError("Unsupported TensorFlow checkpoint format")
            a = meta["arch"]
            t = cls(a["obs_dim"], a["n_continuous"], a["logit_sizes"],
                    PPOConfig(**meta["cfg"]), NetConfig(**a["cfg"]))
            t.net.set_weights([blob[f"net_{i}"] for i in range(meta["n_weights"])])
            if len(t.opt.variables) != meta["n_optimizer"]:
                raise ValueError("Optimizer layout differs; use the checkpoint's TensorFlow/Keras versions")
            for i, v in enumerate(t.opt.variables):
                v.assign(blob[f"opt_{i}"])
            t.rng.bit_generator.state = meta["rng"]
        t.updates = meta["updates"]
        t.episodes_seen = meta["episodes_seen"]
        t.history = meta["history"]
        t.collector_state = meta["collector"]
        t.run_config = meta["run_config"]
        t.adv_scale = dict(meta.get("adv_scale", {}))
        return t
