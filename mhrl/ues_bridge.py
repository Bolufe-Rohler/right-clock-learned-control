"""Bridge to Antonio's UES-CMA-ES + TensorFlow PPO (external/uescmaes-rl), run AS PROVIDED.

Algorithm name in the portfolio: "ues". Unlike lshade/bipop it is not a
ControllableOptimizer: it keeps its own controller interface (one decision per
variable-length restart segment, 108-input observation window, multi-head PPO in
TensorFlow), its own REF configuration and its own training script
(external/uescmaes-rl/experiments/train.py). Uniform RL control across algorithms
is not a goal (Antonio, 2026-10-29).

Suites (2026-11-06): BBOB (ioh, unchanged), CEC 2022 (mhrl/cec2022.py: test = official
instance x 60 runs, train = regenerated instances) and the synthetic f3 ablations
(mhrl/synth.py). Non-BBOB problems are wrapped in the repo's own SuiteProblem
(bound = half box width: 100 for CEC 2022, 5 for synth; optimum = F*).
Training-instance override (job param "train_instances", e.g. [1001]): the fixed-instance
control of 2026-11-04 (train and test on one instance, like the earlier CEC'13 runs).
Off-protocol evaluation (job param "xeval_iid"): one instance x 60 seeds, written to
xeval_<label>_i<iid>.json / xtraj_*.npz, which the portfolio report never reads.

Only two things are adapted, both to keep the portfolio protocol:
  * Problems: BBOB via ioh, D=20, budget 10,000*D. Training draws a random BBOB
    instance from TRAIN_INSTANCES (1001-2000) per episode (the repo's own BBOB
    factory uses instance 1, which is one of our test instances). This is done by
    substituting a drop-in EnvFactory; the repo's code is not modified.
  * Scoring: every evaluation is counted by a wrapper around the objective, so the
    evaluation at which a run first reaches 1e-8 gives the usual score
    -8 - (1 - nfe/budget). The optimizer itself still runs to the end of its budget,
    exactly as in the repo.

Labels for algo "ues":
  default        REF: StaticPolicy(Action()) with final_segment "rest" (the rule the
                 specialists are trained under; Stage 2e's "REF (rest)" baseline)
  <variant>      trained checkpoint models/ues_fXX_dD/<variant>/checkpoint.npz,
                 deterministic policy (the repo's `checkpoint` mode)
  <variant>_stoch  same checkpoint, sampled actions seeded per (run seed, step)
  static         tuned constant Action over the g12 knob set (job tune_static, algo "ues",
                 2026-10-30): Sobol screening on training instances, REF always re-checked,
                 fresh refinement of the finalists; cells/ues_fXX_dD/static_best.json.
                 This is the non-RL control for ppo_g12 (same knobs, no state feedback).
  sched<K>       tuned open-loop schedule over the same g12 knobs (job tune_schedule, algo
                 "ues", 2026-11-01): K phases by budget fraction used at decision time
                 (phase = floor(K * used / total_budget)); CMA-ES on training instances,
                 warm-started from the tuned static Action; cells/ues_fXX_dD/schedule_<label>.json.
                 Open-loop time-varying control: the bar ppo_g12 must clear to be called
                 feedback control.
"""
import json
import os
import sys
import time
from dataclasses import dataclass

import numpy as np

from .bbob import TARGET
from .config import ROOT, cell_dir, model_dir
from .suites import make_problem, suite_of, test_pairs, train_instances

UES_ROOT = ROOT / "external" / "uescmaes-rl"
UES_SRC = UES_ROOT / "src"
N_CURVE = 50  # curve sampled at budget/50 checkpoints, like the other algorithms


def _ensure_path():
    s = str(UES_SRC)
    if s not in sys.path:
        sys.path.insert(0, s)
    os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")


def _load_experiment(name):
    """Import external/uescmaes-rl/experiments/<name>.py as a module."""
    import importlib.util
    _ensure_path()
    spec = importlib.util.spec_from_file_location(
        f"ues_exp_{name}", UES_ROOT / "experiments" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ------------------------------------------------------------------ problems
def suite_problem(fid, iid, d):
    """The repo's SuiteProblem for one instance: BBOB through the repo's own ioh adapter
    (unchanged), CEC 2022 / synth through mhrl.suites.make_problem."""
    _ensure_path()
    from uescmaes_rl import suites
    if suite_of(fid) == "bbob":
        import ioh
        return suites._ioh_problem(int(fid), int(d), int(iid), ioh.ProblemClass.BBOB)
    from .suites import function_name
    pr = make_problem(int(fid), int(iid), int(d))
    return suites.SuiteProblem(function_name(fid), int(d), float(0.5 * (pr.ub[0] - pr.lb[0])),
                               pr.fopt, pr, f"mhrl/{suite_of(fid)}", fid=int(fid))


class CountingProblem:
    """The repo's SuiteProblem interface around one problem instance, counting
    evaluations and recording when the target precision is first reached."""

    def __init__(self, fid, iid, d, budget):
        self._p = suite_problem(fid, iid, d)
        self.name, self.fid, self.d = self._p.name, self._p.fid, self._p.d
        self.bound, self.optimum, self.source = self._p.bound, self._p.optimum, self._p.source
        self.iid = int(iid)
        self.budget = int(budget)
        self.nfe = 0
        self.best = np.inf
        self.hit_nfe = None
        step = self.budget / N_CURVE
        self._marks = [int(round(step * k)) for k in range(1, N_CURVE + 1)]
        self._mi = 0
        self.curve = []

    def _log_err(self):
        return float(np.log10(max(self.best - self.optimum, TARGET)))

    def __call__(self, X):
        f = self._p(X)
        n = len(f)
        # best-so-far bookkeeping per evaluation, so the solve point is exact
        if self.hit_nfe is None or self._mi < len(self._marks):
            run_min = np.minimum.accumulate(np.concatenate([[self.best], f]))[1:]
            idx = self.nfe + np.arange(1, n + 1)
            if self.hit_nfe is None:
                hit = np.nonzero(run_min - self.optimum <= TARGET)[0]
                if len(hit):
                    self.hit_nfe = int(idx[hit[0]])
            while self._mi < len(self._marks) and self._marks[self._mi] <= idx[-1]:
                m = self._marks[self._mi]
                b = run_min[m - self.nfe - 1] if m > self.nfe else self.best
                self.curve.append((m, float(np.log10(max(b - self.optimum, TARGET)))))
                self._mi += 1
        self.nfe += n
        self.best = min(self.best, float(np.min(f))) if n else self.best
        return f


@dataclass
class UESInstanceFactory:
    """Drop-in for uescmaes_rl.env.EnvFactory (same constructor fields, picklable):
    one function (any mhrl suite), a fresh random training instance (1001-2000) per episode.
    MHRL_UES_TRAIN_IIDS="1001,..." (set by job_train_ues, inherited by the workers)
    restricts the training instances."""

    suite: str = "bbob"
    d: int = 20
    functions: tuple = (1,)
    budget: int = 0
    reward: str = "log_improvement"
    authority: tuple = None
    local_optimizer: object = None
    final_segment: str = "cap"
    observation_mode: str = "state"
    identity: tuple = ()

    def problem_ids(self):
        return {}

    def __call__(self):
        _ensure_path()
        from uescmaes_rl.env import EnvConfig, UESCMAESEnv
        from uescmaes_rl.restart import EpisodeConfig
        if len(self.functions) != 1:
            raise ValueError("UESInstanceFactory: one function per specialist")
        fid, d = int(self.functions[0]), int(self.d)
        budget = self.budget or 10_000 * d
        cache = {}
        env_iids = os.environ.get("MHRL_UES_TRAIN_IIDS", "")
        iids = [int(x) for x in env_iids.split(",") if x] or list(train_instances(fid))

        def sampler(rng):
            iid = int(iids[int(rng.integers(0, len(iids)))])
            if iid not in cache:
                if len(cache) > 64:
                    cache.clear()
                cache[iid] = suite_problem(fid, iid, d)
            return cache[iid]

        cfg = EnvConfig(episode=EpisodeConfig(total_budget=budget,
                                              final_segment=self.final_segment),
                        reward=self.reward, authority=self.authority,
                        local_optimizer=self.local_optimizer,
                        observation_mode=self.observation_mode)
        if os.environ.get("MHRL_UES_INRUN") == "1":  # X5 (2026-11-19): engine "ues13"
            from uescmaes_rl.inrun import make_inrun_env
            return make_inrun_env(UESCMAESEnv)(sampler, cfg)
        return UESCMAESEnv(sampler, cfg)


# ---------------------------------------------------------------- training
def job_train_ues(p):
    """Run the repo's experiments/train.py for one function, on training instances.

    params: fid, dim, variant, optional train_instances (list of training iids; default all
    of 1001-2000; test instances are refused), and train.py options (authority, updates,
    episodes_per_update, width, depth, lr, entropy_coef, init, final_segment, explore,
    det_eval_every, det_eval_seeds, seed). Resumable (--resume auto)."""
    _ensure_path()
    fid, dim = int(p["fid"]), int(p["dim"])
    variant = p["variant"]
    from .config import settings
    workers = int(p.get("workers", settings()["workers"]))
    algo = p.get("algo", "ues")
    out = model_dir(algo, fid, dim, variant)
    if algo == "ues13":  # X5: in-run knobs (uescmaes_rl/inrun.py); workers inherit the flag
        os.environ["MHRL_UES_INRUN"] = "1"
        out.mkdir(parents=True, exist_ok=True)
        (out / "inrun.json").write_text(json.dumps({"engine": "ues13", "interval_frac": 0.02}))
    else:
        os.environ.pop("MHRL_UES_INRUN", None)
    tr = [int(i) for i in p.get("train_instances", [])]
    if tr:
        allowed = set(train_instances(fid))
        if not set(tr) <= allowed:
            raise ValueError(f"train_instances must be training instances (1001-2000): {tr}")
        os.environ["MHRL_UES_TRAIN_IIDS"] = ",".join(map(str, tr))
    else:
        os.environ.pop("MHRL_UES_TRAIN_IIDS", None)
    argv = ["train.py", "--suite", "bbob", "--d", str(dim), "--functions", str(fid),
            "--workers", str(workers), "--out", str(out), "--resume", "auto"]
    opts = {"authority": "", "updates": 900, "episodes_per_update": 32, "width": 128,
            "depth": 2, "lr": 3e-4, "entropy_coef": 0.01, "init": "ref",
            "final_segment": "rest", "explore": "anneal", "det_eval_every": 50,
            "det_eval_seeds": 16, "seed": 0}
    opts.update({k: v for k, v in p.items() if k in opts})
    for k, v in opts.items():
        if v == "" or v is None:
            continue
        argv += [f"--{k.replace('_', '-')}", str(v)]
    from .env import BUDGET_FACTOR
    if BUDGET_FACTOR != 10_000:  # MHRL_BUDGET_FACTOR: preflight smoke tests only (2026-11-16)
        argv += ["--budget", str(BUDGET_FACTOR * dim)]
    (out / "mhrl_job.json").write_text(json.dumps(
        {"params": p, "argv": argv[1:], "suite": suite_of(fid),
         "train_instances": tr or "all 1001-2000",
         "note": "train.py's run_config says suite=bbob for every suite: the factory is mhrl's"},
        indent=1))
    train = _load_experiment("train")
    train.EnvFactory = UESInstanceFactory   # training instances 1001-2000
    old = sys.argv
    sys.argv = argv
    try:
        train.main()
    finally:
        sys.argv = old
    log = out / "log.jsonl"
    n = sum(1 for _ in log.open()) if log.exists() else 0
    if n < opts["updates"]:
        raise RuntimeError(f"stopped at {n}/{opts['updates']} updates (will resume)")
    return f"trained ues/{variant} f{fid}: {n} updates"


# --------------------------------------------------------------- evaluation
_POLICY_CACHE = {}


def _schedule_policy(phase_fields):
    """Open-loop schedule: Action for phase floor(K * used / total_budget), K = len(phases)."""
    from dataclasses import replace
    from uescmaes_rl.restart import Action, Policy

    class SchedulePolicy(Policy):
        def __init__(self, actions):
            self.actions = actions
            self.total = None

        def reset(self, cfg):
            self.total = cfg.total_budget

        def act(self, obs_vec, obs, state):
            K = len(self.actions)
            k = min(K - 1, int(K * state.used / max(self.total, 1)))
            return self.actions[k]

    return SchedulePolicy([replace(Action(), **f) for f in phase_fields])


def _make_policy(spec, seed):
    _ensure_path()
    from uescmaes_rl.restart import Action, StaticPolicy
    if spec["type"] == "ref":
        return StaticPolicy(Action())
    if spec["type"] == "static":
        from dataclasses import replace
        return StaticPolicy(replace(Action(), **spec["fields"]))
    if spec["type"] == "schedule":
        return _schedule_policy(spec["phases"])
    if spec["type"] == "replay":  # open-loop replay of a learned policy (mhrl/replay.py, 2026-11-16)
        from .replay import ues_replay_policy
        return ues_replay_policy(spec)
    key = spec["checkpoint"]
    if key not in _POLICY_CACHE:
        run_arm = _load_experiment("run_arm")
        trainer, sp = run_arm.load_checkpoint_policy(key)
        _POLICY_CACHE[key] = (run_arm.Learned, trainer, sp)
    Learned, trainer, sp = _POLICY_CACHE[key]
    return Learned(trainer, sp, stochastic=spec.get("stochastic", False), seed=seed,
                   record=True)


def _run_one(args):
    fid, iid, dim, seed, spec, budget = args
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    _ensure_path()
    if spec.get("inrun"):  # X5 (2026-11-19): UES-CMA-ES with in-run knobs (mhrl/ues_inrun.py)
        from .ues_inrun import run_one
        return run_one(args)
    if spec["type"] == "checkpoint":
        from uescmaes_rl.policy_net import set_cpu_threads
        set_cpu_threads(1)
    from uescmaes_rl.cmaes import default_local_optimizer
    from uescmaes_rl.restart import EpisodeConfig, run_episode
    prob = CountingProblem(fid, iid, dim, budget)
    pol = _make_policy(spec, seed)
    cfg = EpisodeConfig(total_budget=budget, final_segment=spec["final_segment"])
    t0 = time.time()
    r = run_episode(prob, dimension=dim, bound=prob.bound, policy=pol, config=cfg,
                    rng=np.random.default_rng(seed), local_optimizer=default_local_optimizer())
    err = max(float(r.best_f) - prob.optimum, 0.0)
    solved = prob.hit_nfe is not None
    final_log_err = float(np.log10(max(err, TARGET)))
    score = -8.0 - (1.0 - prob.hit_nfe / budget) if solved else final_log_err
    curve = list(prob.curve)
    last = curve[-1][1] if curve else final_log_err
    while len(curve) < N_CURVE:  # optimizer stopped early: hold the final value
        curve.append((prob._marks[len(curve)], last))
    curve = [(0, float("nan"))] + curve
    trace = getattr(pol, "trace", [])
    return {"fid": fid, "iid": iid, "seed": seed, "final_log_err": final_log_err,
            "solved": bool(solved), "nfe": int(prob.hit_nfe or prob.nfe), "budget": budget,
            "score": score, "curve": np.array(curve, dtype=np.float64),
            "segments": len(r.segments), "seconds": time.time() - t0,
            "act": np.array([t["z"] for t in trace], dtype=np.float32) if trace else
            np.zeros((0, 0), np.float32),
            "act_budget_frac": np.array([t["budget_frac"] for t in trace], np.float32),
            # 2026-11-16: the categorical heads' choices (c0_source for g12), index per head;
            # needed to replay a learned UES policy (mhrl/replay.py)
            "act_cats": np.array([t["cats"] for t in trace], dtype=np.int64) if trace else
            np.zeros((0, 0), np.int64)}


def resolve(fid, dim, label, algo="ues"):
    if algo == "ues13":  # X5 (2026-11-19)
        from .ues_inrun import resolve as resolve13
        return resolve13(fid, dim, label)
    if label == "default":
        return {"type": "ref", "final_segment": "rest"}
    if label == "static" or label.startswith("static_t"):
        # "static_t<N>" (2026-11-16): the UES tuner rerun with tune_seed N (static_t<N>.json)
        f = cell_dir("ues", fid, dim) / ("static_best.json" if label == "static"
                                         else f"{label}.json")
        return {"type": "static", "fields": json.loads(f.read_text())["fields"],
                "final_segment": "rest"}
    if label.startswith("sched"):
        f = cell_dir("ues", fid, dim) / f"schedule_{label}.json"
        return {"type": "schedule", "phases": json.loads(f.read_text())["phases"],
                "final_segment": "rest"}
    stoch = label.endswith("_stoch")
    variant = label[: -len("_stoch")] if stoch else label
    ck = model_dir("ues", fid, dim, variant) / "checkpoint.npz"
    if not ck.exists():
        raise FileNotFoundError(f"no checkpoint at {ck}")
    run_arm = _load_experiment("run_arm")
    return {"type": "checkpoint", "checkpoint": str(ck), "stochastic": stoch,
            "final_segment": run_arm.checkpoint_final_segment(str(ck))}


def job_eval_ues(p, workers):
    from multiprocessing import get_context
    from . import report
    from .env import BUDGET_FACTOR, N_INTERVALS
    fid, dim, label = int(p["fid"]), int(p["dim"]), p["label"]
    algo = p.get("algo", "ues")  # "ues13" = with in-run knobs (X5, 2026-11-19)
    budget = BUDGET_FACTOR * dim
    band = p.get("band", "development")  # 2026-11-16, analytics paper (mhrl/bands.py)
    from .replay import is_replay
    if is_replay(label):  # open-loop replay (R3a/R3b/R1'); needs the extraction band's traj
        if band == "development":
            raise ValueError("replay arms are evaluated on the analytics bands only")
        spec = None
    else:
        spec = resolve(fid, dim, label, algo)
    xiid = p.get("xeval_iid")
    if band != "development":
        if xiid is not None:
            raise ValueError("xeval_iid and band are exclusive")
        from .bands import band_pairs
        pairs = band_pairs(fid, band, p.get("runs"))
        prefix, suffix = "", ""
    elif xiid is None:
        pairs = test_pairs(fid, p.get("runs_per_instance"))
        prefix, suffix = "", ""
    else:  # off-protocol: one instance x runs seeds, never read by the report
        xiid = int(xiid)
        pairs = [(xiid, 100_000 * xiid + r) for r in range(int(p.get("runs", 60)))]
        prefix, suffix = "x", f"_i{xiid}"
    if spec is None:
        if algo == "ues13":
            from .ues_inrun import replay_tasks
            spec, tasks = replay_tasks(fid, dim, label, pairs, budget)
        else:
            from .replay import ues_tasks
            spec, tasks = ues_tasks(fid, dim, label, pairs, budget)
    else:
        tasks = [(fid, iid, dim, seed, spec, budget) for iid, seed in pairs]
    t0 = time.time()
    if workers <= 1:
        res = [_run_one(t) for t in tasks]
    else:
        with get_context("spawn").Pool(workers) as pool:
            res = pool.map(_run_one, tasks, chunksize=1)
    s = np.array([r["score"] for r in res])
    out = {
        "algo": algo, "fid": fid, "dim": dim, "label": label, "controller": spec,
        "budget_factor": BUDGET_FACTOR, "n_intervals": N_INTERVALS,
        "n_runs": len(s), "score_mean": float(s.mean()), "score_median": float(np.median(s)),
        "success_rate": float(np.mean([r["solved"] for r in res])),
        "final_log_err_mean": float(np.mean([r["final_log_err"] for r in res])),
        "final_log_err_median": float(np.median([r["final_log_err"] for r in res])),
        "runs": [{k: r[k] for k in ("iid", "seed", "score", "final_log_err", "solved", "nfe",
                                    "segments")} for r in res],
        "seconds": time.time() - t0,
        "finished": time.strftime("%Y-%m-%d %H:%M:%S"),
        "note": "UES-CMA-ES as provided (external/uescmaes-rl); controller acts per segment",
    }
    if xiid is not None:
        out["xeval_iid"] = xiid
        out["note"] += "; OFF-PROTOCOL single-instance evaluation (not in the portfolio)"
    d = cell_dir(algo, fid, dim)
    if band != "development":
        from .bands import band_dir
        d = band_dir(d, band)
        out["band"] = band
    else:
        (d / f"{prefix}eval_{label}{suffix}.json").write_text(json.dumps(out, indent=1))
    T = max(len(r["act"]) for r in res)
    A = max((r["act"].shape[1] for r in res if r["act"].size), default=0)
    C = max((r["act_cats"].shape[1] for r in res if r["act_cats"].size), default=0)
    act = np.full((len(res), T, A), np.nan, np.float32)
    frac = np.full((len(res), T), np.nan, np.float32)
    cats = np.full((len(res), T, C), -1, np.int64)  # 2026-11-16; -1 = no decision
    for i, r in enumerate(res):
        if r["act"].size:
            act[i, :len(r["act"])] = r["act"]
            frac[i, :len(r["act_budget_frac"])] = r["act_budget_frac"]
        if r["act_cats"].size:
            cats[i, :len(r["act_cats"])] = r["act_cats"]
    np.savez_compressed(
        d / f"{prefix}traj_{label}{suffix}.npz", iid=np.array([r["iid"] for r in res]),
        seed=np.array([r["seed"] for r in res]),
        curve=np.stack([r["curve"] for r in res]).astype(np.float32),
        act=act, act_budget_frac=frac, act_cats=cats,
        segments=np.array([r["segments"] for r in res]),
        # X5: decision kind (0 segment, 1 UES checkpoint, 2 CMA-ES checkpoint), segment and
        # checkpoint-within-segment of every decision (-1 = no decision); ues13 only
        **({k: np.stack([np.pad(np.asarray(r[k], np.int64), (0, T - len(r[k])),
                                constant_values=-1) for r in res])
            for k in ("act_kind", "act_seg", "act_ck")} if algo == "ues13" else {}))
    if band != "development":  # band results never enter the portfolio report
        (d / f"eval_{label}.json").write_text(json.dumps(out, indent=1))  # last: completion
        return (f"ues {label} [{band}]: score_mean={out['score_mean']:.3f} "
                f"success={out['success_rate']:.2f}")
    if algo == "ues":
        report.build()
    return (f"ues {label}{suffix}: score_mean={out['score_mean']:.3f} "
            f"success={out['success_rate']:.2f}")


# ------------------------------------------------------------- tune_static
G12 = ("segment_budget_frac", "fe_fraction_ues", "c_rel", "alpha_start", "step_ratio",
       "gamma", "sigma0_k", "lambda_mult", "init_radius", "c0_source")


def _decode_candidate(spec_cont, cat, u):
    """u in [0,1]^(n_cont+1): continuous knobs via the repo's own Knob.decode
    (log-scaled where the repo says so), last coordinate picks the c0_source choice."""
    z = 2.0 * np.asarray(u[:len(spec_cont)]) - 1.0
    fields = {k.name: k.decode(zi) for k, zi in zip(spec_cont, z)}
    fields[cat.name] = cat.choices[min(int(u[-1] * len(cat.choices)), len(cat.choices) - 1)]
    return fields


def job_tune_static_ues(p, workers):
    """Best constant Action for UES-CMA-ES on one BBOB function (training instances).

    Same method as jobs.job_tune_static for the other algorithms: n_candidates
    scrambled-Sobol points over the knob set (default g12, the knobs ppo_g12
    controls), screened on screen_runs runs, the top_k plus REF refined on
    refine_runs fresh runs. Common random numbers within each stage."""
    from multiprocessing import get_context
    from scipy.stats import qmc
    from .env import BUDGET_FACTOR
    _ensure_path()
    from uescmaes_rl.actions import CATEGORICAL, CONTINUOUS
    from uescmaes_rl.restart import Action
    fid, dim = int(p["fid"]), int(p["dim"])
    algo = p.get("algo", "ues")
    n_in = 3 if algo == "ues13" else 0  # X5: + the three in-run knobs (thr, kick, tol)
    knobs = tuple(p.get("authority", G12))
    n_cand = int(p.get("n_candidates", 128))
    screen_runs = int(p.get("screen_runs", 8))
    top_k = int(p.get("top_k", 8))
    refine_runs = int(p.get("refine_runs", 32))
    budget = int(p.get("budget", BUDGET_FACTOR * dim))
    cont = tuple(k for k in CONTINUOUS if k.name in knobs)
    cat = next(c for c in CATEGORICAL if c.name == "c0_source")
    # tune_seed (2026-11-16): an independent rerun, seeded exactly as jobs.job_tune_static does
    # for the mhrl engines; None = the original stream (bit-identical), output static_best.json
    ts = p.get("tune_seed")
    rng = np.random.default_rng(1234 + fid if ts is None else [1234 + fid, int(ts)])
    ref = Action()
    cands = [{k.name: getattr(ref, k.name) for k in cont} | {cat.name: ref.c0_source}]
    if n_in:
        cands[0]["inrun"] = {"thr": 0.0, "kick": 0.0, "tol": 0.0}
    sob_seed = fid if ts is None else fid + 100_003 * int(ts)
    for u in qmc.Sobol(len(cont) + 1 + n_in, scramble=True, seed=sob_seed).random(n_cand):
        cands.append(_decode_candidate(cont, cat, u[:len(cont) + 1]) if not n_in else
                     dict(_decode_candidate(cont, cat, u[:len(cont) + 1]),
                          inrun=dict(zip(("thr", "kick", "tol"),
                                         (2.0 * u[len(cont) + 1:] - 1.0).tolist()))))

    def evaluate(cl, n_runs):
        iids = rng.choice(train_instances(fid), n_runs, replace=False)
        pairs = [(int(i), int(rng.integers(0, 2**31 - 1))) for i in iids]
        tasks = [(fid, iid, dim, seed, {"type": "static", "fields": c, "final_segment": "rest",
                                        **({"inrun": True} if n_in else {})},
                  budget) for c in cl for iid, seed in pairs]
        if workers <= 1:
            res = [_run_one(t) for t in tasks]
        else:
            with get_context("spawn").Pool(workers) as pool:
                res = pool.map(_run_one, tasks, chunksize=1)
        return np.array([r["score"] for r in res]).reshape(len(cl), n_runs).mean(axis=1)

    t0 = time.time()
    screen = evaluate(cands, screen_runs)
    order = [int(i) for i in np.argsort(screen)[:top_k]]
    if 0 not in order:
        order.append(0)  # always re-check REF
    refine = evaluate([cands[i] for i in order], refine_runs)
    best = order[int(np.argmin(refine))]
    out = {"algo": algo, "fid": fid, "dim": dim,
           "knobs": list(knobs) + (["inrun.thr", "inrun.kick", "inrun.tol"] if n_in else []),
           "fields": cands[best], "best_is_default": best == 0,
           "refine": [{"fields": cands[i], "score_mean": float(s), "cand": i}
                      for i, s in zip(order, refine)],
           "screen_best": float(screen.min()), "screen_default": float(screen[0]),
           "budget": budget, "seconds": time.time() - t0}
    if ts is None:
        out_name = "static_best.json"
    else:
        out["tune_seed"] = int(ts)
        out_name = f"static_t{int(ts)}.json"
    (cell_dir(algo, fid, dim) / out_name).write_text(json.dumps(out, indent=1))
    ref_ref = float(refine[order.index(0)])
    return (f"ues static: picked cand {best} refine={float(np.min(refine)):.3f} "
            f"(REF={ref_ref:.3f}, default={best == 0})")


# ----------------------------------------------------------- tune_schedule
def _cat_center(cat, value):
    i = cat.choices.index(value)
    return 2.0 * (i + 0.5) / len(cat.choices) - 1.0


def _decode_z(cont, cat, z):
    """z in [-1,1]^(n_cont+1) -> Action fields (same mapping as _decode_candidate)."""
    z = np.clip(np.asarray(z, dtype=float), -1.0, 1.0)
    return _decode_candidate(cont, cat, 0.5 * (z + 1.0))


def job_tune_schedule_ues(p, workers):
    """Best open-loop K-phase schedule of UES Actions over the g12 knobs (training instances).

    Same method as jobs.job_tune_schedule for the other algorithms: CMA-ES over the
    K x (9 continuous + 1 categorical) box [-1,1], warm-started from the tuned static
    Action tiled K times (REF if no static_best.json), common random numbers within a
    generation, box penalty, final pick by a fresh refinement on refine_runs training
    runs among: CMA mean, static tiled, REF tiled, the 5 best seen. Phases switch by
    the budget fraction used when a segment decision is made."""
    from multiprocessing import get_context
    from .cmaes import CMAES
    from .env import BUDGET_FACTOR
    _ensure_path()
    from uescmaes_rl.actions import CATEGORICAL, CONTINUOUS
    from uescmaes_rl.restart import Action
    fid, dim = int(p["fid"]), int(p["dim"])
    label = p.get("label", "sched3")
    K = int(p.get("phases", 3))
    gens = int(p.get("generations", 30))
    runs = int(p.get("runs", 8))
    refine_runs = int(p.get("refine_runs", 32))
    sigma0 = float(p.get("sigma0", 0.3))
    budget = int(p.get("budget", BUDGET_FACTOR * dim))
    algo = p.get("algo", "ues")
    n_in = 3 if algo == "ues13" else 0  # X5: + the three in-run knobs per phase
    knobs = tuple(p.get("authority", G12))
    cont = tuple(k for k in CONTINUOUS if k.name in knobs)
    cat = next(c for c in CATEGORICAL if c.name == "c0_source")
    A = len(cont) + 1 + n_in
    # tune_seed (2026-11-16): as jobs.job_tune_schedule; warm start from static_t<N>.json
    ts = p.get("tune_seed")
    if ts is not None and not label.endswith(f"_t{int(ts)}"):
        raise ValueError("a re-tuned schedule's label must end in _t<tune_seed>, e.g. sched3_t1")
    rng = np.random.default_rng(4321 + 97 * fid + K if ts is None
                                else [4321 + 97 * fid + K, int(ts)])

    ref = Action()
    ref_z = np.array([k.encode(getattr(ref, k.name)) for k in cont]
                     + [_cat_center(cat, ref.c0_source)] + [0.0] * n_in)
    sf = cell_dir(algo, fid, dim) / ("static_best.json" if ts is None
                                     else f"static_t{int(ts)}.json")
    if sf.exists():
        fs = json.loads(sf.read_text())["fields"]
        st_z = np.array([k.encode(fs[k.name]) for k in cont] + [_cat_center(cat, fs[cat.name])]
                        + ([fs["inrun"][q] for q in ("thr", "kick", "tol")] if n_in else []))
    else:
        st_z = ref_z.copy()
    x0 = np.tile(st_z, K)

    def phases(x):
        if n_in:
            return [dict(_decode_z(cont, cat, x[k * A:(k + 1) * A - n_in]),
                         inrun=dict(zip(("thr", "kick", "tol"),
                                        np.clip(x[(k + 1) * A - n_in:(k + 1) * A], -1, 1)
                                        .tolist())))
                    for k in range(K)]
        return [_decode_z(cont, cat, x[k * A:(k + 1) * A]) for k in range(K)]

    def evaluate(cands, n_runs):
        iids = rng.choice(train_instances(fid), n_runs, replace=False)
        pairs = [(int(i), int(rng.integers(0, 2**31 - 1))) for i in iids]
        tasks = [(fid, iid, dim, seed,
                  {"type": "schedule", "phases": phases(c), "final_segment": "rest",
                   **({"inrun": True} if n_in else {})}, budget)
                 for c in cands for iid, seed in pairs]
        if workers <= 1:
            res = [_run_one(t) for t in tasks]
        else:
            with get_context("spawn").Pool(workers) as pool:
                res = pool.map(_run_one, tasks, chunksize=1)
        return np.array([r["score"] for r in res]).reshape(len(cands), n_runs).mean(axis=1)

    es = CMAES(x0, sigma0, popsize=int(p.get("popsize", 12)),
               seed=fid * 10 + K + (0 if ts is None else 100_003 * int(ts)))
    hist = []
    t0 = time.time()
    for g in range(gens):
        X = es.ask()
        Xc = np.clip(X, -1, 1)
        sc = evaluate(Xc, runs)
        es.tell(sc + np.sum((X - Xc) ** 2, axis=1))
        hist += [(float(v), x) for x, v in zip(Xc, sc)]
    hist.sort(key=lambda t: t[0])
    finalists = [np.clip(es.mean, -1, 1), x0, np.tile(ref_z, K)] + [h[1] for h in hist[:5]]
    names = ["cma_mean", "static_tiled", "ref_tiled"] + [f"best_seen_{i}" for i in range(5)]
    refine = evaluate(finalists, refine_runs)
    b = int(np.argmin(refine))
    out = {"algo": algo, "fid": fid, "dim": dim, "label": label, "phases_k": K,
           "knobs": list(knobs), "phase_rule": "floor(K*used/total_budget) at decision time",
           "phases": phases(finalists[b]), "z": np.clip(finalists[b], -1, 1).tolist(),
           "picked": names[b],
           "refine": [{"name": n, "phases": phases(c), "score_mean": float(v)}
                      for n, c, v in zip(names, finalists, refine)],
           "generations": gens, "runs": runs, "popsize": es.lam, "budget": budget,
           "train_runs_used": gens * es.lam * runs + len(finalists) * refine_runs,
           "seconds": time.time() - t0}
    if ts is not None:
        out["tune_seed"] = int(ts)
    (cell_dir(algo, fid, dim) / f"schedule_{label}.json").write_text(json.dumps(out, indent=1))
    return (f"ues {label}: picked {names[b]} refine={refine[b]:.3f} "
            f"(static_tiled={refine[1]:.3f}, ref={refine[2]:.3f})")
