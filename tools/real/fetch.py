# Downloads every public record in data/real/sources.json into the repo and writes data/real/manifest.json
# (source link, download time, size, SHA-256), so anyone can confirm the files are the same public documents.
# Runs on GitHub's machines (.github/workflows/real-fetch.yml). python3 tools/real/fetch.py
import json, hashlib, os, sys, time, urllib.request
SET = sys.argv[1] if len(sys.argv) > 1 else '1'   # '1' = Demo 4 set, '2' = Demo 5 set
SRC, MAN = ('data/real/sources.json', 'data/real/manifest.json') if SET == '1' else ('data/real/sources_set%s.json' % SET, 'data/real/manifest_set%s.json' % SET)
S = json.load(open(SRC))['sources']
man = []
for s in S:
    os.makedirs(os.path.dirname(s['file']), exist_ok=True)
    rec = dict(s)
    try:
        if not os.path.exists(s['file']):
            req = urllib.request.Request(s['url'], headers={'User-Agent': 'Mozilla/5.0 (research; UW INFO 492 Team 6)'})
            with urllib.request.urlopen(req, timeout=120) as r: body = r.read()
            if s['file'].endswith('.html'):
                # Keep only the page's visible content: scripts, styles and anything key-like embedded by the site are dropped.
                import re as _re
                h = body.decode('utf-8', 'replace')
                h = _re.sub(r'(?is)<(script|style|noscript|iframe)\b.*?</\1>', '', h)
                h = _re.sub(r'(?i)\b(AIza[0-9A-Za-z_\-]{20,}|[A-Za-z0-9_\-]{32,})\b', '[removed]', h)
                body = h.encode('utf-8')
            with open(s['file'], 'wb') as f: f.write(body)
            time.sleep(1)
        b = open(s['file'], 'rb').read()
        if not s['file'].endswith('.html') and not b.startswith(b'%PDF'): raise ValueError('not a PDF (got %r)' % b[:20])   # project pages that list RFI answers are saved as HTML
        rec.update(ok=True, bytes=len(b), sha256=hashlib.sha256(b).hexdigest(), downloaded=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    except Exception as e:
        if os.path.exists(s['file']) and not s['file'].endswith('.html') and not open(s['file'], 'rb').read(4) == b'%PDF': os.remove(s['file'])
        rec.update(ok=False, error=str(e)[:200])
    man.append(rec); print(('ok  ' if rec['ok'] else 'FAIL'), s['project'], os.path.basename(s['file']), rec.get('bytes', rec.get('error')))
json.dump({'downloaded_by': 'tools/real/fetch.py', 'files': man}, open(MAN, 'w'), indent=1)
print('%d of %d downloaded' % (sum(m['ok'] for m in man), len(man)))
