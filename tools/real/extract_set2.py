# Demo 5 (Set 2): real RFIs and official answers from 9 more public projects, plus each project's contract and spec
# documents split into citable pieces. Same rules as extract.py: nothing hand-edited, rerun to reproduce.
# Writes data/real/set2/rfis.json and data/real/set2/docs/<project>.json.
#   python3 tools/real/extract_set2.py            (needs pdftotext and pdfplumber)
import json, os, re, html, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from extract import clean, pieces

ROOT, OUT = 'data/real/pdf', 'data/real/set2'
BIDI = re.compile('[​‎‏‪-‮﻿]')

def text(path, layout=True):
    return BIDI.sub('', subprocess.run(['pdftotext'] + (['-layout'] if layout else []) + [path, '-'], capture_output=True, text=True).stdout)

def done(q, a):
    q, a = clean(q), clean(a)
    q = re.sub(r'^Q\.\s*', '', q); a = re.sub(r'^A\.\s*', '', a)
    a = re.sub(r'\s[a-z]$', '', a)   # a stray letter that spilled over from the question column
    a = re.split(r'\s(?:This addendum consists of|END OF ADDENDUM|Page \d+ of \d+)\b', a)[0].strip()
    return (q, a) if len(q) > 15 and a else None

# Maine 3637: "RFI n: question / Response: answer". The PDF drops each paragraph's first letter onto its own line.
def maine_rfi_response(path):
    t = text(path, layout=False)
    t = re.sub(r'\n[A-Z]\n', '\n', t)                       # the stray first letters
    t = re.sub(r'(^|\n)\s?FI (\d+):', r'\1RFI \2:', t)     # "RFI" whose R went missing
    out = []
    for m in re.finditer(r'RFI (\d+):(.*?)Response:(.*?)(?=\nRFI \d+:|\n\s*\n|\Z)', t, re.S):
        r = done(m.group(2), m.group(3))
        if r: out.append({'n': int(m.group(1)), 'question': r[0], 'answer': r[1]})
    return out

# Maine 3388: "Qn. question / An. answer"
def q_a_numbered(path):
    t = text(path, layout=False)
    out = []
    for m in re.finditer(r'(?:^|\n)Q(\d+)\.\s*(.*?)\nA\1\.\s*(.*?)(?=\nQ\d+\.|\Z)', t, re.S):
        r = done(m.group(2), m.group(3))
        if r: out.append({'n': int(m.group(1)), 'question': r[0], 'answer': r[1]})
    return out

# Maine 2442: a three-column table (number, question, response), read by column position.
def column_table(path):
    t = text(path)
    lines = t.replace('\f', '\n').split('\n')
    hdr = next((l for l in lines if 'Question' in l and 'Response' in l), None)
    if not hdr: return []
    qc, rc = hdr.index('Question'), hdr.index('Response')
    rows, cur = [], None
    for l in lines:
        m = re.match(r'^(\d{1,2})\s{3,}', l)
        if m: cur = {'n': int(m.group(1)), 'q': [], 'a': []}; rows.append(cur)
        if cur is None: continue
        if re.search(r'END OF ADDENDUM', l): cur = None; continue
        if re.search(r'Addendum No\.|Solutions\s{5,}', l): continue
        q, a = l[qc - 2:rc - 2] if len(l) > qc else '', l[rc - 2:] if len(l) > rc - 2 else ''
        cur['q'].append(q); cur['a'].append(a)
    out = []
    for r in rows:
        d = done(' '.join(r['q']), ' '.join(r['a']))
        if d: out.append({'n': r['n'], 'question': d[0], 'answer': d[1]})
    return out

# McHenry County College: "n. Pre-Bid RFI #n - question / A. RESPONSE: answer"
def mcc(path):
    t = text(path, layout=False)
    out = []
    for m in re.finditer(r'(?:^|\n)\s*\d+\.\s*Pre-Bid RFI #(\d+)\s*[-–]\s*(.*?)\n\s*A\.\s*(?:RESPONSE:)?\s*(.*?)(?=\n\s*\d+\.\s*Pre-Bid RFI #|\n\s*[A-Z][A-Z /&]{6,}\n|\Z)', t, re.S):
        r = done(m.group(2), m.group(3))
        if r: out.append({'n': int(m.group(1)), 'question': r[0], 'answer': r[1]})
    return out

# Illinois CDB project pages: each RFI is a question and its published answer in the page's FAQ list.
def cdb_page(path):
    h = open(path, encoding='utf-8').read()
    out, seen = [], set()
    for m in re.finditer(r'(?s)<span class="cmp-faq__section__qn[^"]*">(.*?)</span>\s*<div class="cmp-faq__section"[^>]*>\s*<p class="cmp-faq__section__ans">(.*?)</div>', h):
        q = html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1))); a = html.unescape(re.sub(r'<[^>]+>', ' ', m.group(2)))
        r = done(q, a)
        if not r or r[0] in seen: continue      # some pages repeat a question across update batches; keep the first
        seen.add(r[0]); out.append({'n': len(out) + 1, 'question': r[0], 'answer': r[1]})
    return out

P = [
 {'id': 'maine-3637-sebago-lake', 'name': 'Sebago Lake State Park Parking Lot, Boat Launch and Campground Upgrades (State of Maine BGS #3637)', 'owner': 'State of Maine, Bureau of General Services',
  'rfis': [('3637_Addendum_1_rev_DACF_SLSP_Parking.pdf', maine_rfi_response)], 'docs': ['3637_Project_Specifications_Sebago_Lake_Parking.pdf']},
 {'id': 'maine-3388-bangor-ang', 'name': 'Repair Exterior Building 518, Bangor Air National Guard (State of Maine BGS #3388)', 'owner': 'State of Maine, Bureau of General Services',
  'rfis': [('3388_Addendum_1_DVEM.pdf', q_a_numbered)], 'docs': ['3388_Project_Manual_DVEM.pdf']},
 {'id': 'maine-2442-fire-alarm', 'name': 'Fire Alarm Upgrades at 15 Columbia Street, Augusta (State of Maine BGS #2442)', 'owner': 'State of Maine, Bureau of General Services',
  'rfis': [('2442_Addendum2.pdf', column_table)], 'docs': ['2442_Specs_R1.pdf']},
 {'id': 'mcc-24032-health-science', 'name': '2024 Health Science Renovations (McHenry County College, DKA #24-032)', 'owner': 'McHenry County College',
  'rfis': [('2025.03.13---MCC-2024-Health-Science-Reno---ADDENDUM-3.pdf', mcc)], 'docs': ['2025.02.18---MCC-2024-Health-Science-Reno---IFB_SPEC.pdf']},
 {'id': 'mcc-24013-bp1', 'name': '2024 Renovations, Bid Package 1 (McHenry County College, DKA #24-013)', 'owner': 'McHenry County College',
  'rfis': [('2024.08.15---MCC-2024-Reno-BP1---ADDENDUM-2.pdf', mcc)], 'docs': ['2024.07.24---MCC-2024-Reno-BP1---IFB_SPECS.pdf']},
 {'id': 'cdb-stevenson-yard', 'name': 'Stevenson Yard Maintenance Facility (Illinois CDB #630-128-005), design-build', 'owner': 'Illinois Capital Development Board',
  'rfis': [('stevenson-maintenance-building.html', cdb_page)], 'docs': ['01-db-rfp-630-128-005.pdf', '10-01-11-01-sp-supplement-to-sd-db-3-2017.pdf']},
 {'id': 'cdb-illinois-beach', 'name': 'Illinois Beach State Park Shoreline Stabilization (Illinois CDB #102-311-099), design-build', 'owner': 'Illinois Capital Development Board',
  'rfis': [('illinois-beach-state-park-shoreline-stabilization.html', cdb_page)], 'docs': ['00-102-311-099-db-final-rfp.pdf', '10-01-11-01-sp-supplement-to-sd-db-3-2017.pdf']},
 {'id': 'cdb-elgin-power-plant', 'name': 'Replace Power Plant at Elgin Mental Health Center (Illinois CDB #321-055-138), design-build', 'owner': 'Illinois Capital Development Board',
  'rfis': [('replace-power-plant-at-elgin-mental-health-center.html', cdb_page)], 'docs': ['00-321-055-138-db-final-rfp.pdf', '10-01-11-01-sp-supplement-to-sd-db-3-2017.pdf']},
 {'id': 'cdb-niu-boilers', 'name': 'Campus Boiler Replacements, Northern Illinois University (Illinois CDB #822-010-127), design-build', 'owner': 'Illinois Capital Development Board',
  'rfis': [('niu-boiler-plant.html', cdb_page)], 'docs': ['01-db-revised-rfp-822-010-127.pdf', '10-01-11-01-sp-supplement-to-sd-db-3-2017.pdf']},
]
# Left out: Meddybemps Lake (Maine BGS #3894). Its addendum prints the answers but the questions are not in the PDF's text.

def grams(t, n=8):
    w = re.findall(r'[a-z0-9]+', t.lower()); return {' '.join(w[i:i + n]) for i in range(len(w) - n + 1)}

def main():
    os.makedirs(OUT + '/docs', exist_ok=True)
    allr, summary = [], []
    for p in P:
        d = os.path.join(ROOT, p['id'])
        got = []
        for f, fn in p['rfis']:
            for r in fn(os.path.join(d, f)):
                r.update(project=p['id'], source=f, id='%s:%s:%d' % (p['id'], re.sub(r'\W+', '-', f.rsplit('.', 1)[0])[:28], r['n']))
                got.append(r)
        docs = []
        for f in p['docs']: docs += pieces(f, text(os.path.join(d, f)))
        A = [(grams(r['answer']), grams(r['question'])) for r in got]
        def is_log(x):   # same leakage rule as Set 1
            g = grams(x['text']); hits = [k for k, (a, q) in enumerate(A) if a and g & a]
            return len(hits) >= 2 or any(g & A[k][1] for k in hits)
        before = len(docs); docs = [x for x in docs if not is_log(x)]
        json.dump({'project': p['id'], 'name': p['name'], 'owner': p['owner'], 'pieces': docs}, open('%s/docs/%s.json' % (OUT, p['id']), 'w'), indent=0)
        allr += got
        summary.append({'project': p['id'], 'name': p['name'], 'rfis': len(got), 'pieces': len(docs), 'pieces_dropped_for_leakage': before - len(docs)})
        print('%-28s %3d RFIs  %5d document pieces  (%d dropped as copies of the RFI log)' % (p['id'], len(got), len(docs), before - len(docs)))
    json.dump({'note': 'Set 2 (Demo 5): real RFIs and their official published answers, extracted by tools/real/extract_set2.py from the public records in data/real/pdf/ (sources and checksums: data/real/manifest_set2.json). Not edited by hand.',
               'projects': summary, 'rfis': allr}, open(OUT + '/rfis.json', 'w'), indent=1)
    print('total', len(allr))

if __name__ == '__main__':
    main()
