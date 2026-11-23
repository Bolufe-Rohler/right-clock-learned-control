"""CPU episode collection with worker-independent stochastic trajectories.

Only NumPy weight arrays and an architecture dictionary cross process pipes;
TensorFlow models are constructed inside each spawned worker. Results return
in episode-index order, so changing worker count also preserves minibatches.
"""
from __future__ import annotations

import os
import traceback
import numpy as np
from uescmaes_rl.policy_net import ActorCritic, set_cpu_threads


def run_episode_with(net, env, seed, deterministic=False):
    obs, info = env.reset(seed=seed)
    if info.get("terminated_immediately"):
        raise ValueError("Episode budget produced no controller decisions")
    ep = {k: [] for k in ("obs", "u", "cats", "logp", "value", "reward")}
    masked = hasattr(env, "live_mask")   # 2026-11-19 (X5): in-run checkpoints
    if masked:
        ep["mask"], ep["kind"] = [], []
    while True:
        step = len(ep["reward"])
        o = np.asarray(obs, np.float32)[None, :]
        if masked:
            m = env.live_mask()
            ep["mask"].append(m)
            ep["kind"].append(env.kind())
            z, cats, logp, v, u = net.act_masked(o, m[None, :], deterministic=deterministic,
                                                 seed=(seed, step))
        else:
            z, cats, logp, v, u = net.act(o, deterministic=deterministic, seed=(seed, step))
        ep["obs"].append(np.asarray(obs, np.float32))
        ep["u"].append(u.numpy()[0])
        ep["cats"].append([int(c.numpy()[0]) for c in cats])
        ep["logp"].append(float(logp.numpy()[0]))
        ep["value"].append(float(v.numpy()[0]))
        obs, r, term, trunc, info = env.step(
            z.numpy()[0],
            [np.eye(n)[int(c.numpy()[0])] for c, n in zip(cats, env.logit_sizes)] or None)
        ep["reward"].append(float(r))
        if term or trunc:
            break
    ep.update(info=info, **{"return": float(np.sum(ep["reward"]))})
    return ep


def episode_seed(base_seed: int, index: int) -> int:
    return (int(base_seed) * 1_000_003 + int(index) * 2_654_435_761) % (2 ** 31 - 1)


class _CollectorState:
    def state_dict(self):
        return {"seed": self.seed, "index": self.index}

    def load_state_dict(self, state):
        if int(state["seed"]) != self.seed or int(state["index"]) < 0:
            raise ValueError("Collector checkpoint has a different seed or invalid index")
        self.index = int(state["index"])


class SerialCollector(_CollectorState):
    def __init__(self, make_env, seed=0):
        self.env = make_env()
        self.seed = int(seed)
        self.index = 0

    def collect(self, net, n_episodes, deterministic=False):
        out = [run_episode_with(net, self.env, episode_seed(self.seed, i), deterministic)
               for i in range(self.index, self.index + n_episodes)]
        self.index += n_episodes
        return out

    def collect_seeds(self, net, seeds, deterministic=True):
        """Episodes on EXPLICIT environment seeds, in order.  Does not touch the
        training stream: the episode index (and so every later training
        episode) is unchanged.  Used for evaluation during training."""
        return [run_episode_with(net, self.env, int(s), deterministic) for s in seeds]

    def close(self):
        pass


def _worker(make_env, conn, seed):
    try:
        # Slurm USR1 is a learner stop request; workers finish their episodes.
        import signal
        if hasattr(signal, "SIGUSR1"):
            signal.signal(signal.SIGUSR1, signal.SIG_IGN)
        set_cpu_threads(1)
        env = make_env()
        net, arch = None, None
        while True:
            msg = conn.recv()
            if msg[0] == "close":
                break
            # items: (key, environment seed) pairs.  Training sends
            # (index, episode_seed(seed, index)); evaluation sends explicit seeds.
            _, new_arch, weights, items, deterministic = msg
            if net is None or arch != new_arch:
                net = ActorCritic.from_architecture(new_arch)
                arch = new_arch
            net.set_weights(weights)
            out = [(k, run_episode_with(net, env, s, deterministic)) for k, s in items]
            conn.send(("ok", out))
    except (EOFError, BrokenPipeError):
        pass
    except Exception:
        conn.send(("error", traceback.format_exc()))
    finally:
        conn.close()


class ParallelCollector(_CollectorState):
    def __init__(self, make_env, n_workers=None, seed=0):
        import multiprocessing as mp
        self.ctx = mp.get_context("spawn")
        self.n = max(1, (os.cpu_count() or 2) - 1) if n_workers is None else int(n_workers)
        if self.n < 1:
            raise ValueError("n_workers must be positive")
        self.seed, self.index = int(seed), 0
        self.parents, self.procs = [], []
        for _ in range(self.n):
            parent, child = self.ctx.Pipe()
            p = self.ctx.Process(target=_worker, args=(make_env, child, self.seed), daemon=True)
            p.start()
            child.close()
            self.parents.append(parent)
            self.procs.append(p)

    def collect(self, net, n_episodes, deterministic=False):
        items = [(i, episode_seed(self.seed, i))
                 for i in range(self.index, self.index + n_episodes)]
        out = self._run(net, items, deterministic)
        self.index += n_episodes
        return out

    def collect_seeds(self, net, seeds, deterministic=True):
        """Episodes on EXPLICIT environment seeds, in order; the training
        stream (episode index) is untouched.  Evaluation during training."""
        return self._run(net, list(enumerate(int(s) for s in seeds)), deterministic)

    def _run(self, net, items, deterministic):
        chunks = [items[i::self.n] for i in range(self.n)]
        for parent, chunk in zip(self.parents, chunks):
            if chunk:
                parent.send(("collect", net.architecture(), net.get_weights(), chunk, deterministic))
        out = []
        for parent, chunk, proc in zip(self.parents, chunks, self.procs):
            if not chunk:
                continue
            while not parent.poll(1):
                if not proc.is_alive():
                    raise RuntimeError(f"Rollout worker exited with code {proc.exitcode}")
            try:
                status, payload = parent.recv()
            except EOFError as exc:
                raise RuntimeError("Rollout worker closed its pipe") from exc
            if status != "ok":
                raise RuntimeError(f"Rollout worker failed:\n{payload}")
            out.extend(payload)
        return [ep for _, ep in sorted(out, key=lambda item: item[0])]

    def close(self):
        for parent in self.parents:
            try:
                parent.send(("close",))
            except (BrokenPipeError, EOFError, OSError):
                pass
        for p in self.procs:
            p.join(timeout=5)
            if p.is_alive():
                p.terminate()
                p.join(timeout=5)
        for parent in self.parents:
            parent.close()


def make_collector(make_env, n_workers=1, seed=0):
    if n_workers < 1:
        raise ValueError("n_workers must be positive")
    return (SerialCollector(make_env, seed) if n_workers == 1
            else ParallelCollector(make_env, n_workers, seed))
