"""Figure 1: two runs of BIPOP-CMA-ES on BBOB f23 (instance 1, D = 20, budget 10^4 D, default
settings, seeds 1 and 2), with their restarts on the budget axis and the 50 decision points.

    python paper/scripts/two_runs.py        (from the repository root; about a minute)

Writes paper/figures/two_runs.pdf and paper/generated/two_runs.json (restart count seen at each
decision, terminal observation included). Deterministic: the engine, instance and seeds are fixed.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from mhrl import replay  # noqa: E402
from mhrl.env import Episode  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

SEEDS, FID, IID, T = (1, 2), 23, 1, 50
MARK = 30                                   # the decision highlighted in the figure


def counts(seed):
    ep = Episode("bipop", FID, IID, 20, seed, 10000, T)
    o = ep.reset()
    c, done = [replay.restart_count(o)], False
    while not done:
        o, _, done, _ = ep.step(np.zeros(4))
        c.append(replay.restart_count(o))
    return c


data = {s: counts(s) for s in SEEDS}
Path("paper/generated").mkdir(parents=True, exist_ok=True)
Path("paper/generated/two_runs.json").write_text(json.dumps(
    {"engine": "bipop", "fid": FID, "iid": IID, "dim": 20, "budget": "1e4 D", "decisions": T,
     "action": "zeros (default settings)", "restart_count_at_decision": data}, indent=1))

plt.rcParams.update({"font.size": 8, "font.family": "serif", "axes.spines.top": False,
                     "axes.spines.right": False, "axes.spines.left": False,
                     "axes.edgecolor": "#52514e", "xtick.color": "#52514e"})
SHADES = ("#d6e4f5", "#a9c8ec")             # alternating restarts, light ramp of the paper's blue
BLUE, ORANGE, INK = "#2a78d6", "#eb6834", "#0b0b0b"
fig, ax = plt.subplots(figsize=(5.2, 1.9))
for row, s in enumerate(SEEDS):
    y = len(SEEDS) - 1 - row
    c = data[s]
    # restart r spans the decision intervals whose start observation reads r
    start = 0
    for t in range(1, T + 1):
        if t == T or c[t] != c[start]:
            ax.barh(y, (t - start) / T, left=start / T, height=0.56, color=SHADES[c[start] % 2],
                    edgecolor="#fcfcfb", linewidth=1.0)
            if (t - start) / T >= 0.05 and abs((start + t) / 2 - MARK) > 2:  # not under the line
                ax.text((start + t) / 2 / T, y, str(c[start]), ha="center", va="center", fontsize=6.5,
                        color="#52514e")
            start = t
    ax.text(-0.01, y, f"seed {s}", ha="right", va="center", fontsize=8, color=INK)
    ax.annotate(f"restart {c[MARK]}", xy=(MARK / T, y + 0.28), xytext=(MARK / T + 0.035, y + 0.36),
                fontsize=7, color=ORANGE, va="center",
                arrowprops={"arrowstyle": "-", "color": ORANGE, "lw": 0.8})
ax.axvline(MARK / T, color=ORANGE, lw=1.2, zorder=3)
ax.text(MARK / T, len(SEEDS) - 0.25, f"decision {MARK}", ha="center", va="bottom", fontsize=7,
        color=ORANGE)
ax.set_xticks(np.arange(0, 1.01, 0.2))
ax.set_xticks(np.arange(0, 1.0001, 1 / T), minor=True)
ax.tick_params(axis="x", which="minor", length=2, color="#b5b3ad")
ax.set_xlim(0, 1)
ax.set_ylim(-0.5, len(SEEDS) - 0.1)
ax.set_yticks([])
ax.set_xlabel("Budget used (the 50 minor ticks are the decision points)")
fig.tight_layout()
fig.savefig("paper/figures/two_runs.pdf", metadata={"CreationDate": None})
print({s: (data[s][MARK], data[s][-1]) for s in SEEDS})
