"""Scores analytics/predictions-x5-2026-11.md (P5a-P5d) on analytics/results3/ (campaign 3).
A cell "shows X" when at least two of its three training seeds have the 95% interval on that side.
    python analytics/score_x5.py
"""
import numpy as np
import pandas as pd

g = pd.read_csv("analytics/results3/gains.csv")
g["pos"], g["neg"] = g.dR_lo > 0, g.dR_hi < 0
U = g[g.algo == "ues13"]


def view(comp, band="confirmation", recipe="ppo_g13", d=U):
    x = d[(d.comparison == comp) & (d.band == band) & (d.recipe == recipe)]
    return x.groupby("cell").agg(pos=("pos", "sum"), neg=("neg", "sum"), mean=("dR", "mean"))


def cells(v, side):
    return sorted(c.replace("ues13_", "").replace("_d20", "") for c in v[v[side] >= 2].index)


for band in ("confirmation", "confirmation_regen"):
    print(f"\n######## {band}")
    for comp in ("feedback_det", "feedback_sampled", "discovery", "event_clock", "feedback_event_det",
                 "partial_in_det", "partial_rs_det", "partial_in_event_det", "partial_rs_event_det",
                 "partial_in_sampled", "partial_rs_sampled", "vs_bar_det", "vs_best10_det",
                 "vs_schedule_det", "beyond_mean", "configuration", "schedule_tuned"):
        rec = "-" if comp in ("configuration", "schedule_tuned") else "ppo_g13"
        v = view(comp, band, rec)
        if len(v):
            print(f"  {comp:22s} n={len(v):2d} >0: {cells(v, 'pos')}  <0: {cells(v, 'neg')}  "
                  f"mean {v['mean'].mean():+.3f}")

fb = view("feedback_det")
fbc = list(fb[fb.pos >= 2].index)
print("\nP5a feedback cells:", fbc)
if fbc:
    ec, fe = view("event_clock").reindex(fbc), view("feedback_event_det").reindex(fbc)
    print("  event_clock>0 in", int((ec.pos >= 2).sum()), "of", len(fbc),
          "| mean feedback_event", round(fe["mean"].mean(), 3), "vs 0.5 x feedback",
          round(0.5 * fb.reindex(fbc)["mean"].mean(), 3))
prs = view("partial_rs_event_det")
print("P5b partial_rs_event_det>0 cells:", cells(prs, "pos"))
pin = view("partial_in_event_det")
c = cells(pin, "pos")
print("P5c partial_in_event_det>0 cells:", c, "| f21-f24 among them:",
      sum(x in ("f21", "f22", "f23", "f24") for x in c))
x = pd.read_csv("analytics/results3/x5_vs_g12.csv")
x["pos"], x["neg"] = x.dR_lo > 0, x.dR_hi < 0
xc = x[x.band == "confirmation"].groupby("fid").agg(pos=("pos", "sum"), neg=("neg", "sum"), mean=("dR", "mean"))
print("P5d g13 - g12 (det) cells >0:", list(xc[xc.pos >= 2].index), "<0:", list(xc[xc.neg >= 2].index),
      "mean", round(xc["mean"].mean(), 3))
print(xc.round(3).to_string())
