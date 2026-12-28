#!/usr/bin/env python3
"""#282 Cas12f–GIY-YIG 융합 — AlphaFold Server v3 입력 JSON 생성 (로컬 전용, 제출 없음).

구성:
  ① 대표 융합 526 aa + guide RNA(8J12 AsCas12f1 sgRNA 골격 대리) + TTN-PAM 표적 dsDNA 35 bp
  ② 동일 단백질·DNA + scrambled(역순) spacer guide RNA 대조
  ③ 대표 융합 단량체(apo) 대조
  ④ ①의 useStructureTemplate=false 변형
  ⑤ GIY-YIG 도메인 단독(잔기 372–462, PF10544 포락선) 대조
"""
import hashlib
import json
import os
import random

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'data')
INP = os.path.join(BASE, 'inputs')
os.makedirs(INP, exist_ok=True)

PROT = ('VTAVIKNQSRATALYSLLVTVNDEQGFFVGKTMAMRTVSIPIAECISNTKTELYAALRKS'
        'LDASRVVANIAATECLRQDNLQMEKCPKIYTYPACKGLFEGVSFMVSSVCRAVESAYKKK'
        'RWRMIRGMEASRSYRSQPWPMLNNKSCSTFTIDDEGEFLTCRIKLLDDWFVVRLAGGVSH'
        'RDQIKGLRRAIASDGVCDSKLWIDRKNKAIIGFSCDVAVAENKQKPDCEVRISSGVDYLL'
        'GLTQDRVQSPWVVNADEVILWKAESTRRNQRYRQSRKQGVDRRRLKEESKAFADKMARRL'
        'ATKIHTSTSQIVDKAIKIGAARVKLDLTIKSFATEFPWYDLANKIKYKCESAGIEVIDAT'
        'QTVAQPDCEKPHVYFAYDLHSHRVKIGRTQGGKDRLKAFWTMQPDLILLAVDNRAQSRLV'
        'AMEKHYHAYFDNHRVVNRDKSGRELFAADPVLQWLRAVGWLGNAGNLSQIMQVLDVSQDT'
        'SRVGHLQADSEHLGNNESIKVLAEGRKQAGINRVNPDGPRSEQSNE')
assert len(PROT) == 526 and PROT[394] == 'R' and PROT[422] == 'E'

RNA_8J12 = ('GGAUACUUCUAUUCGUCGGUUCAGCGACGAUAAGCCGAGAAGUGCCAAUAAAACUGUUAAGUGGUUUGGUAACGCUCGGUAAGGUAGCCAAAAGGCUGAAACUCCGUGCACAAAGACCGCACGGACGCUUCACAUAUAGCUCAUAAACAAAUGUCGUCGACCUCUAAUAGCGAAAGUUUGCGAGCUAGCUUGUGGAGUGUGAACGGAAAUUAGGUGCGCUUGGC')
assert len(RNA_8J12) == 224
SCAFFOLD = RNA_8J12[:-20]   # 204 nt
SPACER = RNA_8J12[-20:]     # GGAAAUUAGGUGCGCUUGGC
assert SPACER == 'GGAAAUUAGGUGCGCUUGGC'

# --- 표적 dsDNA 설계: NTS 5'-[TTN PAM TTA]-[protospacer revcomp]-[3' flank 12 nt]-3'
PAM = 'TTA'                      # TTN (N=A)
PROTOSPACER_TS = SPACER.replace('U', 'T')  # GGAAATTAGGTGCGCTTGGC (guide와 동일 sense인 target strand portion)
COMP = str.maketrans('ACGT', 'TGCA')
NTS_PROTO = PROTOSPACER_TS.translate(COMP)[::-1]  # GCCAAGCGCACCTAATTTCC
FLANK3 = 'TAAATTAGAAAA'          # 8J12 NTS 3' flank (12 nt) 그대로
NTS = PAM + NTS_PROTO + FLANK3   # 35 nt
TS = NTS.translate(COMP)[::-1]   # 35 nt
assert TS[12:32] == PROTOSPACER_TS

# --- scrambled guide: spacer 역순(reverse) = conjecture의 reversed-spacer 대조와 동류
SCRAMBLED_SPACER = SPACER[::-1]
assert SCRAMBLED_SPACER != SPACER
rand = random.Random(282)
x = list(SPACER)
for _ in range(20):
    rand.shuffle(x)
    s = ''.join(x)
    if s != SPACER and s != SCRAMBLED_SPACER and len(s) == 20:
        break
SCRAMBLED_SPACER_SHUFFLE = s


def chain_protein(use_template=True):
    return {"proteinChain": {"sequence": PROT, "count": 1, "useStructureTemplate": bool(use_template)}}


def chain_dna(seq):
    return {"dnaSequence": {"sequence": seq, "count": 1}}


def chain_rna(seq):
    return {"rnaSequence": {"sequence": seq, "count": 1}}


def job(name, seed, sequences):
    return [{
        "name": name,
        "modelSeeds": [seed],
        "sequences": sequences,
        "dialect": "alphafoldserver",
        "version": 3,
    }]


files = {}

files['af3_cas12f_giyyig282_repfusion_guide_TTNdsDNA.json'] = job(
    'cas12f_giyyig282_repfusion_guide_TTNdsDNA', '282001',
    [chain_protein(True), chain_rna(RNA_8J12), chain_dna(NTS), chain_dna(TS)])

files['af3_cas12f_giyyig282_repfusion_scrambled_guide.json'] = job(
    'cas12f_giyyig282_repfusion_scrambled_guide', '282002',
    [chain_protein(True), chain_rna(SCAFFOLD + SCRAMBLED_SPACER), chain_dna(NTS), chain_dna(TS)])

files['af3_cas12f_giyyig282_repfusion_monomer.json'] = job(
    'cas12f_giyyig282_repfusion_monomer', '282003', [chain_protein(True)])

files['af3_cas12f_giyyig282_repfusion_guide_TTNdsDNA_noTemplate.json'] = job(
    'cas12f_giyyig282_repfusion_guide_TTNdsDNA_noTpl', '282004',
    [chain_protein(False), chain_rna(RNA_8J12), chain_dna(NTS), chain_dna(TS)])

DOMAIN = PROT[371:462]   # PF10544 HMM 포락선 env 372–462 (1-기준)
assert len(DOMAIN) == 91
files['af3_cas12f_giyyig282_giyyig_domain_only.json'] = job(
    'cas12f_giyyig282_giyyig_domain_only', '282005',
    [{"proteinChain": {"sequence": DOMAIN, "count": 1, "useStructureTemplate": False}}])

# --- validation: name 규칙(영숫자·밑줄만), 길이, 잔기 문자
import re
for fn, obj in files.items():
    for j in obj:
        assert re.fullmatch(r'[A-Za-z0-9_]+', j['name']), j['name']
        assert j['dialect'] == 'alphafoldserver' and j['version'] == 3
        assert j['modelSeeds'] and all(s.isdigit() for s in j['modelSeeds'])
    with open(os.path.join(INP, fn), 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')

# --- FASTA + metadata
with open(os.path.join(INP, 'cas12f_giyyig282_sequences.fasta'), 'w') as f:
    f.write('>repfusion_IMG_3300015360_0163144_10299037_526aa\n' + PROT + '\n')
    f.write('>guide_8J12_AsCas12f1_sgRNA_224nt_scaffold204_spacer20\n' + RNA_8J12 + '\n')
    f.write('>target_NTS_35nt_TTA_PAM\n' + NTS + '\n')
    f.write('>target_TS_35nt\n' + TS + '\n')
    f.write('>giyyig_domain_372_462_91aa\n' + DOMAIN + '\n')

meta = {
    'generated': '2026-12-27 KST',
    'source': {
        'representative_fusion': 'Table S1 (Altae-Tran 2023 Science, PMC10910872) c30_id = IMG_3300015360&&0163144_10299037&&10_1591_-1; aa_seq column; 526 aa',
        'homolog_model': 'AlphaFold DB A0A6N7XIU3 (214 aa, Tissierella pigra FYJ83_10815) — conjecture가 superpose에 쓴 모델',
        'guide_scaffold_proxy': 'PDB 8J12 entity 4 (AsCas12f1 sgRNA, 224 nt; Hino et al. 2023 Cell) — conjecture의 146-column CM scaffold 서열은 미공개이므로 대리(scaffold surrogate)로 사용',
        'target_dna_design': 'NTS 5\'-[TTN PAM TTA]-[revcomp(spacer20)]-[3\' flank 12 nt, 8J12 유래]-3\'; TS=revcomp(NTS)'
    },
    'checks': {
        'prot_len_526': len(PROT) == 526,
        'R395': PROT[394] == 'R',
        'E423': PROT[422] == 'E',
        'scaffold_204': len(SCAFFOLD) == 204,
        'spacer_20': len(SPACER) == 20,
        'nts_len_35': len(NTS) == 35,
        'ts_is_rc_of_nts': TS == NTS.translate(COMP)[::-1],
        'ts_contains_spacer_sense': TS[12:32] == PROTOSPACER_TS,
        'nts_starts_TTN': NTS[:2] == 'TT',
        'domain_len_91': len(DOMAIN) == 91,
        'scrambled_spacer': SCRAMBLED_SPACER,
        'scrambled_spacer_shuffle': SCRAMBLED_SPACER_SHUFFLE,
    },
    'sequences': {
        'prot': {'len': len(PROT), 'sha256': hashlib.sha256(PROT.encode()).hexdigest()},
        'guide_8J12_full': {'len': len(RNA_8J12), 'sha256': hashlib.sha256(RNA_8J12.encode()).hexdigest()},
        'scaffold': {'len': len(SCAFFOLD), 'seq': SCAFFOLD},
        'spacer': {'len': len(SPACER), 'seq': SPACER},
        'NTS': {'len': len(NTS), 'seq': NTS},
        'TS': {'len': len(TS), 'seq': TS},
        'domain_only': {'len': len(DOMAIN), 'seq': DOMAIN, 'range_1based': [372, 462]},
    },
    'jobs': {
        'af3_cas12f_giyyig282_repfusion_guide_TTNdsDNA.json': {'seed': '282001', 'chains': 'prot(526)+sgRNA(224)+NTS(35)+TS(35)', 'tokens_approx': 526+224+70, 'useStructureTemplate': True},
        'af3_cas12f_giyyig282_repfusion_scrambled_guide.json': {'seed': '282002', 'chains': 'prot(526)+sgRNA_scrambled(224)+NTS(35)+TS(35)', 'tokens_approx': 526+224+70, 'useStructureTemplate': True},
        'af3_cas12f_giyyig282_repfusion_monomer.json': {'seed': '282003', 'chains': 'prot(526)', 'tokens_approx': 526, 'useStructureTemplate': True},
        'af3_cas12f_giyyig282_repfusion_guide_TTNdsDNA_noTemplate.json': {'seed': '282004', 'chains': 'prot(526)+sgRNA(224)+NTS(35)+TS(35)', 'tokens_approx': 855, 'useStructureTemplate': False},
        'af3_cas12f_giyyig282_giyyig_domain_only.json': {'seed': '282005', 'chains': 'GIY-YIG domain 372-462 (91 aa)', 'tokens_approx': 91, 'useStructureTemplate': False},
    },
}
with open(os.path.join(INP, 'CAS12F_GIYYIG_282_inputs_metadata.json'), 'w', encoding='utf-8') as f:
    json.dump(meta, f, ensure_ascii=False, indent=1)

print('wrote', len(files), 'JSON files')
for fn in files:
    print(' ', fn)
print('NTS', NTS)
print('TS ', TS)
print('scrambled spacer', SCRAMBLED_SPACER, '| shuffle', SCRAMBLED_SPACER_SHUFFLE)
