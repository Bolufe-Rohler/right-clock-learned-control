"""Train TensorFlow PPO on CPU; resume at the last completed update.

--updates is the TOTAL target, including updates already in a checkpoint.
--resume auto continues OUT/checkpoint.npz if present; --resume PATH branches
from another checkpoint. Algorithm/environment options must match on resume;
worker count and output directory may change.
"""
from __future__ import annotations

import argparse
import json
import signal
import time
from pathlib import Path

import numpy as np
from uescmaes_rl.env import EnvFactory
from uescmaes_rl.policy_net import NetConfig, set_cpu_threads, tf
from uescmaes_rl.ppo import PPOConfig, PPOTrainer
from uescmaes_rl.rollout import make_collector


FLOOR = 1e-12
SOLVED = 1e-8        # CEC'13's success threshold


def exploration_at(update, explore):
    """(entropy coefficient or None, log-std cap or None) before `update`.

    `explore` is None for the constant schedule (2a-2c: the entropy coefficient
    stays as configured, the noise width is learned freely).  The annealed
    schedule (Stage 2d) is identical before `start`; from `start` to `end` the
    entropy coefficient and an upper cap on log std move linearly to their
    final values; after `end` they hold there.  A pure function of the update
    number, so a resumed run applies exactly what an uninterrupted one did."""
    if not explore:
        return None, None
    a, b = explore["start"], explore["end"]
    if update < a:
        return explore["entropy_start"], None
    f = 1.0 if update >= b else (update - a) / max(1, b - a)
    ent = explore["entropy_start"] + f * (explore["entropy_final"] - explore["entropy_start"])
    cap = explore["cap_start"] + f * (explore["cap_final"] - explore["cap_start"])
    return ent, cap


def det_eval_summary(eps):
    """Deterministic-policy results on the fixed evaluation seeds."""
    errs = np.array([float(e["info"]["error"]) for e in eps])
    r = -np.log10(np.maximum(errs, FLOOR))
    by_fn = {}
    for e, x in zip(eps, r):
        by_fn.setdefault(str(e["info"].get("problem", "?")), []).append(float(x))
    return dict(n=int(len(errs)), solved=int((errs <= SOLVED).sum()),
                R_mean=float(r.mean()), R_med=float(np.median(r)),
                err_med=float(np.median(errs)),
                R_by_fn={k: float(np.mean(v)) for k, v in sorted(by_fn.items())})


def balanced_seeds(band, n_functions, per_fn):
    """The first seeds from `band` on which `suite_sampler` draws each of the
    n_functions exactly `per_fn` times -- a deterministic check that covers
    every training function (16 plain seeds leave some of 21 out).  It mirrors
    UESCMAESEnv.reset: the first draw of default_rng(seed) picks the problem."""
    counts, seeds, s = [0] * n_functions, [], int(band)
    while min(counts) < per_fn:
        i = int(np.random.default_rng(s).integers(0, n_functions))
        if counts[i] < per_fn:
            counts[i] += 1
            seeds.append(s)
        s += 1
    return seeds


def knob_means(eps, spec):
    """Mean EXECUTED value of each controlled knob over the batch, in knob units."""
    if not spec.n_continuous:
        return {}
    z = np.tanh(np.concatenate([np.asarray(e["u"], float).reshape(-1, spec.n_continuous)
                                for e in eps]))
    return {k.name: float(np.mean([k.decode(v) for v in z[:, i]]))
            for i, k in enumerate(spec.continuous)}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--suite", default="bbob", choices=("bbob", "cec2013", "handwritten"))
    ap.add_argument("--d", type=int, default=20)
    ap.add_argument("--functions", default="1,2,8,15,20")
    ap.add_argument("--budget", type=int, default=0, help="0 -> 10000*d")
    ap.add_argument("--reward", default="log_improvement")
    ap.add_argument("--authority", default="", help="comma-separated knobs; empty = all")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--updates", type=int, default=100)
    ap.add_argument("--episodes-per-update", type=int, default=16)
    ap.add_argument("--width", type=int, default=128)
    ap.add_argument("--depth", type=int, default=2)
    ap.add_argument("--lr", type=float, default=3e-4)
    ap.add_argument("--entropy-coef", type=float, default=0.01)
    ap.add_argument("--init", default="mid", choices=("mid", "ref"),
                    help="initial policy mean: mid-range knobs (original) or REF")
    ap.add_argument("--final-segment", default=None, choices=("cap", "rest"),
                    help="at the 60-segment cap: 'rest' gives the last decision all the "
                         "remaining budget (default for NEW runs, ruled 2026-10-07); 'cap' "
                         "ends the episode there (everything trained before).  A resume "
                         "inherits the checkpoint's rule")
    # Stage 2d: annealed exploration.  "const" (default) is 2a-2c's behaviour.
    ap.add_argument("--explore", default="const", choices=("const", "anneal"))
    ap.add_argument("--anneal-start", type=int, default=300)
    ap.add_argument("--anneal-end", type=int, default=750)
    ap.add_argument("--entropy-final", type=float, default=0.0)
    ap.add_argument("--log-std-cap-start", type=float, default=0.0)
    ap.add_argument("--log-std-final", type=float, default=-2.3,
                    help="final upper cap on log std (pre-squash); -2.3 = std 0.1")
    # Stage 2d: the DETERMINISTIC policy on fixed seeds every N updates, plus a
    # snapshot of the policy at that point.  0 = off.
    ap.add_argument("--det-eval-every", type=int, default=0)
    ap.add_argument("--det-eval-seeds", type=int, default=16)
    ap.add_argument("--det-eval-band", type=int, default=700_000,
                    help="first environment seed; disjoint from schedule extraction "
                         "(800000+) and held-out evaluation (900000+)")
    ap.add_argument("--det-eval-per-fn", type=int, default=0,
                    help="instead of --det-eval-seeds: this many seeds per training "
                         "function, chosen deterministically from the band (multi-function runs)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default="runs/train")
    ap.add_argument("--resume", default="", help="auto or a TensorFlow checkpoint path")
    args = ap.parse_args()
    if args.updates < 1 or args.episodes_per_update < 1 or args.workers < 1:
        ap.error("updates, episodes-per-update and workers must be positive")
    if args.explore == "anneal" and not 0 <= args.anneal_start < args.anneal_end:
        ap.error("--anneal-start must be >= 0 and below --anneal-end")
    if args.det_eval_every < 0 or args.det_eval_seeds < 1 or args.det_eval_per_fn < 0:
        ap.error("--det-eval-every / --det-eval-per-fn must be >= 0 and --det-eval-seeds >= 1")
    set_cpu_threads(1)
    functions = [int(x) for x in args.functions.split(",") if x]
    budget = args.budget or 10_000 * args.d
    authority = tuple(x for x in args.authority.split(",") if x) or None
    out = Path(args.out)
    checkpoint = out / "checkpoint.npz"
    resume = checkpoint if args.resume == "auto" else Path(args.resume) if args.resume else None
    if args.resume == "auto" and not checkpoint.exists():
        resume = None
    if not args.resume and any((out / f).exists() for f in ("checkpoint.npz", "checkpoint.pt", "meta.json", "log.jsonl")):
        ap.error("output contains an existing run; use --resume auto or a new --out")
    if args.resume == "auto" and resume is None and any((out / f).exists() for f in ("checkpoint.pt", "meta.json", "log.jsonl")):
        ap.error("existing run has no TensorFlow checkpoint; use a new --out")

    if (resume is not None and resume.resolve() != checkpoint.resolve()
            and any((out / f).exists() for f in ("checkpoint.npz", "meta.json", "log.jsonl"))):
        ap.error("resuming into another directory requires a fresh --out")

    # The segment-cap rule is part of the environment, so of the experiment.  A
    # checkpoint without the key was trained under "cap" (everything before
    # 2026-10-07); a fresh run defaults to "rest"; a resume inherits.
    trainer = PPOTrainer.load(resume) if resume is not None else None
    if args.final_segment is None:
        final_segment = ((trainer.run_config or {}).get("final_segment", "cap")
                         if trainer is not None else "rest")
    else:
        final_segment = args.final_segment
    make_env = EnvFactory(suite=args.suite, d=args.d, functions=tuple(functions),
                          budget=budget, reward=args.reward, authority=authority,
                          final_segment=final_segment)
    probe = make_env()
    probe.reset(seed=args.seed)
    obs_dim = int(np.prod(probe.observation_shape))
    mu_bias = cat_bias = None
    if args.init == "ref":
        # The untrained policy is REF plus exploration: continuous means at REF,
        # categorical heads on REF's choice with p = 0.8 (ActionSpec.ref_init_biases).
        mu_bias, cat_bias = probe.spec.ref_init_biases()
        mu_bias = mu_bias or None
        cat_bias = cat_bias or None
    # Canonical experiment identity, persisted alongside optimizer/RNG state.
    run_config = dict(suite=args.suite, d=args.d, functions=functions, budget=budget,
                      reward=args.reward, authority=list(authority) if authority else None,
                      seed=args.seed, episodes_per_update=args.episodes_per_update,
                      width=args.width, depth=args.depth, lr=args.lr, entropy_coef=args.entropy_coef,
                      init=args.init)
    if final_segment != "cap":
        # Only written when it differs from the old behaviour, so every run_config
        # from before the rule existed still compares equal on resume.
        run_config["final_segment"] = final_segment
    # Same rule for the Stage 2d options: absent = the old behaviour.
    explore = None
    if args.explore == "anneal":
        explore = dict(start=args.anneal_start, end=args.anneal_end,
                       entropy_start=args.entropy_coef, entropy_final=args.entropy_final,
                       cap_start=args.log_std_cap_start, cap_final=args.log_std_final)
        run_config["explore"] = explore
    det_eval = None
    if args.det_eval_every:
        det_eval = dict(every=args.det_eval_every, seeds=args.det_eval_seeds,
                        band=args.det_eval_band)
        if args.det_eval_per_fn:
            det_eval["per_fn"] = args.det_eval_per_fn
        run_config["det_eval"] = det_eval
    if resume is not None:
        if trainer.run_config != run_config:
            ap.error("resume configuration differs from checkpoint; repeat the original experiment options")
        if trainer.collector_state is None:
            ap.error("checkpoint lacks collector state and cannot resume training")
        if (trainer.net.obs_dim, trainer.net.n_continuous, trainer.net.logit_sizes) != (
                obs_dim, probe.spec.n_continuous, probe.logit_sizes):
            ap.error("checkpoint architecture does not match environment")
    else:
        trainer = PPOTrainer(obs_dim, probe.spec.n_continuous, probe.logit_sizes,
            PPOConfig(episodes_per_update=args.episodes_per_update, lr=args.lr,
                      entropy_coef=args.entropy_coef, seed=args.seed),
            NetConfig(width=args.width, depth=args.depth, mu_bias_init=mu_bias,
                      cat_bias_init=cat_bias))
    collector = make_collector(make_env, args.workers, seed=args.seed)
    if trainer.collector_state is not None:
        collector.load_state_dict(trainer.collector_state)
    out.mkdir(parents=True, exist_ok=True)
    # Checkpoint history is authoritative: discard an uncommitted log tail left
    # by a termination between an update and its atomic checkpoint replacement.
    (out / "log.jsonl").write_text("".join(json.dumps(r) + "\n" for r in trainer.history))
    meta = dict(vars(args), budget=budget, final_segment=final_segment, obs_dim=obs_dim,
                n_continuous=probe.spec.n_continuous, logit_sizes=list(probe.logit_sizes),
                framework="tensorflow", tensorflow_version=tf.__version__, run_config=run_config)
    (out / "meta.json").write_text(json.dumps(meta, indent=2))
    trainer.save(checkpoint, collector, run_config)  # recoverable even before update 0
    stopping = False

    def stop_after_update(signum, frame):
        nonlocal stopping
        stopping = True

    signals = [signal.SIGTERM]
    if hasattr(signal, "SIGUSR1"):
        signals.append(signal.SIGUSR1)
    previous = {s: signal.signal(s, stop_after_update) for s in signals}
    elapsed = trainer.history[-1]["t"] if trainer.history else 0.0
    t0 = time.monotonic()
    print(f"TensorFlow {tf.__version__} | obs {obs_dim} | {args.workers} workers | "
          f"final segment: {final_segment} | "
          f"starting update {trainer.updates}/{args.updates}", flush=True)
    try:
        with (out / "log.jsonl").open("a") as log:
            while trainer.updates < args.updates and not stopping:
                update = trainer.updates
                ent_coef, cap = exploration_at(update, explore)
                trainer.set_exploration(ent_coef, cap)
                eps = collector.collect(trainer.net, args.episodes_per_update)
                stats = trainer.update(eps)
                # Re-project after the update too, so what is logged, checkpointed
                # and evaluated also respects the cap (the gradient step can push
                # log std a hair above it; the next collection is capped anyway).
                trainer.set_exploration(None, cap)
                rets = [e["return"] for e in eps]
                errs = [e["info"]["error"] for e in eps]
                # Per function: functions differ by ~5 decades, so the pooled
                # ret_mean carries ~0.9 decades of noise per update from the
                # function draw alone (diagnosis 2026-10-01).  Learning is read here.
                by_fn = {}
                for e in eps:
                    by_fn.setdefault(str(e["info"].get("problem", "?")), []).append(e["return"])
                row = dict(update=update, t=elapsed + time.monotonic() - t0,
                           ret_mean=float(np.mean(rets)), ret_med=float(np.median(rets)),
                           err_med=float(np.median(errs)), episodes=trainer.episodes_seen,
                           ret_by_fn={k: float(np.mean(v)) for k, v in sorted(by_fn.items())},
                           n_by_fn={k: len(v) for k, v in sorted(by_fn.items())},
                           log_std=[float(x) for x in trainer.net.log_std.numpy()],
                           knob_mean=knob_means(eps, probe.spec),
                           # Per function: a multi-function policy that recognises the
                           # function plays DIFFERENT settings on each (2b).
                           knob_mean_by_fn={f: knob_means(
                               [e for e in eps if str(e["info"].get("problem", "?")) == f],
                               probe.spec) for f in sorted(by_fn)},
                           **stats)
                if explore:
                    row.update(entropy_coef=float(trainer.entropy_coef.numpy()),
                               log_std_cap=cap)
                snapshot = None
                if det_eval and trainer.updates % det_eval["every"] == 0:
                    seeds = (balanced_seeds(det_eval["band"], len(functions), det_eval["per_fn"])
                             if det_eval.get("per_fn") else
                             [det_eval["band"] + i for i in range(det_eval["seeds"])])
                    row["det_eval"] = dict(after_updates=trainer.updates, **det_eval_summary(
                        collector.collect_seeds(trainer.net, seeds, deterministic=True)))
                    snapshot = out / "snapshots" / f"u{trainer.updates:04d}.npz"
                trainer.history.append(row)
                if snapshot is not None:
                    # Before the checkpoint: a stop in between redoes this update
                    # and rewrites an identical snapshot, never leaves one missing.
                    trainer.save(snapshot, collector, run_config)
                trainer.save(checkpoint, collector, run_config)
                log.write(json.dumps(row) + "\n")
                log.flush()
                if update % 5 == 0 or trainer.updates == args.updates or stopping:
                    print(f"[{row['t']:7.0f}s] update {update:4d} return {row['ret_mean']:8.3f} "
                          f"median error {row['err_med']:10.3e} kl {row['approx_kl']:.4f}", flush=True)
                if "det_eval" in row:
                    de = row["det_eval"]
                    print(f"           deterministic after {de['after_updates']} updates: "
                          f"solved {de['solved']}/{de['n']}, mean R {de['R_mean']:.2f}", flush=True)
    finally:
        collector.close()
        for s, handler in previous.items():
            signal.signal(s, handler)
    if stopping:
        print("Stopped at an update boundary; resume with --resume auto.", flush=True)


if __name__ == "__main__":
    main()
