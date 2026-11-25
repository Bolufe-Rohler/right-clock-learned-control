"""Open-loop replay of learned controllers (analytics paper, rungs R3 and R1'; 2026-11-16).

study plan, campaign 1. The source policy is first evaluated on the
EXTRACTION band (mhrl/bands.py: training-distribution instances, fresh seeds; never a test set),
deterministic (<src>) and sampled (<src>_stoch). The replay arms are built only from those
trajectories and are then evaluated, like every other rung, on the confirmation bands.

Labels (never reused for anything else):
  rpmed_<src>    R3a  per-decision median of <src>'s deterministic actions (UES: median z per
                      continuous knob, most frequent choice per categorical head; ties -> lowest
                      index). Decision k of a test run plays entry min(k, len - 1): a run longer
                      than the table holds the last entry. Observations are ignored.
  rpmedb_<src>   R3a with a budget-fraction clock (UES only; sensitivity check): at a decision
                      with budget fraction f, the last entry whose median budget fraction is <= f.
  rpyoke_<src>   R3b  yoked replay: test run i replays the full action sequence of extraction
                      run (i mod n) of <src>_stoch, holding its last action past its end. Keeps the
                      action distribution, the within-run structure and the noise; removes the
                      link to the state.
  rpmean_<src>   R1'  the time-average of <src>'s deterministic actions over every decision taken
                      on the extraction band (pooled; UES categoricals: the most frequent choice),
                      held constant.
<src> is a deterministic label of the same cell (e.g. ppo_res_e10_s3_tf, ppo_g12_s3).

Campaign 2 (2026-11-18, X1 knob-level partial replay; mhrl engines with ledger.KNOB_GROUPS only).
The policy runs closed loop, but the knobs of one group take recorded values instead of its own:
  prin_<src>     deterministic <src>; in-run knobs (ledger.KNOB_GROUPS[algo]["in"]) replaced by
                      the rpmed table's entries for those knobs (decision index clock, last held)
  prrs_<src>     the same for the restart-level knobs (["rs"])
  prinyk_<src>   sampled <src>_stoch; in-run knobs yoked to extraction run i mod n of <src>_stoch
  prrsyk_<src>   sampled; restart-level knobs yoked
Hypothesis H predicts prin < <src> and prrs ~ <src> wherever <src> beats its own replay.

What is replayed: mhrl engines (lshade, jso, bipop, bipopa) the APPLIED action
(clip(base + scale * tanh(u), -1, 1) for residual arms; stored as act64, float64); every engine
casts the action to float64 in set_action, so the replay is exact. UES: the policy's own
coordinates (z in [-1, 1] per continuous knob, the index per categorical head), decoded by the
same ActionSpec the policy uses; decisions are per restart segment, so the clock is the segment
index (rpmedb: budget fraction).
"""
import hashlib
import json

import numpy as np

PREFIXES = ("rpmed", "rpmedb", "rpyoke", "rpmean", "prin", "prrs", "prinyk", "prrsyk",
            "rpev", "prinev", "prrsev")  # rpev: event-clock replay, engine ues13 only (mhrl/ues_inrun.py, X5)
PARTIAL = {"prin": ("in", False), "prrs": ("rs", False),  # kind -> (knob group, yoked/sampled)
           "prinyk": ("in", True), "prrsyk": ("rs", True)}


def parse(label):
    """(kind, source label) for a replay label, else None."""
    head, sep, src = str(label).partition("_")
    if sep and head in PREFIXES and src:
        return head, src
    return None


def is_replay(label):
    return parse(label) is not None


# ------------------------------------------------------------------ campaign 2 helpers (2026-11-18)
def base_at(base, t, n_intervals):
    """The residual base at decision t: a constant (1-D) or a per-phase schedule (2-D, phases of
    equal length, phase = min(t * P // n_intervals, P - 1): exactly SchedulePolicy's rule)."""
    if base.ndim == 1:
        return base
    P = len(base)
    return base[min(t * P // n_intervals, P - 1)]


RESTART_FEATURE = -6   # BIPOP / BIPOP-aCMA observation: min(n_restarts / 20, 1)
RESTART_CAP = 20


def restart_count(o):
    return min(int(round(float(o[RESTART_FEATURE]) * RESTART_CAP)), RESTART_CAP)


def terminal_restart_count(obs, i, L):
    """Restart count in run i's terminal observation obs[i, L] (None if not recorded)."""
    if L < obs.shape[1] and np.all(np.isfinite(obs[i, L])):
        return restart_count(obs[i, L])
    return None


def event_tables(obs, act64, in_idx, rs_idx):
    """Restart-clock tables (campaign 4, 2026-11-20) from a source's extraction runs.
    obs: [N, T+1, d] observations (decision t sees obs[:, t]; obs[:, T] is the terminal one);
    act64: [N, T, A] applied actions.
    table_in[r][c] = median over runs of the in-run knobs at the c-th decision of restart r;
    table_rs[k] = median over runs of the restart-level knobs in effect when restart k began
    (the action of the last decision before it); restart counts capped at RESTART_CAP.

    2026-11-23 (found in external review): a restart that begins after a run's last decision
    is visible only in the terminal observation. It now enters table_rs too; before, its
    restart-level setting was missing, and the replay played the previous restart's."""
    cells, rs = {}, {}
    for i, a in enumerate(unpad(act64)):
        L = len(a)
        r_prev, c = None, 0
        rt = [restart_count(obs[i, t]) for t in range(L)]
        for t in range(L):
            c = 0 if rt[t] != r_prev else c + 1
            r_prev = rt[t]
            cells.setdefault((rt[t], c), []).append(a[t][in_idx])
        r_end = terminal_restart_count(obs, i, L)
        top = max(rt + ([r_end] if r_end is not None else [])) if rt else 0
        for k in range(1, top + 1):
            before = [t for t in range(L) if rt[t] < k]
            if before:
                rs.setdefault(k, []).append(a[before[-1]][rs_idx])
    table_in = {}
    for (r, c) in sorted(cells):
        table_in.setdefault(str(r), []).append(np.median(np.stack(cells[(r, c)]), axis=0).tolist())
    allrs = [a[t][rs_idx] for a in unpad(act64) for t in range(len(a))]
    table_rs = [np.median(np.stack(allrs), axis=0).tolist() if allrs else []]
    for k in range(1, max(rs) + 1 if rs else 1):
        table_rs.append(np.median(np.stack(rs[k]), axis=0).tolist() if k in rs else table_rs[-1])
    return table_in, table_rs


def _event_row(table_in, r, c):
    keys = sorted(int(k) for k in table_in)
    below = [k for k in keys if k <= r]
    rows = table_in[str(below[-1] if below else keys[0])]
    return rows[min(c, len(rows) - 1)]


def apply_override(a, override, t, o=None, ev=None):
    """Partial replay (X1): the policy's applied action with the masked knobs replaced by the
    table's entry for decision t (the last entry held past the table's end).
    Event clock (campaign 4): override["clock"] == "event" replaces the in-run knobs by
    table_in[r][c] (r = restarts so far, from the observation o; c = decisions since r last
    changed, kept in ev) and the restart-level knobs by table_rs[r + 1], the value the next
    restart will read."""
    if override is None:
        return a
    if override.get("clock") == "event":
        r = restart_count(o)
        if ev.get("r") != r:
            ev["r"], ev["c"] = r, 0
        else:
            ev["c"] += 1
        a = np.array(a, dtype=np.float64)
        if override.get("in_idx"):
            a[override["in_idx"]] = np.asarray(_event_row(override["table_in"], r, ev["c"]))
        if override.get("rs_idx") and override["table_rs"] and len(override["table_rs"][0]):
            tr = override["table_rs"]
            a[override["rs_idx"]] = np.asarray(tr[min(r + 1, len(tr) - 1)])
        return a
    a = np.array(a, dtype=np.float64)
    mask = np.asarray(override["mask"], dtype=bool)
    tab = override["table"]
    a[mask] = np.asarray(tab[min(t, len(tab) - 1)], dtype=np.float64)[mask]
    return a


# ------------------------------------------------------------------ tables (pure functions)
def median_table(seqs):
    """seqs: one (T_i, A) array per run, unpadded. Entry k = median over the runs with T_i > k."""
    T = max(len(s) for s in seqs)
    return np.array([np.median(np.stack([s[k] for s in seqs if len(s) > k]), axis=0)
                     for k in range(T)], dtype=np.float64)


def mode_table(seqs, sizes):
    """Categorical analogue: seqs one (T_i, H) int array per run; entry k, head h = the most
    frequent choice among runs with T_i > k (ties -> the lowest index)."""
    T = max(len(s) for s in seqs)
    out = np.zeros((T, len(sizes)), dtype=np.int64)
    for k in range(T):
        rows = np.stack([s[k] for s in seqs if len(s) > k])
        for h, n in enumerate(sizes):
            out[k, h] = int(np.argmax(np.bincount(rows[:, h], minlength=n)))
    return out


def mean_row(seqs):
    """Pooled time-average over every decision of every run (R1')."""
    return np.concatenate(seqs, axis=0).astype(np.float64).mean(axis=0, keepdims=True)


def mode_row(seqs, sizes):
    rows = np.concatenate(seqs, axis=0)
    return np.array([[int(np.argmax(np.bincount(rows[:, h], minlength=n)))
                      for h, n in enumerate(sizes)]], dtype=np.int64)


def unpad(arr, valid=None):
    """Per-run sequences from a (runs, T, ...) array padded with NaN (or with -1 when valid is
    given as the companion float array that marks real decisions)."""
    ref = arr if valid is None else valid
    out = []
    for i in range(arr.shape[0]):
        r = ref[i].reshape(ref.shape[1], -1) if ref.ndim > 2 else ref[i][:, None]
        n = int(np.sum(~np.all(np.isnan(r), axis=1))) if r.size else 0
        out.append(np.asarray(arr[i, :n]))
    return out


def _sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _nonempty(seqs, what):
    if not seqs or any(len(s) == 0 for s in seqs):
        raise ValueError(f"{what}: a source run has no recorded decision; nothing to replay")
    return seqs


def _load_source(algo, fid, dim, label):
    """The extraction-band trajectory of a source label (and its eval json, the completion mark)."""
    from .config import cell_dir
    d = cell_dir(algo, fid, dim) / "extraction"
    ev, tr = d / f"eval_{label}.json", d / f"traj_{label}.npz"
    if not (ev.exists() and tr.exists()):
        raise FileNotFoundError(f"replay source {algo}/{fid}/{label}: no extraction-band "
                                f"evaluation at {d} (run stage B first)")
    with np.load(tr) as z:
        data = {k: z[k] for k in z.files}
    meta = {"label": label, "band": "extraction", "file": f"extraction/traj_{label}.npz",
            "sha256": _sha(tr), "n_runs": int(len(data["iid"]))}
    return data, meta


def _check_source(kind, src):
    if src.endswith("_stoch"):
        raise ValueError(f"replay source must be the deterministic label, got {src} "
                         "(rpyoke reads <src>_stoch itself)")
    if kind == "rpmedb":
        raise ValueError("rpmedb (budget clock) is defined for UES only; the mhrl engines decide "
                         "at fixed budget fractions, where index and budget clocks coincide")


# ------------------------------------------------------------------ mhrl engines
def mhrl_tasks(algo, fid, dim, label, pairs, budget_factor, n_intervals):
    """(controller summary for the eval json, task tuples for evaluate.run_tasks)."""
    kind, src = parse(label)
    _check_source(kind, src)
    if kind in EVENT:
        return _event_tasks(algo, fid, dim, kind, src, pairs, budget_factor, n_intervals)
    if kind in PARTIAL:
        return _partial_tasks(algo, fid, dim, kind, src, label, pairs, budget_factor, n_intervals)
    if kind == "rpyoke":
        data, meta = _load_source(algo, fid, dim, src + "_stoch")
        seqs = _nonempty(unpad(data["act64"]), label)
        spec = {"type": "replay_yoked", "kind": kind, "source": meta,
                "rule": "test run i replays extraction run i mod n of the sampled policy"}
        tasks = [(algo, fid, iid, dim, seed,
                  {"type": "replay", "table": seqs[i % len(seqs)].tolist()},
                  budget_factor, n_intervals, True)
                 for i, (iid, seed) in enumerate(pairs)]
        return spec, tasks
    data, meta = _load_source(algo, fid, dim, src)
    seqs = _nonempty(unpad(data["act64"]), label)
    table = median_table(seqs) if kind == "rpmed" else mean_row(seqs)
    spec = {"type": "replay", "kind": kind, "table": table.tolist(), "source": meta}
    tasks = [(algo, fid, iid, dim, seed, spec, budget_factor, n_intervals, True)
             for iid, seed in pairs]
    return spec, tasks


EVENT = {"rpev": ("in", "rs"), "prinev": ("in",), "prrsev": ("rs",)}  # campaign 4


def _event_tasks(algo, fid, dim, kind, src, pairs, budget_factor, n_intervals):
    """Campaign 4 (2026-11-20, H' for BIPOP / BIPOP-aCMA): replay on the restart clock. rpev =
    every knob from the tables (the policy's own output is discarded); prinev / prrsev = only
    the in-run / restart-level group, the rest closed-loop. Deterministic source only."""
    from .jobs import resolve_controller
    from .ledger import KNOB_GROUPS
    if algo not in KNOB_GROUPS or algo not in ("bipop", "bipopa"):
        raise ValueError(f"restart-clock replay is defined for BIPOP / BIPOP-aCMA, not {algo}")
    g = KNOB_GROUPS[algo]
    data, meta = _load_source(algo, fid, dim, src)
    table_in, table_rs = event_tables(data["obs"], data["act64"], g["in"], g["rs"])
    groups = EVENT[kind]
    override = {"clock": "event",
                "in_idx": g["in"] if "in" in groups else [],
                "rs_idx": g["rs"] if "rs" in groups else [],
                "table_in": table_in, "table_rs": table_rs}
    pol = resolve_controller(algo, fid, dim, src)
    summary = {"type": "restart_clock_replay", "kind": kind, "groups": list(groups),
               "policy": pol, "source": meta, "table_in": table_in, "table_rs": table_rs,
               "restart_cap": RESTART_CAP}
    spec = {**pol, "override": override}
    return summary, [(algo, fid, iid, dim, seed, spec, budget_factor, n_intervals, True)
                     for iid, seed in pairs]


def partial_mask(algo, kind):
    from .algorithms import get_algorithm
    from .ledger import KNOB_GROUPS
    if algo not in KNOB_GROUPS:
        raise ValueError(f"partial replay ({kind}) needs ledger.KNOB_GROUPS[{algo!r}]")
    mask = np.zeros(get_algorithm(algo).ACTION_DIM, dtype=bool)
    mask[KNOB_GROUPS[algo][PARTIAL[kind][0]]] = True
    return mask


def _partial_tasks(algo, fid, dim, kind, src, label, pairs, budget_factor, n_intervals):
    from .jobs import resolve_controller
    group, yoked = PARTIAL[kind]
    mask = partial_mask(algo, kind).tolist()
    pol = resolve_controller(algo, fid, dim, src + "_stoch" if yoked else src)
    summary = {"type": "partial_replay", "kind": kind, "group": group, "mask": mask,
               "policy": pol}
    if yoked:
        data, meta = _load_source(algo, fid, dim, src + "_stoch")
        seqs = _nonempty(unpad(data["act64"]), label)
        summary.update(source=meta, rule="test run i: masked knobs from extraction run i mod n "
                                         "of the sampled policy, the rest from the live policy")
        tasks = [(algo, fid, iid, dim, seed,
                  {**pol, "override": {"mask": mask, "table": seqs[i % len(seqs)].tolist()}},
                  budget_factor, n_intervals, True)
                 for i, (iid, seed) in enumerate(pairs)]
        return summary, tasks
    data, meta = _load_source(algo, fid, dim, src)
    table = median_table(_nonempty(unpad(data["act64"]), label))
    summary.update(source=meta, table=table.tolist())
    spec = {**pol, "override": {"mask": mask, "table": table.tolist()}}
    return summary, [(algo, fid, iid, dim, seed, spec, budget_factor, n_intervals, True)
                     for iid, seed in pairs]


def eval_one(algo, fid, iid, dim, seed, spec, budget_factor, n_intervals, keep_traj):
    """One run of an mhrl engine under a replayed action table (same output as evaluate._run_one)."""
    from .env import Episode
    from .evaluate import run_score
    table = np.asarray(spec["table"], dtype=np.float64)
    ep = Episode(algo, fid, iid, dim, seed, budget_factor, n_intervals)
    obs = ep.reset()
    O, A, R = [obs], [], []
    done, info, t = False, {"solved": False, "log_err": ep.cur_log_err, "nfe": 0}, 0
    while not done:
        a = table[min(t, len(table) - 1)].copy()
        obs, r, done, info = ep.step(a)
        A.append(a); R.append(r); O.append(obs)
        t += 1
    out = {"fid": fid, "iid": iid, "seed": seed,
           "final_log_err": info["log_err"], "solved": bool(info["solved"]),
           "nfe": int(info["nfe"]), "budget": ep.budget,
           "score": run_score(info["log_err"], info["solved"], info["nfe"], ep.budget),
           "curve": np.array(ep.curve, dtype=np.float64)}
    if keep_traj:
        out.update(obs=np.array(O, np.float32), act=np.array(A, np.float32),
                   rew=np.array(R, np.float32), act64=np.array(A, np.float64))
    return out


# ------------------------------------------------------------------ UES-CMA-ES
def ues_checkpoint_config(fid, dim, src):
    """authority and final_segment of a UES checkpoint, read from its metadata (no TensorFlow)."""
    from .config import model_dir
    ck = model_dir("ues", fid, dim, src) / "checkpoint.npz"
    if not ck.exists():
        raise FileNotFoundError(f"no checkpoint at {ck}")
    with np.load(ck, allow_pickle=False) as blob:
        rc = json.loads(str(blob["metadata"])).get("run_config") or {}
    return rc.get("authority"), rc.get("final_segment", "cap")


def _ues_seqs(data, label):
    z = _nonempty(unpad(data["act"]), label)
    cats = unpad(data["act_cats"], valid=data["act"])
    frac = unpad(data["act_budget_frac"])
    return z, cats, frac


def ues_tasks(fid, dim, label, pairs, budget):
    kind, src = parse(label)
    if src.endswith("_stoch"):
        raise ValueError("replay source must be the deterministic label")
    from .ues_bridge import _ensure_path
    _ensure_path()
    from uescmaes_rl.actions import ActionSpec
    authority, final_segment = ues_checkpoint_config(fid, dim, src)
    sizes = list(ActionSpec(authority=authority).logit_sizes)
    base = {"type": "replay", "authority": authority, "final_segment": final_segment}
    if kind == "rpyoke":
        data, meta = _load_source("ues", fid, dim, src + "_stoch")
        z, cats, frac = _ues_seqs(data, label)
        spec = {"type": "replay_yoked", "kind": kind, "source": meta, "authority": authority,
                "final_segment": final_segment, "clock": "index",
                "rule": "test run i replays extraction run i mod n of the sampled policy"}
        tasks = []
        for i, (iid, seed) in enumerate(pairs):
            j = i % len(z)
            s = dict(base, z=z[j].astype(np.float64).tolist(), cats=cats[j].tolist(),
                     frac=frac[j].astype(np.float64).tolist(), clock="index")
            tasks.append((fid, iid, dim, seed, s, budget))
        return spec, tasks
    data, meta = _load_source("ues", fid, dim, src)
    z, cats, frac = _ues_seqs(data, label)
    if kind in ("rpmed", "rpmedb"):
        zt = median_table([s.astype(np.float64) for s in z])
        ct = mode_table(cats, sizes) if sizes else np.zeros((len(zt), 0), np.int64)
        ft = np.maximum.accumulate(median_table([f[:, None].astype(np.float64)
                                                 for f in frac])[:, 0])
    else:  # rpmean
        zt = mean_row(z)
        ct = mode_row(cats, sizes) if sizes else np.zeros((1, 0), np.int64)
        ft = np.zeros(1)
    spec = dict(base, kind=kind, z=zt.tolist(), cats=ct.tolist(), frac=ft.tolist(),
                clock="budget" if kind == "rpmedb" else "index", source=meta)
    return spec, [(fid, iid, dim, seed, spec, budget) for iid, seed in pairs]


def ues_replay_policy(spec):
    """A uescmaes_rl Policy that plays a z/cats table (index or budget-fraction clock) and keeps a
    trace in the format of run_arm.Learned (z, cats, budget_frac per decision)."""
    from uescmaes_rl.actions import ActionSpec
    from uescmaes_rl.restart import Policy

    class ReplayPolicy(Policy):
        def __init__(self, s):
            self.sp = ActionSpec(authority=s["authority"])
            self.z = np.asarray(s["z"], dtype=np.float64)
            self.cats = [list(map(int, c)) for c in s["cats"]]
            self.frac = np.asarray(s["frac"], dtype=np.float64)
            self.clock = s.get("clock", "index")
            if self.clock not in ("index", "budget"):
                raise ValueError(f"unknown clock {self.clock}")
            self.k, self.trace = 0, []

        def reset(self, cfg):
            self.k, self.trace = 0, []

        def act(self, obs_vec, obs, state):
            f = state.used / max(1, state.total_budget)
            n = len(self.z)
            if self.clock == "index":
                i = min(self.k, n - 1)
            else:
                i = max(0, int(np.searchsorted(self.frac, f, side="right")) - 1)
            self.k += 1
            ci = self.cats[i] if self.cats else []
            logits = [np.eye(m)[c] for c, m in zip(ci, self.sp.logit_sizes)] or None
            self.trace.append(dict(z=[float(x) for x in self.z[i]], cats=list(ci),
                                   budget_frac=f))
            return self.sp.decode(self.z[i], logits)

    return ReplayPolicy(spec)


def play_table(algo, fid, iid, dim, seed, override, budget_factor, n_intervals):
    """Table-only player (2026-11-25): run the engine with every knob taken from a full replay
    table (an override whose indices cover all knobs, on either clock), without any network.
    The evaluator's full replay arms compute the policy's forward pass and then override every
    component; this gives the same actions and therefore the same runs
    (tests/test_restart_clock.py checks it on identical seeds). Partial replays still need the
    live policy."""
    from .algorithms import get_algorithm
    from .env import Episode
    from .evaluate import run_score
    n = get_algorithm(algo).ACTION_DIM
    idx = set(override.get("in_idx", [])) | set(override.get("rs_idx", [])) | set(
        np.flatnonzero(override.get("mask", np.zeros(n, bool))).tolist())
    if idx != set(range(n)):
        raise ValueError("play_table needs a full replay (every knob from the table)")
    ep = Episode(algo, fid, iid, dim, seed, budget_factor, n_intervals)
    o = ep.reset()
    done, t, ev = False, 0, {}
    info = {"solved": False, "log_err": ep.cur_log_err, "nfe": 0}
    while not done:
        a = apply_override(np.zeros(n), override, t, o, ev)
        o, _, done, info = ep.step(a)
        t += 1
    return {"fid": fid, "iid": iid, "seed": seed, "final_log_err": info["log_err"],
            "solved": bool(info["solved"]), "nfe": int(info["nfe"]), "budget": ep.budget,
            "score": run_score(info["log_err"], info["solved"], info["nfe"], ep.budget),
            "curve": np.array(ep.curve, dtype=np.float64)}
