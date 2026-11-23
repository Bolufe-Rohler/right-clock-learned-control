"""Controllers: anything with reset() and act(obs) -> action."""
import numpy as np

_MODEL_CACHE = {}


class ConstantPolicy:
    """Fixed action for the whole run. Zero action == the algorithm's default."""

    def __init__(self, action):
        self.action = np.asarray(action, dtype=np.float32)

    def reset(self):
        pass

    def act(self, obs):
        return self.action


class SchedulePolicy:
    """Piecewise-constant schedule: actions[i] is used in phase i (equal-length phases)."""

    def __init__(self, actions, n_intervals):
        self.actions = np.asarray(actions, dtype=np.float32)
        self.n_intervals = n_intervals

    def reset(self):
        self.t = 0

    def act(self, obs):
        phase = min(self.t * len(self.actions) // self.n_intervals, len(self.actions) - 1)
        self.t += 1
        return self.actions[phase]


class RecurrentPPOPolicy:
    """Trained RecurrentPPO model. Optional residual control (base + scale * a, clipped)
    and stochastic acting; defaults (base 0, scale 1, deterministic) = v1 behaviour."""

    def __init__(self, model_path, deterministic=True, base_action=None, action_scale=1.0):
        self.base = None if base_action is None else np.asarray(base_action, dtype=np.float32)
        self.scale = float(action_scale)
        if model_path not in _MODEL_CACHE:
            import torch
            from sb3_contrib import RecurrentPPO
            torch.set_num_threads(1)
            _MODEL_CACHE[model_path] = RecurrentPPO.load(model_path, device="cpu")
        self.model = _MODEL_CACHE[model_path]
        self.deterministic = deterministic

    def reset(self):
        self.state = None
        self.start = np.ones((1,), dtype=bool)

    def act(self, obs):
        a, self.state = self.model.predict(obs[None, :], state=self.state,
                                           episode_start=self.start,
                                           deterministic=self.deterministic)
        self.start = np.zeros((1,), dtype=bool)
        a = a[0]
        if self.base is not None or self.scale != 1.0:
            base = self.base if self.base is not None else 0.0
            a = np.clip(base + self.scale * a, -1.0, 1.0)
        return a


def make_policy(spec, n_intervals):
    """spec: {"type": "default"} | {"type": "constant", "action": [...]}
             | {"type": "schedule", "actions": [[...], ...]} | {"type": "rppo", "path": ..., ["deterministic", "base_action", "action_scale"]}"""
    t = spec["type"]
    if t == "default":
        return None  # resolved by caller (needs ACTION_DIM)
    if t == "constant":
        return ConstantPolicy(spec["action"])
    if t == "schedule":
        return SchedulePolicy(spec["actions"], n_intervals)
    if t == "rppo":
        return RecurrentPPOPolicy(spec["path"], spec.get("deterministic", True),
                                  spec.get("base_action"), spec.get("action_scale", 1.0))
    raise ValueError(f"unknown policy type {t}")
