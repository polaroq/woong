"""From the strokes of a character laid on the drawing (strokefit.py) to the satin columns it is sewn with.

The rules (measured on hand-made embroidery letters and read from punchers and makers, see research_notes):
  one column per written stroke; a bend, a right angle or a hook inside a stroke is turned in the column, a turn sharper than
  `cut_deg` is cut: the next piece starts with its own full end over the foot of the one before
  two strokes that cross: the one written later runs through, the other is two halves that stop at its sides
  a stroke that ends at another one stops there and is sewn before it; where two strokes share a corner the upright fills it
  a loop is one column that runs over itself"""
import math, numpy as np, cv2
from scipy.interpolate import CubicSpline
from . import strokefit as SF, ownrails as OR, walk as WK

def _u(v): return v / np.maximum(np.hypot(v[..., 0], v[..., 1]), 1e-9)[..., None]
def _cum(p): return np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])

def line(F, k, step=2.0):
    """The middle of stroke k: a smooth line through its control points, its corners stay corners. -> dict(C, H, T, cor: samples that are corners, closed)"""
    M, P, h = F['M'], F['P'], F['h']; v = M.nb[k]; q, w = P[v], h[v]
    if M.closed[k]:
        q, w = np.vstack([q, q[:1]]), np.append(w, w[0]); s = _cum(q); f, g = CubicSpline(s, q, bc_type='periodic'), CubicSpline(s, w, bc_type='periodic'); n = max(12, int(s[-1] / step)); t = np.linspace(0, s[-1], n + 1); C = f(t); return dict(C=C, H=g(t), T=_u(f(t, 1)), cor=[], closed=True, k=k)
    c = np.flatnonzero(M.cor[k]); C, H, T, cor = [], [], [], []; n0 = 0
    for a, b in zip(c, c[1:]):
        x, y = q[a:b + 1], w[a:b + 1]; s = _cum(x)
        if s[-1] < 1e-6: continue
        n = max(2, int(round(s[-1] / step))); t = np.linspace(0, s[-1], n + 1)
        if len(x) > 2: f = CubicSpline(s, x, bc_type='natural'); X, D = f(t), _u(f(t, 1))
        else: X = x[0] + (x[1] - x[0]) * (t / s[-1])[:, None]; D = np.repeat(_u(x[1] - x[0])[None], n + 1, 0)
        if C: cor.append(n0 - 1); C[-1], H[-1], T[-1] = C[-1][:-1], H[-1][:-1], T[-1][:-1]; n0 -= 1; cor[-1] = n0      # (the corner itself belongs to the part after it)
        C.append(X); H.append(np.interp(t, s, y)); T.append(D); n0 += len(X)
    return dict(C=np.vstack(C), H=np.concatenate(H), T=np.vstack(T), cor=cor, closed=False, k=k)

def turn_at(L, i):
    """How far the stroke turns at its corner i (degrees), taken a third of its width before and after"""
    r = max(3, int(round(0.35 * 2 * float(np.median(L['H'])) / max(float(np.median(np.hypot(*np.diff(L['C'], axis=0).T))), 1e-6)))); n = len(L['C']); a = _u(L['C'][i] - L['C'][max(i - r, 0)]); b = _u(L['C'][min(i + r, n - 1)] - L['C'][i]); return math.degrees(math.acos(float(np.clip(a @ b, -1, 1))))

def corners(L):
    """Corners less than nine tenths of a width apart are one: the middle one of them"""
    g = max(2, int(0.9 * 2 * float(np.median(L['H'])) / max(float(np.median(np.hypot(*np.diff(L['C'], axis=0).T))), 1e-6))); out = []
    for c in L['cor']:
        if out and c - out[-1][-1] < g: out[-1].append(c)
        else: out.append([c])
    return [int(round(np.mean(v))) for v in out]

def unstub(E, L):
    """What lies behind the last corner (or before the first) and does not lead out of the width of the stroke before it is no part of the letter's shape: the character is usually
    written with a tick there, the drawing has none - no ink lies farther out that way than the stroke is wide"""
    n = len(L['C']); C = L['C']; st = max(float(np.median(np.hypot(*np.diff(C, axis=0).T))), 1e-6); h = float(np.median(L['H'])); a, b = 0, n - 1; v = L['cor']
    def tick(i, j): s = abs(j - i) * st; return s < h or s < 1.7 * h and not E.has(C[i] + _u(C[j] - C[i]) * 1.35 * h)      # from the corner i to the end j
    if v and not L['closed']:
        if v[-1] * st > 2 * h and tick(v[-1], n - 1): b = v[-1]
        if (n - 1 - v[0]) * st > 2 * h and tick(v[0], 0): a = v[0]
    if (a, b) == (0, n - 1): return L
    return dict(L, C=L['C'][a:b + 1], H=L['H'][a:b + 1], T=L['T'][a:b + 1], cor=[c - a for c in v if a < c < b])

def labels(E):
    """Which separate piece of ink every place belongs to; beside the ink: the nearest one"""
    n, lb = cv2.connectedComponents(E.m.astype(np.uint8), connectivity=8); d, i = cv2.distanceTransformWithLabels((lb == 0).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); t = np.zeros(int(i.max()) + 1, int); ok = lb > 0; t[i[ok]] = lb[ok]; return t[i], d

def apart(E, L):
    """Strokes and the separate pieces of ink: a stroke that a typeface draws in two pieces becomes two; what of a middle line lies on ink that is another stroke's,
    beyond a gap, is left out, and what sticks out of the ink at an end"""
    lb, d = labels(E); at = []
    for l in L: q = np.round(l['C']).astype(int); x, y = np.clip(q[:, 0], 0, E.W - 1), np.clip(q[:, 1], 0, E.H - 1); at.append((lb[y, x], d[y, x] + np.hypot(l['C'][:, 0] - x, l['C'][:, 1] - y)))
    own = [np.bincount(v[f < 1.0], minlength=int(lb.max()) + 1) for v, f in at]; main = [int(o.argmax()) if o.any() else 0 for o in own]; out = []
    for k, l in enumerate(L):
        v, f = at[k]
        if l['closed'] or not own[k].any(): out.append(l); continue
        for c in [main[k]] + [int(c) for c in np.flatnonzero(own[k] >= 8) if c != main[k] and all(main[j] != c for j in range(len(L)) if j != k)]:
            ok = np.flatnonzero((v == c) & (f < 2.5))
            if len(ok) < 4: continue
            g = np.split(ok, np.flatnonzero(np.diff(ok) > 1) + 1); r = max(g, key=len) if c != main[k] else ok; a, b = int(r[0]), int(r[-1])
            if b - a >= 3: out.append((a, dict(l) if (a, b) == (0, len(v) - 1) else _part(l, a, b) | dict(L=None)))
        z = [q for q in out if isinstance(q, tuple)]; out = [q for q in out if not isinstance(q, tuple)] + [q[1] for q in sorted(z, key=lambda q: q[0])]
    return out

def onward(E, L, step=2.0):
    """A stroke whose ink goes on beyond its end, with no other stroke there, runs on to the end of that ink, in the middle between its two edges (a long thin tip; a bar
    that goes on behind the upright it seemed to end at)"""
    cov = np.zeros((len(L),) + E.m.shape, bool)
    for i, l in enumerate(L):
        im = np.zeros(E.m.shape, np.uint8); N = np.stack([-l['T'][:, 1], l['T'][:, 0]], 1) * l['H'][:, None]; A, B = l['C'] + N, l['C'] - N
        for z in np.round(np.stack([A[:-1], A[1:], B[1:], B[:-1]], 1) * 16).astype(np.int32): cv2.fillConvexPoly(im, z, 1, shift=4)
        cov[i] = im > 0
    def other(i, p):
        x, y = int(round(p[0])), int(round(p[1]))
        if not (0 <= y < E.H and 0 <= x < E.W): return False
        v = cov[:, y, x].copy(); v[i] = False; return bool(v.any())
    for i, l in enumerate(L):
        if l['closed']: continue
        w = 2 * float(np.median(l['H'])); m = max(3, int(0.6 * w / step))
        for e in (1, 0):
            n = len(l['C']); C, H = (l['C'], l['H']) if e else (l['C'][::-1], l['H'][::-1]); k = min(m, n - 1); p, t = C[-1].copy(), _u(C[-1] - C[-1 - k]); h = h0 = float(np.median(H[-1 - k:])); add, ha, own, thro = [], [], 0, 0.0
            if not E.has(p): continue
            for _ in range(int(6 * w / step) + 10):
                z = p + t * step; nn = np.array([-t[1], t[0]])
                if not E.has(z): break
                if other(i, z):                                      # behind another stroke: straight on, as far as a stroke is wide
                    thro += step
                    if own or thro > 3.2 * w + 6: break
                    add.append(z); ha.append(h); p = z; continue
                a, b = E.cast(np.repeat(z[None], 2, 0), np.stack([nn, -nn]), 1.3 * w + 4)
                if not (np.isfinite(a) and np.isfinite(b)) or a + b > 2.6 * h + 3 or (thro and not own and a + b < 0.3 * w): break
                z = z + nn * float(np.clip((a - b) / 2, -0.8 * step, 0.8 * step)) * 0.6; t = _u(0.75 * t + 0.25 * _u(z - p)); h = 0.6 * h + 0.4 * (a + b) / 2; add.append(z); ha.append((a + b) / 2); p = z; own += 1
            if own * step < (0.6 if thro else 0.4) * w: continue
            add = np.array(add); ha = np.array(ha); C1 = np.vstack([C, add]); H1 = np.concatenate([H, ha]); T1 = _u(np.vstack([C1[1:] - C1[:-1], C1[-1:] - C1[-2:-1]]))
            if e: l.update(C=C1, H=H1, T=np.vstack([l['T'], T1[n:]]))
            else: l.update(C=C1[::-1], H=H1[::-1], T=np.vstack([-T1[n:][::-1], l['T']]), cor=[c + len(add) for c in l['cor']])

def lone(E, L, step):
    """A stroke that is alone in its piece of ink runs along the length of that piece, whichever way the character is usually written (the tick of ㅎ that a typeface draws as a bar)"""
    n, lb, st, cen = cv2.connectedComponentsWithStats(E.m.astype(np.uint8), connectivity=8); at = []
    for l in L: q = np.round(l['C']).astype(int); v = lb[np.clip(q[:, 1], 0, E.H - 1), np.clip(q[:, 0], 0, E.W - 1)]; v = v[v > 0]; at.append(int(np.bincount(v).argmax()) if len(v) else 0)
    for i, l in enumerate(L):
        if l['closed'] or not at[i] or at.count(at[i]) > 1 or len(l['cor']): continue
        ys, xs = np.nonzero(lb == at[i]); q = np.stack([xs, ys], 1).astype(float); hull = cv2.convexHull(q.astype(np.float32)); chord = float(np.hypot(*(l['C'][-1] - l['C'][0]))) / max(_cum(l['C'])[-1], 1e-6)
        if len(q) < 0.82 * (cv2.contourArea(hull) + cv2.arcLength(hull, True) / 2 + 1) or chord < 0.85: continue      # no bar: a shape with a bend, an opening, a hole
        z = q - q.mean(0); w, V = np.linalg.eigh(z.T @ z / len(q)); ax = V[:, 1]; t = _u(l['C'][-1] - l['C'][0])
        if w[1] < 1.55 * max(w[0], 1e-6) or abs(float(ax @ t)) > 0.8 or E.curves and sum(1 for v in E.curves if lb[tuple(np.clip(np.round(v['p'][0] - v['out'][0] * 1.5).astype(int)[::-1], 0, [E.H - 1, E.W - 1]))] == at[i]) > 1: continue      # nearly round, or it lies right already, or it has a hole
        ax = ax if (ax[0] > 0 if abs(ax[0]) > abs(ax[1]) else ax[1] > 0) else -ax; u = z @ ax; v = z @ np.array([-ax[1], ax[0]]); a, b = float(u.min()), float(u.max()); h = float(np.ptp(v)) / 2; o = q.mean(0) + np.array([-ax[1], ax[0]]) * float(v.max() + v.min()) / 2; a, b = a + min(h, 0.3 * (b - a)), b - min(h, 0.3 * (b - a)); m = max(int(round((b - a) / step)), 3); C = o + ax * np.linspace(a, b, m + 1)[:, None]
        l.update(C=C, H=np.full(m + 1, h), T=np.repeat(ax[None], m + 1, 0), cor=[])

def aim(E, L, segs, step, most=2.2, off=25.0):
    """A short stroke (a dot) runs the way its own edges run, not the way the character is usually written: a dot that a typeface draws as an upright block standing on the stroke
    below it is sewn as an upright block. -> were any turned?"""
    did = False
    for i, l in enumerate(L):
        if l['closed'] or l['cor'] or l.get('aimed'): continue
        w = 2 * float(np.median(l['H'])); n = len(l['C']); t = _u(l['C'][-1] - l['C'][0])
        if _cum(l['C'])[-1] > most * w: continue
        g = np.concatenate([q['i'] for q in segs if q['k'] == i] or [np.zeros(0, int)]).astype(int)
        if len(g) < 1.5 * w: continue
        D = E.D[g]; a = np.arctan2(D[:, 1], D[:, 0]); z = np.exp(2j * a).sum() / len(g); d = np.array([math.cos(np.angle(z) / 2), math.sin(np.angle(z) / 2)]); c = abs(float(d @ t))
        if abs(z) < 0.25 or c > math.cos(math.radians(off)): continue      # as long as wide, or it runs that way already
        d = d if d @ t > 0 else -d; nn = np.array([-d[1], d[0]]); P = E.P[g]; along = np.abs(D @ d) > 0.85
        if along.sum() < 4: continue
        v = P[along] @ nn; lo, hi = float(v[(E.O[g][along] @ nn) < 0].mean()) if ((E.O[g][along] @ nn) < 0).any() else None, float(v[(E.O[g][along] @ nn) > 0].mean()) if ((E.O[g][along] @ nn) > 0).any() else None
        if lo is None or hi is None or hi - lo < 0.3 * w: continue
        u = P @ d; m = (lo + hi) / 2; h = (hi - lo) / 2; o = nn * m; a0, a1 = float(u.min()), float(u.max())
        # its ends: where the ink ends - or, where another stroke is there, in the middle of that stroke
        cut = l['C'][0] @ d, l['C'][-1] @ d; a0 = min(a0 + min(h, 0.3 * (a1 - a0)), a1) if E.has(o + d * (a0 + 1)) and not E.has(o + d * (a0 - 3)) else min(a0, cut[0]) - 0.5 * h; a1 = max(a1 - min(h, 0.3 * (a1 - a0)), a0) if E.has(o + d * (a1 - 1)) and not E.has(o + d * (a1 + 3)) else max(a1, cut[1]) + 0.5 * h
        k = max(int(round((a1 - a0) / step)), 3); l.update(C=o + d * np.linspace(a0, a1, k + 1)[:, None], H=np.full(k + 1, h), T=np.repeat(d[None], k + 1, 0), cor=[], aimed=True); did = True
    return did

def _cross(A, B):
    """Where two lines of points cross -> [(place on A, place on B)] (fractional samples)"""
    a, b = A[:-1], np.diff(A, axis=0); c, d = B[:-1], np.diff(B, axis=0); den = b[:, None, 0] * d[None, :, 1] - b[:, None, 1] * d[None, :, 0]; den = np.where(np.abs(den) < 1e-9, 1e-9, den); q = c[None] - a[:, None]; t = (q[..., 0] * d[None, :, 1] - q[..., 1] * d[None, :, 0]) / den; u = (q[..., 0] * b[:, None, 1] - q[..., 1] * b[:, None, 0]) / den; i, j = np.nonzero((t >= 0) & (t < 1) & (u >= 0) & (u < 1)); return [(float(x + t[x, y]), float(y + u[x, y])) for x, y in zip(i, j)]

def _part(L, a, b): return dict({k: L[k] for k in ('src', 'back') if k in L}, C=L['C'][a:b + 1], H=L['H'][a:b + 1], T=L['T'][a:b + 1], cor=[c - a for c in L['cor'] if a < c < b], closed=False, k=L['k'], a=a, b=b, L=L)

def legs(L, step=2.0):
    """A stroke that turns back at a corner and runs over the ink it has just laid (the pen goes back up a stem before it draws the arch) is two: the second one begins
    where it leaves the first, and stops there at it"""
    if L['closed']: return [L]
    L['cor'] = corners(L); c = L['cor'] + [len(L['C']) - 1]; w = 2 * float(np.median(L['H']))
    for a, x in enumerate(L['cor']):
        if turn_at(L, x) < 125: continue
        p0 = c[a - 1] if a else 0; A = L['C'][p0:x + 1]; B = L['C'][x:]; d = np.hypot(*(B[:, None] - A[None]).transpose(2, 0, 1)); i = d.argmin(1); d = d.min(1); ok = np.flatnonzero(d > 0.9 * L['H'][p0:x + 1][i]); y = int(ok[0]) if len(ok) else len(B) - 1
        if y * step < 0.8 * w: continue
        one = _part(L, 0, x) | dict(L=None); 
        if len(B) - 1 - y < 0.5 * w / step: return [one]
        two = _part(L, x + y, len(L['C']) - 1) | dict(L=None); r = legs(two, step); r[0]['back'] = True; return [one] + r
    return [L]

def pieces(E, F, step=2.0, cut_deg=105.0):
    """The columns to be made: every stroke, cut where it is crossed by a later one or turns sharply.
    -> [dict(C, H, T, k: stroke, a, b: from which sample of it to which, ends: ['free' | [pieces it stops at]] * 2, L: the whole stroke)]"""
    L = apart(E, [unstub(E, line(F, k, step)) for k in range(F['M'].k)]); lone(E, L, step); onward(E, L, step); L = [q for l in L for q in legs(l, step)]
    for k, l in enumerate(L): l['src'] = l['k']; l['k'] = k
    segs, own = WK.walk(E, L)
    if aim(E, L, segs, step): segs, own = WK.walk(E, L)
    sides(E, L, segs); cuts = {k: [] for k in range(len(L))}      # stroke -> [(sample, who runs through there | None: a sharp corner)]
    for i in range(len(L)):
        for j in range(len(L)):
            if i >= j: continue
            for x, y in _cross(L[i]['C'], L[j]['C']):
                hi, hj = L[i]['H'][int(x)], L[j]['H'][int(y)]; si, sj = x * step, y * step; ei, ej = min(si, _cum(L[i]['C'])[-1] - si), min(sj, _cum(L[j]['C'])[-1] - sj); sn = abs(float(L[i]['T'][int(x)][0] * L[j]['T'][int(y)][1] - L[i]['T'][int(x)][1] * L[j]['T'][int(y)][0]))
                if L[i]['closed']: ei = 1e9
                if L[j]['closed']: ej = 1e9
                if ei > 1.35 * hj / max(sn, 0.4) and ej > 1.35 * hi / max(sn, 0.4): cuts[i].append((x, j, y))      # both go on beyond the other: a crossing
        if not L[i]['closed']:
            for c in L[i]['cor']:
                if turn_at(L[i], c) > cut_deg: cuts[i].append((float(c), None, None))
    out = []
    for k, l in enumerate(L):
        if l['closed']: out.append(dict(_part(l, 0, len(l['C']) - 1), closed=True, ends=['ring', 'ring'])); continue
        n = len(l['C']); q = sorted(cuts[k], key=lambda c: c[0]); a = 0; first = ('back', k - 1) if l.get('back') else 'end'
        for x, j, y in q + [(n - 1, 'end', None)]:
            b = int(round(x)); p = _part(l, a, max(b, a + 1)); p['ends'] = [first, ('corner', None) if j is None else ('end' if j == 'end' else ('cross', j, y))]; first = ('head', None) if j is None else ('cross', j, y) if j != 'end' else None
            if b - a >= 2: out.append(p)
            a = b
    return L, out, (own, segs)

def sides(E, L, segs):
    """On which side of its stroke every part of the outline lies (1: left of the way it runs, y downwards, -1: right)"""
    for q in segs: T = L[q['k']]['T'][q['s']]; q['sd'] = 1 if float(((-T[:, 1] * E.O[q['i']][:, 0] + T[:, 0] * E.O[q['i']][:, 1]) * np.abs((E.D[q['i']] * T).sum(1))).sum()) > 0 else -1

def around(segs, k, e, n, w, step=2.0):
    """Does the outline go round the end e of stroke k, from one side of it to the other? (the end is free then; a share of the end edge alone is a corner two strokes share)"""
    r = max(2, int(0.12 * w / step)); left = {1: False, -1: False}
    for q in segs:
        if q['k'] == k and (q['turn'][1 if q['way'] > 0 else 0] if e else q['turn'][0 if q['way'] > 0 else 1]) and ((q['s'] <= n - 1 - r).any() if e else (q['s'] >= r).any()): left[q['way']] = True
    return left[1] and left[-1]

def joints(E, L, pc, ow, flip=()):
    """What every end of every piece does: 'free' or [the pieces it stops at]. -> the corners that two strokes share: [(piece, end, piece, end)]
    flip: numbers of those corners where the other stroke is to fill it than the rule says (the more upright one)"""
    own, segs = ow; idx = {id(p): i for i, p in enumerate(pc)}
    def holder(k, s): return next((i for i, p in enumerate(pc) if p['k'] == k and p['a'] <= s <= p['b']), None)      # the piece of stroke k that has sample s
    def up(p, e):
        """How upright a piece runs towards its end e: over two widths, not at its very end (a fitted line bends there)"""
        C = p['C'] if e == 0 else p['C'][::-1]; k = min(len(C) - 1, max(3, int(np.searchsorted(_cum(C), 4 * float(np.median(p['H'])))))); return abs(float(_u(C[k] - C[0])[1]))
    def joined(a, b):
        """Is there ink all the way from a to b? (an end stops only at a stroke it touches in the drawing)"""
        n = max(int(np.hypot(*(b - a))), 2); g = a + (b - a) * np.linspace(0, 1, n)[:, None]; v = np.array([E.has(x) for x in g]); i0 = int(np.argmax(v)); return bool(v.any()) and (~v[i0:]).sum() <= 1
    near = {}
    for i, p in enumerate(pc):
        for e in (0, 1):
            z = p['ends'][e]
            if z == 'ring' or z == 'free': continue
            if isinstance(z, tuple) and z[0] == 'cross': h = holder(z[1], int(round(z[2]))); p['ends'][e] = [h] if h is not None else 'free'; continue
            if isinstance(z, tuple) and z[0] == 'corner': p['ends'][e] = [i + 1]; continue
            if isinstance(z, tuple) and z[0] == 'back': v = [j for j, q in enumerate(pc) if q['k'] == z[1]]; p['ends'][e] = [min(v, key=lambda j: np.hypot(*(pc[j]['C'] - p['C'][0]).T).min())] if v else 'free'; continue
            if isinstance(z, tuple) and z[0] == 'head': p['ends'][e] = 'free'; continue
            c = p['C'][0 if e == 0 else -1]; t = p['T'][0] * -1 if e == 0 else p['T'][-1]; h = float(p['H'][0 if e == 0 else -1]); seen = around(segs, p['k'], e, len(p['L']['C']), 2 * h); hit = []
            for j, q in enumerate(pc):
                if j == i or (q['k'] == p['k'] and (q['b'] == p['a'] or q['a'] == p['b'])): continue
                d = np.hypot(*(q['C'] - c).T); s = int(d.argmin()); hj = float(q['H'][s]); u = (c + t * 0.6 * h - q['C'][s]); inside = d[s] < 1.0 * hj or (np.hypot(*(q['C'] - (c + t * 0.5 * h)).T).min() < 1.0 * hj)
                if inside: hit.append((d[s] / hj, j, s))
            near[i, e] = (seen, sorted(hit))
    for (i, e), (seen, hit) in near.items():
        if not hit or seen: pc[i]['ends'][e] = 'free'; continue
        pc[i]['ends'][e] = [hit[0][1]]
    shared = []
    for (i, e), (seen, hit) in near.items():                          # two that stop at each other: a shared corner, the upright fills it
        z = pc[i]['ends'][e]
        if z == 'free': continue
        for j in list(z):
            for f in (0, 1):
                if isinstance(pc[j]['ends'][f], list) and i in pc[j]['ends'][f] and np.hypot(*(pc[j]['C'][0 if f == 0 else -1] - pc[i]['C'][0 if e == 0 else -1])) < 2.5 * max(pc[i]['H'].mean(), pc[j]['H'].mean()):
                    a, b = up(pc[i], e), up(pc[j], f); w = (i, e) if a > b + 0.15 or (abs(a - b) <= 0.15 and i > j) else (j, f)      # w keeps its full end
                    if len(shared) in flip: w = (j, f) if w == (i, e) else (i, e)
                    shared.append((i, e, j, f))
                    y = pc[w[0]]['ends'][w[1]]; x = j if w[0] == i else i
                    if isinstance(y, list) and x in y: y.remove(x); pc[w[0]]['ends'][w[1]] = y or 'free'
    return shared

def order(pc):
    """Sewing order: what lies under another piece before it; else as it is written"""
    left = list(range(len(pc))); out = []; under = {i: {j for z in p['ends'] if isinstance(z, list) for j in z} for i, p in enumerate(pc)}; before = {j: {i for i in under if j in under[i]} for j in left}
    while left:
        go = next((i for i in left if not (before[i] & set(left))), left[0]); out.append(go); left.remove(go)
    return out

def drawn(E, A, B):
    """The place a column takes, stitch by stitch (it may run over itself)"""
    im = np.zeros(E.m.shape, np.uint8)
    for z in np.round(np.stack([A[:-1], A[1:], B[1:], B[:-1]], 1) * 16).astype(np.int32): cv2.fillConvexPoly(im, z, 1, shift=4)
    return im > 0

def shows(E, L, pc, cols):
    """How much of every stroke, as it is written (its full length and width), shows when the letter is finished: {stroke: share}"""
    top = np.full(E.m.shape, -1, np.int16)
    for c in cols: top[drawn(E, c['PL'], c['PR'])] = pc[c['n']]['k']
    out = {}
    for k in {p['k'] for p in pc}:
        T = L[k]['T']; N = np.stack([-T[:, 1], T[:, 0]], 1) * L[k]['H'][:, None]; full = drawn(E, L[k]['C'] + N, L[k]['C'] - N) & E.m; out[k] = float((full & (top == k)).sum()) / max(int(full.sum()), 1)
    return out

def build(E, F, step=2.0, lo=3.0, short=1.7, depth=3.0, oblique=6.0, cut_deg=105.0, clean=0.004, gain=0.002, show=0.5, hole=30.0, slant=50.0):
    """-> [dict(PL, PR, closed, ends, stroke)] in sewing order. Where two strokes share a corner and the letter is not covered cleanly, it is tried whether it is if the
    other one fills that corner (the bars of a Z, not its diagonal). And no stroke disappears under the others: if less than `show` of one that shares a corner would be seen (the
    diagonal of a bold N under its two uprights: an H), the corners are given so that every stroke is seen, if that can be, and between choices that are as good the stroke written
    later lies on the one before it (N: upright, diagonal, upright). A stroke that stops at another one at less than `slant` degrees and leaves the ink beside it bare (the upright of a
    bold N, cut off along the diagonal) is not cut: it is sewn to the end of the letter, and the other one on top of it. hole: px2 of bare ink in one place that are too much"""
    F = merge(E, F); got = pieces(E, F, step, cut_deg); keep = [list(p['ends']) for p in got[1]]
    def once(flip, full):
        for p, z in zip(got[1], keep): p['ends'] = [list(x) if isinstance(x, list) else x for x in z]; p['full'] = set()
        shared = joints(E, got[0], got[1], got[2], flip)
        for i, e in full: got[1][i]['full'].add(e)
        c = _build(E, got, step, lo, short, depth, oblique); b, s, w = measure(E, c, short); return b + s, c, shared, [list(p['ends']) for p in got[1]], int(sum(a for a, _ in spots(w, hole))), w, frozenset(full)
    less = lambda t, u: t[0] < u[0] - gain or (t[4] < u[4] - hole / 2 and t[0] < u[0])      # t is covered better than u
    def make(flip):
        t = once(flip, ())
        if t[0] <= clean and not t[4]: return t
        for i, p in enumerate(got[1]):
            for e in (0, 1):
                z = t[3][i][e]
                if not isinstance(z, list) or not t[5].any(): continue
                C = p['C']; c = C[-1 if e else 0]; w = 2 * float(np.median(p['H'])); d = _u(c - C[max(len(C) - 1 - int(w / step), 0)] if e else c - C[min(int(w / step), len(C) - 1)]); o = got[1][z[0]]; j = int(np.hypot(*(o['C'] - c).T).argmin()); u = o['T'][j]
                y, x = np.nonzero(t[5]); g = np.stack([x, y], 1) - c; on = g @ d; by = np.abs(g @ np.array([-d[1], d[0]]))
                if abs(float(d[0] * u[1] - d[1] * u[0])) >= math.sin(math.radians(slant)):
                    if not ((on > 0) & (on < 2.5 * w) & (by < 0.5 * w)).sum() >= hole / 3: continue      # (or the ink goes on beyond the stroke it stops at: the upright of a 4 that has a foot)
                elif float(np.hypot(*g.T).min()) > 1.5 * w: continue
                n = once(flip, t[6] | {(i, e)})
                if less(n, t): t = n
        return t
    best = make(()); flip = set()
    if (best[0] > clean or best[4]) and best[2]:
        for k in range(len(best[2])):
            t = make(flip | {k})
            if less(t, best): best = t; flip.add(k)
    if best[2] and len(best[2]) <= 6:
        at = {got[1][x]['k'] for i, _, j, _ in best[2] for x in (i, j)}; seen = lambda t: min(v for k, v in shows(E, got[0], got[1], t[1]).items() if k in at)
        def late(t):                                                 # corners where the stroke written earlier lies on the later one
            on = lambda i, e, j: isinstance(t[3][i][e], list) and j in t[3][i][e]      # (piece i ends under piece j)
            return sum(on(j, f, i) if i < j else on(i, e, j) for i, e, j, f in t[2])
        low = seen(best)
        if low < show:
            v = [(low, best)]
            for x in range(2 ** len(best[2])):
                fl = {k for k in range(len(best[2])) if x >> k & 1}
                if fl == flip: continue
                t = make(fl)
                if t[0] <= max(best[0], clean) and t[4] <= best[4]: v.append((seen(t), t))      # (and none that leaves the point of a stroke sticking out beside the one that lies on it)
            m = max(q[0] for q in v)
            if m >= show: best = min((q for q in v if q[0] >= max(m - 0.05, show)), key=lambda q: (late(q[1]), -q[0]))[1]      # (where no choice does it the usual one stays: a bold M is two uprights and a small v between them)
    for p, z in zip(got[1], best[3]): p['ends'] = z
    return mend(E, best[1], short, hole), got[1]

def _build(E, got, step, lo, short, depth, oblique):
    L, pc, ow = got; own, segs = ow; Q = []
    for p in pc:
        C, H, T = p['C'], p['H'], p['T']; v = [q for q in segs if q['k'] == p['k']]; a = p['a']
        if p['closed']:                                              # a ring begins where both its edges are its own
            n = len(C) - 1; fr = np.zeros((2, n), bool)
            for q in v: fr[0 if q['sd'] > 0 else 1][q['s'] % n] = True
            fr = np.array([cv2.morphologyEx(np.concatenate([x, x, x]).astype(np.uint8)[None], cv2.MORPH_CLOSE, np.ones((1, 5), np.uint8))[0][n:2 * n] > 0 for x in fr]); ok = [all(fr[r][(i + d) % n] for r in (0, 1) for d in range(-3, 4)) for i in range(n)]; a = min((i for i in range(n) if ok[i]), key=lambda i: min(i, n - i), default=0); C, H, T = (np.concatenate([np.roll(x[:-1], -a, 0), np.roll(x[:-1], -a, 0)[:1]]) for x in (C, H, T))
        Q.append(OR.Piece(C, H, T, v, a, p['closed'], p['cor'], own == p['k'], (p['a'] == 0, p['b'] == len(p['L']['C']) - 1)))
    def way(q, e):
        k = max(2, int(round(0.45 * q.w / step))); c = q.C; k = min(k, len(c) - 1); return _u(c[-1] - c[-1 - k]) if e else _u(c[0] - c[k])
    def one(i, done):
        p, q = pc[i], Q[i]; X = {sd: OR._model(q, sd) for sd in (1, -1)}
        if p['closed']:
            S = OR.side_paths(E, q, step, ()); P = {sd: (np.vstack([S[sd]['p'], S[sd]['p'][:1]]) if S[sd] is not None else X[sd]) for sd in (1, -1)}
            return OR.pair(P[1], P[-1], q.w, step, True)
        t = [way(q, 0), way(q, 1)]; free = [p['ends'][e] == 'free' or e in p.get('full', ()) for e in (0, 1)]; tp = [OR.tip_of(E, q, e, t[e]) if free[e] else None for e in (0, 1)]; S = OR.side_paths(E, q, step, tp); P = {sd: (S[sd]['p'] if S[sd] is not None else X[sd]) for sd in (1, -1)}
        for sd in (1, -1):                                           # where no own edge is left towards an end the edge goes on as the middle line does
            if S[sd] is None: continue
            s0, s1 = S[sd]['s']
            if not S[sd]['tip'][0] and s0 > 0.6 * q.w / step and not free[0]: m = X[sd][:s0 + 1]; P[sd] = np.vstack([(m + (P[sd][0] - m[-1]))[:-1], P[sd]])
            if not S[sd]['tip'][1] and len(q.C) - 1 - s1 > 0.6 * q.w / step and not free[1]: m = X[sd][s1:]; P[sd] = np.vstack([P[sd], (m + (P[sd][-1] - m[0]))[1:]])
        for e in (1, 0):
            for sd in P:
                if S[sd] is not None: S[sd]['p'] = P[sd]
            if free[e]: z = OR.free_end(E, q, S, e, t[e], tp[e], X, short, lo, step)
            else:
                z = {sd: (P[sd] if e else P[sd][::-1]) for sd in P}; c = q.C[-1 if e else 0]
                if done is not None:
                    for m in p['ends'][e]:
                        A, B = done[m]; cm = (A + B) / 2; j = int(np.hypot(*(cm - c).T).argmin()); u = _u(cm[min(j + 3, len(cm) - 1)] - cm[max(j - 3, 0)]); an = math.degrees(math.asin(min(abs(float(t[e][0] * u[1] - t[e][1] * u[0])), 1.0))); ln, ed = OR.under_line(A, B, c, t[e], oblique if an < 35 else depth, q.w, True); z = OR.stop_end(E, q, z, S, e, t[e], ln, X, 3 * q.w + 10, ed); break
            P = {sd: (z[sd] if e else z[sd][::-1]) for sd in z}
        return OR.pair(P[1], P[-1], q.w, step, wide=OR.width_at(E, q.w), ink=E.m)
    done = {}; left = set(range(len(pc))); stops = [[j for z in p['ends'] if isinstance(z, list) for j in z] for p in pc]
    while left:
        go = [i for i in sorted(left) if not any(j in left for j in stops[i])]
        if not go: i = max(left); go = [i]; [done.setdefault(j, one(j, None)) for j in stops[i] if j not in done]
        for i in go: done[i] = one(i, done)
        left -= set(go)
    done = {i: v if v is None or pc[i]['closed'] else inside(E, *v) for i, v in done.items()}
    return [dict(PL=done[i][0], PR=done[i][1], closed=pc[i]['closed'], ends=pc[i]['ends'], stroke=L[pc[i]['k']]['src'], n=i) for i in order(pc) if done[i] is not None]

def spots(w, hole):
    """The bare places that are too large, largest first: [(px2, mask)]; w: as measure() gives them (a thread's width taken off all round, so half of `hole` counts)"""
    n, lb, st, _ = cv2.connectedComponentsWithStats(np.asarray(w).astype(np.uint8), connectivity=8); return [(int(st[j, 4]), lb == j) for j in sorted(range(1, n), key=lambda j: -st[j, 4]) if st[j, 4] >= hole / 2]

def mend(E, cols, short, hole, rounds=3):
    """What is still bare between the columns goes to the one it lies beside: its side is moved out over the place, or its end carried on over it - whichever has to go less far. It never leaves
    the letter, and the side comes back evenly (no faster than it goes along)"""
    for _ in range(rounds):
        sp = spots(measure(E, cols, short)[2], hole)
        if not sp: break
        cov = np.zeros(E.m.shape, bool)
        for c in cols: cov |= drawn(E, c['PL'], c['PR'])
        n_, lb = cv2.connectedComponents((E.m & ~cov).astype(np.uint8)); did = False
        for _, w in sp:
            y, x = np.nonzero(lb == np.bincount(lb[w]).argmax()) if lb[w].any() else np.nonzero(w); G = np.stack([x, y], 1).astype(float); y, x = np.nonzero(w); core = np.stack([x, y], 1).astype(float); best = None
            for i, c in enumerate(cols):
                for a, b in (('PL', 'PR'), ('PR', 'PL')):
                    A, B = c[a], c[b]; u = _u(A - B); k = np.hypot(*(A[None] - core[:, None]).transpose(2, 0, 1)).argmin(1); v = core - A[k]; t = (v * u[k]).sum(1); lat = np.abs(v[:, 0] * u[k][:, 1] - v[:, 1] * u[k][:, 0]); ok = (t > -1.5) & (lat < 2.5)
                    if ok.mean() < 0.6: continue
                    q = (float(t[ok].max()) + 20 * (1 - float(ok.mean())), i, a, None)
                    if best is None or q[0] < best[0]: best = q
                if c['closed']: continue
                for e in (0, 1):
                    A, B = c['PL'][-1 if e else 0], c['PR'][-1 if e else 0]; r = _u(B - A); L = float(np.hypot(*(B - A))); m = (A + B) / 2; j = min(4, len(c['PL']) - 1); f = m - (c['PL'][-1 - j] + c['PR'][-1 - j]) / 2 if e else m - (c['PL'][j] + c['PR'][j]) / 2; d = np.array([-r[1], r[0]]); d = d if float(d @ f) >= 0 else -d
                    t = (core - A) @ d; lat = (core - A) @ r; ok = (t > -1.5) & (lat > -1.5) & (lat < L + 1.5)
                    if ok.mean() < 0.6: continue
                    q = (float(t[ok].max()) + 20 * (1 - float(ok.mean())), i, e, d)
                    if best is None or q[0] < best[0]: best = q
            if best is None: continue
            _, i, a, d = best; c = cols[i]
            if d is None:
                b = 'PR' if a == 'PL' else 'PL'; A, B = c[a], c[b]; u = _u(A - B); k = np.hypot(*(A[None] - G[:, None]).transpose(2, 0, 1)).argmin(1); v = G - A[k]; t = (v * u[k]).sum(1); lat = np.abs(v[:, 0] * u[k][:, 1] - v[:, 1] * u[k][:, 0]); ok = (t > 0) & (lat < 2.5); out = np.zeros(len(A)); np.maximum.at(out, k[ok], t[ok] + 1.0)
                hit = np.flatnonzero(out > 0)
                if not len(hit): continue
                out[hit[0]:hit[-1] + 1] = np.maximum(out[hit[0]:hit[-1] + 1], np.interp(np.arange(hit[0], hit[-1] + 1), hit, out[hit])); ds = np.hypot(*np.diff((A + B) / 2, axis=0).T)
                for _r in range(2 if c['closed'] else 1):            # (a ring: its last stitch is its first)
                    if c['closed']: out[0] = out[-1] = max(out[0], out[-1])
                    for g, st in ((range(1, len(A)), -1), (range(len(A) - 2, -1, -1), 1)):
                        for j in g: out[j] = max(out[j], out[j + st] - ds[min(j, j + st)])
                for j in np.flatnonzero(out > 0):                    # as far as there is ink
                    z = np.arange(1, int(math.ceil(out[j])) + 1); ink = np.array([E.has(A[j] + u[j] * q) for q in z]); out[j] = out[j] if ink.all() else max(float(z[int(np.argmin(ink))]) - 1.0, 0.0)
                new = A + u * out[:, None]
            else:
                A, B = c['PL'][-1 if d is not None and a else 0], c['PR'][-1 if a else 0]; t = (core - A) @ d; far = float(t.max()) + 1.0; n = max(int(math.ceil(far / 2.0)), 1); add = d * (np.arange(1, n + 1) * far / n)[:, None]; P = {}
                for s_, o in (('PL', A), ('PR', B)):
                    z = o + add; ink = [E.has(q) for q in z]; g = next((j for j, v in enumerate(ink) if not v), n); z[g:] = z[g - 1] if g else o; P[s_] = np.vstack([c[s_], z]) if a else np.vstack([z[::-1], c[s_]])
                new = None
            t = dict(c, **({a: new} if new is not None else P)); trial = cols[:i] + [t] + cols[i + 1:]
            if measure(E, trial, short)[0] < measure(E, cols, short)[0] - 1e-6: cols = trial; did = True
        if not did: break
    return cols

def inside(E, A, B, tol=1.5):
    """A stroke is solid: a stitch that begins or ends beside the ink, or gets to it only across open ground (the edge of a stroke that is hidden for the most part is only a
    guess), is cut to the ink its middle lies in"""
    A, B = A.copy(), B.copy(); v = B - A; L = np.hypot(*v.T); near = cv2.dilate(E.m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0      # (a stitch along an edge lies on ink, whichever side of the last row of points it is)
    for i in np.flatnonzero(L > 3):
        n = int(math.ceil(L[i])) + 1; t = np.linspace(0, 1, n); q = np.round(A[i] + v[i] * t[:, None]).astype(int); ok = (q[:, 0] >= 0) & (q[:, 1] >= 0) & (q[:, 0] < E.W) & (q[:, 1] < E.H); ink = np.zeros(n, bool); ink[ok] = near[q[ok, 1], q[ok, 0]]
        if ink[int(tol):n - int(tol)].all(): continue
        g = np.flatnonzero(np.diff(np.concatenate([[0], ink.astype(np.int8), [0]]))).reshape(-1, 2)      # the parts of it on ink: from, to
        if not len(g): continue
        k = next((k for k, (a, b) in enumerate(g) if a <= n // 2 < b), int(np.argmax(g[:, 1] - g[:, 0]))); a, b = g[k]; b -= 1
        while k and g[k][0] - g[k - 1][1] <= tol: k -= 1; a = g[k][0]
        k = int(np.flatnonzero(g[:, 1] - 1 == b)[0])
        while k + 1 < len(g) and g[k + 1][0] - g[k][1] <= tol: k += 1; b = g[k][1] - 1
        if a > tol: A[i] = A[i] + v[i] * t[a]
        if n - 1 - b > tol: B[i] = B[i] - v[i] * (1 - t[b])
    return A, B

def merge(E, F):
    """Two strokes of the character that the drawing makes with one (the two uprights in the middle of a narrow doubled consonant): the one that lies on the other is left out"""
    M = F['M']; c = SF.cover_each(F, E.m.shape); K = len(c); f = c.reshape(K, -1).astype(np.float32); O = f @ f.T; a = np.maximum(np.diag(O), 1); gone = set()
    for i in range(K):
        for j in range(K):
            if i != j and i not in gone and j not in gone and O[i, j] > 0.7 * a[i] and a[i] <= a[j] * 1.05 and min(a[i], a[j]) > 0.5 * max(a[i], a[j]): gone.add(i)
    if not gone: return F
    keep = [k for k in range(K) if k not in gone]
    class N: pass
    n = N(); n.k = len(keep); n.nb = [M.nb[k] for k in keep]; n.closed = [M.closed[k] for k in keep]; n.cor = [M.cor[k] for k in keep]; n.of = keep; return dict(F, M=n)

def lying(E, cols, over=1.3):
    """The share of the stitching that lies along a stroke instead of across it (the spine of an S filled from its left bow to its right one): stitches longer than `over` times the stroke is wide where
    their middle lies, away from its ends (ownrails.inner)"""
    D = cv2.distanceTransform(np.pad(E.m.astype(np.uint8), 1), cv2.DIST_L2, 5)[1:-1, 1:-1]; tot = bad = 0.0
    for c in cols:
        A, B = c['PL'], c['PR']; C = (A + B) / 2; s = _cum(C)
        if s[-1] < 4: continue
        n = max(int(s[-1] / 2), 3); at = np.linspace(0, s[-1], n); a, b = (np.stack([np.interp(at, s, X[:, k]) for k in (0, 1)], 1) for X in (A, B)); m = np.round((a + b) / 2).astype(int); w = 2 * D[m[:, 1].clip(0, E.H - 1), m[:, 0].clip(0, E.W - 1)]
        u = float(np.median(w)); r = max(int(0.35 * u), 1); w = np.array([w[max(i - r, 0):i + r + 1].max() for i in range(n)]); l = np.hypot(*(a - b).T); e = np.interp(at, s, (_cum(A) + _cum(B)) / 2)      # (r: near a square end the stroke is no narrower than before it)
        tot += float(l.sum()); bad += float((l * OR.inner(e, e[-1], u, c.get('closed')))[(l > over * w) & (l > 4)].sum())
    return bad / max(tot, 1e-6)

def doubled(E, cols):
    """The share of the letter that more than one column covers (hand punchers: half a hundredth in the middle, below 0.04 in nine letters of ten, 0.09 in 99 of 100: strokes meet, they do not run on inside each other)"""
    n = np.zeros(E.m.shape, np.uint8)
    for c in cols: n += drawn(E, c['PL'], c['PR'])
    return float(((n > 1) & E.m).sum() / max(int(E.m.sum()), 1))

def measure(E, cols, slack=0.0):
    """-> (share of the ink left bare, share laid beside it, where it is bare). slack: gaps up to so wide beside a column count as covered (a thread is wider than its line, and
    a free end stops a little before the drawn end on purpose)"""
    cov = np.zeros(E.m.shape, bool)
    for c in cols: cov |= drawn(E, c['PL'], c['PR'])
    k3 = np.ones((3, 3), np.uint8); ink = max(int(E.m.sum()), 1); wide = cv2.distanceTransform((~cov).astype(np.uint8), cv2.DIST_L2, 5) <= slack if slack >= 1 else cov; bare = cv2.erode((E.m & ~wide).astype(np.uint8), k3); spill = cv2.erode((cov & ~E.m).astype(np.uint8), k3); return float(bare.sum()) / ink, float(spill.sum()) / ink, bare > 0
