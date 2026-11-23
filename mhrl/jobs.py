"""Job implementations. Each job is a dict {"kind": ..., "params": {...}}.

kinds:
  eval         evaluate one controller of one algorithm on one (function, dim) cell
               on the held-out test instances; params: algo, fid, dim, label
               (label: "default" | "static" | an RL variant name, e.g. "ppo_lstm")
  (2026-11-12) tune_static / tune_schedule accept "tune_seed" N: an independent rerun of the same
  tuner (other Sobol scramble, CRN draws, CMA seed); writes static_t<N>.json / schedule_<label>.json
  with label "sched<K>_t<N>", warm-started from static_t<N>; eval labels "static_t<N>", "sched<K>_t<N>".
  (2026-11-16) the same for algo "ues" (ues_bridge tuners, identical seed derivation).
  (2026-11-16) eval param "band" (mhrl/bands.py): extraction / confirmation / confirmation_regen,
  results under cells/<cell>/<band>/; replay labels rpmed_/rpmedb_/rpyoke_/rpmean_ (mhrl/replay.py).
  tune_static  random (Sobol) search for the best constant action on training
               instances -> the "best fixed configuration" baseline (algo "ues":
               constant UES Action over the g12 knobs, ues_bridge.job_tune_static_ues)
  tune_schedule CMA-ES search for the best piecewise-constant schedule (K equal phases)
               on training instances, warm-started from the tuned static action;
               params: algo, fid, dim, label (e.g. "sched3"), phases (algo "ues":
               phases by budget fraction over the g12 knobs, ues_bridge.job_tune_schedule_ues)
  train_rl     train a recurrent PPO specialist on training instances (resumable);
               optional params: reward_mode ("logerr" | "score"), base ("static" for
               residual control around the tuned static action), action_scale
  train_tf     (2026-11-09) TensorFlow PPO for lshade/jso/bipop/bipopa through Antonio's
               uescmaes_rl.ppo (mhrl/tfppo.py); labels end in "_tf"; eval "<v>", "<v>_stoch"
               (2026-11-16) param "policy": "lstm" = recurrent variant (mhrl/tflstm.py), e.g.
               label ppo_res_lstm_tf; evals routed by models/<cell>/<v>/config.json "policy"
  train_ues    train Antonio's UES-CMA-ES PPO specialist with the repo's own train.py
               (external/uescmaes-rl; mhrl/ues_bridge.py); eval with algo "ues"
  report       rebuild the portfolio tables
  ela          (2026-11-14) ELA landscape features of one function (mhrl/ela.py): params fid, dim,
               n_per_dim (50), reps (3), n_train (15); results/ela/ela_<tag>_d<dim>.csv and the
               summary results/ela_features.csv (never touches eval files or the portfolio)
  archive      (2026-11-16) tar.gz snapshot of code + results (no models) under exports/, for the repo
  check_cec22  validate the CEC 2022 port (mhrl/selftest_cec22.py) on the desktop

fid: 1-24 = BBOB; 1001-1012 = CEC 2022 F1-F12 (mhrl/suites.py: test = official instance x 60
runs, tune/train = regenerated instances 1001-2000; cells "<algo>_cec22_fNN_d20").

eval param "xeval_iid" (2026-11-08, all algorithms; was UES-only): off-protocol evaluation on one
instance x "runs" seeds (100000*iid + r) -> xeval_<label>_i<iid>.json / xtraj_*, never in the report.

eval labels: "default", "static", "sched*" (schedule_<label>.json in the cell dir),
"<variant>" (models/<cell>/<variant>/model.zip), "<variant>_stoch" (same model,
stochastic actions, seeded per run).
"""
import csv
import json
import time

import numpy as np

from . import report
from .suites import suite_of, test_pairs, train_instances
from .config import cell_dir, model_dir, settings
from .env import BUDGET_FACTOR, N_INTERVALS
from .evaluate import run_many, run_tasks


def _pad(arrs):
    T = max(len(a) for a in arrs)
    shape = (len(arrs), T) + arrs[0].shape[1:]
    out = np.full(shape, np.nan, dtype=np.float32)
    for i, a in enumerate(arrs):
        out[i, :len(a)] = a
    return out


def _summary(scores, results):
    s = np.array(scores)
    return {
        "n_runs": len(s),
        "score_mean": float(s.mean()),
        "score_median": float(np.median(s)),
        "success_rate": float(np.mean([r["solved"] for r in results])),
        "final_log_err_mean": float(np.mean([r["final_log_err"] for r in results])),
        "final_log_err_median": float(np.median([r["final_log_err"] for r in results])),
    }


def _bbob_only(algo, fid):
    if suite_of(fid) != "bbob":
        raise NotImplementedError(f"{algo} is wired to BBOB only (ues_bridge); fid {fid} is {suite_of(fid)}")


# --------------------------------------------------------------------- eval
def resolve_controller(algo, fid, dim, label):
    if label.startswith("xfer"):
        # 2026-11-10: transfer of a tuned non-RL configuration from another cell of the SAME
        # algorithm: "xfer<srcfid>_<static|schedK>", e.g. "xfer2005_sched3" = the schedule
        # bipop tuned on synth 2005's training instances, applied unchanged to this cell.
        # No test data is touched (the source was tuned on its own training instances).
        # 2026-11-16: also TF policies ("xfer16_ppo_res_e10_tf", "..._tf_stoch", LSTM or MLP): the
        # source cell's trained controller incl. its residual base (the source's own tuned static),
        # applied unchanged; policies are trained on the source's training instances only.
        head, _, src_label = label.partition("_")
        src_fid = int(head[len("xfer"):])
        src_var = src_label[: -len("_stoch")] if src_label.endswith("_stoch") else src_label
        if not (src_label.startswith("static") or src_label.startswith("sched")
                or src_var.endswith("_tf")):
            raise ValueError(f"xfer supports static/sched*/TF policies only, got {label}")
        if src_fid == int(fid):
            raise ValueError("xfer source must be a different cell")
        spec = dict(resolve_controller(algo, src_fid, dim, src_label))
        spec["xfer_from"] = {"fid": src_fid, "label": src_label}
        return spec
    if label == "default":
        return {"type": "default"}
    if label == "static" or label.startswith("static_t"):
        # "static_t<N>" (2026-11-12): the same tuner rerun with tuner seed N (tuner-variance
        # study); its result is static_t<N>.json, static_best.json is never overwritten.
        f = cell_dir(algo, fid, dim) / ("static_best.json" if label == "static" else f"{label}.json")
        return {"type": "constant", "action": json.loads(f.read_text())["action"]}
    if label.startswith("sched"):
        f = cell_dir(algo, fid, dim) / f"schedule_{label}.json"
        return {"type": "schedule", "actions": json.loads(f.read_text())["actions"]}
    deterministic = True
    variant = label
    if label.endswith("_stoch"):
        variant, deterministic = label[: -len("_stoch")], False
    if variant.endswith("_tf"):  # TensorFlow arm (mhrl/tfppo.py): checkpoint.npz
        ck = model_dir(algo, fid, dim, variant) / "checkpoint.npz"
        if not ck.exists():
            raise FileNotFoundError(f"no TF checkpoint at {ck}")
        typ = "tfppo"
        cfgf = model_dir(algo, fid, dim, variant) / "config.json"
        if cfgf.exists() and json.loads(cfgf.read_text()).get("policy") == "lstm":
            typ = "tflstm"  # recurrent TF arm (mhrl/tflstm.py, 2026-11-16)
        return {"type": typ, "path": str(ck), "deterministic": deterministic}
    path = model_dir(algo, fid, dim, variant) / "model.zip"
    if not path.exists():
        raise FileNotFoundError(f"no trained model at {path}")
    spec = {"type": "rppo", "path": str(path)}
    if not deterministic:
        spec["deterministic"] = False
    cfg = model_dir(algo, fid, dim, variant) / "config.json"
    if cfg.exists():
        c = json.loads(cfg.read_text())
        if c.get("base_action") is not None:
            spec["base_action"] = c["base_action"]
        if c.get("action_scale", 1.0) != 1.0:
            spec["action_scale"] = c["action_scale"]
    return spec


def _pad64(arrs):
    """_pad in float64 (the applied actions of the band evaluations, for exact replay)."""
    T = max(len(a) for a in arrs)
    out = np.full((len(arrs), T) + arrs[0].shape[1:], np.nan, dtype=np.float64)
    for i, a in enumerate(arrs):
        out[i, :len(a)] = a
    return out


def job_eval_band(p):
    """(2026-11-16, analytics paper) Evaluation on a named band (mhrl/bands.py) other than
    development: params algo, fid, dim, label, band, optional runs. Writes
    cells/<cell>/<band>/eval_<label>.json and traj_<label>.npz (the development format plus
    act64, the applied actions in float64). Never touches the portfolio report.
    Replay labels (rpmed_/rpmean_/rpyoke_<source>, mhrl/replay.py) are resolved from the
    source's extraction-band trajectories."""
    from .bands import band_dir, band_pairs
    algo, fid, dim, label, band = p["algo"], int(p["fid"]), int(p["dim"]), p["label"], p["band"]
    if p.get("xeval_iid") is not None:
        raise ValueError("xeval_iid and band are exclusive")
    if algo in ("ues", "ues13"):
        from .ues_bridge import job_eval_ues
        return job_eval_ues(p, settings()["workers"])
    from .replay import is_replay
    pairs = band_pairs(fid, band, p.get("runs"))
    t0 = time.time()
    if is_replay(label):
        from .replay import mhrl_tasks
        spec, tasks = mhrl_tasks(algo, fid, dim, label, pairs, BUDGET_FACTOR, N_INTERVALS)
        res = run_tasks(tasks, settings()["workers"])
    else:
        spec = resolve_controller(algo, fid, dim, label)
        res = run_many(algo, fid, dim, spec, pairs, settings()["workers"], keep_traj=True)
    scores = [r["score"] for r in res]
    out = {
        "algo": algo, "fid": fid, "dim": dim, "label": label, "band": band, "controller": spec,
        "budget_factor": BUDGET_FACTOR, "n_intervals": N_INTERVALS,
        **_summary(scores, res),
        "runs": [{k: r[k] for k in ("iid", "seed", "score", "final_log_err", "solved", "nfe")}
                 for r in res],
        "seconds": time.time() - t0,
        "finished": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    d = band_dir(cell_dir(algo, fid, dim), band)
    np.savez_compressed(
        d / f"traj_{label}.npz",
        iid=np.array([r["iid"] for r in res]), seed=np.array([r["seed"] for r in res]),
        curve=_pad([r["curve"] for r in res]), obs=_pad([r["obs"] for r in res]),
        act=_pad([r["act"] for r in res]), rew=_pad([r["rew"] for r in res]),
        act64=_pad64([r.get("act64", r["act"]) for r in res]))
    (d / f"eval_{label}.json").write_text(json.dumps(out, indent=1))  # last: marks completion
    return (f"{label} [{band}]: score_mean={out['score_mean']:.3f} "
            f"success={out['success_rate']:.2f}")


def job_eval(p):
    algo, fid, dim, label = p["algo"], int(p["fid"]), int(p["dim"]), p["label"]
    if p.get("band", "development") != "development":  # 2026-11-16, analytics paper
        return job_eval_band(p)
    if algo in ("ues", "ues13"):  # UES-CMA-ES + TF PPO, run as provided (mhrl/ues_bridge.py)
        from .ues_bridge import job_eval_ues
        return job_eval_ues(p, settings()["workers"])
    spec = resolve_controller(algo, fid, dim, label)
    xiid = p.get("xeval_iid")
    if xiid is None:
        pairs = test_pairs(fid, p.get("runs_per_instance"))
        prefix, suffix = "", ""
    else:  # off-protocol (2026-11-08, same convention as ues_bridge): one instance x runs
        xiid = int(xiid)  # seeds; written to xeval_*/xtraj_*, never read by the report
        pairs = [(xiid, 100_000 * xiid + r) for r in range(int(p.get("runs", 60)))]
        prefix, suffix = "x", f"_i{xiid}"
    t0 = time.time()
    res = run_many(algo, fid, dim, spec, pairs, settings()["workers"], keep_traj=True)
    scores = [r["score"] for r in res]
    out = {
        "algo": algo, "fid": fid, "dim": dim, "label": label, "controller": spec,
        "budget_factor": BUDGET_FACTOR, "n_intervals": N_INTERVALS,
        **_summary(scores, res),
        "runs": [{k: r[k] for k in ("iid", "seed", "score", "final_log_err", "solved", "nfe")}
                 for r in res],
        "seconds": time.time() - t0,
        "finished": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    if xiid is not None:
        out["xeval_iid"] = xiid
        out["note"] = "OFF-PROTOCOL single-instance evaluation (not in the portfolio)"
    d = cell_dir(algo, fid, dim)
    (d / f"{prefix}eval_{label}{suffix}.json").write_text(json.dumps(out, indent=1))
    np.savez_compressed(
        d / f"{prefix}traj_{label}{suffix}.npz",
        iid=np.array([r["iid"] for r in res]), seed=np.array([r["seed"] for r in res]),
        curve=_pad([r["curve"] for r in res]), obs=_pad([r["obs"] for r in res]),
        act=_pad([r["act"] for r in res]), rew=_pad([r["rew"] for r in res]))
    report.build()
    return f"{label}{suffix}: score_mean={out['score_mean']:.3f} success={out['success_rate']:.2f}"


# --------------------------------------------------------------- tune_static
def job_tune_static(p):
    from scipy.stats import qmc
    from .algorithms import get_algorithm

    algo, fid, dim = p["algo"], int(p["fid"]), int(p["dim"])
    if algo in ("ues", "ues13"):  # constant Action over the g12 knobs (mhrl/ues_bridge.py; tune_seed 2026-11-16)
        from .ues_bridge import job_tune_static_ues
        return job_tune_static_ues(p, settings()["workers"])
    n_cand = int(p.get("n_candidates", 128))
    screen_runs = int(p.get("screen_runs", 8))
    top_k = int(p.get("top_k", 8))
    refine_runs = int(p.get("refine_runs", 32))
    A = get_algorithm(algo).ACTION_DIM
    workers = settings()["workers"]
    ts = p.get("tune_seed")  # None = the original tuner stream (bit-identical)
    rng = np.random.default_rng(1234 + fid if ts is None else [1234 + fid, int(ts)])

    sob = qmc.Sobol(A, scramble=True,
                    seed=fid if ts is None else fid + 100_003 * int(ts)).random(n_cand) * 2 - 1
    cands = np.vstack([np.zeros(A), sob])

    def evaluate(cand_list, n_runs):
        iids = rng.choice(train_instances(fid), n_runs, replace=False)
        pairs = [(int(i), int(rng.integers(0, 2**31 - 1))) for i in iids]
        tasks = [(algo, fid, iid, dim, seed, {"type": "constant", "action": c.tolist()},
                  BUDGET_FACTOR, N_INTERVALS, False)
                 for c in cand_list for iid, seed in pairs]
        res = run_tasks(tasks, workers)
        sc = np.array([r["score"] for r in res]).reshape(len(cand_list), n_runs)
        return sc.mean(axis=1)

    screen = evaluate(cands, screen_runs)
    order = np.argsort(screen)[:top_k]
    if 0 not in order:
        order = np.append(order, 0)  # always re-check the default
    refine = evaluate(cands[order], refine_runs)
    best = int(order[int(np.argmin(refine))])
    out = {
        "algo": algo, "fid": fid, "dim": dim, "action": cands[best].tolist(),
        "best_is_default": best == 0,
        "refine": [{"action": cands[i].tolist(), "score_mean": float(s)}
                   for i, s in zip(order, refine)],
        "screen_best": float(screen.min()), "screen_default": float(screen[0]),
    }
    if ts is None:
        out_name = "static_best.json"
    else:
        out["tune_seed"] = int(ts)
        out_name = f"static_t{int(ts)}.json"
    (cell_dir(algo, fid, dim) / out_name).write_text(json.dumps(out, indent=1))
    return f"best constant action {np.round(cands[best], 2).tolist()} (default={best == 0})"


# ------------------------------------------------------------- tune_schedule
def job_tune_schedule(p):
    """Best piecewise-constant schedule (K equal-length phases) via CMA-ES on training
    instances. Common random numbers within a generation; final pick by a fresh
    refinement on refine_runs training runs among: CMA mean, best few seen, the
    static action repeated (warm start) and the default."""
    from .algorithms import get_algorithm
    from .cmaes import CMAES

    algo, fid, dim = p["algo"], int(p["fid"]), int(p["dim"])
    if algo in ("ues", "ues13"):  # open-loop K-phase schedule of UES Actions (mhrl/ues_bridge.py; tune_seed 2026-11-16)
        from .ues_bridge import job_tune_schedule_ues
        return job_tune_schedule_ues(p, settings()["workers"])
    label = p.get("label", "sched3")
    K = int(p.get("phases", 3))
    gens = int(p.get("generations", 30))
    runs = int(p.get("runs", 8))
    refine_runs = int(p.get("refine_runs", 32))
    sigma0 = float(p.get("sigma0", 0.3))
    A = get_algorithm(algo).ACTION_DIM
    workers = settings()["workers"]
    ts = p.get("tune_seed")  # None = the original tuner stream (bit-identical)
    if ts is not None and not label.endswith(f"_t{int(ts)}"):
        raise ValueError("a re-tuned schedule's label must end in _t<tune_seed>, e.g. sched3_t1")
    rng = np.random.default_rng(4321 + 97 * fid + K if ts is None
                                else [4321 + 97 * fid + K, int(ts)])

    sf = cell_dir(algo, fid, dim) / ("static_best.json" if ts is None else f"static_t{int(ts)}.json")
    static = np.array(json.loads(sf.read_text())["action"]) if sf.exists() else np.zeros(A)
    x0 = np.tile(static, K)

    def evaluate(cands, n_runs):
        iids = rng.choice(train_instances(fid), n_runs, replace=False)
        pairs = [(int(i), int(rng.integers(0, 2**31 - 1))) for i in iids]
        tasks = [(algo, fid, iid, dim, seed,
                  {"type": "schedule", "actions": np.clip(c, -1, 1).reshape(K, A).tolist()},
                  BUDGET_FACTOR, N_INTERVALS, False)
                 for c in cands for iid, seed in pairs]
        res = run_tasks(tasks, workers)
        return np.array([r["score"] for r in res]).reshape(len(cands), n_runs).mean(axis=1)

    es = CMAES(x0, sigma0, popsize=int(p.get("popsize", 12)), seed=fid * 10 + K + (0 if ts is None else 100_003 * int(ts)))
    hist = []
    t0 = time.time()
    for g in range(gens):
        X = es.ask()
        Xc = np.clip(X, -1, 1)
        sc = evaluate(Xc, runs)
        pen = np.sum((X - Xc) ** 2, axis=1)  # keep the search distribution near the box
        es.tell(sc + pen)
        for x, v in zip(Xc, sc):
            hist.append((float(v), x))
    hist.sort(key=lambda t: t[0])
    finalists = [np.clip(es.mean, -1, 1), x0, np.zeros(K * A)] + [h[1] for h in hist[:5]]
    names = ["cma_mean", "static_tiled", "default"] + [f"best_seen_{i}" for i in range(5)]
    refine = evaluate(finalists, refine_runs)
    b = int(np.argmin(refine))
    out = {
        "algo": algo, "fid": fid, "dim": dim, "label": label, "phases": K,
        "actions": np.clip(finalists[b], -1, 1).reshape(K, A).tolist(),
        "picked": names[b],
        "refine": [{"name": n, "actions": np.clip(c, -1, 1).reshape(K, A).tolist(),
                    "score_mean": float(v)} for n, c, v in zip(names, finalists, refine)],
        "generations": gens, "runs": runs, "popsize": es.lam,
        "train_runs_used": gens * es.lam * runs + len(finalists) * refine_runs,
        "seconds": time.time() - t0,
    }
    (cell_dir(algo, fid, dim) / f"schedule_{label}.json").write_text(json.dumps(out, indent=1))
    return (f"{label}: picked {names[b]} refine={refine[b]:.3f} "
            f"(static_tiled={refine[1]:.3f}, default={refine[2]:.3f})")


# ----------------------------------------------------------------- train_rl
def job_train_rl(p):
    import torch
    from sb3_contrib import RecurrentPPO
    from stable_baselines3.common.callbacks import BaseCallback
    from stable_baselines3.common.vec_env import SubprocVecEnv, VecMonitor

    from .env import MHEnv

    algo, fid, dim = p["algo"], int(p["fid"]), int(p["dim"])
    variant = p.get("variant", "ppo_lstm")
    total = int(p.get("timesteps", 1_000_000))
    n_envs = int(p.get("n_envs", settings()["workers"]))
    save_every = int(p.get("save_every", 50_000))
    hp = {
        "n_steps": 128, "batch_size": 256, "n_epochs": 10, "learning_rate": 3e-4,
        "gamma": 0.99, "gae_lambda": 0.95, "clip_range": 0.2, "ent_coef": 0.0,
        "lstm_hidden_size": 64, "net_arch": [64, 64], "log_std_init": -1.0,
    }
    hp.update(p.get("hyperparams", {}))
    torch.set_num_threads(2)
    d = model_dir(algo, fid, dim, variant)
    reward_mode = p.get("reward_mode", "logerr")
    action_scale = float(p.get("action_scale", 1.0))
    base_action = None
    if p.get("base") == "static":
        base_action = json.loads((cell_dir(algo, fid, dim) / "static_best.json")
                                 .read_text())["action"]
    elif p.get("base") is not None:
        raise ValueError(f"unknown base {p.get('base')}")
    (d / "config.json").write_text(json.dumps(
        {"params": p, "hyperparams": hp, "reward_mode": reward_mode,
         "base_action": base_action, "action_scale": action_scale}, indent=1))

    def make(i):
        def _f():
            e = MHEnv(algo, fid, dim, reward_mode=reward_mode, base_action=base_action,
                      action_scale=action_scale)
            e.reset(seed=int(time.time() * 1000) % 2**31 + 7919 * i)
            return e
        return _f

    env = VecMonitor(SubprocVecEnv([make(i) for i in range(n_envs)], start_method="spawn"))
    log_path = d / "train_log.csv"
    new_log = not log_path.exists()

    class Cb(BaseCallback):
        def _on_training_start(self):
            self.f = open(log_path, "a", newline="")
            self.w = csv.writer(self.f)
            if new_log:
                self.w.writerow(["timesteps", "episode_return", "final_log_err", "solved", "time"])
            self.last_save = self.model.num_timesteps

        def _on_step(self):
            for info in self.locals["infos"]:
                if "episode" in info:
                    self.w.writerow([self.model.num_timesteps, round(info["episode"]["r"], 4),
                                     round(info.get("log_err", float("nan")), 4),
                                     int(info.get("solved", False)), int(time.time())])
            if self.model.num_timesteps - self.last_save >= save_every:
                self.f.flush()
                self.model.save(d / "latest.zip")
                self.last_save = self.model.num_timesteps
            return True

        def _on_training_end(self):
            self.f.close()

    latest = d / "latest.zip"
    if latest.exists():
        model = RecurrentPPO.load(latest, env=env, device="cpu")
        remaining = total - model.num_timesteps
        reset = False
    else:
        model = RecurrentPPO(
            "MlpLstmPolicy", env, device="cpu", verbose=0,
            n_steps=hp["n_steps"], batch_size=hp["batch_size"], n_epochs=hp["n_epochs"],
            learning_rate=hp["learning_rate"], gamma=hp["gamma"], gae_lambda=hp["gae_lambda"],
            clip_range=hp["clip_range"], ent_coef=hp["ent_coef"],
            policy_kwargs={"lstm_hidden_size": hp["lstm_hidden_size"],
                           "net_arch": {"pi": hp["net_arch"], "vf": hp["net_arch"]},
                           "log_std_init": hp["log_std_init"]})
        remaining, reset = total, True
    if remaining > 0:
        model.learn(remaining, callback=Cb(), reset_num_timesteps=reset)
    model.save(d / "model.zip")
    model.save(latest)
    env.close()
    return f"trained {variant} to {model.num_timesteps} steps"


def job_train_tf(p):
    from .tfppo import job_train_tf as _t
    return _t(p)


def job_check_cec22(p):
    from .selftest_cec22 import check
    return check(int(p.get("dim", 20)), verbose=False)


def job_ela(p):
    from .ela import job_ela as _e
    return _e(p)


def job_archive(p):
    """(2026-11-16) Read-only snapshot of the project for the GitHub repo (Antonio: "push all the
    current codes and results"): one tar.gz under exports/ with code, docs, inbox job files, logs and
    results. Excludes models/ (> 1 GB, kept on the desktop), .venv, state/, exports/, caches and the
    original uescmaes zip. Never modifies anything else."""
    import fnmatch
    import tarfile
    from .config import ROOT
    out = ROOT / p.get("out", f"exports/snapshot_{time.strftime('%Y%m%d_%H%M')}.tar.gz")
    out.parent.mkdir(parents=True, exist_ok=True)
    excl_dirs = set(p.get("exclude_dirs", ["models", ".venv", "state", "exports", "__pycache__",
                                            ".git", ".pytest_cache"]))
    excl_files = p.get("exclude_files", ["*.zip", "*.pyc", "*.tmp", ".checkpoint.npz.*"])
    n, size = 0, 0
    tmp = out.with_name(out.name + ".part")
    with tarfile.open(tmp, "w:gz", compresslevel=6) as tar:
        for path in sorted(ROOT.rglob("*")):
            rel = path.relative_to(ROOT)
            if any(part in excl_dirs for part in rel.parts) or not path.is_file():
                continue
            if any(fnmatch.fnmatch(path.name, pat) for pat in excl_files):
                continue
            tar.add(path, arcname=str(rel), recursive=False)
            n += 1
            size += path.stat().st_size
    tmp.replace(out)
    return f"archive {out.relative_to(ROOT)}: {n} files, {size / 1e6:.1f} MB raw, {out.stat().st_size / 1e6:.1f} MB gz"


def job_report(p):
    report.build()
    return "report rebuilt"


def job_setup_ues(p):
    """Install the extra dependencies of external/uescmaes-rl into this venv
    (TensorFlow CPU 2.20 and pycma, the versions the repo pins), then check imports."""
    import subprocess
    import sys
    pkgs = p.get("packages", ["tensorflow-cpu==2.20.0", "cma==4.5.0"])
    subprocess.run([sys.executable, "-m", "pip", "install", *pkgs], check=True)
    out = subprocess.run([sys.executable, "-c",
                          "import tensorflow as tf, cma, torch, numpy; "
                          "print(tf.__version__, cma.__version__, torch.__version__, numpy.__version__)"],
                         check=True, capture_output=True, text=True).stdout.strip()
    return f"ues deps OK: tf/cma/torch/numpy = {out}"


def job_train_ues(p):
    from .ues_bridge import job_train_ues as _t
    return _t(p)


KINDS = {"eval": job_eval, "tune_static": job_tune_static, "tune_schedule": job_tune_schedule,
         "train_rl": job_train_rl, "train_ues": job_train_ues, "setup_ues": job_setup_ues, "report": job_report,
         "check_cec22": job_check_cec22, "train_tf": job_train_tf, "ela": job_ela,
         "archive": job_archive}


def run(job):
    return KINDS[job["kind"]](job.get("params", {}))
