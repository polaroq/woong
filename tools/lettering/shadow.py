"""The shadow of lettering: known as what it is, and sewn as one.

Letters drawn with depth, or with a shadow, show a second colour beside each of their strokes, always on the same side: the letters
themselves drawn out along one direction (a block), or moved along it (a drop shadow). That colour is no shape of its own and no
outline; it is laid first, and the letters are sewn on top of it (mySewnet: 'digitize the shadow first, then the main character on
top'; 'only digitize the parts of the shadow that will show, plus enough overlap'). How it is built comes from a font with depth
that was punched by hand (perspective_tricolore_KOR of Ink/Stitch, 12 letters looked at): satin columns that follow the edge of the
letter, one side on that edge and the other on the same edge moved by the shadow; all before the letter; at the ends of a column, at
corners and along straight edges the stitches lie in the direction of the shadow - so a column goes round a corner without a fan -
and round a bow they stand across it."""
import math, numpy as np, cv2
from scipy import ndimage as ndi
import rails as RL
from . import sew

def _unit(v): v = np.asarray(v, float); n = float(np.hypot(*v)); return v / n if n > 1e-9 else v
def sweep(L, v, moved=False):
    """The letters drawn out along v (px): every place they pass on the way; moved: only where they arrive"""
    n = int(math.ceil(max(abs(v[0]), abs(v[1]), 1))); p = np.unique(np.round((np.linspace(0, 1, n + 1) if not moved else np.array([1.0]))[:, None] * np.array(v, float)).astype(int), axis=0); r = int(np.abs(p).max()); k = np.zeros((2 * r + 1, 2 * r + 1), np.uint8)
    k[r - p[:, 1], r - p[:, 0]] = 1; return cv2.dilate(L.astype(np.uint8), k) > 0

def _fit(L, S, reach):
    """Which way, how far and in which manner the letters L have to be drawn out to give S -> (share of agreement, v, moved?)"""
    best = (0.0, None, False)
    for moved in (False, True):
        at = (0, 0); top = 0.0
        for st, rg in ((max(reach // 6, 2), reach), (max(reach // 12, 1), max(reach // 6, 2)), (1, max(reach // 12, 1))):
            here = at
            for dx in range(-rg, rg + 1, st):
                for dy in range(-rg, rg + 1, st):
                    v = (here[0] + dx, here[1] + dy)
                    if v == (0, 0): continue
                    T = sweep(L, v, moved) & ~L; a = float((T & S).sum()) / max(float((T | S).sum()), 1.0)
                    if a > top + 1e-9: top, at = a, v
        if top > best[0] + (0.02 if moved else 0.0): best = (top, at, moved)
    return best

def find(L, M, colour, ppm=10.0, least=0.8, reach=4.0):
    """L: the letters of one line of lettering (mask), M: {colour: mask}, colour: theirs. Is one of the other colours beside them their shadow? Lengths in mm: reach - it falls no further.
    -> dict(colour, S: its mask, v: how far and which way (px), moved, fit) | None"""
    ys, xs = np.nonzero(L); out = None
    if not len(ys): return None
    r = int(reach * ppm); sl = (slice(max(int(ys.min()) - r - 2, 0), int(ys.max()) + r + 3), slice(max(int(xs.min()) - r - 2, 0), int(xs.max()) + r + 3)); l = L[sl]; near = cv2.dilate(l.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    for c, m in M.items():
        if c == colour: continue
        lab, k = ndi.label(m, np.ones((3, 3))); ids = np.unique(lab[sl][near]); ids = ids[ids > 0]
        if not len(ids): continue
        S = np.isin(lab, ids); a = int(S.sum()); b = int(S[sl].sum())
        if b < a or not 0.05 * l.sum() <= a <= 1.5 * l.sum(): continue      # (it reaches further than a shadow falls, or is no more than a seam)
        f = _fit(l, S[sl], r)
        if f[0] >= least and (out is None or f[0] > out['fit']): out = dict(colour=c, S=S, v=(float(f[1][0]), float(f[1][1])), moved=f[2], fit=round(f[0], 3))
    return out

def _runs(ok):
    """[(first, how many)] of the stretches of True round a closed line"""
    n = len(ok)
    if ok.all(): return [(0, n)]
    if not ok.any(): return []
    z = np.flatnonzero(~ok)[0]; v = np.roll(ok, -z); e = np.flatnonzero(np.diff(np.concatenate([[0], v.astype(int), [0]]))); return [((a + z) % n, b - a) for a, b in zip(e[::2], e[1::2])]

def _bridge(ok, lim):
    """Gaps, and then stretches, shorter than lim points are none"""
    for val in (True, False):
        for a, k in _runs(~ok if val else ok):
            if k < lim and k < len(ok): ok = ok.copy(); ok[np.arange(a, a + k) % len(ok)] = val
    return ok

def _corners(c, k, least):
    """The corners of a closed line: the places where it turns by `least` degrees or more over k points on either side -> (their places, how much it turns at every point: > 0 outwards)"""
    p, o = c['p'], c['out']; a, b = p - np.roll(p, k, 0), np.roll(p, -k, 0) - p; t = np.degrees(np.arccos(np.clip((a * b).sum(1) / np.maximum(np.hypot(*a.T) * np.hypot(*b.T), 1e-9), -1, 1))) * np.where(((b - a) * o).sum(1) > 0, -1, 1); at = []
    for g in (1, -1):
        for x, m in _runs(t * g >= least):
            if m < c['n']: j = (x + np.arange(m)) % c['n']; at.append(int(j[np.abs(t[j]).argmax()]))
    return sorted(at), t

def _depths(E, P, U, r):
    """How deep in the shape (> 0) the places P + r U lie: one row for every point"""
    X = (P[:, None, :] + U[:, None, :] * r[None, :, None]).reshape(-1, 2); d, _, _, q, _, o = E.near(X); x, y = X.round().astype(int).T; m = np.zeros(len(X), bool); ok = (x >= 0) & (y >= 0) & (x < E.W) & (y < E.H); m[ok] = E.m[y[ok], x[ok]]
    return np.where(np.where(d > 1.0, m, ((X - q) * o).sum(1) <= 0), d, -d).reshape(len(P), len(r))      # (further than a point from the outline the raster says which side it is: the nearest place may be a tip, which has no side)

def _first(ok, r, none):
    """The first of the places r where ok holds, one value for every row"""
    return np.where(ok.any(1), r[ok.argmax(1)], none)

def _reach(E, F, P, U, D):
    """Along U from the edge of the letter: how far the shadow goes as it is drawn (to the outside of letter and shadow together), and where it runs in under a letter again (inf: nowhere)"""
    r = np.arange(0.0, 1.3 * D + 3, 0.5); a, b = _depths(F, P, U, r), _depths(E, P, U, r); far = _first((a < -1.0) & (r > 0.7), r, 1.3 * D); g = a >= 0; far = np.array([r[np.flatnonzero(g[i] & (r <= far[i]))[-1]] if (g[i] & (r <= far[i])).any() else 0.0 for i in range(len(P))])
    out = _first(b < -0.7, r, np.inf); back = _first((b > 0) & (r[None] > out[:, None]), r, np.inf); return np.where(np.isfinite(out), far, 0.0), np.where(np.isfinite(out), back, 0.0)

def _turn(way, s, sig, fixed, near, wide):
    """Which way the stitches lie, made so that they turn evenly: `way` is where they should point (radians from the direction of the shadow) at the places s; they lean towards each other by no more than `near` a point - else they
    would cross before they reach the outer side - and spread by no more than `wide`. fixed: {place: angle} that is kept"""
    z = way * sig
    for j, v in fixed.items(): z[j] = v * sig
    for j, v in fixed.items(): a = s - s[j]; v = v * sig; z = np.clip(z, np.where(a >= 0, v - near * a, v + wide * a), np.where(a >= 0, v + wide * a, v - near * a))
    up = z.copy(); lo = z.copy(); ds = np.diff(s)
    for j in range(1, len(z)): up[j] = max(up[j], up[j - 1] - near * ds[j - 1]); lo[j] = min(lo[j], lo[j - 1] + wide * ds[j - 1])
    for j in range(len(z) - 2, -1, -1): up[j] = max(up[j], up[j + 1] - wide * ds[j]); lo[j] = min(lo[j], lo[j + 1] + near * ds[j])
    return (up + lo) / 2 * sig

def columns(L, sh, ppm=10.0, tuck=0.5, corner=35.0, bow=30.0, lean=0.35, clear=37.0, least=0.3, narrow=1.2, spacing=0.4, tol=0.035):
    """The shadow of the letters L (mask) as satin columns. sh: what find() gave. One column for every stretch of the letters' edge that the shadow falls from. Its inner side is that edge, tucked in under the letter by `tuck`
    (more where the column would be narrower than `narrow`); its outer side is the shadow's own edge as it is drawn, or - where the shadow runs in under a letter again - as far under that one.
    The stitches lie along the shadow: beside straight edges, at corners, at the ends. Round a bow (the edge goes round by `bow` degrees or more without a corner) they stand square to the edge, and the column runs out where the
    edge turns away. A straight edge that runs nearly along the shadow would have stitches lying along it: they keep `clear` degrees off it. Lengths in mm; corner: degrees the outline turns within half a millimetre on either
    side; lean: a stitch that lies flatter to its edge than this (sine) is none; least: mm2, a smaller piece of shadow than that is left to the thread beside it. -> [satin object]"""
    E = RL.Edge(L); S = sh['S']; F = RL.Edge(L | S); v = np.array(sh['v']); D = float(np.hypot(*v)); out = []; H, W = L.shape
    if not E.ok or not F.ok or D < 1: return []
    u = v / D; ux = np.array([-u[1], u[0]]); A0 = math.atan2(u[1], u[0]); flat = min(0.3 * ppm / D, 0.3)      # (less than 0.3 mm of it shows beside an edge that runs flatter than that)
    def at(q): q = q.round().astype(int); return S[q[..., 1].clip(0, H - 1), q[..., 0].clip(0, W - 1)]
    for c in E.curves:
        p, o, n = c['p'], c['out'], c['n']; cs, _ = _corners(c, max(int(0.5 * ppm), 2), corner); k_ = max(int(0.3 * ppm), 1); N = o.copy()
        for q in range(-k_, k_ + 1): N += np.roll(o, q, 0)
        N /= np.maximum(np.hypot(*N.T), 1e-9)[:, None]
        for j in cs:                                                 # a corner is a corner, however softly it is drawn: up to it the edge runs as it did half a millimetre before
            m = int(0.5 * ppm)
            for g in (1, -1): i = (j + g * np.arange(0 if g > 0 else 1, m)) % n; N[i] = N[(j + g * m) % n]
        f = N @ u; run = _bridge((f > flat) & (at(p + 1.5 * o) | at(p + 2.5 * o)), int(0.4 * ppm)); m = int(0.7 * ppm); C = np.zeros(n, bool); C[cs] = True
        for a, k in _runs(run):
            if k == n: continue
            for g in (0, 1):                                         # it begins and ends at a corner of the letter, not a little before or past it
                e = a if g == 0 else a + k - 1; j = [q for q in range(-m, m + 1) if C[(e + q) % n]]
                if j: q = min(j, key=abs); a, k = (a + q, k - q) if g == 0 else (a, k + q)
            if k < 0.6 * ppm: continue
            i = np.arange(a, a + k) % n; P = p[i]; s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); M = N[i]; hard = {j for j in range(k) if C[i[j]]}; z = [0] + sorted(hard - {0, k - 1}) + [k - 1]; way = np.zeros(k); sig = float(np.sign((np.gradient(P, axis=0) * np.stack([-M[:, 1], M[:, 0]], 1)).sum())) or 1.0
            off = np.arctan2(M @ ux, M @ u)                          # square to the edge, from the direction of the shadow
            for j0, j1 in zip(z[:-1], z[1:]):                        # one side of the letter from corner to corner
                g = np.arange(j0, j1 + 1); w = np.unwrap(off[g]); r = np.gradient(ndi.uniform_filter1d(w, max(int(1.0 * ppm), 3), mode='nearest'), np.maximum(s[g], s[g] + 1e-9)) * sig if len(g) > 3 else np.zeros(len(g)); t = np.zeros(len(g)); lab, m_ = ndi.label(r > math.radians(4) / ppm)
                for q in range(1, m_ + 1):
                    x = lab == q
                    if np.ptp(w[x]) >= math.radians(bow): t[x] = w[x]
                rest = t == 0
                if np.ptp(w) < math.radians(bow): t[rest] = np.sign(w[rest]) * np.maximum(np.abs(w[rest]) - math.radians(90 - clear), 0)
                way[g] = t
            fixed = {j: 0.0 for j in hard}
            for j in hard & {0, k - 1}:                              # the last stitch lies along the edge the shadow ends with as it is drawn
                if sh['moved']: fixed[j] = float(off[j]); continue
                w = np.linspace(-1, 1, 21) * math.atan(0.25 * ppm / D); r_, _ = _reach(E, F, np.repeat(P[j:j + 1], len(w), 0), np.stack([np.cos(A0 + w), np.sin(A0 + w)], 1), D); g = np.flatnonzero(r_ >= 0.93 * min(float(r_.max()), D)); fixed[j] = float(w[g[np.abs(w[g]).argmin()]]) if len(g) and r_.max() > 0.5 * D else 0.0
            way = _turn(way, s, sig, fixed, 0.55 / D, 1.5 / D); U = np.stack([np.cos(A0 + way), np.sin(A0 + way)], 1); sine = (U * M).sum(1); far, back = _reach(E, F, P, U, D)
            show = np.minimum(far, back); good = (sine >= lean) & (show * sine >= 0.12 * ppm)
            low = np.where(back < far, np.minimum(back + tuck * ppm, D), far); top = np.where(back < far, np.maximum(low, np.maximum(far, D)), far)      # what lies under a letter need not follow its edge point by point
            low = np.where(good, low, 0.0); w_ = max(int(round(0.5 * ppm / max(float(np.median(sine[good])) if good.any() else 1.0, 0.3))), 1); low = np.where(back < far, np.minimum(low, ndi.maximum_filter1d(ndi.minimum_filter1d(low, w_, mode='constant'), w_, mode='constant')), low)      # (where it goes in under a letter again a place no wider than a thread that reaches further is let be)
            for g, st in ((range(1, k), -1), (range(k - 2, -1, -1), 1)):
                for j in g: low[j] = max(low[j], low[j + st] - abs(s[j] - s[j + st])) if good[j + st] else low[j]
            end = np.minimum(low, top)
            for x, m_ in _stretches(good, int(0.6 * ppm)):
                q = x + np.flatnonzero(good[x:x + m_]); Pi, Ui = P[q], U[q]; area = float((show[q] * sine[q] * np.gradient(s)[q]).sum()) / ppm ** 2
                if area < least: continue
                t = max(tuck, narrow - float(np.median(end[q])) / ppm) * ppm; r = np.arange(0.5, t + 1, 0.5); ins = _depths(E, Pi, -Ui, r) > 0.5; ins[:, :2] = True; t = np.minimum(t, np.where(ins.all(1), r[-1], r[ins.argmin(1)] - 0.5)); IN = Pi - Ui * t[:, None]; OUT = Pi + Ui * end[q][:, None]; ok = _apart(IN, OUT); IN, OUT = IN[ok], OUT[ok]; cc = (IN + OUT) / 2; len_ = float(np.hypot(*np.diff(cc, axis=0).T).sum())
                if len(IN) < 2: continue
                h = sew.thin(IN, OUT, 0.8 * ppm, tol * ppm); wd = np.hypot(*(OUT - IN).T)
                out.append(dict(kind='satin', c=cc[h], L=IN[h], R=OUT[h], width=float(np.median(wd)) / ppm, length=len_ / ppm, chain=-1, poly=np.vstack([IN[h], OUT[h][::-1]]).round().astype(np.int32), ends=['stop', 'stop'], piece=len(out), deps=set(), shadow=True, crossed=int((~ok).sum()),
                                sew=dict(spacing=round(spacing / float(np.clip(np.mean(sine[q]), 0.55, 1.0)), 2))))
    own = []; cnt = np.zeros((H, W), np.uint8)                       # a column that shows next to nothing the others do not show is none
    for o in out: m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.vstack([o['L'], o['R'][::-1]]) * 16).astype(np.int32)], 1, shift=4); own.append((m > 0) & S); cnt += own[-1]
    for j in sorted(range(len(out)), key=lambda j: int(own[j].sum())):
        if int((own[j] & (cnt == 1)).sum()) < least * ppm ** 2: cnt -= own[j]; out[j] = None
    return [dict(o, piece=j) for j, o in enumerate(o for o in out if o is not None)]

def _apart(A, B):
    """Which of the stitches A-B can stay so that none crosses the one before it"""
    ok = np.ones(len(A), bool); last = 0; x = lambda a, b: a[0] * b[1] - a[1] * b[0]
    for i in range(1, len(A)):
        a, b, c, d = A[last], B[last], A[i], B[i]
        if x(b - a, c - a) * x(b - a, d - a) < 0 and x(d - c, a - c) * x(d - c, b - c) < 0: ok[i] = False
        else: last = i
    return ok

def _stretches(ok, least):
    """[(first, how many)] of the stretches of True; gaps shorter than least are none, stretches shorter than it are left out"""
    ok = ok.copy(); e = np.flatnonzero(np.diff(np.concatenate([[0], (~ok).astype(int), [0]])))
    for a, b in zip(e[::2], e[1::2]):
        if b - a < least and a > 0 and b < len(ok): ok[a:b] = True
    e = np.flatnonzero(np.diff(np.concatenate([[0], ok.astype(int), [0]]))); return [(a, b - a) for a, b in zip(e[::2], e[1::2]) if b - a >= least]

def copies(cols, L, sh, ppm=10.0, tuck=0.5, narrow=1.2, least=0.6):
    """A shadow that is the letters moved: the letters' own columns, moved with them, and of each only what shows - what lies under the letters is left out but for `tuck` mm of it. cols: the satin columns of the letters. -> [satin object]"""
    v = np.array(sh['v']); H, W = L.shape; out = []; D = ndi.distance_transform_edt(L)      # how deep under the letters
    for o in cols:
        PL, PR = np.asarray(o['L'], float) + v, np.asarray(o['R'], float) + v; c = (PL + PR) / 2; s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))]); k = max(int(s[-1]), 2); t = np.linspace(0, s[-1], k); A = np.stack([np.interp(t, s, PL[:, i]) for i in (0, 1)], 1); B = np.stack([np.interp(t, s, PR[:, i]) for i in (0, 1)], 1); w = np.hypot(*(B - A).T)
        m = max(int(math.ceil(2 * w.max())), 2); f = np.linspace(0, 1, m); q = (A[:, None] + (B - A)[:, None] * f[None, :, None]).round().astype(int); deep = D[q[..., 1].clip(0, H - 1), q[..., 0].clip(0, W - 1)]; ok = deep < 0.7; any_ = ok.any(1) & ((ok.sum(1) / m) * w > 0.15 * ppm)
        a = np.where(any_, ok.argmax(1) / (m - 1) * w, np.inf); b = np.where(any_, (m - 1 - ok[:, ::-1].argmax(1)) / (m - 1) * w, -np.inf); e = int(tuck * ppm)
        for x, y in _stretches(any_, int(least * ppm)):
            x0, x1 = max(x - e, 0), min(x + y + e, k); z = np.arange(x0, x1); a_, b_ = a[z].copy(), b[z].copy(); ds = np.diff(t[z])
            for r, st in ((range(1, len(z)), -1), (range(len(z) - 2, -1, -1), 1)):      # its sides run on evenly: a millimetre narrower in a millimetre at most
                for j in r: g = ds[min(j, j + st)]; a_[j] = min(a_[j], a_[j + st] + g); b_[j] = max(b_[j], b_[j + st] - g)
            m_ = max(int(0.8 * ppm), 1); a_, b_ = (np.where(e_ == g_, e_, ndi.uniform_filter1d(e_, m_, mode='nearest')) for e_, g_ in ((a_, np.zeros(len(z))), (b_, w[z]))); a_, b_ = a_ - tuck * ppm, b_ + tuck * ppm; short = np.maximum(narrow * ppm - (b_ - a_), 0) / 2; a_, b_ = np.maximum(a_ - short, 0), np.minimum(b_ + short, w[z]); a_ = np.where(a_ < 0.25 * w[z] * (a_ < 3), 0, a_); u = (B[z] - A[z]) / np.maximum(w[z], 1e-9)[:, None]; IN, OUT = A[z] + u * a_[:, None], A[z] + u * b_[:, None]; cc = (IN + OUT) / 2; len_ = float(np.hypot(*np.diff(cc, axis=0).T).sum())
            if len(z) < 3 or len_ < least * ppm: continue
            h = sew.thin(IN, OUT, 0.8 * ppm, 0.35); out.append(dict(kind='satin', c=cc[h], L=IN[h], R=OUT[h], width=float(np.median(np.hypot(*(OUT - IN).T))) / ppm, length=len_ / ppm, chain=-1, poly=np.vstack([IN[h], OUT[h][::-1]]).round().astype(np.int32), ends=['stop', 'stop'], piece=len(out), deps=set(), shadow=True, crossed=0))
    return out
