"""Judgement and layers: what every thing in the picture is sewn as, and how the layers are cut.

usage: python punch.py <image> <out_dir> [--mm 100] [--plan judgement.json] [--satin ins] [--no-sew]      (this engine is the default)

Everything in the picture is a thing, and a thing is sewn one way. Nothing is left over to be patched afterwards.
The judgement goes from the whole to the part: what kind of picture, then what the objects are, then the technique of each
object. Widths decide nothing before that; they only say whether the chosen technique can be sewn at all.
  0. picture    what kind of picture it is (things.json: picture).
                  figure        one colour of thread: a symbol, a flash drawing, a word. All of it is one surface, so it is
                                sewn in one texture. Every connected shape is one object and is judged whole (plan_parts with
                                bodies=False: no shape is cut into 'area' and 'line' by its width).
                                  satin   only if every object can be sewn along clean strokes of plain satin: none of
                                          them is wider than a plain satin goes (satin_max_width_mm: a split satin has
                                          needle points in it like a tatami), none has to be a fill (no clean columns
                                          along it) and the fills are the smaller share (figure_fill_min_share); the few
                                          fills are then sewn along their strokes too. One object that cannot: the whole
                                          figure is tatami.
                                  fill    (tatami) every object is one fill, its tips and narrow parts included, and all of
                                          them in one grain. Only what no fill can be sewn in stays a line: hairlines
                                          thinner than figure_line_below_mm that meet the area with a step (punch.split_thin),
                                          dots and tiny bits. Things alike stay alike: if one of them is too thin for a
                                          fill, all of them are lines.
                                The model of a tatami figure is made twice: the first pass ends at this decision (refigure),
                                the second is given the areas (fig) and cuts the colour at hairline width instead of at
                                the width of a satin.
                  illustration  several colours, with or without a line colour: steps 1 to 4 as below.
                A judge who can see the picture may say otherwise (plan: picture.kind, picture.texture).
  1. see        the flat colour map, and the line colour if the picture has one (punch.line_colour, punch.plan_parts).
                In an illustration, where a disc of the widest satin fits, the line colour is a solid area (a body); the
                rest of it is line work that hangs on the bodies. That holds for a piece of it that stands by itself too,
                if it is wider than a split satin goes.
     outline over an area   an outline that runs along bare cloth into a dark area and out of it again is one outline: the
                area is laid first and the outline runs on over its edge (outline_over_areas). Only along bare cloth:
                beside another colour the area is its own edge, and no band of satin is laid in it.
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
                  satin columns along its strokes           lettering, a line drawing
                  otherwise one fill, its narrow ends included.
                A fill needs room (has_room: a disc of fill_min_width_mm fits in a fair share of the thing). A thing without
                room - a letter, a line drawing, a thin shape - is never a fill: it is satin columns along its strokes
                whatever they leave, and what stays bare is reported as a hole. A thing with room is strokes only if they
                cover it and are real columns, not stubs; else it is a fill.
                The columns made in the trial are the columns that are sewn. Like things decide together: if one of them has to
                be a fill, all of them that have room for one are.
  4. layers     who lies on whom: a mark on its host; a satin thing that one fill surrounds on that fill; fill before satin
                where they touch; larger before smaller; the line colour after the colours; the outline last.
                The silhouette of a fill is everything it is seen in, everything that lies on it, its side of every line (to
                the middle, at most lap_under_stroke_max_mm) and tuck_under_fill_mm under what touches it and is sewn later.
  5. stops      the order of colours with the fewest stops in which every thing comes after what it waits for
  6. vectors    every silhouette is traced as smooth closed curves: layers.svg (one layer per stop, one group per thing, in
                sewing order) and the fills of design.svg
  7. check      the finished plan is measured the way the checker measures it (result_check.holes_of, the same function): a
                hole is drawn area that nothing planned covers, hole_min_mm2 or more of it where a satin could be drawn at
                all. A thing with a hole in it is made again - one column: read as strokes; strokes: one fill, if a fill
                has room in it - and the whole plan with it, at most twice.
  8. route, Ink/Stitch, score: as punch.py
Writes design.svg, layers.svg, layers.jpg (the layers one after another), things.json (every thing: what it is sewn as and why)
and the files punch.py writes."""
import colorsys, json, math, os, sys, time
import numpy as np, cv2
from scipy import ndimage as ndi
from skimage.morphology import skeletonize
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import punch as P, vectorize as V, geom, strokes as ST, single as SG, inkparts as IP, patchedge as PE, result_check as RC, lettering as LT
R, PPM, edt, hexof = P.R, P.PPM, P.edt, P.hexof
SATINISH = ('satin', 'dot', 'strokes', 'run')
FONT = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
OLD_INK = bool(os.environ.get('OLD_INK'))                          # the former reading of the line colour, for comparison

def crop(sl, pad, H, W): return (slice(max(sl[0].start - pad, 0), min(sl[0].stop + pad, H)), slice(max(sl[1].start - pad, 0), min(sl[1].stop + pad, W)))
def poly_mm2(o): return abs(float(cv2.contourArea(np.asarray(o['poly'], np.float32)))) / PPM ** 2
def num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)
def adiff(a, b): d = abs(a - b) % 180; return min(d, 180 - d)

# ------------------------------------------------------------------ 2. the line colour, read by what it separates
def structure(PI, H, W):
    """Every pixel of line work gets its side: the nearest thing that is not line work (a colour piece, a solid dark area,
    or the cloth).
    -> lab (label of every pixel that is not line work), near (side of every pixel), d (distance to it), n colour pieces,
       k solid areas, bgl (label of the cloth)
    Where the line colour was taken apart (take_apart) a solid area is what was judged as one (PI['area']: its number per
    pixel), else what hangs together. A mark that is a satin by itself (PI['part']) has the label of the piece it lies on:
    the line beside it separates that thing from the next."""
    line = PI['line']; comp = PI['comp']; n = int(comp.max()); sc, k = (PI['area'], len(PI['roles']['areas'])) if PI.get('roles') else ndi.label(PI['solid'], np.ones((3, 3))); bgl = n + k + 1      # (dark areas that touch at a corner are one)
    lab = comp.astype(np.int32).copy(); lab[sc > 0] = sc[sc > 0] + n; lab[(lab == 0) & ~line] = bgl
    if PI.get('roles') and PI['roles']['marks']: h_ = np.array([0] + [m['host'] or bgl for m in PI['roles']['marks']], np.int32); q = PI['part'] > 0; lab[q] = h_[PI['part'][q]]
    out = dict(lab=lab, near=lab, d=np.zeros((H, W), np.float32), n=n, k=k, bgl=bgl)
    if line.any(): d, ix = ndi.distance_transform_edt(lab == 0, return_indices=True); out.update(near=lab[ix[0], ix[1]], d=d.astype(np.float32))
    return out

def read_lines(net, terr, solid, H, W, tag=None, front=None):
    """The line work as strokes, and what every stroke lies between.
    strokes.decompose reads all of it at once. Then every stroke is read where it runs: at every rung the thing at its left
    rail and the thing at its right rail (terr: the thing nearest to every pixel). Two different things: it is an outline
    there. The same thing: a mark on that thing.
    tag, front: what the junctions are read with (strokes.in_front): per pixel what thing the place belongs to, an area
    being part of what it lies on, and which thing lies in front of which. Without them: terr, and nothing is known.
    -> objs (o['sep']: the share of its length that separates two things; o['host']: the thing the rest of it lies on),
       rest (what no stroke covers), as_run (drawn with run lines), info, to_ground (line work that goes to a solid area
       after all: terr is changed there, in place),
       sa, sb (for every pixel of line work the two things its stroke lies between there),
       who (for every pixel of line work the index + 1 of the stroke that is seen there)"""
    if os.environ.get('LINES_DUMP'): np.savez_compressed(os.environ['LINES_DUMP'], net=net, terr=terr, solid=solid)      # for looking at the strokes of one picture by themselves
    give = {}; objs, rest, covered, info, as_run = ST.decompose(net, near=terr + 1 if tag is None else tag, ground=solid, give=give, rims=False, front=front)      # (the rims of the solid areas were taken out of the line work before)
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
    """One satin over the whole shape q (a crop), its rails the smooth outline of that shape (single.py): parallel stitches across a compact one (a dot, a star), or a column along the middle line of
    any other, whichever meets the edges squarest and runs most evenly; a dot too narrow for a stitch across it gets its stitches lengthwise.
    It is a satin only if the column covers the shape and nothing beside it, does not turn too sharply and is no wider than a split satin goes.
    thin_pct: which of its widths decides that it is too thin (punch.band_column); by default its middle width, for a wedge
    (taper) its wider part.   axis: only parallel stitches square to this axis (unit vector) are tried.
    ground, ext: where an end of the shape runs into ground (a crop like q) the column goes on under it for ext px.
    -> (column in crop coordinates; col['dot'] says that it is a round dot: its stitches may lie any way, None) or (None, why not; THIN if it is simply too thin)"""
    h, w = geom.H, geom.W; geom.init(*q.shape)
    try:
        a2 = q.sum() / PPM ** 2; why = None; blob = P.is_blob(q); pct = thin_pct if thin_pct is not None else 70 if taper else 50; raw = {}; got = []; ell = geom.ell(R('satin_min_draw_mm'))
        def no(col, over):
            """Why these rails are not ONE column over the shape"""
            L, Rr = col['full']; m = SG.body(L, Rr, q.shape); left = float(cv2.morphologyEx((q & ~m).astype(np.uint8), cv2.MORPH_OPEN, ell).sum()) / PPM ** 2; spill = float(cv2.morphologyEx((m & ~over).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(0.4)).sum()) / PPM ** 2; col['off'] = (left + spill) / max(a2, 1e-6)
            w = np.hypot(*(L - Rr).T) / PPM; lim = R('column_off_max_mm2')
            if left > lim: return f'one column leaves {left:.1f} of its {a2:.1f} mm2 uncovered'
            if spill > lim: return f'one column over it would cover {spill:.1f} mm2 beside it'
            if SG.crossing(L, Rr, m) / PPM ** 2 > max(lim, 0.05 * a2): return 'one column would cross itself'
            if col.pop('flat', False):
                d, at = SG.notch(L, Rr); lim = lambda v: max(R('column_step_mm') * PPM, R('column_step_share') * v)
                if d > lim(at): return f'it has a notch {d / PPM:.1f} mm deep: two parts, not one column'
                d = SG.step(L, Rr)
                if d > lim(float(np.median(w)) * PPM): return f'its edge jumps by {d / PPM:.1f} mm: two parts, not one column'
            else:
                if not col.get('ring') and SG.corner(L, Rr) > R('corner_cut_deg'): return f'it turns {SG.corner(L, Rr):.0f} degrees at one place'
                j, v = SG.swell(L, Rr) if not col.get('ring') else (float(w.max() / max(w.min(), 0.1)), 1.0)
                if max(j, v) > R('line_swell_ratio'): return f'it changes its width {max(j, v):.1f} times at one place: two parts, not one column'
            if col['width'] > R('split_satin_max_width_mm') or float(np.percentile(w, 90)) > 1.1 * R('split_satin_max_width_mm'): return f'the column is {col["width"]:.1f} mm wide, {np.percentile(w, 90):.1f} mm at its widest: more than a split satin goes'
        def lay(ax):
            r = SG.across(q, ax)
            if r is None: return None
            col = SG.obj(*r, flat=True); return None if not R('run_max_width_mm') <= col['width'] <= R('dot_satin_max_width_mm') else (col, *SG.cost(*r))
        def tried(x, over, dot=False):
            nonlocal why
            if x is None: return
            y = no(x[0], over)
            if y is None: x[0]['dot'] = dot; got.append((x[1] + 0.5 * x[2] + 5 * x[0].pop('off') + 0.2 * x[0]['width'] / (x[0]['width'] + x[0]['length']), x[0]))      # (the last: across the short way rather than the long one)
            else: why = why or y
        if axis is not None: tried(lay(axis), q, SG.round_(q))
        else:
            old = P.band_column(q, pct, ground, ext, raw)
            if old is not None:
                r = SG.along(raw['q2'], raw['C'], raw['closed'])
                if r is not None: tried((SG.obj(*r, feet=old['feet'], **(dict(ring=True, ends=['ring', 'ring']) if raw['closed'] else {})), *SG.cost(*r)), raw['q2'])
            ys, xs = np.nonzero(q); (_, (x_, y_), _) = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32)) if len(xs) else (0, (0, 0), 0); asp = (max(x_, y_) + 1) / (min(x_, y_) + 1)
            if blob or asp <= R('blob_max_aspect'):
                for ax in SG.axes(q): tried(lay(ax), q, blob and asp <= 1.25 and SG.round_(q))
        if got: col = min(got, key=lambda g: g[0])[1]; col.pop('full'); return col, None
        if axis is None and blob:                                   # too narrow for a stitch across it, long enough for one along it
            ax = SG.axes(q)[0]; tried(lay(np.array([-ax[1], ax[0]])), q)
            if got: col = got[0][1]; col.pop('full'); return col, None
        return None, why or (THIN if 2 * float(edt(np.pad(q, 1)).max()) / PPM < R('thin_satin_below_mm') else 'no column fits it')
    finally: geom.init(h, w)

def has_room(q):
    """A fill has room in the shape q: a disc of fill_min_width_mm fits in at least part_fill_min_share of it. A shape by
    itself without room (a letter, a line drawing on the cloth) is satin whatever else is true of it: tatami needs a width
    to lie in, and its two rough edges would be all there is of it."""
    q8 = np.pad(np.asarray(q, np.uint8), 1); return float(cv2.morphologyEx(q8, cv2.MORPH_OPEN, geom.ell(R('fill_min_width_mm'))).sum()) >= R('part_fill_min_share') * float(q8.sum())

def mid_width(q):
    """How wide the shape q is where most of it lies (mm): the largest disc that still goes over half of it. (Not the middle width of its centre line: the lines that run into the corners of a
    wide shape are narrow, and by that measure the dome of a flying saucer is a band as wide as a belt.)"""
    d = edt(np.pad(q, 1)); a = float(d.astype(bool).sum())
    if not a: return 0.0
    lo, hi = 0.5, float(d.max())
    for _ in range(8):
        m = (lo + hi) / 2
        if float((edt(d < m) <= m - 0.5).sum()) >= 0.5 * a: lo = m      # (the shape opened by a disc of radius m)
        else: hi = m
    return 2 * lo / PPM

def narrowest(q):
    """How wide a shape is where it is narrow: a tenth of its middle line is no wider (mm)"""
    sk = skeletonize(q); d = edt(np.pad(q, 1))[1:-1, 1:-1]; return 2 * float(np.quantile(d[sk], 0.1)) / PPM if sk.any() else 0.0

def stub_mm2(sat, objs):
    """The area of the columns that are stubs: shorter than two widths. A stroke that goes on under another one (o['mates']:
    the second bar of an X, sewn as two arms) is as long as its parts together."""
    return sum(poly_mm2(o) for o in sat if o['length'] + sum(objs[m]['length'] for m in o.get('mates', ())) < 2 * o['width'] and not o.get('dot'))

def strokes_of(mask, idmap, cands, H, W):
    """The stroke maker (strokes.decompose) once over several shapes; then every shape is judged on what it got.
    hard: it cannot be sewn as strokes at all (nothing could be made, or a column wider than a split satin goes).
    soft: the strokes are poor (they leave too much of it uncovered, or they are stubs and not columns).
    -> {thing id: (objects, hard, soft, uncovered mm2, most strokes in one connected part of it, widest column mm, share of
        its columns that are long bands: strokes at least band_min_aspect times as long as wide)}, info, as_run"""
    objs, rest, covered, info, as_run = ST.decompose(mask); owner = []
    def at(pts): q = np.asarray(pts).round().astype(int); return idmap[q[:, 1].clip(0, H - 1), q[:, 0].clip(0, W - 1)]
    def on(pts): v = at(pts); v = v[v > 0]; return int(np.bincount(v).argmax()) if len(v) else 0
    for o in objs: o['dep_objs'] = [objs[j] for j in o.get('deps', ())]
    parts = {}                                                      # a run drawing that goes on from one shape to the next (their ends meet, or they touch at a corner) is cut there: every shape gets the run lines that lie on it
    for o in [o for o in objs if o['kind'] == 'net']:
        by = {}
        for _, _, pts in o['edges']:
            pts = np.asarray(pts, float); v = at(pts); nz = np.flatnonzero(v > 0)
            if not len(nz): by.setdefault(0, []).append(pts); continue
            v = v[nz[np.abs(np.arange(len(v))[:, None] - nz[None, :]).argmin(1)]]; cuts = [0] + (np.flatnonzero(np.diff(v)) + 1).tolist() + [len(v)]
            for a, b in zip(cuts[:-1], cuts[1:]):
                if b + (b < len(v)) - a >= 2: by.setdefault(int(v[a]), []).append(pts[a:b + (b < len(v))])      # (a cut piece takes the next point with it: the lines still meet)
        if len(by) < 2: continue
        parts[id(o)] = []
        for i, polys in by.items():
            nodes = []
            def nid(p):
                k = next((k for k, q in enumerate(nodes) if abs(q[0] - p[0]) + abs(q[1] - p[1]) < 1e-6), None)
                if k is None: nodes.append(p); k = len(nodes) - 1
                return k
            parts[id(o)].append(dict(o, edges=[(nid(p[0]), nid(p[-1]), p) for p in polys], nodes=np.array(nodes)))
    if parts:
        objs = [p for o in objs for p in parts.get(id(o), [o])]
        for o in objs: o['dep_objs'] = [p for d in o['dep_objs'] for p in parts.get(id(d), [d])]
    for o in objs: owner.append(on(o['c'] if o['kind'] == 'satin' else np.vstack([e[2] for e in o['edges']])))
    out = {}
    for t in cands:
        bx, q = t['bx'], t['read']; mine = [o for o, i in zip(objs, owner) if i == t['id']]; sat = [o for o in mine if o['kind'] == 'satin']; a2 = q.sum() / PPM ** 2
        left = float((rest[bx] & q).sum()) / PPM ** 2; widest = max((o['width'] for o in sat), default=0.0)
        tot = sum(poly_mm2(o) for o in sat); stub = stub_mm2(sat, objs); hard = soft = None
        if not mine: hard = 'no column and no run line could be made along it'
        elif widest > R('split_satin_max_width_mm'): hard = f'one of its columns is {widest:.1f} mm wide, more than a split satin goes'
        if left > max(R('satin_leftover_max_mm2'), R('satin_leftover_max_share') * a2): soft = f'columns along its strokes leave {left:.1f} of its {a2:.1f} mm2 uncovered'
        elif len(sat) >= 2 and stub > R('stroke_stub_max_share') * tot: soft = f'{stub / tot:.0%} of it would be columns shorter than two widths: a chunk, not a line drawing'
        lab = ndi.label(q, np.ones((3, 3)))[0]; ix = ndi.distance_transform_edt(lab == 0, return_distances=False, return_indices=True); (y0, x0), (hh, ww) = (bx[0].start, bx[1].start), lab.shape; per = {}; chains = {}
        for o in sat:                                               # (a stroke cut at its corners is one stroke: one chain)
            cx, cy = o['c'][len(o['c']) // 2]; yy, xx = min(max(int(round(cy)) - y0, 0), hh - 1), min(max(int(round(cx)) - x0, 0), ww - 1); k = (bool(o.get('second')), o['chain'])
            per.setdefault(int(lab[ix[0][yy, xx], ix[1][yy, xx]]), set()).add(k); c_ = chains.setdefault(k, [0.0, 0.0]); c_[0] += o['length']; c_[1] += o['length'] * o['width']
        band = sum(a_ for l_, a_ in chains.values() if l_ * l_ >= R('band_min_aspect') * a_) / max(sum(a_ for _, a_ in chains.values()), 1e-9)      # (length / mean width = length^2 / area)
        out[t['id']] = (mine, hard, soft, left, max((len(v) for v in per.values()), default=0), widest, band)
    return out, info, as_run

def group_pieces(comp, near, line, n, piece_col, colors, ink, taken, dotp, H, W, joined=()):
    """The pieces nobody named, as things: pieces of one colour joined through the line work on and between them, or through
    what lies on them. What lies on a thing does not divide it: a piece whose outer edge runs for the most part
    (ground_edge_share) along pieces of one other colour lies on a thing of that colour - a belt across a jacket, a patch on
    a sleeve, a band around an arm: the pieces at its edge are one thing, and are sewn in one way.
    joined: [(colour, [pieces])] that are one thing whatever lies between them (the ground of a patch).
    taken: pieces that have a name.  dotp: dots in a row, each a thing.  -> [(colour, [pieces], is a dot)]"""
    lying = {}; out = []
    for c, ids in joined: lying.setdefault(c, []).append(ids)
    for p_, sl in enumerate(ndi.find_objects(near)[:n], 1):
        if sl is None: continue
        bx = crop(sl, 2, H, W); m_ = near[bx] == p_
        if m_.sum() < PPM ** 2: continue
        f_ = ndi.binary_fill_holes(m_); v = near[bx][(cv2.dilate(f_.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & ~f_]
        cols = np.where(v <= n, piece_col[np.minimum(v, n)], -1); cs, cn = np.unique(cols[cols >= 0], return_counts=True)
        if not len(cs): continue
        b_ = int(cs[cn.argmax()])
        if b_ != piece_col[p_] and b_ != ink and cn.max() >= R('ground_edge_share') * len(v): lying.setdefault(b_, []).append([int(i) for i in np.unique(v[v <= n]) if piece_col[i] == b_])
    for c in colors:
        if c == ink: continue
        free = np.array([i for i in range(1, n + 1) if piece_col[i] == c and not taken[i]], np.int32)
        out += [(c, [int(i)], True) for i in (free[dotp[free]] if len(free) else [])]
        free = free[~dotp[free]] if len(free) else free
        if not len(free): continue
        cc, kk = ndi.label(np.isin(comp, free) | (line & np.isin(near, free))); grp = {}
        for j, sl in enumerate(ndi.find_objects(cc), 1):
            ids = [int(i) for i in np.unique(comp[sl][(cc[sl] == j) & (comp[sl] > 0)]) if piece_col[i] == c and not taken[i]]
            if ids: grp[j] = ids
        of = {i: j for j, ids in grp.items() for i in ids}; up = {j: j for j in grp}
        def root(j):
            while up[j] != j: j = up[j]
            return j
        for at in lying.get(c, ()):                                 # ... joined through what lies on them
            js = sorted({root(of[i]) for i in at if i in of})
            for j in js[1:]: up[j] = js[0]
        joined = {}
        for j, ids in grp.items(): joined.setdefault(root(j), []).extend(ids)
        out += [(c, sorted(ids), False) for ids in joined.values()]
    return out

def take_apart(PI, S, op, grounds, colors, ink, dotp, H, W, joined=()):
    """1b. What the line colour is used for, place by place: the contour between two things, a mark on one, a shadow beside a
    contour, a ground that things lie on (inkparts.py). For that the colour pieces have to be things first, as far as a
    picture shows that before its lines are read: what the judge named (what is part of one thing, 'of', has one name with
    it, and what lies on a ground belongs to it), else pieces joined through the line work between them (group_pieces).
    The judge's plan also says which thing lies in front of which ('out_of': it comes out of that one, a hand out of a
    sleeve; else 'depth', else the layer), what a dark place lies on ('on') and what it is to be ('type').
    -> PI with line (contours, and marks that hang on them), solid and area (the flat areas; the number of each), part (the
       number of each mark that is a satin by itself), roles: areas and marks [dict(on, kind, name, ask)] in the order of
       their numbers (a mark: also its host, a piece), lab (what every piece is part of; 1: the cloth), front, tag (per pixel
       of the line work: what lies there, an area being what it lies on), rows for the report"""
    comp, piece_col, n = PI['comp'], PI['piece_col'], S['n']; inkm = PI['line'] | PI['solid']; lab = np.zeros(n + 1, np.int32); objs = [o for o in (op or {}).get('objects', []) if isinstance(o, dict)]
    called = {id(o): o.get('name') or f'object {j + 1}' for j, o in enumerate(objs)}; isg = {id(o): i for i, (_, o) in enumerate(grounds, 1)}; of = lambda o: [i for i in o.get('pieces') or [] if num(i) and 1 <= i <= n]; nx = 2; by, depth, kin, up = {}, {}, {}, {1: 1}
    def root(i):
        while up[i] != i: i = up[i]
        return i
    at = lambda names: [root(by[x]) for x in ([names] if isinstance(names, str) else names or []) if x in by]
    for o in objs:
        g = id(o) in isg
        if (o.get('base') and not g) or (g and o.get('on')): continue      # (a ground that lies on another thing is that thing's)
        mine = [] if g else [i for i in of(o) if not lab[i]]
        if not mine and not g: continue
        d = o.get('depth', o.get('layer')); lab[mine] = nx; by.setdefault(called[id(o)], nx); up[nx] = nx; depth[nx] = d if num(d) else None; kin[nx] = o.get('group') or nx; nx += 1
    for o in objs:
        a, b = by.get(called[id(o)]), by.get(o.get('of'))
        if a and b and root(a) != root(b): up[root(a)] = root(b)
    whole = lab.copy(); lab = np.array([0] + [root(int(i)) if i else 0 for i in lab[1:]], np.int32); gs = []
    for g, o in grounds: whole[of(o)] = 0                           # (what is listed with a ground lies on it piece by piece)
    for g, o in grounds:
        to = at(o.get('on')) or at(called[id(o)]); ids = of(o)
        if len(to) > 1 and ids: d = np.array([ndi.minimum(edt(~np.isin(comp, np.flatnonzero(lab == t))), comp, ids) for t in to]); lab[ids] = np.array(to)[d.argmin(0)]      # (each piece with the nearest of them)
        elif to and ids: lab[ids] = to[0]
        gs.append(dict(mask=g, on=to, pieces=ids, name=called[id(o)], declared=True, own=not o.get('on')))
    dots = dotp.copy(); dots[lab > 0] = False
    if dots.any():                                                  # dots in a row lie on a ground, whether or not somebody says so: the line colour around them is no contour of each
        cc, _ = ndi.label((comp > 0) & dots[comp] | (inkm & (S['near'] <= n) & dots[np.minimum(S['near'], n)]), np.ones((3, 3)))
        for j, sl in enumerate(ndi.find_objects(cc), 1):
            q = cc[sl] == j; ids = [int(i) for i in np.unique(comp[sl][q]) if i]; m = np.zeros((H, W), bool); m[sl] = q & inkm[sl]
            if m.any(): lab[ids] = nx; up[nx] = nx; depth[nx] = None; kin[nx] = nx; gs.append(dict(mask=m, on=[nx], pieces=ids, name=None, declared=False, own=False)); nx += 1
    thing = {}; free = {i for i in range(1, n + 1) if not lab[i] and piece_col[i] != ink}      # what nobody named: every piece by itself (but the ground of a patch is one), so that a line drawn between two of them is read as a contour, whatever they belong to
    for c, ids, _ in group_pieces(comp, S['near'], IP.as_wide_as_lines(inkm), n, piece_col, colors, ink, np.concatenate([[True], lab[1:] > 0]), dotp, H, W, joined):
        one = [v for v in ([i for i in ids if i in q] for _, q in joined) if v]; g = nx
        for v in one + [[i] for i in ids if i in free and not any(i in v for v in one)]: lab[v] = nx; up[nx] = nx; depth[nx] = None; kin[nx] = ('colour', c); thing[nx] = g; nx += 1
    for g in gs:
        if g['own']: g['pieces'] = [int(i) for i in np.flatnonzero(np.isin(lab, g['on']))]      # (a ground that is a thing by itself: everything that is part of that thing lies on it)
    whole[~np.isin(lab, [l for g in gs if g['own'] for l in g['on']])] = 0
    own = np.where(comp > 0, lab[comp], np.where(inkm, 0, 1)); ix = ndi.distance_transform_edt(own == 0, return_distances=False, return_indices=True); near = own[ix[0], ix[1]]
    front = ST.Front({i: d for i, d in depth.items() if up[i] == i and d is not None}, {(b, a) for o in objs for a in at(called[id(o)]) for b in at(o.get('out_of')) if a != b}); first = {}; alike = {i: first.setdefault(k_, i) for i, k_ in kin.items() if up[i] == i}
    wish = lambda t: 'fill' if t == 'fill' else 'satin' if t in ('satin_band', 'split_satin', 'blob', 'strokes') else None
    asked = [dict(x=x, y=y, wish=wish(o.get('type')), name=called[id(o)], on=at(o.get('on')), ground=isg.get(id(o), 0), obj=o, lies=bool(of(o))) for o in objs for x, y in o.get('dark_at') or []]
    num_, info, rows = IP.split(inkm, near, comp, gs, front, asked, alike, whole, strokes_of, one_column, np.array([thing.get(i, i) for i in range(nx)])); area = np.zeros((H, W), np.int32); part = np.zeros((H, W), np.int32); areas, marks = [], []
    who = lambda ls: [next((k_ for k_, v in by.items() if root(v) == l), None) for l in ls]
    for r in rows:
        for f in ('on', 'edge_of'):
            if f in r: r[f] = None if r[f] is None else 'the cloth' if r[f] == 1 else who([r[f]])[0] or f'thing with piece {int(np.flatnonzero(lab == r[f])[0]) if (lab == r[f]).any() else 0}'
    for i, sl in enumerate(ndi.find_objects(num_), 1):
        if sl is None: continue
        v = info[i]; q = num_[sl] == i; o = asked[v['asked']]['obj'] if v['asked'] is not None else grounds[v['ground'] - 1][1] if v['ground'] and v['ground'] <= len(grounds) else None; r = dict(on=v['on'], kind=v['kind'], name=v['name'], obj=o, declared=v['kind'] == 'ground' and bool(o), box=sl)
        if v['as'] == 'area': areas.append(r); area[sl][q] = len(areas); continue
        h = [l for l in v['on'] if l != 1]; r['host'] = 0
        if h:                                                       # the piece of that thing that it touches most, or that is nearest
            b_ = crop(sl, 3, H, W); q2 = num_[b_] == i; c_ = comp[b_][(cv2.dilate(q2.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & ~q2]; c_ = c_[np.isin(lab[c_], h) & (c_ > 0)]
            if len(c_): r['host'] = int(np.bincount(c_).argmax())
            else: d, ix = ndi.distance_transform_edt(~((comp > 0) & np.isin(lab[comp], h)), return_indices=True); y, x = np.argwhere(q)[d[sl][q].argmin()]; y += sl[0].start; x += sl[1].start; r['host'] = int(comp[ix[0][y, x], ix[1][y, x]])
        marks.append(r); part[sl][q] = len(marks)
    line = inkm & (num_ == 0); own = np.where(comp > 0, lab[comp], np.where(inkm, 0, 1))
    for nu, ls in ((area, areas), (part, marks)):
        for i, r in enumerate(ls, 1):
            on = [l for l in r['on'] if l]; m = nu[r['box']] == i
            if len(on) > 1: d = np.array([ndi.distance_transform_edt(~((comp > 0) & (lab[comp] == l)))[r['box']] for l in on]); own[r['box']][m] = np.array(on)[d.argmin(0)][m]
            else: own[r['box']][m] = on[0] if on else 1
    ix = ndi.distance_transform_edt(own == 0, return_distances=False, return_indices=True)
    return dict(PI, line=line, solid=area > 0, area=area, part=part, roles=dict(areas=areas, marks=marks, lab=lab, front=front, tag=own[ix[0], ix[1]], rows=rows))

def ink_parts(PI, pc, n0, plan, declared, H, W):
    """The line colour, part by part: is a thick place in it an area, or the thick part of a stroke?
    Where a disc of the widest plain satin fits (punch.plan_parts) the line colour may be an area - or a stroke that is
    thick in one place (a wedge), or the place where two strokes run together. The width at one spot does not say which,
    and a stitch type that follows it changes in the middle of a stroke and differs between the strokes of one letter
    ('stitch type chosen by width rather than meaning': the fault punchers name first in automatic work; one part is sewn
    one way, like parts alike). So every thick place is judged as a part:
      strokes   it is thick over a short stretch only (its thick core is no longer than thick_stretch_min_widths of its own
                width: core area < that many widths squared) and clean satin columns, none wider than a split satin goes,
                run along it. It goes back to the line work and is read with the strokes it belongs to; where it is wider
                than a plain satin its stitches are split.
      area      thick over a long stretch, or no clean columns run along it: a fill.
    The judge's word comes first: what it calls a fill is an area, what it calls a satin is strokes if the columns are clean.
    Like parts are sewn alike: a part the judge did not name goes with the like parts around it (their thick width within
    like_width_ratio of its own, standing within like_reach_widths of it) if there is more of them, by area, than of its
    own kind - line work of that width counts as strokes. So the dot of a letter is sewn like its strokes, and so is a
    standalone piece near that width (its own way is the way of every thing: a fill if body_min_share of it is thick).
    And an area takes the strokes of its own width that hang on it (line work at least its thick width / like_width_ratio
    wide): the one stroke of a letter that is a little thinner than the rest is not left over as a satin.
    -> PI (strokes back in the line work, like strokes added to the areas), {label of a standalone piece
       (ndi.label(PI['alone'])): 'strokes' | 'area'} for those that go with their like, rows for the report"""
    plain, split, ratio, reach_w, stretch = R('satin_max_width_mm'), R('split_satin_max_width_mm'), R('like_width_ratio'), R('like_reach_widths'), R('thick_stretch_min_widths')
    sc, k = ndi.label(PI['solid'], np.ones((3, 3))); al, ka = ndi.label(PI['alone']); asked = {}; parts = []; rows = []
    for o in (plan or {}).get('objects', []):
        if not isinstance(o, dict): continue
        for i in o.get('pieces', []):
            if isinstance(i, int) and not isinstance(i, bool) and i > n0: asked[i] = (o.get('type'), o.get('name'))
    dots = np.zeros((H, W), bool)
    for d in PI['parts']:
        if d['dot']: dots[d['sl']] |= d['own']
    inkw = None
    for kind, lab in (('spot', sc), ('piece', al)):
        for j, sl in enumerate(ndi.find_objects(lab), 1):
            if sl is None: continue
            bx = crop(sl, 14, H, W); q = lab[bx] == j
            if kind == 'spot' and declared is not None and (declared[bx] & q).any(): continue      # a ground the judge declared
            if kind == 'spot' and (dots[bx] & (cv2.dilate(q.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0)).any(): continue      # the ground of a row of dots: the dots lie on it
            de = edt(np.pad(q, 1))[1:-1, 1:-1]; widest = 2 * float(de.max()) / PPM
            if widest * ratio < plain or q.sum() < R('blob_min_mm2') * PPM ** 2 or (kind == 'spot' and widest < plain): continue      # a plain satin whatever stands next to it (a spot that is thick nowhere is an area for another reason: left as it is)
            core = cv2.morphologyEx(np.pad(q.astype(np.uint8), 1), cv2.MORPH_OPEN, geom.ell(plain))[1:-1, 1:-1] > 0; ws = 2 * de[skeletonize(q)] / PPM; ws = ws[ws >= plain]      # its width where it is thick: along the centre lines of its core
            v = pc[bx][q]; v = v[v > n0]; u, c = np.unique(v, return_counts=True); said = max(((int(n_), asked[int(i)]) for i, n_ in zip(u, c) if int(i) in asked), default=(0, (None, None)))[1]
            parts.append(dict(id=len(parts) + 1, kind=kind, label=j, bx=bx, read=q, widest=widest, area=float(q.sum()) / PPM ** 2, core=float(core.sum()) / PPM ** 2,
                              w=float(np.median(ws)) if len(ws) else widest, said=said[0], name=said[1]))
            if kind == 'spot':                                      # what the place is: does a stroke run on out of it (a wedge, strokes of its own width that meet), is it drawn in one width (a letter)?
                if inkw is None: ink_m = PI['solid'] | PI['line']; inkw = P.ink_width(ink_m)
                parts[-1]['on'] = P.leaves(ink_m, q, bx, 2 * float(de.max()), inkw[1])[1]; parts[-1]['one'] = P.one_width(inkw[1][bx][q & inkw[2][bx]])
    if not parts: return PI, {}, rows
    tr = [p for p in parts if p['core'] > 0]; res = {}
    if tr:
        U = np.zeros((H, W), bool); uid = np.zeros((H, W), np.int32)
        for p in tr: U[p['bx']] |= p['read']; uid[p['bx']][p['read']] = p['id']
        res = strokes_of(U, uid, tr, H, W)[0]
    for p in parts:
        p['can'], p['why_not'], p['wcol'] = True, None, p['widest']
        if p['id'] in res:
            mine, hard, soft, left, n_str, wcol, band = res[p['id']]; sat = any(o['kind'] == 'satin' for o in mine)
            p['can'] = sat and not hard and soft is None; p['why_not'] = hard or soft or (None if sat else 'no satin column could be made along it'); p['wcol'] = wcol
        p['long'] = p['core'] >= stretch * p['w'] ** 2
        if p['said'] == 'fill' or not p['can']: p['as'], p['fixed'] = 'area', True
        elif p['said'] in ('satin_band', 'split_satin', 'blob', 'strokes'): p['as'], p['fixed'] = 'strokes', True
        elif p['kind'] == 'spot': p['as'], p['fixed'] = ('area' if p['long'] or not (p['on'] or p['one']) else 'strokes'), False
        else: p['as'], p['fixed'] = ('area' if p['widest'] > split or p['core'] >= R('body_min_share') * p['area'] else 'strokes'), p['widest'] > split      # (as layers 3c will find it)
        p['own'] = p['as']
    free = [p for p in parts if not p['fixed']]
    if free:                                                       # like parts alike
        ink_all = PI['solid'] | PI['line'] | PI['alone']; sk = skeletonize(ink_all); wl = np.where(sk, 2 * edt(ink_all) / PPM, 0.0); pid = np.zeros((H, W), np.int32)
        for p in parts: pid[p['bx']][p['read']] = p['id']
        wof = np.array([0.0] + [p['w'] for p in parts]); linem = PI['line']
        for _ in range(4):
            isarea = np.array([False] + [p['as'] == 'area' for p in parts]); flips = []
            for p in free:
                reach = int(reach_w * p['w'] * PPM) + 1; bx = crop(p['bx'], reach, H, W); own = np.zeros((bx[0].stop - bx[0].start, bx[1].stop - bx[1].start), bool)
                own[p['bx'][0].start - bx[0].start:p['bx'][0].stop - bx[0].start, p['bx'][1].start - bx[1].start:p['bx'][1].stop - bx[1].start] = p['read']
                m = sk[bx] & (ndi.distance_transform_edt(~own) <= reach); wt = wl[bx][m]; ids = pid[bx][m]; ln = linem[bx][m]
                alike = (wof[ids] >= p['w'] / ratio) & (wof[ids] <= p['w'] * ratio) & (ids > 0) & (ids != p['id'])
                s_area = float(wt[alike & isarea[ids]].sum()); s_str = float(wt[alike & ~isarea[ids]].sum()) + float(wt[ln & (ids == 0) & (wt >= p['w'] / ratio) & (wt <= p['w'] * ratio)].sum())
                mine_ = float(wt[ids == p['id']].sum()); own_side, other = (s_area, s_str) if p['as'] == 'area' else (s_str, s_area)
                if other > own_side + mine_ and (p['as'] == 'area' and p['can'] or p['as'] == 'strokes'): flips.append(p)
            for p in flips: p['as'] = 'strokes' if p['as'] == 'area' else 'area'; p['like'] = True
            if not flips: break
    back = np.zeros((H, W), bool); more = np.zeros((H, W), bool); pieces = {}
    for p in parts:
        if p['kind'] == 'spot' and p['as'] == 'strokes': back[p['bx']] |= p['read']
        if p['kind'] == 'piece' and p['as'] != p['own']: pieces[p['label']] = p['as']
    spots = [p for p in parts if p['kind'] == 'spot' and p['as'] == 'area' and p['w'] / ratio < plain]
    if spots:                                                      # an area takes the strokes of its own width that hang on it
        ink_all = PI['solid'] | PI['line']; sk = skeletonize(ink_all); wl = 2 * edt(ink_all) / PPM; ix = ndi.distance_transform_edt(~sk, return_distances=False, return_indices=True); wpx = wl[ix[0], ix[1]]
        for p in spots:
            full = np.zeros((H, W), bool); full[p['bx']] = p['read']; cc, _ = ndi.label((PI['line'] & ~back & (wpx >= p['w'] / ratio)) | full, np.ones((3, 3)))
            got = np.isin(cc, np.unique(cc[full])) & ~full; more |= got; p['took'] = float(got.sum()) / PPM ** 2
    for p in parts:
        why = ('the judge asked for a fill' if p['said'] == 'fill' else p['why_not'] if not p['can'] else 'the judge asked for a satin and clean columns run along it' if p['fixed'] and p['as'] == 'strokes' else
               f'there is more like it around it that is {"an area" if p["as"] == "area" else "strokes"}: sewn like that' if p.get('like') else
               f'thick over a long stretch ({p["core"]:.0f} mm2 of it, {p["w"]:.1f} mm wide there): an area' if p['as'] == 'area' and p['long'] else
               f'a mass with lines hanging on it ({p["w"]:.1f} mm wide, no stroke runs on out of it): an area' if p['as'] == 'area' else
               f'drawn in one width ({p["w"]:.1f} mm at its thickest): strokes' if p.get('one') and not p.get('on') else f'thick in one place only ({p["core"]:.0f} mm2, {p["w"]:.1f} mm wide there): the thick part of a stroke')
        rows.append(dict(part='thick place in the line colour' if p['kind'] == 'spot' else 'standalone piece', name=p['name'], asked=p['said'], area_mm2=round(p['area'], 1), widest_mm=round(p['widest'], 1), thick_mm2=round(p['core'], 1),
                         thick_width_mm=round(p['w'], 1), widest_column_mm=round(p['wcol'], 1), read_as=p['as'], took_strokes_mm2=round(p.get('took', 0.0), 1) or None, why=why))
    if back.any() or more.any(): PI = dict(PI, solid=(PI['solid'] & ~back) | more, line=(PI['line'] | back) & ~more)
    return PI, pieces, rows

def outline_over_areas(PI, declared, H, W):
    """The outline of a drawing runs around its things, also where a dark area lies at their edge.
    The area is where the line colour is wide, and it reaches the edge of a thing or of the drawing: so the outline that
    comes along that edge stops where the area begins and starts again behind it - the edge is sewn as satin, then as the
    bare rim of a fill, then as satin again, and the part with the dark area looks flat beside the parts that have their
    raised outline. A puncher lays the area first and lets the outline run on over its edge ('fill first, the border on
    top'; the fill goes under the border to its middle).
    Along every edge of the line colour (each contour of it) a stretch that belongs to an area, with line work at an end of
    it, carries the outline if
      - it lies on bare cloth (the silhouette of the drawing), or beside a thing that the area does not carry. Around a
        piece that lies ON the area (most of its edge is that area: an eye on a head, a dot on its ground) nothing is laid:
        the area is its ground;
      - the edge is drawn like an outline there: on cloth no more than one sharp turn (over_edge_corner_deg) in
        over_edge_cloth_corner_every_widths widths of the drawing's lines, beside another colour one in
        over_edge_corner_every_widths. The zigzag between a dark fur patch and the fur beside it is the edge of the area;
      - it is not one line with the area hanging on it (the two ends are the two sides of that line: a marking on one
        thing), and no line that ends at the side of the area (its rails run apart there, over_edge_end_split_deg).
    The band is as wide as the outline that arrives: the width of the thinner end, and near the other end (four widths)
    the width that arrives there; with a satin line at one end only, that width. It goes back to the line work: the stroke
    reader finds one outline there, and the area goes under it like under any line.
    Beside its outlines something of the area must be left that a fill can be sewn in (fill_min_mm2 of it, for the most
    part - over_edge_keep_share - at least fill_narrow_part_mm wide, the small things that lie on it closed): a swelling
    where outlines meet is the outline at its own width and a fill in the rest. If nothing is left, the area keeps its edge
    and stays a fill - unless its outline along the cloth is most of it: then it never was an area, and all of it is line
    work (not an area the judge named a ground).
    -> PI, rows for the report"""
    solid, line, comp = PI['solid'], PI['line'], PI['comp']; st = np.ones((3, 3)); sc, k = ndi.label(solid, st); rows = []
    if not k or not line.any(): return PI, rows
    split_max, turn_max, keep = R('over_edge_end_split_deg'), R('over_edge_corner_deg'), R('over_edge_keep_share'); ev = (R('over_edge_cloth_corner_every_widths'), R('over_edge_corner_every_widths'))
    lo, hi = R('run_max_width_mm'), R('satin_max_width_mm')
    skl = skeletonize(line); dl = edt(line); ix = ndi.distance_transform_edt(~skl, return_distances=False, return_indices=True); wpx = 2 * dl[ix[0], ix[1]] / PPM      # the width of the line work at every pixel of it
    wsk = 2 * dl[skl] / PPM; wsk = wsk[(wsk >= lo) & (wsk <= hi)]
    if not len(wsk): return PI, rows
    wl = float(np.median(wsk))                                     # the line width of the drawing
    dpc, ip = ndi.distance_transform_edt(comp == 0, return_indices=True); beyond = np.where(dpc <= 3, comp[ip[0], ip[1]], 0)      # beyond the ink at every point: a piece of colour, or the cloth
    pe = (comp > 0) & (ndi.maximum_filter(comp, 3) != ndi.minimum_filter(comp, 3)); dso, iso = ndi.distance_transform_edt(sc == 0, return_indices=True)
    n_edge = np.bincount(comp[pe], minlength=int(comp.max()) + 1); tp = pe & (dso <= 3); on = set()      # pieces that lie on an area: most of their edge is that area
    if tp.any():
        uq, cn = np.unique(np.stack([comp[tp], sc[iso[0], iso[1]][tp]], 1), axis=0, return_counts=True)
        on = {(int(i), int(sd)) for (i, sd), c in zip(uq, cn) if c >= 0.5 * n_edge[i]}
    cnts, _ = cv2.findContours((solid | line).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); ends = []; runs = []
    for c in cnts:
        pts = c[:, 0, :]; n = len(pts)
        if n < 8: continue
        lab = sc[pts[:, 1], pts[:, 0]]
        if lab.all() or not lab.any(): continue                     # (an area with no line at its edge has no outline to run on)
        step = np.hypot(*(np.roll(pts, -1, 0) - pts).T.astype(float)); k0 = int(np.flatnonzero((lab == 0) & (np.roll(lab, 1) > 0))[0])      # (start at a line point that follows one of an area)
        pts, lab, step = np.roll(pts, -k0, 0), np.roll(lab, -k0), np.roll(step, -k0); s = np.concatenate([[0], np.cumsum(step)[:-1]])
        def chord(at, sg, m):
            j = at; acc = 0.0; cnt = 0
            while acc < m and cnt < n: j2 = (j + sg) % n; acc += step[j if sg > 0 else j2]; j = j2; cnt += 1
            v = pts[j].astype(float) - pts[at].astype(float); return v / max(float(np.hypot(*v)), 1e-9)
        e = np.flatnonzero(np.diff(np.concatenate([[0], (lab > 0).astype(int), [0]])))
        for a, b in zip(e[::2], e[1::2] - 1):
            sides = []; sid = int(lab[a])
            for at, sgn in ((a, -1), (b, +1)):                       # the line work at each end: its width, where it comes from (into), where the edge of the area goes on (on)
                j = (at + sgn) % n; idx = []
                while lab[j] == 0 and len(idx) < min(n, 8 * PPM): idx.append(j); j = (j + sgn) % n
                if len(idx) < 4: sides.append(None); continue
                idx = np.array(idx); far = idx[int(0.5 * PPM):] if len(idx) > PPM else idx; w = float(np.median(wpx[pts[far, 1], pts[far, 0]])); m = max(w, 1.5) * PPM
                sides.append(dict(w=w, p=pts[at].astype(float), into=-chord(at, sgn, m), on=chord(at, -sgn, min(m, max((b - a) * 0.5, 3))), sid=sid, along=len(idx) / PPM) if lo <= w <= hi else None)
            w_ = min((x['w'] for x in sides if x is not None), default=wl); m_ = max(w_, 1.0) * PPM; was = False; turn = np.zeros(b - a + 1, bool)
            for i in range(a, b + 1):                                 # sharp turns of the edge along the stretch, not at its two ends
                if s[i] - s[a] < m_ or s[b] - s[i] < m_: was = False; continue
                sharp = float(np.dot(-chord(i, -1, m_), chord(i, +1, m_))) < math.cos(math.radians(turn_max))
                if sharp and not was: turn[i - a] = True
                was = sharp
            by = beyond[pts[a:b + 1, 1], pts[a:b + 1, 0]]; kind = np.where(by == 0, 0, 1); kind[[(int(x), sid) in on for x in by]] = 2      # 0 on cloth, 1 beside a thing, 2 around a piece that lies on the area
            runs.append(dict(sides=sides, pts=pts[a:b + 1].copy(), s=s[a:b + 1] - s[a], sid=sid, ln=float(s[b] - s[a]) / PPM, chord=float(np.hypot(*(pts[a] - pts[b]).astype(float))) / PPM, turn=turn, kind=kind, w=w_))
            ends += [x for x in sides if x is not None]
    def split_at(e_):
        """how far apart the edge of the area runs on from the two rails of the line that ends here (deg)"""
        best = None
        for o in ends:
            if o is e_ or o['sid'] != e_['sid']: continue
            d = float(np.hypot(*(o['p'] - e_['p']))) / PPM
            if d <= 2.5 * max(e_['w'], o['w']) and float(np.dot(o['into'], e_['into'])) > 0.3 and (best is None or d < best[0]): best = (d, o)
        return 0.0 if best is None else math.degrees(math.acos(max(-1.0, min(1.0, float(np.dot(best[1]['on'], e_['on']))))))
    made = {}
    for r in runs:
        A, B = r['sides']; mid = r['pts'][len(r['pts']) // 2]; at = [round(float(mid[0]) / PPM, 1), round(float(mid[1]) / PPM, 1)]; both = A is not None and B is not None
        if A is None and B is None: rows.append(dict(at_mm=at, length_mm=round(r['ln'], 1), outline=False, why='no satin line arrives at either end')); continue
        wa, wb = (A or B)['w'], (B or A)['w']; wmax = max(wa, wb)
        why = ('one line with the area hanging on it' if both and r['chord'] < 3 * wmax and r['ln'] > 4 * max(r['chord'], 0.1) else
               'a line ends at the side of the area there' if max(split_at(x) for x in (A, B) if x is not None) > split_max else None)
        if why: rows.append(dict(at_mm=at, length_mm=round(r['ln'], 1), width_mm=[round(wa, 1), round(wb, 1)], outline=False, why=why)); continue
        rp, rs, sid, kind, turn = r['pts'], r['s'], r['sid'], r['kind'], r['turn']; can = kind < 2
        for kd in (0, 1):                                           # a zigzag is the edge of the area itself: on cloth and beside a thing each by its own measure
            sel = kind == kd; ln_k = float(np.diff(rs)[sel[:-1]].sum()) / PPM if len(rs) > 1 else 0.0
            if sel.any() and int(turn[sel].sum()) > ln_k / (ev[kd] * wl): can &= ~sel; rows.append(dict(at_mm=at, length_mm=round(ln_k, 1), outline=False, side='cloth' if kd == 0 else 'another thing', why=f'a jagged edge ({int(turn[sel].sum())} sharp turns): the edge of the area itself'))
        cuts = np.flatnonzero(np.diff(np.concatenate([[-1], np.where(can, kind, -1), [-1]])))      # stretches of one kind
        for i0, i1 in zip(cuts[:-1], cuts[1:] - 1):
            if not can[i0]: continue
            ln_ = float(rs[i1] - rs[i0]) / PPM; row = dict(at_mm=[round(float(rp[(i0 + i1) // 2][0]) / PPM, 1), round(float(rp[(i0 + i1) // 2][1]) / PPM, 1)], length_mm=round(ln_, 1), width_mm=[round(wa, 1), round(wb, 1)], side='cloth' if kind[i0] == 0 else 'another thing'); rows.append(row)
            if ln_ < 2 * min(wa, wb): row.update(outline=False, why='shorter than two line widths'); continue
            sp = rp[i0:i1 + 1]; pad = int(wmax * PPM) + 3
            x0, y0 = max(int(sp[:, 0].min()) - pad, 0), max(int(sp[:, 1].min()) - pad, 0); x1, y1 = min(int(sp[:, 0].max()) + pad + 1, W), min(int(sp[:, 1].max()) + pad + 1, H)
            m = np.ones((y1 - y0, x1 - x0), bool); si = np.zeros((y1 - y0, x1 - x0), np.float32); m[sp[:, 1] - y0, sp[:, 0] - x0] = False; si[sp[:, 1] - y0, sp[:, 0] - x0] = rs[i0:i1 + 1]
            d, ixx = ndi.distance_transform_edt(m, return_indices=True); sv = si[ixx[0], ixx[1]]; lo_ = min(wa, wb)      # the width of the thinner end, and near the other end the width that arrives there
            ww = (lo_ + (wa - lo_) * np.clip(1 - sv / (4 * wa * PPM), 0, 1) + (wb - lo_) * np.clip(1 - (float(rs[-1]) - sv) / (4 * wb * PPM), 0, 1)) * PPM
            made.setdefault(sid, []).append((row, (slice(y0, y1), slice(x0, x1)), (d <= ww) & (sc[y0:y1, x0:x1] == sid), int(kind[i0])))
    band = np.zeros((H, W), bool); small = R('blob_min_mm2') * PPM ** 2; dmax = R('detail_on_top_max_mm') * PPM
    def left(whole, off, disc):
        """what is left of an area without its outlines (crumbs go with the outline), and how much of that is as wide as disc.
        The small things that lie on the area (dots on a ground, an eye) are no holes in it: the width is read with them closed"""
        rest = whole & ~off; lab, kk = ndi.label(rest); cnt = np.bincount(lab.ravel(), minlength=kk + 1); crumb = (cnt < small)[lab] & rest; rest &= ~crumb
        hl, kh = ndi.label(ndi.binary_fill_holes(whole) & ~whole); full = rest
        if kh:
            hw = 2 * np.atleast_1d(ndi.maximum(edt(~whole), hl, range(1, kh + 1))); hs = np.bincount(hl.ravel(), minlength=kh + 1)[1:]
            det = np.concatenate([[False], (hw < dmax) & (hs <= R('blob_max_aspect') * hw ** 2)]); full = rest | (det[hl] & ~off)
        return rest, crumb, float((cv2.morphologyEx(np.pad(full.astype(np.uint8), 1), cv2.MORPH_OPEN, geom.ell(disc))[1:-1, 1:-1] > 0)[rest].sum())
    for sid, lst in made.items():                                  # all the outlines over one area together
        sl = ndi.find_objects((sc == sid).astype(np.uint8))[0]; bx = crop(sl, 2, H, W); whole = sc[bx] == sid; a_all = float(whole.sum()); off = [np.zeros((H, W), bool), np.zeros((H, W), bool)]
        for _, cut, b_, kd in lst: off[kd][cut] |= b_
        r2, c2, w2 = left(whole, (off[0] | off[1])[bx], R('fill_narrow_part_mm')); r1, c1, w1 = left(whole, off[0][bx], R('fill_narrow_part_mm')); least = R('fill_min_mm2') * PPM ** 2
        ok2 = float(r2.sum()) >= least and w2 >= keep * float(r2.sum()); ok1 = float(r1.sum()) >= least and w1 >= keep * float(r1.sum())
        said = declared is not None and float((declared[bx] & whole).sum()) >= 0.5 * a_all                     # (the judge named it a ground: it stays one)
        lines = not ok2 and not ok1 and not said and float((off[0][bx] & whole).sum()) >= keep * a_all       # its outline along the cloth is most of it: it never was an area
        for row, _, b_, kd in lst:
            go = ok2 or (kd == 0 and (ok1 or lines))
            row.update(mm2=round(float(b_.sum()) / PPM ** 2, 1), outline=bool(go),
                       why='the outline runs on over the edge of the area' if go and not lines else 'the outline along the cloth is most of it: all of it is line work' if go else
                           'beside its outlines nothing of it would be left that a fill could be sewn in: it keeps this edge')
        if ok2: band[bx] |= ((off[0] | off[1])[bx] & whole) | c2
        elif ok1: band[bx] |= (off[0][bx] & whole) | c1
        elif lines: band[bx] |= whole
    if band.any(): PI = dict(PI, solid=solid & ~band, line=line | band)
    return PI, rows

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

def underlay_inset(cm):
    """How far (mm) the underlay of a fill can lie inside its edge without falling into pieces: Ink/Stitch sews every piece by itself, also one of 0.01 mm2 in a narrow place, and goes
    from one to the next in one long loose thread. The usual inset, or as much less as it takes to keep the underlay in one piece (0: as large as the fill)"""
    from shapely.geometry import Polygon
    full = R('fill_underlay_inset_mm') * PPM; rs = rings(cm)
    if not rs: return R('fill_underlay_inset_mm')
    g = Polygon(rs[0][1], [r for _, r in rs[1:]]).buffer(0); one = lambda v: g.buffer(-v).geom_type == 'Polygon' and not g.buffer(-v).is_empty
    return next((round(v / PPM, 2) for v in np.arange(full, 0.4, -0.5) if one(v) and one(v - 0.3) and one(v + 0.3)), 0.0)      # (its neighbours too: Ink/Stitch reads the curve a little differently)

def fill_objs(shape, bx, angle, H, W):
    """One fill object per connected part of a silhouette. A part smaller than the smallest sewable shape is not made and its
    area is reported. -> (objects, mm2 not made)"""
    small = R('blob_min_mm2') * PPM ** 2; cc, k = ndi.label(shape); lost = 0.0
    if k: sz = np.atleast_1d(ndi.sum(shape, cc, range(1, k + 1))); lost = float(sz[sz < small].sum()) / PPM ** 2; shape = shape & np.concatenate([[False], sz >= small])[cc]
    out = [P.finish(dict(kind='fill', d=d, angle=angle, underlay=cm.sum() >= R('fill_underlay_min_mm2') * PPM ** 2, sl=gs, m=cm, deps=set(), curved=curved), H, W) for d, gs, cm, curved in shape_paths(shape, bx)]
    for o in out:
        if o['underlay']: o['inset'] = underlay_inset(o['m'])
    return out, lost

def edge_run(q, open_):
    """The visible edge of a shape: [(direction in the fill-angle convention, mm)] of every piece of it whose far side is open (open_(points) -> bool: nothing sewn later lies there). One value per mm of the smooth edge"""
    out = []
    for _, r in rings(q):
        r = np.vstack([r, r[:1]]); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(r, axis=0).T))]); n = int(s[-1] // PPM)
        if n < 4: continue
        t = np.linspace(0, s[-1], n, endpoint=False); at = lambda u: np.stack([np.interp(u % s[-1], s, r[:, 0]), np.interp(u % s[-1], s, r[:, 1])], 1); d = at(t + 6) - at(t - 6); ln = np.maximum(np.hypot(*d.T), 1e-6); nrm = np.stack([-d[:, 1], d[:, 0]], 1) / ln[:, None]; m = at(t)
        inside = lambda p: q[p[:, 1].round().astype(int).clip(0, q.shape[0] - 1), p[:, 0].round().astype(int).clip(0, q.shape[1] - 1)]; far = np.where(inside(m + 2.5 * nrm)[:, None], m - 2.5 * nrm, m + 2.5 * nrm); k = open_(far) & ~inside(far)
        out += [(math.degrees(math.atan2(-y, x)) % 180, s[-1] / n / PPM) for x, y in d[k]]
    return out

def stepped(edges, ang):
    """mm of a visible edge that the rows of a fill meet so flat that their ends form a stair (fill_edge_flat_deg; an edge along the rows, within 3 degrees, is one straight row)"""
    return sum(l for a, l in edges if 3 < adiff(a, ang) < R('fill_edge_flat_deg'))

def off_edges(ang, edges):
    """The angle nearest to the wanted one whose rows leave no stair along the visible edge: at most fill_edge_flat_share of that edge, or 5 mm; if there is none, the one with the least"""
    most = max(5.0, R('fill_edge_flat_share') * sum(l for _, l in edges))
    if stepped(edges, ang) <= most: return ang
    c = [(ang + d) % 180 for k in range(1, 19) for d in (5 * k, -5 * k)]; c = [a for a in c if min(a, 180 - a) >= R('fill_off_horizontal_deg')]; v = [stepped(edges, a) for a in c]
    return next((a for a, x in zip(c, v) if x <= most), min(zip(v, range(len(c)), c))[2] if min(v) < 0.6 * stepped(edges, ang) else ang)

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
_WORDS = {}
def words_in(path, size_mm, M, art, told=None, rgb=None):
    """The lettering of a picture (lettering/): read once, the model may be made several times. told: what the judge says stands there (plan: "lettering")"""
    key = (os.path.abspath(path), size_mm, len(M), json.dumps(told, ensure_ascii=False, sort_keys=True))
    if key not in _WORDS:
        _WORDS.clear(); w = [] if os.environ.get('NO_LETTERS') else LT.words(M, PPM, art, told=told, rgb=rgb); _WORDS[key] = w
    return _WORDS[key]

def letter_columns(t, shape, bx, split):
    """The columns of a letter: how it is built is known, its edges are the drawing's (lettering/sew.py). -> done"""
    l = t['letter']; objs, info = LT.sew.columns(shape, l['ch'], l['turn'], PPM, least=R('satin_min_draw_mm'), short=R('satin_end_short_mm'), depth=R('overlap_small_mm'), oblique=R('overlap_oblique_mm'), lap=R('letter_lap_mm'), good=R('letter_fit_min'), clean=R('letter_off_max_share'), show=R('letter_stroke_shows_min'))
    if objs is not None and max(o['width'] for o in objs) > split: objs = None; info['why'] = 'a stroke of it is wider than a split satin goes'
    l['read'] = {k: v for k, v in info.items() if k in ('fit', 'bare', 'spill', 'strokes')}
    if objs is None: t['why_not_letter'] = info['why']; return False
    for o in objs: o['dep_objs'] = [objs[j] for j in o['deps']]
    t.update(recipe='strokes', objs=[P.moved(o, bx[1].start, bx[0].start) for o in objs], why=f'the letter {l["ch"]} of "{l["text"]}": one satin column along each of its strokes, the way the letter is written, its edges as drawn'); l['by_strokes'] = True; return True

def word_sewing(w):
    """How the columns of a word are sewn: every stroke of it alike, by the height of its letters - the smaller they are the less they are widened (their openings would close), the lighter they lie, and one
    run down the middle is all that goes under them. -> dict(height, pull, spacing, under)"""
    h = [float(np.ptp(LT.find.uv(np.stack([q['xs'], q['ys']], 1), w['line'])[1]) + 1) / PPM for q in w['cells'] if len(q['xs'])]; h = float(np.median([v for v in h if v >= 0.5 * max(h)])) if h else R('letter_full_from_mm')
    k = min(max((h - R('letter_small_below_mm')) / (R('letter_full_from_mm') - R('letter_small_below_mm')), 0.0), 1.0); small = h < R('letter_center_run_below_mm')
    return dict(height=round(h, 1), pull=round(R('letter_pull_small_mm') + k * (R('letter_pull_mm') - R('letter_pull_small_mm')), 3), spacing=R('letter_small_spacing_mm') if small else R('satin_spacing_mm'), under='center' if small else None)

def signs(t, shape, bx, gnd):
    """What is no letter in a line of lettering (a colon, a dash, a full stop): every dot and every bar of it is one column. -> done"""
    lab, k = ndi.label(shape, np.ones((3, 3))); objs = []
    for j in range(1, k + 1):
        q = lab == j; a2 = q.sum() / PPM ** 2
        if a2 < R('speck_max_mm2'): continue
        if a2 < R('blob_min_mm2'): ys, xs = np.nonzero(q); objs.append(P.min_dot(xs, ys, (bx[0].start, bx[1].start))[0]); continue
        col, _ = one_column(q, ground=gnd, ext=1.0)
        if col is None: return False
        col['of'] = (bx, q); objs.append(P.moved(col, bx[1].start, bx[0].start))
    if objs: t.update(recipe='satin', objs=objs, why=f'{t["letter"]["ch"]} in "{t["letter"]["text"]}": one column for each of its parts'); t['letter']['by_strokes'] = True
    return bool(objs)

def model(path, out_dir, size_mm, plan_path, force=None, fig=None):
    """force: {thing id: 1 | 2} from the model's own check of an earlier pass (see `refill` below): 1 - one column left a hole
    in it, it is read as strokes; 2 - its strokes left one too, it is one fill. (Whether a column leaves a hole is seen only
    when everything is laid: a mark or an outline sewn on top covers what the column under it does not.)
    fig: what an earlier pass decided about a drawing in one colour (see step 0 and 3d0): it is sewn as tatami, and these are
    its areas. Without it the model of such a drawing ends at that decision and returns it as `refigure`."""
    force = force or {}
    t0 = time.time(); cv2.setRNGSeed(0); a = V.analyse(path, size_mm); H, W = a['lbl'].shape; geom.init(H, W); frame = None
    op = P.load_plan(plan_path, out_dir); asked_pic = op.get('picture') if isinstance(op, dict) and isinstance(op.get('picture'), dict) else {}
    while True:
        lbl = a['lbl']; rgb = [tuple(int(v) for v in x) for x in a['rgb']]; colors = [c for c, _, _ in a['order']]; art = lbl >= 0; M = {c: lbl == c for c in colors}
        lum = {c: 0.299 * rgb[c][0] + 0.587 * rgb[c][1] + 0.114 * rgb[c][2] for c in colors}
        ink = P.line_colour(M, colors, art); role = {P.hexof(rgb[c]): v for c, v in P.ROLE.items()}
        edge = None if OLD_INK else PE.find(M, colors, ink, art, asked_pic, rgb)      # the edge of a patch is closed with satin, drawn or not, around what is drawn (patchedge.py)
        if edge: edge = PE.lay(lbl, edge, final=frame is not None)
        if not edge or frame or edge['fit'] == (1.0, 0, 0): break
        sc, x_, y_ = edge['fit']                                    # the asked size is the size of the finished patch: the drawing is made smaller, or moved, until its border fits in
        if sc != 1.0: cv2.setRNGSeed(0); a = V.analyse(path, size_mm * sc)
        frame = (x_ / W, y_ / H, a['lbl'].shape[1] / W, a['lbl'].shape[0] / H); a = PE.fitted(a, edge['fit'], H, W)
    if frame and op is not None: op = P.plan_frame(op, frame)
    # ---- 0. the picture as a whole, before any part of it: what kind of drawing is this?
    #      A figure: one colour of thread on the cloth (a symbol, a flash drawing, a word). All of it is one surface to the
    #      eye, and a change of stitch type in it reads as a change of colour (satin shines and stands up, tatami is flat).
    #      So every connected shape of it is one object, sewn one way, and the whole figure is sewn in one texture (step 3d).
    #      An illustration: several colours, most often with a line colour that outlines them. Its things are told apart
    #      by colour and by the lines; the line colour is line work (satin) with solid areas in it.
    #      The judge may say which (plan: "picture": {"kind": "figure" | "illustration", "texture": "fill" | "satin"}).
    one = len(colors) == 1; figure = one and asked_pic.get('kind') != 'illustration'
    picture = dict(kind='figure' if figure else 'illustration', colours=len(colors), why=('the judge says so' if asked_pic.get('kind') in ('figure', 'illustration') and one else 'one colour of thread: one surface' if one else f'{len(colors)} colours' + (', one of them the line colour' if ink is not None else ', no line colour')))
    if ink is None and one: ink = colors[0]                        # a drawing in one colour is drawn with that colour
    if fig: picture = fig['picture']
    drawing = art
    if edge: lbl = edge['lbl']; art = lbl >= 0; M = {c: lbl == c for c in colors}; drawing = art | edge['zone']      # everything under the border ends below its middle
    _, PI = P.plan_parts(M, colors, lum, art, ink, bodies=not figure, areas=fig['areas'] if fig else None); pc, reg, roles = P.piece_table(PI, H, W)      # (in a figure every connected shape is one object; in an illustration a big shape of the line colour by itself is a body with line work on it)
    if op is None: P.write_pieces(out_dir, lbl, rgb, PI, pc, reg, roles, {})
    # ---- 1. lettering before anything else: a letter is not a shape. Every letter is one thing, whatever pieces it is drawn in, and goes to the part of the engine that knows how letters are built
    #      The judge who looks at the picture may say which words stand where, or that a place is no lettering (plan: "lettering"): that is taken as said, whether the program can read them or not
    told = op.get('lettering') if isinstance(op, dict) and isinstance(op.get('lettering'), list) else None; read_ = words_in(path, size_mm, M, art, told, rgb)
    words = [w for w in read_ if w['state'] in ('told', 'sure', 'likely')]; LL = np.zeros((H, W), np.int32); cells = []
    for w_, w in enumerate(words):
        for i_, q in enumerate(w['cells']): cells.append((w_, i_, w, q)); LL[q['ys'], q['xs']] = len(cells)
    if ink is not None and cells:
        li = (LL > 0) & M[ink]
        if li.any(): PI = dict(PI, line=PI['line'] & ~li, solid=PI['solid'] & ~li, alone=PI['alone'] & ~li)
    S = structure(PI, H, W); grounds = []; comp0 = PI['comp']; n0 = int(comp0.max()); plan_lost = []; stamped = None
    if op is not None and op.get('anchors'): op, plan_lost = P.plan_at(op, pc, n0)      # a stored plan speaks about places, not about the numbers of an earlier reading
    elif op is not None: stamped = P.plan_stamp(op, pc, M[ink] if ink is not None else np.zeros((H, W), bool)); op, plan_lost = P.plan_at(stamped, pc, n0)
    for o in (op or {}).get('objects', []) if ink is not None else []:      # a ground in the line colour that the judge names (dots in a row are not islands: the ground is laid whole and the dots go on it)
        if not isinstance(o, dict) or o.get('base') != 'line_colour': continue
        ids = [i for i in o.get('pieces', []) if isinstance(i, int) and not isinstance(i, bool) and 1 <= i <= len(roles)]; G = [i for i in ids if i <= n0]
        g = PI['line'] & np.isin(S['near'], G)                     # the line colour on its pieces, and each line that borders them to its far edge
        if g.any(): dd, ix = ndi.distance_transform_edt(~g, return_indices=True); g = PI['line'] & (dd <= S['d'][ix[0], ix[1]] + 1.5)
        if OLD_INK: g = g | np.isin(pc, [i for i in ids if i > n0])
        if g.any() or (o.get('dark_at') and not OLD_INK): grounds.append((g, o))
    joined = []
    if edge:                                                        # the ground of a patch is one thing, however many pieces the drawing on it leaves of it: all of its colour that reaches the edge
        at_ = np.unique(comp0[cv2.dilate(edge['cut'].astype(np.uint8), np.ones((5, 5), np.uint8)) > 0]); joined = [(edge['col'], [int(i) for i in at_ if i and PI['piece_col'][i] == edge['col']])]
    dotp = np.zeros(n0 + 1, bool)
    for p in PI['parts']:
        if p['dot']: dotp[np.unique(comp0[p['sl']][p['own']])] = True      # dots in a row on a ground of the line colour: each is a thing
    dotp[0] = False
    if ink is not None and not figure and not OLD_INK and (PI['line'] | PI['solid']).any():      # an illustration: what the line colour is used for, place by place
        PI = take_apart(PI, S, op, grounds, colors, ink, dotp, H, W, joined); S = structure(PI, H, W); grounds = []
    if grounds:                                                    # all the line colour on and around its pieces is that one area: no outline inside it or along it
        allg = np.logical_or.reduce([g for g, _ in grounds]); PI = dict(PI, solid=PI['solid'] | allg, line=PI['line'] & ~allg, alone=PI['alone'] & ~allg); S = structure(PI, H, W)
    ink_rows = []; ink_like = {}
    if OLD_INK and ink is not None and not figure and (PI['solid'].any() or PI['alone'].any()):      # which wide spots of the line colour are areas, and which only the thick part of a stroke (in a figure the objects were judged whole)
        PI, ink_like, ink_rows = ink_parts(PI, pc, n0, op, allg if grounds else None, H, W); S = structure(PI, H, W)
    rim_mm2 = 0.0
    if PI.get('roles'): ink_rows = PI['roles']['rows']
    if ink is not None and not PI.get('roles') and PI['solid'].any() and PI['line'].any():   # the solid dark areas are settled before anything is read: the line between such an area and the line work is drawn nowhere, so what of
        give = {}; ST.decompose(PI['line'], near=S['near'], ground=PI['solid'], give=give); tg = give.get('ground')      # the line work is its rim (no edge of its own on one side) or its narrow tail belongs to it
        if os.environ.get('LINES_DUMP'): np.savez_compressed(os.environ['LINES_DUMP'] + '.before.npz', net=PI['line'], terr=S['near'] - 1, solid=PI['solid'], alone=PI['alone'], rim=tg if tg is not None else np.zeros((H, W), bool))
        if tg is not None and tg.any(): rim_mm2 = float(tg.sum()) / PPM ** 2; PI = dict(PI, solid=PI['solid'] | tg, line=PI['line'] & ~tg); S = structure(PI, H, W)
    over_rows = []
    if OLD_INK and ink is not None and not figure and PI['solid'].any() and PI['line'].any() and not os.environ.get('NO_OVER_EDGE'):      # ... and an outline that runs into such an area along an edge of the drawing and out again runs on over its edge
        was = PI; PI, over_rows = outline_over_areas(PI, allg if grounds else None, H, W)
        if PI is not was: S = structure(PI, H, W)
    n, k, bgl = S['n'], S['k'], S['bgl']; line, near, dside = PI['line'], S['near'], S['d']; comp, piece_col = PI['comp'], PI['piece_col']
    tuck = R('tuck_under_fill_mm') * PPM; lap = R('lap_under_stroke_max_mm') * PPM; small = R('blob_min_mm2') * PPM ** 2; split = R('split_satin_max_width_mm'); lost_mm2 = 0.0
    notes = []; things = [None]; times = {}
    def add(**kw): kw.update(id=len(things), deps=set(), objs=[], on=0); things.append(kw); return kw
    def note(name, field, why): notes.append(dict(object=name, field=field, why=why))
    for nm, why in plan_lost: note(nm, 'pieces', why)
    # ---- 2. things. The judge's grouping first, then what is left: pieces of one colour joined through their own line work, or through what lies on them
    pt = np.zeros(bgl + 1, np.int32); taken = np.zeros(n + 1, bool); dark_ask = {}; top = 0; unused = set(); ground_ask = []; asks = {}
    of_letter = [0] * (len(cells) + 1); share = np.zeros((n + 1, len(cells) + 1)) if cells else None
    if cells: np.add.at(share, (comp.ravel(), LL.ravel()), 1)
    for k_, (w_, i_, w, q) in enumerate(cells, 1):                  # (letters that touch are one piece: it is the one's whose it is for the greater part, own_id says pixel by pixel)
        mine = [] if w['colour'] == ink else [int(i) for i in range(1, n + 1) if share[i, k_] > 0 and share[i, k_] >= share[i, 1:].max() and share[i, k_] > 0.3 * share[i].sum() and not taken[i]]
        t = add(kind='alone' if w['colour'] == ink else 'paint', col=w['colour'], pieces=mine, name_ko=f'글자 {q["ch"]}', letter=dict(ch=q['ch'], turn=q['turn'], word=w_, nth=i_, text=w['text'], known=LT.sew.known(q['ch']))); taken[mine] = True; pt[mine] = t['id']; of_letter[k_] = t['id']
    for j, o in enumerate(o for o in (op or {}).get('objects', []) if isinstance(o, dict)):
        name = o.get('name') or f'object {j + 1}'; typ = o.get('type'); ground = o.get('base') == 'line_colour' and ink is not None
        if o.get('base') and not ground: note(name, 'base', 'no ground in the line colour could be made of this: the entry is not used'); continue
        ask = dict(name=name, name_ko=o.get('name_ko'), asked=typ, wish='fill' if typ == 'fill' else 'satin' if typ in ('satin_band', 'split_satin', 'blob', 'strokes') else None,
                   direction=o.get('direction'), direction_fixed=bool(o.get('direction_fixed')), group=o.get('group'), layer=o.get('layer') if num(o.get('layer')) else None)
        if ask['layer'] is not None: top = max(top, ask['layer'])
        asks[id(o)] = ask
        ids = [i for i in o.get('pieces', []) if isinstance(i, int) and not isinstance(i, bool) and 1 <= i <= len(roles)]
        for i in o.get('pieces', []):
            if i not in ids: note(name, 'pieces', f'there is no piece {i} in this picture')
        if ground and PI.get('roles'): continue
        if ground: ground_ask.append((next(g for g, o2 in grounds if o2 is o), ask) if any(o2 is o for _, o2 in grounds) else None); continue
        for c in sorted(set(int(piece_col[i]) for i in ids if i <= n)):
            mine = [i for i in ids if i <= n and piece_col[i] == c and not taken[i]]
            if mine: t = add(kind='paint', col=c, pieces=mine, **ask); taken[mine] = True; pt[mine] = t['id']
        if not PI.get('roles'): dark_ask.update({i: ask for i in ids if i > n})
        unused |= {f for f in ('details', 'with_dark_shapes_on', 'knocked_out_by') if o.get(f) not in (None, 'default')}
    for f in sorted(unused): note(None, f, 'not used any more: a mark always lies on what it is drawn on, a solid dark area is always cut out of what is under it')
    for c, ids, dot in group_pieces(comp, near, line, n, piece_col, colors, ink, taken, dotp, H, W, joined): t = add(kind='paint', col=c, pieces=ids, **({'dot': True} if dot else {})); pt[ids] = t['id']
    for j in range(1, k + 1): pt[n + j] = add(kind='solid', col=ink, pieces=[])['id']
    own_id = pt[S['lab']]; terr = pt[near]; al, ka = ndi.label(PI['alone']); RO = PI.get('roles'); part = PI['part'] if RO else np.zeros((H, W), np.int32)
    if RO:
        own_id[part > 0] = 0                                        # (a mark is a mark, whichever way it is read)
        for j, r in enumerate(RO['areas'], 1):                      # what the judge said about a dark place goes to the area it became
            t = things[pt[n + j]]; t.update(declared=r['declared']); t.update({f: v for f, v in (asks.get(id(r['obj'])) or {}).items() if v is not None})
    if ka: first = len(things); [add(kind='alone', col=ink, pieces=[]) for _ in range(ka)]; own_id[al > 0] = al[al > 0] + first - 1; terr[al > 0] = own_id[al > 0]
    for j, way in ink_like.items(): things[first + j - 1]['like_ink'] = way      # (sewn like the like parts around it: see ink_parts)
    if cells: lt_ = LL > 0; own_id[lt_] = np.array(of_letter, own_id.dtype)[LL[lt_]]; terr[lt_] = own_id[lt_]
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
        LN = read_lines(net, terr, PI['solid'], H, W, *((RO['tag'], RO['front']) if RO else ())); lobjs = LN['objs']; sa, sb, who = LN['sa'], LN['sb'], LN['who']; thin = LN['as_run']; run_area |= thin
        net &= ~LN['to_ground']; own_id[LN['to_ground']] = terr[LN['to_ground']]
        sep = net & (sa != sb); info_ink = dict(LN['info'], rim_to_solid_mm2=round(rim_mm2 + float(LN['to_ground'].sum()) / PPM ** 2, 1)); gone = set(); tid = np.zeros(len(lobjs) + 1, np.int32)
        is_mark = np.array([False] + [o['sep'] < 0.5 for o in lobjs]); ml, km = ndi.label(net & is_mark[who])
        for j, sl in enumerate(ndi.find_objects(ml), 1):            # marks that hang together are judged together: columns, or - a chunk, or wider than a satin goes - one fill on top of what it lies on
            q1 = ml[sl] == j; ks = [int(v) - 1 for v in np.unique(who[sl][q1])]; sat = [lobjs[v] for v in ks if lobjs[v]['kind'] == 'satin' and not lobjs[v].get('dot')]
            if not sat: continue
            tot = sum(poly_mm2(o) for o in sat); stub = stub_mm2(sat, lobjs); widest = max(o['width'] for o in sat)
            wish = {dark_ask[int(v)]['wish'] for v in np.unique(pc[sl][q1]) if int(v) in dark_ask} - {None}      # what the judge said about a dark piece of it
            why = (f'a column of it would be {widest:.1f} mm wide, more than a split satin goes' if widest > split else 'the judge asked for a fill' if wish == {'fill'} else
                   f'{stub / tot:.0%} of it would be columns shorter than two widths: a chunk, not strokes' if len(sat) >= 2 and stub > R('stroke_stub_max_share') * tot and 'satin' not in wish and has_room(q1) else None)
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
    if RO and RO['marks']:                                          # the marks that are satins by themselves: read apart from the contour, which runs past them; their edge beside it goes on under it
        cands = []; U = np.zeros((H, W), bool); uid = np.zeros((H, W), np.int32); k3 = geom.ell(2 * R('tuck_under_fill_mm'))
        for j, r in enumerate(RO['marks'], 1):
            bx = crop(r['box'], int(R('tuck_under_fill_mm') * PPM) + 14, H, W); q = part[bx] == j
            if not q.any(): continue
            read = q | ((cv2.dilate(q.astype(np.uint8), k3) > 0) & net[bx]); r.update(id=j, bx=bx, read=read, q=q); cands.append(r); U[bx] |= read; uid[bx][read & (uid[bx] == 0)] = j
        res = strokes_of(U, uid, cands, H, W)[0] if cands else {}; inked = net | (part > 0) | PI['solid']; over = [r for r in cands if IP.covers(res[r['id']][0], r['bx'], inked) > R('cover_max_mm2')]
        if over:                                                    # its edge under the contour leads round something else that is drawn there: read without that edge
            U[:] = False; uid[:] = 0
            for r in over: r['read'] = r['q']; U[r['bx']] |= r['q']; uid[r['bx']][r['q']] = r['id']
            res.update(strokes_of(U, uid, over, H, W)[0])
        for r in cands:
            mine, hard, soft, left = res[r['id']][:4]; host = int(pt[r['host']]); col = None; ask = asks.get(id(r['obj'])) or {}
            if hard or soft or not any(o['kind'] == 'satin' for o in mine):
                col, _ = one_column(r['read'])
                if col is not None: col['of'] = (r['bx'], r['read']); mine = [P.moved(col, r['bx'][1].start, r['bx'][0].start)]
            t = marks[('part', r['id'])] = add(kind='mark', col=ink, pieces=[], host=host, own=True, **{f: v for f, v in ask.items() if f in ('name', 'name_ko', 'asked', 'wish', 'group')}); t['objs'] = mine; mark_id[r['bx']][r['q']] = t['id']; t['left'] = 0.0 if col is not None else left
            if any(o['kind'] == 'net' for o in mine): run_area[r['bx']] |= r['q'] & (cv2.fillPoly(np.zeros((H, W), np.uint8), [o['poly'] for o in mine if o['kind'] == 'satin'], 1)[r['bx']] == 0)
    if dark.any(): dm = dark > 0; net &= ~dm; sep = sep & ~dm; thin = thin & ~dm; run_area &= ~dm; terr[dm] = dark[dm]; own_id[dm] = dark[dm]; mark_id[dm] = 0      # ... and is that area's own from here on: its fill covers it
    oth = np.where(terr == sa, sb, sa)                              # the thing across the stroke
    for t in list(marks.values()) + ([outline] if outline else []):
        sl = ndi.find_objects((mark_id == t['id']).astype(np.uint8))[0] if (mark_id == t['id']).any() else None
        kinds = {o['kind'] for o in t['objs']}; t['area'] = float((mark_id == t['id']).sum()) / PPM ** 2
        if sl is not None: t['bx'] = crop(sl, 2, H, W); t['shape'] = mark_id[t['bx']] == t['id']
        if t['kind'] == 'mark':
            t['recipe'] = 'none' if not kinds else 'fill' if kinds == {'fill'} else 'run' if kinds == {'net'} else 'strokes'
            t['why'] = {'none': 'smaller than one stitch: not sewn' if t['area'] > 0 else 'nothing of it is a mark of its own: it is sewn with the line work around it', 'fill': '; '.join(t.get('as_fill', [])) + ': one fill on top of what it lies on', 'run': 'thinner than a satin: run lines along it',
                        'strokes': 'strokes on one thing: a satin column along each, under the stroke it stops at'}[t['recipe']]
            if t.get('own') and t['objs']: t['why'] = 'a mark that lies along a contour or runs out at the edge of the thing: a satin of its own on it, the contour laid over its edge'
    if outline is not None: mark_id[mark_id == outline['id']] = 0  # mark_id: marks only
    # what the judge says about a dark piece or a ground goes to the dark area it became (line work is read as strokes; a wish
    # for a fill was heard above). Dark areas that touch are one area, so several entries can name one: it is the ground the
    # judge declared, if one of them is that (things lie on it), else what most of it was called.
    said = {}
    for i, ask in dark_ask.items():
        v = own_id[pc == i]; v = v[v > 0]
        if len(v): said.setdefault(int(np.bincount(v).argmax()), []).append((False, len(v), ask))
    for ga in ground_ask:
        if ga is None: continue
        v = own_id[ga[0]]; v = v[v > 0]
        for i in np.unique(v) if len(v) else []:
            if things[int(i)]['kind'] == 'solid': said.setdefault(int(i), []).append((True, int((v == i).sum()), ga[1]))
    for i, asks in said.items():
        asks.sort(key=lambda a: a[:2], reverse=True); things[i]['declared'] = asks[0][0]
        for _, _, ask in asks:
            for f, val in ask.items(): things[i].setdefault(f, val)
    line_layer = (op or {}).get('line_work', {}).get('layer') if op else None; line_layer = line_layer if num(line_layer) else top + 1
    tsl = ndi.find_objects(terr, len(things) - 1); nT = len(things); times['things'] = time.time() - t0
    # ---- the edge of every thing: how much of it lies under line work (its outline, the marks on it), and how much touches which other thing
    lw = (line | (part > 0)) & (own_id == 0); edge_all = np.zeros(nT); edge_lw = np.zeros(nT); contact = {}
    for a_, b_, la, lb in ((own_id[:, :-1], own_id[:, 1:], lw[:, :-1], lw[:, 1:]), (own_id[:-1], own_id[1:], lw[:-1], lw[1:])):
        for x, y, ly in ((a_, b_, lb), (b_, a_, la)):
            m = (x > 0) & (y != x); np.add.at(edge_all, x[m], 1); np.add.at(edge_lw, x[m & ly], 1); m &= y > 0
            if m.any():
                uq, cn = np.unique(x[m].astype(np.int64) * nT + y[m], return_counts=True)
                for k_, v in zip(uq, cn): kk = (int(k_ // nT), int(k_ % nT)); contact[kk] = contact.get(kk, 0) + int(v)
    def lies_on(y, x):
        """A thing of colour y lies on the dark area x that it touches (an eye on a black head, dots on a dark ground): sewn
        after it, on top of it. Or it lies beside it (a belt next to a black hand): sewn before it and tucked under it, like
        under any line work. On it: that area is most of what is around it, or the judge declared the area a ground and put
        the thing above it."""
        ty, tx = things[y], things[x]
        return contact.get((y, x), 0) >= 0.5 * edge_all[y] or bool(tx.get('declared') and ty.get('layer') is not None and tx.get('layer') is not None and ty['layer'] > tx['layer'])
    solids_at = {}
    for (y, x), v in contact.items():
        if things[x]['kind'] != 'solid': continue
        edge_lw[y] += v                                             # a dark area of the line colour is line work too: it is sewn after the colours and covers their edge
        if things[y]['kind'] == 'paint': solids_at.setdefault(y, []).append(x)
    def to_fill(t, why, must=False):
        if t.get('recipe') in ('strokes', 'run') and t.get('trial'): run_area[t['bx']] &= ~t['trial'][2]
        t.update(recipe='fill', why=why, objs=[], must=must)
    def as_strokes(t, why):
        mine, left, run = t['trial']; sat = any(o['kind'] == 'satin' for o in mine)
        t.update(recipe='strokes' if sat else 'run', objs=mine, left=left, must=False, why=why if sat else 'thinner than a satin: run lines along it'); run_area[t['bx']] |= run
    def columns_instead(t, why):
        """A fill that was never tried as columns (a body: mostly wider than a plain satin) is sewn as columns after all,
        because the things like it are: one column if one covers it, else its strokes if they are good ones. -> done"""
        bx = t['bx']; col, _ = one_column(t.get('full', t['shape']), ground=t['gnd'], ext=1.0)
        if col is not None and col['width'] <= t['wmax']:
            col['of'] = (bx, t.get('full', t['shape'])); t.update(recipe='satin', objs=[P.moved(col, bx[1].start, bx[0].start)], must=False, why=why); return True
        U = np.zeros((H, W), bool); uid = np.zeros((H, W), np.int32); U[bx] |= t['read']; uid[bx][t['read']] = t['id']
        res, _, as_run = strokes_of(U, uid, [t], H, W); mine, hard, soft = res[t['id']][:3]
        if hard or soft or not any(o['kind'] == 'satin' for o in mine): return False
        t['trial'] = (mine, res[t['id']][3], as_run[bx] & t['shape']); as_strokes(t, why); return True
    def surface(t, own):
        """Is a thing of colour the surface that other things lie on? It goes round them; filled in, much of it is wider than a plain satin goes; and by itself it is not drawn in one width, like the lines
        of a line drawing are. -> (how many lie on it, width in mm with them, share of it wider than a plain satin) or None"""
        full = ndi.binary_fill_holes(own | (terr[t['bx']] == t['id'])); on = np.unique(own_id[t['bx']][full & ~own]); on = [int(i) for i in on if i and i != t['id'] and things[int(i)]['kind'] in ('paint', 'alone', 'solid')]
        if not on or t['widest'] < R('line_swell_ratio') * max(narrowest(own), 0.1): return None
        wide_ = 2 * float(edt(np.pad(full, 1)).max()) / PPM; body = float(cv2.morphologyEx(np.pad(full.astype(np.uint8), 1), cv2.MORPH_OPEN, geom.ell(R('satin_max_width_mm'))).sum()) / max(float(full.sum()), 1.0)
        return (len(on), wide_, body) if wide_ > R('satin_max_width_mm') and body >= R('body_min_share') else None
    def with_small(t, shape):
        """The shape with the holes closed that small things lying on it make in it (detail_on_top_max_mm wide at most, and no long gap): they are sewn on top of it, so it goes through under them.
        Cloth that shows through a hole stays open. -> (shape, the things)"""
        hole = ndi.binary_fill_holes(shape) & ~shape; lab, k = ndi.label(hole); out = shape; on = set()
        for j in range(1, k + 1):
            q = lab == j; ids = [int(i) for i in np.unique(own_id[t['bx']][q]) if i and i != t['id']]
            if not ids or any(things[i]['kind'] not in ('paint', 'alone', 'solid') for i in ids) or (lbl[t['bx']][q] < 0).any(): continue
            ys, xs = np.nonzero(q); a, b = sorted(v + 1 for v in cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32))[1])
            if a <= R('detail_on_top_max_mm') * PPM and b <= R('blob_max_aspect') * a: out = out | q; on |= set(ids)
        return out, on
    def judge_strokes(cands, col):
        """The things of one colour that no single column covers, read as strokes together.
        A ground (the line work of the drawing lies on it and around it) is flat under those lines: a fill - unless it is
        bands no wider than a plain satin: every part of it one band (a border, a stripe, rows cut by lines), or long
        bands that meet (a ring with a stem); or the judge asked for satin and the columns along it are good ones; or it
        is too thin for a fill to lie in.
        A shape by itself (a letter, a drawing on the cloth) is its strokes if they are good ones; if they are not, it is a
        fill where a fill has room and strokes all the same where it has none."""
        U = np.zeros((H, W), bool); uid = np.zeros((H, W), np.int32)
        for t in cands: U[t['bx']] |= t['read']; uid[t['bx']][t['read']] = t['id']
        res, info, as_run = strokes_of(U, uid, cands, H, W)
        for t in cands:
            mine, hard, soft, left, n_str, wide, band = res[t['id']]; t['trial'] = (mine, left, as_run[t['bx']] & t['shape'])
            if t.get('letter') and any(o['kind'] == 'satin' for o in mine): as_strokes(t, f'the letter {t["letter"]["ch"]} of "{t["letter"]["text"]}", drawn in a way its usual strokes do not explain: satin columns along the strokes it is drawn with')
            elif hard: t['why_not_strokes'] = hard; t['hard'] = True
            elif t['ground']:
                if soft is None and n_str <= 1 and wide <= t['wmax']: as_strokes(t, 'one band along it' if len(mine) == 1 else 'every part of it is one band: a column along each')
                elif soft is None and wide <= t['wmax'] and band >= R('band_min_share'): as_strokes(t, f'long bands ({band:.0%} of it is strokes many times as long as wide): a satin column along each')
                elif soft is None and (t.get('asked') == 'strokes' or t.get('wish') == 'satin'): as_strokes(t, 'satin columns along its strokes, as the judge asked')
                elif not t['can_fill']: as_strokes(t, 'too thin for a fill to lie in: satin columns along it')
                else: t['why_not_strokes'] = soft or (f'a band {wide:.1f} mm wide, more than a plain satin goes' if n_str <= 1 else f'{n_str} strokes meet in it, short ones: an area, not bands')
            elif soft is None: as_strokes(t, 'satin columns along its strokes')
            elif not t['room']: as_strokes(t, 'no fill has room in it: satin columns along its strokes')
            else: t['why_not_strokes'] = soft
        return info
    times['lines'] = time.time() - t0
    # ---- 3c. things of colour (and standalone dark pieces)
    pend = {}; infos = {}
    for t in [t for t in things[1:] if t['kind'] in ('paint', 'alone')]:
        sl = tsl[t['id'] - 1]
        if sl is None: t.update(recipe='none', why='no pixel of it is left', area=0.0); continue
        bx = crop(sl, 14, H, W); own = own_id[bx] == t['id']; t['above'] = outline is not None and t.get('layer') is not None and t['layer'] > line_layer
        on_dark = [x for x in solids_at.get(t['id'], ()) if lies_on(t['id'], x)]; beside = [x for x in solids_at.get(t['id'], ()) if x not in on_dark]
        nc = near[bx]
        if t['above']: shape = own.copy()                           # sewn on top of the line work: its own size
        elif on_dark: shape = (terr[bx] == t['id']) & ~sep[bx]      # it lies on a dark area and is sewn after the line colour: its own size and the marks on it
        else:
            shape = (terr[bx] == t['id']) & (~sep[bx] | (dside[bx] <= tuck))      # its own pixels, the marks on it, and a tuck under its outline
            if beside:                                              # ... and under a dark area beside it, which is sewn after it like the rest of the line colour
                d_, ix = ndi.distance_transform_edt(~own, return_indices=True); zone = np.isin(own_id[bx], beside) & (d_ <= tuck); shape = shape | zone; nc = np.where(zone, nc[ix[0], ix[1]], nc)
        ys, xs = np.nonzero(own); ra, rb = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32))[1] if len(ys) else (0, 0)
        de = edt(np.pad(own, 1))[1:-1, 1:-1]; sk = skeletonize(own); widest = 2 * float(de.max()) / PPM; under = float(edge_lw[t['id']]) / max(float(edge_all[t['id']]), 1.0)
        t.update(bx=bx, shape=shape, area=float(own.sum()) / PPM ** 2, widest=widest, typ=mid_width(own), aspect=(max(ra, rb) + 1) / (min(ra, rb) + 1),
                 room=widest >= R('fill_min_width_mm') and has_room(own), under_lines=under, ground=not t['above'] and under >= R('ground_edge_share'))
        # a ground can be a fill where a fill can lie: with the marks on it, it is at least fill_narrow_part_mm wide along most of its length
        ds = edt(np.pad(shape, 1))[1:-1, 1:-1]; ss = skeletonize(shape); t['can_fill'] = t['room'] or (t['ground'] and ss.any() and 2 * float(np.median(ds[ss])) / PPM >= R('fill_narrow_part_mm'))
        # a band under line work is a satin up to the width of a plain satin (beyond that it is a flat area), unless the judge asked for a split one; a shape by itself up to the width of a split satin
        t['wmax'] = split if not t['ground'] or t.get('asked') == 'split_satin' or not t['can_fill'] else R('satin_max_width_mm')
        t['read'] = shape; t['gnd'] = gnd = None if t['above'] or on_dark else sep[bx]      # (where it is cut off by a line it goes on under that line)
        if t.get('letter'):
            if t['letter']['known'] and not force.get(t['id']) and letter_columns(t, shape, bx, split): continue
            if not t['letter']['known'] and signs(t, shape, bx, gnd): continue
            if t['typ'] <= split: t['why_not_one'] = t.get('why_not_letter') or ('its strokes left a hole' if force.get(t['id']) else 'no letter with strokes'); pend.setdefault(t['col'], []).append(t); continue      # read as strokes like any other shape: lettering is satin
        if tiny(t, own, bx): continue
        full, on = with_small(t, shape)
        if on: t['carries'] = on; t['full'] = full; t['read'] = full
        if t.get('wish') == 'fill': to_fill(t, 'the judge asked for a fill', True); continue
        if force.get(t['id'], 0) >= 2: to_fill(t, 'satin columns along it left a hole: one fill', True); continue
        if t['widest'] > split: to_fill(t, f'{t["widest"]:.1f} mm across at its widest: more than a split satin goes', True); continue
        # a body: so much of it is wider than a plain satin goes that columns along it would be split satins meeting in fans. A fill - unless the judge asked for a split satin
        t['body'] = float(cv2.morphologyEx(np.pad(own.astype(np.uint8), 1), cv2.MORPH_OPEN, geom.ell(R('satin_max_width_mm'))).sum()) / max(float(own.sum()), 1.0) if widest > R('satin_max_width_mm') else 0.0
        if t.get('like_ink') == 'area': to_fill(t, 'the strokes like it around it are areas: a fill like them'); continue
        if t['body'] >= R('body_min_share') and t.get('asked') != 'split_satin' and t.get('like_ink') != 'strokes': to_fill(t, f'{t["body"]:.0%} of it is wider than a plain satin goes: a body, not strokes'); continue
        def wide(col): return f'a band {col["width"]:.1f} mm wide under line work, more than a plain satin goes: a flat area' if col['width'] > t['wmax'] else None
        def whole():
            col, why = one_column(shape, ground=gnd, ext=1.0); cov = shape
            if on and not (col is not None and col.get('ring') and col['width'] <= R('patch_edge_mm')): col, why = one_column(full, ground=gnd, ext=1.0); cov = full      # (a ring as thin as a line round a small thing stays a ring)
            if col is not None and wide(col): col, why = None, wide(col)
            if col is not None: col['of'] = (bx, cov); t.update(recipe='satin', objs=[P.moved(col, bx[1].start, bx[0].start)], why='one column covers it')
            else: t['why_not_one'] = why + (('; ' + t['why_not_one']) if t.get('why_not_one') else '')
            return col is not None
        def per_piece():                                            # a band cut into rows by lines: one column per row, or none
            cols = []; slivers = np.zeros((H, W), bool)
            for i in t['pieces']:
                qi = shape & (nc == i)
                if qi.sum() < small:
                    if qi.sum() >= R('speck_max_mm2') * PPM ** 2: ys, xs = np.nonzero(qi); cols.append(P.min_dot(xs, ys, (bx[0].start, bx[1].start))[0])
                    continue
                c1, w1 = one_column(qi, ground=gnd, ext=1.0)
                if c1 is not None and wide(c1): c1, w1 = None, wide(c1)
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
        # what the stroke maker reads: the shape - or, of a band the judge named row by row, its rows apart (a row with a corner in it is still one band)
        if many and t.get('wish') == 'satin' and t.get('asked') != 'strokes':
            pid = np.where(np.isin(nc, t['pieces']), nc, 0); t['read'] = shape & ~((pid > 0) & (ndi.minimum_filter(np.where(pid > 0, pid, pid.max() + 1), 3) != ndi.maximum_filter(pid, 3)))
        if force.get(t['id'], 0) == 1: tries = []; t['why_not_one'] = 'one column left a hole in it'
        if any(f() for f in tries): continue
        got = surface(t, own)                                       # what lies on a surface does not divide it: the drum behind the clothes in it is no net of strokes round them
        if got: t['body'] = got[2]; to_fill(t, f'{got[0]} things lie on it: with them it is a surface, {got[1]:.1f} mm wide; one fill under them'); continue
        t.setdefault('why_not_one', 'no column fits it'); pend.setdefault(t['col'], []).append(t)
    for c, cands in pend.items():
        infos[c] = judge_strokes(cands, c)
        for t in cands:
            if t.get('recipe'): continue
            if not t['can_fill'] and not t['trial'][0] and P.is_blob(t['shape']):      # a dot too thin for a stitch across it: there is no fill in it either
                ys, xs = np.nonzero(t['shape']); t.update(recipe='dot', objs=[P.min_dot(xs, ys, (t['bx'][0].start, t['bx'][1].start))[0]], why='a dot too narrow for a stitch across it: sewn as the smallest sewable dot'); continue
            to_fill(t, f'{t["why_not_one"]}; {t["why_not_strokes"]}: one fill' + (' under the lines drawn on it and around it' if t['ground'] and not t.get('hard') else ''), bool(t.get('hard')))
    for f, v in info_ink.items(): infos.setdefault(ink, {}); infos[ink][f] = infos[ink].get(f, 0) + v if f in infos[ink] and num(infos[ink][f]) else v
    times['colours'] = time.time() - t0
    for w_ in {t['letter']['word'] for t in things[1:] if t.get('letter')}:      # a word is sewn one way: if a letter of it is too heavy for satin all of it is a fill
        v = [t for t in things[1:] if t.get('letter') and t['letter']['word'] == w_ and t.get('recipe') not in (None, 'none')]; f = [t for t in v if t['recipe'] == 'fill']
        if f and any(t['typ'] > split for t in f):
            for t in v:
                if t['recipe'] != 'fill': to_fill(t, f'the word "{t["letter"]["text"]}" has letters too heavy for satin: all of it is sewn the same way', True); t['letter']['by_strokes'] = False
    # ---- 3d. like things decide together. What the judge named is alike where the judge says so (one group); what nobody
    #      named is alike if it is alike in colour, size and shape, or stands next to its like (letters of a word).
    #      Their way is one that all of them can be sewn in: satin if one of them is a shape by itself with no room for a
    #      fill (and a split satin spans the others); satin too if the greater part of them, by area, is satin and one column goes
    #      along each of the rest; else, if one of them has to be a fill, all of them are fills.
    par = list(range(nT))
    def find(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    like = lambda x, y, r: max(x, y) <= r * min(x, y)
    by_strokes = lambda t: bool(t.get('letter') and t['letter'].get('by_strokes'))      # (letters are sewn like no other shape, and no shape like a letter)
    cand = [t for t in things[1:] if t['kind'] in ('paint', 'alone') and t.get('recipe') not in (None, 'none') and t['area'] >= R('blob_min_mm2') and not t.get('letter')]
    far = lambda x, y: abs(math.log(max(x, 1e-6) / max(y, 1e-6))); wide_like = lambda u, v: like(u['widest'], v['widest'], R('group_shape_ratio')) and like(u['typ'], v['typ'], R('group_shape_ratio')); links = []
    for x in range(len(cand)):
        for y in range(x + 1, len(cand)):
            u, v = cand[x], cand[y]
            if u.get('group') and u.get('group') == v.get('group'): par[find(u['id'])] = find(v['id'])
            elif 'name' not in u and 'name' not in v and u['col'] == v['col'] and not u.get('dot') and not v.get('dot') and like(u['area'], v['area'], R('group_area_ratio')) and wide_like(u, v) and like(u['aspect'], v['aspect'], R('group_shape_ratio')):
                links.append((sum(far(u[f], v[f]) for f in ('area', 'widest', 'typ', 'aspect')) / 4, u['id'], v['id']))
    for c in sorted({t['col'] for t in cand}):                      # neighbours of one colour and one width read as one figure, whatever their size (stripes of a face, letters of a word)
        ids = [t['id'] for t in cand if t['col'] == c and 'name' not in t and not t.get('dot')]
        if len(ids) < 2: continue
        for (x, y), g in gaps(own_id, ids, nT).items():
            u, v = things[x], things[y]
            if g <= max(u['typ'], v['typ']) * PPM and wide_like(u, v): links.append(((far(u['widest'], v['widest']) + far(u['typ'], v['typ'])) / 2, x, y))
    fam = {t['id']: [t] for t in cand if 'name' not in t}
    for _, x, y in sorted(links):                                   # the nearest first, and only while all of a group are alike in width: a row of small steps does not lead from a belt to a dome
        a_, b_ = find(x), find(y)
        if a_ != b_ and all(wide_like(u, v) for u in fam[a_] for v in fam[b_]): par[a_] = b_; fam[b_] = fam[b_] + fam.pop(a_)
    # ---- 3d0. a figure (a drawing in one colour) is sewn in one texture: the one that can sew all of it.
    #      Satin, if every object of it can be sewn along its strokes (bands of steady width, no mass in it wider than a
    #      split satin goes: a word, a line drawing). If one object cannot, the whole figure is tatami: every object is one
    #      fill, tips and narrow parts included, all in one grain - also the objects that could have been satin by themselves.
    #      Only a hairline (thinner than figure_line_below_mm: no fill is sewn in it) is a line, a run line: not a second
    #      texture by choice but because nothing else can be sewn there; things alike stay alike in this too.
    #      The model of a figure that is tatami is made again with its areas given (fig): this pass ends here.
    if figure and not fig:
        figs = [t for t in things[1:] if t['kind'] in ('paint', 'alone') and t.get('recipe') in ('fill', 'satin', 'strokes') and not t.get('letter')]      # (lettering is satin whatever the rest is)
        A = sum(t['area'] for t in figs); F = [t for t in figs if t['recipe'] == 'fill']; Af = sum(t['area'] for t in F); must = [t for t in F if t.get('must')]
        wide = sorted((t for t in figs if t['widest'] > R('satin_max_width_mm') and not t.get('must')), key=lambda t: -t['widest'])      # (a split satin is no plain surface: needle points in it, like a tatami)
        want = asked_pic.get('texture') if asked_pic.get('texture') in ('fill', 'satin') else None
        tex = want or ('fill' if must or wide or (figs and Af >= R('figure_fill_min_share') * A) else 'satin')
        why = ('the judge asked for it' if want else f'{len(must)} of its {len(figs)} objects cannot be satin: ' + '; '.join(dict.fromkeys(t['why'] for t in must[:3])) if must else
               f'{len(wide)} of its {len(figs)} objects are wider than a plain satin goes (up to {wide[0]["widest"]:.1f} mm): a split satin has needle points in it like a tatami, so the whole figure is tatami' if wide else
               f'{Af / max(A, 1e-9):.0%} of it is bodies: mostly wider than a plain satin goes') if tex == 'fill' else 'every object of it is strokes that plain satin columns go along' if figs else 'nothing but lettering: satin'
        if tex == 'satin':
            for t in F:
                was = dict(sewn_as='fill', why=t['why']); w_ = 'the drawing is one figure in one colour, sewn in one texture: satin columns along its strokes like the rest of it'
                done = not t.get('must') and not t.get('trial') and columns_instead(t, w_)      # (a body that was never read as strokes may be good strokes; one whose strokes were read and are not good ones is hard to sew in satin)
                if done: t['alone'] = was
                else: tex = 'fill'; why = f'{t.get("name") or "thing " + str(t["id"])} cannot be sewn along its strokes ({was["why"]}): the whole figure is tatami' + (' (the judge asked for satin)' if want else ''); break
        picture.update(texture=tex, texture_why=why, objects=len(figs))
        if tex == 'fill':
            def narrow(t):                                          # too thin for a fill: less than half of it is as wide as the thinnest line a fill is sewn in
                if t.get('dot') or t['area'] < R('blob_min_mm2'): return True
                if 'thin' not in t: own = own_id[t['bx']] == t['id']; t['thin'] = float(cv2.morphologyEx(np.pad(own.astype(np.uint8), 1), cv2.MORPH_OPEN, geom.ell(R('figure_line_below_mm'))).sum()) < R('figure_area_min_share') * float(own.sum())
                return t['thin']
            grp = {}
            for t in figs: grp.setdefault(find(t['id']), []).append(t)
            areas = np.zeros((H, W), bool); n_area = 0
            for g in grp.values():
                lines = any(narrow(t) for t in g) and not any(t.get('must') for t in g)      # things alike, one of them too thin for a fill: all of them stay lines
                for t in g:
                    if not lines and not narrow(t): areas[t['bx']] |= own_id[t['bx']] == t['id']; n_area += 1
            picture.update(areas=n_area)
            return dict(refigure=dict(areas=areas, picture=picture), refill={})
    gs = {}
    for t in cand: gs.setdefault(find(t['id']), []).append(t)
    for g in gs.values():
        f = [t for t in g if t['recipe'] == 'fill']
        if not f or len(f) == len(g): continue
        if any(not t['can_fill'] for t in g):                       # one of them cannot be a fill: the others are sewn as strokes too, where strokes can be sewn at all
            for t in f:
                if t.get('must') or t.get('body', 0.0) >= R('body_min_share'): continue      # (a surface stays a surface)
                was = dict(sewn_as='fill', why=t['why']); why = 'things like it are satin and cannot be fills: satin columns along it, like them'
                if t.get('trial'):
                    if any(o['kind'] == 'satin' for o in t['trial'][0]): t['alone'] = was; as_strokes(t, why)
                elif columns_instead(t, why): t['alone'] = was
        else:                                                       # the greater part decides, if the rest can follow: a belt that is one satin band after another keeps its two wider ends satin (one column along each, split where it is wide)
            As, Af = sum(t['area'] for t in g if t['recipe'] != 'fill'), sum(t['area'] for t in f); cols = {}
            if As > Af and not any(t.get('must') or t.get('trial') for t in f):
                for t in f:
                    col, _ = one_column(t.get('full', t['shape']), ground=t['gnd'], ext=1.0); cols[t['id']] = col if col is not None and col['width'] <= t['wmax'] else None
                    if cols[t['id']] is None: break
            if cols and all(c is not None for c in cols.values()):
                for t in f: col, bx = cols[t['id']], t['bx']; col['of'] = (bx, t.get('full', t['shape'])); t.update(alone=dict(sewn_as='fill', why=t['why']), recipe='satin', objs=[P.moved(col, bx[1].start, bx[0].start)], must=False, why=f'most of what is like it is satin ({As:.0f} of {As + Af:.0f} mm2) and one column goes along it: sewn like them')
                continue
            for t in g:
                if t['recipe'] != 'fill': t['alone'] = dict(sewn_as=t['recipe'], why=t['why']); to_fill(t, f'things like it ({f[0].get("name") or "thing " + str(f[0]["id"])}) have to be fills: sewn the same way')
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
            bx = t['bx']; col, _ = one_column(t.get('full', t['shape']), thin_pct=90)
            if col is not None: t.update(alone=dict(sewn_as='run', why=t['why']), recipe='satin', objs=[P.moved(col, bx[1].start, bx[0].start)], why='things like it are thin satins: sewn the same way'); run_area[bx] &= ~t['shape']
    unsewable = 0
    for t in things[1:]:
        if t.get('wish') == 'satin' and t.get('recipe') == 'fill': note(t.get('name'), 'type', f'asked for {t.get("asked")}, sewn as a fill: {t["why"]}')
        if t.get('wish') == 'satin' and t['kind'] == 'solid': note(t.get('name'), 'type', f'asked for {t.get("asked")}: no clean satin columns run along this dark area (or it touches one that is a fill): it is a fill')
        ok = [o for o in t['objs'] if sewable(o)]; unsewable += len(t['objs']) - len(ok); t['objs'] = ok      # nothing goes to Ink/Stitch that it would refuse: one refused object stops the whole file
        for o in t['objs']:
            if 'bpts' not in o: P.finish(o, H, W)
    for t in things[1:]:
        if t.get('letter'):
            if 'sewing' not in words[t['letter']['word']]: words[t['letter']['word']]['sewing'] = word_sewing(words[t['letter']['word']])
            for j, o in enumerate(t['objs']): o['word'] = (t['letter']['word'], t['letter']['nth'], j); o['sew'] = words[t['letter']['word']]['sewing']
    sol = []
    for t in things[1:]:
        if t['kind'] != 'solid': continue
        t.update(recipe='fill', why='an object of a figure in one colour that is sewn as tatami: one fill, its tips and narrow parts included' if fig else 'a dark area that no satin goes along (too wide, or not strokes): a fill of its own, cut out of what is under it', area=float((own_id == t['id']).sum()) / PPM ** 2)
        sl = tsl[t['id'] - 1] if t['id'] - 1 < len(tsl) else None
        if sl is None or t['area'] < R('blob_min_mm2'): continue
        own = own_id[sl] == t['id']; ys, xs = np.nonzero(own)
        if not len(ys): continue
        ra, rb = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32))[1]; t.update(widest=2 * float(edt(np.pad(own, 1)).max()) / PPM, aspect=(max(ra, rb) + 1) / (min(ra, rb) + 1)); sol.append(t)
    for x in range(len(sol)):                                       # dark areas alike in size and shape are sewn alike: one grain (the two wing covers of a beetle)
        for y in range(x + 1, len(sol)):
            u, v = sol[x], sol[y]
            if like(u['area'], v['area'], R('group_area_ratio')) and like(u['widest'], v['widest'], R('group_shape_ratio')) and like(u['aspect'], v['aspect'], R('group_shape_ratio')): par[find(u['id'])] = find(v['id'])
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
    # (a, b): b is sewn after a. A satin comes after a fill that it touches. A fill of the line colour comes after the things of
    # colour that it touches - fills are laid side by side, the line colour last, the outline over all of it - except a satin
    # that lies on it (lies_on): that one is sewn on top of it, after the line colour.
    live = [(x, y) for x, y in touch if rank[x] >= 0 and rank[y] >= 0]; inkf = lambda x, y: isf[x] and things[x]['col'] == ink and things[y]['col'] != ink
    on_top = {(x, y) for x, y in live if inkf(x, y) and not isf[y] and lies_on(y, x)}
    before = {(x, y) for x, y in live if isf[x] and not isf[y] and not inkf(x, y)} | on_top | {(y, x) for x, y in live if inkf(x, y) and (x, y) not in on_top}
    carried = {(t['id'], x) for t in ranked for x in t.get('carries', ()) if rank[x] >= 0}; before = (before | carried) - {(y, x) for x, y in carried}      # what lies on a thing that goes through under it is sewn after it
    for _ in range(len(ranked) + 5):
        moved = False
        for x, y in before:
            if rank[y] <= rank[x]: rank[y] = rank[x] + 0.5; moved = True
        if not moved: break
    # ---- 4c. silhouettes of the fills
    unsewn = np.array([t is not None and t.get('recipe') in (None, 'none') for t in things])
    fills = sorted([t for t in ranked if t['recipe'] == 'fill'], key=lambda t: rank[t['id']]); gang = {}; turned = {}; fid = np.zeros((H, W), np.int32); under = np.zeros((H, W), np.int32)
    grain = lambda u: -1 if fig else find(u['id'])                   # things alike have one grain; a figure in one colour that is tatami has one grain altogether
    seen = {}                                                       # the edge of every fill that stays visible, all of one grain together: its rows must not meet it flat
    for t in fills:
        bx = crop(tsl[t['id'] - 1], 4, H, W); o = own_id[bx]; q = o == t['id']; rk = rank[t['id']]
        if q.any(): bare = ~net[bx] & (mark_id[bx] == 0) & (~edge['zone'][bx] if edge else True) & ((o == 0) | (isf[o] & (rank[o] < rk))); seen.setdefault((grain(t), str(t.get('direction'))), []).extend(edge_run(q, lambda p, bare=bare: bare[p[:, 1].round().astype(int).clip(0, bare.shape[0] - 1), p[:, 0].round().astype(int).clip(0, bare.shape[1] - 1)]))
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
        shape = close_small_holes(base | zone); own = o == t['id']; d_ = t.get('direction'); g = grain(t)
        hl, hk = ndi.label(ndi.binary_fill_holes(shape) & ~shape)
        for j in range(1, hk + 1):                                  # a hole that satin sewn later covers is sewn through: the satin lies on the fill
            hm = hl == j; inside = [int(x) for x in np.unique(tb[hm])]
            if all(x and x != t['id'] and (unsewn[x] or (rank[x] > rk and not isf[x])) for x in inside):
                shape |= hm
                for x in inside:
                    u = things[x]
                    if u['col'] == t['col'] and u['kind'] in ('paint', 'alone') and u.get('objs'):      # its own colour inside that hole (the counter of a letter on it): the fill shows there, nothing is sewn on it
                        if 'bx' in u: run_area[u['bx']] &= ~(own_id[u['bx']] == x)
                        u.update(alone=dict(sewn_as=u['recipe'], why=u['why']), recipe='none', objs=[], why=f'the fill around it ({t.get("name") or "thing " + str(t["id"])}) is its colour and is sewn through under what lies between them: that fill shows here, nothing is sewn on it')
                    else: u['deps'].add(t['id']); u['on'] = t['id']
        if num(d_):
            ang = float(d_) % 180
            if min(ang, 180 - ang) < R('fill_off_horizontal_deg'): note(t.get('name'), 'direction', f'{d_} degrees is within {R("fill_off_horizontal_deg")} degrees of horizontal (M11): sewn as asked')
        elif d_ in ('along', 'across'): ang = off_flat((P.axis_angle(shape) + (90 if d_ == 'across' else 0)) % 180)
        elif g in gang: ang = gang[g]                               # one group, one grain
        else:
            ang = off_flat(P.fill_angle(shape))
            nb = [things[int(i)] for i in np.unique(fid[bx][cv2.dilate(own.astype(np.uint8), geom.ell(R('neighbour_gap_mm'))) > 0]) if i and i != t['id']]
            nb = [u['angle'] for u in nb if u['col'] == t['col'] and grain(u) != g]
            for _ in range(3):                                      # touching fills of one colour get a different grain
                if all(adiff(ang, a_) >= R('neighbour_min_angle_deg') for a_ in nb): break
                ang = (ang + R('neighbour_angle_step_deg')) % 180
        want = ang; ed = seen.get((g, str(d_)), []) if not t.get('direction_fixed') else []; ang = off_edges(ang, ed)
        if ang != want: turned[t['id']] = [round(float(want), 1), round(float(ang), 1), round(stepped(ed, want), 1), round(stepped(ed, ang), 1)]; note(t.get('name'), 'direction', f'{want:.0f} degrees: {stepped(ed, want):.0f} mm of an edge that no outline covers would end in steps, the rows meet it too flat; turned to {ang:.0f}')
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
    if edge:
        t = add(kind='border', col=edge['col'], pieces=[], recipe='satin', name='edge of the patch', name_ko='와펜 가장자리', why=edge['why'], area=poly_mm2(edge['obj'])); ys, xs = np.nonzero(edge['zone']); t['bx'] = (slice(int(ys.min()), int(ys.max()) + 1), slice(int(xs.min()), int(xs.max()) + 1))
        t.update(objs=[P.finish(edge['obj'], H, W)], shape=edge['zone'][t['bx']])
    for t in things[1:]:
        if not t['objs']: continue
        cls = 3 if t['kind'] in ('outline', 'border') else 2 if t['kind'] == 'mark' else 0 if t['recipe'] == 'fill' else 1
        uof[t['id']] = len(units); units.append(dict(tid=t['id'], col=t['col'], cls=cls, area=t.get('area', 0.0), objs=t['objs']))
    for u in units:
        t = things[u['tid']]; d = set(t['deps']) | ({t['on']} if t['on'] else set()) | ({t['host']} if t.get('host') else set()); u['deps'] = {uof[x] for x in d if x in uof}
    memo = {i: True for i, u in enumerate(units) if things[u['tid']].get('above') or things[u['tid']]['kind'] == 'border'}
    def on_ink(i):                                                  # a thing of another colour that lies on the line colour, or waits for one that does
        if i not in memo: memo[i] = False; memo[i] = any(on_ink(j) or (units[i]['col'] != ink and units[j]['col'] == ink) for j in units[i]['deps'])
        return memo[i]
    if outline is not None and outline['id'] in uof:
        uo = uof[outline['id']]; units[uo]['deps'] = {i for i in range(len(units)) if i != uo and not on_ink(i)}
        for i, u in enumerate(units):
            if things[u['tid']].get('above'): u['deps'].add(uo)
    for i, u in enumerate(units):
        if things[u['tid']]['kind'] == 'border': u['deps'] = {j for j in range(len(units)) if j != i}      # the edge of a patch comes last of all
    stops, broken = schedule(units, ink)
    # ---- booking: what covers what
    fillm = np.zeros((H, W), np.int16) - 1; satm = np.zeros((H, W), np.int16) - 1; layers = np.zeros((H, W), np.uint8); cov = np.zeros((H, W), bool); cov_id = np.zeros((H, W), np.int32); n_obj = 0
    for u in units:
        for o in u['objs']:
            if o['kind'] == 'net': continue
            n_obj += 1; (fillm if o['kind'] == 'fill' else satm)[o['sl']][o['m']] = u['col']; layers[o['sl']] += o['m']; cov[o['sl']] |= o['m']; cov_id[o['sl']][o['m']] = n_obj
    topk = np.zeros((H, W), np.uint8); topc = np.full((H, W), -1, np.int16); topn = np.zeros((H, W), np.int32); when = {}      # what is seen: the kind and colour of the last thing sewn on every pixel, and the how-manieth it is
    for c, us in stops:
        for cls in (0, 1, 2, 3):
            for u in us:
                if units[u]['cls'] != cls: continue
                when[units[u]['tid']] = len(when) + 1
                for o in units[u]['objs']:
                    if o['kind'] != 'net': topk[o['sl']][o['m']] = 1 if o['kind'] == 'fill' else 2; topc[o['sl']][o['m']] = c; topn[o['sl']][o['m']] = len(when)
    hid = []                                                        # lettering must be read: whatever is sewn after a letter in another colour may not lie on it
    for k_, (_, _, w, q) in enumerate(cells, 1):
        at_ = (q['ys'], q['xs']); m_ = float(((topn[at_] > when.get(int(np.bincount(own_id[at_]).argmax()), H * W)) & (topc[at_] != w['colour'])).sum()) / PPM ** 2
        if m_ > R('letter_hidden_max_mm2'): hid.append((round(m_, 1), q['ch'], w['text']))
    for m_, ch, tx in sorted(hid, reverse=True): note(f'letter {ch} of "{tx}"', 'lettering', f'{m_} mm2 of it are hidden under what is sewn later')
    mixed = []
    for t in things[1:]:                                           # one thing, one texture: of what is seen of a thing in its own colour, the share in its own technique
        if t['kind'] not in ('paint', 'alone') or t.get('recipe') in (None, 'none') or 'bx' not in t: continue
        bx = t['bx']; own = own_id[bx] == t['id']; mine = own & (topc[bx] == t['col']); f = int((mine & (topk[bx] == 1)).sum()); s = int((mine & (topk[bx] == 2)).sum()) + int((own & (topk[bx] == 0) & run_area[bx]).sum())
        if f + s >= 2 * PPM ** 2: mixed.append(((f if t['recipe'] == 'fill' else s) / (f + s), t['id']))
    bare = cv2.morphologyEx((art & ~cov & ~run_area).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(0.4)).astype(bool)
    # the model checks itself as the checker will: a hole on a thing sewn with satin (its own pixels and the marks on it) is that
    # thing's - it is made again another way (build): read as strokes if one column left it, one fill if its strokes did
    hl, is_hole, _, _ = RC.holes_of(art, cov | run_area, PPM, np.where(run_area & ~cov, n_obj + 1, cov_id)); refill = {}; holes_left = 0
    for j, sl in enumerate(ndi.find_objects(hl), 1):
        if sl is None or not is_hole[j]: continue
        hm = hl[sl] == j; holes_left += 1; v = terr[sl][hm & ~sep[sl]]; v = v[v > 0]
        if 2 * len(v) < hm.sum(): continue                          # a hole in the outline is not a thing's
        t = things[int(np.bincount(v).argmax())]
        if t['kind'] in ('paint', 'alone') and t.get('recipe') in ('satin', 'strokes') and t.get('typ', 9.0) >= R('thin_satin_below_mm'):
            again = 2 if t['recipe'] == 'strokes' or force.get(t['id']) else 1
            if t.get('letter'):
                if force.get(t['id']): continue
                again = 1
            if again == 2 and not t.get('can_fill', True): continue  # no fill can lie in it: it stays satin, and the hole is reported
            refill[t['id']] = max(refill.get(t['id'], 0), again)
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
                  fill_parts_too_small_mm2=round(lost_mm2, 1), design_uncovered_mm2=round(float(bare.sum()) / PPM ** 2, 1), circles_broken=broken, holes=holes_left, made_again=dict(force), letters_hidden=len(hid), letters_hidden_mm2=round(sum(m_ for m_, _, _ in hid), 1),
                  dots_laid_across_the_grain=relaid, rows_turned_off_a_bare_edge=turned, columns_ink_stitch_would_refuse=unsewable, curved_fills=sum(1 for u in units for o in u['objs'] if o.get('curved')), polygon_fills=sum(1 for u in units for o in u['objs'] if o['kind'] == 'fill' and not o.get('curved')),
                  satin_objects=sum(o['kind'] == 'satin' for u in units for o in u['objs']), fill_objects=sum(o['kind'] == 'fill' for u in units for o in u['objs']), run_drawings=sum(o['kind'] == 'net' for u in units for o in u['objs']))
    ys, xs = np.nonzero(art)
    lettering = [dict(text=w['text'], script=w['script'], sure=w['state'], p=round(w['p'], 3), second=w['others'], colour=hexof(rgb[w['colour']]), line=w['line']['type'], letters=len(w['cells']),
                      by_strokes=sum(1 for t in things[1:] if t.get('letter') and t['letter']['word'] == i and by_strokes(t)), otherwise=[dict(ch=t['letter']['ch'], sewn_as=t.get('recipe'), why=t.get('why_not_letter') or ('no letter with strokes' if not t['letter']['known'] else None), **t['letter'].get('read', {})) for t in things[1:] if t.get('letter') and t['letter']['word'] == i and not by_strokes(t)]) for i, w in enumerate(words)]
    lettering += [dict(text=w['text'], script=w['script'], sure='ask', p=round(w['p'], 3), second=w['others'], colour=hexof(rgb[w['colour']]), at=[int(w['cells'][0]['xs'].mean()), int(w['cells'][0]['ys'].mean())] if w['cells'] else None) for w in read_ if w['state'] == 'ask']
    lettering += [dict(text=w['text'], sure='not found', why='the judge says this stands in the picture, but no shapes of it were found: is its place (box) or its colour right?') for w in read_ if w['state'] == 'not found']
    return dict(path=path, lettering=lettering, shape=(H, W), rgb=rgb, colors=colors, ink=ink, art=drawing, things=things, units=units, stops=stops, notes=notes, picture=picture, ink_parts=ink_rows, over_edges=over_rows, checks=checks, infos=infos, left_out=left_out, run_area=run_area,
                layers=layers, fillm=fillm, satm=satm, own_id=own_id, terr=terr, mark_id=mark_id, band=sep, paper=a['paper_color'], role=role, shades=a.get('shades_joined') or [], rim_mm2=a.get('paper_rim_mm2') or 0.0, origin=((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2), times={k_: round(v, 1) for k_, v in times.items()},
                plan_given=op is not None, plan_stamped=P.plan_frame(stamped, frame, back=True) if stamped is not None and frame else stamped, frame=frame, lbl=lbl, patch=edge and {k_: edge[k_] for k_ in ('ring', 'clear', 'outside', 'fit')}, pmap=PI['pmap'], pc=pc, refill=refill, roles=RO)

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
        rows.append(dict(id=t['id'], what={'paint': 'thing of colour', 'solid': 'solid dark area', 'alone': 'standalone dark piece', 'mark': 'mark on a thing', 'outline': 'outline', 'border': 'edge of the patch'}[t['kind']], name=t.get('name'), name_ko=t.get('name_ko'),
                         colour=hexof(rgb[t['col']]), pieces=t['pieces'][:20], n_pieces=len(t['pieces']), area_mm2=round(t.get('area', 0.0), 1), widest_mm=round(t.get('widest', 0.0), 1), sewn_as=t.get('recipe'), why=t.get('why'),
                         angle=t.get('angle'), columns=sum(o['kind'] == 'satin' for o in t['objs']), run_drawings=sum(o['kind'] == 'net' for o in t['objs']), fills=sum(o['kind'] == 'fill' for o in t['objs']),
                         lies_on=t['on'] or (t.get('host') or None), stop=stop_of.get(t['id']), asked=t.get('asked'), group=t.get('group'), uncovered_mm2=round(t['left'], 1) if t.get('left') else None,
                         typical_width_mm=round(t['typ'], 1) if t.get('typ') else None, by_itself=t.get('alone'), above_line_work=t.get('above') or None,
                         edge_under_line_work=round(t['under_lines'], 2) if 'under_lines' in t else None, ground=t.get('ground'), room_for_a_fill=t.get('room'), **(dict(letter=t['letter']['ch'], word=t['letter']['text']) if t.get('letter') else {})))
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
        _MODEL.clear(); Mo = model(path, out_dir, size_mm, plan_path); force = {}; fig = None
        if Mo.get('refigure'): fig = Mo['refigure']; Mo = model(path, out_dir, size_mm, plan_path, fig=fig)      # a figure in one colour that is tatami: made again with its areas given
        for _ in range(2):                                          # a thing whose satin left a hole is made again (at most twice: as strokes, then as a fill)
            if not Mo['refill']: break
            force.update(Mo['refill']); Mo = model(path, out_dir, size_mm, plan_path, force, fig)
            if Mo.get('refigure'): fig = Mo['refigure']; force = {}; Mo = model(path, out_dir, size_mm, plan_path, fig=fig)      # (made again as a fill, an object of a satin figure turns the figure into tatami)
        _MODEL[key] = Mo
        if Mo.get('plan_stamped'): P.plan_dump(Mo['plan_stamped'], os.path.join(out_dir, 'object_plan.json' if not plan_path else 'object_plan.stamped.json'))      # a plan used for the first time gets its anchors (punch.plan_stamp): this is the copy to keep
        Mo['panels'] = sheet(Mo, os.path.join(out_dir, 'layers.jpg')); Mo['vector'] = vector(Mo, os.path.join(out_dir, 'layers.svg'))
        json.dump(dict(size_mm=[Mo['shape'][1] / PPM, Mo['shape'][0] / PPM], line_colour=hexof(Mo['rgb'][Mo['ink']]) if Mo['ink'] is not None else None, picture=Mo['picture'], things=thing_rows(Mo), line_colour_parts=Mo['ink_parts'], outline_over_areas=[r for r in Mo['over_edges'] if r.get('outline')], notes=Mo['notes']), open(os.path.join(out_dir, 'things.json'), 'w'), indent=1, ensure_ascii=False)
    Mo = _MODEL[key]; H, W = Mo['shape']; rgb, units, things, ink, art = Mo['rgb'], Mo['units'], Mo['things'], Mo['ink'], Mo['art']; geom.init(H, W)
    for u in units:
        for o in u['objs']:
            for k_ in ('entry', 'exit', 'travel', 'trim_after', 'stop', 'color', 'late'): o.pop(k_, None)
            if o['kind'] == 'net': o['root'] = o['last'] = None
    seq = []; plan = dict(image=os.path.basename(path), size_mm=[W / PPM, H / PPM], paper_color=Mo['paper'], colors=len(Mo['colors']), engine='layers', satin_by=P.SATIN_BY, stops=[], warnings=[])
    plan['line_colour'] = hexof(rgb[ink]) if ink is not None else None
    plan['line_colour_read'] = Mo['role']                           # how every colour was read: what it outlines, how thick it is (punch.line_colour)
    if Mo['shades']: plan['shades_joined'] = [list(x) for x in Mo['shades']]      # two shades that were one colour (vectorize.one_shade)
    if Mo['lettering']: plan['lettering'] = Mo['lettering']         # what was read as lettering, how sure that is, and how many of its letters are sewn stroke by stroke
    if Mo['frame']: plan['frame'] = [round(v, 5) for v in Mo['frame']]      # the part of the canvas the picture fills (x, y, width, height), if the border of a patch needed room around it
    if Mo['patch']: ys, xs = np.nonzero(art); plan['patch'] = dict(Mo['patch'], finished_mm=[round(float(xs.max() - xs.min() + 1) / PPM, 1), round(float(ys.max() - ys.min() + 1) / PPM, 1)])
    if Mo['rim_mm2']: plan['paper_rim_mm2'] = Mo['rim_mm2']        # soft edge of the paper's own colour around the drawing, not sewn (vectorize.paper_rim)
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
    np.savez_compressed(os.path.join(out_dir, 'labels.npz'), lbl=Mo['lbl'].astype(np.int16), rgb=np.array(rgb, np.uint8)); np.save(os.path.join(out_dir, 'art.npy'), art); np.save(os.path.join(out_dir, 'runs.npy'), Mo['run_area']); np.save(os.path.join(out_dir, 'layers.npy'), np.stack([Mo['layers'], Mo['layers']]))
    np.save(os.path.join(out_dir, 'types.npy'), np.stack([Mo['fillm'], Mo['satm']])); np.save(os.path.join(out_dir, 'things.npy'), np.stack([Mo['own_id'], Mo['terr'], Mo['mark_id']]))
    np.save(os.path.join(out_dir, 'parts.npy'), Mo['pmap']); np.save(os.path.join(out_dir, 'pieces.npy'), Mo['pc'])
    np.save(os.path.join(out_dir, 'connectors.npy'), np.array(conns + [None], dtype=object), allow_pickle=True)
    return plan, art, stops_rgb
