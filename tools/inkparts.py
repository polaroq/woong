"""The line colour of a drawing, taken apart the way a digitizer sees it: contour, mark, shadow, ground.

A drawing with a line colour uses that one colour for four things, and they run into each other without an edge:
  contour   the line between two things (or between a thing and the cloth). It is drawn in one width all along (measured on the four mascots: half of all samples of
            the contours lie within 0.85 and 1.25 of the middle width of the picture)
  mark      something on one thing: a fold, a stripe, a hair
  shadow    a dark place that lies along a contour, on the thing behind it
  ground    a dark surface with other things on it (the judge names it)
Reading by width alone mixes them: 'the contour is as wide as the shadow that hangs on it'. So the contours are found first, by what lies on their two sides, and each is
taken out at its own width all along, also where a fold or a shadow is drawn against it (reports/외곽선 판단과 외곽선 나누기.md: beside a wide dark area the contour runs on over it,
17 of 19 places in studio work; it is the contour of the thing in front, 87 percent of the junctions). What is left are whole parts: every fold, stripe, shadow is one piece, and
is judged as one, never cut by its width.
  1. lines      all of the ink read as strokes, as far as their middles (strokes.py); at every junction the border of two things, or the contour of the one in front, runs through
  2. ribbons    every contour at its own width. Where it swells to more than `line_swell_ratio` times that, the rest is something else drawn against it: there it follows the edge of the
                thing in front (or of the cloth), not the middle of the ink
  3. parts      what the ribbons leave, piece by piece: its owner (the thing it lies on), what it is, how it is sewn (`judge`)
                  line    it stays with the line work: a mark that hangs on a contour or lies free on its thing, one satin along each of its strokes
                  satin   it lies along a contour, or reaches the cloth: a satin of its own on its thing, sewn before the contour, which keeps its own width on top of it
                  area    a flat area (tatami), the contour on top of it
  4. bands      where a part that was taken out of the line work touches the cloth, and a contour arrives there, the contour runs on along that edge: the silhouette is one line. Beside
                another thing the same, if a contour arrives at both ends; where dark only meets a colour and no line is drawn, none is made
Lengths are px of the raster (10 per mm)."""
import os, numpy as np, cv2
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
import strokes as ST, rails as RL
from strokes import R, PPM, ZONE

CLOTH = 1
_K3 = np.ones((3, 3), np.uint8)

def lines(ink, near, front=None, ground=None):
    """1. The strokes of the ink as far as their middles, widths and parts of the outline (strokes.decompose does the rest). near: label of the nearest thing for every pixel (1: the cloth)"""
    d = {'only': 'lines'}; ST.decompose(ink, near, ground, front=front, debug=d, again=False); return d if 'LN' in d else None

def _short(v, lim, closed):
    """Stretches shorter than lim samples between two of the other kind are nothing"""
    v = v.copy(); n = len(v)
    for val, l_ in ((False, lim), (True, lim / 2)):
        x = np.concatenate([v, v]) if closed else v; e = np.flatnonzero(np.diff(np.concatenate([[-1], (x == val).astype(int), [-1]])))
        for a, b in zip(e[:-1], e[1:]):
            if x[a] == val and b - a < min(l_, n) and (closed or (a > 0 and b < n)): v[np.arange(a, b) % n] = not val
    return v

def sides(r, near, drawn=None):
    """drawn: per pixel the number of the nearest piece where a line between two pieces of one thing is a drawn line (0: elsewhere).
    For every stroke: a, b - what lies at each of its samples on the side of (-T[1], T[0]) and on the other; con - is it a contour there (two different things). Where it was measured
    that is read off; on its way through a junction it is one if it is one before and behind it; `tail` are its samples past the last measured one, on the way to what it stops at"""
    H, W = near.shape; w_ = [m['w'] for m in r['mids'].values()]; lim = 3 * float(np.median(np.concatenate(w_))) / ST.STEP + 2 if w_ else 0
    def at(p, m=near): q = np.asarray(p).round().astype(int); return m[q[:, 1].clip(0, H - 1), q[:, 0].clip(0, W - 1)]
    for k, m in r['mids'].items():
        T = r['LN'].mid[k]['T']; N = np.stack([-T[:, 1], T[:, 0]], 1); h = 0.4 * m['w'][:, None]; m['T'], m['N'] = T, N; m['a'], m['b'] = at(m['C'] + N * h), at(m['C'] - N * h); ok = m['f'] != ZONE; n = len(ok); m['tail'] = np.zeros(n, bool)
        m['ok'] = ok = ok if ok.any() else np.ones(n, bool); v = m['a'] != m['b']; g = np.flatnonzero(ok)
        if drawn is not None: x, y = at(m['C'] + N * h, drawn), at(m['C'] - N * h, drawn); v = v | ((x > 0) & (y > 0) & (x != y))
        before = np.maximum.accumulate(np.where(ok, np.arange(n), -1)); behind = np.minimum.accumulate(np.where(ok, np.arange(n), n)[::-1])[::-1]
        if m['closed']: before, behind = np.where(before < 0, g[-1], before), np.where(behind >= n, g[0], behind)
        else: m['tail'] = (before < 0) | (behind >= n); before, behind = np.where(before < 0, behind, before), np.where(behind >= n, before, behind)
        m['con'] = _short(np.where(ok, v, v[before] & v[behind]), lim, m['closed'])

def usual_width(r):
    """The width most contours of the picture are drawn in"""
    w = [m['w'][m['con'] & m['ok']] for m in r['mids'].values()]; w = np.concatenate(w) if w else np.zeros(0)
    if len(w) < 20: return None
    q = np.quantile(w, 0.25); return float(np.median(w[w <= 1.7 * q]))

def own_width(m, W0, dark, calm=1.25):
    """The width of a contour all along, without what swells it. dark: samples in a ground of the same colour that the judge named: whatever is wider there is that ground.
    -> own (px at every sample), out (samples where it is swollen), base (px)"""
    w, con, n = m['w'], m['con'], len(m['w']); swell = R('line_swell_ratio'); small = con & m['ok'] & (w <= 1.7 * W0) & ~dark
    base = float(np.median(w[small])) if small.sum() * ST.STEP >= 2 * W0 else W0; base = float(np.clip(base, W0 / 1.8, W0 * 1.6)); fat = con & (w > np.where(dark, calm, 1.7) * base); out = np.zeros(n, bool); lab, k = ndi.label(fat)
    if m['closed'] and k > 1 and fat[0] and fat[-1]: lab[lab == k] = 1
    for j in range(1, k + 1):
        i = np.flatnonzero(lab == j)
        if not len(i) or (float(w[i].max()) < swell * base and not dark[i].any()): continue
        g = np.zeros(n, bool); g[i] = True                           # back to where the line is calm (no further than 8 widths)
        for x, st in ((i[0] if not (m['closed'] and lab[0] == j and lab[-1] == j) else np.flatnonzero(lab != j)[-1] + 1, -1), (i[-1] if not (m['closed'] and lab[0] == j and lab[-1] == j) else np.flatnonzero(lab != j)[0] - 1, 1)):
            for _ in range(int(8 * base / ST.STEP)):
                x += st
                if m['closed']: x %= n
                if not 0 <= x < n or w[x] <= calm * base: break
                g[x] = True
        out |= g
    if out.all(): return np.full(n, base), out, base
    i = np.arange(n); g = np.flatnonzero(~out); own = w.copy()
    if m['closed']: gg = np.concatenate([g - (n - 1), g, g + (n - 1)]); own[out] = np.interp(i[out], gg, np.tile(w[g], 3))
    else: own[out] = np.interp(i[out], g, w[g])
    x = np.minimum(own, 1.25 * base); own[out] = x[out]; return own, out, base

def _runs(v, closed):
    """[(index array)] of the stretches of True, one round a closed line put together"""
    lab, k = ndi.label(v); out = [np.flatnonzero(lab == j) for j in range(1, k + 1)]
    if closed and k > 1 and v[0] and v[-1]: out[0] = np.concatenate([out[-1], out[0]]); out.pop()
    return out

def _turning(P, step):
    """How much a path turns altogether (rad), read in steps of `step` px"""
    q = RL._resample_n(P, max(int(ST.arc(P) / max(step, 1.0)), 2)); d = np.diff(q, axis=0); a = np.arctan2(d[:, 1], d[:, 0]); t = (np.diff(a) + np.pi) % (2 * np.pi) - np.pi; return float(np.abs(t).sum())

def edge_path(LN, k, idx, sd):
    """The outline on side sd of stroke k beside its samples idx, in the order the stroke runs. -> points on the outline (indices), sample at each"""
    want = np.zeros(LN.mid[k]['n'], bool); want[idx] = True; pos = np.zeros(LN.mid[k]['n'], int); pos[idx] = np.arange(len(idx)); out = []
    for q in LN.by.get(k, []):
        if q['sd'] != sd or not len(q['i']): continue
        g = want[q['s']]; i, s = q['i'][g], q['s'][g]
        if len(i) < 3: continue
        if q['way'] < 0: i, s = i[::-1], s[::-1]
        out.append((float(pos[s].mean()), i, s))
    out.sort(key=lambda x: x[0]); return (np.concatenate([x[1] for x in out]), np.concatenate([x[2] for x in out])) if out else (np.zeros(0, int), np.zeros(0, int))

def _paint(discs, shape):
    """Discs along contours as masks -> Z, PA, PB (the two things a pixel of a contour lies between, PA the one whose edge it is)"""
    Z = np.zeros(shape, np.uint8); PA, PB = np.zeros(shape, np.int32), np.zeros(shape, np.int32)
    for d in discs:
        for p, h, a, b in zip(d['P'], d['h'], d['a'], d['b']):
            c = (int(round(p[0] * 16)), int(round(p[1] * 16))); q = int(round(max(h, 0.5) * 16)); cv2.circle(Z, c, q, 1, -1, cv2.LINE_8, 4); cv2.circle(PA, c, q, int(a), -1, cv2.LINE_8, 4); cv2.circle(PB, c, q, int(b), -1, cv2.LINE_8, 4)
    return Z > 0, PA, PB

_RING = np.stack([np.cos(np.arange(16) * np.pi / 8), np.sin(np.arange(16) * np.pi / 8)], 1)
def _seen(P, h, ink):
    """Does a line of half width h at P show there: is there anything but ink beside it?"""
    H, W = ink.shape; q = (np.asarray(P)[:, None, :] + _RING[None] * (np.asarray(h) + 2)[:, None, None]).round().astype(int); return (~ink[q[..., 1].clip(0, H - 1), q[..., 0].clip(0, W - 1)]).any(1)

def ribbons(r, ink, W0, front, G_of=None, grounds_on=None):
    """2. Every contour at its own width. G_of, grounds_on: the number of the ground of the same colour that the judge named, per pixel, and {number: the things it belongs to}. -> Z (bool), PA, PB (see _paint), contour samples where it was drawn calm (points, widths), rows [what was done where a contour swells]"""
    H, W = ink.shape; rows = []; LN = r['LN']; E = LN.E; discs = []; todo = []; swollen = []; K = np.zeros((H, W), np.int32); front = front if front is not None else ST.Front(); calm_p, calm_w = [], []
    def put(P, h, a, b, k): discs.append(dict(P=np.asarray(P, float), h=np.asarray(h, float), a=np.asarray(a), b=np.asarray(b), k=k))
    def mine(P, h, k):
        for p, h_ in zip(P, h): cv2.circle(K, (int(round(p[0])), int(round(p[1]))), int(round(h_)), k + 1, -1)
    for k, m in r['mids'].items():
        if not m['con'].any(): continue
        q = m['C'].round().astype(int); m['dark'] = dark = np.zeros(len(q), bool) if G_of is None else G_of[q[:, 1].clip(0, H - 1), q[:, 0].clip(0, W - 1)] > 0; own, out, base = own_width(m, W0, dark); m['own'], m['out'], m['base'] = own, out, base
        if not (dark & m['con']).any() and (m['con'] & ~out & m['ok']).sum() * ST.STEP < W0 and not (m['con'] & ~out & ~m['tail']).any(): m['con'] = np.zeros(len(own), bool); continue      # nowhere drawn as a line: dark that meets a colour, no contour
        go = m['con'] & ~m['tail']; calm = go & ~out; put(m['C'][calm], m['w'][calm] / 2, m['a'][calm], m['b'][calm], k); mine(m['C'][calm], m['w'][calm] / 2, k); c_ = calm & m['ok']; calm_p.append(m['C'][c_]); calm_w.append(m['w'][c_])
        swollen.append((k, _runs(out & go, m['closed'])))
    Zc = _paint(discs, (H, W))[0]
    def arrives(m, k, x):                                            # does a contour go on there, past one end of a swollen stretch?
        n = len(m['C']); x = x % n if m['closed'] else x
        if not 0 <= x < n or not m['con'][x]: return False
        if not m['tail'][x]: return True
        t = np.flatnonzero(m['con'] & m['tail']); t = t[t <= x] if x < n / 2 else t[t >= x]; q = m['C'][t].round().astype(int); u, v = q[:, 0].clip(0, W - 1), q[:, 1].clip(0, H - 1); return bool((Zc[v, u] & (K[v, u] != k + 1)).any())
    for k, runs in swollen:
        m = r['mids'][k]; own, out, base, dark = m['own'], m['out'], m['base'], m['dark']
        for i in runs:
            va, vb = (int(np.bincount(m[x][i]).argmax()) for x in ('a', 'b'))
            if va == vb: x = m['a'][i] != m['b'][i]; va, vb = (int(np.bincount(m[y][i][x]).argmax()) if x.any() else v for y, v in (('a', va), ('b', vb)))
            if CLOTH not in (va, vb) and dark[i].mean() < 0.5 and not (len(i) == len(m['C']) or (arrives(m, k, i[0] - 1) and arrives(m, k, i[-1] + 1))):      # a line that ends in there: the dark meets a colour, nothing runs along its edge
                m['con'][i] = False
                if not m['closed']:                                  # and the way on to what it would stop at goes with it
                    c_ = np.flatnonzero(m['con'] & ~m['tail'])
                    if not len(c_) or c_[0] > i[0]: m['con'][:i[0]] = False
                    if not len(c_) or c_[-1] < i[-1]: m['con'][i[-1]:] = False
                rows.append(dict(at_mm=(m['C'][i[len(i) // 2]] / PPM).round(1).tolist(), line_mm=round(base / PPM, 2), swells_to_mm=round(float(m['w'][i].max()) / PPM, 1), edge_of=None, on=None, by='no contour: none goes on behind it')); continue
            by = 'the cloth' if CLOTH in (va, vb) else 'the thing in front'; sd = 1 if va == CLOTH else -1 if vb == CLOTH else {True: 1, False: -1, None: None}[front.beats(va, vb)]
            P = {s_: edge_path(LN, k, i, s_) for s_ in (1, -1)}; t = {s_: _turning(E.P[P[s_][0]], 0.6 * base) + 3.0 * (1 - len(np.unique(P[s_][1])) / len(i)) if len(P[s_][0]) > 5 else 1e9 for s_ in P}
            if dark[i].mean() >= 0.5 and by != 'the cloth':          # a dark thing on a dark line: its own edge is nowhere to be seen, that of what lies beside it is
                q = G_of[m['C'][i][dark[i]].round().astype(int)[:, 1].clip(0, H - 1), m['C'][i][dark[i]].round().astype(int)[:, 0].clip(0, W - 1)]; g_ = int(np.bincount(q).argmax()); own_of = grounds_on[g_]
                if (va in own_of) != (vb in own_of): sd, by = (-1 if va in own_of else 1), 'what lies beside the ground'
            elif by != 'the cloth' and (sd is None or t[sd] > t[-sd] + 2.5):      # nothing says which of the two lies in front - or the edge of that one is so broken up that no line runs along it: the contour is the edge that goes on as it came
                by = 'the smoother edge'; sd = 1 if t[1] <= t[-1] else -1
            j, s = P[sd]
            if len(j) < 3: put(m['C'][i], own[i] / 2, m['a'][i], m['b'][i], k); continue
            Q = E.P[j] - E.O[j] * (own[s] / 2)[:, None]; h = own[s] / 2; lo, hi = m['C'][i[0]], m['C'][i[-1]]
            jump = np.flatnonzero(np.hypot(*np.diff(Q, axis=0).T) > 2.5)      # over the mouth of what hangs on it there it runs straight on
            for x in jump[::-1]: n_ = int(np.hypot(*(Q[x + 1] - Q[x])) / 1.5); f = np.linspace(0, 1, n_ + 2)[1:-1, None]; Q = np.insert(Q, x + 1, Q[x] * (1 - f) + Q[x + 1] * f, axis=0); h = np.insert(h, x + 1, h[x] * (1 - f[:, 0]) + h[x + 1] * f[:, 0]); s = np.insert(s, x + 1, np.full(n_, s[x]))
            for a_, b_ in ((lo, Q[0]), (Q[-1], hi)):                  # and it joins the line before and behind
                d = float(np.hypot(*(a_ - b_)))
                if 1.5 < d < 2.5 * base: f = np.linspace(0, 1, int(d / 1.5) + 2)[:, None]; put(a_ * (1 - f) + b_ * f, np.full(len(f), float(own[i].min()) / 2), np.full(len(f), va), np.full(len(f), vb), k)
            x, y = (va, vb) if sd == 1 else (vb, va); todo.append((Q, h, x, y, k)); rows.append(dict(at_mm=(m['C'][i[len(i) // 2]] / PPM).round(1).tolist(), line_mm=round(base / PPM, 2), swells_to_mm=round(float(m['w'][i].max()) / PPM, 1), edge_of=x, on=y, by=by))
    for Q, h, x, y, k in todo: put(Q, h, np.full(len(Q), x), np.full(len(Q), y), k)
    Z0 = _paint(discs, (H, W))[0]                                   # on to what a line stops at, if a line is there; else it ends in an area, and there only as far as it shows
    for k, m in r['mids'].items():
        if m['closed'] or not m['con'].any(): continue
        go = np.flatnonzero(m['con'] & ~m['tail'])
        if not len(go): continue
        for e in (0, 1):
            on = np.flatnonzero(m['con'] & m['tail']); on = on[on < go[0]][::-1] if e == 0 else on[on > go[-1]]; hit = []
            if len(on): q = m['C'][on].round().astype(int); x, y = q[:, 0].clip(0, W - 1), q[:, 1].clip(0, H - 1); hit = np.flatnonzero((Z0[y, x] > 0) & (K[y, x] != k + 1))
            if len(hit): on = on[:hit[0] + 1]; put(m['C'][on], np.minimum(m['own'][on], 1.25 * m['base']) / 2, m['a'][on], m['b'][on], k); continue
            q = m['C'][go[0 if e == 0 else -1]].round().astype(int); x, y = int(q[0].clip(0, W - 1)), int(q[1].clip(0, H - 1))
            if Z0[y, x] and K[y, x] not in (0, k + 1): continue        # it arrives at another line
            i = go if e == 0 else go[::-1]; see = _seen(m['C'][i], m['own'][i] / 2, ink)
            if see[0] or not see.any(): continue
            gone = m['C'][i[:int(np.argmax(see))]]
            for d in discs:                                          # a stub that ends inside a dark area, dark on both sides: no line is drawn there
                if d['k'] == k and len(d['P']) and len(gone): g = cKDTree(gone).query(d['P'])[0] > 0.6; d.update(P=d['P'][g], h=d['h'][g], a=d['a'][g], b=d['b'][g])
    Z, PA, PB = _paint(discs, (H, W)); return Z & ink, PA, PB, ((np.vstack(calm_p), np.concatenate(calm_w)) if calm_p else (np.zeros((0, 2)), np.zeros(0))), rows

def parts(ink, Z, tail=4.0):
    """3. What the ribbons leave: whole pieces. Slivers beside a ribbon belong to the line, and so does a hair that hangs on a piece (thinner than a satin and longer than `tail` mm: a whisker on
    a nose). -> labels (0: line), number"""
    rest = ink & ~Z; core = cv2.morphologyEx(rest.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))) > 0
    if not core.any(): return np.zeros(ink.shape, np.int32), 0
    more = rest & ~core & (ndi.distance_transform_edt(~Z) > 5); far = ndi.distance_transform_edt(~core); lb, kb = ndi.label(more, _K3)
    if kb: long_ = np.concatenate([[True], np.atleast_1d(ndi.maximum(far, lb, range(1, kb + 1))) > tail * PPM]); more &= ~long_[lb]
    lb, kb = ndi.label(core | more, _K3); keep = np.zeros(kb + 1, bool); keep[np.unique(lb[core])] = True; keep[0] = False; return ndi.label(keep[lb], _K3)

def _ell(mm): r = max(int(round(mm * PPM)), 1); r += 1 - r % 2; return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))
def _wide(q): return 2 * float(cv2.distanceTransform(np.pad(q.astype(np.uint8), 1), cv2.DIST_L2, 5).max() - 0.5) / PPM
def _opened(q, mm): return cv2.morphologyEx(np.pad(q.astype(np.uint8), 1), cv2.MORPH_OPEN, _ell(mm))[1:-1, 1:-1] > 0
def _box(sl, pad, H, W): return (slice(max(sl[0].start - pad, 0), min(sl[0].stop + pad, H)), slice(max(sl[1].start - pad, 0), min(sl[1].stop + pad, W)))
def _run(m):
    """The longest connected stretch of a thin mask (mm)"""
    lab, k = ndi.label(m, _K3); return float(np.bincount(lab.ravel())[1:].max()) / PPM if k else 0.0

def sewn(o, shape, off=(0, 0)):
    """What the stitches of a satin really go over: from rung to rung, not the outline of its two rails (a rail that hooks round something has the same outline whether its rungs cross that thing or not). off: the corner (x, y) of the picture part"""
    m = np.zeros(shape, np.uint8); A, B = np.asarray(o['L'], float) - off, np.asarray(o['R'], float) - off
    for i in range(len(A) - 1):
        for t in ((A[i], A[i + 1], B[i + 1]), (A[i], B[i + 1], B[i])): cv2.fillConvexPoly(m, np.round(np.array(t)).astype(np.int32), 1)
    return m > 0

def _laps(p, objs):
    """How much more the satins of a part cover than there is of it: the sum of what each covers over what they cover together"""
    n = np.zeros(p['read'].shape, np.int32); o_ = np.array([p['bx'][1].start, p['bx'][0].start])
    for o in objs:
        if o['kind'] != 'satin': continue
        n += sewn(o, p['read'].shape, o_) & p['read']
    return float(n.sum()) / max(int((n > 0).sum()), 1)

def covers(objs, bx, ink, crop=False):
    """The largest place (mm2) beside the line colour that these satins would sew over (slivers along a rail do not count): the tip of a notch between two branches is a small one. A small thing of its own in there (a dot) that a third of them goes over counts whole. crop: the points of the satins count from the corner of the box, not of the picture"""
    free = ~ink[bx]; m = np.zeros(free.shape, bool); o_ = np.zeros(2) if crop else np.array([bx[1].start, bx[0].start])
    for o in objs:
        if o['kind'] == 'satin': m |= sewn(o, m.shape, o_)
    q = _opened(m & free, R('satin_min_draw_mm'))
    if not q.any(): return 0.0
    lab, n = ndi.label(q); most = float(ndi.sum(q, lab, range(1, n + 1)).max()) / PPM ** 2; c, k = ndi.label(free); whole = np.bincount(c.ravel(), minlength=k + 1); over = np.bincount(c[m], minlength=k + 1); rim = np.unique(np.concatenate([c[0], c[-1], c[:, 0], c[:, -1]])); own = np.ones(k + 1, bool); own[0] = False; own[rim] = False
    hit = own & (whole >= R('speck_max_mm2') * PPM ** 2) & (over * 3 >= whole); return max(most, float(whole[hit].max(initial=0)) / PPM ** 2, R('cover_max_mm2') + 0.1 if hit.any() else 0.0)

def join(L, Z, PA, PB, asked, W0):
    """3a. A dark place that the judge named at several points is one: a line from one side of it to the other is none, the drawing shows no edge in there. What lies between its parts goes to them (all in place)"""
    H, W = L.shape; r_ = int(round(0.65 * W0 + 1)); k_ = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r_ + 1,) * 2); by = {}; d, ix = ndi.distance_transform_edt(L == 0, return_indices=True)
    for q in asked:
        y, x = min(max(int(q['y']), 0), H - 1), min(max(int(q['x']), 0), W - 1)
        if d[y, x] <= 1.5 * PPM: by.setdefault(id(q.get('obj')) if q.get('obj') is not None else q['name'], set()).add(int(L[ix[0][y, x], ix[1][y, x]]))
    for v in by.values():
        if len(v) < 2: continue
        v = sorted(v); m = np.isin(L, v); bx = _box(ndi.find_objects(m.astype(np.uint8))[0], 3, H, W); q = m[bx]; gap = (cv2.morphologyEx(np.pad(q.astype(np.uint8), r_ + 1), cv2.MORPH_CLOSE, k_)[r_ + 1:-r_ - 1, r_ + 1:-r_ - 1] > 0) & Z[bx] & (L[bx] == 0); lg, _ = ndi.label(gap, _K3); up = {i: i for i in v}
        for j, s_ in enumerate(ndi.find_objects(lg), 1):
            b2 = _box(s_, 2, *q.shape); t = lg[b2] == j; u = L[bx][b2][(cv2.dilate(t.astype(np.uint8), _K3) > 0) & ~t]; u = [int(i) for i in np.unique(u) if i in up]
            if len(u) < 2: continue
            L[bx][b2][t] = u[0]; to = min(up[i] for i in u); was = {up[i] for i in u}; up = {i: to if w in was else w for i, w in up.items()}
            for a_ in (Z, PA, PB): a_[bx][b2][t] = 0
        for i in v:
            if up[i] != i: L[bx][L[bx] == i] = up[i]

def judge(L, k, ink, Z, PA, PB, near, W0, asked, alike, gnd, alone, strokes_of, one_column):
    """3b. Every part as one piece: what it lies on, what it is, how it is sewn.
    asked: [dict(x, y, wish 'fill' | 'satin' | None, name, on [labels], ground)] - what the judge said about the dark place at a point; that comes first.
    alike: {label: what it is alike with}.  gnd: the number of the declared ground whose piece is nearest, per pixel (0: none).
    alone: per pixel the thing whose piece is there, if that thing lies on a ground as a whole (a beak): a line between two pieces of it is drawn on it, it is not the ground.  strokes_of, one_column: layers.
      on       the thing whose colour is beside it for the greater part
      along    how long it lies along one contour: a shadow, a swelling of the line; a mark only hangs on it by its foot
    How it is sewn, the first that holds:
      what the judge said (a satin where clean columns go along it)
      narrower than `fill_narrow_part_mm`: no piece of its own, line work
      lies along a contour, and the two together are wider than `wide_dark_mm`: an area ('flat, and the outline runs on over it': 17 of 19 studio places). Narrower: a satin (12 of 19)
      no clean columns go along it: one satin across it if it is small, else an area. Columns that would cover what is drawn beside it (a dot in its edge) are none; columns that lie on each other over more than a share of it (`column_overlap_max`) are no strokes: a wide shape with teeth
        ('if the band is wider use a fill', jagged_edges_points_and_tips.md) - folds and tufts that branch from one root hardly overlap
      thick over a long stretch: an area
      else a satin: with the line work if it hangs on it like one more line; by itself, laid first and the contour over its foot, if it lies along a contour, reaches the cloth, or meets a contour in a foot
        `foot_own_ratio` times as wide as that is (a stripe on a tail: 'pattern stripes that reach the silhouette are pointed satins; the outline runs over their base', outline_cases_seen.md)
      like parts of like things are sewn alike: the way of the greater part of them - those at least `fill_min_width_mm` wide, below that a satin is right whatever is beside it
    -> [dict(id, bx, read, on, as, why ...)]"""
    H, W = ink.shape; out = []; plain, split_, narrow, least, wide = R('satin_max_width_mm'), R('split_satin_max_width_mm'), R('fill_narrow_part_mm'), R('fill_min_width_mm'), R('wide_dark_mm'); w0 = (W0 or 0.0) / PPM; said = {}
    if len(asked) and k:
        d, ix = ndi.distance_transform_edt(L == 0, return_indices=True)
        for i, q in enumerate(asked):
            y, x = min(max(int(q['y']), 0), H - 1), min(max(int(q['x']), 0), W - 1)
            if d[y, x] <= 1.5 * PPM: said.setdefault(int(L[ix[0][y, x], ix[1][y, x]]), []).append(i)
    for j, sl in enumerate(ndi.find_objects(L, k), 1):
        if sl is None: continue
        bx = _box(sl, 3, H, W); q = L[bx] == j; ring = (cv2.dilate(q.astype(np.uint8), _K3) > 0) & ~q; z = Z[bx] & ring; o = ring & ~ink[bx]; v = near[bx][o]; w = v[v != CLOTH]; a, b = PA[bx][z], PB[bx][z]; g = (a > 0) & (b > 0); u = np.concatenate([a[g], b[g]]); u = u[u != CLOTH]
        p = dict(id=j, bx=bx, read=q, area=float(q.sum()) / PPM ** 2, widest=_wide(q), on=int(np.bincount(w).argmax()) if len(w) else int(np.bincount(u).argmax()) if len(u) else None, along=_run(z), cloth=_run(o & (near[bx] == CLOTH)), said=None, name=None, ground=0, asked=None); out.append(p)
        for i in said.get(j, []):
            e = asked[i]
            if p['asked'] is None or (e['ground'] and not p['ground']): p.update(asked=i, said=e['wish'], name=e['name'], ground=e['ground'], bare=not e.get('lies', True))
            if e['on']: c = np.bincount(w, minlength=max(e['on']) + 1); p['on'] = max(e['on'], key=lambda t: c[t])
        if not p['ground'] and o.any():
            c = np.bincount(gnd[bx][o]); i = int(c[1:].argmax()) + 1 if len(c) > 1 else 0
            if i and c[i] >= 0.5 * c.sum() and np.bincount(alone[bx][o])[1:].max(initial=0) < 0.8 * c[i]: p['ground'] = i      # around it lie things that lie on a ground: it is that ground
        p['beside'] = p['along'] >= R('shadow_along_widths') * p['widest'] and w0 > 0; p['kind'] = 'ground' if p['ground'] else 'shadow' if p['beside'] else 'mark'
        if p['ground'] and p.get('bare') and p['widest'] >= narrow:      # nothing lies on it: is there room for a tatami between the contours that run along its edges?
            fr = o & ~np.isin(near[bx], [p['on']] + list(asked[p['asked']]['on'] or [])); rest = q & (ndi.distance_transform_edt(~fr) > (W0 or 0) + 1) if fr.any() else q
            if float(_opened(rest, least).sum()) < R('part_fill_min_share') * float(q.sum()): p['tight'], p['ground'], p['kind'] = True, 0, 'shadow' if p['beside'] else 'mark'
    big = [p for p in out if p['widest'] >= narrow and not p['ground']]
    for p in out: p['can'], p['wcol'], p['why_not'], p['one'] = True, p['widest'], None, False
    if big:
        U = np.zeros((H, W), bool); uid = np.zeros((H, W), np.int32); cands = []
        for p in big: U[p['bx']] |= p['read']; uid[p['bx']][p['read']] = p['id']; cands.append(dict(id=p['id'], bx=p['bx'], read=p['read']))
        res = strokes_of(U, uid, cands, H, W)[0]
        for p in big:
            mine, hard, soft, left, n_str, wcol, band = res[p['id']]; sat = any(o['kind'] == 'satin' for o in mine); p['can'] = sat and not hard and soft is None; p['why_not'] = hard or soft or (None if sat else 'no satin column goes along it'); p['wcol'] = wcol; f = _laps(p, mine) if p['can'] and p['widest'] >= least else 1.0
            if f > R('column_overlap_max'): p['can'], p['why_not'] = False, f'its columns would lie on each other over {(f - 1) * 100:.0f} % of it: a surface with teeth, not strokes'
            b = covers(mine, p['bx'], ink) if p['can'] else 0.0
            if b > R('cover_max_mm2'): p['can'], p['why_not'] = False, f'its columns would go over {b:.1f} mm2 of what is drawn beside it: a surface around other things, not strokes'
            if not p['can'] and p['widest'] < least:
                c = one_column(p['read'])[0]; p['one'] = c is not None and covers([c], p['bx'], ink, True) <= R('cover_max_mm2')
    for p in out:
        core = float(_opened(p['read'], plain).sum()) / PPM ** 2 if p['widest'] >= plain else 0.0; foot = w0 > 0 and p['along'] >= R('foot_own_ratio') * w0; own = p['beside'] or foot or (p['cloth'] * PPM >= 0.5 * (W0 or 1e9) and p['widest'] >= w0 + narrow); tot = p['widest'] + (w0 if p['beside'] else 0.0); p['fixed'] = True; sat = 'satin' if own else 'line'
        if p['ground']: p['as'], p['why'] = 'area', 'the judge named it a ground' if p['asked'] is not None else 'it lies between things that lie on a ground the judge named: part of that ground'
        elif p.get('tight') and (p['can'] or p['one']): p['as'], p['why'] = 'satin', f'the judge asked for a fill, but nothing lies on it and it is {p["widest"]:.1f} mm at its widest: between its contours there is no room for a tatami, so it is a satin'
        elif p['said'] == 'fill' and p['widest'] >= narrow: p['as'], p['why'] = 'area', 'the judge asked for a fill'
        elif p['widest'] < narrow: p['as'], p['why'] = 'line', f'{p["widest"]:.1f} mm at its widest: line work'
        elif p['said'] == 'satin' and (p['can'] or p['one']): p['as'], p['why'] = sat if p['can'] else 'satin', 'the judge asked for a satin and clean columns go along it'
        elif p['beside'] and tot >= wide: p['as'], p['why'] = 'area', f'it lies along a contour for {p["along"]:.0f} mm, {tot:.1f} mm wide together with it: a flat area, the contour runs on over it'
        elif not p['can'] and p['one']: p['as'], p['why'] = 'satin' if own else 'line', 'one satin across it'
        elif not p['can'] and p['widest'] < 0.6 * least: p['as'], p['why'] = 'line', f'{p["widest"]:.1f} mm at its widest: too narrow for an area'
        elif not p['can']: p['as'], p['why'], p['fixed'] = 'area', p['why_not'], False
        elif core >= R('thick_stretch_min_widths') * p['widest'] ** 2: p['as'], p['why'], p['fixed'] = 'area', f'thick over a long stretch ({core:.0f} mm2 of it wider than a plain satin)', False
        else: p['as'], p['why'], p['fixed'] = sat, (f'it lies along a contour for {p["along"]:.0f} mm, {tot:.1f} mm wide together with it: a satin of its own beside it' if p['beside'] else f'it meets a contour in a foot of {p["along"]:.1f} mm: a satin of its own, the contour runs on over it' if foot else 'it reaches the cloth: a satin of its own, the contour runs on over its end' if own else 'a mark on one thing') + f', clean columns up to {p["wcol"]:.1f} mm go along it', False
        p['sat'] = sat
    for key, votes in ((lambda p: p['on'], lambda p: True), (lambda p: alike.get(p['on'], p['on']), lambda p: not p['fixed'])):      # like parts of one thing first, whoever judged them; then those of things alike, by what nobody said
        fam = {}
        for p in out:
            if not p['ground'] and p['on'] is not None and p['widest'] >= least and votes(p): fam.setdefault((key(p), p['beside']), []).append(p)
        for v in fam.values():
            A = sum(p['area'] for p in v if p['as'] == 'area'); S = sum(p['area'] for p in v if p['as'] != 'area')
            if not A or not S: continue
            for p in v:
                if p['fixed']: continue
                if A > S and p['as'] != 'area': p['as'], p['like'], p['why'] = 'area', True, f'most of its like are areas ({A:.0f} of {A + S:.0f} mm2): sewn like them'
                elif S >= A and p['as'] == 'area' and p['can']: p['as'], p['like'], p['why'] = p['sat'], True, f'most of its like are satin ({S:.0f} of {A + S:.0f} mm2): sewn like them'
    return out

def bands(num, owner, always, ink, near, comp, W0, calm):
    """4. The contour runs on along the edge of what was taken out of the line work (num: its number per pixel; owner: {number: the things it belongs to}).
    Along the cloth, if a contour arrives at one end at least; beside another thing if one arrives at both; around what is in `always` (a declared ground, which has its contour in it) everywhere.
    Around a thing that lies on it (half of its edge or more is that dark place: an eye, a dot) there is none. It is as wide as the contours that arrive there, and W0 in between.
    -> mask, rows"""
    H, W = ink.shape; B = np.zeros((H, W), np.uint8); rows = []; E = RL.edge_of(ink); tree = cKDTree(calm[0]) if len(calm[0]) else None; base = 0; on_it = {}
    pe = (comp > 0) & (ndi.maximum_filter(comp, 3) != ndi.minimum_filter(comp, 3))
    if pe.any():
        d, ix = ndi.distance_transform_edt(num == 0, return_indices=True); tp = pe & (d <= 3); cnt = np.bincount(comp[pe], minlength=int(comp.max()) + 1)
        if tp.any():
            uq, c = np.unique(np.stack([comp[tp], num[ix[0], ix[1]][tp], near[tp]], 1), axis=0, return_counts=True)
            for (i, a, l), n_ in zip(uq, c):
                if n_ >= 0.5 * cnt[i]: on_it.setdefault(int(a), set()).add(int(l))
    for cv in E.curves:
        n = cv['n']; g = np.arange(base, base + n); base += n; P, O = E.P[g], E.O[g]; q = (P - 1.2 * O).round().astype(int); a = num[q[:, 1].clip(0, H - 1), q[:, 0].clip(0, W - 1)]
        if not a.any(): continue
        q = (P + 1.5 * O).round().astype(int); v = near[q[:, 1].clip(0, H - 1), q[:, 0].clip(0, W - 1)]; need = np.zeros(n, bool); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); L_ = float(s[-1] + np.hypot(*(P[0] - P[-1])))
        for i in np.unique(a[a > 0]): m = a == i; need |= m & ~np.isin(v, list(set(owner.get(int(i), ())) | on_it.get(int(i), set())))
        need = _short(need, 0.5 * W0, True); cloth = _short(v == CLOTH, 0.5 * W0, True)
        for side, sel in (('cloth', need & cloth), ('another thing', need & ~cloth)):
            for i in _runs(sel, True):
                whole = len(i) == n; ln = L_ if whole else (float(s[i[-1]]) - float(s[i[0]])) % L_; free = bool(np.isin(a[i], list(always)).mean() >= 0.5)
                if ln < (0.5 if side == 'cloth' else 1.5) * W0: continue
                t = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P[i], axis=0).T))]); w = np.full(len(i), W0); ends = []; got = 0
                for e in () if whole else (0, -1):                    # the width that arrives at each end, evened out over four widths
                    dd, j = tree.query(P[i[e]] - O[i[e]] * W0 / 2, distance_upper_bound=2.5 * W0) if tree is not None else (np.inf, 0); we = W0
                    if np.isfinite(dd): got += 1; we = float(np.clip(calm[1][j], W0 / 1.8, 1.6 * W0))
                    ends.append(we); x = t if e == 0 else t[-1] - t; w = w + (we - W0) * np.clip(1 - x / (4 * W0), 0, 1)
                go = free or got >= (1 if side == 'cloth' else 2); rows.append(dict(at_mm=(P[i[len(i) // 2]] / PPM).round(1).tolist(), length_mm=round(ln / PPM, 1), width_mm=[round(x / PPM, 1) for x in ends] or round(W0 / PPM, 1), side=side, outline=bool(go), why='the outline of a ground' if free else f'a contour arrives at {got} of its ends'))
                if not go: continue
                Q = P[i] - O[i] * (w / 2)[:, None]
                for c, h in zip(Q, w / 2): cv2.circle(B, (int(round(c[0] * 16)), int(round(c[1] * 16))), int(round(h * 16)), 1, -1, cv2.LINE_8, 4)
    return (B > 0) & ink, rows

def split(ink, near, comp, grounds=(), front=None, asked=(), alike=None, whole=None, strokes_of=None, one_column=None, debug=None):
    """The line colour (ink) into line work, marks that are satins by themselves, and areas.
    near: label of the nearest thing for every pixel (1: the cloth), comp: the colour pieces. grounds: [dict(mask, on [labels], pieces [ids])] that the judge named. front: strokes.Front. asked, alike: see judge()
    whole: per piece the thing it is part of, if that lies on a ground as a whole (0: it does not)
    -> num (int32: 0 line work; else the number of the part that was taken out of it), info {number: dict(as 'satin' | 'area', on, kind, name, ground, asked)}, rows for the report"""
    H, W = ink.shape; G = np.zeros((H, W), np.int32); num = np.zeros((H, W), np.int32); info, rows = {}, []; gnd = np.zeros((H, W), np.int32); alike = alike or {}
    for i, g in enumerate(grounds, 1): G[g['mask'] & ink & (G == 0)] = i
    if len(grounds):
        gp = np.zeros(int(comp.max()) + 1, np.int32)
        for i, g in enumerate(grounds, 1): gp[g['pieces']] = i
        gnd = gp[comp]
    ix = ndi.distance_transform_edt(comp == 0, return_distances=False, return_indices=True); near_piece = comp[ix[0], ix[1]] if (comp > 0).any() else comp
    on_of = {i: set(g['on']) for i, g in enumerate(grounds, 1)}; r = lines(ink, near, front) if ink.any() else None; W0 = None; Z = np.zeros((H, W), bool); PA = PB = np.zeros((H, W), np.int32); calm = (np.zeros((0, 2)), np.zeros(0))
    if r is not None: sides(r, near, None if whole is None else np.where(whole[near_piece] > 0, near_piece, 0)); W0 = usual_width(r)
    if W0 is not None: Z, PA, PB, calm, sw = ribbons(r, ink, W0, front, G, on_of); rows += [dict(x, what='a contour that swells') for x in sw]
    L, k = parts(ink & (G == 0), Z)
    if k and W0 is not None: join(L, Z, PA, PB, asked, W0)
    got = judge(L, k, ink, Z, PA, PB, near, W0, list(asked), alike, gnd, np.zeros((H, W), np.int32) if whole is None else whole[comp], strokes_of, one_column) if k else []; ng = len(grounds); n = ng
    for i, g in enumerate(grounds, 1): num[(G == i) & ~Z] = i; info[i] = dict(on=list(g['on']), kind='ground', name=g.get('name'), ground=i, asked=None, **{'as': 'area'})
    for p in got:
        rows.append(dict(what='a part of the line colour', at_mm=[round((p['bx'][1].start + p['bx'][1].stop) / 2 / PPM, 1), round((p['bx'][0].start + p['bx'][0].stop) / 2 / PPM, 1)], on=p['on'], kind=p['kind'], area_mm2=round(p['area'], 1), widest_mm=round(p['widest'], 1), along_a_contour_mm=round(p['along'], 1), on_cloth_mm=round(p['cloth'], 1), read_as=p['as'], name=p['name'], judge=p['said'], like=bool(p.get('like')), why=p['why']))
        if p['as'] == 'line': continue
        if p['ground']: num[p['bx']][p['read']] = p['ground']; continue
        n += 1; num[p['bx']][p['read']] = n; info[n] = {'as': p['as'], 'on': [p['on']] if p['on'] is not None else [], 'kind': p['kind'], 'name': p['name'], 'ground': 0, 'asked': p['asked']}
    if W0 is not None and n: B, br = bands(num, {i: v['on'] for i, v in info.items()}, set(range(1, ng + 1)), ink, near, comp, W0, calm); rows += [dict(x, what='the contour runs on along a dark place') for x in br]; num[B] = 0
    else: B = np.zeros((H, W), bool)
    for i in range(1, n + 1):                                       # what is left of it beside its contours: where no tatami lies (between two contours, a tuft) it is line work; its own tips stay with it
        m = num == i; sl = ndi.find_objects(m.astype(np.uint8))[0] if m.any() else None
        if sl is None: continue
        bx = _box(sl, 3, H, W); q = m[bx]; least = R('fill_narrow_part_mm'); lies = np.isin(comp[bx], grounds[i - 1]['pieces']) if i <= ng else np.zeros_like(q); core = _opened(q | lies, least) & q      # (what lies on a ground is sewn on top of it: the ground goes through under it, its width is that of both)
        if not core.any(): num[bx][q] = 0; continue
        if info[i]['as'] == 'area':                                 # a bit by itself that is too narrow for an area, beside a bigger one, is none
            lab, kk = ndi.label(q | lies, _K3); wd = np.atleast_1d(ndi.maximum(ndi.distance_transform_edt(np.pad(q | lies, 1))[1:-1, 1:-1], lab, range(1, kk + 1))) * 2 / PPM; few = np.concatenate([[False], (wd < (least if i <= ng else R('fill_min_width_mm'))) & (wd < wd.max())])[lab] & q; q = q & ~few; num[bx][few] = 0; core &= q
        lab, kk = ndi.label(q & ~core, _K3); ln = ink[bx] & (num[bx] == 0)
        for j, sl in enumerate(ndi.find_objects(lab), 1):
            b2 = _box(sl, 2, *q.shape); t = lab[b2] == j; rg = (cv2.dilate(t.astype(np.uint8), _K3) > 0) & ~t; f = float((rg & ln[b2]).sum()) / max(int(rg.sum()), 1)
            if f >= 0.5 and t.sum() >= 4: num[bx][b2][t] = 0
    if debug is not None: debug.update(r=r, W0=W0, Z=Z, L=L, parts=got, B=B)
    return num, info, rows
