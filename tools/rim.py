"""The run under the edge of a tatami. Where nothing else is sewn along the edge of a tatami one sees its bare rim: row ends in a line, each of them free to sink into the cloth or to be drawn in. So a line of running stitches is sewn just inside
the rim first, and the rows end over it: "filling objects which need clearly defined edges" (Ink/Stitch), it "dams" the pull and keeps the edge from sinking (itonoho). In 170 machine files with a tatami whose rim lies bare 102 have
it all along that rim (44 of 54 in the largest set that was drawn by a shop), about 0.45 mm inside the row ends, in stitches of 1.9 mm; a run on TOP of the rim has none of 418 pieces.
  rings(o, seen)     the lines along the parts of the edge that stay visible
  way(rings, o, p)   one line through all of them that begins and ends where the thread comes in"""
import numpy as np, cv2
from scipy import ndimage as ndi
from skimage.graph import MCP_Geometric
from strokes import R, PPM

def _runs(on):
    """Stretches of True round a ring -> [(from, to)], to > from, may pass the end of the ring once"""
    n = len(on)
    if on.all(): return [(0, n)]
    k = int(np.flatnonzero(~on)[0]); v = np.roll(on, -k).astype(int); d = np.diff(np.r_[0, v, 0]); return [(int(a) + k, int(b) + k) for a, b in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1))]

def rings(o, seen, bx):
    """o: a fill (m: its shape, a crop of the canvas at sl). seen (crop of the canvas at bx): here nothing lies that covers the edge beside it (cloth, or a fill that was sewn before). -> [(points on the canvas, closed)] or []"""
    m = np.pad(o['m'], 4); s = np.ones(m.shape, bool); y0, x0 = o['sl'][0].start - 4 - bx[0].start, o['sl'][1].start - 4 - bx[1].start; h, w = seen.shape; a, b = slice(max(-y0, 0), min(m.shape[0], h - y0)), slice(max(-x0, 0), min(m.shape[1], w - x0))
    s[a, b] = seen[a.start + y0:a.stop + y0, b.start + x0:b.stop + x0]; d, ix = ndi.distance_transform_edt(m, return_indices=True); H, W = m.shape; out = []; off = np.array([o['sl'][1].start - 4, o['sl'][0].start - 4], float); inset = R('fill_edge_run_inset_mm') * PPM
    for c in cv2.findContours((d >= inset).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[0]:
        c = c[:, 0, :]
        if len(c) < 30: continue
        e = np.stack([ix[1][c[:, 1], c[:, 0]], ix[0][c[:, 1], c[:, 0]]], 1).astype(float); u = e - c; u /= np.maximum(np.hypot(*u.T), 1e-6)[:, None]; far = np.round(e + 2.5 * u).astype(int); on = s[far[:, 1].clip(0, H - 1), far[:, 0].clip(0, W - 1)] & ~m[far[:, 1].clip(0, H - 1), far[:, 0].clip(0, W - 1)]
        st = np.hypot(*(c - np.roll(c, 1, 0)).T); mm = lambda a, b: float(np.take(st, range(a, b), mode='wrap').sum()) / PPM
        for a, b in _runs(~on):                                     # (a thread that ends at the edge does not interrupt it)
            if b - a < len(c) and mm(a, b) < 2.0: on[np.arange(a, b) % len(c)] = True
        if mm(0, len(c)) * on.mean() < R('fill_edge_run_least_mm'): continue
        g = np.stack([ndi.gaussian_filter1d(c[:, k].astype(float), 2.5, mode='wrap') for k in (0, 1)], 1) + off; gap = max(_runs(~on), key=lambda r: mm(*r), default=None)
        if gap is None or mm(*gap) < 6.0: out.append((np.vstack([g, g[:1]]), True))
        else: out.append((g[np.arange(gap[1] - 1, gap[0] + len(c) + 1) % len(c)], False))      # all but the longest stretch that something else covers
    return out

def _inside(o, a, b):
    """A way from a to b under the fill: straight if it stays in the shape, else the shortest that does (None: there is none)"""
    y0, x0 = o['sl'][0].start, o['sl'][1].start; m = o['m']; H, W = m.shape; n = max(int(np.hypot(*(b - a))), 2); p = a + (b - a) * np.linspace(0, 1, n)[:, None]; i = (np.round(p[:, 1] - y0).astype(int).clip(0, H - 1), np.round(p[:, 0] - x0).astype(int).clip(0, W - 1))
    if m[i][2:-2].all(): return np.stack([a, b])
    s = 3; q = m[::s, ::s]; d = ndi.distance_transform_edt(np.pad(q, 1))[1:-1, 1:-1]; cost = np.where(q, 1 + 3 / np.maximum(d, 0.5), -1.0); ys, xs = np.nonzero(q)
    if not len(ys): return None
    cell = lambda v: (lambda k: (int(ys[k]), int(xs[k])))(int(np.argmin((xs * s + x0 - v[0]) ** 2 + (ys * s + y0 - v[1]) ** 2)))
    A, B = cell(a), cell(b); M = MCP_Geometric(cost, fully_connected=True); cum, _ = M.find_costs([A], [B])
    if not np.isfinite(cum[B]): return None
    t = np.array(M.traceback(B)); w = np.stack([t[:, 1] * s + x0, t[:, 0] * s + y0], 1).astype(float); w = cv2.approxPolyDP(w.astype(np.float32)[:, None], 1.5, False)[:, 0].astype(float); return np.vstack([a[None], w[1:-1], b[None]])

def way(rs, o, p):
    """rs: rings(o, ...). p: where the thread comes in (None: it begins with this). -> points on the canvas: from p along all of them and back to p"""
    left = [np.asarray(g, float) for g, _ in rs]; closed = [c for _, c in rs]; out = [] if p is None else [np.asarray(p, float)[None]]; at = None if p is None else np.asarray(p, float); skipped = []
    while left:
        if at is None: k, g = 0, left[0]
        else:
            near = [np.hypot(*(g - at).T) if c else np.hypot(*(g[[0, -1]] - at).T) for g, c in zip(left, closed)]; k = int(np.argmin([v.min() for v in near])); g = left[k]; j = int(near[k].argmin()); g = np.vstack([g[j:-1], g[:j + 1]]) if closed[k] else g[::-1] if j else g
        left.pop(k); closed.pop(k)
        if at is not None:
            w = _inside(o, at, g[0])
            if w is None: continue
            out.append(w[1:])
        out.append(g); at = g[-1]; p = g[0] if p is None else p
    if not out: return None
    w = _inside(o, at, np.asarray(p, float)); out = out + ([w[1:]] if w is not None else []); return np.vstack(out)
