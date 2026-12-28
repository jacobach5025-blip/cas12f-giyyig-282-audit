# #282 Cas12f–GIY-YIG fusion — independent computational preprint package: Phase 1 re-verification (Table S1 representative fusion, degenerate RuvC, PF10544 GIY-YIG, template circularity) and a three-job (15-model) AlphaFold 3 guide-specific assembly test with a template-free control (v1.0.0 public preprint; Zenodo Version DOI 10.5281/zenodo.25703811; Concept DOI 10.5281/zenodo.25703810)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25703811-brightgreen.svg)](https://doi.org/10.5281/zenodo.25703811)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25703810-blue.svg)](https://doi.org/10.5281/zenodo.25703810)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-28 12:12 KST** · **Version 1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25703811](https://doi.org/10.5281/zenodo.25703811)** · **Concept DOI: [10.5281/zenodo.25703810](https://doi.org/10.5281/zenodo.25703810)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** public preprint — GitHub [jacobach5025-blip/cas12f-giyyig-282-audit](https://github.com/jacobach5025-blip/cas12f-giyyig-282-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/cas12f-giyyig-282-audit/releases/tag/v1.0.0) (id 500288363) · Zenodo record [25703811](https://zenodo.org/records/25703811) (v1.0.0)
**Licence:** code MIT (`LICENSE`) · text, tables, figures CC BY 4.0 (`LICENSE-DATA`) · AF3-derived data under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf) · **Audit notice:** [`NOTICE.md`](NOTICE.md)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. What this package is (and is not)

An independent computational audit of **Claude Conjecture #282** (*Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain*, Version 2, 2026-12-17, <https://conjectures.claude.com/genome-gazing/282>; `content_sha256 7f74eb36…3efe`; status conjecture/Open).

1. **Phase 1 — public-record re-verification** (`results/phase1_summary.json`; `scripts/00_phase1_recompute.py`): identification of the representative fusion in Table S1 of Altae-Tran et al. 2023 (127,994 representatives), Pfam HMM scans (PF10544/PF01541/PF07282), BLOSUM45 alignment to AsCas12f1 (A0A2U3D0N8) and homolog A0A6N7XIU3, AlphaFold DB v6 template records, 8J12 reference sequences, and a scoped prior-audit ledger (0 teams in the searched public indexes; X not searched).
2. **Phase 2 — AF3, three jobs × 5 models = 15 models** (one seed per job):
   - `guide` — 526-aa fusion + 8J12 AsCas12f1 sgRNA surrogate 224 nt (match 20-nt spacer) + 35-bp dsDNA with 5′-TTA (TTN) design, `useStructureTemplate: true`, seed **282001**;
   - `notpl` — identical sequences, `useStructureTemplate: false`, seed **282004** (template-free control: no `templates/` directory, zero `_ma_template` rows in all 5 mmCIFs);
   - `scr` — scrambled (reversed 20-nt spacer) guide, same scaffold, template ON, seed **282002**.

**Chain identity (verified, not assumed).** For every one of the 15 models the output mmCIF sequences and full-data token counts give **A = protein (526 aa, 526 tokens) · B = DNA 35 nt = input “NTS” (TTAGCCAAGCGCA…; 35 tokens) · C = DNA 35 nt = input “TS” (TTTTCTAATTTAGG…; 35 tokens) · D = sgRNA 224 nt (224 tokens)** — *not* the input JSON order (protein, RNA, DNA, DNA). `scripts/01_analyze_af3_15models.py` asserts this for every model before any metric is computed. All chain-pair numbers (A–B, A–C, A–D) use this verified mapping.

**It does NOT claim** that the fusion cleaves DNA; that AF3 confidence is catalytic evidence; that the fusion's own (unpublished) guide RNA was used; that the surrogate dsDNA reads the PAM correctly (its PAM–protospacer strand polarity is reversed relative to 8J12 — see `MANUSCRIPT.md` §3.4); or that the conjecture's metagenomic/population statistics were reproduced (**[미확인]**). See `NOTICE.md` §5 and `MANUSCRIPT.md` §5.

---

## 2. Headline results (all recomputed by `scripts/01_analyze_af3_15models.py` / `scripts/00_phase1_recompute.py`)

### 2.1 Phase 1 — representative fusion, degenerate RuvC, GIY-YIG, templates (Figure 2)

- **Representative fusion pinpointed.** Table S1 127,994 representatives → **47** rows ≥430 aa with R at 395 and E at 423 → PF10544 HMM scan yields **one hit**: `IMG_3300015360&&0163144_10299037&&10_1591_-1` (526 aa; SHA-256 `99b164e5…c1dae`; `R395`, `E423`; Table S1 `N_cr 8`, `N_eff 11.89`, `weighted_icity 0.67`). Attribution is an inference (the conjecture prints no accession).
- **Degenerate RuvC reproduced.** AsCas12f1 catalytic triad **D225/E324/D401** → **S233** (non-acidic), **E324 and D401 → alignment gaps**; of zinc-finger C372/C375/C391/C394 only **C372→C368** aligns; PF07282 (OrfB_Zn_ribbon) HMM no hit. BLOSUM45 local alignment: AsCas12f1 score **218**, 85/306 identities (**27.8 %**); homolog A0A6N7XIU3 score **106**, 50/156 identities (**32.1 %**; 29.7 % coverage).
- **GIY-YIG (PF10544/T5orf172).** Envelope **372–462 (91 aa)**, alignment 373–458, domain score **16.9**, i-E **3.9×10⁻⁷**; PF01541 (GIY-YIG) silent. Homolog **R152→R395, E177→E423** exact (I-TevI R27/E75 equivalents).
- **Original-text discrepancy.** Method “AsCas12f1 position 364” does not match the literature catalytic triad D225/E324/D401 (D364A retains activity, Wu et al. 2023); D364 maps to T360, a non-catalytic residue.
- **AFDB template circularity.** AFDB v6 **AF-A0A6N7XIU3-F1** (214 aa; global pLDDT 84.88) has templates **1YWL, 1YD6, 1ZG2, 4XLG** — 1YD6 (UvrC GIY-YIG) and 4XLG (Slx1 GIY-YIG) are GIY-YIG nucleases. 1LN0 (I-TevI) is not a template, but the fold is GIY-YIG-templated → the conjecture's TM 0.50 to 1LN0 is partially circular.
- **Prior audits.** 0 teams (Zenodo 36 records, GitHub repos+issues, Europe PMC, OpenAlex, Crossref, PostPrint/cached web; 2026-12-27; X not searched). Not a priority claim.

### 2.2 AF3 — three jobs, 15 models (Figures 1, 3, 4; Appendix A)

| Metric | Match guide, template ON (282001) | Match guide, template-free (282004) | Scrambled guide, template ON (282002) |
| --- | --- | --- | --- |
| ipTM | **0.67–0.68** | **0.64–0.67** | **0.14 (5/5)** |
| pTM | 0.65–0.67 | 0.64–0.66 | 0.37–0.38 |
| `has_clash` | 0.0 (5/5) | 0.0 (5/5) | 0.0 (5/5) |
| chain-pair ipTM **A–B (NTS)** | **0.78–0.79** | **0.73–0.77** | 0.10–0.16 |
| chain-pair ipTM **A–C (TS)** | 0.56–0.59 | 0.54–0.57 | 0.10–0.16 |
| chain-pair ipTM **A–D (sgRNA)** | **0.66–0.67** | **0.62–0.66** | 0.11–0.14 |
| PAE min **A→D** (row A, col D) | **1.87–2.22 Å** | **2.14–2.83 Å** | **20.76–24.38 Å** |
| PAE min A→B | 2.02–2.22 Å | 2.35–2.96 Å | 19.89–26.39 Å |
| PAE min A→C | 2.27–2.52 Å | 2.53–3.23 Å | 20.15–26.08 Å |
| pLDDT protein Cα | **76.89–77.24** | **76.23–76.82** | **69.11–70.06** |
| pLDDT core 1–371 Cα | 84.30–84.63 | 83.38–84.02 | 73.62–74.53 |
| pLDDT **GIY-YIG 372–462 Cα** | **71.12–72.29** | **72.03–73.08** | **69.19–71.01** |
| pLDDT sgRNA (D) | **47.51–49.85** | **44.34–48.96** | **25.21–26.68** |
| pLDDT DNA (B+C) | **58.06–60.53** | **54.94–58.00** | **29.52–32.24** |
| spacer–B base pairs (of 20) | 20/20 (5/5) | 20/20 (5/5) | 0/20 (5/5) |
| B–C duplex base pairs (of 35) | 12/35 (5/5) | 12/35 (5/5) | 35/35 (5/5) |
| R395–DNA (Å) | 4.59–7.97 | 3.01–8.70 | 2.12–19.66 |
| E423–DNA (Å) | 7.16–15.47 | 6.17–13.63 | 2.14–14.78 |

- **Complete separation (5/5) of both match-guide jobs from scrambled** for ipTM, pTM, all chain-pair ipTM, all PAE minima and all pLDDT measures; **template removal costs almost nothing** (mean ipTM −0.018; GIY-YIG Cα pLDDT slightly higher without templates: 72.0–73.1 vs 71.1–72.3).
- **Templates (ON jobs):** 7L48 Cas12f (query 198–377), 7C7L Cas14a.1 (204–377), 5IVA LptE (203–318), 2N8X LptE (203–278) — protein-only, ≤6 residues of the GIY-YIG envelope 372–462, **no GIY-YIG nuclease template**. Template-free job: no templates, `_ma_template` = 0 rows.
- **Guide–DNA pairing.** In all 10 match-guide models the 20-nt sgRNA spacer pairs **20/20 with chain B nt 4–23** (not chain C), melting the 20-bp protospacer duplex (B–C 12/35). In scrambled, the **35/35 B–C duplex stays intact** and the guide makes 0 pairs.
- **Strand-polarity caveat.** In 8J12 the TTN-like PAM TTA sits 5′ of the spacer-identical protospacer on the displaced strand (entity 3 positions 10–12); the sgRNA pairs with the complementary strand (entity 2, 17/20). The AF3 input design placed TTA 5′ of the *reverse-complement* protospacer on chain B (spacer-complementary) — i.e. the PAM–protospacer strand polarity is reversed relative to 8J12. Guide–chain B pairing is therefore expected from the input and **not** evidence of correct target-strand/PAM recognition.
- **Active-site distance caveat.** **Scrambled models also graze R395/E423** in 4/5 (m0 R395–B 4.72 / E423–B 2.89 Å; m2 4.22/2.14; m3 4.14/3.65; m4 R395–C 2.12 Å; m1 14.78 Å). The shortest active-site–DNA distances are in the negative control, so atom-distance metrics alone cannot establish catalysis or target binding; the guide-specific signal is ipTM/PAE/pLDDT.
- **Structural convergence.** Core 1–371 pairwise Cα RMSD (mean): guide 1.2 Å, template-free 5.05 Å (4/5 models match guide at 0.8–1.4 Å; noTpl3 is an outlier at 9–11 Å), scrambled 8.65 Å. GIY-YIG fold internal geometry is identical across all 15 models (internal-distance correlation 0.98–0.99).
- **Steric note.** `has_clash = 0.0` in all 15 models, yet protein–sgRNA minimum heavy-atom distances are 0.56–1.61 Å (up to 42 atom pairs <2 Å in scrambled).

**Figures**
- **Figure 1** — `figures/fig1_af3_15model_benchmark.png` (300 dpi): (A) global ipTM/pTM, (B) chain-pair ipTM A–D/A–B/A–C, (C) PAE minima, (D) protein Cα & GIY-YIG Cα pLDDT, (E) sgRNA & DNA pLDDT, (F) structural convergence RMSD.
- **Figure 2** — `figures/fig2_phase1_reverification.png` (300 dpi): (A) 526-aa domain architecture/mapping, (B) BLOSUM45 alignment, (C) template coverage & AFDB template circularity, (D) Table S1 funnel.
- **Figure 3** — `figures/fig3_guide_dna_interface.png` (300 dpi): (A) sgRNA per-nt pLDDT, (B) base-pairing state, (C) protein–nucleic contacts, (D–F) PAE matrices (guide, noTpl, scrambled m0).
- **Figure 4** — `figures/fig4_active_site_and_fold.png` (300 dpi): (A) R395/E423–DNA distances, (B) distances to chain B vs C, (C) protein Cα pLDDT profile, (D) core 1–371 pairwise Cα RMSD heatmap.

---

## 3. Files

| Path | What it is |
| --- | --- |
| `MANUSCRIPT.md` | English manuscript (authoritative text; tables; appendices) |
| `MANUSCRIPT_KO.pdf` | Korean typeset version with 300-dpi figures (ReportLab) |
| `README.md` · `CITATION.cff` · `NOTICE.md` · `LICENSE` · `LICENSE-DATA` · `terms_of_use.md` | package metadata, attribution, licence, AF3 output terms |
| `figures/fig1–fig4` (`.png` 300 dpi + `.pdf`) | Figures 1–4 |
| `results/phase1_summary.json` | Phase-1 recomputed numbers (Table S1, HMM, alignments, 8J12, templates, novelty) |
| `results/af3_15model_table.json` / `.csv` | per-model recomputed metrics (15 rows) + extras (contacts, pairing arrays) |
| `results/af3_summary.json` | ranges and comparisons (guide vs scr, noTpl vs scr, noTpl vs guide), RMSD summary |
| `results/verified_numbers.json` | chain-map evidence, input checks, template checks, SHA-256 |
| `results/per_residue_plddt.json` · `results/structure_rmsd.json` | figure source data (PAE matrices are read from the raw AF3 output, not redistributed) |
| `scripts/00_phase1_recompute.py` … `scripts/06_build_ko_pdf.py` | reproduction scripts (see `scripts/README.md`) |
| `scripts/phase1/` | Phase-1 original scripts (novelty audit, input construction, verification summary) |
| `inputs/` | 5 AF3 v3 input JSONs (3 submitted + monomer/domain-only prepared), sequences FASTA, metadata |

---

## 4. Reproduce

```bash
cd publish/cas12f-giyyig-282-audit
python3 scripts/00_phase1_recompute.py            # reads ../../research/cas12f-giyyig-282
python3 scripts/01_analyze_af3_15models.py --af3-root ../../research/cas12f-giyyig-282
python3 scripts/02_make_fig1_benchmark.py
python3 scripts/03_make_fig2_phase1.py
python3 scripts/04_make_fig3_interface.py
python3 scripts/05_make_fig4_active_fold.py
python3 scripts/06_build_ko_pdf.py
```

Dependencies: Python 3.12 · numpy · pandas · matplotlib · reportlab · PyMuPDF · biopython · pyhmmer (see `requirements.txt`). Raw AF3 outputs are not redistributed.

---

## 5. Chain map, template and citation notes

- **AF3 chain map (all 15 models):** A = fusion protein 526 aa · B = DNA 35 nt (input NTS; spacer-complementary; carries designed 5′-TTA) · C = DNA 35 nt (input TS; spacer-sense) · D = sgRNA 224 nt (8J12 surrogate).
- **AF3 inputs submitted:** seeds 282001 (guide, template ON), 282004 (guide, template-free), 282002 (scrambled, template ON). Prepared but not submitted: 282003 monomer, 282005 GIY-YIG domain-only.
- **Citation:** see `CITATION.cff`. If you use this package, please also cite Claude Conjecture #282 (Anthropic, Version 2, 2026-12-17), Altae-Tran et al. 2023 *Science*, Wu et al. 2023 *Nat Chem Biol*, and Hino et al. 2023 *Cell* (PDB 8J12).
- **Publication record:** v1.0.0 is published as GitHub Release [`v1.0.0`](https://github.com/jacobach5025-blip/cas12f-giyyig-282-audit/releases/tag/v1.0.0) (id 500288363) and archived on Zenodo — record [25703811](https://zenodo.org/records/25703811); Version DOI [10.5281/zenodo.25703811](https://doi.org/10.5281/zenodo.25703811); Concept DOI [10.5281/zenodo.25703810](https://doi.org/10.5281/zenodo.25703810).
