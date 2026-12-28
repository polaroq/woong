"""The two rails of a stroke are the parts of the drawing's smooth outline that belong to it.

side_paths   the parts of the outline that are the stroke's own edges, joined across the mouths of other strokes
free_end     both rails run on along the outline to the end edge; the last stitch lies along it, a little before it
stop_end     both rails run straight on under the stroke this one stops at; the last stitch lies along that stroke's edge
pair         the stitches between the two rails: each at the same angle to both edges, turning evenly, no rail standing still"""
import math, numpy as np, cv2
import rails as RL

def _u(v): return v / np.maximum(np.hypot(v[..., 0], v[..., 1]), 1e-9)[..., None]
def _cum(p): return np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]) if len(p) > 1 else np.zeros(1)
def _arc(p): return float(_cum(p)[-1])
def _at(p, s, x): return np.stack([np.interp(x, s, p[:, 0]), np.interp(x, s, p[:, 1])], -1)
def _cross(a, b): return a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]
def _clean(p):
    p = np.asarray(p, float); keep = np.concatenate([[True], np.hypot(*np.diff(p, axis=0).T) > 1e-6]); return p[keep]

class Piece:
    """What rails() needs to know of a piece of a stroke: middle line C, half widths H, direction T (one per sample), and which
    points of the outline are its edges (idx: indices into E.P, at: the sample each belongs to)"""
    foot = None                                                      # how far the rounding of a corner may lead away from the edge at an end that stops (px); None: any
    def __init__(self, C, H, T, segs, a, closed=False, cor=(), all_=None, whole=(True, True)): self.C, self.H, self.T, self.closed, self.cor = C, H, T, closed, list(cor); self.segs, self.a, self.whole = segs, a, whole; self.w = 2 * float(np.median(H)); self.n = len(C); self.all = all_      # segs: the parts of the outline the walk gave to the stroke; a: its first sample in the stroke; whole: does it begin / end where the stroke does; all_: every point of the outline that belongs to the stroke

def _runs(E, pc, step, tips):
    """The piece's own edges, from the walk round the outline (pc.segs): {side: [dict(i: indices into E.P in the order of the stroke, s: samples of the piece, tip: [begins at the
    tip of a free end, ends at one], L)]} (side 1 and -1: to the left and right of the way the stroke runs)"""
    out = {1: [], -1: []}
    for q in pc.segs:
        g, k = q['i'], q['s'].astype(float) - pc.a; tn = q['turn']
        if pc.closed:                                                # a ring: its samples counted on from its beginning, round and round
            n = pc.n - 1; k = k % n; k = np.unwrap(k * 2 * math.pi / n) * n / (2 * math.pi)
            if q['way'] < 0: g, k = g[::-1], k[::-1]
            k = np.maximum.accumulate(k); c = [0] + sorted({int(np.argmax(k >= m * n)) for m in range(int(math.ceil(k[0] / n - 1e-6)), int(k[-1] // n) + 1) if (k >= m * n).any() and k[0] < m * n}) + [len(g)]
            for a, b in zip(c, c[1:]):
                if b - a >= 3: m = math.floor(np.median(k[a:b]) / n); out[q['sd']].append(dict(i=g[a:b], s=np.clip(k[a:b] - m * n, 0, n), tip=[a > 0, b < len(g)], L=b - a, way=q['way']))
            continue
        if q['way'] < 0: g, k, tn = g[::-1], k[::-1], tn[::-1]
        k = np.maximum.accumulate(k); ok = (k >= -0.5) & (k <= pc.n - 0.5)
        if ok.sum() < 2: continue
        a, b = int(np.argmax(ok)), len(ok) - int(np.argmax(ok[::-1])); t0, t1 = bool(tn[0]) and a == 0 and pc.whole[0], bool(tn[1]) and b == len(ok) and pc.whole[1]; g, k = g[a:b], np.clip(k[a:b], 0, pc.n - 1); T = pc.T[k.astype(int)]
        if (np.abs((E.D[g] * T).sum(1)) > 0.7).sum() < 2: continue   # only a part of the end edge
        out[q['sd']].append(dict(i=g, s=k, tip=[t0, t1], L=len(g), way=q['way']))
    for sd in out:
        v = sorted(out[sd], key=lambda q: float(q['s'].mean())); z = []
        for q in v:                                                  # two that claim the same part of the stroke: the longer one
            over = lambda o: min(o['s'][-1], q['s'][-1]) - max(o['s'][0], q['s'][0]) > 0.5 * min(o['s'][-1] - o['s'][0], q['s'][-1] - q['s'][0]) + 1
            while z and over(z[-1]) and z[-1]['L'] < q['L']: z.pop()
            if z and over(z[-1]): continue
            z.append(q)
        if not pc.closed and len(z) > 1:                             # beyond the mouth of another stroke only a bit of the round end: that is the end, not the side - the side runs straight on to it (where it does: the side of a foot that bends beyond the mouth is that bit)
            cap = lambda q: (q['s'][-1] - q['s'][0]) * step < 0.5 * pc.w
            if z[-1]['tip'][1] and cap(z[-1]) and (z[-1]['s'][0] - z[-2]['s'][-1]) * step > 0.25 * pc.w and _beside(E, pc, z[-2], 1, z[-1]) < 0.5 * pc.w: z.pop()
            if len(z) > 1 and z[0]['tip'][0] and cap(z[0]) and (z[1]['s'][0] - z[0]['s'][-1]) * step > 0.25 * pc.w and _beside(E, pc, z[1], 0, z[0]) < 0.5 * pc.w: z.pop(0)
        out[sd] = z
    return out

def _beside(E, pc, q, end, o):
    """How far beside the straight way on from the end (1) or the start (0) of the run q the run o begins"""
    c = _trim(E, pc, q, end); p = E.P[q['i'][:len(q['i']) - c] if end else q['i'][c:][::-1]]; d = _u(p[-1] - p[max(len(p) - 1 - max(3, int(0.4 * pc.w)), 0)]); return abs(float(_cross(d, E.P[o['i'][0 if end else -1]] - p[-1])))

def _trim(E, pc, q, end, outer=False):
    """An edge that turns off into the mouth of another stroke (a rounded inner corner) is left where it begins to turn: the points of run q from
    its end (1) or its start (0) on that no longer run the way it ran before. -> how many"""
    g, k = q['i'], q['s'].astype(int); P = E.P[g]
    if len(g) < 6: return 0
    d = _u(P[np.minimum(np.arange(len(g)) + 2, len(g) - 1)] - P[np.maximum(np.arange(len(g)) - 2, 0)]); T = pc.T[k]; an = np.degrees(np.arctan2(_cross(T, d), (T * d).sum(1)))
    if end: an = an[::-1]
    w = pc.w; a, b = int(0.3 * w), int(0.9 * w); v = an[a:b] if len(an) > a + 4 else an; v = v[np.abs(v) < 60.0]; c = 0      # (of a stroke shorter than it is wide the run is mostly its end edge: that says nothing of the way its side runs)
    if len(v) < 3: return 0
    ref = float(np.median(v))
    while c < min(0.6 * w, len(an) - 4) and abs(an[c] - ref) > 14.0: c += 1
    if c and outer and pc.foot is not None:                          # (the stroke ends there: a foot wider than `foot` is drawn, not the rounding of a corner)
        x, y = (P[-1] - P[-1 - c], d[-1 - c]) if end else (P[0] - P[c], d[c])
        if abs(float(_cross(y, x))) > pc.foot: return 0
    return c if c < min(0.6 * w, len(an) - 4) else 0

def _model(pc, sd):
    """Where the edge would be going by the middle line and the width"""
    k = max(1, int(round(0.35 * pc.w / 2.0))); T = RL._way(pc.C, k, pc.closed); n = np.stack([-T[:, 1], T[:, 0]], 1) * sd; return pc.C + n * pc.H[:, None]

def _bridge(E, pc, X, A, B, sa, sb, da, db, step):
    """From A to B where the edge between them is another stroke's: straight, or in the bend the stroke makes there"""
    L = float(np.hypot(*(B - A)))
    if L < 2: return np.zeros((0, 2))
    n = max(int(L / step), 2); u = (np.arange(1, n) / n)[:, None]; v = _u(B - A); sa, sb = int(sa), int(sb); m = X[sa:sb + 1] if sb > sa else X[sa:sa + 1]
    if len(m) < 3 or RL._straight(m, 0.05) or float(da @ v) > 0.985 and float(db @ v) > 0.985: return A + (B - A) * u
    if not any(sa < c < sb for c in pc.cor) and float(da @ v) > 0.3 and float(db @ v) > 0.3: return (2 * u ** 3 - 3 * u ** 2 + 1) * A + (u ** 3 - 2 * u ** 2 + u) * da * L + (-2 * u ** 3 + 3 * u ** 2) * B + (u ** 3 - u ** 2) * db * L
    m = RL._resample_n(m, n + 1)[1:-1]; return m + (A - X[sa]) * (1 - u) + (B - X[sb]) * u

def side_paths(E, pc, step, tips):
    """-> {side: dict(p: the edge as a line of points, from its first own point to its last; s: the samples of its two ends; tip: does it begin / end at a tip of
    the stroke; d: the way it runs at its two ends)}, None for a side without any own edge"""
    R = _runs(E, pc, step, tips); out = {}
    for sd in (1, -1):
        v = R[sd]; X = _model(pc, sd)
        if not v: out[sd] = None; continue
        P, S = [], []; w = pc.w; nm = len(v)
        for i, q in enumerate(v):
            a = 0 if q['tip'][0] else _trim(E, pc, q, 0, i == 0); b = len(q['i']) - (0 if q['tip'][1] else _trim(E, pc, q, 1, i == nm - 1))
            if b - a < 3: a, b = 0, len(q['i'])
            q['a'], q['b'] = a, b
        for i, q in enumerate(v):
            p = E.P[q['i'][q['a']:q['b']]]
            if i:
                o = v[i - 1]; A, B = P[-1][-1], p[0]; ga, gb = int(o['i'][o['b'] - 1]), int(q['i'][q['a']]); L = float(np.hypot(*(B - A))); own = None
                if E.cid[ga] == E.cid[gb]:                           # the outline itself leads on from there to here: it is the stroke's own corner
                    n = E.curves[E.cid[ga]]['n']; sg = q['way']; m = (sg * (E.idx[gb] - E.idx[ga])) % n
                    b_ = (E.idx[ga] + sg * np.arange(1, m)) % n
                    if m <= max(1.5 * L, L + 4) and (m <= 5 or pc.all is None or pc.all[ga - E.idx[ga] + b_].mean() > 0.8): own = E.curves[E.cid[ga]]['p'][b_]
                if own is None: own = _bridge(E, pc, X, A, B, o['s'][o['b'] - 1], q['s'][q['a']], _u(A - P[-1][max(len(P[-1]) - 1 - int(0.3 * w), 0)]), _u(p[min(int(0.3 * w), len(p) - 1)] - B), step)
                if len(own): P.append(own)
            P.append(p)
        p = _clean(np.vstack(P)); k = max(3, int(0.4 * w)); out[sd] = dict(p=p, s=[int(v[0]['s'][v[0]['a']]), int(v[-1]['s'][v[-1]['b'] - 1])], tip=[v[0]['tip'][0], v[-1]['tip'][1]], d=[_u(p[0] - p[min(k, len(p) - 1)]), _u(p[-1] - p[max(len(p) - 1 - k, 0)])], L=[v[0]['L'], v[-1]['L']], way=v[0]['way'], g=[int(v[0]['i'][v[0]['a']]), int(v[-1]['i'][v[-1]['b'] - 1])])
    return out

def tip_of(E, pc, e, t):
    """The point of the outline where the stroke ends (end e, running out along t), if the outline goes round its end: the farthest out of what lies there"""
    c = pc.C[-1 if e else 0]; cand = []
    for q in pc.segs:
        k = q['s'] - pc.a; z = (k >= pc.n - 1 - max(2, 0.3 * pc.w)) if e else (k <= max(2, 0.3 * pc.w)); cand.append(q['i'][z])
    g = np.concatenate(cand) if cand else np.zeros(0, int)
    if not len(g): return None
    d = E.P[g] - c; f = (E.O[g] * t).sum(1); ok = (f > 0.25) & (np.hypot(*d.T) < 2.0 * pc.w + 6)
    if not ok.any(): return None
    v = d @ t - 0.6 * np.abs(d @ np.array([-t[1], t[0]])); v[~ok] = -np.inf; return int(g[int(v.argmax())])

def _ray(E, p, d, far, goal=None, nrm=None, slack=3, inn=None):
    """From p straight on along d, inside the shape, until the level `goal` along nrm is reached or the shape ends"""
    q = np.array(p, float); out = []; miss = 0; s = 0.0; inn = np.zeros(2) if inn is None else np.asarray(inn, float) * 1.5      # (inn: which way the inside lies, for a ray along the edge)
    while s < far:
        if goal is not None and float(q @ nrm) >= goal: break
        q = q + d; s += 1.0
        if not E.has(q + inn): miss += 1
        else: miss = 0
        if miss > slack: out = out[:-slack] if slack else out; break
        out.append(q.copy())
    return np.array(out) if out else np.zeros((0, 2))

def end_edge(E, pc, c, t, w):
    """Where the ink ends beyond c, looking out along t over the width of the stroke. -> (the normal of the end edge, its level along it, has it a straight part?): an end edge
    with a straight part, square or slanted, gives its own normal; a round or pointed one the direction of the stroke and its farthest point"""
    lat = np.array([-t[1], t[0]]); u = np.linspace(-0.8, 0.8, 17) * w / 2
    for back in (0.5, 0.25, 0.9, 0.0):
        b = c - t * back * w + lat * u[:, None]; f = E.cast(b, np.repeat(t[None], 17, 0), 2.6 * w + 4); ok = np.isfinite(f)
        if ok.sum() >= 5: break
    else: return t, float(c @ t), False
    f = f[ok]; b = b[ok]; m_ = float(np.median(f)); z = np.abs(f - m_) < 1.1 * w; q = b[z] + t * f[z][:, None]; x = u[ok][z]; h = q @ t       # (a ray that runs on into another stroke says nothing of this end)
    if not len(q): return t, float(c @ t) + m_ - back * w, False
    if len(q) >= 5 and np.ptp(x) >= 0.45 * w:                        # is there a straight part? there the outline has one direction; round a round end it turns all the time
        O = E.near(q)[5]; an = np.degrees(np.arctan2(O @ lat, O @ t)); n = [(np.abs(an - a) <= 7.0) & (abs(a) < 58) for a in an]; g = n[int(np.argmax([v.sum() for v in n]))]
        if g.sum() >= 0.55 * len(x) and np.ptp(x[g]) >= 0.45 * w:
            m = _u(np.median(O[g], 0)); return m, float(np.median(q[g] @ m)), True
    return t, float(h.max()), False

def free_end(E, pc, S, e, t, tip, X, short, lo, step):
    """Both rails carried to the end edge of a free end e (they run towards it: S[side]['p'] is turned so that its last point is at that end)"""
    w = pc.w; c = pc.C[-1 if e else 0]; P = {}; nrm, top, flat = end_edge(E, pc, c, t, w)
    goal = top - short; tail = {1: 0, -1: 0}
    for sd in (1, -1):
        q = S[sd]
        if q is None: P[sd] = X[sd] if e else X[sd][::-1]; continue
        p = q['p'] if e else q['p'][::-1]
        if q['tip'][1 if e else 0] and tip is not None:              # the outline itself leads to the end, and on round it
            g_ = q['g'][1 if e else 0]; cv = E.curves[E.cid[g_]]; n = cv['n']; sg = q['way'] * (1 if e else -1); m_ = (sg * (E.idx[tip] - E.idx[g_])) % n if E.cid[tip] == E.cid[g_] else 0; m_ = m_ if m_ < 3 * w else 0; more = cv['p'][(E.idx[g_] + sg * np.arange(1, m_ + int(1.7 * w))) % n]; P[sd] = np.vstack([p, more]); tail[sd] = int(1.7 * w); continue
        o = S[-sd]; d = q['d'][1 if e else 0]; od = o['d'][1 if e else 0] if o is not None and not o['tip'][1 if e else 0] else None
        d = d if q['L'][1 if e else 0] > 0.5 * w and float(d @ t) > 0.9 else od if od is not None and float(od @ t) > 0.9 else t
        z = pc.T[-1 if e else 0]; r = _ray(E, p[-1], d, 3.0 * w, goal, nrm, 3, -sd * np.array([-z[1], z[0]])); P[sd] = np.vstack([p, r]) if len(r) else p
        if float(P[sd][-1] @ nrm) < goal - 1.0:                      # the ink ends before the end is reached (another stroke leaves the corner at a slant): on along the outline to the tip
            g_ = int(E.tree.query(P[sd][-1])[1]); cv = E.curves[E.cid[g_]]; n = cv['n']
            if tip is None:                                          # (the end edge counts as the other stroke's: as far as the outline leads out to it)
                v = [(int(f_[0]) + 1, sg) for sg in (1, -1) for f_ in [np.flatnonzero(cv['p'][(E.idx[g_] + sg * np.arange(1, min(int(2.0 * w), n))) % n] @ nrm >= goal)] if len(f_)]
                if v and np.hypot(*(E.P[g_] - P[sd][-1])) < 4.0: m_, sg = min(v); P[sd] = np.vstack([P[sd], cv['p'][(E.idx[g_] + sg * np.arange(1, m_ + int(0.5 * w))) % n]]); tail[sd] = m_ + int(0.5 * w)
            elif E.cid[g_] == E.cid[tip] and np.hypot(*(E.P[g_] - P[sd][-1])) < 4.0:
                a, b = (E.idx[tip] - E.idx[g_]) % n, (E.idx[g_] - E.idx[tip]) % n; sg, m_ = (1, a) if a <= b else (-1, b)
                if 0 < m_ < 2.0 * w: more = cv['p'][(E.idx[g_] + sg * np.arange(1, m_ + int(0.5 * w))) % n]; P[sd] = np.vstack([P[sd], more]); tail[sd] = m_ + int(0.5 * w)
    def upto(p, goal, tl=0):
        s = _cum(p); h = p @ nrm; k0 = int(np.searchsorted(s, s[-1] - tl - 1.6 * w)); f = np.flatnonzero(h[k0:] >= goal)
        if flat and len(p) - k0 > 3:                                 # an end with two corners: a rail ends at its corner, it does not turn in along the end edge (one corner may lie a little lower than the other)
            a = np.arange(k0, len(p) - 1); b = np.minimum(np.searchsorted(s, s[a] + 0.22 * w), len(p) - 1); d = p[b] - p[a]; L = np.maximum(np.hypot(*d.T), 1e-6); side = np.sign((p[a] - c) @ np.array([-nrm[1], nrm[0]])); turned = (d @ nrm / L < 0.4) & (-(d @ np.array([-nrm[1], nrm[0]])) * side / L > 0.85) & (h[a] > goal - 0.2 * w); z = np.flatnonzero(turned)
            if len(z):
                i = int(z[0]) + k0; i = min(i + int(np.argmax(h[i:b[int(z[0])] + 1] - 0.02 * w * np.arange(b[int(z[0])] + 1 - i) / max(b[int(z[0])] - i, 1))), len(p) - 1)
                if not len(f) or i < int(f[0]) + k0: return p[:max(i, 1) + 1]
        if not len(f): return p[:k0 + int(np.argmax(h[k0:])) + 1]
        i = int(f[0]) + k0
        if i == k0: return p[:k0 + 1]
        a = min(max((goal - h[i - 1]) / max(h[i] - h[i - 1], 1e-9), 0.0), 1.0); return np.vstack([p[:i], p[i - 1] + a * (p[i] - p[i - 1])])
    base = goal - 0.8 * w; out = {sd: upto(P[sd], goal, tail[sd]) for sd in P}; wide = lambda o: float(np.hypot(*(o[1][-1] - o[-1][-1]))); thr = min(2 * lo, 0.85 * wide({sd: upto(P[sd], base, tail[sd]) for sd in P}))      # (as near to the point as a satin may get narrow)
    while goal > base and wide(out) < thr: goal -= 1.0; out = {sd: upto(P[sd], goal, tail[sd]) for sd in P}
    return out

def stop_end(E, pc, P, S, e, t, line, X, far, edge=None):
    """Both rails carried to `line` (where the last stitch is to lie: a little inside the stroke this one stops at); P: {side: points running towards that end}"""
    out = {}; w = pc.w
    for sd in (1, -1):
        p = P[sd]; q = S[sd]
        d = q['d'][1 if e else 0] if q is not None and q['L'][1 if e else 0] > 0.5 * w and float(q['d'][1 if e else 0] @ t) > 0.7 else t
        more = p[-1] + d * np.arange(1, int(far))[:, None]; k = 0; miss = 0      # straight on, but only through ink: what it stops at is there, beyond it is open ground
        for x in more:
            miss = 0 if E.has(x) else miss + 1; k += 1
            if miss > 2: k -= miss; break
        z = np.vstack([p, more[:max(k, 0)]]); s0 = max(len(p) - int(2.0 * w), len(p) // 2 if len(p) > 6 else 0); hit = _meet(z[s0:], line, len(p) - 1 - s0)
        if hit is None: out[sd] = z if k else p; continue
        i, x = hit; out[sd] = np.vstack([z[:s0 + i + 1], x[None]])
    return out

def _meet(p, q, at=None):
    """Where the line of points p crosses the line of points q: the first time, or the time nearest to the point `at` of p -> (index before it, the point) | None"""
    a, b = p[:-1], np.diff(p, axis=0); c, d = q[:-1], np.diff(q, axis=0); den = b[:, None, 0] * d[None, :, 1] - b[:, None, 1] * d[None, :, 0]; den = np.where(np.abs(den) < 1e-9, 1e-9, den); r = c[None] - a[:, None]; t = (r[..., 0] * d[None, :, 1] - r[..., 1] * d[None, :, 0]) / den; u = (r[..., 0] * b[:, None, 1] - r[..., 1] * b[:, None, 0]) / den; ok = (t >= 0) & (t <= 1) & (u >= 0) & (u <= 1)
    if not ok.any(): return None
    f = np.flatnonzero(ok.any(1)); i = int(f[0] if at is None else f[np.abs(f - at).argmin()]); j = int(np.flatnonzero(ok[i])[np.argmin(t[i][ok[i]])]); return i, a[i] + t[i, j] * b[i]

def under_line(A, B, c, t, depth, w, edge=False, cap=1 / 3):
    """The line on which a stroke arriving at c along t ends under the column with the rails A, B: `depth` inside the rail it comes to first, as far as that rail runs
    straight on there, and straight on past that; never past `cap` of that column's width"""
    best = None
    for P_, Q_ in ((A, B), (B, A)):
        d = np.hypot(*(P_ - (c - t * 0.8 * w)).T); i = int(d.argmin())
        if best is None or d[i] < best[0]: best = (d[i], P_, Q_)
    P_, Q_ = best[1], best[2]; i = int(np.hypot(*(P_ - (c - t * 0.8 * w)).T).argmin()); u = _cum(P_); n = len(P_); T = _u(P_[np.minimum(np.arange(n) + 1, n - 1)] - P_[np.maximum(np.arange(n) - 1, 0)]); r = np.abs(u - u[i]) <= max(0.25 * w, 3.0); ref = _u(T[r].sum(0)); ok = (np.abs(u - u[i]) <= 1.6 * w) & (((T @ ref) > 0.8) | r); a = b = i
    while a > 0 and ok[a - 1]: a -= 1
    while b < n - 1 and ok[b + 1]: b += 1
    P_, Q_ = P_[a:b + 1], Q_[a:b + 1]; v = Q_ - P_; L = np.hypot(*v.T); q = P_ + v / np.maximum(L, 1e-6)[:, None] * np.minimum(depth, L * cap)[:, None]; q = _clean(q)
    if len(q) < 2: return (q, None) if edge else q
    k = min(4, len(q) - 1); z = np.vstack([q[0] + _u(q[0] - q[k]) * 3 * w, q, q[-1] + _u(q[-1] - q[-1 - k]) * 3 * w]); return (z, P_) if edge else z

def width_at(E, w):
    """-> f(points): how wide the shape is there (px): twice the way to its nearest edge, the most within a third of a width round it (at a square end the stroke is no narrower than before it), and never
    less than half of w, the stroke's usual width"""
    if not hasattr(E, 'across'): E.across = 2 * cv2.distanceTransform(np.pad(E.m.astype(np.uint8), 1), cv2.DIST_L2, 5)[1:-1, 1:-1]
    r = max(int(0.35 * w), 1); d = np.maximum(cv2.dilate(E.across, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))), 0.5 * w)
    return lambda q: d[np.clip(np.round(q[..., 1]).astype(int), 0, E.H - 1), np.clip(np.round(q[..., 0]).astype(int), 0, E.W - 1)]

def inner(t, whole, w, closed=False):
    """How far a place t along a stroke of this length lies inside it: 0 at its ends (serifs, flared and square ends: a stitch there is as long as the end is wide, and still goes across the stroke), 1 from
    1.75 stroke widths on: there a stitch much longer than the stroke is wide lies along it"""
    return np.ones(np.shape(t)) if closed else np.clip((np.minimum(t, whole - t) / max(w, 1e-6) - 1.0) / 0.75, 0, 1)

def _price(off, ratio, long_):
    """What a stitch costs that is laid like this, after how hand punchers lay them (282 letters with bends of 18 hand-punched typefaces, 47,000 places). off: degrees off the square to its two edges:
    up to 25 nearly free - they lean stitches to spread a turn, half of theirs are 7 or more off, a tenth more than 26 -, beyond 45 dear (one in fifty), beyond 60 as good as never (3 in a thousand);
    ratio: how far the inner edge goes on against the outer one: below a third 3 in a hundred, standing still never; long_: its length over the width of the stroke there (away from the ends of strokes
    hardly any of theirs is longer than 1.3 widths)"""
    return np.maximum(np.interp(off, (0, 10, 20, 30, 40, 52, 90), (0, 0.05, 0.3, 1.0, 2.2, 4.0, 6.0)), np.interp(long_, (1.05, 1.3, 1.6, 2.0, 2.5, 3.5), (0, 0.6, 2.0, 3.5, 5.0, 7.0))) + np.interp(ratio, (0, 0.15, 0.3, 0.4, 0.5, 0.64, 1.0), (6.5, 4.5, 2.2, 1.0, 0.45, 0.1, 0.0))

def pair(A, B, w, step=2.0, closed=False, wide=None, most=2.0, ink=None):
    """The stitches between two rails (lines of points that run the same way): every stitch at the same angle to both edges, across the stroke and not along it, and the turning spread over so much of the
    stroke that all in all it is laid the way hand punchers lay it (_price): neither do the stitches stand still on the inner side of a bend, nor do they lean over far in the straight parts beside it.
    wide(points) -> the width of the stroke at these places (px); without it a stitch may be as long as the squareness to its two ends allows (the spine of a bold S filled from its left bow to its right
    one: square to both bows, and along the spine). ink: the mask of the shape: a stitch that leaves it (across the inner corner of a serif) is not wanted. -> PL, PR"""
    A, B = _clean(A), _clean(B); sa, sb = _cum(A), _cum(B); la, lb = sa[-1], sb[-1]
    if la < 1e-6 or lb < 1e-6: n = max(int(max(la, lb) / step), 1) + 1; return RL._resample_n(A, n), RL._resample_n(B, n)
    na, nb = max(int(math.ceil(la / 2.0)), 2) + 1, max(int(math.ceil(lb / 2.0)), 2) + 1; ua, ub = np.linspace(0, la, na), np.linspace(0, lb, nb); a, b = _at(A, sa, ua), _at(B, sb, ub); r = max(1.5, 0.15 * w)
    way_ = lambda p, s, u, l: _u(_at(p, s, np.minimum(u + r, l)) - _at(p, s, np.maximum(u - r, 0))); ta, tb = way_(A, sa, ua, la), way_(B, sb, ub, lb)
    V = b[None] - a[:, None]; L = np.hypot(V[..., 0], V[..., 1]); q = ((ta[:, None] + tb[None]) * V).sum(2) / (2 * np.maximum(L, 2.0)); c = q ** 2 + 0.04 * (L / w) ** 2
    if wide is not None: c = c + 0.4 * np.clip(L / wide((a[:, None] + b[None]) / 2) - 1.15, 0, 3.0) ** 2 * inner((ua[:, None] + ub[None]) / 2, (la + lb) / 2, w, closed)
    D = np.full((na, nb), np.inf); F = np.zeros((na, nb), np.int8); D[0, 0] = 0.0; ka = la / (na - 1); kb = lb / (nb - 1); pen = 0.01
    for k in range(1, na + nb - 1):
        i = np.arange(max(0, k - nb + 1), min(na, k + 1)); j = k - i; x = np.full(len(i), np.inf); f = np.zeros(len(i), np.int8); ci = c[i, j]
        v = np.where((i > 0) & (j > 0), D[i - 1, j - 1] + ci * (ka + kb), np.inf); x = v; f[:] = 0
        v = np.where(i > 0, D[i - 1, j] + (ci + pen) * ka, np.inf); z = v < x; x = np.where(z, v, x); f[z] = 1
        v = np.where(j > 0, D[i, j - 1] + (ci + pen) * kb, np.inf); z = v < x; x = np.where(z, v, x); f[z] = 2; D[i, j] = x; F[i, j] = f
    i, j = na - 1, nb - 1; way = [(i, j)]
    while i or j: f = F[i, j]; i, j = (i - 1, j - 1) if f == 0 else (i - 1, j) if f == 1 else (i, j - 1); way.append((i, j))
    way = np.array(way[::-1]); x, y = ua[way[:, 0]], ub[way[:, 1]]; t = (x + y) / 2; n = max(int(t[-1] / 1.0), 8); g = np.linspace(0, t[-1], n + 1); dl = np.interp(g, t, x - y); dx = t[-1] / n; best = None; low = None; sg = (0.55 if closed else 0.25) * w
    def cost(x, y):
        """What the stitches from the places x of A to y of B are worth, all in all"""
        p, z = _at(A, sa, x), _at(B, sb, y); v = z - p; l = np.hypot(*v.T); e, f = way_(A, sa, x, la), way_(B, sb, y, lb); off = np.degrees(np.arcsin(np.clip(np.abs(((e + f) * v).sum(1)) / np.maximum(2 * l, 2.0), 0, 1))); i, j = np.diff(x), np.diff(y); k = np.maximum(i, j)
        out = 0.0
        if ink is not None: q = (p[None] + np.linspace(0.08, 0.92, 9)[:, None, None] * v[None]).round().astype(int); out = 6.0 * (~ink[np.clip(q[..., 1], 0, ink.shape[0] - 1), np.clip(q[..., 0], 0, ink.shape[1] - 1)]).mean(0)[1:]
        return float(((_price(off, 1.0, 1.0 + (l / wide((p + z) / 2) - 1.0) * inner((x + y) / 2, (la + lb) / 2, w, closed) if wide is not None else np.ones(len(l)))[1:] + out) * k + _price(0.0, np.minimum(i, j) / np.maximum(k, 1e-6), 1.0) * k).sum() / max(k.sum(), 1e-6))
    if closed: tr = (la - lb) / t[-1] * g; dl = dl - tr; dl[-1] = dl[0]
    while True:                                                      # the turning spread over more and more of the stroke
        r = int(math.ceil(3 * sg / dx)); k_ = np.exp(-0.5 * (np.arange(-r, r + 1) * dx / sg) ** 2); k_ /= k_.sum()
        if closed: z = np.concatenate([np.tile(dl[:-1], int(math.ceil(r / n)))[-r:], dl, np.tile(dl[1:], int(math.ceil(r / n)))[:r]])
        else:
            z = dl
            while len(z) < n + 1 + 2 * r: m_ = min(len(z) - 1, r); z = np.concatenate([2 * z[0] - z[1:m_ + 1][::-1], z, 2 * z[-1] - z[-1 - m_:-1][::-1]])
            o = (len(z) - (n + 1)) // 2; z = z[o - r:o + n + 1 + r]
        v = np.convolve(z, k_, 'valid')
        if not closed: v = v + np.linspace(dl[0] - v[0], dl[-1] - v[-1], n + 1)
        if closed: v = v + tr
        if closed: best = v; break
        x, y = np.maximum.accumulate(np.clip(g + v / 2, 0, la)), np.maximum.accumulate(np.clip(g - v / 2, 0, lb)); x[-1], y[-1] = la, lb; k = cost(x, y) + 0.02 * sg / w
        if low is None or k < low - 1e-9: low, best = k, (x, y)
        if sg >= most * w: break
        sg += 0.15 * w
    if closed:
        x, y = np.maximum.accumulate(g + best / 2), np.maximum.accumulate(g - best / 2); s = np.concatenate([[0], np.cumsum(np.maximum(np.diff(x), np.diff(y)))]); m = max(int(math.ceil(s[-1] / step)), 8); h = np.linspace(0, s[-1], m + 1); PL, PR = _at(A, sa, np.interp(h, s, x) % la), _at(B, sb, np.interp(h, s, y) % lb); PL[-1], PR[-1] = PL[0], PR[0]; return PL, PR
    x, y = best; s = np.concatenate([[0], np.cumsum(np.maximum(np.diff(x), np.diff(y)))]); m = max(int(math.ceil(s[-1] / step)), 2); h = np.linspace(0, s[-1], m + 1); return _at(A, sa, np.interp(h, s, x)), _at(B, sb, np.interp(h, s, y))
