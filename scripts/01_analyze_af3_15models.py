#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:45 KST
"""01_analyze_af3_15models.py — Claude Conjecture #282 (Cas12f–GIY-YIG fusion)
AF3 세 작업 × 5모델 = 15모델 재분석 (로컬 원자료만 읽음).

원자료 (기본 경로 ../../research/cas12f-giyyig-282, --af3-root 로 변경):
  af3_repfusion_guide_TTNdsDNA/       — 526 aa 융합 + 8J12 sgRNA 224 nt + TTN(TTA) dsDNA 35 bp,
                                        useStructureTemplate=true, seed 282001 (5 models)
  af3_repfusion_guide_TTNdsDNA_noTpl/ — 같은 서열, useStructureTemplate=false, seed 282004 (5 models)
                                        (templates/ 디렉터리 없음, 모든 mmCIF에 _ma_template 0줄)
  af3_repfusion_scrambled_guide/      — 같은 단백질·DNA + 역순(scrambled) spacer guide RNA,
                                        useStructureTemplate=true, seed 282002 (5 models)

체인 귀속 (mmCIF label_asym_id · 서열 · full_data 토큰 수로 확인 — 입력 JSON 순서와 다름):
  A = 단백질 526 aa (CIF 3-letter 서열 1578자 = 입력 PROT)
  B = DNA 35 nt = 입력 NTS (5'-TTAGCCAAGCGCACCTAATTTCCTAAATTAGAAAA-3')
  C = DNA 35 nt = 입력 TS  (5'-TTTTCTAATTTAGGAAATTAGGTGCGCTTGGCTAA-3')
  D = sgRNA 224 nt (guide/noTpl: ...GGAAAUUAGGUGCGCUUGGC / scr: ...CCGGUUCGCGUGGAUUAAAGG)

출력 (results/):
  af3_15model_table.json / .csv
  af3_summary.json
  verified_numbers.json
  per_residue_plddt.json
  structure_rmsd.json

의존: numpy, pandas (표준 외 추가 없음). mmCIF·JSON 파싱은 직접 구현.
"""
import argparse
import hashlib
import json
import os
from collections import Counter

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
INP = os.path.join(PKG, "inputs")
os.makedirs(RES, exist_ok=True)

UPDATE_TS = "2026-12-28 11:45 KST"

JOBS = {
    "guide": {
        "dir": "af3_repfusion_guide_TTNdsDNA",
        "stem": "fold_cas12f_giyyig282_repfusion_guide_ttndsdna",
        "name": "cas12f_giyyig282_repfusion_guide_TTNdsDNA",
        "seed": "282001",
        "spacer": "GGAAAUUAGGUGCGCUUGGC",
        "input_json": "af3_cas12f_giyyig282_repfusion_guide_TTNdsDNA.json",
        "use_template": True,
        "group": "guide",
        "label": "match guide, template ON (seed 282001)",
    },
    "notpl": {
        "dir": "af3_repfusion_guide_TTNdsDNA_noTpl",
        "stem": "fold_cas12f_giyyig282_repfusion_guide_ttndsdna_notpl",
        "name": "cas12f_giyyig282_repfusion_guide_TTNdsDNA_noTpl",
        "seed": "282004",
        "spacer": "GGAAAUUAGGUGCGCUUGGC",
        "input_json": "af3_cas12f_giyyig282_repfusion_guide_TTNdsDNA_noTemplate.json",
        "use_template": False,
        "group": "notpl",
        "label": "match guide, template-free (seed 282004)",
    },
    "scr": {
        "dir": "af3_repfusion_scrambled_guide",
        "stem": "fold_cas12f_giyyig282_repfusion_scrambled_guide",
        "name": "cas12f_giyyig282_repfusion_scrambled_guide",
        "seed": "282002",
        "spacer": "CGGUUCGCGUGGAUUAAAGG",
        "input_json": "af3_cas12f_giyyig282_repfusion_scrambled_guide.json",
        "use_template": True,
        "group": "scr",
        "label": "scrambled guide, template ON (seed 282002)",
    },
}
JOB_KEYS = list(JOBS.keys())  # guide, notpl, scr
MODEL_LABELS = [f"{k}{m}" for k in JOB_KEYS for m in range(5)]

PROT = ("VTAVIKNQSRATALYSLLVTVNDEQGFFVGKTMAMRTVSIPIAECISNTKTELYAALRKS"
        "LDASRVVANIAATECLRQDNLQMEKCPKIYTYPACKGLFEGVSFMVSSVCRAVESAYKKK"
        "RWRMIRGMEASRSYRSQPWPMLNNKSCSTFTIDDEGEFLTCRIKLLDDWFVVRLAGGVSH"
        "RDQIKGLRRAIASDGVCDSKLWIDRKNKAIIGFSCDVAVAENKQKPDCEVRISSGVDYLL"
        "GLTQDRVQSPWVVNADEVILWKAESTRRNQRYRQSRKQGVDRRRLKEESKAFADKMARRL"
        "ATKIHTSTSQIVDKAIKIGAARVKLDLTIKSFATEFPWYDLANKIKYKCESAGIEVIDAT"
        "QTVAQPDCEKPHVYFAYDLHSHRVKIGRTQGGKDRLKAFWTMQPDLILLAVDNRAQSRLV"
        "AMEKHYHAYFDNHRVVNRDKSGRELFAADPVLQWLRAVGWLGNAGNLSQIMQVLDVSQDT"
        "SRVGHLQADSEHLGNNESIKVLAEGRKQAGINRVNPDGPRSEQSNE")
NTS = "TTAGCCAAGCGCACCTAATTTCCTAAATTAGAAAA"
TS = "TTTTCTAATTTAGGAAATTAGGTGCGCTTGGCTAA"
SCAFFOLD = ("GGAUACUUCUAUUCGUCGGUUCAGCGACGAUAAGCCGAGAAGUGCCAAUAAAACUGUU"
            "AAGUGGUUUGGUAACGCUCGGUAAGGUAGCCAAAAGGCUGAAACUCCGUGCACAAAGAC"
            "CGCACGGACGCUUCACAUAUAGCUCAUAAACAAAUGUCGUCGACCUCUAAUAGCGAAA"
            "GUUUGCGAGCUAGCUUGUGGAGUGUGAAC")
GUIDE_RNA = SCAFFOLD + JOBS["guide"]["spacer"]
SCR_RNA = SCAFFOLD + JOBS["scr"]["spacer"]
assert len(PROT) == 526 and len(NTS) == 35 and len(TS) == 35 and len(GUIDE_RNA) == 224
assert PROT[394] == "R" and PROT[422] == "E"

AA3 = {"ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E",
       "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F",
       "PRO": "P", "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"}
DNA3 = {"DT": "T", "DA": "A", "DG": "G", "DC": "C"}
RNA3 = {"A": "A", "C": "C", "G": "G", "U": "U", "T": "T"}

BACKBONE = {"P", "OP1", "OP2", "OP3", "O5'", "C5'", "C4'", "O4'", "C3'", "O3'",
            "C2'", "O2'", "C1'"}


def load_cif(path):
    lines = open(path).read().splitlines()
    i0 = [i for i, l in enumerate(lines) if l.strip() == '_atom_site.group_PDB'][0]
    cols = []
    j = i0
    while lines[j].startswith('_atom_site.'):
        cols.append(lines[j].strip())
        j += 1
    atoms = []
    for l in lines[j:]:
        if l.startswith('#'):
            break
        f = l.split()
        if len(f) < len(cols):
            continue
        d = dict(zip(cols, f))
        atoms.append(dict(
            rec=d['_atom_site.group_PDB'],
            el=d['_atom_site.type_symbol'],
            atom=d['_atom_site.label_atom_id'].strip('"'),
            comp=d['_atom_site.label_comp_id'].strip('"'),
            chain=d['_atom_site.label_asym_id'],
            res=(int(d['_atom_site.label_seq_id']) if d['_atom_site.label_seq_id'] != '.' else None),
            x=float(d['_atom_site.Cartn_x']), y=float(d['_atom_site.Cartn_y']),
            z=float(d['_atom_site.Cartn_z']),
            plddt=float(d['_atom_site.B_iso_or_equiv']),
        ))
    return atoms


def xyz(atoms):
    return np.array([[a['x'], a['y'], a['z']] for a in atoms], dtype=float)


def dmat(X, Y):
    return np.sqrt(((X[:, None, :] - Y[None, :, :]) ** 2).sum(-1))


def dmin(atoms1, atoms2):
    if not atoms1 or not atoms2:
        return None
    return float(dmat(xyz(atoms1), xyz(atoms2)).min())


def chain_seq(atoms, chain, kind):
    d = {}
    for a in atoms:
        if a['chain'] == chain:
            d[a['res']] = a['comp']
    if kind == 'aa':
        return ''.join(AA3[d[k]] for k in sorted(d))
    if kind == 'dna':
        return ''.join(DNA3.get(d[k], d[k]) for k in sorted(d))
    return ''.join(RNA3[d[k]] for k in sorted(d))


def base_atoms(atoms, chain, res):
    return [a for a in atoms if a['chain'] == chain and a['res'] == res
            and a['atom'] not in BACKBONE]


def base_min_dist(atoms, c1, r1, c2, r2):
    a1, a2 = base_atoms(atoms, c1, r1), base_atoms(atoms, c2, r2)
    if not a1 or not a2:
        return None
    return float(dmat(xyz(a1), xyz(a2)).min())


def kabsch_fit(P, Q):
    """Return (R, pm, qm) with R @ (p - pm) + qm ~= q minimizing RMSD."""
    pm = P.mean(0)
    qm = Q.mean(0)
    pc = P - pm
    qc = Q - qm
    H = pc.T @ qc
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    if d == 0:
        d = 1.0
    R = Vt.T @ np.diag([1.0, 1.0, d]) @ U.T
    return R, pm, qm


def rmsd_range(ca, ref, res_list):
    rs = [r for r in res_list if r in ca and r in ref]
    if len(rs) < 3:
        return None
    P = np.array([ca[r] for r in rs])
    Q = np.array([ref[r] for r in rs])
    R, pm, qm = kabsch_fit(P, Q)
    Pa = (R @ (P - pm).T).T + qm
    return float(np.sqrt(((Pa - Q) ** 2).sum(1).mean()))


def rmsd_after_fit(ca, ref, fit_res, target_res):
    rs = [r for r in fit_res if r in ca and r in ref]
    P = np.array([ca[r] for r in rs])
    Q = np.array([ref[r] for r in rs])
    R, pm, qm = kabsch_fit(P, Q)
    tg = [r for r in target_res if r in ca and r in ref]
    Pg = np.array([ca[r] for r in tg])
    Qg = np.array([ref[r] for r in tg])
    Pga = (R @ (Pg - pm).T).T + qm
    return float(np.sqrt(((Pga - Qg) ** 2).sum(1).mean()))


def verify_inputs(af3_root):
    checks = {}
    for key, j in JOBS.items():
        d = os.path.join(af3_root, j["dir"])
        raw = json.load(open(os.path.join(d, j["stem"] + "_job_request.json")))
        jr_list = raw if isinstance(raw, list) else [raw]
        jr = jr_list[0]
        seqs = jr["sequences"]
        prot = [s for s in seqs if "proteinChain" in s][0]["proteinChain"]
        rna = [s for s in seqs if "rnaSequence" in s][0]["rnaSequence"]
        dnas = [s["dnaSequence"] for s in seqs if "dnaSequence" in s]
        packaged = json.load(open(os.path.join(INP, j["input_json"])))
        rna_expected = SCR_RNA if key == "scr" else GUIDE_RNA
        checks[key] = dict(
            name=jr["name"], name_expected=j["name"], seed=str(jr["modelSeeds"][0]),
            seed_expected=j["seed"],
            protein_len=len(prot["sequence"]), protein_count=prot.get("count"),
            protein_sequence_matches=prot["sequence"] == PROT,
            useStructureTemplate=prot.get("useStructureTemplate"),
            useStructureTemplate_expected=j["use_template"],
            rna_len=len(rna["sequence"]), rna_count=rna.get("count"),
            rna_sequence_matches=rna["sequence"] == rna_expected,
            rna_spacer=rna["sequence"][-20:],
            dna1_matches_NTS=dnas[0]["sequence"] == NTS,
            dna2_matches_TS=dnas[1]["sequence"] == TS,
            dna_counts=[x.get("count") for x in dnas],
            token_total=len(prot["sequence"]) + len(rna["sequence"])
                        + sum(len(x["sequence"]) for x in dnas),
            packaged_input_identical=(packaged == jr_list),
            dialect=jr.get("dialect"), version=jr.get("version"),
        )
        assert checks[key]["seed"] == j["seed"]
        assert checks[key]["rna_sequence_matches"]
        assert checks[key]["protein_sequence_matches"]
        assert checks[key]["dna1_matches_NTS"] and checks[key]["dna2_matches_TS"]
        assert checks[key]["packaged_input_identical"]
        assert checks[key]["useStructureTemplate"] == j["use_template"]
    return checks


def verify_templates(af3_root):
    out = {}
    for key, j in JOBS.items():
        d = os.path.join(af3_root, j["dir"], "templates")
        present = os.path.isdir(d)
        # count _ma_template rows in every model mmCIF
        ma_lines = []
        for m in range(5):
            p = os.path.join(af3_root, j["dir"], f"{j['stem']}_model_{m}.cif")
            n = sum(1 for l in open(p) if '_ma_template' in l)
            ma_lines.append(n)
        hits = []
        if present:
            files = sorted(os.listdir(d))
            q2h = [f for f in files if f.endswith("query_to_hit.json")]
            if q2h:
                meta = json.load(open(os.path.join(d, q2h[0])))
                for h in meta:
                    hitfile = os.path.join(d, h["name"])
                    pdb_id = None
                    desc = None
                    for line in open(hitfile):
                        if line.startswith("data_"):
                            pdb_id = line.strip()[5:].split()[0].upper()
                            break
                    for line in open(hitfile):
                        if line.startswith("_entity.pdbx_description"):
                            desc = line.strip().split(None, 1)[1].strip().strip('"')
                            break
                    q = h["queryIndices"]
                    hits.append(dict(
                        file=h["name"], pdb_id=pdb_id, description=desc,
                        query_min=min(q), query_max=max(q), n_query=len(q),
                        query_overlap_GiY_372_462=sum(1 for x in q if 372 <= x <= 462),
                    ))
        out[key] = dict(template_dir_exists=present, n_template_hits=len(hits),
                        ma_template_lines_per_model=ma_lines, hits=hits)
        # assertions for this dataset
        if j["use_template"]:
            assert present and len(hits) == 4 and sum(ma_lines) == 0
        else:
            assert (not present) and len(hits) == 0 and sum(ma_lines) == 0
    return out


def analyze_model(af3_root, key, m):
    j = JOBS[key]
    d = os.path.join(af3_root, j["dir"])
    stem = j["stem"]
    s = json.load(open(os.path.join(d, f"{stem}_summary_confidences_{m}.json")))
    fd = json.load(open(os.path.join(d, f"{stem}_full_data_{m}.json")))
    atoms = load_cif(os.path.join(d, f"{stem}_model_{m}.cif"))

    # ---------- chain identity verification from the CIF itself ----------
    seq = {
        'A': chain_seq(atoms, 'A', 'aa'),
        'B': chain_seq(atoms, 'B', 'dna'),
        'C': chain_seq(atoms, 'C', 'dna'),
        'D': chain_seq(atoms, 'D', 'rna'),
    }
    expected_D = SCR_RNA if key == "scr" else GUIDE_RNA
    assert seq['A'] == PROT, (seq['A'][:20], len(seq['A']))
    assert seq['B'] == NTS, seq['B']
    assert seq['C'] == TS, seq['C']
    assert seq['D'] == expected_D, seq['D'][-25:]
    assert set(a['chain'] for a in atoms) == set('ABCD')

    tokch = np.array(fd['token_chain_ids'])
    atomch = np.array(fd['atom_chain_ids'])
    pld = np.array(fd['atom_plddts'], dtype=float)
    pae = np.array(fd['pae'], dtype=float)
    token_counts = {c: int((tokch == c).sum()) for c in "ABCD"}
    atom_counts = {c: int((atomch == c).sum()) for c in "ABCD"}
    assert token_counts == {'A': 526, 'B': 35, 'C': 35, 'D': 224}, token_counts

    ch_atoms = {c: [a for a in atoms if a['chain'] == c] for c in 'ABCD'}
    ca = {a['res']: np.array([a['x'], a['y'], a['z']]) for a in ch_atoms['A'] if a['atom'] == 'CA'}

    chain_plddt = {c: round(float(pld[atomch == c].mean()), 2) for c in "ABCD"}
    p_ca = {a['res']: a['plddt'] for a in ch_atoms['A'] if a['atom'] == 'CA'}

    def ca_mean(lo, hi):
        return round(float(np.mean([v for r, v in p_ca.items() if lo <= r <= hi])), 2)

    dna_plddt = round(float(np.mean([a['plddt'] for a in ch_atoms['B'] + ch_atoms['C']])), 2)

    # per-residue / per-nt pLDDT profiles
    prot_res_plddt = []
    for r in range(1, 527):
        vals = [a['plddt'] for a in ch_atoms['A'] if a['res'] == r]
        prot_res_plddt.append(round(float(np.mean(vals)), 2))
    sgrna_nt_plddt = []
    for r in range(1, 225):
        vals = [a['plddt'] for a in ch_atoms['D'] if a['res'] == r]
        sgrna_nt_plddt.append(round(float(np.mean(vals)), 2))

    # ---------- geometry (heavy atoms, mmCIF) ----------
    d_A_D = round(dmin(ch_atoms['A'], ch_atoms['D']), 2)
    d_A_B = round(dmin(ch_atoms['A'], ch_atoms['B']), 2)
    d_A_C = round(dmin(ch_atoms['A'], ch_atoms['C']), 2)
    d_BC = round(dmin(ch_atoms['B'], ch_atoms['C']), 2)
    d_D_B = round(dmin(ch_atoms['D'], ch_atoms['B']), 2)
    d_D_C = round(dmin(ch_atoms['D'], ch_atoms['C']), 2)

    XA = xyz(ch_atoms['A'])
    contacts = {}
    for c in 'BCD':
        DN = xyz(ch_atoms[c])
        DM = dmat(XA, DN)
        pairs_lt2 = int((DM < 2.0).sum())
        pairs_lt15 = int((DM < 1.5).sum())
        res = sorted(set(a['res'] for i, a in enumerate(ch_atoms['A']) if DM[i].min() < 4.0))
        contacts[c] = dict(min_dist=round(float(DM.min()), 2), pairs_lt2=pairs_lt2,
                           pairs_lt1p5=pairs_lt15, n_res=len(res), res=res)

    dom_contacts = {}
    for c in 'BCD':
        res = set(contacts[c]['res'])
        dom_contacts[c] = dict(core=sum(1 for r in res if r <= 371),
                               giy=sum(1 for r in res if 372 <= r <= 462),
                               tail=sum(1 for r in res if r >= 463),
                               giy_res=sorted(r for r in res if 372 <= r <= 462))

    # ---------- R395 / E423 geometry ----------
    dna_all = ch_atoms['B'] + ch_atoms['C']
    dna_P = [a for a in dna_all if a['atom'] in ('P', 'OP1', 'OP2')]
    act = {}
    for rn in (395, 423):
        sel = [a for a in ch_atoms['A'] if a['res'] == rn]
        sel_ca = [a for a in ch_atoms['A'] if a['res'] == rn and a['atom'] == 'CA']
        act[str(rn)] = dict(
            to_DNA=round(dmin(sel, dna_all), 2),
            to_B=round(dmin(sel, ch_atoms['B']), 2),
            to_C=round(dmin(sel, ch_atoms['C']), 2),
            to_DNA_phosphate=round(dmin(sel, dna_P), 2),
            CA_to_DNA=round(dmin(sel_ca, dna_all), 2),
            to_sgRNA=round(dmin(sel, ch_atoms['D']), 2),
        )
    sel2 = [a for a in ch_atoms['A'] if a['res'] in (395, 423)]
    DM = dmat(xyz(sel2), xyz(dna_all))
    ii, jj = np.unravel_index(DM.argmin(), DM.shape)
    nearest = dict(d=round(float(DM.min()), 2), protein_res=sel2[ii]['res'],
                   protein_atom=sel2[ii]['atom'], dna_chain=dna_all[jj]['chain'],
                   dna_res=dna_all[jj]['res'], dna_atom=dna_all[jj]['atom'],
                   dna_comp=dna_all[jj]['comp'])
    act['min_395_423_DNA'] = round(float(DM.min()), 2)

    # ---------- guide–DNA pairing state ----------
    pair_B = [round(base_min_dist(atoms, 'D', 205 + k, 'B', 23 - k), 2) for k in range(20)]
    pair_C = [round(base_min_dist(atoms, 'D', 205 + k, 'C', 13 + k), 2) for k in range(20)]
    n_pair_B = int(sum(1 for x in pair_B if x < 4.5))
    n_pair_C = int(sum(1 for x in pair_C if x < 4.5))
    bc = [round(base_min_dist(atoms, 'B', i, 'C', 36 - i), 2) for i in range(1, 36)]
    n_bc_pairs = int(sum(1 for x in bc if x < 4.5))
    bc_protospacer = int(sum(1 for x in bc[3:23] if x < 4.5))
    bc_flank = int(sum(1 for x in bc[23:35] if x < 4.5))

    cpi = s['chain_pair_iptm']
    cpm = s['chain_pair_pae_min']

    row = dict(
        job=key, group=j["group"], model=m, seed=j["seed"], spacer=j["spacer"],
        use_template=j["use_template"],
        iptm=s['iptm'], ptm=s['ptm'], ranking_score=s.get('ranking_score'),
        has_clash=s['has_clash'], fraction_disordered=s.get('fraction_disordered'),
        chain_iptm_A=s['chain_iptm'][0], chain_iptm_B=s['chain_iptm'][1],
        chain_iptm_C=s['chain_iptm'][2], chain_iptm_D=s['chain_iptm'][3],
        pair_iptm_AB=float(cpi[0][1]), pair_iptm_AC=float(cpi[0][2]), pair_iptm_AD=float(cpi[0][3]),
        pair_iptm_BC=float(cpi[1][2]), pair_iptm_BD=float(cpi[1][3]), pair_iptm_CD=float(cpi[2][3]),
        pae_min_A_to_B=float(cpm[0][1]), pae_min_A_to_C=float(cpm[0][2]),
        pae_min_A_to_D=float(cpm[0][3]),
        pae_min_B_to_A=float(cpm[1][0]), pae_min_C_to_A=float(cpm[2][0]),
        pae_min_D_to_A=float(cpm[3][0]),
        plddt_prot_ca=ca_mean(1, 526),
        plddt_core_ca_1_371=ca_mean(1, 371),
        plddt_coreN_ca_1_197=ca_mean(1, 197),
        plddt_coreC_ca_198_371=ca_mean(198, 371),
        plddt_giy_ca_372_462=ca_mean(372, 462),
        plddt_tail_ca_463_526=ca_mean(463, 526),
        plddt_sgrna=chain_plddt['D'], plddt_DNA=dna_plddt,
        plddt_NTS_B=chain_plddt['B'], plddt_TS_C=chain_plddt['C'],
        plddt_sgrna_scaffold_1_204=round(float(np.mean(sgrna_nt_plddt[:204])), 2),
        plddt_sgrna_spacer_205_224=round(float(np.mean(sgrna_nt_plddt[204:])), 2),
        d_A_D=d_A_D, d_A_B=d_A_B, d_A_C=d_A_C, d_BC=d_BC, d_D_B=d_D_B, d_D_C=d_D_C,
        A_D_pairs_lt2=contacts['D']['pairs_lt2'], A_B_pairs_lt2=contacts['B']['pairs_lt2'],
        A_C_pairs_lt2=contacts['C']['pairs_lt2'],
        A_D_pairs_lt1p5=contacts['D']['pairs_lt1p5'],
        n_res_A_D=contacts['D']['n_res'], n_res_A_B=contacts['B']['n_res'],
        n_res_A_C=contacts['C']['n_res'],
        n_giy_contacts_D=dom_contacts['D']['giy'],
        n_giy_contacts_B=dom_contacts['B']['giy'],
        n_giy_contacts_C=dom_contacts['C']['giy'],
        R395_to_DNA=act['395']['to_DNA'], E423_to_DNA=act['423']['to_DNA'],
        R395_to_B=act['395']['to_B'], R395_to_C=act['395']['to_C'],
        E423_to_B=act['423']['to_B'], E423_to_C=act['423']['to_C'],
        R395_to_DNA_P=act['395']['to_DNA_phosphate'], E423_to_DNA_P=act['423']['to_DNA_phosphate'],
        R395_CA_to_DNA=act['395']['CA_to_DNA'], E423_CA_to_DNA=act['423']['CA_to_DNA'],
        R395_to_sgRNA=act['395']['to_sgRNA'], E423_to_sgRNA=act['423']['to_sgRNA'],
        min_395_423_DNA=act['min_395_423_DNA'],
        nearest_dna_chain=nearest['dna_chain'], nearest_dna_res=nearest['dna_res'],
        nearest_dna_atom=nearest['dna_atom'],
        nearest_prot_res=nearest['protein_res'], nearest_prot_atom=nearest['protein_atom'],
        n_spacer_pair_B=n_pair_B, n_spacer_pair_C=n_pair_C,
        spacer_pair_B_median=round(float(np.median(pair_B)), 2),
        spacer_pair_C_median=round(float(np.median(pair_C)), 2),
        n_BC_pairs=n_bc_pairs, n_BC_protospacer_pairs=bc_protospacer, n_BC_flank_pairs=bc_flank,
        token_counts=token_counts, atom_counts=atom_counts,
    )
    extra = dict(
        seq_checks=dict(A_len=len(seq['A']), B_len=len(seq['B']), C_len=len(seq['C']),
                        D_len=len(seq['D']), D_tail=seq['D'][-20:]),
        contact_res=contacts, dom_contacts=dom_contacts, act=act, nearest=nearest,
        pair_B=pair_B, pair_C=pair_C, bc=bc,
        prot_res_plddt=prot_res_plddt, sgrna_nt_plddt=sgrna_nt_plddt,
        ca=ca,
    )
    return row, extra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=os.path.join(os.path.dirname(os.path.dirname(PKG)),
                                                        "research", "cas12f-giyyig-282"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    assert os.path.isdir(af3_root), af3_root

    input_checks = verify_inputs(af3_root)
    template_checks = verify_templates(af3_root)

    rows, extras = [], {}
    for key in JOB_KEYS:
        for m in range(5):
            row, extra = analyze_model(af3_root, key, m)
            rows.append(row)
            extras[(key, m)] = extra

    df = pd.DataFrame([{k: v for k, v in r.items() if not isinstance(v, (list, dict))} for r in rows])
    df.to_csv(os.path.join(RES, "af3_15model_table.csv"), index=False)

    prof = {"update": UPDATE_TS, "proteins": {}, "sgrna": {}}
    for key in JOB_KEYS:
        pr = np.array([extras[(key, m)]['prot_res_plddt'] for m in range(5)])
        sg = np.array([extras[(key, m)]['sgrna_nt_plddt'] for m in range(5)])
        prof["proteins"][key] = dict(
            mean=[round(float(x), 2) for x in pr.mean(0)],
            min=[round(float(x), 2) for x in pr.min(0)],
            max=[round(float(x), 2) for x in pr.max(0)],
        )
        prof["sgrna"][key] = dict(
            mean=[round(float(x), 2) for x in sg.mean(0)],
            min=[round(float(x), 2) for x in sg.min(0)],
            max=[round(float(x), 2) for x in sg.max(0)],
        )
    json.dump(prof, open(os.path.join(RES, "per_residue_plddt.json"), "w"), ensure_ascii=False)

    # ---------- structural comparisons (15 models) ----------
    models = [(r["job"], r["model"], extras[(r["job"], r["model"])]["ca"]) for r in rows]
    N = len(models)
    ranges = {"core_1_371": range(1, 372), "coreN_1_197": range(1, 198),
              "coreC_198_371": range(198, 372), "giy_372_462": range(372, 463),
              "tail_463_526": range(463, 527), "whole_1_526": range(1, 527)}
    rmsd_out = {"update": UPDATE_TS, "labels": MODEL_LABELS, "matrices": {}}
    for name, rng in ranges.items():
        M = [[round(rmsd_range(models[i][2], models[j][2], rng), 2) for j in range(N)] for i in range(N)]
        rmsd_out["matrices"][name] = M
    giy_after_core = [[round(rmsd_after_fit(models[i][2], models[j][2], range(1, 372), range(372, 463)), 2)
                       for j in range(N)] for i in range(N)]
    rmsd_out["matrices"]["giy_after_core_fit"] = giy_after_core
    json.dump(rmsd_out, open(os.path.join(RES, "structure_rmsd.json"), "w"), ensure_ascii=False)

    # ---------- (PAE matrices are NOT written to the package; see figure 3 script) ----------
    pae_arrays = {}
    for key in JOB_KEYS:
        d = os.path.join(af3_root, JOBS[key]["dir"])
        fd = json.load(open(os.path.join(d, JOBS[key]["stem"] + "_full_data_0.json")))
        pae_arrays[key] = np.array(fd["pae"], dtype=float)
        assert np.array(fd["token_chain_ids"]).shape[0] == 820
    # sanity only: print mean PAE for A->D block
    for key in JOB_KEYS:
        print("  PAE m0 %-5s mean %.1f A" % (key, float(pae_arrays[key].mean())))

    # ---------- table json ----------
    table = dict(
        update=UPDATE_TS,
        description="AF3 #282 — 3 jobs x 5 models = 15 models; chains A=protein(526 aa), "
                    "B=DNA 35 nt (input NTS), C=DNA 35 nt (input TS), D=sgRNA 224 nt",
        chains={"A": "protein 526 aa (CIF 3-letter sequence 1578 chars; 4172 atoms; 526 tokens)",
                "B": "DNA 35 nt = NTS input (TTAGCCAAGCGCA...), 715 atoms, 35 tokens",
                "C": "DNA 35 nt = TS input (TTTTCTAATTTAGG...), 722 atoms, 35 tokens",
                "D": "sgRNA 224 nt (8J12 surrogate; spacer at 205–224), 4791 atoms, 224 tokens"},
        jobs={k: {kk: vv for kk, vv in v.items()} for k, v in JOBS.items()},
        input_checks=input_checks,
        template_checks=template_checks,
        rows=rows,
        extras={f"{k[0]}_m{k[1]}": {kk: vv for kk, vv in v.items() if kk not in ('ca',)}
                for k, v in extras.items()},
    )
    json.dump(table, open(os.path.join(RES, "af3_15model_table.json"), "w"), ensure_ascii=False)

    # ---------- summary ranges / comparisons ----------
    def rng(key, field):
        v = [r[field] for r in rows if r["job"] == key and r[field] is not None]
        return [float(min(v)), float(max(v))]

    metrics = ["iptm", "ptm", "ranking_score", "pair_iptm_AB", "pair_iptm_AC", "pair_iptm_AD",
               "pair_iptm_BC", "pair_iptm_BD", "pair_iptm_CD",
               "pae_min_A_to_B", "pae_min_A_to_C", "pae_min_A_to_D",
               "pae_min_B_to_A", "pae_min_C_to_A", "pae_min_D_to_A",
               "plddt_prot_ca", "plddt_core_ca_1_371", "plddt_coreN_ca_1_197",
               "plddt_coreC_ca_198_371", "plddt_giy_ca_372_462", "plddt_tail_ca_463_526",
               "plddt_sgrna", "plddt_DNA", "plddt_NTS_B", "plddt_TS_C",
               "plddt_sgrna_scaffold_1_204", "plddt_sgrna_spacer_205_224",
               "d_A_D", "d_A_B", "d_A_C", "d_BC", "d_D_B", "d_D_C",
               "A_D_pairs_lt2", "A_B_pairs_lt2", "A_C_pairs_lt2", "A_D_pairs_lt1p5",
               "n_res_A_D", "n_res_A_B", "n_res_A_C",
               "n_giy_contacts_D", "n_giy_contacts_B", "n_giy_contacts_C",
               "R395_to_DNA", "E423_to_DNA", "min_395_423_DNA",
               "R395_to_B", "R395_to_C", "E423_to_B", "E423_to_C",
               "R395_to_DNA_P", "E423_to_DNA_P", "R395_CA_to_DNA", "E423_CA_to_DNA",
               "R395_to_sgRNA", "E423_to_sgRNA",
               "n_spacer_pair_B", "n_spacer_pair_C", "n_BC_pairs",
               "n_BC_protospacer_pairs", "n_BC_flank_pairs"]

    summary = {"update": UPDATE_TS, "ranges": {}, "comparison": {},
               "comparison_notpl_vs_scr": {}, "comparison_notpl_vs_guide": {}}
    for key in JOB_KEYS:
        summary["ranges"][key] = {m: rng(key, m) for m in metrics}
        summary["ranges"][key]["has_clash"] = [r["has_clash"] for r in rows if r["job"] == key]
        summary["ranges"][key]["fraction_disordered"] = rng(key, "fraction_disordered")
        summary["ranges"][key]["has_clash_note"] = "all 0.0 (5/5)" if all(
            r["has_clash"] == 0.0 for r in rows if r["job"] == key) else "nonzero present"

    DIRECTION = {"iptm": 1, "ptm": 1, "pair_iptm_AB": 1, "pair_iptm_AC": 1, "pair_iptm_AD": 1,
                 "pae_min_A_to_B": -1, "pae_min_A_to_C": -1, "pae_min_A_to_D": -1,
                 "plddt_prot_ca": 1, "plddt_core_ca_1_371": 1, "plddt_giy_ca_372_462": 1,
                 "plddt_sgrna": 1, "plddt_DNA": 1, "plddt_NTS_B": 1, "plddt_TS_C": 1,
                 "n_res_A_D": 1, "n_res_A_B": 1, "n_giy_contacts_D": 1,
                 "min_395_423_DNA": -1}

    def compare(a, b):
        out = {}
        for f in DIRECTION:
            av = [r[f] for r in rows if r["job"] == a]
            bv = [r[f] for r in rows if r["job"] == b]
            d = DIRECTION[f]
            nb = int(sum(1 for x, y in zip(av, bv) if (x > y if d > 0 else x < y)))
            sep = (min(av) > max(bv)) or (max(av) < min(bv))
            out[f] = dict(
                a_mean=round(float(np.mean(av)), 3), b_mean=round(float(np.mean(bv)), 3),
                a_range=[float(min(av)), float(max(av))], b_range=[float(min(bv)), float(max(bv))],
                delta_mean=round(float(np.mean(av)) - float(np.mean(bv)), 3),
                direction=d, complete_separation=bool(sep), n_a_better=nb,
                note=("models within a job share one seed (pseudo-replicates)" if sep else None))
        out["exact_permutation_p_one_sided_if_complete_separation"] = round(1 / 252, 5)
        return out

    summary["comparison"] = compare("guide", "scr")
    summary["comparison_notpl_vs_scr"] = compare("notpl", "scr")
    summary["comparison_notpl_vs_guide"] = compare("notpl", "guide")

    # structural convergence summary
    M_by = rmsd_out["matrices"]
    grp_idx = {k: list(range(i * 5, (i + 1) * 5)) for i, k in enumerate(JOB_KEYS)}

    def mean_offdiag(M, ia, ib=None):
        if ib is None or ia == ib:
            vals = [M[i][j] for i in ia for j in ia if i != j]
        else:
            vals = [M[i][j] for i in ia for j in ib]
        return round(float(np.mean(vals)), 2)

    summary["rmsd_summary"] = {
        name: {
            "guide_guide_mean": mean_offdiag(M, grp_idx["guide"]),
            "notpl_notpl_mean": mean_offdiag(M, grp_idx["notpl"]),
            "scr_scr_mean": mean_offdiag(M, grp_idx["scr"]),
            "guide_notpl_mean": mean_offdiag(M, grp_idx["guide"], grp_idx["notpl"]),
            "guide_scr_mean": mean_offdiag(M, grp_idx["guide"], grp_idx["scr"]),
            "notpl_scr_mean": mean_offdiag(M, grp_idx["notpl"], grp_idx["scr"]),
        } for name, M in M_by.items()}
    json.dump(summary, open(os.path.join(RES, "af3_summary.json"), "w"), ensure_ascii=False)

    # ---------- verified headline numbers ----------
    def sha(path):
        return hashlib.sha256(open(path, "rb").read()).hexdigest()

    verified = {
        "update": UPDATE_TS,
        "dataset": "3 jobs x 5 models = 15 models (seeds 282001 guide template-on, "
                   "282004 guide template-free, 282002 scrambled guide template-on)",
        "chain_map_evidence": {
            "cif_sequence_checks": {
                "A": "526 aa == Table S1 representative fusion (SHA-256 99b164e5…c1dae) in all 15 models",
                "B": "35 nt == input NTS (TTAGCCAAGCGCACCTAATTTCCTAAATTAGAAAA) in all 15 models",
                "C": "35 nt == input TS  (TTTTCTAATTTAGGAAATTAGGTGCGCTTGGCTAA) == revcomp(B) in all 15 models",
                "D": "224 nt == 8J12 sgRNA surrogate (spacer 205–224: match guide for guide/notpl; reversed for scr)",
            },
            "token_counts_first_model": rows[0]["token_counts"],
            "atom_counts_first_model": rows[0]["atom_counts"],
            "note": "AF3 output chain order A,B,C,D (not the input JSON order protein,RNA,DNA,DNA); "
                    "verified for all 15 models from CIF sequences and full_data token counts",
        },
        "input_checks": input_checks,
        "template_checks": template_checks,
        "ranges": summary["ranges"],
        "comparison": summary["comparison"],
        "comparison_notpl_vs_scr": summary["comparison_notpl_vs_scr"],
        "comparison_notpl_vs_guide": summary["comparison_notpl_vs_guide"],
        "rmsd_summary": summary["rmsd_summary"],
        "sha256": {
            "af3_15model_table.csv": sha(os.path.join(RES, "af3_15model_table.csv")),
            "af3_15model_table.json": sha(os.path.join(RES, "af3_15model_table.json")),
            "af3_summary.json": sha(os.path.join(RES, "af3_summary.json")),
            "per_residue_plddt.json": sha(os.path.join(RES, "per_residue_plddt.json")),
            "structure_rmsd.json": sha(os.path.join(RES, "structure_rmsd.json")),
        },
    }
    json.dump(verified, open(os.path.join(RES, "verified_numbers.json"), "w"), ensure_ascii=False)

    # console summary
    print("== template checks ==")
    for k, v in template_checks.items():
        print(" ", k, "dir_exists", v["template_dir_exists"], "hits",
              [(h["pdb_id"], h["description"], h["query_min"], h["query_max"],
                h["query_overlap_GiY_372_462"]) for h in v["hits"]],
              "ma_template_lines", v["ma_template_lines_per_model"])
    print("== ranges (guide | notpl | scr) ==")
    for f in ["iptm", "ptm", "pair_iptm_AB", "pair_iptm_AC", "pair_iptm_AD",
              "pae_min_A_to_B", "pae_min_A_to_C", "pae_min_A_to_D",
              "plddt_prot_ca", "plddt_giy_ca_372_462", "plddt_sgrna", "plddt_DNA",
              "R395_to_DNA", "E423_to_DNA", "min_395_423_DNA",
              "n_spacer_pair_B", "n_spacer_pair_C", "n_BC_pairs"]:
        print("  %-22s guide %s | notpl %s | scr %s" % (
            f, summary["ranges"]["guide"][f], summary["ranges"]["notpl"][f],
            summary["ranges"]["scr"][f]))
    for key in ("comparison", "comparison_notpl_vs_scr"):
        print("== %s ==" % key)
        for f in ["iptm", "ptm", "pair_iptm_AB", "pair_iptm_AC", "pair_iptm_AD",
                  "pae_min_A_to_D", "plddt_prot_ca", "plddt_giy_ca_372_462",
                  "plddt_sgrna", "plddt_DNA"]:
            v = summary[key][f]
            print("  %-22s a %.3f b %.3f delta %.3f sep=%s better=%s/5" % (
                f, v["a_mean"], v["b_mean"], v["delta_mean"], v["complete_separation"],
                v["n_a_better"]))
    print("== notpl vs guide (delta = notpl - guide) ==")
    for f in ["iptm", "ptm", "pair_iptm_AB", "pair_iptm_AC", "pair_iptm_AD",
              "pae_min_A_to_D", "plddt_prot_ca", "plddt_giy_ca_372_462",
              "plddt_sgrna", "plddt_DNA"]:
        v = summary["comparison_notpl_vs_guide"][f]
        print("  %-22s notpl %.3f guide %.3f delta %.3f" % (
            f, v["a_mean"], v["b_mean"], v["delta_mean"]))
    print("== rmsd ==")
    for k, v in summary["rmsd_summary"].items():
        print("  %-22s %s" % (k, v))
    print("wrote results/{af3_15model_table.json,.csv,af3_summary.json,verified_numbers.json,"
          "per_residue_plddt.json,structure_rmsd.json}")


if __name__ == "__main__":
    main()
