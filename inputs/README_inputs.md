# #282 Cas12f–GIY-YIG — AlphaFold Server v3 입력 (미제출 · 로컬 전용)

> 업데이트: 2026-12-28 05:53 KST (복합체 3종 토큰 추정 ~855 → 820 정정)

## 무엇을 넣는가

대표 융합 단백질(Table S1 `IMG_3300015360&&0163144_10299037&&10_1591_-1`, 526 aa)과
guide RNA 대리(AsCas12f1 sgRNA, PDB 8J12) 및 **TTN PAM(TTA)** 표적 dsDNA(35 bp)를 넣는 AF3 v3 JSON 5종.

| 파일 | seed | 체인 | 토큰(근사) | template |
|---|---:|---|---:|---|
| `af3_cas12f_giyyig282_repfusion_guide_TTNdsDNA.json` | 282001 | 단백질 526 + RNA 224 + DNA NTS 35 + DNA TS 35 | 820 | `useStructureTemplate: true` |
| `af3_cas12f_giyyig282_repfusion_scrambled_guide.json` | 282002 | 단백질 526 + RNA 224(scrambled spacer) + DNA 70 | 820 | true |
| `af3_cas12f_giyyig282_repfusion_monomer.json` | 282003 | 단백질 526 (apo) | 526 | true |
| `af3_cas12f_giyyig282_repfusion_guide_TTNdsDNA_noTemplate.json` | 282004 | 282001과 동일 서열, `useStructureTemplate: false` | 820 | false |
| `af3_cas12f_giyyig282_giyyig_domain_only.json` | 282005 | GIY-YIG 도메인만 (372–462, 91 aa) | 91 | false |

- 형식: `dialect: "alphafoldserver"`, `version: 3`. `name`은 영숫자·밑줄만(마침표 없음).
- **AF3 제출 없음** — 제출은 길보다님이 alphafoldserver.com에서 수행.

## 서열 (모두 `cas12f_giyyig282_sequences.fasta`, `CAS12F_GIYYIG_282_inputs_metadata.json`에 검증값)

- **단백질 (526 aa)**: Table S1 aa_seq. R395·E423(= GIY-YIG 촉매 Arg/Glu, I-TevI R27/E75 상당) 보유.
- **guide RNA (224 nt)**: PDB **8J12** entity 4 = AsCas12f1 sgRNA 전체(5′ 골격 204 nt + 3′ 20 nt `GGAAAUUAGGUGCGCUUGGC`).
  - ⚠️ **대리(surrogate)**: 원문 #282의 guide RNA는 146-column covariance model로 예측한 것인데 **서열이 공개되지 않았고**, IMG/VR contig(`3300015360` / `0163144_10299037`) 서열도 이번에 확보하지 못했다(IMG Cloudflare·JGI 데이터 대용량). 그래서 "Cas12f형 sgRNA가 융합 코어에 결합하는가"를 보는 **구조적 대리**로 8J12 sgRNA를 쓴다. 융합 고유의 predicted scaffold를 쓴 것이 아님을 반드시 기억.
- **표적 dsDNA 35 bp (TTN PAM)**:
  - NTS 5′-`TTA`(TTN PAM) + `GCCAAGCGCACCTAATTTCC`(protospacer, revcomp) + `TAAATTAGAAAA`(3′ flank, 8J12 유래)-3′
  - TS 5′-`TTTTCTAATTTAGGAAATTAGGTGCGCTTGGCTAA`-3′ (= revcomp(NTS); TS[12:32]이 spacer와 동일 sense)
  - 즉 8J12 sgRNA의 3′ 20 nt spacer가 TS의 20 nt protospacer와 정확히 염기쌍을 이루고, NTS 바로 5′에 `TTA`(TTN) PAM을 두었다.
- **scrambled guide 대조**: 같은 204 nt 골격 + spacer **역순** `CGGUUCGCGUGGAUUAAAGG`. 표적과 상보성 없음(원문도 reversed spacer를 음성 대조로 사용).
- **도메인 단독 (91 aa)**: PF10544(HMM) 포락선 372–462. `useStructureTemplate: false`.

## 판독 포인트 (AF3 결과 받으면)

1. 전체 pLDDT/pTM — 526 aa 융합이 Cas12f1 코어(~400 aa) + C-말단 GIY-YIG(372–462 부근)로 접히는가.
2. 282001 vs 282002: ipTM·PAE·RNA–단백질 접촉 — guide 의존 결합(진짜 guide > scrambled).
3. R395/E423 Cα – 표적 DNA 인산(P) 최소 거리 — 절단 가능 거리(<~15 Å)인가.
4. GIY-YIG 도메인 – 코어 계면(PAE)과 PAM(TTA) 부근 접촉.
5. 282003(apo) vs 282001 — guide/DNA 유무에 따른 도메인 재배치.

## 주의

- 이 RNA/DNA는 **원문 예측 guide가 아니다**. 원문의 146-column CM 서열·실제 CRISPR repeat이 확보되면 RNA를 교체해 재제출해야 한다.
- AF3는 "구조적 타당성"까지만 — 절단 활성은 습식실험 몫.
