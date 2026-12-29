"""Any flat-colour picture -> embroidery stitch file (DST), with no setting that depends on what the picture shows.

usage: python punch.py <image> <out_dir> [--mm 100] [--no-sew] [--plan object_plan.json]

The judgement and the layers are made by layers.py (things first, one technique per thing; see there), the line work is read
by strokes.py. This file holds what is around them:
  1. vectorize.analyse  : picture -> flat colour map
  2. roles              : the line colour (the darkest colour, if most other colours border it and it is thinner than they are;
                          a picture may have none) is split into standalone pieces, solid dark areas and line work
  3. pieces and plan    : every line-work pixel belongs to the nearest piece of another colour. The pieces are numbered and drawn
                          (piecemap.py) for somebody who can see the picture; what that judge writes (judge_guide.md) is tied
                          to places in the picture (plan_stamp, plan_at), so that it outlives a new numbering
  4. order and route    : inside a stop each object starts next to where the last one ended, a stroke that stops under another
                          before it; a move to the next object is a running-stitch connector hidden under later stitching, a
                          short hop, or (only then) a trim
  5. Ink/Stitch sews the SVG in exactly that order (start/end commands on every object), DST export
  6. scorecard and thread render from the DST, including a check that every connector really got covered
Writes design.svg, design.dst, render.jpg, plan.json (what was decided) and score.json into <out_dir>."""
import argparse, json, math, os, subprocess, sys, time
import numpy as np, cv2
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
from skimage.graph import MCP_Geometric
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from skimage.morphology import skeletonize
import vectorize as V, geom, sweep, fan as FN, rim as RM, thread as TH
from geom import mm
from lettering import sew as SW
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

# ------------------------------------------------------------------ 2. widths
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

# ------------------------------------------------------------------ 2. roles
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
def line_of_two(M, colors, art, size=None):
    """The line colour of a picture in two colours. Each of the two goes round the other somewhere (cream letters on red, the red ground round them), so what lies round what says nothing there. What tells them apart is the line itself:
    a long, narrow stroke of even width. Of each colour the length of its middle line is measured where it is narrow for the size of the picture; the colour with the greater length draws the lines, if that is long enough. Bold outlines
    (an icon) are wider, but then that colour has nothing else: no wide places. Letters or a figure on a coloured ground, a flag, two halves of a thing have no line colour. The strokes of letters are no lines: when the lettering has been read,
    the question is asked once more without it (layers.model). size: of the whole picture, in px, if art is only a part of it"""
    import inkparts as IP
    if size is None: ys, xs = np.nonzero(art); size = max(np.ptp(ys), np.ptp(xs)) + 1
    fine, bold = (R(k) for k in ('line_two_fine_share', 'line_two_bold_share')); st = {}
    for c in colors:
        m = np.pad(M[c], 2); sk = IP.skeletonize(m); w = 2 * cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5)[sk] / size; st[c] = [float((w <= v).sum()) / size for v in (fine, bold)] + [4 * float(edt(M[c])[M[c]].mean()) / size if M[c].any() else 0.0]
        ROLE[c] = dict(narrow_lengths=[round(v, 2) for v in st[c][:2]], thick_mm=round(st[c][2] * size / PPM, 2), line_colour=False)
    a, b = sorted(colors, key=lambda c: -st[c][0]); best = a if st[a][0] >= R('line_two_least_fine') else None
    if best is None:
        a, b = sorted(colors, key=lambda c: -st[c][1])
        if st[a][1] >= R('line_two_least_bold') * max(1.0, st[b][1]) and st[a][2] <= R('line_two_bold_thick_share'): best = a
    if best is not None: ROLE[best]['line_colour'] = True
    return best

def line_colour(M, colors, art):
    """The colour a drawing is outlined and detailed with, if it has one - dark or light. Read thing by thing, not as one ratio
    over the picture:
      - it runs around things: of what lies inside the picture (pieces of the other colours that do not stand free on the
        cloth) at least line_colour_min_outlined_share of the area is pieces whose OUTER edge lies mostly on it
        (ground_edge_share). The holes of a piece are closed first: what lies ON a piece is not its outline;
      - it is thinner on average than the rest (line_colour_max_thickness_ratio): a ground that things lie on and a body
        with markings enclose pieces too, but they are the wide ones.
    Of several the one that outlines the most. A drop shadow touches its letters on one side and encloses none; a ground is
    wide; a picture need not have a line colour at all.
    If none does: a drawing made with several pens has contours in one colour here and in another there, and no colour goes round
    enough by itself. Then it is the one that draws the most lines (inkparts.lines_drawn), if these are many times as long as the
    picture (line_colour_lines_sizes)."""
    ROLE.clear()
    if len(colors) < 2: return None
    if len(colors) == 2: return line_of_two(M, colors, art)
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
    if best: return best[0]
    import inkparts as IP
    wide = {c: IP._opened(M[c], R('thin_satin_below_mm')) for c in colors}; solid = np.logical_or.reduce(list(wide.values())); broad = solid | IP._opened(~art, R('thin_satin_below_mm')); ys, xs = np.nonzero(art); size = max(np.ptp(ys), np.ptp(xs)) + 1
    for c in colors: q = IP.lines_drawn(M[c], broad, solid); ROLE[c]['lines_mm'] = round(float(IP.skeletonize(q).sum()) / PPM, 1) if q.any() else 0.0
    c = max(colors, key=lambda c: ROLE[c]['lines_mm']); return c if ROLE[c]['lines_mm'] * PPM >= R('line_colour_lines_sizes') * size else None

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

# ------------------------------------------------------------------ run drawings
def best_way(net, root=None, last=None, hidden=()):
    """Where the needle comes into a run drawing and where it leaves it, if it is free to choose (root, last: None): the thread is cut there anyway. Every line is to lie as thick as it is drawn (net['drawn']). The way from the one place to the
    other is sewn once or three times, all the rest out and back (net_tour), n threads along one line lie run_lies_mm thick; and where the thread is cut it is locked, run_lock_mm of two more threads - a knot that makes a club of a thin tip ("put the
    tie-off a couple of stitches inside, not on a tip"). So a line that runs out in a hairline is mostly begun and left at its thick end, or at a crossing, and goes out to its tip and back; a hairline by itself is sewn once from end to end.
    hidden: the nodes that are sewn over later, where a knot does not show. -> root, last"""
    E = net['edges']; W = net.get('drawn'); T = net.get('threads'); n = len(net['nodes'])
    if not W or not T or len(W) != len(E) or len(T) != len(E) or n < 2 or n > 400: return root, last
    lies = R('run_lies_mm'); wide = net.get('wide') or [0.0] * len(E); L = [arc(np.asarray(p, float)) for _, _, p in E]; adj = {}; thick = lambda m: lies[min(m, len(lies)) - 1]; big = [w >= R('run_max_width_mm') for w in wide]
    on = [(5 if b else 3) if t or b else 1 for t, b in zip(T, big)]; off = [4 if t == 2 or b else 2 for t, b in zip(T, big)]; miss = lambda k, m: abs(thick(m) - W[k]) if W[k] > 0 else 0.0
    for k, (a, b, _) in enumerate(E): adj.setdefault(a, []).append((k, b)); adj.setdefault(b, []).append((k, a))
    if len(E) == n and all(len(v) == 2 for v in adj.values()): return root, last      # (a closed line: once round, wherever it begins)
    gain = [(miss(k, on[k]) - miss(k, off[k])) * L[k] for k in range(len(E))]                       # (what it costs to have this line on the way)
    def knot(v, m, k=None):                                         # m knots at the node v; k: the line the way takes there. At a crossing they lie along the thickest line that is met there. (Worst at a thin tip, better at a thick end than in the middle of a line, best where lines meet)
        if v in hidden: return 0.0
        k = k if k is not None else max((q for q, _ in adj[v]), key=lambda q: W[q]); had = on[k] if m == 1 else off[k]; worse = (R('run_lock_tip') if T[k] == 0 else 1.0) if len(adj[v]) == 1 else 1.5 if len(adj[v]) == 2 else 0.7; return worse * (max(thick(had + 2 * m) - W[k], 0.0) - miss(k, had)) * min(R('run_lock_mm') * PPM, L[k]) if W[k] > 0 else 0.0
    best = None
    for r in ([root] if root is not None else sorted(adj)):
        cost, by, queue = {r: 0.0}, {r: None}, [r]                  # (the shortest way, as net_tour finds it)
        for v in queue:
            for k, o in adj.get(v, []):
                if o not in cost: cost[o] = cost[v] + gain[k]; by[o] = (k, by[v][1] if by[v] else k); queue.append(o)      # (the line it comes by, the one it left the root by)
        for v in ([last] if last is not None else cost):
            if v not in cost: continue
            c = cost[v] + ((knot(r, 2) if root is None and last is None else knot(r, 1) if root is None or last is None else 0.0) if v == r else (knot(r, 1, by[v][1]) if root is None else 0.0) + (knot(v, 1, by[v][0]) if last is None else 0.0))
            if best is None or c < best[0] - 1e-6: best = (c, r, v)
    return (best[1], best[2]) if best else (root, last)

def net_tour(net, root, last):
    """One-stroke drawing from node `root` to node `last`: side branches are walked out and back, the way from root to last is sewn once, so the needle ends where the next object begins. How many threads a line gets goes by how thick it is
    drawn, line by line (net['threads'], strokes.as_drawn; without a picture to measure it in all of a drawing goes by net['mm'], strokes.weigh): a hairline (run_fine_below_mm) one, its side branches two; a thin line (run_bold_from_mm) the
    bean stitch, which is three, its side branches two; a bold one three and four. A line of it that is drawn as wide as a satin (run_max_width_mm; it is a run line because the drawing it belongs to is one) gets five or six."""
    adj = {}; W = net.get('wide') or [0.0] * len(net['edges']); heavy = lambda k: W[k] >= R('run_max_width_mm'); mm_ = net.get('mm'); mm_ = R('run_bold_from_mm') if mm_ is None else mm_; T = net.get('threads'); T = T if T and len(T) == len(net['edges']) else [0 if mm_ < R('run_fine_below_mm') else 2 if mm_ >= R('run_bold_from_mm') else 1] * len(net['edges'])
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
            k, o, p = nxt[0]; used.add(k); seq.append((p, T[k] > 0 or heavy(k))); n = o
        return seq + ([(p, False) for p, _ in seq] * 2 if sum(heavy(k) for k in used) * 2 > len(used) else [])
    seq, seen_e, seen_n = [], set(), {root}
    def visit(n):
        for k, other, pts in adj.get(n, []):
            if k in seen_e or k in on_way: continue
            seen_e.add(k); seq.append((pts, heavy(k)))
            if other not in seen_n: seen_n.add(other); visit(other)
            seq.append((pts[::-1], T[k] == 2 or heavy(k)))
    n = root
    for _, k, pts, other in way: visit(n); seq += [(pts, T[k] > 0 or heavy(k))] + ([(pts[::-1], False), (pts, False)] if heavy(k) else []); seen_n.add(other); n = other
    visit(n); return seq

# ------------------------------------------------------------------ 4. order and route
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

def lies_under(x, o):
    """How far along the edge of o the satin x runs in under it (mm): what would be seen of its end if it lay on top instead"""
    if x['kind'] != 'satin' or o['kind'] != 'satin': return 1e3
    a, b = x['sl'], o['sl']; y0, y1, x0, x1 = max(a[0].start, b[0].start), min(a[0].stop, b[0].stop), max(a[1].start, b[1].start), min(a[1].stop, b[1].stop)
    if y1 <= y0 or x1 <= x0: return 0.0
    q = x['m'][y0 - a[0].start:y1 - a[0].start, x0 - a[1].start:x1 - a[1].start] & o['m'][y0 - b[0].start:y1 - b[0].start, x0 - b[1].start:x1 - b[1].start]; return float(q.sum()) / PPM ** 2 / max(o['width'] / 2, 0.1)

def kept_waits(group, node, done_ids):
    """Who is sewn before whom. Every object names what has to lie under it (dep_objs), but these wishes can run in a circle: a long outline ends under the line of the neck, which ends under a fold, which ends
    under the outline. Then one of them cannot be kept. It is the one that costs least: whose end, lying on top, is seen on the shortest stretch of the other's edge (measured in trade files: one end in ten
    comes after the line it stops at). node: {id: which unit it is sewn with} - a word, or a satin with the run lines to its tips, is sewn in one go.
    -> {id: [what it waits for]}, [(x, o)]: x should lie under o and is sewn after it"""
    ids = {id(o): o for o in group}; edges = [(lies_under(x, o), i, j) for i, o in enumerate(group) for j, x in enumerate(group) if any(y is x for y in o.get('dep_objs', ())) and id(x) not in done_ids and node[id(x)] != node[id(o)]]
    after = {}; keep = {k: [] for k in ids}; lost = []
    def leads(a, b):                                                # is b sewn after a, by what is kept so far?
        seen, todo = {a}, [a]
        while todo:
            v = todo.pop()
            if v == b: return True
            for u in after.get(v, ()):
                if u not in seen: seen.add(u); todo.append(u)
        return False
    for _, i, j in sorted(edges, key=lambda e: -e[0]):              # the dearest first; one that would close a circle is given up
        o, x = group[i], group[j]
        if leads(node[id(o)], node[id(x)]): lost.append((x, o)); continue
        after.setdefault(node[id(x)], set()).add(node[id(o)]); keep[id(o)].append(x)
    return keep, lost

def end_over(x, o, H, W):
    """x should have gone in under o and is sewn after it (kept_waits): its end would stand on o as far as the middle of it. It ends just over the near edge of o instead (end_on_top_lap_mm), its last stitches along
    that edge. What lies deeper is o's own ground: it is covered by o, or nothing is changed. -> changed?"""
    if x['kind'] != 'satin' or o['kind'] != 'satin' or x.get('dot') or x.get('ring'): return False
    lap = R('end_on_top_lap_mm') * PPM; hull = np.vstack([o['L'], o['R'][::-1]]).astype(np.float32); inn = lambda q: cv2.pointPolygonTest(hull, (float(q[0]), float(q[1])), False) >= 0
    L, Rr = np.asarray(x['L'], float), np.asarray(x['R'], float); did = False
    for e in (0, 1):
        A, B = (L[::-1], Rr[::-1]) if e == 0 else (L, Rr); n = len(A)      # (the end is the last sample)
        if not (inn(A[-1]) or inn(B[-1]) or inn((A[-1] + B[-1]) / 2)): continue
        s = np.concatenate([[0], np.cumsum(np.maximum(np.hypot(*np.diff(A, axis=0).T), np.hypot(*np.diff(B, axis=0).T)))]); at = np.unique(np.concatenate([s, np.arange(max(s[-1] - 4 * (x['width'] + o['width']) * PPM, 0), s[-1], 2.0)]))
        fa, fb = (np.stack([np.interp(at, s, v[:, 0]), np.interp(at, s, v[:, 1])], 1) for v in (A, B)); hit = np.array([inn(a) or inn(b) or inn((a + b) / 2) for a, b in zip(fa, fb)]); k = len(hit)
        while k > 0 and hit[k - 1]: k -= 1
        if k < 2: continue                                          # nearly all of it lies on o
        c = (fa[k - 1] + fb[k - 1]) / 2; near = min((geom.resample(np.asarray(v, float), 1.0) for v in (o['L'], o['R'])), key=lambda v: float(np.hypot(*(v - c).T).min())); tree = cKDTree(near)
        def back(q):
            d, j = tree.query(q); deep = inn(q) and d > lap
            return (near[j] + (q - near[j]) / d * lap if deep else q), deep
        ga, gb = fa.copy(), fb.copy(); m = len(ga)
        for i in range(k, len(ga)):
            (ga[i], u), (gb[i], v) = back(fa[i]), back(fb[i])
            if u and v: m = i + 1; break                            # both edges have come to that line: the last stitch
        idx = [i for i in SW.thin(ga[:m], gb[:m], 0.8 * PPM, 0.035 * PPM) if i >= k - 1]; j0 = int(np.searchsorted(s, at[k - 1] - 1e-6)); ga, gb = np.vstack([A[:j0], ga[idx]]), np.vstack([B[:j0], gb[idx]])      # (the nodes before it stay as they are)
        if len(ga) < 2: continue
        L, Rr = (ga[::-1], gb[::-1]) if e == 0 else (ga, gb); did = True
    C = (L + Rr) / 2
    if not did or arc(C) < R('min_stroke_len_mm') * PPM: return False
    y = dict(x, L=L, R=Rr, c=C, poly=np.vstack([L, Rr[::-1]]).round().astype(np.int32), length=arc(C) / PPM); finish(y, H, W); full = np.zeros((H, W), np.uint8); mine = full.copy()
    mine[y['sl']] = y['m']; mine = cv2.dilate(mine, np.ones((3, 3), np.uint8)); full[x['sl']] = x['m']; full[mine > 0] = 0      # (a pixel along the rails is rounding, not a cut)
    for v in [o] + [w for w in x.get('above', ()) if w is not o]: full[v['sl']][v['m']] = 0
    if float(full.sum()) / PPM ** 2 > R('hole_min_mm2') / 3: return False
    if x.get('rungs'): t = cKDTree(np.vstack([geom.resample(L, 1.0), geom.resample(Rr, 1.0)])); y['rungs'] = [r for r in x['rungs'] if max(t.query(np.asarray(r, float))[0]) < 2.0]
    x.update({f: y[f] for f in ('L', 'R', 'c', 'poly', 'length', 'sl', 'm', 'bpts') + (('rungs',) if x.get('rungs') else ())}); x.pop('tree', None); return True

def order_group(group, pos, done_ids, lost=None):
    """Nearest neighbour from `pos`. An object waits for the objects it depends on if they are in the same group (kept_waits; what cannot be kept goes to the list `lost`), and an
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
    node = {id(o): ('word', in_word[id(o)]) if id(o) in in_word else id(owner.get(id(o), o)) for o in group}; keep, gone = kept_waits(group, node, done_ids)
    if lost is not None: lost += gone
    def waits(o, tips=True): return any(id(x) not in done_ids for x in keep[id(o)]) or (tips and any(id(x) in ids and id(x) not in done_ids and x.get('tip') for x in o.get('dep_objs', ())))
    while not done.all():
        d = cur['tree'].query(allp)[0] if cur is not None else np.hypot(*(allp - pos).T)
        dm = np.minimum.reduceat(d, starts); dm[done] = np.inf
        held = np.array([not done[i] and (waits(o) or (id(o) in owner and waits(owner[id(o)], False))) for i, o in enumerate(group)])
        for w, v in words.items():                                  # a word waits for what any of its strokes lies on, and is begun at an end
            if done[v[0]]: continue
            h = any(id(x) not in done_ids for i in v for x in keep[id(group[i])]); held[v] = h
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

def column_way(o):
    """The middle line of a satin column and how far along it (px) every point of it lies; None for what is no column with two ends (a fill, run lines, a ring)"""
    if o['kind'] != 'satin' or o.get('ring'): return None
    if '_way' not in o: C = geom.resample((np.asarray(o['L'], float) + np.asarray(o['R'], float)) / 2, 3.0); o['_way'] = (cKDTree(C), np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]))
    return o['_way']

def detour(o, pts, leaves):
    """What it costs (px of thread) to leave the satin o at each of these points, or to come in there. A column is sewn from one end to the other: the thread comes in at one end and leaves at the other. Left in the middle it has a
    joint there, and the thread shows where it goes out across it (column_joint_mm is what that is worth); come in at in the middle it only runs back to the end first, unseen under the column."""
    w = column_way(o)
    if w is None: return np.zeros(len(pts))
    s = w[1][w[0].query(pts)[1]]; ln = float(w[1][-1]); edge = np.minimum(s, ln - s)
    if not leaves: return 0.3 * edge
    e = 0.0 if o.get('entry') is None else float(w[1][w[0].query(np.asarray(o['entry'], float))[1]]); way = np.minimum(e + (ln - s), (ln - e) + s) if o.get('entry') is not None else edge
    return 0.3 * way + np.where(edge > max(1.5 * PPM, o['width'] * PPM / 2), R('column_joint_mm') * PPM, 0.0)

def quiet_hop(ac, bc, i, lastidx, tc, most):
    """Two things near each other, their edge points ac and bc: where does the thread go across from the one to the other so that least of it shows? Between the two uprights of an N that is where the
    diagonal lies between them, not where they are nearest. -> (points on ac, points on bc, mm on another thread, mm on bare cloth, px), the best first; None if they are farther apart than most"""
    H, W = lastidx.shape; d, j = cKDTree(bc).query(ac); e, k = cKDTree(ac).query(bc); a = np.vstack([ac[d <= most], ac[k[e <= most]]]); b = np.vstack([bc[j[d <= most]], bc[e <= most]])
    if not len(a): return None
    n = 25; q = (a[:, None] + (b - a)[:, None] * np.linspace(0, 1, n)[None, :, None]).round().astype(int); u = lastidx[q[..., 1].clip(0, H - 1), q[..., 0].clip(0, W - 1)]; ln = np.hypot(*(b - a).T)
    vis = ((u < i) & (u >= 0) & (np.where(u >= 0, tc[u], -1) != tc[i])).mean(1) * ln / PPM; cloth = (u < 0).mean(1) * ln / PPM; o = int(np.argmin(20 * (vis + cloth) + ln / PPM)); return a[o], b[o], float(vis[o]), float(cloth[o]), float(ln[o])

def along_rows(ac, bc, i, lastidx, tc, rows, most):
    """A straight run from object i to the next that shows nowhere although it is not covered later: it lies on a tatami of its own thread and goes the way its rows go, so it looks like one more row. That is what the
    machine files do: of 719 open ways on the own thread in 171 designs 703 lie on a fill, and 88 % of these follow its rows (within 15 degrees); on satin, where a thread across the sheen is seen at once, lie 16.
    rows: direction of the rows of each object (nan: no tatami). -> (point on ac, point on bc, mm that lie open) or None"""
    H, W = lastidx.shape; lim = R('travel_own_turn_deg'); a, b = ac[::max(1, len(ac) // 120)], bc[::max(1, len(bc) // 120)]; v = b[None] - a[:, None]; ln = np.hypot(v[..., 0], v[..., 1]); k, l = np.nonzero((ln <= most) & (ln > 1))
    if not len(k): return None
    def look(p, q, n):
        t = (p[:, None] + (q - p)[:, None] * np.linspace(0, 1, n)[None, :, None]).round().astype(int); u = lastidx[t[..., 1].clip(0, H - 1), t[..., 0].clip(0, W - 1)]; w = np.degrees(np.arctan2(p[:, 1] - q[:, 1], q[:, 0] - p[:, 0]))[:, None]
        with np.errstate(invalid='ignore'): on = (u >= 0) & (u <= i) & (tc[u] == tc[i]) & (np.abs((w - rows[u] + 90) % 180 - 90) <= lim)
        return on, ~on & (u <= i)
    on, bad = look(a[k], b[l], 50); m = ln[k, l]; wrong, mine = bad.mean(1) * m, on.mean(1) * m; o = np.lexsort((m, (wrong * 10).round()))[:40]
    for j in o:
        on, bad = look(a[k[j]][None], b[l[j]][None], int(m[j]) + 2)
        if bad.sum() <= R('travel_open_max_mm') * PPM: return a[k[j]], b[l[j]], float(on.sum()) / PPM
    return None

def connect(seq, lastidx, deny=(), tcol=None):
    """For each pair of consecutive objects in one stop: where the first ends, where the next starts, and how the thread gets there.
    touch: they meet.  travel: a run hidden under stitching that comes later (kept inside it; no more than travel_open_max_mm of it may lie open on the cloth or on another colour), one back along a run line of its own thread
    that is sewn already (one more thread on three; travel_line_max_mm at most: a line is followed back, it is not cut), or one along the rows of a tatami of its own thread, where nobody sees it (along_rows; travel_own_max_mm at most).  hop: a straight move no longer
    than the no-trim distance of which no more than visible_hop_max_mm crosses stitching of another thread that nothing sewn
    later covers, and no more than cloth_hop_max_mm lies open on bare cloth.  trim: everything else; a short move that would
    show is trimmed too."""
    H, W = lastidx.shape; m0, m1 = R('travel_min_margin_mm') * PPM, R('travel_margin_mm') * PPM; hop = R('no_trim_gap_mm') * PPM
    longest = R('seconds_per_trim') * R('machine_spm') / 60 * R('run_stitch_mm') * PPM       # beyond this a trim is quicker than the travel
    stats = dict(touch=0, travel=0, hop=0, trim=0, travel_mm=0.0); conns = []; ids = []; tc = None if tcol is None else np.asarray(tcol)
    rows = np.array([float(o['angle']) if o['kind'] == 'fill' and not o.get('fan') else np.nan for o in seq])
    cuts = {}; line = np.full((H, W), -1, np.int32)                             # the run lines sewn so far (three threads and more): which object
    def ends_of(o, i):                                               # where the thread may leave: a tatami at an end of its rows, so that it is laid in one sweep and no two halves of it meet in the open
        if o['kind'] != 'fill': return o['bpts']
        if o.get('fan'): return FN.ends(o['fan'])
        s_ = sweep.seam(o, lastidx[o['sl']] <= i); return o['bpts'][s_ <= s_.min() + R('fill_halves_meet_mm')]
    for i in range(len(seq) - 1):
        A, B = seq[i], seq[i + 1]
        if A['kind'] == 'net':
            for k, (_, _, q) in enumerate(A['edges']):
                if (A.get('threads') or [1] * len(A['edges']))[k]: cv2.polylines(line, [np.asarray(q, float).round().astype(np.int32).reshape(-1, 1, 2)], False, i, 3)
        if A['stop'] != B['stop']: continue
        ac, bc = ends_of(A, i), B['bpts']
        d, j = cKDTree(ac).query(bc); jb = int(np.argmin(d)); pb, pa, g = bc[jb], ac[j[jb]], float(d[jb]); how, path = 'trim', None
        if g <= R('touch_gap_mm') * PPM:
            how = 'touch'; t = np.flatnonzero(d <= R('touch_gap_mm') * PPM)
            if len(t) > 1 and (column_way(A) or column_way(B)): k = t[int(np.argmin(detour(A, ac[j[t]], True) + detour(B, bc[t], False)))]; pb, pa = bc[k], ac[j[k]]      # they meet along a stretch: where the one ends and the other begins
        elif g <= longest and i not in deny:
            pad = int(min(g, 400) + 60); x0, y0 = int(max(min(pa[0], pb[0]) - pad, 0)), int(max(min(pa[1], pb[1]) - pad, 0)); x1, y1 = int(min(max(pa[0], pb[0]) + pad, W)), int(min(max(pa[1], pb[1]) + pad, H))
            li = lastidx[y0:y1, x0:x1]; depth = cv2.distanceTransform((li > i).astype(np.uint8), cv2.DIST_L2, 3); cost = np.where(depth >= m0, 1 + 3 * np.clip(1 - depth / m1, 0, 1), 200.0)
            ln_ = line[y0:y1, x0:x1]; mine = np.zeros(li.shape, bool) if tc is None else (ln_ >= 0) & (tc[ln_] == tc[i]) & (li <= ln_) & (depth < m0); cost[mine] = 2.0
            def cells(pts, ref):
                q = pts[np.hypot(*(pts - ref).T) <= g + pad].round().astype(int); q = q[(q[:, 0] >= x0) & (q[:, 0] < x1) & (q[:, 1] >= y0) & (q[:, 1] < y1)]
                return [(int(y - y0), int(x - x0)) for x, y in q]
            st, en = cells(ac, pb), cells(bc, pa)
            if st and en:
                mcp = MCP_Geometric(cost, fully_connected=True); cum, _ = mcp.find_costs(st, en, find_all_ends=False)
                e = min(en, key=lambda t: cum[t])
                if np.isfinite(cum[e]):
                    tb = np.array(mcp.traceback(e)); path = tb[:, ::-1].astype(float) + np.array([x0, y0]); L = arc(path)
                    step = np.hypot(*np.diff(path, axis=0).T) if len(path) > 1 else np.zeros(0); open_ = (depth[tb[:, 0], tb[:, 1]] < m0) & ~mine[tb[:, 0], tb[:, 1]]; back = float(step[mine[tb[1:, 0], tb[1:, 1]]].sum())
                    bare = float(step[open_[1:] & open_[:-1]].sum()) + float(step[open_[1:] ^ open_[:-1]].sum()) / 2      # length not under later stitching
                    if tcol is not None and len(path) > 1:           # and what of that lies on the cloth or on another colour: a run that is meant to be hidden must not come into the open
                        j = lastidx[y0:y1, x0:x1][tb[:, 0], tb[:, 1]]; open_ = ((j < 0) | ((j < i) & (np.array([tcol[v] if v >= 0 else -1 for v in j]) != tcol[i]))) & ~mine[tb[:, 0], tb[:, 1]]; shows = float((step * (open_[1:].astype(float) + open_[:-1]) / 2).sum())
                    else: shows = 0.0
                    if bare <= hop and L <= longest and back <= R('travel_line_max_mm') * PPM and (L <= hop or shows <= R('travel_open_max_mm') * PPM):
                        how = 'hop' if L <= hop else 'travel'; pa, pb = path[0], path[-1]
                        if how == 'travel' and back: stats['travel_on_line_mm'] = round(stats.get('travel_on_line_mm', 0.0) + back / PPM, 1); stats['travel_on_line'] = stats.get('travel_on_line', 0) + 1
            if how == 'trim' and tcol is not None:
                q = along_rows(ac, bc, i, lastidx, tc, rows, min(R('travel_own_max_mm') * PPM, longest))
                if q is not None: how, pa, pb, path = 'travel', q[0], q[1], np.array([q[0], q[1]], float); stats['travel_on_own_mm'] = round(stats.get('travel_on_own_mm', 0.0) + q[2], 1)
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
        if how == 'trim' and g > hop:                               # the thread is cut: each column goes to its own end, and the next one begins at one
            for o, q, leaves in ((A, pb, True), (B, pa, False)):
                w = column_way(o)
                if w is None: continue
                C = w[0].data; e = C[[0, -1]]; c = detour(o, e, leaves) + 0.1 * np.hypot(*(e - q).T); q = e[int(np.argmin(c))].copy()
                if leaves: pa = q
                else: pb = q
        if how == 'trim': A['trim_after'] = True                    # always said: Ink/Stitch never cuts by itself. A long move without it is written as a bare jump, and the thread stays lying across the work
        A['exit'], B['entry'] = pa, pb; stats[how] += 1
        if how == 'trim': cuts[i] = [A['stop'], A['kind'], B['kind'], round(g / PPM, 1), [round(float(v) / PPM, 1) for v in pa], [round(float(v) / PPM, 1) for v in pb]]; stats.setdefault('trims_at', []).append(cuts[i])
        if A['kind'] == 'net': A['last'] = int(np.argmin(np.hypot(*(A['nodes'] - pa).T))); A['exit'] = pa = A['nodes'][A['last']]
        if B['kind'] == 'net': B['root'] = int(np.argmin(np.hypot(*(B['nodes'] - pb).T))); B['entry'] = B['nodes'][B['root']]
        if how == 'travel':
            path = cv2.approxPolyDP(path.astype(np.float32)[:, None, :], 1.2, False)[:, 0, :].astype(float); path[0], path[-1] = A['exit'], B['entry']
            A['travel'] = path; conns.append(path); ids.append(i); stats['travel_mm'] += arc(path) / PPM
    cut_ = lambda i: i < 0 or i >= len(seq) - 1 or seq[i]['stop'] != seq[i + 1]['stop'] or i in cuts      # (is the thread cut between i and i + 1?)
    for i, o in enumerate(seq):
        if o['kind'] != 'net' or not (cut_(i - 1) or cut_(i)): continue
        over_ = [k for k, (x, y) in enumerate(np.asarray(o['nodes'], float)) if lastidx[int(np.clip(round(y), 0, H - 1)), int(np.clip(round(x), 0, W - 1))] > i]
        r, l = best_way(o, None if cut_(i - 1) else o.get('root'), None if cut_(i) else o.get('last'), over_)
        if cut_(i - 1) and r is not None:
            o['root'] = r
            if i and seq[i - 1]['stop'] == o['stop']: o['entry'] = o['nodes'][r]; cuts[i - 1][5] = [round(float(v) / PPM, 1) for v in o['entry']]
        if cut_(i) and l is not None:
            o['last'] = l
            if i < len(seq) - 1 and seq[i + 1]['stop'] == o['stop']: o['exit'] = o['nodes'][l]; cuts[i][4] = [round(float(v) / PPM, 1) for v in o['exit']]
    for i, o in enumerate(seq):
        if o['kind'] == 'fill' and o.get('exit') is None: q = ends_of(o, i); o['exit'] = q[0 if o.get('entry') is None else int(np.argmax(np.hypot(*(q - o['entry']).T)))].copy()      # the last of its thread: Ink/Stitch would end it where it began
    stats['travel_mm'] = round(stats['travel_mm'], 1); stats['connector_ids'] = ids; stats['connector_threads'] = [] if tcol is None else [int(tcol[i]) for i in ids]
    return stats, conns

def aim(seq):
    """Every column is sewn from where the thread comes in to where it leaves. Ink/Stitch sews a column in the direction of its rails: from the place where the thread comes in it first runs back along the
    middle to the first rung, and what lies beyond the place where the thread is to leave it reaches by another run along the middle, sews that part towards it and has a joint there. Against the way of the
    thread both runs go along all of the column (it was so for 41 percent of the columns of 13 designs: 25 m of running under 27 m of columns, 14 m with the rails turned round).
    And where a column passes the same place twice (the rim of a wing that comes back to its own beginning) it is not to be left: Ink/Stitch parts underlay and satin each at the point nearest to it, the one
    here and the other there, and the underlay of one stretch comes to lie on its finished satin. It is left at its end instead, or beside that place, if one of them is no farther than a move without a trim.
    And a column that is left at its end is left from its second rail (Ink/Stitch sews first rail, second rail, first ..., and goes to no other point there): the rail at whose end the thread is to leave is the
    second one. On the other one the thread would lie across the whole end of the column, and a short move would become a long one.
    -> dict(turned, exit_moved, sides_changed: how many)"""
    n = dict(turned=0, exit_moved=0, sides_changed=0); reach = R('no_trim_gap_mm') * PPM
    for o in seq:
        if o['kind'] != 'satin' or (o.get('entry') is None and o.get('exit') is None): continue
        L, Rr = np.asarray(o['L'], float), np.asarray(o['R'], float); k = np.maximum(np.ceil(np.maximum(np.hypot(*np.diff(L, axis=0).T), np.hypot(*np.diff(Rr, axis=0).T)) / 3).astype(int), 1); at = np.concatenate([np.arange(v) / v + i for i, v in enumerate(k)] + [[len(L) - 1.0]])
        a, b = (np.stack([np.interp(at, np.arange(len(L)), v[:, j]) for j in (0, 1)], 1) for v in (L, Rr)); C, h = (a + b) / 2, np.hypot(*(a - b).T) / 2; s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]); ln = float(s[-1])
        def places(p):                                               # where along the column this point lies: one place for every time the column passes it
            d = np.hypot(*(C - np.asarray(p, float)).T); g = np.maximum(d - h, 3); q = np.flatnonzero(g <= g.min() + 2 * PPM)      # (its underlay does not come as near to its edge as its satin: a stretch 2 mm farther away can be the nearer one for it)
            return [float(s[g[d[g].argmin()]]) for g in np.split(q, np.flatnonzero(np.diff(s[q]) > np.maximum(2 * h[q[1:]], 10)) + 1)]
        ein = places(o['entry']) if o.get('entry') is not None else None; aus = places(o['exit']) if o.get('exit') is not None else None
        if aus is not None and len(aus) > 1:                         # it passes there twice
            p = np.asarray(o['exit'], float); best = []
            for q, x in ((C[-1], ln), (C[0], 0.0)):
                if np.hypot(*(q - p)) <= reach: best.append((min((e if x else ln - e) for e in ein or [0.0]) + float(np.hypot(*(q - p))), q, x))
            if not best:
                j = [i for i in np.flatnonzero(np.hypot(*(C - p).T) <= reach) if len(places(C[i])) == 1]
                if j: i = min(j, key=lambda i: np.hypot(*(C[i] - p))); best.append((0.0, C[i], float(s[i])))
            if best: _, q, x = min(best, key=lambda v: v[0]); o['exit'], aus = q.copy(), [x]; n['exit_moved'] += 1
        way = lambda back: min((ln - e if back else e) for e in ein or [ln if back else 0.0]) + min((x if back else ln - x) for x in aus or [0.0 if back else ln])
        if way(True) < way(False) - 1: o['L'], o['R'] = L[::-1].copy(), Rr[::-1].copy(); n['turned'] += 1
        if o.get('exit') is not None and np.hypot(*(np.asarray(o['L'][-1], float) - o['exit'])) < np.hypot(*(np.asarray(o['R'][-1], float) - o['exit'])) - 1: o['L'], o['R'] = o['R'], o['L']; n['sides_changed'] += 1
    return n

# ------------------------------------------------------------------ SVG pieces
def pull_of(o):
    """How much wider than drawn a column is sewn on each side (mm), because the thread pulls the cloth together: by its width, for lettering as its word is sewn; a thin line as wide as a satin has to be to come out"""
    w = o['width']; sw = o.get('sew') or {}
    if 'pull' in sw: return sw['pull']
    return round(max(R('satin_pull_comp_thin_mm') if w < R('thin_satin_below_mm') else R('satin_pull_comp_wide_mm') if w >= R('wide_satin_from_mm') else R('satin_pull_comp_mm'), (R('satin_least_sewn_mm') - w) / 2), 3)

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
    def rim(self, o, color):
        """The run under the edge of a tatami where that stays visible (rim.py): from where the thread comes in round the edge and back there"""
        p = RM.way(o['rim'], o, o.get('entry')) if o.get('rim') else None
        if p is None: return
        if o.get('entry') is None: o['entry'] = p[-1].copy()
        self.out.append(f'<path id="{self.nid("under")}" d="M {" L ".join(P(x, y) for x, y in p)}" style="fill:none;stroke:{color};stroke-width:0.2" inkstitch:stroke_method="running_stitch" inkstitch:running_stitch_length_mm="{R("fill_edge_run_stitch_mm")}" inkstitch:running_stitch_tolerance_mm="{R("run_tolerance_mm")}"/>')
    def fan(self, o, color):
        """Rows that run out from one place (fan.py): an open fill of Ink/Stitch across them as underlay, then their stitches, one by one as they were laid. Such stitches Ink/Stitch does not lock by itself: said where the thread is cut"""
        self.rim(o, color); p = FN.path(o['fan'], o.get('exit'))
        if o['underlay']:
            i = self.nid('under')
            self.out.append(f'<path id="{i}" d="{o["d"]}" style="fill:{color};fill-rule:evenodd;stroke:none" inkstitch:angle="{(o["angle"] + 90) % 180:.1f}" inkstitch:max_stitch_length_mm="{R("fill_max_stitch_mm")}" inkstitch:row_spacing_mm="{R("fill_underlay_spacing_mm")}" '
                            f'inkstitch:expand_mm="-{o.get("inset", R("fill_underlay_inset_mm"))}" inkstitch:fill_underlay="false" inkstitch:min_stitch_length_mm="{R("fill_min_stitch_mm")}"/>'); self.cmds(i, dict(entry=o.get('entry'), exit=p[0]))
        lock = ' inkstitch:force_lock_stitches="true"' if o['fan'].get('ties') or not o['underlay'] else ''
        self.out.append(f'<path id="{self.nid("fan")}" d="M {" L ".join(P(x, y) for x, y in p)}" style="fill:none;stroke:{color};stroke-width:0.2" inkstitch:stroke_method="manual_stitch" inkstitch:min_stitch_length_mm="{R("fill_min_stitch_mm")}"{lock}/>')
    def fill(self, o, color):
        if o.get('fan'): return self.fan(o, color)
        self.rim(o, color); i = self.nid('fill')
        self.out.append(f'<path id="{i}" d="{o["d"]}" style="fill:{color};fill-rule:evenodd;stroke:none" inkstitch:angle="{o["angle"]:.1f}" '
                        f'inkstitch:max_stitch_length_mm="{R("fill_max_stitch_mm")}" inkstitch:row_spacing_mm="{R("fill_row_spacing_mm")}" inkstitch:expand_mm="{R("fill_expand_mm")}" '
                        f'inkstitch:fill_underlay="{"true" if o["underlay"] else "false"}" inkstitch:fill_underlay_inset_mm="{o.get("inset", R("fill_underlay_inset_mm"))}" '
                        f'inkstitch:fill_underlay_row_spacing_mm="{R("fill_underlay_spacing_mm")}" inkstitch:min_stitch_length_mm="{R("fill_min_stitch_mm")}"/>'); self.cmds(i, o)
    def satin(self, o, color):
        if o.get('spot'):
            self.out.append(f'<path id="{self.nid("spot")}" d="M {" L ".join(P(x, y) for x, y in spot_path(o))}" style="fill:none;stroke:{color};stroke-width:0.2" inkstitch:stroke_method="manual_stitch" inkstitch:min_stitch_length_mm="0.1"/>'); return
        w = o['width']; i = self.nid('satin'); sw = o.get('sew') or {}      # (sew: how the word is sewn that this column belongs to)
        if w < R('underlay_none_below_mm' if not o.get('bedded') else 'underlay_center_below_mm'): ul = ''
        elif o.get('bedded'): ul = 'inkstitch:center_walk_underlay="true"' if w < R('underlay_contour_from_mm') or sw.get('under') == 'center' else f'inkstitch:contour_underlay="true" inkstitch:contour_underlay_inset_mm="{R("underlay_contour_inset_mm")}"'      # (it lies on a tatami, which holds the cloth already: no zigzag under it)
        elif w < R('underlay_center_below_mm') or sw.get('under') == 'center': ul = 'inkstitch:center_walk_underlay="true"'
        elif w < R('underlay_contour_from_mm'): ul = 'inkstitch:zigzag_underlay="true"'
        else: ul = f'inkstitch:contour_underlay="true" inkstitch:contour_underlay_inset_mm="{R("underlay_contour_inset_mm")}" inkstitch:zigzag_underlay="true" inkstitch:zigzag_underlay_max_stitch_length_mm="{R("satin_max_stitch_mm")}"'
        pc = pull_of(o)
        L, Rr = np.asarray(o['L'], float), np.asarray(o['R'], float)
        if len(L) == len(Rr) and (o.get('give') is not None or (o.get('thins') and len(L) >= 3)):      # every point of its edges has its own compensation
            v = L - Rr; wd = np.hypot(*v.T) / PPM; u = v / np.maximum(np.hypot(*v.T), 1e-6)[:, None]; g = [np.full(len(L), float(pc))] * 2
            if o.get('give') is not None: pts, by = o['give']; g = [by[cKDTree(pts).query(q)[1]] for q in (L, Rr)]      # (a stroke gives way to the opening beside it, layers.give_way)
            c = (L + Rr) / 2; s_ = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))]) / PPM
            for q in o.get('thins') or ():                            # it goes over into a run line there: sewn as narrow at that end as a satin ends in a point (measured in 2,037 ends of trade files: 0.7 mm), full again after 2 mm
                e = min((0, -1), key=lambda k: float(np.hypot(*(c[k] - q))))
                if np.hypot(*(c[e] - q)) > mm(1.5): continue
                most = pc + (min((R('letter_stroke_least_mm') - wd[e]) / 2, pc) - pc) * np.clip(1 - np.abs(s_ - s_[e]) / 2.0, 0, 1); g = [np.minimum(k, most) for k in g]
            L, Rr = L + (g[0] * PPM)[:, None] * u, Rr - (g[1] * PPM)[:, None] * u; pc = 0
        d = 'M ' + ' L '.join(P(x, y) for x, y in L) + ' M ' + ' L '.join(P(x, y) for x, y in Rr)
        d += ''.join(f' M {P(*a)} L {P(*b)}' for a, b in o.get('rungs') or ())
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
        ln = R('run_line_stitch_mm')
        for pts, bean in net_tour(o, root, last): self.run(pts, color, ln, R('run_bean_repeats') if bean else 0)

# ------------------------------------------------------------------ 3. the judge's plan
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

def plan_at(op, pc, n0, dark=None, changed=False):
    """A stamped plan (plan_stamp) with its piece numbers read again at its anchors, in this reading of the picture: the
    piece that is there now, if it is of the same kind (a colour piece, or a piece of the line colour; n0: the number of
    colour pieces). A dark place is a place, whether or not this reading made a piece of it: every object gets
    'dark_at', the points (px) in the line colour that it speaks about - its dark pieces, and the points it names itself
    ("at": [[x, y], ...], shares of the picture's width and height: for a dark place that has no number).
    dark: the line colour as it is read now (None: there is none). A place the plan points at that lies in another colour is a place of the piece there. changed: the plan itself says which colour the lines have; then
    a piece that was one of the line colour when the numbers were made may be one of another colour now, and the other way round.
    -> (plan, [(object name, why)] for the pieces that are no pieces of their own here)"""
    at = op.get('anchors') if isinstance(op, dict) else None
    if not at and not any(isinstance(o, dict) and o.get('at') for o in (op or {}).get('objects') or []): return op, []
    at = at or {}; H, W = pc.shape; lost = []; objs = []; cell = lambda x, y: (min(max(int(y * H), 0), H - 1), min(max(int(x * W), 0), W - 1)); isdark = lambda q: dark is not None and bool(dark[q])
    for o in op.get('objects', []):
        if isinstance(o, dict) and (isinstance(o.get('pieces'), list) or o.get('at')):
            ids = []; spoken = []
            for x, y in o.get('at') or []:
                q = cell(x, y); j = int(pc[q])
                if isdark(q) or not 1 <= j <= n0: spoken.append([x * W, y * H])
                elif j not in ids: ids.append(j)
            for i in o.get('pieces') or []:
                a = at.get(str(i)); q = cell(*a[:2]) if a else (0, 0); j = int(pc[q]) if a else 0
                if a and changed: a = [a[0], a[1], int(isdark(q))]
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
    if isinstance(op.get('objects'), list): op['objects'] = [dict(o, **({'at': [f(*v) for v in o['at']]} if o.get('at') else {}), **({'grows_from': f(*o['grows_from'][:2])} if o.get('grows_from') else {}), **({'box': [*f(*o['box'][:2]), *f(*o['box'][2:4])]} if o.get('box') else {})) if isinstance(o, dict) else o for o in op['objects']]
    if isinstance(op.get('junctions'), list): op['junctions'] = [dict(o, at=f(*o['at'])) if isinstance(o, dict) and o.get('at') else o for o in op['junctions']]
    if isinstance(op.get('cuts'), list): op['cuts'] = [[f(*v) for v in ln] for ln in op['cuts']]
    if isinstance(op.get('lettering'), list): op['lettering'] = [dict(o, box=[*f(*o['box'][:2]), *f(*o['box'][2:4])]) if isinstance(o, dict) and o.get('box') else o for o in op['lettering']]
    return op

def plan_dump(op, path):
    """Write a plan as the plans are written, its anchors one piece a line."""
    at = op.get('anchors'); s = json.dumps({k: v for k, v in op.items() if k != 'anchors'}, ensure_ascii=False, indent=1)
    if at: s = s[:s.rstrip().rfind('}')].rstrip() + ',\n "anchors": {\n' + ',\n'.join(f'  {json.dumps(k)}: {json.dumps(v)}' for k, v in at.items()) + '\n }\n}'
    open(path, 'w', encoding='utf-8').write(s + '\n')

def min_dot(xs, ys, off=(0, 0)):
    """A small dot: as large as it is drawn, or the smallest one that shows (dot_least_mm). Up to dot_by_hand_mm it is a few stitches side by side, laid one by one (spot_path): a satin of 1 mm with its underlay, its pull compensation and its ties comes
    out half as large again as the dot that is drawn. Above that one small satin across its short side.
    -> (obj, enlarged, centre, smallest half-size)"""
    least = R('dot_least_mm') * PPM / 2; (rc, (ra, rb), ang) = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32)); cx, cy = rc[0] + off[1], rc[1] + off[0]
    if ra < rb: ra, rb, ang = rb, ra, ang + 90
    a, b = (ra + 1) / 2, (rb + 1) / 2; a, b = (lambda k: (a * k, b * k))(min(1.0, math.sqrt(max(len(xs), 1) / (math.pi * a * b))))      # (the ellipse that is as large as the dot: a box round a disc of a few pixels is wider than it)
    u = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))]); v = np.array([-u[1], u[0]]); rr = least if 2 * a <= R('dot_by_hand_mm') * PPM else R('run_max_width_mm') * PPM / 2; hl, hw = max(a, rr), max(b, rr)
    t_ = np.array([-1.0, -0.6, 0.0, 0.6, 1.0]); cl_ = np.array([cx, cy]) + t_[:, None] * hl * u; hh = (hw * np.sqrt(np.maximum(1 - (0.9 * t_) ** 2, 0)))[:, None] * v
    o = dict(kind='satin', top=True, blob=True, c=cl_, L=cl_ - hh, R=cl_ + hh, width=2 * hw / PPM, length=2 * hl / PPM, chain=-1, poly=np.vstack([cl_ - hh, (cl_ + hh)[::-1]]).round().astype(np.int32), deps=set())
    if 2 * hl <= R('dot_by_hand_mm') * PPM: o['spot'] = True
    return o, hl > a or hw > b, (cx, cy), rr

def spot_path(o):
    """The stitches of a small dot, laid by hand: three short ones in its middle that hold the thread, then across it from one side to the other, a thread's half width apart, as long as the dot is wide there, and three short ones in the middle again.
    Measured in 28 machine files: dots of 0.8-1.2 mm are 12-14 stitches, four or five of them long, the others short ones that hold the thread. The outer threads lie half a thread inside the drawn edge. -> points (px)"""
    c = np.asarray(o['c'], float); m = c.mean(0); u = c[-1] - c[0]; hl = np.hypot(*u) / 2; u = u / max(2 * hl, 1e-6); v = np.array([-u[1], u[0]]); hw = o['width'] * PPM / 2
    h = max(hw - 0.2 * PPM, 0.0); n = max(3, int(math.ceil(2 * h / (0.2 * PPM)))); g = -0.05 * PPM; tie = min(0.2 * PPM, 0.7 * hl)      # (0.2 mm: half a thread; g: the thread bends over a little outside the needle hole)
    y = np.linspace(-h, h, n + 1); x = (hl + g) * np.sqrt(np.maximum(1 - 0.8 * (y / max(hw, 1e-6)) ** 2, 0.2)) * np.where(np.arange(n + 1) % 2, 1, -1)
    T = [m - tie * u, m + tie * u, m - tie * u]; return np.array(T + [m + a * u + b * v for a, b in zip(x, y)] + T)

def band_column(q, thin_pct=50, ground=None, ext=0.0, raw=None, least=None):
    """One satin over a whole piece: stitches across it, the column following the piece's own longest centre line even where
    it curves. -> obj (with the sharpest turn within one width, in degrees, as obj['turn']) or None
    thin_pct: the piece is too thin for satin if this percentile of its widths is below the run limit. 50 judges it by its
    middle width; 70 keeps a wedge that is wide at its foot and runs out to a point as one tapered satin.
    least: that limit (mm), if somebody has asked for satin: then a thinner line is one too.
    ground, ext: where an end of the piece runs into ground (stitching that is sewn over it later, a crop like q) the column
    does not follow the cut into its corner: it goes straight on under the ground, at the width it has, to ext px beyond the
    farthest corner of the cut (J21). obj['feet'] counts those ends.
    raw: a dict that is told what the column was made from: C the middle line, q2 the shape with its feet, closed (a ring)."""
    H, W = q.shape; paths, dt = geom.skeleton_paths(q, 0.3); paths = [(np.asarray(p, float), bool(f0), bool(f1), (r0, r1)) for p, f0, f1, r0, r1 in paths if len(p) >= 2]
    if not paths: return None
    ends = np.array([r for _, _, _, e in paths for r in e], float); paths = [v[:3] for v in paths]; node = list(range(len(ends)))      # (where they meet: a line that has been smoothed draws back from the place it met the others in, and the way ended there)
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
    if len(c) < 3 or float(np.percentile(wl + wr, thin_pct)) / PPM < (least or R('run_max_width_mm')): return None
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

def moved(o, dx, dy):
    """An object built on a crop, moved to its place in the picture."""
    d = np.array([dx, dy], float)
    if o['kind'] == 'net': o['nodes'] = np.asarray(o['nodes'], float) + d; o['edges'] = [(a, b, np.asarray(p, float) + d) for a, b, p in o['edges']]
    else:
        for k in ('c', 'L', 'R'): o[k] = np.asarray(o[k], float) + d
        if o.get('rungs'): o['rungs'] = [(np.asarray(a, float) + d, np.asarray(b, float) + d) for a, b in o['rungs']]
        if o.get('thins'): o['thins'] = [np.asarray(q, float) + d for q in o['thins']]
        o['poly'] = o['poly'] + np.array([dx, dy], np.int32)
    return o


# ------------------------------------------------------------------ 5. Ink/Stitch
def sew(out_dir, limit=2400):
    err = os.path.join(out_dir, 'ink_err.txt'); src = os.path.join(out_dir, 'design.svg'); dst = os.path.join(out_dir, 'design.dst'); t = time.time()
    with open(dst, 'wb') as fo, open(err, 'wb') as fe:
        r = subprocess.run(['timeout', str(limit), 'xvfb-run', '-a', INK_PY, INK + '/inkstitch.py', '--extension=output', '--format=dst', src], stdout=fo, stderr=fe, cwd=INK)
    ok = r.returncode == 0 and os.path.getsize(dst) > 600 and open(dst, 'rb').read(3) == b'LA:'      # a Tajima file begins with its label field; anything else on stdout is not a design
    return ok, [dict(step='export dst', rc=r.returncode, seconds=round(time.time() - t), ok=ok)]

def cut_long_moves(dst):
    """No move longer than no_trim_gap_mm leaves here without a trim. The plan puts them where they belong; what Ink/Stitch jumps by itself inside one element (an underlay that falls into two pieces) it does not cut, but
    it ties the thread off before and after it. -> how many had to be added"""
    import pyembroidery as pe
    pat = pe.read(dst); out = []; k = 0; lim = R('no_trim_gap_mm') * PPM + 2; st = pat.stitches; last = None; run = None; cut = False
    for i, (x, y, c) in enumerate(st):
        t = c & 0xFF
        if t in (pe.TRIM, pe.COLOR_CHANGE, pe.STOP): cut = True
        elif t == pe.JUMP: run = len(out) if run is None else run
        elif t == pe.STITCH:
            if last is not None and run is not None and not cut and math.hypot(x - last[0], y - last[1]) > lim: out.insert(run, [last[0], last[1], pe.TRIM]); k += 1
            last = (x, y); run = None; cut = False
        out.append([x, y, c])
    if k: pat.stitches = out; pe.write_dst(pat, dst)
    return k

# ------------------------------------------------------------------ 6. score and render
def thread_per_mm2(segs, art, mm=1.5):
    """How much thread lies on every place: mm of it on a square millimetre, in squares of `mm`, where such a square lies whole in what is sewn (elsewhere nan). One tatami or satin of a shop has 5, with its underlay 5.3 to 6.
    segs: [(a, b)] in px, None where the thread is cut"""
    H, W = art.shape; v = np.array([(*a, *b) for a, b in (s for s in segs if s)], float).reshape(-1, 4); d = v[:, 2:] - v[:, :2]; L = np.hypot(*d.T); n = np.maximum(np.ceil(L).astype(int), 1); i = np.repeat(np.arange(len(n)), n); t = (np.arange(len(i)) - np.repeat(np.cumsum(n) - n, n) + 0.5) / n[i]
    p = v[i, :2] + d[i] * t[:, None]; x, y = np.clip(p[:, 0].astype(int), 0, W - 1), np.clip(p[:, 1].astype(int), 0, H - 1); k = int(round(mm * PPM)) | 1; m = np.bincount(y * W + x, (L / n)[i], minlength=H * W).reshape(H, W).astype(np.float32)
    return np.where(cv2.erode(np.pad(art.astype(np.uint8), 1), np.ones((k, k), np.uint8))[1:-1, 1:-1] > 0, cv2.boxFilter(m, -1, (k, k), normalize=False, borderType=cv2.BORDER_CONSTANT) * PPM / k ** 2, np.nan)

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
            else: segs.append(None)
            n += 1; last = p
    D = thread_per_mm2(segs, art); v = D[~np.isnan(D)]; thick = dict(thread_per_mm2=round(float(np.median(v)), 1), thin_mm2=round(float((v < R('thread_least_per_mm2')).sum()) / PPM ** 2, 1), thin_pct=round(float((v < R('thread_least_per_mm2')).mean()) * 100, 1), dense_pct=round(float((v > R('thread_most_per_mm2')).mean()) * 100, 1)) if len(v) else {}      # (rows can hide the cloth in a picture and still be too far apart: a tatami with half the thread it needs)
    TH.draw(TH.threads(pat, shift), stops_rgb, img, S)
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
    top = np.load(os.path.join(out_dir, 'top.npy')) if os.path.exists(os.path.join(out_dir, 'top.npy')) else None; sc = plan['route'].get('connector_threads', []); own_ = [] if top is None else [top == c_ for c_ in sc]      # (what lies open on stitching of its own thread is not bare)
    after = np.zeros((H, W), np.uint8); cur = len(segs) - 1; bare_mm = 0.0; bare_n = 0; bare_ids = []; cids = plan['route'].get('connector_ids', [])
    for k in range(len(conns) - 1, -1, -1):
        if not found[k]: continue
        while cur > found[k][1]:
            s = segs[cur]; cur -= 1
            if s: cv2.line(after, (int(round(s[0][0])), int(round(s[0][1]))), (int(round(s[1][0])), int(round(s[1][1]))), 1, 5)
        q = geom.resample(conns[k], 1.0)[4:-4].round().astype(int)
        if len(q):
            q = q[(q[:, 0] >= 0) & (q[:, 0] < W) & (q[:, 1] >= 0) & (q[:, 1] < H)]; b = int(((after[q[:, 1], q[:, 0]] == 0) & ~(own_[k][q[:, 1], q[:, 0]] if k < len(own_) else False)).sum()); bare_mm += b / PPM; bare_n += b > 10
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
                **thick, connectors=len(conns), connectors_found=sum(1 for f in found if f), connectors_bare=bare_n, connectors_bare_mm=round(bare_mm, 1), bare_ids=bare_ids, flags=flags)

def punch(path, out_dir, size_mm=100, do_sew=True, plan_path=None):
    out_dir = os.path.abspath(out_dir)                             # (the sewing program is started in another folder: a relative path would give an empty file)
    t0 = time.time(); os.makedirs(out_dir, exist_ok=True); deny = set(); passes = 0; import layers      # (it needs this file: loaded here, not above)
    while True:
        plan, art, stops_rgb = layers.build(path, out_dir, size_mm, deny, plan_path); plan['build_seconds'] = round(time.time() - t0, 1); result = dict(plan=plan, score=None, sew=None); passes += 1
        if not do_sew: break
        ok, log = sew(out_dir); result['sew'] = log; plan['sew_seconds'] = sum(x['seconds'] for x in log)
        if not ok: break
        plan['trims_added'] = cut_long_moves(os.path.join(out_dir, 'design.dst'))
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
    ap.add_argument('--plan', help='object plan (json) for this picture at this size; without it, object_plan.json in out_dir if there is one, else the defaults')
    ap.add_argument('--maps', action='store_true', help='only the numbered maps for the judge, made with first_look.json in out_dir if there is one (judge_guide.md, step 1)')
    a = ap.parse_args()
    if a.maps: import layers; layers.maps(a.image, os.path.abspath(a.out_dir), a.mm); sys.exit(0)
    r = punch(a.image, a.out_dir, a.mm, not a.no_sew, a.plan)
    print(json.dumps(dict(image=r['plan']['image'], objects=r['plan']['objects'], stops=r['plan']['color_stops'], route=r['plan']['route'], sew=r['sew'], score=r['score'])))
