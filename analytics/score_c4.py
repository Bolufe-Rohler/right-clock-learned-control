"""Scores analytics/predictions-c4-2026-11.md (P6a-P6c) on analytics/results4/ (campaign 4).
A cell "shows X" when at least two of its three training seeds have the 95% interval on that side.
    python analytics/score_c4.py
"""
import pandas as pd

g = pd.read_csv("analytics/results4/gains.csv")
g["pos"], g["neg"] = g.dR_lo > 0, g.dR_hi < 0
B = g[g.algo.isin(["bipop", "bipopa"])]
FB = {"ppo_res_e10": ["bipop_f15", "bipop_f18", "bipop_f20", "bipop_f23", "bipopa_f15", "bipopa_f16",
                      "bipopa_f18", "bipopa_f20"],
      "ppo_res_lstm": ["bipop_f16", "bipop_f20", "bipop_f23", "bipopa_f15", "bipopa_f20", "bipopa_f23"],
      "ppo_ressched_e10": ["bipop_f15", "bipop_f16", "bipop_f18", "bipop_f20", "bipop_f23", "bipopa_f15",
                           "bipopa_f16", "bipopa_f18", "bipopa_f20", "bipopa_f24"]}


def view(comp, recipe, band="confirmation"):
    x = B[(B.comparison == comp) & (B.band == band) & (B.recipe == recipe)]
    return x.groupby("cell").agg(pos=("pos", "sum"), neg=("neg", "sum"), mean=("dR", "mean"))


def names(v, side):
    return sorted(c.replace("_d20", "") for c in v[v[side] >= 2].index)


for rec, fb in FB.items():
    fbc = [c + "_d20" for c in fb]
    print(f"\n==== {rec}")
    for band in ("confirmation", "confirmation_regen"):
        for comp in ("feedback_det", "event_clock", "feedback_event_det", "partial_in_event_det",
                     "partial_rs_event_det", "partial_in_det", "partial_rs_det"):
            v = view(comp, rec, band)
            print(f"  {band:19s} {comp:21s} >0: {names(v, 'pos')}  <0: {names(v, 'neg')}  mean {v['mean'].mean():+.3f}")
    ec = view("event_clock", rec).reindex(fbc)
    fe = view("feedback_event_det", rec).reindex(fbc)
    f = view("feedback_det", rec).reindex(fbc)
    print(f"  P6a: event_clock>0 in {int((ec.pos >= 2).sum())} of {len(fbc)} feedback cells; "
          f"mean R4-R3ev {fe['mean'].mean():.3f} vs 0.5 x feedback {0.5 * f['mean'].mean():.3f}")
    prs = view("partial_rs_event_det", rec)
    print(f"  P6b: partial_rs_event_det>0 cells: {names(prs, 'pos')}")
    fev = view("feedback_event_det", rec)
    pin = view("partial_in_event_det", rec)
    surv = names(fev, "pos")
    print(f"  P6c: feedback beyond the restart clock: {surv}; of these with partial_in_event_det>0: "
          f"{[c for c in surv if c in names(pin, 'pos')]}")
    print(pd.concat([f["mean"].rename("feedback"), ec["mean"].rename("event_clock"),
                     fe["mean"].rename("R4-R3ev"), view("partial_in_event_det", rec).reindex(fbc)["mean"].rename("in_ev"),
                     prs.reindex(fbc)["mean"].rename("rs_ev")], axis=1).round(3).to_string())
