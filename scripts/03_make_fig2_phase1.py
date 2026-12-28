#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:45 KST
"""03_make_fig2_phase1.py — Figure 2: Phase 1 re-verification (sequence, mapping, templates).

Panels:
  A  domain architecture of the 526-aa representative fusion + catalytic/residue mapping
  B  BLOSUM45 local alignment (candidate vs AsCas12f1; vs homolog A0A6N7XIU3) and identity
  C  template coverage: AF3 guide-job templates (7L48/7C7L/5IVA/2N8X) on 1–526; AFDB A0A6N7XIU3
     template IDs (1YWL, 1YD6, 1ZG2, 4XLG — GIY-YIG templates 1YD6/4XLG)
  D  Table S1 selection funnel (127,994 → 47 → 1 PF10544-positive) + HMM scans

Reads results/phase1_summary.json, results/af3_15model_table.json.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

p1 = json.load(open(os.path.join(RES, "phase1_summary.json")))
af3 = json.load(open(os.path.join(RES, "af3_15model_table.json")))
NAVY, TEAL, TERRA, GREY = "#1B2A41", "#2B6654", "#B05A3C", "#8A97A8"

fig = plt.figure(figsize=(13.2, 8.6))
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.12], hspace=0.30, wspace=0.22)

# ---------------- A: domain architecture ----------------
ax = fig.add_subplot(gs[0, 0])
ax.set_xlim(0, 540)
ax.set_ylim(-0.25, 2.55)
ax.axis("off")
ax.set_title("A  Representative fusion (526 aa): domain architecture and mapping",
             loc="left", fontweight="bold", fontsize=9.2)
ax.text(1, 2.44, "AsCas12f1 triad D225·E324·D401 → D225→S233 (non-acidic), E324/D401 gaps; "
                 "Zn C372/C375/C391/C394 → only C368 mapped",
        fontsize=5.9, color="#333333", ha="left", va="top")

# backbone + boxes
ax.plot([1, 526], [1.32, 1.32], color="#9AA7B5", lw=4, solid_capstyle="round", zorder=1)
ax.add_patch(Rectangle((1, 1.07), 371, 0.50, facecolor="#DCE4EC", edgecolor=NAVY, lw=1.0, zorder=2))
ax.text(186, 1.60, "Cas12f-like core (degenerate RuvC; 1–371)", ha="center", va="bottom",
        fontsize=7.0, color=NAVY)
ax.add_patch(Rectangle((372, 1.07), 91, 0.50, facecolor="#D8E8E0", edgecolor=TEAL, lw=1.3, zorder=3))
ax.text(417, 1.88, "GIY-YIG 372–462\n(PF10544, 91 aa)", ha="center", va="bottom",
        fontsize=6.4, color="#164236")
ax.add_patch(Rectangle((463, 1.07), 64, 0.50, facecolor="#F0E4D8", edgecolor=TERRA, lw=0.9, zorder=2))
ax.text(495, 1.60, "tail\n463–526", ha="center", va="bottom", fontsize=6.0, color="#7A3A22")

# alignment-gap annotations above the core box
for pos, lab in [(120, "E324 →\nalignment gap"), (265, "D401 →\nalignment gap")]:
    ax.plot([pos, pos], [1.96, 1.62], color="#9AA7B5", lw=0.7, ls=":")
    ax.text(pos, 1.98, lab, ha="center", va="bottom", fontsize=5.8, color="#5B6D80")

# residue markers inside the box + short labels inside the box
for pos, lab, col, dx in [(233, "S233", TERRA, 0), (368, "C368", "#5B6D80", -18),
                          (395, "R395", TEAL, 2), (423, "E423", TEAL, 16)]:
    ax.plot([pos], [1.36], marker="v", color=col, ms=5.5, zorder=5)
    ax.text(pos + dx, 1.10, lab, ha="center", va="bottom", fontsize=6.0, color=col,
            fontweight="bold" if col == TEAL else "normal")

# axis ticks
for pos in (1, 100, 200, 300, 372, 462, 526):
    ax.plot([pos, pos], [1.00, 1.07], color="#555555", lw=0.7)
    ax.text(pos, 0.97, str(pos), ha="center", va="top", fontsize=5.8, color="#555555")
ax.text(1, 0.72,
        "PF10544 HMM: env 372–462, ali 373–458, score 16.9, i-E 3.9×10⁻⁷ · "
        "PF01541 (GIY-YIG) and PF07282 (OrfB_Zn_ribbon) HMM: no hit",
        fontsize=5.9, color="#333333", ha="left", va="top")

# ---------------- B: alignments ----------------
ax = fig.add_subplot(gs[0, 1])
al = p1["alignments_BLOSUM45_local"]
rows = [("vs AsCas12f1\n(422 aa)", al["cand_vs_AsCas12f1"], NAVY, 0.95),
        ("vs homolog A0A6N7XIU3\n(214 aa)", al["cand_vs_homolog"], TEAL, 0.15)]
for lab, d, col, yy in rows:
    ax.barh(yy, d["aligned_columns"], height=0.34, color=col, alpha=0.28, edgecolor=col)
    ax.barh(yy, d["identities"], height=0.34, color=col, edgecolor=col)
    ax.text(d["aligned_columns"] + 8, yy, f"{d['identities']}/{d['aligned_columns']} aligned, "
            f"{d['identity_pct']}% id, score {d['score']:.0f}", va="center", fontsize=6.8)
ax.set_yticks([0.95, 0.15])
ax.set_yticklabels([r[0] for r in rows], fontsize=7.0)
ax.set_xlim(0, 480)
ax.set_ylim(-1.35, 1.65)
ax.set_xlabel("candidate-aligned columns (dark = identical; light = aligned)", fontsize=7.5)
ax.set_title("B  BLOSUM45 local alignment: candidate vs AsCas12f1 and homolog", loc="left",
             fontweight="bold", fontsize=9.2)
ax.grid(axis="x", alpha=0.14)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(0.0, -0.32,
        "mapping (AsCas12f1 → candidate):  D225→S233 · E324→gap · D401→gap · C372→C368 · C375/C391/C394→gap\n"
        "homolog (A0A6N7XIU3 → candidate):  R152→R395 · E177→E423  (exact match at both residues)\n"
        "homolog alignment covers 29.7% of the 526-aa fusion (156 aa); 32.1% identity",
        fontsize=6.1, color="#333333", va="top")

# ---------------- C: template coverage ----------------
ax = fig.add_subplot(gs[1, 0])
hits = af3["template_checks"]["guide"]["hits"]
ax.set_xlim(0, 760)
ax.set_ylim(-2.6, len(hits) + 1.25)
ax.axvspan(372, 462, color="#D8E8E0", alpha=0.7, zorder=0)
ax.text(417, len(hits) + 0.45, "GIY-YIG 372–462", ha="center", fontsize=6.4, color="#164236")
for i, h in enumerate(hits):
    yv = len(hits) - 1 - i
    is_cas = ("Cas" in h["description"])
    ax.barh(yv, h["query_max"] - h["query_min"] + 1, left=h["query_min"], height=0.42,
            color=NAVY if is_cas else GREY, alpha=0.85)
    ax.text(h["query_max"] + 8, yv, f"{h['pdb_id']} · {h['description']} · query {h['query_min']}–{h['query_max']} · "
            f"overlap 372–462 = {h['query_overlap_GiY_372_462']}", va="center", fontsize=6.4)
ax.set_yticks([])
ax.set_xlabel("query residue (template query numbering, = fusion 1–526)", fontsize=7.3)
ax.set_title("C  Template coverage: no GIY-YIG nuclease template in the template-ON AF3 jobs",
             loc="left", fontweight="bold", fontsize=9.2)
ax.grid(axis="x", alpha=0.14)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
tpl = p1["homolog_A0A6N7XIU3"]
ax.text(2, -1.25,
        f"AFDB A0A6N7XIU3 v{tpl['afdb_latest_version']} (pLDDT {tpl['afdb_global_plddt']}): templates "
        f"{', '.join(tpl['afdb_templates'])} — 1YD6/4XLG are GIY-YIG nucleases → template-circular.\n"
        f"AF3 template-free job (282004): templates/ absent; _ma_template = 0 lines in all 5 mmCIFs.",
        fontsize=6.0, color="#333333", va="top")

# ---------------- D: funnel + HMM + novelty ----------------
ax = fig.add_subplot(gs[1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(-0.35, 1.0)
ax.axis("off")
rf = p1["representative_fusion"]
ax.set_title("D  Table S1 selection funnel and search summary", loc="left",
             fontweight="bold", fontsize=9.2)
steps = [("Table S1 representative sequences", 127994, 0.82, NAVY),
         ("≥430 aa with R at 395 and E at 423", rf["rows_with_R395_E423_ge430"], 0.56, NAVY),
         ("PF10544-positive among those 47", len(rf["pf10544_positive_among_47"]), 0.30, TEAL)]
for lab, n, yy, col in steps:
    w = 0.10 + 0.80 * (n ** 0.24) / (127994 ** 0.24)
    ax.add_patch(Rectangle((0.03, yy), w, 0.10, facecolor=col, alpha=0.30, edgecolor="none"))
    ax.text(0.04, yy + 0.115, f"{n:,}", fontsize=9.5, color=col, fontweight="bold", va="bottom")
    ax.text(0.04, yy - 0.015, lab, fontsize=6.9, color="#333333", va="top")
ax.text(0.03, 0.06, f"→ candidate  {rf['c30_id']}  ({rf['length_aa']} aa)",
        fontsize=6.9, color=TEAL, fontweight="bold", va="top")
ax.text(0.03, -0.06,
        "Additional phase-1 results: HMM PF10544 372–462 score 16.9, i-E 3.9×10⁻⁷ (PF01541/PF07282 none); "
        "RuvC-I D225→S233, E324/D401 gaps; zinc finger lost (1/4 Cys); homolog R152→R395, E177→E423; "
        "prior audits 0 teams (scoped public indexes; X not searched).",
        fontsize=5.9, color="#333333", va="top", wrap=True)

fig.suptitle("Claude Conjecture #282 — Phase 1 re-verification: representative fusion, degenerate RuvC, fused GIY-YIG, templates",
             fontsize=10.6, fontweight="bold", y=0.985)
fig.text(0.5, 0.012,
         "Source: results/phase1_summary.json; Table S1 = Altae-Tran et al. 2023 Science (PMC10910872, 127,994 representative sequences); "
         "8J12 = AsCas12f1–sgRNA–target DNA (Hino et al. 2023 Cell).",
         ha="center", fontsize=6.4, color="#555555")
fig.subplots_adjust(left=0.055, right=0.985, top=0.915, bottom=0.085)
out = os.path.join(FIG, "fig2_phase1_reverification")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
