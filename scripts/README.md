# scripts/ — 재현 순서와 메모

**업데이트: 2026-12-28 11:45 KST** · 패키지: `publish/cas12f-giyyig-282-audit/`

모든 스크립트는 `publish/cas12f-giyyig-282-audit/` 에서 실행한다. 원시 AF3 출력은 패키지에
재배포하지 않으며(AlphaFold Server Output Terms of Use), 기본 경로는
`../../research/cas12f-giyyig-282`(로컬 작업 디렉터리)이다 — `--af3-root`(01) 또는 `AF3_ROOT` 환경변수(04)로 바꿀 수 있다.

| 순서 | 스크립트 | 입력 | 출력 |
| --- | --- | --- | --- |
| 0 | `00_phase1_recompute.py` | `research/cas12f-giyyig-282/data/` (Table_S1.tsv, uniprot_*.json, afdb_*.json, AF-A0A6N7XIU3-F1-model_v6.cif, PF*.hmm, rcsb_8J12_entity_*.json, page-282-v2.live.json, site-index.live.json) + `results/cand_seq.txt`, `results/novelty_ledger.json` | `results/phase1_summary.json` |
| 1 | `01_analyze_af3_15models.py` | `research/cas12f-giyyig-282/af3_repfusion_guide_TTNdsDNA/`, `…_noTpl/`, `af3_repfusion_scrambled_guide/` 원시 AF3 출력(15모델), `inputs/af3_*.json` | `results/af3_15model_table.{json,csv}`, `results/af3_summary.json`, `results/verified_numbers.json`, `results/per_residue_plddt.json`, `results/structure_rmsd.json` |
| 2 | `02_make_fig1_benchmark.py` | `results/af3_15model_table.csv`, `results/af3_summary.json` | `figures/fig1_af3_15model_benchmark.{png,pdf}` |
| 3 | `03_make_fig2_phase1.py` | `results/phase1_summary.json`, `results/af3_15model_table.json` | `figures/fig2_phase1_reverification.{png,pdf}` |
| 4 | `04_make_fig3_interface.py` | `results/af3_15model_table.csv`, `results/per_residue_plddt.json`, 원시 `full_data_0.json` PAE(3작업; plot-time 직접 읽음, 미재배포) | `figures/fig3_guide_dna_interface.{png,pdf}` |
| 5 | `05_make_fig4_active_fold.py` | `results/af3_15model_table.csv`, `results/per_residue_plddt.json`, `results/structure_rmsd.json` | `figures/fig4_active_site_and_fold.{png,pdf}` |
| 6 | `06_build_ko_pdf.py` | `figures/fig1–fig4 (*.png)`, 폰트 `reports/assets/fonts/Noto*KR*.ttf` | `MANUSCRIPT_KO.pdf` (+ `reports/2026-282-Cas12f-GIY-YIG-감사논문.pdf` 사본) |

```bash
cd publish/cas12f-giyyig-282-audit
python3 scripts/00_phase1_recompute.py
python3 scripts/01_analyze_af3_15models.py --af3-root ../../research/cas12f-giyyig-282
python3 scripts/02_make_fig1_benchmark.py
python3 scripts/03_make_fig2_phase1.py
python3 scripts/04_make_fig3_interface.py
python3 scripts/05_make_fig4_active_fold.py
python3 scripts/06_build_ko_pdf.py
```

## 체인 귀속 (중요)

AF3 출력의 체인은 입력 JSON 순서(단백질 → RNA → DNA → DNA)가 아니라
**A = 단백질(526 aa, 526 tokens) · B = DNA 35 nt = 입력 NTS(35 tokens) · C = DNA 35 nt = 입력 TS(35 tokens) · D = sgRNA 224 nt(224 tokens)**
다. `01_analyze_af3_15models.py` 는 15모델 모두에서 mmCIF `label_asym_id`의 서열(단백질 526 aa·NTS·TS·guide/scr RNA)과
full-data 토큰 수를 확인해 이 매핑을 assert 한다.
`summary_confidences_*.json` 의 `chain_pair_iptm`·`chain_pair_pae_min` 행렬은 chain_ids
[A, B, C, D] 순서이므로, sgRNA 인터페이스는 `[0][3]`(A–D), NTS 인터페이스는 `[0][1]`(A–B), TS 인터페이스는 `[0][2]`(A–C)이다.

## 작업 3종

| 키 | 원시 디렉터리 | seed | 템플릿 |
| --- | --- | --- | --- |
| `guide` | `af3_repfusion_guide_TTNdsDNA/` | 282001 | `useStructureTemplate: true` (7L48·7C7L·5IVA·2N8X; GIY-YIG 템플릿 없음) |
| `notpl` | `af3_repfusion_guide_TTNdsDNA_noTpl/` | 282004 | `useStructureTemplate: false` (templates/ 없음, `_ma_template` 0줄) |
| `scr` | `af3_repfusion_scrambled_guide/` | 282002 | `useStructureTemplate: true` (같은 4개 템플릿) |

## `phase1/`

Phase 1 감사(2026-12-27)에 쓴 스크립트 원본이다(`research/cas12f-giyyig-282/scripts/` 사본).
`data/`(공개 API 스냅샷)를 `research/cas12f-giyyig-282/data/`에 두고 그 디렉터리에서 실행하는 것을 전제로 한다.

- `01_novelty_audit.py` — 선행 감사 원장(GitHub·Zenodo·Europe PMC·OpenAlex·Crossref) → `novelty_ledger.json`
- `02_make_inputs.py` — AF3 입력 JSON 5종(guide·scrambled·monomer·noTemplate·domain-only) 생성·검증 → `inputs/`
- `03_verification_summary.py` — Phase 1 검증 숫자 통합 요약 → `verification_summary.json`

핵심 수치의 원자료 재계산은 패키지의 `00_phase1_recompute.py`(Table S1 스캔·HMM·BLOSUM45·AFDB 템플릿·8J12 서열)가 담당한다.

## 의존성

Python 3.12 · numpy · pandas · matplotlib · reportlab · PyMuPDF (`requirements.txt`).
Phase 1 재계산은 추가로 biopython · pyhmmer 가 필요하다.
