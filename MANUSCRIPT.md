# Independent computational audit of Claude Conjecture #282 — a Cas12f-like phage protein with a degenerate RuvC and a fused GIY-YIG domain: a three-job (15-model) AlphaFold 3 guide-specific assembly test with a template-free control

**업데이트: 2026-12-28 12:12 KST** · **Version 1.0.0 — published (Release v1.0.0 · Zenodo record 25703811)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)**
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**DOI:** [10.5281/zenodo.25703811](https://doi.org/10.5281/zenodo.25703811) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25703810](https://doi.org/10.5281/zenodo.25703810); Zenodo record <https://zenodo.org/records/25703811>)
**Status:** public preprint — GitHub [jacobach5025-blip/cas12f-giyyig-282-audit](https://github.com/jacobach5025-blip/cas12f-giyyig-282-audit), Release `v1.0.0` (id 500288363); Zenodo record [25703811](https://zenodo.org/records/25703811) (v1.0.0)
**Licence:** code MIT (`LICENSE`) · text, tables, figures CC BY 4.0 (`LICENSE-DATA`) · AlphaFold Server output under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)
**Companion files:** `README.md` · `MANUSCRIPT_KO.pdf` (Korean typeset version) · `results/` · `figures/` · `scripts/` · `inputs/`

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## Abstract

**Background.** Claude Conjecture #282 (Version 2, 2026-12-17, <https://conjectures.claude.com/genome-gazing/282>; `content_sha256 7f74eb36…3efe`; status conjecture/Open) proposes that Cas12f-like phage proteins with a degenerate RuvC nuclease domain may cut DNA through a fused C-terminal GIY-YIG (PF10544/T5orf172) domain. The conjecture reports 33 full-length fusion proteins (68 loci), loss of the first RuvC catalytic aspartate and of the zinc finger, a C-terminal GIY-YIG domain related to I-TevI (TM 0.50 to 1LN0), and a TTN PAM. We audited what public data and AlphaFold 3 (AF3, AlphaFold Server) can test.

**Methods.** *Phase 1 (public-record re-verification, 2026-12-27):* identification of the representative fusion in Table S1 of Altae-Tran et al. 2023 (127,994 representative sequences), Pfam HMM scans (PF10544, PF01541, PF07282), BLOSUM45 local alignment to AsCas12f1 (A0A2U3D0N8) and to the cited homolog A0A6N7XIU3, AlphaFold DB v6 template records, and a scoped prior-audit search. *Phase 2 (AF3, 2026-12-28):* **three jobs × 5 models = 15 models**, one seed per job: (i) `guide` — fusion 526 aa + 8J12 AsCas12f1 sgRNA surrogate 224 nt + 35-bp dsDNA with a 5′-TTA (TTN) design, `useStructureTemplate: true`, seed **282001**; (ii) `notpl` — identical sequences, `useStructureTemplate: false`, seed **282004** (template-free control; no `templates/` directory, zero `_ma_template` rows in all 5 mmCIFs); (iii) `scr` — scrambled (reversed) 20-nt spacer, same scaffold, template ON, seed **282002**. All metrics were recomputed from raw AF3 output. **Chain identity was verified from the output mmCIF sequences and token counts for all 15 models: A = protein (526 aa), B = DNA 35 nt (input “NTS”), C = DNA 35 nt (input “TS”), D = sgRNA (224 nt)** — the AF3 output chain order differs from the input JSON order (protein, RNA, DNA, DNA).

**Results.** (1) *Phase 1.* The only PF10544-positive sequence among the 47 Table S1 representatives carrying R395 and E423 (≥430 aa) is `IMG_3300015360&&0163144_10299037&&10_1591_-1` (526 aa; AsCas12f1 local alignment score 218, 85/306 identities, 27.8 %; homolog alignment score 106, 50/156 identities, 32.1 %, 29.7 % coverage). The catalytic triad maps as D225→**S233** (non-acidic), E324 and D401 → alignment gaps; of the zinc-finger cysteines only C372→C368 is retained; PF10544 hits the C-terminal envelope 372–462 (91 aa; domain score 16.9, i-E 3.9×10⁻⁷), while PF01541 and PF07282 are silent. Homolog R152→R395 and E177→E423 exactly. The conjecture's Method text (“AsCas12f1 position 364”) does not match the literature catalytic triad D225/E324/D401 (D364A retains activity in Wu et al. 2023). The AlphaFold DB v6 model AF-A0A6N7XIU3-F1 (global pLDDT 84.88) was built with templates **1YWL, 1YD6, 1ZG2, 4XLG**, including the GIY-YIG nucleases 1YD6 (UvrC) and 4XLG (Slx1) — its GIY-YIG fold similarity to I-TevI is therefore template-circular. (2) *AF3, 15 models.* With the match guide, **guide (template ON)** and **template-free** jobs are nearly indistinguishable: ipTM **0.67–0.68** vs **0.64–0.67**, pTM 0.65–0.67 vs 0.64–0.66, chain-pair ipTM A–B **0.78–0.79** vs **0.73–0.77**, A–D **0.66–0.67** vs **0.62–0.66**, A–C **0.56–0.59** vs **0.54–0.57**, PAE minimum A→D **1.87–2.22 Å** vs **2.14–2.83 Å**, A→B 2.02–2.22 vs 2.35–2.96 Å, A→C 2.27–2.52 vs 2.53–3.23 Å, protein Cα pLDDT 76.89–77.24 vs 76.23–76.82, GIY-YIG (372–462) Cα pLDDT **71.12–72.29** vs **72.03–73.08**, sgRNA pLDDT 47.51–49.85 vs 44.34–48.96, DNA pLDDT 58.06–60.53 vs 54.94–58.00. The **scrambled guide** drops to ipTM **0.14 (5/5)**, pTM 0.37–0.38, pair ipTM A–B 0.10–0.16, A–C 0.10–0.16, A–D 0.11–0.14, PAE minimum A→D 20.76–24.38 Å, A→B 19.89–26.39 Å, A→C 20.15–26.08 Å, sgRNA 25.21–26.68, DNA 29.52–32.24, protein Cα 69.11–70.06, GIY-YIG Cα 69.19–71.01. Thus the guide-specific assembly signal is **complete (5/5) in both match-guide jobs** (ipTM +0.50 to +0.54 over scrambled) and survives removal of all templates (notpl−guide difference in mean ipTM −0.018). (3) *Geometry caveats.* In every guide/notpl model the 20-nt sgRNA spacer pairs 20/20 with **chain B** (nt 4–23; d(C1′)/base atom minima 2.4–2.9 Å) and not with chain C; the B–C duplex is melted over the 20-bp protospacer and retains only a 12-bp flank duplex, whereas in the scrambled models the full 35-bp B–C duplex remains (35/35 base pairs) and the guide does not contact DNA. However, in the reference PDB 8J12 the TTN PAM (TTA) sits 5′ of the spacer-identical protospacer on the displaced strand and the guide pairs with the complementary strand; the input design placed TTA 5′ of the reverse-complement protospacer on chain B, i.e. the PAM–protospacer strand polarity is reversed relative to 8J12, so the guide pairing with chain B cannot be read as correct-strand/PAM recognition. (4) *Active-site distances.* R395–DNA is 4.59–7.97 Å (guide), 3.01–8.70 Å (notpl; m2 3.01, m4 3.34, m0 4.16, m3 4.29, m1 8.70) and E423–DNA is 6.17–13.63 Å (notpl; m0 6.17). **The scrambled control also physically grazes R395/E423 in 4/5 models (m0 R395–B 4.72 Å / E423–B 2.89 Å; m2 4.22/2.14; m3 4.14/3.65; m4 R395–C 2.12 Å; m1 14.78 Å)** — simple atom-distance metrics therefore cannot establish catalytic activity or target binding. (5) *Templates.* The template-ON jobs used four protein-only templates — 7L48 (Cas12f; query 198–377), 7C7L (Cas14a.1; 204–377), 5IVA (LptE; 203–318), 2N8X (LptE; 203–278) — covering at most 6 of the 91 GIY-YIG residues (372–377) and no nuclease/giY-YIG template; the template-free job has none. The template-circularity concern for the AF3 GIY-YIG fold is therefore resolved by the independent template-free job, although the 8J12 sgRNA surrogate, the strand-polarity design issue and the low sgRNA/DNA pLDDT (low-to-moderate) remain.

**Conclusion.** AF3 gives a robust, template-independent, guide-dependent *in silico* assembly signal for the Cas12f–GIY-YIG fusion with a Cas12f sgRNA surrogate and a TTN-bearing dsDNA: global ipTM 0.64–0.68 versus 0.14 and PAE minima ~2–3 Å versus ~20–26 Å in 10/10 match-guide models (5/5 template ON, 5/5 template-free) and 5/5 scrambled controls. It does **not** demonstrate catalytic DNA cleavage, guide-directed target recognition of the fusion's own (unpublished) guide RNA, or productive target-strand pairing; atom-distance metrics near R395/E423 separate neither the jobs nor activity. *In vitro* cleavage is untested; one seed per job means the five models per job are not independent biological replicates.

**Keywords:** Claude Conjecture #282 · Cas12f · Cas12f1 · GIY-YIG · T5orf172 · PF10544 · RuvC degeneration · AlphaFold 3 · AlphaFold Server · template-free control · R395/E423 · structural audit

---

### Document information

| Item | Value |
| --- | --- |
| Title | Independent computational audit of Claude Conjecture #282 — a Cas12f-like phage protein with a degenerate RuvC and a fused GIY-YIG domain: a three-job (15-model) AlphaFold 3 guide-specific assembly test with a template-free control |
| Author | Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 |
| Version · resource type | v1.0.0 · **Preprint** (computational; not peer reviewed; no wet-lab data) |
| DOI | [10.5281/zenodo.25703811](https://doi.org/10.5281/zenodo.25703811) (v1.0.0 Version DOI) · [10.5281/zenodo.25703810](https://doi.org/10.5281/zenodo.25703810) (Concept DOI) |
| Status | Public preprint — GitHub [jacobach5025-blip/cas12f-giyyig-282-audit](https://github.com/jacobach5025-blip/cas12f-giyyig-282-audit), Release `v1.0.0` (id 500288363); Zenodo record [25703811](https://zenodo.org/records/25703811) (v1.0.0) |
| **업데이트** | **업데이트: 2026-12-28 12:12 KST** |
| Data date | 2026-12-27 (KST) Phase 1 public snapshots + 2026-12-28 (KST) AF3 3 jobs (15 models) |
| AF3 inputs | 3 submitted jobs: `cas12f_giyyig282_repfusion_guide_TTNdsDNA` 526 aa + sgRNA 224 nt + NTS/TS 35 bp (seed 282001, template ON) · `…_noTpl` same sequences (seed 282004, `useStructureTemplate: false`) · `…_scrambled_guide` reversed 20-nt spacer (seed 282002, template ON) — 5 models each; monomer (282003) and domain-only (282005) inputs prepared but not submitted |
| Chain map (verified) | A = protein (526 aa, 526 tokens) · B = DNA 35 nt = input NTS (TTAGCCAAGCGCA…; 35 tokens) · C = DNA 35 nt = input TS (TTTTCTAATTTAGG…; 35 tokens) · D = sgRNA 224 nt (224 tokens) — from output mmCIF sequences and full_data token counts, all 15 models |
| Templates | template ON (guide, scr): 4 protein-only hits — 7L48 Cas12f, 7C7L Cas14a.1, 5IVA LptE, 2N8X LptE (query 198–377; GIY-YIG 372–462 overlap 6 residues, no GIY-YIG template). template-free (notpl): no `templates/` directory, zero `_ma_template` rows |
| Licence | code MIT; text, tables, figures CC BY 4.0; AF3-derived data under AlphaFold Server Output Terms of Use |
| Honest-scope note | 0 prior audits in the searched public indexes (Zenodo, GitHub, Europe PMC, OpenAlex, Crossref, web; 2026-12-27; X not searched) — not a priority claim. Guide RNA is the 8J12 AsCas12f1 sgRNA surrogate (the conjecture's 146-column CM guide is not public). Catalytic cleavage untested. PAM–protospacer strand polarity of the surrogate dsDNA is reversed relative to 8J12. |

**Version history**

| Version | Date · update | Changes |
| --- | --- | --- |
| **v1.0.0** | 2026-12-28 · **업데이트: 2026-12-28 12:12 KST** | First build of the #282 package (single commit; subsequently published as GitHub Release v1.0.0 (id 500288363, tag on `cf4b2de`) and Zenodo record 25703811 — v1.0.0 Version DOI 10.5281/zenodo.25703811; Concept DOI 10.5281/zenodo.25703810). Phase 1 re-verification (Table S1 representative fusion 526 aa, R395/E423, PF10544 372–462, RuvC-I D225→S233, E324/D401 gaps, Zn-finger loss, homolog R152→R395/E177→E423, AFDB template circularity 1YD6/4XLG, Method “position 364” mismatch). Phase 2: **three AF3 jobs × 5 models = 15 models** — match guide template ON (282001), match guide template-free (282004), scrambled guide template ON (282002); chain identity re-verified for all 15 models (A protein, B DNA NTS, C DNA TS, D sgRNA); full recomputation of confidence, PAE, pLDDT, contact and active-site geometry; template-free control added to remove the template-circularity concern; strand-polarity and atom-distance caveats documented. Figures 1–4 (300 dpi PNG + PDF), 15-model table (Appendix A), verdict table (Appendix B), glossary (Appendix C), `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `README.md`, `CITATION.cff`, `NOTICE.md`, `LICENSE`, `LICENSE-DATA`, `terms_of_use.md`. |
| — | **2026-12-28 11:45 KST** | Document update stamp of the v1.0.0 build — cover, document information table, every page header/footer, and this version history carry the same `업데이트` timestamp. |
| — | **2026-12-28 12:12 KST** | Metadata update (DOI recorded): v1.0.0 published as GitHub Release (id 500288363) and Zenodo record 25703811 (Version DOI 10.5281/zenodo.25703811; Concept DOI 10.5281/zenodo.25703810) in README, CITATION.cff, NOTICE, MANUSCRIPT, LICENSE and LICENSE-DATA — metadata only; scientific text, numbers, scripts, figures and PDF unchanged. |

---

## 1. Introduction

Claude Conjecture #282 [1] states: *“Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain.”* The conjecture describes a family of **33 full-length fusion proteins** (68 loci, 50 groups at 90 % identity) in which the Cas12f-like RuvC domain has lost its first catalytic aspartate (0/33 retain the RuvC-I Asp vs 22/25 active Cas12f1), the zinc finger is absent (0/33 vs 74/77), and a C-terminal **T5orf172/GIY-YIG (PF10544)** domain is present (average identity 39 %, active-site motif 6 residues in 33/33). It links the fusion to a guide RNA scaffold (covariance model over 146 columns, 55/68 loci) and a **TTN PAM** (13/14 fusion spacers). The conjecture itself notes that *“six indirect tests did not find the genomic traces expected from cutting, and cleavage itself has not been measured.”*

We asked two questions. (i) Which public-record claims can be independently re-verified — in particular, can the representative fusion be pinpointed in the published 127,994-sequence Table S1 [2], and does its sequence reproduce the degenerate RuvC, the fused PF10544 domain and the R395/E423 (I-TevI R27/E75-equivalent) residues? (ii) Does a modern structure predictor (AF3) support the central structural hypothesis — that the fusion core binds a Cas12f-type sgRNA and a TTN-containing dsDNA in a guide-dependent way, with the GIY-YIG domain positioned near the DNA — and how much of that signal comes from templates? Phase 1 re-verified the public record; Phase 2 ran **three AF3 jobs** (match guide template ON, match guide template-free, scrambled guide template ON; 15 models total) and recomputed every metric from the raw output. All chain identities were verified from the output mmCIF and token counts.

**Scoped prior-audit statement.** Public indexes searched on 2026-12-27 (Zenodo 36 “Claude Conjectures” records, GitHub repositories and issues, Europe PMC, OpenAlex, Crossref, PostPrint/cached web) returned **no prior independent audit of #282 (0 teams)**; X/Twitter was not searched [미확인]. This is not a priority claim.

---

## 2. Methods

### 2.1 Phase 1 — public-record re-verification (`scripts/00_phase1_recompute.py`)

All inputs are the 2026-12-27 (KST) public snapshots kept in `research/cas12f-giyyig-282/data/` (not redistributed): the conjecture page JSON (`page-282-v2.live.json`, site index `site-index.live.json`), Table S1 of Altae-Tran et al. 2023 Science [2] (PMC10910872; `NIHMS1969090-supplement-Table_S1.tsv`, 127,994 rows, columns `c30_id … aa_seq`), UniProt entries AsCas12f1 **A0A2U3D0N8** (422 aa; active sites D225, E324, D401 and zinc-binding C372, C375, C391, C394 per UniProt/literature [3]) and homolog **A0A6N7XIU3** (214 aa, *Tissierella pigra*, gene FYJ83_10815), AlphaFold DB v6 model **AF-A0A6N7XIU3-F1** (`AF-A0A6N7XIU3-F1-model_v6.cif`), Pfam HMM files PF10544 (T5orf172), PF01541 (GIY-YIG), PF07282 (OrfB_Zn_ribbon, Pfam 37.0), and RCSB PDB 8J12 (AsCas12f1–sgRNA–target DNA, Hino et al. 2023 Cell [4]) entity sequences.

- **Table S1 scan:** rows of ≥430 aa with `seq[394] == R` and `seq[422] == E` were counted (47 rows) and scanned with PF10544 (pyhmmer). The candidate row `IMG_3300015360&&0163144_10299037&&10_1591_-1` (526 aa) was retrieved and SHA-256 hashed.
- **HMM scans:** pyhmmer (Pfam gathering thresholds) against the candidate for PF10544, PF01541 and PF07282.
- **Local alignment:** Biopython `PairwiseAligner`, BLOSUM45, mode local, open gap −11, extend gap −1; mapping of AsCas12f1 and homolog residue numbers onto the candidate.
- **AFDB template check:** `_ma_template_ref_db_details` loop of the AFDB mmCIF.
- **8J12 reference check:** entity 2/3 (38-nt DNA) and entity 4 (224-nt sgRNA) sequences; location of the spacer-identical and spacer-complementary segments and of the upstream TTA.

### 2.2 Phase 2 — AlphaFold Server jobs, inputs and chain identity

Three AF3 jobs (`dialect: alphafoldserver`, `version: 3`, one seed, 5 models each) used the representative fusion **526 aa** and the PDB 8J12 AsCas12f1 sgRNA **224 nt** as a structural surrogate (5′ scaffold 204 nt + 3′ spacer 20 nt `GGAAAUUAGGUGCGCUUGGC`), with a 35-bp dsDNA designed around a 5′-TTA (TTN) PAM:

| Job key | AF3 job name | Components | Tokens | Seed | Template |
| --- | --- | --- | ---: | --- | --- |
| `guide` | `cas12f_giyyig282_repfusion_guide_TTNdsDNA` | fusion 526 aa + sgRNA 224 nt (match spacer) + DNA 35 nt + DNA 35 nt | 820 | 282001 | `useStructureTemplate: true` |
| `notpl` | `cas12f_giyyig282_repfusion_guide_TTNdsDNA_noTpl` | identical sequences | 820 | 282004 | `useStructureTemplate: false` |
| `scr` | `cas12f_giyyig282_repfusion_scrambled_guide` | same protein/DNA + sgRNA with reversed 20-nt spacer `CGGUUCGCGUGGAUUAAAGG` | 820 | 282002 | `useStructureTemplate: true` |

The 35-nt DNA sequences as designed (and as present in the output): **chain B** 5′-`TTAGCCAAGCGCACCTAATTTCCTAAATTAGAAAA`-3′ (input label “NTS”; TTA + reverse-complement of the spacer + 12-nt 3′ flank) and **chain C** 5′-`TTTTCTAATTTAGGAAATTAGGTGCGCTTGGCTAA`-3′ (input label “TS”; reverse complement of chain B; contains the spacer-sense sequence at positions 13–32). A monomer input (seed 282003) and a GIY-YIG-domain-only input (seed 282005) were prepared but **not submitted**. The packaged input JSONs in `inputs/` are byte-identical to each run's `job_request.json` (checked by `scripts/01_analyze_af3_15models.py`; `results/verified_numbers.json → input_checks`).

**Chain identity (verified, not assumed).** AF3 output chain order was **A = protein (526 aa), B = DNA 35 nt (input NTS), C = DNA 35 nt (input TS), D = sgRNA 224 nt** in all 15 models — *not* the input JSON order (protein, RNA, DNA, DNA). The script asserts, for every model, that the CIF-derived sequences equal the expected protein, NTS, TS and guide/scrambled RNA, and that token counts are A 526, B 35, C 35, D 224. The `summary_confidences` matrices are indexed [A, B, C, D]; chain-pair values reported here use this verified mapping (e.g. A–D is the protein–sgRNA interface; A–B and A–C are the protein–NTS and protein–TS interfaces).

### 2.3 Recomputed metrics (`scripts/01_analyze_af3_15models.py`)

- **Global and chain-pair confidence:** `iptm`, `ptm`, `ranking_score`, `has_clash`, `fraction_disordered`, `chain_pair_iptm`, `chain_pair_pae_min` (reported as “row i → col j”, e.g. “A→D” = protein row, sgRNA column), from `summary_confidences_*.json`.
- **pLDDT:** atom-mean per chain (sgRNA D; DNA B+C combined; NTS B; TS C separately), protein **Cα** mean over 1–526 and over domains (core 1–371; N-terminal 1–197; 198–371; **GIY-YIG 372–462**; C-terminal tail 463–526), per-nucleotide sgRNA pLDDT (scaffold 1–204 vs spacer 205–224), per-residue protein profile from mmCIF B_iso values (`full_data` atom_plddts agree within 0.1).
- **Geometry (heavy atoms from mmCIF):** minimum distances A–D, A–B, A–C, B–C, D–B, D–C; protein–nucleic atom pairs <1.5 and <2.0 Å; protein contact residues (<4.0 Å) to each nucleic chain and their distribution over core/GIY-YIG/tail.
- **Active-site geometry:** R395 and E423 minimum heavy-atom distances to DNA (B+C), to chain B and to chain C separately, to DNA phosphate atoms (P/OP1/OP2), to the sgRNA, and their Cα distance to DNA.
- **Base-pairing state:** for each model, counts of base-atom pairs <4.5 Å for (i) sgRNA nucleotide 205+k vs chain B nucleotide 23−k (k = 0…19; anti-parallel pairing of the 20-nt spacer with the spacer-complementary strand B), (ii) sgRNA 205+k vs chain C 13+k (spacer-sense strand), and (iii) the B–C duplex (B_i vs C_{36−i}; 35 possible pairs, of which B4–23 = protospacer, B24–35 = flank).
- **Structural comparison:** pairwise Cα RMSD after Kabsch superposition over core 1–371, its sub-regions, GIY-YIG 372–462, tail 463–526, whole protein, and GIY-YIG after fitting on the core (domain orientation).
- **Statistics note:** the five models of one job share a single seed and are not independent biological replicates; 5/5 counts are descriptive. For a complete 5-versus-5 separation the exact permutation probability (one-sided) is 1/C(10,5) = 0.0040, reported only as a descriptive scale. Comparisons of the template-free job with the template-ON job use distributional (range/mean) differences.

---

## 3. Results

### 3.1 Phase 1 — representative fusion, degenerate RuvC and fused GIY-YIG (Figure 2; Table 1)

**The representative fusion maps to one Table S1 row.** Of the 127,994 representative sequences in Table S1 [2], **47** have length ≥430 aa with R at position 395 and E at position 423. Scanning those 47 with the PF10544 HMM (T5orf172) yields **a single hit**: `IMG_3300015360&&0163144_10299037&&10_1591_-1` (526 aa; SHA-256 `99b164e5…c1dae`). It is also the best BLOSUM45 local alignment to AsCas12f1 (score 218; 85 identities in 306 aligned columns, 27.8 %) and to the cited homolog A0A6N7XIU3 (score 106; 50/156, 32.1 %; 29.7 % of the 526-aa fusion), and maps **homolog R152→R395 and E177→E423 exactly** — matching the conjecture's Fig. 2a caption (“Arg152 and Glu177”) and R395/E423. The conjecture does not print the accession, so the assignment is an inference (the unique Table S1 sequence satisfying all criteria simultaneously), not a 1:1 confirmation by the authors.

**Degenerate RuvC is reproduced.** AsCas12f1 catalytic triad **D225 / E324 / D401** [3] maps to **S233** (non-acidic: the alternate acidic residue at this position is not conserved), and **E324 and D401 fall into alignment gaps** (RuvC-II and RuvC-III are absent/diverged; the C-terminal part is replaced by the GIY-YIG domain). Of the zinc-finger cysteines C372/C375/C391/C394 only **C372→C368** aligns; PF07282 (OrfB_Zn_ribbon) gives **no hit**. PF10544 hits the candidate at **envelope 372–462 (91 aa; alignment 373–458; domain score 16.9, i-E 3.9×10⁻⁷)**; PF01541 (GIY-YIG) and PF07282 are silent. **Original-text discrepancy:** the conjecture Method states *“A substitute acidic residue was sought at AsCas12f1 position 364.”* The literature catalytic triad is D225/E324/D401, and in Wu et al. 2023 [3] D364A retains activity; our alignment maps D364→T360, so “position 364” is not a catalytic residue. The rationale for that coordinate is unclear and should be corrected in the conjecture text.

**AFDB template circularity for the homolog.** The AlphaFold DB v6 model **AF-A0A6N7XIU3-F1** (214 aa; global pLDDT 84.88; 53.3 % of residues pLDDT ≥90) was built with four templates listed in `_ma_template_ref_db_details`: **1YWL, 1YD6, 1ZG2, 4XLG**. 1YD6 is the *Bacillus caldotenax* UvrC GIY-YIG domain and 4XLG is the *Candida glabrata* Slx1–Slx4 GIY-YIG nuclease; 1LN0 (I-TevI) itself is not a template, but the model's GIY-YIG fold is templated on GIY-YIG nucleases. The conjecture's **TM 0.50 to 1LN0 is therefore partially circular** as independent fold evidence. (The representative fusion has no UniProt/AFDB entry; the fusion models here come from AF3.)

**Table 1. Phase-1 claim-by-claim re-verification (summary; full detail in `results/phase1_summary.json` and `research/cas12f-giyyig-282/phase1-audit-2026-12-27.md`).**

| # | Conjecture #282 claim | Re-verified result (2026-12-27/28) | Verdict |
| --- | --- | --- | --- |
| 1 | 33 full-length fusions; 68 loci; 50 groups; 40 unfused; 12 outgroup; 25 active Cas12f1 | 33-protein set not public → not reproducible | **[미확인]** |
| 2 | RuvC-I Asp 22/25 active vs 0/33 fusions; zinc finger 74/77 vs 0/33; RuvC-III 0/33 | representative fusion: D225→**S233**; E324/D401 gaps; 1/4 Zn Cys; PF07282 no hit | **supported (representative)** [computed] |
| 3 | GIY-YIG C-terminal T5orf172 (PF10544); active-site 6 residues 33/33; average 39 % id; clade 32/33 | PF10544 domain 372–462, score 16.9, i-E 3.9×10⁻⁷; six-residue 33-set not public | **domain supported; 33-set [미확인]** |
| 4 | AFDB A0A6N7XIU3 GIY-YIG TM 0.50 vs 1LN0; homolog R152/E177 | templates 1YWL/1YD6/1ZG2/4XLG (1YD6, 4XLG GIY-YIG) → **template-circular**; R152→R395, E177→E423 exact | **partial / circular** [API][computed] |
| 5 | guide scaffold 55/68, 146-column CM; TTN PAM 13/14; spacer 14/201 | CM/sequences not public; TTN not reproduced | **[미확인]** |
| 6 | 11 loci flank genes; arrays 9/22 vs 38/218; metagenomic 67/80 | data not public | **[미확인]** |
| 7 | Method “AsCas12f1 position 364” for the alternate acidic residue | D364→T360; literature catalytic triad D225/E324/D401 (D364A active) | **text discrepancy** |
| 8 | cleavage measured | not measured by the conjecture | **untested** |

### 3.2 AF3 job verification, chain map and templates (Table 2; Figure 1)

All three job-request JSONs match the packaged inputs (names, seeds 282001/282004/282002, 526-aa protein, 224-nt sgRNA, 35-nt DNA ×2, 820 tokens, `dialect alphafoldserver` v3, `useStructureTemplate` true/true/false). The output chain map **A protein / B DNA (NTS) / C DNA (TS) / D sgRNA** was verified from the CIF sequences (526 aa, 35 nt, 35 nt, 224 nt) and full-data token counts in every one of the 15 models.

**Templates.** The two template-ON jobs used the same four protein-only templates: **7L48** (Cas12f; query 198–377), **7C7L** (CRISPR-associated protein Cas14a.1; query 204–377), **5IVA** (LPS-assembly lipoprotein LptE; 203–318) and **2N8X** (LptE; 203–278). Their coverage of the GIY-YIG envelope 372–462 is **at most 6 residues (372–377)** — there is **no GIY-YIG nuclease template** in AF3, in contrast to the AFDB homolog model. The template-free job (`notpl`) has **no `templates/` directory and zero `_ma_template` rows** in any of its five mmCIF files. The template-free control therefore directly addresses (and removes) the template-circularity concern for the AF3 models.

### 3.3 Global and interface confidence (Figure 1; Table 2; Appendix A)

| Metric | Match guide, template ON (282001) | Match guide, template-free (282004) | Scrambled guide, template ON (282002) | Separation |
| --- | --- | --- | --- | --- |
| ipTM | **0.67–0.68** (mean 0.672) | **0.64–0.67** (0.654) | **0.14** (5/5; mean 0.140) | guide & noTpl 5/5 > scr; notpl−guide −0.018 (mean) |
| pTM | 0.65–0.67 (0.660) | 0.64–0.66 (0.646) | 0.37–0.38 (0.374) | 5/5 |
| `has_clash` | 0.0 (5/5) | 0.0 (5/5) | 0.0 (5/5) | — |
| chain-pair ipTM **A–B (NTS)** | **0.78–0.79** | **0.73–0.77** | 0.10–0.16 | 5/5 |
| chain-pair ipTM **A–C (TS)** | 0.56–0.59 | 0.54–0.57 | 0.10–0.16 | 5/5 |
| chain-pair ipTM **A–D (sgRNA)** | **0.66–0.67** | **0.62–0.66** | 0.11–0.14 | 5/5 |
| PAE min **A→D** (row A, col D) | **1.87–2.22 Å** | **2.14–2.83 Å** | **20.76–24.38 Å** | 5/5 |
| PAE min A→B | 2.02–2.22 Å | 2.35–2.96 Å | 19.89–26.39 Å | 5/5 |
| PAE min A→C | 2.27–2.52 Å | 2.53–3.23 Å | 20.15–26.08 Å | 5/5 |
| pLDDT protein Cα | **76.89–77.24** | **76.23–76.82** | **69.11–70.06** | 5/5 |
| pLDDT core 1–371 Cα | 84.30–84.63 | 83.38–84.02 | 73.62–74.53 | 5/5 |
| pLDDT **GIY-YIG 372–462 Cα** | **71.12–72.29** | **72.03–73.08** | **69.19–71.01** | 5/5 |
| pLDDT tail 463–526 Cα | 40.91–41.63 | 40.38–42.26 | 40.63–43.92 | overlapping (low) |
| pLDDT **sgRNA (D)** | **47.51–49.85** | **44.34–48.96** | **25.21–26.68** | 5/5 |
| pLDDT DNA (B+C) | **58.06–60.53** | **54.94–58.00** | **29.52–32.24** | 5/5 |
| pLDDT NTS (B) / TS (C) | 69.21–71.05 / 47.02–50.11 | 65.06–66.95 / 44.19–49.18 | 29.49–32.26 / 29.55–32.22 | 5/5 |
| pLDDT sgRNA scaffold / spacer | 45.44–48.02 / 68.0–69.3 | 42.58–47.54 / 61.1–63.4 | 25.81–27.41 / 18.4–20.1 | 5/5 |
| fraction_disordered | 0.05–0.07 | 0.03–0.08 | 0.11–0.13 | — |

**The match-guide jobs separate completely from the scrambled guide in 10/10 models, and the template-free job is essentially as confident as the template-ON job.** Global ipTM is **0.67–0.68** (guide), **0.64–0.67** (template-free) vs **0.14** (scrambled; +0.50 to +0.54). The 15-model table (Appendix A) shows the same separation for pTM, every chain-pair ipTM, all three PAE minima and all pLDDT measures. Removing templates costs very little: mean ipTM falls by only **0.018**, mean pTM by 0.014, mean pair ipTM A–D by 0.022, and the GIY-YIG Cα pLDDT is slightly *higher* without templates (72.0–73.1 vs 71.1–72.3). The scrambled guide leaves the sgRNA poorly resolved (pLDDT 25.2–26.7, spacer 18–20) and DNA poorly resolved (29.5–32.2); the guide models resolve the DNA duplex to 55–61, the sgRNA to 44–50 (the 8J12 scaffold remains the least confident part, as expected for a surrogate), and the protein core to 83–85. The C-terminal tail 463–526 is disordered (pLDDT ~41–44) in every job.

*Steric note:* `has_clash = 0.0` in all 15 models, yet protein–sgRNA heavy-atom minimum distances are **0.56–1.61 Å** (guide), 0.87–1.24 Å (template-free) and 0.56–1.27 Å (scrambled), with 4–20 protein–sgRNA atom pairs <2 Å per model (up to 42 in scrambled). AF3's clash flag does not capture these close contacts; they should not be read as favourable binding geometry.

### 3.4 Guide–DNA pairing: the spacer pairs with chain B — and a strand-polarity caveat (Figure 3)

In **all 10 match-guide models** the 20-nt sgRNA spacer (nt 205–224) forms **20/20** base-atom contacts (<4.5 Å; minima 2.4–2.9 Å) with **chain B nucleotides 4–23** (the spacer-complementary strand that carries the designed 5′-TTA), and **0/20** with chain C. The B–C duplex is melted over the 20-bp protospacer (B4–23/C13–32: **0/20** base pairs) and keeps only the 12-bp flank duplex (B24–35/C1–12: 12/12). Chain C is displaced 10.6–13.7 Å from the sgRNA in the guide models and 2.7–12.3 Å in the template-free models (the 2.7 Å minimum in noTpl1 is a single phosphate close approach; base pairing to C 0/20 in all ten models). In the **scrambled** models the 35-bp B–C duplex remains intact (**35/35** base pairs, 20/20 protospacer + 12/12 flank), the sgRNA spacer makes 0 base pairs with either strand, and the whole sgRNA sits 6.4–22.9 Å from DNA. Thus AF3 forms an R-loop-like structure only with the match guide, and the structure is reproducible without templates (20/20 and 12/35 in all five template-free models).

**Strand-polarity caveat (important for interpretation).** In the reference PDB 8J12 (AsCas12f1–sgRNA–target DNA), the sgRNA spacer is complementary to entity 2 (17/20 match to entity 2[10–26], the target strand) and identical to entity 3[13–31] (displaced strand); the TTN-like PAM **TTA sits at entity 3 positions 10–12, 5′ of the spacer-identical protospacer**, i.e. on the displaced strand. In the AF3 input design, TTA was placed 5′ of the **reverse-complement** protospacer on chain B (`TTAGCCAAGCGCA…`), which is the strand complementary to the spacer; chain C (`TTTTCTAATTTAGGAAATTAGGTGCGCTTGGCTAA`, spacer-sense) carries no PAM. Thus the input's strand labels (“NTS” for the spacer-complementary chain B, “TS” for the spacer-sense chain C) are **swapped relative to the guide** and the PAM–protospacer polarity is reversed relative to 8J12. The guide pairing with chain B (and displacement of chain C) is chemically the expected consequence of that input; it **cannot be interpreted as correct target-strand recognition or as PAM readout by the fusion**. A corrected design would place the TTN PAM 5′ of the spacer-identical protospacer on the displaced strand and use the spacer-complementary strand as the target strand.

### 3.5 Active-site geometry: R395/E423 distances and the scrambled-control caveat (Figure 4A–B)

- **Match guide, template ON:** R395–DNA 4.59–7.97 Å (all to chain C), E423–DNA 7.16–15.47 Å; R395–sgRNA 5.65–23.01 Å, E423–sgRNA 4.37–19.65 Å.
- **Match guide, template-free:** R395–DNA 3.01–8.70 Å (m2 3.01, m4 3.34, m0 4.16, m3 4.29, m1 8.70), E423–DNA 6.17–13.63 Å (m0 6.17); R395–sgRNA 9.25–25.57 Å.
- **Scrambled guide:** R395–DNA 2.12–19.66 Å, E423–DNA 2.14–14.78 Å. **In four of five models the DNA physically grazes R395/E423:** m0 R395–B 4.72 Å / E423–B 2.89 Å; m2 4.22 / 2.14 Å; m3 4.14 / 3.65 Å; m4 R395–C 2.12 Å (E423–C 8.14 Å); only m1 is distant (14.78 Å).

This is the sharpest caution of the audit: **the shortest R395/E423–DNA distances occur in the scrambled control, not in the guide models.** The scrambled control's DNA (which remains base-paired and has low pLDDT 30–32) happens to lie against the GIY-YIG domain surface. A tangent-distance statistic alone would “detect” catalysis or target binding in a negative control; it must not be used. Conversely, the guide-specific signal is carried by the **assembly-confidence metrics** (ipTM, chain-pair ipTM, PAE minima, chain pLDDT), which separate 10/10 match-guide models from 5/5 scrambled models (Table 2). The GIY-YIG domain makes 0–21 contacts (<4 Å) with the sgRNA in guide models vs 0–2 in scrambled (means 9.4 vs 0.6), but this contact count also does not separate 5/5 (Figure 3C). We make no claim of a catalytic geometry: AF3 gives no chemical reaction coordinate, and no scissile phosphate or metal ion is modelled here.

### 3.6 Fold and structural convergence (Figure 4C–D)

The **GIY-YIG domain (372–462) is a single well-defined fold** in all 15 models: its internal Cα distance matrix is nearly identical across models (pairwise internal-distance correlation 0.98–0.99; mean absolute distance difference ~0.5 Å) and its self-aligned Cα RMSD is 1.0–2.5 Å within jobs. Its Cα pLDDT is **71.1–72.3** (guide), **72.0–73.1** (template-free; slightly higher than template-ON) and 69.2–71.0 (scrambled). The core (1–371) is modelled confidently in match-guide jobs (Cα pLDDT 84.3–84.6 / 83.4–84.0) and less so in scrambled (73.6–74.5).

**Structural convergence differs by job.** Pairwise core (1–371) Cα RMSD is **1.2 Å** within the guide job (max 1.6 Å), **5.05 Å** within the template-free job and **8.65 Å** within the scrambled job. The template-free mean is raised by one outlier: **four of five template-free models (noTpl0/1/2/4) match the guide models to 0.8–1.4 Å**, whereas **noTpl3** adopts a distinct core conformation (9–11 Å from the others). Within the scrambled job, scr1 and scr3 are distinct (6–12 Å), while scr0/2/4 are closer to guide models (6–7 Å). Domain orientation relative to the core (GIY-YIG RMSD after core fit) averages 4.1 Å within guide, 6.4 Å within template-free and 13.6 Å within scrambled.

---

## 4. Discussion

**What stands.** The representative fusion's key sequence features are independently reproducible from Table S1: a single 526-aa PF10544-positive sequence carrying R395/E423 with a degenerate RuvC (RuvC-I D225→S233; E324/D401 gaps), loss of the zinc finger, and a C-terminal GIY-YIG (PF10544) domain at 372–462 whose Arg/Glu pair maps 1:1 to homolog R152/E177. AF3, with a Cas12f sgRNA surrogate and a TTN-bearing DNA, produces a strongly guide-dependent, template-independent assembly: global ipTM 0.64–0.68 in 10/10 match-guide models versus 0.14 in 5/5 scrambled models; chain-pair ipTM A–D 0.62–0.67 versus 0.11–0.14; PAE minima ~2–3 Å versus ~20–26 Å; and a guide-specific melting of the 20-bp protospacer duplex (20/20 spacer pairing; 12/35 B–C duplex) that is absent in the scrambled control (35/35 duplex intact). The template-free job reproduces every one of these features, so the result is not an artefact of the AF3 templates (7L48/7C7L Cas12f, 5IVA/2N8X LptE; no GIY-YIG template).

**What does not.** (i) AF3 does not measure cleavage; the conjecture's own limitation (no cutting observed) is untouched. (ii) The sgRNA is not the fusion's guide: the 146-column covariance-model guide is not public, so the PDB 8J12 AsCas12f1 sgRNA was used as a structural surrogate, and its pLDDT stays low-to-moderate (44–50; spacer 61–69). (iii) The input dsDNA placed the TTN PAM on the spacer-complementary strand — opposite to the 8J12 arrangement — so the observed guide–chain B pairing and chain C displacement cannot be claimed as correct target-strand/PAM recognition. (iv) Atom-distance metrics around R395/E423 are **not** guide-specific: the scrambled control grazes the catalytic pair to 2.1–4.7 Å in 4/5 models. (v) `has_clash = 0.0` coexists with sub-2 Å protein–sgRNA contacts. (vi) The conjecture's population statistics (33 fusions, 68 loci, identity/clade/Mantel, covariance-model scaffold, TTN spacer frequencies, metagenomic 80-run PAM) remain **[미확인]** because the underlying sequences/lists are not public.

**What is new relative to the conjecture.** (1) The representative fusion is pinpointed to one Table S1 accession (526 aa) by a unique PF10544-positive, R395/E423, R152/E177-consistent sequence. (2) The “AsCas12f1 position 364” statement is inconsistent with the literature catalytic triad; D364 maps to T360 and is not a catalytic residue. (3) The AFDB A0A6N7XIU3 template record (1YD6, 4XLG) makes the case's TM 0.50 GIY-YIG comparison template-circular. (4) A three-job AF3 test with a full template-free control yields a robust guide-specific assembly signal (10/10 vs 5/5) — and shows, as a caution, that the scrambled control also grazes R395/E423 and that the surrogate dsDNA has reversed PAM–protospacer polarity relative to 8J12.

**What would settle the open questions.** (a) A corrected dsDNA design (PAM 5′ of the spacer-identical protospacer; spacer-complementary strand as target strand) run with and without templates; (b) the fusion's actual guide RNA (repeat + scaffold) from the conjecture's covariance model or the IMG/VR contig; (c) *in vitro* cleavage with the GIY-YIG active-site R395A/E423A variants and the cognate guide/PAM.

---

## 5. Limitations

1. **Guide RNA is a surrogate.** The fusion's own guide RNA (146-column CM) is not public; PDB 8J12 AsCas12f1 sgRNA (224 nt) was used. sgRNA pLDDT 44.3–49.9 (match guide/noTpl) is low-to-moderate, and the spacer is the best-resolved part (61–69) while the scaffold is 43–48.
2. **Template-free verification resolves template circularity for AF3**, but the AFDB homolog model A0A6N7XIU3 remains GIY-YIG-template-based (1YD6, 4XLG); the conjecture's TM 0.50 to 1LN0 is not independent.
3. **AF3 is not a cleavage assay.** The results are an *in silico* guide-specific RNP–DNA assembly signal, not evidence of catalytic DNA cutting.
4. **Strand polarity of the dsDNA design is reversed relative to 8J12** (TTA placed 5′ of the spacer-complementary protospacer on chain B); guide–chain B pairing is expected from the input and does not establish PAM readout or target-strand selection.
5. **Atom-distance metrics are not diagnostic**: scrambled models graze R395/E423 at 2.12–4.72 Å (m0/m2/m3/m4); the guide-specific signal is ipTM/PAE/pLDDT, not contact distance.
6. **One seed per job**; five models per job are not independent biological replicates. Statistical 5/5 permutation probability (0.0040) is descriptive only.
7. **Population/genomic claims not reproduced** (33 fusions, 68 loci, 50 groups, HHsearch 99.8 %/98.2 %, 6 active-site residues 33/33, mean 39 % identity, clade 0.999, Mantel r = 0.48, scaffold 55/68, TTN 13/14, metagenomic 67/80, array/locus statistics) — underlying data are not public.
8. **Representative-fusion attribution is an inference** (the conjecture prints no accession); it is the unique Table S1 sequence satisfying all criteria, not an author-confirmed identity.
9. **Steric close contacts**: `has_clash = 0.0` in all 15 models yet protein–sgRNA minimum heavy-atom distances of 0.56–1.61 Å occur; AF3 confidence is not a physical binding-energy measure.
10. **No scissile phosphate or metal-cofactor model**: the R395/E423 distances are descriptive only; no catalytic-geometry claim is made.

---

## 6. Data and code availability

- **Package:** `publish/cas12f-giyyig-282-audit/` — public preprint: GitHub [jacobach5025-blip/cas12f-giyyig-282-audit](https://github.com/jacobach5025-blip/cas12f-giyyig-282-audit), Release v1.0.0 (id 500288363); Zenodo v1.0.0 Version DOI [10.5281/zenodo.25703811](https://doi.org/10.5281/zenodo.25703811) (Concept DOI [10.5281/zenodo.25703810](https://doi.org/10.5281/zenodo.25703810); record [25703811](https://zenodo.org/records/25703811)).
- **Results:** `results/phase1_summary.json`, `results/af3_15model_table.json` / `.csv`, `results/af3_summary.json`, `results/verified_numbers.json`, `results/per_residue_plddt.json`, `results/structure_rmsd.json`.
- **Scripts (run in order):** `scripts/00_phase1_recompute.py`, `scripts/01_analyze_af3_15models.py` (reads raw AF3 output from `../../research/cas12f-giyyig-282`; `--af3-root`), `scripts/02_make_fig1_benchmark.py`, `scripts/03_make_fig2_phase1.py`, `scripts/04_make_fig3_interface.py`, `scripts/05_make_fig4_active_fold.py`, `scripts/06_build_ko_pdf.py`; Phase-1 original scripts in `scripts/phase1/`.
- **Raw AF3 outputs (mmCIF, full_data JSON, PAE, MSAs) are NOT redistributed** (AlphaFold Server Output Terms of Use, `terms_of_use.md`). Derived numbers, tables and figures are included.
- **Public sources:** conjecture page <https://conjectures.claude.com/genome-gazing/282>; Table S1 (PMC10910872, `NIHMS1969090-supplement-Table_S1.tsv`); UniProt A0A2U3D0N8, A0A6N7XIU3; AlphaFold DB AF-A0A6N7XIU3-F1 v6; RCSB PDB 8J12 (entity 2/3/4) and 1LN0; Pfam PF10544/PF01541/PF07282; PDB 7L48/7C7L/5IVA/2N8X (AF3 templates).

---

## 7. References

1. Anthropic. *Claude Conjectures — Conjecture #282: Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain* (Version 2, 2026-12-17). <https://conjectures.claude.com/genome-gazing/282> (content_sha256 7f74eb36…3efe; status conjecture/Open).
2. Altae-Tran, H. et al. The widespread IS200/IS605 transposon family encodes diverse programmable RNA-guided endonucleases. *Science* **382**, 42–50 (2023). doi:10.1126/science.adi1910 (PMC10910872; Table S1 NIHMS1969090).
3. Wu, T. et al. An engineered hypercompact CRISPR-Cas12f system with boosted gene-editing activity. *Nature Chemical Biology* **19**, 1384–1393 (2023). doi:10.1038/s41589-023-01380-9 (AsCas12f structure; catalytic residues D225/E324/D401; D364A control).
4. Hino, T. et al. An AsCas12f-based compact genome-editing tool derived by deep mutational scanning and structural analysis. *Cell* **186**, 4920–4935 (2023). doi:10.1016/j.cell.2023.08.031 (PDB 8J12; AsCas12f1 422 aa; sgRNA 224 nt).
5. UniProt Consortium. UniProtKB entries A0A2U3D0N8 (AsCas12f1) and A0A6N7XIU3 (*Tissierella pigra*). Accessed 2026-12-27.
6. AlphaFold DB. AF-A0A6N7XIU3-F1-model_v6 (global pLDDT 84.88; templates 1YWL/1YD6/1ZG2/4XLG). Accessed 2026-12-27.
7. Pfam. PF10544 (T5orf172), PF01541 (GIY-YIG), PF07282 (OrfB_Zn_ribbon; Pfam 37.0). Accessed 2026-12-27.
8. RCSB PDB. 8J12 (AsCas12f1–sgRNA–target DNA; Hino et al. 2023) and 1LN0 (I-TevI R27A catalytic domain). Accessed 2026-12-27.
9. RCSB PDB templates returned by the AF3 search: 7L48 (Cas12f), 7C7L (Cas14a.1), 5IVA and 2N8X (LptE). Accessed 2026-12-28.
10. Phase 1 audit record: `research/cas12f-giyyig-282/phase1-audit-2026-12-27.md` (2026-12-27 16:40 KST).

---

## Appendix A — AF3 15-model table (recomputed from raw output)

| job | m | ipTM | pTM | pA–B | pA–C | pA–D | PAE A→D | PAE A→B | PAE A→C | prot Cα | GIY Cα | sgRNA | DNA | R395–DNA | E423–DNA | sp–B | B–C | GIY cont. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| guide | 0 | 0.68 | 0.66 | 0.79 | 0.57 | 0.67 | 1.94 | 2.05 | 2.40 | 76.89 | 71.42 | 47.51 | 59.70 | 7.86 | 7.16 | 20 | 12 | 6 |
| guide | 1 | 0.67 | 0.66 | 0.79 | 0.56 | 0.66 | 1.87 | 2.02 | 2.40 | 76.95 | 71.12 | 48.38 | 59.00 | 7.97 | 13.62 | 20 | 12 | 21 |
| guide | 2 | 0.67 | 0.66 | 0.79 | 0.57 | 0.66 | 2.22 | 2.22 | 2.52 | 76.97 | 72.29 | 47.66 | 58.06 | 4.59 | 11.41 | 20 | 12 | 7 |
| guide | 3 | 0.67 | 0.65 | 0.78 | 0.59 | 0.66 | 2.02 | 2.07 | 2.27 | 77.01 | 71.45 | 48.05 | 60.53 | 6.31 | 13.03 | 20 | 12 | 5 |
| guide | 4 | 0.67 | 0.67 | 0.79 | 0.59 | 0.66 | 1.90 | 2.04 | 2.27 | 77.24 | 72.12 | 49.85 | 59.93 | 5.00 | 15.47 | 20 | 12 | 8 |
| notpl | 0 | 0.67 | 0.65 | 0.76 | 0.55 | 0.66 | 2.29 | 2.46 | 2.77 | 76.77 | 72.16 | 46.05 | 56.86 | 4.16 | 6.17 | 20 | 12 | 8 |
| notpl | 1 | 0.65 | 0.64 | 0.74 | 0.55 | 0.64 | 2.61 | 2.76 | 3.23 | 76.23 | 72.03 | 45.11 | 57.52 | 8.70 | 11.54 | 20 | 12 | 11 |
| notpl | 2 | 0.65 | 0.64 | 0.77 | 0.57 | 0.63 | 2.40 | 2.40 | 2.53 | 76.65 | 72.10 | 44.34 | 58.00 | 3.01 | 11.82 | 20 | 12 | 1 |
| notpl | 3 | 0.66 | 0.66 | 0.75 | 0.54 | 0.65 | 2.14 | 2.35 | 3.00 | 76.82 | 72.62 | 48.96 | 54.94 | 4.29 | 13.63 | 20 | 12 | 4 |
| notpl | 4 | 0.64 | 0.64 | 0.73 | 0.54 | 0.62 | 2.83 | 2.96 | 3.14 | 76.56 | 73.08 | 45.07 | 56.00 | 3.34 | 9.94 | 20 | 12 | 12 |
| scr | 0 | 0.14 | 0.38 | 0.15 | 0.15 | 0.11 | 24.38 | 20.77 | 20.90 | 70.05 | 70.85 | 25.21 | 31.72 | 4.72 | 2.89 | 0 | 35 | 0 |
| scr | 1 | 0.14 | 0.38 | 0.11 | 0.11 | 0.14 | 20.76 | 26.39 | 26.08 | 69.92 | 70.38 | 25.77 | 29.52 | 19.66 | 14.78 | 0 | 35 | 0 |
| scr | 2 | 0.14 | 0.37 | 0.16 | 0.16 | 0.11 | 23.63 | 19.89 | 20.15 | 70.06 | 71.01 | 26.68 | 32.24 | 4.22 | 2.14 | 0 | 35 | 0 |
| scr | 3 | 0.14 | 0.37 | 0.15 | 0.15 | 0.14 | 21.65 | 20.85 | 20.65 | 69.11 | 69.19 | 25.37 | 29.87 | 4.14 | 3.65 | 0 | 35 | 2 |
| scr | 4 | 0.14 | 0.37 | 0.10 | 0.10 | 0.14 | 21.87 | 24.60 | 25.29 | 69.62 | 69.96 | 25.55 | 29.74 | 2.12 | 8.14 | 0 | 35 | 1 |

*Columns:* `pA–B/C/D` = `chain_pair_iptm` A–B (DNA NTS), A–C (DNA TS), A–D (sgRNA); `PAE A→D/B/C` = `chain_pair_pae_min` row A; `prot Cα` = protein Cα pLDDT (1–526); `GIY Cα` = Cα pLDDT 372–462; `sgRNA` and `DNA` = atom-mean pLDDT (D; B+C); `R395–DNA`, `E423–DNA` = minimum heavy-atom distance (Å); `sp–B` = spacer–chain B base pairs (<4.5 Å, of 20); `B–C` = B–C base pairs (of 35); `GIY cont.` = GIY-YIG residues contacting sgRNA (<4 Å). All models: `has_clash = 0.0`. Source: `results/af3_15model_table.csv`.

---

## Appendix B — Claim-by-claim verdict

| Claim (conjecture #282) | What this audit tested | Result | Verdict |
| --- | --- | --- | --- |
| Representative fusion is a Cas12f-like protein with a fused C-terminal GIY-YIG | Table S1 127,994 reps → 47 R395/E423 → PF10544 scan; HMM | unique hit `IMG_3300015360&&0163144_10299037&&10_1591_-1` (526 aa; R395, E423; PF10544 372–462, 16.9, 3.9×10⁻⁷) | **supported** (inferred accession) |
| RuvC-I Asp lost; zinc finger lost; RuvC-III lost | BLOSUM45 map to AsCas12f1; PF07282 HMM | D225→S233; E324/D401 gaps; 1/4 Zn Cys; PF07282 no hit | **supported** (representative) |
| GIY-YIG active-site R/E ↔ I-TevI R27/E75; homolog R152/E177 | alignment mapping | R152→R395, E177→E423 exact | **supported** |
| GIY-YIG fold independent of I-TevI (TM 0.50) | AFDB v6 template record | templates 1YWL, 1YD6, 1ZG2, 4XLG (1YD6/4XLG GIY-YIG) | **template-circular** |
| “AsCas12f1 position 364” catalytic substitution | literature triad + alignment | D364→T360; D364A active (Wu 2023) | **text discrepancy** |
| 33 fusions, 68 loci, 50 groups, 22/25, 74/77, 33/33 active-site, 39 % id, clade, Mantel, CM scaffold 55/68, TTN 13/14, metagenomic 67/80 | public data not released | not reproducible | **[미확인]** |
| Fusion binds a Cas12f sgRNA + TTN dsDNA guide-specifically | AF3 3 jobs × 5 models (guide ON, guide template-free, scrambled ON) | guide 0.67–0.68 / noTpl 0.64–0.67 vs scr 0.14 ipTM (10/10 vs 5/5); PAE 1.9–3.2 Å vs 20–26 Å; 20/20 spacer–B pairing vs 35/35 intact duplex in scr | **supported** (in silico assembly, surrogate sgRNA) |
| Template circularity of the AF3 model | template-free job 282004 | templates absent; metrics unchanged (ipTM −0.018 mean) | **resolved for AF3** |
| Guide pairs with the target strand and reads the PAM | 8J12 entity sequences vs input design | input PAM–protospacer polarity reversed relative to 8J12; spacer pairs with chain B (PAM-bearing) | **not established** |
| R395/E423 geometry implies catalysis | distance to DNA in all 15 models | scrambled grazes 2.12–4.72 Å in 4/5; guide distances not shorter | **not supported by distance alone** |
| Catalytic DNA cleavage | — (not tested) | in vitro untested | **not tested** |
| Prior independent audits | Zenodo, GitHub, Europe PMC, OpenAlex, Crossref, web (2026-12-27) | 0 teams (X not searched) | **0 teams** (not a priority claim) |

---

## Appendix C — Glossary

| Term | Definition |
| --- | --- |
| Chain map | A = fusion protein 526 aa · B = DNA 35 nt (input “NTS”, carries the designed 5′-TTA; spacer-complementary) · C = DNA 35 nt (input “TS”; spacer-sense) · D = sgRNA 224 nt — verified from output mmCIF sequences and token counts in all 15 models. |
| chain-pair ipTM | AF3 interface confidence for a pair of chains (`chain_pair_iptm[i][j]`); A–D is the protein–sgRNA interface. |
| chain_pair_pae_min | Minimum predicted aligned error between two chains (Å); reported “row i → col j”. |
| Core / GIY-YIG / tail | Protein regions 1–371 (Cas12f-like core), 372–462 (PF10544 envelope, 91 aa), 463–526 (C-terminal tail; pLDDT ~40–44, disordered). |
| PF10544 / PF01541 / PF07282 | Pfam T5orf172 (the GIY-YIG-related domain found here), GIY-YIG (silent), OrfB_Zn_ribbon (zinc ribbon, silent; deleted in InterPro 2026-10-06). |
| 8J12 sgRNA surrogate | AsCas12f1 sgRNA 224 nt from PDB 8J12 (Hino et al. 2023) used as a structural proxy because the fusion's own 146-column CM guide is not public. |
| Spacer–B pairing | Base-atom contact count (<4.5 Å) between sgRNA nt 205–224 and chain B nt 4–23 (anti-parallel). |
| B–C duplex state | Base-atom contact count (<4.5 Å) of B_i vs C_{36−i} (35 possible pairs; 20 protospacer + 12 flank). |
| Template-free job | Seed 282004, `useStructureTemplate: false`; no `templates/` directory; `_ma_template` rows = 0 in all 5 mmCIFs. |
| [확인] / [미확인] | verified by this audit / not reproducible (data not public) or not searched. |
