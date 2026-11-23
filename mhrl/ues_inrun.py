"""Engine "ues13": UES-CMA-ES with in-run knobs (X5, 2026-11-19).

The engine is uescmaes_rl/inrun.py (vendored copy, external/uescmaes-rl): every segment's UES
and CMA-ES runs stop at a checkpoint every 2 % of the total budget and ask the controller for
the in-run knobs (thr: threshold multiplier, kick: CMA-ES step-size kick, tol: CMA-ES
tolerance scale); segment decisions carry the ten g12 structural knobs plus the levels of thr
and tol. Results live in their own cells (cell_dir("ues13", ...)), so every label of the
first campaign means the same thing here:

  default              REF, in-run knobs neutral (= ues "default" exactly)
  static, static_t<N>  tuned constant over 13 knobs (job tune_static, algo ues13)
  sched3, sched3_t<N>  tuned three-phase schedule over 13 knobs (phase = floor(3 used / T)
                       at decision time, checkpoints included)
  ppo_g13_s<N>[_stoch] trained controller (job train_ues, algo ues13)
  replays of a trained controller <src> (extraction band trajectories):
    rpmed_<src>    median per decision index (all decisions in order)    R3a
    rpev_<src>     median per (segment, checkpoint within segment): the event clock
    rpyoke_<src>   run i replays extraction run i mod n of <src>_stoch   R3b
    rpmean_<src>   per-dimension mean over the decisions where it acts   R1'
    prin_<src> / prrs_<src>       deterministic policy; in-run / structural dimensions
                                  replaced by the rpmed table (decision index clock)
    prinyk_<src> / prrsyk_<src>   sampled policy; that group yoked to extraction run i mod n
    prinev_<src> / prrsev_<src>   as prin / prrs, the table on the event clock (rpev's)
"""
from __future__ import annotations

import json
import time

import numpy as np

from .config import cell_dir, model_dir

ALGO = "ues13"
KIND = {"segment": 0, "ues": 1, "cma": 2}
N_IN = 3


def _path():
    from .ues_bridge import _ensure_path
    _ensure_path()


def _base_spec(authority=None):
    from uescmaes_rl.actions import ActionSpec
    from uescmaes_rl.inrun import InRunSpec
    return InRunSpec(ActionSpec(authority=authority))


def resolve(fid, dim, label):
    from .ues_bridge import resolve as resolve12
    if label == "default" or label == "static" or label.startswith(("static_t", "sched")):
        if label == "default":
            s = {"type": "ref", "final_segment": "rest"}
        else:
            f = cell_dir(ALGO, fid, dim) / ("static_best.json" if label == "static" else
                                            f"{label}.json" if label.startswith("static_t")
                                            else f"schedule_{label}.json")
            d = json.loads(f.read_text())
            s = ({"type": "schedule", "phases": d["phases"]} if label.startswith("sched")
                 else {"type": "static", "fields": d["fields"]})
            s["final_segment"] = "rest"
        return dict(s, inrun=True)
    stoch = label.endswith("_stoch")
    variant = label[: -len("_stoch")] if stoch else label
    ck = model_dir(ALGO, fid, dim, variant) / "checkpoint.npz"
    if not ck.exists():
        raise FileNotFoundError(f"no checkpoint at {ck}")
    if not (ck.parent / "inrun.json").exists():
        raise ValueError(f"{ck} is not an in-run (ues13) controller")
    from .ues_bridge import _load_experiment
    run_arm = _load_experiment("run_arm")
    return {"type": "checkpoint", "checkpoint": str(ck), "stochastic": stoch, "inrun": True,
            "final_segment": run_arm.checkpoint_final_segment(str(ck))}


# ------------------------------------------------------------------ policies
def _split_fields(fields):
    f = dict(fields)
    inr = f.pop("inrun", None) or {"thr": 0.0, "kick": 0.0, "tol": 0.0}
    return f, inr


class _Recorder:
    def _rec(self, kind, z, cats, frac):
        self.trace.append(dict(kind=kind, z=[float(v) for v in z], cats=list(cats),
                               budget_frac=float(frac), segment=self.segment,
                               checkpoint=self.ck))


class StaticInRun(_Recorder):
    """Constant structural Action and constant in-run knobs (a K = 1 schedule)."""

    def __init__(self, phases):
        from dataclasses import replace
        from uescmaes_rl.restart import Action
        self.phases = []
        for ph in phases:
            f, inr = _split_fields(ph)
            self.phases.append((replace(Action(), **f), inr))

    def reset(self, cfg):
        self.total, self.trace, self.segment, self.ck = cfg.total_budget, [], 0, 0

    def _phase(self, frac):
        K = len(self.phases)
        return self.phases[min(K - 1, int(K * frac))]

    def act(self, window, observation, state):
        frac = state.used / max(1, self.total)
        a, inr = self._phase(frac)
        self.segment, self.ck = self.segment + 1, 0
        return a, {"thr": inr["thr"], "tol": inr["tol"]}

    def act_inrun(self, req):
        from uescmaes_rl.inrun import FEATURES
        self.ck += 1
        return dict(self._phase(float(req.features[FEATURES.index("budget_frac")]))[1])


class TablePolicy(_Recorder):
    """Plays a table of 13-dim z (+ categorical choices) and records like LearnedInRun.

    clock "index": row min(t, n-1) at the t-th decision (all kinds, in order);
    clock "event": row for (segment s, checkpoint c), s and c clipped to what the table has.
    With `net` set, the policy acts and only `mask` dimensions come from the table
    (partial replay); otherwise the whole decision comes from the table."""

    def __init__(self, spec):
        _path()
        self.sp = _base_spec(spec.get("authority"))
        self.clock = spec.get("clock", "index")
        if self.clock == "event":
            self.ev = {int(s): (np.asarray(t["z"], float), [list(map(int, c)) for c in t["cats"]])
                       for s, t in spec["table"].items()}
        else:
            self.z = np.asarray(spec["z"], dtype=float)
            self.cats = [list(map(int, c)) for c in spec["cats"]]
        self.mask = (np.asarray(spec["mask"], bool) if spec.get("mask") is not None else None)
        self.net = None
        if spec.get("policy") is not None:
            from .ues_bridge import _load_experiment
            run_arm = _load_experiment("run_arm")
            from uescmaes_rl.inrun import LearnedInRun
            p = spec["policy"]
            trainer, _ = run_arm.load_checkpoint_policy(p["checkpoint"], spec=self.sp)
            self.net = LearnedInRun(trainer.net, self.sp, stochastic=p["stochastic"],
                                    seed=int(spec.get("seed", 0)))

    def reset(self, cfg):
        self.total, self.trace, self.segment, self.ck, self.t = cfg.total_budget, [], 0, 0, 0
        if self.net is not None:
            self.net.reset(cfg)

    def _row(self):
        if self.clock == "event":
            S = max(self.ev)
            zt, ct = self.ev[min(self.segment, S)] if min(self.segment, S) in self.ev else \
                self.ev[max(k for k in self.ev if k <= self.segment)]
            i = min(self.ck, len(zt) - 1)
            return zt[i], (ct[i] if ct else [])
        i = min(self.t, len(self.z) - 1)
        return self.z[i], (self.cats[i] if self.cats else [])

    def _decide(self, kind, z_pol, c_pol, frac):
        zt, ct = self._row()
        if self.net is None:
            z, c = np.asarray(zt, float), list(ct)
        else:
            z = np.where(self.mask[:len(z_pol)], zt, z_pol)
            # categorical heads belong to the structural group
            c = list(ct) if (kind == "segment" and self.mask[0]) else list(c_pol)
        self._rec(kind, z, c, frac)
        self.t += 1
        return z, c

    def act(self, window, observation, state):
        self.segment, self.ck = self.segment + 1, 0
        frac = state.used / max(1, self.total)
        zp = cp = None
        if self.net is not None:
            self.net.act(window, observation, state)
            zp, cp = np.asarray(self.net.trace[-1]["z"]), self.net.trace[-1]["cats"]
        z, c = self._decide("segment", zp, cp, frac)
        logits = [np.eye(m)[k] for k, m in zip(c, self.sp.logit_sizes)] or None
        return self.sp.decode_segment(z, logits)

    def act_inrun(self, req):
        from uescmaes_rl.inrun import FEATURES
        self.ck += 1
        zp = cp = None
        if self.net is not None:
            self.net.act_inrun(req)
            zp, cp = np.asarray(self.net.trace[-1]["z"]), self.net.trace[-1]["cats"]
        z, _ = self._decide(req.phase, zp, cp,
                            float(req.features[FEATURES.index("budget_frac")]))
        return self.sp.split(z)[1]


_NET_CACHE = {}


def make_policy(spec, seed):
    _path()
    t = spec["type"]
    if t == "ref":
        return StaticInRun([{}])
    if t == "static":
        return StaticInRun([spec["fields"]])
    if t == "schedule":
        return StaticInRun(spec["phases"])
    if t == "table":
        return TablePolicy(dict(spec, seed=seed))
    if t == "checkpoint":
        from uescmaes_rl.inrun import LearnedInRun
        key = spec["checkpoint"]
        if key not in _NET_CACHE:
            from .ues_bridge import _load_experiment
            from uescmaes_rl.ppo import PPOTrainer
            trainer = PPOTrainer.load(key)
            _NET_CACHE[key] = (trainer, _base_spec((trainer.run_config or {}).get("authority")))
        trainer, sp = _NET_CACHE[key]
        return LearnedInRun(trainer.net, sp, stochastic=spec.get("stochastic", False), seed=seed)
    raise ValueError(f"ues13: unknown controller type {t!r}")


def run_one(args):
    """ues_bridge._run_one for the in-run engine; same output keys plus the decision kinds."""
    from .ues_bridge import N_CURVE, TARGET, CountingProblem
    fid, iid, dim, seed, spec, budget = args
    if spec["type"] in ("checkpoint", "table"):
        from uescmaes_rl.policy_net import set_cpu_threads
        set_cpu_threads(1)
    from uescmaes_rl.cmaes import default_local_optimizer
    from uescmaes_rl.inrun import run_episode_inrun
    from uescmaes_rl.restart import EpisodeConfig
    prob = CountingProblem(fid, iid, dim, budget)
    pol = make_policy(spec, seed)
    cfg = EpisodeConfig(total_budget=budget, final_segment=spec["final_segment"])
    t0 = time.time()
    r = run_episode_inrun(prob, dimension=dim, bound=prob.bound, policy=pol, config=cfg,
                          rng=np.random.default_rng(seed),
                          local_optimizer=default_local_optimizer())
    err = max(float(r.best_f) - prob.optimum, 0.0)
    solved = prob.hit_nfe is not None
    final_log_err = float(np.log10(max(err, TARGET)))
    score = -8.0 - (1.0 - prob.hit_nfe / budget) if solved else final_log_err
    curve = list(prob.curve)
    last = curve[-1][1] if curve else final_log_err
    while len(curve) < N_CURVE:
        curve.append((prob._marks[len(curve)], last))
    curve = [(0, float("nan"))] + curve
    tr = getattr(pol, "trace", [])
    return {"fid": fid, "iid": iid, "seed": seed, "final_log_err": final_log_err,
            "solved": bool(solved), "nfe": int(prob.hit_nfe or prob.nfe), "budget": budget,
            "score": score, "curve": np.array(curve, dtype=np.float64),
            "segments": len(r.segments), "seconds": time.time() - t0,
            "act": np.array([t["z"] for t in tr], np.float32) if tr else np.zeros((0, 0), np.float32),
            "act_budget_frac": np.array([t["budget_frac"] for t in tr], np.float32),
            "act_cats": np.array([t["cats"] for t in tr], np.int64) if tr else
            np.zeros((0, 0), np.int64),
            "act_kind": [KIND[t["kind"]] for t in tr],
            "act_seg": [t["segment"] for t in tr], "act_ck": [t["checkpoint"] for t in tr]}


# ------------------------------------------------------------------ replays
PREFIXES = ("rpmed", "rpev", "rpyoke", "rpmean", "prin", "prrs", "prinyk", "prrsyk",
            "prinev", "prrsev")  # partial replays on the event clock


def _source(fid, dim, label):
    from .replay import _load_source
    return _load_source(ALGO, fid, dim, label)


def _runs(data):
    """Per extraction run: (z [T, 13], cats [T, H], kind [T], seg [T], ck [T])."""
    out = []
    for i in range(len(data["iid"])):
        kind = data["act_kind"][i]
        T = int(np.sum(kind >= 0))
        out.append((data["act"][i, :T].astype(float), data["act_cats"][i, :T],
                    kind[:T], data["act_seg"][i, :T], data["act_ck"][i, :T]))
    return [r for r in out if len(r[0])]


def _median_rows(rows_z, rows_c, sizes):
    z = np.median(np.stack(rows_z), axis=0)
    c = [int(np.argmax(np.bincount(np.asarray(col, int), minlength=n)))
         for col, n in zip(np.stack(rows_c).T, sizes)] if sizes else []
    return z, c


def _index_table(runs, sizes):
    T = max(len(r[0]) for r in runs)
    zt, ct = [], []
    for t in range(T):
        have = [r for r in runs if len(r[0]) > t]
        z, c = _median_rows([r[0][t] for r in have], [r[1][t] for r in have], sizes)
        zt.append(z)
        ct.append(c)
    return np.array(zt), ct


def _event_table(runs, sizes):
    keys = sorted({(int(s), int(c)) for r in runs for s, c in zip(r[3], r[4])})
    table = {}
    for s in sorted({k[0] for k in keys}):
        zs, cs = [], []
        for c in sorted(k[1] for k in keys if k[0] == s):
            rows = [(r[0][j], r[1][j]) for r in runs for j in range(len(r[0]))
                    if r[3][j] == s and r[4][j] == c]
            z, cc = _median_rows([x[0] for x in rows], [x[1] for x in rows], sizes)
            zs.append(z.tolist())
            cs.append(cc)
        table[str(s)] = {"z": zs, "cats": cs}
    return table


def _mean_live(runs, n_struct, sizes):
    """R1': each dimension's mean over the decisions where it acts; categorical modes over the
    segment decisions."""
    from uescmaes_rl.inrun import live_mask
    kinds = {0: "segment", 1: "ues", 2: "cma"}
    A = runs[0][0].shape[1]
    s, w = np.zeros(A), np.zeros(A)
    for r in runs:
        for z, k in zip(r[0], r[2]):
            m = live_mask(kinds[int(k)], n_struct, 0)[:A]
            s += m * z
            w += m
    z = np.where(w > 0, s / np.maximum(w, 1), 0.0)
    seg_c = [r[1][j] for r in runs for j in range(len(r[0])) if r[2][j] == 0]
    _, c = _median_rows([np.zeros(1)] * len(seg_c), seg_c, sizes) if seg_c else (None, [])
    return z, c


def replay_tasks(fid, dim, label, pairs, budget):
    from .replay import parse
    kind, src = parse(label)
    if kind not in PREFIXES:
        raise ValueError(f"ues13: unknown replay {label}")
    if src.endswith("_stoch"):
        raise ValueError("replay source must be the deterministic label")
    pol = resolve(fid, dim, src)
    _path()
    from uescmaes_rl.ppo import PPOTrainer
    authority = (PPOTrainer.load(pol["checkpoint"]).run_config or {}).get("authority")
    sp = _base_spec(authority)
    sizes = list(sp.logit_sizes)
    base = {"type": "table", "inrun": True, "authority": authority,
            "final_segment": pol["final_segment"]}
    yoked = kind in ("rpyoke", "prinyk", "prrsyk")
    data, meta = _source(fid, dim, src + "_stoch" if yoked else src)
    runs = _runs(data)
    if not runs:
        raise RuntimeError(f"{label}: the source's extraction runs recorded no decisions")
    mask = None
    if kind.startswith("pr"):
        mask = np.zeros(sp.n_continuous, bool)
        if kind.startswith("prin"):
            mask[sp.n_struct:] = True
        else:
            mask[:sp.n_struct] = True
        pspec = resolve(fid, dim, src + "_stoch" if yoked else src)
        base.update(mask=mask.tolist(), policy={"checkpoint": pspec["checkpoint"],
                                                "stochastic": yoked})
    summary = dict(base, kind=kind, source=meta)
    if yoked:
        tasks = []
        for i, (iid, seed) in enumerate(pairs):
            r = runs[i % len(runs)]
            tasks.append((fid, iid, dim, seed,
                          dict(base, clock="index", z=r[0].tolist(),
                               cats=np.asarray(r[1]).tolist()), budget))
        summary["rule"] = "test run i replays extraction run i mod n of the sampled policy"
        return summary, tasks
    if kind in ("rpev", "prinev", "prrsev"):
        spec = dict(base, clock="event", table=_event_table(runs, sizes))
    elif kind == "rpmean":
        z, c = _mean_live(runs, sp.n_struct, sizes)
        spec = dict(base, clock="index", z=[z.tolist()], cats=[c])
    else:  # rpmed, prin, prrs: the median per decision index
        z, c = _index_table(runs, sizes)
        spec = dict(base, clock="index", z=z.tolist(), cats=c)
    summary.update({k: v for k, v in spec.items() if k in ("clock", "z", "cats", "table")})
    return summary, [(fid, iid, dim, seed, spec, budget) for iid, seed in pairs]
