"""Scores analytics/predictions-2026-11.md (P1-P4) on analytics/results2/ (campaign 2).
A cell "shows X" when at least two of its three training seeds have the 95% interval on that side.
    python analytics/score_predictions.py   (output summarised in analytics/predictions-2026-11-scored.md)
"""
import pandas as pd, numpy as np
g = pd.read_csv("analytics/results2/gains.csv")
g["pos"] = g.dR_lo > 0; g["neg"] = g.dR_hi < 0
def cellview(comp, recipe, band="confirmation", algos=None):
    d = g[(g.comparison == comp) & (g.recipe == recipe) & (g.band == band)]
    if algos: d = d[d.algo.isin(algos)]
    return d.groupby("cell").agg(n=("dR","size"), pos=("pos","sum"), neg=("neg","sum"), mean=("dR","mean"))
FB = {"ppo_res_e10": ["bipop_f15","bipop_f18","bipop_f20","bipop_f23","bipopa_f15","bipopa_f16","bipopa_f18","bipopa_f20"],
      "ppo_res_lstm": ["bipop_f16","bipop_f20","bipop_f23","bipopa_f15","bipopa_f20","bipopa_f23"]}
BB = ["bipop","bipopa"]
for rec in ["ppo_res_e10","ppo_res_lstm","ppo_ressched_e10"]:
    fb = cellview("feedback_det", rec, algos=BB)
    print("\n==", rec, "feedback cells now:", sorted(c.replace("_d20","") for c in fb[fb.pos>=2].index), "neg:", sorted(fb[fb.neg>=2].index))
    for band in ["confirmation","confirmation_regen"]:
        for comp in ["partial_rs_det","partial_rs_sampled","partial_in_det","partial_in_sampled"]:
            v = cellview(comp, rec, band, BB)
            print(f"  {band:19s} {comp:19s} cells>0: {sorted(c.replace('_d20','') for c in v[v.pos>=2].index)}  cells<0: {sorted(c.replace('_d20','') for c in v[v.neg>=2].index)}")
    if rec in FB:
        cells = [c + "_d20" for c in FB[rec]]
        pin = cellview("partial_in_det", rec, algos=BB).reindex(cells)
        f = cellview("feedback_det", rec, algos=BB).reindex(cells)
        print("  P1b feedback cells with partial_in_det>0:", int((pin.pos>=2).sum()), "of", len(cells))
        print("  mean partial_in_det / mean feedback_det:", round(pin["mean"].mean(),3), "/", round(f["mean"].mean(),3), "ratio", round(pin["mean"].mean()/f["mean"].mean(),2))
        prs = cellview("partial_rs_det", rec, algos=BB).reindex(cells)
        print("  same cells, mean partial_rs_det:", round(prs["mean"].mean(),3))
        print(pd.concat([f["mean"].rename("fb"), pin["mean"].rename("pin"), prs["mean"].rename("prs"), pin.pos.rename("pin_pos"), prs.pos.rename("prs_pos")],axis=1).round(3).to_string())
print("\n===== P3")
rec = "ppo_ressched_e10"
for band in ["confirmation","confirmation_regen"]:
    for comp in ["vs_schedule_det","vs_schedule_sampled","vs_best10_det","vs_bar_det","feedback_det","discovery"]:
        v = cellview(comp, rec, band)
        print(f"  {band:19s} {comp:16s} n={len(v)} cells>0: {sorted(c.replace('_d20','') for c in v[v.pos>=2].index)}  cells<0: {sorted(c.replace('_d20','') for c in v[v.neg>=2].index)}")
cells = [c+"_d20" for c in FB["ppo_res_e10"]]
for r in ["ppo_res_e10", rec]:
    b = cellview("vs_best10_det", r).reindex(cells)
    print(r, "vs_best10_det in MLP feedback cells: pos", int((b.pos>=2).sum()), "neg", int((b.neg>=2).sum()), "mean", round(b["mean"].mean(),3))
# head to head: ressched vs res_e10 det mean R per cell
a = pd.read_csv("analytics/results2/arms.csv")

print("\n===== P4")
X4 = [f"lshade_f{f}_d20" for f in range(15,25)]
for r in ["ppo_res_e10","ppo_res_lstm"]:
    out = {}
    for comp in ["feedback_det","discovery","vs_bar_det","vs_best10_det","feedback_sampled","beyond_mean"]:
        v = cellview(comp, r).reindex(X4)
        out[comp] = v.pos.astype(str) + "/" + v.neg.astype(str) + " " + v["mean"].round(2).astype(str)
    print(r); print(pd.DataFrame(out).to_string())
print("\n===== P2")
t = pd.read_csv("analytics/results2/time_dependence.csv")
t["cat"] = np.where(t.algo=="ues","UES", np.where(t.algo.isin(BB), "BIPOP-"+t.group, "DE"))
print(t.groupby(["cat"]).between_index_share.describe()[["count","25%","50%","75%"]].round(3))
print(t[t.algo.isin(BB)].groupby(["recipe","group"]).between_index_share.median().round(3))
print(t[t.algo.isin(BB)].groupby(["knob"]).between_index_share.median().round(3))
