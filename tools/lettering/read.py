"""Reads a line of lettering that find.py has rolled out straight, and says how sure that is.

Latin letters, kana, kanji   PP-OCRv6 small (data.py); a second reader (Tesseract, if it is installed) on the same strip
Hangul                       a Korean reader if one was put in the cache by hand (korean_rec.onnx: korean_PP-OCRv5_mobile_rec, Apache-2.0, best, its host is refused here; or
                             korean_g2.onnx with its characters), and Tesseract. Both are weak on drawn letters (69 and 60 % of words), so what they say counts only as far as
                             the strokes of the characters explain the shapes
A reading is `sure` when two readers say the same and either the first one has no doubt or the strokes of its characters explain the shapes."""
import os, json, shutil, subprocess, functools, unicodedata, numpy as np, cv2
from . import data

HANGUL = lambda c: '가' <= c <= '힣'
KANA = lambda c: 0x3041 <= ord(c) <= 0x30FE
HAN = lambda c: 0x4E00 <= ord(c) <= 0x9FFF or c in '々〆'
def script(t): return 'hangul' if any(map(HANGUL, t)) else 'kana' if any(map(KANA, t)) else 'kanji' if any(map(HAN, t)) else 'latin'
def same(t): return ''.join(c for c in unicodedata.normalize('NFKC', t).upper() if c.isalnum())

class Line:
    """A line reader (CTC): a strip in, characters out; chars[0] stands for nothing"""
    def __init__(self, path, chars, h, ch):
        import onnxruntime as ort
        o = ort.SessionOptions(); o.intra_op_num_threads = 2; o.inter_op_num_threads = 1; o.log_severity_level = 3; self.s = ort.InferenceSession(path, o, providers=['CPUExecutionProvider']); self.h, self.ch, self.inp = h, ch, self.s.get_inputs()[0].name
        self.chars = chars if chars is not None else [''] + self.s.get_modelmeta().custom_metadata_map['character'].splitlines() + [' ']
    def read(self, st, least=320):
        """-> text, how sure (0..1), [(character, probability, place along the strip)]"""
        w = max(8, int(round(st.shape[1] * self.h / st.shape[0]))); im = cv2.resize(st, (w, self.h), interpolation=cv2.INTER_AREA if st.shape[0] > self.h else cv2.INTER_LINEAR).astype(np.float32) / 127.5 - 1; W = max(w, least); a = np.zeros((self.h, W), np.float32); a[:, :w] = im
        if self.ch == 1: a[:, w:] = im[:, -1:]
        p = self.s.run(None, {self.inp: a[None, None] if self.ch == 1 else np.repeat(a[None, None], 3, 1)})[0][0]; k = p.argmax(1); px = st.shape[1] * W / w / len(p); out = []; t = 0
        while t < len(k):
            e = t
            while e + 1 < len(k) and k[e + 1] == k[t]: e += 1
            if k[t]: c = self.chars[k[t]]; out.append((c, float(p[t:e + 1, k[t]].max()), (t + e + 1) / 2 * px)) if c.strip() else None
            t = e + 1
        return ''.join(c for c, _, _ in out), float(np.mean([q for _, q, _ in out])) if out else 0.0, out

@functools.lru_cache(None)
def first():
    """The reader for everything but Hangul | None"""
    p = data.path('reader')
    try: return Line(p, None, 48, 3) if p else None
    except Exception as e: print(f'lettering: the reader does not start ({type(e).__name__})'); return None
@functools.lru_cache(None)
def korean():
    """[a reader for Hangul]: what is in the cache (put there by hand), then Tesseract if it is installed"""
    out = []; q = os.path.join(data.CACHE, 'korean_rec.onnx'); p = os.path.join(data.CACHE, 'korean_g2.onnx'); c = p[:-5] + '.json'
    try:
        if os.path.exists(q): out.append(Line(q, None, 48, 3))
        elif os.path.exists(p) and os.path.exists(c): out.append(Line(p, [''] + list(json.load(open(c, encoding='utf8'))), 64, 1))
    except Exception as e: print(f'lettering: the Korean reader does not start ({type(e).__name__})')
    if 'kor' in languages(): out.append(Tess('kor'))
    return out
@functools.lru_cache(None)
def languages():
    if not shutil.which('tesseract'): return ()
    return tuple(subprocess.run(['tesseract', '--list-langs'], capture_output=True, text=True).stdout.split()[1:])
def tesseract(st, lang):
    if lang not in languages(): return '', 0.0
    im = cv2.copyMakeBorder(st, 12, 12, 12, 12, cv2.BORDER_CONSTANT, value=255); r = subprocess.run(['tesseract', 'stdin', 'stdout', '-l', lang, '--psm', '7', '--dpi', '300', 'tsv'], input=cv2.imencode('.png', im)[1].tobytes(), capture_output=True, env=dict(os.environ, OMP_THREAD_LIMIT='1')).stdout.decode('utf8', 'replace')
    w = [l.split('\t') for l in r.splitlines()[1:]]; w = [(x[11], float(x[10])) for x in w if len(x) > 11 and x[11].strip() and float(x[10]) >= 0]; return ''.join(a for a, _ in w), float(np.mean([b for _, b in w])) / 100 if w else 0.0

class Tess:
    """Tesseract as a line reader: it says no places, so its characters are spread by their usual widths"""
    def __init__(self, lang): self.lang = lang
    def read(self, st, least=0): t, p = tesseract(st, self.lang); x = (np.arange(len(t)) + 0.5) / max(len(t), 1) * st.shape[1]; return t, p, [(c, p, float(v)) for c, v in zip(t, x)]

def second(st, text, sc):
    """What another reader makes of it, for the script the first one saw -> [text]"""
    return [tesseract(st, l)[0] for l in dict(latin=('eng',), kana=('jpn',), kanji=('jpn', 'chi_tra'), hangul=('kor',))[sc]]
