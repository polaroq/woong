"""Judgement and layers: what every thing in the picture is sewn as, and how the layers are cut.

usage: python punch.py <image> <out_dir> [--mm 100] [--plan judgement.json] [--satin ins] [--no-sew]      (this engine is the default)

Everything in the picture is a thing, and a thing is sewn one way. Nothing is left over to be patched afterwards.
  1. see        the flat colour map, and the line colour if the picture has one (punch.line_colour, punch.plan_parts)
  2. things     pieces of one colour joined through the line work on and between them are one thing (a jacket with its
                folds). A judge who can see the picture may regroup the pieces (object plan): what it names are things,
                the rest is grouped as above. Solid dark areas and standalone dark pieces are things too.
     line work  all of it is read at once as strokes (strokes.py): centre lines with a width that meet in hubs, one stroke
                running through a hub and the others stopping under it. Nothing is cut off by distance or by width first.
                What a stroke is, is read where it runs: at every rung the thing at its left rail and the thing at its
                right rail. Two different things: an outline there. The same thing: a mark on that thing (a fold, a spot).
                So a fold that hangs on the outline is one wedge from its tip to its root under the outline, and the outline
                runs past it at its own width.
     dark on dark   between a solid dark area and the line work of the same ink the drawing has no edge, so none is made: a
                stroke has two real edges (another colour, or the cloth). Ink between the solid and one real edge (its rim),
                a tail the solid runs out in, and what the strokes leave uncovered next to it belong to the solid and are
                sewn with it; a stroke that passes along the solid keeps its own width there. This is settled before the
                things are made (the solids grow by their rims), so every later step sees the same solids.
  3. technique  one decision per thing, made by trying it on the very shape that will be sewn:
                  one satin column over the whole thing     a band, a dot, a wedge
                  one satin column per piece                a band cut into rows by lines
                  satin columns along its branches          lettering, a line drawing - only if that covers it and the columns
                                                            are real columns, not stubs
                  otherwise one fill, its narrow ends included.
                The columns made in the trial are the columns that are sewn. Like things decide together: if one of them has to
                be a fill, all of them are.
  4. layers     who lies on whom: a mark on its host; a satin thing that one fill surrounds on that fill; fill before satin
                where they touch; larger before smaller; the line colour after the colours; the outline last.
                The silhouette of a fill is everything it is seen in, everything that lies on it, its side of every line (to
                the middle, at most lap_under_stroke_max_mm) and tuck_under_fill_mm under what touches it and is sewn later.
  5. stops      the order of colours with the fewest stops in which every thing comes after what it waits for
  6. vectors    every silhouette is traced as smooth closed curves: layers.svg (one layer per stop, one group per thing, in
                sewing order) and the fills of design.svg
  7. check      the finished plan is measured the way the checker measures it (all_check.py): a hole is drawn area of
                hole_min_mm2 or more that nothing planned covers. A thing with a hole in it is made again - one column: read
                as strokes; strokes: one fill - and the whole plan with it, at most twice.
  8. route, Ink/Stitch, score: as punch.py
Writes design.svg, layers.svg, layers.jpg (the layers one after another), things.json (every thing: what it is sewn as and why)
and the files punch.py writes."""
import colorsys, json, math, os, sys, time
import numpy as np, cv2
from scipy import ndimage as ndi
from skimage.morphology import skeletonize
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import punch as P, vectorize as V, geom, strokes as ST
R, PPM, edt, hexof = P.R, P.PPM, P.edt, P.hexof
SATINISH = ('satin', 'dot', 'strokes', 'run')
FONT = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'

def crop(sl, pad, H, W): return (slice(max(sl[0].start - pad, 0), min(sl[0].stop + pad, H)), slice(max(sl[1].start - pad, 0), min(sl[1].stop + pad, W)))
def poly_mm2(o): return abs(float(cv2.contourArea(np.asarray(o['poly'], np.float32)))) / PPM ** 2
def num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)
def adiff(a, b): d = abs(a - b) % 180; return min(d, 180 - d)

# ------------------------------------------------------------------ 2. the line colour, read by what it separates
def structure(PI, H, W):
    """Every pixel of line work gets its side: the nearest thing that is not line work (a colour piece, a solid dark area,
    or the cloth).
    -> lab (label of every pixel that is not line work), near (side of every pixel), d (distance to it), n colour pieces,
       k solid areas, bgl (label of the cloth)"""
    line = PI['line']; comp = PI['comp']; n = int(comp.max()); sc, k = ndi.label(PI['solid'], np.ones((3, 3))); bgl = n + k + 1      # (dark areas that touch at a corner are one)
    lab = comp.astype(np.int32).copy(); lab[sc > 0] = sc[sc > 0] + n; lab[(lab == 0) & ~line] = bgl
    out = dict(lab=lab, near=lab, d=np.zeros((H, W), np.float32), n=n, k=k, bgl=bgl)
    if line.any(): d, ix = ndi.distance_transform_edt(lab == 0, return_indices=True); out.update(near=lab[ix[0], ix[1]], d=d.astype(np.float32))
    return out

def read_lines(net, terr, solid, H, W):
    """The line work as strokes, and what every stroke lies between.
    strokes.decompose reads all of it at once. Then every stroke is read where it runs: at every rung the thing at its left
    rail and the thing at its right rail (terr: the thing nearest to every pixel). Two different things: it is an outline
    there. The same thing: a mark on that thing.
    -> objs (o['sep']: the share of its length that separates two things; o['host']: the thing the rest of it lies on),
       rest (what no stroke covers), as_run (drawn with run lines), info, to_ground (line work that goes to a solid area
       after all: terr is changed there, in place),
       sa, sb (for every pixel of line work the two things its stroke lies between there),
       who (for every pixel of line work the index + 1 of the stroke that is seen there)"""
    if os.environ.get('LINES_DUMP'): np.savez_compressed(os.environ['LINES_DUMP'], net=net, terr=terr, solid=solid)      # for looking at the strokes of one picture by themselves
    give = {}; objs, rest, covered, info, as_run = ST.decompose(net, near=terr + 1, ground=solid, give=give, rims=False)      # (the rims of the solid areas were taken out of the line work before)
    to_ground = give.get('ground', np.zeros((H, W), bool))
    if to_ground.any(): ix = ndi.distance_transform_edt(~solid, return_indices=True)[1]; terr[to_ground] = terr[ix[0][to_ground], ix[1][to_ground]]; net = net & ~to_ground      # what the strokes leave uncovered next to a solid area is that area's
    for o in objs: o['dep_objs'] = [objs[j] for j in o.get('deps', ())]
    sa, sb = terr.copy(), terr.copy(); who = np.zeros((H, W), np.int32); run_w = int(R('run_max_width_mm') * PPM) + 2
    def at(p): q = np.asarray(p).round().astype(int); return terr[q[:, 1].clip(0, H - 1), q[:, 0].clip(0, W - 1)]
    def most(v, w):
        if not len(v): return 0
        u, inv = np.unique(v, return_inverse=True); return int(u[np.argmax(np.bincount(inv.ravel(), weights=w))])
    def read(o, a, b, ln): dif = a != b; tot = max(float(ln.sum()), 1e-6); o['sep'] = float(ln[dif].sum()) / tot; o['host'] = most(a[~dif], ln[~dif]) if (~dif).any() else most(np.concatenate([a, b]), np.concatenate([ln, ln]))
    for k, o in enumerate(objs):                                    # run lines first: a column that touches one lies on it
        if o['kind'] != 'net': continue
        A, Bv, Ln = [np.zeros(0, np.int32)], [np.zeros(0, np.int32)], [np.zeros(0)]
        for _, _, pts in o['edges']:
            pts = np.asarray(pts, float)
            if len(pts) < 2: continue
            mid = (pts[1:] + pts[:-1]) / 2; t = pts[1:] - pts[:-1]; ln = np.hypot(t[:, 0], t[:, 1]); nrm = np.stack([-t[:, 1], t[:, 0]], 1) / np.maximum(ln, 1e-6)[:, None]
            a, b = at(mid + nrm * run_w * 0.6), at(mid - nrm * run_w * 0.6); q = pts.round().astype(np.int32); A.append(a); Bv.append(b); Ln.append(ln)
            for i in range(len(mid)):
                cv2.line(sa, (int(q[i][0]), int(q[i][1])), (int(q[i + 1][0]), int(q[i + 1][1])), int(a[i]), run_w); cv2.line(sb, (int(q[i][0]), int(q[i][1])), (int(q[i + 1][0]), int(q[i + 1][1])), int(b[i]), run_w)
            cv2.polylines(who, [q], False, k + 1, run_w)
        read(o, np.concatenate(A), np.concatenate(Bv), np.concatenate(Ln))
    left = [k for k, o in enumerate(objs) if o['kind'] == 'satin']; done = set(); order = []
    while left:                                                     # a stroke that stops under another is drawn before it
        go = [k for k in left if not (set(objs[k].get('deps', ())) - done)] or left[:1]
        order += go; done |= set(go); left = [k for k in left if k not in done]
    for k in order:
        o = objs[k]; c, L, Rr = (np.asarray(o[x], float) for x in ('c', 'L', 'R'))
        if len(c) < 2: o['sep'] = 0.0; o['host'] = 0; continue
        cm, Lm, Rm = ((v[1:] + v[:-1]) / 2 for v in (c, L, Rr)); a, b = at(cm + 0.8 * (Lm - cm)), at(cm + 0.8 * (Rm - cm)); ln = np.hypot(*(c[1:] - c[:-1]).T)
        for i in range(len(cm)):
            quad = np.array([L[i], L[i + 1], Rr[i + 1], Rr[i]]).round().astype(np.int32); cv2.fillPoly(sa, [quad], int(a[i])); cv2.fillPoly(sb, [quad], int(b[i]))
        cv2.fillPoly(who, [o['poly']], k + 1); read(o, a, b, ln)
    sa[~net] = terr[~net]; sb[~net] = terr[~net]; who[~net] = 0; free = net & (who == 0)
    if free.any() and (who > 0).any(): ix = ndi.distance_transform_edt(who == 0, return_indices=True)[1]; who = np.where(free, who[ix[0], ix[1]], who)
    return dict(objs=objs, rest=rest, as_run=as_run & net, info=info, sa=sa, sb=sb, who=who, to_ground=to_ground)

# ------------------------------------------------------------------ 3. technique: tried on the shape that will be sewn
THIN = 'thinner than a satin'
def one_column(q, taper=False, thin_pct=None, axis=None, ground=None, ext=0.0):
    """One satin over the whole shape q (a crop): across a round one, along the longest centre line of any other; a dot too
    narrow for a stitch across it gets its stitches lengthwise.
    It is a satin only if the column covers the shape, does not turn too sharply and is no wider than a split satin goes.
    thin_pct: which of its widths decides that it is too thin (punch.band_column); by default its middle width, for a wedge
    (taper) its wider part.   axis: only a dot whose column runs this way (unit vector) is tried.
    ground, ext: where an end of the shape runs into ground (a crop like q) the column goes on under it for ext px.
    -> (column in crop coordinates; col['dot'] says that it is a dot sewn across, None) or (None, why not; THIN if it is simply too thin)"""
    h, w = geom.H, geom.W; geom.init(*q.shape)
    try:
        a2 = q.sum() / PPM ** 2; why = None; blob = P.is_blob(q); pct = thin_pct if thin_pct is not None else 70 if taper else 50
        tries = [lambda: P.blob_column(q, q), lambda: P.band_column(q, pct, ground, ext)]; tries = (tries + [lambda: P.blob_column(q, q, True)]) if blob else tries[::-1]
        if axis is not None: tries = [lambda: P.blob_column(q, q, False, axis)]
        for t in tries:
            col = t()
            if col is None: continue
            col['dot'] = blob and (t is tries[0])
            one = np.zeros(q.shape, np.uint8); cv2.fillPoly(one, [col['poly']], 1)
            left = float(cv2.morphologyEx((q & (one == 0)).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(R('satin_min_draw_mm'))).sum()) / PPM ** 2
            if left > max(R('satin_leftover_max_mm2'), R('satin_leftover_max_share') * a2): why = f'one column leaves {left:.1f} of its {a2:.1f} mm2 uncovered'; continue
            if col.get('turn', 0) > R('junction_turn_max_deg'): why = f'it turns {col["turn"]:.0f} degrees within its own width'; continue
            if col['width'] > R('split_satin_max_width_mm'): why = f'the column is {col["width"]:.1f} mm wide, more than a split satin goes'; continue
            return col, None
        return None, why or (THIN if 2 * float(edt(np.pad(q, 1)).max()) / PPM < R('thin_satin_below_mm') else 'no column fits it')
    finally: geom.init(h, w)

def strokes_of(mask, idmap, cands, H, W):
    """The stroke maker (strokes.decompose) once over several shapes; then every shape is judged on what it got. A shape is
    sewn as strokes only if the columns cover it, none is wider than a split satin goes, and they are columns and not stubs.
    -> {thing id: (objects, why not, uncovered mm2)}, info, as_run"""
    objs, rest, covered, info, as_run = ST.decompose(mask); owner = []
    for o in objs:
        o['dep_objs'] = [objs[j] for j in o.get('deps', ())]
        pts = np.asarray(o['c'] if o['kind'] == 'satin' else np.vstack([e[2] for e in o['edges']])).round().astype(int)
        v = idmap[pts[:, 1].clip(0, H - 1), pts[:, 0].clip(0, W - 1)]; v = v[v > 0]; owner.append(int(np.bincount(v).argmax()) if len(v) else 0)
    out = {}
    for t in cands:
        bx, q = t['bx'], t['shape']; mine = [o for o, i in zip(objs, owner) if i == t['id']]; sat = [o for o in mine if o['kind'] == 'satin']; a2 = q.sum() / PPM ** 2
        left = float((rest[bx] & q).sum()) / PPM ** 2; widest = max((o['width'] for o in sat), default=0.0)
        tot = sum(poly_mm2(o) for o in sat); stub = sum(poly_mm2(o) for o in sat if o['length'] < 2 * o['width'] and not o.get('dot')); why = None
        if not mine: why = 'no column and no run line could be made along it'
        elif left > max(R('satin_leftover_max_mm2'), R('satin_leftover_max_share') * a2): why = f'columns along its branches leave {left:.1f} of its {a2:.1f} mm2 uncovered'
        elif widest > R('split_satin_max_width_mm'): why = f'one of its columns is {widest:.1f} mm wide, more than a split satin goes'
        elif len(sat) >= 2 and stub > R('stroke_stub_max_share') * tot: why = f'{stub / tot:.0%} of it would be columns shorter than two widths: a chunk, not a line drawing'
        out[t['id']] = (mine, why, left)
    return out, info, as_run

def sewable(o):
    """What Ink/Stitch takes as a satin column: two rails with as many nodes, each with a length (in the hundredths of a
    millimetre it is written in)."""
    if o['kind'] != 'satin': return True
    L, Rr = np.asarray(o['L'], float), np.asarray(o['R'], float)
    return len(L) == len(Rr) >= 2 and bool(np.isfinite(L).all() and np.isfinite(Rr).all()) and min(P.arc(np.round(L / PPM, 2)), P.arc(np.round(Rr / PPM, 2))) >= 0.1

def tiny(t, q0, bx):
    """A thing too small to be a shape: below one stitch it is not sewn, below the smallest sewable dot it is sewn at that size."""
    a2 = q0.sum() / PPM ** 2
    if a2 >= R('blob_min_mm2'): return False
    if a2 < R('speck_max_mm2'): t.update(recipe='none', why='smaller than one stitch: not sewn'); return True
    ys, xs = np.nonzero(q0); o = P.min_dot(xs, ys, (bx[0].start, bx[1].start))[0]; t.update(recipe='dot', objs=[o], why='smaller than the smallest sewable dot: sewn at that size'); return True

# ------------------------------------------------------------------ 6. vectors
def rings(cm):
    """Smooth closed curves around one raster shape (a crop), the outer edge first.
    -> [(segments: ('M', p) | ('L', p) | ('C', c1, c2, p), the same curve as points)]"""
    import potrace
    pm = np.pad(cm.astype(bool), 2); out = []
    for curve in potrace.Bitmap(~pm).trace(turdsize=2, alphamax=1.0, opticurve=True, opttolerance=0.2):      # this potrace binding takes the background as set
        Q = lambda q: np.array([q.x - 2.0, q.y - 2.0]); cur = Q(curve.start_point); segs = [('M', cur)]; pts = [cur[None]]
        for s in curve.segments:
            e = Q(s.end_point)
            if s.is_corner: c = Q(s.c); segs += [('L', c), ('L', e)]; pts += [c[None], e[None]]
            else: c1, c2 = Q(s.c1), Q(s.c2); segs.append(('C', c1, c2, e)); pts.append(V.bez(cur, c1, c2, e, 8)[1:])
            cur = e
        r = np.vstack(pts)
        if len(r) >= 4: out.append((segs, r, abs(float(cv2.contourArea(r.astype(np.float32))))))
    return [(s, r) for s, r, _ in sorted(out, key=lambda t: -t[2])]

def curve_d(cm, off):
    """SVG path data (mm) of one connected raster shape: the outer edge, then its holes, as curves. If the curves do not make
    a valid shape (Ink/Stitch would repair it into another one without a word) the plain polygon is given instead.
    -> (d, curved)"""
    from shapely.geometry import Polygon
    rs = rings(cm)
    try: good = bool(rs) and Polygon(rs[0][1], [r for _, r in rs[1:]]).is_valid
    except Exception: good = False
    if not good: return P.rings_of(cm, off), False
    f = lambda p: f'{(p[0] + off[1]) / PPM:.2f},{(p[1] + off[0]) / PPM:.2f}'
    return ' '.join(' '.join(s[0] + ' ' + ' '.join(f(p) for p in s[1:]) for s in segs) + ' Z' for segs, _ in rs), True

def shape_paths(shape, bx):
    """Every connected part of a raster shape as path data: [(d, crop slice in the picture, crop mask, curved)]"""
    out = []; cc, k = ndi.label(shape)
    for j, sl in enumerate(ndi.find_objects(cc), 1):
        cm = cc[sl] == j
        if cm.sum() < 4: continue
        gs = (slice(sl[0].start + bx[0].start, sl[0].stop + bx[0].start), slice(sl[1].start + bx[1].start, sl[1].stop + bx[1].start))
        d, curved = curve_d(cm, (gs[0].start, gs[1].start))
        if d: out.append((d, gs, cm, curved))
    return out

def fill_objs(shape, bx, angle, H, W):
    """One fill object per connected part of a silhouette. A part smaller than the smallest sewable shape is not made and its
    area is reported. -> (objects, mm2 not made)"""
    small = R('blob_min_mm2') * PPM ** 2; cc, k = ndi.label(shape); lost = 0.0
    if k: sz = np.atleast_1d(ndi.sum(shape, cc, range(1, k + 1))); lost = float(sz[sz < small].sum()) / PPM ** 2; shape = shape & np.concatenate([[False], sz >= small])[cc]
    out = [P.finish(dict(kind='fill', d=d, angle=angle, underlay=cm.sum() >= R('fill_underlay_min_mm2') * PPM ** 2, sl=gs, m=cm, deps=set(), curved=curved), H, W) for d, gs, cm, curved in shape_paths(shape, bx)]
    return out, lost

def off_flat(ang):
    """An angle the program chooses is kept fill_off_horizontal_deg off the horizontal (rulebook M11)."""
    off = R('fill_off_horizontal_deg'); return ang if min(ang, 180 - ang) >= off else off if ang < 90 else 180 - off

def close_small_holes(shape):
    holes = ndi.binary_fill_holes(shape) & ~shape; cc, k = ndi.label(holes)
    if not k: return shape
    return shape | np.concatenate([[False], np.atleast_1d(ndi.sum(holes, cc, range(1, k + 1))) < R('fill_hole_min_mm2') * PPM ** 2])[cc]

def gaps(own_id, ids, nT):
    """The smallest gap (px) between every two of the given things that face each other with none of the others in between.
    -> {(id, id): gap}"""
    lab = np.where(np.isin(own_id, ids), own_id, 0); d, ix = ndi.distance_transform_edt(lab == 0, return_indices=True); nn = lab[ix[0], ix[1]]; out = {}
    for a_, b_, g in ((nn[:, :-1], nn[:, 1:], d[:, :-1] + d[:, 1:]), (nn[:-1], nn[1:], d[:-1] + d[1:])):
        m = a_ != b_
        if not m.any(): continue
        key = np.minimum(a_[m], b_[m]).astype(np.int64) * nT + np.maximum(a_[m], b_[m]); uq, inv = np.unique(key, return_inverse=True)
        mn = np.full(len(uq), np.inf); np.minimum.at(mn, inv.ravel(), g[m])
        for k_, v in zip(uq, mn): kk = (int(k_ // nT), int(k_ % nT)); out[kk] = min(out.get(kk, np.inf), float(v))
    return out

# ------------------------------------------------------------------ 5. colour stops
def schedule(units, ink):
    """The order of colour stops. A stop takes every unit of its colour that waits for nothing still unsewn. Of the colours
    that can go next, one that can be finished for good goes first; then a colour before the line colour; then the larger fill.
    -> [(colour, [unit index])], number of circles of waiting that had to be broken"""
    left = set(range(len(units))); done = set(); stops = []; broken = 0
    while left:
        best = None
        for c in sorted({units[i]['col'] for i in left}):
            d = set(done); got = []; grew = True
            while grew:
                grew = False
                for i in sorted(left):
                    if i not in d and units[i]['col'] == c and units[i]['deps'] <= d: d.add(i); got.append(i); grew = True
            if not got: continue
            key = (all(units[i]['col'] != c or i in d for i in left), c != ink, sum(units[i]['area'] for i in got if units[i]['cls'] == 0), -c)
            if best is None or key > best[0]: best = (key, c, got)
        if best is None: i = min(left, key=lambda i: (len(units[i]['deps'] - done), i)); units[i]['deps'] &= done; broken += 1; continue
        stops.append((best[1], best[2])); done |= set(best[2]); left -= set(best[2])
    return stops, broken

# ------------------------------------------------------------------ the model: things, techniques, layers
def model(path, out_dir, size_mm, plan_path, force=None):
    """force: {thing id: 1 | 2} from the model's own check of an earlier pass (see `refill` below): 1 - one column left a hole
    in it, it is read as strokes; 2 - its strokes left one too, it is one fill. (Whether a column leaves a hole is seen only
    when everything is laid: a mark or an outline sewn on top covers what the column under it does not.)"""
    force = force or {}
    t0 = time.time(); cv2.setRNGSeed(0); a = V.analyse(path, size_mm); lbl = a['lbl']; rgb = [tuple(int(v) for v in x) for x in a['rgb']]; H, W = lbl.shape; geom.init(H, W)
    colors = [c for c, _, _ in a['order']]; art = lbl >= 0; M = {c: lbl == c for c in colors}
    lum = {c: 0.299 * rgb[c][0] + 0.587 * rgb[c][1] + 0.114 * rgb[c][2] for c in colors}
    ink = P.line_colour(M, colors, lum, art); _, PI = P.plan_parts(M, colors, lum, art, ink); pc, reg, roles = P.piece_table(PI, H, W)
    op = P.load_plan(plan_path, out_dir)
    if op is None: P.write_pieces(out_dir, lbl, rgb, PI, pc, reg, roles, {})
    S = structure(PI, H, W); grounds = []; n0 = int(PI['comp'].max())
    for o in (op or {}).get('objects', []) if ink is not None else []:      # a ground in the line colour that the judge names (dots in a row are not islands: the ground is laid whole and the dots go on it)
        if not isinstance(o, dict) or o.get('base') != 'line_colour': continue
        ids = [i for i in o.get('pieces', []) if isinstance(i, int) and not isinstance(i, bool) and 1 <= i <= len(roles)]; G = [i for i in ids if i <= n0]
        g = PI['line'] & np.isin(S['near'], G)                     # the line colour on its pieces, and each line that borders them to its far edge
        if g.any(): dd, ix = ndi.distance_transform_edt(~g, return_indices=True); g = PI['line'] & (dd <= S['d'][ix[0], ix[1]] + 1.5)
        g = g | np.isin(pc, [i for i in ids if i > n0])
        if g.any(): grounds.append((g, o))
    if grounds:                                                    # all the line colour on and around its pieces is that one area: no outline inside it or along it
        allg = np.logical_or.reduce([g for g, _ in grounds]); PI = dict(PI, solid=PI['solid'] | allg, line=PI['line'] & ~allg, alone=PI['alone'] & ~allg); S = structure(PI, H, W)
    rim_mm2 = 0.0
    if ink is not None and PI['solid'].any() and PI['line'].any():   # the solid dark areas are settled before anything is read: the line between such an area and the line work is drawn nowhere, so what of
        give = {}; ST.decompose(PI['line'], near=S['near'], ground=PI['solid'], give=give); tg = give.get('ground')      # the line work is its rim (no edge of its own on one side) or its narrow tail belongs to it
        if os.environ.get('LINES_DUMP'): np.savez_compressed(os.environ['LINES_DUMP'] + '.before.npz', net=PI['line'], terr=S['near'] - 1, solid=PI['solid'], alone=PI['alone'], rim=tg if tg is not None else np.zeros((H, W), bool))
        if tg is not None and tg.any(): rim_mm2 = float(tg.sum()) / PPM ** 2; PI = dict(PI, solid=PI['solid'] | tg, line=PI['line'] & ~tg); S = structure(PI, H, W)
    n, k, bgl = S['n'], S['k'], S['bgl']; line, near, dside = PI['line'], S['near'], S['d']; comp, piece_col = PI['comp'], PI['piece_col']
    tuck = R('tuck_under_fill_mm') * PPM; lap = R('lap_under_stroke_max_mm') * PPM; small = R('blob_min_mm2') * PPM ** 2; split = R('split_satin_max_width_mm'); lost_mm2 = 0.0
    notes = []; things = [None]; times = {}
    def add(**kw): kw.update(id=len(things), deps=set(), objs=[], on=0); things.append(kw); return kw
    def note(name, field, why): notes.append(dict(object=name, field=field, why=why))
    # ---- 2. things. The judge's grouping first, then what is left: pieces of one colour joined through their own line work
    pt = np.zeros(bgl + 1, np.int32); taken = np.zeros(n + 1, bool); dotp = np.zeros(n + 1, bool); dark_ask = {}; top = 0; unused = set(); ground_ask = []
    for p in PI['parts']:
        if p['dot']: dotp[np.unique(comp[p['sl']][p['own']])] = True      # dots in a row on a ground of the line colour: each is a thing
    dotp[0] = False
    for j, o in enumerate(o for o in (op or {}).get('objects', []) if isinstance(o, dict)):
        name = o.get('name') or f'object {j + 1}'; typ = o.get('type'); ground = o.get('base') == 'line_colour' and ink is not None
        if o.get('base') and not ground: note(name, 'base', 'no ground in the line colour could be made of this: the entry is not used'); continue
        ask = dict(name=name, name_ko=o.get('name_ko'), asked=typ, wish='fill' if typ == 'fill' else 'satin' if typ in ('satin_band', 'split_satin', 'blob', 'strokes') else None,
                   direction=o.get('direction'), group=o.get('group'), layer=o.get('layer') if num(o.get('layer')) else None)
        if ask['layer'] is not None: top = max(top, ask['layer'])
        ids = [i for i in o.get('pieces', []) if isinstance(i, int) and not isinstance(i, bool) and 1 <= i <= len(roles)]
        for i in o.get('pieces', []):
            if i not in ids: note(name, 'pieces', f'there is no piece {i} in this picture')
        if ground: ground_ask.append((next(g for g, o2 in grounds if o2 is o), ask) if any(o2 is o for _, o2 in grounds) else None); continue
        for c in sorted(set(int(piece_col[i]) for i in ids if i <= n)):
            mine = [i for i in ids if i <= n and piece_col[i] == c and not taken[i]]
            if mine: t = add(kind='paint', col=c, pieces=mine, **ask); taken[mine] = True; pt[mine] = t['id']
        dark_ask.update({i: ask for i in ids if i > n})
        unused |= {f for f in ('details', 'with_dark_shapes_on', 'knocked_out_by') if o.get(f) not in (None, 'default')}
    for f in sorted(unused): note(None, f, 'not used any more: a mark always lies on what it is drawn on, a solid dark area is always cut out of what is under it')
    for c in colors:
        if c == ink: continue
        free = np.array([i for i in range(1, n + 1) if piece_col[i] == c and not taken[i]], np.int32)
        for i in free[dotp[free]] if len(free) else []: t = add(kind='paint', col=c, pieces=[int(i)], dot=True); pt[i] = t['id']
        free = free[~dotp[free]] if len(free) else free
        if not len(free): continue
        cc, kk = ndi.label(np.isin(comp, free) | (line & np.isin(near, free)))
        for j, sl in enumerate(ndi.find_objects(cc), 1):
            ids = [int(i) for i in np.unique(comp[sl][(cc[sl] == j) & (comp[sl] > 0)]) if piece_col[i] == c and not taken[i]]
            if ids: t = add(kind='paint', col=c, pieces=ids); pt[ids] = t['id']
    for j in range(1, k + 1): pt[n + j] = add(kind='solid', col=ink, pieces=[])['id']
    own_id = pt[S['lab']]; terr = pt[near]; al, ka = ndi.label(PI['alone'])
    if ka: first = len(things); [add(kind='alone', col=ink, pieces=[]) for _ in range(ka)]; own_id[al > 0] = al[al > 0] + first - 1; terr[al > 0] = own_id[al > 0]
    # ---- the line work: read as strokes, all of it at once. A stroke is an outline where it lies between two things and a
    #      mark where it lies on one. Marks are grouped by the thing they lie on; the outline is one thing.
    mark_id = np.zeros((H, W), np.int32); thin = np.zeros((H, W), bool); run_area = np.zeros((H, W), bool); sep = np.zeros((H, W), bool); sa = sb = terr
    marks = {}; outline = None; info_ink = {}; left_out = {}; net = line.copy()
    dark = np.zeros((H, W), np.int32)                               # line work that is part of a solid dark area after all (dark on dark): that area, per pixel
    def mark_on(host):
        if host not in marks: marks[host] = add(kind='mark', col=ink, pieces=[], host=host)
        return marks[host]
    ll, kl = ndi.label(line)
    for j, sl in enumerate(ndi.find_objects(ll), 1):                # a dot of the line colour by itself (a spot, a pupil) is one satin across it
        q1 = ll[sl] == j; a2 = q1.sum() / PPM ** 2
        if a2 >= R('blob_min_mm2') and not P.is_blob(q1): continue
        bx = crop(sl, 14, H, W); q0 = ll[bx] == j; host = int(pt[np.bincount(near[sl][q1]).argmax()])
        if host and things[host]['kind'] == 'solid': net[bx] &= ~q0; dark[bx][q0] = host; continue      # dark on dark: it is part of that area
        if a2 < R('blob_min_mm2'):                                  # below the smallest sewable dot it is sewn at that size, below one stitch not at all
            net[bx] &= ~q0
            if a2 >= R('speck_max_mm2'): ys, xs = np.nonzero(q0); t = mark_on(host); t['objs'].append(P.min_dot(xs, ys, (bx[0].start, bx[1].start))[0]); mark_id[bx][q0] = t['id']
            continue
        col, _ = one_column(q0, taper=True)
        if col is None: continue                                    # not one column after all: read with the rest
        col['of'] = (bx, q0); t = mark_on(host); t['objs'].append(P.moved(col, bx[1].start, bx[0].start)); mark_id[bx][q0] = t['id']; net[bx] &= ~q0
    if net.any():
        LN = read_lines(net, terr, PI['solid'], H, W); lobjs = LN['objs']; sa, sb, who = LN['sa'], LN['sb'], LN['who']; thin = LN['as_run']; run_area |= thin
        net &= ~LN['to_ground']; own_id[LN['to_ground']] = terr[LN['to_ground']]
        sep = net & (sa != sb); info_ink = dict(LN['info'], rim_to_solid_mm2=round(rim_mm2 + float(LN['to_ground'].sum()) / PPM ** 2, 1)); gone = set(); tid = np.zeros(len(lobjs) + 1, np.int32)
        is_mark = np.array([False] + [o['sep'] < 0.5 for o in lobjs]); ml, km = ndi.label(net & is_mark[who])
        for j, sl in enumerate(ndi.find_objects(ml), 1):            # marks that hang together are judged together: columns, or - a chunk, or wider than a satin goes - one fill on top of what it lies on
            q1 = ml[sl] == j; ks = [int(v) - 1 for v in np.unique(who[sl][q1])]; sat = [lobjs[v] for v in ks if lobjs[v]['kind'] == 'satin' and not lobjs[v].get('dot')]
            if not sat: continue
            tot = sum(poly_mm2(o) for o in sat); stub = sum(poly_mm2(o) for o in sat if o['length'] < 2 * o['width']); widest = max(o['width'] for o in sat)
            wish = {dark_ask[int(v)]['wish'] for v in np.unique(pc[sl][q1]) if int(v) in dark_ask} - {None}      # what the judge said about a dark piece of it
            why = (f'a column of it would be {widest:.1f} mm wide, more than a split satin goes' if widest > split else 'the judge asked for a fill' if wish == {'fill'} else
                   f'{stub / tot:.0%} of it would be columns shorter than two widths: a chunk, not strokes' if len(sat) >= 2 and stub > R('stroke_stub_max_share') * tot and 'satin' not in wish else None)
            if why is None: continue
            bx = crop(sl, 2, H, W); shape = ml[bx] == j; host = max(set(o['host'] for o in sat), key=[o['host'] for o in sat].count)
            if host and things[host]['kind'] == 'solid': gone |= set(ks); dark[bx][shape] = host; continue
            fo, lost = fill_objs(shape, bx, off_flat(P.fill_angle(shape)), H, W); lost_mm2 += lost; t = mark_on(host); t['objs'] += fo; t.setdefault('as_fill', []).append(why); mark_id[bx][shape] = t['id']
            gone |= {v for v in ks if lobjs[v]['kind'] == 'satin'}
        out_objs = []
        for k_, o in enumerate(lobjs):
            if k_ in gone: continue
            if o['sep'] >= 0.5: out_objs.append(o); tid[k_ + 1] = -1; continue
            if o['host'] and things[o['host']]['kind'] == 'solid': dark[who == k_ + 1] = o['host']; continue      # dark on dark
            t = mark_on(o['host']); t['objs'].append(o); tid[k_ + 1] = t['id']
        if out_objs:
            outline = add(kind='outline', col=ink, pieces=[], recipe='strokes', why='line between two things: satin along its middle, run where thinner than a satin'); outline['objs'] = out_objs; tid[tid == -1] = outline['id']
        owner = tid[who]; fresh = net & (owner > 0) & (mark_id == 0); mark_id[fresh] = owner[fresh]
        cc, kk = ndi.label(LN['rest'])
        if kk:
            sz = np.atleast_1d(ndi.sum(LN['rest'], cc, range(1, kk + 1))); lt = outline or next(iter(marks.values()), None)
            if lt is not None: lt['left'] = float(sz.sum()) / PPM ** 2; left_out[lt['id']] = int((sz >= small).sum())
    if dark.any(): dm = dark > 0; net &= ~dm; sep = sep & ~dm; thin = thin & ~dm; run_area &= ~dm; terr[dm] = dark[dm]; own_id[dm] = dark[dm]; mark_id[dm] = 0      # ... and is that area's own from here on: its fill covers it
    oth = np.where(terr == sa, sb, sa)                              # the thing across the stroke
    for t in list(marks.values()) + ([outline] if outline else []):
        sl = ndi.find_objects((mark_id == t['id']).astype(np.uint8))[0] if (mark_id == t['id']).any() else None
        kinds = {o['kind'] for o in t['objs']}; t['area'] = float((mark_id == t['id']).sum()) / PPM ** 2
        if sl is not None: t['bx'] = crop(sl, 2, H, W); t['shape'] = mark_id[t['bx']] == t['id']
        if t['kind'] == 'mark':
            t['recipe'] = 'none' if not kinds else 'fill' if kinds == {'fill'} else 'run' if kinds == {'net'} else 'strokes'
            t['why'] = {'none': 'smaller than one stitch: not sewn', 'fill': '; '.join(t.get('as_fill', [])) + ': one fill on top of what it lies on', 'run': 'thinner than a satin: run lines along it',
                        'strokes': 'strokes on one thing: a satin column along each, under the stroke it stops at'}[t['recipe']]
    if outline is not None: mark_id[mark_id == outline['id']] = 0  # mark_id: marks only
    for i, ask in dark_ask.items():                                # what the judge says about a solid or standalone dark piece goes to that thing (line work is read as strokes; a wish for a fill was heard above)
        v = own_id[pc == i]; v = v[v > 0]
        if not len(v): continue
        t = things[int(np.bincount(v).argmax())]
        for f, val in ask.items(): t.setdefault(f, val)
    for ga in ground_ask:                                          # what the judge says about a ground goes to the dark area it became
        if ga is None: continue
        v = own_id[ga[0]]; v = v[v > 0]
        for i in np.unique(v) if len(v) else []:
            if things[int(i)]['kind'] == 'solid':
                for f, val in ga[1].items(): things[int(i)].setdefault(f, val)
    line_layer = (op or {}).get('line_work', {}).get('layer') if op else None; line_layer = line_layer if num(line_layer) else top + 1
    tsl = ndi.find_objects(terr, len(things) - 1); nT = len(things); times['things'] = time.time() - t0
    pend = []
    def to_fill(t, why): t.update(recipe='fill', why=why, objs=[])
    def judge_strokes(cands, col):
        U = np.zeros((H, W), bool); uid = np.zeros((H, W), np.int32)
        for t in cands: U[t['bx']] |= t['shape']; uid[t['bx']][t['shape']] = t['id']
        res, info, as_run = strokes_of(U, uid, cands, H, W)
        for t in cands:
            mine, why, left = res[t['id']]
            if why is None:
                t.update(recipe='strokes' if any(o['kind'] == 'satin' for o in mine) else 'run', objs=mine, why='satin columns along its strokes' if any(o['kind'] == 'satin' for o in mine) else 'thinner than a satin: run lines along it', left=left)
                run_area[t['bx']] |= as_run[t['bx']] & t['shape']
            else: t['why_not_strokes'] = why
        return info
    times['lines'] = time.time() - t0
    # ---- 3c. things of colour (and standalone dark pieces)
    pend = {}; infos = {}
    for t in [t for t in things[1:] if t['kind'] in ('paint', 'alone')]:
        sl = tsl[t['id'] - 1]
        if sl is None: t.update(recipe='none', why='no pixel of it is left', area=0.0); continue
        bx = crop(sl, 14, H, W); own = own_id[bx] == t['id']; t['above'] = outline is not None and t.get('layer') is not None and t['layer'] > line_layer
        shape = own.copy() if t['above'] else (terr[bx] == t['id']) & (~sep[bx] | (dside[bx] <= tuck))      # its own pixels, the marks on it, and a tuck under its outline. Sewn on top of the line work: its own size
        ys, xs = np.nonzero(own); ra, rb = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32))[1] if len(ys) else (0, 0)
        de = edt(np.pad(own, 1))[1:-1, 1:-1]; sk = skeletonize(own); widest = 2 * float(de.max()) / PPM
        t.update(bx=bx, shape=shape, area=float(own.sum()) / PPM ** 2, widest=widest, typ=2 * float(np.median(de[sk])) / PPM if sk.any() else widest, aspect=(max(ra, rb) + 1) / (min(ra, rb) + 1))
        if tiny(t, own, bx): continue
        if t.get('wish') == 'fill': to_fill(t, 'the judge asked for a fill'); continue
        if force.get(t['id'], 0) >= 2: to_fill(t, 'satin columns along it left a hole: one fill'); continue
        if t['widest'] > split: to_fill(t, f'{t["widest"]:.1f} mm across at its widest: more than a split satin goes'); continue
        gnd = None if t['above'] else sep[bx]                       # where it is cut off by a line it goes on under that line
        def whole():
            col, why = one_column(shape, ground=gnd, ext=1.0)
            if col is not None: col['of'] = (bx, shape); t.update(recipe='satin', objs=[P.moved(col, bx[1].start, bx[0].start)], why='one column covers it')
            else: t['why_not_one'] = why + (('; ' + t['why_not_one']) if t.get('why_not_one') else '')
            return col is not None
        def per_piece():                                            # a band cut into rows by lines: one column per row, or none
            cols = []; nc = near[bx]; slivers = np.zeros((H, W), bool)
            for i in t['pieces']:
                qi = shape & (nc == i)
                if qi.sum() < small:
                    if qi.sum() >= R('speck_max_mm2') * PPM ** 2: ys, xs = np.nonzero(qi); cols.append(P.min_dot(xs, ys, (bx[0].start, bx[1].start))[0])
                    continue
                c1, w1 = one_column(qi, ground=gnd, ext=1.0)
                if c1 is not None: c1['of'] = (bx, qi); cols.append(P.moved(c1, bx[1].start, bx[0].start)); continue
                if w1 == THIN: slivers[bx] |= qi; continue        # a sliver of a piece is a line: run
                t['why_not_one'] = (t['why_not_one'] + '; ' if t.get('why_not_one') else '') + f'piece {i}: {w1}'; return False
            if cols and slivers.any():
                ro, _, _, _, as_run = ST.decompose(slivers)
                for o in ro: o['dep_objs'] = [ro[j] for j in o.get('deps', ())]
                cols += ro; run_area[bx] |= (as_run & slivers)[bx]
            if cols: t.update(recipe='satin', objs=cols, why='one column per piece covers it')
            return bool(cols)
        many = len(t['pieces']) > 1                                 # pieces the judge named one by one are sewn one by one if that works; pieces that only the lines made, as one
        tries = [whole] if not many else [per_piece, whole] if t.get('wish') == 'satin' else [whole, per_piece]
        if force.get(t['id'], 0) == 1: tries = []; t['why_not_one'] = 'one column left a hole in it'
        if any(f() for f in tries): continue
        t.setdefault('why_not_one', 'no column fits it'); pend.setdefault(t['col'], []).append(t)
    for c, cands in pend.items():
        infos[c] = judge_strokes(cands, c)
        for t in cands:
            if not t.get('recipe'): to_fill(t, f'{t["why_not_one"]}; {t["why_not_strokes"]}: one fill')
    for f, v in info_ink.items(): infos.setdefault(ink, {}); infos[ink][f] = infos[ink].get(f, 0) + v if f in infos[ink] and num(infos[ink][f]) else v
    times['colours'] = time.time() - t0
    # ---- 3d. like things decide together: alike in size and shape (one colour), or one group of the judge
    par = list(range(nT))
    def find(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    like = lambda x, y, r: max(x, y) <= r * min(x, y)
    cand = [t for t in things[1:] if t['kind'] in ('paint', 'alone') and t.get('recipe') not in (None, 'none') and t['area'] >= R('blob_min_mm2')]
    for x in range(len(cand)):
        for y in range(x + 1, len(cand)):
            u, v = cand[x], cand[y]
            if u.get('group') and u.get('group') == v.get('group'): par[find(u['id'])] = find(v['id'])
            elif u['col'] == v['col'] and not u.get('dot') and not v.get('dot') and like(u['area'], v['area'], R('group_area_ratio')) and like(u['widest'], v['widest'], R('group_shape_ratio')) and like(u['aspect'], v['aspect'], R('group_shape_ratio')):
                par[find(u['id'])] = find(v['id'])
    for c in sorted({t['col'] for t in cand}):                      # neighbours of one colour and one width read as one figure, whatever their size (stripes of a face, letters of a word)
        ids = [t['id'] for t in cand if t['col'] == c and not t.get('asked') and not t.get('dot')]
        if len(ids) < 2: continue
        for (x, y), g in gaps(own_id, ids, nT).items():
            u, v = things[x], things[y]
            if g <= max(u['typ'], v['typ']) * PPM and like(u['typ'], v['typ'], R('group_shape_ratio')): par[find(x)] = find(y)
    gs = {}
    for t in cand: gs.setdefault(find(t['id']), []).append(t)
    for g in gs.values():
        f = [t for t in g if t['recipe'] == 'fill']
        if f and len(f) < len(g):
            for t in g:                                             # a line thinner than a thin satin is never a fill, whatever its neighbours are
                if t['recipe'] != 'fill' and t.get('typ', 9.0) >= R('thin_satin_below_mm'):
                    t['alone'] = dict(sewn_as=t['recipe'], why=t['why']); to_fill(t, f'things like it ({f[0].get("name") or "thing " + str(f[0]["id"])}) have to be fills: sewn the same way')
    # a run line and a thin satin are a fraction of a millimetre apart: of thin things alike in size and shape, if one is a satin,
    # so is every other that is wide enough for a satin over nearly its widest part. Never the other way: a line is not thinned.
    tl = [t for t in things[1:] if t['kind'] in ('paint', 'alone') and t.get('typ', 9.0) < R('thin_satin_below_mm') and (t.get('recipe') == 'run' or (t.get('recipe') == 'satin' and len(t['objs']) == 1))]
    p2 = {t['id']: t['id'] for t in tl}
    def find2(i):
        while p2[i] != i: p2[i] = p2[p2[i]]; i = p2[i]
        return i
    for x in range(len(tl)):
        for y in range(x + 1, len(tl)):
            u, v = tl[x], tl[y]
            if u['col'] == v['col'] and like(u['area'], v['area'], R('group_area_ratio')) and like(u['widest'], v['widest'], R('group_shape_ratio')) and like(u['aspect'], v['aspect'], R('group_shape_ratio')):
                p2[find2(u['id'])] = find2(v['id'])
    g2 = {}
    for t in tl: g2.setdefault(find2(t['id']), []).append(t)
    for g in g2.values():
        if len({t['recipe'] for t in g}) < 2: continue
        for t in g:
            if t['recipe'] != 'run': continue
            bx = t['bx']; col, _ = one_column(t['shape'], thin_pct=90)
            if col is not None: t.update(alone=dict(sewn_as='run', why=t['why']), recipe='satin', objs=[P.moved(col, bx[1].start, bx[0].start)], why='things like it are thin satins: sewn the same way'); run_area[bx] &= ~t['shape']
    unsewable = 0
    for t in things[1:]:
        if t.get('wish') == 'satin' and t.get('recipe') == 'fill': note(t.get('name'), 'type', f'asked for {t.get("asked")}, sewn as a fill: {t["why"]}')
        if t.get('wish') == 'satin' and t['kind'] == 'solid': note(t.get('name'), 'type', f'asked for {t.get("asked")}: a dark area wider than a satin goes is a fill')
        ok = [o for o in t['objs'] if sewable(o)]; unsewable += len(t['objs']) - len(ok); t['objs'] = ok      # nothing goes to Ink/Stitch that it would refuse: one refused object stops the whole file
        for o in t['objs']:
            if 'bpts' not in o: P.finish(o, H, W)
    for t in things[1:]:
        if t['kind'] == 'solid': t.update(recipe='fill', why='a dark area wider than a satin goes: a fill of its own, cut out of what is under it', area=float((own_id == t['id']).sum()) / PPM ** 2)
    # ---- 4a. who touches whom: directly, or under a line too thin to cover the join
    touch = set()
    for a_, b_ in ((own_id[:, :-1], own_id[:, 1:]), (own_id[:-1], own_id[1:])):
        m = (a_ != b_) & (a_ > 0) & (b_ > 0)
        if m.any():
            for x, y in np.unique(np.stack([a_[m], b_[m]], 1), axis=0): touch.add((int(x), int(y))); touch.add((int(y), int(x)))
    if thin.any():                                                 # under a line too thin to cover a join the two sides are neighbours
        for x, y in np.unique(np.stack([sa[thin], sb[thin]], 1), axis=0):
            if x and y and x != y: touch.add((int(x), int(y))); touch.add((int(y), int(x)))
    # ---- 4b. order: the judge's layer, else colours before the line colour; fill before satin; larger first. Then what must hold whatever the order
    ranked = [t for t in things[1:] if t['kind'] in ('paint', 'solid', 'alone') and t.get('recipe') not in (None, 'none')]
    key = lambda t: (t['layer'] if t.get('layer') is not None else line_layer if t['col'] == ink else top + 0.5, t['col'] == ink, t['recipe'] != 'fill', -t['area'], t['id'])
    rank = np.full(nT, -1.0); isf = np.zeros(nT, bool)
    for i, t in enumerate(sorted(ranked, key=key)): rank[t['id']] = i; isf[t['id']] = t['recipe'] == 'fill'
    before = {(x, y) for x, y in touch if rank[x] >= 0 and rank[y] >= 0 and isf[x] and not isf[y]}
    for _ in range(len(ranked) + 5):
        moved = False
        for x, y in before:
            if rank[y] <= rank[x]: rank[y] = rank[x] + 0.5; moved = True
        if not moved: break
    # ---- 4c. silhouettes of the fills
    unsewn = np.array([t is not None and t.get('recipe') in (None, 'none') for t in things])
    fills = sorted([t for t in ranked if t['recipe'] == 'fill'], key=lambda t: rank[t['id']]); gang = {}; fid = np.zeros((H, W), np.int32); under = np.zeros((H, W), np.int32)
    for t in fills:
        rk = rank[t['id']]; bx = crop(tsl[t['id'] - 1], int(lap + tuck) + 6, H, W); tb = terr[bx]; tr = tb == t['id']; bc = sep[bx]; across = oth[bx] == t['id']
        base = tr & (~bc | thin[bx] | (dside[bx] <= lap))           # all of a stroke that lies on it; its side of a stroke that borders it, at most lap_under_stroke_max_mm in
        base |= bc & thin[bx] & across & (rank[terr[bx]] > rk)      # and the far side of a line too thin to cover a join, if it is the earlier of the two
        if t.get('above'): base = own_id[bx] == t['id']             # sewn on top of the line work: its own size
        if not base.any(): t.update(recipe='none', why='nothing of it is left to sew'); continue
        o = own_id[bx]; later = (rank[o] > rk) & (o != t['id']); d = edt(~base); ls = later & ~isf[o]
        zone = later & isf[o] & (d <= tuck)                         # under a fill sewn later: the tuck
        if ls.any(): zone |= ls & (d <= lap) & (d <= edt(ls) + 0.5)  # under a satin sewn later: at most to its middle
        for x in np.unique(o[zone]): things[int(x)]['deps'].add(t['id'])
        shape = close_small_holes(base | zone); own = o == t['id']; d_ = t.get('direction'); g = find(t['id'])
        hl, hk = ndi.label(ndi.binary_fill_holes(shape) & ~shape)
        for j in range(1, hk + 1):                                  # a hole that satin sewn later covers is sewn through: the satin lies on the fill
            hm = hl == j; inside = [int(x) for x in np.unique(tb[hm])]
            if all(x and x != t['id'] and (unsewn[x] or (rank[x] > rk and not isf[x])) for x in inside):
                shape |= hm
                for x in inside: things[x]['deps'].add(t['id']); things[x]['on'] = t['id']
        if num(d_):
            ang = float(d_) % 180
            if min(ang, 180 - ang) < R('fill_off_horizontal_deg'): note(t.get('name'), 'direction', f'{d_} degrees is within {R("fill_off_horizontal_deg")} degrees of horizontal (M11): sewn as asked')
        elif d_ in ('along', 'across'): ang = off_flat((P.axis_angle(shape) + (90 if d_ == 'across' else 0)) % 180)
        elif g in gang: ang = gang[g]                               # one group, one grain
        else:
            ang = off_flat(P.fill_angle(shape))
            nb = [things[int(i)] for i in np.unique(fid[bx][cv2.dilate(own.astype(np.uint8), geom.ell(R('neighbour_gap_mm'))) > 0]) if i and i != t['id']]
            nb = [u['angle'] for u in nb if u['col'] == t['col'] and find(u['id']) != g]
            for _ in range(3):                                      # touching fills of one colour get a different grain
                if all(adiff(ang, a_) >= R('neighbour_min_angle_deg') for a_ in nb): break
                ang = (ang + R('neighbour_angle_step_deg')) % 180
        gang.setdefault(g, ang); fid[bx][own] = t['id']
        objs, lost = fill_objs(shape, bx, ang, H, W); lost_mm2 += lost; t.update(bx=bx, shape=shape, angle=round(float(ang), 1), objs=objs, lost=lost)
        if not objs: t.update(recipe='none', why='too small to sew as a fill')
        else: under[bx][shape] = t['id']
    relaid = 0
    for t in things[1:]:                                           # dots on one fill are sewn one way: their stitches cross that fill's grain (J38), so a row of them shines alike
        for k_, o in enumerate(t['objs']):
            if not o.get('dot') or 'of' not in o: continue
            bx, q = o['of']; ys, xs = np.nonzero(q); host = things[int(under[int(ys.mean()) + bx[0].start, int(xs.mean()) + bx[1].start])]
            if host is None or host.get('angle') is None or host['id'] == t['id']: continue
            a_ = math.radians(host['angle']); col, _ = one_column(q, axis=(math.cos(a_), -math.sin(a_)))
            if col is not None: t['objs'][k_] = P.finish(P.moved(col, bx[1].start, bx[0].start), H, W); relaid += 1
    times['layers'] = time.time() - t0
    # ---- 5. units and stops
    units = []; uof = {}
    for t in things[1:]:
        if not t['objs']: continue
        cls = 3 if t['kind'] == 'outline' else 2 if t['kind'] == 'mark' else 0 if t['recipe'] == 'fill' else 1
        uof[t['id']] = len(units); units.append(dict(tid=t['id'], col=t['col'], cls=cls, area=t.get('area', 0.0), objs=t['objs']))
    for u in units:
        t = things[u['tid']]; d = set(t['deps']) | ({t['on']} if t['on'] else set()) | ({t['host']} if t.get('host') else set()); u['deps'] = {uof[x] for x in d if x in uof}
    memo = {i: True for i, u in enumerate(units) if things[u['tid']].get('above')}
    def on_ink(i):                                                  # a thing of another colour that lies on the line colour, or waits for one that does
        if i not in memo: memo[i] = False; memo[i] = any(on_ink(j) or (units[i]['col'] != ink and units[j]['col'] == ink) for j in units[i]['deps'])
        return memo[i]
    if outline is not None and outline['id'] in uof:
        uo = uof[outline['id']]; units[uo]['deps'] = {i for i in range(len(units)) if i != uo and not on_ink(i)}
        for i, u in enumerate(units):
            if things[u['tid']].get('above'): u['deps'].add(uo)
    stops, broken = schedule(units, ink)
    # ---- booking: what covers what
    fillm = np.zeros((H, W), np.int16) - 1; satm = np.zeros((H, W), np.int16) - 1; layers = np.zeros((H, W), np.uint8); cov = np.zeros((H, W), bool)
    for u in units:
        for o in u['objs']:
            if o['kind'] == 'net': continue
            (fillm if o['kind'] == 'fill' else satm)[o['sl']][o['m']] = u['col']; layers[o['sl']] += o['m']; cov[o['sl']] |= o['m']
    topk = np.zeros((H, W), np.uint8); topc = np.full((H, W), -1, np.int16)      # what is seen: the kind and colour of the last thing sewn on every pixel
    for c, us in stops:
        for cls in (0, 1, 2, 3):
            for u in us:
                for o in units[u]['objs'] if units[u]['cls'] == cls else ():
                    if o['kind'] != 'net': topk[o['sl']][o['m']] = 1 if o['kind'] == 'fill' else 2; topc[o['sl']][o['m']] = c
    mixed = []
    for t in things[1:]:                                           # one thing, one texture: of what is seen of a thing in its own colour, the share in its own technique
        if t['kind'] not in ('paint', 'alone') or t.get('recipe') in (None, 'none') or 'bx' not in t: continue
        bx = t['bx']; own = own_id[bx] == t['id']; mine = own & (topc[bx] == t['col']); f = int((mine & (topk[bx] == 1)).sum()); s = int((mine & (topk[bx] == 2)).sum()) + int((own & (topk[bx] == 0) & run_area[bx]).sum())
        if f + s >= 2 * PPM ** 2: mixed.append(((f if t['recipe'] == 'fill' else s) / (f + s), t['id']))
    bare = cv2.morphologyEx((art & ~cov & ~run_area).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(0.4)).astype(bool)
    # the model checks itself as the checker will: a hole on a thing sewn with satin (its own pixels and the marks on it) is that
    # thing's - it is made again another way (build): read as strokes if one column left it, one fill if its strokes did
    hole = art & ~ndi.binary_dilation(cov | run_area, iterations=max(int(0.15 * PPM), 1)); hl, hk = ndi.label(hole); refill = {}; holes_left = 0
    for j, sl in enumerate(ndi.find_objects(hl), 1):
        hm = hl[sl] == j
        if hm.sum() < R('hole_min_mm2') * PPM ** 2: continue
        holes_left += 1; v = terr[sl][hm & ~sep[sl]]; v = v[v > 0]
        if 2 * len(v) < hm.sum(): continue                          # a hole in the outline is not a thing's
        t = things[int(np.bincount(v).argmax())]
        if t['kind'] in ('paint', 'alone') and t.get('recipe') in ('satin', 'strokes') and t.get('typ', 9.0) >= R('thin_satin_below_mm'):
            refill[t['id']] = max(refill.get(t['id'], 0), 2 if t['recipe'] == 'strokes' or force.get(t['id']) else 1)
    # ---- 6. vectors of every thing, in sewing order
    for t in things[1:]:
        if not t['objs']: continue
        if t.get('recipe') == 'fill': t['vec'] = [o['d'] for o in t['objs']]
        elif 'shape' in t: t['vec'] = [d for d, _, _, _ in shape_paths(t['shape'], t['bx'])]
    times['vectors'] = time.time() - t0
    count = lambda r, kinds=None: sum(1 for t in things[1:] if t.get('recipe') == r and (kinds is None or t['kind'] in kinds))
    checks = dict(things=nT - 1, fills=count('fill'), satins=count('satin') + count('dot'), stroke_things=count('strokes'), run_things=count('run'), not_sewn=count('none'),
                  marks=sum(t['kind'] == 'mark' for t in things[1:]), marks_as_fill=count('fill', ('mark',)), lie_on_a_fill=sum(1 for t in things[1:] if t['on']),
                  parts_checked=len(mixed), mixed_worst=round(min(mixed)[0], 2) if mixed else None, mixed_below_0_95=sum(m < 0.95 for m, _ in mixed), mixed_parts=[i for m, i in sorted(mixed) if m < 0.95][:12],
                  outline_left_mm2=round(outline.get('left', 0.0), 1) if outline else 0.0, outline_left_pieces=left_out.get(outline['id'], 0) if outline else 0,
                  fill_parts_too_small_mm2=round(lost_mm2, 1), design_uncovered_mm2=round(float(bare.sum()) / PPM ** 2, 1), circles_broken=broken, holes=holes_left, made_again=dict(force),
                  dots_laid_across_the_grain=relaid, columns_ink_stitch_would_refuse=unsewable, curved_fills=sum(1 for u in units for o in u['objs'] if o.get('curved')), polygon_fills=sum(1 for u in units for o in u['objs'] if o['kind'] == 'fill' and not o.get('curved')),
                  satin_objects=sum(o['kind'] == 'satin' for u in units for o in u['objs']), fill_objects=sum(o['kind'] == 'fill' for u in units for o in u['objs']), run_drawings=sum(o['kind'] == 'net' for u in units for o in u['objs']))
    ys, xs = np.nonzero(art)
    return dict(path=path, shape=(H, W), rgb=rgb, colors=colors, ink=ink, art=art, things=things, units=units, stops=stops, notes=notes, checks=checks, infos=infos, left_out=left_out, run_area=run_area,
                layers=layers, fillm=fillm, satm=satm, own_id=own_id, terr=terr, mark_id=mark_id, band=sep, paper=a['paper_color'], origin=((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2), times={k_: round(v, 1) for k_, v in times.items()},
                plan_given=op is not None, pmap=PI['pmap'], pc=pc, refill=refill)

# ------------------------------------------------------------------ what was decided, to read and to look at
KO = dict(fill='타타미', satin='사틴', dot='사틴(점)', strokes='사틴(가지 따라)', run='러닝', none='안 박음')
def ko_colour(rgb):
    r, g, b = [v / 255 for v in rgb]; h, s, v = colorsys.rgb_to_hsv(r, g, b); h *= 360
    if v < 0.24: return '검정'
    if s < 0.14: return '흰색' if v > 0.82 else '회색'
    name = '빨강' if h < 12 or h >= 345 else '주황' if h < 40 else '노랑' if h < 68 else '연두' if h < 95 else '초록' if h < 160 else '청록' if h < 200 else '파랑' if h < 250 else '보라' if h < 290 else '자주'
    if name in ('주황', '노랑') and v < 0.6: name = '갈색'
    return ('어두운 ' if v < 0.45 and name != '갈색' else '연한 ' if s < 0.4 and v > 0.75 else '') + name

def thing_rows(Mo):
    rgb = Mo['rgb']; rows = []; stop_of = {Mo['units'][u]['tid']: si + 1 for si, (_, us) in enumerate(Mo['stops']) for u in us}
    for t in Mo['things'][1:]:
        rows.append(dict(id=t['id'], what={'paint': 'thing of colour', 'solid': 'solid dark area', 'alone': 'standalone dark piece', 'mark': 'mark on a thing', 'outline': 'outline'}[t['kind']], name=t.get('name'), name_ko=t.get('name_ko'),
                         colour=hexof(rgb[t['col']]), pieces=t['pieces'][:20], n_pieces=len(t['pieces']), area_mm2=round(t.get('area', 0.0), 1), widest_mm=round(t.get('widest', 0.0), 1), sewn_as=t.get('recipe'), why=t.get('why'),
                         angle=t.get('angle'), columns=sum(o['kind'] == 'satin' for o in t['objs']), run_drawings=sum(o['kind'] == 'net' for o in t['objs']), fills=sum(o['kind'] == 'fill' for o in t['objs']),
                         lies_on=t['on'] or (t.get('host') or None), stop=stop_of.get(t['id']), asked=t.get('asked'), group=t.get('group'), uncovered_mm2=round(t['left'], 1) if t.get('left') else None,
                         typical_width_mm=round(t['typ'], 1) if t.get('typ') else None, by_itself=t.get('alone'), above_line_work=t.get('above') or None))
    return rows

def draw(o, col, canvas, tmap=None):
    light = lambda c, k_: tuple(int(v * (1 - k_)) if sum(c) > 480 else int(v + (255 - v) * k_) for v in c)      # a tone that shows on this colour
    if o['kind'] == 'fill':
        sl, m = o['sl'], o['m']; yy, xx = np.mgrid[sl[0].start:sl[0].stop, sl[1].start:sl[1].stop]; a = np.deg2rad(o['angle']); h = ((xx * np.sin(a) + yy * np.cos(a)) % 14) < 2.4
        canvas[sl][m] = col; canvas[sl][m & h] = light(col, 0.38)
        if tmap is not None: tmap[sl][m] = (40, 120, 200)
    elif o['kind'] == 'satin':
        cv2.fillPoly(canvas, [o['poly']], col); L, Rr = np.asarray(o['L'], float), np.asarray(o['R'], float); k_ = max(3, int(o['length'] * PPM / 7))
        f = lambda r: np.stack([np.interp(np.linspace(0, 1, k_), np.linspace(0, 1, len(r)), r[:, i]) for i in (0, 1)], 1); La, Ra = f(L), f(Rr)
        for i in range(k_): cv2.line(canvas, tuple(int(v) for v in La[i].round()), tuple(int(v) for v in Ra[i].round()), light(col, 0.42), 2, cv2.LINE_AA)
        if tmap is not None: cv2.fillPoly(tmap, [o['poly']], (225, 50, 50))
    else:
        for _, _, pts in o['edges']:
            q = np.asarray(pts).round().astype(np.int32); cv2.polylines(canvas, [q], False, col, 3, cv2.LINE_AA)
            if tmap is not None: cv2.polylines(tmap, [q], False, (30, 150, 60), 5)

def sheet(Mo, out):
    """The layers one after another, in sewing order: what each step adds, drawn the way it is sewn (hatched at the fill angle,
    rungs across a satin, a thin line for a run), then the whole, a map of the techniques, and the picture."""
    from PIL import Image, ImageDraw, ImageFont
    H, W = Mo['shape']; rgb, units, things = Mo['rgb'], Mo['units'], Mo['things']; panels = []
    try: paper = tuple(int(Mo['paper'][i:i + 2], 16) for i in (1, 3, 5))      # the cloth as the picture shows it
    except Exception: paper = (236, 233, 226)
    cum = np.full((H, W, 3), paper, np.uint8); tmap = np.full((H, W, 3), (236, 233, 226), np.uint8)
    what = {0: '타타미로 바탕', 1: '사틴(위에 올림)', 2: '주름·무늬(바탕 위)', 3: '테두리 선'}
    for si, (c, us) in enumerate(Mo['stops']):
        for cls in (0, 1, 2, 3):
            mine = [units[u] for u in us if units[u]['cls'] == cls]
            if not mine: continue
            pan = (cum * 0.4 + np.array(paper) * 0.6).astype(np.uint8); objs = [o for u in mine for o in u['objs']]
            for o in objs: draw(o, rgb[c], pan); draw(o, rgb[c], cum, tmap)
            nf, ns, nr = (sum(o['kind'] == k_ for o in objs) for k_ in ('fill', 'satin', 'net')); angs = sorted({round(things[u['tid']]['angle']) for u in mine if things[u['tid']].get('angle') is not None})
            l2 = ' · '.join(x for x in (f'타타미 {nf}개' if nf else '', f'사틴 {ns}줄' if ns else '', f'러닝 {nr}개' if nr else '', ('방향 ' + ' '.join(f'{a_}°' for a_ in angs[:6]) + (' …' if len(angs) > 6 else '')) if angs else '') if x)
            panels.append((pan, f'{len(panels) + 1}. {ko_colour(rgb[c])} · {what[cls]}', l2, rgb[c]))
    panels.append((cum, '다 박은 모습(설계)', '', None)); panels.append((tmap, '기법 지도', '파랑 타타미 · 빨강 사틴 · 초록 러닝', None))
    src = cv2.imread(Mo['path'], cv2.IMREAD_UNCHANGED)
    if src.ndim == 2: src = cv2.cvtColor(src, cv2.COLOR_GRAY2BGR)
    if src.shape[2] == 4: al = src[..., 3:4] / 255.0; src = (src[..., :3] * al + np.array(paper[::-1]) * (1 - al)).astype(np.uint8)
    panels.append((cv2.cvtColor(cv2.resize(src[..., :3], (W, H), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB), '원본 그림', '', None))
    cols = 4; s = min(1.0, 560 / W); pw, ph = int(W * s), int(H * s); ch = 84; rows = -(-len(panels) // cols)
    im = Image.new('RGB', (cols * (pw + 14) + 14, rows * (ph + ch + 14) + 14), 'white'); dr = ImageDraw.Draw(im); f1, f2 = ImageFont.truetype(FONT, 25), ImageFont.truetype(FONT, 22)
    for k_, (pan, t1, t2, col) in enumerate(panels):
        x, y = 14 + (k_ % cols) * (pw + 14), 14 + (k_ // cols) * (ph + ch + 14); im.paste(Image.fromarray(cv2.resize(pan, (pw, ph), interpolation=cv2.INTER_AREA)), (x, y + ch))
        while dr.textlength(t1, font=f1) > pw - 34 and len(t1) > 8: t1 = t1[:-2]
        while dr.textlength(t2, font=f2) > pw and len(t2) > 8: t2 = t2[:-2]
        if col is not None: dr.rectangle((x, y + 8, x + 24, y + 32), fill=tuple(col), outline=(60, 60, 60))
        dr.text((x + (32 if col is not None else 0), y + 6), t1, font=f1, fill='black'); dr.text((x, y + 44), t2, font=f2, fill=(90, 90, 90))
    im.save(out, quality=88); return len(panels)

def vector(Mo, out):
    """layers.svg: every thing as closed curves in its colour, one layer per colour stop, in sewing order (opens in Illustrator
    and Inkscape). The outer edge and the holes of a shape are one path, even-odd."""
    H, W = Mo['shape']; rgb, units, things = Mo['rgb'], Mo['units'], Mo['things']; g = []; paths = nodes = 0
    for si, (c, us) in enumerate(Mo['stops']):
        col = hexof(rgb[c]); g.append(f'<g id="stop_{si + 1}" inkscape:groupmode="layer" inkscape:label="{si + 1} {ko_colour(rgb[c])} {col}">')
        for cls in (0, 1, 2, 3):
            for u in us:
                if units[u]['cls'] != cls: continue
                t = things[units[u]['tid']]; lab = KO.get(t.get('recipe'), '') + (f' {round(t["angle"])}°' if t.get('angle') is not None else '') + (f' · {t["name_ko"]}' if t.get('name_ko') else '')
                g.append(f'<g id="thing_{t["id"]}" inkscape:label="{lab}">' + ''.join(f'<path d="{d}" fill="{col}" fill-rule="evenodd"/>' for d in t.get('vec', [])) + '</g>')
                paths += len(t.get('vec', [])); nodes += sum(d.count('C') + d.count('L') for d in t.get('vec', []))
        g.append('</g>')
    open(out, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="{W / PPM}mm" height="{H / PPM}mm" viewBox="0 0 {W / PPM} {H / PPM}">\n' + '\n'.join(g) + '\n</svg>\n')
    return paths, nodes

# ------------------------------------------------------------------ 7. route and files
_MODEL = {}
def build(path, out_dir, size_mm, deny=(), plan_path=None):
    """The same call as punch.build. The model (things, techniques, layers) is made once per picture; a second pass, asked for
    when a connector was left bare, only routes again."""
    key = (os.path.abspath(path), size_mm, plan_path, P.SATIN_BY)
    if key not in _MODEL:
        _MODEL.clear(); Mo = model(path, out_dir, size_mm, plan_path); force = {}
        for _ in range(2):                                          # a thing whose satin left a hole is made again (at most twice: as strokes, then as a fill)
            if not Mo['refill']: break
            force.update(Mo['refill']); Mo = model(path, out_dir, size_mm, plan_path, force)
        _MODEL[key] = Mo
        Mo['panels'] = sheet(Mo, os.path.join(out_dir, 'layers.jpg')); Mo['vector'] = vector(Mo, os.path.join(out_dir, 'layers.svg'))
        json.dump(dict(size_mm=[Mo['shape'][1] / PPM, Mo['shape'][0] / PPM], line_colour=hexof(Mo['rgb'][Mo['ink']]) if Mo['ink'] is not None else None, things=thing_rows(Mo), notes=Mo['notes']), open(os.path.join(out_dir, 'things.json'), 'w'), indent=1, ensure_ascii=False)
    Mo = _MODEL[key]; H, W = Mo['shape']; rgb, units, things, ink, art = Mo['rgb'], Mo['units'], Mo['things'], Mo['ink'], Mo['art']; geom.init(H, W)
    for u in units:
        for o in u['objs']:
            for k_ in ('entry', 'exit', 'travel', 'trim_after', 'stop', 'color', 'late'): o.pop(k_, None)
            if o['kind'] == 'net': o['root'] = o['last'] = None
    seq = []; plan = dict(image=os.path.basename(path), size_mm=[W / PPM, H / PPM], paper_color=Mo['paper'], colors=len(Mo['colors']), engine='layers', satin_by=P.SATIN_BY, stops=[], warnings=[])
    plan['line_colour'] = hexof(rgb[ink]) if ink is not None else None
    for sid, (c, us) in enumerate(Mo['stops']):
        pos = seq[-1]['bpts'].mean(0) if seq else np.array([W / 2, H / 2]); done_ids = set(); objs = []
        for cls in ((0,), (1,), (2, 3)):                            # fills, satin on them, then the line work: marks first and the outline last, but a stroke that stops under another always before it
            grp = []
            for u in us:
                for o in units[u]['objs'] if units[u]['cls'] in cls else ():
                    o['late'] = units[u]['cls'] == 3; grp.append(o)
            og, pos = P.order_group(grp, pos, done_ids); objs += og
        for o in objs: o['stop'] = sid; o['color'] = c; seq.append(o)
        ts = [things[units[u]['tid']] for u in us]
        plan['stops'].append(dict(color=hexof(rgb[c]), things=len(us), fills=sum(o['kind'] == 'fill' for o in objs), satins=sum(o['kind'] == 'satin' for o in objs), runs=sum(o['kind'] == 'net' for o in objs),
                                  angles=sorted({round(t['angle']) for t in ts if t.get('angle') is not None})))
    lastidx = np.full((H, W), -1, np.int32)
    for i, o in enumerate(seq):
        if o['kind'] != 'net': lastidx[o['sl']][o['m']] = i
    route, conns = P.connect(seq, lastidx, deny, [o['color'] for o in seq])
    doc = P.Doc(); cur = None; stops_rgb = []
    for o in seq:
        if o['stop'] != cur:
            if cur is not None: doc.out.append('</g>')
            cur = o['stop']; stops_rgb.append(tuple(int(v) for v in rgb[o['color']]))
            doc.out.append(f'<g id="stop_{cur}" inkscape:groupmode="layer" inkscape:label="stop {cur + 1} {hexof(rgb[o["color"]])}">')
        col = hexof(rgb[o['color']]); getattr(doc, o['kind'])(o, col)
        if o.get('travel') is not None: doc.run(o['travel'], col, R('run_stitch_mm'), 0)
        if o.get('trim_after'):
            k_ = max(n_ for n_, t in enumerate(doc.out) if t.startswith('<path')); doc.out[k_] = doc.out[k_][:-2] + ' inkstitch:trim_after="true"/>'
    if cur is not None: doc.out.append('</g>')
    strokes = {}
    for c, info in Mo['infos'].items(): strokes[hexof(rgb[c])] = dict(info)
    for t in things[1:]:                                           # the same words as punch.py, so one check reads both: nothing is patched here
        s = strokes.setdefault(hexof(rgb[t['col']]), {}); s.setdefault('blobs', 0); s.setdefault('pocket_fills', 0); s['left_out'] = s.get('left_out', 0) + Mo['left_out'].get(t['id'], 0)
    plan.update(color_stops=len(stops_rgb), stop_colors=[hexof(x) for x in stops_rgb], objects=len(seq), route=route, strokes=strokes, checks=Mo['checks'], not_honoured=Mo['notes'], times=Mo['times'],
                three_layer_mm2=round(float((Mo['layers'] > R('max_cover_layers')).sum()) / PPM ** 2, 1), run_line_mm2=round(float(Mo['run_area'].sum()) / PPM ** 2, 1), origin_px=[float(Mo['origin'][0]), float(Mo['origin'][1])],
                layer_panels=Mo['panels'], vector_paths=Mo['vector'][0], vector_nodes=Mo['vector'][1])
    sym = ''.join(f'<symbol id="inkstitch_{n_}"><circle r="0.3"/></symbol>' for n_ in ('starting_point', 'ending_point', 'origin'))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
           f'xmlns:inkstitch="http://inkstitch.org/namespace" width="{W / PPM}mm" height="{H / PPM}mm" viewBox="0 0 {W / PPM} {H / PPM}">\n'
           f'<metadata><inkstitch:inkstitch_svg_version>4</inkstitch:inkstitch_svg_version><inkstitch:min_stitch_len_mm>{R("min_stitch_mm")}</inkstitch:min_stitch_len_mm>'
           f'<inkstitch:collapse_len_mm>{R("no_trim_gap_mm")}</inkstitch:collapse_len_mm></metadata>\n<defs>{sym}</defs>\n'
           f'<use id="origin" xlink:href="#inkstitch_origin" x="{Mo["origin"][0] / PPM:.2f}" y="{Mo["origin"][1] / PPM:.2f}"/>\n' + '\n'.join(doc.out) + '\n</svg>\n')
    open(os.path.join(out_dir, 'design.svg'), 'w').write(svg)
    np.save(os.path.join(out_dir, 'art.npy'), art); np.save(os.path.join(out_dir, 'runs.npy'), Mo['run_area']); np.save(os.path.join(out_dir, 'layers.npy'), np.stack([Mo['layers'], Mo['layers']]))
    np.save(os.path.join(out_dir, 'types.npy'), np.stack([Mo['fillm'], Mo['satm']])); np.save(os.path.join(out_dir, 'things.npy'), np.stack([Mo['own_id'], Mo['terr'], Mo['mark_id']]))
    np.save(os.path.join(out_dir, 'parts.npy'), Mo['pmap']); np.save(os.path.join(out_dir, 'pieces.npy'), Mo['pc'])
    np.save(os.path.join(out_dir, 'connectors.npy'), np.array(conns + [None], dtype=object), allow_pickle=True)
    return plan, art, stops_rgb
