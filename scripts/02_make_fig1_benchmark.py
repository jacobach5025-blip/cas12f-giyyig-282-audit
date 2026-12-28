#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:45 KST
"""02_make_fig1_benchmark.py — Figure 1: AF3 15-model benchmark (3 jobs x 5 models).

Panels (one point per model; bar = mean):
  A  global ipTM (filled) and pTM (open diamonds)
  B  chain-pair ipTM: A–D (sgRNA, filled), A–B (NTS, open square), A–C (TS, open triangle)
  C  chain-pair PAE minimum A→D / A→B / A→C
  D  protein Cα pLDDT and GIY-YIG (372–462) Cα pLDDT
  E  sgRNA and DNA (B+C) atom-mean pLDDT
  F  structural convergence: mean pairwise Cα RMSD (core 1–371; GIY after core fit)
Reads results/af3_15model_table.csv + results/af3_summary.json.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

df = pd.read_csv(os.path.join(RES, "af3_15model_table.csv"))
summary = json.load(open(os.path.join(RES, "af3_summary.json")))
COL = {"guide": "#1B2A41", "notpl": "#2B6654", "scr": "#B05A3C"}
JOBLAB = {"guide": "match guide\n(template ON)", "notpl": "match guide\n(template-free)",
          "scr": "scrambled guide\n(template ON)"}
ORDER = ["guide", "notpl", "scr"]


def scatter_group(ax, col, groups, color_by_job=True, marker="o", open_marker=False,
                  s=30, dx=0.0, jitter=0.10, seed=11, zorder=3):
    rng = np.random.default_rng(seed)
    for gi, job in enumerate(groups):
        v = df[df.job == job][col].astype(float).values
        x = gi + dx + rng.uniform(-jitter, jitter, len(v))
        if open_marker:
            ax.scatter(x, v, s=s, marker=marker, facecolors="none", edgecolors=COL[job],
                       linewidths=1.2, zorder=zorder)
        else:
            ax.scatter(x, v, s=s, marker=marker, color=COL[job], edgecolors="white",
                       linewidths=0.7, zorder=zorder)
        ax.plot([gi + dx - 0.22, gi + dx + 0.22], [v.mean()] * 2,
                color=COL[job], lw=1.4, ls="--" if open_marker else "-", zorder=2)


def style(ax, ylim, ylabel, title, groups=ORDER):
    ax.set_xticks(range(len(groups)))
    ax.set_xticklabels([JOBLAB[j] for j in groups], fontsize=6.8)
    ax.set_xlim(-0.55, len(groups) - 0.45)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=8.6)
    ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


fig, axes = plt.subplots(2, 3, figsize=(13.4, 7.8))

# A global ipTM / pTM
ax = axes[0, 0]
scatter_group(ax, "iptm", ORDER, marker="o", s=32, dx=-0.10)
for gi, job in enumerate(ORDER):
    v = df[df.job == job]["ptm"].astype(float).values
    rng = np.random.default_rng(5)
    x = gi + 0.12 + rng.uniform(-0.10, 0.10, len(v))
    ax.scatter(x, v, s=28, marker="D", facecolors="none", edgecolors="#333333",
               linewidths=0.9, zorder=4)
    ax.plot([gi + 0.12 - 0.20, gi + 0.12 + 0.20], [v.mean()] * 2, color="#333333",
            lw=1.0, ls="--", zorder=2)
style(ax, (-0.03, 0.86), "score", "A  Global ipTM (●) and pTM (◇, open)")
ax.axhline(0.0, color="#999999", lw=0.5)

# B chain-pair ipTM
ax = axes[0, 1]
scatter_group(ax, "pair_iptm_AD", ORDER, marker="o", s=32, dx=-0.20, seed=3)
scatter_group(ax, "pair_iptm_AB", ORDER, marker="s", open_marker=True, s=26, dx=0.0, seed=4)
scatter_group(ax, "pair_iptm_AC", ORDER, marker="^", open_marker=True, s=26, dx=0.20, seed=5)
style(ax, (0.0, 0.88), "chain-pair ipTM",
      "B  Chain-pair ipTM: A–D (●) · A–B (□) · A–C (△)")
ax.text(0.99, 0.04, "filled = A–D sgRNA; open = A–B NTS / A–C TS",
        transform=ax.transAxes, ha="right", va="bottom", fontsize=5.9, color="#333333")

# C PAE min
ax = axes[0, 2]
scatter_group(ax, "pae_min_A_to_D", ORDER, marker="o", s=32, dx=-0.20, seed=6)
scatter_group(ax, "pae_min_A_to_B", ORDER, marker="s", open_marker=True, s=26, dx=0.0, seed=7)
scatter_group(ax, "pae_min_A_to_C", ORDER, marker="^", open_marker=True, s=26, dx=0.20, seed=8)
style(ax, (0, 29), "chain-pair PAE min (Å, lower = better)",
      "C  PAE minimum: A→D (●) · A→B (□) · A→C (△)")
ax.text(0.99, 0.95, "guide/noTpl 1.9–3.2 Å vs scrambled 19.9–26.4 Å",
        transform=ax.transAxes, ha="right", va="top", fontsize=5.9, color="#333333")

# D protein / GIY-YIG Cα pLDDT
ax = axes[1, 0]
scatter_group(ax, "plddt_prot_ca", ORDER, marker="o", s=32, dx=-0.12, seed=9)
scatter_group(ax, "plddt_giy_ca_372_462", ORDER, marker="D", open_marker=True, s=28,
              dx=0.14, seed=10)
style(ax, (64, 82), "Cα pLDDT (mean)",
      "D  Protein Cα (●) · GIY-YIG 372–462 Cα (◇)")

# E sgRNA / DNA pLDDT
ax = axes[1, 1]
scatter_group(ax, "plddt_sgrna", ORDER, marker="o", s=32, dx=-0.12, seed=12)
scatter_group(ax, "plddt_DNA", ORDER, marker="^", open_marker=True, s=28, dx=0.14, seed=13)
style(ax, (18, 68), "atom-mean pLDDT",
      "E  sgRNA (●) · DNA B+C (△) pLDDT")

# F structural convergence
ax = axes[1, 2]
rs = summary["rmsd_summary"]
labels = ["core\nwithin job", "core\nguide↔noTpl", "core\nguide↔scr",
          "GIY*\nwithin job", "GIY*\nguide↔scr"]
vals = [
    [rs["core_1_371"][k] for k in ("guide_guide_mean", "notpl_notpl_mean", "scr_scr_mean")],
    rs["core_1_371"]["guide_notpl_mean"],
    rs["core_1_371"]["guide_scr_mean"],
    [rs["giy_after_core_fit"][k] for k in ("guide_guide_mean", "notpl_notpl_mean", "scr_scr_mean")],
    rs["giy_after_core_fit"]["guide_scr_mean"],
]
xpos = [0, 1, 2, 3, 4]
for xi, vv in zip(xpos, vals):
    if isinstance(vv, list):
        for k, (job, v) in enumerate(zip(("guide", "notpl", "scr"), vv)):
            ax.bar(xi + (k - 1) * 0.24, v, width=0.22, color=COL[job], alpha=0.9)
    else:
        ax.bar(xi, vv, width=0.55, color="#8A97A8")
ax.set_xticks(xpos)
ax.set_xticklabels(labels, fontsize=6.2)
ax.set_ylabel("mean pairwise Cα RMSD (Å)", fontsize=8.0)
ax.set_title("F  Structural convergence (core 1–371; GIY* after core fit)",
             loc="left", fontweight="bold", fontsize=8.6)
ax.text(0.99, 0.95, "within-job bars: guide · noTpl · scr", transform=ax.transAxes,
        ha="right", va="top", fontsize=5.9, color="#333333")
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

fig.suptitle("AF3 #282 — 3 jobs × 5 models = 15 models: Cas12f–GIY-YIG fusion (526 aa) + 8J12 sgRNA + TTN dsDNA",
             fontsize=10.8, fontweight="bold", y=0.985)
fig.text(0.5, 0.010,
         "Chains (verified from output mmCIF + token counts): A = fusion protein 526 aa · B = DNA 35 nt (input NTS) · "
         "C = DNA 35 nt (input TS) · D = sgRNA 224 nt (8J12 surrogate). Seeds: guide 282001 (template ON), "
         "noTpl 282004 (template-free), scr 282002 (template ON).\n"
         "One seed per job; the 5 models per job are not independent replicates. "
         "Source: results/af3_15model_table.csv",
         ha="center", va="bottom", fontsize=6.3, color="#555555")
fig.tight_layout(rect=[0, 0.065, 1, 0.955])
out = os.path.join(FIG, "fig1_af3_15model_benchmark")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
