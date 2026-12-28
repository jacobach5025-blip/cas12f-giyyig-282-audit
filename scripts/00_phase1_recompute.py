#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:45 KST
"""00_phase1_recompute.py — Claude Conjecture #282 (Cas12f–GIY-YIG fusion)
Phase 1 공개 기록 재검증의 핵심 수치를 원자료에서 다시 계산한다 (로컬 전용).

원자료 (기본 ../../research/cas12f-giyyig-282, --research-root 로 변경):
  data/Table_S1.tsv                 — Altae-Tran 2023 Science Table S1 (127,994 대표서열)
  results/cand_seq.txt              — 대표 융합 526 aa (Table S1 행에서 재확인)
  data/uniprot_A0A2U3D0N8.json      — AsCas12f1 (422 aa, 촉매 D225/E324/D401, Zn C372/C375/C391/C394)
  data/uniprot_A0A6N7XIU3.json      — homolog (214 aa, R152/E177)
  data/PF10544.hmm, PF01541.hmm, PF07282.hmm
  data/AF-A0A6N7XIU3-F1-model_v6.cif — AFDB v6 모델 (템플릿 기록; GIY-YIG 템플릿 1YD6/4XLG)
  data/rcsb_8J12_entity_{2,3,4}.json — 8J12 sgRNA(224 nt)·DNA 두 가닥(38 nt) 서열
  data/page-282-v2.live.json, site-index.live.json, results/novelty_ledger.json

출력: results/phase1_summary.json
의존: numpy, biopython (PairwiseAligner/BLOSUM45), pyhmmer.
"""
import argparse
import hashlib
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
os.makedirs(RES, exist_ok=True)

UPDATE_TS = "2026-12-28 11:45 KST"


def read_fasta_seq(path):
    return "".join(l.strip() for l in open(path) if not l.startswith(">"))


def blosum45_local(ref, query):
    from Bio.Align import PairwiseAligner, substitution_matrices
    al = PairwiseAligner()
    al.mode = "local"
    al.substitution_matrix = substitution_matrices.load("BLOSUM45")
    al.open_gap_score = -11
    al.extend_gap_score = -1
    a = al.align(ref, query)[0]
    ix = a.indices
    mapping = {}
    for k in range(ix.shape[1]):
        i, j = ix[0, k], ix[1, k]
        if i >= 0 and j >= 0:
            mapping[i + 1] = j + 1
    ident = int(sum(1 for x, y in zip(*a) if x == y and x != "-"))
    aligned = int(sum(int(e) - int(s) for s, e in a.aligned[0]))
    return dict(score=float(a.score), identities=ident, aligned_columns=aligned,
                identity_pct=round(100.0 * ident / aligned, 1) if aligned else None,
                mapping=mapping)


def hmm_domains(hmm_path, seqs, alphabet):
    import pyhmmer
    with pyhmmer.plan7.HMMFile(hmm_path) as fh:
        hmm = next(fh)
    dseqs = [pyhmmer.easel.TextSequence(name=n.encode(), sequence=s).digitize(alphabet)
             for n, s in seqs]
    block = pyhmmer.easel.DigitalSequenceBlock(alphabet, dseqs)
    pipeline = pyhmmer.plan7.Pipeline(alphabet)
    hits = pipeline.search_hmm(hmm, block)
    out = []
    for h in hits:
        doms = []
        for d in h.domains:
            doms.append(dict(i_evalue=float(d.i_evalue), score=float(d.score),
                             env_from=int(d.env_from), env_to=int(d.env_to),
                             ali_from=int(d.alignment.target_from),
                             ali_to=int(d.alignment.target_to)))
        out.append(dict(name=h.name.decode() if isinstance(h.name, bytes) else str(h.name),
                        score=float(h.score), evalue=float(h.evalue), domains=doms))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--research-root",
                    default=os.path.join(os.path.dirname(os.path.dirname(PKG)),
                                         "research", "cas12f-giyyig-282"))
    args = ap.parse_args()
    R = os.path.abspath(args.research_root)
    D = os.path.join(R, "data")
    out = {"update": UPDATE_TS, "research_root": R}

    # ---------- conjecture metadata ----------
    page = json.load(open(os.path.join(D, "page-282-v2.live.json")))
    idx = json.load(open(os.path.join(D, "site-index.live.json")))
    row282 = [r for r in idx["conjectures"] if r["id"] == "282"][0]
    labels = [b.get("label") for b in page["body"]["blocks"]]
    from collections import Counter
    out["conjecture_282"] = dict(
        url="https://conjectures.claude.com/genome-gazing/282",
        title=page["body"]["title"], version=page["version"], status=page["status"],
        released_at=page["released_at"], content_sha256=page["content_sha256"],
        block_labels=dict(Counter(labels)),
        index_revision=idx["revision"], index_total=len(idx["conjectures"]),
        index_row_282={k: row282.get(k) for k in
                       ["id", "current_version", "first_version", "status", "section",
                        "first_released_at", "status_changed_at", "is_work_active"]},
    )

    # ---------- representative fusion from Table S1 ----------
    cand = open(os.path.join(R, "results", "cand_seq.txt")).read().strip()
    c30_id = "IMG_3300015360&&0163144_10299037&&10_1591_-1"
    tsv_row = None
    hdr = None
    n_total = 0
    sim_rows = []
    with open(os.path.join(D, "Table_S1.tsv")) as f:
        hdr = f.readline().rstrip("\n").split("\t")
        si = hdr.index("aa_seq")
        ci = hdr.index("c30_id")
        for line in f:
            parts = line.rstrip("\n").split("\t")
            n_total += 1
            s = parts[si]
            if len(s) >= 430 and s[394] == "R" and s[422] == "E":
                sim_rows.append((parts[ci], s))
            if parts[ci] == c30_id:
                tsv_row = {hdr[k]: parts[k] for k in range(len(hdr))}
    assert tsv_row is not None
    assert tsv_row["aa_seq"] == cand and len(cand) == 526
    assert cand[394] == "R" and cand[422] == "E"

    # HMM scan of the 47 R395/E423-bearing sequences for PF10544
    import pyhmmer
    alp = pyhmmer.easel.Alphabet.amino()
    pf10544_sim = hmm_domains(os.path.join(D, "PF10544.hmm"), sim_rows, alp)
    pf10544_sim_hit_ids = [h["name"] for h in pf10544_sim]
    cand_pf10544_hits = [h for h in pf10544_sim if h["name"] == c30_id]
    assert len(pf10544_sim_hit_ids) == 1 and pf10544_sim_hit_ids[0] == c30_id
    cand_domains = [d for d in cand_pf10544_hits[0]["domains"] if d["i_evalue"] < 1e-3]
    cand_dom = max(cand_domains, key=lambda d: d["score"])
    assert (cand_dom["env_from"], cand_dom["env_to"]) == (372, 462)

    out["representative_fusion"] = dict(
        source="Altae-Tran et al. 2023 Science Table S1 (PMC10910872; NIHMS1969090-supplement-Table_S1.tsv)",
        c30_id=c30_id, length_aa=len(cand),
        sha256=hashlib.sha256(cand.encode()).hexdigest(),
        R395=cand[394] == "R", E423=cand[422] == "E",
        table_s1_n_rows=n_total,
        rows_with_R395_E423_ge430=len(sim_rows),
        pf10544_positive_among_47=[h["name"] for h in pf10544_sim],
        pf10544_domain_on_candidate=cand_dom,
        table_s1_row={k: tsv_row[k] for k in
                      ["N_cr", "N_cr_search", "N", "N_eff", "N_eff_search",
                       "weighted_icity", "weighted_icity_search"]},
    )

    # ---------- HMM scans on candidate ----------
    scans = {}
    for name in ("PF10544", "PF01541", "PF07282"):
        hits = hmm_domains(os.path.join(D, name + ".hmm"), [("cand", cand)], alp)
        scans[name] = hits
    out["hmm_scans_candidate"] = scans
    assert scans["PF01541"] == [] and scans["PF07282"] == []

    # ---------- BLOSUM45 local alignments & catalytic mapping ----------
    asf = json.load(open(os.path.join(D, "uniprot_A0A2U3D0N8.json")))["sequence"]["value"]
    hom = json.load(open(os.path.join(D, "uniprot_A0A6N7XIU3.json")))["sequence"]["value"]
    a_asf = blosum45_local(asf, cand)
    a_hom = blosum45_local(hom, cand)
    assert a_asf["score"] == 218.0 and a_asf["identities"] == 85
    assert a_hom["score"] == 106.0 and a_hom["identities"] == 50

    def mp(align, pos):
        c = align["mapping"].get(pos)
        return dict(ref_pos=pos, cand_pos=c, ref_aa=asf[pos - 1] if align is a_asf else hom[pos - 1],
                    cand_aa=(cand[c - 1] if c else None))

    out["alignments_BLOSUM45_local"] = dict(
        params=dict(mode="local", matrix="BLOSUM45", open_gap="-11", extend_gap="-1"),
        cand_vs_AsCas12f1={k: v for k, v in a_asf.items() if k != "mapping"},
        cand_vs_homolog={k: (v if k != "mapping" else None) for k, v in a_hom.items() if k != "mapping"},
        cand_vs_homolog_coverage_of_fusion_pct=round(100.0 * a_hom["aligned_columns"] / len(cand), 1),
        catalytic_map_AsCas12f1={
            "D225_RuvC-I": mp(a_asf, 225), "E324_RuvC-II": mp(a_asf, 324),
            "D401_RuvC-III": mp(a_asf, 401), "R383": mp(a_asf, 383),
            "C372_Zn": mp(a_asf, 372), "C375_Zn": mp(a_asf, 375),
            "C391_Zn": mp(a_asf, 391), "C394_Zn": mp(a_asf, 394),
            "D364_non_catalytic": mp(a_asf, 364),
        },
        homolog_active_site={"R152": mp(a_hom, 152), "E177": mp(a_hom, 177)},
    )
    assert a_asf["mapping"].get(225) == 233 and cand[232] == "S"
    assert 324 not in a_asf["mapping"] and 401 not in a_asf["mapping"]
    assert a_asf["mapping"].get(372) == 368
    assert all(a_asf["mapping"].get(p) is None for p in (375, 391, 394))
    assert a_hom["mapping"].get(152) == 395 and a_hom["mapping"].get(177) == 423
    assert a_asf["mapping"].get(364) == 360 and cand[359] == "T"

    # ---------- UniProt / AFDB homolog ----------
    up = json.load(open(os.path.join(D, "uniprot_A0A6N7XIU3.json")))
    afdb = json.load(open(os.path.join(D, "afdb_A0A6N7XIU3.json")))[0]
    cif = open(os.path.join(D, "AF-A0A6N7XIU3-F1-model_v6.cif")).read().splitlines()
    # templates from _ma_template_ref_db_details loop
    tpl = []
    i0 = None
    for i, l in enumerate(cif):
        if l.strip() == "_ma_template_ref_db_details.db_accession_code":
            i0 = i
    if i0 is not None:
        j = i0 + 1
        while j < len(cif) and cif[j].startswith("_"):
            j += 1
        for l in cif[j:]:
            if l.startswith("#"):
                break
            f = l.split()
            if f:
                tpl.append(f[0])
    # CA mean pLDDT from CIF B_iso
    ca_b = []
    for l in cif:
        if l.startswith("ATOM") and l.split()[2] == "CA":
            f = l.split()
            ca_b.append(float(f[14]) if len(f) > 14 else None)
    out["homolog_A0A6N7XIU3"] = dict(
        uniprot_entry_type=up.get("entryType"), length=len(hom),
        protein_name=up.get("proteinDescription", {}).get("recommendedName", {}).get(
            "fullName", {}).get("value") if isinstance(up.get("proteinDescription"), dict) else None,
        afdb_entry=afdb.get("entryId"), afdb_latest_version=afdb.get("latestVersion"),
        afdb_global_plddt=afdb.get("globalMetricValue"),
        afdb_fraction_plddt_very_high=afdb.get("fractionPlddtVeryHigh"),
        afdb_templates=tpl,
        afdb_ca_plddt_mean=(round(float(np.mean([x for x in ca_b if x is not None])), 2)
                            if any(x is not None for x in ca_b) else None),
        note="1YD6 = UvrC GIY-YIG domain; 4XLG = Slx1 GIY-YIG nuclease; "
             "1YWL / 1ZG2 = small proteins (NMR). Template-circular for the GIY-YIG fold.",
    )
    assert set(tpl) == {"1YWL", "1YD6", "1ZG2", "4XLG"}, tpl

    # ---------- 8J12 reference (surrogate sgRNA) and PAM-strand polarity ----------
    e2 = json.load(open(os.path.join(D, "rcsb_8J12_entity_2.json")))["entity_poly"]["pdbx_seq_one_letter_code_can"]
    e3 = json.load(open(os.path.join(D, "rcsb_8J12_entity_3.json")))["entity_poly"]["pdbx_seq_one_letter_code_can"]
    e4 = json.load(open(os.path.join(D, "rcsb_8J12_entity_4.json")))["entity_poly"]["pdbx_seq_one_letter_code_can"]
    e2 = "".join(e2.split())
    e3 = "".join(e3.split())
    e4 = "".join(e4.split())
    assert len(e4) == 224 and e4[-20:] == "GGAAAUUAGGUGCGCUUGGC"
    spacer_dna = e4[-20:].replace("U", "T")

    def rc(s, rna=False):
        m = str.maketrans("ACGTU", "TGCAA")
        return s.translate(m)[::-1]

    # locate spacer in 8J12 DNA entities
    pos_e3 = e3.find(spacer_dna[:18])
    rc_sp = rc(spacer_dna)
    # align rc_sp to e2 (spacer's 5' 3 nt lack complement in 8J12 DNA; 17-nt complement found)
    off_e2 = e2.find(rc_sp[3:])
    out["reference_8J12"] = dict(
        entity2_DNA_len=len(e2), entity3_DNA_len=len(e3), entity4_RNA_len=len(e4),
        entity2_sequence=e2, entity3_sequence=e3,
        spacer=spacer_dna,
        entity3_spacer18_pos_0based=pos_e3,
        entity3_spacer19_match=sum(1 for k in range(19) if e3[pos_e3 + k] == spacer_dna[k]),
        entity3_upstream_pam_3nt=e3[pos_e3 - 3:pos_e3] if pos_e3 >= 3 else None,
        entity2_rc_spacer17_pos_0based=off_e2,
        entity2_rc_spacer17_match=sum(1 for k in range(17) if e2[off_e2 + k] == rc_sp[3 + k]),
        note="8J12: the TTN-like PAM (TTA) sits 5' of the spacer-identical protospacer on entity 3 "
             "(displaced non-target strand); the sgRNA spacer pairs with the complementary entity 2. "
             "In the AF3 input design, TTA was placed 5' of the reverse-complement protospacer on "
             "chain B (the spacer-complementary strand), i.e. the PAM-protospacer strand polarity "
             "is reversed relative to 8J12.",
    )

    # ---------- AF3 template check (from guide job) ----------
    tdir = os.path.join(R, "af3_repfusion_guide_TTNdsDNA", "templates")
    q2h = [f for f in os.listdir(tdir) if f.endswith("query_to_hit.json")][0]
    af3_tpl = []
    for h in json.load(open(os.path.join(tdir, q2h))):
        head = [l for l in open(os.path.join(tdir, h["name"])) if l.startswith("data_")][0]
        desc = [l for l in open(os.path.join(tdir, h["name"]))
                if l.startswith("_entity.pdbx_description")][0].split(None, 1)[1].strip().strip('"')
        q = h["queryIndices"]
        af3_tpl.append(dict(pdb_id=head.strip()[5:].upper(), description=desc,
                            query_min=min(q), query_max=max(q),
                            overlap_372_462=sum(1 for x in q if 372 <= x <= 462)))
    out["af3_templates_guide_job"] = af3_tpl
    assert {t["pdb_id"] for t in af3_tpl} == {"7L48", "7C7L", "5IVA", "2N8X"}

    # ---------- novelty ledger ----------
    ledger = json.load(open(os.path.join(R, "results", "novelty_ledger.json")))
    out["novelty"] = dict(generated=ledger.get("generated"), verdict=ledger.get("verdict"),
                          summary=ledger.get("summary"))

    def _np_default(o):
        if isinstance(o, np.integer):
            return int(o)
        if isinstance(o, np.floating):
            return float(o)
        return str(o)

    json.dump(out, open(os.path.join(RES, "phase1_summary.json"), "w"),
              ensure_ascii=False, indent=1, default=_np_default)
    print(json.dumps({k: out[k] for k in ["representative_fusion", "alignments_BLOSUM45_local",
                                          "hmm_scans_candidate", "reference_8J12",
                                          "af3_templates_guide_job", "homolog_A0A6N7XIU3"]},
                     ensure_ascii=False, indent=1, default=_np_default)[:4200])
    print("wrote results/phase1_summary.json")


if __name__ == "__main__":
    main()
