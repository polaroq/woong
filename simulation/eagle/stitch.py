"""Step 8-11 for the eagle mascot: generate real needle points from the plan.

Reads objects.npz / panels.json written by plan.py (raster is 10 px/mm, so one
pixel is one DST unit). Writes stitches.json (summary), out/eagle_draft.dst and
a full-resolution thread render used by render.py.

This is a first-pass engine: no short-stitch handling on tight curves, travel
between sections is greedy, and nothing here has been sewn.
"""
import json, math, os, sys
sys.setrecursionlimit(20000)
import numpy as np, cv2
from scipy import ndimage as ndi
from skimage.morphology import skeletonize
from skimage.graph import route_through_array
import pyembroidery as pe

PPM = 10.0
Z = np.load('objects.npz')
lbl = Z['lbl']; H, W = lbl.shape
PANELS = json.load(open('panels.json'))
BG, BLACK, GREEN, GOLD, CREAM, CHAR, RUST = range(7)
THREADS = {GREEN: ('Evergreen 1903', '#375946'), CREAM: ('Impala 1723', '#e2c7a2'), GOLD: ('Gold 1771', '#e1a431'),
           RUST: ('Chocolate 1856', '#9a4f35'), BLACK: ('Black 1800', '#1f1d20'), CHAR: ('Dark Grey 1931', '#3e3c45')}

# ---- parameters (starting values from the research report)
ROW = 0.20          # tatami line pitch, mm  (= 0.40 mm "spacing" counted per forward row)
TAT_LEN = 4.0       # tatami stitch length
SAT = 0.20          # satin advance per stitch (0.40 mm per zig-zag pair)
RUN = 2.5           # run stitch length
UL_ROW, UL_LEN = 1.2, 3.0
PULL = 0.20         # pull compensation per side for satin
EDGE_INSET = 0.4
SPLIT = 7.0         # split satin stitches longer than this
TRIM_OVER = 3.0     # connect without trimming up to this distance
MIN_ST = 0.4        # drop stitches shorter than this

def mm(v): return v * PPM
def ell(d_mm):
    r = max(1, int(round(d_mm * PPM / 2))); return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
def grow(m, d): return cv2.dilate(m.astype(np.uint8), ell(2 * d)).astype(bool)
def shrink(m, d): return cv2.erode(m.astype(np.uint8), ell(2 * d)).astype(bool)

# ------------------------------------------------------------------ output
class Out:
    """Collects stitches in sewing order. kinds: 'st' stitch, 'trim', 'color'."""
    def __init__(self):
        self.cmds = []; self.pos = None; self.color = None
        self.stats = {}
        self.done = np.zeros((H, W), np.uint8)       # where top thread already lies
    def set_color(self, c):
        if self.color is not None: self.cmds.append(('trim', None, None)); self.cmds.append(('color', c, None))
        self.color = c; self.pos = None
        self.stats.setdefault(c, dict(stitches=0, trims=0, underlay=0, travel=0))
    def trim(self):
        if self.pos is not None:
            self.cmds.append(('trim', None, None)); self.stats[self.color]['trims'] += 1; self.pos = None
    def to(self, p, tag='top'):
        p = (float(p[0]), float(p[1]))
        if self.pos is not None:
            d = math.hypot(p[0] - self.pos[0], p[1] - self.pos[1])
            if d < mm(MIN_ST): return
            if d > mm(SPLIT):                        # no single stitch longer than 7 mm
                n = int(d // mm(SPLIT)) + 1; a = self.pos
                for t in np.linspace(0, 1, n + 1)[1:-1]: self._put((a[0] + (p[0] - a[0]) * t, a[1] + (p[1] - a[1]) * t), tag)
        self._put(p, tag)
    def _put(self, p, tag):
        if self.pos is not None and tag == 'top':
            cv2.line(self.done, (int(self.pos[0]), int(self.pos[1])), (int(p[0]), int(p[1])), 1, 3)
        self.cmds.append(('st', p, tag)); self.pos = p
        s = self.stats[self.color]; s['stitches'] += 1
        if tag in ('underlay', 'travel'): s[tag] += 1
    def path(self, pts, tag='top'):
        for p in pts: self.to(p, tag)
    def goto(self, p, cover):
        """Move to p. A hop under 1 mm is just a stitch. Otherwise walk there as a run
        stitch through places this colour or a later, darker one will cover; if that
        is impossible, or more than 3 mm of it would lie on finished stitching, trim."""
        if self.pos is None: self.to(p, 'travel'); return
        a = self.pos; d = math.hypot(p[0] - a[0], p[1] - a[1])
        if d <= mm(1.0): self.to(p, 'travel'); return
        if d > mm(25): self.trim(); self.to(p, 'travel'); return
        pad = 150
        x0 = int(max(0, min(a[0], p[0]) - pad)); x1 = int(min(W, max(a[0], p[0]) + pad))
        y0 = int(max(0, min(a[1], p[1]) - pad)); y1 = int(min(H, max(a[1], p[1]) + pad))
        ok = cover[y0:y1, x0:x1]; dn = self.done[y0:y1, x0:x1] > 0
        cost = np.where(ok, np.where(dn, 8.0, 1.0), 1e6)
        sa = (int(np.clip(a[1] - y0, 0, y1 - y0 - 1)), int(np.clip(a[0] - x0, 0, x1 - x0 - 1)))
        sp = (int(np.clip(p[1] - y0, 0, y1 - y0 - 1)), int(np.clip(p[0] - x0, 0, x1 - x0 - 1)))
        for (r, c) in (sa, sp):                      # end points sit on shape edges: let the walk start and land
            cost[max(0, r - 5):r + 6, max(0, c - 5):c + 6] = np.minimum(cost[max(0, r - 5):r + 6, max(0, c - 5):c + 6], 2.0)
        path, total = route_through_array(cost, sa, sp, fully_connected=True, geometric=True)
        path = np.array(path)
        exposed = int(dn[path[:, 0], path[:, 1]].sum())
        if total >= 1e6 or exposed > 30:
            self.trim(); self.to(p, 'travel'); return
        pts = resample(np.stack([path[:, 1] + x0, path[:, 0] + y0], 1).astype(float), mm(RUN))
        for q in pts[1:-1]: self.to(q, 'travel')
        self.to(p, 'travel')

def resample(pts, step):
    pts = np.asarray(pts, float)
    if len(pts) < 2: return pts
    seg = np.hypot(*np.diff(pts, axis=0).T); s = np.concatenate([[0], np.cumsum(seg)])
    if s[-1] < 1e-6: return pts[:1]
    n = max(1, int(round(s[-1] / step)))
    t = np.linspace(0, s[-1], n + 1)
    return np.stack([np.interp(t, s, pts[:, 0]), np.interp(t, s, pts[:, 1])], 1)

# ------------------------------------------------------------------ tatami
def tatami_sections(mask, angle, row_mm):
    """Rotate so stitch rows are horizontal, cut into rows, link rows into sections."""
    ys, xs = np.where(mask)
    if len(xs) == 0: return [], None
    x0, x1, y0, y1 = xs.min() - 2, xs.max() + 3, ys.min() - 2, ys.max() + 3
    sub = mask[max(0, y0):y1, max(0, x0):x1].astype(np.uint8)
    ox, oy = max(0, x0), max(0, y0)
    h, w = sub.shape; D = int(math.ceil(math.hypot(h, w))) + 4
    M = cv2.getRotationMatrix2D((w / 2, h / 2), -angle, 1.0)
    M[0, 2] += D / 2 - w / 2; M[1, 2] += D / 2 - h / 2
    rot = cv2.warpAffine(sub, M, (D, D), flags=cv2.INTER_NEAREST)
    Minv = cv2.invertAffineTransform(M)
    step = row_mm * PPM
    rows = []
    k = 0
    while k * step < D:
        y = int(round(k * step))
        if y >= D: break
        line = rot[y]
        d = np.diff(np.concatenate([[0], line, [0]]).astype(np.int8))
        st = np.where(d == 1)[0]; en = np.where(d == -1)[0] - 1
        rows.append([(k, y, int(a), int(b)) for a, b in zip(st, en) if b - a >= 3])
        k += 1
    sections = []; prev = []          # prev: list of (seg, section index)
    for segs in rows:
        cur = []
        for seg in segs:
            ov = [j for j, (p, _) in enumerate(prev) if p[2] <= seg[3] and seg[2] <= p[3]]
            sid = None
            if len(ov) == 1:
                p, psid = prev[ov[0]]
                n_children = sum(1 for s2 in segs if p[2] <= s2[3] and s2[2] <= p[3])
                if n_children == 1: sid = psid
            if sid is None:
                sections.append([]); sid = len(sections) - 1
            sections[sid].append(seg); cur.append((seg, sid))
        prev = cur
    def back(x, y):
        return (Minv[0, 0] * x + Minv[0, 1] * y + Minv[0, 2] + ox, Minv[1, 0] * x + Minv[1, 1] * y + Minv[1, 2] + oy)
    return [s for s in sections if len(s) >= 2 or (s and s[0][3] - s[0][2] > 20)], back

def tatami(out, mask, angle, cover, row_mm=ROW, stitch_mm=TAT_LEN, stagger=4, tag='top'):
    sections, back = tatami_sections(mask, angle, row_mm)
    if not sections: return
    L = stitch_mm * PPM
    todo = list(range(len(sections)))
    def ends(sec):   # four possible entry corners: (row index order, side)
        f, l = sec[0], sec[-1]
        return [((f[2], f[1]), False, 'L'), ((f[3], f[1]), False, 'R'), ((l[2], l[1]), True, 'L'), ((l[3], l[1]), True, 'R')]
    while todo:
        best = None
        for i in todo:
            for (ex, ey), rev, side in ends(sections[i]):
                p = back(ex, ey)
                d = 0 if out.pos is None else math.hypot(p[0] - out.pos[0], p[1] - out.pos[1])
                if best is None or d < best[0]: best = (d, i, rev, side, p)
        _, i, rev, side, p = best; todo.remove(i)
        sec = sections[i][::-1] if rev else sections[i]
        out.goto(p, cover)
        ltr = side == 'L'
        for (k, y, a, b) in sec:
            off = (k % stagger) * L / stagger
            g = np.arange(math.floor((a - off) / L) * L + off, b, L)
            g = g[(g > a + L * 0.3) & (g < b - L * 0.3)]
            xs = np.concatenate([[a], g, [b]])
            if not ltr: xs = xs[::-1]
            for x in xs: out.to(back(x, y), tag)
            ltr = not ltr

def edge_run(out, mask, cover, inset=EDGE_INSET):
    m = shrink(mask, inset)
    cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    cs = [c[:, 0, :].astype(float) for c in cs if len(c) > mm(4)]
    while cs:
        j = 0 if out.pos is None else int(np.argmin([np.hypot(c[:, 0] - out.pos[0], c[:, 1] - out.pos[1]).min() for c in cs]))
        c = cs.pop(j)
        if out.pos is not None:
            s = int(np.argmin(np.hypot(c[:, 0] - out.pos[0], c[:, 1] - out.pos[1]))); c = np.roll(c, -s, axis=0)
        pts = resample(np.vstack([c, c[:1]]), mm(RUN))
        out.goto(pts[0], cover); out.path(pts[1:], 'underlay')

def fill_object(out, mask, angle, cover, underlay='full'):
    if mask.sum() < mm(1.5) ** 2: return
    if underlay in ('full', 'edge'): edge_run(out, mask, cover)
    if underlay == 'full': tatami(out, shrink(mask, 0.6), angle + 90, cover, UL_ROW, UL_LEN, 2, 'underlay')
    tatami(out, mask, angle, cover)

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

def skeleton_paths(mask, min_mm=1.0):
    """Skeleton -> smoothed centre lines, with short spurs pruned."""
    sk = skeletonize(mask)
    dt = ndi.distance_transform_edt(mask)
    for _ in range(2):                  # prune spurs shorter than the local width
        for pts, f0, f1 in trace(sk):
            if not (f0 or f1) or (f0 and f1): continue
            ln = np.hypot(*np.diff(pts, axis=0).T).sum()
            j = pts[-1] if f0 else pts[0]
            if ln < max(mm(min_mm), 2.6 * dt[int(j[1]), int(j[0])]):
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

def column(pts, f0, f1, mask, dt, step):
    """Centre line -> list of (centre, normal, half-width)."""
    # extend free ends to the tip of the shape
    def tip(p, q, free):
        if not free: return None
        w = dt[int(round(p[1])) % H, int(round(p[0])) % W]
        d = p - q; n = np.hypot(*d)
        return p + d / n * w * 0.9 if n > 0 and w > 1 else None
    if len(pts) >= 2:
        a = tip(pts[0], pts[min(4, len(pts) - 1)], f0); b = tip(pts[-1], pts[-min(5, len(pts))], f1)
        if a is not None: pts = np.vstack([a, pts])
        if b is not None: pts = np.vstack([pts, b])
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

def satin_object(out, mask, cover, on_fill=False, min_mm=1.0, rest_angle=45):
    """Satin a network of columns without cutting the thread.

    The centre lines form a graph. Walk it depth-first: go OUT along a column as
    underlay (centre run, or edge runs for wider columns), finish everything that
    hangs off its far end, then come BACK as satin. Every column is entered and
    left at the same junction, so one connected network needs no trim.
    Stubby pieces and junction pockets that are not columns get a small tatami."""
    paths, dt = skeleton_paths(mask, min_mm)
    covered = np.zeros((H, W), np.uint8)
    nodes = []; adj = {}; cols = {}
    def node_of(p):
        for i, q in enumerate(nodes):
            if abs(q[0] - p[0]) <= 4 and abs(q[1] - p[1]) <= 4: return i
        nodes.append(p); return len(nodes) - 1
    pull = mm(PULL); ins = mm(EDGE_INSET)
    for i, (pts, f0, f1, r0, r1) in enumerate(paths):
        col = column(pts, f0, f1, mask, dt, mm(SAT))
        if col is None: continue
        c, n, wl, wr = col
        of = on_fill
        if isinstance(on_fill, np.ndarray):          # is most of this column lying on an earlier fill?
            pi = pts.round().astype(int)
            of = bool(on_fill[pi[:, 1].clip(0, H - 1), pi[:, 0].clip(0, W - 1)].mean() > 0.5)
        width = float(np.median(wl + wr)) / PPM; length = len(c) * SAT
        e = dict(c=c, L=c + n * (wl + pull)[:, None], R=c - n * (wr + pull)[:, None],
                 el=c + n * np.maximum(wl - ins, 1)[:, None], er=c - n * np.maximum(wr - ins, 1)[:, None],
                 width=width, of=of, stub=(length < 1.4 * width or length < 1.5), a=node_of(r0), b=node_of(r1))
        cols[i] = e
        adj.setdefault(e['a'], []).append(i); adj.setdefault(e['b'], []).append(i)
    k = max(1, int(round(mm(RUN) / mm(SAT))))
    zk = max(1, int(round(mm(1.5) / mm(SAT))))
    used = set(); seen = set()
    def walk(pts, tag):
        out.path(pts[k::k], tag); out.to(pts[-1], tag)
    def edge(i, frm):
        e = cols[i]; fwd = e['a'] == frm
        g = (lambda x: e[x]) if fwd else (lambda x: e[x][::-1])
        c, L, R, el, er = g('c'), g('L'), g('R'), g('el'), g('er')
        far = e['b'] if fwd else e['a']
        out.goto(c[0], cover)
        if e['stub']: walk(c, 'travel')
        elif e['of'] or e['width'] <= 2.5: walk(c, 'underlay')            # centre run
        else:
            walk(el, 'underlay'); walk(er[::-1], 'underlay')               # edge runs, there and back
            if e['width'] >= 4.0:                                          # then zigzag out
                for j, t in enumerate(range(0, len(c), zk)): out.to(el[t] if j % 2 == 0 else er[t], 'underlay')
                out.to(c[-1], 'underlay')
            else: walk(c, 'underlay')
        if far not in seen:
            seen.add(far); visit(far)
            out.goto(c[-1], cover)
        if e['stub']: walk(c[::-1], 'travel'); return
        for j, t in enumerate(range(len(c) - 1, -1, -1)):                  # satin back to where we came from
            p, q = (L[t], R[t]) if j % 2 == 0 else (R[t], L[t])
            if j == 0: out.to(p)
            out.to(q)
        cv2.fillPoly(covered, [np.vstack([e['L'], e['R'][::-1]]).round().astype(np.int32)], 1)
    def visit(nd):
        for i in adj.get(nd, []):
            if i in used: continue
            used.add(i); edge(i, nd)
    while len(used) < len(cols):
        open_nodes = [nd for nd, es in adj.items() if any(i not in used for i in es)]
        if out.pos is None: root = open_nodes[0]
        else: root = min(open_nodes, key=lambda nd: math.hypot(nodes[nd][0] - out.pos[0], nodes[nd][1] - out.pos[1]))
        seen.add(root); visit(root)
    rest = cv2.morphologyEx((mask & (covered == 0)).astype(np.uint8), cv2.MORPH_OPEN, ell(0.9)).astype(bool)
    comps, n = ndi.label(rest)
    for i in range(1, n + 1):
        m = comps == i
        if m.sum() < mm(1.6) ** 2: continue
        tatami(out, grow(m, 0.3) & mask, rest_angle, cover, ROW, 3.0, 3)

def run_object(out, mask, cover, triple=True):
    paths, _ = skeleton_paths(mask, 0.8)
    todo = list(range(len(paths)))
    while todo:
        if out.pos is None: j = todo[0]
        else:
            j = min(todo, key=lambda i: min(math.hypot(*(paths[i][0][0] - out.pos)), math.hypot(*(paths[i][0][-1] - out.pos))))
        todo.remove(j); pts = paths[j][0]
        if out.pos is not None and math.hypot(*(pts[-1] - out.pos)) < math.hypot(*(pts[0] - out.pos)): pts = pts[::-1]
        r = resample(pts, mm(RUN))
        if len(r) < 2: continue
        out.goto(r[0], cover)
        for a, b in zip(r, r[1:]):
            out.to(b)
            if triple: out.to(a); out.to(b)

# ------------------------------------------------------------------ the run
out = Out()
design = lbl != BG
cc = Z['cc']; panel_of = Z['panel_of']
names = list(PANELS.keys())
black = lbl == BLACK
dark = black | (lbl == CHAR)
COVER = {GREEN: (panel_of > 0) | black, CREAM: (lbl == CREAM) | black, GOLD: (lbl == GOLD) | black,
         RUST: lbl == RUST, BLACK: dark, CHAR: lbl == CHAR}

# stop 1: green
out.set_color(GREEN)
for nm in ('body_L', 'body_R', 'skirt', 'cuff', 'leg_L', 'leg_R'):
    base = panel_of == names.index(nm) + 1
    comps, n = ndi.label(base)
    for i in sorted(range(1, n + 1), key=lambda i: -int((comps == i).sum())):
        m = comps == i
        if m.sum() < mm(1.2) ** 2: continue
        fill_object(out, m, PANELS[nm]['angle'], COVER[GREEN], 'edge' if nm == 'skirt' or m.sum() < mm(8) ** 2 else 'full')
for nm in ('lapel_L', 'lapel_R'):          # the lapel under first, the one crossing over it second
    for i in PANELS[nm]['ids']:
        m = grow(cc == i, 0.25) & (panel_of == names.index(nm) + 1)
        satin_object(out, m, COVER[GREEN], rest_angle=45)

# stop 2: cream, stop 3: gold, stop 4: rust
for color in (CREAM, GOLD, RUST):
    out.set_color(color)
    m = lbl == color
    thin = Z['cr_run'] if color == CREAM else np.zeros_like(m)
    satin_object(out, m & ~thin, COVER[color], rest_angle=30)
    if thin.any(): run_object(out, thin, COVER[color])

# stop 5: black, region by region from the centre outwards, face last
out.set_color(BLACK)
SEEDS = np.array([(800, 1385), (800, 1010), (330, 1010), (430, 1590), (400, 1860), (1240, 1860), (1200, 1590), (1260, 1050), (790, 330)], float)
yy, xx = np.mgrid[0:H, 0:W]
region = np.argmin(np.stack([(xx - sx) ** 2 + (yy - sy) ** 2 for sx, sy in SEEDS]), 0).astype(np.uint8)
tat = Z['f_tat'] | Z['g_tat']; sat = Z['f_sat'] | Z['g_sat']; thin = Z['f_run'] | Z['g_run']
on_green = panel_of > 0
for r in range(len(SEEDS)):
    R = region == r
    # columns and thin lines first: their connecting walks run through the not-yet-sewn
    # fill areas of the same colour, and the fill then buries them
    m = sat & R
    if m.any(): satin_object(out, m, COVER[BLACK], on_fill=on_green, rest_angle=15)
    m = thin & R
    if m.any(): run_object(out, m, COVER[BLACK])
    comps, n = ndi.label(tat)
    for i in range(1, n + 1):
        m = comps == i
        ys, xs = np.where(m)
        if not R[int(ys.mean()), int(xs.mean())] and not (m & R).sum() > m.sum() / 2: continue
        fill_object(out, m, 75 if (m & Z['fbase']).sum() > m.sum() / 2 else 15, COVER[BLACK], 'full')

# stop 6: charcoal highlights on top of the black fill
out.set_color(CHAR)
satin_object(out, lbl == CHAR, COVER[CHAR], on_fill=True, rest_angle=120)
out.cmds.append(('trim', None, None))

# ------------------------------------------------------------------ report + files
os.makedirs('out', exist_ok=True)
summary = dict(total=0, trims=0, colors=[])
for c in (GREEN, CREAM, GOLD, RUST, BLACK, CHAR):
    s = out.stats[c]; summary['total'] += s['stitches']; summary['trims'] += s['trims']
    summary['colors'].append(dict(thread=THREADS[c][0], hex=THREADS[c][1], **s))
lens = []; prev = None
for kind, p, tag in out.cmds:
    if kind == 'st':
        if prev is not None: lens.append(math.hypot(p[0] - prev[0], p[1] - prev[1]) / PPM)
        prev = p
    else: prev = None
lens = np.array(lens)
summary['stitch_len_mm'] = dict(median=round(float(np.median(lens)), 2), p95=round(float(np.percentile(lens, 95)), 2),
                                max=round(float(lens.max()), 2), over_7mm=int((lens > 7).sum()), under_1mm=int((lens < 1).sum()))
summary['minutes_at_750'] = round(summary['total'] / 750, 1)
json.dump(summary, open('stitches.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(summary, ensure_ascii=False, indent=1))

pat = pe.EmbPattern()
for c in (GREEN, CREAM, GOLD, RUST, BLACK, CHAR):
    pat.add_thread({'hex': THREADS[c][1], 'name': THREADS[c][0], 'brand': 'Madeira Polyneon'})
cx, cy = W / 2, H / 2
for kind, p, tag in out.cmds:
    if kind == 'st': pat.add_stitch_absolute(pe.STITCH, p[0] - cx, p[1] - cy)
    elif kind == 'trim': pat.add_command(pe.TRIM)
    elif kind == 'color': pat.add_command(pe.COLOR_CHANGE)
pat.add_command(pe.END)
pe.write_dst(pat, 'out/eagle_draft.dst', {'tie_on': pe.CONTINGENCY_TIE_ON_THREE_SMALL, 'tie_off': pe.CONTINGENCY_TIE_OFF_THREE_SMALL})
chk = pe.read('out/eagle_draft.dst')
print('dst stitches read back:', chk.count_stitches(), 'color changes:', chk.count_color_changes(), 'bounds:', chk.bounds())

import pickle
pickle.dump(out.cmds, open('stitches.pkl', 'wb'))
