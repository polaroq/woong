"""Any flat-colour picture -> embroidery stitch file (DST), with no setting that depends on what the picture shows.

usage: python punch.py <image> <out_dir> [--mm 100] [--no-sew] [--plan object_plan.json] [--engine layers|classic]

The judgement and the layers are made by layers.py (the default engine: things first, one technique per thing; see there),
the line work is read by strokes.py. This file holds what both engines share - the colour map, the route inside a stop,
the SVG for Ink/Stitch, the export and the scorecard (steps 1 and 5-8 below) - and the earlier engine, kept for
comparison (--engine classic: steps 2-4 below).
  1. vectorize.analyse  : picture -> flat colour map
  2. roles              : the line colour (the darkest colour, if most other colours border it and it is thinner than they are;
                          a picture may have none) is split into standalone pieces, solid dark areas and line work
  3. parts              : every line-work pixel belongs to the nearest piece of another colour; a part is the pieces of one
                          colour joined through their own line work. One decision per part: a fill as a whole (running under
                          its line work to the middle of the outline) if enough of it is wider than a satin can span, else
                          strokes as a whole. Like parts decide together; rows of dots sit on a ground of the line colour.
                          pieces.json and pieces_*.jpg number every piece.
     object plan        : --plan <file>, written by someone who can see the picture, is the primary route: it names objects by
                          piece numbers and gives each its layer, type, direction, base, details and group (see plan_objects).
                          Every object is sewn as asked, in layer order; steps 3-5 are the fallback for what the plan leaves
                          over (unlisted pieces, line work). What cannot be done as asked is listed in plan.json, not_honoured.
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
from skimage.morphology import skeletonize
import vectorize as V, geom, f2s
from geom import mm
sys.setrecursionlimit(20000)

RULES = json.load(open(os.path.join(HERE, 'rules.json')))
def R(k): return RULES[k]['value']
SATIN_BY = os.environ.get('SATIN_BY', 'own')      # who makes the satin columns of line work: 'own' (our centre-line columns) or 'ins' (Ink/Stitch's Fill to Satin)
INK = os.environ.get('INKSTITCH_DIR', '/home/user/inkstitch/inkstitch')
INK_PY = os.environ.get('INKSTITCH_PYTHON', '/tmp/claude-0/s/364799766322/scratchpad/isv/bin/python')
PPM = V.PPM

def edt(m): return ndi.distance_transform_edt(m)
def hexof(rgb): return '#%02x%02x%02x' % tuple(int(v) for v in rgb)
def P(x, y): return f'{x / PPM:.2f},{y / PPM:.2f}'
def arc(p): return float(np.hypot(*np.diff(p, axis=0).T).sum()) if len(p) > 1 else 0.0

# ------------------------------------------------------------------ 2. width split
def split_by_width(m):
    """-> (wide, narrow): wide is where a disc of the widest satin fits, plus narrow rims and stubs that belong to it."""
    r = R('satin_max_width_mm') * PPM / 2; dt = edt(m)
    core = dt > r
    wide = (edt(~core) <= r) & m if core.any() else np.zeros_like(m)
    return attach_stubs(m, wide, dt)

def ink_width(m):
    """-> (distance of every ink pixel to the edge of the ink, the width of the ink at every pixel: that of the centre line nearest to it)"""
    dt = edt(m); sk = skeletonize(m); ix = ndi.distance_transform_edt(~sk, return_distances=False, return_indices=True); return dt, 2 * dt[ix[0], ix[1]], sk

def leaves(m, q, bx, wc, wpx, areas=None):
    """What leaves the thick place q (a mask in the crop bx of the ink m, wc wide), read one fill width away and two:
      a line      keeps its width. If the place is clearly thicker than it (mass_over_line_ratio: a crossing of two strokes
                  of one width holds a disc 1.4 times that width, so less than that says nothing) the line hangs on the
                  place; else strokes of the place's own width meet here.
      a wedge     still narrowing, and still at least mass_exit_max_share of a fill width wide: the place is the thick
                  part of that stroke (a fold, a stripe).
      a tip       has run out or nearly: a prong or a corner of the place itself.
    -> (lines that hang on it, a stroke runs on out of it)"""
    D = R('fill_min_width_mm') * PPM; st = np.ones((3, 3)); dq = edt(~q); lab, _ = ndi.label((m[bx] & (dq <= 2 * D + 1)) | q, st)
    arms, ka = ndi.label((lab == lab[q][0]) & ~q & (dq >= D - 1), st); lines = 0; on = False
    for a_ in range(1, ka + 1):
        arm = arms == a_; near, far = arm & (dq <= D + 1), arm & (dq >= 2 * D - 1)
        if not near.any() or (areas is not None and (arm & areas[bx]).any()): continue      # (another area there is no stroke)
        w1 = float(np.median(wpx[bx][near])); w2 = float(np.median(wpx[bx][far])) if far.any() else 0.0
        if w2 >= 0.75 * w1:
            if wc < R('mass_over_line_ratio') * w1: on = True
            else: lines += 1
        elif w1 >= R('mass_exit_max_share') * D: on = True
    return lines, on

def one_width(ws):
    """Widths along the centre lines of a shape: is it drawn in one width (a letter with its counters, a ring, a bar)?"""
    return len(ws) >= 8 and float(np.percentile(ws, 90)) <= R('one_width_ratio') * max(float(np.percentile(ws, 20)), 1.0)

def masses(m, wide):
    """Places where the line colour is an area although no disc of the widest satin fits in them.
    What a dark shape is does not follow from whether a satin could span it. Sewn as satin such a place is columns that meet
    in fans, beside a like place that is a fill only because it is a little wider.
      necks   where a fill fits (fill_min_width_mm), joined to a place where the widest satin fits: the limbs of that area
              (not a long band that hangs on it, band_min_aspect: a border, a ring - 'long, so satin').
      masses  a compact place where a fill fits (smaller than mass_compact_max_widths of its width, squared) with lines
              hanging on it and no stroke running on out of it (leaves): lines that run together into a shadow, a marking
              with prongs, the swelling where outlines meet. With nothing leaving it, it is a shape by itself (a letter,
              a bar) and is judged as one.
      faces   a blob that is an area once its small holes are closed (details smaller than detail_on_top_max_mm lie on a
              base, they are not holes in it: an eye on a head, a dot on a disc) - unless it is strokes of one width
              around its holes (one_width: a letter with its counters, a ring), or the holes take more of it than
              detail_on_top_max_share (a net of lines around cells: stripes, folds close together).
    -> the ink that is an area for one of these reasons (without `wide`)"""
    D = R('fill_min_width_mm') * PPM; r = D / 2; out = np.zeros_like(m); H, W = m.shape; st = np.ones((3, 3)); dt, wpx, sk = ink_width(m)
    core = dt > r; opened = (edt(~core) <= r) & m if core.any() else out.copy(); cc, n = ndi.label(opened, st)
    with7 = np.zeros(n + 1, bool); with7[np.unique(cc[wide & opened])] = True; with7[0] = False
    for j, sl in enumerate(ndi.find_objects(cc), 1):
        if with7[j]:
            el, ke = ndi.label((cc[sl] == j) & ~wide[sl], st)
            for e in range(1, ke + 1):
                x = el == e; we = 2 * float(dt[sl][x].max())
                if x.sum() < R('band_min_aspect') * we ** 2: out[sl] |= x
            continue
        pad = int(2 * D) + 4; bx = tuple(slice(max(s_.start - pad, 0), min(s_.stop + pad, lim)) for s_, lim in zip(sl, (H, W))); q = cc[bx] == j
        wc = 2 * float(dt[bx][q].max())
        if q.sum() >= R('mass_compact_max_widths') * wc ** 2: continue      # a band
        lines, on = leaves(m, q, bx, wc, wpx, opened & ~cc.astype(bool) | (opened & (cc != j)))
        if lines and not on: out[bx] |= q
    holes, kh = ndi.label(~np.pad(m, 1)); holes = holes[1:-1, 1:-1]; small = np.zeros(kh + 1, bool)
    if kh > 1:
        edge = np.unique(np.concatenate([holes[0], holes[-1], holes[:, 0], holes[:, -1]])); wh = 2 * np.atleast_1d(ndi.maximum(edt(~m), holes, range(1, kh + 1)))
        small[1:] = (wh < R('detail_on_top_max_mm') * PPM) & (np.bincount(holes.ravel(), minlength=kh + 1)[1:] <= R('blob_max_aspect') * wh ** 2); small[edge] = False; small[0] = False      # (small in every direction: not longer than blob_max_aspect of its width - a gap along a ring, the cloth between two stripes, is no detail)
    if small.any():
        closed = m | small[holes]; got = split_by_width(closed)[0] & m & ~wide & ~out; gl, gk = ndi.label(got, st); hsz = np.bincount(holes.ravel(), minlength=kh + 1)
        for j, sl in enumerate(ndi.find_objects(gl), 1):
            bx = tuple(slice(max(s_.start - 1, 0), min(s_.stop + 1, lim)) for s_, lim in zip(sl, (H, W))); q = gl[bx] == j
            hs = np.unique(holes[bx][(cv2.dilate(q.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & small[holes[bx]]])      # the details that lie on it
            if not len(hs) or one_width(wpx[bx][q & sk[bx]]): continue      # no hole in it: nothing new; strokes of one width around their holes: a letter, a ring
            if hsz[hs].sum() > R('detail_on_top_max_share') * (q.sum() + hsz[hs].sum()): continue      # more cells than ink: a net of lines (stripes, folds close together), no base with details on it
            out[bx] |= q
    return out & ~wide

def split_thin(m):
    """A shape that is sewn as a fill, and the parts of it that no fill can be sewn in: long stretches thinner than
    figure_line_below_mm (hairlines: a whisker on a head, a thread between two masses), which meet the area with a step.
    Where the shape only narrows and widens again (next to the thin stretch it is less than hairline_step_ratio times as
    wide) it is one band, and all of it stays with the area: one line is not cut into area and line by turns. So do tips
    and short stubs, and a stretch that only dips below that width. -> (area, hairlines)"""
    dt = edt(m); lim = R('figure_line_below_mm')
    def opened(mm):
        r = mm * PPM / 2; core = dt > r; return (edt(~core) <= r) & m if core.any() else np.zeros_like(m)
    wide = opened(lim); thin = m & ~opened(R('figure_line_dip_share') * lim); cc, n = ndi.label(m & ~wide)
    if n: keep = np.zeros(n + 1, bool); keep[np.unique(cc[thin])] = True; keep[0] = False; wide = wide | (m & ~wide & ~keep[cc])
    wide, narrow = attach_stubs(m, wide, dt)
    if wide.any() and narrow.any():
        H, W = m.shape; cc, n = ndi.label(narrow); k3 = np.ones((3, 3), np.uint8)
        for i, sl in enumerate(ndi.find_objects(cc), 1):
            c0 = cc[sl] == i; half = np.sort(dt[sl][c0])[int(0.9 * (c0.sum() - 1))] / 0.9; wc = 2 * half      # its width: the 90th percentile of the distance to its edge is 0.9 of half of it
            reach = int(round(R('hairline_reach_widths') * wc)) + 2
            bx = tuple(slice(max(s.start - reach, 0), min(s.stop + reach, lim_)) for s, lim_ in zip(sl, (H, W))); c = cc[bx] == i
            tl, tk = ndi.label((cv2.dilate(c.astype(np.uint8), k3) > 0) & wide[bx], structure=np.ones((3, 3)))
            for j in range(1, tk + 1):
                zone = (edt(tl != j) <= reach - 2) & wide[bx]
                if 2 * float(dt[bx][zone].max()) < R('hairline_step_ratio') * wc: wide[bx] |= c; break      # no step there: the same band goes on
        narrow = m & ~wide
    return wide, narrow

def attach_stubs(m, wide, dt=None):
    """Narrow rims and short stubs of m that hang on its wide part join it. -> (wide, narrow)"""
    dt = edt(m) if dt is None else dt; wide = wide & m; narrow = m & ~wide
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
def is_blob(q):
    """A compact, convex, roughly round piece without holes (dot, bead, scale, stud): judged from its own shape only.
    A piece with a hole in it (a bold letter with its counters) is not a dot: one satin across it would break at the hole."""
    area = int(q.sum())
    if area < R('blob_min_mm2') * PPM ** 2: return False
    if int(ndi.binary_fill_holes(padded(q)).sum()) - area > R('speck_max_mm2') * PPM ** 2: return False
    ys, xs = np.nonzero(q); pts = np.stack([xs, ys], 1).astype(np.int32); hull = cv2.convexHull(pts)
    hm = np.zeros(q.shape, np.uint8); cv2.fillConvexPoly(hm, hull, 1); (_, (a_, b_), _) = cv2.minAreaRect(pts)
    return area / max(int(hm.sum()), 1) >= R('blob_solidity') and (max(a_, b_) + 1) / (min(a_, b_) + 1) <= R('blob_max_aspect')

def padded(q): return np.pad(q, 1)

ROLE = {}                                                         # how line_colour read the last picture (for the plan)
def line_colour(M, colors, art):
    """The colour a drawing is outlined and detailed with, if it has one - dark or light. Read thing by thing, not as one ratio
    over the picture:
      - it runs around things: of what lies inside the picture (pieces of the other colours that do not stand free on the
        cloth) at least line_colour_min_outlined_share of the area is pieces whose OUTER edge lies mostly on it
        (ground_edge_share). The holes of a piece are closed first: what lies ON a piece is not its outline;
      - it is thinner on average than the rest (line_colour_max_thickness_ratio): a ground that things lie on and a body
        with markings enclose pieces too, but they are the wide ones.
    Of several the one that outlines the most. A drop shadow touches its letters on one side and encloses none; a ground is
    wide; a picture need not have a line colour at all."""
    ROLE.clear()
    if len(colors) < 2: return None
    H, W = art.shape; k3 = np.ones((3, 3), np.uint8); st = np.ones((3, 3), bool)
    thick = lambda m: 4 * float(edt(m)[m].mean()) if m.any() else 0.0
    th = {c: thick(M[c]) for c in colors}; ar = {c: int(M[c].sum()) for c in colors}; pieces = []
    for c in colors:
        cc, n = ndi.label(M[c], st)
        for j, sl in enumerate(ndi.find_objects(cc), 1):
            a = int((cc[sl] == j).sum())
            if a < PPM * PPM: continue                             # (a speck has no edge to read)
            box = tuple(slice(max(s_.start - 2, 0), min(s_.stop + 2, lim)) for s_, lim in zip(sl, (H, W)))
            pm = ndi.binary_fill_holes(cc[box] == j); ring = (cv2.dilate(pm.astype(np.uint8), k3) > 0) & ~pm; b = max(int(ring.sum()), 1)
            pieces.append((c, box, ring, a, b, int((ring & ~art[box]).sum()) / b))
    best = None
    for c in colors:
        rest = sum(th[d] * ar[d] for d in colors if d != c) / max(sum(ar[d] for d in colors if d != c), 1); a_out = a_in = 0
        for d, box, ring, a, b, cloth in pieces:
            if d == c: continue
            if int((ring & M[c][box]).sum()) >= R('ground_edge_share') * b: a_out += a
            elif cloth < 0.5: a_in += a                            # (a piece that stands free on the cloth is not inside the picture)
        share = a_out / max(a_out + a_in, 1); ok = th[c] < R('line_colour_max_thickness_ratio') * rest and share >= R('line_colour_min_outlined_share')
        ROLE[c] = dict(outlines_mm2=round(a_out / PPM ** 2), share=round(share, 2), thick_mm=round(th[c] / PPM, 2), others_mm=round(rest / PPM, 2), line_colour=bool(ok))
        if ok and (best is None or a_out > best[1]): best = (c, a_out)
    return best[0] if best else None

def plan_parts(M, colors, lum, art, ink, thread=None, bodies=False, areas=None):
    """The picture as whole parts, and one decision per part.
    Roles: the line colour (if any) is split into standalone pieces (touch no other colour), solid areas (a disc of the widest
    satin fits, plus what hangs on them) and line work (outline, inner lines, wedges). Every line-work pixel belongs to the
    nearest piece of another colour. A part is the pieces of one colour joined through the line work they own - never across
    background, another colour or a solid dark area.
    Decision: a part is a fill as a whole if a meaningful share of it is wider than the widest satin (its narrow tips included,
    only hairlines stay strokes), otherwise it is strokes as a whole. Parts of one colour alike in size and shape decide
    together. A fill part runs under its own line work up to the middle of the outline, and under stroke parts it encloses.
    bodies: a standalone piece of the line colour that is wider than a split satin goes is read like the rest of the line
    colour: where a disc of the widest satin fits it is a solid area (its body), what hangs on that is line work. (Without
    it such a piece is one thing, sewn one way: a body with lines on it becomes one fill, its lines included.)
    areas: the objects of a figure in one colour that are sewn as fills (layers.py, step 0), as a mask: each is a solid area
    whatever its width, tips and narrow parts included; only what is too thin for any fill is line work on it (split_thin).
    -> wide[c] (fill area of key c with what it runs under), info"""
    H, W = art.shape; k3 = np.ones((3, 3), np.uint8); r_own = R('line_owner_max_mm') * PPM; thread = thread or {c: c for c in colors}
    comp = np.zeros((H, W), np.int32); piece_col = [-1]
    for c in colors:
        if c == ink: continue
        cc, k = ndi.label(M[c]); comp[cc > 0] = cc[cc > 0] + len(piece_col) - 1; piece_col += [c] * k
    piece_col = np.array(piece_col); d_bg = edt(art)
    rows = np.zeros(len(piece_col), bool)
    if ink is not None and len(piece_col) > 3:
        # dots on a ground: three or more compact pieces of one colour near each other, each wholly surrounded by the line colour, none
        # next to a larger piece of that colour, in a colour that is mostly such pieces. They are objects of their own - the line colour between them is ground, not a line drawn on one shape.
        isb = np.zeros(len(piece_col), bool)
        for i, sl in enumerate(ndi.find_objects(comp), 1):
            if sl is not None: isb[i] = is_blob(comp[sl] == i)
        d_a, ix = ndi.distance_transform_edt(comp == 0, return_indices=True); near_a = comp[ix[0], ix[1]]
        def pairs(gap_mm):                                           # pieces of one colour within this distance of each other through the line colour
            N = np.where((d_a <= gap_mm * PPM / 2) & ((comp > 0) | M[ink]), near_a, 0)
            pr = np.concatenate([np.stack([N[:, :-1].ravel(), N[:, 1:].ravel()], 1), np.stack([N[:-1].ravel(), N[1:].ravel()], 1)])
            pr = np.unique(pr[(pr[:, 0] != pr[:, 1]) & (pr > 0).all(1)], axis=0); return pr[piece_col[pr[:, 0]] == piece_col[pr[:, 1]]]
        sz = np.bincount(comp.ravel(), minlength=len(piece_col)); bad = np.zeros(len(piece_col), bool); pr = pairs(R('dot_row_gap_mm'))
        bad[pr[~isb[pr[:, 1]] & (sz[pr[:, 1]] > sz[pr[:, 0]]), 0]] = True; bad[pr[~isb[pr[:, 0]] & (sz[pr[:, 0]] > sz[pr[:, 1]]), 1]] = True      # hangs on something larger
        dp = np.concatenate([np.stack([comp[:, :-1].ravel(), comp[:, 1:].ravel()], 1), np.stack([comp[:-1].ravel(), comp[1:].ravel()], 1)])
        bad[np.unique(dp[(dp[:, 0] != dp[:, 1]) & (dp > 0).all(1)])] = True; dot = isb & ~bad      # a piece that touches another colour directly is the tip of something, not a dot
        root = list(range(len(piece_col)))
        def top(a):
            while root[a] != a: root[a] = root[root[a]]; a = root[a]
            return a
        for a_, b_ in pr:
            if dot[a_] and dot[b_]: root[top(int(a_))] = top(int(b_))
        size = np.bincount([top(i) for i in range(len(piece_col)) if dot[i]], minlength=len(piece_col))
        auto = np.array([bool(dot[i]) and size[top(i)] >= R('dot_row_min_count') for i in range(len(piece_col))])
        for c in set(piece_col[auto]):                               # compact fragments of a colour that is mostly something else (cloth seen through a gap) are not dots
            if sz[auto & (piece_col == c)].sum() < R('dot_colour_min_share') * sz[piece_col == c].sum(): auto[piece_col == c] = False
        rows |= auto
    src = np.where(rows[comp], 0, comp); ground = rows[comp]
    if (src > 0).any():
        d_p, idx = ndi.distance_transform_edt(src == 0, return_indices=True); near = src[idx[0], idx[1]]
    else: d_p = np.full((H, W), np.inf); near = src
    def ring_ids(p):
        sl = tuple(slice(max(s.start - 1, 0), min(s.stop + 1, lim)) for s, lim in zip(p['sl'], (H, W)))
        qq = pmap[sl] == p['id']; return pmap[sl][(cv2.dilate(qq.astype(np.uint8), k3) > 0) & ~qq]
    alone = solid = line = np.zeros((H, W), bool)
    if ink is not None:
        lab, n = ndi.label(M[ink]); hit = np.zeros(n + 1, bool)
        hit[np.unique(lab[(cv2.dilate((art & ~M[ink]).astype(np.uint8), k3) > 0) & M[ink]])] = True; hit[0] = False
        alone = M[ink] & ~hit[lab]; netm = M[ink] & hit[lab]
        if areas is not None:
            big = alone & areas; netm = netm | big; alone = alone & ~big; solid = split_thin(netm)[0]
        else:
            if bodies and alone.any():
                al, ka = ndi.label(alone); wmax = np.atleast_1d(ndi.maximum(edt(alone), al, range(1, ka + 1))) if ka else np.zeros(0)
                big = np.concatenate([[False], 2 * wmax / PPM > R('split_satin_max_width_mm')])[al]; netm = netm | big; alone = alone & ~big
            mg = netm | ground; solid = split_by_width(mg)[0]; more = masses(mg, solid)
            if more.any(): solid = attach_stubs(mg, solid | more)[0]
        solid = solid & netm; cc, k = ndi.label(solid)
        if k:                                                        # wide line colour is a thing of its own only if the drawing bounds it: where most of
            ring = (cv2.dilate(cc.astype(np.float32), np.ones((5, 5), np.uint8)).astype(np.int32)) * (cc == 0)      # its edge is a cut inside the line colour it is the thick part of an outline
            n_all = np.bincount(ring.ravel(), minlength=k + 1); n_cut = np.bincount(ring[netm].ravel(), minlength=k + 1)
            solid = (n_cut <= R('solid_cut_max_share') * np.maximum(n_all, 1))[cc] & solid
        line = netm & ~solid
    owned = np.where(line & (d_p <= r_own), near, 0)
    parts = []; pmap = np.zeros((H, W), np.int32)
    def add(c, role, lab, sls):
        for j, sl in enumerate(sls, 1):
            if sl is None: continue
            sl = tuple(slice(max(s.start - 1, 0), min(s.stop + 1, lim)) for s, lim in zip(sl, (H, W))); q = lab[sl] == j; own = q & M[c][sl]
            if not own.any(): continue                           # line work with no piece of colour to lie on
            G = own | (q & (d_p[sl] <= d_bg[sl])) if role == 'paint' else own      # what a fill of this part covers: under its lines, to the middle of the outline
            p = dict(id=len(parts) + 1, color=c, role=role, sl=sl, q=q, own=own, G=G, area=float(own.sum()) / PPM ** 2, dot=role == 'paint' and bool(rows[comp[sl][own]].all())); parts.append(p); pmap[sl][q] = p['id']
    for c in colors:
        if c == ink:
            for role, m in (('solid', solid), ('alone', alone)):
                lab, n = ndi.label(m); add(c, role, lab, ndi.find_objects(lab))
        else:
            lab, n = ndi.label(M[c] | ((owned > 0) & (piece_col[owned] == c))); add(c, 'paint', lab, ndi.find_objects(lab))
    for p in parts:                                              # C1: type from the whole part
        G = padded(p['G']); wide, narrow = split_by_width(G); dt = edt(G); p['wmax'] = 2 * float(dt.max()) / PPM
        p['share'] = float(wide.sum()) / max(int(G.sum()), 1); p['type'] = 'fill' if p['role'] == 'solid' or p['share'] >= R('part_fill_min_share') else 'stroke'
        if p['dot']: p['type'] = 'stroke' if p['wmax'] <= R('dot_satin_max_width_mm') else 'fill'      # a dot is one satin while a satin can span it
        tips = np.zeros_like(G)
        if narrow.any():                                         # a long hairline hanging on a fill part stays a line
            cc, n = ndi.label(narrow)
            for j, s2 in enumerate(ndi.find_objects(cc), 1):
                t = cc[s2] == j; half = max(float(dt[s2][t].max()), 1.0)
                if 2 * half / PPM < R('part_tip_stroke_below_mm') and t.sum() / (2 * half) ** 2 >= R('part_tip_min_ratio'): tips[s2] |= t
        p['tips'] = tips[1:-1, 1:-1]
        ys, xs = np.nonzero(p['G']); (_, (ra, rb), _) = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32)); p['aspect'] = (max(ra, rb) + 1) / (min(ra, rb) + 1)
        p['default_type'] = p['type']
    # B4: parts of one colour alike in size and shape decide together
    gid = list(range(len(parts)))
    def find(a):
        while gid[a] != a: gid[a] = gid[gid[a]]; a = gid[a]
        return a
    near_r = lambda a, b, k: max(a, b) <= k * min(a, b)
    for t in sorted(set(thread[c] for c in colors)):
        ids = [i for i, p in enumerate(parts) if thread[p['color']] == t and p['role'] != 'solid' and p['area'] >= R('blob_min_mm2') and not p['dot']]
        for x in range(len(ids)):
            for y in range(x + 1, len(ids)):
                a, b = parts[ids[x]], parts[ids[y]]
                if near_r(a['area'], b['area'], R('group_area_ratio')) and near_r(a['wmax'], b['wmax'], R('group_shape_ratio')) and near_r(a['aspect'], b['aspect'], R('group_shape_ratio')): gid[find(ids[x])] = find(ids[y])
    groups = {}
    for i, p in enumerate(parts): p['group'] = find(i); groups.setdefault(p['group'], []).append(p)
    switched = 0
    for g in groups.values():
        if len(g) < 2: continue
        fa = sum(p['area'] for p in g if p['type'] == 'fill'); t = 'fill' if fa >= sum(p['area'] for p in g) - fa else 'stroke'
        for p in g:
            if p['type'] != t: switched += 1; p['type'] = t
            if t == 'stroke': p['tips'] = np.zeros_like(p['G'])
    # C4: a stroke part enclosed by parts of one key lies on them, if they are fills - or if it is no wider than they are and together
    # they are one shape wider than a satin can span (a line of another colour drawn inside a bold shape cuts it into narrow pieces:
    # it is still one shape, filled as a whole, with the line on top)
    pcol = np.array([-1] + [p['color'] for p in parts]); enclosed = 0; by_id = {p['id']: p for p in parts}
    for p in parts: p['on'] = None
    for p in parts:
        if p['type'] != 'stroke': continue
        v = ring_ids(p); v = v[v > 0]
        if not len(v): continue
        cnt = np.bincount(pcol[v] + 1, minlength=2); c = int(cnt[1:].argmax())
        if c == p['color'] or cnt[1 + c] < R('enclosed_min_share') * len(ring_ids(p)): continue
        hosts = [by_id[i] for i in np.unique(v[pcol[v] == c])]
        if any(h['type'] != 'fill' for h in hosts):
            if p['wmax'] > max(h['wmax'] for h in hosts): continue      # the line is the narrower of the two: a wide piece ringed by a thin line does not lie on that line
            y0 = min(q_['sl'][0].start for q_ in hosts + [p]); y1 = max(q_['sl'][0].stop for q_ in hosts + [p]); x0 = min(q_['sl'][1].start for q_ in hosts + [p]); x1 = max(q_['sl'][1].stop for q_ in hosts + [p])
            U = np.zeros((y1 - y0 + 2, x1 - x0 + 2), bool)
            for q_ in hosts + [p]: U[q_['sl'][0].start - y0 + 1:q_['sl'][0].stop - y0 + 1, q_['sl'][1].start - x0 + 1:q_['sl'][1].stop - x0 + 1] |= q_['G'] if q_ is not p else q_['q']
            if split_by_width(U)[0].sum() < R('part_fill_min_share') * U.sum(): continue
            for h in hosts:
                if h['type'] != 'fill': h['type'] = 'fill'; h['tips'] = np.zeros_like(h['G']); switched += 1      # a piece of the larger shape, not a line of its own
        p['on'] = c; enclosed += 1
    wide = {c: np.zeros((H, W), bool) for c in colors}; tip = np.zeros((H, W), bool)
    for p in parts:
        if p['type'] == 'fill': wide[p['color']][p['sl']] |= p['G'] & ~p['tips']; tip[p['sl']] |= p['tips'] & p['own']
        elif p['on'] is not None: wide[p['on']][p['sl']] |= p['q']
    return wide, dict(ink=ink, parts=parts, pmap=pmap, comp=comp, piece_col=piece_col, owned=owned, line=line, solid=solid, alone=alone, tips=tip,
                      groups=sum(len(g) > 1 for g in groups.values()), switched=switched, enclosed=enclosed, dots=int(sum(p['dot'] for p in parts)))

def fill_angle(c):
    ys, xs = np.nonzero(c); pts = np.stack([xs, ys], 1).astype(float); pts -= pts.mean(0)
    if len(pts) < 10: return R('fill_default_angle')
    w, v = np.linalg.eigh(np.cov(pts.T))
    if math.sqrt(max(w[1], 1e-9) / max(w[0], 1e-9)) < R('fill_elongated_ratio'): return R('fill_default_angle')
    return (math.degrees(math.atan2(-v[1, 1], v[0, 1])) + R('fill_axis_offset_deg')) % 180

def axis_angle(c):
    """Direction of the long axis of a shape, in the fill-angle convention (0 = rows left to right, counter-clockwise)."""
    ys, xs = np.nonzero(c); pts = np.stack([xs, ys], 1).astype(float); pts -= pts.mean(0)
    if len(pts) < 10: return 0.0
    w, v = np.linalg.eigh(np.cov(pts.T)); return math.degrees(math.atan2(-v[1, 1], v[0, 1])) % 180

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

def side_labels(PI, mask):
    """A number on everything that is not line work: each colour piece, each solid dark area, and one number for the rest
    (background, standalone pieces). 0 on the line work itself."""
    lab = PI['comp'].astype(np.int32).copy(); n = int(lab.max()); cc, k = ndi.label(PI['solid']); lab[cc > 0] = cc[cc > 0] + n
    lab[(lab == 0) & ~mask & ~PI['line']] = n + k + 1; lab[mask] = 0; return lab      # line colour sewn elsewhere (a mark the plan names) is no neighbour: it stays 0

def ink_structure(mask, lab):
    """The line colour read by what it separates, not by how wide it is (lab: side_labels).
    outline: line colour between two different neighbours. Its centre line is where the nearest neighbour changes, its
             edges are the two neighbours, so it is one band however a wedge hangs on it.
    mark:    line colour with the same neighbour on every side: a fold wedge, a spot, a shadow inside one piece.
    -> centre lines of the outline (a few px wide), marks"""
    lab = lab.copy(); lab[mask] = 0; d, ix = ndi.distance_transform_edt(lab == 0, return_indices=True); near = lab[ix[0], ix[1]]; del ix
    ridge = mask & (ndi.maximum_filter(near, 3) != ndi.minimum_filter(near, 3))
    if not ridge.any(): return ridge, mask.copy()
    dr, ir = ndi.distance_transform_edt(~ridge, return_indices=True); half = d[ir[0], ir[1]]; del ir
    band = mask & (dr <= half + 1.5); m0 = mask & ~band; cc, k = ndi.label(m0)
    if not k: return ridge, m0
    reach = np.concatenate([[0], np.atleast_1d(ndi.maximum(ndi.distance_transform_edt(~band), cc, range(1, k + 1)))])    # a rim along the band is not a mark
    return ridge, (reach >= R('mark_min_reach_mm') * PPM)[cc] & m0

def ink_objects(mask, lab):
    """Line work -> satin columns and run drawings, by structure: every mark is sewn by the stroke logic and tucked under the
    outline it hangs on; the outline is sewn after it, one column along each centre line between two neighbours, chained
    through the junctions where three neighbours meet."""
    if SATIN_BY == 'ins': return stroke_objects(mask)             # marks and outline are cut apart at the mouths of the junctions, not by neighbours
    ridge, marks = ink_structure(mask, lab)
    if not ridge.any(): return stroke_objects(mask)
    band = mask & ~marks; mk = (geom.grow(marks, R('overlap_design_mm')) & mask) if marks.any() else marks
    # a mark keeps its own centre line; only its end runs on under the outline (grown on all sides, its base would fan out and fork)
    oa, ra, ca, ia, ua = stroke_objects(mk, skeletonize(marks)) if mk.any() else ([], mk, np.zeros(mask.shape, np.uint8), {}, mk)
    ob, rb, cb, ib, ub = stroke_objects(band, ridge)
    lab_a = np.zeros(mask.shape, np.int32)
    for j, o in enumerate(oa):
        if o['kind'] == 'satin': geom.cover(lab_a, o['poly'], j + 1)
        else:
            for _, _, pts in o['edges']: cv2.polylines(lab_a, [np.asarray(pts).round().astype(np.int32)], False, j + 1, 3)
    for o in ob:
        o['deps'] = {j + len(oa) for j in o.get('deps', ())}
        if o['kind'] != 'satin': continue
        x, y, w, h = cv2.boundingRect(o['poly']); one = np.zeros((h, w), np.uint8); geom.cover(one, o['poly'] - np.array([x, y]))
        hit = np.unique(lab_a[y:y + h, x:x + w][:one.shape[0], :one.shape[1]][one[:min(h, lab_a.shape[0] - y), :min(w, lab_a.shape[1] - x)] > 0]) if x >= 0 and y >= 0 else []
        o['deps'] |= {int(v) - 1 for v in hit if v > 0}                # a mark is sewn before the outline that covers its end
    cov = ca + cb; info = dict(ib)
    for k, v in ia.items(): info[k] = info.get(k, 0) + v
    info.update(outline_columns=sum(o['kind'] == 'satin' for o in ob), mark_columns=sum(o['kind'] == 'satin' for o in oa), marks=int(ndi.label(marks)[1]))
    return oa + ob, (ra | rb) & (cov == 0), cov, info, ua | ub

def junction_parts(mask, paths, dt):
    """Cut a stroke shape into arms and junction cores. At every junction the largest circle that fits touches the edge at the
    concave corners between the arms; the polygon between those points is the core, and each of its sides is the straight
    cut across the mouth of one arm (a through stroke's edge runs along that side, not into the branch).
    -> label image (0 outside; 1..n_arm arms; above n_arm cores), n_arm"""
    H, W = mask.shape; nodes = []
    for pts, f0, f1 in ((p[0], p[1], p[2]) for p in paths):
        for q, free in ((pts[0], f0), (pts[-1], f1)):
            if not free and all(np.hypot(*(q - n)) > 8 for n in nodes): nodes.append(np.asarray(q, float))
    core = np.zeros((H, W), np.uint8); edge = mask & ~cv2.erode(mask.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    for n in nodes:
        x, y = int(round(n[0])), int(round(n[1])); y0, y1, x0, x1 = max(y - 5, 0), min(y + 6, H), max(x - 5, 0), min(x + 6, W)
        if y0 >= y1 or x0 >= x1: continue
        k = int(np.argmax(dt[y0:y1, x0:x1])); cy, cx = y0 + k // (x1 - x0), x0 + k % (x1 - x0); r = float(dt[cy, cx])
        if r < R('run_max_width_mm') * PPM / 2: continue             # thinner than a satin: nothing to cut
        rad = int(r + 4); by0, bx0 = max(cy - rad, 0), max(cx - rad, 0); ey, ex = np.nonzero(edge[by0:cy + rad + 1, bx0:cx + rad + 1]); ey += by0; ex += bx0
        dist = np.hypot(ey - cy, ex - cx); near = dist <= r + 1.6
        if near.sum() < 3: continue
        ang = np.arctan2(ey[near] - cy, ex[near] - cx); o = np.argsort(ang); ang, py, px, dd = ang[o], ey[near][o], ex[near][o], dist[near][o]
        cut = np.nonzero(np.diff(np.concatenate([ang, [ang[0] + 2 * np.pi]])) > 0.5)[0]      # the touching points fall into groups, one per corner
        if len(cut) < 3: continue
        grp = [np.arange(cut[i - 1] + 1, cut[i] + 1) if i else np.concatenate([np.arange(cut[-1] + 1, len(ang)), np.arange(0, cut[0] + 1)]) for i in range(len(cut))]
        poly = np.array([(px[g[np.argmin(dd[g])]], py[g[np.argmin(dd[g])]]) for g in grp if len(g)], np.int32)
        cv2.fillPoly(core, [poly], 1); cv2.polylines(core, [poly], True, 1, 2)
    cm = (core > 0) & mask; arms, n_arm = ndi.label(mask & ~cm); cores, _ = ndi.label(cm, np.ones((3, 3), int))
    return np.where(cores > 0, cores + n_arm, arms).astype(np.int32), n_arm

def stroke_objects(mask, centre=None):
    """Line work -> satin columns and run drawings. With SATIN_BY = 'ins' we only say where the shape is cut and which arms run
    through a junction (f2s.cuts); Ink/Stitch's Fill to Satin makes the columns from the real outline, with rungs. Thin strokes
    and small lettering stay run drawings, found as before."""
    if SATIN_BY != 'ins': return own_stroke_objects(mask, centre)
    objs0, rest0, cov0, info, as_run = own_stroke_objects(mask, centre); nets = [o for o in objs0 if o['kind'] == 'net']
    thick = mask & ~as_run; cols, fi = f2s.satins(thick, R('overlap_design_mm') * PPM, R('junction_turn_max_deg'))
    if os.environ.get('F2S_DUMP'):                                 # for looking into one run: every call's shape, columns and what the own logic drew as run lines
        import pickle; n_ = len(os.listdir(os.environ['F2S_DUMP'])); pickle.dump(dict(mask=mask, as_run=as_run, cols=cols, fi=fi, nets=[o.get('c') for o in nets]), open(os.path.join(os.environ['F2S_DUMP'], f'{n_:04d}.pkl'), 'wb'))
    if 'failed' in fi: print('  fill to satin failed, own columns used:', fi['failed'][:120], flush=True); return objs0, rest0, cov0, info, as_run
    keep = [i for i, c in enumerate(cols) if c['width'] >= R('run_max_width_mm') and len(c['L']) >= 2 and len(c['R']) >= 2 and cv2.contourArea(c['poly']) >= 0.5 * PPM ** 2]
    new = {i: n for n, i in enumerate(keep)}; objs = []; covered = np.zeros(mask.shape, np.uint8)
    for i in keep:
        c = cols[i]; n = max(len(c['L']), len(c['R'])); f = lambda r: np.stack([np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(r)), r[:, k]) for k in (0, 1)], 1)
        objs.append(dict(kind='satin', c=(f(c['L']) + f(c['R'])) / 2, L=c['L'], R=c['R'], rungs=c['rungs'], width=c['width'], length=c['length'], chain=new[i], poly=c['poly'], deps=set(), inner=c['inner']))
        one = np.zeros(mask.shape, np.uint8); cv2.fillPoly(one, [c['poly']], 1); covered += one
    for i in keep:                                                 # an end pushed under another column is sewn before it
        for j in cols[i]['under']:
            if j in new: objs[new[j]]['deps'].add(new[i])
    for o in nets: o['deps'] = set()
    rest = cv2.morphologyEx((mask & (covered == 0) & ~as_run).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(0.6)).astype(bool)
    info = dict(info, satins=len(objs), junctions_through=fi.get('through', 0), junctions_cut=fi.get('junctions', 0), rungs=fi.get('rungs', 0),
                stopped_ends=sum(len(cols[i]['under']) > 0 for i in keep), satin_by='ins')
    return objs + nets, rest, covered, info, as_run

def own_stroke_objects(mask, centre=None, all_run=False):
    """Narrow part of one colour -> satin columns and run drawings (nets), plus what neither could cover (rest).
    At a junction the most collinear pair of branches becomes one through column if it turns less than the corner limit;
    every other branch stops the rulebook overlap inside the through stroke and must be sewn before it.
    centre: centre lines to use in place of the skeleton of the mask (the outline's, from ink_structure).
    all_run: everything is drawn as run lines along its centre, whatever its width (asked for by layers.py for thin things
    whose like are run lines)."""
    H, W = mask.shape
    paths, dt = geom.skeleton_paths(mask, 0.3, centre)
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
        if all_run or w < R('run_max_width_mm') or (w < R('thin_satin_below_mm') and h < R('run_letter_below_mm') and w90 < R('uniform_thin_factor') * R('thin_satin_below_mm')):   # outline runs only for evenly thin lettering
            bean[k] = min(w, 0.99 * R('run_max_width_mm')) if all_run else w; small += len(height.get(k, [])) >= 2 and h < R('small_letter_warn_mm')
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
    # which chain sews which arm and which core: a core goes whole to the chain(s) passing through it, else to the widest chain ending in it;
    # every other chain ending there only runs the overlap under it
    jp, n_arm = junction_parts(mask, paths, dt); n_all = int(jp.max()); own, tips = {}, {}
    for k in range(len(chains)):
        q = np.asarray(raw[k]); v = jp[q[:, 1].round().astype(int).clip(0, H - 1), q[:, 0].round().astype(int).clip(0, W - 1)]; v = v[v > 0]
        sq = [int(a_) for i, a_ in enumerate(v) if i == 0 or a_ != v[i - 1]]
        for i, a_ in enumerate(sq): (own if a_ <= n_arm or 0 < i < len(sq) - 1 else tips).setdefault(a_, []).append(k)
    for a_, ks in tips.items():
        if a_ not in own: own[a_] = [max(ks, key=lambda k: float(np.median([at(p_) for p_ in np.asarray(raw[k])[::5]])))]
    if n_all:
        pr = np.concatenate([np.stack([jp[:, :-1].ravel(), jp[:, 1:].ravel()], 1), np.stack([jp[:-1].ravel(), jp[1:].ravel()], 1)])
        pr = pr[(pr[:, 0] != pr[:, 1]) & (pr > 0).all(1)]; uq, cnt = np.unique(np.concatenate([pr, pr[:, ::-1]]), axis=0, return_counts=True); adj = {}
        for (u_, v_), c_ in zip(uq, cnt): adj.setdefault(int(u_), []).append((int(c_), int(v_)))
        for _ in range(3):                                           # a part no chain runs through (a pruned spur, a sliver) goes to the neighbour it shares most edge with
            for u_ in range(1, n_all + 1):
                if u_ not in own:
                    cand = [cv for cv in adj.get(u_, []) if cv[1] in own]
                    if cand: own[u_] = own[max(cand)[1]][:1]
    parts_of = {}
    for a_, ks in own.items():
        for k in ks: parts_of.setdefault(k, []).append(a_)
    tuck = int(round(R('overlap_design_mm') * PPM)) + 2
    def region(k):                             # where chain k may lay stitches: its arms and cores, and the overlap under its neighbours
        lut = np.zeros(n_all + 1, bool); lut[parts_of.get(k, [])] = True; reg = lut[jp]
        if not reg.any(): return mask
        ys_, xs_ = np.nonzero(reg); y0, y1, x0, x1 = max(ys_.min() - tuck, 0), min(ys_.max() + tuck + 1, H), max(xs_.min() - tuck, 0), min(xs_.max() + tuck + 1, W)
        reg[y0:y1, x0:x1] = (cv2.dilate(reg[y0:y1, x0:x1].astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * tuck + 1, 2 * tuck + 1))) > 0) & mask[y0:y1, x0:x1]
        return reg
    polys = {}
    def through_poly(k):                       # outline of a whole chain, before any of its ends are cut
        if k not in polys:
            col = geom.column(raw[k], cfree[k][0], cfree[k][1], region(k), dt, mm(0.2)); polys[k] = None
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
        pieces = split_corners(pts); reg_k = region(k)
        for n, piece in enumerate(pieces):
            col = geom.column(piece, f0 and n == 0, f1 and n == len(pieces) - 1, reg_k, dt, mm(0.2))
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

def blob_column(c, mask, lengthwise=False, axis=None):
    """A small compact leftover (a dot, an eye): one satin across it along its long axis.
    lengthwise: the stitches lie along the long axis instead (a dot too narrow for a stitch across it, long enough for one along it).
    axis: the direction (unit vector) the column runs in, for a round dot that has no direction of its own; the stitches lie across it."""
    H, W = mask.shape; ys, xs = np.nonzero(c); pts = np.stack([xs, ys], 1).astype(float); mu = pts.mean(0)
    w, v = np.linalg.eigh(np.cov((pts - mu).T)); ax = np.asarray(axis, float) if axis is not None else v[:, 0 if lengthwise else 1]; t = (pts - mu) @ ax
    line = mu + np.linspace(t.min(), t.max(), max(4, int(t.max() - t.min())))[:, None] * ax
    col = geom.column(line, False, False, c, edt(c), mm(0.2))
    if col is None: return None
    cc, nrm, wl, wr = col; width = float(np.median(wl + wr)) / PPM
    if width < R('run_max_width_mm') or width > R('dot_satin_max_width_mm') or len(cc) < 3: return None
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
        m = geom.cover(np.zeros((max(y1 - y0, 1), max(x1 - x0, 1)), np.uint8), p - np.array([x0, y0])); o['sl'] = (slice(y0, y0 + m.shape[0]), slice(x0, x0 + m.shape[1])); o['m'] = m.astype(bool)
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
    """Nearest neighbour from `pos`. An object waits for the objects it depends on if they are in the same group, and an
    object marked late (o['late']) waits while anything that is not late can still be sewn.
    The run line to the tip of a satin (o['tip']) is sewn with its satin: it waits until the satin waits for nothing else,
    and once it is sewn the satin (and the run line to its other tip) comes next - so it costs no trim of its own.
    A word (o['word'] = (word, letter along the line, stroke)) is sewn in one go: begun at whichever of its two ends is nearer, letter
    by letter along the line, every letter finished before the next, its strokes in the order they were laid out in."""
    if not group: return [], pos
    ids = {id(o) for o in group}; starts = np.cumsum([0] + [len(o['bpts']) for o in group])[:-1]; allp = np.vstack([o['bpts'] for o in group])
    owner = {id(x): o for o in group for x in o.get('dep_objs', ()) if x.get('tip') and id(x) in ids}; at = {id(o): i for i, o in enumerate(group)}
    done = np.zeros(len(group), bool); out = []; cur = None; want = set()
    late = np.array([bool(o.get('late') or (id(o) in owner and owner[id(o)].get('late'))) for o in group]); words = {}
    for i, o in enumerate(group):
        if o.get('word'): words.setdefault(o['word'][0], []).append(i)
    ends = {w: (min(group[i]['word'][1] for i in v), max(group[i]['word'][1] for i in v)) for w, v in words.items()}; in_word = {id(group[i]): w for w, v in words.items() for i in v}
    def waits(o, tips=True): return any(id(x) in ids and id(x) not in done_ids and (tips or not x.get('tip')) for x in o.get('dep_objs', ()))
    while not done.all():
        d = cur['tree'].query(allp)[0] if cur is not None else np.hypot(*(allp - pos).T)
        dm = np.minimum.reduceat(d, starts); dm[done] = np.inf
        held = np.array([not done[i] and (waits(o) or (id(o) in owner and waits(owner[id(o)], False))) for i, o in enumerate(group)])
        for w, v in words.items():                                  # a word waits for what any of its strokes lies on, and is begun at an end
            if done[v[0]]: continue
            h = any(id(x) in ids and id(x) not in done_ids and in_word.get(id(x)) != w for i in v for x in group[i].get('dep_objs', ())); held[v] = h
            for i in v:
                if group[i]['word'][1] not in ends[w]: dm[i] += 1e7
        dm[held] += 1e6
        if (~done & ~held & ~late).any(): dm[late & ~done] += 1e5
        for k in want:
            if not done[k] and not held[k]: dm[k] -= 1e4
        i = int(np.argmin(dm)); cur = group[i]
        if cur.get('word'):
            w, a, _ = cur['word']; sg = 1 if a == ends[w][0] else -1
            for j in sorted(words[w], key=lambda j: (sg * group[j]['word'][1], group[j]['word'][2])): done[j] = True; done_ids.add(id(group[j])); out.append(group[j]); cur = group[j]
            if 'tree' not in cur: cur['tree'] = cKDTree(cur['bpts'])
            want = set(); continue
        done[i] = True; done_ids.add(id(cur)); out.append(cur)
        if 'tree' not in cur: cur['tree'] = cKDTree(cur['bpts'])
        own = owner.get(id(cur)); want = ({at[id(own)]} | {at[id(x)] for x in own.get('dep_objs', ()) if x.get('tip') and id(x) in ids}) if own is not None else set()
    return out, out[-1]['bpts'].mean(0)

def quiet_hop(ac, bc, i, lastidx, tc, most):
    """Two things near each other, their edge points ac and bc: where does the thread go across from the one to the other so that least of it shows? Between the two uprights of an N that is where the
    diagonal lies between them, not where they are nearest. -> (points on ac, points on bc, mm on another thread, mm on bare cloth, px), the best first; None if they are farther apart than most"""
    H, W = lastidx.shape; d, j = cKDTree(bc).query(ac); e, k = cKDTree(ac).query(bc); a = np.vstack([ac[d <= most], ac[k[e <= most]]]); b = np.vstack([bc[j[d <= most]], bc[e <= most]])
    if not len(a): return None
    n = 25; q = (a[:, None] + (b - a)[:, None] * np.linspace(0, 1, n)[None, :, None]).round().astype(int); u = lastidx[q[..., 1].clip(0, H - 1), q[..., 0].clip(0, W - 1)]; ln = np.hypot(*(b - a).T)
    vis = ((u < i) & (u >= 0) & (np.where(u >= 0, tc[u], -1) != tc[i])).mean(1) * ln / PPM; cloth = (u < 0).mean(1) * ln / PPM; o = int(np.argmin(20 * (vis + cloth) + ln / PPM)); return a[o], b[o], float(vis[o]), float(cloth[o]), float(ln[o])

def connect(seq, lastidx, deny=(), tcol=None):
    """For each pair of consecutive objects in one stop: where the first ends, where the next starts, and how the thread gets there.
    touch: they meet.  travel: a run hidden under stitching that comes later (kept inside it; no more than travel_open_max_mm of it may lie open on the cloth or on another colour).  hop: a straight move no longer
    than the no-trim distance of which no more than visible_hop_max_mm crosses stitching of another thread that nothing sewn
    later covers, and no more than cloth_hop_max_mm lies open on bare cloth.  trim: everything else; a short move that would
    show is trimmed too."""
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
                    if tcol is not None and len(path) > 1:           # and what of that lies on the cloth or on another colour: a run that is meant to be hidden must not come into the open
                        j = lastidx[y0:y1, x0:x1][tb[:, 0], tb[:, 1]]; open_ = (j < 0) | ((j < i) & (np.array([tcol[v] if v >= 0 else -1 for v in j]) != tcol[i])); shows = float((step * (open_[1:].astype(float) + open_[:-1]) / 2).sum())
                    else: shows = 0.0
                    if bare <= hop and L <= longest and (L <= hop or shows <= R('travel_open_max_mm') * PPM): how = 'hop' if L <= hop else 'travel'; pa, pb = path[0], path[-1]
        if how in ('hop', 'trim') and tcol is not None and g <= hop:  # Ink/Stitch sews a move this short as one stitch: does it show?
            q = quiet_hop(ac, bc, i, lastidx, np.asarray(tcol), hop)
            if q is not None: pa, pb = q[0], q[1]                    # ... and where does it show least
            n = max(int(np.hypot(*(pb - pa))) + 1, 2); q = (pa + (pb - pa) * np.linspace(0, 1, n)[:, None]).round().astype(int)
            j = lastidx[q[:, 1].clip(0, H - 1), q[:, 0].clip(0, W - 1)]; cov = np.array([tcol[v] if v >= 0 else -1 for v in j])
            ln = float(np.hypot(*(pb - pa))) / n; vis = float(((j < i) & (j >= 0) & (cov != tcol[i])).sum()) * ln; cloth = float((j < 0).sum()) * ln
            if vis > R('visible_hop_max_mm') * PPM or cloth > R('cloth_hop_max_mm') * PPM: how = 'trim'; A['trim_after'] = True; stats['trims_to_hide'] = stats.get('trims_to_hide', 0) + 1
            else:
                how = 'hop'; stats['hop_over_other_colour_mm'] = round(stats.get('hop_over_other_colour_mm', 0.0) + vis / PPM, 2)
                stats['hop_over_cloth_mm'] = round(stats.get('hop_over_cloth_mm', 0.0) + cloth / PPM, 2); stats['hops_over_cloth'] = stats.get('hops_over_cloth', 0) + (cloth > 0.5 * PPM)
        if how == 'trim': A['trim_after'] = True                    # always said: Ink/Stitch never cuts by itself. A long move without it is written as a bare jump, and the thread stays lying across the work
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
                        f'inkstitch:fill_underlay="{"true" if o["underlay"] else "false"}" inkstitch:fill_underlay_inset_mm="{o.get("inset", R("fill_underlay_inset_mm"))}" '
                        f'inkstitch:fill_underlay_row_spacing_mm="{R("fill_underlay_spacing_mm")}"/>'); self.cmds(i, o)
    def satin(self, o, color):
        w = o['width']; i = self.nid('satin'); sw = o.get('sew') or {}      # (sew: how the word is sewn that this column belongs to)
        if w < R('underlay_none_below_mm'): ul = ''
        elif w < R('underlay_center_below_mm') or sw.get('under') == 'center': ul = 'inkstitch:center_walk_underlay="true"'
        elif w < R('underlay_contour_from_mm'): ul = 'inkstitch:zigzag_underlay="true"'
        else: ul = f'inkstitch:contour_underlay="true" inkstitch:contour_underlay_inset_mm="{R("underlay_contour_inset_mm")}" inkstitch:zigzag_underlay="true" inkstitch:zigzag_underlay_max_stitch_length_mm="{R("satin_max_stitch_mm")}"'
        pc = sw['pull'] if 'pull' in sw else R('satin_pull_comp_thin_mm') if w < R('thin_satin_below_mm') else R('satin_pull_comp_wide_mm') if w >= R('wide_satin_from_mm') else R('satin_pull_comp_mm')
        d = 'M ' + ' L '.join(P(x, y) for x, y in o['L']) + ' M ' + ' L '.join(P(x, y) for x, y in o['R'])
        d += ''.join(f' M {P(*a)} L {P(*b)}' for a, b in (o.get('rungs') or (pair_rungs(o) if SATIN_BY == 'ins' else ())))
        self.out.append(f'<path id="{i}" d="{d}" style="fill:none;stroke:{color};stroke-width:0.1" inkstitch:satin_column="true" '
                        f'inkstitch:zigzag_spacing_mm="{sw.get("spacing", R("satin_spacing_mm"))}" inkstitch:pull_compensation_mm="{pc}" '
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
def piece_table(PI, H, W):
    """Every piece the line work cuts a part into, numbered: colour pieces first, then solid dark areas, then standalone dark pieces.
    -> pc (piece id on its own pixels), reg (piece id on its own pixels and the line work it owns), roles"""
    pc = PI['comp'].copy(); n = int(pc.max()); roles = ['paint'] * n
    shape = ink_structure(PI['line'], side_labels(PI, PI['line']))[1] if PI['line'].any() else np.zeros((H, W), bool)      # marks: line colour inside one piece
    lab, k = ndi.label(shape); big = np.concatenate([[False], np.atleast_1d(ndi.sum(shape, lab, range(1, k + 1))) >= R('dark_shape_min_mm2') * PPM ** 2]) if k else np.zeros(1, bool)
    shape = big[lab]
    for role, m in (('solid', PI['solid']), ('alone', PI['alone']), ('shape', shape)):
        lab, k = ndi.label(m); pc[lab > 0] = lab[lab > 0] + n; n += k; roles += [role] * k
    reg = pc.copy(); o = (PI['owned'] > 0) & (pc == 0); reg[o] = PI['owned'][o]
    return pc, reg, roles

def load_plan(plan_path, out_dir):
    """The object plan: the file given with --plan, else object_plan.json in the output folder, else none."""
    path = plan_path or os.path.join(out_dir, 'object_plan.json')
    if not os.path.exists(path):
        if plan_path: raise SystemExit(f'no such plan: {plan_path}')
        return None
    op = json.load(open(path)); return op if isinstance(op, dict) else dict(objects=op)

def plan_stamp(op, pc, dark):
    """Where the pieces are that a plan names, so that the judge's word stays with the piece it was said about. A piece
    number is the number of a piece in one reading of the picture; a later version of the reading may number the pieces
    otherwise (a dark area more is found, and every number after it moves), and a stored plan would then speak about other
    pieces without anybody noticing. So a plan is stamped when it is first used: for each piece it names a point well
    inside it (the point farthest from its edge) as fractions of the picture's width and height, and whether it is a piece
    of the line colour (dark: mask of that colour). -> the plan with 'anchors' {piece number: [x, y, dark]}"""
    H, W = pc.shape; sls = ndi.find_objects(pc); at = {}
    for i in sorted({i for o in op.get('objects', []) if isinstance(o, dict) for i in o.get('pieces') or [] if isinstance(i, int) and not isinstance(i, bool) and 1 <= i <= len(sls)}):
        sl = sls[i - 1]
        if sl is None: continue
        d = edt(np.pad(pc[sl] == i, 1))[1:-1, 1:-1]; y, x = np.unravel_index(int(d.argmax()), d.shape); y += sl[0].start; x += sl[1].start
        at[str(i)] = [round((x + 0.5) / W, 5), round((y + 0.5) / H, 5), int(bool(dark[y, x]))]
    return dict(op, anchors=at)

def plan_at(op, pc, n0, dark=None):
    """A stamped plan (plan_stamp) with its piece numbers read again at its anchors, in this reading of the picture: the
    piece that is there now, if it is of the same kind (a colour piece, or a piece of the line colour; n0: the number of
    colour pieces). A dark place is a place, whether or not this reading made a piece of it: every object gets
    'dark_at', the points (px) in the line colour that it speaks about - its dark pieces, and the points it names itself
    ("at": [[x, y], ...], shares of the picture's width and height: for a dark place that has no number).
    dark: the line colour as it is read now, if the plan itself changed which colour that is (then a piece may have become a place of the line colour, or the other way round).
    -> (plan, [(object name, why)] for the pieces that are no pieces of their own here)"""
    at = op.get('anchors') if isinstance(op, dict) else None
    if not at: return op, []
    H, W = pc.shape; lost = []; objs = []
    for o in op.get('objects', []):
        if isinstance(o, dict) and (isinstance(o.get('pieces'), list) or o.get('at')):
            ids = []; spoken = [[x * W, y * H] for x, y in o.get('at') or []]
            for i in o.get('pieces') or []:
                a = at.get(str(i)); y_, x_ = (min(int(a[1] * H), H - 1), min(int(a[0] * W), W - 1)) if a else (0, 0); j = int(pc[y_, x_]) if a else 0
                if a and dark is not None: a = [a[0], a[1], int(bool(dark[y_, x_]))]
                if a and a[2]: spoken.append([a[0] * W, a[1] * H])
                if not a: lost.append((o.get('name'), f'piece {i} has no anchor in the plan: not used'))
                elif a[2] and j <= n0: continue                  # (a dark place without a number of its own now: spoken about by its point)
                elif j == 0 or (j > n0) != bool(a[2]): lost.append((o.get('name'), f'piece {i} of the plan is no piece of its own in this reading of the picture: what was said about it is not used'))
                elif j not in ids: ids.append(j)                 # (a piece may be named twice in a plan: by the ground it lies on and by its own object)
            o = dict(o, pieces=ids, dark_at=spoken)
        objs.append(o)
    return dict(op, objects=objs), lost

def plan_frame(op, fr, back=False):
    """A plan speaks about places as shares of the picture's width and height. If the picture fills only the part fr (x, y, width, height: shares) of the canvas - a patch whose border needs room
    around the drawing (patchedge.lay) - its places as shares of the canvas; back: and the other way round. -> the plan"""
    x0, y0, w, h = fr; f = (lambda x, y: [round((x - x0) / w, 5), round((y - y0) / h, 5)]) if back else (lambda x, y: [x0 + x * w, y0 + y * h]); op = dict(op)
    if isinstance(op.get('anchors'), dict): op['anchors'] = {k: [*f(v[0], v[1]), *v[2:]] for k, v in op['anchors'].items()}
    if isinstance(op.get('objects'), list): op['objects'] = [dict(o, at=[f(*v) for v in o['at']]) if isinstance(o, dict) and o.get('at') else o for o in op['objects']]
    if isinstance(op.get('lettering'), list): op['lettering'] = [dict(o, box=[*f(*o['box'][:2]), *f(*o['box'][2:4])]) if isinstance(o, dict) and o.get('box') else o for o in op['lettering']]
    return op

def plan_dump(op, path):
    """Write a plan as the plans are written, its anchors one piece a line."""
    at = op.get('anchors'); s = json.dumps({k: v for k, v in op.items() if k != 'anchors'}, ensure_ascii=False, indent=1)
    if at: s = s[:s.rstrip().rfind('}')].rstrip() + ',\n "anchors": {\n' + ',\n'.join(f'  {json.dumps(k)}: {json.dumps(v)}' for k, v in at.items()) + '\n }\n}'
    open(path, 'w', encoding='utf-8').write(s + '\n')

def min_dot(xs, ys, off=(0, 0)):
    """A dot as one small satin across its short side: its own size, or the smallest sewable size if it is smaller.
    -> (obj, enlarged, centre, smallest half-size)"""
    rr = R('run_max_width_mm') * PPM / 2
    (rc, (ra, rb), ang) = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32)); cx, cy = rc[0] + off[1], rc[1] + off[0]
    if ra < rb: ra, rb, ang = rb, ra, ang + 90
    u = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))]); v = np.array([-u[1], u[0]]); hl, hw = max((ra + 1) / 2, rr), max((rb + 1) / 2, rr)
    t_ = np.array([-1.0, -0.6, 0.0, 0.6, 1.0]); cl_ = np.array([cx, cy]) + t_[:, None] * hl * u; hh = (hw * np.sqrt(np.maximum(1 - (0.9 * t_) ** 2, 0)))[:, None] * v
    o = dict(kind='satin', top=True, blob=True, c=cl_, L=cl_ - hh, R=cl_ + hh, width=2 * hw / PPM, length=2 * hl / PPM, chain=-1, poly=np.vstack([cl_ - hh, (cl_ + hh)[::-1]]).round().astype(np.int32), deps=set())
    return o, hl > (ra + 1) / 2 or hw > (rb + 1) / 2, (cx, cy), rr

def band_column(q, thin_pct=50, ground=None, ext=0.0, raw=None):
    """One satin over a whole piece: stitches across it, the column following the piece's own longest centre line even where
    it curves. -> obj (with the sharpest turn within one width, in degrees, as obj['turn']) or None
    thin_pct: the piece is too thin for satin if this percentile of its widths is below the run limit. 50 judges it by its
    middle width; 70 keeps a wedge that is wide at its foot and runs out to a point as one tapered satin.
    ground, ext: where an end of the piece runs into ground (stitching that is sewn over it later, a crop like q) the column
    does not follow the cut into its corner: it goes straight on under the ground, at the width it has, to ext px beyond the
    farthest corner of the cut (J21). obj['feet'] counts those ends.
    raw: a dict that is told what the column was made from: C the middle line, q2 the shape with its feet, closed (a ring)."""
    H, W = q.shape; paths, dt = geom.skeleton_paths(q, 0.3); paths = [(np.asarray(p, float), bool(f0), bool(f1)) for p, f0, f1, _, _ in paths if len(p) >= 2]
    if not paths: return None
    ends = np.array([p[k] for p, _, _ in paths for k in (0, -1)]); node = list(range(len(ends)))
    def find(a):
        while node[a] != a: node[a] = node[node[a]]; a = node[a]
        return a
    for a, b in cKDTree(ends).query_pairs(r=6.0): node[find(a)] = find(b)
    adj = {}
    for i, (p, _, _) in enumerate(paths):
        a, b = find(2 * i), find(2 * i + 1); pi = p.round().astype(int); L = arc(p) * float(np.median(dt[pi[:, 1].clip(0, H - 1), pi[:, 0].clip(0, W - 1)]))      # weighed by the area it stands for
        if a != b: adj.setdefault(a, []).append((b, i, False, L)); adj.setdefault(b, []).append((a, i, True, L))
    best = [0.0, []]; budget = [20000]
    def walk(n, seen, used, L):                                    # the way through the centre lines that stands for the most area, passing no junction twice
        if L > best[0]: best[0] = L; best[1] = list(used)
        for m_, i, rev, l in adj.get(n, []):
            if m_ in seen or budget[0] <= 0: continue
            budget[0] -= 1; seen.add(m_); used.append((i, rev)); walk(m_, seen, used, L + l); used.pop(); seen.discard(m_)
    for n in adj: walk(n, {n}, [], 0.0)
    chain = best[1] or [(max(range(len(paths)), key=lambda i: arc(paths[i][0])), False)]       # a closed ring has no junction: its one line
    pts = np.vstack([paths[i][0][::-1] if rev else paths[i][0] for i, rev in chain])
    f0 = paths[chain[0][0]][2 if chain[0][1] else 1]; f1 = paths[chain[-1][0]][1 if chain[-1][1] else 2]
    pts = geom.resample(pts, 2.0)
    if len(pts) < 3: return None
    qi = pts.round().astype(int); half = float(np.median(dt[qi[:, 1].clip(0, H - 1), qi[:, 0].clip(0, W - 1)]))
    k = int(min((len(pts) - 1) // 2 * 2 - 1, 2 * int(half / 4) + 1))   # the centre line is calmed over about half a width, so the stitches do not swing with every bump of the outline
    if k >= 3: pts = np.stack([np.convolve(np.pad(pts[:, i], k // 2, mode='reflect', reflect_type='odd'), np.ones(k) / k, 'valid') for i in (0, 1)], 1)
    foot = [0.0, 0.0]; q2 = q; lean = [False, False]
    if ground is not None and ground.any() and len(pts) >= 4:
        dg = edt(~ground); k3 = np.ones((3, 3), np.uint8); edge, ne = ndi.label(q & (cv2.dilate(ground.astype(np.uint8), k3) > 0), np.ones((3, 3)))
        at = lambda p: (min(max(int(round(p[1])), 0), H - 1), min(max(int(round(p[0])), 0), W - 1))
        for e in (0, 1):
            if not (f0, f1)[e] or not ne: continue
            T = pts if e == 1 else pts[::-1]; k = len(T) - 1
            while k > 0 and dg[at(T[k])] <= dt[at(T[k])] + 1.5: k -= 1      # the run into a corner of the cut: there the widest circle rests on the ground
            wk = float(dt[at(T[k])])
            if k == len(T) - 1: continue                            # a tip of its own
            if k < max(3, len(T) // 3) or arc(T[k:]) > 3 * wk + 10: lean[e] = True; continue      # it lies along the ground (a strip beside a line, a pocket between lines): it does not run into it
            m_ = min(max(4, int(round(wk / 2))), k); u = T[k] - T[k - m_]; n = float(np.hypot(*u))
            if n <= 0: continue
            u = u / n; inq = lambda p, m: 0 <= int(round(p[1])) < H and 0 <= int(round(p[0])) < W and bool(m[int(round(p[1])), int(round(p[0]))]); s_ = 0
            while s_ < 6 * wk + 60 and inq(T[k] + u * (s_ + 1), q): s_ += 1
            if not any(inq(T[k] + u * (s_ + j), ground) for j in (1, 2, 3)): continue
            ys, xs = np.nonzero(edge); j = int(np.argmin((ys - (T[k][1] + u[1] * s_)) ** 2 + (xs - (T[k][0] + u[0] * s_)) ** 2)); ys, xs = np.nonzero(edge == edge[ys[j], xs[j]])
            pr = xs * u[0] + ys * u[1]; lv = float(pr.max()) + ext; add = np.zeros(q.shape, np.uint8)
            for t in range(1, int(math.ceil(lv - pr.min())) + 1):   # the foot: what lies behind the cut along the column's own direction, squared off ext beyond its farthest corner
                y2, x2 = ys + int(round(u[1] * t)), xs + int(round(u[0] * t)); ok = (y2 >= 0) & (y2 < H) & (x2 >= 0) & (x2 < W); add[y2[ok], x2[ok]] = 1
            add = (cv2.dilate(add, k3) > 0) & ground & ~q; yy, xx = np.nonzero(add); far = xx * u[0] + yy * u[1] > lv; add[yy[far], xx[far]] = False
            if not add.any(): continue
            q2 = q2 | add; s2 = 0
            while s2 < 12 * wk + 120 and inq(T[k] + u * (s2 + 1), q2): s2 += 1
            if s2 < 2: continue
            T = np.vstack([T[:k + 1], T[k] + u * np.append(np.arange(2.0, s2 - 0.5, 2.0), s2 - 0.5)[:, None]]); foot[e] = float(s2); pts = T if e == 1 else T[::-1]
        if ext > 0:
            q2 = q2 | (geom.grow(q, ext / PPM) & ground)                # and its sides lap under the ground where it lies along it
            for e in (0, 1):                                            # so does an end that lies along it
                if not lean[e]: continue
                T = pts if e == 1 else pts[::-1]; u = T[-1] - T[-min(5, len(T))]; n = float(np.hypot(*u)); s2 = 0
                if n <= 0: continue
                u = u / n; lim = float(dt[at(T[-1])]) + ext + 2
                while s2 < lim and 0 <= int(round(T[-1][1] + u[1] * (s2 + 1))) < H and 0 <= int(round(T[-1][0] + u[0] * (s2 + 1))) < W and q2[int(round(T[-1][1] + u[1] * (s2 + 1))), int(round(T[-1][0] + u[0] * (s2 + 1)))]: s2 += 1
                if s2 < 2: continue
                T = np.vstack([T, T[-1] + u * np.append(np.arange(2.0, s2 - 0.5, 2.0), s2 - 0.5)[:, None]]); foot[e] = float(s2); pts = T if e == 1 else T[::-1]
    if raw is not None: raw.update(C=pts, q2=q2, closed=len(chain) == 1 and not f0 and not f1 and float(np.hypot(*(pts[0] - pts[-1]))) < max(6.0, 2 * float(np.median([dt[int(round(y)) % H, int(round(x)) % W] for x, y in pts[::5]]))))
    col = geom.column(pts, f0 and not foot[0], f1 and not foot[1], q2, dt, mm(0.2), tuple(foot))
    if col is None: return None
    c, nrm, wl, wr = col; width = float(np.median(wl + wr)) / PPM
    if len(c) < 3 or float(np.percentile(wl + wr, thin_pct)) / PPM < R('run_max_width_mm'): return None
    g = geom.resample(c, 2.0); turn = 0.0
    for i in range(3, len(g) - 3):
        hw = max(float(dt[int(round(g[i][1])) % H, int(round(g[i][0])) % W]), 2.0); k = int(min(max(3, round(hw / 2 * 1.2)), i, len(g) - 1 - i))
        a, b = g[i] - g[i - k], g[i + k] - g[i]; na, nb = np.hypot(*a), np.hypot(*b)
        if na >= 1 and nb >= 1: turn = max(turn, math.degrees(math.acos(float(np.clip(a @ b / na / nb, -1, 1)))))
    idx = sorted(set(list(range(0, len(c), 4)) + [len(c) - 1])); lo = R('satin_min_draw_mm') * PPM / 2
    if len(idx) < 3: return None
    poly = np.vstack([c + nrm * np.maximum(wl, 1.0)[:, None], (c - nrm * np.maximum(wr, 1.0)[:, None])[::-1]]).round().astype(np.int32)
    return dict(kind='satin', c=c[idx], L=(c + nrm * np.maximum(wl, lo)[:, None])[idx], R=(c - nrm * np.maximum(wr, lo)[:, None])[idx],
                width=width, length=len(c) * 0.2, chain=-1, poly=poly, deps=set(), turn=turn, feet=sum(f > 0 for f in foot))

def piece_satins(q, typ):
    """Satin for one piece of a plan object (q is a crop; geom is set to its size).
    satin_band, split_satin, blob: one column over the whole piece, stitches across it, following its own axis; where the column
    is wider than the longest satin stitch the stitches are split. strokes: the stroke logic, one column per branch.
    -> (objs, what they left over, part drawn as run lines, why one satin was not possible or None)"""
    none = np.zeros(q.shape, bool); ys, xs = np.nonzero(q); a2 = len(ys) / PPM ** 2; why = None
    def dot():
        o, big, _, _ = min_dot(xs, ys); return [o], none, none, 'smaller than the smallest sewable dot: enlarged to it' if big else None
    if typ != 'strokes':
        if a2 < R('blob_min_mm2'): return dot()
        round_ = typ == 'blob' or is_blob(q); tries = [lambda: blob_column(q, q), lambda: band_column(q)]
        for t in (tries if round_ else tries[::-1]):
            col = t()
            if col is None: continue
            one = np.zeros(q.shape, np.uint8); cv2.fillPoly(one, [col['poly']], 1); share = float((one > 0)[q].mean())
            left = cv2.morphologyEx((q & (one == 0)).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(R('satin_min_draw_mm'))).sum() / PPM ** 2
            if share < R('band_min_cover') or left > max(R('satin_leftover_max_mm2'), R('satin_leftover_max_share') * a2): why = f'one satin across it covers only {share:.0%} of it'; continue
            if col.get('turn', 0) > R('junction_turn_max_deg'): why = f'it turns {col["turn"]:.0f} degrees within its own width'; continue
            return [col], cv2.morphologyEx((q & (one == 0)).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(R('satin_min_draw_mm'))).astype(bool), none, None
        if round_ and why is None: return dot()
        why = why or f'it is narrower than a satin ({R("run_max_width_mm")} mm)'
    objs, rest, covered, info, as_run = stroke_objects(q)
    for o in objs: o['dep_objs'] = [objs[j] for j in o.get('deps', ())]
    if why: why += f': sewn as {sum(o["kind"] == "satin" for o in objs)} column(s) and {sum(o["kind"] == "net" for o in objs)} run drawing(s) along its branches'
    return objs, rest, as_run, why

def pair_rungs(o):
    """Rungs for a column whose two rails were built point for point: every few points one, a little past both rails;
    kept only if it crosses each rail once and no rung before it."""
    L, Rr = np.asarray(o['L'], float), np.asarray(o['R'], float)
    if len(L) < 2 or len(Rr) < 2: return []
    if len(L) != len(Rr) or len(L) < 4:
        n = 12; f = lambda r: np.stack([np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(r)), r[:, k]) for k in (0, 1)], 1); L, Rr = f(L), f(Rr)
    from shapely.geometry import LineString
    rl, rr = LineString(np.asarray(o['L'], float)), LineString(np.asarray(o['R'], float)); out = []; step = max(1, len(L) // 8)
    for i in range(1, len(L) - 1, step):
        v = L[i] - Rr[i]; n = np.hypot(*v)
        if n < 2: continue
        a, b = L[i] + v / n * 3, Rr[i] - v / n * 3; g = LineString([a, b])
        if g.intersection(rl).geom_type == 'Point' and g.intersection(rr).geom_type == 'Point' and not any(g.intersects(LineString(q)) for q in out): out.append((a, b))
    return out[:1] if len(out) == 2 else out

def moved(o, dx, dy):
    """An object built on a crop, moved to its place in the picture."""
    d = np.array([dx, dy], float)
    if o['kind'] == 'net': o['nodes'] = np.asarray(o['nodes'], float) + d; o['edges'] = [(a, b, np.asarray(p, float) + d) for a, b, p in o['edges']]
    else:
        for k in ('c', 'L', 'R'): o[k] = np.asarray(o[k], float) + d
        if o.get('rungs'): o['rungs'] = [(np.asarray(a, float) + d, np.asarray(b, float) + d) for a, b in o['rungs']]
        o['poly'] = o['poly'] + np.array([dx, dy], np.int32)
    return o

FILL, BAND, STROKES = 'fill', ('satin_band', 'split_satin', 'blob'), 'strokes'
PLAN_FIELDS = {'pieces', 'layer', 'type', 'direction', 'group', 'details', 'base', 'knocked_out_by', 'with_dark_shapes_on'}; PLAN_COMMENTS = {'name', 'name_ko', 'why', 'unsure', 'note', 'kind', 'rule'}

def plan_objects(op, M, rgb, lum, thread, ink, art, PI, pc, roles, acc):
    """The object plan is the primary route: every object it names is sewn the way it says, in its layer order.
    layer      the sewing order of every object, dark pieces included (lower first)
    type       fill: one fill over the object's colour pieces and the line work between and on them, at `direction` degrees.
               satin_band, split_satin, blob: one satin per listed piece, stitches across it, the column following the piece.
               strokes: satin columns along each piece (stroke logic, one per branch), pieces sewn in the order listed.
    base       "line_colour": the object's silhouette (every pixel whose nearest colour piece is one of its colour pieces) is
               one fill in the line colour; knocked_out_by pieces are cut out of it with the rulebook tuck; other objects that
               list the same pieces are laid on it
    details    on_top: line work and dark shapes on the object lie on it (a fill runs under all of them; a satin covers the
               holes in its piece and the line work comes back on top). knock_out: solid dark areas are cut out of a fill, holes
               stay open in a satin. default: the rulebook (solid dark areas cut out; holes under hole_fill_below_mm covered)
    with_dark_shapes_on   true or a list of object names: every dark shape no object lists that lies on one of those fills
               (true: on any plain fill object) joins this object
    group      objects of one group are sewn as the same kind; a member without a direction takes the group's
    Listed colour pieces leave their colour, line-colour pixels a plan object sews leave the line work; what remains (unlisted
    pieces, line work, outline) goes the default way. Whatever cannot be done as asked is listed in notes.
    -> dict(units in sewing order, notes, top layer, line layer)"""
    H, W = art.shape; notes = []; zeros = lambda: np.zeros((H, W), bool); comp = PI['comp']; piece_col = PI['piece_col']; n_all = len(roles)
    def note(name, field, why): notes.append(dict(object=name, field=field, why=why))
    dark = lambda i: roles[i - 1] != 'paint'; sls = ndi.find_objects(pc, n_all)
    d_p, ix = ndi.distance_transform_edt(comp == 0, return_indices=True); near = comp[ix[0], ix[1]]; d_bg = edt(art); del ix
    ink0 = M[ink].copy() if ink is not None else zeros(); tuck = R('tuck_under_fill_mm') * PPM; lap = R('lap_under_stroke_max_mm') * PPM
    valid = lambda i: isinstance(i, int) and not isinstance(i, bool) and 1 <= i <= n_all and sls[i - 1] is not None
    num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    # 1. what each object asks for
    U = []
    for j, o in enumerate(o for o in op.get('objects', []) if isinstance(o, dict)):
        name = o.get('name') or f'object {j + 1}'
        for k in o:
            if k not in PLAN_FIELDS | PLAN_COMMENTS: note(name, k, 'unknown field: not acted on')
        ids = [i for i in o.get('pieces', []) if valid(i)]
        for i in o.get('pieces', []):
            if not valid(i): note(name, 'pieces', f'there is no piece {i} in this picture')
        if not ids: note(name, 'pieces', 'no pieces: nothing sewn'); continue
        typ = o.get('type'); base = o.get('base'); det = o.get('details', 'default'); layer = o.get('layer')
        if typ not in (FILL, STROKES) + BAND and typ is not None: note(name, 'type', f'unknown type {typ!r}: decided by its shape'); typ = None
        if base not in (None, 'line_colour'): note(name, 'base', f'unknown base {base!r}: sewn in its own colour'); base = None
        if base and ink is None: note(name, 'base', 'this picture has no line colour: sewn in its own colour'); base = None
        if base and typ not in (None, FILL): note(name, 'type', f'a base in the line colour is a fill, not {typ}')
        if base: typ = FILL
        if det not in ('on_top', 'knock_out', 'default'): note(name, 'details', f'unknown value {det!r}: rulebook used'); det = 'default'
        if not num(layer):
            note(name, 'layer', 'no layer given: sewn after every layered object, before the line work'); layer = None
        if o.get('knocked_out_by') and not base: note(name, 'knocked_out_by', 'only a base in the line colour is cut out this way')
        cids = [i for i in ids if not dark(i)]; dids = [i for i in ids if dark(i)]
        cols = [] if base else sorted(set(int(piece_col[i]) for i in cids))
        if len(cols) > 1: note(name, 'pieces', f'its pieces have {len(cols)} colours: sewn as one object per colour')
        for n_, tc in enumerate(cols or [ink]):
            mine = [i for i in cids if not cols or piece_col[i] == tc]; md = dids if n_ == 0 else []
            U.append(dict(j=j, name=name, o=o, typ=typ, base=bool(base), det=det, dir=o.get('direction'), layer=layer, group=o.get('group'), tc=tc,
                          cids=mine, dids=md, ids=[i for i in ids if i in mine or i in md], joined=[], ko=[i for i in o.get('knocked_out_by', []) if valid(i)] if base else []))
    for un in U:                                                   # no type given: by shape, the way a part is judged
        if un['typ'] is None:
            m = np.isin(pc, un['cids'] + un['dids']); un['typ'] = FILL if split_by_width(m)[0].sum() >= R('part_fill_min_share') * m.sum() else STROKES
    kind = lambda t: FILL if t == FILL else STROKES if t == STROKES else 'band'
    groups = {}
    for un in U:
        if un['group']: groups.setdefault(un['group'], []).append(un)
    for g, us in groups.items():                                   # one group, one kind; a missing direction is the group's
        given = [un['dir'] for un in us if un['dir'] is not None]; angles = sorted(set(float(d) % 180 for d in given if num(d)))
        for un in us[1:]:
            if kind(un['typ']) != kind(us[0]['typ']):
                note(un['name'], 'type', f'group {g!r} is {us[0]["typ"]} ({us[0]["name"]}): sewn as that, not as {un["typ"]}'); un['typ'] = us[0]['typ']
        for un in us:
            if un['dir'] is None and given: un['dir'] = given[0]
        if len(angles) > 2 or (len(angles) == 2 and abs(angles[0] + angles[1] - 180) > 1): note(us[0]['name'], 'group', f'group {g!r} gives angles {angles} that are neither equal nor mirrored: each sewn as given')
    # 1b. a satin is named only where a satin can be made. Every piece of a satin object is tried before anything is laid out
    #     (one column, else the stroke logic, which with --satin ins is Ink/Stitch's Fill to Satin). If the columns leave more than
    #     a sliver uncovered, or one is wider than a split satin goes, the whole object is a fill, and its group with it: one
    #     object, one texture, decided here and not patched afterwards.
    def satin_fits(un):
        for i in un['ids']:
            sl = sls[i - 1]; pad = 14; bx = (slice(max(sl[0].start - pad, 0), min(sl[0].stop + pad, H)), slice(max(sl[1].start - pad, 0), min(sl[1].stop + pad, W)))
            q = pc[bx] == i; a2 = q.sum() / PPM ** 2; geom.init(*q.shape)
            try: objs, rest, as_run, why = piece_satins(q, un['typ'])
            finally: geom.init(H, W)
            left = rest.sum() / PPM ** 2; wide = max((o.get('width', 0) for o in objs if o['kind'] == 'satin'), default=0)
            if left > max(R('satin_leftover_max_mm2'), R('satin_leftover_max_share') * a2): return f'piece {i}: satin columns leave {left:.0f} of its {a2:.0f} mm2 uncovered'
            if wide > R('split_satin_max_width_mm'): return f'piece {i}: a column {wide:.1f} mm wide, more than a split satin goes ({R("split_satin_max_width_mm")} mm)'
        return None
    for un in U:
        if un['typ'] in BAND and un['typ'] != 'blob':
            why = satin_fits(un)
            if why: note(un['name'], 'type', f'{why}: the whole object is sewn as one fill, not {un["typ"]}'); un['typ'] = FILL; un['dir'] = None; un['refit'] = True
    for g, us in groups.items():                                   # one group, one kind: if one member cannot be satin, none is
        if any(u.get('refit') for u in us):
            for u in us:
                if u['typ'] != FILL: note(u['name'], 'type', f'group {g!r} has a member that cannot be satin: sewn as a fill with it'); u['typ'] = FILL; u['dir'] = None
    for un in U:
        d = un['dir']
        if un['typ'] == FILL:
            if d is not None and not num(d) and d not in ('along', 'across'): note(un['name'], 'direction', f'{d!r} is not an angle, "along" or "across": angle from the shape'); un['dir'] = None
        elif d is not None and d != ('along' if un['typ'] == STROKES else 'across') and not (un['typ'] == STROKES and d == 'across'):
            note(un['name'], 'direction', f'{d!r}: the stitches of a satin always lie across its column, and the column follows the piece')
    # 2. dark shapes that join an object because of what they lie on
    n_paint = sum(r == 'paint' for r in roles); listed = {i for un in U for i in un['cids'] + un['dids']}; host = {}
    for un in U:
        w = un['o'].get('with_dark_shapes_on')
        if not w: continue
        if un['typ'] == FILL or un['cids']: note(un['name'], 'with_dark_shapes_on', 'only an object of dark pieces sewn as satin can take the dark shapes on a fill'); continue
        names = None if w is True else set(w if isinstance(w, list) else [w])
        hosts = {i for v in U if v['typ'] == FILL and not v['base'] and (names is None or v['name'] in names) for i in v['cids']}
        if names and not hosts: note(un['name'], 'with_dark_shapes_on', f'no plain fill object named {sorted(names)}')
        for i in range(n_paint + 1, n_all + 1):
            if i in listed or roles[i - 1] == 'alone' or sls[i - 1] is None: continue
            if i not in host: v = near[sls[i - 1]][pc[sls[i - 1]] == i]; host[i] = int(np.bincount(v).argmax())
            if host[i] in hosts: un['joined'].append(i); listed.add(i)
    given = [un['layer'] for un in U if un['layer'] is not None]; top = max(given) if given else 0
    line_layer = (op.get('line_work') or {}).get('layer'); line_layer = line_layer if num(line_layer) else top + 1
    for un in U:
        if un['layer'] is None: un['layer'] = top + 0.5
    order = sorted(U, key=lambda un: (un['layer'], un['j']))
    # 3. the region of every fill; a base in the line colour owns its whole silhouette
    claim = zeros()
    for un in order:
        if un['base']:
            un['reg'] = art & (np.isin(near, un['cids']) | np.isin(pc, un['dids'])) & ~np.isin(pc, un['ko']); claim |= un['reg']
    for un in order:
        if un['typ'] == FILL and not un['base']:
            reg = np.isin(pc, un['cids'] + un['dids'])
            if un['cids']:
                lines = ink0 & np.isin(near, un['cids']) & (d_p <= d_bg)       # under its own line work, to the middle of the outline
                reg |= lines if un['det'] == 'on_top' else lines & ~PI['solid']
            un['reg'] = reg & ~claim
    lf, ls = zeros(), zeros()
    for un in order[::-1]:                                         # what is sewn after each fill: it runs a little under that
        if un['typ'] == FILL: un['lf'], un['ls'] = lf, ls; lf = lf | un['reg']
        else: ls = ls | np.isin(pc, un['ids'] + un['joined'])
    # 4. sewing objects, in sewing order
    cut = zeros(); cut_sat = zeros(); took = set()
    for n_, un in enumerate(order):
        tc = un['tc']; u = len(rgb); rgb.append(rgb[tc]); thread[u] = thread[tc]; lum[u] = lum[tc]; un.update(key=u, pid=100000 + n_, objs=[], ras=zeros(), n=dict(fills=0, satins=0, runs=0, pockets=0))
        took |= set(un['cids'])
        def put(o, rank): o['rank'] = rank; o['pid'] = un['pid']; un['objs'].append(o if 'bpts' in o else finish(o, H, W)); return o
        def laid(bx, m, is_fill):                                  # book what was sewn where
            (acc['fillm'] if is_fill else acc['satm'])[bx][m] = u; (acc['all_fill'] if is_fill else acc['all_sat'])[bx] |= m; un['ras'][bx] |= m
        if un['typ'] == FILL:
            F = un['reg']; un['own'] = F if tc == ink else np.isin(pc, un['cids'])
            if not F.any(): note(un['name'], 'pieces', 'nothing left to fill: its area belongs to a base in the line colour'); continue
            ys, xs = np.nonzero(F); pad = int(lap) + 4; bx = (slice(max(ys.min() - pad, 0), min(ys.max() + pad + 1, H)), slice(max(xs.min() - pad, 0), min(xs.max() + pad + 1, W)))
            Fc = F[bx]; dF = edt(~Fc); K = np.isin(pc[bx], un['ko'])
            dO = dF if tc == ink else edt(~(Fc & ~ink0[bx]))        # from its own pieces: under a fill sewn later it tucks across a line too thin to cover the join; under a satin line the two meet at the line's middle
            ext = Fc | (un['lf'][bx] & (dO <= tuck)) | (K & (dF <= tuck))
            s_ = un['ls'][bx] & ~un['lf'][bx] & ~K
            if s_.any():                                           # under a satin sewn later that touches it: at most to its middle. Where line work lies between the two, the line covers the join
                lp = s_ & (dF <= lap) & (dF <= edt(s_) + 0.5); cc, k = ndi.label(Fc | lp); ext |= lp & np.isin(cc, np.unique(cc[Fc]))
            d = un['dir']; ang = float(d) % 180 if num(d) else (axis_angle(Fc) + (90 if d == 'across' else 0)) % 180 if d in ('along', 'across') else fill_angle(Fc)
            un['angle'] = round(ang); cc, k = ndi.label(ext); sizes = np.atleast_1d(ndi.sum(ext, cc, range(1, k + 1))) if k else []
            for i_, sl in enumerate(ndi.find_objects(cc)):
                if sizes[i_] < R('fill_min_mm2') * PPM ** 2: continue
                cm = cc[sl] == i_ + 1; gs = (slice(sl[0].start + bx[0].start, sl[0].stop + bx[0].start), slice(sl[1].start + bx[1].start, sl[1].stop + bx[1].start))
                dd = rings_of(cm, (gs[0].start, gs[1].start))
                if not dd: continue
                put(dict(kind='fill', d=dd, angle=ang, underlay=sizes[i_] >= R('fill_underlay_min_mm2') * PPM ** 2, sl=gs, m=cm, deps=set()), 0); un['n']['fills'] += 1; laid(gs, cm, True)
            acc['layers'][bx] += ext; acc['kinds'][bx] += ext
            if tc == ink: cut |= F & ink0
            continue
        pieces = un['ids'] + un['joined']; un['own'] = np.isin(pc, pieces); grow_ok = ink is not None and line_layer > un['layer']
        for r, i in enumerate(pieces):
            sl = sls[i - 1]; pad = int(tuck) + 14; bx = (slice(max(sl[0].start - pad, 0), min(sl[0].stop + pad, H)), slice(max(sl[1].start - pad, 0), min(sl[1].stop + pad, W)))
            q = pc[bx] == i; q2 = q.copy()
            if not dark(i):
                if grow_ok and claim[bx][q].mean() < 0.5:           # on bare cloth: out to the line work that borders it, which is sewn over its edge later
                    q2 |= ink0[bx] & (near[bx] == i) & (d_p[bx] <= tuck) & (d_p[bx] <= d_bg[bx]) & ~claim[bx]
                if un['det'] != 'knock_out':                        # holes in it that are line work: covered, the line work comes back on top
                    hl, k = ndi.label(ndi.binary_fill_holes(q2) & ~q2)
                    for h_ in range(1, k + 1):
                        hm = hl == h_
                        if (hm & ~ink0[bx]).any(): continue
                        if un['det'] == 'on_top' or un['typ'] == 'blob' or 2 * float(edt(hm).max()) / PPM < R('hole_fill_below_mm'): q2 |= hm
            geom.init(*q2.shape)
            try: objs, rest, as_run, why = piece_satins(q2, un['typ'])
            finally: geom.init(H, W)
            whole = bool(why) and dark(i) and 'narrower' not in why and un['typ'] != 'strokes'
            if whole:                                                # a dark piece that is not one column is not a column shape at all: one fill, sewn
                objs, rest, as_run = [], q2.copy(), np.zeros(q2.shape, bool)      # first, and the outline's satin laps onto it (satin over fill joins cleanly; satin butted to satin does not)
                why = why.split(': sewn as')[0] + ': sewn as one fill, the line work laps onto it'
            if why: note(un['name'], 'type', f'piece {i}: {why}')
            y0, x0 = bx[0].start, bx[1].start; one = np.zeros(q2.shape, np.uint8)
            for o in objs:
                if o['kind'] == 'satin': geom.cover(one, o['poly']); un['n']['satins'] += 1
                else: un['n']['runs'] += 1
                put(moved(o, x0, y0), min(r, len(un['ids'])))       # the listed pieces in the order listed; shapes that joined have no order: each next to the last
            sat = one > 0; laid(bx, sat, False); pock = np.zeros(q2.shape, bool); cc, k = ndi.label(rest)
            for h_, s2 in enumerate(ndi.find_objects(cc), 1):          # what the columns left over: a small fill (of a dark piece it stays line work)
                cm = cc[s2] == h_
                if cm.sum() < R('blob_min_mm2') * PPM ** 2 or (dark(i) and not whole): continue
                g = np.zeros(q2.shape, bool); g[s2] = cm; g = geom.grow(g, 0.2) & q2; ys, xs = np.nonzero(g); dd = rings_of(g, (y0, x0))
                if not dd: continue
                gs = (slice(ys.min() + y0, ys.max() + 1 + y0), slice(xs.min() + x0, xs.max() + 1 + x0)); gm = g[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
                put(dict(kind='fill', d=dd, angle=R('fill_default_angle'), underlay=whole and cm.sum() >= 20 * PPM ** 2, sl=gs, m=gm, deps=set()), min(r, len(un['ids']))); un['n']['pockets'] += 1; laid(gs, gm, True); pock |= g
            acc['run_area'][bx] |= as_run; un['ras'][bx] |= as_run; cov = sat | pock | as_run
            acc['layers'][bx] += cov; acc['kinds'][bx] += cov; acc['slay'][bx] += cov
            if dark(i): cut_sat[bx] |= q & geom.grow(cov, R('satin_min_draw_mm'))       # a rim thinner than the thinnest satin goes with it; a larger leftover stays line work
    # 5. what is left for the default route
    for un in order:                                               # line work of a base that a later object of another colour was laid over is sewn again on top
        if un['typ'] != FILL or un['tc'] != ink: continue
        over = zeros()
        for v in order[order.index(un) + 1:]:
            if v['tc'] != ink: over |= v['ras']
        back = cv2.morphologyEx((un['reg'] & ink0 & over).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(R('satin_min_draw_mm'))).astype(bool); cc, k = ndi.label(back)
        if k: back = (np.concatenate([[0], np.atleast_1d(ndi.sum(back, cc, range(1, k + 1)))]) >= R('blob_min_mm2') * PPM ** 2)[cc]; cut &= ~back; un['resewn_mm2'] = round(float(back.sum()) / PPM ** 2, 1)
    if ink is not None:
        cut |= cut_sat; rem = ink0 & ~cut; cc, k = ndi.label(rem)                    # crumbs the cutting left are not line work
        if k:
            crumb = (np.concatenate([[1e9], np.atleast_1d(ndi.sum(rem, cc, range(1, k + 1)))]) < R('blob_min_mm2') * PPM ** 2)[cc] & rem
            cc2, k2 = ndi.label(crumb); hit = np.unique(cc2[crumb & geom.grow(cut, 0.1)]); rem &= ~np.isin(cc2, hit[hit > 0])
        M[ink] = rem | (cut & geom.grow(rem, R('overlap_design_mm')))      # line work that runs into a dark shape or borders a base laps onto it
    gone = np.isin(comp, sorted(took))
    for c in set(int(piece_col[i]) for i in took): M[c] = M[c] & ~gone
    laid_on = {i for un in order if un['typ'] != FILL or not un['base'] for i in un['cids']}
    for un in order:
        if un['base'] and set(un['cids']) - laid_on: un['only_base'] = sorted(set(un['cids']) - laid_on)
        for k in ('lf', 'ls', 'reg', 'o'): un.pop(k, None)
    return dict(units=order, notes=notes, top=top, line_layer=line_layer)

def write_pieces(out_dir, lbl, rgb, PI, pc, reg, roles, pdef):
    """pieces.json and numbered maps (pieces_*.jpg, parts.jpg) for whoever decides what each piece is."""
    H, W = lbl.shape; art = lbl >= 0; n = len(roles); parts = PI['parts']; pmap = PI['pmap']
    pair = lambda a: np.unique(np.concatenate([np.stack([a[:, :-1].ravel(), a[:, 1:].ravel()], 1), np.stack([a[:-1].ravel(), a[1:].ravel()], 1)]), axis=0)
    direct = {(int(x), int(y)) for x, y in pair(pc) if x and y and x != y}; direct |= {(y, x) for x, y in direct}
    through = {(int(x), int(y)) for x, y in pair(reg) if x and y and x != y}; through |= {(y, x) for x, y in through}
    edge = cv2.dilate((~art).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; on_bg = set(int(v) for v in np.unique(reg[edge & (reg > 0)]))
    line_free = PI['line'] & (reg == 0); near_free = cv2.dilate(line_free.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    out = []; S = 2; img = np.full((H, W, 3), 255, np.uint8)
    for c in np.unique(lbl[art]): img[lbl == c] = rgb[c][::-1]
    big = cv2.resize((0.45 * img + 0.55 * 255).astype(np.uint8), None, fx=S, fy=S, interpolation=cv2.INTER_NEAREST)
    pb = cv2.resize(pc.astype(np.float32), None, fx=S, fy=S, interpolation=cv2.INTER_NEAREST)
    big[cv2.morphologyEx(pb, cv2.MORPH_GRADIENT, np.ones((3, 3))) > 0] = (200, 0, 200)
    boxes = []; labels = []
    for i, sl in enumerate(ndi.find_objects(pc), 1):
        if sl is None: continue
        q = pc[sl] == i; dt = cv2.distanceTransform(np.pad(q, 1).astype(np.uint8), cv2.DIST_L2, 3)[1:-1, 1:-1]; ys, xs = np.nonzero(q); area = len(ys) / PPM ** 2
        (_, (ra, rb), _) = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32)); mean_w = 4 * float(dt[q].mean()) / PPM; wmax = 2 * float(dt.max()) / PPM
        pid = int(np.bincount(pmap[sl][q]).argmax()); c = int(lbl[sl][q][0])
        d = pdef.get(pid, {}) if roles[i - 1] != 'shape' else dict(type='strokes (satin along it, on top of what it lies on)')
        touches = sorted([dict(id=j, via='solid dark' if roles[j - 1] == 'solid' or roles[i - 1] == 'solid' else 'another colour, directly' if (i, j) in direct else 'line work') for a_, j in through | direct if a_ == i], key=lambda t: t['id'])
        touches = [t for k, t in enumerate(touches) if k == 0 or touches[k - 1]['id'] != t['id']]
        e = dict(id=i, role={'paint': 'colour piece', 'solid': 'solid dark area', 'alone': 'standalone dark piece', 'shape': 'dark mark inside one piece'}[roles[i - 1]], colour=hexof(rgb[c]), area_mm2=round(area, 1), widest_mm=round(wmax, 1),
                 mean_width_mm=round(mean_w, 1), length_to_width=round((max(ra, rb) + 1) / (min(ra, rb) + 1), 1), centroid_mm=[round(float(xs.mean() + sl[1].start) / PPM, 1), round(float(ys.mean() + sl[0].start) / PPM, 1)],
                 band_like=bool(R('thin_satin_below_mm') <= mean_w <= 10 and wmax <= 1.6 * mean_w and area / max(mean_w, 0.1) >= 3 * mean_w), part=pid, touches=touches,
                 touches_background=bool(i in on_bg or near_free[sl][q].any()), default=d, labelled=False)
        out.append(e); k = np.unravel_index(int(dt.argmax()), dt.shape); labels.append((area, i, (k[1] + sl[1].start) * S, (k[0] + sl[0].start) * S))
    font = cv2.FONT_HERSHEY_SIMPLEX; by_id = {e['id']: e for e in out}
    for area, i, x, y in sorted(labels, reverse=True):               # biggest first; a number that would cover another is left out and marked so
        if area < 1.0: continue
        (tw, th), _ = cv2.getTextSize(str(i), font, 0.62, 2); x0, y0 = int(x - tw / 2), int(y - th / 2); box = (x0 - 1, y0 - 1, x0 + tw + 1, y0 + th + 2)
        if any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in boxes): continue
        boxes.append(box); cv2.rectangle(big, box[:2], box[2:], (255, 255, 255), -1); cv2.putText(big, str(i), (x0, y0 + th), font, 0.62, (0, 0, 0), 2, cv2.LINE_AA); by_id[i]['labelled'] = True
    ys, xs = np.nonzero(art); y0, y1, x0, x1 = max(ys.min() * S - 20, 0), min(ys.max() * S + 20, H * S), max(xs.min() * S - 20, 0), min(xs.max() * S + 20, W * S)
    for f in os.listdir(out_dir):
        if f.startswith('pieces_') and f.endswith('.jpg'): os.remove(os.path.join(out_dir, f))
    ny, nx = max(1, math.ceil((y1 - y0) / 2100)), max(1, math.ceil((x1 - x0) / 1700)); th_, tw_ = (y1 - y0) / ny, (x1 - x0) / nx; tiles = []
    for r in range(ny):
        for q_ in range(nx):
            ya, yb, xa, xb = int(max(y0 + r * th_ - 40, 0)), int(min(y0 + (r + 1) * th_ + 40, H * S)), int(max(x0 + q_ * tw_ - 40, 0)), int(min(x0 + (q_ + 1) * tw_ + 40, W * S))
            name = f'pieces_{r + 1}{q_ + 1}.jpg'; cv2.imwrite(os.path.join(out_dir, name), big[ya:yb, xa:xb], [cv2.IMWRITE_JPEG_QUALITY, 90]); tiles.append(dict(file=name, mm=[round(xa / S / PPM, 1), round(ya / S / PPM, 1), round(xb / S / PPM, 1), round(yb / S / PPM, 1)]))
    pim = np.full((H, W, 3), 255, np.uint8); plist = []
    for p in parts:
        col = np.array(rgb[p['color']][::-1], float); pim[p['sl']][p['q']] = (0.6 * col + 0.4 * 255).astype(np.uint8)
    pim[cv2.morphologyEx(pmap.astype(np.float32), cv2.MORPH_GRADIENT, np.ones((3, 3))) > 0] = (255, 255, 255)
    for p in sorted(parts, key=lambda p: -p['area']):
        dt = cv2.distanceTransform(np.pad(p['own'], 1).astype(np.uint8), cv2.DIST_L2, 3)[1:-1, 1:-1]; k = np.unravel_index(int(dt.argmax()), dt.shape); x, y = k[1] + p['sl'][1].start, k[0] + p['sl'][0].start
        if p['area'] >= 4: (tw, th), _ = cv2.getTextSize(str(p['id']), font, 0.7, 2); cv2.rectangle(pim, (x - tw // 2 - 2, y - th // 2 - 2), (x + tw // 2 + 2, y + th // 2 + 3), (255, 255, 255), -1); cv2.putText(pim, str(p['id']), (x - tw // 2, y + th // 2), font, 0.7, (0, 0, 0), 2, cv2.LINE_AA)
        ids = sorted(int(v) for v in np.unique(pc[p['sl']][p['own']]) if v)
        plist.append(dict(id=p['id'], role=p['role'], colour=hexof(rgb[p['color']]), area_mm2=round(p['area'], 1), widest_mm=round(p['wmax'], 1), wide_share=round(p['share'], 2), pieces=ids,
                          lies_on_part_of=hexof(rgb[p['on']]) if p['on'] is not None else None, default=pdef.get(p['id'], {})))
    cv2.imwrite(os.path.join(out_dir, 'parts.jpg'), pim[ys.min():ys.max() + 1, xs.min():xs.max() + 1], [cv2.IMWRITE_JPEG_QUALITY, 90])
    json.dump(dict(about='ids are stable for this picture and size; widths in mm; default = what the planner chooses from geometry alone (order: 1 is sewn first). '
                         'Pieces with labelled=false are too small or too crowded for a number on the map.', size_mm=[W / PPM, H / PPM], line_colour=hexof(rgb[PI['ink']]) if PI['ink'] is not None else None,
                   maps=tiles, parts_map='parts.jpg', parts=sorted(plist, key=lambda p: p['id']), pieces=out), open(os.path.join(out_dir, 'pieces.json'), 'w'), indent=1)

def build(path, out_dir, size_mm, deny=(), plan_path=None):
    cv2.setRNGSeed(0)                                              # the colour clustering draws from this; every pass and every run must see the same picture
    a = V.analyse(path, size_mm); lbl = a['lbl']; rgb = [tuple(int(v) for v in x) for x in a['rgb']]; H, W = lbl.shape; geom.init(H, W)
    colors = [c for c, _, _ in a['order']]; art = lbl >= 0; M = {c: lbl == c for c in colors}; thread = {c: c for c in colors}
    lum = {c: 0.299 * rgb[c][0] + 0.587 * rgb[c][1] + 0.114 * rgb[c][2] for c in colors}
    ink = line_colour(M, colors, art)
    wide, PI = plan_parts(M, colors, lum, art, ink); PI0 = PI; pc, reg, roles = piece_table(PI0, H, W)
    slay = np.zeros((H, W), np.uint8); layers = np.zeros((H, W), np.uint8); kinds = np.zeros((H, W), np.uint8)      # every sewn layer / layers of different objects kinds (colour strokes, fills)
    satm = np.zeros((H, W), np.int16) - 1; fillm = np.zeros((H, W), np.int16) - 1; all_sat = np.zeros((H, W), bool); all_fill = np.zeros((H, W), bool)    # key whose satin / fill covers a pixel, for the checks
    run_area = np.zeros((H, W), bool); n_colours = len(colors)
    op = load_plan(plan_path, out_dir); PO = None
    if op is not None:                                              # the object plan first; the default route takes what it leaves
        PO = plan_objects(op, M, rgb, lum, thread, ink, art, PI0, pc, roles, dict(slay=slay, layers=layers, kinds=kinds, satm=satm, fillm=fillm, all_sat=all_sat, all_fill=all_fill, run_area=run_area))
        if abs(float(op.get('size_mm', [W / PPM])[0]) - W / PPM) > 0.01 * W / PPM: PO['notes'].append(dict(object=None, field='size_mm', why=f'the plan was written for {op["size_mm"]} mm, this run is {[W / PPM, H / PPM]} mm: piece numbers may not match'))
        for c in [c for c in colors if not M[c].any()]: colors.remove(c)
        wide, PI = plan_parts(M, colors, lum, art, ink if ink in colors else None)
    parts = PI['parts']; pmap = PI['pmap']; by_pid = {p['id']: p for p in parts}
    Hc = {c: M[c] | wide[c] for c in colors}
    strokeM = {c: M[c] & ~wide[c] for c in colors}                 # own pixels that are not base fill
    strokeG = {c: Hc[c] & ~wide[c] for c in colors}                # the shape a stroke is cut from
    base_of = np.full((H, W), -1, np.int16); stroke_of = np.full((H, W), -1, np.int16); strokes_all = np.zeros((H, W), bool); under_any = np.zeros((H, W), bool)
    for c in colors: base_of[wide[c]] = c; under_any |= Hc[c] & ~M[c]
    under_of = np.full((H, W), -1, np.int16)                       # the colour whose stroke runs under this pixel of another colour
    for c in colors: under_of[Hc[c] & ~M[c] & ~wide[c]] = c
    for c in colors: stroke_of[strokeM[c]] = c; strokes_all |= strokeM[c]
    under_line = {c: float((wide[c] & ~M[c]).sum()) / PPM ** 2 for c in colors}
    thick = {c: (4 * float(edt(strokeG[c])[strokeG[c]].mean()) / PPM if strokeG[c].any() else 0.0) for c in colors}
    plan = dict(image=os.path.basename(path), size_mm=[W / PPM, H / PPM], paper_color=a['paper_color'], colors=n_colours, stops=[], warnings=[])
    if a.get('shades_joined'): plan['shades_joined'] = [list(x) for x in a['shades_joined']]      # two shades that were one colour (vectorize.one_shade)
    if a.get('paper_rim_mm2'): plan['paper_rim_mm2'] = a['paper_rim_mm2']
    plan['line_colour'] = hexof(rgb[ink]) if ink is not None else None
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
            dot_, big, (cx, cy), rr = min_dot(xs, ys, (sl[0].start, sl[1].start))
            if big:                                                 # smaller than the smallest sewable dot: enlarged, unless that closes the gap to its neighbour
                y0, y1, x0, x1 = int(max(cy - rr - 3, 0)), int(cy + rr + 4), int(max(cx - rr - 3, 0)), int(cx + rr + 4)
                yy, xx = np.mgrid[y0:min(y1, H), x0:min(x1, W)]; disc = np.hypot(xx - cx, yy - cy) <= rr + 2
                if (M[c][y0:y1, x0:x1] & disc & ~(lb[y0:y1, x0:x1] == j)).any(): dropped += 1; continue
                enlarged += 1
            pre.append(dot_)
        sm = strokeG[c] & ~blob_m; objs, rest, covered, info, as_run = ink_objects(sm, side_labels(PI0, sm)) if c == ink else stroke_objects(sm); cc, n = ndi.label(rest); dots = pockets = left_out = 0; run_area |= as_run
        for o in pre: one = np.zeros((H, W), np.uint8); geom.cover(one, o['poly']); covered += one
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
                    objs.append(dict(kind='fill', d=d, angle=R('fill_default_angle'), underlay=False, sl=s2, m=g[s2], deps=set())); pockets += 1; fillm[s2][g[s2]] = c; all_fill[s2] |= g[s2]
            covered[sl] += comp.astype(np.uint8)
        one = np.zeros((H, W), np.uint8)
        for o in objs:
            if o['kind'] == 'satin': geom.cover(one, o['poly'])
        satm[one > 0] = c; all_sat |= one > 0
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
            if ink is not None:                                     # line work is sewn after every stroke of another colour it touches, and nothing waits for it
                if c == ink: dS = on | {int(k) for k in np.nonzero(np.bincount(stroke_of[s2][g] + 1, minlength=len(rgb) + 1)[1:] >= few)[0] if k != c}
                else: dS.discard(ink)
            o['top'] = bool(on)                                     # what lies on another stroke is sewn after it
            lst.append((dF, dS, o))
        sobjs[c] = lst
    area = {c: int(wide[c].sum()) for c in colors}
    stops = plan_stops([c for c in colors if area[c] or sobjs.get(c)], area, sobjs, thick, lum)
    # fills: each base runs to the middle of the lines that border it, and a little under the fills sewn after it
    lap = R('lap_under_stroke_max_mm') * PPM; tuck = R('tuck_under_fill_mm') * PPM; placed = []; fmap = np.zeros((H, W), np.int32); gang = {}; pdef = {}
    dtN = np.zeros((H, W))                                          # depth inside each colour's own strokes: a fill runs under a bordering stroke to its middle, never on into the next one
    for c in colors:
        if strokeM[c].any(): dtN = np.maximum(dtN, edt(strokeM[c]))
    fill_seq = [c for c, f, _ in stops if f]; seq = []; early = np.zeros((H, W), np.uint8); sid = -1; prev_t = None
    # with an object plan: its objects in layer order, what the plan left over after them, the line work at its own layer
    todo = [((PO['line_layer'] if c == ink else PO['top'] + 0.5) if PO else 0, 10 ** 6 + k, None, st) for k, st in enumerate(stops)]
    if PO: todo += [(un['layer'], un['j'], un, None) for un in PO['units']]
    for _, _, un, st in sorted(todo, key=lambda t: t[:2]):
        pos = seq[-1]['bpts'].mean(0) if seq else np.array([W / 2, H / 2]); done_ids = set()
        if un is not None:
            u = un['key']; plan['stops'].append(dict(color=hexof(rgb[u]), object=un['name'], layer=un['layer'], angles=[un['angle']] if 'angle' in un else [], **un['n']))
            if thread[u] != prev_t: sid += 1; prev_t = thread[u]    # objects of one thread colour that follow each other share a stop
            for r in sorted(set(o['rank'] for o in un['objs'])):
                og, pos = order_group([o for o in un['objs'] if o['rank'] == r], pos, done_ids)
                for o in og: o['stop'] = sid; o['color'] = u; seq.append(o)
            for o in un['objs']:
                if 'poly' in o: geom.cover(early, o['poly'])
            continue
        c, has_fill, sob = st
        s = dict(color=hexof(rgb[c]), fills=0, fill_area_mm2=0.0, angles=[], under_lines_mm2=0.0, strokes=len(sob)); plan['stops'].append(s); fobjs = []
        if thread[c] != prev_t: sid += 1; prev_t = thread[c]
        if has_fill:
            F = wide[c]; dF = edt(~F); later = np.zeros((H, W), bool)
            for c2 in fill_seq[fill_seq.index(c) + 1:]: later |= wide[c2] & M[c2]
            ext = F | (later & (dF <= tuck)) | (strokes_all & ~under_any & (early == 0) & (dF <= np.where(blob_all, tuck, lap)) & (dF <= dtN + 0.5))
            cc, n = ndi.label(ext); sizes = np.atleast_1d(ndi.sum(ext, cc, range(1, n + 1))) if n else []; objs_sl = ndi.find_objects(cc)
            for j in sorted(range(n), key=lambda j: -sizes[j]):
                if sizes[j] < R('fill_min_mm2') * PPM ** 2: continue
                sl = objs_sl[j]; comp = cc[sl] == j + 1
                v = pmap[sl][comp & M[c][sl]]; v = v[v > 0]; p = by_pid.get(int(np.bincount(v).argmax())) if len(v) else None
                g = p['group'] if p else None
                if g in gang: ang = gang[g]                                # one group, one grain
                else:
                    ang = fill_angle(comp); pad = int(R('neighbour_gap_mm') * PPM); s2 = (slice(max(sl[0].start - pad, 0), min(sl[0].stop + pad, H)), slice(max(sl[1].start - pad, 0), min(sl[1].stop + pad, W)))
                    g2 = np.zeros((s2[0].stop - s2[0].start, s2[1].stop - s2[1].start), np.uint8); g2[sl[0].start - s2[0].start:sl[0].stop - s2[0].start, sl[1].start - s2[1].start:sl[1].stop - s2[1].start] = comp
                    near = [placed[i - 1] for i in np.unique(fmap[s2][cv2.dilate(g2, geom.ell(R('neighbour_gap_mm'))) > 0]) if i]
                    for _ in range(3):                                     # touching fills get a different grain
                        if all(min(abs(ang - a_) % 180, 180 - abs(ang - a_) % 180) >= R('neighbour_min_angle_deg') for a_ in near): break
                        ang = (ang + R('neighbour_angle_step_deg')) % 180
                if g is not None: gang.setdefault(g, ang)
                d = rings_of(comp, (sl[0].start, sl[1].start))
                if not d: continue
                fobjs.append(finish(dict(kind='fill', d=d, angle=ang, underlay=sizes[j] >= R('fill_underlay_min_mm2') * PPM ** 2, sl=sl, m=comp), H, W))
                placed.append(ang); fmap[sl][comp] = len(placed); s['fills'] += 1; s['angles'].append(round(ang)); fillm[sl][comp & M[c][sl]] = c; all_fill[sl] |= comp
                if p is not None: pdef.setdefault(p['id'], {})['angle'] = round(ang)
            layers += ext.astype(np.uint8); kinds += ext.astype(np.uint8); s['fill_area_mm2'] = round(float(ext.sum()) / PPM ** 2, 1); s['under_lines_mm2'] = round(under_line[c], 1)
        o1, pos = order_group(fobjs, pos, done_ids); o2, pos = order_group(sob, pos, done_ids)
        for o in o1 + o2: o['stop'] = sid; o['color'] = c; seq.append(o)
        for o in sob:
            if 'poly' in o: geom.cover(early, o['poly'])
    for c, info in sinfo.items(): plan.setdefault('strokes', {})[hexof(rgb[c])] = info
    lastidx = np.full((H, W), -1, np.int32); first = {}
    for i, o in enumerate(seq):
        if o['kind'] == 'net': continue
        lastidx[o['sl']][o['m']] = i
        if 'pid' in o: first.setdefault(o['pid'], i); continue
        for v in np.unique(pmap[o['sl']][o['m'] & M[o['color']][o['sl']]]):
            if v: first.setdefault(int(v), i)
    route, conns = connect(seq, lastidx, deny, [thread[o['color']] for o in seq])
    # checks: is every part sewn in one texture, do like parts agree, how much is satin
    rank = {pid: n + 1 for n, (pid, _) in enumerate(sorted(first.items(), key=lambda t: t[1]))}; mixed = []; actual = {}
    for p in parts:
        c = p['color']; own = p['own']; f = int((own & (fillm[p['sl']] == c)).sum()); st = int((own & (fillm[p['sl']] != c) & ((satm[p['sl']] == c) | run_area[p['sl']])).sum())
        pdef.setdefault(p['id'], {}).update(type='fill' if p['type'] == 'fill' else 'blob (one satin across it)' if p['dot'] else 'strokes (satin, or run where too thin)', order=rank.get(p['id']))
        if f + st < 2 * PPM ** 2: continue
        actual[p['id']] = 'fill' if f >= st else 'stroke'; mixed.append(((f if p['type'] == 'fill' else st) / (f + st), p['id']))
    groups = {}; obj_rows = []
    for p in parts:
        if p['id'] in actual: groups.setdefault(p['group'], set()).add(actual[p['id']])
    for un in (PO['units'] if PO else []):                          # the same check for every object of the plan, and how much of it its own stitches cover
        u = un['key']; own = un['own']; f = int((own & (fillm == u)).sum()); st = int((own & (fillm != u) & ((satm == u) | (run_area & un['ras']))).sum()); share = None
        if f + st >= 2 * PPM ** 2:
            share = (f if un['typ'] == 'fill' else st) / (f + st); mixed.append((share, un['pid'])); groups.setdefault(('plan', un['group'] or un['pid']), set()).add('fill' if f >= st else 'stroke')
        obj_rows.append(dict(object=un['name'], layer=un['layer'], type=un['typ'], base='line_colour' if un['base'] else None, details=un['det'], colour=hexof(rgb[u]), pieces=un['ids'], joined=un['joined'],
                             knocked_out_by=un['ko'], area_mm2=round(float(own.sum()) / PPM ** 2, 1), angle=un.get('angle'), order=rank.get(un['pid']), one_texture=None if share is None else round(share, 2),
                             covered=round(float((own & un['ras']).sum()) / max(int(own.sum()), 1), 2), covered_only_by_base=un.get('only_base'), line_work_resewn_mm2=un.get('resewn_mm2'), **un['n']))
    sat_a = float(all_sat.sum()); fill_a = float(all_fill.sum())
    plan['checks'] = dict(parts=len(parts), part_groups=PI['groups'], parts_checked=len(mixed), mixed_worst=round(min(mixed)[0], 2) if mixed else None, mixed_below_0_95=sum(m < 0.95 for m, _ in mixed),
                          mixed_parts=[pid for m, pid in sorted(mixed) if m < 0.95][:12], groups_mixed=sum(len(v) > 1 for v in groups.values()),
                          satin_objects=sum(o['kind'] == 'satin' for o in seq), fill_objects=sum(o['kind'] == 'fill' for o in seq), run_drawings=sum(o['kind'] == 'net' for o in seq),
                          satin_share=round(sat_a / max(sat_a + fill_a, 1), 2), enclosed_parts=PI['enclosed'], dots_on_ground=PI['dots'])
    plan['parts'] = [dict(id=p['id'], colour=hexof(rgb[p['color']]), role=p['role'], area_mm2=round(p['area'], 1), widest_mm=round(p['wmax'], 1), wide_share=round(p['share'], 2), type=p['type'], default_type=p['default_type'],
                          angle=pdef.get(p['id'], {}).get('angle'), order=rank.get(p['id']), lies_on=hexof(rgb[p['on']]) if p['on'] is not None else None) for p in parts]
    if PO: plan['object_plan'] = obj_rows; plan['not_honoured'] = PO['notes']; plan['checks']['objects'] = len(obj_rows); plan['checks']['objects_covered_below_0_8'] = [r['object'] for r in obj_rows if r['covered'] < 0.8]
    np.save(os.path.join(out_dir, 'parts.npy'), pmap); np.save(os.path.join(out_dir, 'pieces.npy'), pc)
    if PO is None: write_pieces(out_dir, lbl, rgb, PI0, pc, reg, roles, pdef)
    ys, xs = np.nonzero(art); origin = ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)
    doc = Doc(); cur = None; stops_rgb = []
    for o in seq:
        if o['stop'] != cur:
            if cur is not None: doc.out.append('</g>')
            cur = o['stop']; stops_rgb.append(tuple(int(v) for v in rgb[o['color']]))
            doc.out.append(f'<g id="stop_{cur}" inkscape:groupmode="layer" inkscape:label="stop {cur + 1} {hexof(rgb[o["color"]])}">')
        col = hexof(rgb[o['color']]); getattr(doc, o['kind'])(o, col)
        if o.get('travel') is not None: doc.run(o['travel'], col, R('run_stitch_mm'), 0)
        if o.get('trim_after'):                                     # the thread is cut after this object even though the next one is near
            k = max(n for n, t in enumerate(doc.out) if t.startswith('<path')); doc.out[k] = doc.out[k][:-2] + ' inkstitch:trim_after="true"/>'
    if cur is not None: doc.out.append('</g>')
    plan['color_stops'] = len(stops_rgb); plan['stop_colors'] = [hexof(x) for x in stops_rgb]; plan['objects'] = len(seq); plan['route'] = route
    plan['three_layer_mm2'] = round(float((layers > R('max_cover_layers')).sum()) / PPM ** 2, 1)
    plan['three_stacked_mm2'] = round(float((kinds > R('max_cover_layers')).sum()) / PPM ** 2, 1)     # three different colours/fills on top of each other
    np.save(os.path.join(out_dir, 'layers.npy'), np.stack([layers, kinds]))
    np.save(os.path.join(out_dir, 'types.npy'), np.stack([fillm, satm]))                         # the key whose fill / satin covers each pixel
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
    ok = r.returncode == 0 and os.path.getsize(dst) > 600 and open(dst, 'rb').read(3) == b'LA:'      # a Tajima file begins with its label field; anything else on stdout is not a design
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
    cov = np.zeros((H, W), np.uint8); lens = []; ci = trims = n = 0; last = None; pending = jumped = False; jump_t = R('no_trim_gap_mm') * PPM; segs = []; loose = []
    for x, y, c in pat.stitches:
        c &= 0xFF; p = (x + shift[0], y + shift[1])
        if c in (pe.COLOR_CHANGE, pe.STOP): ci += 1; last = None; pending = jumped = False
        elif c == pe.TRIM: pending = True
        elif c == pe.JUMP: jumped = True
        elif c == pe.STITCH:
            if last is not None and pending: trims += 1; last = None
            if last is not None and jumped and math.hypot(p[0] - last[0], p[1] - last[1]) > jump_t + 2: loose.append((math.hypot(p[0] - last[0], p[1] - last[1]) / PPM, round(p[0] / PPM, 1), round(p[1] / PPM, 1)))      # a long move nobody cuts: the thread lies there, and it is drawn as it lies
            pending = jumped = False
            if last is not None:
                lens.append(math.hypot(p[0] - last[0], p[1] - last[1]) / PPM); segs.append((last, p))
                cv2.line(cov, (int(round(last[0])), int(round(last[1]))), (int(round(p[0])), int(round(p[1]))), 1, 4)
                base = np.array(stops_rgb[min(ci, len(stops_rgb) - 1)], float); ang = math.atan2(-(p[1] - last[1]), p[0] - last[0])
                col = base * (0.80 + 0.38 * abs(math.cos(ang - light))) + (14 if base.mean() < 70 else 0); m_ = float(col.max())
                if m_ > 255: col = 255 - (255 - col * 255 / m_) * 255 / m_      # brighter than a screen goes: paler, not another hue (cream rows that catch the light came out yellow)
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
    if loose: flags.append(f'FAIL: {len(loose)} long move(s) without a trim')
    if (ci + 1) / max(plan['colors'], 1) > R('stops_per_colour_warn'): flags.append('more colour stops than the colours need')
    return dict(stitches=n, width_mm=round(ext[0] / PPM, 1), height_mm=round(ext[1] / PPM, 1), st_per_cm2_art=round(n / max(art_cm2, 1e-6), 1),
                st_per_cm2_bbox=round(n / max(bbox_cm2, 1e-6), 1), trims=trims, trims_per_1000=round(per1000, 2), untrimmed_moves=len(loose), untrimmed_mm=round(sum(v[0] for v in loose), 1), untrimmed_at=[[round(v[0], 1), v[1], v[2]] for v in loose[:20]], color_stops=ci + 1, stops_per_colour=round((ci + 1) / max(plan['colors'], 1), 2),
                longest_stitch_mm=round(float(lens.max()), 1), over_7mm=int((lens > 7.05).sum()), under_0_5mm=int((lens < 0.5).sum()),
                uncovered_mm2=round(float(gap.sum()) / PPM ** 2, 1), uncovered_pct=round(float(gap.sum()) / max(art.sum(), 1) * 100, 2),
                spill_mm2=round(float(spill.sum()) / PPM ** 2, 1), minutes=round(minutes, 1), thread_m=round(float(lens.sum()) / 1000, 1),
                connectors=len(conns), connectors_found=sum(1 for f in found if f), connectors_bare=bare_n, connectors_bare_mm=round(bare_mm, 1), bare_ids=bare_ids, flags=flags)

def punch(path, out_dir, size_mm=100, do_sew=True, plan_path=None, engine='layers'):
    out_dir = os.path.abspath(out_dir)                             # (the sewing program is started in another folder: a relative path would give an empty file)
    t0 = time.time(); os.makedirs(out_dir, exist_ok=True); deny = set(); passes = 0; make = build
    if engine == 'layers': import layers; make = layers.build      # things first, one technique per thing, whole silhouettes (see layers.py)
    while True:
        plan, art, stops_rgb = make(path, out_dir, size_mm, deny, plan_path); plan['build_seconds'] = round(time.time() - t0, 1); result = dict(plan=plan, score=None, sew=None); passes += 1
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
            result['score'].update(plan['checks']); import stitch_measure; result['score'].update(stitch_measure.measure(path, out_dir, size_mm, plan))
        except Exception as e: result['score']['measure_error'] = str(e)
    json.dump(plan, open(os.path.join(out_dir, 'plan.json'), 'w'), indent=1); json.dump(result, open(os.path.join(out_dir, 'score.json'), 'w'), indent=1)
    return result

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('image'); ap.add_argument('out_dir'); ap.add_argument('--mm', type=float, default=100); ap.add_argument('--no-sew', action='store_true')
    ap.add_argument('--satin', choices=('own', 'ins'), help="who makes the satin columns of line work: own, or ins = Ink/Stitch's Fill to Satin")
    ap.add_argument('--plan', help='object plan (json) for this picture at this size; without it, object_plan.json in out_dir if there is one, else the defaults')
    ap.add_argument('--engine', choices=('classic', 'layers'), default='layers', help='layers: things first, one technique per thing (layers.py); classic: the earlier engine, kept for comparison')
    a = ap.parse_args()
    if a.satin: SATIN_BY = a.satin; os.environ['SATIN_BY'] = a.satin      # layers.py loads this file again as a module and reads the choice there
    r = punch(a.image, a.out_dir, a.mm, not a.no_sew, a.plan, a.engine)
    print(json.dumps(dict(image=r['plan']['image'], objects=r['plan']['objects'], stops=r['plan']['color_stops'], route=r['plan']['route'], sew=r['sew'], score=r['score'])))
