#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:45 KST
"""05_make_fig4_active_fold.py — Figure 4: active-site geometry and fold/convergence (15 models).

Panels:
  A  R395 (●) and E423 (◇ open) minimum heavy-atom distance to DNA (B+C) per model
  B  R395/E423 distance to chain B (NTS) vs chain C (TS) — the scrambled control also grazes
  C  protein Cα pLDDT profile (1–526; mean line, min–max band for the template-free job)
  D  15×15 pairwise Cα RMSD heatmap of the core (1–371) with group boundaries

Reads results/af3_15model_table.csv, results/per_residue_plddt.json, results/structure_rmsd.json.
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
prof = json.load(open(os.path.join(RES, "per_residue_plddt.json")))
rmsd = json.load(open(os.path.join(RES, "structure_rmsd.json")))
COL = {"guide": "#1B2A41", "notpl": "#2B6654", "scr": "#B05A3C"}
LAB = {"guide": "guide\n(template ON)", "notpl": "guide\n(template-free)", "scr": "scrambled\n(template ON)"}
ORDER = ["guide", "notpl", "scr"]

fig, axes = plt.subplots(2, 2, figsize=(13.2, 8.4))


def scatter_group(ax, col, groups, marker="o", open_marker=False, s=30, dx=0.0,
                  jitter=0.10, seed=1):
    rng = np.random.default_rng(seed)
    for gi, job in enumerate(groups):
        v = df[df.job == job][col].astype(float).values
        x = gi + dx + rng.uniform(-jitter, jitter, len(v))
        if open_marker:
            ax.scatter(x, v, s=s, marker=marker, facecolors="none", edgecolors=COL[job],
                       linewidths=1.2, zorder=3)
        else:
            ax.scatter(x, v, s=s, marker=marker, color=COL[job], edgecolors="white",
                       linewidths=0.7, zorder=3)
        ax.plot([gi + dx - 0.22, gi + dx + 0.22], [v.mean()] * 2, color=COL[job], lw=1.3,
                ls="--" if open_marker else "-", zorder=2)


def sty(ax, ylim, ylabel, title):
    ax.set_xticks(range(3))
    ax.set_xticklabels([LAB[j] for j in ORDER], fontsize=6.7)
    ax.set_xlim(-0.55, 2.55)
    ax.set_ylim(*ylim)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=8.8)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


# A: R395 / E423 distance to DNA
ax = axes[0, 0]
scatter_group(ax, "R395_to_DNA", ORDER, marker="o", s=32, dx=-0.12, seed=11)
scatter_group(ax, "E423_to_DNA", ORDER, marker="D", open_marker=True, s=28, dx=0.14, seed=12)
sty(ax, (0, 21), "minimum heavy-atom distance to DNA (Å)",
    "A  R395 (●) and E423 (◇) to DNA: grazes occur in the scrambled control too")
ax.axhline(5.0, color="#999999", lw=0.8, ls=":")
ax.text(0.99, 0.04, "scrambled m0/m2/m3/m4: R395–B 4.7/4.2/4.1 Å, E423–B 2.9/2.1/3.7 Å; m4 R395–C 2.1 Å",
        transform=ax.transAxes, ha="right", va="bottom", fontsize=5.7, color="#333333")
ax.text(0.01, 0.99, "guide 4.6–8.0 Å (min) · noTpl 3.0–8.7 Å · scrambled 2.1–14.8 Å",
        transform=ax.transAxes, ha="left", va="top", fontsize=5.9, color="#333333")

# B: chain B vs chain C for R395/E423
ax = axes[0, 1]
scatter_group(ax, "R395_to_C", ORDER, marker="o", s=30, dx=-0.24, seed=13)
scatter_group(ax, "R395_to_B", ORDER, marker="s", open_marker=True, s=26, dx=-0.06, seed=14)
scatter_group(ax, "E423_to_C", ORDER, marker="^", open_marker=True, s=26, dx=0.08, seed=15)
scatter_group(ax, "E423_to_B", ORDER, marker="v", open_marker=True, s=26, dx=0.26, seed=16)
sty(ax, (0, 32), "minimum heavy-atom distance (Å)",
    "B  Residue to strand: C (● R395 / △ E423) · B (□ R395 / ▽ E423)")
ax.text(0.99, 0.04, "filled = to chain C (TS) · open = to chain B (NTS)",
        transform=ax.transAxes, ha="right", va="bottom", fontsize=5.7, color="#333333")

# C: protein pLDDT profile
ax = axes[1, 0]
x = np.arange(1, 527)
for job in ORDER:
    d = prof["proteins"][job]
    ax.plot(x, d["mean"], color=COL[job], lw=1.3, label=LAB[job].replace("\n", " "))
ax.fill_between(x, prof["proteins"]["notpl"]["min"], prof["proteins"]["notpl"]["max"],
                color=COL["notpl"], alpha=0.12, lw=0)
for a, b, lab in [(1, 371, "core 1–371"), (372, 462, "GIY-YIG 372–462"), (463, 526, "tail")]:
    ax.axvspan(a, b, color="#000000", alpha=0.03)
    ax.text((a + b) / 2, 90, lab, ha="center", fontsize=6.0, color="#555555")
for pos in (395, 423):
    ax.axvline(pos, color="#2B6654", lw=0.8, ls=":")
ax.set_xlim(1, 526)
ax.set_ylim(0, 95)
ax.set_xlabel("protein residue (526 aa)", fontsize=7.5)
ax.set_ylabel("per-residue Cα pLDDT", fontsize=7.5)
ax.set_title("C  Protein Cα pLDDT profile (mean; band = noTpl min–max)", loc="left",
             fontweight="bold", fontsize=8.8)
ax.legend(fontsize=5.9, frameon=False, loc="lower right")
ax.grid(alpha=0.12)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# D: RMSD heatmap (core 1–371)
ax = axes[1, 1]
M = np.array(rmsd["matrices"]["core_1_371"])
im = ax.imshow(M, cmap="viridis_r", vmin=0, vmax=14, origin="upper")
labels = rmsd["labels"]
ax.set_xticks(range(15))
ax.set_xticklabels(labels, rotation=90, fontsize=5.8)
ax.set_yticks(range(15))
ax.set_yticklabels(labels, fontsize=5.8)
for b in (4.5, 9.5):
    ax.axhline(b, color="white", lw=0.9)
    ax.axvline(b, color="white", lw=0.9)
ax.set_title("D  Core 1–371 pairwise Cα RMSD (Å)", loc="left",
             fontweight="bold", fontsize=8.8)
ax.set_xlabel("within-job mean RMSD: guide 1.2 · noTpl 5.1 · scrambled 8.7 Å", fontsize=6.4)
cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
cb.set_label("RMSD (Å)", fontsize=6.4)
cb.ax.tick_params(labelsize=5.8)

fig.suptitle("AF3 #282 — active-site geometry (R395/E423) and fold: distance metrics alone do not separate guide from scrambled",
             fontsize=10.4, fontweight="bold", y=0.985)
fig.text(0.5, 0.010,
         "Distances are minimum heavy-atom distances in mmCIF models (15 models: 3 jobs × 5 models; seeds 282001 / 282004 / 282002). "
         "AF3 has_clash = 0.0 in all 15 models; 0.56–1.61 Å protein–sgRNA atom contacts occur,\n"
         "so short distances are not evidence of catalysis. Source: results/af3_15model_table.csv, per_residue_plddt.json, structure_rmsd.json",
         ha="center", va="bottom", fontsize=5.9, color="#555555")
fig.tight_layout(rect=[0, 0.055, 1, 0.955])
out = os.path.join(FIG, "fig4_active_site_and_fold")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
