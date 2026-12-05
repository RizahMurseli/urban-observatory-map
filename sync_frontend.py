"""Mirror only the checksummed, already-public browser build. No private repo access."""
import concurrent.futures
import hashlib
import json
from pathlib import Path, PurePosixPath
import time
import urllib.request

BASE = 'https://urban-observatory-global.onrender.com/education/'
OUT = Path('_site')

def download(path):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(BASE + path, timeout=120) as response:
                return response.read()
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)

def sync():
    manifest = json.loads(download('frontend-manifest.json'))
    assert manifest['version'] == 1 and manifest['processing'] == 'browser'
    rows = manifest['assets']
    assert 5 < len(rows) < 10000
    assert sum(r['bytes'] for r in rows) < 900_000_000
    allowed = {'.html', '.js', '.mjs', '.css', '.json', '.png', '.svg', '.woff2', '.txt'}
    seen = set()
    for row in rows:
        p = PurePosixPath(row['path'])
        assert not p.is_absolute() and all(x not in {'..', '.'} and not x.startswith('.') for x in p.parts)
        assert '\\' not in row['path'] and '?' not in row['path'] and '#' not in row['path']
        assert p.suffix in allowed and p.parts[0] not in {'server', 'scripts', 'dist', 'tests'}
        assert row['path'] not in seen
        seen.add(row['path'])
    assert {'index.html', 'app.js', 'source/app.js', 'LICENSE-EDUCATIONAL.txt', 'rights.html', 'licenses.html'} <= seen

    def fetch(row):
        data = download(row['path'])
        assert len(data) == row['bytes'], row['path']
        assert hashlib.sha256(data).hexdigest() == row['sha256'], row['path']
        target = OUT / row['path']
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(fetch, rows))
    assert download('frontend-manifest.json') == json.dumps(manifest, separators=(',', ':')).encode(), 'Release changed during sync; retry workflow'
    app = (OUT / 'app.js').read_text(encoding='utf8')
    assert app.startswith('/*! Urban Observatory')
    assert 'function sprawlEngine(' in app
    assert 'private-rpc' not in app and '/api/analysis' not in app
    assert 'sourceMappingURL=' not in app
    (OUT / '.nojekyll').touch()
    (OUT / 'frontend-manifest.json').write_text(json.dumps(manifest), encoding='utf8')
    print(f'Validated {len(rows)} public assets; educational analyses run locally in the browser.')

if __name__ == '__main__':
    sync()
