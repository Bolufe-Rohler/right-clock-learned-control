"""Run one arm: a policy, evaluated across a suite at a fixed seed set.

    python experiments/run_arm.py --arm REF --policy static \
        --suite cec2013 --d 20 --seeds 25 --out results/d20

One arm = one directory = one `run_metadata.json` plus per-function records.
The record is written BEFORE any work, with `exit_status: "running"`, and
rewritten at the end -- so a job killed by a SLURM timeout is labelled
`timeout` rather than left looking half-finished.

SEEDS COME FROM A BAND, NOT FROM A COUNTER.  `--seeds 25` means the first 25 of
the `final_eval_25` band (900000...), a fixed common set shared by every arm:
common random numbers turn every comparison into a paired one, which is not
optional in the methodology plan.  `--seeds 51 --band cec` uses the 950000 band
for the d = 30 CEC-protocol table.

This runner covers the non-learned arms (REF, VNS, random, static grid points)
and a trained checkpoint.  Stage 1's thousands of static configurations are the
same code with `--policy static --set ...`, one SLURM array task per chunk.

SHARDING.  `--shard i --of n` splits the arm across a SLURM array.  The unit
split is the **(function, seed) work item**, packed by MEASURED cost, not the
function -- because on this suite one function dominates:

    f16  rotated Katsuura     347 s/run    42% of CEC'13 at d = 20
    f9   rotated Weierstrass   63 s/run
    median                    ~12 s/run

f16's 25 seeds alone are 2.4 hours, so no split at function granularity shortens
the array's wall clock: whichever task draws f16 runs for 2.4 h while thirteen
others finish in twenty minutes and idle.  Splitting its SEEDS brings the
makespan to ~0.44 h.  Each sharded task writes its own `records.task<NN>.csv`
and its own `run_metadata.task<NN>.json`, so tasks never collide, and the loader
reads every `records*.csv`.

Both outliers are series-sum functions -- `opfunu` evaluates a 32-term sum per
dimension per call for Katsuura -- so this is a property of the benchmark
implementation, not of the optimizer, and it will not go away.
"""

from __future__ import annotations

import argparse
import json
import time
import traceback
from dataclasses import asdict
from pathlib import Path

import numpy as np

from uescmaes_rl import provenance, results, suites
from uescmaes_rl.cmaes import CMAParams, default_local_optimizer
from uescmaes_rl.restart import (Action, ConditioningPolicy, EpisodeConfig, Policy,
                                 RandomPolicy, StaticPolicy, VNSPolicy, run_episode)

# `confirm` (2026-10-10): fresh seeds for re-testing a selected policy at large
# n, disjoint from every band used for training-time checks (700000), schedule
# extraction (800000) and evaluation (900000, 950000).
BANDS = {"eval25": 900_000, "cec": 950_000, "confirm": 960_000}


def build_suite(name, d, ids=None):
    if name == "cec2013":
        return suites.cec2013_suite(d=d, ids=ids or range(1, 29))
    if name == "bbob":
        return suites.bbob_suite(d=d, ids=ids or range(1, 25))
    if name == "coco":
        return suites.coco_suite(d=d, ids=ids or range(1, 25))
    if name == "handwritten":
        from uescmaes_rl.benchmarks import make_suite
        probs = list(make_suite(d=d))
        # 1-based ids, as EnvFactory reads them for this suite
        return [p for i, p in enumerate(probs) if ids is None or i + 1 in set(ids)]
    raise ValueError(name)


def build_policy(kind, action, checkpoint=None, spec=None, schedule=None):
    if kind == "static":
        return lambda seed: StaticPolicy(action)
    if kind == "vns":
        return lambda seed: VNSPolicy(action)
    if kind == "conditioning":
        return lambda seed: ConditioningPolicy(action)
    if kind == "random":
        return lambda seed: RandomPolicy(np.random.default_rng(seed))
    if kind in ("checkpoint", "checkpoint_stochastic"):
        trainer, sp = load_checkpoint_policy(checkpoint, spec)
        stochastic = kind == "checkpoint_stochastic"
        return lambda seed: Learned(trainer, sp, stochastic=stochastic, seed=seed)
    if kind == "replay":
        return lambda seed: Replay(load_schedule(schedule))
    raise ValueError(kind)


# ------------------------------------------------------------ learned policies
#
# Three ways to run a trained controller, which together separate WHAT it
# learned (methodology plan, Stage 4 audit Z01; ruled in for Stage 2a,
# 2026-10-02):
#
#   checkpoint             deterministic -- the mean action, a function of state
#   checkpoint_stochastic  as trained -- sampled actions, seeded per (episode, step)
#   replay                 open-loop -- the median deterministic action SEQUENCE,
#                          observations ignored (`extract_schedule.py` builds it)
#
# deterministic ~ stochastic >> untrained-stochastic: a learned policy.
# replay ~ deterministic: the policy is a SCHEDULE over the run (expected for a
# specialist on a static function); deterministic >> replay: it also reacts to
# the optimizer's state.


def checkpoint_final_segment(checkpoint):
    """The segment-cap rule a checkpoint was trained under ("cap" if unrecorded)."""
    from uescmaes_rl.ppo import PPOTrainer
    return (PPOTrainer.load(checkpoint).run_config or {}).get("final_segment", "cap")


def load_checkpoint_policy(checkpoint, spec=None):
    from uescmaes_rl.ppo import PPOTrainer
    from uescmaes_rl.actions import ActionSpec
    trainer = PPOTrainer.load(checkpoint)
    authority = (trainer.run_config or {}).get("authority")
    sp = spec or ActionSpec(authority=authority)
    if (sp.n_continuous, sp.logit_sizes) != (trainer.net.n_continuous, trainer.net.logit_sizes):
        raise ValueError("Checkpoint action authority does not match evaluation spec")
    return trainer, sp


class Learned(Policy):
    """A trained controller.  `record` keeps (z, cats, budget fraction) per decision."""

    def __init__(self, trainer, spec, stochastic=False, seed=0, record=False):
        self.trainer, self.spec = trainer, spec
        self.stochastic, self.seed = stochastic, int(seed)
        self.record = record
        self.trace = []
        self.step = 0
        # A checkpoint is run on the inputs it was trained on ("state" only here).
        self.observation_mode = (trainer.run_config or {}).get("observation_mode", "state")

    def reset(self, cfg):
        self.step, self.trace = 0, []

    def act(self, obs_vec, obs, state):
        from uescmaes_rl.observations import controller_input
        o = np.asarray(controller_input(obs_vec, obs, state, self.observation_mode),
                       dtype=np.float32)[None, :]
        if self.stochastic:
            z, cats, _, _, _ = self.trainer.net.act(o, deterministic=False,
                                                    seed=(self.seed, self.step))
        else:
            z, cats, _, _, _ = self.trainer.net.act(o, deterministic=True)
        z = z.numpy()[0]
        ci = [int(c.numpy()[0]) for c in cats]
        if self.record:
            self.trace.append(dict(z=[float(x) for x in z], cats=ci,
                                   budget_frac=state.used / max(1, state.total_budget)))
        self.step += 1
        logits = [np.eye(n)[c] for c, n in zip(ci, self.spec.logit_sizes)] or None
        return self.spec.decode(z, logits)


def load_schedule(path):
    from uescmaes_rl.actions import ActionSpec
    s = json.loads(Path(path).read_text())
    return dict(spec=ActionSpec(authority=s["authority"]), z=s["z"], cats=s["cats"])


class Replay(Policy):
    """Open-loop: decision k gets the k-th scheduled action, whatever it observes.
    Past the end of the schedule the last action is held."""

    def __init__(self, schedule):
        self.s = schedule
        self.k = 0

    def reset(self, cfg):
        self.k = 0

    def act(self, obs_vec, obs, state):
        i = min(self.k, len(self.s["z"]) - 1)
        self.k += 1
        sp = self.s["spec"]
        logits = [np.eye(n)[c] for c, n in zip(self.s["cats"][i], sp.logit_sizes)] or None
        return sp.decode(np.asarray(self.s["z"][i], float), logits)




def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True)
    ap.add_argument("--policy", default="static",
                    choices=("static", "vns", "random", "conditioning", "checkpoint",
                             "checkpoint_stochastic", "replay"))
    ap.add_argument("--checkpoint", default="")
    ap.add_argument("--schedule", default="", help="replay: schedule JSON from extract_schedule.py")
    ap.add_argument("--suite", default="cec2013",
                    choices=("cec2013", "bbob", "coco", "handwritten"))
    ap.add_argument("--d", type=int, default=20)
    ap.add_argument("--functions", default="", help="comma-separated; empty = all")
    ap.add_argument("--budget", type=int, default=0, help="0 -> 10000*d")
    ap.add_argument("--seeds", type=int, default=25)
    ap.add_argument("--band", default="eval25", choices=tuple(BANDS))
    ap.add_argument("--out", default="results")
    ap.add_argument("--set", action="append", default=[],
                    help="override an Action field, e.g. --set c_rel=0.3")
    # Stage-1 experimental factors that are NOT Action fields: the stopping
    # rule lives in CMAParams and the backend is the choice of optimizer class.
    # Both are screened in Stage 1 (methodology plan section 3) and both are
    # provenance fields, because results from two backends are not comparable.
    ap.add_argument("--tol-fun", type=float, default=None,
                    help="CMAParams.tol_fun; default = REF (0.0)")
    ap.add_argument("--backend", default="", choices=("", "PyCMAAdapter", "NumpyCMAES"))
    ap.add_argument("--final-segment", default=None, choices=("cap", "rest"),
                    help="segment-cap rule (EpisodeConfig.final_segment).  Default: a "
                         "checkpoint's or schedule's own training rule; 'cap' for static "
                         "arms (Stage 1's rule)")
    ap.add_argument("--shard", type=int, default=-1,
                    help="SLURM array task id; -1 = not sharded")
    ap.add_argument("--of", type=int, default=0, help="number of array tasks")
    args = ap.parse_args()

    budget = args.budget or 10_000 * args.d
    ids = [int(x) for x in args.functions.split(",") if x] or None
    shard = args.shard if args.shard >= 0 else None
    if shard is not None and args.of <= 0:
        raise SystemExit("--shard requires --of")
    overrides = {}
    for kv in args.set:
        k, _, v = kv.partition("=")
        try:
            overrides[k] = float(v)
        except ValueError:
            overrides[k] = v
    action = Action(**overrides)
    out_dir = Path(args.out) / args.arm

    if args.backend:
        from uescmaes_rl import cmaes as _cmaes
        opt_cls = getattr(_cmaes, args.backend)
        make_opt = opt_cls
    else:
        make_opt = default_local_optimizer
    backend = type(make_opt()).__name__
    if args.backend and backend != args.backend:
        raise SystemExit(f"asked for {args.backend}, got {backend}")
    cma_base = CMAParams() if args.tol_fun is None else CMAParams(tol_fun=args.tol_fun)
    # A learned policy is evaluated under the rule it was trained with unless
    # asked otherwise: the rule is part of the environment it learned.
    final_segment = args.final_segment
    if final_segment is None:
        if args.checkpoint:
            final_segment = checkpoint_final_segment(args.checkpoint)
        elif args.schedule:
            final_segment = json.loads(Path(args.schedule).read_text()).get("final_segment", "cap")
        else:
            final_segment = "cap"

    # `functions` is DELIBERATELY NOT in the hashed config.  Splitting an arm
    # across runs by `--functions` is the supported way to assemble it, and
    # putting the slice in the hash made every piece disagree -- so the report
    # cried MIXED at a correctly-assembled arm, and a real configuration
    # mismatch would have been indistinguishable from the normal case.  The
    # slice is recorded in `extra` instead, beside `shard_functions`.
    resolved = dict(arm=args.arm, policy=args.policy, suite=args.suite,
                    dimension=args.d, budget=budget, seeds=args.seeds,
                    band=args.band, action=asdict(action),
                    episode=asdict(EpisodeConfig(total_budget=budget)) if False else
                    {"total_budget": budget, "initial_segment_frac": 0.05,
                     "max_segments": 60, "window": 3, "min_iterations": 20,
                     # only when it differs, so "cap" arms hash as Stage 1's did
                     **({"final_segment": final_segment} if final_segment != "cap" else {})},
                    tol_fun=cma_base.tol_fun, backend=backend,
                    checkpoint=args.checkpoint or None,
                    schedule=args.schedule or None,
                    schedule_sha256=(__import__("hashlib").sha256(
                        Path(args.schedule).read_bytes()).hexdigest()
                        if args.schedule else None))

    # The suite is built BEFORE the provenance record so the record can name
    # this shard's slice.  A record that cannot say which functions a dead task
    # owned does not let anyone re-queue it.
    suite = build_suite(args.suite, args.d, ids)
    # `work` maps function_id -> the seed INDICES this task owns.  Unsharded,
    # that is every seed of every function.
    work = {str(getattr(p, "fid", p.name)): list(range(args.seeds)) for p in suite}
    if shard is not None and args.of > 1:
        # COST-BALANCED OVER (function, seed), not strided over functions.  At
        # d = 20 CEC'13's f16 (rotated Katsuura) costs 347 s/run against a ~12 s
        # median -- 42% of the suite -- so its 25 seeds alone are 2.4 hours and
        # NO function-level split shortens that.  Splitting its seeds does, and
        # each task writes its own `records.task<NN>.csv` so they cannot clash.
        from uescmaes_rl import design
        if not 0 <= shard < args.of:
            # A 1-based SLURM array (`--array=1-14 --of 14`) would index past
            # the end, and shard 0's work -- which LPT loads with the single
            # most expensive item -- would never run at all.
            raise SystemExit(f"--shard {shard} out of range for --of {args.of}; "
                             f"SLURM arrays must be 0-based (--array=0-{args.of-1})")
        groups = design.balance_work(list(work), args.seeds, args.of)
        mine = {}
        for fid, i in groups[shard]:
            mine.setdefault(fid, []).append(i)
        work = {k: sorted(v) for k, v in mine.items()}
        suite = [p for p in suite if str(getattr(p, "fid", p.name)) in work]
        if not suite:
            print(f"shard {shard}/{args.of}: no work, nothing to do")
            return
    # `--of 1` means "label this record, do not subset": the caller has already
    # chosen the functions with --functions.  Without this, `--shard 1 --of 1`
    # computes `i % 1 == 1`, which is never true, and the task silently does
    # nothing -- the exact failure mode this file's docstring warns about.

    provenance.start(out_dir, arm=args.arm, kind="evaluate", resolved_config=resolved,
                     suite=args.suite, dimension=args.d, budget=budget,
                     backend=backend, repo_root=Path(__file__).resolve().parents[1],
                     shard=shard, n_shards=args.of or None,
                     extra={"requested_functions": ids,
                            "shard_functions": sorted(work,
                                                      key=lambda x: (len(x), x)),
                            "shard_work": {k: len(v) for k, v in
                                           sorted(work.items(),
                                                  key=lambda kv: (len(kv[0]), kv[0]))}})
    status = "failed"
    try:
        make_policy = build_policy(args.policy, action, args.checkpoint or None,
                                   schedule=args.schedule or None)
        base = BANDS[args.band]
        cfg = EpisodeConfig(total_budget=budget, cma_base=cma_base, final_segment=final_segment)
        t0 = time.time()
        with results.RecordWriter(args.out, args.arm, shard=shard) as w:
            for p in suite:
                fid = str(getattr(p, "fid", p.name))
                for i in work[fid]:
                    seed = base + i
                    t1 = time.time()
                    pol = make_policy(seed)
                    r = run_episode(p, dimension=p.d, bound=p.bound,
                                    policy=pol, config=cfg,
                                    rng=np.random.default_rng(seed),
                                    local_optimizer=make_opt())
                    w.write(results.RunRecord(
                        arm=args.arm, suite=args.suite, function_id=fid,
                        dimension=args.d, seed=seed,
                        error=float(r.best_f - p.optimum), best_f=float(r.best_f),
                        evaluations_used=int(r.evaluations_used),
                        segments=len(r.segments), backend=backend,
                        wall_seconds=round(time.time() - t1, 3)))
                print(f"[{time.time()-t0:7.0f}s] {args.arm} {p.name[:34]:34s} done "
                      f"({len(work[fid])} seeds)", flush=True)
        status = "completed"
    except KeyboardInterrupt:
        status = "interrupted"
        raise
    except Exception:
        traceback.print_exc()
        raise
    finally:
        provenance.finish(out_dir, status, shard)
        tag = f" shard {shard}/{args.of}" if shard is not None else ""
        print(f"{args.arm}{tag}: {status}")


if __name__ == "__main__":
    main()

