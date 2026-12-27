"""What the lettering part needs and the repository does not hold: it is fetched once, checked, and kept in a cache outside the project.

kanjivg   the strokes of kana and kanji, in writing order: KanjiVG (c) Ulrich Apel, Creative Commons Attribution-ShareAlike 3.0,
          http://kanjivg.tagaini.net - the service has to name it. Only number, order, direction and joints of the strokes are
          used; every edge comes from the customer's own picture.
reader    a small line reader for Latin letters, kana and kanji: PP-OCRv6 (small) as it comes with RapidOCR, Apache License 2.0.
          It cannot read Hangul.

python3 tools/lettering/data.py        fetches what is missing and says what is there
WOONG_OFFLINE=1                        never fetches: what is not there is done without"""
import os, sys, io, re, json, base64, hashlib, functools

CACHE = os.path.join(os.environ.get('XDG_CACHE_HOME', os.path.join(os.path.expanduser('~'), '.cache')), 'woong')
SOURCES = {
    'kanjivg': dict(file='kanjivg-5.0.0.json', url='https://registry.npmjs.org/@madcat/kanjivg/-/kanjivg-5.0.0.tgz', kind='sha512',
                    sum='FWSFVg2SRLjDp0z3zZNdlRO8Nldygm85udmRVs627EaWYF2V2e1YNMwtrgS62B/4Ll4OFrVVDtksHZAIbq6DgA=='),
    'reader': dict(file='PP-OCRv6_rec_small.onnx', url='https://files.pythonhosted.org/packages/95/6b/9867b4316ef83931a631470c9a79145a4f1206866085363b012b7bf58c75/rapidocr-3.10.1-py3-none-any.whl',
                   kind='sha256', sum='LuR5q4RKgCqv+yK43TrgW1pfcwlFeM/dUzwWv4Qxox0='),
}
MOST = 64 << 20         # nothing that is fetched here is larger

def _fetch(s):
    import urllib.request
    with urllib.request.urlopen(s['url'], timeout=60) as r: b = r.read(MOST + 1)
    if len(b) > MOST: raise ValueError('larger than expected')
    if base64.b64encode(hashlib.new(s['kind'], b).digest()).decode() != s['sum']: raise ValueError('not the file that was checked: its sum is another one')
    return b

def _strokes_of_package(b):
    """The npm package of KanjiVG -> json {character: [the path of every stroke]}"""
    import tarfile
    out = {}
    with tarfile.open(fileobj=io.BytesIO(b), mode='r:gz') as t:
        for m in t:
            g = re.fullmatch(r'package/dist/main/([0-9a-f]{5})\.svg', m.name)
            if g and m.isfile() and m.size < 200000: out[chr(int(g.group(1), 16))] = re.findall(r'<path id="[^"]*" d="([MmLlCcSsQqTtHhVvAaZz0-9eE ,.+-]+)"', t.extractfile(m).read().decode('utf8'))
    return json.dumps(out, ensure_ascii=False).encode('utf8')

def _model_of_wheel(b):
    import zipfile
    z = zipfile.ZipFile(io.BytesIO(b)); n = [i for i in z.infolist() if i.filename.endswith('/PP-OCRv6_rec_small.onnx')]
    if len(n) != 1 or n[0].file_size > MOST: raise ValueError('the model is not in the package')
    return z.read(n[0])

def path(name, fetch=True):
    """Where the file is, fetched if it is not there; None if it cannot be had"""
    s = SOURCES[name]; p = os.path.join(CACHE, s['file'])
    if os.path.exists(p): return p
    if not fetch or os.environ.get('WOONG_OFFLINE'): return None
    return _get(name)

@functools.lru_cache(None)              # (one try in a run)
def _get(name):
    s = SOURCES[name]; p = os.path.join(CACHE, s['file'])
    try: b = {'kanjivg': _strokes_of_package, 'reader': _model_of_wheel}[name](_fetch(s))
    except Exception as e: print(f'lettering: {name} could not be fetched ({type(e).__name__}: {str(e)[:120]}); done without', file=sys.stderr); return None
    os.makedirs(CACHE, exist_ok=True); tmp = f'{p}.{os.getpid()}'
    with open(tmp, 'wb') as f: f.write(b)
    os.replace(tmp, p); return p

if __name__ == '__main__':
    for k in SOURCES: q = path(k); print(k, 'not there' if q is None else f'{q} ({os.path.getsize(q) / 1e6:.1f} MB)')
