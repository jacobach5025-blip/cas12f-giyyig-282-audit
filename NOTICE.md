# NOTICE — attribution, AF3 terms, prior-work respect and licence scope

**Version 1.0.0 · 업데이트: 2026-12-28 12:12 KST**

> **Status note.** This is a **public preprint package** — GitHub [jacobach5025-blip/cas12f-giyyig-282-audit](https://github.com/jacobach5025-blip/cas12f-giyyig-282-audit) (Release [`v1.0.0`](https://github.com/jacobach5025-blip/cas12f-giyyig-282-audit/releases/tag/v1.0.0), id 500288363; tag → `cf4b2de`) · Zenodo record [25703811](https://zenodo.org/records/25703811) (v1.0.0 Version DOI [10.5281/zenodo.25703811](https://doi.org/10.5281/zenodo.25703811); Concept DOI [10.5281/zenodo.25703810](https://doi.org/10.5281/zenodo.25703810)). **Three** AlphaFold Server jobs were executed by the author (each 5 models, 15 models in total): (i) `cas12f_giyyig282_repfusion_guide_TTNdsDNA` — 526-aa fusion + 8J12 sgRNA surrogate (match spacer) + 35-bp TTN design dsDNA, seed **282001**, `useStructureTemplate: true`; (ii) `cas12f_giyyig282_repfusion_guide_TTNdsDNA_noTpl` — identical sequences, seed **282004**, `useStructureTemplate: false` (no `templates/` directory, zero `_ma_template` rows); (iii) `cas12f_giyyig282_repfusion_scrambled_guide` — reversed 20-nt spacer guide, seed **282002**, `useStructureTemplate: true`. Two further Phase-1 inputs (monomer, seed 282003; GIY-YIG domain-only, seed 282005) were prepared but **not submitted**.

## 1. Scope

This package is the record of a computational preprint prepared on 2026-12-28 (KST) that independently audits Claude Conjecture #282 (Cas12f-like phage proteins with a degenerate RuvC and a fused GIY-YIG domain). It contains no new wet-lab data and has not been peer reviewed. **Author:** Gilboda (@gilboda1), Ph.D. · **ORCID:** [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561). **Status:** public preprint — GitHub Release v1.0.0 (id 500288363) · Zenodo record 25703811 (Version DOI [10.5281/zenodo.25703811](https://doi.org/10.5281/zenodo.25703811); Concept DOI [10.5281/zenodo.25703810](https://doi.org/10.5281/zenodo.25703810)).

## 2. AI collaboration notice

The analysis scripts, figures, manuscript text and this notice were prepared by Gilboda (@gilboda1), Ph.D., working with an AI research assistant (Claude-based agent, Anthropic) in the Gilboda one-person laboratory as a computational and editorial aid. All quantitative statements are traceable to the scripts in `scripts/` and the JSON/CSV files in `results/` and can be recomputed from public data and the local raw AF3 outputs. The author is responsible for all scientific claims, interpretations and errors. AI tools were not authors and are not listed as such.

## 3. Prior independent work — respect and citation

Conjecture #282 was searched in public indexes on 2026-12-27 (Zenodo 36 cached “Claude Conjectures” records, GitHub repositories and issues, Europe PMC, OpenAlex, Crossref, PostPrint, cached general web); **no prior independent audit was found (0 teams)** within those indexes (X not searched; OpenAlex anonymous queries hit rate limits and are partially complete). This is a scoped index statement, not a priority claim. We explicitly acknowledge:

- **Anthropic** — *Claude Conjectures — Conjecture #282: Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain*, Version 2, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/282> (status conjecture/Open; content_sha256 7f74eb36…3efe).
- **Altae-Tran, H. et al.** — *Science* **382**, 42–50 (2023), doi:10.1126/science.adi1910 — Table S1 (127,994 representative sequences; PMC10910872 / NIHMS1969090).
- **Hino, T. et al.** — *Cell* **186**, 4920–4935 (2023), doi:10.1016/j.cell.2023.08.031 — AsCas12f1–sgRNA–target DNA structure, PDB **8J12** (sgRNA entity 4, 224 nt; DNA entities 2 and 3, 38 nt), and AsCas12f1 chemistry.
- **Wu, T. et al.** — *Nature Chemical Biology* **19**, 1384–1393 (2023), doi:10.1038/s41589-023-01380-9 — AsCas12f structure and catalytic residues D225/E324/D401 (D364A control).
- **UniProt / AlphaFold DB** — AsCas12f1 A0A2U3D0N8; homolog A0A6N7XIU3 (*Tissierella pigra*); AF-A0A6N7XIU3-F1 v6 (templates 1YWL, 1YD6, 1ZG2, 4XLG); RCSB PDB 1LN0 (I-TevI R27A) — queried 2026-12-27.
- **Pfam** — PF10544 (T5orf172), PF01541 (GIY-YIG), PF07282 (OrfB_Zn_ribbon; Pfam 37.0).
- **AF3 template structures** returned in the jobs: 7L48 (Cas12f), 7C7L (Cas14a.1), 5IVA and 2N8X (LptE).
- **AlphaFold 3** — Abramson et al. 2024 *Nature* 630, 493–500; AlphaFold Server output used under its Output Terms of Use.

Prior-work files were read for comparison only; their content remains under their authors' terms, and nothing from them is relicensed here.

## 4. AlphaFold terms and AF3 status

- **AlphaFold Server output (three completed jobs: `cas12f_giyyig282_repfusion_guide_TTNdsDNA`, seed 282001, 5 models, template ON; `cas12f_giyyig282_repfusion_guide_TTNdsDNA_noTpl`, seed 282004, 5 models, template-free; `cas12f_giyyig282_repfusion_scrambled_guide`, seed 282002, 5 models, template ON — 15 models total).** The summary confidence metrics (ipTM/pTM, chain-pair ipTM, chain-pair PAE minimum, fraction_disordered, has_clash), pLDDT values, distances, contact counts, base-pairing counts and per-model statistics reported in `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `results/af3_15model_table.csv`, `results/af3_15model_table.json`, `results/af3_summary.json`, `results/verified_numbers.json`, `results/per_residue_plddt.json`, `results/structure_rmsd.json` and `figures/fig1`, `fig3`, `fig4` are derived from AlphaFold Server output and remain subject to the **AlphaFold Server Output Terms of Use** (`terms_of_use.md`; <https://alphafoldserver.com/output-terms>). Our use is non-commercial academic research with open publication; no commercial use, no automated ligand-docking, no model training. **No AF3 output coordinates (mmCIF), full_data JSON, PAE matrices or MSAs are redistributed**; Figure 3 reads PAE matrices directly from the raw AF3 output directory at plot time.
- **Chain identity.** AF3 assigned chain labels in the output in the order **A = protein (526 aa), B = DNA 35 nt (input “NTS”), C = DNA 35 nt (input “TS”), D = sgRNA (224 nt)** — *not* the order of the input JSON (protein, RNA, DNA, DNA). This was verified for all 15 models from the output mmCIF sequences (`label_asym_id`) and from the full-data token counts (A 526, B 35, C 35, D 224); all numbers use this verified mapping.
- **AlphaFold Server inputs.** The three job-request JSONs in `inputs/` match the submitted `job_request.json` files (names, seeds 282001/282004/282002, protein 526 aa, RNA 224 nt, DNA 35 nt ×2, 820 tokens, `useStructureTemplate` true/true/false, dialect alphafoldserver v3). Templates in the template-ON jobs: 7L48 Cas12f (query 198–377), 7C7L Cas14a.1 (204–377), 5IVA LptE (203–318), 2N8X LptE (203–278) — protein only; the template-free job has no `templates/` directory and zero `_ma_template` rows.
- **Public databases.** Table S1 (PMC Open Access), UniProt, Pfam, AlphaFold DB v6, RCSB PDB were queried on 2026-12-27 and remain subject to their providers' terms. No individual-level human data are involved.

## 5. What this package does NOT claim

1. No priority claim (“first audit” beyond the scoped 0-team statement for the searched indexes; X not searched).
2. No claim that the fusion cleaves DNA: cleavage was not measured; AF3 cannot establish catalysis.
3. No claim that the fusion's own guide RNA was modelled: the 146-column covariance-model guide is not public; PDB 8J12 AsCas12f1 sgRNA 224 nt was used as a structural surrogate (sgRNA pLDDT 44.3–49.9, low-to-moderate).
4. No claim of correct target-strand/PAM recognition: the input design placed the 5′-TTA (TTN) PAM 5′ of the reverse-complement protospacer on chain B (the spacer-complementary strand), whereas in 8J12 the TTN-like PAM lies 5′ of the spacer-identical protospacer on the displaced strand. The observed spacer–chain B pairing (20/20) and chain C displacement follow from this design; the PAM–protospacer strand polarity is reversed relative to 8J12.
5. No claim based on atom distances alone: in the scrambled-guide control the DNA also grazes R395/E423 in 4/5 models (2.12–4.72 Å; m0 R395–B 4.72 / E423–B 2.89; m2 4.22/2.14; m3 4.14/3.65; m4 R395–C 2.12 Å; m1 14.78 Å). The guide-specific signal is carried by ipTM, chain-pair ipTM, PAE minima and pLDDT.
6. No claim that AF3 confidence is binding affinity or a physical energy; `has_clash = 0.0` coexists with 0.56–1.61 Å protein–sgRNA heavy-atom distances.
7. No reproduction of the conjecture's population statistics (33 fusions, 68 loci, 50 groups, HHsearch 99.8 %/98.2 %, six active-site residues 33/33, mean 39 % identity, clade 0.999, Mantel r = 0.48, scaffold 55/68, TTN 13/14, metagenomic 67/80) — **[미확인]**.
8. No 1:1 author-confirmed attribution of the representative fusion: the accession is not printed in the conjecture; `IMG_3300015360&&0163144_10299037&&10_1591_-1` is the unique Table S1 sequence satisfying all stated criteria (inference).
9. No statistical inference from the 5 models per job: one seed per job; the five models are not independent biological replicates. The exact 5-vs-5 permutation probability (0.0040) is descriptive only.

## 6. Licence scope

- Code in `scripts/` : MIT (`LICENSE`).
- Text, tables and figures: CC BY 4.0 (`LICENSE-DATA`), except AF3-derived numbers and figures which are additionally subject to the AlphaFold Server Output Terms of Use (`terms_of_use.md`).
- Raw public data (Table S1, UniProt, PDB, AlphaFold DB, Pfam) remain under their providers' terms and are not relicensed here. Raw AF3 outputs are not redistributed.

---

**업데이트: 2026-12-28 12:12 KST** · v1.0.0 · published preprint · Version DOI 10.5281/zenodo.25703811 (Concept DOI 10.5281/zenodo.25703810) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
