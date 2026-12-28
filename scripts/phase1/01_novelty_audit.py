#!/usr/bin/env python3
"""#282 선행 감사·중복 체크 — Zenodo/GitHub/Europe PMC/OpenAlex/Crossref 공개 API (로컬 전용, 읽기 전용)."""
import json, os, time, requests

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'data', 'novelty')
os.makedirs(DATA, exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (research audit; local-read-only)'}


def get(url, params=None, timeout=45, tries=3):
    for i in range(tries):
        try:
            r = requests.get(url, params=params, headers=UA, timeout=timeout)
            if r.status_code == 200:
                return r
            time.sleep(2)
        except Exception:
            time.sleep(2)
    return None


def save(name, obj):
    p = os.path.join(DATA, name)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    return p


def query_zenodo():
    configs = [
        ('zenodo_claude_conjectures', '"Claude Conjectures"'),
        ('zenodo_282', '"conjecture 282"'),
        ('zenodo_hash282', '"#282"'),
        ('zenodo_gg282', '"genome-gazing/282"'),
        ('zenodo_genomegazing282', '"conjectures.claude.com/genome-gazing/282"'),
        ('zenodo_cas12f_giyyig', '"Cas12f" AND "GIY-YIG"'),
        ('zenodo_giyyig_cas12', '"GIY-YIG" AND "Cas12"'),
        ('zenodo_A0A6N7XIU3', '"A0A6N7XIU3"'),
        ('zenodo_img3300015360', '"IMG_3300015360"'),
    ]
    out = {}
    for name, q in configs:
        r = get('https://zenodo.org/api/records', {'q': q, 'size': 100})
        if r is None:
            out[name] = {'query': q, 'error': 'request failed'}
            continue
        d = r.json()
        hits = d.get('hits', {}).get('hits', [])
        out[name] = {
            'query': q,
            'total': d.get('hits', {}).get('total'),
            'records': [{
                'id': h.get('id'), 'doi': h.get('doi'),
                'title': h.get('metadata', {}).get('title'),
                'created': h.get('created'),
                'description': (h.get('metadata', {}).get('description') or '')[:400],
                'url': h.get('links', {}).get('self_html') or h.get('links', {}).get('self'),
            } for h in hits[:30]],
        }
        print(name, out[name]['total'])
        time.sleep(0.4)
    save('zenodo_results.json', out)


def query_github():
    configs = [
        ('gh_cas12f_giyyig', 'Cas12f GIY-YIG'),
        ('gh_giyyig_cas12f_fusion', 'GIY-YIG Cas12f fusion'),
        ('gh_cas12f_giyyig_phage', 'Cas12f GIY-YIG phage'),
        ('gh_conjecture282', 'conjecture 282'),
        ('gh_claude_conj282', 'claude conjecture 282'),
        ('gh_gg282', 'genome-gazing 282'),
        ('gh_img3300015360', 'IMG_3300015360'),
        ('gh_A0A6N7XIU3', 'A0A6N7XIU3'),
    ]
    out = {}
    for name, q in configs:
        r = get('https://api.github.com/search/repositories', {'q': q, 'per_page': 20})
        if r is None:
            out[name] = {'query': q, 'error': 'request failed'}
            continue
        d = r.json()
        items = d.get('items', [])
        out[name] = {
            'query': q, 'total_count': d.get('total_count'),
            'items': [{'full_name': x.get('full_name'), 'html_url': x.get('html_url'),
                       'description': x.get('description'), 'created_at': x.get('created_at'),
                       'updated_at': x.get('updated_at')} for x in items[:20]],
        }
        print(name, out[name]['total_count'])
        time.sleep(0.7)
    save('github_repo_results.json', out)

    out2 = {}
    for name, q in [('ghi_gg282', '"genome-gazing/282"'), ('ghi_conj282', '"conjecture 282"'),
                    ('ghi_cas12f_giyyig', '"Cas12f" "GIY-YIG"'), ('ghi_giyyig_cas12', '"GIY-YIG" Cas12f fusion')]:
        r = get('https://api.github.com/search/issues', {'q': q, 'per_page': 20})
        if r is None:
            out2[name] = {'query': q, 'error': 'request failed'}
            continue
        d = r.json()
        out2[name] = {'query': q, 'total_count': d.get('total_count'),
                      'items': [{'title': x.get('title'), 'html_url': x.get('html_url'),
                                 'created_at': x.get('created_at')} for x in d.get('items', [])[:20]]}
        print(name, out2[name]['total_count'])
        time.sleep(0.7)
    save('github_issue_results.json', out2)


def query_europepmc():
    configs = [
        ('epmc_claude_all', '"Claude Conjecture" OR "Claude Conjectures"'),
        ('epmc_claude_282', '"Claude Conjecture" AND 282'),
        ('epmc_282', '"conjecture 282"'),
        ('epmc_cas12f_giyyig', '"Cas12f" AND "GIY-YIG"'),
        ('epmc_giyyig_cas12_fusion', '"GIY-YIG" AND "Cas12" AND fusion'),
        ('epmc_cas12_fusion_giyyig', 'Cas12 fusion GIY-YIG nuclease'),
        ('epmc_A0A6N7XIU3', 'A0A6N7XIU3'),
        ('epmc_IMG_3300015360', 'IMG_3300015360'),
        ('epmc_cas12f_giyyig_ppr', '("Cas12f" AND "GIY-YIG") AND SRC:PPR'),
    ]
    out = {}
    for name, q in configs:
        r = get('https://www.ebi.ac.uk/europepmc/webservices/rest/search',
                {'query': q, 'format': 'json', 'pageSize': 50})
        if r is None:
            out[name] = {'query': q, 'error': 'request failed'}
            continue
        d = r.json()
        res = d.get('resultList', {}).get('result', [])
        out[name] = {'query': q, 'hitCount': d.get('hitCount'),
                     'results': [{'id': x.get('id'), 'source': x.get('source'), 'pmid': x.get('pmid'),
                                  'doi': x.get('doi'), 'title': x.get('title'),
                                  'journal': x.get('journalTitle'), 'pubYear': x.get('pubYear'),
                                  'authorString': x.get('authorString')} for x in res[:50]]}
        print(name, out[name]['hitCount'])
        time.sleep(0.3)
    save('europepmc_results.json', out)


def query_openalex():
    configs = [
        ('oa_claude_282', 'Claude Conjecture 282'),
        ('oa_cas12f_giyyig', 'Cas12f GIY-YIG fusion'),
        ('oa_giyyig_cas12', 'GIY-YIG nuclease Cas12'),
        ('oa_cas12f_giyyig_phage', 'Cas12f-like phage GIY-YIG'),
        ('oa_A0A6N7XIU3', 'A0A6N7XIU3'),
    ]
    out = {}
    for name, q in configs:
        r = get('https://api.openalex.org/works', {'search': q, 'per-page': 25})
        if r is None:
            out[name] = {'query': q, 'error': 'request failed'}
            continue
        d = r.json()
        res = d.get('results', [])
        out[name] = {'query': q, 'count': d.get('meta', {}).get('count'),
                     'results': [{'id': x.get('id'), 'doi': x.get('doi'), 'title': x.get('display_name'),
                                  'publication_year': x.get('publication_year'),
                                  'publication_date': x.get('publication_date')} for x in res]}
        print(name, out[name]['count'])
        time.sleep(0.3)
    save('openalex_results.json', out)


def query_crossref():
    configs = [
        ('cr_claude_282', 'Claude Conjecture 282'),
        ('cr_cas12f_giyyig', 'Cas12f GIY-YIG fusion nuclease'),
        ('cr_giyyig_cas12', 'GIY-YIG nuclease Cas12'),
        ('cr_cas12f_giyyig_phage', 'Cas12f-like phage GIY-YIG domain'),
        ('cr_A0A6N7XIU3', 'A0A6N7XIU3'),
    ]
    out = {}
    for name, q in configs:
        r = get('https://api.crossref.org/works', {'query.bibliographic': q, 'rows': 25})
        if r is None:
            out[name] = {'query': q, 'error': 'request failed'}
            continue
        d = r.json().get('message', {})
        res = d.get('items', [])
        out[name] = {'query': q, 'total_results': d.get('total-results'),
                     'items': [{'DOI': x.get('DOI'), 'title': x.get('title'),
                                'container-title': x.get('container-title'), 'issued': x.get('issued')} for x in res]}
        print(name, out[name]['total_results'])
        time.sleep(0.3)
    save('crossref_results.json', out)


if __name__ == '__main__':
    query_zenodo()
    query_github()
    query_europepmc()
    query_openalex()
    query_crossref()
    print('saved to', DATA)
