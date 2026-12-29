"""A surface that grows out of one place: a wide petal out of the middle of its flower. Its rows run out from there. That is how petals are laid by those who teach it: "a petal naturally flows from the flower's center, not its own
center", and that middle lies outside the petal (reports/결로 표현하는 자수 규칙집.md; plants_water_smoke.md F4, F10). Ink/Stitch lays all rows of a fill side by side, so these stitches are made here and handed over one by one.

Rows that run out from one place crowd towards it. So they go in pairs, in along the one and out along the other, and the nearer the middle the fewer pairs go on: each turns round at a distance of its own, one here and one there,
like long and short stitches (where they all ended side by side a line would show). Those that go on close up the room of those that turned round, so the rows lie equally far apart everywhere.
And they are laid in one sweep, from one flank of the petal to the other (as sweep.py asks of every tatami): what a notch cuts off is sewn on the way, from its far end back.
  rows(q, C, s)      the pairs, cut to the shape
  route(...)         the order they are sewn in
  lay(q, C)          -> dict(path: every needle point, first, last: the two rows at the flanks, where the thread may come in and leave), or None"""
import numpy as np, cv2
from scipy import ndimage as ndi
import geom
from strokes import R, PPM

def _unit(v): return v / max(float(np.hypot(*v)), 1e-9)

def _ranks(n):
    """Which of n places in a row is taken first, second, ... so that they are spread evenly at any time: steps of the golden section round a circle"""
    out = np.empty(n, int); out[np.arange(n)] = np.argsort((np.arange(1, n + 1) * 0.6180339887498949) % 1.0) + 1; return out

def rim_of(q, step=6):
    """Points of the edge of a shape, one every `step` px"""
    return np.vstack([c[::step, 0, :].astype(float) for c in cv2.findContours(q.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)[0]])

def can_grow_from(q, rim, C):
    """From which of the places C (n, 2) the rows of a shape can run out: it lies outside the shape, fan_middle_out_mm from it or more, and the shape is seen from there within fan_widest_deg. A shape that bends round the place, as the outer petals
    of a flower lie round its middle, may reach further round it: its near edge is everywhere about as far off (fan_round_ratio), so all rows cross it steeply. -> mask"""
    C = np.atleast_2d(np.asarray(C, float)); h, w = q.shape; x, y = np.round(C[:, 0]).astype(int), np.round(C[:, 1]).astype(int); on = (x >= 0) & (x < w) & (y >= 0) & (y < h); inside = np.zeros(len(C), bool); inside[on] = q[y[on], x[on]]
    d = rim[None] - C[:, None]; r = np.hypot(d[..., 0], d[..., 1]); t = np.sort(np.arctan2(d[..., 1], d[..., 0]), 1); seen = 2 * np.pi - np.maximum(np.diff(t, axis=1).max(1), t[:, 0] + 2 * np.pi - t[:, -1]); ok = ~inside & (r.min(1) >= R('fan_middle_out_mm') * PPM - 1); fine = ok & (seen <= np.radians(R('fan_widest_deg')))
    for k in np.flatnonzero(ok & ~fine & (seen <= np.radians(R('fan_round_deg')))):
        b = ((np.arctan2(d[k, :, 1], d[k, :, 0]) + np.pi) / np.radians(6)).astype(int); near = np.full(b.max() + 1, np.inf); np.minimum.at(near, b, r[k]); near = near[np.isfinite(near)]; fine[k] = np.percentile(near, 90) <= R('fan_round_ratio') * np.percentile(near, 10)
    return fine

def polar(q, C):
    """Every cell of the shape as (distance, angle) from the place the rows run out from. That place is moved back, away from the shape, if they cannot run out from there (can_grow_from).
    -> place, axis (unit vector from there to the shape), distances, angles"""
    ys, xs = np.nonzero(q); p = np.stack([xs, ys], 1).astype(float); m = p.mean(0); C = np.asarray(C, float); a = _unit(m - C) if np.hypot(*(m - C)) > 1 else np.array([1.0, 0.0]); rim = rim_of(q)
    if not can_grow_from(q, rim, C)[0]:
        back = C - a * (np.arange(1, 401) * PPM / 2)[:, None]; k = np.flatnonzero(can_grow_from(q, rim, back)); C = back[k[0]] if len(k) else back[-1]
    v = p - C; z = (v[:, 0] + 1j * v[:, 1]) / np.maximum(np.hypot(*v.T), 1e-9); t = np.sort(np.angle(z[::7])); gap = np.diff(np.concatenate([t, [t[0] + 2 * np.pi]])); o = int(gap.argmax()); mid = t[o] + gap[o] / 2 + np.pi; a = np.array([np.cos(mid), np.sin(mid)])      # (the axis: the middle of what is seen of it)
    return C, a, np.hypot(*v.T), np.arctan2(a[0] * v[:, 1] - a[1] * v[:, 0], v @ a)

KEEP = None
STEP = 4                                                            # (px of the canvas between two places where the picture is asked which way it runs)
def drawn_way(path, frame, H, W):
    """Which way the picture itself runs: the veins of a petal, the barbs of a feather, strands of hair, drawn finer than any thread. Read in the picture as it came (structure tensor of its colours), given for every STEP px of the
    canvas. frame: where the picture lies in the canvas. -> complex array (doubled angle of the direction, y down), its length: how plainly that is so (0 .. 1), and how strong the marks are"""
    import vectorize as V, cv2
    b, on, _, _ = V.load(path); h, w = b.shape[:2]; fx, fy, fw, fh = frame or (0.0, 0.0, 1.0, 1.0); L = cv2.cvtColor(b, cv2.COLOR_BGR2LAB).astype(np.float32); J = np.zeros((3, h, w), np.float32)
    for c in range(3): g = cv2.GaussianBlur(L[..., c], (0, 0), 0.7); x, y = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3) / 8; J += np.stack([x * x, x * y, y * y])
    s = max(0.35 * w / (fw * W / PPM), 1.0); J = np.stack([cv2.GaussianBlur(j, (0, 0), s) for j in J]); X, Y = (np.arange(STEP // 2, n, STEP) for n in (W, H))
    mx, my = np.meshgrid(((X / W - fx) / fw * w - 0.5).astype(np.float32), ((Y / H - fy) / fh * h - 0.5).astype(np.float32)); a, m, c = (cv2.remap(j, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT) for j in J); t = a + c
    return -((a - c) + 2j * m) / np.maximum(t, 1e-6), np.sqrt(t)      # (the marks run square to their gradient: doubled, that is the other sign)

def said_by_marks(q, way):
    """The part of drawn_way that lies in the shape (crop: slices on the canvas in way[2]): places, directions as doubled angles, weights. Not the edge of the shape: what is drawn round it runs along it"""
    z, amp, sl = way; d = ndi.distance_transform_edt(np.pad(q, 1))[1:-1, 1:-1]; y0, x0 = sl[0].start, sl[1].start; ys = np.arange(STEP // 2, z.shape[0] * STEP, STEP); xs = np.arange(STEP // 2, z.shape[1] * STEP, STEP); ys, xs = ys[(ys >= y0) & (ys < y0 + q.shape[0])], xs[(xs >= x0) & (xs < x0 + q.shape[1])]
    Y, X = np.meshgrid(ys, xs, indexing='ij'); k = d[Y - y0, X - x0] > R('fan_marks_edge_mm') * PPM; Y, X = Y[k], X[k]
    if len(Y) < 25: return None
    v, t = z[Y // STEP, X // STEP], amp[Y // STEP, X // STEP]; w = np.abs(v) ** 2 * t ** 2 / (t ** 2 + np.median(t) ** 2 + 1e-6); w = np.where(t >= R('fan_marks_least'), w, 0)
    if (w > 0).mean() < 0.3: return None
    return np.stack([X - x0, Y - y0], 1).astype(float), v / np.maximum(np.abs(v), 1e-6), w

def middle(marks, said=None, q=None):
    """The place the marks of a shape come from: the one they point at best (mean of the squared sine) of all those its rows can run out from (q: the shape; can_grow_from: a bent petal is best explained by a place in its own middle, and rows from there cross each
    other). said: the place somebody named: it is kept if the marks do not plainly speak against it. -> place, degrees off, degrees off of the said one, degrees off if all ran side by side"""
    p, z, w = marks; k = np.random.default_rng(0).permutation(len(p))[:500]; p, z, w = p[k], z[k], w[k]; m = np.average(p, axis=0, weights=w); size = 2 * float(np.sqrt(np.average(((p - m) ** 2).sum(1), weights=w)))
    def off(C): u = p[None] - C[:, None]; c = (u[..., 0] + 1j * u[..., 1]) ** 2; c /= np.maximum(np.abs(c), 1e-6); return ((1 - (c * z.conj()[None]).real) / 2 * w[None]).sum(1) / w.sum()
    deg = lambda e: float(np.degrees(np.arcsin(np.sqrt(max(float(e), 0))))); an = np.radians(np.arange(0, 360, 5)); C = (m + size * np.array([0.7, 0.85, 1, 1.25, 1.5, 2, 2.7, 3.6, 5, 8, 15])[:, None, None] * np.stack([np.cos(an), np.sin(an)], 1)[None]).reshape(-1, 2); rim = None if q is None else rim_of(q); far = lambda C, e: e if q is None else np.where(can_grow_from(q, rim, C), e, 9.0); e = far(C, off(C)); best = C[int(e.argmin())]
    for h in (0.12, 0.05, 0.02): g = np.stack(np.meshgrid(np.arange(-3, 4), np.arange(-3, 4)), -1).reshape(-1, 2) * h * float(np.hypot(*(best - m))); e = far(best + g, off(best + g)); best = best + g[int(e.argmin())]
    side = off(m + 1e6 * np.stack([np.cos(an), np.sin(an)], 1)); return best, deg(e.min()), None if said is None else deg(off(np.asarray(said, float)[None])[0]), deg(side.min())

def follow(q, C, a, marks, keep):
    """How the rows bend so that they run the way the picture runs: a number for every place of the shape that stays the same along one row; without marks it is the angle from the place they come from. Found as the smoothest such
    number that keeps to the directions of the marks and of the two flanks. -> f(points) -> what is to be added to the angle (radians)"""
    from scipy.sparse import coo_matrix, linalg as sl
    h, w = (int(np.ceil(n / STEP)) + 5 for n in q.shape); Y, X = np.mgrid[0:h, 0:w]; P = np.stack([(X - 2) * STEP, (Y - 2) * STEP], -1).astype(float)      # (nodes; two more all round)
    d = P - C; r = np.maximum(np.hypot(d[..., 0], d[..., 1]), 1.0); ang = np.arctan2(a[0] * d[..., 1] - a[1] * d[..., 0], d @ a); rad = (d[..., 0] + 1j * d[..., 1]) ** 2 / r ** 2; Z = np.zeros((h, w), complex); N = np.zeros((h, w))
    def put(p, z, v): i = (np.round(p[:, 1] / STEP).astype(int) + 2, np.round(p[:, 0] / STEP).astype(int) + 2); np.add.at(Z, i, z * v); np.add.at(N, i, v)
    if marks is not None: put(*marks)
    import cv2
    for c in cv2.findContours(q.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:      # the flanks: where its edge runs out from the middle, the rows beside it go along it
        c = c[:, 0, :].astype(float)
        if len(c) < 40: continue
        t = np.roll(c, -8, 0) - np.roll(c, 8, 0); u = (t[:, 0] + 1j * t[:, 1]) ** 2; u /= np.maximum(np.abs(u), 1e-6); v = c - C; o = (v[:, 0] + 1j * v[:, 1]) ** 2; o /= np.maximum(np.abs(o), 1e-6); k = (u * o.conj()).real > np.cos(2 * np.radians(R('fan_flank_deg'))); e_ = np.flatnonzero(k)[::4]; put(c[e_], u[e_], np.full(len(e_), 0.5))
    G = lambda x, s: ndi.gaussian_filter(x, s / STEP, mode='constant'); s = R('fan_marks_even_mm') * PPM; z = G(Z.real, s) + 1j * G(Z.imag, s); n = G(N, s); full = n.max() + 1e-9; z = z / full + 0.05 * rad; t = np.angle(z) / 2; D = np.stack([np.cos(t), np.sin(t)], -1); sure = np.abs(z) / (np.abs(z) + 0.1)
    on = ndi.binary_dilation(ndi.map_coordinates(np.pad(q, 3).astype(float), [P[..., 1] + 3, P[..., 0] + 3], order=1, mode='constant') > 0.3, iterations=2); num = np.where(on, np.cumsum(on).reshape(on.shape) - 1, -1); M = int(on.sum())
    c = on[:-1, :-1] & on[1:, :-1] & on[:-1, 1:] & on[1:, 1:]; i, j = np.nonzero(c); A, B, C_, E = num[i, j], num[i, j + 1], num[i + 1, j], num[i + 1, j + 1]; m = len(i); da = lambda x: (x[i, j] + x[i, j + 1] + x[i + 1, j] + x[i + 1, j + 1]) / 4
    dx, dy = da(D[..., 0] * np.sign((D * d).sum(-1))), da(D[..., 1] * np.sign((D * d).sum(-1))); k = np.maximum(np.hypot(dx, dy), 1e-6); dx, dy, ws = dx / k, dy / k, da(sure); gx = np.stack([-1, 1, -1, 1]) / 2; gy = np.stack([-1, -1, 1, 1]) / 2; V = np.stack([A, B, C_, E], 1); F = ang[on]
    rows_, cols, vals, rhs = [], [], [], []; at = 0
    def eq(v, b): nonlocal at; rows_.append(np.repeat(np.arange(at, at + m), 4)); cols.append(V.ravel()); vals.append(v.ravel()); rhs.append(b); at += m
    eq(ws[:, None] * (dx[:, None] * gx + dy[:, None] * gy), np.zeros(m)); e = keep
    for g_ in (gx, gy, np.array([1, -1, -1, 1]) / 2): g = np.broadcast_to(g_ * e, (m, 4)); eq(g, (g * F[V]).sum(1))
    rows_.append(np.arange(at, at + M)); cols.append(np.arange(M)); vals.append(np.full(M, 0.003)); rhs.append(0.003 * F); S = coo_matrix((np.concatenate(vals), (np.concatenate(rows_), np.concatenate(cols))), shape=(at + M, M)).tocsr()
    u = sl.spsolve((S.T @ S).tocsc(), S.T @ np.concatenate(rhs)); T = np.zeros((h, w)); T[on] = u - F; ix = ndi.distance_transform_edt(~on, return_distances=False, return_indices=True); T = ndi.gaussian_filter(T[ix[0], ix[1]], 0.7)
    return lambda p: ndi.map_coordinates(T, [p[..., 1] / STEP + 2, p[..., 0] / STEP + 2], order=1, mode='nearest')

def rows(q, C, s, marks=None):
    """The rows of the shape q (crop, px), s px apart. -> [(number, distances, points, does it turn round inside the shape)] in the order they lie side by side: 2j goes in, 2j + 1 goes out, and both turn round at the same place"""
    from scipy.linalg import solveh_banded
    C, a, r, f = polar(q, C); b = np.array([-a[1], a[0]]); r0, r1, f0, f1 = float(r.min()), float(r.max()), float(f.min()), float(f.max()); T = max(f1 - f0, 1e-6); g = np.arange(r0 - 2, r1 + 3, 1.0); at = lambda R_, t: C + R_[..., None] * (np.cos(t)[..., None] * a + np.sin(t)[..., None] * b)
    # the number of a row, constant along it: u(distance, angle). Without marks and flanks that say otherwise it is the angle itself
    n0 = max(int(np.ceil(T * r1 / 10)), 12); tt = np.linspace(f0 - 0.15 * T, f1 + 0.15 * T, n0 + 1); GR, TT = np.meshgrid(g, tt, indexing='ij'); add = follow(q, C, a, marks, KEEP or R('fan_keep_share')); u = TT + add(at(GR, TT)); u = np.maximum.accumulate(u + 1e-7 * np.arange(len(tt)), 1); slope = np.gradient(u, axis=1) / (tt[1] - tt[0]); slope = np.maximum(ndi.uniform_filter(slope, (15, 5), mode='nearest'), 0.2)
    inside = lambda P: ndi.map_coordinates(np.pad(q, 3).astype(float), [P[..., 1] + 3, P[..., 0] + 3], order=1, mode='constant') > 0.5
    m = inside(at(GR, TT)); u0, u1 = float(u[m].min()), float(u[m].max()); n0 = max(int(np.ceil((u1 - u0) * r1 / (2 * s))), 1); even = lambda v: ndi.uniform_filter1d(v, 9, axis=0, mode='nearest'); line = lambda uj: even(np.stack([np.interp(uj, u[i], tt) for i in range(len(g))]))
    def wanted(uj):                                                 # how many pairs there would have to be, all as close as here, for the rows to lie s apart: at every distance on the lines uj. -> that number, what is kept of it (a pair that has begun goes on to the edge), the lines, how they lean
        t = line(uj); lean = np.cos(np.clip(np.arctan(even(g[:, None] * np.gradient(t, axis=0))), -1.1, 1.1)); sl_ = np.stack([np.interp(t[i], tt, slope[i]) for i in range(len(g))]); v = g[:, None] / sl_ * lean * (u1 - u0) / (2 * s); on = inside(at(np.broadcast_to(g[:, None], t.shape), t))
        later = np.minimum.accumulate(np.where(on, v, np.inf)[::-1], 0)[::-1]; kept = np.maximum.accumulate(np.where(on, np.maximum(later, v / R('fan_open_ratio')), 0), 0); return v, np.where(kept > 0, kept, v), t, lean
    k = max(R('fan_blend_mm') * PPM * T / (2 * s), 1e-3); full = float(wanted(u0 + (np.arange(n0) + 0.5) / n0 * (u1 - u0))[1].max()); N = max(int(np.ceil(full + k / 2)), 1); need, kept, base, lean = wanted(u0 + (np.arange(N) + 0.5) / N * (u1 - u0))
    x = np.clip((kept - _ranks(N)[None]) / k + 0.5, 0, 1); w = np.where(x > 0, 0.25 + 0.75 * x, 0.0)      # (the room each pair takes: a part of it at once where it turns round, the rest little by little)
    if full < 1.5: w = np.ones_like(w)
    w = ndi.uniform_filter1d(w, int(2 * PPM), axis=0, mode='nearest'); room = 2 * s * w / lean * np.clip(need / kept, 0.4, 1.3); pos = g[:, None] * base; keep = 0.03      # every pair stays near its own line and takes its room between its neighbours
    for i in range(len(g)):
        if N < 2: break
        gap = (room[i, :-1] + room[i, 1:]) / 2; di = np.full(N, keep) + np.concatenate([[1.0], np.full(N - 2, 2.0), [1.0]]); rhs = keep * pos[i] + np.concatenate([[0.0], gap]) - np.concatenate([gap, [0.0]]); pos[i] = solveh_banded(np.stack([np.concatenate([[0.0], np.full(N - 1, -1.0)]), di]), rhs)
    far = ndi.distance_transform_edt(~np.pad(q, 4)); out = []; least = R('fan_pair_least_mm') * PPM; legs = []
    for sg in (-1, 1): P = at(np.broadcast_to(g[:, None], pos.shape), (pos + sg * room / 4) / g[:, None]); legs.append((P, ndi.map_coordinates(far, [P[..., 1] + 4, P[..., 0] + 4], order=1, mode='constant', cval=99.0) <= R('fill_expand_mm') * PPM))
    for j in range(N):
        if w[:, j].max() < 0.12: continue                            # (a pair that is needed nowhere)
        i0 = int(np.argmax(w[:, j] >= 0.12)); ins = legs[0][1][:, j] | legs[1][1][:, j]; on = np.flatnonzero(ins)
        if not len(on): continue
        end = int(on[-1]); tip = i0 > on[0]
        if tip and end - i0 < least: i0 = max(end - int(least), int(on[0])) if end - i0 > 0.25 * least else end + 1      # (too short a pair begins a little deeper; one of which hardly anything is left is not sewn)
        for side in (0, 1):
            P, m = legs[side]; m = m[:, j].copy(); m[:i0] = False; m = ndi.binary_closing(np.pad(m, 4), np.ones(4))[4:-4] & (np.arange(len(m)) >= i0); lab, c = ndi.label(m)
            for sl in ndi.find_objects(lab):
                x, y = sl[0].start, sl[0].stop
                if y - x >= 0.6 * PPM: out.append((2 * j + side, g[x:y], P[x:y, j], tip and x <= i0 + 1))
    return out

def parts(rw, s):
    """The rows gathered into strips in which one lies beside the next. -> [list of rows], {(strip, 0 | 1): strips that touch it at its first | last row}"""
    nums = sorted({v[0] for v in rw}); at = {k: [i for i, v in enumerate(rw) if v[0] == k] for k in nums}
    def meet(i, j):                                                 # they lie side by side for a stretch, with no room for another row between them
        (_, g, P, _), (_, h, Q, _) = rw[i], rw[j]; a, b = max(g[0], h[0]), min(g[-1], h[-1])
        if b <= a: return False
        x, y = int(a - g[0]), int(a - h[0]); n = int(b - a) + 1; return float(np.hypot(*(P[x:x + n:3] - Q[y:y + n:3]).T).min()) <= 4 * s
    def beside(i, x, step):
        while 0 <= x < len(nums) and abs(nums[x] - rw[i][0]) <= 24:
            v = [j for j in at[nums[x]] if meet(i, j)]
            if v: return v
            x += step
        return []
    nxt = {i: set() for i in range(len(rw))}; prv = {i: set() for i in nxt}
    for x, k in enumerate(nums):
        for i in at[k]:
            for j in beside(i, x + 1, 1): nxt[i].add(j); prv[j].add(i)
            for j in beside(i, x - 1, -1): prv[i].add(j); nxt[j].add(i)
    strip = {}; out = []; links = {}
    for i in sorted(nxt, key=lambda i: rw[i][0]):
        v = list(prv[i])
        if len(v) == 1 and len(nxt[v[0]]) == 1: strip[i] = strip[v[0]]; out[strip[i]].append(i)
        else: strip[i] = len(out); out.append([i])
    for i in nxt:
        for j in nxt[i]:
            if strip[i] != strip[j]: links.setdefault((strip[i], 1), set()).add(strip[j]); links.setdefault((strip[j], 0), set()).add(strip[i])
    return [[rw[i] for i in v] for v in out], links

def route(strips, links, turn=False):
    """The order the strips are sewn in, from the flank of the first row to that of the last one (turn: from the last to the first): [(strip, does it go forward, does the thread first run through it to its far end)]. And [(strip, a strip that
    touches nothing, but lies near it)]"""
    n = len(strips); size = [sum(len(v[1]) for v in s) for s in strips]; big = [i for i in range(n) if size[i] >= 0.1 * max(size)]; near = {i: {x for e in (0, 1) for x in links.get((i, e), ())} for i in range(n)}
    main = max(range(n), key=lambda i: size[i]); group = {main}; todo = [main]
    for i in todo:
        for x in near[i] - group: group.add(x); todo.append(x)
    big = [i for i in big if i in group] or [main]; first = min(big, key=lambda i: (strips[i][0][0], -size[i])); last = max(big, key=lambda i: (strips[i][-1][0], size[i]))
    cost = {first: 0.0}; back = {first: None}; open_ = {first}         # the way from flank to flank, through the large strips
    while open_:
        i = min(open_, key=lambda v: cost[v]); open_.remove(i)
        for x in near[i]:
            c = cost[i] + 1 / size[x]
            if c < cost.get(x, 1e9): cost[x] = c; back[x] = i; open_.add(x)
    way = []; i = last
    while i is not None: way.append(i); i = back[i]
    way = way if turn else way[::-1]; done = set(way); out = []
    def into(x, e):                                                 # x is touched at its end e, and nothing goes on behind it: through it to the far end, what hangs there, and back
        done.add(x)
        def hang(end):
            for y in sorted(links.get((x, end), ())):
                if y not in done: into(y, 1 - end)
        hang(1 - e); out.append((x, e == 1, True)); hang(e)
    for n_, i in enumerate(way):
        nxt = way[n_ + 1] if n_ + 1 < len(way) else None; fwd = nxt in links.get((i, 1), ()) if nxt is not None else (way[n_ - 1] in links.get((i, 0), ()) if n_ else not turn)
        for y in sorted(links.get((i, 0 if fwd else 1), ())):
            if y not in done: into(y, 1 if fwd else 0)
        out.append((i, fwd, False))
        for y in sorted(links.get((i, 1 if fwd else 0), ())):
            if y not in done: into(y, 0 if fwd else 1)
    alone = []; mid = {i: np.vstack([v[2][::5] for v in strips[i]]) for i in range(n)} if len(done) < n else {}
    for i in range(n):
        if i not in done: alone.append((min(done, key=lambda x: float(np.hypot(*(mid[x][:, None] - mid[i][None, ::4]).transpose(2, 0, 1)).min())), i))
    return out, alone

def lay(q, C, s=None, marks=None):
    """The needle points of the whole shape, from one of its flanks to the other, and those of the way back (what runs under rows that are sewn later has to run there both ways: the one is not the other turned round).
    C: the place it grows from (px, in the coordinates of q)"""
    s = R('fill_row_spacing_mm') * PPM if s is None else s; L = R('fill_max_stitch_mm') * PPM; rw = rows(q, C, s, marks)
    if not rw: return None
    def needle(v):                                                  # where the needle goes in along a row: at distances of its own for every row, so that nothing lines up; closer where the row bends, so that no stitch cuts the corner by more than a little
        k, g, P, tip = v; f = (k * 0.381966) % 1.0; d = np.hypot(*np.diff(P, axis=0).T); t = np.arctan2(*np.gradient(P, axis=0).T[::-1]) if len(P) > 1 else np.zeros(1); bend = np.abs(ndi.uniform_filter1d(np.gradient(ndi.uniform_filter1d(np.unwrap(t), 9, mode='nearest')), 15, mode='nearest')) if len(P) > 1 else t
        long_ = np.clip(np.sqrt(8 * R('fan_bend_off_mm') * PPM / np.maximum(bend, 1e-6)), 0.45 * L, L); run = np.concatenate([[0.0], np.cumsum(d / long_[1:])]) if len(P) > 1 else np.zeros(1)
        at = np.arange(np.ceil(0.3 - f), np.floor(run[-1] - 0.3 - f) + 1) + f; return P[np.unique(np.concatenate([[0], np.searchsorted(run, at).clip(0, len(g) - 1), [len(g) - 1]]).astype(int))]
    strips, links = parts(rw, s); room = ndi.binary_dilation(np.pad(q, 6), iterations=2); there, back = (_sewn(strips, *route(strips, links, turn), needle, room, L) for turn in (False, True))
    if len(there[0]) <= 2 or len(back[0]) <= 2: return None
    on = np.zeros(q.shape, np.uint8)                                # does the thread cover it? (rows from a place that does not suit the shape cross each other in one place and leave another bare)
    for p in (there[0],): cv2.polylines(on, [np.round(p * 8).astype(np.int32).reshape(-1, 1, 2)], False, 1, max(int(round(R('fan_covers_mm') * PPM)), 1), cv2.LINE_8, 3)
    inn = ndi.binary_erosion(q, iterations=3); bare = float(ndi.binary_opening(inn & (on == 0)).sum()) / max(int(inn.sum()), 1)
    return dict(path=there[0], back=back[0], first=back[1], last=there[1], strips=len(strips), rows=len(rw), bare=bare) if bare <= R('fan_bare_share') else None

class Ground:
    """What the thread passes over inside the shape: rows that are sewn later hide it, rows that are sewn already show it unless it runs along them"""
    G = 5                                                           # px of a cell
    def __init__(self, strips, room):
        from scipy.spatial import cKDTree
        g = self.G; self.no = {}; P = []; T = []; I = []
        for S in strips:
            for v in S:
                i = self.no[id(v)] = len(self.no); p = v[2][::3]; d = np.gradient(v[2], axis=0)[::3] if len(v[2]) > 1 else np.ones((len(p), 2)); P.append(p); T.append(d); I.append(np.full(len(p), i))
        P, T, I = np.vstack(P), np.vstack(T), np.concatenate(I); q = ndi.binary_erosion(room, iterations=4); q = q if q.any() else room; self.ok = q[g // 2::g, g // 2::g]; ys, xs = np.nonzero(self.ok)      # (a little inside the edge)
        c = np.stack([xs * g + g // 2 - 6, ys * g + g // 2 - 6], 1).astype(float); _, k = cKDTree(P).query(c) if len(c) else (None, np.zeros(0, int)); self.xy, self.row, t = c, I[k], T[k]; self.t = t / np.maximum(np.hypot(*t.T), 1e-9)[:, None]
        self.at = np.full(self.ok.shape, -1); self.at[ys, xs] = np.arange(len(ys)); self.tree = cKDTree(c) if len(c) else None; self.done = np.zeros(len(self.no), bool); e = []
        for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1), (1, 2), (2, 1), (1, -2), (2, -1)):
            h, w = self.at.shape; A, B = self.at[max(0, -dy):h - dy, max(0, -dx):w - max(dx, 0)], self.at[dy:, max(0, dx):w + min(dx, 0)]; k = (A >= 0) & (B >= 0); e.append(np.stack([A[k], B[k]], 1))
        self.e = np.vstack(e); v = self.xy[self.e[:, 1]] - self.xy[self.e[:, 0]]; self.len = np.hypot(*v.T); u = v / np.maximum(self.len, 1e-9)[:, None]; self.sin = np.stack([np.abs(u[:, 0] * self.t[self.e[:, k], 1] - u[:, 1] * self.t[self.e[:, k], 0]) for k in (0, 1)], 1)
    def shows(self, a, b):
        """How much of the straight way from a to b lies across rows that are sewn already (px)"""
        d = b - a; l = float(np.hypot(*d)); n = max(int(l / 3), 1); p = a + d * ((np.arange(n) + 0.5) / n)[:, None]; _, k = self.tree.query(p); u = d / max(l, 1e-9); s = np.abs(u[0] * self.t[k, 1] - u[1] * self.t[k, 0]); return float((self.done[self.row[k]] & (s > 0.42)).sum()) * l / n
    def way(self, a, b):
        """The way from a to b that shows least: under rows that are sewn later, else along the rows. -> its corners"""
        from scipy.sparse import coo_matrix
        from scipy.sparse.csgraph import dijkstra
        _, i = self.tree.query(a); _, j = self.tree.query(b)
        if i == j: return np.stack([a, b])
        s = np.where(self.done[self.row[self.e]], 1.6 + 14 * np.maximum(self.sin - 0.17, 0), 1.0).mean(1) * self.len; n = len(self.xy); D, pre = dijkstra(coo_matrix((s, (self.e[:, 0], self.e[:, 1])), (n, n)).tocsr(), directed=False, indices=int(i), return_predecessors=True)
        if not np.isfinite(D[j]): return None
        w = [int(j)]
        while w[-1] != i: w.append(int(pre[w[-1]]))
        w = self.xy[w[::-1]]; w = cv2.approxPolyDP(w.astype(np.float32)[:, None], 2.0, False)[:, 0].astype(float); return np.vstack([a[None], w[1:-1], b[None]])

def _sewn(strips, order, alone, needle, room, L):
    """-> (the needle points of the strips in this order, those of the last row)"""
    path = []; ends = {}; prev = [None]; land = Ground(strips, room)
    def to(p, most=None, hop=False):                                # a move from where the thread is, in stitches no longer than one of a row. hop: from one row to another - round a notch of the shape, not across it
        if path:
            w = None if not hop or np.hypot(*(p - path[-1])) < 1.5 * PPM else geom.inside(room, path[-1], p, -6, -6)
            if w is not None and land.tree is not None and sum(land.shows(x, y) for x, y in zip(w, w[1:])) > R('fan_across_most_mm') * PPM: z = land.way(path[-1], p); w = w if z is None or sum(land.shows(x, y) for x, y in zip(z, z[1:])) >= sum(land.shows(x, y) for x, y in zip(w, w[1:])) else z
            for p in [p] if w is None else w[1:]:
                a = path[-1]; d = float(np.hypot(*(p - a))); m = int(np.ceil(d / (most or L)))
                if d < R('fill_min_stitch_mm') * PPM: continue
                path.extend(a + (p - a) * t for t in np.arange(1, m) / m); path.append(np.asarray(p, float))
        else: path.append(np.asarray(p, float))
    def through(v):                                                 # along the middle of rows that are sewn later
        for u in v[::max(1, int(2.0 / R('fill_row_spacing_mm')))]: to(u[2][len(u[2]) // 2], R('run_stitch_mm') * PPM, True)
    def sew(S, fwd):
        for i, v in enumerate(S):
            pts = needle(v); inward = (v[0] % 2 == 0) == fwd; pts = pts[::-1] if inward else pts
            if path and prev[0] is not None and np.hypot(*(prev[0][0] - pts[0])) + 5 < np.hypot(*(prev[0][-1] - pts[0])):      # the row before ended at the other side (its partner is missing): back along it
                for p in prev[0][::-1][1:]: to(p, hop=True)
            if v[3] and not inward and i and S[i - 1][3] and S[i - 1][0] // 2 == v[0] // 2: pts = pts[1:]      # (both rows of a pair turn round at one point)
            for n_, p in enumerate(pts): to(p, hop=n_ == 0)
            ends['last'] = pts; prev[0] = pts; land.done[land.no[id(v)]] = True
    for x, fwd, thro in order:
        S = strips[x] if fwd else strips[x][::-1]
        if thro and len(S) > 2: through(S[::-1]); prev[0] = None    # to its far end under what is sewn next (the row before is no longer where the thread is)
        for y in [b for a, b in alone if a == x]:                   # what touches nothing, but lies near it: there and back under it, before it is sewn
            c = np.vstack([v[2] for v in strips[y]]).mean(0); k = int(np.argmin([np.hypot(*(v[2] - c).T).min() for v in S])); through(S[:k + 1]); sew(strips[y], True); through(S[:k + 1][::-1]); prev[0] = None
        sew(S, fwd)
    return np.array(path), np.asarray(ends.get('last', path))

def ends(f):
    """Where the thread may leave it: anywhere along the two rows at its flanks (it goes back along that row in the same holes)"""
    return np.vstack([f['first'], f['last']])

def path(f, leave=None):
    """Its needle points in the order they are sewn, so that the thread ends at `leave` (one of `ends`)"""
    if leave is None: return f['path']
    leave = np.asarray(leave, float); a, b = (float(np.hypot(*(v - leave).T).min()) for v in (f['first'], f['last'])); p, row = (f['back'], f['first']) if a < b else (f['path'], f['last'])
    j = int(np.argmin(np.hypot(*(row - leave).T))); i = int(np.argmin(np.hypot(*(row - p[-1]).T)))      # (from where it ended back along the row)
    return np.vstack([p, row[i + 1:j + 1] if j > i else row[j:i][::-1]]) if i != j else p
