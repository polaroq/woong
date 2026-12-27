"""Rails from the outline.

The two rails of a satin column are the edges of the shape it covers. A puncher sets the points of a column on the edge of
the artwork; so the rails are taken from the shape's own smooth outline (the same curves the fills and the vector file are
made of), not measured from a centre line cell by cell - that gives a staircase that wobbles, and rails that swing off where
the end edge of a stroke is taken for its side.

Edge(mask)      the outline of a shape as smooth curves; the corners of the drawing stay corners.
refit(...)      a column that was found another way (a centre line with widths, strokes.py) is laid onto that outline:
  body          a rail point that lies on the edge becomes the point of the smooth outline there. Across the mouth of another
                stroke the rail runs straight from edge to edge; a rounded inner corner is not followed into the mouth.
  free end      each rail follows its edge to the corner of the end, so an end that is cut square or at a slant is covered
                to both corners and the last stitch lies along the end edge; a rail whose edge opens into another stroke runs
                straight on to the end edge. A round end is followed until what is left of it is no more than the push of the
                stitches fills (satin_end_short_mm); every free end stops that far short of the drawn end. The rails meet in
                a point only where the drawing has a point.
  stopping end  each rail follows its own edge up to the other stroke and then runs straight on until it lies the rulebook
                depth inside it: the last stitch lies along that stroke's edge.
  ring          its last stitch lies on its first.
  rungs         the stitches turn evenly from one end of the column to the other."""
import math
import numpy as np
from scipy.spatial import cKDTree

def _unit(v):
    n = float(np.hypot(*v)); return np.asarray(v, float) / n if n > 1e-9 else np.zeros(2)
def _arc(p): return float(np.hypot(*np.diff(np.asarray(p, float), axis=0).T).sum()) if len(p) > 1 else 0.0
def _cum(p): return np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
def _resample_n(p, k):
    p = np.asarray(p, float); s = _cum(p) if len(p) > 1 else np.zeros(1)
    if s[-1] < 1e-9: return np.repeat(p[:1], k, 0)
    t = np.linspace(0, s[-1], k); return np.stack([np.interp(t, s, p[:, 0]), np.interp(t, s, p[:, 1])], 1)
def _cut_tail(p, d):
    """The polyline without its last d px (never less than its first point)."""
    p = np.asarray(p, float); s = _cum(p) if len(p) > 1 else np.zeros(1); L = s[-1] - d
    if d <= 0 or len(p) < 2: return p
    if L <= 0: return p[:1]
    k = int(np.searchsorted(s, L)); a = (L - s[k - 1]) / max(s[k] - s[k - 1], 1e-9); return np.vstack([p[:k], p[k - 1] + a * (p[k] - p[k - 1])])

class Edge:
    """The outline of a shape (bool mask) as smooth closed curves (potrace, the settings the fills are traced with), in
    points about 1 px apart, in the coordinates of the raster (the middle of a cell has whole numbers)."""
    def __init__(self, mask, step=1.0):
        import potrace
        m = np.asarray(mask, bool); self.m = m; self.H, self.W = m.shape; self.curves = []; pm = np.pad(m, 2)
        for curve in (potrace.Bitmap(~pm).trace(turdsize=2, alphamax=1.0, opticurve=True, opttolerance=0.2) if m.any() else ()):      # this potrace binding takes the background as set
            Q = lambda q: np.array([q.x - 2.5, q.y - 2.5]); cur = Q(curve.start_point); P = []
            for s in curve.segments:
                e = Q(s.end_point)
                if s.is_corner:
                    c = Q(s.c)
                    for a, b in ((cur, c), (c, e)): n = max(1, int(math.ceil(np.hypot(*(b - a)) / step))); P.append(a + (b - a) * (np.arange(n) / n)[:, None])
                else:
                    c1, c2 = Q(s.c1), Q(s.c2); n = max(2, int(math.ceil((np.hypot(*(c1 - cur)) + np.hypot(*(c2 - c1)) + np.hypot(*(e - c2))) / step))); t = (np.arange(n) / n)[:, None]
                    P.append((1 - t) ** 3 * cur + 3 * (1 - t) ** 2 * t * c1 + 3 * (1 - t) * t ** 2 * c2 + t ** 3 * e)
                cur = e
            p = np.vstack(P); keep = np.hypot(*(np.roll(p, -1, 0) - p).T) > 1e-6; p = p[keep]
            if len(p) < 8: continue
            d = np.roll(p, -1, 0) - p; d /= np.hypot(*d.T)[:, None]; nr = np.stack([d[:, 1], -d[:, 0]], 1)
            q = (p + d * 0.3 + nr * 1.5).round().astype(int); ok = (q[:, 0] >= 0) & (q[:, 0] < self.W) & (q[:, 1] >= 0) & (q[:, 1] < self.H); ins = np.zeros(len(p), bool); ins[ok] = m[q[ok, 1], q[ok, 0]]
            self.curves.append(dict(p=p, d=d, out=-nr if ins.mean() > 0.5 else nr, n=len(p)))       # out: away from the shape
        self.ok = bool(self.curves)
        if self.ok:
            self.P = np.vstack([c['p'] for c in self.curves]); self.D = np.vstack([c['d'] for c in self.curves]); self.O = np.vstack([c['out'] for c in self.curves])
            self.cid = np.concatenate([np.full(c['n'], i) for i, c in enumerate(self.curves)]); self.idx = np.concatenate([np.arange(c['n']) for c in self.curves])
            off = np.cumsum([0] + [c['n'] for c in self.curves[:-1]]); self.nxt = np.concatenate([o + np.roll(np.arange(c['n']), -1) for o, c in zip(off, self.curves)])
            self.prv = np.concatenate([o + np.roll(np.arange(c['n']), 1) for o, c in zip(off, self.curves)]); self.tree = cKDTree(self.P)
    def near(self, X):
        """For every point of X: distance to the outline, curve, place on it (index, fractional), the point there, the
        direction of the outline there, the direction away from the shape there."""
        X = np.asarray(X, float); d, j = self.tree.query(X); d = d.copy(); pos = self.idx[j].astype(float); pt = self.P[j].copy(); at = j.copy()
        for a in (self.prv[j], j):                                   # onto the two pieces of line next to the nearest point
            v = self.P[self.nxt[a]] - self.P[a]; s = np.clip(((X - self.P[a]) * v).sum(1) / np.maximum((v * v).sum(1), 1e-12), 0, 1); f = self.P[a] + s[:, None] * v; dd = np.hypot(*(X - f).T); w = dd < d - 1e-9
            d[w] = dd[w]; pos[w] = self.idx[a[w]] + s[w]; pt[w] = f[w]; at[w] = a[w]
        return d, self.cid[j], pos, pt, self.D[at], self.O[at]
    def cast(self, C, U, lim):
        """From every point of C (inside the shape) along the unit vector U to where the shape ends: the distance, inf where it
        does not end within lim (one value per point) or the point is not in the shape."""
        k = int(math.ceil(float(np.max(lim)))) + 1; q = (C[:, None, :] + U[:, None, :] * np.arange(k + 1)[None, :, None]).round().astype(int); x, y = q[..., 0], q[..., 1]
        ok = (x >= 0) & (x < self.W) & (y >= 0) & (y < self.H); ins = np.zeros(ok.shape, bool); ins[ok] = self.m[y[ok], x[ok]]; j = np.argmin(ins, 1).astype(float); j[ins.all(1)] = np.inf
        j = j - 0.5; j[(j < 0) | (j > lim)] = np.inf; return j
    def has(self, q):
        """Is the point in the shape?"""
        x, y = int(round(float(q[0]))), int(round(float(q[1]))); return 0 <= x < self.W and 0 <= y < self.H and bool(self.m[y, x])
    def walk(self, cid, pos, sgn):
        """The points of a curve from place pos on, forwards (1) or backwards (-1): (index, point), once around."""
        c = self.curves[cid]; n = c['n']; i = int(math.floor(pos)) + 1 if sgn > 0 else int(math.ceil(pos)) - 1
        for _ in range(n): yield i % n, c['p'][i % n]; i += sgn
    def ahead(self, cid, i, sgn, L):
        """The direction of the outline from its point i on, taken over L px of it."""
        c = self.curves[cid]; n = c['n']; p0 = c['p'][i]; s = 0.0; q = p0; j = i
        while s < L:
            j = (j + sgn) % n; r = c['p'][j]; s += float(np.hypot(*(r - q))); q = r
            if j == i: break
        return _unit(q - p0)

def turns(E, A, B, leg=4):
    """The sharpest turn (degrees, over `leg` px on either side) of the outline on its shorter way from A to B; None if both do
    not lie on one curve."""
    d, cid, pos, _, _, _ = E.near([A, B])
    if d.max() > 4 or cid[0] != cid[1]: return None
    c = E.curves[int(cid[0])]; n = c['n']; a, b = int(round(pos[0])) % n, int(round(pos[1])) % n
    if (b - a) % n > (a - b) % n: a, b = b, a
    i = (a + np.arange((b - a) % n + 1)) % n; P = c['p']; u, v = P[i] - P[(i - leg) % n], P[(i + leg) % n] - P[i]
    return float(np.degrees(np.arccos(np.clip((u * v).sum(1) / np.maximum(np.hypot(*u.T) * np.hypot(*v.T), 1e-9), -1, 1))).max())

def _follow(E, cid, pos, sgn, t, outw, maxlen, w, cosm, stop=None):
    """Along the outline from place pos as long as it runs with the stroke (direction t). -> (points passed, why it ended:
    'stop' (stop(point) is true) | 'close' (it turns in towards the other rail: the end edge of the stroke) | 'away' (it turns
    off: the mouth of another stroke) | 'len', the index of the last point)"""
    c = E.curves[cid]; n = c['n']; pts = []; L = 0.0; prev = None; last = None; la = max(4.0, 0.15 * w)
    for i, q in E.walk(cid, pos, sgn):
        if prev is not None: L += float(np.hypot(*(q - prev)))
        if L > maxlen: return pts, 'len', last
        pts.append(q); prev = q; last = i
        if stop is not None and stop(q): return pts, 'stop', last
        nd = c['d'][i] if sgn > 0 else -c['d'][(i - 1) % n]
        if float(nd @ t) < cosm:
            a = E.ahead(cid, i, sgn, la)
            if float(a @ t) < cosm: return pts, ('away' if float(E.ahead(cid, i, sgn, max(4.0, 0.25 * w)) @ outw) > 0 else 'close'), last
    return pts, 'len', last

def _way(C, k, closed=False):
    """The way a line of points runs at every one of them, taken over k points on either side."""
    n = len(C); k = min(k, max((n - 1) // 2, 1))
    if closed: q = np.concatenate([C[-1 - k:-1], C, C[1:1 + k]]); T = q[2 * k:] - q[:-2 * k]
    else: i = np.arange(n); T = C[np.minimum(i + k, n - 1)] - C[np.maximum(i - k, 0)]
    L = np.hypot(*T.T); bad = L < 1e-9; T = T / np.maximum(L, 1e-9)[:, None]
    if bad.any(): g = np.flatnonzero(~bad); T[bad] = T[g[np.argmin(np.abs(np.flatnonzero(bad)[:, None] - g[None]), 1)]] if len(g) else np.array([1.0, 0.0])
    return T
def _med(v, k, closed=False):
    """A running median over k values on either side."""
    q = np.pad(v, k, mode='wrap' if closed else 'edge'); return np.median(np.lib.stride_tricks.sliding_window_view(q, 2 * k + 1), axis=1)
def _straight(p, tol):
    """No point of the line is farther from its chord than tol times its length (or 1 px)."""
    v = p[-1] - p[0]; L = float(np.hypot(*v)); return L > 1e-6 and float(np.abs((p - p[0]) @ np.array([-v[1], v[0]]) / L).max()) <= max(1.0, tol * L)

def refit(E, PL, PR, ends, lo=3.0, step=2.0, tol=2.5, max_deg=50.0, short=1.7, closed=False, hold=()):
    """PL, PR: the rails of a column as paired points (its first end at index 0), found another way.
    ends: for each of its two ends ('free', inside) | ('stop', deep) | ('keep', None).  inside(q): the stroke may run on to q
    (it is in the shape, and in no stroke that this one has to leave alone).  deep(q): q lies the rulebook depth inside the
    stroke this end stops under.
    lo: half the width of the narrowest satin; the rails are never nearer than twice that.  short: how far a free end stops
    short of the drawn end.  closed: a ring whose last pair is its first.
    hold: [(first, last + 1, r)]: samples where the edge on side r is not this stroke's (two strokes run together there): it
    keeps its width beside its other edge.
    -> PL, PR (paired; their number may differ), or None if all of it lies under a stroke it stops at"""
    X = [np.array(PL, float), np.array(PR, float)]; n = len(X[0])
    if not E.ok or n < 3: return X[0], X[1]
    if any(k == 'stop' and all(d(q) for q in (X[0] + X[1]) / 2) for k, d in ends): return None      # all of it lies under the other stroke
    C = (X[0] + X[1]) / 2; W = np.hypot(*(X[0] - X[1]).T); w = float(np.median(W)); cosm = math.cos(math.radians(max_deg)); calm = math.cos(math.radians(14.0)); T = _way(C, max(1, int(round(0.25 * w / step))), closed)
    near_ = E.near(C)[0]                                            # (how far the middle is from the nearest edge: where another stroke joins, the middle moves towards its mouth and the edge on the other side is farther than half a width - but it is the nearest one)
    half = np.maximum(_med(W, max(1, int(round(0.5 * w / step))), closed), 0.6 * w if not any(k == 'free' for k, _ in ends) else 2 * lo) / 2; ON = []; AT = []
    for r in (0, 1):
        # its own edge: looking out from the middle, the shape ends about where the model expects it, and its edge there runs with the stroke
        v = X[r] - C; dv = np.hypot(*v.T); nr = np.stack([T[:, 1], -T[:, 0]], 1); nr = nr * np.where((v * nr).sum(1) < 0, -1.0, 1.0)[:, None]; U = np.where(dv[:, None] > 1.0, v / np.maximum(dv, 1e-6)[:, None], nr)
        far = E.cast(C, U, 2.2 * half + 2); hit = np.isfinite(far); H_ = np.where(hit[:, None], C + U * np.where(hit, far, 0.0)[:, None], X[r]); d, cid, pos, pt, dr, out = E.near(H_); al = (dr * T).sum(1)
        edge = hit & (d <= tol) & ((out * U).sum(1) > 0) & (np.abs(al) >= cosm); on = edge & ((far <= 1.4 * half + 1.5) | (far <= 1.12 * near_ + 1.5))
        for e in (0, 1):                                             # towards a free end the stroke may be wider than before (the foot of a letter): its edge there is its own if it runs along with it
            if closed or ends[e][0] != 'free': continue
            idx = np.arange(n) if e == 0 else np.arange(n)[::-1]; k = 0
            while k < n and not on[idx[k]]: k += 1
            run = idx[:k]; par = edge[run] & (np.abs(al[run]) >= math.cos(math.radians(25.0)))
            if par.any(): on[run[par]] = True
        lone = np.zeros(n, bool); lone[1:-1] = (on[1:-1] != on[:-2]) & (on[1:-1] != on[2:]); on = np.where(lone & ~edge, False, np.where(lone & edge, on[np.maximum(np.arange(n) - 1, 0)], on)); on &= edge
        nn = np.array([c['n'] for c in E.curves])[cid]; gap = np.abs(np.diff(pos)); gap = np.minimum(gap, np.abs(nn[:-1] - gap)); hop = np.hypot(*np.diff(pt, axis=0).T); brk = on[:-1] & on[1:] & ((cid[:-1] != cid[1:]) | (gap > 3 * hop + 5))      # from one edge to another: the mouth of a stroke narrower than a step
        first, last = (int(np.argmax(on)), n - 1 - int(np.argmax(on[::-1]))) if on.any() else (0, n - 1); skip = {first - 1} if not closed and ends[0][0] == 'free' else set(); skip |= {last} if not closed and ends[1][0] == 'free' else set()      # (what lies beyond the last edge at a free end is made with the end)
        for j in np.flatnonzero((on[:-1] != on[1:]) | brk):         # an edge that turns off into a mouth (a rounded inner corner) is left where it begins to turn
            if j in skip and not brk[j]: continue
            for a, s in (((j, -1),) if on[j] and not brk[j] else ((j + 1, 1),) if on[j + 1] and not brk[j] else ((j, -1), (j + 1, 1))):
                c_ = 0
                while 0 <= a < n and on[a] and abs(al[a]) < calm and c_ < 0.5 * w / step: on[a] = False; a += s; c_ += 1
        for h0, h1, hr in hold:
            if hr == r: on[h0:h1] = False
        X[r] = np.where(on[:, None], pt, X[r]); ON.append(on); AT.append((cid, pos, dr))
    Y = [x.copy() for x in X]
    for r in (0, 1):
        on, op = ON[r], ON[1 - r]; e = np.flatnonzero(np.diff(np.concatenate([[1], on.astype(int), [1]])))
        for a, b in zip(e[::2], e[1::2]):                            # across a mouth
            u = (np.arange(1, b - a + 1) / (b - a + 1))[:, None]; pa, pb = (X[r][a - 1] if a > 0 else None), (X[r][b] if b < n else None); far_side = op[max(a - 1, 0):min(b + 1, n)].mean() if b > a else 0
            if pa is not None and pb is not None and _straight(X[1 - r][max(a - 1, 0):b + 1] if far_side > 0.6 else np.vstack([pa, C[a:b] + (X[r][a:b] - C[a:b]), pb]), 0.04): Y[r][a:b] = pa + (pb - pa) * u; continue      # a straight stroke: from corner to corner
            if far_side > 0.6:                                       # its other edge is there: beside that edge, as wide as before and after
                O = X[1 - r]; To = _way(O, max(1, int(round(0.25 * w / step))), closed); f = lambda i: (lambda v: np.array([v @ To[i], v @ np.array([-To[i][1], To[i][0]])]))(X[r][i] - O[i])
                sg = 1.0 if float((X[r][(a + b) // 2 if b > a else a] - O[(a + b) // 2 if b > a else a]) @ np.array([-To[(a + b) // 2][1], To[(a + b) // 2][0]])) > 0 else -1.0
                va = f(a - 1) if a > 0 else None; vb = f(b) if b < n else None; mod = np.array([0.0, sg * float(np.median(W[a:b]))])
                va, vb = (va if va is not None else vb if vb is not None else mod), (vb if vb is not None else va if va is not None else mod); v = va + (vb - va) * u
                Y[r][a:b] = O[a:b] + To[a:b] * v[:, :1] + np.stack([-To[a:b, 1], To[a:b, 0]], 1) * v[:, 1:]; continue
            if pa is None and pb is None: continue                   # no edge anywhere: the model
            raw = X[r][a:b]; da = pa - (X[r][a] - (X[r][min(a + 1, b - 1)] - X[r][a])) if pa is not None else None; db = pb - (X[r][b - 1] + (X[r][b - 1] - X[r][max(b - 2, a)])) if pb is not None else None
            Y[r][a:b] = raw + (db if da is None else da if db is None else da * (1 - u) + db * u)
    X = Y
    for r in (0, 1):                                                 # a rail never runs backwards (set right from the middle outwards: what is not known at an end must not move the rest)
        for i in range(n // 2 + 1, n):
            if float((X[r][i] - X[r][i - 1]) @ T[i]) < 0: X[r][i] = X[r][i - 1]
        for i in range(n // 2 - 1, -1, -1):
            if float((X[r][i + 1] - X[r][i]) @ T[i]) < 0: X[r][i] = X[r][i + 1]
    if closed: return _even(X[0], X[1], w, step, lo, True)
    zone = int(1.5 * w / step) + 4; flip = lambda v: v[::-1]
    for e in (1, 0):
        kind, test = ends[e]
        if kind == 'keep': continue
        if e == 0: X = [flip(v) for v in X]; ON = [flip(v) for v in ON]; AT = [tuple(flip(v) for v in a) for a in AT]
        done = _end(E, X, ON, AT, kind, test, w, step, zone, cosm, short, lo) or _end(E, X, ON, AT, 'free', lambda q: False, w, step, zone, cosm, short, lo)      # (it never comes to lie under that stroke: it ends where the shape ends)
        X, ON, AT = done
        if e == 0: X = [flip(v) for v in X]; ON = [flip(v) for v in ON]; AT = [tuple(flip(v) for v in a) for a in AT]
    return _even(np.ascontiguousarray(X[0]), np.ascontiguousarray(X[1]), w, step, lo, False)

def _end(E, X, ON, AT, kind, test, w, step, zone, cosm, short, lo):
    """The last end of a column (see refit). -> X, ON, AT with the end made new; unchanged if there is no edge to go by; None
    if a stopping end never comes to lie under its stroke"""
    n = len(X[0]); lim = [n, n]; a0 = max(n - zone, 0); deep = test if kind == 'stop' else None
    if kind == 'stop':
        for r in (0, 1):
            while a0 > 0 and deep(X[r][a0]): a0 = max(a0 - 4, 0)      # (a short stroke, or an end that the model ran far into the other one)
        for r in (0, 1):
            j = next((i for i in range(a0, n) if deep(X[r][i])), None)
            if j is not None: lim[r] = j
    js = []
    for r in (0, 1):
        v = np.flatnonzero(ON[r][a0:lim[r]]); js.append(int(v[-1]) + a0 if len(v) else None)
    if js[0] is None and js[1] is None:
        if kind != 'stop': return X, ON, AT
        j0 = max(min(lim) - 1, 1)
        if min(lim) >= n: return None
    else: j0 = min(j for j in js if j is not None)
    j0 = min(j0, max(min(lim) - 1, 1)); C = (X[0] + X[1]) / 2; kk = max(2, int(0.6 * w / step)); t = _unit(C[j0] - C[max(j0 - kk, 0)])
    if not t.any(): t = _unit(C[-1] - C[0])
    j0 = max(min(j0, n - 1 - int(0.75 * w / step)), min(j0, 2)); paths = []; whys = []; own = []; ends_ = []       # the rungs turn into the last one over three quarters of a width at least
    outs = [_unit(X[r][j0] - X[1 - r][j0]) for r in (0, 1)]
    for r in (0, 1):                                                 # each rail along its own edge
        j = js[r]; path = [q.copy() for q in X[r][j0:(j if j is not None else j0) + 1]]; why = 'open'; end_ = None
        if j is not None:
            sgn = 1 if float(AT[r][2][j] @ t) > 0 else -1
            ext, why, last = _follow(E, int(AT[r][0][j]), float(AT[r][1][j]), sgn, t, outs[r], 3.0 * w + 20, w, cosm, deep); path += [q.copy() for q in ext]; end_ = (int(AT[r][0][j]), last if last is not None else float(AT[r][1][j]), sgn)
        path = np.array(path); s = _cum(path) if len(path) > 1 else np.zeros(1); m = len(path); at = lambda d: path[int(np.searchsorted(s, max(d, 0.0) * 0.999))]
        if len(path) > 2 and why == 'away':                          # the rounded corner of a mouth: where the edge begins to turn off from the way it was running
            seg = np.diff(path, axis=0); seg = seg / np.maximum(np.hypot(*seg.T), 1e-9)[:, None]; ref = _unit(at(s[-1] - 0.5 * w) - at(s[-1] - 1.2 * w))
            if not ref.any(): ref = t
            while m > 2 and float(seg[m - 2] @ ref) < math.cos(math.radians(14.0)) and s[-1] - s[m - 1] < 0.6 * w: m -= 1
        h = _unit(path[m - 1] - at(s[m - 1] - 0.4 * w)); own.append(h if h.any() and float(h @ t) >= cosm else t)
        if kind == 'free': path = path[:m]                           # a stroke that runs through keeps its own line: the rounded corner is not its edge (it belongs to the stroke that stops there)
        paths.append(path); whys.append(why); ends_.append(end_)
    if kind == 'stop' and hasattr(test, 'along'):                    # one rail has its edge all the way to the other stroke, the other lost it long before (the mouth of a third stroke lies between): the last stitch lies along the edge of the stroke it stops under, as long as the stroke is wide
        for r in (0, 1):
            if whys[r] in ('stop', 'close', 'len') or js[r] is None: continue
            if whys[1 - r] == 'away':                                # (the other one stands at the corner in front of that stroke: straight on)
                q, s_ = paths[1 - r][-1].copy(), 0.0
                while s_ <= 0.4 * w and not deep(q): q = q + own[1 - r] * 0.5; s_ += 0.5
                g, s2 = paths[r][-1].copy(), 0.0
                while s2 <= 0.6 * w and not deep(g): g = g + own[r] * 0.5; s2 += 0.5
                if not deep(q) or s2 <= 0.6 * w: continue
                paths[1 - r] = np.vstack([paths[1 - r], q]); whys[1 - r] = 'stop'
            if whys[1 - r] != 'stop': continue
            p0, e_ = paths[r][-1], paths[1 - r][-1]
            if float((e_ - p0) @ t) <= 0.4 * w: continue
            v = test.along(e_)
            if v is None or abs(float(v[0] * t[1] - v[1] * t[0])) < 0.5: continue
            v = v if float(v @ outs[r]) > 0 else -v; s_ = float(np.hypot(*(X[r][js[r]] - X[1 - r][js[r]]))) / abs(float(v[0] * t[1] - v[1] * t[0])); q = e_ + v * s_
            while s_ > 2 * lo and not (E.has(q) and test(q)): s_ -= 0.5; q = e_ + v * s_
            if s_ <= 2 * lo: continue
            d_ = q - p0; L_ = float(np.hypot(*d_)); u_ = np.linspace(0, 1, max(3, int(L_ / step) + 1))[1:, None]; nv = np.array([-v[1], v[0]]); nv = nv if float(nv @ t) > 0 else -nv
            t0 = own[r] if float(own[r] @ d_) > 0.5 * L_ else _unit(d_)
            paths[r] = np.vstack([paths[r], (2 * u_ ** 3 - 3 * u_ ** 2 + 1) * p0 + (u_ ** 3 - 2 * u_ ** 2 + u_) * t0 * L_ + (-2 * u_ ** 3 + 3 * u_ ** 2) * q + (u_ ** 3 - u_ ** 2) * nv * L_]); whys[r] = 'stop'
    for r in (0, 1):                                                 # where its edge leaves it, a rail runs straight on beside the other one: the stroke keeps its width
        if whys[r] in ('stop', 'close', 'len'): continue
        O = paths[1 - r]; so = _cum(O) if len(O) > 1 else np.zeros(1); u = None; q = paths[r][-1].copy()
        if whys[1 - r] in ('stop', 'close', 'len') and len(O) > 1:
            f = np.flatnonzero((O - q) @ t >= 0); a = int(f[0]) if len(f) else len(O) - 1; b = int(np.searchsorted(so, max(so[-1] - (0.2 * w if whys[1 - r] == 'close' else 0.0), 0.0) * 0.999))      # (not the rounded corner at its end)
            if so[b] - so[a] < 0.3 * w: a = int(np.searchsorted(so, max(so[b] - 0.6 * w, 0.0) * 0.999))
            v = _unit(O[b] - O[a]) if b > a else np.zeros(2); u = v if v.any() and float(v @ t) >= cosm else None
        if u is None: u = _unit(own[0] + own[1])
        s_ = 0.0; far = 2.5 * w + 20
        if kind == 'stop':                                           # until it lies under the other stroke
            while s_ < far and not deep(q): q = q + u * 0.5; s_ += 0.5
            if deep(q): paths[r] = np.vstack([paths[r], q]) if s_ > 0 else paths[r]; whys[r] = 'stop'
        else:                                                        # to the end edge
            while s_ < far and test(q + u * 0.5 - outs[r] * 1.5): q = q + u * 0.5; s_ += 0.5      # (a rail lies on the edge of the cells: the test is made a little inside it)
            if s_ > 0: paths[r] = np.vstack([paths[r], q])
    if kind == 'stop':                                               # an edge that turned in before it reached the other stroke: on along the outline (it is the end edge of the other stroke there), and only if that does not lead under it straight on, as far as the shape goes
        for r in (0, 1):
            if whys[r] not in ('close', 'len'): continue
            if ends_[r] is not None:
                more = []; L = 0.0; q0 = paths[r][-1]
                for _, q in E.walk(*ends_[r]):
                    L += float(np.hypot(*(q - q0))); q0 = q; more.append(q)
                    if deep(q): paths[r] = np.vstack([paths[r], more]); whys[r] = 'stop'; break
                    if L > 1.2 * w + 6: break
            q = paths[r][-1].copy(); s_ = 0.0
            while whys[r] != 'stop' and s_ < 2.5 * w + 20 and not deep(q) and E.has(q + own[r] * 0.5 - outs[r] * 1.5): q = q + own[r] * 0.5; s_ += 0.5
            if whys[r] != 'stop' and deep(q): paths[r] = np.vstack([paths[r], q]); whys[r] = 'stop'
    if kind == 'stop':
        if 'stop' not in whys: return None
        for r in (0, 1):                                             # (a rail that found no way in ends beside the one that did)
            if whys[r] != 'stop': paths[r] = np.vstack([paths[r][:1], paths[1 - r][-1] + (paths[r][0] - paths[1 - r][0])])
    else: paths = _free(E, paths, t, w, short, lo)
    k = max(2, int(math.ceil(max(_arc(paths[0]), _arc(paths[1])) / step)) + 1)
    X = [np.vstack([X[r][:j0], _resample_n(paths[r], k)]) for r in (0, 1)]; ON = [np.concatenate([ON[r][:j0], np.zeros(k, bool)]) for r in (0, 1)]
    AT = [(np.concatenate([a[0][:j0], np.zeros(k, int)]), np.concatenate([a[1][:j0], np.zeros(k)]), np.vstack([a[2][:j0], np.zeros((k, 2))])) for a in AT]
    return X, ON, AT

def _between(E, A, B, t, maxlen):
    """The outline from A to B (points on it) round the end of a stroke that runs along t; None if there is no such way, or
    if it is longer than maxlen."""
    d, cid, pos, pt, _, _ = E.near([A, B])
    if d.max() > 3.0 or cid[0] != cid[1]: return None
    best = None
    for sgn in (1, -1):
        S = [np.asarray(A, float)]; L = 0.0; ib = int(round(pos[1])) % E.curves[cid[0]]['n']
        if float(np.hypot(*(pt[1] - pt[0]))) < 1.5: S.append(np.asarray(B, float)); return np.array(S)
        for i, q in E.walk(int(cid[0]), float(pos[0]), sgn):
            L += float(np.hypot(*(q - S[-1])))
            if L > maxlen: break
            if i == ib: S.append(np.asarray(B, float)); break
            S.append(q)
        else: continue
        if L <= maxlen and (best is None or L < best[0]): best = (L, np.array(S))
    return None if best is None else best[1]

def _free(E, paths, t, w, short, lo):
    """A free end. Both rails stand at the ends of the end edge (or at the point of the stroke). The last stitch lies along the
    end edge, `short` before it; where the end is round the rails go on along it, the stitches getting shorter, until no more
    than `short` is left or they get as short as a satin may be."""
    A, B = paths[0][-1], paths[1][-1]; S = _between(E, A, B, t, 4 * w + 10)
    if S is None: return [_cut_tail(p, short) if _arc(p) > short + 1 else p for p in paths]
    L = _arc(S); steep = math.sin(math.radians(25.0)); cross = lambda a, b: abs(float(a[0] * b[1] - a[1] * b[0])); m = None
    if L > 2 * lo:                                                   # the end edge: the middle of what lies between the two corners, if it is straight
        s = _cum(S); mid = np.vstack([[np.interp(v, s, S[:, 0]), np.interp(v, s, S[:, 1])] for v in np.linspace(0.2 * L, 0.8 * L, 9)]); v = _unit(mid[-1] - mid[0])
        if v.any() and np.abs((mid - mid[0]) @ np.array([-v[1], v[0]])).max() <= max(0.6, 0.03 * L) and cross(v, t) >= steep: m = v
    if m is None: v = _unit(B - A); m = v if v.any() and cross(v, t) >= steep else np.array([-t[1], t[0]])
    nrm = np.array([-m[1], m[0]]); nrm = nrm if float(nrm @ t) > 0 else -nrm; top = float((S @ nrm).max()); base = min(float(A @ nrm), float(B @ nrm))
    runs = [np.vstack([paths[0], S[1:]]), np.vstack([paths[1], S[::-1][1:]])]
    def upto(P_, goal):
        h = P_ @ nrm; i = int(np.argmax(h >= goal))
        if h[i] < goal: return P_[:int(np.argmax(h)) + 1]
        if i == 0: return P_[:1]
        a = (goal - h[i - 1]) / max(h[i] - h[i - 1], 1e-9); return np.vstack([P_[:i], P_[i - 1] + a * (P_[i] - P_[i - 1])])
    goal = top - short; out = [upto(P_, goal) for P_ in runs]
    while goal > base and float(np.hypot(*(out[0][-1] - out[1][-1]))) < 2 * lo: goal = max(goal - 1.0, base); out = [upto(P_, goal) for P_ in runs]
    return out

def _even(PL, PR, w, step, lo, closed):
    """The pairs moved along the rails so that the rungs turn evenly (their places are smoothed over about half a width); the
    rails themselves stay where they are. The two ends stay."""
    n = len(PL); sg = 0.3 * w / step; r = int(math.ceil(3 * sg))
    if n >= 5 and sg >= 0.5:
        g = np.exp(-0.5 * (np.arange(-r, r + 1) / sg) ** 2); g /= g.sum(); out = []
        for P_ in (PL, PR):
            s = _cum(P_)
            if s[-1] < 1e-6: out.append(P_); continue
            if closed: q = np.concatenate([s[:-1] - s[-1] * k for k in range(int(math.ceil(r / (n - 1))), 0, -1)] + [s] + [s[1:] + s[-1] * k for k in range(1, int(math.ceil(r / (n - 1))) + 1)]); m = (n - 1) * int(math.ceil(r / (n - 1))); u = np.convolve(q[m - r:m + n + r], g, 'valid'); u = u % s[-1]; u[-1] = u[0]
            else: u = np.convolve(np.concatenate([2 * s[0] - s[1:min(r, n - 1) + 1][::-1], s, 2 * s[-1] - s[-1 - min(r, n - 1):-1][::-1]]), g, 'same')[min(r, n - 1):min(r, n - 1) + n] if r > n - 1 else np.convolve(np.concatenate([2 * s[0] - s[1:r + 1][::-1], s, 2 * s[-1] - s[-1 - r:-1][::-1]]), g, 'valid'); u = np.clip(np.maximum.accumulate(u), 0, s[-1]); u[0], u[-1] = 0.0, s[-1]
            out.append(np.stack([np.interp(u, s, P_[:, 0]), np.interp(u, s, P_[:, 1])], 1))
        PL, PR = out
    d = PL - PR; wd = np.hypot(*d.T); thin = wd < 2 * lo             # never nearer to each other than the narrowest satin
    if thin.any():
        c = (PL + PR) / 2; u = d / np.maximum(wd, 1e-6)[:, None]; good = np.flatnonzero(wd > 1.0)
        for i in np.flatnonzero(thin & (wd <= 1.0)): u[i] = u[good[np.argmin(np.abs(good - i))]] if len(good) else np.array([1.0, 0.0])
        PL = np.where(thin[:, None], c + u * lo, PL); PR = np.where(thin[:, None], c - u * lo, PR)
    return PL, PR
