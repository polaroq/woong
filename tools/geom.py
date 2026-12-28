"""Geometry helpers shared by the stitch engines: skeleton centre lines and satin column widths.
Raster is 10 px/mm. Call init(h, w) before use."""
import numpy as np, cv2
from scipy import ndimage as ndi
from skimage.morphology import skeletonize
from skimage.graph import MCP_Geometric

PPM = 10.0
H = W = 0
def init(h, w):
    global H, W
    H, W = h, w
def mm(v): return v * PPM
def ell(d_mm):
    r = max(1, int(round(d_mm * PPM / 2))); return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
def grow(m, d): return cv2.dilate(m.astype(np.uint8), ell(2 * d)).astype(bool)

def cover(im, poly, v=1):
    """Paint what a satin column covers (poly: its one side, then the other side back) into im. Rung by rung: filled as one outline, the place where a stroke runs over itself - the loop of an あ, an O
    that laps - would count as not covered"""
    p = np.asarray(poly).round().astype(np.int32); n = len(p) // 2
    if len(p) % 2 or n < 2: cv2.fillPoly(im, [p], v); return im
    a, b = p[:n], p[n:][::-1]
    for i in range(n - 1): cv2.fillPoly(im, [np.array([a[i], a[i + 1], b[i + 1], b[i]])], v)
    return im

def inside(m, a, b, x0=0, y0=0):
    """A way from a to b that does not leave the shape m (a crop whose corner is x0, y0): straight if that stays in it, else the shortest that does. -> its corners; None: there is none"""
    a, b = np.asarray(a, float), np.asarray(b, float); h, w = m.shape; n = max(int(np.hypot(*(b - a))), 2); p = a + (b - a) * np.linspace(0, 1, n)[:, None]; i = (np.round(p[:, 1] - y0).astype(int).clip(0, h - 1), np.round(p[:, 0] - x0).astype(int).clip(0, w - 1))
    if m[i][2:-2].all(): return np.stack([a, b])
    s = 3; q = m[::s, ::s]; d = ndi.distance_transform_edt(np.pad(q, 1))[1:-1, 1:-1]; cost = np.where(q, 1 + 3 / np.maximum(d, 0.5), -1.0); ys, xs = np.nonzero(q)
    if not len(ys): return None
    cell = lambda v: (lambda k: (int(ys[k]), int(xs[k])))(int(np.argmin((xs * s + x0 - v[0]) ** 2 + (ys * s + y0 - v[1]) ** 2)))
    A, B = cell(a), cell(b); M = MCP_Geometric(cost, fully_connected=True); cum, _ = M.find_costs([A], [B])
    if not np.isfinite(cum[B]): return None
    t = np.array(M.traceback(B)); w_ = np.stack([t[:, 1] * s + x0, t[:, 0] * s + y0], 1).astype(float); w_ = cv2.approxPolyDP(w_.astype(np.float32)[:, None], 1.5, False)[:, 0].astype(float); return np.vstack([a[None], w_[1:-1], b[None]])

def mid_width(q):
    """How wide the shape q is where most of it lies (mm): the largest disc that still goes over half of it. (Not the middle width of its centre line: the lines that run into the corners of a
    wide shape are narrow, and by that measure the dome of a flying saucer is a band as wide as a belt.)"""
    edt = ndi.distance_transform_edt; d = edt(np.pad(q, 1)); a = float(d.astype(bool).sum())
    if not a: return 0.0
    lo, hi = 0.5, float(d.max())
    for _ in range(8):
        m = (lo + hi) / 2
        if float((edt(d < m) <= m - 0.5).sum()) >= 0.5 * a: lo = m      # (the shape opened by a disc of radius m)
        else: hi = m
    return 2 * lo / PPM

def resample(pts, step):
    pts = np.asarray(pts, float)
    if len(pts) < 2: return pts
    seg = np.hypot(*np.diff(pts, axis=0).T); s = np.concatenate([[0], np.cumsum(seg)])
    if s[-1] < 1e-6: return pts[:1]
    n = max(1, int(round(s[-1] / step)))
    t = np.linspace(0, s[-1], n + 1)
    return np.stack([np.interp(t, s, pts[:, 0]), np.interp(t, s, pts[:, 1])], 1)

# ------------------------------------------------------------------ skeleton paths
NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
def trace(sk):
    """Split a 1-px skeleton into paths between endpoints and junctions."""
    pts = set(zip(*np.where(sk)))
    def nbrs(p): return [(p[0] + a, p[1] + b) for a, b in NB if (p[0] + a, p[1] + b) in pts]
    deg = {p: len(nbrs(p)) for p in pts}
    nodes = {p for p, d in deg.items() if d != 2}
    seen = set(); paths = []
    def walk(start, nxt):
        path = [start, nxt]; seen.add((start, nxt))
        prev, cur = start, nxt
        while cur not in nodes:
            nn = [q for q in nbrs(cur) if q != prev]
            if not nn: break
            # prefer 4-neighbours to avoid cutting corners twice
            nn.sort(key=lambda q: abs(q[0] - cur[0]) + abs(q[1] - cur[1]))
            prev, cur = cur, nn[0]; path.append(cur)
            if len(path) > 200000: break
        seen.add((path[-1], path[-2]))
        return path
    for n in nodes:
        for q in nbrs(n):
            if (n, q) in seen: continue
            if q in nodes and deg[q] > 2 and deg[n] > 2: seen.add((n, q)); seen.add((q, n)); continue
            paths.append(walk(n, q))
    used = set(p for path in paths for p in path)
    rest = pts - used - nodes
    while rest:                         # closed loops without nodes
        s = next(iter(rest)); nn = nbrs(s)
        if not nn: rest.discard(s); continue
        path = [s, nn[0]]; prev, cur = s, nn[0]
        while cur != s:
            q = [x for x in nbrs(cur) if x != prev]
            if not q: break
            prev, cur = cur, q[0]; path.append(cur)
            if len(path) > 200000: break
        paths.append(path); rest -= set(path)
    free = lambda p: deg.get(p, 0) <= 1
    return [(np.array(p)[:, ::-1].astype(float), free(p[0]), free(p[-1])) for p in paths]   # (x,y) arrays

def skeleton_paths(mask, min_mm=1.0, sk=None):
    """Skeleton -> smoothed centre lines, with short spurs pruned. sk: centre lines found another way (1 px wide), used
    in place of the skeleton of the mask."""
    sk = skeletonize(mask) if sk is None else skeletonize(sk & mask)
    dt = ndi.distance_transform_edt(mask)
    for _ in range(2):                  # prune spurs shorter than the local width
        for pts, f0, f1 in trace(sk):
            if not (f0 or f1) or (f0 and f1): continue
            ln = np.hypot(*np.diff(pts, axis=0).T).sum()
            j = pts[-1] if f0 else pts[0]; tip = pts[0] if f0 else pts[-1]
            # a real arm reaches well past the circle that fits in the junction; a corner artefact does not (at most 1.41 x)
            if ln + dt[int(tip[1]), int(tip[0])] < max(mm(min_mm), 1.7 * dt[int(j[1]), int(j[0])]):
                body = pts[:-1] if f0 else pts[1:]
                sk[body[:, 1].astype(int), body[:, 0].astype(int)] = False
        sk = skeletonize(sk)
    out = []
    for pts, f0, f1 in trace(sk):
        ln = np.hypot(*np.diff(pts, axis=0).T).sum()
        if ln < mm(min_mm) and not (f0 and f1): continue
        r0, r1 = tuple(pts[0]), tuple(pts[-1])
        if len(pts) >= 5:
            k = min(len(pts) // 2 * 2 - 1, 21)
            if k >= 3:
                ker = np.ones(k) / k
                sm = np.stack([np.convolve(np.pad(pts[:, i], k // 2, mode='edge'), ker, 'valid') for i in (0, 1)], 1)
                pts = sm
        out.append((pts, f0, f1, r0, r1))
    return out, dt

def column(pts, f0, f1, mask, dt, step, held=(0.0, 0.0)):
    """Centre line -> list of (centre, normal, half-width).
    A free end is run on to the tip of the shape. Beyond the end of its centre line the column keeps the reach it has there, so
    a shape that is cut off square ends square and is not run out to a point.
    held: px of centre line the caller has added at each end beyond the shape's own centre line (a foot under other stitching;
    mask holds that part too): the reach is kept over them as well."""
    def tip(p, q, free):
        if not free: return None
        w = dt[int(round(p[1])) % H, int(round(p[0])) % W]
        d = p - q; n = np.hypot(*d)
        return p + d / n * w * 0.9 if n > 0 and w > 1 else None
    na, nb = float(held[0]), float(held[1])
    if len(pts) >= 2:
        a = tip(pts[0], pts[min(4, len(pts) - 1)], f0); b = tip(pts[-1], pts[-min(5, len(pts))], f1)
        if a is not None: na += float(np.hypot(*(a - pts[0]))); pts = np.vstack([a, pts])
        if b is not None: nb += float(np.hypot(*(b - pts[-1]))); pts = np.vstack([pts, b])
    c = resample(pts, step)
    if len(c) < 2: return None
    t = np.gradient(c, axis=0); t /= np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-6)[:, None]
    if len(t) >= 7:
        t = np.stack([np.convolve(np.pad(t[:, i], 3, mode='edge'), np.ones(7) / 7, 'valid') for i in (0, 1)], 1)
        t /= np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-6)[:, None]
    n = np.stack([-t[:, 1], t[:, 0]], 1)
    ci = c.round().astype(int); ci[:, 0] = ci[:, 0].clip(0, W - 1); ci[:, 1] = ci[:, 1].clip(0, H - 1)
    base = dt[ci[:, 1], ci[:, 0]]
    cap = base * 1.5 + 4
    if na > 0: j = min(int(na / step) + 1, len(c) - 1); cap[:j] = cap[j]          # beyond the end of its centre line the column keeps its reach
    if nb > 0: j = max(len(c) - 2 - int(nb / step), 0); cap[j + 1:] = cap[j]
    def cast(sign):
        w = np.zeros(len(c)); alive = np.ones(len(c), bool)
        for k in range(1, int(cap.max()) + 2):
            p = (c + sign * n * k).round().astype(int)
            ok = (p[:, 0] >= 0) & (p[:, 0] < W) & (p[:, 1] >= 0) & (p[:, 1] < H)
            inside = np.zeros(len(c), bool); inside[ok] = mask[p[ok, 1], p[ok, 0]]
            alive &= inside & (k <= cap)
            w[alive] = k
            if not alive.any(): break
        return w
    wl, wr = cast(+1), cast(-1)
    for w in (wl, wr):                   # calm the widths down along the column
        if len(w) >= 5: w[:] = np.convolve(np.pad(w, 2, mode='edge'), np.ones(5) / 5, 'valid')
    return c, n, wl, wr

