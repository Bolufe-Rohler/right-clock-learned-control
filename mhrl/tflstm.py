"""TensorFlow recurrent (LSTM) PPO arm for the mhrl engines (lshade, jso, bipop, bipopa), 2026-11-16.

Why: the 11-02 plan (Antonio's ruling: all RL in TF, "a TF LSTM policy is added as a variant for all
algorithms") and the data of 11-14/11-16: the PyTorch RecurrentPPO arm (ppo_res_v1, LSTM 64) is far
ahead of the TF MLP arm on bipopa f23 (52 % vs 13 % solved) even after the TF optimiser budget was
matched (ppo_res_e10_tf), so memory, not optimisation, is the open explanation there.

What is shared with mhrl/tfppo.py (so the only difference to ppo_res_e10_tf is the policy's memory):
  * the episode, observation, residual action (clip(base + scale * tanh(u))), reward ("score") and
    the stateless sampling seeds (run seed, decision index);
  * Antonio's PPO math, reused from the vendored uescmaes_rl code (unmodified): the tanh-squashed
    Gaussian log-density and pre-squash entropy proxy (policy_net.ActorCritic static methods),
    compute_gae (gamma = 1, lambda 0.95), clipped objective 0.2, value coef 0.5, grad-norm 0.5,
    Adam 3e-4 eps 1e-5, target-KL early stop 0.03, batch advantage standardisation (ddof 1),
    PPOConfig for all of these.
Different (because the policy is recurrent): minibatches are whole episodes (BPTT over the complete
episode, <= 50 decisions, zero initial state, padded + masked), "minibatch_episodes" (8) per step.
Network (mirrors SB3 RecurrentPPO's MlpLstmPolicy used by ppo_res_v1): separate actor and critic
LSTMs (hidden 64), each followed by an MLP 2 x 64 tanh; orthogonal init as policy_net; state-
independent log_std (init -1.0).

Job: kind "train_tf" with params "policy": "lstm" (label must end in "_tf"; e.g. ppo_res_lstm_tf),
lstm_units (64), width (64), depth (2), minibatch_episodes (8), and the train_tf params of tfppo.py.
Checkpoint models/<cell>/<variant>/checkpoint.npz, format "mhrl-tflstm-v1" (atomic, resumable);
config.json carries "policy": "lstm" so jobs.resolve_controller routes evals here ("tflstm").
"""
import csv
import json
import math
import os
import tempfile
import time
from dataclasses import asdict
from pathlib import Path

import numpy as np

from .config import cell_dir, model_dir, settings
from .env import BUDGET_FACTOR, N_INTERVALS, Episode
from .evaluate import run_score
from .suites import train_instances

FORMAT = "mhrl-tflstm-v1"
_NETS = {}


def _ensure_ues_path():
    from .ues_bridge import _ensure_path
    _ensure_path()


def _tf():
    _ensure_ues_path()
    # importing policy_net configures TF threads/determinism exactly as the MLP arms do
    from uescmaes_rl.policy_net import ActorCritic, tf
    return tf, ActorCritic


def build_net(arch):
    tf, AC = _tf()

    class LSTMActorCritic(tf.keras.Model):
        def __init__(self, obs_dim, n_continuous, lstm_units=64, width=64, depth=2,
                     log_std_init=-1.0, log_std_bounds=(-5.0, 1.0), seed=0):
            super().__init__(name="lstm_actor_critic")
            self.obs_dim, self.n_continuous = int(obs_dim), int(n_continuous)
            self.lstm_units, self.width, self.depth = int(lstm_units), int(width), int(depth)
            self.log_std_bounds = tuple(log_std_bounds)
            self.seed_ = int(seed)
            s = [self.seed_]

            def nxt():
                s[0] += 1
                return s[0]

            def dense(n, gain, act=None):
                return tf.keras.layers.Dense(
                    n, activation=act, bias_initializer="zeros",
                    kernel_initializer=tf.keras.initializers.Orthogonal(gain, seed=nxt()))

            def cell():
                return tf.keras.layers.LSTMCell(
                    self.lstm_units,
                    kernel_initializer=tf.keras.initializers.GlorotUniform(seed=nxt()),
                    recurrent_initializer=tf.keras.initializers.Orthogonal(1.0, seed=nxt()))

            self.pi_cell, self.vf_cell = cell(), cell()
            self.pi_rnn = tf.keras.layers.RNN(self.pi_cell, return_sequences=True)
            self.vf_rnn = tf.keras.layers.RNN(self.vf_cell, return_sequences=True)
            self.pi_mlp = [dense(self.width, math.sqrt(2), "tanh") for _ in range(self.depth)]
            self.vf_mlp = [dense(self.width, math.sqrt(2), "tanh") for _ in range(self.depth)]
            self.mu = dense(self.n_continuous, 0.01)
            self.value = dense(1, 1.0)
            self.log_std = self.add_weight(
                name="log_std", shape=(self.n_continuous,),
                initializer=tf.keras.initializers.Constant(float(log_std_init)))
            self._arch = dict(obs_dim=self.obs_dim, n_continuous=self.n_continuous,
                              lstm_units=self.lstm_units, width=self.width, depth=self.depth,
                              log_std_init=float(log_std_init),
                              log_std_bounds=list(self.log_std_bounds), seed=self.seed_)
            self.seq(tf.zeros((1, 2, self.obs_dim)), tf.ones((1, 2)))  # materialise weights

        def architecture(self):
            return dict(self._arch)

        def _heads(self, hp, hv):
            for l in self.pi_mlp:
                hp = l(hp)
            for l in self.vf_mlp:
                hv = l(hv)
            mu = self.mu(hp)
            lo, hi = self.log_std_bounds
            log_std = tf.broadcast_to(tf.clip_by_value(self.log_std, lo, hi), tf.shape(mu))
            return mu, log_std, tf.squeeze(self.value(hv), -1)

        def seq(self, obs, mask):
            """obs [B, T, d], mask [B, T] (1 = real step; padding only at the end)."""
            m = tf.cast(mask, tf.bool)
            hp = self.pi_rnn(obs, mask=m)
            hv = self.vf_rnn(obs, mask=m)
            return self._heads(hp, hv)

        def zero_state(self):
            z = np.zeros((1, self.lstm_units), np.float32)
            return [z, z.copy()], [z.copy(), z.copy()]

        def step(self, obs, state):
            sp, sv = state
            hp, sp2 = self.pi_cell(tf.convert_to_tensor(obs, tf.float32), sp)
            hv, sv2 = self.vf_cell(tf.convert_to_tensor(obs, tf.float32), sv)
            mu, log_std, v = self._heads(hp, hv)
            return mu, log_std, v, ([t.numpy() for t in sp2], [t.numpy() for t in sv2])

        def act(self, obs, state, deterministic=False, seed=None):
            mu, log_std, v, st = self.step(obs, state)
            if deterministic:
                u = mu
            else:
                if seed is None:
                    raise ValueError("stochastic actions require an explicit seed")
                seeds = tf.random.experimental.stateless_split(seed, 1)
                u = mu + tf.random.stateless_normal(tf.shape(mu), seeds[0]) * tf.exp(log_std)
            logp = AC._logp_continuous(mu, log_std, u)
            return tf.tanh(u), logp, v, u, st

    a = dict(arch)
    a["log_std_bounds"] = tuple(a.get("log_std_bounds", (-5.0, 1.0)))
    return LSTMActorCritic(**a)


def _cached_net(arch_json, wkey, weights):
    net = _NETS.get(arch_json)
    if net is None:
        net = build_net(json.loads(arch_json))
        net._mhrl_key = None
        _NETS[arch_json] = net
    if net._mhrl_key != wkey:
        net.set_weights(weights)
        net._mhrl_key = wkey
    return net


# --------------------------------------------------------------------------- episode
def run_episode(net, algo, fid, iid, dim, seed, base, scale, deterministic,
                reward_mode="score", keep_traj=False, budget_factor=BUDGET_FACTOR,
                n_intervals=N_INTERVALS, override=None):
    # (2026-11-18) base: 1-D constant or 2-D per-phase schedule (X3); override: partial
    # replay of some knobs (X1). Defaults reproduce the previous behaviour exactly.
    from .replay import apply_override, base_at
    tf, _ = _tf()
    ep = Episode(algo, fid, iid, dim, seed, budget_factor, n_intervals)
    o = ep.reset()
    state = net.zero_state()
    O, U, LP, V, R, A, RAW = [], [], [], [], [], [], [o]
    A64 = []  # applied actions in float64 (2026-11-16, exact replay)
    ev = {}  # restart-clock replay state (campaign 4)
    done, info, t = False, {"solved": False, "log_err": ep.cur_log_err, "nfe": 0}, 0
    while not done:
        x = np.asarray(o, np.float32)
        sd = tf.constant([int(seed) % (2**31 - 1), t], tf.int64)
        z, logp, v, u, state = net.act(x[None, :], state, deterministic=deterministic,
                                       seed=None if deterministic else sd)
        a = apply_override(np.clip(base_at(base, t, n_intervals)
                                   + scale * z.numpy()[0].astype(float), -1.0, 1.0),
                           override, t, o, ev)
        o, r, done, info = ep.step(a)
        if reward_mode == "score" and info["solved"]:
            r += 1.0 - info["nfe"] / ep.budget
        O.append(x); U.append(u.numpy()[0]); LP.append(float(logp.numpy()[0]))
        V.append(float(v.numpy()[0])); R.append(float(r)); A.append(a.astype(np.float32))
        A64.append(np.array(a, dtype=np.float64))
        RAW.append(o)
        t += 1
    out = {"fid": fid, "iid": iid, "seed": seed, "final_log_err": info["log_err"],
           "solved": bool(info["solved"]), "nfe": int(info["nfe"]), "budget": ep.budget,
           "score": run_score(info["log_err"], info["solved"], info["nfe"], ep.budget),
           "curve": np.array(ep.curve, dtype=np.float64)}
    if keep_traj == "train":
        out.update(obs=np.array(O, np.float32), u=np.array(U, np.float32),
                   logp=np.array(LP, np.float32), value=np.array(V, np.float32),
                   reward=np.array(R, np.float32))
    elif keep_traj:
        out.update(obs=np.array(RAW, np.float32), act=np.array(A, np.float32),
                   rew=np.array(R, np.float32), act64=np.array(A64, np.float64))
    return out


def _collect_one(args):
    (arch_json, wkey, weights, algo, fid, iid, dim, seed, base, scale, reward_mode) = args
    net = _cached_net(arch_json, wkey, weights)
    return run_episode(net, algo, fid, iid, dim, seed, np.asarray(base), scale,
                       deterministic=False, reward_mode=reward_mode, keep_traj="train")


# --------------------------------------------------------------------------- trainer
class RecurrentPPO:
    def __init__(self, arch, cfg, minibatch_episodes=8):
        tf, _ = _tf()
        self.tf = tf
        self.cfg = cfg
        self.mb_eps = int(minibatch_episodes)
        self.rng = np.random.default_rng(cfg.seed)
        self.net = build_net(arch)
        self.opt = tf.keras.optimizers.Adam(learning_rate=cfg.lr, epsilon=1e-5)
        self.opt.build(self.net.trainable_variables)
        d, A = self.net.obs_dim, self.net.n_continuous
        self._mb = tf.function(self._minibatch, autograph=False, input_signature=[
            tf.TensorSpec((None, None, d), tf.float32), tf.TensorSpec((None, None, A), tf.float32),
            *[tf.TensorSpec((None, None), tf.float32) for _ in range(4)]])
        self.updates, self.episodes_seen, self.history = 0, 0, []
        self.collector_state, self.run_config = None, None

    def _minibatch(self, obs, u, mask, old, adv, ret):
        tf = self.tf
        _, AC = _tf()
        c = self.cfg
        n = tf.reduce_sum(mask)
        with tf.GradientTape() as tape:
            mu, log_std, v = self.net.seq(obs, mask)
            lp = AC._logp_continuous(mu, log_std, u)
            ent = AC._entropy_continuous(log_std)
            log_ratio = (lp - old) * mask
            ratio = tf.exp(log_ratio)
            surr = tf.minimum(ratio * adv, tf.clip_by_value(ratio, 1 - c.clip, 1 + c.clip) * adv)
            pg = -tf.reduce_sum(surr * mask) / n
            vl = tf.reduce_sum(tf.square(v - ret) * mask) / n
            ent_m = tf.reduce_sum(ent * mask) / n
            loss = pg + c.value_coef * vl - c.entropy_coef * ent_m
        grads = tape.gradient(loss, self.net.trainable_variables)
        pairs = [(g, w) for g, w in zip(grads, self.net.trainable_variables) if g is not None]
        tf.debugging.assert_all_finite(loss, "non-finite PPO loss")
        cg, _ = tf.clip_by_global_norm([g for g, _ in pairs], c.max_grad_norm)
        self.opt.apply_gradients(zip(cg, [w for _, w in pairs]))
        kl = tf.reduce_sum(tf.maximum(tf.math.expm1(log_ratio) - log_ratio, 0.0) * mask) / n
        clipped = tf.reduce_sum(tf.cast(tf.abs(ratio - 1) > c.clip, tf.float32) * mask) / n
        return pg, vl, ent_m, kl, clipped

    def update(self, episodes):
        _ensure_ues_path()
        from uescmaes_rl.ppo import compute_gae
        c = self.cfg
        B = len(episodes)
        T = max(len(ep["reward"]) for ep in episodes)
        d, A = self.net.obs_dim, self.net.n_continuous
        obs = np.zeros((B, T, d), np.float32); u = np.zeros((B, T, A), np.float32)
        mask, old, adv, ret = (np.zeros((B, T), np.float32) for _ in range(4))
        for i, ep in enumerate(episodes):
            L = len(ep["reward"])
            a, r = compute_gae(ep["reward"], ep["value"], c.gamma, c.gae_lambda)
            obs[i, :L] = ep["obs"]; u[i, :L] = ep["u"]; mask[i, :L] = 1.0
            old[i, :L] = ep["logp"]; adv[i, :L] = a; ret[i, :L] = r
        m = mask > 0
        if c.normalise_advantage and m.sum() > 1:
            adv[m] = (adv[m] - adv[m].mean()) / (adv[m].std(ddof=1) + 1e-8)
        keys = ("policy_loss", "value_loss", "entropy", "approx_kl", "clip_frac")
        stats = dict.fromkeys(keys, 0.0)
        stats["n_minibatch"] = 0
        stopped = False
        idx = np.arange(B)
        for _ in range(c.epochs):
            self.rng.shuffle(idx)
            for s in range(0, B, self.mb_eps):
                b = idx[s:s + self.mb_eps]
                vals = self._mb(obs[b], u[b], mask[b], old[b], adv[b], ret[b])
                for k, v in zip(keys, vals):
                    stats[k] += float(v.numpy())
                stats["n_minibatch"] += 1
                if c.target_kl is not None and float(vals[3]) > 1.5 * c.target_kl:
                    stopped = True
                    break
            if stopped:
                break
        for k in keys:
            stats[k] /= max(1, stats["n_minibatch"])
        stats.update(stopped_early=stopped, transitions=int(m.sum()))
        self.updates += 1
        self.episodes_seen += B
        return stats

    def save(self, path, collector_state=None, run_config=None):
        if collector_state is not None:
            self.collector_state = collector_state
        if run_config is not None:
            self.run_config = run_config
        w = self.net.get_weights()
        opt = [v.numpy() for v in self.opt.variables]
        meta = dict(format=FORMAT, tensorflow_version=self.tf.__version__, cfg=asdict(self.cfg),
                    arch=self.net.architecture(), minibatch_episodes=self.mb_eps,
                    updates=self.updates, episodes_seen=self.episodes_seen, history=self.history,
                    rng=self.rng.bit_generator.state, collector=self.collector_state,
                    run_config=self.run_config, n_weights=len(w), n_optimizer=len(opt))
        arrays = {f"net_{i}": a for i, a in enumerate(w)}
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
        _ensure_ues_path()
        from uescmaes_rl.ppo import PPOConfig
        with np.load(path, allow_pickle=False) as blob:
            meta = json.loads(str(blob["metadata"]))
            if meta.get("format") != FORMAT:
                raise ValueError(f"not a {FORMAT} checkpoint")
            t = cls(meta["arch"], PPOConfig(**meta["cfg"]), meta["minibatch_episodes"])
            t.net.set_weights([blob[f"net_{i}"] for i in range(meta["n_weights"])])
            if len(t.opt.variables) != meta["n_optimizer"]:
                raise ValueError("optimizer layout differs")
            for i, v in enumerate(t.opt.variables):
                v.assign(blob[f"opt_{i}"])
            t.rng.bit_generator.state = meta["rng"]
        t.updates, t.episodes_seen = meta["updates"], meta["episodes_seen"]
        t.history, t.collector_state = meta["history"], meta["collector"]
        t.run_config = meta["run_config"]
        return t


# --------------------------------------------------------------------------- job
def job_train_lstm(p):
    from multiprocessing import get_context
    from .algorithms import get_algorithm
    from .evaluate import _THREAD_VARS
    _ensure_ues_path()
    from uescmaes_rl.ppo import PPOConfig

    algo, fid, dim, variant = p["algo"], int(p["fid"]), int(p["dim"]), p["variant"]
    if not variant.endswith("_tf"):
        raise ValueError("TF RL labels must end in '_tf'")
    if algo == "ues":
        raise ValueError("ues trains with train_ues")
    cls = get_algorithm(algo)
    updates = int(p.get("updates", 600))
    epu = int(p.get("episodes_per_update", 32))
    seed = int(p.get("seed", 0))
    reward_mode = p.get("reward_mode", "score")
    scale = float(p.get("action_scale", 1.0))
    base = np.zeros(cls.ACTION_DIM)
    if p.get("base") == "static":
        base = np.array(json.loads((cell_dir(algo, fid, dim) / "static_best.json")
                                   .read_text())["action"], dtype=float)
    elif str(p.get("base", "")).startswith("schedule:"):
        # (2026-11-18, X3) residual around a tuned schedule: base = its phase actions (P x A)
        lab = p["base"].split(":", 1)[1]
        base = np.array(json.loads((cell_dir(algo, fid, dim) / f"schedule_{lab}.json")
                                   .read_text())["actions"], dtype=float)
    elif p.get("base") is not None:
        raise ValueError(f"unknown base {p.get('base')}")
    workers = int(p.get("workers", settings()["workers"]))
    save_every = int(p.get("save_every", 10))
    d = model_dir(algo, fid, dim, variant)
    ck = d / "checkpoint.npz"
    cfg = {"params": p, "algo": algo, "fid": fid, "dim": dim, "variant": variant,
           "policy": "lstm", "base_action": base.tolist(), "action_scale": scale,
           "reward_mode": reward_mode, "framework": "tensorflow (mhrl.tflstm; uescmaes_rl PPO math)"}
    if ck.exists():
        tr = RecurrentPPO.load(ck)
    else:
        pc = PPOConfig(episodes_per_update=epu, epochs=int(p.get("epochs", 10)),
                       minibatch_size=0, lr=float(p.get("lr", 3e-4)),
                       entropy_coef=float(p.get("entropy_coef", 0.0)), gamma=1.0,
                       gae_lambda=float(p.get("gae_lambda", 0.95)), seed=seed)
        arch = dict(obs_dim=cls.obs_dim(), n_continuous=cls.ACTION_DIM,
                    lstm_units=int(p.get("lstm_units", 64)), width=int(p.get("width", 64)),
                    depth=int(p.get("depth", 2)), log_std_init=float(p.get("log_std_init", -1.0)),
                    seed=seed)
        tr = RecurrentPPO(arch, pc, int(p.get("minibatch_episodes", 8)))
        tr.save(ck, collector_state={"episodes": 0}, run_config=cfg)
    (d / "config.json").write_text(json.dumps(cfg, indent=1))
    n_done = int((tr.collector_state or {}).get("episodes", 0))
    arch_json = json.dumps(tr.net.architecture(), sort_keys=True)
    iids = list(train_instances(fid))
    log_path = d / "train_log.csv"
    if not log_path.exists():
        with open(log_path, "w", newline="") as f:
            csv.writer(f).writerow(["update", "episodes", "return_mean", "score_mean",
                                    "final_log_err_mean", "solved", "approx_kl", "entropy",
                                    "seconds", "time"])
    saved = {kk: os.environ.get(kk) for kk in _THREAD_VARS}
    for kk in _THREAD_VARS:
        os.environ[kk] = "1"
    try:
        pool = get_context("spawn").Pool(workers) if workers > 1 else None
    finally:
        for kk, v in saved.items():
            if v is None:
                os.environ.pop(kk, None)
            else:
                os.environ[kk] = v
    try:
        while tr.updates < updates:
            t0 = time.time()
            weights = tr.net.get_weights()
            wkey = f"{variant}:{tr.updates}"
            tasks = []
            for i in range(epu):
                rng = np.random.default_rng([seed, n_done + i, 7])  # same stream as tfppo
                iid = int(iids[int(rng.integers(len(iids)))])
                es = int(rng.integers(0, 2**31 - 1))
                tasks.append((arch_json, wkey, weights, algo, fid, iid, dim, es,
                              base.tolist(), scale, reward_mode))
            res = (pool.map(_collect_one, tasks, chunksize=1) if pool
                   else [_collect_one(t) for t in tasks])
            n_done += epu
            stats = tr.update(res)
            row = [tr.updates, n_done, float(np.mean([r["reward"].sum() for r in res])),
                   float(np.mean([r["score"] for r in res])),
                   float(np.mean([r["final_log_err"] for r in res])),
                   float(np.mean([r["solved"] for r in res])), round(stats["approx_kl"], 5),
                   round(stats["entropy"], 4), round(time.time() - t0, 1), int(time.time())]
            tr.history.append({"update": tr.updates, "score_mean": row[3], "solved": row[5]})
            with open(log_path, "a", newline="") as f:
                csv.writer(f).writerow(row)
            if tr.updates % save_every == 0 or tr.updates >= updates:
                tr.save(ck, collector_state={"episodes": n_done}, run_config=cfg)
    finally:
        if pool:
            pool.close()
            pool.join()
    tr.save(ck, collector_state={"episodes": n_done}, run_config=cfg)
    return f"trained {algo}/{variant} (lstm) f{fid}: {tr.updates} updates, {n_done} episodes"


# --------------------------------------------------------------------------- eval
class _Runner:
    def __init__(self, path):
        with np.load(path, allow_pickle=False) as blob:
            meta = json.loads(str(blob["metadata"]))
            if meta.get("format") != FORMAT:
                raise ValueError(f"not a {FORMAT} checkpoint: {path}")
            self.weights = [blob[f"net_{i}"] for i in range(meta["n_weights"])]
        self.arch_json = json.dumps(meta["arch"], sort_keys=True)
        rc = meta.get("run_config") or {}
        self.base = np.asarray(rc.get("base_action"), dtype=float)
        self.scale = float(rc.get("action_scale", 1.0))
        self.key = f"{path}:{meta['updates']}"


_RUNNERS = {}


def eval_one(algo, fid, iid, dim, seed, spec, budget_factor, n_intervals, keep_traj):
    path = spec["path"]
    if path not in _RUNNERS:
        _RUNNERS[path] = _Runner(path)
    rn = _RUNNERS[path]
    net = _cached_net(rn.arch_json, rn.key, rn.weights)
    return run_episode(net, algo, fid, iid, dim, seed, rn.base, rn.scale,
                       deterministic=spec.get("deterministic", True), reward_mode="logerr",
                       keep_traj=bool(keep_traj), budget_factor=budget_factor,
                       n_intervals=n_intervals, override=spec.get("override"))
