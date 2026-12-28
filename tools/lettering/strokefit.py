"""A character known by its strokes (centre lines in writing order) laid on a drawn one of any typeface.

The drawn character is ink of a certain thickness; every point of its outline is the edge of some stroke: half a stroke width
beside the middle of it, or its end. So the strokes of the known character are moved, bent and given a width until every point
of the outline is explained that way (soft assignment first, a sharp one at the end), as little bent as that allows."""
import math, numpy as np

def _u(v): return v / np.maximum(np.hypot(v[..., 0], v[..., 1]), 1e-9)[..., None]
def _cum(p): return np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
def _angle(a, b): return math.degrees(math.acos(max(-1.0, min(1.0, float(_u(a) @ _u(b))))))

def control(p, gap, corner=35.0):
    """A line -> its control points: every corner, and points about `gap` apart between them. -> points, is it a corner?"""
    p = np.asarray(p, float); keep = [0]
    for i in range(1, len(p) - 1):
        if _angle(p[i] - p[i - 1], p[i + 1] - p[i]) > corner: keep.append(i)
    keep.append(len(p) - 1); out, cor = [p[0]], [True]
    for a, b in zip(keep, keep[1:]):
        q = p[a:b + 1]; s = _cum(q); n = max(1, int(round(s[-1] / gap))); t = np.linspace(0, s[-1], n + 1)[1:]
        out += list(np.stack([np.interp(t, s, q[:, 0]), np.interp(t, s, q[:, 1])], 1)); cor += [False] * (n - 1) + [True]
    return np.array(out), np.array(cor)

class Model:
    """All strokes of a character: control points one below the other, samples between them as weights of the control points"""
    def __init__(self, strokes, gap=0.16, sample=0.035):
        P, B, S, self.of, self.cor, self.nb, self.closed, pt = [], [], [], [], [], [], [], []; n0 = 0
        for k, s in enumerate(strokes):
            if 'ring' in s:
                x0, y0, x1, y1 = s['ring']; a = -math.pi / 2 - np.arange(12) * math.pi / 6; q = np.stack([(x0 + x1) / 2 + (x1 - x0) / 2 * np.cos(a), (y0 + y1) / 2 + (y1 - y0) / 2 * np.sin(a)], 1); c = np.zeros(12, bool); closed = True
            elif 'loop' in s: l = np.vstack([s['loop'], s['loop'][:1]]); u = _cum(l); m = max(10, int(round(u[-1] / gap))); t = np.arange(m) * u[-1] / m; q = np.stack([np.interp(t, u, l[:, 0]), np.interp(t, u, l[:, 1])], 1); c = np.zeros(m, bool); closed = True
            else: q, c = control(s['p'], gap); closed = False
            n = len(q); P.append(q); pt += [s.get('part', k)] * n; self.cor.append(c); self.of += [k] * n; self.closed.append(closed); idx = list(range(n0, n0 + n)); pairs = list(zip(idx, idx[1:] + ([idx[0]] if closed else [])))[:n if closed else n - 1]; self.nb.append(idx)
            for a, b in pairs:
                L = float(np.hypot(*(q[b - n0] - q[a - n0]))); m = max(2, int(math.ceil(L / sample)))
                for t in (np.arange(m) + .5) / m: B.append((a, b, t)); S.append(k)
            n0 += n
        self.P0 = np.vstack(P); self.n = n0; self.of = np.array(self.of); self.sof = np.array(S); self.a = np.array([b[0] for b in B]); self.b = np.array([b[1] for b in B]); self.t = np.array([b[2] for b in B]); self.k = len(strokes); self.m = len(B)
        nm = {v: i for i, v in enumerate(dict.fromkeys(pt))}; self.part = np.array([nm[v] for v in pt]); self.parts = [np.flatnonzero(self.part == i) for i in range(len(nm))]
        self.ends = [(v[0], v[1], k, 0) for k, v in enumerate(self.nb) if not self.closed[k]] + [(v[-1], v[-2], k, 1) for k, v in enumerate(self.nb) if not self.closed[k]]
    def at(self, P): return P[self.a] * (1 - self.t)[:, None] + P[self.b] * self.t[:, None]
    def tan(self, P): return _u(P[self.b] - P[self.a])
    def half(self, h): return h[self.a] * (1 - self.t) + h[self.b] * self.t

def touches(M, P, r):
    """Ends of strokes that lie on another stroke (nearer than r) -> [(control point, sample)]"""
    C = M.at(P); out = []
    for p, q, k, e in M.ends:
        d = np.hypot(*(C - P[p]).T); d[M.sof == k] = 1e9; j = int(d.argmin())
        if d[j] < r: out.append((p, j))
    return out

def _ties(M, touch):
    """What holds a character together, as rows over the control points: neighbours on a stroke, three in a row (no corner), an end on another stroke"""
    r1, r2, r3 = [], [], []
    def row(idx, co): v = np.zeros(M.n); np.add.at(v, list(idx), co); return v
    for k, v in enumerate(M.nb):
        cl = M.closed[k]; r1 += [row((a, b), (-1, 1)) for a, b in list(zip(v, v[1:] + ([v[0]] if cl else [])))[:len(v) if cl else len(v) - 1]]
        r2 += [row((v[i - 1], v[i], v[(i + 1) % len(v)]), (1, -2, 1)) for i in (range(len(v)) if cl else range(1, len(v) - 1)) if cl or not M.cor[k][i]]
    r3 = [row((p, M.a[j], M.b[j]), (1, -(1 - M.t[j]), -M.t[j])) for p, j in touch]; f = lambda x: np.array(x).reshape(-1, M.n); return f(r1), f(r2), f(r3)

def _places(M, R, P, size, parts=None):
    """Every part of the template (a jamo) moved, stretched and slanted as a whole to where its strokes are now; what a part says
    nothing about (a single line says nothing about its width) is taken from the whole character"""
    n = len(R); X = np.hstack([R / size, np.ones((n, 1))]); G = np.linalg.lstsq(X.T @ X + 1e-6 * np.eye(3), X.T @ P, rcond=None)[0]; out = np.empty_like(R)
    for v in (M.parts if parts is None else parts):
        c = R[v].mean(0) / size; Z = np.hstack([R[v] / size - c, np.ones((len(v), 1))]); W = np.diag([0.012 * len(v), 0.012 * len(v), 1e-9]); G0 = np.vstack([G[:2], P[v].mean(0)]); A = np.linalg.solve(Z.T @ Z + W, Z.T @ P[v] + W @ G0); out[v] = Z @ A
    return out

def pieces_of(E):
    """The separate pieces of ink: (labels 1.., [area]); specks are 0"""
    import cv2
    n, lb, st, _ = cv2.connectedComponentsWithStats(E.m.astype(np.uint8), connectivity=8); ink = max(int(E.m.sum()), 1); keep = [i for i in range(1, n) if st[i, 4] >= 0.004 * ink]; out = np.zeros_like(lb)
    for k, i in enumerate(keep): out[lb == i] = k + 1
    return out, [int(st[i, 4]) for i in keep]

def share_out(M, P, lb, area, h0, size, touch):
    """Which strokes make up which piece of the ink: near where the template has them, every piece as much ink as its strokes give, no
    piece without a stroke, strokes that touch in the template together if possible. -> piece (0..) of every stroke"""
    import cv2
    C = M.at(P); nc = len(area); K = M.k; L = np.hypot(*(P[M.b] - P[M.a]).T); D = np.zeros((K, nc)); Lk = np.array([L[M.sof == k].sum() for k in range(K)]) + 1.2 * h0
    x = np.clip(np.round(C[:, 0]).astype(int), 0, lb.shape[1] - 1); y = np.clip(np.round(C[:, 1]).astype(int), 0, lb.shape[0] - 1); mid = np.array([C[M.sof == k].mean(0) for k in range(K)])
    for c in range(nc):
        dt = cv2.distanceTransform((lb != c + 1).astype(np.uint8), cv2.DIST_L2, 3); v = dt[y, x]; ys, xs = np.nonzero(lb == c + 1); cen = np.array([xs.mean(), ys.mean()])
        for k in range(K): D[k, c] = v[M.sof == k].mean() / size + 0.05 * np.hypot(*(mid[k] - cen)) / size
    A = np.array(area, float); tot = A.sum(); a_ = Lk / Lk.sum() * tot; pairs = {tuple(sorted((int(M.of[p]), int(M.sof[j])))) for p, j in touch}; wk = Lk / Lk.sum()
    def cost(z):
        s = np.bincount(z, weights=a_, minlength=nc); e = np.bincount(z, minlength=nc) == 0; return float((D[np.arange(K), z] * (0.5 / K + 0.5 * wk)).sum() * 6 + (((s - A) / tot) ** 2).sum() * 3 + 0.6 * e.sum() + 0.05 * sum(z[a] != z[b] for a, b in pairs))
    z = D.argmin(1); best = cost(z)
    for _ in range(60):
        mv = None
        for k in range(K):
            for c in range(nc):
                if c == z[k]: continue
                w = z.copy(); w[k] = c; v = cost(w)
                if v < best - 1e-9: best = v; mv = w
        for a in range(K):                                           # two strokes change places
            for b in range(a):
                if z[a] == z[b]: continue
                w = z.copy(); w[a], w[b] = z[b], z[a]; v = cost(w)
                if v < best - 1e-9: best = v; mv = w
        if mv is None: break
        z = mv
    return z, best

def widths(E, h0):
    """Half the width of the strokes that run across, and of those that run down: from the edges that lie level and upright, straight through the ink to the other side.
    -> [(across, down)], the likeliest first: where an edge has other strokes behind it for the greater part (the stem of a heavy E with its short arms), what most of
    its points see is not the width of the stem; the narrowest width that a fair share of them see is the second guess"""
    g = []
    for ax in (1, 0):
        k = np.flatnonzero(np.abs(E.O[:, ax]) > 0.96); k = k[::max(1, len(k) // 160)]
        if len(k) < 6: g.append(None); continue
        d = E.cast(E.P[k] - E.O[k] * 1.2, -E.O[k], 6 * h0 + 6); d = np.sort(d[np.isfinite(d)] + 1.2); d = d[d < 5 * h0]
        if len(d) < 5: g.append(None); continue
        n = np.searchsorted(d, d * 1.12, 'right') - np.searchsorted(d, d * 0.9, 'left'); low = np.flatnonzero(n >= 0.16 * len(d)); m = float(np.median(d)) / 2; g.append((m, float(np.median(d[(d >= d[low[0]] * 0.9) & (d <= d[low[0]] * 1.12)])) / 2 if len(low) else m))
    a, b = g; a = b if a is None else a; b = a if b is None else b
    if a is None: return [(h0, h0)]
    f = lambda v: float(np.clip(v, 0.15 * h0, 2.0 * h0)); out = [(f(a[0]), f(b[0]))]
    for q in ((a[0], b[1]), (a[1], b[0]), (a[1], b[1])):
        if all(max(abs(math.log(f(q[0]) / o[0])), abs(math.log(f(q[1]) / o[1]))) > 0.2 for o in out): out.append((f(q[0]), f(q[1])))
    return out

def usual(E):
    """widths() of this drawing, worked out once"""
    if getattr(E, 'usual', None) is None: ys, xs = np.nonzero(E.m); size = float(max(np.ptp(xs), np.ptp(ys))); E.usual = widths(E, float(min(len(ys) / len(E.P), 0.2 * size)))
    return E.usual

def fit(E, strokes, rounds=36, start=0.16, stop=0.018, warp=True, pieces=False, points=420, wide=None):
    """-> dict(P: control points on the drawing, h: half widths, M: the model, err, ...)"""
    M = strokes if isinstance(strokes, Model) else Model(strokes); step = max(1, int(round(E.P.shape[0] / points))); Q, O, D = E.P[::step], E.O[::step], E.D[::step]; ys, xs = np.nonzero(E.m); lo, hi = np.array([xs.min(), ys.min()], float), np.array([xs.max(), ys.max()], float); size = float(max(hi - lo)); area = len(ys); per = len(E.P); h0 = area / per; h0 = float(min(h0, 0.2 * size))
    p0, p1 = M.P0.min(0), M.P0.max(0); sp = np.maximum(p1 - p0, 1e-6); room = np.maximum(hi - lo - 2 * h0, 1.0)
    A = np.where(sp > 1e-3, room / sp, 0.0); P = (M.P0 - p0) * A + lo + h0; P = np.where(sp > 1e-3, P, (lo + hi) / 2)
    if warp: P = _profile(E, M, P, h0, lo, hi)
    T_touch = touches(M, P, 1.3 * h0); parts = M.parts; may = None
    if pieces:                                                       # every separate piece of ink is made by its own strokes only
        lb, area = pieces_of(E)
        if 1 < len(area) <= M.k:
            z, _ = share_out(M, P, lb, area, h0, size, T_touch); qi = np.round(Q - O * 1.5).astype(int); ql = lb[np.clip(qi[:, 1], 0, E.H - 1), np.clip(qi[:, 0], 0, E.W - 1)]; may = (ql[:, None] == 0) | (ql[:, None] == (z[M.sof] + 1)[None]); mayk = (ql[:, None] == 0) | (ql[:, None] == (z + 1)[None]); parts = []
            for c in range(len(area)):
                v = np.flatnonzero(z[M.of] == c)
                if not len(v): continue
                ys, xs = np.nonzero(lb == c + 1); l0, l1 = np.array([xs.min(), ys.min()], float) + h0, np.array([xs.max(), ys.max()], float) - h0; X = P[v]; a0, a1 = X.min(0), X.max(0); mid = (l0 + l1) / 2; sz = np.maximum(l1 - l0, 0.0)
                f_ = np.where(a1 - a0 > 0.35 * h0, sz / np.maximum(a1 - a0, 1e-6), 1.0); f_ = np.clip(f_, 0.25, 4.0); P[v] = (X - (a0 + a1) / 2) * f_ + mid; sub = [np.intersect1d(v, q) for q in M.parts]; parts += [q for q in sub if len(q)]
            T_touch = [(p, j) for p, j in T_touch if z[M.of[p]] == z[M.sof[j]]]
    wa, wd = wide or usual(E)[0]; hp = np.zeros(M.n); cn = np.zeros(M.n); T0 = M.tan(P); np.add.at(hp, M.a, wa * T0[:, 0] ** 2 + wd * T0[:, 1] ** 2); np.add.at(cn, M.a, 1); np.add.at(hp, M.b, wa * T0[:, 0] ** 2 + wd * T0[:, 1] ** 2); np.add.at(cn, M.b, 1); hp = hp / np.maximum(cn, 1)
    R = P.copy(); h = hp.copy(); q_w = np.full(len(Q), step / size); n = M.n; m = M.m
    # the frame of the unknowns: Px, Py, h
    I = np.arange(m); D1, D2, D3 = _ties(M, T_touch); kk = 0.35 * 0.12 / np.maximum(np.hypot(*(D1 @ R).T) / size, 0.03); D11 = D1.T @ D1; B = np.zeros((m, n)); B[I, M.a] += 1 - M.t; B[I, M.b] += M.t; q2 = lambda s: B.T @ (B * s[:, None])
    for r in range(rounds):
        f = r / (rounds - 1); sg = size * start * (stop / start) ** f; C, T, H = M.at(P), M.tan(P), M.half(h)
        # sides of strokes: q - n h should lie at c, and n across the way of the stroke
        d = Q[:, None] - O[:, None] * H[None, :, None] - C[None]; al = np.abs(O @ T.T); dn = (d * O[:, None]).sum(2); dt = d[..., 0] * -O[:, None, 1] + d[..., 1] * O[:, None, 0]; slen = np.hypot(*(P[M.b] - P[M.a]).T)
        c = (dn ** 2 + dt ** 2) / (2 * sg ** 2) + (al / (0.25 + 0.5 * (1 - f))) ** 2 / 2; c = np.where(al > 0.85, 60.0, c); w = np.exp(-np.minimum(c, 60)) * (slen / size)[None] * 6
        if may is not None: w = w * may
        # ends of strokes
        en = []; 
        for p, pn, k, e in M.ends:
            t = _u(P[p] - P[pn]); v = Q - P[p]; lg = v @ t; la = v @ np.array([-t[1], t[0]]); fc = O @ t; ce = (lg / (1.2 * sg)) ** 2 / 2 + np.maximum(np.abs(la) - 0.9 * h[p], 0) ** 2 / (2 * (0.5 * sg) ** 2) + ((1 - np.maximum(fc, 0)) / 0.35) ** 2 / 2; en.append((p, pn, t, np.exp(-np.minimum(np.where(fc < 0.3, 60, ce), 60)) * 0.5 * (1.0 if may is None else mayk[:, k])))
        We = np.stack([x[3] for x in en], 1) if en else np.zeros((len(Q), 0)); out = 0.02 + 0.10 * (1 - f); tot = w.sum(1) + We.sum(1) + out; w = w / tot[:, None] * q_w[:, None]; We = We / tot[:, None] * q_w[:, None]
        # normal equations: n . c + h = n . q  (sides), t . p = t . q (ends)
        N = np.zeros((3 * n, 3 * n)); g = np.zeros(3 * n); nx, ny = O[:, 0], O[:, 1]; nq = (O * Q).sum(1); S = {k: v @ w for k, v in dict(xx=nx * nx, xy=nx * ny, yy=ny * ny, x=nx, y=ny, one=np.ones(len(Q)), qx=nx * nq, qy=ny * nq, q=nq).items()}
        N[:n, :n] += q2(S['xx']); N[n:2 * n, n:2 * n] += q2(S['yy']); xy = q2(S['xy']); N[:n, n:2 * n] += xy; N[n:2 * n, :n] += xy.T; x_ = q2(S['x']); y_ = q2(S['y']); N[:n, 2 * n:] += x_; N[2 * n:, :n] += x_.T; N[n:2 * n, 2 * n:] += y_; N[2 * n:, n:2 * n] += y_.T; N[2 * n:, 2 * n:] += q2(S['one']); g[:n] += B.T @ S['qx']; g[n:2 * n] += B.T @ S['qy']; g[2 * n:] += B.T @ S['q']
        for i, (p, pn, t, _) in enumerate(en):
            we = We[:, i]; s = float(we.sum()) * 1.5; b = float((we * (Q @ t)).sum()) * 1.5; N[p, p] += s * t[0] ** 2; N[p, n + p] += s * t[0] * t[1]; N[n + p, p] += s * t[0] * t[1]; N[n + p, n + p] += s * t[1] ** 2; g[p] += b * t[0]; g[n + p] += b * t[1]
        # as little bent as possible: the displacement from the template (its own best affine place) changes little along a stroke
        R1 = _places(M, R, P, size, parts) if r > 0 else R; lam = 0.5 * (0.12 + (1 - f) ** 2)
        for D_, k_ in ((D1, kk * lam), (D2, np.full(len(D2), 0.5 * lam)), (D3, np.full(len(D3), 0.6 * lam))):
            if not len(D_): continue
            G = D_.T * k_; Z = G @ D_; y_ = G @ (D_ @ R1); N[:n, :n] += Z; N[n:2 * n, n:2 * n] += Z; g[:n] += y_[:, 0]; g[n:2 * n] += y_[:, 1]
        N[2 * n:, 2 * n:] += (0.4 * lam + 0.05) * D11; g[2 * n:] += (0.4 * lam + 0.05) * (D11 @ hp)
        di = np.concatenate([np.full(2 * n, 1e-6), np.full(n, 0.02 + 0.3 * (1 - f))]); N[np.arange(3 * n), np.arange(3 * n)] += di; g += di * np.concatenate([P[:, 0], P[:, 1], hp])
        x = np.linalg.solve(N, g); P1 = np.stack([x[:n], x[n:2 * n]], 1); h = np.clip(x[2 * n:], np.minimum(0.25 * h0, 0.5 * hp), 2.2 * h0); mv = float(np.abs(P1 - P).max()); P = P1
    return dict(P=P, h=h, M=M, size=size, h0=h0, R=R, w=w, We=We)

def _profile(E, M, P, h0, lo, hi):
    """The strokes spread like the ink of the drawing: as much of the ink left of (above) every place as the character has there"""
    P = P.copy(); m = E.m; C = M.at(P); L = np.hypot(*(P[M.b] - P[M.a]).T); T = M.tan(P)
    for ax in (0, 1):
        ink = m.sum(0 if ax == 0 else 1).astype(float); n = len(ink); g = np.arange(n); a = np.zeros(n); r = max(1.0, h0)
        for c, l, t in zip(C[:, ax], L, np.abs(T[:, ax])):           # a piece of stroke as ink along this axis
            s = r + t * 0.02 * n; z = np.exp(-((g - c) / s) ** 2 / 2); a += z / z.sum() * l
        ink = np.convolve(ink, np.ones(3) / 3, 'same'); fa, fi = np.cumsum(a) / a.sum(), np.cumsum(ink) / ink.sum(); y = np.interp(np.interp(P[:, ax], g, fa), fi, g); P[:, ax] = 0.35 * P[:, ax] + 0.65 * np.clip(y, lo[ax] + 0.5 * h0, hi[ax] - 0.5 * h0)
    return P

def cover_each(F, shape):
    """The place every stroke takes: one mask per stroke"""
    import cv2
    M, P, h = F['M'], F['P'], F['h']; out = np.zeros((M.k,) + tuple(shape), np.uint8)
    for k, v in enumerate(M.nb):
        im = out[k]; pr = list(zip(v, v[1:] + ([v[0]] if M.closed[k] else [])))[:len(v) if M.closed[k] else len(v) - 1]
        for a, b in pr:
            t = _u(P[b] - P[a]); nr = np.array([-t[1], t[0]]); cv2.fillPoly(im, [np.round(np.array([P[a] + nr * h[a], P[b] + nr * h[b], P[b] - nr * h[b], P[a] - nr * h[a]]) * 16).astype(np.int32)], 1, shift=4)
        for i, p in enumerate(v):
            if M.closed[k] or 0 < i < len(v) - 1: cv2.circle(im, tuple(int(x * 16) for x in P[p]), int(h[p] * 16), 1, -1, shift=4)
    return out > 0
def cover(F, shape): return cover_each(F, shape).any(0)
def score(F, m):
    """How well the strokes stand for the drawing: the area both have over the area either has, less what two strokes claim both
    (where strokes meet or cross they share about one width by the other; more than that is one stroke laid on another)"""
    c = cover_each(F, m.shape); u = c.any(0); K = len(c); f = c.reshape(K, -1).astype(np.float32); O = f @ f.T; w = np.array([2 * float(np.median(F['h'][v])) for v in F['M'].nb]); x = np.maximum(O - 1.6 * w[:, None] * w[None], 0); np.fill_diagonal(x, 0)
    return float((u & m).sum() / max((u | m).sum(), 1)) - 0.5 * float(x.sum()) / 2 / max(float(m.sum()), 1.0)

STARTS = (dict(pieces=True, warp=False, start=0.07), dict(warp=True), dict(warp=False), dict(pieces=True, warp=True, start=0.05), dict(warp=False, start=0.07))
def best_fit(E, layouts, good=0.945, starts=STARTS, keep=2):
    """The character laid on the drawing from several starts (every template in `layouts` is one way typefaces lay it out), roughly first; the best of
    them again with care; if none explains the drawing, with another guess of how wide its strokes are -> (overlap, fit, name of the start)"""
    best = None
    for n, wd in enumerate(usual(E)):
        R = []
        for l, st in enumerate(layouts):
            M = Model(st)
            for i, kw in enumerate(starts): r = fit(E, M, rounds=14, points=170, wide=wd, **kw); R.append((score(r, E.m), l, i, M, r))
        R.sort(key=lambda q: -q[0])
        for s0, l, i, M, r0 in R[:keep]:
            r = fit(E, M, wide=wd, **starts[i]); s = score(r, E.m); r.update(rough=r0, ways=R, wide=wd)
            if best is None or s > best[0] + (0.01 if n else 0): best = (s, r, f'{l}{"abcdefg"[i]}{n or ""}')
            if best[0] >= good: break
        if best[0] >= good - 0.035: break
    return best

def same(F, G, tol=0.3):
    """Two fits lay the character the same way: the same template, no place of it further apart than tol of the strokes' half width"""
    return F['M'] is G['M'] and float(np.hypot(*(F['P'] - G['P']).T).max()) <= tol * F['h0']
def others(E, F, less=0.08, most=5, starts=STARTS):
    """The other ways the character was laid on the drawing in best_fit, the best first, each of them once, with care -> (overlap, fit); only those that explain the drawing nearly as well as F (`less` worse at most)"""
    s = score(F, E.m); seen = [F['rough']]; done = [F]
    for s0, l, i, M, r0 in F['ways']:
        if s0 < s - less - 0.06 or len(done) > most: return
        if any(same(r0, q) for q in seen): continue
        seen.append(r0); r = fit(E, M, wide=F['wide'], **starts[i]); s1 = score(r, E.m)
        if s1 < s - less or any(same(r, q) for q in done): continue
        done.append(r); yield s1, r

def quick(E, layouts):
    """How well this character could explain the drawing, roughly and about eight times faster than best_fit: enough to tell one reading from another"""
    return max((score(fit(E, l, rounds=10, points=110, pieces=True, warp=False, start=0.07), E.m) for l in layouts), default=0.0)
