"""Judgement and layers: what every thing in the picture is sewn as, and how the layers are cut.

usage: python punch.py <image> <out_dir> [--mm 100] [--plan object_plan.json] [--no-sew]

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
                  illustration  several colours, with or without a line colour: steps 1 to 5 as below.
                A judge who can see the picture may say otherwise (plan: picture.kind, picture.texture, picture.line_colour,
                picture.edge). The edge of a patch comes first: its satin border lies around the drawing, clear of the
                lettering (patchedge.py).
  1. lettering  a letter is not a shape. Words are found and read before anything else (lettering/), every letter is one
                thing whatever pieces it is drawn in, and it is sewn stroke by stroke the way that letter is written; the
                shadow of a word lies under it.
  2. things     pieces of one colour joined through the line work on and between them, or through what lies on them, are one
                thing (a jacket with its folds). A judge who can see the picture may regroup the pieces (object plan,
                judge_guide.md): what it names are things, the rest is grouped as above.
     line colour  one colour of thread is used for four things that run into each other: contours, marks, shadows, grounds.
                They are taken apart by what they separate, not by their width (inkparts.py): each contour is taken out at
                its own width all along, what is left are whole parts, judged one by one. A dark area is laid first and the
                contour runs on over its edge; where dark only meets a colour and no line is drawn, none is made.
     line work  the contours and marks are read at once as strokes (strokes.py): centre lines with a width that meet in hubs,
                one stroke running through a hub (the contour of the thing in front) and the others stopping under it. What a
                stroke is, is read where it runs: at every rung the thing at its left rail and the thing at its right rail.
                Two different things: an outline there. The same thing: a mark on that thing (a fold, a spot). So a fold that
                hangs on the outline is one wedge from its tip to its root under the outline, and the outline runs past it at
                its own width.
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
  5. stops      the order of colours with the fewest stops in which every thing comes after what it waits for; inside a stop
                fills, then satins, then line work, a stroke that stops under another before it (punch.order_group)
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
import punch as P, vectorize as V, geom, strokes as ST, single as SG, inkparts as IP, patchedge as PE, plate as PT, grain as GR, fan as FN, finelines as FL, rim as RM, retouch as RT, piecemap as PM, result_check as RC, lettering as LT
R, PPM, edt, hexof = P.R, P.PPM, P.edt, P.hexof
def nearest_colour(say, rgb, among, within=None):
    """The colour of the picture that somebody names as #rrggbb (None: that is no colour; or none lies within that much of it, red, green and blue together)"""
    h = str(say).lstrip('#')
    try: v = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    except ValueError: return None
    off = lambda x: sum(abs(int(rgb[x][i]) - v[i]) for i in range(3)); best = min(among, key=off) if len(among) else None
    return None if best is None or (within is not None and off(best) > within) else best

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
       k solid areas, bgl (label of the cloth)
    Where the line colour was taken apart (take_apart) a solid area is what was judged as one (PI['area']: its number per
    pixel), else what hangs together. A mark that is a satin by itself (PI['part']) has the label of the piece it lies on:
    the line beside it separates that thing from the next. Where no line does - the mark itself borders on the next thing -
    its place is parted down its middle: what lies under it on that side is that thing (the dark band between the inside of
    an ear and its rim: the light inside, laid under all of it, showed as a light line at its far edge)."""
    line = PI['line']; comp = PI['comp']; n = int(comp.max()); sc, k = (PI['area'], len(PI['roles']['areas'])) if PI.get('roles') else ndi.label(PI['solid'], np.ones((3, 3))); bgl = n + k + 1      # (dark areas that touch at a corner are one)
    lab = comp.astype(np.int32).copy(); lab[sc > 0] = sc[sc > 0] + n; lab[(lab == 0) & ~line] = bgl
    if PI.get('roles') and PI['roles']['marks']: h_ = np.array([0] + [m['host'] or bgl for m in PI['roles']['marks']], np.int32); q = PI['part'] > 0; lab[q] = h_[PI['part'][q]]; by = (lab > 0) & ~q & (cv2.dilate(q.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)
    if PI.get('roles') and PI['roles']['marks'] and by.any(): ix = ndi.distance_transform_edt(~by, return_distances=False, return_indices=True); lab[q] = lab[ix[0], ix[1]][q]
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
        geom.cover(who, o['poly'], k + 1); read(o, a, b, ln)
    sa[~net] = terr[~net]; sb[~net] = terr[~net]; who[~net] = 0; free = net & (who == 0)
    if free.any() and (who > 0).any(): ix = ndi.distance_transform_edt(who == 0, return_indices=True)[1]; who = np.where(free, who[ix[0], ix[1]], who)
    return dict(objs=objs, rest=rest, as_run=as_run & net, info=info, sa=sa, sb=sb, who=who, to_ground=to_ground)

# ------------------------------------------------------------------ 3. technique: tried on the shape that will be sewn
THIN = 'thinner than a satin'
def one_column(q, taper=False, thin_pct=None, axis=None, ground=None, ext=0.0, least=None, limit=None, off=None, swell=None, bridge=None):
    """One satin over the whole shape q (a crop), its rails the smooth outline of that shape (single.py): parallel stitches across a compact one (a dot, a star), or a column along the middle line of
    any other, whichever meets the edges squarest and runs most evenly; a dot too narrow for a stitch across it gets its stitches lengthwise.
    It is a satin only if the column covers the shape and nothing beside it, does not turn too sharply and is no wider than a split satin goes.
    thin_pct: which of its widths decides that it is too thin (punch.band_column); by default its middle width, for a wedge
    (taper) its wider part.   axis: only parallel stitches square to this axis (unit vector) are tried.
    ground, ext: where an end of the shape runs into ground (a crop like q) the column goes on under it for ext px.   least: the thinnest band (mm) that is a satin, if the judge asked for one.
    limit: how wide it may be (mm; a split satin), off: how much it may leave out or cover too much (mm2), swell: how much wider it may become at one place
    (a feather that comes out from between others is one piece all the same), bridge: how much it may cover beside the shape in ONE place (mm2): the notch between two lobes that its stitches run across.
    -> (column in crop coordinates; col['dot'] says that it is a round dot: its stitches may lie any way, None) or (None, why not; THIN if it is simply too thin)"""
    h, w = geom.H, geom.W; geom.init(*q.shape)
    try:
        a2 = q.sum() / PPM ** 2; why = None; blob = P.is_blob(q); pct = thin_pct if thin_pct is not None else 70 if taper else 50; raw = {}; got = []; ell = geom.ell(R('satin_min_draw_mm'))
        def no(col, over):
            """Why these rails are not ONE column over the shape"""
            L, Rr = col['full']; m = SG.body(L, Rr, q.shape); left = float(cv2.morphologyEx((q & ~m).astype(np.uint8), cv2.MORPH_OPEN, ell).sum()) / PPM ** 2; out_ = cv2.morphologyEx((m & ~over).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(0.4)); spill = float(out_.sum()) / PPM ** 2; col['off'] = (left + spill) / max(a2, 1e-6)
            w = np.hypot(*(L - Rr).T) / PPM; lim = off or R('column_off_max_mm2')
            if left > lim: return f'one column leaves {left:.1f} of its {a2:.1f} mm2 uncovered'
            if spill > lim: return f'one column over it would cover {spill:.1f} mm2 beside it'
            if bridge is not None and spill > bridge and (most := float(np.bincount(ndi.label(out_)[0].ravel())[1:].max()) / PPM ** 2) > bridge: return f'one column over it would bridge a notch of {most:.1f} mm2'
            if SG.crossing(L, Rr, m) / PPM ** 2 > max(lim, 0.05 * a2): return 'one column would cross itself'
            if col.pop('flat', False):
                d, at = SG.notch(L, Rr); lim = lambda v: max(R('column_step_mm') * PPM, R('column_step_share') * v)
                if d > lim(at): return f'it has a notch {d / PPM:.1f} mm deep: two parts, not one column'
                d = SG.step(L, Rr)
                if d > lim(float(np.median(w)) * PPM): return f'its edge jumps by {d / PPM:.1f} mm: two parts, not one column'
                if float(w.max()) > 1.1 * R('split_satin_max_width_mm'): return f'it has arms: a stitch across it would be up to {w.max():.1f} mm long'
            else:
                if not col.get('ring') and SG.corner(L, Rr) > R('corner_cut_deg'): return f'it turns {SG.corner(L, Rr):.0f} degrees at one place'
                j, v = SG.swell(L, Rr) if not col.get('ring') else (float(w.max() / max(w.min(), 0.1)), 1.0)
                if max(j, v) > (swell or R('line_swell_ratio')): return f'it changes its width {max(j, v):.1f} times at one place: two parts, not one column'
            if col['width'] > (limit or R('split_satin_max_width_mm')) or float(np.percentile(w, 90)) > 1.1 * (limit or R('split_satin_max_width_mm')): return f'the column is {col["width"]:.1f} mm wide, {np.percentile(w, 90):.1f} mm at its widest: more than a split satin goes'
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
            old = P.band_column(q, pct, ground, ext, raw, least)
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

mid_width = geom.mid_width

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
        by = {}; wide = o.get('wide') or [0.0] * len(o['edges'])    # (each line keeps its width: how many threads it gets)
        for (_, _, pts), wd in zip(o['edges'], wide):
            pts = np.asarray(pts, float); v = at(pts); nz = np.flatnonzero(v > 0)
            if not len(nz): by.setdefault(0, []).append((pts, wd)); continue
            v = v[nz[np.abs(np.arange(len(v))[:, None] - nz[None, :]).argmin(1)]]; cuts = [0] + (np.flatnonzero(np.diff(v)) + 1).tolist() + [len(v)]
            for a, b in zip(cuts[:-1], cuts[1:]):
                if b + (b < len(v)) - a >= 2: by.setdefault(int(v[a]), []).append((pts[a:b + (b < len(v))], wd))      # (a cut piece takes the next point with it: the lines still meet)
        if len(by) < 2: continue
        parts[id(o)] = []
        for i, polys in by.items():
            nodes = []
            def nid(p):
                k = next((k for k, q in enumerate(nodes) if abs(q[0] - p[0]) + abs(q[1] - p[1]) < 1e-6), None)
                if k is None: nodes.append(p); k = len(nodes) - 1
                return k
            parts[id(o)].append(dict(o, edges=[(nid(p[0]), nid(p[-1]), p) for p, _ in polys], wide=[w for _, w in polys], nodes=np.array(nodes)))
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

def take_apart(PI, S, op, grounds, colors, ink, dotp, H, W, joined=(), lines=False, lit=(), pens=()):
    """1b. What the line colour is used for, place by place: the contour between two things, a mark on one, a shadow beside a
    contour, a ground that things lie on (inkparts.py). For that the colour pieces have to be things first, as far as a
    picture shows that before its lines are read: what the judge named (what is part of one thing, 'of', has one name with
    it, and what lies on a ground belongs to it), else pieces joined through the line work between them (group_pieces).
    The judge's plan also says which thing lies in front of which ('out_of': it comes out of that one, a hand out of a
    sleeve; else 'depth', else the layer), what a dark place lies on ('on') and what it is to be ('type').
    -> PI with line (contours, and marks that hang on them), solid and area (the flat areas; the number of each), part (the
       number of each mark that is a satin by itself), roles: areas and marks [dict(on, kind, name, ask)] in the order of
       their numbers (a mark: also its host, a piece), lab (what every piece is part of; 1: the cloth), front, tag (per pixel
       of the line work: what lies there, an area being what it lies on), rows for the report
    lines: the whole drawing is known to be lines (an outline drawing in one colour): no place of it is asked whether it is an area
    lit: colours whose pieces are lines on the dark. pens: colours whose pieces are drawn lines (lit among them): a line is no thing that another line goes round or lies on, it is looked through"""
    comp, piece_col, n = PI['comp'], PI['piece_col'], S['n']; inkm = PI['line'] | PI['solid']; lab = np.zeros(n + 1, np.int32); objs = [o for o in (op or {}).get('objects', []) if isinstance(o, dict)]
    junctions = [j for j in (op or {}).get('junctions') or [] if isinstance(j, dict) and isinstance(j.get('at'), (list, tuple)) and len(j['at']) == 2 and all(num(v) for v in j['at'])]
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
    field = np.where(whole > 0, np.arange(n + 1), 0)                # the pieces of one thing that have drawn lines between them, by number: those of a thing on a ground ...
    for _, q in joined:                                             # ... and a figure in the colour of the ground of the patch, which is sewn as one with it (a cream cat on a cream plate): the lines between its fields and the plate are its contours all the same
        for l in {int(lab[i]) for i in q if lab[i]}: ids = lab == l; field[ids] = np.flatnonzero(ids); field[[i for i in q if lab[i] == l]] = -min(i for i in q if lab[i] == l)      # (the ground itself: a number below 0)
    pen = np.isin(comp, [i for i in range(1, n + 1) if piece_col[i] in pens and piece_col[i] not in lit]); any_pen = np.isin(comp, [i for i in range(1, n + 1) if piece_col[i] in pens]); seen_ = np.where(pen, 0, comp)
    own = np.where(comp > 0, lab[comp], np.where(inkm, 0, 1)); own[pen] = 0; ix = ndi.distance_transform_edt(own == 0, return_distances=False, return_indices=True); near = own[ix[0], ix[1]]
    front = ST.Front({i: d for i, d in depth.items() if up[i] == i and d is not None}, {(b, a) for o in objs for a in at(called[id(o)]) for b in at(o.get('out_of')) if a != b}, [(j['at'][0] * W, j['at'][1] * H, a) for j in junctions for a in ([1] if j.get('edge_of') == 'cloth' else at(j.get('edge_of')))]); first = {}; alike = {i: first.setdefault(k_, i) for i, k_ in kin.items() if up[i] == i}
    wish = lambda t: 'fill' if t == 'fill' else 'satin' if t in ('satin_band', 'split_satin', 'blob', 'strokes') else None
    asked = [dict(x=x, y=y, wish=wish(o.get('type')), name=called[id(o)], on=at(o.get('on')), ground=isg.get(id(o), 0), obj=o, lies=bool(of(o))) for o in objs for x, y in o.get('dark_at') or []]
    dbg = {}; num_, info, rows = (np.zeros((H, W), np.int32), [None], []) if lines else IP.split(inkm, near, seen_, gs, front, asked, alike, whole, strokes_of, one_column, np.array([thing.get(i, i) for i in range(nx)]), dbg, field, [i for i in range(1, n + 1) if piece_col[i] in lit]); area = np.zeros((H, W), np.int32); part = np.zeros((H, W), np.int32); areas, marks = [], []
    who = lambda ls: [next((k_ for k_, v in by.items() if root(v) == l), None) for l in ls]
    for r in rows:
        for f in ('on', 'edge_of'):
            if f in r: r[f] = None if r[f] is None else 'the cloth' if r[f] == 1 else who([r[f]])[0] or f'thing with piece {int(np.flatnonzero(lab == r[f])[0]) if (lab == r[f]).any() else 0}'
    for i, sl in enumerate(ndi.find_objects(num_), 1):
        if sl is None: continue
        v = info[i]; q = num_[sl] == i; o = asked[v['asked']]['obj'] if v['asked'] is not None else grounds[v['ground'] - 1][1] if v['ground'] and v['ground'] <= len(grounds) else None; r = dict(on=v['on'], kind=v['kind'], name=v['name'], obj=o, declared=v['kind'] == 'ground' and bool(o), box=sl, why=(v.get('row') or {}).get('why'), lies=v.get('lies') or [])
        if v['as'] == 'area': areas.append(r); area[sl][q] = len(areas); continue
        h = [l for l in v['on'] if l != 1]; r['host'] = 0
        if h:                                                       # the piece of that thing that it touches most, or that is nearest
            b_ = crop(sl, 3, H, W); q2 = num_[b_] == i; c_ = comp[b_][(cv2.dilate(q2.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & ~q2]; c_ = c_[np.isin(lab[c_], h) & (c_ > 0)]
            if len(c_): r['host'] = int(np.bincount(c_).argmax())
            else: d, ix = ndi.distance_transform_edt(~((comp > 0) & np.isin(lab[comp], h)), return_indices=True); y, x = np.argwhere(q)[d[sl][q].argmin()]; y += sl[0].start; x += sl[1].start; r['host'] = int(comp[ix[0][y, x], ix[1][y, x]])
        marks.append(r); part[sl][q] = len(marks); r['num'] = i
    under = np.zeros((H, W), np.int32); held = dbg.get('held') or {}; nth = {r['num']: j for j, r in enumerate(marks, 1)}      # the light marks on the dark that are sewn after it: it goes through under them (the number of the mark they lie on, -1: line work)
    for i, m in held.items(): under[comp == i] = nth.get(m, 0) if m else -1
    line = inkm & (num_ == 0); own = np.where(comp > 0, lab[comp], np.where(inkm, 0, 1)); own[any_pen] = 0; part_of_lines = np.zeros((H, W), np.int32); strokes = []
    for p in dbg.get('parts', ()):                                  # the parts that stay in the line work (an eye, a slot, a fold): a judge may speak about them too, so they get numbers (piecemap.py). A narrow strip along a contour is only the contour's own width
        q = p['read'] & line[p['bx']] & (part_of_lines[p['bx']] == 0)
        if p['as'] == 'line' and q.sum() >= R('blob_min_mm2') * PPM ** 2 and not (p['beside'] and p['widest'] < R('fill_narrow_part_mm')): strokes.append(dict(on=[p['on']] if p['on'] is not None else [], why=p['why'])); part_of_lines[p['bx']][q] = len(strokes)
    parts_ = {p['id']: p for p in dbg.get('parts', ())}; heard = {i: parts_.get(j) for j, v in (IP.spoken_of(dbg['L'], asked) if 'L' in dbg else {}).items() for i in v}; unheard = [(e['name'], heard[i]['why'] if heard.get(i) else f'at ({e["x"] / PPM:.0f}, {e["y"] / PPM:.0f}) mm there is nothing but line work') for i, e in enumerate(asked) if e['wish'] == 'fill' and not e['ground'] and (heard.get(i) or {}).get('as') != 'area']      # fills that cannot be
    for nu, ls in ((area, areas), (part, marks)):
        for i, r in enumerate(ls, 1):
            on = [l for l in r['on'] if l]; m = nu[r['box']] == i
            if len(on) > 1: d = np.array([ndi.distance_transform_edt(~((comp > 0) & (lab[comp] == l)))[r['box']] for l in on]); own[r['box']][m] = np.array(on)[d.argmin(0)][m]
            else: own[r['box']][m] = on[0] if on else 1
    ix = ndi.distance_transform_edt(own == 0, return_distances=False, return_indices=True)
    return dict(PI, line=line, solid=area > 0, area=area, part=part, under=under, held=sorted(held), roles=dict(areas=areas, marks=marks, strokes=strokes, stroke=part_of_lines, unheard=unheard, usual=dbg.get('W0'), lab=lab, front=front, names={1: 'cloth', **{root(v): k_ for k_, v in reversed(list(by.items()))}}, tag=own[ix[0], ix[1]], rows=rows))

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
    g = Polygon(rs[0][1], [r for _, r in rs[1:]]).buffer(0); seen = {}
    def one(v):
        v = round(float(v), 1)
        if v not in seen: q = g.buffer(-v); seen[v] = q.geom_type == 'Polygon' and not q.is_empty
        return seen[v]
    return next((round(v / PPM, 2) for v in np.arange(full, 0.4, -0.5) if all(one(v + d) for d in np.arange(-0.6, 0.61, 0.1))), 0.0)      # (every inset a little smaller and larger too: a crumb comes off in a wedge at one inset and is gone at the next, and Ink/Stitch reads the curve a little differently)

def fill_objs(shape, bx, angle, H, W):
    """One fill object per connected part of a silhouette. A part smaller than the smallest sewable shape is not made and its
    area is reported. -> (objects, mm2 not made)"""
    small = R('blob_min_mm2') * PPM ** 2; cc, k = ndi.label(shape); lost = 0.0
    if k: sz = np.atleast_1d(ndi.sum(shape, cc, range(1, k + 1))); lost = float(sz[sz < small].sum()) / PPM ** 2; shape = shape & np.concatenate([[False], sz >= small])[cc]
    out = [P.finish(dict(kind='fill', d=d, angle=angle, underlay=cm.sum() >= R('fill_underlay_min_mm2') * PPM ** 2, sl=gs, m=cm, deps=set(), curved=curved), H, W) for d, gs, cm, curved in shape_paths(shape, bx)]
    for o in out:
        if o['underlay']: o['inset'] = underlay_inset(o['m'])
    return out, lost

def fan_objs(shape, bx, fan, angle, H, W):
    """The same for a thing whose rows run out from one place, or along the grain that is drawn on it: a broad petal, the half of a leaf, a tassel (fan.py). fan: dict(at: that place (px of the canvas) or None, way: FN.drawn_way of the
    picture). angle: the way it grows, for what lies on it and for its underlay. Without a place and without a plain grain it is an ordinary fill"""
    out, lost = fill_objs(shape, bx, angle, H, W)
    def from_(q, sl):
        d = np.array([sl[1].start, sl[0].start], float); C = None if fan['at'] is None else np.asarray(fan['at'], float) - d; marks = FN.said_by_marks(q, (*fan['way'], sl)) if fan.get('way') is not None else None
        if marks is not None:
            best, off, said, side = FN.middle(marks, C, q)
            if C is None and off <= R('fan_marks_plain_deg') or C is not None and said > off + R('fan_marks_against_deg'): C = best
        return d, marks, None if C is None else C + d
    for o in out:
        d, marks, C = from_(o['m'], o['sl'])
        if fan.get('petal') is not None:                            # (a part of a petal that goes over from one tone into another: the place is that of the whole petal)
            if 'place' not in fan['petal']: fan['petal']['place'] = from_(*fan['petal']['all'])[2]
            C = fan['petal']['place']
        f = FN.lay(o['m'], C - d, None, marks) if C is not None else None
        if f is not None: o['fan'] = {k: v + d if k in ('path', 'back', 'first', 'last') else v for k, v in f.items()}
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
    if stepped(edges, ang) <= most: return along(ang, edges)
    c = [(ang + d) % 180 for k in range(1, 19) for d in (5 * k, -5 * k)]; c = [a for a in c if min(a, 180 - a) >= R('fill_off_horizontal_deg')]; v = [stepped(edges, a) for a in c]
    return along(next((a for a, x in zip(c, v) if x <= most), min(zip(v, range(len(c)), c))[2] if min(v) < 0.6 * stepped(edges, ang) else ang), edges)

def along(ang, edges):
    """Rows that run along an edge run along it exactly: one or two degrees off, a long straight edge ends in a step every centimetre (0.2 mm of a row at 1.3 degrees: every 9 mm). ang: (degrees) -> that of the edges within 3 degrees of it, if
    there are 10 mm of them that agree"""
    v = [((a - ang + 90) % 180 - 90, l) for a, l in edges if adiff(a, ang) <= 3.0]; n = sum(l for _, l in v)
    if n < 10: return ang
    m = sum(d * l for d, l in v) / n; w = [(d, l) for d, l in v if abs(d - m) <= 1.0]; k = sum(l for _, l in w)
    return round((ang + sum(d * l for d, l in w) / k) % 180, 2) if k >= max(10, 0.6 * n) else ang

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
def schedule(units, ink, wide=200):
    """The order of colour stops, with as few changes of thread as what has to wait for what allows. A stop takes every unit of its colour that waits for nothing still unsewn (more is never worse). All orders of the colours
    are followed side by side, stop by stop, the ones that lead to the same place as one; the first that gets everything sewn is taken. Among equals: a colour that is finished for good first, then a colour before the line
    colour, then the larger fill. (wide: so many are followed at most, those with the fewest colours still open)
    -> [(colour, [unit index])], number of circles of waiting that had to be broken"""
    n = len(units); full = (1 << n) - 1; cols = sorted({u['col'] for u in units}); mask = {c: sum(1 << i for i, u in enumerate(units) if u['col'] == c) for c in cols}; dep = [sum(1 << j for j in u['deps']) for u in units]
    fill = [u['area'] if u['cls'] == 0 else 0.0 for u in units]; broken = 0; level = {0: ()}
    each = lambda m: [i for i in range(n) if m >> i & 1]
    def take(done, c):
        rest = [i for i in each(mask[c] & ~done)]; got = 0
        while True:
            now = [i for i in rest if not dep[i] & ~(done | got)]
            if not now: return got
            for i in now: got |= 1 << i
            rest = [i for i in rest if not got >> i & 1]
    if not n: return [], 0
    while True:
        after = {}
        for done, path in level.items():
            can = []
            for c in cols:
                if not mask[c] & ~done or (path and path[-1][0] == c): continue
                got = take(done, c)
                if got: can.append(((not mask[c] & ~(done | got), c != ink, sum(fill[i] for i in each(got)), -c), c, got))
            for _, c, got in sorted(can, reverse=True): after.setdefault(done | got, path + ((c, got),))
        if full in after: return [(c, each(got)) for c, got in after[full]], broken
        if not after:                                               # a circle: the unit that waits for the fewest waits no longer
            done = max(level, key=lambda m: bin(m).count('1')); i = min(each(full & ~done), key=lambda i: (bin(dep[i] & ~done).count('1'), i)); dep[i] &= done; units[i]['deps'] &= set(each(done)); broken += 1; level = {done: level[done]}; continue
        if len(after) > wide: after = dict(sorted(after.items(), key=lambda v: (sum(1 for c in cols if mask[c] & ~v[0]), -bin(v[0]).count('1')))[:wide])
        level = after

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
    if objs is not None and info['fit'] < R('letter_fit_min'):       # (its usual strokes explain it poorly - a T with a foot, an S with a curl: built along the strokes it is drawn with as well, and that way is taken if it is clearly sewn better)
        size = geom.H, geom.W; geom.init(*shape.shape)
        try:
            with ST.said(run_max_width_mm=R('satin_min_draw_mm')): free = [o for o in ST.decompose(shape)[0] if o['kind'] == 'satin']
        finally: geom.init(*size)
        a, b = (LT.sew.worth(shape, v, PPM) for v in (objs, free))
        if free and a - b > R('letter_free_gain') and max(o['width'] for o in free) <= split: objs = None; info['why'] = f'its usual strokes explain it poorly (fit {info["fit"]:.2f}), and along the strokes it is drawn with it is sewn better ({a:.3f} against {b:.3f})'
    l['read'] = {k: v for k, v in info.items() if k in ('fit', 'bare', 'spill', 'strokes')}
    if objs is None: t['why_not_letter'] = info['why']; return False
    for o in objs: o['dep_objs'] = [objs[j] for j in o['deps']]
    t.update(recipe='strokes', objs=[P.moved(o, bx[1].start, bx[0].start) for o in objs], why=f'the letter {l["ch"]} of "{l["text"]}": one satin column along each of its strokes, the way the letter is written, its edges as drawn'); l['by_strokes'] = True; return True

def give_way(objs, ink, x0, y0, sewing=None, bar=None):
    """Thread closes an opening that is narrower than `letter_opening_mm`: the holes of a B, the bays of an E, the gap between two letters - and between two stamens, two toes, two feathers of one colour. Where the strokes of a word lie closer to
    each other than that they give way to each other, each by half of what is missing, on that side and in that place only - the side that looks out into the open keeps its compensation, and no stroke gets thinner than
    `letter_stroke_least_mm`. (So people punch small letters, and so type is cut for small print. The gaps between parts of one colour in shop files are 0.5 to 1.1 mm wide, hardly ever under 0.4: measured_grain_in_real_files.md.)
    objs: the columns; ink: where their colour is seen (mask, its corner at x0, y0); sewing: how the word is sewn (none: what is drawn, each column by its own width); bar: where the gap is no opening - something sewn later lies there, or a line is
    drawn in it: under that they meet -> o['give'] = (points of the rails, how far each is moved outwards in mm), for the columns that give way; how many do"""
    H, W = ink.shape; reach = 2.0 * PPM; ds = 0.5; done = 0
    for o in objs:
        if o.get('kind') != 'satin' or o.get('spot') or len(o['L']) != len(o['R']) or len(o['L']) < 2: continue
        most, k = (sewing['most'], sewing['k']) if sewing else (P.pull_of(o), 0.0)
        L, Rr = np.asarray(o['L'], float), np.asarray(o['R'], float); v = L - Rr; wide = np.hypot(*v.T); u = v / np.maximum(wide, 1e-6)[:, None]; pull = []; gaps = []
        for q, n in ((L, u), (Rr, -u)):
            t = np.arange(1.5, reach, ds); g = q[:, None] + t[None, :, None] * n[:, None]; x, y = (g[..., 0] - x0).round().astype(int), (g[..., 1] - y0).round().astype(int); in_ = (x >= 0) & (x < W) & (y >= 0) & (y < H); hit = np.zeros(in_.shape, bool); hit[in_] = ink[y[in_], x[in_]]
            gap = np.where(hit.any(1), t[hit.argmax(1)], np.inf) / PPM; shut = hit[:, 0]
            if bar is not None: b_ = np.zeros(in_.shape, bool); b_[in_] = bar[y[in_], x[in_]]; b_ &= ~hit & (np.arange(len(t))[None] < np.where(hit.any(1), hit.argmax(1), 0)[:, None]); gap = np.where(b_.any(1), np.inf, gap)
            open_ = (gap - R('letter_opening_mm')) / 2; p = np.where(np.isfinite(gap), k * (most + np.minimum(open_, 0.0)) + (1 - k) * np.minimum(most, open_), most)
            if shut.any(): p = np.interp(np.arange(len(p)), np.flatnonzero(~shut), p[~shut]) if (~shut).any() else np.full(len(p), most)      # (the side of a stroke that runs into another one has no edge there)
            pull.append(p); gaps.append(np.where(shut, 0.0, gap))
        a, b = pull; lack = R('letter_stroke_least_mm') - (wide / PPM + a + b); first = gaps[0] >= gaps[1]      # (what is missing to the least width comes back on the side that has more room)
        for turn in (first, ~first): d = np.clip(np.minimum(lack, most - a), 0, None) * turn; a = a + d; lack = lack - d; d = np.clip(np.minimum(lack, most - b), 0, None) * ~turn; b = b + d; lack = lack - d
        s_ = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff((L + Rr) / 2, axis=0).T))]); at = np.arange(0.0, s_[-1] + 1, 1.0); m = np.ones(5) / 5
        a, b = (np.interp(s_, at, np.convolve(np.pad(np.interp(at, s_, z), 2, mode='edge'), m, 'valid')) for z in (a, b))
        if min(a.min(), b.min()) < most - 0.01: o['give'] = (np.vstack([L, Rr]), np.concatenate([a, b]).round(3)); done += 1
    return done

def word_sewing(w):
    """How the columns of a word are sewn: every stroke of it alike, by the height of its letters - the smaller they are the less they are widened, the lighter they lie, and one run down the middle is all that goes under them.
    (Where its openings are narrow they give way: give_way.) k: 0 small lettering ... 1 large. -> dict(height, pull, most, k, spacing, under)"""
    h = [float(np.ptp(LT.find.uv(np.stack([q['xs'], q['ys']], 1), w['line'])[1]) + 1) / PPM for q in w['cells'] if len(q['xs'])]; h = float(np.median([v for v in h if v >= 0.5 * max(h)])) if h else R('letter_full_from_mm')
    k = min(max((h - R('letter_small_below_mm')) / (R('letter_full_from_mm') - R('letter_small_below_mm')), 0.0), 1.0); small = h < R('letter_center_run_below_mm')
    pull = round(R('letter_pull_small_mm') + k * (R('letter_pull_mm') - R('letter_pull_small_mm')), 3)
    return dict(height=round(h, 1), pull=pull, most=pull, k=round(k, 3), spacing=R('letter_small_spacing_mm') if small else R('satin_spacing_mm'), under='center' if small else None)

def shadow_columns(t, letters):
    """The shadow of lettering as satin columns (lettering/shadow.py): drawn out - along the edge of the letters; moved - the letters' own columns, moved. -> done"""
    sh = t['shadow']; mm_ = [round(v / PPM, 1) for v in sh['v']]; say = f'the shadow of "{" ".join(sorted({u["letter"]["text"] for u in letters}))}": the letters {"moved" if sh["moved"] else "drawn out"} {abs(mm_[0])} mm to the {"right" if mm_[0] >= 0 else "left"} and {abs(mm_[1])} mm {"down" if mm_[1] >= 0 else "up"}'; tuck = R('letter_shadow_tuck_mm'); narrow = R('letter_shadow_min_width_mm')
    if sh['moved']:
        if not all(u['letter'].get('by_strokes') for u in letters): t['why_not_shadow'] = 'a letter it is the shadow of is not built from its strokes'; return False
        objs = LT.shadow.copies([o for u in letters for o in u['objs']], sh['letters'], sh, PPM, tuck, narrow)
    else: objs = LT.shadow.columns(sh['letters'], sh, PPM, tuck, narrow=narrow, spacing=R('satin_spacing_mm'))
    if not objs or max(o['width'] for o in objs) > R('split_satin_max_width_mm'): t['why_not_shadow'] = 'no satin columns lie along the letters where it shows' if not objs else 'wider than a split satin goes'; return False
    t.update(recipe='strokes', objs=objs, why=say + ('; sewn before them, of the moved letters what shows' if sh['moved'] else '; sewn before them, columns along their edge') + f' and {tuck} mm under them'); return True

def letter_by_letter(t, letters):
    """The columns of a shadow go with the letter they belong to: sewn letter by letter along the line, inside a letter each time the nearest"""
    X = np.vstack([np.stack([u['shape'].nonzero()[1] + u['bx'][1].start, u['shape'].nonzero()[0] + u['bx'][0].start], 1) for u in letters]); of = np.concatenate([np.full(int(u['shape'].sum()), i) for i, u in enumerate(letters)]); tr = P.cKDTree(X); left = {}; at = None
    for o in t['objs']: l = letters[int(np.bincount(of[tr.query(o['c'])[1]]).argmax())]['letter']; left.setdefault((l['word'], l['nth']), []).append(o)
    for w_, n_ in sorted(left):
        v = left[(w_, n_)]
        if at is None: at = min((o['c'][0] for o in v), key=lambda p: p.sum())
        for j in range(len(v)): o = min(v, key=lambda o: float(np.hypot(*(o['c'] - at).T).min())); v = [x for x in v if x is not o]; o['word'] = (-1 - t['id'] * 1000 - w_, n_, j); at = o['c'][-1] if np.hypot(*(o['c'][0] - at)) < np.hypot(*(o['c'][-1] - at)) else o['c'][0]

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

def the_plate(op, comp, piece_col, plate, ids, M):
    """What the judge says about the ground of a patch, tied to the plate. An object that he calls a ground in the line colour, and whose place - or what he says lies on it - is the plate, is the plate, an object like any
    other. And all of the plate that he has not named otherwise goes with the greatest piece of it that he named: it is one tatami, also where it shows between two legs"""
    objs = []; k3 = np.ones((3, 3), np.uint8); size = np.bincount(comp.ravel(), minlength=len(piece_col)); mine = lambda o: [i for i in o.get('pieces') or [] if num(i) and 0 < i < len(piece_col)]; on_it = lambda o: [i for i in mine(o) if piece_col[i] == plate]
    for o in op.get('objects', []):
        if not isinstance(o, dict): continue
        if o.get('base') == 'line_colour':
            is_ = bool(on_it(o))
            if not is_ and mine(o): q = np.isin(comp, mine(o)); rim = (cv2.dilate(q.astype(np.uint8), k3) > 0) & ~q; is_ = 2 * int((rim & M[plate]).sum()) > int(rim.sum())
            if is_: o = {**{k: v for k, v in o.items() if k not in ('base', 'dark_at', 'at')}, 'type': 'fill', 'pieces': on_it(o), '_plate': True}
        objs.append(o)
    own = [o for o in objs if o.get('type') == 'fill' and not o.get('on') and (o.get('_plate') or on_it(o))]
    if own:
        o = max(own, key=lambda o: (bool(o.get('_plate')), sum(int(size[i]) for i in on_it(o)))); named = {i for v in objs if v is not o and not v.get('_plate') for i in on_it(v)}; more = [i for i in ids if i not in named and i not in o['pieces']]
        objs = [v for v in objs if v is o or not v.get('_plate')]; objs[[v is o for v in objs].index(True)] = {**{k: v for k, v in o.items() if k != '_plate'}, 'pieces': list(o['pieces']) + more}
    return dict(op, objects=objs)

def plan_of(path, out_dir, size_mm, plan_path):
    """The judge's plan for this picture (the file given, else object_plan.json in the output folder), or None. It names pieces by the numbers of the piece map, and those come from one reading of the picture; so a
    plan that is used for the first time gets its anchors here: every piece it names is tied to its place (punch.plan_stamp). The numbers are those of the piece map the judge had (pieces.npz beside the plan); without it the picture is
    read once more, without the plan. What the first look said (pieces.json: made_with) holds for the plan too, unless the plan says otherwise. The stamped copy is the one to keep."""
    op = P.load_plan(plan_path, out_dir)
    if op is None or op.get('anchors'): return op
    home = os.path.dirname(os.path.abspath(plan_path)) if plan_path else out_dir; f, g = (os.path.join(home, v) for v in ('pieces.json', 'pieces.npz')); pj = json.load(open(f)) if os.path.exists(f) and os.path.exists(g) else {}; nu = None
    if pj.get('image') == os.path.basename(path):
        look = pj.get('made_with') or {}; op = {**look, **op}; d = np.load(g); nu = dict(pc=d['pc'].astype(np.int32), dark=d['lbl'] == int(d['ink']) if int(d['ink']) >= 0 else np.zeros(d['pc'].shape, bool), frame=tuple(float(v) for v in d['frame']))
        if isinstance(look.get('picture'), dict): op['picture'] = {**look['picture'], **(op['picture'] if isinstance(op.get('picture'), dict) else {})}
    if not any(isinstance(o, dict) and o.get('pieces') for o in op.get('objects', [])): return op
    nu = nu or model(path, out_dir, size_mm, numbers=True); at = dict(anchors=P.plan_stamp(op, nu['pc'], nu['dark'])['anchors']); op = dict(op, anchors=(P.plan_frame(at, nu['frame'], back=True) if nu['frame'] else at)['anchors'])
    P.plan_dump(op, os.path.join(out_dir, 'object_plan.json' if not plan_path else 'object_plan.stamped.json')); return op

def maps(path, out_dir, size_mm):
    """The picture in numbered pieces for the judge: pieces.json and its maps (piecemap.py). What the judge has said about the picture as a whole - first_look.json in the same folder: which colour the lines are drawn in, whether it is
    a patch, what is lettering, where one piece is two things - is used for the reading, so that the numbers are those of the picture the judge sees"""
    os.makedirs(out_dir, exist_ok=True); f = os.path.join(out_dir, 'first_look.json'); look = json.load(open(f)) if os.path.exists(f) else {}; model(path, out_dir, size_mm, {k: v for k, v in look.items() if k in ('picture', 'lettering', 'cuts')}, numbers='maps')
    g = os.path.join(out_dir, 'pieces.json'); pc = json.load(open(g)); pc['image'] = os.path.basename(path); pc['made_with'] = {k: look[k] for k in ('picture', 'lettering', 'cuts') if k in look}; json.dump(pc, open(g, 'w'), indent=1, ensure_ascii=False)

def model(path, out_dir, size_mm, plan=None, force=None, fig=None, numbers=False):
    """plan: what the judge says (plan_of; or the path of the file), None: nobody has said anything - then the pieces are numbered and drawn for whoever is to say it (piecemap.py).
    force: {thing id: 1 | 2} from the model's own check of an earlier pass (see `refill` below): 1 - one column left a hole
    in it, it is read as strokes; 2 - its strokes left one too, it is one fill. (Whether a column leaves a hole is seen only
    when everything is laid: a mark or an outline sewn on top covers what the column under it does not.)
    fig: what an earlier pass decided about a drawing in one colour (see step 0 and 3d0): it is sewn as tatami, and these are
    its areas. Without it the model of such a drawing ends at that decision and returns it as `refigure`.
    numbers: only the pieces and their numbers, as they are before anybody has said anything. 'maps': only the maps with the numbers, for the judge, after a first look at the picture as a whole (plan: what that says,
    without "objects")."""
    force = force or {}
    t0 = time.time(); op = None if numbers is True else plan_of(path, out_dir, size_mm, plan) if isinstance(plan, str) else plan; frame = None
    asked_pic = op.get('picture') if isinstance(op, dict) and isinstance(op.get('picture'), dict) else {}; first = op is None or 'objects' not in op      # (first: nobody has said anything about single things yet)
    (V.WHOLE.add if asked_pic.get('cloth') == 'none' else V.WHOLE.discard)(os.path.abspath(path))      # (the plain ground of the picture is sewn too: nothing in it is the cloth)
    inside = asked_pic.get('inside') if asked_pic.get('inside') in ('sewn', 'open') else None; a = V.analyse(path, size_mm, inside=inside)      # (inside: what the drawing closes in and that has the colour of the paper round it)
    told_ = lambda t: [p[:2] for o in op.get('objects') or [] if isinstance(o, dict) and o.get('type') == t for p in [op['anchors'][str(i)] for i in o.get('pieces') or [] if str(i) in op.get('anchors', {})] + list(o.get('at') or [])] if isinstance(op, dict) else []
    gaps_, flaws_ = told_('open'), told_('leave_out')               # (gaps in the drawing, and what is not to be sewn at all: retouch.py)
    if gaps_ or flaws_: op = dict(op, objects=[o for o in op['objects'] if not (isinstance(o, dict) and o.get('type') in ('open', 'leave_out'))])
    while True:
        if isinstance(asked_pic.get('cloth'), str) and asked_pic['cloth'] != 'none': a = dict(a, lbl=RT.cloth(a['lbl'], nearest_colour(asked_pic['cloth'], [tuple(int(v) for v in x) for x in a['rgb']], [c for c, _, _ in a['order']], 90)))
        if asked_pic.get('worn') == 'clean': a = dict(a, lbl=RT.worn(a['lbl'], [q['box'] for q in (op.get('lettering') or []) if isinstance(q, dict) and isinstance(q.get('box'), (list, tuple)) and len(q['box']) == 4 and q.get('text')], frame))
        if flaws_: a = dict(a, lbl=RT.left_out(a['lbl'], flaws_, frame))
        if gaps_: a = dict(a, lbl=RT.shown(a['lbl'], gaps_, frame))
        lbl = a['lbl']; rgb = [tuple(int(v) for v in x) for x in a['rgb']]; colors = [c for c, _, _ in a['order'] if (lbl == c).any()]; art = lbl >= 0; M = {c: lbl == c for c in colors}
        lum = {c: 0.299 * rgb[c][0] + 0.587 * rgb[c][1] + 0.114 * rgb[c][2] for c in colors}
        ink = P.line_colour(M, colors, art); role = {P.hexof(rgb[c]): v for c, v in P.ROLE.items()}; say = asked_pic.get('line_colour')
        if isinstance(say, str):                                     # (the judge sees which colour the lines are drawn in, or that there is none)
            named = nearest_colour(say, rgb, colors); ink = None if say.lower() == 'none' else ink if named is None else named
        edge = PE.find(M, colors, ink, art, asked_pic, rgb)          # the edge of a patch is closed with satin, drawn or not, around what is drawn (patchedge.py)
        if frame or not art.any(): edge = PE.lay(lbl, edge) if edge else None; break
        # the asked size is the size of what is sewn, the border of a patch included, not that of the picture with its margin: the picture is read again at the scale that gives it, and laid into a canvas with a little cloth round the work
        if edge: e_ = PE.lay(lbl, edge, size_mm); sc, box, out_ = e_['scale'], e_['box'], e_['outside'] * PPM
        else: ys, xs = np.nonzero(art); box = [xs.min(), ys.min(), xs.max() + 1, ys.max() + 1]; sc = size_mm * PPM / max(box[2] - box[0], box[3] - box[1]); out_ = 0.0
        if abs(sc - 1) > 1e-3: a = V.analyse(path, size_mm * sc, inside=inside)
        pad = out_ + R('canvas_margin_mm') * PPM; W, H = (int(math.ceil((box[k + 2] - box[k]) * sc + 2 * pad)) for k in (0, 1)); x_, y_ = (int(round(pad - box[k] * sc)) for k in (0, 1))
        frame = (x_ / W, y_ / H, a['lbl'].shape[1] / W, a['lbl'].shape[0] / H); a = PE.fitted(a, x_, y_, H, W)
    H, W = a['lbl'].shape; geom.init(H, W)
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
    drawn = lbl
    if edge: lbl = edge['lbl']; art = lbl >= 0; M = {c: lbl == c for c in colors}; drawing = art | edge['zone']      # everything under the border ends below its middle
    # ---- 1. lettering before anything else: a letter is not a shape. Every letter is one thing, whatever pieces it is drawn in, and goes to the part of the engine that knows how letters are built
    #      The judge who looks at the picture may say which words stand where, or that a place is no lettering (plan: "lettering"): that is taken as said, whether the program can read them or not
    told = op.get('lettering') if isinstance(op, dict) and isinstance(op.get('lettering'), list) else None; read_ = words_in(path, size_mm, M, art, told, rgb)
    words = [w for w in read_ if w['state'] in ('told', 'sure', 'likely')]
    #      What is written lower than `letter_least_mm` is a blot in thread, however it is sewn: it is left out, and that is said, with the size at which it could be sewn. (The judge can keep it: "small": "keep")
    too_low = [(w, h_) for w in words if w['state'] in ('told', 'sure') and (w.get('say') or {}).get('small') != 'keep' for h_ in [word_sewing(w)['height']] if h_ < R('letter_least_mm')]; blots = []
    if too_low and not fig:
        q = np.zeros((H, W), bool)
        for w, h_ in too_low:
            m_ = np.zeros((H, W), bool); ys, xs = np.concatenate([c['ys'] for c in w['cells']]), np.concatenate([c['xs'] for c in w['cells']]); m_[ys, xs] = True; d_ = int(0.6 * h_ * PPM) + 1; b_ = crop((slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1)), d_, H, W); lab, n_ = ndi.label(M[w['colour']][b_], np.ones((3, 3)))
            for j, sl in enumerate(ndi.find_objects(lab), 1):      # (and the stops, dashes and colons between its letters)
                if max(sl[0].stop - sl[0].start, sl[1].stop - sl[1].start) <= 1.3 * h_ * PPM and sl[0].start > 0 and sl[1].start > 0 and sl[0].stop < lab.shape[0] and sl[1].stop < lab.shape[1]: m_[b_][sl] |= lab[sl] == j
            q |= m_; blots.append(dict(text=w['text'], sure=w['state'], colour=rgb[w['colour']], height_mm=h_, m=m_, too_small=f'left out: {h_} mm high; from a finished size of {math.ceil(size_mm * R("letter_least_mm") / h_ / 5) * 5} mm it could be sewn'))
        words = [w for w in words if not any(w is t_ for t_, _ in too_low)]; lbl = RT.gone(lbl, q); drawn = RT.gone(drawn, q); art = lbl >= 0; colors = [c for c in colors if (lbl == c).any()]; M = {c: lbl == c for c in colors}; drawing = art | edge['zone'] if edge else art
        if isinstance(op, dict) and op.get('anchors'):              # (what the judge said about a piece that was such a letter speaks about nothing now)
            off_ = {i for i, v in op['anchors'].items() if v and q[min(max(int(v[1] * H), 0), H - 1), min(max(int(v[0] * W), 0), W - 1)]}
            if off_: op = dict(op, anchors={i: v for i, v in op['anchors'].items() if i not in off_}, objects=[o for o in (dict(o, pieces=[i for i in o['pieces'] if str(i) not in off_]) if isinstance(o, dict) and o.get('pieces') else o for o in op.get('objects') or []) if not isinstance(o, dict) or o.get('pieces') or o.get('at') or 'pieces' not in o])
    #      Now that it is known which shapes are letters they are looked at once more in the picture itself: their holes and bays are narrower than what cleaning the colours leaves (lettering/closer.py)
    if words and asked_pic.get('worn') != 'clean' and not os.environ.get('NO_CLOSER'):
        new_, words, closer_ = LT.closer.look(FL.picture(path), frame, lbl, words, PPM)
        if closer_: ch_ = new_ != lbl; drawn = np.where(ch_, new_, drawn); lbl = new_; art = lbl >= 0; M = {c: lbl == c for c in colors}; drawing = art | edge['zone'] if edge else art
        if os.environ.get('LIT_DEBUG') and closer_: print('looked at closer (word, holes opened, mm2 changed):', closer_, flush=True)
    safe = lambda w: (('likely', 'sure', 'told').index(w['state']), len(w['cells']) * w['p'])
    while True:
        LL = np.zeros((H, W), np.int32); cells = []
        for w_, w in enumerate(words):
            for i_, q in enumerate(w['cells']): cells.append((w_, i_, w, q)); LL[q['ys'], q['xs']] = len(cells)
        #      ... and the shadow of lettering: another colour that is the letters drawn out one way, or moved. It is no shape of its own; it is sewn first and the letters go on top of it (lettering/shadow.py)
        shadows = []; SL = np.zeros((H, W), np.int32); in_shadow = set(); of = lambda v: np.isin(LL, [k_ for k_, q in enumerate(cells, 1) if q[0] in v])
        def shadow_of(v, c):                                        # the judge may name its colour (plan: "lettering": [{"shadow": "#rrggbb" | false}]): then it has to be less like one
            say = next((words[w_]['say']['shadow'] for w_ in v if isinstance((words[w_].get('say') or {}).get('shadow'), str)), None); among = [x for x in colors if x != c]; named = nearest_colour(say, rgb, among) if say else None; among = among if named is None else [named]
            return LT.shadow.find(of(v), {x: M[x] & (SL == 0) for x in among}, c, PPM, R('letter_shadow_told_fit_min') if say else R('letter_shadow_fit_min'), R('letter_shadow_reach_mm'))
        for c in sorted({w['colour'] for w in words}, key=lambda c: max(safe(w) for w in words if w['colour'] == c), reverse=True):      # (what is read best first)
            ws = [w_ for w_, w in enumerate(words) if w['colour'] == c and (w.get('say') or {}).get('shadow') is not False]; in_shadow |= {w_ for w_ in ws if words[w_]['state'] != 'told' and SL[of([w_])].astype(bool).mean() > 0.5}
            ws = [w_ for w_ in ws if w_ not in in_shadow]
            if not ws: continue
            sh = shadow_of(ws, c); got = [(ws, sh)] if sh else [([w_], shadow_of([w_], c)) for w_ in ws] if len(ws) > 1 else []
            for v, sh in got:
                if sh: shadows.append(dict(sh, words=v, letters=of(v))); SL[sh['S']] = len(shadows)
        if not in_shadow: break
        words = [w for w_, w in enumerate(words) if w_ not in in_shadow]      # a shadow can be read as well as the letters it belongs to, or as something else: it is no lettering of its own
    if len(colors) == 2 and ink is not None and words and not isinstance(say, str) and not figure:      # (the strokes of letters are no drawn lines: without them, does one of the two colours still draw lines?)
        ys, xs = np.nonzero(art); free_ = (LL == 0) & (SL == 0); ink = P.line_of_two({c: M[c] & free_ for c in colors}, colors, art & free_, max(np.ptp(ys), np.ptp(xs)) + 1); role = {P.hexof(rgb[c]): v for c, v in P.ROLE.items()}
    #      The colour of a patch's ground has two jobs: it is the plate everything lies on, and it draws lines inside the light figures. They are told apart before anything is read as a line or a surface (plate.py): the drawn
    #      places get a colour number of their own - the same thread, `thread` - and are the line colour; the plate is a ground like any other. Where the lines have a colour of their own there is nothing to tell apart
    thread = {}; plate = None; plate_rows = []
    if edge and not figure and (ink is None or ink == edge['ground'] or (len(colors) == 2 and not isinstance(say, str))):
        gc = plate = edge['ground']; lab_ = np.zeros((H, W), np.int32); k_ = 0; lets = (LL > 0) | (SL > 0)
        for c in colors:
            if c != gc: cc, m_ = ndi.label(M[c], np.ones((3, 3))); lab_[cc > 0] = cc[cc > 0] + k_; k_ += m_
        skip = np.bincount(lab_[lets], minlength=k_ + 1) > 0.5 * np.bincount(lab_.ravel(), minlength=k_ + 1); one_ = np.arange(k_ + 1); named = {}; spots = []
        for j, o in enumerate(o for o in (op or {}).get('objects', []) if isinstance(o, dict)):
            at_ = [tuple(v[:2]) for v in ((op.get('anchors') or {}).get(str(i)) for i in o.get('pieces') or []) if v] + [tuple(v) for v in o.get('at') or []]; at_ = [(min(max(x * W, 0), W - 1), min(max(y * H, 0), H - 1)) for x, y in at_]; ids_ = sorted({int(lab_[int(y), int(x)]) for x, y in at_} - {0})
            if o.get('base') != 'line_colour': one_[ids_] = k_ + 1 + j; named[o.get('name')] = ids_; spots += [(o, x, y) for x, y in at_ if M[gc][int(y), int(x)] and not lets[int(y), int(x)] and (o.get('on') or o.get('type') != 'fill')]
        host_ = lambda o: [i for nm in ([o['on']] if isinstance(o.get('on'), str) else o.get('on') or []) for i in named.get(nm, [])]
        other = [c for c in colors if c != gc]
        if len(other) == 1 and not isinstance(say, str) and PT.thin_mm(M[other[0]] & ~lets, M[gc], art) > PT.thin_mm(M[gc] & ~lets, M[other[0]], art): plate = None; ink = other[0]      # two colours, and nobody has said which of them draws the lines: the one that has more of them (a cat drawn in blue lines on a cream plate; a cream heron on a green one, its feathers divided by green lines)
    if plate is not None:
        D, plate_rows = PT.drawn(M[gc] & ~lets, lab_, k_, skip, one_, [dict(x=x, y=y, hosts=host_(o), name=o.get('name')) for o, x, y in spots], art)
        if D.any(): cl = len(rgb); thread = {cl: gc}; rgb = rgb + [rgb[gc]]; lbl = np.where(D, cl, lbl); colors = colors + [cl]; M = {c: lbl == c for c in colors}; lum = {**lum, cl: lum[gc]}; ink = cl
        else: ink = None
    #      Any other colour can draw lines too: thin strips of it that lie on the line colour where that is a surface (the light edges of the scales of a dark fish). They get a colour number of their own as well, and are
    #      lines on that surface, which goes through under them (inkparts.lines_on_dark)
    lit = set(); pens = set(); cut_lost = []; cuts_ = (op or {}).get('cuts') or []; meant = [(o['colour'], v) for o in (op or {}).get('objects') or [] if isinstance(o, dict) and isinstance(o.get('colour'), str) for v in [(op.get('anchors') or {}).get(str(i)) for i in o.get('pieces') or []] if v]
    if (cuts_ or meant) and not figure:
        cut_, no_ = RT.parted({c: M[c] & (LL == 0) & (SL == 0) for c in colors if c != ink}, cuts_, None) if cuts_ and any(c != ink for c in colors) else ([], []); more = list(cut_); cut_lost = [('cuts', f'line {i + 1} of "cuts" goes across no piece from edge to edge: nothing was cut there') for i in no_]
        for say_, v in meant:
            r_, c_ = min(max(int(v[1] * H), 0), H - 1), min(max(int(v[0] * W), 0), W - 1); t_ = nearest_colour(say_, rgb, [c for c in colors if c not in thread])
            if lbl[r_, c_] >= 0 and t_ is not None and thread.get(int(lbl[r_, c_]), int(lbl[r_, c_])) != t_: k_ = ndi.label(M[int(lbl[r_, c_])], np.ones((3, 3)))[0]; more.append((k_ == k_[r_, c_], t_))
        for q, c in more: cl = len(rgb); thread[cl] = thread.get(c, c); rgb = rgb + [rgb[c]]; lbl = np.where(q, cl, lbl); colors = colors + [cl]; lum = {**lum, cl: lum[c]}
        colors = [c for c in colors if (lbl == c).any()]; M = {c: lbl == c for c in colors}
    if ink is not None and not figure:
        for c in [c for c in colors if c not in (ink, plate)]:
            free_ = (LL == 0) & (SL == 0); q = IP.lines_on_dark(M[c] & free_, M[ink] & free_)
            if q.any(): cl = len(rgb); lit.add(cl); thread[cl] = c; rgb = rgb + [rgb[c]]; lbl = np.where(q, cl, lbl); colors = colors + [cl]; lum = {**lum, cl: lum[c]}
        if lit: M = {c: lbl == c for c in colors}
    if not figure:
        #  And thin lines that lie anywhere else: the dark contour round a pink petal in a drawing whose other lines are cream. They are lines like those of the line colour, sewn after what they lie on and beside, at the
        #  width they are drawn (inkparts.lines_drawn)
        free_ = (LL == 0) & (SL == 0); solid_ = np.zeros((H, W), bool)
        for c in colors: solid_ |= IP._opened(M[c], R('thin_satin_below_mm'))
        broad = solid_ | IP._opened(~art, R('thin_satin_below_mm'))
        for c in [c for c in colors if c not in (ink, plate) and c not in lit]:
            q = IP.lines_drawn(M[c] & free_, broad, solid_, art)
            if q.any(): cl = len(rgb); pens.add(cl); thread[cl] = c; rgb = rgb + [rgb[c]]; lbl = np.where(q, cl, lbl); colors = colors + [cl]; lum = {**lum, cl: lum[c]}
        if pens: M = {c: lbl == c for c in colors}
        pens |= lit
    #      And what is sewn without its lines, because the judge says so: every feather, petal and scale a piece of its own colour number, so that each is a thing of its own with a way of its own; the lines go to the pieces, or
    #      are a gap between them (grain.py). What the judge said about the thing is said about each of its pieces
    grown = GR.divide(M, colors, ink, pens, art, (LL == 0) & (SL == 0), op, R('grain_gap_mm'), edge['ground'] if edge else None, GR.fitting(one_column), {thread.get(c, c) for c in pens}, rgb) if op is not None and not figure else None
    if grown:
        pcs = grown['piece']; bare_ = -1 if edge is None or edge['ground'] is None else edge['ground']; lbl = np.where(grown['gone'], bare_, lbl); num_ = grown['num'][pcs]; col_ = grown['col'][pcs]; new = []
        for c in sorted({int(c) for c in grown['col'][np.unique(pcs)[1:]]}):
            for k_ in range(int(grown['num'].max()) + 1):
                q = (pcs > 0) & (col_ == c) & (num_ == k_)
                if q.any(): cl = len(rgb); thread[cl] = thread.get(c, c); rgb = rgb + [rgb[c]]; lbl = np.where(q, cl, lbl); lum = {**lum, cl: lum[c]}; new.append(cl)
        colors = [c for c in colors if (lbl == c).any()] + new; M = {c: lbl == c for c in colors}; ink = ink if ink in colors else None; pens = {c for c in pens if c in colors}; lit = {c for c in lit if c in colors}; art = lbl >= 0; drawing = drawing & (art | ~grown['gone']); at_ = GR.points(pcs); objs_ = []
        for k_, o in enumerate(op.get('objects') or []):
            ids_ = grown['told'].get(k_)
            if not ids_: objs_.append(o); continue
            nm = o.get('name') or f'object {k_ + 1}'; say_ = {f: v for f, v in o.items() if f not in ('pieces', 'at', 'grows_from', 'base', 'direction')}
            for j, i in enumerate(ids_, 1): objs_.append(dict(say_, name=nm if j == 1 else f'{nm} {j}', pieces=[], at=[[at_[i][0] / W, at_[i][1] / H]], group=o.get('group') or nm, **({'direction': o['direction'], 'direction_fixed': True} if o.get('direction_fixed') else {})))
        op = dict(op, objects=objs_)
    _, PI = P.plan_parts(M, colors, lum, art, ink, bodies=not figure, areas=fig['areas'] if fig else None)      # (in a figure every connected shape is one object; in an illustration a big shape of the line colour by itself is a body with line work on it)
    if ink is not None and cells:
        li = ((LL > 0) | (SL > 0)) & M[ink]
        if li.any(): PI = dict(PI, line=PI['line'] & ~li, solid=PI['solid'] & ~li, alone=PI['alone'] & ~li)
    ic = a.get('inside_col') if a.get('inside_col') in colors else None
    if ic is not None: PI = dict(PI, line=M[ink] & (LL == 0) & (SL == 0), solid=np.zeros((H, W), bool), alone=np.zeros((H, W), bool))      # (an outline drawing in one colour is all lines)
    S = structure(PI, H, W); grounds = []; comp0 = PI['comp']; n0 = int(comp0.max()); joined = []
    if edge:                                                        # the ground of a patch is one thing, however many pieces the drawing on it leaves of it: all of its colour that reaches the edge (the border may have another colour: a navy ring round a cream plate)
        gc_ = edge['col'] if edge['ground'] is None else edge['ground']; at_ = np.unique(comp0[cv2.dilate(edge['cut'].astype(np.uint8), np.ones((5, 5), np.uint8)) > 0]); joined = [(gc_, [int(i) for i in at_ if i and PI['piece_col'][i] == gc_])]
    if plate is not None: lt_ = np.bincount(comp0[lets], minlength=n0 + 1) > 0; whole_plate = [int(i) for i in range(1, n0 + 1) if PI['piece_col'][i] == plate and not lt_[i]]; joined = [v for v in joined if v[0] != plate] + [(plate, whole_plate)]      # (all of a plate is one ground, also what shows of it between two legs)
    if ic is not None: joined.append((ic, [int(i) for i in range(1, n0 + 1) if PI['piece_col'][i] == ic]))      # what an outline drawing in one colour goes round is the surface of one thing, however many fields its lines make of it: one ground, the lines on it
    dotp = np.zeros(n0 + 1, bool)
    for p in PI['parts']:
        if p['dot']: dotp[np.unique(comp0[p['sl']][p['own']])] = True      # dots in a row on a ground of the line colour: each is a thing
    dotp[0] = False
    #      What the line colour is used for, place by place (take_apart), in an illustration. Read before anybody has said anything it gives the places their numbers, and these are what a judge speaks about; the plan itself speaks
    #      about places, not about the numbers of an earlier reading
    apart = ink is not None and not figure and bool((PI['line'] | PI['solid']).any()); plan_lost = []
    if first and apart: PI = take_apart(PI, S, None, [], colors, ink, dotp, H, W, joined, ic is not None, lit, pens); S = structure(PI, H, W)
    pc, kinds = PM.table(PI, M[ink] if figure else None) if first or figure else (comp0, ['colour'] * n0)
    if numbers is True: return dict(pc=pc, kinds=kinds, dark=M[ink] if ink is not None else np.zeros((H, W), bool), frame=frame)
    if first: PM.write(out_dir, lbl, rgb, pc, kinds, ink, PI.get('roles'), [dict(text=w['text'], sure=w['state'], colour=rgb[w['colour']], height_mm=word_sewing(w)['height'], m=np.isin(LL, [k_ for k_, q in enumerate(cells, 1) if q[0] == i])) for i, w in enumerate(words)] + blots + [dict(text='shadow of ' + ' '.join(words[i]['text'] for i in sh['words']), sure='shadow', colour=rgb[sh['colour']], m=sh['S']) for sh in shadows], frame, hexof, edge=edge, shades=a.get('shades_joined') or [], taken_for='outline drawing in one colour; what its lines go round is sewn too, as one ground in ' + hexof(rgb[ic]) if ic is not None else picture['kind'], cloth=a['paper_color'])
    if numbers: return None
    if not first:
        op, plan_lost = P.plan_at(op, pc, n0, M[ink] if ink is not None else None, changed=isinstance(asked_pic.get('line_colour'), str) or plate is not None)
        if plate is not None: op = the_plate(op, comp0, PI['piece_col'], plate, whole_plate, M)
    if op is not None and apart:
        for o in op.get('objects', []):                             # a ground in the line colour that the judge names (dots in a row are not islands: the ground is laid whole and the dots go on it)
            if not isinstance(o, dict) or o.get('base') != 'line_colour': continue
            g = PI['line'] & np.isin(S['near'], [i for i in o.get('pieces', []) if num(i) and 1 <= i <= n0])      # the line colour on its pieces, and each line that borders them to its far edge
            if g.any(): dd, ix = ndi.distance_transform_edt(~g, return_indices=True); g = PI['line'] & (dd <= S['d'][ix[0], ix[1]] + 1.5)
            if g.any() or o.get('dark_at'): grounds.append((g, o))
        PI = take_apart(PI, S, op, grounds, colors, ink, dotp, H, W, joined, ic is not None, lit, pens); S = structure(PI, H, W)
    RO = PI.get('roles'); ink_rows = RO['rows'] if RO else []
    n, k, bgl = S['n'], S['k'], S['bgl']; line, near, dside = PI['line'], S['near'], S['d']; comp, piece_col = PI['comp'], PI['piece_col']
    tuck = R('tuck_under_fill_mm') * PPM; lap = R('lap_under_stroke_max_mm') * PPM; small = R('blob_min_mm2') * PPM ** 2; split = R('split_satin_max_width_mm'); lost_mm2 = 0.0
    notes = []; things = [None]; times = {}
    def add(**kw): kw.update(id=len(things), deps=set(), objs=[], on=0); things.append(kw); return kw
    def note(name, field, why): notes.append(dict(object=name, field=field, why=why))
    for b_ in blots: note(f'lettering "{b_["text"]}"', 'too small', b_['too_small'])
    for w in words:
        if w['state'] in ('told', 'sure') and word_sewing(w)['height'] < R('letter_fine_thread_below_mm'): note(f'lettering "{w["text"]}"', 'thread', f'its letters are {word_sewing(w)["height"]} mm high: 60 wt thread and a 65/9 needle for them (40 wt thread: from {R("letter_fine_thread_below_mm"):g} mm)')
    for nm, why in cut_lost + plan_lost: note(nm, 'pieces', why)
    for nm, why in (RO or {}).get('unheard', ()): note(nm, 'type', f'asked for a fill: {why}')
    # ---- 2. things. The judge's grouping first, then what is left: pieces of one colour joined through their own line work, or through what lies on them
    pt = np.zeros(bgl + 1, np.int32); taken = np.zeros(n + 1, bool); top = 0; unused = set(); asks = {}
    of_letter = [0] * (len(cells) + 1); share = np.zeros((n + 1, len(cells) + 1)) if cells else None
    if cells: np.add.at(share, (comp.ravel(), LL.ravel()), 1)
    for k_, (w_, i_, w, q) in enumerate(cells, 1):                  # (letters that touch are one piece: it is the one's whose it is for the greater part, own_id says pixel by pixel)
        mine = [] if w['colour'] == ink else [int(i) for i in range(1, n + 1) if share[i, k_] > 0 and share[i, k_] >= share[i, 1:].max() and share[i, k_] > 0.3 * share[i].sum() and not taken[i]]
        t = add(kind='alone' if w['colour'] == ink else 'paint', col=w['colour'], pieces=mine, name_ko=f'글자 {q["ch"]}', letter=dict(ch=q['ch'], turn=q['turn'], word=w_, nth=i_, text=w['text'], known=LT.sew.known(q['ch']))); taken[mine] = True; pt[mine] = t['id']; of_letter[k_] = t['id']
    of_shadow = [0] * (len(shadows) + 1)
    for j, sh in enumerate(shadows, 1):
        mine = [] if sh['colour'] == ink else [int(i) for i in np.unique(comp[SL == j]) if i and not taken[i] and (SL[comp == i] == j).mean() > 0.5]
        t = add(kind='alone' if sh['colour'] == ink else 'paint', col=sh['colour'], pieces=mine, name_ko=f'글자 그림자 {" ".join(words[w_]["text"] for w_ in sh["words"])}', shadow=sh); taken[mine] = True; pt[mine] = t['id']; of_shadow[j] = t['id']
        t['carries'] = [u['id'] for u in things[1:] if u.get('letter') and u['letter']['word'] in sh['words']]
        for x in t['carries']: things[x]['deps'].add(t['id'])
    for j, o in enumerate(o for o in (op or {}).get('objects', []) if isinstance(o, dict)):
        name = o.get('name') or f'object {j + 1}'; typ = o.get('type'); ground = o.get('base') == 'line_colour' and ink is not None
        if o.get('base') and not ground: note(name, 'base', 'no ground in the line colour could be made of this: the entry is not used'); continue
        ask = dict(name=name, name_ko=o.get('name_ko'), asked=typ, wish='fill' if typ == 'fill' else 'satin' if typ in ('satin_band', 'split_satin', 'blob', 'strokes') else None,
                   direction=o.get('direction'), direction_fixed=bool(o.get('direction_fixed')), group=o.get('group'), layer=o.get('layer') if num(o.get('layer')) else None)
        if ask['layer'] is not None: top = max(top, ask['layer'])
        asks[id(o)] = ask
        ids = [i for i in o.get('pieces', []) if isinstance(i, int) and not isinstance(i, bool) and 1 <= i <= len(kinds)]
        for i in o.get('pieces', []):
            if i not in ids: note(name, 'pieces', f'there is no piece {i} in this picture')
        if ground: continue
        for c in sorted(set(int(piece_col[i]) for i in ids if i <= n)):
            mine = [i for i in ids if i <= n and piece_col[i] == c and not taken[i]]
            if mine: t = add(kind='paint', col=c, pieces=mine, **ask); taken[mine] = True; pt[mine] = t['id']
        unused |= {f for f in ('details', 'with_dark_shapes_on', 'knocked_out_by') if o.get(f) not in (None, 'default')}
    for f in sorted(unused): note(None, f, 'not used any more: a mark always lies on what it is drawn on, a solid dark area is always cut out of what is under it')
    for c, ids, dot in group_pieces(comp, near, line, n, piece_col, colors, ink, taken, dotp, H, W, joined): t = add(kind='paint', col=c, pieces=ids, **({'dot': True} if dot else {})); pt[ids] = t['id']
    for j in range(1, k + 1): pt[n + j] = add(kind='solid', col=ink, pieces=[])['id']
    own_id = pt[S['lab']]; terr = pt[near]; al, ka = ndi.label(PI['alone']); part = PI['part'] if RO else np.zeros((H, W), np.int32)
    if RO:
        own_id[part > 0] = 0                                        # (a mark is a mark, whichever way it is read)
        for j, r in enumerate(RO['areas'], 1):                      # what the judge said about a dark place goes to the area it became
            t = things[pt[n + j]]; t.update(declared=r['declared']); t.update({f: v for f, v in (asks.get(id(r['obj'])) or {}).items() if v is not None})
    if ka: first = len(things); [add(kind='alone', col=ink, pieces=[]) for _ in range(ka)]; own_id[al > 0] = al[al > 0] + first - 1; terr[al > 0] = own_id[al > 0]
    if cells: lt_ = LL > 0; own_id[lt_] = np.array(of_letter, own_id.dtype)[LL[lt_]]; terr[lt_] = own_id[lt_]
    if shadows: st_ = SL > 0; own_id[st_] = np.array(of_shadow, own_id.dtype)[SL[st_]]; terr[st_] = own_id[st_]
    pen_ids = [t['id'] for t in things[1:] if t['col'] in pens]
    if pen_ids:                                                     # a drawn line in a colour of its own is no thing that another line goes round or lies on: its place belongs to what is beside it or under it, like that of the other line work
        q = np.isin(terr, pen_ids); ok = (((own_id > 0) & ~np.isin(own_id, pen_ids)) | ~art) & ~line & (part == 0)
        if ok.any(): ix = ndi.distance_transform_edt(~ok, return_distances=False, return_indices=True); terr[q] = terr[ix[0][q], ix[1][q]]
    # ---- the line work: read as strokes, all of it at once. A stroke is an outline where it lies between two things and a
    #      mark where it lies on one. Marks are grouped by the thing they lie on; the outline is one thing.
    mark_id = np.zeros((H, W), np.int32); thin = np.zeros((H, W), bool); run_area = np.zeros((H, W), bool); sep = np.zeros((H, W), bool); sa = sb = terr
    marks = {}; outline = None; info_ink = {}; left_out = {}; unsure = []; net = line.copy()
    dark = np.zeros((H, W), np.int32)                               # line work that is part of a solid dark area after all (dark on dark): that area, per pixel
    def mark_on(host):
        if host not in marks: marks[host] = add(kind='mark', col=ink, pieces=[], host=host)
        return marks[host]
    beneath = PI['under'] if PI.get('under') is not None and RO else np.zeros((H, W), np.int32); hid = beneath < 0; own_was = own_id.copy() if hid.any() else None; line = line | hid; net = net | hid      # (what lies on the line work as a light mark is looked through: the strokes go on under it)
    ll, kl = ndi.label(line, np.ones((3, 3))); solid_ids = [t['id'] for t in things[1:] if t['kind'] == 'solid']
    for j, sl in enumerate(ndi.find_objects(ll), 1):                # a dot of the line colour by itself (a spot, a pupil) is one satin across it
        q1 = ll[sl] == j; a2 = q1.sum() / PPM ** 2
        if a2 >= R('blob_min_mm2') and not P.is_blob(q1): continue
        bx = crop(sl, 14, H, W); q0 = ll[bx] == j; host = int(pt[np.bincount(near[sl][q1]).argmax()])
        if a2 < R('blob_min_mm2'):                                  # (a sliver along a solid dark area is the rim of that area, which was cut off it, and no dot)
            v = own_id[bx][(cv2.dilate(q0.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & ~q0]; v = v[np.isin(v, solid_ids)]
            if len(v) >= 0.2 * np.count_nonzero((cv2.dilate(q0.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & ~q0): host = int(np.bincount(v).argmax())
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
        if RO:                                                      # where the judge's layers and a contour that runs on far straighter say different things: places for a second look
            nm = RO['names']; fx, fy, fw, fh = frame or (0, 0, 1, 1); unsure = [dict(at=[round((x / W - fx) / fw, 4), round((y / H - fy) / fh, 4)], runs_on=nm.get(a), straighter=nm.get(b)) for x, y, a, b in LN['info'].get('asks') or [] if nm.get(a) and nm.get(b)]
        net &= ~LN['to_ground']; own_id[LN['to_ground']] = terr[LN['to_ground']]
        sep = net & (sa != sb); info_ink = dict(LN['info'], rim_to_solid_mm2=round(float(LN['to_ground'].sum()) / PPM ** 2, 1)); gone = set(); tid = np.zeros(len(lobjs) + 1, np.int32)
        is_mark = np.array([False] + [o['sep'] < 0.5 for o in lobjs]); ml, km = ndi.label(net & is_mark[who], np.ones((3, 3)))
        for j, sl in enumerate(ndi.find_objects(ml), 1):            # marks that hang together are judged together: columns, or - a chunk, or wider than a satin goes - one fill on top of what it lies on
            q1 = ml[sl] == j; ks = [int(v) - 1 for v in np.unique(who[sl][q1])]; sat = [lobjs[v] for v in ks if lobjs[v]['kind'] == 'satin' and not lobjs[v].get('dot')]
            if not sat: continue
            tot = sum(poly_mm2(o) for o in sat); stub = stub_mm2(sat, lobjs); widest = max(o['width'] for o in sat)
            why = (f'a column of it would be {widest:.1f} mm wide, more than a split satin goes' if widest > split else
                   f'{stub / tot:.0%} of it would be columns shorter than two widths: a chunk, not strokes' if len(sat) >= 2 and stub > R('stroke_stub_max_share') * tot and has_room(q1) else None)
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
            bx = crop(r['box'], int(R('tuck_under_fill_mm') * PPM) + 14, H, W); q = (part[bx] == j) | (beneath[bx] == j)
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
            if any(o['kind'] == 'net' for o in mine): run_area[r['bx']] |= r['q'] & ~np.any([geom.cover(np.zeros((H, W), np.uint8), o['poly'])[r['bx']] > 0 for o in mine if o['kind'] == 'satin'] or [np.zeros(r['q'].shape, bool)], axis=0)
    if (beneath != 0).any(): q = beneath != 0; mark_id[q] = 0; run_area &= ~q; dark[q] = 0
    if hid.any(): line = line & ~hid; net &= ~hid; sep = sep & ~hid; thin = thin & ~hid; own_id[hid] = own_was[hid]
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
    for o in (op or {}).get('objects', []):                         # what the judge says about a shape of the line colour that stands alone, or about an area of a drawing in one colour, goes to the thing it became (the other dark places were heard in take_apart)
        for x, y in o.get('dark_at') or [] if isinstance(o, dict) else []:
            t = things[int(own_id[min(int(y), H - 1), min(int(x), W - 1)])]
            if t and (t['kind'] == 'alone' or (t['kind'] == 'solid' and figure)) and not t.get('letter') and not t.get('shadow'):
                for f, v in (asks.get(id(o)) or {}).items():
                    if v is not None: t.setdefault(f, v)
    line_layer = (op or {}).get('line_work', {}).get('layer') if op else None; line_layer = line_layer if num(line_layer) else top + 1
    tsl = ndi.find_objects(np.where(np.isin(own_id, pen_ids), own_id, terr), len(things) - 1); nT = len(things); times['things'] = time.time() - t0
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
        the thing above it. A line drawn on the dark lies on whatever dark it touches."""
        ty, tx = things[y], things[x]
        return ty['col'] in pens or contact.get((y, x), 0) >= 0.5 * edge_all[y] or bool(tx.get('declared') and ty.get('layer') is not None and tx.get('layer') is not None and ty['layer'] > tx['layer'])
    solids_at = {}; edge_ln = edge_lw.copy()                        # (edge_ln: line work only, without the dark areas)
    for (y, x), v in contact.items():
        if things[x]['kind'] != 'solid': continue
        edge_lw[y] += v                                             # a dark area of the line colour is line work too: it is sewn after the colours and covers their edge
        if things[y]['kind'] == 'paint': solids_at.setdefault(y, []).append(x)
    def to_fill(t, why, must=False):
        if t.get('recipe') in ('strokes', 'run') and t.get('trial'): run_area[t['bx']] &= ~t['trial'][2]
        t.update(recipe='fill', why=why, objs=[], must=must)
    def rest_of(t):
        """The parts of a thing (as it is drawn) that none of its columns and lines cover, as far as a satin fits in them: [mask in its crop]"""
        bx = t['bx']; own = own_id[bx] == t['id']; m = run_area[bx].astype(np.uint8); d = np.array([bx[1].start, bx[0].start])
        for o in t['objs']:
            if o['kind'] == 'satin': geom.cover(m, np.asarray(o['poly']) - d)
        q = cv2.morphologyEx((own & (cv2.dilate(m, geom.ell(0.3)) == 0)).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(R('satin_min_draw_mm'))); lab, k = ndi.label(q); a_ = np.bincount(lab.ravel(), minlength=k + 1)
        return [lab == j for j in range(1, k + 1) if a_[j] >= R('blob_min_mm2') * PPM ** 2]
    def fill_rest(t, part):
        """A column of its own for a part the others left over, going in under or over them by as much as a stroke does (overlap_small_mm); a small one is a dot. -> [objects]"""
        bx = t['bx']; own = own_id[bx] == t['id']; q = own & (cv2.dilate(part.astype(np.uint8), geom.ell(2 * R('overlap_small_mm'))) > 0); col, _ = one_column(q, ground=t.get('gnd'), ext=1.0, off=max(R('column_off_max_mm2'), 0.1 * float(q.sum()) / PPM ** 2))
        if col is not None: col['of'] = (bx, q); return [P.moved(col, bx[1].start, bx[0].start)]
        U = np.zeros((H, W), bool); U[bx] = q; objs_ = [o for o in ST.decompose(U)[0] if o['kind'] == 'satin' and sewable(o)]
        if objs_:
            for o in objs_: o['deps'] = set(); o['dep_objs'] = []
            return objs_
        if P.is_blob(q): ys, xs = np.nonzero(q); return [P.min_dot(xs, ys, (bx[0].start, bx[1].start))[0]]
        return []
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
        In a band that the judge wants in satin, whatever lies in it: the badge on a belt does not cut the belt in two. Cloth that shows through a hole stays open, and so does a hole in which something lies
        that the judge puts on an earlier layer: the pane of a porthole does not lie on its frame, the frame goes round it. -> (shape, the things)"""
        hole = ndi.binary_fill_holes(shape) & ~shape; lab, k = ndi.label(hole); out = shape; on = set(); below = lambda i: t.get('layer') is not None and things[i].get('layer') is not None and things[i]['layer'] < t['layer']
        for j in range(1, k + 1):
            q = lab == j; ids = [int(i) for i in np.unique(own_id[t['bx']][q]) if i and i != t['id']]
            if not ids or any(things[i]['kind'] not in ('paint', 'alone', 'solid') or below(i) for i in ids) or (lbl[t['bx']][q] < 0).any(): continue
            ys, xs = np.nonzero(q); a, b = sorted(v + 1 for v in cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32))[1])
            if a <= (split if t.get('asked') in ('satin_band', 'split_satin') else R('detail_on_top_max_mm')) * PPM and b <= R('blob_max_aspect') * a: out = out | q; on |= set(ids)
        got = with_beside(t, out); return got[0], on | got[1]
    def with_beside(t, shape):
        """... and with the bays closed that small things make which lie on a round thing at its rim (the shine along the edge of a knob, an eye, a button): what lies on a thing at its side does not cut it
        either. It lies on it if it runs along it for on_rim_touch_share of its own edge, is much smaller, and the two together are a round, convex shape, rounder than the thing without it. Not what the judge
        puts on an earlier layer."""
        x0, y0 = t['bx'][1].start, t['bx'][0].start; bx = crop((slice(y0, t['bx'][0].stop), slice(x0, t['bx'][1].stop)), int(R('detail_on_top_max_mm') * PPM), H, W); dy, dx = y0 - bx[0].start, x0 - bx[1].start
        def round_as(m): c = max(cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea); return 4 * math.pi * cv2.contourArea(c) / max(cv2.arcLength(cv2.approxPolyDP(c, 1.0, True), True), 1.0) ** 2, cv2.contourArea(c) / max(cv2.contourArea(cv2.convexHull(c)), 1.0)
        lab, k = ndi.label(shape); out = shape; on = set(); ids_ = own_id[t['bx']]; K3 = np.ones((3, 3), np.uint8)
        for j in range(1, k + 1):
            q = lab == j; ar = int(q.sum())
            if ar < R('blob_min_mm2') * PPM ** 2: continue
            ring = (cv2.dilate(q.astype(np.uint8), geom.ell(0.25)) > 0) & ~q; near_ = [int(i) for i in np.unique(ids_[ring]) if i and i != t['id']]; r0 = None
            for i in near_:
                u = things[i]
                if u['kind'] not in ('paint', 'alone', 'solid') or u['col'] == t['col'] or t.get('layer') is not None and u.get('layer') is not None and u['layer'] < t['layer']: continue
                full_ = own_id[bx] == i; ul, un = ndi.label(full_)
                for v in np.unique(ul[dy:dy + shape.shape[0], dx:dx + shape.shape[1]][ring & (ids_ == i)]):
                    if not v: continue
                    m = ul == v; mi = m[dy:dy + shape.shape[0], dx:dx + shape.shape[1]]
                    if m.sum() > R('on_rim_max_share') * ar or mi.sum() < m.sum(): continue      # (as large as the thing itself, or it goes on beyond it)
                    edge_ = (cv2.dilate(mi.astype(np.uint8), K3) > 0) & ~mi; grown_ = cv2.dilate(q.astype(np.uint8), geom.ell(0.25)) > 0
                    if os.environ.get('RIM_DEBUG'): print('RIM', t['id'], t.get('name'), 'part', j, round(ar / PPM ** 2, 1), 'mm2; thing', i, u.get('name'), round(float(m.sum()) / PPM ** 2, 1), 'mm2 touches', round(float((edge_ & grown_).sum()) / max(float(edge_.sum()), 1.0), 2), 'round alone', [round(x, 2) for x in round_as(q)], 'together', [round(x, 2) for x in round_as(cv2.morphologyEx((q | mi).astype(np.uint8), cv2.MORPH_CLOSE, geom.ell(0.5)) > 0)])
                    if not edge_.any() or float((edge_ & grown_).sum()) / float(edge_.sum()) < R('on_rim_touch_share'): continue
                    if r0 is None: r0 = round_as(q)
                    both = cv2.morphologyEx((q | mi).astype(np.uint8), cv2.MORPH_CLOSE, geom.ell(0.5)) > 0; r1 = round_as(both)
                    if r1[0] < max(R('on_rim_round_min'), r0[0] + 0.02) or r1[1] < 0.93: continue
                    out = out | both; on.add(i)
        return out, on
    def judge_strokes(cands, col):
        """The things of one colour that no single column covers, read as strokes together.
        A ground (the line work of the drawing lies on it and around it) is flat under those lines: a fill - unless it is
        bands no wider than a plain satin: every part of it one band (a border, a stripe, rows cut by lines), or long
        bands that meet (a ring with a stem); or the judge asked for satin and the columns along it are good ones; or it
        is too thin for a fill to lie in.
        A shape by itself (a letter, a drawing on the cloth) is its strokes if they are good ones; if they are not, it is a
        fill where a fill has room and strokes all the same where it has none."""
        res = {}; info = None; as_run = np.zeros((H, W), bool)
        for some, least in (([t for t in cands if not t.get('letter')], R('run_max_width_mm')), ([t for t in cands if t.get('letter')], R('satin_min_draw_mm'))):      # (a letter that its usual strokes do not explain is sewn like the rest of its word all the same: satin as far as it can be)
            if not some: continue
            U = np.zeros((H, W), bool); uid = np.zeros((H, W), np.int32)
            for t in some: U[t['bx']] |= t['read']; uid[t['bx']][t['read']] = t['id']
            with ST.said(run_max_width_mm=least): got, i_, r_ = strokes_of(U, uid, some, H, W)
            res.update(got); as_run |= r_; info = i_ if info is None else info
        for t in cands:
            mine, hard, soft, left, n_str, wide, band = res[t['id']]; t['trial'] = (mine, left, as_run[t['bx']] & t['shape'])
            if t.get('letter') and any(o['kind'] == 'satin' for o in mine): as_strokes(t, f'the letter {t["letter"]["ch"]} of "{t["letter"]["text"]}", drawn in a way its usual strokes do not explain: satin columns along the strokes it is drawn with')
            elif t['col'] in pens and mine: as_strokes(t, 'lines drawn on a dark surface: sewn after it, on top of it, as satin columns along them' if t['col'] in lit else 'lines in a colour of their own: sewn after what they lie on, as satin columns along them')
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
    pend = {}; infos = {}; beside_ = set(); held_ = set(PI.get('held') or ())
    for c in pens:                                                  # drawn lines in a colour of their own: all of a colour together are sewn after the line work, if they run along it for a fair part of their edge (it would take a strip off them), or none of them
        ids_ = [t['id'] for t in things[1:] if t['col'] == c]
        if ids_ and edge_ln[ids_].sum() >= R('pen_line_beside_share') * edge_all[ids_].sum(): beside_.add(c)
    for t in [t for t in things[1:] if t['kind'] in ('paint', 'alone')]:
        sl = tsl[t['id'] - 1]
        if sl is None: t.update(recipe='none', why='no pixel of it is left', area=0.0); continue
        bx = crop(sl, 14, H, W); own = own_id[bx] == t['id']; on_ = [v for v in t.get('pieces') or () if v in held_]; t['above'] = outline is not None and (t['col'] in beside_ or (t.get('layer') is not None and t['layer'] > line_layer) or bool(on_))
        for v in np.unique(beneath[bx][own & (beneath[bx] > 0)]) if on_ else (): t['deps'].add(marks[('part', int(v))]['id']) if ('part', int(v)) in marks else None
        if os.environ.get('LIT_DEBUG') and t['col'] in pens: print('LIT', t['id'], P.hexof(rgb[t['col']]), 'on the dark' if t['col'] in lit else 'pen', 'area', round(float(own.sum()) / PPM ** 2, 1), 'share beside line work', round(float(edge_ln[t['id']]) / max(float(edge_all[t['id']]), 1), 2), 'length beside', round(float(edge_ln[t['id']]) / 2 / PPM, 1), 'above' if t['above'] else '', t.get('name'), 'layer', t.get('layer'), 'line layer', line_layer)
        on_dark = [x for x in solids_at.get(t['id'], ()) if lies_on(t['id'], x)]; beside = [x for x in solids_at.get(t['id'], ()) if x not in on_dark]
        nc = near[bx]
        if t['above'] or t['col'] in pens: shape = own.copy()       # sewn on top of the line work, or a line itself: its own size
        elif on_dark: shape = (terr[bx] == t['id']) & ~sep[bx]      # it lies on a dark area and is sewn after the line colour: its own size and the marks on it
        else:
            shape = (terr[bx] == t['id']) & (~sep[bx] | (dside[bx] <= tuck))      # its own pixels, the marks on it, and a tuck under its outline
            if beside:                                              # ... and under a dark area beside it, which is sewn after it like the rest of the line colour
                d_, ix = ndi.distance_transform_edt(~own, return_indices=True); zone = np.isin(own_id[bx], beside) & (d_ <= tuck); shape = shape | zone; nc = np.where(zone, nc[ix[0], ix[1]], nc)
        ys, xs = np.nonzero(own); ra, rb = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32))[1] if len(ys) else (0, 0)
        de = edt(np.pad(own, 1))[1:-1, 1:-1]; widest = 2 * float(de.max()) / PPM; under = float(edge_lw[t['id']]) / max(float(edge_all[t['id']]), 1.0)
        t.update(bx=bx, shape=shape, area=float(own.sum()) / PPM ** 2, widest=widest, typ=mid_width(own), aspect=(max(ra, rb) + 1) / (min(ra, rb) + 1),
                 room=widest >= R('fill_min_width_mm') and has_room(own), under_lines=under, ground=not t['above'] and under >= R('ground_edge_share'))
        # a ground can be a fill where a fill can lie: with the marks on it, it is at least fill_narrow_part_mm wide along most of its length
        ds = edt(np.pad(shape, 1))[1:-1, 1:-1]; ss = skeletonize(shape); t['can_fill'] = t['room'] or (t['ground'] and ss.any() and 2 * float(np.median(ds[ss])) / PPM >= R('fill_narrow_part_mm'))
        # a band under line work is a satin up to the width of a plain satin (beyond that it is a flat area), unless the judge says it is a band: then, like a shape by itself, up to the width of a split satin (what is wider than a plain one is split when it is sewn)
        t['wmax'] = split if not t['ground'] or t.get('asked') in ('satin_band', 'split_satin') or not t['can_fill'] else R('satin_max_width_mm')
        t['read'] = shape; t['gnd'] = gnd = None if t['above'] or on_dark else sep[bx]      # (where it is cut off by a line it goes on under that line)
        if t.get('letter'):
            if t['letter']['known'] and not force.get(t['id']) and letter_columns(t, shape, bx, split): continue
            if not t['letter']['known'] and signs(t, shape, bx, gnd): continue
            if t['typ'] <= split: t['why_not_one'] = t.get('why_not_letter') or ('its strokes left a hole' if force.get(t['id']) else 'no letter with strokes'); pend.setdefault(t['col'], []).append(t); continue      # read as strokes like any other shape: lettering is satin
        if t.get('shadow'):
            if not force.get(t['id']) and shadow_columns(t, [things[x] for x in t['carries']]): continue
            shape = shape | ((LL[bx] > 0) & (edt(~own) <= R('letter_shadow_tuck_mm') * PPM)); t['shape'] = t['read'] = shape      # (not to be built from the letters: its own shape, as far under them)
            if t['typ'] <= split: t['why_not_one'] = t.get('why_not_shadow') or 'as the shadow of the letters it left a hole'; pend.setdefault(t['col'], []).append(t); continue
        if tiny(t, own, bx): continue
        if grown and (ids_ := [int(i) for i in np.unique(grown['piece'][bx][own]) if i]):      # what grows: its columns slant from its shaft, or it is filled along the way it grows (grain.sew)
            ix_ = ndi.distance_transform_edt(~own, return_distances=False, return_indices=True); of_ = np.where(shape, grown['piece'][bx][ix_[0], ix_[1]], 0); objs_ = []; why_ = 'the judge wants it filled' if t.get('wish') == 'fill' else None
            thin_ = np.zeros((H, W), bool); kin_ = [j for i in ids_ for j in grown['petal'].get(i, ()) if j not in ids_]
            if why_ is None and t['room'] and kin_:                 # one petal is sewn one way, also where it goes over from one tone into another
                def filled(j):
                    if 'fills' not in grown: grown['fills'] = {}
                    if j not in grown['fills']: ys, xs = np.nonzero(grown['piece'] == j); q = grown['piece'][ys.min():ys.max() + 1, xs.min():xs.max() + 1] == j; o_ = np.array([xs.min(), ys.min()]); grown['fills'][j] = has_room(q) and GR.sew(np.pad(q, 4), grown['flow'][j][1] if j in grown['flow'] else np.array([1.0, 0.0]), one_column, SG, j in grown['veined'], grown['fan'][j] - o_ + 4 if j in grown['fan'] else None)[0] is None
                    return grown['fills'][j]
                if any(filled(j) for j in kin_): why_ = 'the petal goes over from one tone into another, and the rest of it is a fill'
            for i in ids_ if why_ is None else []:
                got_, why_ = GR.sew(of_ == i, grown['flow'][i][1] if i in grown['flow'] else np.array([1.0, 0.0]), one_column, SG, i in grown['veined'], grown['fan'][i] - np.array([bx[1].start, bx[0].start]) if i in grown['fan'] else None)
                if got_ is None and GR.a_line(of_ == i, one_column): thin_[bx] |= of_ == i; why_ = None; continue      # (a single barb: a line)
                if got_ is None: break
                if grown['over'].any(): got_ = [o for o in (GR.seen(o, grown['piece'][bx] == i, grown['over'][bx], SG) for o in got_) if o]
                for o in got_: o['of'] = (bx, of_ == i); objs_.append(P.moved(o, bx[1].start, bx[0].start))
            if why_ is None and thin_.any():
                ro_, _, _, _, run_ = ST.decompose(thin_)
                for o in ro_: o['dep_objs'] = [ro_[j] for j in o.get('deps', ())]
                objs_ += ro_; run_area[bx] |= (run_ & thin_)[bx]
            if why_ is None and objs_: t.update(recipe='satin', objs=objs_, why='one piece of what grows there: ' + ('a line along it' if thin_.any() else 'satin across its shaft'), grown=True); continue
            if t['room'] or t.get('wish') == 'fill' or t.get('direction_fixed'):      # (what is too narrow for a fill everywhere - a tuft of small lobes, a forked barb - is read as strokes like any other shape: one column along each lobe)
                i = max(ids_, key=lambda i: (of_ == i).sum())
                if i in grown['flow'] and not t.get('direction_fixed'): a_ = grown['flow'][i][1]; t.update(direction=round(float(np.degrees(np.arctan2(-a_[1], a_[0]))) % 180, 1), grown=True)
                if t.get('wish') != 'fill' and not t.get('direction_fixed'):
                    if 'way' not in grown: grown['way'] = FN.drawn_way(path, frame, H, W)
                    t['fan'] = dict(at=grown['fan'].get(i), way=grown['way'])
                    if i in grown['petal']:
                        v = grown['petal'][i]
                        if v[0] not in grown.setdefault('petals', {}): ys, xs = np.nonzero(np.isin(grown['piece'], v)); sl_ = (slice(int(ys.min()), int(ys.max()) + 1), slice(int(xs.min()), int(xs.max()) + 1)); grown['petals'][v[0]] = dict(all=(np.isin(grown['piece'][sl_], v), sl_))
                        t['fan']['petal'] = grown['petals'][v[0]]
                to_fill(t, f'one piece of what grows there; {why_}: a fill along the way it grows'); continue
            t['why_not_one'] = why_
        if t['col'] in pens: t['why_not_one'] = 'drawn lines'; pend.setdefault(t['col'], []).append(t); continue      # (read as strokes, all of one colour together: one pen)
        full, on = with_small(t, shape)
        if on: t['carries'] = on; t['full'] = full; t['read'] = full
        if t.get('wish') == 'fill': to_fill(t, 'the judge asked for a fill', True); continue
        if force.get(t['id'], 0) >= 2: to_fill(t, 'satin columns along it left a hole: one fill', True); continue
        if t['widest'] > split: to_fill(t, f'{t["widest"]:.1f} mm across at its widest: more than a split satin goes', True); continue
        # a body: so much of it is wider than a plain satin goes that columns along it would be split satins meeting in fans. A fill - unless the judge says it is a band
        t['body'] = float(cv2.morphologyEx(np.pad(own.astype(np.uint8), 1), cv2.MORPH_OPEN, geom.ell(R('satin_max_width_mm'))).sum()) / max(float(own.sum()), 1.0) if widest > R('satin_max_width_mm') else 0.0
        if t['body'] >= R('body_min_share') and t.get('asked') not in ('satin_band', 'split_satin'): to_fill(t, f'{t["body"]:.0%} of it is wider than a plain satin goes: a body, not strokes'); continue
        def wide(col): return f'a band {col["width"]:.1f} mm wide under line work, more than a plain satin goes: a flat area' if col['width'] > t['wmax'] else None
        def column(q, all_):                                        # over the shape q, going through under what lies on it (all_: with that). A ring as thin as a line round a small thing stays a ring
            least = R('satin_min_draw_mm') if t.get('asked') in ('satin_band', 'split_satin', 'strokes') else None; c, w = one_column(q, ground=gnd, ext=1.0, least=least)
            if all_ is None or (c is not None and c.get('ring') and c['width'] <= R('patch_edge_mm')): return c, w, q
            return *one_column(all_, ground=gnd, ext=1.0, least=least), all_
        def whole():
            col, why, cov = column(shape, full if on else None)
            if col is not None and wide(col): col, why = None, wide(col)
            if col is not None: col['of'] = (bx, cov); t.update(recipe='satin', objs=[P.moved(col, bx[1].start, bx[0].start)], why='one column covers it')
            else: t['why_not_one'] = why + (('; ' + t['why_not_one']) if t.get('why_not_one') else '')
            return col is not None
        def per_piece():                                            # a band cut into rows by lines: one column per row, or none
            cols = []; slivers = np.zeros((H, W), bool)
            mine_ = np.where(np.isin(nc, t['pieces']) & shape, nc, 0); ix = ndi.distance_transform_edt(mine_ == 0, return_distances=False, return_indices=True); of_ = mine_[ix[0], ix[1]]      # (under what lies on it it goes through, piece by piece too: the shine on a knob belongs to the piece round it)
            for i in t['pieces']:
                qi = shape & (of_ == i); all_ = full & (of_ == i) if on else None; all_ = all_ if on and (all_ & ~qi).any() else None
                if qi.sum() < small:
                    if qi.sum() >= R('speck_max_mm2') * PPM ** 2: ys, xs = np.nonzero(qi); cols.append(P.min_dot(xs, ys, (bx[0].start, bx[1].start))[0])
                    continue
                c1, w1, qi = column(qi, all_)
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
    cand = [t for t in things[1:] if t['kind'] in ('paint', 'alone') and t.get('recipe') not in (None, 'none') and t['area'] >= R('blob_min_mm2') and not t.get('letter') and not t.get('shadow')]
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
        broad_ = sorted((t for t in figs if t['widest'] > R('satin_max_width_mm') and not t.get('must')), key=lambda t: -t['widest'])      # (a split satin is no plain surface: needle points in it, like a tatami)
        want = asked_pic.get('texture') if asked_pic.get('texture') in ('fill', 'satin') else None
        tex = want or ('fill' if must or broad_ or (figs and Af >= R('figure_fill_min_share') * A) else 'satin')
        why = ('the judge asked for it' if want else f'{len(must)} of its {len(figs)} objects cannot be satin: ' + '; '.join(dict.fromkeys(t['why'] for t in must[:3])) if must else
               f'{len(broad_)} of its {len(figs)} objects are wider than a plain satin goes (up to {broad_[0]["widest"]:.1f} mm): a split satin has needle points in it like a tatami, so the whole figure is tatami' if broad_ else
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
        g = [t for t in g if not t.get('grown')]                    # (a feather sewn along its own shaft stays so)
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
    bare_left = []                                                  # nothing of a thing stays bare without a word: what its columns leave over gets a column of its own, and what nothing can be made for is reported
    for t in things[1:]:
        if t['kind'] not in ('paint', 'alone') or t.get('recipe') not in ('satin', 'strokes', 'run', 'dot') or 'bx' not in t: continue
        for part in rest_of(t):
            y_, x_ = (float(v.mean()) for v in np.nonzero(part)); a_ = float(part.sum()) / PPM ** 2; got = fill_rest(t, part)
            for o in got:
                if 'bpts' not in o: P.finish(o, H, W)
            t['objs'] = t['objs'] + got; bare_left.append((a_, bool(got)))
            note(t.get('name') or f'thing {t["id"]}', 'left over', f'{a_:.1f} mm2 of it at ({(x_ + t["bx"][1].start) / PPM:.0f}, {(y_ + t["bx"][0].start) / PPM:.0f}) mm were left bare by its columns: ' + ('they got a column of their own' if got else 'no column can be made for them, they stay bare'))
    for t in things[1:]:
        if t.get('letter'):
            if 'sewing' not in words[t['letter']['word']]: words[t['letter']['word']]['sewing'] = word_sewing(words[t['letter']['word']])
            for j, o in enumerate(t['objs']): o['word'] = (t['letter']['word'], t['letter']['nth'], j); o['sew'] = words[t['letter']['word']]['sewing']
        elif t.get('shadow') and t['objs'] and all(o.get('shadow') for o in t['objs']): letter_by_letter(t, [things[x] for x in t['carries']])
    for w_, w in enumerate(words):                                  # (the strokes of a word give way to its openings)
        if 'sewing' not in w: continue
        xs, ys = np.concatenate([q['xs'] for q in w['cells']]), np.concatenate([q['ys'] for q in w['cells']]); m_ = np.zeros((int(np.ptp(ys)) + 1, int(np.ptp(xs)) + 1), bool); m_[ys - ys.min(), xs - xs.min()] = True
        give_way([o for t in things[1:] if t.get('letter') and t['letter']['word'] == w_ for o in t['objs']], m_, int(xs.min()), int(ys.min()), w['sewing'])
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
    turn = {}; depth_ = lambda t: t['layer'] if t.get('layer') is not None else line_layer if t['col'] == ink else top + 0.5
    key = lambda t: (depth_(t), t['col'] == ink, t['recipe'] != 'fill', turn.get(thread.get(t['col'], t['col']), 0), -t['area'], t['id'])
    rank = np.full(nT, -1.0); isf = np.zeros(nT, bool)
    for i, t in enumerate(sorted(ranked, key=key)): rank[t['id']] = i; isf[t['id']] = t['recipe'] == 'fill'
    # (a, b): b is sewn after a. A satin comes after a fill that it touches. A fill of the line colour comes after the things of
    # colour that it touches - fills are laid side by side, the line colour last, the outline over all of it - except a satin
    # that lies on it (lies_on): that one is sewn on top of it, after the line colour.
    live = [(x, y) for x, y in touch if rank[x] >= 0 and rank[y] >= 0]; inkf = lambda x, y: isf[x] and things[x]['col'] == ink and things[y]['col'] != ink
    on_top = {(x, y) for x, y in live if inkf(x, y) and not isf[y] and lies_on(y, x)}
    before = {(x, y) for x, y in live if isf[x] and not isf[y] and not inkf(x, y)} | on_top | {(y, x) for x, y in live if inkf(x, y) and (x, y) not in on_top}
    pen_ = {t['id'] for t in ranked if t['col'] in pens}; after_ = {(x, y) for x, y in live if y in pen_ and x not in pen_}; before = (before | after_) - {(y, x) for x, y in after_}      # a drawn line is sewn after all that it touches
    for x, y in after_:
        if not isf[x]: things[y]['deps'].add(x)
    carried = {(t['id'], x) for t in ranked for x in t.get('carries', ()) if rank[x] >= 0}; before = (before | carried) - {(y, x) for x, y in carried}      # what lies on a thing that goes through under it is sewn after it
    for x, y in carried:
        if not isf[x]: things[y]['deps'].add(x)                     # (under a fill that is found out below, by what it really goes under)
    # Of two fills that lie side by side at the same depth either can go first. So all of one colour go before all of another, and of the orders of the colours that one is taken that needs the fewest changes of thread (largest first by the first, and red, green and red again came of it)
    side = {(x, y) for x, y in live if x < y and isf[x] and isf[y] and things[x]['col'] != things[y]['col'] and depth_(things[x]) == depth_(things[y]) and (things[x]['col'] == ink) == (things[y]['col'] == ink) and (x, y) not in before and (y, x) not in before}
    if side:
        col_ = lambda t: thread.get(t['col'], t['col']); us = [t for t in things[1:] if t['id'] and (rank[t['id']] >= 0 or (t['kind'] in ('mark', 'outline') and t['objs']))]; at_ = {t['id']: i for i, t in enumerate(us)}; wait = [set() for _ in us]
        for x, y in before: wait[at_[y]].add(at_[x])
        for x, y in live:                                           # (what lies at another depth waits for what lies under it)
            if isf[x] and depth_(things[x]) < depth_(things[y]) and (y, x) not in before: wait[at_[y]].add(at_[x])
        for i, t in enumerate(us):
            if t.get('host') in at_: wait[i].add(at_[t['host']])
            if outline is not None and outline['id'] in at_ and t.get('above'): wait[i].add(at_[outline['id']])
        if outline is not None and outline['id'] in at_: o_ = at_[outline['id']]; wait[o_] = {i for i, t in enumerate(us) if i != o_ and not t.get('above') and not any(us[j].get('above') for j in wait[i])}
        hue = sorted({col_(things[i]) for v in side for i in v}, key=lambda c: -sum(t['area'] for t in ranked if col_(t) == c and t['recipe'] == 'fill'))
        def changes(order):
            nth = {c: i for i, c in enumerate(order)}; w_ = [set(v) for v in wait]
            for x, y in side:
                if nth[col_(things[x])] > nth[col_(things[y])]: x, y = y, x
                w_[at_[y]].add(at_[x])
            st, br = schedule([dict(col=col_(t), deps=w_[i], cls=0 if t['recipe'] == 'fill' else 1, area=t.get('area', 0.0)) for i, t in enumerate(us)], None if ink in thread else ink, 12); return len(st) + 3 * br
        best = changes(hue); better = True
        while better:
            better = False
            for i in range(len(hue)):
                for j in range(i + 1, len(hue)):
                    v = hue[:]; v[i], v[j] = v[j], v[i]; c_ = changes(v)
                    if c_ < best: best, hue, better = c_, v, True
        turn = {c: i for i, c in enumerate(hue)}
        for i, t in enumerate(sorted(ranked, key=key)): rank[t['id']] = i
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
    kin = lambda t: (('named', t['name']) if t.get('name') and num(t.get('direction')) else grain(t), str(t.get('direction')))      # (the parts of one object that the judge gave one direction are turned together, or not at all)
    for t in fills:
        bx = crop(tsl[t['id'] - 1], 4, H, W); o = own_id[bx]; q = o == t['id']; rk = rank[t['id']]
        if q.any(): bare = ~net[bx] & (mark_id[bx] == 0) & (~edge['zone'][bx] if edge else True) & ((o == 0) | (isf[o] & (rank[o] < rk))); seen.setdefault(kin(t), []).extend(edge_run(q, lambda p, bare=bare: bare[p[:, 1].round().astype(int).clip(0, bare.shape[0] - 1), p[:, 0].round().astype(int).clip(0, bare.shape[1] - 1)]))
    def shows_through(u, t):
        """A piece in the colour of the fill t that lies in what is sewn on that fill: the fill shows there, nothing is sewn on it. From here on it is that fill: what is sewn later beside it does not go under it"""
        if 'bx' in u: run_area[u['bx']] &= ~(own_id[u['bx']] == u['id'])
        u.update(alone=dict(sewn_as=u['recipe'], why=u['why']), recipe='none', objs=[], why=f'the fill around it ({t.get("name") or "thing " + str(t["id"])}) is its colour and is sewn through under what lies between them: that fill shows here, nothing is sewn on it'); rank[u['id']] = rank[t['id']]; isf[u['id']] = True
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
                    if u['col'] == t['col'] and u['kind'] in ('paint', 'alone') and u.get('objs'): shows_through(u, t)      # its own colour inside that hole (the counter of a letter on it)
                    else: u['deps'].add(t['id']); u['on'] = t['id']
        for x in [int(x) for x in np.unique(o[shape]) if x and x != t['id']]:      # ... and where the hole was too small to be one, or the strokes beside it so thin that the fill goes on under all of them (the counters of small letters)
            u = things[x]
            if u['col'] != t['col'] or u['kind'] not in ('paint', 'alone') or not u.get('objs') or u.get('recipe') == 'fill' or u.get('letter') or u.get('shadow') or u.get('name') or 'bx' not in u: continue
            q = o == x; near_ = [things[int(y)] for y in np.unique(o[cv2.dilate(q.astype(np.uint8), geom.ell(3.0)) > 0]) if y and y != x and y != t['id'] and rank[y] > rk and not isf[y]]; over = np.zeros(o.shape, np.uint8)
            for v in near_:
                for c_ in v.get('objs') or []:
                    if c_.get('kind') == 'satin': cv2.fillPoly(over, [np.asarray(c_['poly']) - [bx[1].start, bx[0].start]], 1)
            if near_ and (shape & q).sum() >= 0.95 * (own_id[u['bx']] == x).sum() and (all(v.get('letter') for v in near_) or (cv2.erode(over, np.ones((3, 3), np.uint8))[q] > 0).mean() <= 0.3): shows_through(u, t)      # (a pupil on the white of an eye is no hole in it: the white goes on under it)
        if num(d_):
            ang = float(d_) % 180
            if min(ang, 180 - ang) < R('fill_off_horizontal_deg'): note(t.get('name'), 'direction', f'{d_} degrees is within {R("fill_off_horizontal_deg")} degrees of horizontal (M11): sewn as asked')
        elif d_ in ('along', 'across'): ang = off_flat((P.axis_angle(shape) + (90 if d_ == 'across' else 0)) % 180)
        elif g in gang: ang = gang[g]                               # one group, one grain
        elif t['kind'] == 'solid' and not t.get('name') and len(host_ := [u for u in things[1:] if u['kind'] == 'solid' and u.get('name') and u['col'] == t['col'] and u.get('angle') is not None]) == 1: ang = host_[0]['angle']      # a dark area nobody spoke about, where one dark body is named: it is a part of that body that something else cuts off (the thigh below the jacket)
        else:
            ang = off_flat(P.fill_angle(shape))
            nb = [things[int(i)] for i in np.unique(fid[bx][cv2.dilate(own.astype(np.uint8), geom.ell(R('neighbour_gap_mm'))) > 0]) if i and i != t['id']]
            nb = [u['angle'] for u in nb if u['col'] == t['col'] and grain(u) != g]
            for _ in range(3):                                      # touching fills of one colour get a different grain
                if all(adiff(ang, a_) >= R('neighbour_min_angle_deg') for a_ in nb): break
                ang = (ang + R('neighbour_angle_step_deg')) % 180
        want = ang; ed = seen.get(kin(t), []) if not t.get('direction_fixed') else []; ang = off_edges(ang, ed)
        if ang != want: turned[t['id']] = [round(float(want), 1), round(float(ang), 1), round(stepped(ed, want), 1), round(stepped(ed, ang), 1)]; note(t.get('name'), 'direction', f'{want:.0f} degrees: {stepped(ed, want):.0f} mm of an edge that no outline covers would end in steps, the rows meet it too flat; turned to {ang:.0f}')
        gang.setdefault(g, ang); fid[bx][own] = t['id']
        objs, lost = fill_objs(shape, bx, ang, H, W) if t.get('fan') is None else fan_objs(shape, bx, t['fan'], ang, H, W); lost_mm2 += lost; t.update(bx=bx, shape=shape, angle=round(float(ang), 1), objs=objs, lost=lost)
        sees = ~net[bx] & (mark_id[bx] == 0) & (~edge['zone'][bx] if edge else True) & ((o == 0) | (isf[o] & (rank[o] < rk)))      # what one sees the edge of this fill against: cloth, or a fill that lies below it
        for v in objs: v['rim'] = RM.rings(v, sees, bx)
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
    units = []; uof = {}; drawn_ = {t['id'] for t in things[1:] if ink is not None and t['col'] == ink}
    # how many threads a drawn line gets: by how thick it is in the picture itself, all lines of one colour looked at together
    nets_ = {}; bold_ = {}; beside_mm = tip_mm = 0.0; tapered = spurs = 0; of_letter = {id(o) for t in things[1:] if t.get('letter') for o in t.get('objs') or []}; tailed = {}
    for t in things[1:]:                                           # one column over a whole shape that runs out in a long thin line (what is seen of the dark between two petals, with the crease it goes over into): the line is drawn as a line
        if t.get('recipe') != 'satin' or t.get('letter') or t.get('shadow') or t['kind'] == 'border' or t.get('wish') == 'satin' or t.get('asked') in ('satin_band', 'split_satin', 'strokes'): continue
        for o in [o for o in t['objs'] if o['kind'] == 'satin' and o.get('chain') == -1]:
            more_, own_ = ST.tails(o)
            if not more_: continue
            P.finish(o, H, W); t['objs'] += [P.finish(q, H, W) for q in more_]; tailed[t['id']] = tailed.get(t['id'], 0) + len(more_)
            for p_ in own_: run_area |= (geom.cover(np.zeros((H, W), np.uint8), p_) > 0) & (own_id == t['id'])
    for t in things[1:]:
        for o in t.get('objs') or []:
            if o['kind'] == 'net' and o.get('wide'): nets_.setdefault(t['col'], []).append(o)
    for c, v in nets_.items():
        ms_ = lambda ls, c=c: FL.drawn_widths(path, frame, H, W, ls, rgb[c]); free_ = [o for o in v if id(o) not in of_letter]
        spurs += ST.corners(free_); tip_mm += ST.to_the_tip(free_, lambda ends, c=c: FL.further(path, frame, H, W, ends, rgb[c])); cut_ = ST.as_drawn(v, ms_); m_ = np.zeros((2, H, W), np.uint8)
        if cut_: tapered += ST.taper(free_, ms_, cut_)
        for o in v:
            for (_, _, p_), w_, k_ in zip(o['edges'], o['wide'], o.get('threads') or ()):
                for q_ in m_[:k_]: cv2.polylines(q_, [np.asarray(p_, float).round().astype(np.int32).reshape(-1, 1, 2)], False, 1, max(int(round(w_ * PPM)), 1))
        bold_[c] = m_ > 0                                           # (bolder than a hairline; bolder than a thin line)
    for w_ in {t['letter']['word'] for t in things[1:] if t.get('letter')}:      # (the letters of a word are sewn alike)
        v = [(k_, o) for t in things[1:] if t.get('letter') and t['letter']['word'] == w_ for o in t['objs'] if o['kind'] == 'net' and o.get('threads') for k_ in o['threads']]
        if v: k_ = sorted(k for k, _ in v)[len(v) // 2]; [o.update(threads=[k_] * len(o['edges'])) for _, o in v]
    for t in things[1:]:
        v = [o for o in t.get('objs') or [] if o['kind'] == 'net' and min(o.get('threads') or (2,)) < 2]; others = [m_ for c, m_ in bold_.items() if thread.get(c, c) != thread.get(t['col'], t['col'])]
        if not v or not others or t.get('letter'): continue
        left_, mm_ = ST.beside_bolder(v, np.any(others, axis=0)); beside_mm += mm_
        if mm_: ids_ = {id(o) for o in v}; t['objs'] = [o for o in t['objs'] if id(o) not in ids_] + [o if 'bpts' in o else P.finish(o, H, W) for o in left_]
        if not t['objs']: t.update(recipe='none', why='a thin line right along a bolder one: that one is sewn for both')
    for t in things[1:]: t['col'] = thread.get(t['col'], t['col'])   # (from here on a colour is a thread)
    if edge:
        t = add(kind='border', col=edge['col'], pieces=[], recipe='satin', name='edge of the patch', name_ko='와펜 가장자리', why=edge['why'], area=poly_mm2(edge['obj'])); ys, xs = np.nonzero(edge['zone']); t['bx'] = (slice(int(ys.min()), int(ys.max()) + 1), slice(int(xs.min()), int(xs.max()) + 1))
        t.update(objs=[P.finish(edge['obj'], H, W)], shape=edge['zone'][t['bx']])
    for t in things[1:]:
        if not t['objs']: continue
        cls = 3 if t['kind'] in ('outline', 'border') else 2 if t['kind'] == 'mark' else 0 if t['recipe'] == 'fill' else 1
        uof[t['id']] = len(units); units.append(dict(tid=t['id'], col=t['col'], cls=cls, area=t.get('area', 0.0), objs=t['objs'], ink=t['id'] in drawn_))
    for u in units:
        t = things[u['tid']]; d = set(t['deps']) | ({t['on']} if t['on'] else set()) | ({t['host']} if t.get('host') else set()); u['deps'] = {uof[x] for x in d if x in uof}
    # A dark mark lies on more than the thing it is counted to: the colours beside it are tucked under it too. It waits for all of them, or the one that is sewn after it lies over its edge (half a nose was grey)
    waits = lambda i, j, seen_: j in units[i]['deps'] or any(k not in seen_ and waits(k, j, seen_.add(k) or seen_) for k in units[i]['deps'])
    for i, u in enumerate(units):
        t = things[u['tid']]
        if t['kind'] != 'mark' or 'bx' not in t: continue
        q = np.zeros((H, W), bool); q[t['bx']] = t['shape']
        for j, v in enumerate(units):
            if j == i or v['col'] == u['col'] or j in u['deps'] or things[v['tid']].get('above') or things[v['tid']]['kind'] == 'border': continue
            if sum(int((q[o['sl']] & o['m']).sum()) for o in v['objs'] if o['kind'] != 'net') >= R('order_overlap_min_mm2') * PPM ** 2 and not waits(j, i, set()): u['deps'].add(j)
    memo = {i: True for i, u in enumerate(units) if things[u['tid']].get('above') or things[u['tid']]['kind'] == 'border'}
    def on_ink(i):                                                  # a thing of another colour that lies on the line colour, or waits for one that does
        if i not in memo: memo[i] = False; memo[i] = any(on_ink(j) or (not units[i]['ink'] and units[j]['ink']) for j in units[i]['deps'])
        return memo[i]
    if outline is not None and outline['id'] in uof:
        uo = uof[outline['id']]
        for i, u in enumerate(units):
            if things[u['tid']].get('above'): u['deps'].add(uo)
        # the outline goes over the edges of what it goes round, also of a thing that itself has to wait for a dark ground (the jacket in front of a black tail): the ground is laid with the first stop of the line colour,
        # the outline with a later one. Only what waits for the outline itself, or lies on it, comes after it
        om = sep & net; after = {uo}; grew = True
        for o in units[uo]['objs']:
            if o['kind'] != 'net': om[o['sl']] |= o['m']
        while grew: new_ = {i for i, u in enumerate(units) if i not in after and u['deps'] & after}; after |= new_; grew = bool(new_)
        meets = lambda i: sum(int((om[o['sl']] & o['m']).sum()) for o in units[i]['objs'] if o['kind'] != 'net') >= R('order_overlap_min_mm2') * PPM ** 2
        units[uo]['deps'] = {i for i in range(len(units)) if i not in after and (not on_ink(i) or (things[units[i]['tid']]['kind'] != 'border' and meets(i)))}
    for i, u in enumerate(units):
        if things[u['tid']]['kind'] != 'border': continue            # the edge of a patch comes last of all - of all that comes near it. A light in an eye, sewn on top of the drawing in the middle of the patch, can come after it: else its thread and the border's would be put in once more
        near_ = geom.grow(edge['zone'], R('patch_clear_mm')); at_ = lambda o: near_[o['bpts'][:, 1].round().astype(int).clip(0, H - 1), o['bpts'][:, 0].round().astype(int).clip(0, W - 1)] if o['kind'] == 'net' else near_[o['sl']] & o['m']
        u['deps'] = {j for j, v in enumerate(units) if j != i and (not things[v['tid']].get('above') or v['col'] == u['col'] or any(at_(o).any() for o in v['objs']))}
    stops, broken = schedule(units, None if ink in thread else ink)
    # ---- booking: what covers what
    fillm = np.zeros((H, W), np.int16) - 1; satm = np.zeros((H, W), np.int16) - 1; layers = np.zeros((H, W), np.uint8); cov = np.zeros((H, W), bool); cov_id = np.zeros((H, W), np.int32); n_obj = 0
    for u in units:
        for o in u['objs']:
            if o['kind'] == 'net': continue
            n_obj += 1; (fillm if o['kind'] == 'fill' else satm)[o['sl']][o['m']] = u['col']; layers[o['sl']] += o['m']; cov[o['sl']] |= o['m']; cov_id[o['sl']][o['m']] = n_obj
    topk = np.zeros((H, W), np.uint8); topc = np.full((H, W), -1, np.int16); topn = np.zeros((H, W), np.int32); when = {}; bed = np.zeros((H, W), bool)      # what is seen: the kind and colour of the last thing sewn on every pixel, and the how-manieth it is; bed: a tatami lies there already
    for c, us in stops:
        for cls in (0, 1, 2, 3):
            for u in us:
                if units[u]['cls'] != cls: continue
                when[units[u]['tid']] = len(when) + 1
                for o in units[u]['objs']:
                    if o['kind'] == 'net': continue
                    if o['kind'] == 'fill': bed[o['sl']] |= o['m']
                    else: o['bedded'] = bool(o['m'].any() and bed[o['sl']][o['m']].mean() >= R('underlay_light_on_fill_share'))      # (what lies on a tatami needs little underlay, or none)
                    topk[o['sl']][o['m']] = 1 if o['kind'] == 'fill' else 2; topc[o['sl']][o['m']] = c; topn[o['sl']][o['m']] = len(when)
    # what is drawn apart stays apart: where two parts of one thread lie side by side with a narrow gap between them, the columns give way to it - unless something sewn later lies in the gap: under that they meet
    lines_ = np.zeros((H, W), np.uint8); gave = {}
    for u in units:
        for o in u['objs']:
            if o['kind'] == 'net': [cv2.polylines(lines_, [np.asarray(p_, float).round().astype(np.int32).reshape(-1, 1, 2)], False, 1, 4) for _, _, p_ in o['edges']]
    for u in units:
        t = things[u['tid']]
        if t.get('letter') or t.get('shadow') or t['kind'] == 'border' or not any(o['kind'] == 'satin' for o in u['objs']): continue
        n_ = give_way([o for o in u['objs'] if o['kind'] == 'satin' and not o.get('dot')], topc == u['col'], 0, 0, bar=((topn > when[t['id']]) & (topc != u['col'])) | (lines_ > 0))
        if n_: gave[t['id']] = n_
    hid = []                                                        # lettering must be read: whatever is sewn after a letter in another colour may not lie on it
    for k_, (_, _, w, q) in enumerate(cells, 1):
        at_ = (q['ys'], q['xs']); m_ = float(((topn[at_] > when.get(int(np.bincount(own_id[at_]).argmax()), H * W)) & (topc[at_] != w['colour'])).sum()) / PPM ** 2
        if m_ > R('letter_hidden_max_mm2'): hid.append((round(m_, 1), q['ch'], w['text']))
    for m_, ch, tx in sorted(hid, reverse=True): note(f'letter {ch} of "{tx}"', 'lettering', f'{m_} mm2 of it are hidden under what is sewn later')
    gone = []                                                       # and every thing that is drawn must be seen: no part of it may end up under another colour for the greater part
    for t in things[1:]:
        if t['kind'] not in ('paint', 'alone') or t.get('recipe') in (None, 'none') or 'bx' not in t: continue
        bx = t['bx']; own = own_id[bx] == t['id']; pl, pn = ndi.label(own); a_ = np.bincount(pl.ravel(), minlength=pn + 1); u_ = np.bincount(pl[own & (topc[bx] != t['col']) & (topn[bx] > when.get(t['id'], H * W))], minlength=pn + 1)
        for j in range(1, pn + 1):
            if a_[j] >= R('blob_min_mm2') * PPM ** 2 and u_[j] > R('piece_hidden_max_share') * a_[j]:
                gone.append(float(u_[j]) / PPM ** 2); y_, x_ = (float(v.mean()) for v in np.nonzero(pl == j)); note(t.get('name') or f'thing {t["id"]}', 'hidden', f'{u_[j] / a_[j]:.0%} of its {a_[j] / PPM ** 2:.1f} mm2 at ({(x_ + bx[1].start) / PPM:.0f}, {(y_ + bx[0].start) / PPM:.0f}) mm are under what is sewn later in another colour')
    # The same for every place, whatever it was counted to (a nose half under the grey beside it was in no list): the last thread that is laid there has the colour that is drawn there
    as_drawn = np.where(edge['hides'], drawn, np.where(edge['zone'], edge['col'], lbl)) if edge else lbl; one_ = np.array([thread.get(c, c) for c in range(len(rgb))] + [-1]); wrong = []
    q = cv2.morphologyEx((art & (topc >= 0) & ~run_area & (as_drawn >= 0) & (one_[topc] != one_[as_drawn])).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(R('satin_min_draw_mm'))); lab, k = ndi.label(q)
    for j, sl in enumerate(ndi.find_objects(lab), 1):
        hm = lab[sl] == j; a_ = float(hm.sum()) / PPM ** 2
        if a_ >= R('blob_min_mm2'): ys_, xs_ = np.nonzero(hm); wrong.append((a_, hexof(rgb[int(np.bincount(as_drawn[sl][hm]).argmax())]), hexof(rgb[int(np.bincount(topc[sl][hm]).argmax())]), round((float(xs_.mean()) + sl[1].start) / PPM, 1), round((float(ys_.mean()) + sl[0].start) / PPM, 1)))
    for a_, h_, by_, x_, y_ in sorted(wrong, reverse=True)[:12]: note(f'{h_} at ({x_:.0f}, {y_:.0f}) mm', 'wrong colour on top', f'{a_:.1f} mm2 drawn in {h_} are under {by_}')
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
    # covered means covered with thread of its own colour: a black letter on a white ground that was left bare is white, not sewn
    not_own = []
    for c in sorted({u['col'] for u in units} | {t['col'] for t in things[1:] if t.get('recipe') not in (None, 'none')}):
        of_ = np.zeros(len(things), bool); of_[[t['id'] for t in things[1:] if t['col'] == c and t.get('recipe') not in (None, 'none')]] = True; A = art & of_[own_id] & ~run_area
        if not A.any(): continue
        ys, xs = np.nonzero(A); b_ = crop((slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1)), 8, H, W); m = np.zeros((b_[0].stop - b_[0].start, b_[1].stop - b_[1].start), np.uint8)
        for u in units:
            if u['col'] != c: continue
            for o in u['objs']:
                if o['kind'] == 'net': continue
                y0, x0 = o['sl'][0].start - b_[0].start, o['sl'][1].start - b_[1].start; h_, w_ = o['m'].shape; ya, xa, yb, xb = max(y0, 0), max(x0, 0), min(y0 + h_, m.shape[0]), min(x0 + w_, m.shape[1])
                if yb > ya and xb > xa: m[ya:yb, xa:xb] |= o['m'][ya - y0:yb - y0, xa - x0:xb - x0].astype(np.uint8)
        q = cv2.morphologyEx((A[b_] & (cv2.dilate(m, geom.ell(0.3)) == 0)).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(R('satin_min_draw_mm'))); lab, k = ndi.label(q)
        for j, sl in enumerate(ndi.find_objects(lab), 1):
            hm = lab[sl] == j; a_ = float(hm.sum()) / PPM ** 2
            if a_ < R('hole_min_mm2'): continue
            v = own_id[b_][sl][hm]; t = things[int(np.bincount(v).argmax())]; y_, x_ = (float(z.mean()) for z in np.nonzero(hm)); at_ = ((x_ + sl[1].start + b_[1].start) / PPM, (y_ + sl[0].start + b_[0].start) / PPM); not_own.append((a_, t['id'], hexof(rgb[c]), round(at_[0], 1), round(at_[1], 1)))
            if t['kind'] in ('paint', 'alone') and t.get('recipe') in ('satin', 'strokes') and t.get('typ', 9.0) >= R('thin_satin_below_mm') and a_ >= R('blob_min_mm2') and t['id'] not in refill:
                again = 2 if t['recipe'] == 'strokes' or force.get(t['id']) else 1
                if t.get('letter'):
                    if force.get(t['id']): continue
                    again = 1
                if again == 2 and not t.get('can_fill', True): continue
                refill[t['id']] = again
    for a_, i, h_, x_, y_ in sorted(not_own, reverse=True)[:12]: note(things[i].get('name') or f'thing {i}', 'not covered', f'{a_:.1f} mm2 of it at ({x_:.0f}, {y_:.0f}) mm have no thread of its own colour {h_}')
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
                  fill_parts_too_small_mm2=round(lost_mm2, 1), design_uncovered_mm2=round(float(bare.sum()) / PPM ** 2, 1), own_colour_missing_mm2=round(sum(v[0] for v in not_own), 1), own_colour_missing=len(not_own), left_over_filled=sum(g for _, g in bare_left), left_over_bare_mm2=round(sum(a_ for a_, g in bare_left if not g), 1), circles_broken=broken, holes=holes_left, made_again=dict(force), letters_hidden=len(hid), letters_hidden_mm2=round(sum(m_ for m_, _, _ in hid), 1), pieces_hidden=len(gone), pieces_hidden_mm2=round(sum(gone), 1), wrong_colour_on_top=len(wrong), wrong_colour_on_top_mm2=round(sum(v[0] for v in wrong), 1),
                  dots_laid_across_the_grain=relaid, rows_turned_off_a_bare_edge=turned, columns_ink_stitch_would_refuse=unsewable, curved_fills=sum(1 for u in units for o in u['objs'] if o.get('curved')), polygon_fills=sum(1 for u in units for o in u['objs'] if o['kind'] == 'fill' and not o.get('curved')),
                  satin_objects=sum(o['kind'] == 'satin' for u in units for o in u['objs']), fill_objects=sum(o['kind'] == 'fill' for u in units for o in u['objs']), run_drawings=sum(o['kind'] == 'net' for u in units for o in u['objs']))
    ys, xs = np.nonzero(art)
    lettering = [dict(text=b_['text'], sure=b_['sure'], colour=hexof(b_['colour']), height_mm=b_['height_mm'], sewn=False, why=b_['too_small']) for b_ in blots] + [dict(text=w['text'], script=w['script'], sure=w['state'], p=round(w['p'], 3), second=w['others'], colour=hexof(rgb[w['colour']]), line=w['line']['type'], letters=len(w['cells']),
                      by_strokes=sum(1 for t in things[1:] if t.get('letter') and t['letter']['word'] == i and by_strokes(t)), **{'shadow': dict(colour=hexof(rgb[sh['colour']]), right_mm=round(sh['v'][0] / PPM, 1), down_mm=round(sh['v'][1] / PPM, 1), moved=sh['moved'], fit=sh['fit'], columns=len(things[of_shadow[j]]['objs']), sewn_as=things[of_shadow[j]].get('why')) for j, sh in enumerate(shadows, 1) if i in sh['words']}, otherwise=[dict(ch=t['letter']['ch'], sewn_as=t.get('recipe'), why=t.get('why_not_letter') or ('no letter with strokes' if not t['letter']['known'] else None), **t['letter'].get('read', {})) for t in things[1:] if t.get('letter') and t['letter']['word'] == i and not by_strokes(t)]) for i, w in enumerate(words)]
    lettering += [dict(text=w['text'], script=w['script'], sure='ask', p=round(w['p'], 3), second=w['others'], colour=hexof(rgb[w['colour']]), at=[int(w['cells'][0]['xs'].mean()), int(w['cells'][0]['ys'].mean())] if w['cells'] else None) for w in read_ if w['state'] == 'ask']
    lettering += [dict(text=w['text'], sure='not found', why='the judge says this stands in the picture, but no shapes of it were found: is its place (box) or its colour right?') for w in read_ if w['state'] == 'not found']
    return dict(path=path, lettering=lettering, shape=(H, W), rgb=rgb, colors=[c for c in colors if c not in thread], ink=ink, art=drawing, things=things, units=units, stops=stops, notes=notes, picture=picture, ink_parts=ink_rows, checks=checks, infos=infos, left_out=left_out, run_area=run_area,
                layers=layers, fillm=fillm, satm=satm, own_id=own_id, terr=terr, mark_id=mark_id, band=sep, paper=a['paper_color'], role=role, shades=a.get('shades_joined') or [], rim_mm2=a.get('paper_rim_mm2') or 0.0, origin=((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2), times={k_: round(v, 1) for k_, v in times.items()},
                beside_mm=round(beside_mm, 1), line_ends=dict(followed_to_their_tip_mm=round(tip_mm, 1), thinner_at_the_tip=tapered, corner_points_left_out=spurs, tails_of_satins_drawn_as_lines=sum(tailed.values()), columns_that_give_way_to_a_gap=sum(gave.values())), plan_given=op is not None, frame=frame, lbl=lbl, want=np.where(edge['hides'], drawn, np.where(edge['zone'], edge['col'], lbl)) if edge else lbl, letters=LL > 0, patch=edge and {k_: edge[k_] for k_ in ('ring', 'clear', 'outside')}, pmap=PI['pmap'], pc=pc, refill=refill, roles=RO, asks=unsure, plate=plate_rows)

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
        canvas[sl][m] = col
        if o.get('fan'): cv2.polylines(canvas, [(o['fan']['path'] * 8).round().astype(np.int32)], False, light(col, 0.38), 1, cv2.LINE_AA, 3)
        else: canvas[sl][m & h] = light(col, 0.38)
        if tmap is not None: tmap[sl][m] = (40, 120, 200)
    elif o['kind'] == 'satin':
        geom.cover(canvas, o['poly'], col); L, Rr = np.asarray(o['L'], float), np.asarray(o['R'], float); k_ = max(3, int(o['length'] * PPM / 7))
        f = lambda r: np.stack([np.interp(np.linspace(0, 1, k_), np.linspace(0, 1, len(r)), r[:, i]) for i in (0, 1)], 1); La, Ra = f(L), f(Rr)
        for i in range(k_): cv2.line(canvas, tuple(int(v) for v in La[i].round()), tuple(int(v) for v in Ra[i].round()), light(col, 0.42), 2, cv2.LINE_AA)
        if tmap is not None: geom.cover(tmap, o['poly'], (225, 50, 50))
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
    key = (os.path.abspath(path), size_mm, plan_path)
    if key not in _MODEL:
        _MODEL.clear(); op = plan_of(path, out_dir, size_mm, plan_path); Mo = model(path, out_dir, size_mm, op); force = {}; fig = None
        if Mo.get('refigure'): fig = Mo['refigure']; Mo = model(path, out_dir, size_mm, op, fig=fig)      # a figure in one colour that is tatami: made again with its areas given
        for _ in range(2):                                          # a thing whose satin left a hole is made again (at most twice: as strokes, then as a fill)
            if not Mo['refill']: break
            force.update(Mo['refill']); Mo = model(path, out_dir, size_mm, op, force, fig)
            if Mo.get('refigure'): fig = Mo['refigure']; force = {}; Mo = model(path, out_dir, size_mm, op, fig=fig)      # (made again as a fill, an object of a satin figure turns the figure into tatami)
        _MODEL[key] = Mo
        Mo['panels'] = sheet(Mo, os.path.join(out_dir, 'layers.jpg')); Mo['vector'] = vector(Mo, os.path.join(out_dir, 'layers.svg'))
        json.dump(dict(size_mm=[Mo['shape'][1] / PPM, Mo['shape'][0] / PPM], line_colour=hexof(Mo['rgb'][Mo['ink']]) if Mo['ink'] is not None else None, picture=Mo['picture'], things=thing_rows(Mo), line_colour_parts=Mo['ink_parts'], ground_colour_parts=Mo['plate'], junctions_to_look_at=Mo['asks'], notes=Mo['notes']), open(os.path.join(out_dir, 'things.json'), 'w'), indent=1, ensure_ascii=False)
    Mo = _MODEL[key]; H, W = Mo['shape']; rgb, units, things, ink, art = Mo['rgb'], Mo['units'], Mo['things'], Mo['ink'], Mo['art']; geom.init(H, W)
    for u in units:
        for o in u['objs']:
            for k_ in ('entry', 'exit', 'travel', 'trim_after', 'stop', 'color', 'late'): o.pop(k_, None)
            if o['kind'] == 'net': o['root'] = o['last'] = None
    seq = []; plan = dict(image=os.path.basename(path), size_mm=[W / PPM, H / PPM], paper_color=Mo['paper'], colors=len(Mo['colors']), engine='layers', stops=[], warnings=[])
    plan['line_colour'] = hexof(rgb[ink]) if ink is not None else None
    plan['line_colour_read'] = Mo['role']                           # how every colour was read: what it outlines, how thick it is (punch.line_colour)
    if Mo['shades']: plan['shades_joined'] = [list(x) for x in Mo['shades']]      # two shades that were one colour (vectorize.one_shade)
    if Mo['lettering']: plan['lettering'] = Mo['lettering']         # what was read as lettering, how sure that is, and how many of its letters are sewn stroke by stroke
    if Mo['frame']: plan['frame'] = [round(v, 5) for v in Mo['frame']]      # where the picture lies in the canvas (x, y, width, height: shares of the canvas; it may reach beyond it)
    if art.any(): ys, xs = np.nonzero(art); plan['finished_mm'] = [round(float(xs.max() - xs.min() + 1) / PPM, 1), round(float(ys.max() - ys.min() + 1) / PPM, 1)]
    if Mo['patch']: plan['patch'] = Mo['patch']
    if Mo['rim_mm2']: plan['paper_rim_mm2'] = Mo['rim_mm2']        # soft edge of the paper's own colour around the drawing, not sewn (vectorize.paper_rim)
    on_top = [0, 0]
    for sid, (c, us) in enumerate(Mo['stops']):
        pos = seq[-1]['bpts'].mean(0) if seq else np.array([W / 2, H / 2]); done_ids = set(); objs = []
        for cls in ((0,), (1,), (2, 3)):                            # fills, satin on them, then the line work: marks first and the outline last, but a stroke that stops under another always before it
            grp = []
            for u in us:
                for o in units[u]['objs'] if units[u]['cls'] in cls else ():
                    o['late'] = units[u]['cls'] == 3; grp.append(o)
            lost = []; og, pos = P.order_group(grp, pos, done_ids, lost); objs += og
            for x, o in lost: x['above'] = [o_ for o_ in grp if any(y is x for y in o_.get('dep_objs', ()))]; on_top[P.end_over(x, o, H, W)] += 1      # (what lies under nothing any more ends at the edge of what it stops at)
        for o in objs: o['stop'] = sid; o['color'] = c; seq.append(o)
        ts = [things[units[u]['tid']] for u in us]
        plan['stops'].append(dict(color=hexof(rgb[c]), things=len(us), fills=sum(o['kind'] == 'fill' for o in objs), satins=sum(o['kind'] == 'satin' for o in objs), runs=sum(o['kind'] == 'net' for o in objs),
                                  angles=sorted({round(t['angle']) for t in ts if t.get('angle') is not None})))
    lastidx = np.full((H, W), -1, np.int32)
    for i, o in enumerate(seq):
        if o['kind'] != 'net': lastidx[o['sl']][o['m']] = i
    np.save(os.path.join(out_dir, 'top.npy'), np.array([o['color'] for o in seq] + [-1], np.int16)[lastidx])      # the thread that lies on top at every place
    route, conns = P.connect(seq, lastidx, deny, [o['color'] for o in seq]); route['columns'] = P.aim(seq)
    doc = P.Doc(); cur = None; stops_rgb = []
    for o in seq:
        if o['stop'] != cur:
            if cur is not None: doc.out.append('</g>')
            cur = o['stop']; stops_rgb.append(tuple(int(v) for v in rgb[o['color']]))
            doc.out.append(f'<g id="stop_{cur}" inkscape:groupmode="layer" inkscape:label="stop {cur + 1} {hexof(rgb[o["color"]])}">')
        if o.get('fan'): o['fan']['ties'] = bool(o.get('trim_after')) or o is seq[-1] or seq[[x is o for x in seq].index(True) + 1]['stop'] != o['stop']
        col = hexof(rgb[o['color']]); getattr(doc, o['kind'])(o, col)
        if o.get('travel') is not None: doc.run(o['travel'], col, R('run_stitch_mm'), 0)
        if o.get('trim_after'):
            k_ = max(n_ for n_, t in enumerate(doc.out) if t.startswith('<path')); doc.out[k_] = doc.out[k_][:-2] + ' inkstitch:trim_after="true"/>'
    if cur is not None: doc.out.append('</g>')
    strokes = {}
    for c, info in Mo['infos'].items(): strokes[hexof(rgb[c])] = dict(info)
    for t in things[1:]:                                           # the same words as punch.py, so one check reads both: nothing is patched here
        s = strokes.setdefault(hexof(rgb[t['col']]), {}); s.setdefault('blobs', 0); s.setdefault('pocket_fills', 0); s['left_out'] = s.get('left_out', 0) + Mo['left_out'].get(t['id'], 0)
    plan['ends_on_top'] = dict(cut_at_the_edge=on_top[1], as_they_were=on_top[0])      # strokes that stop under each other in a circle: one end of each circle lies on top
    plan.update(color_stops=len(stops_rgb), stop_colors=[hexof(x) for x in stops_rgb], objects=len(seq), route=route, strokes=strokes, checks=Mo['checks'], not_honoured=Mo['notes'], times=Mo['times'],
                three_layer_mm2=round(float((Mo['layers'] > R('max_cover_layers')).sum()) / PPM ** 2, 1), run_line_mm2=round(float(Mo['run_area'].sum()) / PPM ** 2, 1), hairlines_beside_a_line_mm=Mo['beside_mm'], line_ends=Mo['line_ends'], origin_px=[float(Mo['origin'][0]), float(Mo['origin'][1])],
                layer_panels=Mo['panels'], vector_paths=Mo['vector'][0], vector_nodes=Mo['vector'][1])
    sym = ''.join(f'<symbol id="inkstitch_{n_}"><circle r="0.3"/></symbol>' for n_ in ('starting_point', 'ending_point', 'origin'))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
           f'xmlns:inkstitch="http://inkstitch.org/namespace" width="{W / PPM}mm" height="{H / PPM}mm" viewBox="0 0 {W / PPM} {H / PPM}">\n'
           f'<metadata><inkstitch:inkstitch_svg_version>4</inkstitch:inkstitch_svg_version><inkstitch:min_stitch_len_mm>{R("min_stitch_mm")}</inkstitch:min_stitch_len_mm>'
           f'<inkstitch:collapse_len_mm>{R("no_trim_gap_mm")}</inkstitch:collapse_len_mm></metadata>\n<defs>{sym}</defs>\n'
           f'<use id="origin" xlink:href="#inkstitch_origin" x="{Mo["origin"][0] / PPM:.2f}" y="{Mo["origin"][1] / PPM:.2f}"/>\n' + '\n'.join(doc.out) + '\n</svg>\n')
    open(os.path.join(out_dir, 'design.svg'), 'w').write(svg)
    np.savez_compressed(os.path.join(out_dir, 'labels.npz'), lbl=Mo['lbl'].astype(np.int16), want=Mo['want'].astype(np.int16), letters=Mo['letters'], rgb=np.array(rgb, np.uint8)); np.save(os.path.join(out_dir, 'art.npy'), art); np.save(os.path.join(out_dir, 'runs.npy'), Mo['run_area']); np.save(os.path.join(out_dir, 'layers.npy'), np.stack([Mo['layers'], Mo['layers']]))
    np.save(os.path.join(out_dir, 'types.npy'), np.stack([Mo['fillm'], Mo['satm']])); np.save(os.path.join(out_dir, 'things.npy'), np.stack([Mo['own_id'], Mo['terr'], Mo['mark_id']]))
    np.save(os.path.join(out_dir, 'parts.npy'), Mo['pmap']); np.save(os.path.join(out_dir, 'pieces.npy'), Mo['pc'])
    np.save(os.path.join(out_dir, 'connectors.npy'), np.array(conns + [None], dtype=object), allow_pickle=True)
    return plan, art, stops_rgb
