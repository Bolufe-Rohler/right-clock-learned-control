"""Every number and figure of sections 5-6, computed from the analysis tables.

    python paper/scripts/stats_figures.py        (from the repository root)

Reads analytics/results4/ (campaigns 1-4: every cell and arm) and writes
paper/generated/stats.md (the counts cited in the text), paper/generated/map.tex (the function x
engine table) and paper/figures/*.pdf. A cell "shows" an effect when at least two of its three
training seeds have the 95% interval on that side of zero; tuned-only comparisons have one row.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

R = Path("analytics/results4")
OUT = Path("paper/generated")
FIG = Path("paper/figures")
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

g = pd.read_csv(R / "gains.csv")
g = g[g.band == "confirmation"].copy()
g["pos"], g["neg"] = g.dR_lo > 0, g.dR_hi < 0
arms = pd.read_csv(R / "arms.csv")
arms = arms[arms.band == "confirmation"]
costs = pd.read_csv(R / "costs.csv")
td = pd.read_csv(R / "time_dependence.csv")
x5 = pd.read_csv(R / "x5_vs_g12.csv")
x5 = x5[x5.band == "confirmation"]

BIP = ["bipop", "bipopa"]
RES = ["bipop", "bipopa", "lshade", "jso"]
C1_RES = set(costs[costs.recipe == "ppo_res_e10"].cell)            # 24 campaign-1 residual cells
X4 = {f"lshade_f{f}_d20" for f in range(15, 25)}
C1_RES -= X4
NAMES = {15: "f15 Rastrigin", 16: "f16 Weierstrass", 17: "f17 Schaffer F7", 18: "f18 Schaffer F7 ill",
         19: "f19 Griewank-Rosenbrock", 20: "f20 Schwefel", 21: "f21 Gallagher 101",
         22: "f22 Gallagher 21", 23: "f23 Katsuura", 24: "f24 Lunacek bi-Rastrigin"}


def short(cell):
    return cell.replace("_d20", "").replace("cec22_f", "CEC F").replace("_f", " f").replace("_", " ")


def view(comp, recipe, cells=None, algos=None):
    d = g[(g.comparison == comp) & (g.recipe == recipe)]
    if algos is not None:
        d = d[d.algo.isin(algos)]
    if cells is not None:
        d = d[d.cell.isin(cells)]
    single = recipe == "-"
    v = d.groupby("cell").agg(pos=("pos", "sum"), neg=("neg", "sum"), mean=("dR", "mean"), n=("dR", "size"))
    need = 1 if single else 2
    v["show_pos"], v["show_neg"] = v.pos >= need, v.neg >= need
    return v


lines = []


def report(title, comp, recipe, cells=None, algos=None):
    v = view(comp, recipe, cells, algos)
    up = sorted(short(c) for c in v[v.show_pos].index)
    dn = sorted(short(c) for c in v[v.show_neg].index)
    lines.append(f"- **{title}** `{comp}` [{recipe}] n={len(v)} cells: up {len(up)} {up}; down {len(dn)} {dn}; "
                 f"mean {v['mean'].mean():+.3f}")
    return v


# ---------------------------------------------------------------- campaign 1
lines.append("## Campaign 1 (confirmation band)")
U = sorted(costs[costs.recipe == "ppo_g12"].cell)
for comp in ("configuration", "schedule_tuned"):
    report("UES tuned", comp, "-", cells=U)
for comp in ("discovery", "feedback_det", "feedback_sampled", "policy_mean", "beyond_mean", "vs_bar_det",
             "vs_best10_det"):
    report("UES ppo_g12", comp, "ppo_g12", cells=U)
for rec in ("ppo_res_e10", "ppo_res_lstm"):
    for comp in ("discovery", "feedback_det", "feedback_sampled", "beyond_mean", "vs_bar_det",
                 "vs_best10_det"):
        report(f"residual {rec}", comp, rec, cells=C1_RES)
for comp in ("configuration", "schedule_tuned"):
    report("residual tuned", comp, "-", cells=C1_RES)

# ---------------------------------------------------------------- campaign 2
lines.append("\n## Campaign 2")
B22 = sorted(c for c in C1_RES if c.split("_")[0] in BIP)
for rec in ("ppo_res_e10", "ppo_res_lstm"):
    for comp in ("partial_in_det", "partial_rs_det", "partial_in_sampled", "partial_rs_sampled"):
        report(f"X1 {rec}", comp, rec, cells=B22)
X3 = sorted(costs[costs.recipe == "ppo_ressched_e10"].cell)
for rec in ("ppo_res_e10", "ppo_res_lstm", "ppo_ressched_e10"):
    for comp in ("vs_bar_det", "vs_best10_det", "vs_schedule_det"):
        report(f"X3 cells {rec}", comp, rec, cells=X3)
for comp in ("feedback_det", "discovery"):
    report("X3 ressched", comp, "ppo_ressched_e10", cells=X3)
for rec in ("ppo_res_e10", "ppo_res_lstm"):
    for comp in ("feedback_det", "discovery", "beyond_mean", "vs_bar_det", "vs_best10_det"):
        report(f"X4 {rec}", comp, rec, cells=sorted(X4))
lines.append("\n### X2 time dependence (median between-index share)")
td["cat"] = np.select([td.algo == "ues", td.algo == "ues13", td.algo.isin(BIP)],
                      ["UES g12", "UES+in-run", "BIPOP-" + td.group.astype(str)], "DE")
for cat, x in td.groupby("cat"):
    lines.append(f"- {cat}: median {x.between_index_share.median():.2f} (n knob x arm = {len(x)})")
u13 = td[td.algo == "ues13"]
lines.append(f"- UES+in-run structural knobs (0-8): {u13[u13.knob < 9].between_index_share.median():.2f}; "
             f"in-run (9-11): {u13[u13.knob >= 9].between_index_share.median():.2f}")

# ---------------------------------------------------------------- campaign 3 (X5)
lines.append("\n## Campaign 3 (UES with in-run knobs)")
U13 = sorted(costs[costs.recipe == "ppo_g13"].cell)
for comp in ("configuration", "schedule_tuned"):
    report("ues13 tuned", comp, "-", cells=U13)
for comp in ("discovery", "feedback_det", "event_clock", "feedback_event_det", "partial_in_det",
             "partial_rs_det", "partial_in_event_det", "partial_rs_event_det", "vs_bar_det",
             "vs_best10_det", "beyond_mean"):
    report("ues13 ppo_g13", comp, "ppo_g13", cells=U13)
xc = x5.groupby("fid").agg(pos=("dR_lo", lambda s: int((s > 0).sum())),
                           neg=("dR_hi", lambda s: int((s < 0).sum())), mean=("dR", "mean"))
lines.append(f"- g13 - g12 (det): up {[int(f) for f in xc[xc.pos >= 2].index]} down "
             f"{[int(f) for f in xc[xc.neg >= 2].index]}; mean over functions {xc['mean'].mean():+.3f}; "
             + ", ".join(f"{int(f)}: {m:+.2f}" for f, m in xc['mean'].items()))


def bar_R(cell, which):
    lab = costs[(costs.cell == cell)].iloc[0][which]
    a = arms[(arms.cell == cell) & (arms.label == lab)]
    return float(a.R_mean.iloc[0]) if len(a) else np.nan


rows = []
for c13 in U13:
    c12 = c13.replace("ues13_", "ues_")
    rows.append((c13, bar_R(c12, "T10"), bar_R(c13, "T10")))
tb = pd.DataFrame(rows, columns=["cell", "T10_ues", "T10_ues13"])
tb["d"] = tb.T10_ues13 - tb.T10_ues
lines.append(f"- T10 (selected on extraction) ues13 - ues: mean {tb.d.mean():+.3f}; "
             + ", ".join(f"{short(c).replace('ues13 ', '')}: {d:+.2f}" for c, d in zip(tb.cell, tb.d)))

# ---------------------------------------------------------------- campaign 4
lines.append("\n## Campaign 4 (restart clock, BIPOP engines)")
FB = {}
for rec in ("ppo_res_e10", "ppo_res_lstm", "ppo_ressched_e10"):
    fb = view("feedback_det", rec, algos=BIP)
    cells = list(fb[fb.show_pos].index)
    FB[rec] = cells
    fe = view("feedback_event_det", rec, cells=cells)
    ec = view("event_clock", rec, cells=cells)
    m_fb, m_fe = fb.loc[cells, "mean"].mean(), fe["mean"].mean()
    lines.append(f"- {rec}: feedback cells {len(cells)}; event_clock up in {int(ec.show_pos.sum())}; "
                 f"mean feedback {m_fb:.3f} -> beyond restart clock {m_fe:.3f}; explained {(1 - m_fe / m_fb):.0%}")
    for comp in ("event_clock", "feedback_event_det", "partial_in_event_det", "partial_rs_event_det"):
        report(f"C4 {rec}", comp, rec, algos=BIP)
fb13 = view("feedback_det", "ppo_g13", cells=U13)
c13 = list(fb13[fb13.show_pos].index)
fe13 = view("feedback_event_det", "ppo_g13", cells=c13)
lines.append(f"- ppo_g13: feedback cells {[short(c) for c in c13]}; mean feedback "
             f"{fb13.loc[c13, 'mean'].mean():.3f} -> beyond event clock {fe13['mean'].mean():.3f}")

# ---------------------------------------------------------------- the map
RULE = {"ues": ("feedback_det", ["ppo_g12"]), "ues13": ("feedback_event_det", ["ppo_g13"]),
        "bipop": ("feedback_event_det", ["ppo_res_e10", "ppo_res_lstm", "ppo_ressched_e10"]),
        "bipopa": ("feedback_event_det", ["ppo_res_e10", "ppo_res_lstm", "ppo_ressched_e10"]),
        "lshade": ("feedback_det", ["ppo_res_e10", "ppo_res_lstm", "ppo_ressched_e10"]),
        "jso": ("feedback_det", ["ppo_res_e10", "ppo_res_lstm", "ppo_ressched_e10"])}
cnt = {}
for algo, (comp, recs) in RULE.items():
    for rec in recs:
        v = view(comp, rec, algos=[algo])
        for cell, row in v.iterrows():
            fid = int(cell.split("_")[-2].replace("f", "")) if "cec22" not in cell else 1000 + int(cell.split("_f")[-1].split("_")[0])
            k = cnt.setdefault((fid, algo), [0, 0])
            k[0] += int(row.show_pos)
            k[1] += 1
ENG = [("ues", "UES"), ("ues13", "UES+IR"), ("bipop", "BIPOP"), ("bipopa", "BIPOP-a"),
       ("lshade", "L-SHADE"), ("jso", "jSO")]
fids = sorted({f for f, _ in cnt})
tex = ["\\begin{tabular}{l" + "c" * len(ENG) + "}", "\\toprule",
       "\\textbf{Function} & " + " & ".join(f"\\textbf{{{n}}}" for _, n in ENG) + " \\\\", "\\midrule"]
for f in fids:
    name = NAMES.get(f, f"CEC'22 F{f - 1000}")
    cells = []
    for a, _ in ENG:
        if (f, a) not in cnt:
            cells.append("")
        else:
            p, n = cnt[(f, a)]
            cells.append(f"\\textbf{{{p}/{n}}}" if p else f"{p}/{n}")
    tex.append(f"{name} & " + " & ".join(cells) + " \\\\")
tex += ["\\bottomrule", "\\end{tabular}"]
(OUT / "map.tex").write_text("\n".join(tex) + "\n")
lines.append("\n## Map: cells with genuine feedback " + str({k: v for k, v in cnt.items() if v[0]}))

# ---------------------------------------------------------------- revision (2026-11-24)
lines.append("\n## Revision numbers (2026-11-24; after the restart-clock correction)")
for rec in ("ppo_res_e10", "ppo_res_lstm", "ppo_ressched_e10"):
    fb_all, fe_all = view("feedback_det", rec, algos=BIP), view("feedback_event_det", rec, algos=BIP)
    m1, m2 = fb_all["mean"].mean(), fe_all["mean"].mean()
    lines.append(f"- all {len(fb_all)} BIPOP cells, {rec}: mean feedback {m1:.3f} -> beyond restart clock "
                 f"{m2:.3f}; explained {1 - m2 / m1:.1%}")

# three outcomes per cell x recipe against the policy's own event-clock replay (post hoc tolerances,
# applied in both directions); last column: the same seeds also clear the tolerance against the
# budget-matched tuned bar (descriptive)
DELTAS = (0.05, 0.10, 0.25)
oc = []
for algo, (comp, recs) in RULE.items():
    for rec in recs:
        d = g[(g.comparison == comp) & (g.recipe == rec) & (g.algo == algo)].set_index(["cell", "training_seed"])
        bar = g[(g.comparison == "vs_bar_det") & (g.recipe == rec) & (g.algo == algo)].set_index(
            ["cell", "training_seed"])[["dR_lo"]].rename(columns={"dR_lo": "bar_lo"})
        d = d.join(bar, how="left")
        for cell, x in d.groupby(level=0):
            oc.append({"cell": cell, "algo": algo, "recipe": rec, "pos": int((x.dR_lo > 0).sum()),
                       **{f"acc{dl}": int((x.dR_hi < dl).sum()) for dl in DELTAS},
                       **{f"mat{dl}": int((x.dR_lo > dl).sum()) for dl in DELTAS},
                       **{f"both{dl}": int(((x.dR_lo > dl) & (x.bar_lo > dl)).sum()) for dl in DELTAS}})
oc = pd.DataFrame(oc)
oc_rows = []
for dl in DELTAS:
    acc, mat = oc[f"acc{dl}"] >= 2, (oc[f"mat{dl}"] >= 2) & ~(oc[f"acc{dl}"] >= 2)
    per = oc.assign(A=acc).groupby("cell").A.agg(["any", "all"])
    row = {"delta": dl, "comparisons": len(oc), "acceptable": int(acc.sum()), "material": int(mat.sum()),
           "unresolved": int((~acc & ~mat).sum()), "both": int((oc[f"both{dl}"] >= 2).sum()),
           "zero_pos_unresolved": int(((oc.pos >= 2) & ~acc & ~mat).sum()),
           "cells_any": int(per["any"].sum()), "cells_all": int(per["all"].sum()), "cells": len(per)}
    oc_rows.append(row)
    lines.append(f"- tolerance {dl:.2f} decades ({10 ** dl:.2f}x), against the policy's own replay: of "
                 f"{row['comparisons']} comparisons, replay acceptable {row['acceptable']}, policy materially "
                 f"better {row['material']}, unresolved {row['unresolved']} (of which positive at zero margin: "
                 f"{row['zero_pos_unresolved']}); same seeds also clear the tolerance against the budget-matched "
                 f"bar: {row['both']}; cells with the replay acceptable for some recipe {row['cells_any']}, "
                 f"for every recipe {row['cells_all']} of {row['cells']}")
tol = ["\\begin{tabular}{rccccc}", "\\toprule",
       "\\textbf{Tolerance} & \\textbf{Replay} & \\textbf{Policy materially} & \\textbf{Unresolved} & "
       "\\textbf{Cells, replay} & \\textbf{Policy also} \\\\",
       " & \\textbf{acceptable} & \\textbf{better} & & \\textbf{acceptable$^1$} & "
       "\\textbf{beats the bar$^2$} \\\\", "\\midrule"]
for r in oc_rows:
    tol.append(f"{r['delta']:.2f} decades ({10 ** r['delta']:.2f}$\\times$) & {r['acceptable']} & "
               f"{r['material']} & {r['unresolved']} & {r['cells_any']} of {r['cells']} & {r['both']} \\\\")
tol += ["\\bottomrule", "\\end{tabular}"]
(OUT / "tolerance.tex").write_text("\n".join(tol) + "\n")

# per-seed effects in the featured cells
for cell, rec, comp in (("bipop_f23_d20", "ppo_ressched_e10", "feedback_event_det"),
                        ("bipop_f23_d20", "ppo_ressched_e10", "vs_bar_det"),
                        ("bipop_f15_d20", "ppo_res_e10", "feedback_event_det"),
                        ("bipop_f15_d20", "ppo_res_e10", "vs_bar_det"),
                        ("bipop_f20_d20", "ppo_res_e10", "feedback_event_det"),
                        ("bipopa_f20_d20", "ppo_res_e10", "feedback_event_det")):
    x = g[(g.cell == cell) & (g.recipe == rec) & (g.comparison == comp)].sort_values("training_seed")
    lines.append(f"- {short(cell)} {rec} {comp}: mean dR {x.dR.mean():+.3f}, dSuccess {x.dSuccess.mean():+.3f}; "
                 "per seed " + ", ".join(f"{a:+.3f} [{lo:+.3f}, {hi:+.3f}]"
                                         for a, lo, hi in zip(x.dR, x.dR_lo, x.dR_hi)))

# the residual on a schedule against its base, and against the residual on a constant
vs = view("vs_schedule_det", "ppo_ressched_e10", cells=X3)
lines.append(f"- ressched vs its base schedule: cells up {int(vs.show_pos.sum())}, down {int(vs.show_neg.sum())}; "
             f"cell means < 0: {int((vs['mean'] < 0).sum())} of {len(vs)}; lowest {vs['mean'].min():+.3f} "
             f"({short(vs['mean'].idxmin())})")
c_x3 = costs[(costs.recipe == "ppo_res_e10") & costs.cell.isin(X3)]
lines.append(f"- constant base = tuner chain t0 ('static'); the budget-matched constant is t0 in "
             f"{int((c_x3.R1bm == 'static').sum())} of {len(c_x3)} X3 cells")
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from mhrl.analytics import bootstrap  # noqa: E402
runs = pd.read_csv(R / "runs.csv.gz")
lines.append("- runs by band: " + ", ".join(f"{b} {n:,}" for b, n in runs.band.value_counts().items())
             + f"; total {len(runs):,}")
rc = runs[runs.band == "confirmation"]
dc = []
for cell in X3:
    x = rc[rc.cell == cell]
    for s in (3, 4, 5):
        a = x[x.label == f"ppo_ressched_e10_s{s}_tf"].set_index(["iid", "seed"])
        b = x[x.label == f"ppo_res_e10_s{s}_tf"].set_index(["iid", "seed"])
        j = a.merge(b, left_index=True, right_index=True, suffixes=("_a", "_b"))
        m, (lo, hi), _, _ = bootstrap(list(j.index), (j.R_a - j.R_b).to_numpy(),
                                      (j.solved_a - j.solved_b).to_numpy(), f"{cell}/ressched_vs_e10/s{s}")
        dc.append({"cell": cell, "seed": s, "dR": m, "lo": lo, "hi": hi})
dc = pd.DataFrame(dc)
dcv = dc.groupby("cell").agg(pos=("lo", lambda v: int((v > 0).sum())), neg=("hi", lambda v: int((v < 0).sum())),
                             mean=("dR", "mean"))
lines.append(f"- ressched minus res_e10 (same runs, same seed label), {len(dcv)} cells: mean {dcv['mean'].mean():+.3f}; "
             f"cells up {int((dcv.pos >= 2).sum())}, down {int((dcv.neg >= 2).sum())}")

# ---------------------------------------------------------------- figures
plt.rcParams.update({"font.size": 8, "font.family": "serif", "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": "#52514e",
                     "axes.labelcolor": "#0b0b0b", "xtick.color": "#52514e", "ytick.color": "#52514e"})
BLUE, ORANGE, AQUA, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"

# Figure: discovery vs feedback per cell (campaign 1)
fig, ax = plt.subplots(figsize=(5.2, 3.4))
specs = [("ppo_g12", U, "UES-CMA-ES controller", BLUE, "o"),
         ("ppo_res_e10", sorted(C1_RES), "Residual, MLP", ORANGE, "s"),
         ("ppo_res_lstm", sorted(C1_RES), "Residual, LSTM", AQUA, "^")]
for rec, cells, lab, col, mk in specs:
    d = view("discovery", rec, cells=cells)
    f = view("feedback_det", rec, cells=cells)
    j = d.merge(f, left_index=True, right_index=True, suffixes=("_d", "_f"))
    ax.scatter(j["mean_d"], j["mean_f"], s=22, marker=mk, facecolor=col, edgecolor="#fcfcfb",
               linewidth=0.8, label=lab, zorder=3)
ax.axhline(0, color="#b5b3ad", lw=0.8, zorder=1)
ax.axvline(0, color="#b5b3ad", lw=0.8, zorder=1)
lo_, hi_ = ax.get_xlim()
xx = np.linspace(lo_, hi_, 2)
ax.plot(xx, -xx, color="#52514e", lw=0.9, ls=(0, (4, 3)), zorder=2)
ax.set_xlim(lo_, hi_)
ax.text(hi_, -hi_, "  R4 = R2", ha="left", va="center", fontsize=7, color="#52514e", clip_on=False)
d_e, f_e = view("discovery", "ppo_res_e10")["mean"], view("feedback_det", "ppo_res_e10")["mean"]
for cell, txt in (("bipop_f23_d20", "BIPOP f23 Katsuura"), ("bipop_f15_d20", "BIPOP f15 Rastrigin")):
    ax.annotate(txt, xy=(d_e[cell], f_e[cell]), xytext=(8, 6), textcoords="offset points", fontsize=7,
                color="#0b0b0b", arrowprops={"arrowstyle": "-", "color": "#52514e", "lw": 0.6})
ax.set_xlabel("Discovery credit, R3a $-$ R2 (decades)")
ax.set_ylabel("Feedback gain, R4 $-$ R3a (decades)")
ax.legend(frameon=False, loc="upper right")
fig.tight_layout()
fig.savefig(FIG / "ladder_split.pdf", metadata={"CreationDate": None})
plt.close(fig)

# Figure: index clock vs event clock in feedback cells
panels = [("ppo_g13", c13, "UES+IR (segment clock)"),
          ("ppo_res_e10", FB["ppo_res_e10"], "BIPOP, MLP (restart clock)"),
          ("ppo_res_lstm", FB["ppo_res_lstm"], "BIPOP, LSTM (restart clock)"),
          ("ppo_ressched_e10", FB["ppo_ressched_e10"], "BIPOP, on schedule (restart clock)")]
heights = [max(len(c), 1) for _, c, _ in panels]
fig, axes = plt.subplots(len(panels), 1, figsize=(5.2, 0.27 * sum(heights) + 1.3),
                         gridspec_kw={"height_ratios": heights}, sharex=True)
for ax, (rec, cells, title) in zip(axes, panels):
    fi = view("feedback_det", rec, cells=cells)["mean"]
    fe = view("feedback_event_det", rec, cells=cells)["mean"]
    order = fi.sort_values().index
    y = np.arange(len(order))
    for k, c in enumerate(order):
        ax.plot([fe[c], fi[c]], [k, k], color="#b5b3ad", lw=1.2, zorder=1)
    ax.scatter(fi[order], y, s=24, facecolor="#fcfcfb", edgecolor=BLUE, lw=1.2, zorder=2,
               label="vs decision-count replay")
    ax.scatter(fe[order], y, s=24, facecolor=ORANGE, edgecolor="#fcfcfb", lw=0.8, zorder=3,
               label="vs event-clock replay (mean)")
    seeds = g[(g.comparison == "feedback_event_det") & (g.recipe == rec) & g.cell.isin(order)]
    ax.scatter(seeds.dR, [list(order).index(c) for c in seeds.cell], s=6, color=ORANGE, alpha=0.55,
               lw=0, zorder=2, label="vs event-clock replay (each seed)")
    survive = set(view("feedback_event_det", rec, cells=cells).query("show_pos").index)
    ax.set_yticks(y)
    ax.set_yticklabels([short(c).replace("ues13 ", "").replace("bipopa ", "aCMA ").replace("bipop ", "")
                        + (" *" if c in survive else "") for c in order])
    ax.axvline(0, color="#b5b3ad", lw=0.8, zorder=0)
    ax.set_title(title, fontsize=8, loc="left")
axes[1].legend(frameon=False, loc="lower right", fontsize=6.5)
axes[-1].set_xlabel("Policy minus replay, mean R (decades)")
fig.tight_layout(rect=(0, 0.025, 1, 1))
fig.text(0.5, 0.008, r"Open $\rightarrow$ filled circle: left, the event-indexed replay closed the gap; "
         "right, it widened it.", ha="center", va="bottom", fontsize=6.5, color="#52514e")
fig.savefig(FIG / "clock.pdf", metadata={"CreationDate": None})
plt.close(fig)

(OUT / "stats.md").write_text("# Numbers cited in sections 5-6 (generated)\n\n" + "\n".join(lines) + "\n")
print("\n".join(lines))
