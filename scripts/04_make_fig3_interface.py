#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:45 KST
"""04_make_fig3_interface.py — Figure 3: sgRNA / DNA interface and pairing state (15 models).

Panels:
  A  sgRNA per-nucleotide pLDDT (1–224; mean line, min–max band) for the three jobs
  B  pairing state: spacer–B pairs (of 20), spacer–C pairs (of 20), B–C duplex pairs (of 35)
  C  protein–nucleic contact residues (<4 Å): A–D (sgRNA), A–B (NTS), A–C (TS)
  D–F  PAE matrices (m0 of guide, noTpl, scrub) at 10-token block average, chain boundaries marked

Reads results/af3_15model_table.csv, results/per_residue_plddt.json and the raw AF3 full_data_0.json PAE matrices
(from ../../research/cas12f-giyyig-282; AF3_ROOT env var or -- root as script directory parent).
"""
import json
import os
import sys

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

# PAE matrices are read directly from the raw AF3 output directory (not redistributed).
AF3_ROOT = os.environ.get("AF3_ROOT") or os.path.join(os.path.dirname(os.path.dirname(PKG)),
                                                      "research", "cas12f-giyyig-282")
STEMS = {
    "guide": "fold_cas12f_giyyig282_repfusion_guide_ttndsdna",
    "notpl": "fold_cas12f_giyyig282_repfusion_guide_ttndsdna_notpl",
    "scr": "fold_cas12f_giyyig282_repfusion_scrambled_guide",
}
DIRS = {
    "guide": "af3_repfusion_guide_TTNdsDNA",
    "notpl": "af3_repfusion_guide_TTNdsDNA_noTpl",
    "scr": "af3_repfusion_scrambled_guide",
}

df = pd.read_csv(os.path.join(RES, "af3_15model_table.csv"))
prof = json.load(open(os.path.join(RES, "per_residue_plddt.json")))
COL = {"guide": "#1B2A41", "notpl": "#2B6654", "scr": "#B05A3C"}
LAB = {"guide": "guide (template ON)", "notpl": "guide (template-free)", "scr": "scrambled guide"}
ORDER = ["guide", "notpl", "scr"]

fig = plt.figure(figsize=(13.4, 8.8))
gs = fig.add_gridspec(2, 3, height_ratios=[1.0, 1.08], hspace=0.36, wspace=0.26)


def scatter_group(ax, col, marker="o", open_marker=False, s=30, dx=0.0, jitter=0.10, seed=1):
    rng = np.random.default_rng(seed)
    for gi, job in enumerate(ORDER):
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


# A: sgRNA per-nt pLDDT
ax = fig.add_subplot(gs[0, 0])
x = np.arange(1, 225)
for job in ORDER:
    d = prof["sgrna"][job]
    ax.plot(x, d["mean"], color=COL[job], lw=1.4, label=LAB[job])
    ax.fill_between(x, d["min"], d["max"], color=COL[job], alpha=0.12, lw=0)
ax.axvline(204.5, color="#888888", lw=0.8, ls=":")
ax.text(95, 4, "scaffold 1–204", ha="center", fontsize=6.4, color="#555555")
ax.text(214, 82, "spacer\n205–224", ha="center", fontsize=6.4, color="#555555")
ax.set_xlim(1, 224)
ax.set_ylim(0, 88)
ax.set_xlabel("sgRNA nucleotide (5′→3′; 224 nt, 8J12 surrogate)", fontsize=7.5)
ax.set_ylabel("per-nucleotide pLDDT (mean; band = min–max)", fontsize=7.5)
ax.set_title("A  sgRNA per-nucleotide pLDDT", loc="left", fontweight="bold", fontsize=8.8)
ax.legend(fontsize=5.6, frameon=True, framealpha=0.9, edgecolor="none", loc="upper left",
          bbox_to_anchor=(0.01, 0.99))
ax.grid(alpha=0.12)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# B: pairing state
ax = fig.add_subplot(gs[0, 1])
scatter_group(ax, "n_spacer_pair_B", marker="o", s=32, dx=-0.20, seed=2)
scatter_group(ax, "n_BC_pairs", marker="s", open_marker=True, s=28, dx=0.0, seed=3)
scatter_group(ax, "n_spacer_pair_C", marker="^", open_marker=True, s=28, dx=0.20, seed=4)
sty(ax, (-1, 39), "number of base pairs (<4.5 Å)", "B  Base-pairing: spacer–B (●) · B–C (□) · spacer–C (△)")
ax.text(0.01, 0.97, "guide/noTpl: 20/20 spacer–B, 12/35 B–C\nscrambled: 35/35 B–C duplex, 0 guide–DNA pairs",
        transform=ax.transAxes, ha="left", va="top", fontsize=5.7, color="#333333")

# C: contact residues
ax = fig.add_subplot(gs[0, 2])
scatter_group(ax, "n_res_A_D", marker="o", s=32, dx=-0.20, seed=5)
scatter_group(ax, "n_res_A_B", marker="s", open_marker=True, s=28, dx=0.0, seed=6)
scatter_group(ax, "n_res_A_C", marker="^", open_marker=True, s=28, dx=0.20, seed=7)
sty(ax, (0, 100), "protein residues within 4 Å", "C  Contact residues: A–D (●) · A–B (□) · A–C (△)")

# D-F: PAE matrices
edges = [0, 526, 561, 596, 820]
edge_labels = ["A protein", "B DNA", "C DNA", "D sgRNA"]
panels = [("guide", "D  PAE — guide, template ON (m0)"),
          ("notpl", "E  PAE — guide, template-free (m0)"),
          ("scr", "F  PAE — scrambled guide, template ON (m0)")]
for i, (job, title) in enumerate(panels):
    ax = fig.add_subplot(gs[1, i])
    fd = json.load(open(os.path.join(AF3_ROOT, DIRS[job], STEMS[job] + "_full_data_0.json")))
    P = np.array(fd["pae"], dtype=float)
    # block-average 10x10
    n = P.shape[0]
    nb = int(np.ceil(n / 10))
    Pb = np.zeros((nb, nb))
    for a in range(nb):
        for b in range(nb):
            Pb[a, b] = P[a * 10:(a + 1) * 10, b * 10:(b + 1) * 10].mean()
    im = ax.imshow(Pb, cmap="magma", vmin=0, vmax=30, origin="upper", aspect="equal",
                   extent=[0, nb, nb, 0])
    for e in edges[1:-1]:
        ax.axhline(e / 10, color="white", lw=0.7)
        ax.axvline(e / 10, color="white", lw=0.7)
    centers = [(edges[k] + edges[k + 1]) / 20 for k in range(4)]
    ax.set_xticks(centers)
    ax.set_xticklabels(["A", "B", "C", "D"], fontsize=6.8)
    ax.set_yticks(centers)
    ax.set_yticklabels(["A", "B", "C", "D"], fontsize=6.8)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=8.8)
    ax.set_xlabel("scored token (chain)", fontsize=7.3)
    if i == 0:
        ax.set_ylabel("aligned token (chain)", fontsize=7.3)
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.035)
    cb.set_label("PAE (Å)", fontsize=6.4)
    cb.ax.tick_params(labelsize=5.8)

fig.suptitle("AF3 #282 — sgRNA/DNA interface: guide pairing is with the PAM-proximal chain B (not C); scrambled leaves the 35-bp duplex intact",
             fontsize=10.4, fontweight="bold", y=0.985)
fig.text(0.5, 0.010,
         "Chain map (verified): A = fusion 526 aa · B = DNA 35 nt (input 'NTS', carries TTA) · C = DNA 35 nt (input 'TS', spacer-sense) · D = sgRNA 224 nt.\n"
         "In 8J12 the sgRNA pairs with the spacer-complementary strand and the PAM lies 5′ of the spacer-identical protospacer on the displaced strand; the input design reversed that polarity (manuscript §4.4). "
         "Source: results/af3_15model_table.csv, per_residue_plddt.json, raw AF3 full_data_0.json (PAE, not redistributed)",
         ha="center", va="bottom", fontsize=5.9, color="#555555")
fig.subplots_adjust(left=0.065, right=0.975, top=0.91, bottom=0.11)
out = os.path.join(FIG, "fig3_guide_dna_interface")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
