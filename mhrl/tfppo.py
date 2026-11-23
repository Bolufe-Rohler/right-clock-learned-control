"""TensorFlow RL arms for the mhrl engines (lshade, jso, bipop, bipopa), 2026-11-09.

Antonio's ruling (2026-11-02): all RL code in TensorFlow, with his own PPO as the shared base.
This module is the thin adapter: it drives `uescmaes_rl.ppo.PPOTrainer` / `policy_net.ActorCritic`
(external/uescmaes-rl, vendored code unmodified) on mhrl's Episode, exactly as
external/uescmaes-rl/experiments/train.py drives it on UES-CMA-ES. So every engine now gets the
same RL machinery (effort parity): MLP actor-critic 2 x 128 tanh, tanh-squashed Gaussian, PPO on
complete episodes, gamma = 1, GAE 0.95, clip 0.2, target KL 0.03, Adam 3e-4, CPU, op-deterministic.

Controller (same as the PyTorch arms): one decision per control interval (50 per run), action
in [-1, 1]^ACTION_DIM; applied = clip(base + scale * tanh(u), -1, 1). base = the tuned static
action for residual arms ("base": "static"), else 0 (= the published default).
Reward: mhrl.env reward_mode "score" (default here): per-interval decrease of log10 error plus
the terminal speed bonus, so with gamma = 1 the return = log10(e0) - evaluation score.
Memory: optional frame stack ("obs_stack": k > 1 concatenates the last k observations, zero-
padded at the start); k = 1 is the plain MLP. A recurrent TF policy is a later variant.

Job kind "train_tf" params: algo, fid, dim, variant (label; must end in "_tf"), updates (600),
episodes_per_update (32), epochs (4), minibatch_size (256), lr, entropy_coef (0.01),
log_std_init (-1.0, as the PyTorch arms), width (128), depth (2), seed (0), reward_mode
("score"), base (None | "static"), action_scale (1.0), obs_stack (1), save_every (10),
workers. 600 x 32 episodes x 50 decisions = 0.96M decisions ~ the PyTorch arms' 1M steps.
Training instances: the suite's training range (1001-2000); test instances never touched.
Resumable: models/<cell>/<variant>/checkpoint.npz (atomic) + train_log.csv.

Eval: labels "<variant>" (deterministic: tanh(mu)) and "<variant>_stoch" (sampled with a
stateless seed derived from (run seed, decision index), so evaluations are reproducible).
"""
import csv
import json
import time

import numpy as np

from .config import cell_dir, model_dir, settings
from .env import BUDGET_FACTOR, N_INTERVALS, Episode
from .suites import train_instances
from .evaluate import run_score

_NETS = {}


def _ensure_ues_path():
    from .ues_bridge import _ensure_path
    _ensure_path()


class StackedObs:
    def __init__(self, k, d):
        self.k, self.d = int(k), int(d)
        self.buf = np.zeros((self.k, self.d), np.float32)

    def reset(self, obs):
        self.buf[:] = 0.0
        return self.push(obs)

    def push(self, obs):
        if self.k > 1:
            self.buf[:-1] = self.buf[1:]
        self.buf[-1] = np.asarray(obs, np.float32)
        return self.buf.reshape(-1).copy()


def _net(arch_json, weights_key, weights):
    """Per-process cache of the actor-critic; weights reassigned when they change."""
    _ensure_ues_path()
    from uescmaes_rl.policy_net import ActorCritic
    net = _NETS.get(arch_json)
    if net is None:
        net = ActorCritic.from_architecture(json.loads(arch_json))
        _NETS[arch_json] = net
        net._mhrl_key = None
    if net._mhrl_key != weights_key:
        net.set_weights(weights)
        net._mhrl_key = weights_key
    return net


def _apply(z, base, scale):
    return np.clip(base + scale * np.asarray(z, dtype=float), -1.0, 1.0)


def run_episode(net, algo, fid, iid, dim, seed, base, scale, k_stack, deterministic,
                reward_mode="score", keep_traj=False, budget_factor=BUDGET_FACTOR,
                n_intervals=N_INTERVALS, override=None):
    # (2026-11-18) base: 1-D constant or 2-D per-phase schedule (X3); override: partial
    # replay of some knobs (X1). Defaults reproduce the previous behaviour exactly.
    from .replay import apply_override, base_at
    import tensorflow as tf
    ep = Episode(algo, fid, iid, dim, seed, budget_factor, n_intervals)
    o = ep.reset()
    st = StackedObs(k_stack, len(o))
    x = st.reset(o)
    O, U, LP, V, R, A, RAW = [], [], [], [], [], [], [o]
    A64 = []  # applied actions in float64 (2026-11-16, exact replay)
    ev = {}  # restart-clock replay state (campaign 4)
    done, info, t = False, {"solved": False, "log_err": ep.cur_log_err, "nfe": 0}, 0
    while not done:
        sd = tf.constant([int(seed) % (2**31 - 1), t], tf.int64)
        z, _, logp, v, u = net.act(x[None, :], deterministic=deterministic,
                                   seed=None if deterministic else sd)
        a = apply_override(_apply(z.numpy()[0], base_at(base, t, n_intervals), scale),
                           override, t, o, ev)
        o, r, done, info = ep.step(a)
        if reward_mode == "score" and info["solved"]:
            r += 1.0 - info["nfe"] / ep.budget
        O.append(x); U.append(u.numpy()[0]); LP.append(float(logp.numpy()[0]))
        V.append(float(v.numpy()[0])); R.append(float(r)); A.append(a.astype(np.float32))
        A64.append(np.array(a, dtype=np.float64))
        RAW.append(o)
        x = st.push(o)
        t += 1
    out = {"fid": fid, "iid": iid, "seed": seed, "final_log_err": info["log_err"],
           "solved": bool(info["solved"]), "nfe": int(info["nfe"]), "budget": ep.budget,
           "score": run_score(info["log_err"], info["solved"], info["nfe"], ep.budget),
           "curve": np.array(ep.curve, dtype=np.float64)}
    if keep_traj == "train":
        out.update(obs=np.array(O, np.float32), u=np.array(U, np.float32),
                   logp=np.array(LP, np.float32), value=np.array(V, np.float32),
                   reward=np.array(R, np.float32), cats=np.zeros((len(R), 0), np.int64))
    elif keep_traj:
        out.update(obs=np.array(RAW, np.float32), act=np.array(A, np.float32),
                   rew=np.array(R, np.float32), act64=np.array(A64, np.float64))
    return out


def _collect_one(args):
    (arch_json, wkey, weights, algo, fid, iid, dim, seed, base, scale, k, reward_mode) = args
    net = _net(arch_json, wkey, weights)
    return run_episode(net, algo, fid, iid, dim, seed, np.asarray(base), scale, k,
                       deterministic=False, reward_mode=reward_mode, keep_traj="train")


class _Collector:
    """Only state: the number of episodes drawn so far (instances and seeds are a pure
    function of (seed, episode index), so a resumed run continues the same stream)."""

    def __init__(self, n=0):
        self.n = int(n)

    def state_dict(self):
        return {"episodes": self.n}


# ------------------------------------------------------------------ training
def job_train_tf(p):
    from multiprocessing import get_context
    from .algorithms import get_algorithm
    from .evaluate import _THREAD_VARS
    import os
    _ensure_ues_path()
    from uescmaes_rl.policy_net import NetConfig
    from uescmaes_rl.ppo import PPOConfig, PPOTrainer

    if p.get("policy", "mlp") == "lstm":  # 2026-11-16: recurrent variant (mhrl/tflstm.py)
        from .tflstm import job_train_lstm
        return job_train_lstm(p)
    if p.get("policy", "mlp") != "mlp":
        raise ValueError(f"unknown policy {p.get('policy')}")
    algo, fid, dim = p["algo"], int(p["fid"]), int(p["dim"])
    variant = p["variant"]
    if not variant.endswith("_tf"):
        raise ValueError("TF RL labels must end in '_tf' (never reuse a PyTorch label)")
    if algo == "ues":
        raise ValueError("ues trains with train_ues (its own TF controller)")
    cls = get_algorithm(algo)
    updates = int(p.get("updates", 600))
    epu = int(p.get("episodes_per_update", 32))
    seed = int(p.get("seed", 0))
    k = int(p.get("obs_stack", 1))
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
    obs_dim = cls.obs_dim() * k
    cfg = {"params": p, "algo": algo, "fid": fid, "dim": dim, "variant": variant,
           "base_action": base.tolist(), "action_scale": scale, "obs_stack": k,
           "reward_mode": reward_mode, "framework": "tensorflow (uescmaes_rl.ppo)"}
    if ck.exists():
        tr = PPOTrainer.load(ck)
    else:
        pc = PPOConfig(episodes_per_update=epu, epochs=int(p.get("epochs", 4)),
                       minibatch_size=int(p.get("minibatch_size", 256)),
                       lr=float(p.get("lr", 3e-4)),
                       entropy_coef=float(p.get("entropy_coef", 0.01)), gamma=1.0,
                       gae_lambda=float(p.get("gae_lambda", 0.95)), seed=seed)
        nc = NetConfig(width=int(p.get("width", 128)), depth=int(p.get("depth", 2)),
                       log_std_init=float(p.get("log_std_init", -1.0)),
                       mu_bias_init=tuple([0.0] * cls.ACTION_DIM))
        tr = PPOTrainer(obs_dim, cls.ACTION_DIM, (), pc, nc)
        tr.run_config = cfg
        tr.save(ck, collector=_Collector(0), run_config=cfg)
    (d / "config.json").write_text(json.dumps(cfg, indent=1))
    col = _Collector((tr.collector_state or {}).get("episodes", 0))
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
                n = col.n + i
                rng = np.random.default_rng([seed, n, 7])
                iid = int(iids[int(rng.integers(len(iids)))])
                es = int(rng.integers(0, 2**31 - 1))
                tasks.append((arch_json, wkey, weights, algo, fid, iid, dim, es,
                              base.tolist(), scale, k, reward_mode))
            res = (pool.map(_collect_one, tasks, chunksize=1) if pool
                   else [_collect_one(t) for t in tasks])
            col.n += epu
            for r in res:
                r["info"] = {"problem": fid}
            stats = tr.update(res)
            row = [tr.updates, col.n, float(np.mean([r["reward"].sum() for r in res])),
                   float(np.mean([r["score"] for r in res])),
                   float(np.mean([r["final_log_err"] for r in res])),
                   float(np.mean([r["solved"] for r in res])), round(stats["approx_kl"], 5),
                   round(stats["entropy"], 4), round(time.time() - t0, 1), int(time.time())]
            tr.history.append({"update": tr.updates, "score_mean": row[3], "solved": row[5]})
            with open(log_path, "a", newline="") as f:
                csv.writer(f).writerow(row)
            if tr.updates % save_every == 0 or tr.updates >= updates:
                tr.save(ck, collector=col, run_config=cfg)
    finally:
        if pool:
            pool.close()
            pool.join()
    tr.save(ck, collector=col, run_config=cfg)
    return f"trained {algo}/{variant} f{fid}: {tr.updates} updates, {col.n} episodes"


# ---------------------------------------------------------------- evaluation
class TFPolicyRunner:
    """Eval-side loader: network weights only (no optimizer), cached per process."""

    def __init__(self, path):
        with np.load(path, allow_pickle=False) as blob:
            meta = json.loads(str(blob["metadata"]))
            self.weights = [blob[f"net_{i}"] for i in range(meta["n_weights"])]
        self.arch_json = json.dumps(meta["arch"], sort_keys=True)
        rc = meta.get("run_config") or {}
        self.base = np.asarray(rc.get("base_action"), dtype=float)
        self.scale = float(rc.get("action_scale", 1.0))
        self.k = int(rc.get("obs_stack", 1))
        self.key = f"{path}:{meta['updates']}"

    def net(self):
        return _net(self.arch_json, self.key, self.weights)


_RUNNERS = {}


def eval_one(algo, fid, iid, dim, seed, spec, budget_factor, n_intervals, keep_traj):
    path = spec["path"]
    if path not in _RUNNERS:
        _RUNNERS[path] = TFPolicyRunner(path)
    rn = _RUNNERS[path]
    return run_episode(rn.net(), algo, fid, iid, dim, seed, rn.base, rn.scale, rn.k,
                       deterministic=spec.get("deterministic", True), reward_mode="logerr",
                       keep_traj=bool(keep_traj), budget_factor=budget_factor,
                       n_intervals=n_intervals, override=spec.get("override"))
