#!/usr/bin/env python3
"""#282 Phase 1 검증 숫자 통합 요약 + 선행 감사 원장(JSON) 생성."""
import hashlib
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'data')
RES = os.path.join(BASE, 'results')
os.makedirs(RES, exist_ok=True)

page = json.load(open(os.path.join(DATA, 'page-282-v2.live.json')))
idx = json.load(open(os.path.join(DATA, 'site-index.live.json')))
row = [r for r in idx['conjectures'] if r['id'] == '282'][0]
blocks = page['body']['blocks']
labels = [b['label'] for b in blocks]
from collections import Counter
lc = Counter(labels)

nov = {}
for fn in ['github_repo_results.json', 'github_issue_results.json', 'zenodo_results.json',
           'europepmc_results.json', 'openalex_results.json', 'crossref_results.json']:
    nov[fn.replace('_results.json', '')] = json.load(open(os.path.join(DATA, 'novelty', fn)))

vsum = {
    'generated': '2026-12-27 KST',
    'conjecture_282': {
        'url': 'https://conjectures.claude.com/genome-gazing/282',
        'title': page['body']['title'],
        'version': page['version'],
        'status': page['status'],
        'released_at': page['released_at'],
        'content_sha256': page['content_sha256'],
        'files': [f['name'] for f in page['files']],
        'block_labels': dict(lc),
        'index_revision': idx['revision'],
        'index_total': len(idx['conjectures']),
        'index_by_status': dict(Counter(r['status'] for r in idx['conjectures'])),
        'index_is_work_active_true': sum(1 for r in idx['conjectures'] if r.get('is_work_active')),
        'index_row_282': {k: row.get(k) for k in ['id', 'current_version', 'first_version', 'status', 'section',
                                                   'first_released_at', 'status_changed_at', 'is_work_active']},
    },
    'representative_fusion': {
        'source': 'Altae-Tran et al. 2023 Science Table S1 (NIHMS1969090-supplement-Table_S1.tsv; PMC10910872, PMC Open Access S3 pmc-oa-opendata/PMC10910872.1)',
        'c30_id': 'IMG_3300015360&&0163144_10299037&&10_1591_-1',
        'length_aa': 526,
        'R395': True,
        'E423': True,
        'sha256': hashlib.sha256(open(os.path.join(RES, 'cand_seq.txt')).read().strip().encode()).hexdigest(),
        'tableS1_row': {'N_cr': 8, 'N_cr_search': 8, 'N': 17, 'N_eff': 11.8925, 'N_eff_search': 11.8925,
                        'weighted_icity': 0.6726928736598695, 'weighted_icity_search': 0.6726928736598695},
        'identification_basis': 'Table S1 aa_seq 중 R395·E423 동시 보유 47개 → AsCas12f1·A0A6N7XIU3 정렬 점수 최상위(218/106); hom R152→cand 395, hom E177→cand 423 정확 일치; 원문 Δ(R395/E423)와 일치. 원문이 accession을 직접 적지 않았으므로 귀속은 추론.',
        'imgvr_genome': '3300015360 (IMG/VR UViG; dbAPIS 예: IMGVR_UViG_3300015360_000032|3300015360|Ga0163144_1000067438)',
    },
    'homolog_A0A6N7XIU3': {
        'uniprot': 'A0A6N7XIU3 (trEMBL, active 2026-09-02 entry v11; 214 aa; Tissierella pigra; gene FYJ83_10815)',
        'genbank': 'EMBL VUNQ01000021 / CDS MSU01959.1; translated CDS == A0A6N7XIU3 sequence (exact)',
        'afdb': 'AF-A0A6N7XIU3-F1 v6 (modelCreated 2022-06-01; v6 2025-08-01); global pLDDT 84.88; fraction pLDDT>90 0.533',
        'afdb_templates': ['1YWL', '1YD6', '1ZG2', '4XLG'],
        'afdb_template_notes': '1YD6 = UvrC GIY-YIG N-terminal endonuclease domain (Bacillus caldotenax); 4XLG = C. glabrata Slx1–Slx4CCD (GIY-YIG nuclease); 1YWL/1ZG2 = small proteins (NMR). 1LN0(I-TevI)는 템플릿에 없음 → TM 0.50은 1LN0 직접 템플릿은 아니지만 GIY-YIG 패밀리 템플릿 기반 모델이므로 부분적 순환(템플릿 편향) 가능.',
        'hom_R152_to_cand': 395,
        'hom_E177_to_cand': 423,
    },
    'alignments_BLOSUM45_local': {
        'cand_vs_AsCas12f1_A0A2U3D0N8': {'score': 218.0, 'aligned': 306, 'identities': 85, 'identity_pct': 27.8},
        'cand_vs_hom_A0A6N7XIU3': {'score': 106.0, 'aligned': 156, 'identities': 50, 'identity_pct': 32.1,
                                    'coverage_of_fusion_pct': 29.7},
    },
    'ruvc': {
        'AsCas12f1_active_sites_uniprot': {'D225': 'RuvC-I', 'E324': 'RuvC-II', 'D401': 'RuvC-III'},
        'literature': 'Wu et al. 2023 Nat Catal 10.1038/s41929-023-00995-4: D225A, E324A, R383A, D401A abolish cleavage; D364A tested but not essential',
        'mapping_to_cand': {'D225': 'S233 (non-acidic)', 'E324': 'unmapped (gap)', 'D401': 'unmapped (gap)',
                            'C372': 'C368 only', 'C375/C391/C394': 'unmapped/absent'},
        'zinc_finger_AsCas12f1': 'C372, C375, C391, C394 (CCCC Zn ribbon; UniProt binding site Zn)',
        'cand_PF07282_hit': 'none (Pfam37.0 OrfB_Zn_ribbon HMM)',
        'conjecture_method_note': '원문 Method의 "AsCas12f1 position 364"는 UniProt/문헌 촉매 삼중주(D225/E324/D401)와 불일치. D364A는 활성 유지(Wu 2023). 좌표 기준 불명확 → 원문 내부 확인 필요.'
    },
    'giyyig_domain': {
        'PF10544_hmm_hit': {'score': 16.88, 'i_evalue': 3.86e-7, 'env': [372, 462], 'ali': [373, 458],
                             'profile': 'T5orf172 (Pfam37.0), HMM 도메인 포락선 372–462 (91 aa)'},
        'PF01541_hit': 'none (E=1e-3)',
        'R395': 'I-TevI R27 상당 (원문) / A0A6N7XIU3 R152',
        'E423': 'I-TevI E75 상당 (원문) / A0A6N7XIU3 E177',
    },
    'novelty': {
        'github_repo_queries': {k: v.get('total_count') for k, v in nov['github_repo'].items()},
        'github_issue_queries': {k: v.get('total_count') for k, v in nov['github_issue'].items()},
        'zenodo_queries': {k: v.get('total') for k, v in nov['zenodo'].items()},
        'europepmc_queries': {k: v.get('hitCount') for k, v in nov['europepmc'].items()},
        'openalex': {k: (v.get('count') if 'count' in v else 'ERROR/429') for k, v in nov['openalex'].items()},
        'crossref': {k: v.get('total_results') for k, v in nov['crossref'].items()},
        'verdict': '공개 인덱스 기준 선행 감사 0팀. 비공개·X·Bluesky 미확인. OpenAlex는 429(익명 검색 제한).',
    },
    'inputs': json.load(open(os.path.join(BASE, 'inputs', 'CAS12F_GIYYIG_282_inputs_metadata.json'))),
}

json.dump(vsum, open(os.path.join(RES, 'verification_summary.json'), 'w'), ensure_ascii=False, indent=1)
print('wrote verification_summary.json', len(json.dumps(vsum)))
print(json.dumps(vsum['conjecture_282'], ensure_ascii=False, indent=1)[:1500])
