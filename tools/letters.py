"""Letters, built the way people build them by hand.

A puncher does not work out from the shape of an N how to cut it: he knows how an N is made - an upright, the diagonal, the
other upright. This module knows it from letters that were punched by hand: the satin fonts that come with 인스
(embroidery-fonts, every letter drawn as satin columns by a person, in the order they are sewn). It only takes over how the
letter is built: which strokes, in which order, where one ends at another. The edges come from the drawing.

library()        the hand-made letters: strokes in sewing order, their outline. Read once from the fonts of 인스 and kept in a
                 cache outside the project (the fonts have their own licences: nothing of them is stored here).
read(E, ink)     which letter a shape is, how it is turned, and its strokes as columns laid roughly on the shape (strokes.py
                 lays them onto its outline). None if it is like no letter.

How a letter is read
  1 every hand-made letter with the same number of openings is held against the shape in every direction it can stand
    (letters on an arc are turned), box on box; the most alike go on
  2 each of those is moved, stretched and slanted until its outline lies on the outline of the shape, then the two outlines
    are followed side by side, so that every point of the one knows its place on the other (corner to corner, notch to notch)
  3 of the letters that lie on it about equally well the way of building most of them share is taken, and of those the one
    that lies on it best."""
import os, re, math, json, pickle, hashlib
import numpy as np, cv2
from scipy.spatial import cKDTree

FONTS_DIR = os.environ.get('INK_FONTS', '/home/user/inkstitch/embroidery-fonts/src')
CACHE = os.path.join(os.environ.get('XDG_CACHE_HOME', os.path.join(os.path.expanduser('~'), '.cache')), 'woong')
# plain lettering drawn as satin columns by hand (no trace of the automatic router in most of their columns)
FONTS = ('Citizen_Body_small barstitch_bold barstitch_regular bluenesia_satin caesarus_SC_FI cyrillic dejavufont dinomouse72 geneva_rounded geneva_simple '
         'kalinux manga_impact marifenda medium_font milli_marif_bold small_font tt_directors tt_masters venezia').split()
CHARS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789&!?'
VERSION = 5

def _unit(v):
    n = float(np.hypot(*v)); return np.asarray(v, float) / n if n > 1e-9 else np.zeros(2)
def _len(p): return float(np.hypot(*np.diff(np.asarray(p, float), axis=0).T).sum()) if len(p) > 1 else 0.0
def _cum(p): return np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
def _even(p, k):
    p = np.asarray(p, float); s = _cum(p); t = np.linspace(0, s[-1], k); return np.stack([np.interp(t, s, p[:, 0]), np.interp(t, s, p[:, 1])], 1)
def _angle(a, b): return math.degrees(math.acos(max(-1.0, min(1.0, float(_unit(a) @ _unit(b))))))

# ------------------------------------------------------------------ the hand-made letters
def _svg_glyphs(path):
    """{letter: [satin column of an 인스 font: (rail, rail, rungs), points in mm]} in sewing order"""
    from lxml import etree
    from svgelements import Path, Matrix, Move, Close, Line
    SVG, LAB, IST = '{http://www.w3.org/2000/svg}', '{http://www.inkscape.org/namespaces/inkscape}label', '{http://inkstitch.org/namespace}'
    root = etree.parse(path, etree.XMLParser(huge_tree=True, resolve_entities=False, no_network=True, recover=True)).getroot(); out = {}
    def subs(d, M):
        res = []; cur = None
        for s in Path(d) * M:
            if isinstance(s, Move): cur = [(s.end.x, s.end.y)] if s.end is not None else []; res.append(cur); continue
            if s.end is None or cur is None: continue
            if isinstance(s, (Line, Close)): cur.append((s.end.x, s.end.y)); continue
            n = max(4, min(40, int(math.ceil(s.length(error=1e-2, min_depth=2) / 0.6)))); cur += [(q.x, q.y) for q in (s.point(t) for t in np.linspace(0, 1, n + 1)[1:])]
        return [np.array(v, float) * (25.4 / 96) for v in res if len(v) > 1]
    def walk(el, M, g):
        if not isinstance(el.tag, str): return
        t = el.get('transform'); M = Matrix(t) * M if t else M; lab = el.get(LAB) or ''
        if lab.startswith('GlyphLayer-'): g = lab[11:]
        if el.tag == SVG + 'path' and g and len(g) == 1 and g in CHARS and (el.get(IST + 'satin_column') or '').lower() in ('true', '1') and el.get('d'):
            v = [q for q in subs(el.get('d'), M) if _len(q) > 1e-3]
            if len(v) >= 2: out.setdefault(g, []).append(v)
        for c in el: walk(c, M, g)
    walk(root, Matrix(), None); return out

def _column(v):
    """The sub-paths of a satin column -> (a, b): its rails as paired points, the pairs following the rungs"""
    from shapely.geometry import LineString, Point
    ln = [LineString(q) for q in v]; n = len(v)
    if n == 2: ri = [0, 1]
    else:
        cnt = [sum(ln[i].intersects(ln[j]) for j in range(n) if j != i) for i in range(n)]; ri = [i for i in range(n) if cnt[i] == 1] if n == 3 else [i for i in range(n) if cnt[i] > 2]
        if len(ri) != 2: ri = sorted(sorted(range(n), key=lambda i: -ln[i].length)[:2])
    p, q = v[ri[0]], v[ri[1]]
    if np.hypot(*(p[0] - q[0])) + np.hypot(*(p[-1] - q[-1])) > np.hypot(*(p[0] - q[-1])) + np.hypot(*(p[-1] - q[0])): q = q[::-1]
    P, Q = LineString(p), LineString(q); xs, ys = [0.0], [0.0]; pr = []
    for i in range(n):
        if i in ri: continue
        a, b = ln[i].intersection(P), ln[i].intersection(Q)
        if a.is_empty or b.is_empty: continue
        pr.append((P.project(a.representative_point(), normalized=True), Q.project(b.representative_point(), normalized=True)))
    for f, g in sorted(pr):
        if xs[-1] + 1e-6 < f < 1 and ys[-1] + 1e-6 < g < 1: xs.append(f); ys.append(g)
    xs.append(1.0); ys.append(1.0); k = int(np.clip(math.ceil((P.length + Q.length) / 2 / 0.25), 12, 300)); f = np.linspace(0, 1, k); g = np.interp(f, xs, ys); at = lambda l, t: np.array([l.interpolate(x, normalized=True).coords[0] for x in t])
    return at(P, f), at(Q, g)

def _poly(a, b):
    from shapely.geometry import Polygon
    p = Polygon(np.vstack([a, b[::-1]])); return p if p.is_valid else p.buffer(0)

def _turn(a, b):
    """The sharpest turn of a column within its own width, degrees"""
    c = (a + b) / 2; L = _len(c); w = float(np.median(np.hypot(*(a - b).T))); n = max(4, int(L / max(w, 1e-6) * 6))
    if n > 400: n = 400
    q = _even(c, n + 1); d = np.diff(q, axis=0); an = np.degrees(np.unwrap(np.arctan2(d[:, 1], d[:, 0]))); k = max(1, int(round(w / (L / n)))); return max((abs(an[min(i + k, n - 1)] - an[i]) for i in range(n)), default=0.0)

def _clean(cols):
    """A letter as strokes: what was cut only for the way of the needle (one stroke in two pieces end to end, a bit of thread
    under another stroke) is put together or left out again."""
    from shapely.ops import unary_union
    cols = [dict(a=a, b=b, at=i, closed=bool(np.hypot(*(a[0] - a[-1])) < 0.3 and np.hypot(*(b[0] - b[-1])) < 0.3 and _len((a + b) / 2) > 3 * np.median(np.hypot(*(a - b).T)))) for i, (a, b) in enumerate(cols) if len(a) > 2]
    wid = lambda c: float(np.median(np.hypot(*(c['a'] - c['b']).T)))
    go = True
    while go:                                                        # end to end in one line: one stroke
        go = False
        for i in range(len(cols)):
            for j in range(len(cols)):
                if i == j or cols[i]['closed'] or cols[j]['closed']: continue
                p, q = cols[i], cols[j]
                for q_ in (q, dict(q, a=q['a'][::-1], b=q['b'][::-1])):
                    for fl in (False, True):
                        A, B = (q_['b'], q_['a']) if fl else (q_['a'], q_['b']); w = min(wid(p), wid(q)); g = max(np.hypot(*(p['a'][-1] - A[0])), np.hypot(*(p['b'][-1] - B[0])))
                        if g > 0.3 * w + 0.1: continue
                        cp, cq = (p['a'] + p['b']) / 2, (A + B) / 2; k1, k2 = (min(max(1, int(np.searchsorted(_cum(v), 0.35 * w))), len(v) - 1) for v in (cp[::-1], cq))      # (how each runs at the joint: a corner is a joint of two strokes)
                        if _angle(cp[-1] - cp[-1 - k1], cq[k2] - cq[0]) > 38: continue
                        cols[i] = dict(a=np.vstack([p['a'], A[1:]]), b=np.vstack([p['b'], B[1:]]), at=max(p['at'], q['at']), closed=False); del cols[j]; go = True; break
                    if go: break
                if go: break
            if go: break
    P = [_poly(c['a'], c['b']) for c in cols]; tot = unary_union(P).area; keep = []
    for i in sorted(range(len(cols)), key=lambda i: P[i].area):
        rest = [P[j] for j in range(len(cols)) if j != i and (j in keep or P[j].area > P[i].area or (P[j].area == P[i].area and j > i))]
        if rest and P[i].area < 0.3 * tot and P[i].intersection(unary_union(rest).buffer(0.05)).area > 0.8 * P[i].area: continue
        keep.append(i)
    return [cols[i] for i in sorted(keep, key=lambda i: cols[i]['at'])]

def _ends(cols):
    """Where every stroke of a hand-made letter ends: ('free',) at the edge of the letter | ('stop', [strokes]) at the edge of
    those strokes or under them | ('ring',). Where two strokes share a corner one of them runs through and the other stops at
    it: the one whose own square end that corner is (the upright of an N, not its diagonal); of two like that the longer one if it is
    clearly longer (the stem, not the arm), else the one that is sewn later (it lies on top: the right leg of a V)."""
    from shapely.geometry import Point
    from shapely.ops import unary_union
    from shapely.prepared import prep
    n = len(cols); P = [_poly(c['a'], c['b']) for c in cols]; U = prep(unary_union([p.buffer(0.02) for p in P])); fat = [prep(p.buffer(0.014)) for p in P]; at = {}; L = [_len((c['a'] + c['b']) / 2) for c in cols]
    for k, c in enumerate(cols):
        if c['closed']: continue
        mid = (c['a'] + c['b']) / 2; w = float(np.median(np.hypot(*(c['a'] - c['b']).T)))
        for e in (0, 1):
            A, B, C = (v if e == 0 else v[::-1] for v in (c['a'], c['b'], mid)); j = min(max(1, int(np.searchsorted(_cum(C), 0.4 * w))), len(C) - 1); u = _unit(C[0] - C[j]); wide = float(np.hypot(*(B[0] - A[0]))); q = A[0] + (B[0] - A[0]) * np.linspace(0.12, 0.88, 9)[:, None]
            if wide < 0.35 * w: q = np.repeat(C[:1], 9, 0)           # (it runs out in a point)
            out = [Point(v + u * 0.035) for v in q]; ins = [Point(v - u * 0.03) for v in q]; open_ = np.mean([not U.contains(v) for v in out]); hit = {}
            for m in range(n):
                if m == k: continue
                f = max(np.mean([fat[m].contains(v) for v in out]), np.mean([fat[m].contains(v) for v in ins]))
                if f >= 0.45: hit[m] = float(f)
            sq = abs(float(_unit(B[0] - A[0]) @ np.array([-u[1], u[0]]))) if wide > 1e-6 else 0.0; at[k, e] = dict(open=float(open_), hit=hit, square=math.degrees(math.acos(min(sq, 1.0))))
    ends = [[('ring',), ('ring',)] if c['closed'] else [('free',), ('free',)] for c in cols]
    for (k, e), v in at.items():
        stop = []
        for m in v['hit']:
            f = next((f for f in (0, 1) if (m, f) in at and k in at[m, f]['hit'] and _near_ends(cols[k], e, cols[m], f)), None)
            if f is None: stop.append(m); continue                   # at its side
            w_ = at[m, f]; full, other = v['open'] >= 0.5, w_['open'] >= 0.5
            if full != other: through = full
            elif abs(v['square'] - w_['square']) > 12 and full: through = v['square'] < w_['square']
            elif max(L[k], L[m]) > 1.3 * min(L[k], L[m]) and not (full and min(v['square'], w_['square']) > 12): through = L[k] > L[m]
            else: through = k > m
            if not through: stop.append(m)
        if stop: ends[k][e] = ('stop', sorted(stop))
    return ends

def _near_ends(p, e, q, f):
    a, b = ((c['a'][x] + c['b'][x]) / 2 for c, x in ((p, 0 if e == 0 else -1), (q, 0 if f == 0 else -1))); return float(np.hypot(*(a - b))) < 1.1 * max(float(np.median(np.hypot(*(c['a'] - c['b']).T))) for c in (p, q))

def build_of(g):
    """How a letter is built, in short: for every stroke whether its two ends are free (F), stop at another stroke (S) or close
    into a ring (O), whatever their order: 'FF FF SS' is an N or an H."""
    return ' '.join(sorted(''.join(sorted('O' if x[0] == 'ring' else x[0][0].upper() for x in v)) for v in g['ends']))

def _outline(cols):
    """The outline of a letter made of columns: its rings (outer ones first), evenly spaced points"""
    from shapely.ops import unary_union
    P = [_poly(c['a'], c['b']) for c in cols]; U = unary_union([p.buffer(0.02) for p in P]); h = U.bounds[3] - U.bounds[1]; g = 0.02 * h; U = U.buffer(g, join_style=2).buffer(-g, join_style=2)
    parts = [p for p in getattr(U, 'geoms', [U]) if p.area > 0.01 * U.area]; rings = [(np.array(p.exterior.coords), True) for p in parts] + [(np.array(r.coords), False) for p in parts for r in p.interiors if _area(np.array(r.coords)) > 0.004 * U.area]
    return [(r, o) for r, o in rings]
def _area(p): x, y = p.T; return abs(float((x * np.roll(y, -1) - y * np.roll(x, -1)).sum())) / 2

def library():
    """-> [dict(ch, font, cols: [dict(a, b, closed)] in sewing order, rings: [(points, outer?)], asp: width / height, turn: the
    sharpest turn a column makes within its width)]; the letter is 1 high, its box begins at (0, 0)"""
    global _LIB
    if _LIB is not None: return _LIB
    key = hashlib.sha1(json.dumps([VERSION, FONTS, CHARS, [os.path.getmtime(p) for p in (os.path.join(FONTS_DIR, f, 'ltr.svg') for f in FONTS) if os.path.exists(p)]]).encode()).hexdigest()[:12]; f_ = os.path.join(CACHE, f'letters-{key}.pkl')
    if os.path.exists(f_): _LIB = pickle.load(open(f_, 'rb')); return _LIB
    from multiprocessing import get_context
    jobs = [f for f in FONTS if os.path.exists(os.path.join(FONTS_DIR, f, 'ltr.svg'))]
    with get_context('fork').Pool(min(4, os.cpu_count() or 1)) as p: res = [g for v in p.map(_font, jobs) for g in v]
    os.makedirs(CACHE, exist_ok=True); pickle.dump(res, open(f_ + '.tmp', 'wb')); os.replace(f_ + '.tmp', f_); _LIB = res; return res
_LIB = None

def _font(f):
    out = []
    for ch, v in _svg_glyphs(os.path.join(FONTS_DIR, f, 'ltr.svg')).items():
        try:
            cols = _clean([_column(x) for x in v])
            if not cols: continue
            rings = _outline(cols); P = np.vstack([r for r, o in rings]); lo, hi = P.min(0), P.max(0); h = float(hi[1] - lo[1])
            if h <= 0 or h < 0.2 * (hi[0] - lo[0]): continue
            tr = max(_turn(c['a'], c['b']) for c in cols)
            out.append(dict(ch=ch, font=f, cols=[dict(a=(c['a'] - lo) / h, b=(c['b'] - lo) / h, closed=c['closed']) for c in cols], rings=[((r - lo) / h, o) for r, o in rings], asp=float(hi[0] - lo[0]) / h, turn=float(tr), mm=h)); out[-1]['ends'] = _ends(out[-1]['cols'])
        except Exception: continue
    return out

# ------------------------------------------------------------------ which letter a shape is
GRID = 44
def _raster(rings, lo, size):
    """The shape in its box, stretched to a square of GRID cells"""
    im = np.zeros((GRID, GRID), np.uint8)
    for r, o in sorted(rings, key=lambda v: not v[1]): cv2.fillPoly(im, [np.round((r - lo) / size * GRID * 16 - 8).astype(np.int32)], int(o), shift=4)
    return im.ravel().astype(np.float32)

def _index():
    global _IDX
    if _IDX is None:
        L = library(); _IDX = dict(L=L, A=np.stack([_raster(g['rings'], np.zeros(2), np.array([g['asp'], 1.0])) for g in L]), asp=np.array([g['asp'] for g in L]), nh=np.array([sum(not o for _, o in g['rings']) for g in L]), no=np.array([sum(o for _, o in g['rings']) for g in L])); _IDX['sum'] = _IDX['A'].sum(1)
    return _IDX
_IDX = None

def rings_of(E):
    """The outline of a drawn shape (rails.Edge) as rings: (points, outer?), outer ones first; specks left out"""
    v = []
    for i, c in enumerate(E.curves):
        P_ = c['p'].astype(np.float32).reshape(-1, 1, 2); q = c['p'] + c['out'] * 1.2; k = np.linspace(0, len(q) - 1, 25).astype(int); hole = np.mean([cv2.pointPolygonTest(P_, (float(x), float(y)), False) > 0 for x, y in q[k]]) > 0.5; v.append((c['p'], not hole, _area(c['p']), i))      # (many points: at a corner one alone may tell the wrong side)
    tot = sum(a for _, o, a, _ in v if o); return [(p, o, i) for p, o, a, i in sorted(v, key=lambda x: (not x[1], -x[2])) if a > (0.01 if o else 0.004) * tot]

def _rot(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s], [s, c]])

def _normals(p):
    d = np.roll(p, -1, 0) - np.roll(p, 1, 0); d = d / np.maximum(np.hypot(*d.T), 1e-9)[:, None]; return np.stack([d[:, 1], -d[:, 0]], 1)
def _closed_even(p, k):
    q = np.vstack([p, p[:1]]) if np.hypot(*(p[0] - p[-1])) > 1e-9 else p; return _even(q, k + 1)[:-1]
def _outward(p, outer):
    """Evenly turned ring: (points, normals away from the ink)"""
    x, y = p.T; a = float((x * np.roll(y, -1) - y * np.roll(x, -1)).sum()); q = p if (a > 0) == outer else p[::-1]; return q, _normals(q)      # (area > 0: clockwise on the screen; the ink lies to the right of an outer ring's way, so the normal (dy, -dx) leaves it)

def _affine(P, Q, w):
    A = np.concatenate([P, np.ones((len(P), 1))], 1); s = np.sqrt(w)[:, None]; return np.linalg.lstsq(A * s, Q * s, rcond=None)[0].T

def _lay(g, E, R_, th, lo, size, rounds=14):
    """The letter g moved, stretched and slanted until it lies on the shape -> (2 x 3 matrix, mean distance of the two outlines / height)"""
    M = np.zeros((2, 3)); Rm = _rot(th); M[:, :2] = Rm @ np.diag(size / np.array([g['asp'], 1.0])); M[:, 2] = Rm @ lo; h = float(size[1]); tot = sum(_len(r) for r, _ in g['rings'])
    P, N = (np.vstack(v) for v in zip(*[_outward(_closed_even(r, max(12, int(260 * _len(r) / tot))), o) for r, o in g['rings']])); Q, O = R_; lam = 0.22 * h; tq = cKDTree(np.hstack([Q, O * lam])); e0 = None
    for k in range(rounds):
        X = P @ M[:, :2].T + M[:, 2]; Nn = N @ np.linalg.inv(M[:, :2]); Nn /= np.maximum(np.hypot(*Nn.T), 1e-9)[:, None]; F = np.hstack([X, Nn * lam]); d1, j1 = tq.query(F); d2, j2 = cKDTree(F).query(np.hstack([Q, O * lam])); g1 = np.hypot(*(X - Q[j1]).T); g2 = np.hypot(*(X[j2] - Q).T); e = (g1.mean() + g2.mean()) / 2 / h
        if e0 is not None and e > e0 - 1e-5: break
        e0 = e; best = M; w1 = 1 / (1 + (d1 / (0.06 * h)) ** 2) / len(P); w2 = 1 / (1 + (d2 / (0.06 * h)) ** 2) / len(Q); M = _affine(np.vstack([P, P[j2]]), np.vstack([Q[j1], Q]), np.concatenate([w1, w2]))
        if np.linalg.det(M[:, :2]) <= 0: break
    return best, float(e0)

def match(E, turn=None, spread=75.0, chars=None, top=3, fonts=9):
    """The hand-made letters most like the shape: [(error, index in the library, matrix, angle)], best first.
    turn: how the letters stand here, degrees clockwise, if that is known (else upright); spread: how far from that it may be"""
    I = _index(); R_ = rings_of(E)
    if not R_: return []
    nh, no = sum(not o for _, o, _ in R_), sum(o for _, o, _ in R_); cen = np.vstack([p for p, o, _ in R_ if o]).mean(0); cand = np.flatnonzero((I['nh'] == nh) & (I['no'] == no))
    if chars is not None: cand = cand[[I['L'][i]['ch'] in chars for i in cand]]
    if not len(cand): return []
    best = {}; t0 = 0.0 if turn is None else turn
    for th in np.arange(t0 - spread, t0 + spread + 1, 7.5):
        a = math.radians(th); B = [(p @ _rot(a), o) for p, o, _ in R_]; X = np.vstack([p for p, _ in B]); lo, hi = X.min(0), X.max(0); size = hi - lo
        if size.min() < 1: continue
        r = _raster(B, lo, size); inter = I['A'][cand] @ r; iou = inter / np.maximum(I['sum'][cand] + r.sum() - inter, 1); asp = np.abs(np.log((size[0] / size[1]) / I['asp'][cand])); s = iou - 0.25 * np.maximum(asp - 0.12, 0) - 0.0006 * abs(th - t0)
        for i, v in zip(cand, s):
            if v > best.get(i, (-1,))[0]: best[i] = (float(v), th, lo, size)
    by = {}
    for i, v in best.items(): by.setdefault(I['L'][i]['ch'], []).append((v[0], i))
    out = []; Q = np.vstack([p for p, _, _ in R_])[::2]; O = np.vstack([E.curves[i]['out'] for _, _, i in R_])[::2]
    for ch in sorted(by, key=lambda c: -max(by[c])[0])[:top]:
        for v, i in sorted(by[ch], reverse=True)[:fonts]:
            if v < 0.35: continue
            _, th, lo, size = best[i]
            try: M, e = _lay(I['L'][i], E, (Q, O), math.radians(th), lo, size)
            except np.linalg.LinAlgError: continue
            out.append((e, i, M, th))
    return sorted(out, key=lambda x: x[0])

# ------------------------------------------------------------------ its strokes on the shape
def _dtw(C):
    """Two closed lines followed side by side. C: cost of putting point i of the one on point j of the other (the starts are put
    together already). -> for every i the middle of the places it lies on, never going back"""
    n, m = C.shape; D = np.full((n + 1, m + 1), np.inf); D[0, 0] = 0.0; B = np.zeros((n + 1, m + 1), np.int8); pen = 0.15 * float(np.median(C.min(1))) + 0.01
    for d in range(2, n + m + 1):                                    # along the diagonals: all cells of one depend on the two before it only
        i = np.arange(max(1, d - m), min(n, d - 1) + 1); j = d - i; a, b, c = D[i - 1, j - 1], D[i - 1, j] + pen, D[i, j - 1] + pen; s = np.where((a <= b) & (a <= c), 0, np.where(b <= c, 1, 2)); D[i, j] = C[i - 1, j - 1] + np.choose(s, [a, b, c]); B[i, j] = s
    i, j = n, m; lo, hi = np.full(n, m), np.zeros(n)
    while i > 0 and j > 0:
        lo[i - 1] = min(lo[i - 1], j - 1); hi[i - 1] = max(hi[i - 1], j - 1); s = B[i, j]; i, j = (i - 1, j - 1) if s == 0 else (i - 1, j) if s == 1 else (i, j - 1)
    return (lo + hi) / 2, float(D[n, m]) / n

def _follow_rings(g, E, M, h):
    """Every ring of the hand-made letter followed along its ring of the shape. -> [(points of the ring as laid on the shape,
    their normals, curve of the shape, place on it for every point (index, going on past the end of the curve), sense)], mean cost"""
    import itertools
    R_ = rings_of(E); out = []; tot = []
    A = [(k, r, o) for k, (r, o) in enumerate(g['rings'])]; res = [None] * len(A)
    for outer in (True, False):
        a = [x for x in A if x[2] == outer]; b = [x for x in R_ if x[1] == outer]
        if len(a) != len(b): return None
        if not a: continue
        ca = [(x[1] @ M[:, :2].T + M[:, 2]).mean(0) for x in a]; cb = [x[0].mean(0) for x in b]; pm = min(itertools.permutations(range(len(b))), key=lambda q: sum(float(np.hypot(*(ca[k] - cb[q[k]]))) for k in range(len(a)))) if len(a) <= 5 else range(len(a))
        for k, (n_, r, o) in enumerate(a):
            q, idx = b[pm[k]][0], b[pm[k]][2]; n = int(np.clip(_len(q) / 2.5, 24, 260)); P, _ = _outward(_closed_even(r, n), o); X = P @ M[:, :2].T + M[:, 2]; Nx = _normals(X); cv = E.curves[idx]; x, y = q.T; sgn = 1 if (float((x * np.roll(y, -1) - y * np.roll(x, -1)).sum()) > 0) == o else -1
            m = n; step = cv['n'] / m; pl = (np.arange(m) * step * sgn) % cv['n']; j = np.round(pl).astype(int) % cv['n']; Q, O = cv['p'][j], cv['out'][j]
            C = (np.hypot(*(X[:, None] - Q[None]).transpose(2, 0, 1)) / (0.10 * h)) ** 2 + 1.6 * (1 - Nx @ O.T); i0 = np.argsort(C.min(1))[:max(3, n // 12)]; best = None
            for i in i0[:: max(1, len(i0) // 3)][:3]:
                j0 = int(C[i].argmin()); w, c = _dtw(np.roll(np.roll(C, -i, 0), -j0, 1))
                if best is None or c < best[0]: best = (c, i, j0, w)
            c, i, j0, w = best; w = np.maximum.accumulate(w); k_ = np.arange(-2, 3); ext = np.concatenate([w[-2:] - m, w, w[:2] + m]); w = np.convolve(ext, np.array([1, 2, 3, 2, 1]) / 9, 'valid'); place = np.empty(n); place[(i + np.arange(n)) % n] = (w + j0) * step; place[(i + np.arange(n)) % n] += np.where((i + np.arange(n)) >= n, 0, 0)      # (counted on from the start: no jump inside)
            res[n_] = (X, Nx, idx, place, sgn, P, i); tot.append((c, n))
    return res, sum(c * n for c, n in tot) / max(sum(n for _, n in tot), 1)

def strokes(E, hit, step=2.0):
    """The strokes of the hand-made letter `hit` (from match) laid on the shape.
    -> [dict(PL, PR: paired points; own: for each rail, where it is the edge of the letter; ends: for each end ('ring',) |
    ('free',) | ('stop', [strokes it ends at]); at: its place in the sewing order; closed)], how well the outlines agree"""
    e, i, M, th = hit; g = as_usual(library()[i]); h = float(np.hypot(*M[:, 1])); f = _follow_rings(g, E, M, h)
    if f is None: return None
    rings, cost = f; TP = np.vstack([r[5] for r in rings]); TN = np.vstack([_normals(r[5]) for r in rings]); own_ = np.concatenate([np.full(len(r[5]), k) for k, r in enumerate(rings)]); idx_ = np.concatenate([np.arange(len(r[5])) for r in rings]); tree = cKDTree(TP)
    def on_shape(k, pos):
        """The point of the shape that goes with place pos (between two points) of ring k of the letter"""
        X, _, c, pl, sgn, P, i0 = rings[k]; n = len(P); a = int(math.floor(pos)) % n; b = (a + 1) % n; t = pos - math.floor(pos); cv = E.curves[c]; pa, pb = pl[a], pl[b]
        if pb < pa - 1e-6 and pa - pb > cv['n'] / 2: pb += cv['n']
        q = (pa + (pb - pa) * t) * sgn; j = int(math.floor(q)); u = q - j; return cv['p'][j % cv['n']] * (1 - u) + cv['p'][(j + 1) % cv['n']] * u
    out = []
    for c in g['cols']:
        w = float(np.median(np.hypot(*(c['a'] - c['b']).T))); L = _len((c['a'] + c['b']) / 2); k = max(6, int(math.ceil(L * h / step)) + 1); s = _cum((c['a'] + c['b']) / 2); t = np.linspace(0, s[-1], k); rails, own = [], []
        for r in 'ab':
            p = np.stack([np.interp(t, s, c[r][:, 0]), np.interp(t, s, c[r][:, 1])], 1); d, j = tree.query(p); tg = np.gradient(p, axis=0); tg /= np.maximum(np.hypot(*tg.T), 1e-9)[:, None]; al = np.abs((tg * TN[j]).sum(1)); ok = (d < max(0.12 * w, 0.02)) & (al < 0.5)
            if not c['closed']:
                for e_ in (0, -1): ok[e_] = d[e_] < max(0.12 * w, 0.02)
            X = p @ M[:, :2].T + M[:, 2]; Z = X.copy()
            for q in np.flatnonzero(ok):
                kr = int(own_[j[q]]); P = rings[kr][5]; n = len(P); a = int(idx_[j[q]]); best = None
                for b0 in (a - 1, a):                                # its foot on the two sides of the ring next to the nearest point
                    v = P[(b0 + 1) % n] - P[b0 % n]; u = float(np.clip((p[q] - P[b0 % n]) @ v / max(float(v @ v), 1e-12), 0, 1)); dd = float(np.hypot(*(P[b0 % n] + u * v - p[q])))
                    if best is None or dd < best[0]: best = (dd, b0 + u)
                Z[q] = on_shape(kr, best[1] % n)
            if ok.any():                                             # under another stroke: moved like the edge before and after it
                f_ = np.flatnonzero(ok); D = Z - X; D = np.stack([np.interp(np.arange(k), f_, D[f_, x]) for x in (0, 1)], 1); Z = X + D
            rails.append(Z); own.append(ok)
        if not own[0].any() and own[1].any(): rails[0] += (rails[1] - (np.stack([np.interp(t, s, c['b'][:, x]) for x in (0, 1)], 1) @ M[:, :2].T + M[:, 2])).mean(0)
        elif not own[1].any() and own[0].any(): rails[1] += (rails[0] - (np.stack([np.interp(t, s, c['a'][:, x]) for x in (0, 1)], 1) @ M[:, :2].T + M[:, 2])).mean(0)
        q = [np.stack([np.interp(t, s, c[r][:, x]) for x in (0, 1)], 1) @ M[:, :2].T for r in 'ab']; a_, b_ = np.hypot(*(rails[0] - rails[1]).T), np.hypot(*(q[0] - q[1]).T); r_ = np.abs(a_ / max(float(np.median(a_)), 1.0) - b_ / max(float(np.median(b_)), 1.0)); warp = float(np.percentile(r_[own[0] & own[1]], 95)) if (own[0] & own[1]).sum() > 3 else 0.0
        out.append(dict(PL=rails[0], PR=rails[1], own=own, closed=c['closed'], at=len(out), warp=warp, bend=_bend((q[0] + q[1]) / 2, float(np.median(b_)))))
    for n, o in enumerate(out): o['ends'] = g['ends'][n]
    return out, cost

def _bend(c, w):
    """How much a line turns altogether, in radians, taken over steps of half a width w"""
    q = _even(c, max(3, int(_len(c) / max(0.5 * w, 1.0)) + 1)); d = np.diff(q, axis=0); a = np.arctan2(d[:, 1], d[:, 0]); return float(np.abs((np.diff(a) + np.pi) % (2 * np.pi) - np.pi).sum())

def _longer(E, X, own, w, notch):
    """The drawing may have more of an edge than the hand-made letter (its notch lies farther on): a rail stays on its own edge as long as
    the edge goes on beside it, up to the next notch. -> own, longer"""
    own = own.copy(); n = len(own); d, cid, pos, _, dr, _ = E.near(X); T = np.gradient(X, axis=0); T /= np.maximum(np.hypot(*T.T), 1e-9)[:, None]; al = np.abs((T * dr).sum(1)); leg = max(4.0, 0.2 * w)
    for a, b in _runs(own):
        for i, s in ((b - 1, 1), (a, -1)):
            while 0 <= i + s < n and not own[i + s]:
                j = i + s; m = E.curves[int(cid[i])]['n']; nt = E.notch(int(cid[i]), leg); p, q = float(pos[i]), float(pos[j]); g = (q - p) % m; g, p = (g, p) if g <= m / 2 else (m - g, q)
                if cid[j] != cid[i] or d[j] > 0.2 * w or al[j] < 0.82 or g > 3 * np.hypot(*(X[j] - X[i])) + 3 or (nt[np.arange(int(math.ceil(p)), int(math.ceil(p)) + int(g) + 1) % m] >= notch).any(): break
                own[j] = True; i = j
    return own

def _sharp(P, step=4.0, deg=80.0):
    """How often a rail turns sharply: a corner of the letter, or a spike"""
    if _len(P) < 3 * step: return 0
    q = _even(P, int(_len(P) / step) + 1); d = np.diff(q, axis=0); a = np.arctan2(d[:, 1], d[:, 0]); return int((np.abs((np.diff(a) + np.pi) % (2 * np.pi) - np.pi) > math.radians(deg)).sum())

def _runs(v):
    e = np.flatnonzero(np.diff(np.concatenate([[0], np.asarray(v, int), [0]]))); return list(zip(e[::2].tolist(), e[1::2].tolist()))

def _fill(shape, PL, PR, closed=False):
    im = np.zeros(shape, np.uint8)
    if closed: cv2.fillPoly(im, [np.round(PL * 16).astype(np.int32), np.round(PR * 16).astype(np.int32)], 1, shift=4)      # (even-odd: the ring between them)
    else: cv2.fillPoly(im, [np.round(np.vstack([PL, PR[::-1]]) * 16).astype(np.int32)], 1, shift=4)
    return im > 0

def lay(E, hit, step=2.0, lo=3.0, short=1.7, depth=3.0, oblique=6.0, at_edge=1.0, max_oblique=35.0):
    """The strokes of the hand-made letter `hit` laid onto the outline of the shape (all lengths in px).
    A stroke that stops at another goes under it by `depth` (by `oblique` where the two meet at less than max_oblique degrees) if that one
    is sewn later; if that one is sewn already it ends at its edge (`at_edge` inside it).
    -> dict(ch, font, cols: [dict(PL, PR, closed, ends, on: the strokes each end stops at)] in sewing order, bare: ink left uncovered,
    spill: sewn beside the ink - both as parts of the ink), or None"""
    import rails as RL
    f = strokes(E, hit, step)
    if f is None: return None
    S, cost = f; g = as_usual(library()[hit[1]]); n = len(S)
    for o in S:
        if not o['closed']: w_ = float(np.median(np.hypot(*(o['PL'] - o['PR']).T))); o['own'] = [_longer(E, X, v, w_, RL.NOTCH) for X, v in zip((o['PL'], o['PR']), o['own'])]
    stops = [[v[1] if v[0] == 'stop' else [] for v in o['ends']] for o in S]; inside = lambda q: E.has(q)
    def one(k, rails):
        """Stroke k on the outline; rails: the strokes it may stop at (none: by itself, its stopping ends left as they are)"""
        o = S[k]; ends = []
        if not o['closed']:                                          # at a free end the rails are taken from a little before it: from there on they follow the shape's own edges to its corners
            C = (o['PL'] + o['PR']) / 2; w_ = float(np.median(np.hypot(*(o['PL'] - o['PR']).T))); q = max(int(round(0.35 * w_ / step)), 1); i0, i1 = (0 if stops[k][0] else q), len(C) - (0 if stops[k][1] else q)
            if i1 - i0 >= max(4, 0.5 * w_ / step): o = dict(o, PL=o['PL'][i0:i1], PR=o['PR'][i0:i1], own=[v[i0:i1] for v in o['own']])
        hold = [(a, b, r) for r in (0, 1) for a, b in _runs(~o['own'][r])] if not o['closed'] else ()
        for e in (0, 1):
            m_ = stops[k][e]
            if o['closed'] or not m_: ends.append(('free', inside)); continue
            if rails is None: ends.append(('keep', None)); continue
            C = (o['PL'] + o['PR']) / 2; C = C if e == 1 else C[::-1]; u = _unit(C[-1] - C[max(len(C) - 1 - max(2, len(C) // 5), 0)]); cr = []
            for m in m_:
                A, B = rails[m]; cm = (A + B) / 2; w_ = float(np.median(np.hypot(*(A - B).T))); j = int(np.hypot(*(cm - C[-1]).T).argmin()); t = _unit(cm[min(j + 3, len(cm) - 1)] - cm[max(j - 3, 0)]); an = math.degrees(math.asin(min(abs(float(u[0] * t[1] - u[1] * t[0])), 1.0)))
                cr.append(RL.crop(A, B, min(at_edge if m < k else oblique if an < max_oblique else depth, max(w_ / 3, 0.5)), step))
            ends.append(('stop', RL.under(cr)))
        return RL.refit(E, o['PL'], o['PR'], ends, lo, step, short=short, closed=o['closed'], hold=hold, known=True)
    done = [one(k, None) for k in range(n)]; left = set(range(n))
    while left:                                                      # what others stop at is cut first
        go = [k for k in sorted(left) if not any(m in left for v in stops[k] for m in v)] or [max(left)]
        for k in go:
            if any(stops[k]): done[k] = one(k, done)
            if done[k] is None: return None
        left -= set(go)
    if any(d is None for d in done): return None
    cov = np.zeros(E.m.shape, bool)
    for o, (A, B) in zip(S, done): cov |= _fill(E.m.shape, A, B, o['closed'])
    ink = max(int(E.m.sum()), 1); k3 = np.ones((3, 3), np.uint8); bare = cv2.erode((E.m & ~cov).astype(np.uint8), k3); spill = cv2.erode((cov & ~E.m).astype(np.uint8), k3)
    return dict(ch=g['ch'], font=g['font'], err=hit[0], cost=cost, turn=hit[3], h=float(np.hypot(*hit[2][:, 1])), build=build_of(g), warp=max(o['warp'] for o in S), kink=max(_bend((A + B) / 2, float(np.median(np.hypot(*(A - B).T)))) - o['bend'] for o, (A, B) in zip(S, done)), sharp=sum(max(_sharp(A) + _sharp(B) - _sharp(o['PL']) - _sharp(o['PR']), 0) for o, (A, B) in zip(S, done)), bare=float(bare.sum()) / ink, spill=float(spill.sum()) / ink, bare_at=bare > 0,
                cols=[dict(PL=A, PR=B, closed=o['closed'], ends=o['ends'], on=stops[k], own=o['own']) for k, (o, (A, B)) in enumerate(zip(S, done))])

ODD = 'dejavufont venezia manga_impact tt_directors tt_masters marifenda'.split()      # serifs, comic and very narrow letters: built in more pieces, or in ways of their own; they do not say how a plain letter is built

def _line(c, asp, k=15): m = (c['a'] + c['b']) / 2; return _even(m, k) / np.array([asp, 1.0])
def _same(g, r):
    """Which stroke of the hand-made letter g is which stroke of r (the same letter in another font, as many strokes)
    -> ([stroke of r for every stroke of g], [is it drawn the other way round?], how far they lie apart)"""
    from scipy.optimize import linear_sum_assignment
    G, Q = [_line(c, g['asp']) for c in g['cols']], [_line(c, r['asp']) for c in r['cols']]; f = lambda x, y: float(np.hypot(*(x - y).T).mean()); D = np.array([[min(f(x, y), f(x, y[::-1])) for y in Q] for x in G]); i, j = linear_sum_assignment(D)
    return [int(v) for v in j], [f(G[x], Q[y]) > f(G[x], Q[y][::-1]) for x, y in zip(i, j)], float(D[i, j].mean())

def _upright(c): m = (c['a'] + c['b']) / 2; v = m[-1] - m[0]; return abs(v[0]) < 0.16 * abs(v[1]) and _len(m) < 1.04 * float(np.hypot(*v))
def usual(ch):
    """How this letter is usually built, voted by the plain fonts: dict(n: strokes, rings, of: fonts built so / fonts, ref: the
    font that lies in the middle of them, order: its strokes in the usual sewing order, ends: {(stroke, end): the strokes it stops at},
    votes: how many of the fonts say so). Where the fonts lay two strokes over each other at a corner and do not say which one stops,
    the upright runs through (as they say of N, K, B, D, E, F, H, P and R), else the one sewn later."""
    if ch in _USUAL: return _USUAL[ch]
    v = [g for g in library() if g['ch'] == ch and g['font'] not in ODD]; key = lambda g: (len(g['cols']), sum(x['closed'] for x in g['cols'])); c = {}
    if not v: _USUAL[ch] = None; return None
    for g in v: c[key(g)] = c.get(key(g), 0) + 1
    k = max(sorted(c), key=lambda x: c[x]); all_ = len(v); v = [g for g in v if key(g) == k]; D = np.array([[_same(g, r)[2] for r in v] for g in v]); i_ = max(range(len(v)), key=lambda i: (int((D[:, i] < ALIKE).sum()), -float(D[:, i].sum()))); ref = v[i_]; v = [g for g, d in zip(v, D[:, i_]) if d < ALIKE]; n = k[0]; to = {}; orders = {}
    for g in v:                                                      # every font's strokes named after those of ref
        j, rev, _ = _same(g, ref); at = sorted(range(n), key=lambda x: x); o = tuple(j[x] for x in at); orders[o] = orders.get(o, 0) + 1
        for x, e_ in enumerate(g['ends']):
            for e in (0, 1): to.setdefault((j[x], e ^ int(rev[x])), []).append({j[m] for m in e_[e][1]} if e_[e][0] == 'stop' else set())
    order = list(max(sorted(orders), key=lambda o: orders[o])); ends = {}; votes = {}; mid = lambda x, e: _line(ref['cols'][x], ref['asp'])[0 if e == 0 else -1]; full = lambda t, m: sum(m in q for q in to[t]) / len(v)
    for t in to:
        for m in range(n):
            if m == t[0]: continue
            f = full(t, m); e2 = next((e2 for e2 in (0, 1) if (m, e2) in to and np.hypot(*(mid(*t) - mid(m, e2))) < 0.3), None)
            if e2 is not None:                                       # they share a corner: one of the two stops
                w = full((m, e2), t[0])
                if max(f, w) >= 0.5: yes = f > w or f == w and order.index(t[0]) < order.index(m)
                elif f + w == 0: continue
                else: a_, b_ = _upright(ref['cols'][t[0]]), _upright(ref['cols'][m]); yes = b_ if a_ != b_ else order.index(t[0]) < order.index(m)
                if yes: ends.setdefault(t, []).append(m); votes[t + (m,)] = round(f, 2)
            elif f >= 0.3: ends.setdefault(t, []).append(m); votes[t + (m,)] = round(f, 2)
    for t in sorted(ends):                                           # never both at each other: the one more fonts let stop does, of two alike the one sewn first
        for m in list(ends[t]):
            for t2 in [q for q in sorted(ends) if q[0] == m and t[0] in ends[q]]:
                a_, b_ = (votes[t + (m,)], -order.index(t[0])), (votes[t2 + (t[0],)], -order.index(m)); x, y = (t, m) if a_ < b_ else (t2, t[0])
                if y in ends.get(x, []): ends[x].remove(y)
    ends = {t: q for t, q in ends.items() if q}
    _USUAL[ch] = dict(n=n, rings=k[1], of=(len(v), all_), ref=ref, order=order, order_votes=max(orders.values()), ends={t: sorted(q) for t, q in ends.items()}, votes=votes); return _USUAL[ch]
_USUAL = {}
ALIKE = 0.13            # two letters are built alike if their strokes lie no farther apart than this (parts of the letter's box)

def is_usual(g):
    """Is it built the usual way: as many strokes, in about the same places?"""
    u = usual(g['ch']); return u is not None and (len(g['cols']), sum(c['closed'] for c in g['cols'])) == (u['n'], u['rings']) and _same(g, u['ref'])[2] < ALIKE

def as_usual(g):
    """A hand-made letter with its strokes sewn and stopped the way most fonts do it; as it is, if it is built another way"""
    u = usual(g['ch'])
    if u is None or (len(g['cols']), sum(c['closed'] for c in g['cols'])) != (u['n'], u['rings']): return g
    j, rev, d = _same(g, u['ref'])
    if d >= ALIKE: return g
    at = {r: x for x, r in enumerate(j)}; new = [at[r] for r in u['order']]; now = {r: i for i, r in enumerate(u['order'])}; ends = []
    for r in u['order']:
        x = at[r]; q = [u['ends'].get((r, e ^ int(rev[x])), []) for e in (0, 1)]; ends.append([('ring',)] * 2 if g['cols'][x]['closed'] else [('stop', sorted(now[m] for m in v)) if v else ('free',) for v in q])
    return dict(g, cols=[g['cols'][x] for x in new], ends=ends)

def read(E, turn=None, spread=75.0, chars=None, max_err=0.045, max_bare=0.012, max_warp=0.45, tries=5, **kw):
    """The shape read as a letter -> what lay() gives for the hand-made letter it is built after, or None if it is like none.
    Of the letters it looks like, the likeliest whose strokes cover it cleanly: all of the ink, nothing beside it, no stroke pulled out
    of its proportions (an O laid on a Q covers its tail with a bulge)."""
    v = match(E, turn, spread, chars); L = library()
    if not v or v[0][0] > max_err: return None
    chs = []; worst = None; bent = None
    for e, i, M, th in v:
        if L[i]['ch'] not in chs and e <= 1.45 * v[0][0] + 0.003: chs.append(L[i]['ch'])
    for ch in chs[:4]:
        c = [h for h in v if L[h[1]]['ch'] == ch]; u = usual(ch); same = [h for h in c if u and (len(L[h[1]]['cols']), sum(x['closed'] for x in L[h[1]]['cols'])) == (u['n'], u['rings'])]; out = []
        for h in (same if same and same[0][0] <= 2.2 * c[0][0] + 0.004 else c)[:tries]:
            r = lay(E, h, **kw)
            if r is not None: r['cost_'] = (r['bare'] + r['spill']) + 0.02 * r['warp'] + 0.02 * max(r['kink'], 0.0) + 0.01 * r['sharp'] + r['err'] / 4 + (0.0 if is_usual(L[h[1]]) else 0.01) + (0.01 if L[h[1]]['font'] in ODD else 0.0); out.append(r)
        if not out: continue
        b = min(out, key=lambda r: r['cost_'])
        if b['bare'] + b['spill'] <= max_bare:
            if b['warp'] <= max_warp: return b
            if bent is None and b['warp'] <= 2.5 * max_warp: bent = b     # (much bolder or narrower than any of the hand-made ones - if no other letter fits better, it is that)
        if worst is None or b['cost_'] < worst['cost_']: worst = b
    return bent if bent is not None else None if worst is None else dict(worst, poor=True)
