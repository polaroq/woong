"""Latin letters as strokes: the middle lines of the columns of hand-punched fonts, in the order most of them sew (letters.py). Only the way a letter is built is taken over."""
import functools, numpy as np
import letters as LB

def _mid(c, k=33):
    m = (np.asarray(c['a']) + np.asarray(c['b'])) / 2; m = LB._even(m, k); return m

def _simple(p, tol=0.012):
    """Fewer points: those without which the line would be off by more than tol; corners stay corners"""
    import cv2
    return cv2.approxPolyDP((np.asarray(p) * 4096).astype(np.int32)[:, None], tol * 4096, False)[:, 0] / 4096.0

@functools.lru_cache(None)
def layouts(ch, most=4):
    """-> some ways the letter is laid out (one per hand-made letter), each a list of strokes dict(p | loop, part); the usual build first"""
    v = [LB.as_usual(g) for g in LB.library() if g['ch'] == ch and g['font'] not in LB.ODD and LB.is_usual(g)]
    if not v: v = [g for g in LB.library() if g['ch'] == ch]
    out = []; seen = []
    for g in v:
        st = []
        for c in g['cols']:
            m = _mid(c, 49)
            wd = float(np.median(np.hypot(*(np.asarray(c['a']) - np.asarray(c['b'])).T))); round_ = np.hypot(*(m[0] - m[-1])) < 1.1 * wd and LB._len(m) > 7 * wd      # (it ends where it began, under itself or under another stroke)
            if c['closed'] or round_ or (ch == '8' and len(g['cols']) == 1): st.append(dict(loop=m[:-1] if np.hypot(*(m[0] - m[-1])) < 0.6 * LB._len(m) / 48 else m))
            else: st.append(dict(p=_simple(m)))
        lay = np.vstack([LB._even(s.get('loop', s.get('p')), 12) for s in st])
        if any(len(q) == len(lay) and np.abs(q - lay).max() < 0.05 for q in seen): continue
        seen.append(lay); out.append(st)
    # the most different ones first: the middle one, then each time the one farthest from those taken
    if len(out) > most:
        n = len(out); D = np.array([[np.abs(a - b).mean() if len(a) == len(b) else 1.0 for b in seen] for a in seen]); take = [int(D.sum(1).argmin())]
        while len(take) < most: r = [i for i in range(n) if i not in take]; take.append(max(r, key=lambda i: D[i][take].min()))
        out = [out[i] for i in take]
    for st in out:
        for i, s in enumerate(st): s['part'] = 0
    return out
