"""The satin columns of line work: outlines, folds, stripes, feathers. Every column's two rails ARE the smooth outline of the drawing.

strokes.py reads the drawn shape as strokes that meet (which one runs through, which one ends there). This module gives every
stroke its own part of the outline and makes the column from it, the way a digitizer sets the points along the drawn edge:
  owners    the circle that fits in the ink at a place of a stroke touches the outline at that stroke's own edge: so every point
            of the outline belongs to one side of one stroke, and the edges change hands exactly in the notch where two strokes meet
  sides     what belongs to one side of a stroke, joined across the mouths of the strokes that end there, is its rail
  ends      a free end follows the outline to its tip; an end that stops at another stroke runs in under it to its middle, its last
            stitch parallel to that stroke; an end at a solid area runs on into it
  stitches  between the rails at the same angle to both, turning evenly (lettering/ownrails.py: the letters are made the same way)
Lengths are px of the raster (10 per mm)."""
import math, numpy as np
from scipy.spatial import cKDTree
import rails as RL
from lettering import ownrails as OR
STEP = 2.0

def _u(v): return v / np.maximum(np.hypot(v[..., 0], v[..., 1]), 1e-9)[..., None]
def _cum(p): return np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]) if len(p) > 1 else np.zeros(1)

def owners(E, B, k_near=32):
    """Which branch each point of the outline belongs to, and which of its skeleton points. The circle at skeleton point q (radius h) touches the outline at p if
    |p - q| = h, and no other circle reaches as far: the owner has the least |p - q| - h. (A corner lies outside all circles, by a part of the radius; what lies farther
    out belongs to none of these branches.) -> branch (n,) or -1, index into B[b]['xy'] (n,)"""
    P, h, b, i = [], [], [], []
    if not len(B) or not len(E.P): return np.full(len(E.P), -1), np.zeros(len(E.P), int)
    for n, x in enumerate(B): m = len(x['xy']); P.append(x['xy']); h.append(x['h']); b.append(np.full(m, n)); i.append(np.arange(m))
    P, h, b, i = np.vstack(P), np.concatenate(h), np.concatenate(b), np.concatenate(i); T = cKDTree(P); k = min(k_near, len(P)); best = np.full(len(E.P), np.inf); at = np.zeros(len(E.P), int)
    q = E.P - E.O * 0.5; ask = np.arange(len(q)); hmax = float(h.max())
    while len(ask):                                                  # the nearest points of the skeleton, and more of them where a wide circle farther off could still reach as far
        more = []
        for a in np.array_split(ask, len(ask) * k // 4000000 + 1):   # a big picture has more points than the memory can hold at once
            d, j = T.query(q[a], k=k); d, j = (d[:, None], j[:, None]) if k == 1 else (d, j); v = d - h[j]; m = v.argmin(1); r = np.arange(len(a)); best[a], at[a] = v[r, m], j[r, m]
            if k < len(P): more.append(a[d[:, -1] - hmax < best[a]])
        ask = np.concatenate(more) if more else ask[:0]; k = min(4 * k, len(P))
    return np.where(best <= 0.8 * h[at] + 4, b[at], -1), i[at]

def in_notch(E, cid, cut, lab, C_of, n, loose, least=25.0, close=0.75):
    """Where the outline passes from the edge of one stroke to that of another it turns outwards: the notch between them. The circles say in which corner that is, the outline
    says where exactly: every such place is moved into its notch, if there is one within a stroke's width. A notch close by (close: in widths of the thinner stroke) is the corner
    itself. Farther away only what lies round the junction can change hands (loose: a point that a circle beside the measured part of its stroke touches, or one wider than the
    stroke is), and the notch must lie near the stroke that is to have what lies between: what a stroke touches where it runs by itself is its own edge, also where that has a
    bay (the hollow behind the ball of a serif)"""
    m = len(cut); new = cut.copy(); P = E.curves[cid]['p']
    for x in range(m):
        a, b = lab[(cut[x] - 1) % n], lab[cut[x]]
        if a < 0 or b < 0 or a // 2 == b // 2: continue
        wa, wb = (2 * float(np.median(C_of[int(v // 2)]['H'])) for v in (a, b)); far = int(1.3 * max(wa, wb)) + 3; by = close * min(wa, wb)
        lo_ = min(far, (cut[x] - cut[x - 1]) % n // 2 if m > 1 else far); hi_ = min(far, (cut[(x + 1) % m] - cut[x]) % n // 2 if m > 1 else far)
        r = np.arange(cut[x] - lo_, cut[x] + hi_ + 1); d = r - cut[x]; ok = np.ones(len(r), bool); free = loose[r % n]
        for way, v in ((-1, b), (1, a)):                             # (what lies between goes to the stroke behind the notch: b before the place, a after it)
            k = np.flatnonzero(d * way > 0); k = k[np.argsort(np.abs(d[k]))]
            if not len(k): continue
            c = C_of[int(v // 2)]; own_ = np.logical_and.accumulate(free[k - (way > 0)]) & ((np.hypot(*(c['C'][None] - P[r[k] % n][:, None]).transpose(2, 0, 1)) - c['H']).min(1) <= 1.6 * float(np.median(c['H'])))
            ok[k] = own_ | (np.abs(d[k]) <= by)
        v = np.where(ok, E.notch(cid, max(3.0, 0.3 * min(wa, wb)))[r % n], 0.0); k = int(np.argmax(v - 0.15 * np.abs(d)))
        if v[k] >= least: new[x] = r[k] % n
    return np.sort(new) if m > 1 and len(set(new.tolist())) == m else cut

def runs(E, B, own, at, chains, C_of, keep=6):
    """The outline cut into the stretches that belong to one side of one stroke. chains: [[(branch, end it is entered by)]], C_of[k]: dict(C, T, H, n, closed, at: {branch: sample of the
    chain at each of its skeleton points}). -> [dict(k, way, i, s, turn, sd, whole)] as ownrails.Piece takes them"""
    ch_of = np.full(len(B), -1)
    for k, seq in enumerate(chains):
        for b, _ in seq: ch_of[b] = k
    K = ch_of[own]; S = np.full(len(own), -1); side = np.zeros(len(own), int)
    for b in np.unique(own):
        k = ch_of[b]
        if k < 0 or C_of[k] is None or b not in C_of[k]['at']: K[own == b] = -1; continue
        g = own == b; S[g] = C_of[k]['at'][b][at[g]]
    for k in np.unique(K[K >= 0]):
        c = C_of[k]; g = np.flatnonzero(K == k); s = S[g]; d = E.P[g] - c['C'][s]; T = c['T'][s]; side[g] = np.where(T[:, 0] * d[:, 1] - T[:, 1] * d[:, 0] > 0, 1, -1)      # 1: the side of (-T[1], T[0])
    loose = np.ones(len(own), bool)                                  # (a stroke is measured by itself from rel[0] to rel[1], away from the junctions)
    for b in np.unique(own[own >= 0]): g = own == b; x = B[b]; j = at[g]; loose[g] = (j < x['rel'][0]) | (j > x['rel'][1]) | (x['h'][j] > 1.15 * x['w'] / 2)
    out = []; base = 0
    for cv in E.curves:
        n = cv['n']; g = np.arange(base, base + n); base += n; here = len(out); lab = np.where(K[g] >= 0, K[g] * 2 + (side[g] > 0), -1); cut = np.flatnonzero(lab != np.roll(lab, 1))
        if len(cut):                                                 # a few points that change hands and back are nothing
            for _ in range(3):
                ln = np.diff(np.append(cut, cut[0] + n)); a = np.flatnonzero(ln < keep)
                if not len(a) or len(cut) <= 2: break
                for x in a: lab[np.arange(cut[x], cut[x] + ln[x]) % n] = lab[(cut[x] - 1) % n] if ln[(x - 1) % len(ln)] >= ln[(x + 1) % len(ln)] else lab[(cut[x] + ln[x]) % n]
                cut = np.flatnonzero(lab != np.roll(lab, 1))
                if not len(cut): break
        whole = not len(cut); cut = np.array([0]) if whole else in_notch(E, int(E.cid[g[0]]), cut, lab, C_of, n, loose[g])
        for x, y in zip(cut, np.append(cut[1:], cut[0] + n)):
            r = np.arange(x, y) % n; l = int(np.bincount(lab[r] + 1).argmax()) - 1
            if l < 0 or len(r) < 3: continue
            k = int(l // 2); sd = 1 if l % 2 else -1; j = g[r]; ok = K[j] == k; s = np.where(ok, S[j], -1)
            if not ok.any(): continue
            if not ok.all(): f = np.flatnonzero(ok); s = s[f[np.abs(np.arange(len(s))[:, None] - f[None]).argmin(1)]] if len(s) * len(f) < 4e6 else np.interp(np.arange(len(s)), f, s[f]).round().astype(int)
            nx, pv = lab[(y + 2) % n], lab[(x - 3) % n]; tw = lambda o: o >= 0 and o // 2 == k and o != l      # (the outline goes round the stroke's own end, from one side of it to the other)
            c = C_of[k]; far = max(4 * 2 * float(np.median(c['H'])), 40.0) / STEP; gap = lambda a, b: min(abs(int(a) - int(b)), c['n'] - 1 - abs(int(a) - int(b))) if c['closed'] else abs(int(a) - int(b))
            if whole and not c['closed']:                            # a stroke that goes round a whole thing: its edge begins and ends where the stroke does, not where the outline happens to be counted from
                m = int(np.argmax(np.abs(s - np.roll(s, 1))))
                if gap(s[m], s[m - 1]) > far: j, s = np.roll(j, -m), np.roll(s, -m)
            b_ = [m + 1 for m in np.flatnonzero(np.abs(np.diff(s)) > far) if gap(s[m], s[m + 1]) > far]      # and where the outline passes from one place of a stroke to one far along it (it runs into itself) one run ends and another begins
            for a, b in zip([0] + b_, b_ + [len(j)]):
                if b - a < 3: continue
                T = c['T'][s[a:b]]; way = 1 if float((E.D[j[a:b]] * T).sum()) >= 0 else -1; round_ = whole and c['closed'] and not b_
                out.append(dict(k=k, way=way, i=j[a:b], s=s[a:b], turn=(False if whole or a else bool(tw(pv)), False if whole or b < len(j) else bool(tw(nx))), sd=sd, whole=round_))
        for a in range(here, len(out)): out[a]['nb'] = (out[a - 1] if a > here else out[-1], out[a + 1] if a + 1 < len(out) else out[here]) if len(out) - here > 1 else (None, None)
    return out, K, S

def _give(E, C_of, q, late, m, to=None):
    """The last (late) or first m points of the run q, in the order of the outline, go to the run next to it there; to: [strokes] - only to one of these, if there are any (one that
    has no edge of its own there yet gets a run of its own, which is returned)"""
    m = int(min(m, len(q['i']))); z = q['nb'][1 if late else 0]
    if m < 1: return None
    mv = q['i'][-m:] if late else q['i'][:m]; to = [t for t in to or [] if float(cKDTree(C_of[t]['C']).query(E.P[mv])[0].min()) <= 1.6 * float(np.median(C_of[t]['H'])) + 4]      # (only a stroke that comes by there)
    q['i'], q['s'] = (q['i'][:-m], q['s'][:-m]) if late else (q['i'][m:], q['s'][m:])
    if to and (z is None or z['k'] not in to):
        P = E.P[mv]; d, k = min((float(cKDTree(C_of[t]['C']).query(P)[0].mean()), t) for t in to); c = C_of[k]; at = cKDTree(c['C']).query(P)[1].astype(int); T = c['T'][at]; v = P - c['C'][at]; way = 1 if float((E.D[mv] * T).sum()) >= 0 else -1
        new = dict(k=k, way=way, i=mv, s=np.maximum.accumulate(at) if way > 0 else np.minimum.accumulate(at), turn=(False, False), sd=1 if float((T[:, 0] * v[:, 1] - T[:, 1] * v[:, 0]).sum()) > 0 else -1, whole=False, nb=(q, z) if late else (z, q)); q['nb'] = (q['nb'][0], new) if late else (new, q['nb'][1])
        if z is not None: z['nb'] = (new, z['nb'][1]) if late else (z['nb'][0], new)
        return new
    if z is None or z is q or z['k'] == q['k'] or not len(z['i']) or np.hypot(*(E.P[z['i'][0 if late else -1]] - E.P[mv[-1 if late else 0]])) >= 4: return
    c = C_of[z['k']]; s0 = int(z['s'][0 if late else -1]); r = np.arange(max(s0 - m - 8, 0), min(s0 + m + 9, c['n'])); near = r[np.hypot(*(E.P[mv][:, None] - c['C'][r][None]).transpose(2, 0, 1)).argmin(1)]
    z['i'], z['s'] = (np.concatenate([mv, z['i']]), np.concatenate([near, z['s']])) if late else (np.concatenate([z['i'], mv]), np.concatenate([z['s'], near]))

def handover(E, segs, C_of):
    """Where the outline goes smoothly from the edge of one stroke to that of another (no notch between them) the circles only say about where it changes hands: a point belongs to
    the stroke whose way the outline goes there. (Where several strokes end side by side the edge of the one can lie in front of the other's end.)"""
    for q in segs:
        for late in (True, False):
            z = q['nb'][1 if late else 0]
            if z is None or z is q or z['k'] == q['k'] or not len(q['i']) or not len(z['i']): continue
            g = q['i'][-1 if late else 0]; h = z['i'][0 if late else -1]
            if E.cid[g] != E.cid[h] or np.hypot(*(E.P[g] - E.P[h])) >= 4: continue
            n = E.curves[E.cid[g]]['n']; w = 2 * float(np.median(C_of[q['k']]['H'])); nt = E.notch(int(E.cid[g]), max(3.0, 0.3 * w))
            turn = float(nt[(E.idx[g] + np.arange(-4, 5)) % n].max())
            if turn >= 45: continue                                  # (a corner: there it changes hands. In a round bay only the flank that clearly goes the other one's way is handed over)
            m = int(min(3 * w, len(q['i']))); i, sm = (q['i'][-m:][::-1], q['s'][-m:][::-1]) if late else (q['i'][:m], q['s'][:m]); own = np.abs((E.D[i] * C_of[q['k']]['T'][sm]).sum(1)); its = np.abs(E.D[i] @ C_of[z['k']]['T'][int(z['s'][0 if late else -1])]); bad = its > own + (0.2 if turn >= 25 else 0.05)
            k = m if bad.all() else int(np.argmin(bad))
            if k: _give(E, C_of, q, late, k)

def mouths(E, segs, C_of, lean=30.0, bend=14.0):
    """Where a stroke ends at another one the edge of the one that runs through has a gap, the mouth. Two things there belong to the stroke that ends, though the circles gave them to
    the other: the rounded corner by which the edge turns off into the mouth, and, where the running stroke is much wider before the mouth than behind it (a line and a fold drawn
    as one, that part there), the last bit of its wide edge: its rail may not jump inwards at the notch, it leaves the edge earlier and slants over at `lean` degrees at most; the
    other stroke begins there, thin, beside it."""
    by = {}; more = []; ends = {}
    for q in segs:
        if len(q['i']): by.setdefault((q['k'], q['sd']), []).append(q)
    def ending(k, sd, sa, sb):                                       # the strokes that end at stroke k between its samples sa and sb, on its side sd
        c = C_of[k]; out = []; n = c['n'] - 1
        if k not in ends:
            t = cKDTree(c['C']); ends[k] = [(j, int(t.query(x['C'][e])[1]), float(np.hypot(*(x['C'][e] - c['C'][int(t.query(x['C'][e])[1])]))), x['C'][min(int(30 / STEP), x['n'] - 1)] if e == 0 else x['C'][max(x['n'] - 1 - int(30 / STEP), 0)]) for j, x in C_of.items() if j != k and not x['closed'] for e in (0, -1)]
        for j, s, d, far in ends[k]:
            if d > c['H'][s] + 4: continue
            x = (s - sa) % n if c['closed'] else s - sa; y = (sb - sa) % n if c['closed'] else sb - sa; m = 2 * float(np.median(c['H'])) / STEP; v = far - c['C'][s]
            if -m <= x <= y + m and (c['T'][s][0] * v[1] - c['T'][s][1] * v[0]) * sd > 0: out.append(j)
        return out
    def give(q, end, m, to):                                         # end 1: where the stroke runs to
        r = _give(E, C_of, q, (end == 1) == (q['way'] > 0), min(m, len(q['i']) - 6), to)
        if r is not None: more.append(r)
    for (k, sd), v in by.items():
        c = C_of[k]; v = sorted((q for q in v if not q['whole']), key=lambda q: float(q['s'].mean())); pairs = list(zip(v, v[1:])) + ([(v[-1], v[0])] if c['closed'] and len(v) > 1 else []); w = 2 * float(np.median(c['H']))
        for a, b in pairs:                                           # a ends at the mouth, b begins behind it (as the stroke runs)
            if min(len(a['i']), len(b['i'])) < 12: continue
            to = ending(k, sd, int(a['s'].max()), int(b['s'].min()))
            for q, end in ((a, 1), (b, 0)):                          # the rounded corner
                g, sm = (q['i'], q['s']) if (end == 1) == (q['way'] > 0) else (q['i'][::-1], q['s'][::-1]); P = E.P[g[-int(2.2 * w) - 8:]]; T = c['T'][sm[-int(2.2 * w) - 8:]]; m = len(P); d = _u(P[np.minimum(np.arange(m) + 2, m - 1)] - P[np.maximum(np.arange(m) - 2, 0)]); T = T if end == 1 else -T
                an = np.degrees(np.arctan2(T[:, 0] * d[:, 1] - T[:, 1] * d[:, 0], (T * d).sum(1)))[::-1]; i0, i1 = int(0.3 * w), int(1.2 * w); ref = float(np.median(an[i0:i1])) if m > i0 + 4 else float(np.median(an)); n_ = 0
                z = q['nb'][1 if (end == 1) == (q['way'] > 0) else 0]; lim = min(0.8 * min(w, 2 * float(np.median(C_of[z['k']]['H'])) if z is not None else w), m - 4)      # (a corner is rounded by less than the thinner of the two is wide: beyond that it is the bend of a wide fold's own edge)
                while n_ < lim and abs(an[n_] - ref) > bend: n_ += 1
                if 0 < n_ < lim: give(q, end, n_, to)
            ga, gb = (a['i'][-1] if a['way'] > 0 else a['i'][0]), (b['i'][0] if b['way'] > 0 else b['i'][-1]); A, B = E.P[ga], E.P[gb]; sa, sb = (int(a['s'][-1] if a['way'] > 0 else a['s'][0]), int(b['s'][0] if b['way'] > 0 else b['s'][-1])); u = _u(c['T'][sa] + c['T'][sb]); N = np.array([-u[1], u[0]]) * sd; h, l = float((A - B) @ N), float((B - A) @ u)
            need = abs(h) / math.tan(math.radians(lean)) - l
            if abs(h) < 0.25 * w or need < 2 or need > 4 * w: continue
            give(a, 1, need, to) if h > 0 else give(b, 0, need, to)  # (the wide side gives way)
    segs += more

def taut(E, K, d, L, N, w):
    """From K straight on along d for L, inside the ink: where the outline stands in the way (the notch beside the stroke) the line goes round it, stretched like a rubber band.
    N: which way the inside of the stroke lies"""
    g = np.asarray(E.tree.query_ball_point(K + d * L / 2, L / 2 + w), int); end = K + d * L
    if len(g):
        v = E.P[g] - K; x, y = v @ d, v @ N; ok = (x > 0.5) & (x < L) & (y > 0.3) & (y < 0.9 * w) & (E.O[g] @ N < 0.3); x, y = x[ok], y[ok]
        if len(x):
            m = int(y.argmax()); o = np.argsort(x); o = o[x[o] <= x[m]]; h = [(0.0, 0.0)]
            for i in o:
                p = (float(x[i]), float(y[i]))
                while len(h) > 1 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) >= 0: h.pop()
                h.append(p)
            h.append((L, h[-1][1])); q = K + np.asarray(h)[:, :1] * d + np.asarray(h)[:, 1:] * N; return RL._resample_n(q, max(int(_cum(q)[-1]), 2))[1:]
    return K + d * np.arange(1, max(int(L), 1) + 1)[:, None]

def stop(E, q, P, S, e, t, X, cols, share, least, most=10.0):
    """The end e of a stroke that stops at other columns, cols = [(their rails A, B)]: the one it stops at, and what else lies there. P: {side: its rail, running to that end}. Each
    rail goes in under the first of them it comes to, to about its middle. Coming in across, it runs straight on to there and the last stitch lies along the other stroke. Coming in
    at a slant (less than 45 degrees) its stitches would then all fan out over one point: it keeps them square to itself; the edge that comes to the other stroke first runs on inside
    it, along the middle, until the other edge has come to it too: the column narrows and ends under it. -> {side: rail}, has it reached them?"""
    w = q.w; c = q.C[-1 if e else 0]; lev = lambda x: float((x - c) @ t); lat = np.array([-t[1], t[0]]); way = 1 if e else -1; lines = []
    for A, B in cols:
        v = np.hypot(*(B - A).T); j = int(np.hypot(*((A + B) / 2 - c).T).argmin()); dp = min(max(share * float(np.median(v[max(j - 5, 0):j + 6])), least), most); ln = OR.under_line(A, B, c, t, dp, w, False, share)
        if len(ln) > 1: lines.append((ln, dp))
    if not lines: return P, False
    r, hit = {}, {}
    for sd in (1, -1):
        p, y = P[sd], S[sd]; K = p[-1]; N = -sd * way * lat; own = y['d'][1 if e else 0] if y is not None and y['L'][1 if e else 0] > 0.5 * w and float(y['d'][1 if e else 0] @ t) > 0.5 else t; best = None; k0 = max(len(p) - int(2 * w), 0)
        for m, (ln, dp) in enumerate(lines):
            z = OR._meet(p[k0:], ln, None) if len(p) - k0 > 2 else None
            if z is not None: L = -float(_cum(p[k0 + z[0]:])[-1]); best = (L, np.vstack([p[:k0 + z[0] + 1], z[1][None]]), m) if best is None or L < best[0] else best; continue      # it is that deep already
            i = int(np.hypot(*(ln - K).T).argmin()); F = ln[i]; L0 = float(np.hypot(*(F - K))); one = None
            for f in (0.0, 0.25, 0.5, 0.75, 1.0):                    # straight on; turned towards the other stroke where it would run beside it for long
                d = _u(own * (1 - f) + _u(F - K) * f) if L0 > 1 else own; g = np.vstack([K, taut(E, K, d, 3 * w + 10 + L0, N, w)]); x = OR._meet(g, ln)
                if x is None: continue
                path = np.vstack([g[1:x[0] + 1], x[1][None]]); L = float(_cum(np.vstack([K, path]))[-1])
                if one is None or L < one[0]: one = (L, path)
                if L <= 1.5 * L0 + 3: break
            if one is not None and (best is None or one[0] < best[0]): best = (one[0], np.vstack([p, one[1]]), m)
        r[sd] = best[1] if best is not None else p; hit[sd] = best[2] if best is not None else None
    v = _u(r[1][-1] - r[-1][-1])
    if abs(float(v @ t)) > math.cos(math.radians(45)) and min(len(P[1]), len(P[-1])) > 2:
        far = max((1, -1), key=lambda sd: lev(P[sd][-1])); near = -far; ln, dp = lines[hit[near] if hit[near] is not None else hit[far] if hit[far] is not None else 0]; i = int(np.hypot(*(ln - c).T).argmin()); u = _u(ln[min(i + 3, len(ln) - 1)] - ln[max(i - 3, 0)])
        ln = ln if float(u @ t) > 0 else ln[::-1]; y = S[far]; f = P[far]; d = y['d'][1 if e else 0] if y is not None and float(y['d'][1 if e else 0] @ t) > 0.5 else t; f = np.vstack([f, taut(E, f[-1], d, min(dp, 5.0), -far * way * lat, w)]); goal = lev(f[-1])
        g = r[near] if hit[near] is not None else P[near]; s_ = _cum(g); k0 = int(np.searchsorted(s_, s_[-1] - 4 * w - 20)); g = g if lev(g[-1]) < goal else g[:max(k0 + int(np.searchsorted(np.maximum.accumulate((g[k0:] - c) @ t), goal)), 2)]; L = _cum(ln); i0 = int(np.hypot(*(ln - g[-1]).T).argmin())
        d0 = float(np.hypot(*(ln[i0] - g[-1]))); i1 = int(np.searchsorted(L, L[i0] + 1.2 * d0)); w_ = ln[min(i1, len(ln) - 1):]; w_ = w_[((w_ - g[-1]) @ t > 0.3 * d0) & ((w_ - c) @ t < goal - 0.5)]      # it swings over onto that line and follows it
        if len(w_): h = np.vstack([g, w_, w_[-1] + t * (goal - lev(w_[-1]))])
        else: h = np.vstack([g, g[-1] + t * max(goal - lev(g[-1]), 0.0)]) if goal > lev(g[-1]) + 0.5 else g
        r = {near: h, far: f}; hit = {near: 0, far: 0}
    return r, all(v is not None for v in hit.values())

def tidy(E, L, R, ends, w):
    """The part of a column that runs in under other strokes stays in the ink: a stitch that would leave it is as long as the ink is there, and where the middle leaves it the column ends"""
    n = len(L); s = _cum((L + R) / 2)
    for e in (0, 1):
        if not (isinstance(ends[e], dict) and ends[e].get('under')): continue
        i = np.flatnonzero(s < 4 * w + 10) if e == 0 else np.flatnonzero(s > s[-1] - 4 * w - 10); i = i[::-1] if e == 0 else i; m = (L[i] + R[i]) / 2; d = L[i] - R[i]; h = np.hypot(*d.T) / 2; d = d / np.maximum(2 * h, 1e-6)[:, None]; inn = np.array([E.has(x) for x in m]); bad = np.flatnonzero(~inn & (h > 1))
        if len(bad) and bad[0] > 2: i, m, d, h = (v[:bad[0]] for v in (i, m, d, h))      # (i runs towards the end)
        for P, sg in ((L, 1), (R, -1)): f = E.cast(m, sg * d, float(h.max()) + 3); f = np.where(np.isfinite(f), f, 1e9); k = f < h - 1.5; P[i[k]] = m[k] + sg * d[k] * f[k][:, None]
        if len(bad) and bad[0] > 2: cut = int(i[-1]); L, R = (L[cut:], R[cut:]) if e == 0 else (L[:cut + 1], R[:cut + 1]); n = len(L); s = _cum((L + R) / 2)
    return L, R

def stitches(q, A, B, step, far=160.0):
    """The stitches between the two rails; a long stroke in sections, from one place where the way across is plain to the next (nothing is gained by weighing a stitch at one end of
    an outline against the edge at its other end)"""
    sa, sb = _cum(A), _cum(B); m = int(min(sa[-1], sb[-1]) // max(far, 8 * q.w))
    if m < 2: return OR.pair(A, B, q.w, step)
    ta, tb = cKDTree(A), cKDTree(B); cuts = [(0.0, 0.0)]; n = len(q.C); s = _cum(q.C)
    for k in range(1, m):
        best = None
        for c in np.searchsorted(s, s[-1] * k / m + np.linspace(-0.3, 0.3, 13) * s[-1] / m):
            c = min(max(int(c), 0), n - 1); N = np.array([-q.T[c][1], q.T[c][0]]) * q.H[c]; i, j = int(ta.query(q.C[c] + N)[1]), int(tb.query(q.C[c] - N)[1]); j = int(tb.query(A[i])[1]); i2 = int(ta.query(B[j])[1]); d = float(np.hypot(*(A[i2] - B[j])))
            bad = abs(sa[i2] - sa[i]) + abs(d - 2 * q.H[c]) + 0.3 * abs((sa[i2] - cuts[-1][0]) - (sb[j] - cuts[-1][1]))      # both ways the same place, as far across as the stroke is wide, no bend between here and the last one
            if best is None or bad < best[0]: best = (bad, i2, j)
        i, j = best[1:]
        if best[0] < 0.5 * q.w + 3 and sa[i] - cuts[-1][0] > 3 * q.w and sb[j] - cuts[-1][1] > 3 * q.w and sa[-1] - sa[i] > 3 * q.w and sb[-1] - sb[j] > 3 * q.w: cuts.append((sa[i], sb[j]))
    cuts.append((sa[-1], sb[-1])); L, R = [], []
    part = lambda P, s_, a, b: np.vstack([OR._at(P, s_, np.array([a])), P[(s_ > a + 1e-6) & (s_ < b - 1e-6)], OR._at(P, s_, np.array([b]))])
    for (a0, b0), (a1, b1) in zip(cuts, cuts[1:]): x, y = OR.pair(part(A, sa, a0, a1), part(B, sb, b0, b1), q.w, step); L.append(x if not L else x[1:]); R.append(y if not R else y[1:])
    return np.vstack(L), np.vstack(R)

def _slack(q, step): return max(2, int(round(0.45 * q.w / step)))

def column(E, q, ends, step, short, lo, share=0.5, least=3.0):
    """One column. q: ownrails.Piece; ends: for both ends 'free' | dict(under=[(A, B)]: the columns it may stop under) | dict(over=px: it runs on so far, cut square) | 'keep'.
    -> PL, PR (PL on the side of (-T[1], T[0]))"""
    X = {sd: OR._model(q, sd) for sd in (1, -1)}
    if q.closed:
        S = OR.side_paths(E, q, step, ()); P = {sd: (np.vstack([S[sd]['p'], S[sd]['p'][:1]]) if S[sd] is not None else X[sd]) for sd in (1, -1)}; return OR.pair(P[1], P[-1], q.w, step, True)
    n = len(q.C); k = min(_slack(q, step), n - 1); t = [_u(q.C[0] - q.C[k]), _u(q.C[-1] - q.C[-1 - k])]; free = [z == 'free' for z in ends]; tp = [OR.tip_of(E, q, e, t[e]) if free[e] else None for e in (0, 1)]
    S = OR.side_paths(E, q, step, tp); P = {sd: (S[sd]['p'] if S[sd] is not None else X[sd]) for sd in (1, -1)}
    for sd in (1, -1):                                               # where no own edge is left towards an end the edge goes on as the middle line does
        if S[sd] is None: continue
        s0, s1 = S[sd]['s']
        if not S[sd]['tip'][0] and s0 > 0.6 * q.w / step and not free[0]: m = X[sd][:s0 + 1]; P[sd] = np.vstack([(m + (P[sd][0] - m[-1]))[:-1], P[sd]])
        if not S[sd]['tip'][1] and n - 1 - s1 > 0.6 * q.w / step and not free[1]: m = X[sd][s1:]; P[sd] = np.vstack([P[sd], (m + (P[sd][-1] - m[0]))[1:]])
    for e in (1, 0):
        for sd in P:
            if S[sd] is not None: S[sd]['p'] = P[sd]
        if free[e]: z = OR.free_end(E, q, S, e, t[e], tp[e], X, short, lo, step)
        else:
            z = {sd: (P[sd] if e else P[sd][::-1]) for sd in P}; c = q.C[-1 if e else 0]; y = ends[e]
            if isinstance(y, dict) and 'over' in y: z = square(E, q, z, S, e, t[e], y['over'])
            elif isinstance(y, dict) and y.get('under'):
                z, _ = stop(E, q, z, S, e, t[e], X, y['under'], share, least)
        P = {sd: (z[sd] if e else z[sd][::-1]) for sd in z}
    return tidy(E, *stitches(q, P[1], P[-1], step), ends, q.w)

def square(E, q, P, S, e, t, over):
    """An end at a solid area of the same colour: both rails run straight on into it, `over` px past the last own point of the stroke, and end side by side"""
    c = q.C[-1 if e else 0]; goal = max(float((P[sd][-1] - c) @ t) for sd in P); goal = max(goal, 0.0) + over; out = {}
    for sd in P:
        p = P[sd]; y = S[sd]; d = y['d'][1 if e else 0] if y is not None and y['L'][1 if e else 0] > 0.5 * q.w and float(y['d'][1 if e else 0] @ t) > 0.8 else t; h = (goal - float((p[-1] - c) @ t)) / max(float(d @ t), 0.5)
        out[sd] = np.vstack([p, p[-1] + d * np.arange(step_ := min(STEP, max(h, 0.5)), h + 1e-6, step_)[:, None]]) if h > 0.5 else p
    return out

class Lines:
    """The strokes of a shape with the parts of its outline they own. mids[k]: dict(C, w, closed) of chain k, C: its middle every STEP px"""
    def __init__(self, E, B, chains, mids, step=STEP):
        self.E, self.step, self.mid = E, step, {}
        for k, m in mids.items():
            C, H, n = m['C'], np.maximum(m['w'], 1.0) / 2, len(m['C']); T = RL._way(C, max(1, int(round(0.35 * float(np.median(H)) / step * 2))), m['closed']); tree = cKDTree(C); at = {}
            for b, _ in chains[k]:
                x = B[b]; q = x['xy']; i0, i1 = x['rel']; j = tree.query(q)[1].astype(int)      # (its measured part lies on the middle of the chain; beside a hub the middle goes its own way: the place nearest to it on that part)
                for r, e in ((np.arange(0, i0), i0), (np.arange(i1 + 1, len(q)), i1)):
                    if not len(r): continue
                    m_ = int(abs(x['s'][r[0]] - x['s'][r[-1]]) / step) + 8; w = np.arange(j[e] - m_, j[e] + m_ + 1); w = np.unique(w % (n - 1)) if m['closed'] else w[(w >= 0) & (w < n)]; d = np.hypot(*(q[r][:, None] - C[w][None]).transpose(2, 0, 1)); j[r] = w[d.argmin(1)]
                at[b] = j
            self.mid[k] = dict(C=C, H=H, T=T, n=n, closed=m['closed'], at=at)
        self.by = {}; self.segs = []; self.K = self.S = np.full(len(E.P), -1)
        if not self.mid: return
        own, at = owners(E, B); self.segs, self.K, self.S = runs(E, B, own, at, chains, [self.mid.get(k) for k in range(len(chains))]); handover(E, self.segs, self.mid); mouths(E, self.segs, self.mid)
        for q in self.segs:
            if len(q['i']) > 2: self.by.setdefault(q['k'], []).append(q)
    def piece(self, k, a, b, whole=(True, True)):
        """The part of chain k from its sample a to its sample b; whole: does it end there where the chain does, free"""
        m = self.mid[k]; q = OR.Piece(m['C'][a:b + 1], m['H'][a:b + 1], m['T'][a:b + 1], self.by.get(k, []), a, m['closed'], (), self.K == k, whole); q.foot = 2.0; return q
    def upto(self, k, a, b, e, rails, own):
        """The sample at which the end e of the part a..b lies in the middle of the column with those rails (own: the last sample that was measured, not run on)"""
        M = RL._resample_n((rails[0] + rails[1]) / 2, max(int(_cum(rails[0])[-1] / 2), 2)); C = self.mid[k]['C']; r = np.arange(own, b + 1) if e else np.arange(a, own + 1); d = cKDTree(M).query(C[r])[0]; i = int(r[int(d.argmin())]); return min(max(i, a + 3), b) if e else max(min(i, b - 3), a)
    def column(self, k, a, b, ends, short, lo, share):
        whole = tuple(z == 'free' for z in ends); q = self.piece(k, a, b, whole); return column(self.E, q, ends, self.step, short, lo, share)
