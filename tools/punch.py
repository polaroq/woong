"""Any flat-colour picture -> embroidery stitch file (DST), with no setting that depends on what the picture shows.

usage: python punch.py <image> <out_dir> [--mm 100] [--no-sew]
  1. vectorize.analyse  : picture -> flat colour map
  2. width split        : each colour -> broad areas (fill), strokes (satin) and thin lines (run)      thresholds: rules.json
  3. base under lines   : pieces of one colour separated only by line-like shapes of a more line-like colour become one base
                          fill that runs under those lines; the lines are sewn on top; nothing else lies under the base there
  4. strokes            : skeleton -> columns; at a junction one stroke runs through, the others stop just inside it and are
                          sewn first; thin tight glyphs (small text) become one-stroke run drawings instead of satin
  5. colour stops       : the order of colours that needs the fewest stops while every stroke is sewn after what it sits on
  6. route              : inside a stop each object starts next to where the last one ended; a move to the next object is a
                          running-stitch connector hidden under later stitching, a short hop, or (only then) a trim
  7. Ink/Stitch sews the SVG in exactly that order (start/end commands on every object), DST export
  8. scorecard and thread render from the DST, including a check that every connector really got covered
Writes design.svg, design.dst, render.jpg, plan.json (what was decided) and score.json into <out_dir>."""
import argparse, itertools, json, math, os, subprocess, sys, time
import numpy as np, cv2
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
from skimage.graph import MCP_Geometric
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import vectorize as V, geom
from geom import mm
sys.setrecursionlimit(20000)

RULES = json.load(open(os.path.join(HERE, 'rules.json')))
def R(k): return RULES[k]['value']
INK = os.environ.get('INKSTITCH_DIR', '/home/user/inkstitch/inkstitch')
INK_PY = os.environ.get('INKSTITCH_PYTHON', '/tmp/claude-0/s/364799766322/scratchpad/isv/bin/python')
PPM = V.PPM

def edt(m): return ndi.distance_transform_edt(m)
def hexof(rgb): return '#%02x%02x%02x' % tuple(int(v) for v in rgb)
def P(x, y): return f'{x / PPM:.2f},{y / PPM:.2f}'
def arc(p): return float(np.hypot(*np.diff(p, axis=0).T).sum()) if len(p) > 1 else 0.0
def disc_close(m, r):
    """Morphological closing by a disc of radius r px."""
    return edt(edt(~m) <= r) > r

# ------------------------------------------------------------------ 2. width split
def split_by_width(m):
    """-> (wide, narrow): wide is where a disc of the widest satin fits, plus narrow rims and stubs that belong to it."""
    r = R('satin_max_width_mm') * PPM / 2; dt = edt(m)
    core = dt > r
    wide = (edt(~core) <= r) & m if core.any() else np.zeros_like(m)
    narrow = m & ~wide
    if wide.any() and narrow.any():
        cc, n = ndi.label(narrow); near = cv2.dilate(wide.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        for i, sl in enumerate(ndi.find_objects(cc), 1):
            sl = tuple(slice(max(s.start - 1, 0), s.stop + 1) for s in sl); c = cc[sl] == i
            rim = c & ~cv2.erode(c.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
            touch = (rim & near[sl]).sum()
            if not touch: continue
            half = max(float(dt[sl][c].max()), 1.0); ratio = c.sum() / (2 * half) / (2 * half)   # length in widths
            if touch / max(rim.sum(), 1) > R('attach_touch_fraction') or ratio < R('attach_max_ratio'): wide[sl] |= c      # a band that only links wide parts stays a band (satin along its contour)
        narrow = m & ~wide
    return wide, narrow

# ------------------------------------------------------------------ 3. base under lines
def thin_part(m, d_mm):
    """Where no disc of this diameter fits inside m."""
    r = d_mm * PPM / 2; core = edt(m) > r
    return m & ~(edt(~core) <= r) if core.any() else m.copy()

def is_blob(q):
    """A compact, convex, roughly round piece (dot, bead, scale, stud): judged from its own outline only."""
    area = int(q.sum())
    if area < R('blob_min_mm2') * PPM ** 2: return False
    ys, xs = np.nonzero(q); pts = np.stack([xs, ys], 1).astype(np.int32); hull = cv2.convexHull(pts)
    hm = np.zeros(q.shape, np.uint8); cv2.fillConvexPoly(hm, hull, 1); (_, (a_, b_), _) = cv2.minAreaRect(pts)
    return area / max(int(hm.sum()), 1) >= R('blob_solidity') and (max(a_, b_) + 1) / (min(a_, b_) + 1) <= R('blob_max_aspect')

def bases(M, colors):
    """-> wide[c] (fill area of colour c, including the thin lines of other colours it runs under), Hc[c] (colour c plus every
    small shape of another colour that lies on it), share[c], owner.
    Lines: a part of colour b thinner than the line limit that crosses or parts pieces of colour a (each at least that thick)
    is covered by a's base and sewn on top - unless it is the gap between two compact blobs, which stay separate objects.
    Holes: what lies in a small hole of a shape sits on that shape if the shape is thick enough to carry it; a shape that is
    only a thin net round three or more such holes is ground - judged with its holes filled, sewn with the holes open."""
    H, W = next(iter(M.values())).shape; lim = R('line_on_base_max_mm')
    narrow0 = {c: split_by_width(M[c])[1] for c in colors}
    share = {c: float(narrow0[c].sum()) / max(int(M[c].sum()), 1) for c in colors}
    line = {c: thin_part(M[c], lim) for c in colors}; r = lim * PPM / 2 + 2
    best = np.full((H, W), np.inf, np.float32); owner = np.full((H, W), -1, np.int16); labs = {}
    for c in colors:
        labs[c] = lab, n = ndi.label(M[c]); body = M[c] & ~line[c]
        if not body.any(): continue
        cand = np.zeros((H, W), bool)
        for b in colors:
            if b != c: cand |= line[b]
        d = edt(~body); claim = (edt(d <= r) > r) & cand
        if n > 1 and claim.any():                                   # a claim that would join two compact blobs is dropped
            blob = np.array([False] + [is_blob(lab[sl] == j) for j, sl in enumerate(ndi.find_objects(lab), 1)])
            cl, m = ndi.label(claim, np.ones((3, 3))); near = ndi.grey_dilation(cl, size=(5, 5)); at = (near > 0) & M[c]
            pairs = np.unique(np.stack([near[at], lab[at]], 1), axis=0)
            cnt = np.bincount(pairs[:, 0], weights=blob[pairs[:, 1]].astype(float), minlength=m + 1)
            claim &= ~(cnt >= 2)[cl]
        better = claim & (d < best); best[better] = d[better]; owner[better] = c
    paper = np.ones((H, W), bool)
    for c in colors: paper &= ~M[c]
    holes = []; net = {c: np.zeros((H, W), bool) for c in colors}
    for c in colors:
        cc, n = ndi.label(~M[c]); cand = []; lab = labs[c][0]
        for j, sl in enumerate(ndi.find_objects(cc), 1):
            if sl[0].start == 0 or sl[1].start == 0 or sl[0].stop == H or sl[1].stop == W: continue
            q = cc[sl] == j
            if paper[sl][q].any(): continue
            width = 2 * float(cv2.distanceTransform(np.pad(q, 1).astype(np.uint8), cv2.DIST_L2, 3).max()) / PPM
            if width >= R('satin_max_width_mm'): continue           # a big shape inside: the base is cut out under it instead
            cand.append((sl, q, width))
        per_piece = {}
        for sl, q, width in cand:
            inside = [b for b in colors if b != c and M[b][sl][q].any()]
            pad = int(width * PPM) + 2; s2 = tuple(slice(max(a_.start - pad, 0), min(a_.stop + pad, lim_)) for a_, lim_ in zip(sl, (H, W)))
            q2 = np.zeros((s2[0].stop - s2[0].start, s2[1].stop - s2[1].start), bool)
            q2[sl[0].start - s2[0].start:sl[0].stop - s2[0].start, sl[1].start - s2[1].start:sl[1].stop - s2[1].start] = q
            m_ = M[c][s2] & (cv2.distanceTransform((~q2).astype(np.uint8), cv2.DIST_L2, 3) <= width * PPM)      # the shape within one hole-width of the hole
            lb, _ = ndi.label(m_ | q2); m_ &= lb == lb[q2][0]
            wall = 2 * float(cv2.distanceTransform(np.pad(m_, 1).astype(np.uint8), cv2.DIST_L2, 3).max()) / PPM
            if len(inside) == 1 and width >= R('hole_fill_below_mm') and share[inside[0]] < share[c] and wall >= R('run_max_width_mm'): continue   # an opening that shows the colour underneath, in a ring thick enough to sew
            if wall >= R('carry_min_ratio') * width: holes.append((int(q.sum()), c, sl, q)); continue
            ring = cv2.dilate(q.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & (lab[sl] > 0)      # a thin wall round the hole: ground, if there are several
            if ring.any(): per_piece.setdefault(int(lab[sl][ring].max()), []).append((sl, q))
        for piece, lst in per_piece.items():
            if len(lst) >= R('net_min_holes'):
                for sl, q in lst: net[c][sl] |= q
    held = np.zeros((H, W), bool)
    for _, c, sl, q in sorted(holes, key=lambda h: h[0]): owner[sl][q] = c; held[sl][q] = True      # nested shapes: the outermost carries all of it, so nothing is three deep
    wide = {}
    def wide_of(c, G):
        out = ~net[c] & ~(held & (owner != c)); return split_by_width((G | net[c]) & ~(held & (owner != c)))[0] & out
    for c in colors: wide[c] = wide_of(c, M[c] | (owner == c))
    own = np.zeros((H, W), bool)                                    # a piece that joined its own colour's base is nobody's line
    for c in colors: own |= wide[c] & M[c]
    for c in colors:                                                # a thin line of the base colour that reaches its base only across things sewn on top
        lab, n = ndi.label(M[c] & wide[c])                          # would be swallowed by their compensation: it stays a line and is sewn on top
        if n < 2: continue
        core = set(np.unique(lab[M[c] & ~narrow0[c]])) - {0}; d = edt(M[c])
        for j, sl in enumerate(ndi.find_objects(lab), 1):
            if j in core: continue
            q = lab[sl] == j
            if 2 * float(d[sl][q].max()) / PPM < R('thin_satin_below_mm'): wide[c][sl][q] = False
    Hc = {}
    for c in colors:
        Hc[c] = (M[c] | (owner == c)) & ~(own & ~M[c])
        if (wide[c] & own & ~M[c]).any(): wide[c] = wide_of(c, Hc[c])
    return wide, Hc, share, owner

def fill_angle(c):
    ys, xs = np.nonzero(c); pts = np.stack([xs, ys], 1).astype(float); pts -= pts.mean(0)
    if len(pts) < 10: return R('fill_default_angle')
    w, v = np.linalg.eigh(np.cov(pts.T))
    if math.sqrt(max(w[1], 1e-9) / max(w[0], 1e-9)) < R('fill_elongated_ratio'): return R('fill_default_angle')
    return (math.degrees(math.atan2(-v[1, 1], v[0, 1])) + R('fill_axis_offset_deg')) % 180

def rings_of(c, off):
    cs, hier = cv2.findContours(c.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); d = ''
    if hier is None: return d
    for i, k in enumerate(cs):
        if hier[0][i][3] == -1 and cv2.contourArea(k) < R('fill_min_mm2') * PPM ** 2: continue
        if hier[0][i][3] != -1 and cv2.contourArea(k) < 1.0 * PPM ** 2: continue
        k = cv2.approxPolyDP(k, 0.8, True)[:, 0, :]
        if len(k) >= 3: d += 'M ' + ' L '.join(P(x + off[1], y + off[0]) for x, y in k) + ' Z '
    return d

# ------------------------------------------------------------------ 4. strokes
def calm(w):
    """Rail widths along a column: take out the bulge where another stroke joins it."""
    n = len(w)
    if n < 9: return w
    k = int(min(n // 2 * 2 - 1, max(9, 2 * int(1.5 * np.median(w)) + 1)))
    return np.minimum(w, ndi.median_filter(w, size=k, mode='nearest') * 1.25 + 1)

def wmedian(v, w):
    v, w = np.asarray(v, float), np.asarray(w, float); o = np.argsort(v); cs = np.cumsum(w[o])
    return float(v[o][min(int(np.searchsorted(cs, cs[-1] / 2)), len(v) - 1)])

def make_nets(edges, thin):
    """Run lines -> connected drawings. edges: [(pts, free0, free1)]. Ends that meet (within 0.6 mm) share a node."""
    if not edges: return []
    ends = [(i, e) for i in range(len(edges)) for e in (0, 1)]; xy = np.array([edges[i][0][0 if e == 0 else -1] for i, e in ends]); par = list(range(len(ends)))
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for a, b in cKDTree(xy).query_pairs(r=6.0):
        if not (edges[ends[a][0]][1 + ends[a][1]] and edges[ends[b][0]][1 + ends[b][1]]): par[find(a)] = find(b)
    roots = sorted(set(find(k) for k in range(len(ends)))); nid = {r: n for n, r in enumerate(roots)}
    node_xy = np.array([xy[[k for k in range(len(ends)) if find(k) == r]].mean(0) for r in roots])
    comp = list(range(len(roots)))
    def cf(a):
        while comp[a] != a: comp[a] = comp[comp[a]]; a = comp[a]
        return a
    E = []
    for i, (pts, f0, f1) in enumerate(edges):
        a, b = nid[find(2 * i)], nid[find(2 * i + 1)]; pts = np.array(pts, float); pts[0], pts[-1] = node_xy[a], node_xy[b]
        E.append((a, b, pts)); comp[cf(a)] = cf(b)
    nets = {}
    for a, b, pts in E: nets.setdefault(cf(a), []).append((a, b, pts))
    out = []
    for es in nets.values():
        ids = sorted(set(n for a, b, _ in es for n in (a, b))); re = {n: k for k, n in enumerate(ids)}
        out.append(dict(kind='net', nodes=node_xy[ids], edges=[(re[a], re[b], pts) for a, b, pts in es], thin=thin, root=None, last=None))
    return out

def net_tour(net, root, last):
    """One-stroke drawing from node `root` to node `last`: side branches are walked out with a plain run and back with the bean
    stitch; the way from root to last is sewn once with the bean stitch, so the needle ends where the next object begins."""
    adj = {}
    for k, (a, b, pts) in enumerate(net['edges']): adj.setdefault(a, []).append((k, b, pts)); adj.setdefault(b, []).append((k, a, pts[::-1]))
    prev = {root: None}; queue = [root]                             # shortest way root -> last
    while queue:
        n = queue.pop(0)
        for k, other, pts in adj.get(n, []):
            if other not in prev: prev[other] = (n, k, pts); queue.append(other)
    way = []; n = last if last in prev else root
    while prev[n] is not None: way.append(prev[n] + (n,)); n = prev[n][0]
    way.reverse(); on_way = {k for _, k, _, _ in way}
    if len(net['edges']) == len(net['nodes']) and not way and all(len(v) == 2 for v in adj.values()):      # a closed line: once around
        seq, n, used = [], root, set()
        while True:
            nxt = [(k, o, p) for k, o, p in adj[n] if k not in used]
            if not nxt: break
            k, o, p = nxt[0]; used.add(k); seq.append((p, True)); n = o
        return seq
    seq, seen_e, seen_n = [], set(), {root}
    def visit(n):
        for k, other, pts in adj.get(n, []):
            if k in seen_e or k in on_way: continue
            seen_e.add(k); seq.append((pts, False))
            if other not in seen_n: seen_n.add(other); visit(other)
            seq.append((pts[::-1], True))
    n = root
    for _, k, pts, other in way: visit(n); seq.append((pts, True)); seen_n.add(other); n = other
    visit(n); return seq

def stroke_objects(mask):
    """Narrow part of one colour -> satin columns and run drawings (nets), plus what neither could cover (rest).
    At a junction the most collinear pair of branches becomes one through column if it turns less than the corner limit;
    every other branch stops the rulebook overlap inside the through stroke and must be sewn before it."""
    H, W = mask.shape
    paths, dt = geom.skeleton_paths(mask, 0.3)
    def at(p): return float(dt[int(round(p[1])) % H, int(round(p[0])) % W])
    allP = []
    for p, f0, f1, r0, r1 in paths:
        if len(p) < 2: continue
        p = np.asarray(p, float)
        if not f0 and not f1 and len(p) > 8 and np.hypot(*(p[0] - p[-1])) < min(1.2 * PPM, arc(p) / 4): p = np.vstack([p, p[:1]])     # a closed loop closes
        q = p.round().astype(int)
        allP.append(dict(pts=p, free=[bool(f0), bool(f1)], w=2 * float(np.median(dt[q[:, 1].clip(0, H - 1), q[:, 0].clip(0, W - 1)])), len=arc(p)))
    # which clusters of strokes (a word, a small drawing) are too thin or too tight for satin: those become run drawings
    cl, ncl = ndi.label(cv2.dilate(mask.astype(np.uint8), geom.ell(R('word_gap_mm'))))
    by = {}; gl, ngl = ndi.label(mask); height = {}                # glyph height: longer side of each connected piece, median per cluster
    for j, sl in enumerate(ndi.find_objects(gl), 1):
        ys, xs = np.nonzero(gl[sl] == j)
        if len(ys) < 1.0 * PPM ** 2: continue
        height.setdefault(int(cl[sl][ys[0], xs[0]]), []).append(max(cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32))[1]) / PPM)
    for p in allP:
        m_ = p['pts'][len(p['pts']) // 2]; p['cl'] = int(cl[int(round(m_[1])) % H, int(round(m_[0])) % W]); by.setdefault(p['cl'], []).append(p)
    bean, small = {}, 0
    for k, ps in by.items():
        w = wmedian([p['w'] for p in ps], [max(p['len'], 1) for p in ps]) / PPM
        h = float(np.median(height[k])) if k in height else 0.0
        ws = sorted((p['w'] / PPM, max(p['len'], 1)) for p in ps); tot = sum(l for _, l in ws); acc = 0.0; w90 = ws[-1][0]
        for wi, li in ws:
            acc += li
            if acc >= 0.9 * tot: w90 = wi; break
        if w < R('run_max_width_mm') or (w < R('thin_satin_below_mm') and h < R('run_letter_below_mm') and w90 < R('uniform_thin_factor') * R('thin_satin_below_mm')):   # outline runs only for evenly thin lettering
            bean[k] = w; small += len(height.get(k, [])) >= 2 and h < R('small_letter_warn_mm')
    claimed = np.zeros((H, W), np.uint8); run_edges = []; rings = []
    for k in bean:
        if bean[k] < R('run_max_width_mm'): continue               # 1.0-1.5 mm strokes: two run lines, one along each edge, a quarter width in
        m_ = (cl == k) & mask; claimed[m_] = 1; inner = cv2.erode(m_.astype(np.uint8), geom.ell(bean[k] / 2))
        for cnt in cv2.findContours(inner, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)[0]:
            r = cnt[:, 0, :].astype(float)
            if len(r) < 8: continue
            cut = list(range(0, len(r) - 5, 10)) if len(r) >= 25 else [0, len(r) // 2]; r2 = np.vstack([r, r[:1]]); cut2 = cut + [len(r)]
            rings.append(dict(kind='net', nodes=r[cut], edges=[(i, (i + 1) % len(cut), r2[cut2[i]:cut2[i + 1] + 1]) for i in range(len(cut))], thin=True, root=None, last=None))
    for p in allP:
        p['run'] = p['cl'] in bean and (bean[p['cl']] >= R('run_max_width_mm') or p['w'] / PPM < R('thin_satin_below_mm') or p['len'] < R('satin_in_drawing_min_ratio') * p['w'])
        if p['run'] and bean[p['cl']] < R('run_max_width_mm'):     # a clearly wider, long stroke inside a thin drawing keeps its satin
            run_edges.append((p['pts'], p['free'][0], p['free'][1], True))
            cv2.polylines(claimed, [p['pts'].round().astype(np.int32)], False, 1, max(2, int(p['w']) + 3))
    Pth = [p for p in allP if not p['run'] and (p['len'] >= mm(R('min_stroke_len_mm')) or all(p['free']))]
    def endpt(i, e): return Pth[i]['pts'][0 if e == 0 else -1]
    def inward(i, e, L):                      # unit vector from the end into its branch
        pts = Pth[i]['pts'] if e == 0 else Pth[i]['pts'][::-1]
        k = min(len(pts) - 1, max(3, int(L))); d = pts[k] - pts[0]; n = np.hypot(*d)
        return d / n if n > 0 else np.array([1.0, 0.0])
    ends = [(i, e) for i, p in enumerate(Pth) for e in (0, 1) if not p['free'][e]]
    link, stop = {}, {}                       # through partner of an end; stop info of an end
    if ends:
        xy = np.array([endpt(i, e) for i, e in ends]); par = list(range(len(ends)))
        def find(a):
            while par[a] != a: par[a] = par[par[a]]; a = par[a]
            return a
        for a, b in cKDTree(xy).query_pairs(r=6.0): par[find(a)] = find(b)
        groups = {}
        for k in range(len(ends)): groups.setdefault(find(k), []).append(k)
        thin = R('thin_satin_below_mm') * PPM
        for g in groups.values():
            centre = xy[g].mean(0); half = max(at(centre), 1.0); dirs = [inward(*ends[k], 1.5 * half + 6) for k in g]
            if len(g) == 2 and ends[g[0]][0] == ends[g[1]][0]:                      # a closed ring: its two ends lap over each other
                for k in g: stop[ends[k]] = dict(kind='loop', half=half)
                continue
            best = None
            for a in range(len(g)):
                for b in range(a + 1, len(g)):
                    if ends[g[a]][0] == ends[g[b]][0]: continue
                    turn = math.degrees(math.acos(float(np.clip(-(dirs[a] @ dirs[b]), -1, 1))))
                    if best is None or turn < best[0]: best = (turn, a, b)
            if best is None or best[0] > R('junction_turn_max_deg'):
                for k in g: stop[ends[k]] = dict(kind='meet', half=half)
                continue
            _, a, b = best; link[ends[g[a]]] = ends[g[b]]; link[ends[g[b]]] = ends[g[a]]
            axis = dirs[a] - dirs[b]; axis /= max(np.hypot(*axis), 1e-9); wt = (Pth[ends[g[a]][0]]['w'] + Pth[ends[g[b]][0]]['w']) / 2
            for q, k in enumerate(g):
                if q in (a, b): continue
                ang = math.degrees(math.acos(float(np.clip(abs(dirs[q] @ axis), 0, 1))))
                if wt <= thin and Pth[ends[k][0]]['w'] <= thin: ov = 0.0                       # two thin strokes: drawn to the edge only
                elif wt < R('lettering_scale_mm') * PPM: ov = R('overlap_small_mm')
                else: ov = R('overlap_design_mm')
                if ang < R('oblique_below_deg'): ov = max(ov, R('overlap_oblique_mm'))
                stop[ends[k]] = dict(kind='stop', half=half, ov=max(ov * PPM, 1.0), onto=ends[g[a]][0])
    # chain branches through their links
    used, chains = set(), []
    for s in range(len(Pth)):
        if s in used: continue
        cur, port, seen = s, 0, {s}
        while (cur, port) in link:
            j, f = link[(cur, port)]
            if j in seen: break
            seen.add(j); cur, port = j, 1 - f
        seq, c, p = [], cur, port
        while True:
            used.add(c); seq.append((c, p)); out = (c, 1 - p)
            if out not in link: break
            j, f = link[out]
            if j in used: break
            c, p = j, f
        chains.append(seq)
    chain_of = {c: k for k, seq in enumerate(chains) for c, _ in seq}
    raw = [np.vstack([Pth[c]['pts'] if p == 0 else Pth[c]['pts'][::-1] for c, p in seq]) for seq in chains]
    cend = [((seq[0][0], seq[0][1]), (seq[-1][0], 1 - seq[-1][1])) for seq in chains]
    cfree = [(Pth[e0[0]]['free'][e0[1]], Pth[e1[0]]['free'][e1[1]]) for e0, e1 in cend]
    polys = {}
    def through_poly(k):                       # outline of a whole chain, before any of its ends are cut
        if k not in polys:
            col = geom.column(raw[k], cfree[k][0], cfree[k][1], mask, dt, mm(0.2)); polys[k] = None
            if col is not None:
                c, nrm, wl, wr = col; wl, wr = calm(wl), calm(wr)
                polys[k] = np.vstack([c + nrm * wl[:, None], (c - nrm * wr[:, None])[::-1]]).round().astype(np.int32)
        return polys[k]
    def extend(pts, length):                   # lengthen the start of a path along its own direction
        k = min(len(pts) - 1, 6); d = pts[0] - pts[k]; n = np.hypot(*d)
        return np.vstack([pts[0] + d / n * length, pts]) if n > 0 and length > 0 else pts
    def cut_into(q, poly, ov, half):
        """q starts at the junction. Keep it from the point that lies `ov` px inside the through stroke, so no fabric shows."""
        if poly is None: return q
        rad = int(3 * half + 25); x0, y0 = int(q[0][0]) - rad, int(q[0][1]) - rad
        crop = np.zeros((2 * rad + 1, 2 * rad + 1), np.uint8); cv2.fillPoly(crop, [poly - np.array([x0, y0])], 1)
        din = cv2.distanceTransform(crop, cv2.DIST_L2, 3); lim = 2.5 * half + 20; s = 0.0; d = []
        for i, p in enumerate(q):
            if i: s += float(np.hypot(*(q[i] - q[i - 1])))
            if s > lim: break
            x, y = int(round(p[0])) - x0, int(round(p[1])) - y0
            d.append(float(din[y, x]) if 0 <= x <= 2 * rad and 0 <= y <= 2 * rad else 0.0)
        if d[0] < ov: return extend(q, min(ov - d[0], half))
        i = 0
        while i + 1 < len(d) and d[i + 1] >= ov: i += 1
        return q[i:] if len(q) - i >= 2 else q[-2:]
    def split_corners(pts, depth=0):
        """A centre line that turns more than the limit within one stroke width is cut there; both legs run past the corner."""
        q = geom.resample(pts, 2.0)
        if len(q) < 12 or depth > 6: return [pts]
        best = (0.0, None, 0)
        for i in range(4, len(q) - 4):
            half = max(at(q[i]), 2.0); k = int(min(max(3, round(half / 2 * 1.2)), i, len(q) - 1 - i))
            a, b = q[i] - q[i - k], q[i + k] - q[i]; na, nb = np.hypot(*a), np.hypot(*b)
            if na < 1 or nb < 1: continue
            turn = math.degrees(math.acos(float(np.clip(a @ b / na / nb, -1, 1))))
            if turn > best[0]: best = (turn, i, half)
        turn, i, half = best
        if i is None or turn <= R('junction_turn_max_deg'): return [pts]
        k = int(round(half / 2)) + 1
        if i - k < 4 or i + k > len(q) - 5: return [pts]
        left, right = q[:i - k + 1][::-1], q[i + k:]                       # both start at the corner side
        left, right = extend(left, half * 1.9), extend(right, half * 1.9)  # reach the outer edge of the corner
        return split_corners(left[::-1], depth + 1) + split_corners(right, depth + 1)
    objs, covered, waits_of = [], np.zeros((H, W), np.uint8), []
    lo = R('satin_min_draw_mm') * PPM / 2
    for k, seq in enumerate(chains):
        pts = raw[k]; (e0, e1), (f0, f1) = cend[k], cfree[k]; waits = set()
        for end, rev in ((e0, False), (e1, True)):
            s = stop.get(end)
            if s is None or end in link: continue
            q = pts[::-1] if rev else pts
            if s['kind'] == 'stop': q = cut_into(q, through_poly(chain_of[s['onto']]), s['ov'], s['half']); waits.add(chain_of[s['onto']])
            elif s['kind'] == 'loop': q = extend(q, R('loop_overlap_mm') * PPM / 2)
            else: q = extend(q, 0.9 * s['half'])
            pts = q[::-1] if rev else q
        pieces = split_corners(pts)
        for n, piece in enumerate(pieces):
            col = geom.column(piece, f0 and n == 0, f1 and n == len(pieces) - 1, mask, dt, mm(0.2))
            if col is None: continue
            c, nrm, wl, wr = col; wl, wr = calm(wl), calm(wr); width = float(np.median(wl + wr)) / PPM; length = len(c) * 0.2
            if length < 1.2 * width or length < 1.5: continue
            if width < R('run_max_width_mm'):                                              # too thin for satin: a run line
                run_edges.append((c[::3] if len(c) > 6 else c, True, True, False))
                cv2.polylines(claimed, [c.round().astype(np.int32)], False, 1, max(2, int(width * PPM) + 2)); continue
            idx = sorted(set(list(range(0, len(c), 4)) + [len(c) - 1]))
            if len(idx) < 3: continue
            poly = np.vstack([c + nrm * np.maximum(wl, 1.0)[:, None], (c - nrm * np.maximum(wr, 1.0)[:, None])[::-1]]).round().astype(np.int32)
            objs.append(dict(kind='satin', c=c[idx], L=(c + nrm * np.maximum(wl, lo)[:, None])[idx], R=(c - nrm * np.maximum(wr, lo)[:, None])[idx],
                             width=width, length=length, chain=k, poly=poly)); waits_of.append(waits - {k})
            one = np.zeros((H, W), np.uint8); cv2.fillPoly(one, [poly], 1); covered += one
    by_chain = {}
    for i, o in enumerate(objs): by_chain.setdefault(o['chain'], []).append(i)
    for i, o in enumerate(objs): o['deps'] = set(j for k in waits_of[i] for j in by_chain.get(k, []))    # stopping strokes come first
    nets = make_nets([e[:3] for e in run_edges if e[3]], True) + make_nets([e[:3] for e in run_edges if not e[3]], False) + rings
    for o in nets: o['deps'] = set()
    rest = cv2.morphologyEx((mask & (covered == 0) & (claimed == 0)).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(0.6)).astype(bool)
    info = dict(satins=len(objs), run_drawings=len(nets), run_lines=sum(len(o['edges']) for o in nets), junctions_through=len(link) // 2,
                stopped_ends=sum(1 for s in stop.values() if s['kind'] == 'stop'), corners_met=sum(1 for s in stop.values() if s['kind'] == 'meet') // 2,
                rings=sum(1 for s in stop.values() if s['kind'] == 'loop') // 2, run_clusters=len(bean), small_text_clusters=small)
    drawn = np.zeros((H, W), np.uint8)                             # what the run lines really stand for: the stroke within reach of a sewn line
    for nt in nets:
        for _, _, pts in nt['edges']: cv2.polylines(drawn, [np.asarray(pts).round().astype(np.int32)], False, 1, int(R('thin_satin_below_mm') * PPM) + 2)
    return objs + nets, rest, covered, info, (claimed > 0) & mask & (drawn > 0)

def blob_column(c, mask):
    """A small compact leftover (a dot, an eye): one satin across it along its long axis."""
    H, W = mask.shape; ys, xs = np.nonzero(c); pts = np.stack([xs, ys], 1).astype(float); mu = pts.mean(0)
    w, v = np.linalg.eigh(np.cov((pts - mu).T)); ax = v[:, 1]; t = (pts - mu) @ ax
    line = mu + np.linspace(t.min(), t.max(), max(4, int(t.max() - t.min())))[:, None] * ax
    col = geom.column(line, False, False, c, edt(c), mm(0.2))
    if col is None: return None
    cc, nrm, wl, wr = col; width = float(np.median(wl + wr)) / PPM
    if width < R('run_max_width_mm') or width > R('satin_max_width_mm') or len(cc) < 3: return None
    idx = sorted(set(list(range(0, len(cc), 3)) + [len(cc) - 1]))
    if len(idx) < 3: return None
    poly = np.vstack([cc + nrm * np.maximum(wl, 1.0)[:, None], (cc - nrm * np.maximum(wr, 1.0)[:, None])[::-1]]).round().astype(np.int32)
    return dict(kind='satin', c=cc[idx], L=(cc + nrm * np.maximum(wl, 0.6)[:, None])[idx], R=(cc - nrm * np.maximum(wr, 0.6)[:, None])[idx],
                width=width, length=len(cc) * 0.2, chain=-1, poly=poly, deps=set())

# ------------------------------------------------------------------ 5. colour stops
def plan_stops(cols, area, sobjs, thick, lum):
    """cols: every sewn colour. sobjs[c]: [(fills it sits on or touches, stroke colours it must follow, obj)].
    -> [[colour, has_fill, [stroke objs]]] with the fewest stops; larger fills earlier among equals.
    A stroke is sewn in its colour's fill stop when everything under or beside it is already sewn; otherwise in a later stop."""
    sig = {c: {} for c in cols}
    for c in cols:
        for dF, dS, o in sobjs.get(c, []): sig[c].setdefault((frozenset(dF), frozenset(dS), bool(o.get('top'))), []).append(o)
    def simulate(order):
        doneF, doneS, pend, stops = set(), set(c for c in cols if not sig[c]), {c: dict(sig[c]) for c in cols if sig[c]}, []
        for c in order:
            if area.get(c, 0): doneF.add(c)
            ready = [k for k in pend.get(c, {}) if k[0] <= doneF | {c} and k[1] <= doneS]
            objs = [o for k in ready for o in pend[c].pop(k)]
            if c in pend and not pend[c]: doneS.add(c)
            if area.get(c, 0) or objs: stops.append([c, bool(area.get(c, 0)), objs])
        rest = sorted([c for c in pend if pend[c]], key=lambda c: (-thick[c], -lum[c]))      # thick first, thin lines last, dark last
        def emit(c, keys):
            objs = [o for k in keys for o in pend[c].pop(k)]
            if not objs: return
            if stops and stops[-1][0] == c: stops[-1][2] += objs
            else: stops.append([c, False, objs])
            if not pend[c]: doneS.add(c)
        while any(pend[c] for c in rest):
            moved = False
            for c in rest:
                keys = [k for k in pend[c] if k[1] <= doneS]
                if keys and len(keys) == len(pend[c]): emit(c, keys); moved = True      # a colour comes back once, when all its waiting strokes can be sewn
            if moved: continue
            plain = [(c, [k for k in pend[c] if not k[2]]) for c in rest]                    # a circle: what is not sewn on top of something goes first
            if not any(ks for _, ks in plain): plain = [(c, list(pend[c])) for c in rest]
            for c, ks in plain: emit(c, ks)
        return stops
    big_first = sorted(cols, key=lambda c: -area.get(c, 0))
    if len(cols) > 7: return simulate(big_first)
    best = None
    for order in itertools.permutations(big_first):
        s = simulate(order); key = (len(s), sum(i * area.get(c, 0) for i, c in enumerate(order)))
        if best is None or key < best[0]: best = (key, s)
    return best[1]

# ------------------------------------------------------------------ 6. route
def finish(o, H, W):
    """Mask (bbox slice + crop) and outline points of an object, for ordering, cover and connectors."""
    if o['kind'] == 'net':
        o['bpts'] = np.asarray(o['nodes'], float); o['sl'] = None; return o
    if o['kind'] == 'satin':
        p = o['poly']; x0, y0 = min(max(int(p[:, 0].min()) - 1, 0), W - 1), min(max(int(p[:, 1].min()) - 1, 0), H - 1); x1, y1 = min(int(p[:, 0].max()) + 2, W), min(int(p[:, 1].max()) + 2, H)
        m = np.zeros((max(y1 - y0, 1), max(x1 - x0, 1)), np.uint8); cv2.fillPoly(m, [p - np.array([x0, y0])], 1); o['sl'] = (slice(y0, y0 + m.shape[0]), slice(x0, x0 + m.shape[1])); o['m'] = m.astype(bool)
    cs, _ = cv2.findContours(o['m'].astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    b = np.vstack([k[:, 0, :] for k in cs]) if cs else np.zeros((0, 2), int)
    if len(b) == 0: b = np.array([[0, 0]])
    o['bpts'] = (b[::2] if len(b) > 16 else b).astype(float) + np.array([o['sl'][1].start, o['sl'][0].start]); return o

def crop_of(o, H, W):
    """(bbox slice, mask) of any object; a run drawing is its lines, one pixel wide."""
    if o['kind'] != 'net': return o['sl'], o['m'].astype(np.uint8)
    allp = np.vstack([e[2] for e in o['edges']]); lo = np.clip(np.floor(allp.min(0)).astype(int), 0, [W - 1, H - 1]); hi = np.clip(np.ceil(allp.max(0)).astype(int) + 1, lo + 1, [W, H])
    m = np.zeros((hi[1] - lo[1], hi[0] - lo[0]), np.uint8)
    for _, _, pts in o['edges']: cv2.polylines(m, [(pts - lo).round().astype(np.int32)], False, 1, 1)
    return (slice(lo[1], hi[1]), slice(lo[0], hi[0])), m

def order_group(group, pos, done_ids):
    """Nearest neighbour from `pos`; an object waits for the objects it depends on if they are in the same group."""
    if not group: return [], pos
    ids = {id(o) for o in group}; starts = np.cumsum([0] + [len(o['bpts']) for o in group])[:-1]; allp = np.vstack([o['bpts'] for o in group])
    done = np.zeros(len(group), bool); out = []; cur = None
    while not done.all():
        d = cur['tree'].query(allp)[0] if cur is not None else np.hypot(*(allp - pos).T)
        dm = np.minimum.reduceat(d, starts); dm[done] = np.inf
        for i, o in enumerate(group):
            if not done[i] and any(id(x) in ids and id(x) not in done_ids for x in o.get('dep_objs', ())): dm[i] += 1e6
        i = int(np.argmin(dm)); cur = group[i]; done[i] = True; done_ids.add(id(cur)); out.append(cur)
        if 'tree' not in cur: cur['tree'] = cKDTree(cur['bpts'])
    return out, out[-1]['bpts'].mean(0)

def connect(seq, lastidx, deny=()):
    """For each pair of consecutive objects in one stop: where the first ends, where the next starts, and how the thread gets there.
    touch: they meet.  travel: a run hidden under stitching that comes later (kept inside it).  hop: a bare move no longer than
    the no-trim distance.  trim: everything else."""
    H, W = lastidx.shape; m0, m1 = R('travel_min_margin_mm') * PPM, R('travel_margin_mm') * PPM; hop = R('no_trim_gap_mm') * PPM
    longest = R('seconds_per_trim') * R('machine_spm') / 60 * R('run_stitch_mm') * PPM       # beyond this a trim is quicker than the travel
    stats = dict(touch=0, travel=0, hop=0, trim=0, travel_mm=0.0); conns = []; ids = []
    for i in range(len(seq) - 1):
        A, B = seq[i], seq[i + 1]
        if A['stop'] != B['stop']: continue
        ac, bc = A['bpts'], B['bpts']
        d, j = cKDTree(ac).query(bc); jb = int(np.argmin(d)); pb, pa, g = bc[jb], ac[j[jb]], float(d[jb]); how, path = 'trim', None
        if g <= R('touch_gap_mm') * PPM: how = 'touch'
        elif g <= longest and i not in deny:
            pad = int(min(g, 400) + 60); x0, y0 = int(max(min(pa[0], pb[0]) - pad, 0)), int(max(min(pa[1], pb[1]) - pad, 0)); x1, y1 = int(min(max(pa[0], pb[0]) + pad, W)), int(min(max(pa[1], pb[1]) + pad, H))
            depth = cv2.distanceTransform((lastidx[y0:y1, x0:x1] > i).astype(np.uint8), cv2.DIST_L2, 3)
            cost = np.where(depth >= m0, 1 + 3 * np.clip(1 - depth / m1, 0, 1), 200.0)
            def cells(pts, ref):
                q = pts[np.hypot(*(pts - ref).T) <= g + pad].round().astype(int); q = q[(q[:, 0] >= x0) & (q[:, 0] < x1) & (q[:, 1] >= y0) & (q[:, 1] < y1)]
                return [(int(y - y0), int(x - x0)) for x, y in q]
            st, en = cells(ac, pb), cells(bc, pa)
            if st and en:
                mcp = MCP_Geometric(cost, fully_connected=True); cum, _ = mcp.find_costs(st, en, find_all_ends=False)
                e = min(en, key=lambda t: cum[t])
                if np.isfinite(cum[e]):
                    tb = np.array(mcp.traceback(e)); path = tb[:, ::-1].astype(float) + np.array([x0, y0]); L = arc(path)
                    step = np.hypot(*np.diff(path, axis=0).T) if len(path) > 1 else np.zeros(0); open_ = depth[tb[:, 0], tb[:, 1]] < m0
                    bare = float(step[open_[1:] & open_[:-1]].sum()) + float(step[open_[1:] ^ open_[:-1]].sum()) / 2      # length not under later stitching
                    if bare <= hop and L <= longest: how = 'hop' if L <= hop else 'travel'; pa, pb = path[0], path[-1]
        A['exit'], B['entry'] = pa, pb; stats[how] += 1
        if how == 'trim': stats.setdefault('trims_at', []).append([A['stop'], A['kind'], B['kind'], round(g / PPM, 1), [round(float(v) / PPM, 1) for v in pa], [round(float(v) / PPM, 1) for v in pb]])
        if A['kind'] == 'net': A['last'] = int(np.argmin(np.hypot(*(A['nodes'] - pa).T))); A['exit'] = pa = A['nodes'][A['last']]
        if B['kind'] == 'net': B['root'] = int(np.argmin(np.hypot(*(B['nodes'] - pb).T))); B['entry'] = B['nodes'][B['root']]
        if how == 'travel':
            path = cv2.approxPolyDP(path.astype(np.float32)[:, None, :], 1.2, False)[:, 0, :].astype(float); path[0], path[-1] = A['exit'], B['entry']
            A['travel'] = path; conns.append(path); ids.append(i); stats['travel_mm'] += arc(path) / PPM
    stats['travel_mm'] = round(stats['travel_mm'], 1); stats['connector_ids'] = ids
    return stats, conns

# ------------------------------------------------------------------ SVG pieces
class Doc:
    def __init__(self): self.out, self.n = [], 0
    def nid(self, p): self.n += 1; return f'{p}_{self.n}'
    def cmds(self, target, o):
        for key, sym in (('entry', 'starting_point'), ('exit', 'ending_point')):
            p = o.get(key)
            if p is None: continue
            u = self.nid('u'); x, y = p[0] / PPM, p[1] / PPM
            self.out.append(f'<g><path id="{self.nid("k")}" d="M {x:.2f},{y:.2f} L {x + 0.6:.2f},{y + 0.6:.2f}" style="fill:none;stroke:#888888;stroke-width:0.05" '
                            f'inkscape:connection-start="#{u}" inkscape:connection-end="#{target}" inkscape:connector-type="polyline"/>'
                            f'<use id="{u}" xlink:href="#inkstitch_{sym}" x="{x:.2f}" y="{y:.2f}"/></g>')
    def fill(self, o, color):
        i = self.nid('fill')
        self.out.append(f'<path id="{i}" d="{o["d"]}" style="fill:{color};fill-rule:evenodd;stroke:none" inkstitch:angle="{o["angle"]:.0f}" '
                        f'inkstitch:max_stitch_length_mm="{R("fill_max_stitch_mm")}" inkstitch:row_spacing_mm="{R("fill_row_spacing_mm")}" inkstitch:expand_mm="{R("fill_expand_mm")}" '
                        f'inkstitch:fill_underlay="{"true" if o["underlay"] else "false"}" inkstitch:fill_underlay_inset_mm="{R("fill_underlay_inset_mm")}" '
                        f'inkstitch:fill_underlay_row_spacing_mm="{R("fill_underlay_spacing_mm")}"/>'); self.cmds(i, o)
    def satin(self, o, color):
        w = o['width']; i = self.nid('satin')
        if w < R('underlay_none_below_mm'): ul = ''
        elif w < R('underlay_center_below_mm'): ul = 'inkstitch:center_walk_underlay="true"'
        elif w < R('underlay_contour_from_mm'): ul = 'inkstitch:zigzag_underlay="true"'
        else: ul = f'inkstitch:contour_underlay="true" inkstitch:contour_underlay_inset_mm="{R("underlay_contour_inset_mm")}" inkstitch:zigzag_underlay="true" inkstitch:zigzag_underlay_max_stitch_length_mm="{R("satin_max_stitch_mm")}"'
        pc = R('satin_pull_comp_thin_mm') if w < R('thin_satin_below_mm') else R('satin_pull_comp_wide_mm') if w >= R('wide_satin_from_mm') else R('satin_pull_comp_mm')
        d = 'M ' + ' L '.join(P(x, y) for x, y in o['L']) + ' M ' + ' L '.join(P(x, y) for x, y in o['R'])
        self.out.append(f'<path id="{i}" d="{d}" style="fill:none;stroke:{color};stroke-width:0.1" inkstitch:satin_column="true" '
                        f'inkstitch:zigzag_spacing_mm="{R("satin_spacing_mm")}" inkstitch:pull_compensation_mm="{pc}" '
                        f'inkstitch:max_stitch_length_mm="{R("satin_max_stitch_mm")}" inkstitch:split_method="staggered" {ul}/>'); self.cmds(i, o)
    def run(self, pts, color, length, bean):
        r = geom.resample(np.asarray(pts, float), mm(0.6))
        if len(r) < 2 or arc(r) < 2: return
        self.out.append(f'<path id="{self.nid("run")}" d="M {" L ".join(P(x, y) for x, y in r)}" style="fill:none;stroke:{color};stroke-width:0.2" '
                        f'inkstitch:stroke_method="running_stitch" inkstitch:running_stitch_length_mm="{length}" inkstitch:running_stitch_tolerance_mm="{R("run_tolerance_mm")}" inkstitch:bean_stitch_repeats="{bean}"/>')
    def net(self, o, color):
        last = o['last'] if o['last'] is not None else o['root'] if o['root'] is not None else 0; root = o['root'] if o['root'] is not None else last
        ln = R('run_stitch_small_mm') if o['thin'] else R('run_stitch_mm')
        for pts, bean in net_tour(o, root, last): self.run(pts, color, ln, R('run_bean_repeats') if bean else 0)

# ------------------------------------------------------------------ plan and build
def build(path, out_dir, size_mm, deny=()):
    a = V.analyse(path, size_mm); lbl, rgb = a['lbl'], a['rgb']; H, W = lbl.shape; geom.init(H, W)
    colors = [c for c, _, _ in a['order']]; art = lbl >= 0; M = {c: lbl == c for c in colors}
    wide, Hc, share, owner = bases(M, colors)
    strokeM = {c: M[c] & ~wide[c] for c in colors}                 # own pixels that are not base fill
    strokeG = {c: Hc[c] & ~wide[c] for c in colors}                # the shape a stroke is cut from: it also runs under small things lying on it
    base_of = np.full((H, W), -1, np.int16); stroke_of = np.full((H, W), -1, np.int16); strokes_all = np.zeros((H, W), bool); under_any = np.zeros((H, W), bool)
    for c in colors: base_of[wide[c]] = c; under_any |= Hc[c] & ~M[c]
    under_of = np.full((H, W), -1, np.int16)                       # the colour whose stroke runs under this pixel of another colour
    for c in colors: under_of[Hc[c] & ~M[c] & ~wide[c]] = c
    for c in colors: stroke_of[strokeM[c]] = c; strokes_all |= strokeM[c]
    run_area = np.zeros((H, W), bool)
    under_line = {c: float((wide[c] & ~M[c]).sum()) / PPM ** 2 for c in colors}
    lum = {c: 0.299 * rgb[c][0] + 0.587 * rgb[c][1] + 0.114 * rgb[c][2] for c in colors}
    thick = {c: (4 * float(edt(strokeG[c])[strokeG[c]].mean()) / PPM if strokeG[c].any() else 0.0) for c in colors}
    plan = dict(image=os.path.basename(path), size_mm=[W / PPM, H / PPM], paper_color=a['paper_color'], colors=len(colors), stops=[], warnings=[])
    slay = np.zeros((H, W), np.uint8); layers = np.zeros((H, W), np.uint8); kinds = np.zeros((H, W), np.uint8)      # every sewn layer / layers of different objects kinds (colour strokes, fills)
    # strokes of every colour, and what each one sits on
    sobjs, sinfo = {}, {}; grow_k = geom.ell(2 * R('touch_under_mm')); blob_all = np.zeros((H, W), bool)
    for c in colors:
        lb, nb = ndi.label(strokeG[c])
        for j, sl in enumerate(ndi.find_objects(lb), 1):
            q = lb[sl] == j
            if is_blob(q): blob_all[sl] |= q
    for c in colors:
        if not strokeG[c].any(): continue
        pre, blob_m, enlarged, dropped = [], np.zeros((H, W), bool), 0, 0; lb, nb = ndi.label(strokeG[c]); rr = R('run_max_width_mm') * PPM / 2
        for j, sl in enumerate(ndi.find_objects(lb), 1):               # compact blobs are one satin each, across the short axis; tiny dots are sewn at the smallest sewable size
            q = lb[sl] == j; a2 = q.sum() / PPM ** 2
            ys, xs = np.nonzero(q)
            if a2 >= R('blob_min_mm2'):
                if not is_blob(q): continue
                full = np.zeros((H, W), bool); full[sl] = q; col = blob_column(full, strokeG[c])
                if col is not None: col['top'] = col['blob'] = True; pre.append(col); blob_m[sl] |= q; continue
            else:
                (_, (ra, rb), _) = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32))
                if (max(ra, rb) + 1) / (min(ra, rb) + 1) > R('blob_max_aspect'): continue  # a short thin line: left to the line logic
            blob_m[sl] |= q
            if a2 < R('speck_max_mm2') or not (M[c][sl] & q).any(): continue               # tracing noise
            (rc, (ra, rb), ang) = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32)); cx, cy = rc[0] + sl[1].start, rc[1] + sl[0].start
            if ra < rb: ra, rb, ang = rb, ra, ang + 90
            u = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))]); v = np.array([-u[1], u[0]]); hl, hw = max((ra + 1) / 2, rr), max((rb + 1) / 2, rr)
            if hl > (ra + 1) / 2 or hw > (rb + 1) / 2:              # smaller than the smallest sewable dot: enlarged, unless that closes the gap to its neighbour
                y0, y1, x0, x1 = int(max(cy - rr - 3, 0)), int(cy + rr + 4), int(max(cx - rr - 3, 0)), int(cx + rr + 4)
                yy, xx = np.mgrid[y0:min(y1, H), x0:min(x1, W)]; disc = np.hypot(xx - cx, yy - cy) <= rr + 2
                if (M[c][y0:y1, x0:x1] & disc & ~(lb[y0:y1, x0:x1] == j)).any(): dropped += 1; continue
                enlarged += 1
            t_ = np.array([-1.0, -0.6, 0.0, 0.6, 1.0]); cl_ = np.array([cx, cy]) + t_[:, None] * hl * u; hh = (hw * np.sqrt(np.maximum(1 - (0.9 * t_) ** 2, 0)))[:, None] * v
            pre.append(dict(kind='satin', top=True, blob=True, c=cl_, L=cl_ - hh, R=cl_ + hh, width=2 * hw / PPM, length=2 * hl / PPM, chain=-1, poly=np.vstack([cl_ - hh, (cl_ + hh)[::-1]]).round().astype(np.int32), deps=set()))
        objs, rest, covered, info, as_run = stroke_objects(strokeG[c] & ~blob_m); cc, n = ndi.label(rest); dots = pockets = left_out = 0; run_area |= as_run
        for o in pre: one = np.zeros((H, W), np.uint8); cv2.fillPoly(one, [o['poly']], 1); covered += one
        objs = objs + pre; info.update(blobs=len(pre) - enlarged, enlarged=enlarged, dropped=dropped)
        if dropped: plan['warnings'].append(f'{hexof(rgb[c])}: {dropped} dot(s) too small to sew and too close to a neighbour to enlarge - dropped')
        for j, sl in enumerate(ndi.find_objects(cc), 1):
            comp = cc[sl] == j; area = comp.sum() / PPM ** 2
            if area < R('blob_min_mm2'): left_out += 1; continue
            full = np.zeros((H, W), bool); full[sl] = comp
            col = blob_column(full, strokeG[c]) if area < R('satin_max_width_mm') ** 2 else None
            if col is not None: objs.append(col); dots += 1
            else:
                g = geom.grow(full, 0.2) & strokeG[c]; d = rings_of(g, (0, 0)); ys, xs = np.nonzero(g)
                if d:
                    s2 = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
                    objs.append(dict(kind='fill', d=d, angle=R('fill_default_angle'), underlay=False, sl=s2, m=g[s2], deps=set())); pockets += 1
            covered[sl] += comp.astype(np.uint8)
        layers += np.minimum(covered, 3); kinds += (covered > 0).astype(np.uint8); slay += np.minimum(covered, 3); info.update(dots=dots, pocket_fills=pockets, left_out=left_out, area_mm2=round(float(strokeG[c].sum()) / PPM ** 2, 1)); sinfo[c] = info
        if info['small_text_clusters']: plan['warnings'].append(f'{hexof(rgb[c])}: {info["small_text_clusters"]} run-stitch cluster(s) lower than {R("small_letter_warn_mm")} mm (lettering this small is at the limit of 40 wt thread)')
        lst = []
        for o in objs:
            o['dep_objs'] = [objs[j] for j in o.get('deps', ())]; finish(o, H, W)
            sl, m = crop_of(o, H, W)
            pad = grow_k.shape[0] // 2; s2 = (slice(max(sl[0].start - pad, 0), min(sl[0].stop + pad, H)), slice(max(sl[1].start - pad, 0), min(sl[1].stop + pad, W)))
            g = np.zeros((s2[0].stop - s2[0].start, s2[1].stop - s2[1].start), np.uint8)
            g[sl[0].start - s2[0].start:sl[0].stop - s2[0].start, sl[1].start - s2[1].start:sl[1].stop - s2[1].start] = m
            g = cv2.dilate(g, grow_k) > 0; few = R('touch_min_mm2') * PPM ** 2
            bF = np.bincount(base_of[s2][g] + 1, minlength=len(rgb) + 1)[1:]; bS = np.bincount(stroke_of[s2][g & (under_of[s2] != c) & ~blob_all[s2]] + 1, minlength=len(rgb) + 1)[1:]
            bU = np.bincount(under_of[s2][g & (stroke_of[s2] == c)] + 1, minlength=len(rgb) + 1)[1:]      # strokes this one lies on
            dF = {int(k) for k in np.nonzero(bF >= few)[0] if k != c}
            on = {int(k) for k in np.nonzero(bU >= few)[0] if k != c}
            dS = on | {int(k) for k in np.nonzero(bS >= few)[0] if k != c and thick.get(int(k), 0) > thick[c] * R('on_top_thinner_ratio') and k not in on}
            o['top'] = bool(on)                                     # what lies on another stroke is sewn after it
            lst.append((dF, dS, o))
        sobjs[c] = lst
    area = {c: int(wide[c].sum()) for c in colors}
    stops = plan_stops([c for c in colors if area[c] or sobjs.get(c)], area, sobjs, thick, lum)
    # fills: each base runs to the middle of the lines that border it, and a little under the fills sewn after it
    lap = R('lap_under_stroke_max_mm') * PPM; tuck = R('tuck_under_fill_mm') * PPM; placed = []
    dtN = edt(strokes_all); fill_seq = [c for c, f, _ in stops if f]; seq = []; early = np.zeros((H, W), np.uint8)
    twice = cv2.morphologyEx(cv2.erode((slay >= 2).astype(np.uint8), geom.ell(2 * R('junction_hole_margin_mm'))), cv2.MORPH_OPEN, geom.ell(1.0)).astype(bool)   # where two strokes already lie on each other no base goes under (L7)
    for k, (c, has_fill, sob) in enumerate(stops):
        s = dict(color=hexof(rgb[c]), fills=0, fill_area_mm2=0.0, angles=[], under_lines_mm2=0.0, strokes=len(sob)); plan['stops'].append(s); fobjs = []
        if has_fill:
            F = wide[c]; dF = edt(~F); later = np.zeros((H, W), bool)
            for c2 in fill_seq[fill_seq.index(c) + 1:]: later |= wide[c2] & M[c2]
            ext = (F | (later & (dF <= tuck)) | (strokes_all & ~under_any & (early == 0) & (dF <= np.where(blob_all, tuck, lap)) & (dF <= dtN + 0.5))) & ~twice
            cc, n = ndi.label(ext); sizes = np.atleast_1d(ndi.sum(ext, cc, range(1, n + 1))) if n else []; objs_sl = ndi.find_objects(cc)
            for j in sorted(range(n), key=lambda j: -sizes[j]):
                if sizes[j] < R('fill_min_mm2') * PPM ** 2: continue
                sl = objs_sl[j]; comp = cc[sl] == j + 1; ang = fill_angle(comp)
                pad = int(R('neighbour_gap_mm') * PPM); box = (max(sl[0].start - pad, 0), sl[0].stop + pad, max(sl[1].start - pad, 0), sl[1].stop + pad)
                near = [p for p in placed if p[0] == c and not (p[2][1] < box[0] or p[2][0] > box[1] or p[2][3] < box[2] or p[2][2] > box[3])]
                for _ in range(3):                                         # same-colour neighbours get a different grain
                    if all(min(abs(ang - p[1]) % 180, 180 - abs(ang - p[1]) % 180) >= 20 for p in near): break
                    ang = (ang + R('neighbour_angle_step_deg')) % 180
                d = rings_of(comp, (sl[0].start, sl[1].start))
                if not d: continue
                fobjs.append(finish(dict(kind='fill', d=d, angle=ang, underlay=sizes[j] >= R('fill_underlay_min_mm2') * PPM ** 2, sl=sl, m=comp), H, W))
                placed.append((c, ang, (sl[0].start, sl[0].stop, sl[1].start, sl[1].stop))); s['fills'] += 1; s['angles'].append(round(ang))
            layers += ext.astype(np.uint8); kinds += ext.astype(np.uint8); s['fill_area_mm2'] = round(float(ext.sum()) / PPM ** 2, 1); s['under_lines_mm2'] = round(under_line[c], 1)
        pos = seq[-1]['bpts'].mean(0) if seq else np.array([W / 2, H / 2]); done_ids = set()
        o1, pos = order_group(fobjs, pos, done_ids); o2, pos = order_group(sob, pos, done_ids)
        for o in o1 + o2: o['stop'] = k; o['color'] = c; seq.append(o)
        for o in sob:
            if 'poly' in o: cv2.fillPoly(early, [o['poly']], 1)
    for c, info in sinfo.items(): plan.setdefault('strokes', {})[hexof(rgb[c])] = info
    lastidx = np.full((H, W), -1, np.int32)
    for i, o in enumerate(seq):
        if o['kind'] != 'net': lastidx[o['sl']][o['m']] = i
    route, conns = connect(seq, lastidx, deny)
    ys, xs = np.nonzero(art); origin = ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)
    doc = Doc(); cur = None; stops_rgb = []
    for o in seq:
        if o['stop'] != cur:
            if cur is not None: doc.out.append('</g>')
            cur = o['stop']; stops_rgb.append(tuple(int(v) for v in rgb[o['color']]))
            doc.out.append(f'<g id="stop_{cur}" inkscape:groupmode="layer" inkscape:label="stop {cur + 1} {hexof(rgb[o["color"]])}">')
        col = hexof(rgb[o['color']]); getattr(doc, o['kind'])(o, col)
        if o.get('travel') is not None: doc.run(o['travel'], col, R('run_stitch_mm'), 0)
    if cur is not None: doc.out.append('</g>')
    plan['color_stops'] = len(stops_rgb); plan['stop_colors'] = [hexof(x) for x in stops_rgb]; plan['objects'] = len(seq); plan['route'] = route
    plan['three_layer_mm2'] = round(float((layers > R('max_cover_layers')).sum()) / PPM ** 2, 1)
    plan['three_stacked_mm2'] = round(float((kinds > R('max_cover_layers')).sum()) / PPM ** 2, 1)     # three different colours/fills on top of each other
    np.save(os.path.join(out_dir, 'layers.npy'), np.stack([layers, kinds]))
    plan['base_under_lines_mm2'] = round(sum(under_line.values()), 1); plan['origin_px'] = [float(origin[0]), float(origin[1])]
    sym = ''.join(f'<symbol id="inkstitch_{n}"><circle r="0.3"/></symbol>' for n in ('starting_point', 'ending_point', 'origin'))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
           f'xmlns:inkstitch="http://inkstitch.org/namespace" width="{W / PPM}mm" height="{H / PPM}mm" viewBox="0 0 {W / PPM} {H / PPM}">\n'
           f'<metadata><inkstitch:inkstitch_svg_version>4</inkstitch:inkstitch_svg_version><inkstitch:min_stitch_len_mm>{R("min_stitch_mm")}</inkstitch:min_stitch_len_mm>'
           f'<inkstitch:collapse_len_mm>{R("no_trim_gap_mm")}</inkstitch:collapse_len_mm></metadata>\n<defs>{sym}</defs>\n'
           f'<use id="origin" xlink:href="#inkstitch_origin" x="{origin[0] / PPM:.2f}" y="{origin[1] / PPM:.2f}"/>\n' + '\n'.join(doc.out) + '\n</svg>\n')
    open(os.path.join(out_dir, 'design.svg'), 'w').write(svg)
    np.save(os.path.join(out_dir, 'art.npy'), art); np.save(os.path.join(out_dir, 'runs.npy'), run_area); plan['run_line_mm2'] = round(float(run_area.sum()) / PPM ** 2, 1)
    np.save(os.path.join(out_dir, 'connectors.npy'), np.array(conns + [None], dtype=object), allow_pickle=True)
    return plan, art, stops_rgb

# ------------------------------------------------------------------ 7. Ink/Stitch
def sew(out_dir, limit=2400):
    err = os.path.join(out_dir, 'ink_err.txt'); src = os.path.join(out_dir, 'design.svg'); dst = os.path.join(out_dir, 'design.dst'); t = time.time()
    with open(dst, 'wb') as fo, open(err, 'wb') as fe:
        r = subprocess.run(['timeout', str(limit), 'xvfb-run', '-a', INK_PY, INK + '/inkstitch.py', '--extension=output', '--format=dst', src], stdout=fo, stderr=fe, cwd=INK)
    ok = r.returncode == 0 and os.path.getsize(dst) > 600
    return ok, [dict(step='export dst', rc=r.returncode, seconds=round(time.time() - t), ok=ok)]

# ------------------------------------------------------------------ 8. score and render
def score(out_dir, art, stops_rgb, plan):
    import pyembroidery as pe
    pat = pe.read(os.path.join(out_dir, 'design.dst')); H, W = art.shape; paper_hex = plan['paper_color']
    pts = np.array([(x, y) for x, y, c in pat.stitches if c & 0xFF == pe.STITCH], float)
    if len(pts) < 2: return None
    shift = np.array(plan['origin_px'])                             # the file's zero point is the origin mark put in the SVG
    S = float(np.clip(2000 / max(H, W), 1.0, 3.0)); fabric = (236, 232, 224)
    if paper_hex: fabric = tuple(int(paper_hex[i:i + 2], 16) for i in (1, 3, 5))
    img = np.full((int(H * S), int(W * S), 3), fabric, np.float32); yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    img = np.clip(img + (4 * np.sin((xx + yy) * 2 * np.pi / 9) + 2 * np.sin((xx - yy) * 2 * np.pi / 23))[..., None], 0, 255).astype(np.uint8)
    tw = max(2, int(round(0.26 * PPM * S))); light = np.deg2rad(55)
    cov = np.zeros((H, W), np.uint8); lens = []; ci = trims = n = 0; last = None; pending = False; jump_t = R('no_trim_gap_mm') * PPM; segs = []
    for x, y, c in pat.stitches:
        c &= 0xFF; p = (x + shift[0], y + shift[1])
        if c in (pe.COLOR_CHANGE, pe.STOP): ci += 1; last = None; pending = False
        elif c == pe.TRIM: pending = True
        elif c == pe.JUMP:
            if last is not None and math.hypot(p[0] - last[0], p[1] - last[1]) > jump_t: pending = True
        elif c == pe.STITCH:
            if last is not None and (pending or math.hypot(p[0] - last[0], p[1] - last[1]) > 121): trims += 1; last = None
            pending = False
            if last is not None:
                lens.append(math.hypot(p[0] - last[0], p[1] - last[1]) / PPM); segs.append((last, p))
                cv2.line(cov, (int(round(last[0])), int(round(last[1]))), (int(round(p[0])), int(round(p[1]))), 1, 4)
                base = np.array(stops_rgb[min(ci, len(stops_rgb) - 1)], float); ang = math.atan2(-(p[1] - last[1]), p[0] - last[0])
                col = np.clip(base * (0.80 + 0.38 * abs(math.cos(ang - light))) + (14 if base.mean() < 70 else 0), 0, 255)
                ia, ib = (int(round(last[0] * S)), int(round(last[1] * S))), (int(round(p[0] * S)), int(round(p[1] * S)))
                cv2.line(img, ia, ib, tuple(int(v) for v in col * 0.55), tw + 2, cv2.LINE_AA); cv2.line(img, ia, ib, tuple(int(v) for v in col), tw, cv2.LINE_AA)
            else: segs.append(None)
            n += 1; last = p
    cv2.imwrite(os.path.join(out_dir, 'render.jpg'), cv2.cvtColor(cv2.resize(img, None, fx=min(1.0, 1400 / max(img.shape[:2])), fy=min(1.0, 1400 / max(img.shape[:2])), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
    # connectors: find each one in the file (they come in order), then see whether the stitches sewn after it cover it
    conns = [c for c in np.load(os.path.join(out_dir, 'connectors.npy'), allow_pickle=True) if c is not None]
    ends = np.array([s[1] if s else (-1e9, -1e9) for s in segs]) if segs else np.zeros((0, 2)); t = 0; found = []
    for c in conns:
        hit = None; cand = np.nonzero(np.hypot(*(ends[t:] - c[0]).T) < 3.5)[0] + t; look = int(arc(c) / 4) + 8
        for a_ in cand[:50]:
            b_ = np.nonzero(np.hypot(*(ends[a_:a_ + look] - c[-1]).T) < 3.5)[0]
            if len(b_): hit = (int(a_), int(a_ + b_[0])); break
        found.append(hit)
        if hit: t = hit[1]
    after = np.zeros((H, W), np.uint8); cur = len(segs) - 1; bare_mm = 0.0; bare_n = 0; bare_ids = []; cids = plan['route'].get('connector_ids', [])
    for k in range(len(conns) - 1, -1, -1):
        if not found[k]: continue
        while cur > found[k][1]:
            s = segs[cur]; cur -= 1
            if s: cv2.line(after, (int(round(s[0][0])), int(round(s[0][1]))), (int(round(s[1][0])), int(round(s[1][1]))), 1, 5)
        q = geom.resample(conns[k], 1.0)[4:-4].round().astype(int)
        if len(q):
            q = q[(q[:, 0] >= 0) & (q[:, 0] < W) & (q[:, 1] >= 0) & (q[:, 1] < H)]; b = int((after[q[:, 1], q[:, 0]] == 0).sum()); bare_mm += b / PPM; bare_n += b > 10
            if b > 10 and k < len(cids): bare_ids.append(cids[k])
    lens = np.array(lens); art_cm2 = art.sum() / PPM ** 2 / 100; ext = pts.max(0) - pts.min(0); bbox_cm2 = ext[0] * ext[1] / PPM ** 2 / 100
    as_run = np.load(os.path.join(out_dir, 'runs.npy'))             # strokes drawn as a run line are not expected to be covered edge to edge
    gap = cv2.morphologyEx((art & ~as_run & (cov == 0)).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(0.4)).astype(bool)
    spill = (cov > 0) & ~cv2.dilate(art.astype(np.uint8), geom.ell(1.6)).astype(bool)
    minutes = n / R('machine_spm') + trims * R('seconds_per_trim') / 60 + ci * R('seconds_per_color_change') / 60; per1000 = trims / max(n, 1) * 1000
    flags = []
    if bbox_cm2 >= 150 and n / bbox_cm2 > R('density_warn_bbox_cm2'): flags.append('too dense for its size')
    if per1000 >= R('trims_poor_per_1000'): flags.append('too many trims')
    if ci + 1 != len(stops_rgb): flags.append(f'colour stops in file ({ci + 1}) differ from plan ({len(stops_rgb)})')
    if gap.sum() / max(art.sum(), 1) > 0.02: flags.append('uncovered areas')
    if bare_n: flags.append(f'FAIL: {bare_n} connector(s) left partly bare')
    if (ci + 1) / max(plan['colors'], 1) > R('stops_per_colour_warn'): flags.append('more colour stops than the colours need')
    return dict(stitches=n, width_mm=round(ext[0] / PPM, 1), height_mm=round(ext[1] / PPM, 1), st_per_cm2_art=round(n / max(art_cm2, 1e-6), 1),
                st_per_cm2_bbox=round(n / max(bbox_cm2, 1e-6), 1), trims=trims, trims_per_1000=round(per1000, 2), color_stops=ci + 1, stops_per_colour=round((ci + 1) / max(plan['colors'], 1), 2),
                longest_stitch_mm=round(float(lens.max()), 1), over_7mm=int((lens > 7.05).sum()), under_0_5mm=int((lens < 0.5).sum()),
                uncovered_mm2=round(float(gap.sum()) / PPM ** 2, 1), uncovered_pct=round(float(gap.sum()) / max(art.sum(), 1) * 100, 2),
                spill_mm2=round(float(spill.sum()) / PPM ** 2, 1), minutes=round(minutes, 1), thread_m=round(float(lens.sum()) / 1000, 1),
                connectors=len(conns), connectors_found=sum(1 for f in found if f), connectors_bare=bare_n, connectors_bare_mm=round(bare_mm, 1), bare_ids=bare_ids, flags=flags)

def punch(path, out_dir, size_mm=100, do_sew=True):
    t0 = time.time(); os.makedirs(out_dir, exist_ok=True); deny = set(); passes = 0
    while True:
        plan, art, stops_rgb = build(path, out_dir, size_mm, deny); plan['build_seconds'] = round(time.time() - t0, 1); result = dict(plan=plan, score=None, sew=None); passes += 1
        if not do_sew: break
        ok, log = sew(out_dir); result['sew'] = log; plan['sew_seconds'] = sum(x['seconds'] for x in log)
        if not ok: break
        result['score'] = score(out_dir, art, stops_rgb, plan)
        bad = set(result['score']['bare_ids']) - deny                # a connector the later stitching did not cover becomes a trim, and the design is sewn again
        if not bad or passes >= 3: break
        deny |= bad
    plan['passes'] = passes; plan['denied_connectors'] = len(deny)
    if result['score']:
        try:
            import stitch_measure; result['score'].update(stitch_measure.measure(path, out_dir, size_mm, plan))
        except Exception as e: result['score']['measure_error'] = str(e)
    json.dump(plan, open(os.path.join(out_dir, 'plan.json'), 'w'), indent=1); json.dump(result, open(os.path.join(out_dir, 'score.json'), 'w'), indent=1)
    return result

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('image'); ap.add_argument('out_dir'); ap.add_argument('--mm', type=float, default=100); ap.add_argument('--no-sew', action='store_true')
    a = ap.parse_args(); r = punch(a.image, a.out_dir, a.mm, not a.no_sew)
    print(json.dumps(dict(image=r['plan']['image'], objects=r['plan']['objects'], stops=r['plan']['color_stops'], route=r['plan']['route'], sew=r['sew'], score=r['score'])))
