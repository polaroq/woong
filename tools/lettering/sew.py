"""A known character and its drawn shape -> the satin columns it is sewn with.

How a character is built - how many strokes, which stops at which, in which order they are sewn - is known from writing (kana,
kanji: KanjiVG; Hangul: hangul.py) or from letters punched by hand (Latin: letters.py). Every edge is the drawing's own: the
strokes are laid on the shape, bent until they explain its outline, and the outline itself becomes the rails.

columns(shape, ch, turn)    -> the columns in sewing order as satin objects of the engine, and how well it went"""
import math, unicodedata, functools, numpy as np, cv2
import rails as RL
from . import strokefit as SF, columns as CO, hangul as HG, kanji as KJ, latin as LA

SIZE = 160              # the shape is worked on upright and this many points high (or wide)

@functools.lru_cache(2048)
def _layouts(ch):
    if '가' <= ch <= '힣': return HG.layouts(ch)
    if ord(ch) < 128: return LA.layouts(ch) if ch in LA.LB.CHARS else []
    s = KJ.strokes(ch); return [s] if s else []
def layouts(ch):
    """The ways typefaces build this character: [[stroke]]; [] if it is not known"""
    ch = unicodedata.normalize('NFKC', ch); return _layouts(ch) if len(ch) == 1 else []
def known(ch): return bool(layouts(ch))

def upright(shape, turn=0.0, size=SIZE, pad=8):
    """The shape turned back by `turn` degrees (how far the letter leans clockwise in the picture) and brought to one size, its smooth outline kept. -> mask, back: points there -> points in the shape"""
    E = RL.Edge(shape)
    if not E.ok: return None, None, 1.0
    a = math.radians(turn); Q = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]); V = [c['p'] @ Q.T for c in E.curves]; X = np.vstack(V); lo, hi = X.min(0), X.max(0); f = size / max(float((hi - lo).max()), 1.0)
    W, H = (int(math.ceil(v)) + 2 * pad for v in (hi - lo) * f); im = np.zeros((H * 4, W * 4), np.uint8); cv2.fillPoly(im, [np.round((((v - lo) * f + pad) * 4 + 1.5) * 16).astype(np.int32) for v in V], 255, shift=4); m = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA) > 127
    return m, lambda p: ((np.asarray(p, float) - pad) / f + lo) @ Q, f

def thin(PL, PR, gap, tol):
    """Which of the pairs become nodes: one every `gap` px, and between them those without which a rail would be off by more than `tol`"""
    n = len(PL); c = (PL + PR) / 2; s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))]); k = max(1, int(round(s[-1] / gap))); keep = {0, n - 1} | {int(np.abs(s - v).argmin()) for v in np.linspace(0, s[-1], k + 1)}; X = np.hstack([PL, PR]); b = sorted(keep); todo = [(p, q) for p, q in zip(b[:-1], b[1:]) if q - p >= 2]
    while todo:
        p, q = todo.pop(); u = X[q] - X[p]; d = X[p + 1:q] - X[p]; dev = 0
        for r in (slice(0, 2), slice(2, 4)):                         # each rail by itself: the way from node to node is straight
            v = u[r]; L2 = float(v @ v); t = np.clip((d[:, r] @ v) / L2, 0, 1) if L2 > 1e-9 else np.zeros(len(d)); dev = np.maximum(dev, np.hypot(*(d[:, r] - t[:, None] * v).T))
        j = int(np.argmax(dev))
        if dev[j] > tol:
            j += p + 1; keep.add(j)
            if j - p >= 2: todo.append((p, j))
            if q - j >= 2: todo.append((j, q))
    return sorted(keep)

def onto(E, P, far):
    """The points of a rail that lie on the edge of the letter as it was worked on (one size for all letters) brought onto the edge as it is drawn, which on a large letter is a little
    finer: every one to the nearest place of it, if that is nearer than `far` and runs the same way"""
    if far < 1.2 or len(P) < 3: return P
    d, _, _, q, D, _ = E.near(P); t = P[np.minimum(np.arange(len(P)) + 1, len(P) - 1)] - P[np.maximum(np.arange(len(P)) - 1, 0)]; t = t / np.maximum(np.hypot(*t.T), 1e-9)[:, None]; ok = (d < far) & (np.abs((t * D).sum(1)) > 0.7); Q = P.copy(); Q[ok] = q[ok]
    st = np.hypot(*(Q[1:] - Q[:-1]).T); back = ((Q[1:] - Q[:-1]) * (P[1:] - P[:-1])).sum(1) < 0      # never backwards
    if back.any(): z = np.concatenate([[False], back]) | np.concatenate([back, [False]]); Q[z] = P[z]
    return Q

def widen(PL, PR, least):
    """A stroke drawn thinner than thread can show it is given that width; its tips stay as they are drawn"""
    w = np.hypot(*(PL - PR).T); m = float(np.median(w))
    if m >= least or m < 1e-6: return PL, PR
    c = (PL + PR) / 2; k = least / m; return c + (PL - c) * k, c + (PR - c) * k

def lay(E, v, make, most=0.03, less=0.08):
    """The strokes of a character laid on the drawing, and the columns built from them (make(fit) -> columns, share left bare, share beside it). A fit may explain the drawing well and still be wrong
    inside it - a middle line that takes a short cut through a bold S: then stitches lie along the stroke (columns.lying; in 19 of 20 hand-punched letters less than 0.04 of the stitching does). If more
    than `most` does, the other ways the letter was laid out are built too, and the one is taken that is sewn best - nothing bare, nothing beside it, nothing along a stroke, no stroke running on inside
    another one - among those that explain the drawing nearly as well (`less` worse at most) -> (overlap, columns, bare, spill, lying)"""
    s, F, _ = SF.best_fit(E, v); c, b, p = make(F); best = (s, c, b, p, CO.lying(E, c))
    if best[4] <= most: return best
    worth = lambda t: 3 * t[2] + t[3] + 0.5 * t[4] + 0.5 * max(CO.doubled(E, t[1]) - 0.04, 0.0) + 0.5 * max(s - t[0], 0.0); low = worth(best)
    for s2, F2 in SF.others(E, F, less):
        c, b, p = make(F2); t = (s2, c, b, p, CO.lying(E, c)); k = worth(t)
        if k < low - 0.005: best, low = t, k
        if low <= 0.5 * most: break
    return best

def worth(shape, objs, ppm):
    """How badly a letter is sewn by these columns, however they were found: three times the share left bare, the share beside it, half of the share of the stitching that lies along a stroke, half of what is covered twice"""
    if not objs: return 9.0
    E = RL.Edge(shape); c = [dict(PL=np.asarray(o['L'], float), PR=np.asarray(o['R'], float), closed=bool(o.get('ring'))) for o in objs]; b, p, _ = CO.measure(E, c, 0.17 * ppm); return 3 * b + p + 0.5 * CO.lying(E, c) + 0.5 * max(CO.doubled(E, c) - 0.04, 0.0)

def columns(shape, ch, turn=0.0, ppm=10.0, least=0.6, short=0.17, depth=0.3, oblique=0.6, lap=0.4, tol=0.035, good=0.8, clean=0.03, show=0.5, hole=0.3):
    """shape: bool mask of one letter (all its pieces), ch: which character it is, turn: how far it leans clockwise (degrees). Lengths in mm:
    least: a satin is never made narrower; short: a free end stops so far before the drawn end; depth, oblique: how far a stroke runs in under the one
    it stops at (oblique: where they meet at a slant); lap: a ring sews on over its beginning; tol: how far a rail may be off the outline. show: the share of a stroke that is to be seen; hole: mm2 of the letter left bare in one place that are too much.
    -> (objects | None, info): objects are satin columns in sewing order, each a dict like the ones strokes.py makes; None if the strokes of that
    character do not explain this shape (then it is sewn like any other shape)"""
    v = layouts(ch); info = dict(ch=ch, turn=round(float(turn), 1))
    if not v: return None, dict(info, why='no strokes are known for it')
    m, back, f = upright(shape, turn)
    if m is None: return None, dict(info, why='nothing there')
    E = RL.Edge(m); q = f * ppm
    def make(F): c, _ = CO.build(E, F, lo=least / 2 * q, short=short * q, depth=depth * q, oblique=oblique * q, show=show, hole=max(hole * q * q, 6.0)); return (c, *CO.measure(E, c, short * q)[:2])
    s, cols, bare, spill, lying = lay(E, v, make); info.update(fit=round(float(s), 3), bare=round(bare, 4), spill=round(spill, 4), lying=round(lying, 3), strokes=len(cols))
    if s < good and bare + spill > clean / 3 or bare + spill > clean: return None, dict(info, why=f'its strokes do not explain the shape (fit {s:.2f}, {bare:.1%} bare, {spill:.1%} beside it)')
    out = []; E0 = RL.Edge(shape) if f < 0.85 else None
    for n, c in enumerate(cols):
        PL, PR = back(c['PL']), back(c['PR'])
        if E0 is not None: PL, PR = onto(E0, PL, 1.6 / f), onto(E0, PR, 1.6 / f)
        PL, PR = widen(PL, PR, least * ppm); C = (PL + PR) / 2; L = float(np.hypot(*np.diff(C, axis=0).T).sum()); w = float(np.median(np.hypot(*(PL - PR).T))); poly = np.vstack([PL, PR[::-1]]).round().astype(np.int32)
        if c['closed'] and L > 0: k = 1 + int(np.searchsorted(np.cumsum(np.hypot(*np.diff(C, axis=0).T)), lap * ppm)); PL, PR, C = (np.vstack([x, x[1:k + 1]]) for x in (PL, PR, C))
        i = thin(PL, PR, 0.8 * ppm, tol * ppm); PL, PR, C = PL[i], PR[i], C[i]
        out.append(dict(kind='satin', c=C, L=PL, R=PR, width=w / ppm, length=L / ppm, chain=int(c['stroke']), poly=poly, ends=['ring' if e == 'ring' else 'free' if e == 'free' else 'stop' for e in c['ends']], piece=n, ring=bool(c['closed']), deps={n - 1} if n else set(), letter=ch))
    return out, info
