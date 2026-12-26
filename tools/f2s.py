"""Satin columns of a line-work shape, made by Ink/Stitch's own Fill to Satin tool.
We decide only where a shape is cut and which two arms of a junction run through:
  rung   a line across the shape: the shape is cut there and the stitches lie along it
  bridge a line from one rung of a junction to another: those two arms are one column through the junction
At every junction the largest circle that fits touches the edge at the concave corners between the arms; the straight line
between two neighbouring corners is the mouth of one arm, and the rung sits just outside it. Ink/Stitch then takes the rails
from the real outline of the shape.   satins(mask, ...) -> list of columns (rails, rungs, outline polygon, width, length)"""
import os, re, tempfile
import numpy as np, cv2
from scipy import ndimage as ndi
from shapely.geometry import LineString
import geom, ink
PPM = geom.PPM if hasattr(geom, 'PPM') else 10.0

def _cast(m, p, v, far):
    """Walk from p along v until the shape ends -> the point 2 px beyond, or None if it does not end within `far`."""
    h, w = m.shape; q = np.array(p, float); v = np.asarray(v, float); n = np.hypot(*v)
    if n < 1e-9: return None
    v = v / n
    for _ in range(int(far * 2) + 2):
        x, y = int(round(q[0])), int(round(q[1]))
        if not (0 <= x < w and 0 <= y < h and m[y, x]): return q + v * 2
        q = q + v * 0.5
    return None

def cuts(m, turn_max_deg=70, min_r=3.0):
    """-> (rungs, bridges, number of junctions cut, junctions with a through pair, how many of the rungs are junction mouths: they come first)"""
    h, w = m.shape; dt = ndi.distance_transform_edt(m); paths = geom.skeleton_paths(m, 0.3)[0]
    def rung(p, v, far):
        a, b = _cast(m, p, v, far), _cast(m, p, -np.asarray(v, float), far)
        return None if a is None or b is None else (a, b)
    nodes = []
    for p in paths:
        for q, free in ((p[0][0], p[1]), (p[0][-1], p[2])):
            if not free and all(np.hypot(*(q - c)) > 8 for c in nodes): nodes.append(np.asarray(q, float))
    edge = m & ~ndi.binary_erosion(m, np.ones((3, 3), bool)); rungs, bridges, cores = [], [], []; through = 0
    for nd in nodes:
        x, y = int(round(nd[0])), int(round(nd[1])); ya, yb, xa, xb = max(y - 5, 0), min(y + 6, h), max(x - 5, 0), min(x + 6, w)
        if ya >= yb or xa >= xb: continue
        k = int(np.argmax(dt[ya:yb, xa:xb])); cy, cx = ya + k // (xb - xa), xa + k % (xb - xa); r = float(dt[cy, cx])
        if r < min_r: continue
        rad = int(r + 4); by0, bx0 = max(cy - rad, 0), max(cx - rad, 0); ey, ex = np.nonzero(edge[by0:cy + rad + 1, bx0:cx + rad + 1]); ey += by0; ex += bx0
        dist = np.hypot(ey - cy, ex - cx); near = dist <= r + 1.6
        if near.sum() < 3: continue
        ang = np.arctan2(ey[near] - cy, ex[near] - cx); o = np.argsort(ang); ang, py, px, dd = ang[o], ey[near][o], ex[near][o], dist[near][o]
        cut = np.nonzero(np.diff(np.concatenate([ang, [ang[0] + 2 * np.pi]])) > 0.5)[0]            # the touching points fall into groups, one per corner
        if len(cut) < 3: continue
        grp = [np.arange(cut[i - 1] + 1, cut[i] + 1) if i else np.concatenate([np.arange(cut[-1] + 1, len(ang)), np.arange(0, cut[0] + 1)]) for i in range(len(cut))]
        T = np.array([(px[g[np.argmin(dd[g])]], py[g[np.argmin(dd[g])]]) for g in grp if len(g)], float); c = np.array([cx, cy], float)
        cores.append((c, r)); mine = []
        for i in range(len(T)):                                      # one arm leaves between two neighbouring corners
            a, b = T[i], T[(i + 1) % len(T)]; mid = (a + b) / 2; nv = mid - c; ln = np.hypot(*(b - a))
            if np.hypot(*nv) < 1e-6 or ln < 2: continue
            nv /= np.hypot(*nv); rg = rung(mid + nv * 3.0, b - a, 1.2 * ln + 8)
            if rg is None: continue
            mine.append((nv, ln, (rg[0] + rg[1]) / 2)); rungs.append(rg)
        best = None                                                  # the pair that runs most nearly straight through; of equals, the wider
        for i in range(len(mine)):
            for j in range(i + 1, len(mine)):
                s = -float(mine[i][0] @ mine[j][0]) + 0.02 * min(mine[i][1], mine[j][1]) / PPM
                if best is None or s > best[0]: best = (s, i, j)
        if best:                                                     # a junction always belongs to someone: the straightest pair runs through, however much it turns
            a, b = mine[best[1]][2], mine[best[2]][2]; v = (b - a) / max(np.hypot(*(b - a)), 1e-9); bridges.append((a - v * 1.5, b + v * 1.5)); through += 1
    mouths = len(rungs)
    for p in paths:                                                  # rungs along the arms, away from the junctions: the stitches stay square to the stroke
        q = geom.resample(p[0], 2.0)
        for i in range(6, len(q) - 6, 12):
            if any(np.hypot(*(q[i] - c)) < r + 9 for c, r in cores): continue
            t = q[i + 2] - q[i - 2]; hw = float(dt[int(q[i][1]) % h, int(q[i][0]) % w]); rg = rung(q[i], (-t[1], t[0]), 2.5 * hw + 6)
            if rg is not None: rungs.append(rg)
    return rungs, bridges, len(cores), through, mouths

def _shapes(m):
    """The shape as Ink/Stitch gets it: one entry per connected shape, [its outer edge, its holes...] (px polygons).
    Ink/Stitch reads one path as 'the biggest ring is the outside, every other ring is a hole in it', and repairs a ring that
    touches or crosses itself into a different shape without a word. So the edge is traced as smooth curves (potrace), the rings
    are put together by the even-odd rule into valid polygons, and every polygon is a path of its own. A pixel edge followed
    step by step touches itself wherever two pixels meet at a corner; that is what made whole outlines come back without satin."""
    import potrace
    from functools import reduce
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    def bez(p0, p1, p2, p3, n=8): t = np.linspace(0, 1, n)[1:, None]; return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3
    rings = []
    for curve in potrace.Bitmap(~m.astype(bool)).trace(turdsize=2, alphamax=1.0, opticurve=True, opttolerance=0.2):      # this potrace binding takes the background as set
        P = lambda q: np.array([q.x, q.y], float); cur = P(curve.start_point); pts = [cur[None]]
        for seg in curve.segments:
            e = P(seg.end_point)
            if seg.is_corner: pts += [P(seg.c)[None], e[None]]
            else: pts.append(bez(cur, P(seg.c1), P(seg.c2), e))
            cur = e
        r = np.vstack(pts)
        if len(r) >= 4:
            g = Polygon(r).buffer(0)
            if not g.is_empty and g.area > 4: rings.append(g)
    if not rings: return []
    geomv = reduce(lambda a, b: a.symmetric_difference(b), sorted(rings, key=lambda g: -g.area))     # even-odd: a ring inside a ring is a hole, inside that a shape again
    out = []
    for g in (geomv.geoms if hasattr(geomv, 'geoms') else [geomv]):
        if g.geom_type != 'Polygon' or g.area < 4: continue
        g = g.simplify(0.15)
        if not g.is_valid: g = g.buffer(0)
        if g.geom_type != 'Polygon' or g.is_empty: continue
        out.append([np.asarray(g.exterior.coords)[:-1]] + [np.asarray(i.coords)[:-1] for i in g.interiors if Polygon(i).area > 2])
    return out

def _outline(m, shapes=None): return [r for sh in (_shapes(m) if shapes is None else shapes) for r in sh]

def accepted(m, rungs, bridges, mouths, shapes=None):
    """What Ink/Stitch's Fill to Satin will take, by its own conditions (lib/extensions/fill_to_satin.py, _validate_rungs and
    _get_segments), applied before the shape is sent, because it drops what does not fit without a word and one dropped rung
    can leave a whole shape without a column:
      a rung crosses the outline at exactly two points;  no rung crosses another rung inside the shape (it drops both: we keep
      the junction mouth over a rung along an arm, else the shorter);  a bridge lies inside the shape and joins exactly two rungs.
    -> (rungs, bridges, {what was taken out})"""
    rings = [LineString(np.vstack([c, c[:1]])) for c in _outline(m, shapes) if len(c) >= 3]; out = dict(not_two_crossings=0, crossing_rungs=0, bad_bridges=0)
    if not rings: return [], [], out
    from shapely.geometry import MultiLineString
    edge = MultiLineString(rings); L = [LineString([a, b]) for a, b in rungs]; ok = []
    for i, g in enumerate(L):
        x = g.intersection(edge); n = len(x.geoms) if x.geom_type == 'MultiPoint' else 1 if x.geom_type == 'Point' else 0 if x.is_empty else 9
        if n == 2: ok.append(i)
        else: out['not_two_crossings'] += 1
    gone = set()
    for i in sorted(ok, key=lambda i: (i < mouths, -L[i].length)):  # rungs along arms first, the longer first: those give way
        if any(j != i and j not in gone and L[i].crosses(L[j]) for j in ok): gone.add(i)
    out['crossing_rungs'] = len(gone); ok = [i for i in ok if i not in gone]; kept = [L[i] for i in ok]; bs = []
    for a, b in bridges:
        g = LineString([a, b])
        if sum(g.intersects(r) for r in kept) == 2 and not g.intersects(edge): bs.append((a, b))
        else: out['bad_bridges'] += 1
    return [rungs[i] for i in ok], bs, out

def _write(m, rungs, bridges, path, shapes=None):
    h, w = m.shape; shapes = _shapes(m) if shapes is None else shapes
    def dpath(c): return 'M ' + ' L '.join(f'{x / PPM:.3f},{y / PPM:.3f}' for x, y in c) + ' Z'
    L = lambda a, b: f'M {a[0] / PPM:.2f},{a[1] / PPM:.2f} L {b[0] / PPM:.2f},{b[1] / PPM:.2f}'
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" {ink.NS} width="{w / PPM}mm" height="{h / PPM}mm" viewBox="0 0 {w / PPM} {h / PPM}">',
         '<metadata><inkstitch:inkstitch_svg_version>4</inkstitch:inkstitch_svg_version></metadata>',
         '<g id="all">'] + [f'<path id="ink{i}" d="{" ".join(dpath(c) for c in sh)}" style="fill:#000000;fill-rule:evenodd;stroke:none"/>' for i, sh in enumerate(shapes)]
    s += [f'<path id="r{i}" d="{L(a, b)}" style="fill:none;stroke:#ff0000;stroke-width:0.1"/>' for i, (a, b) in enumerate(rungs)]
    s += [f'<path id="b{i}" d="{L(a, b)}" style="fill:none;stroke:#0000ff;stroke-width:0.1"/>' for i, (a, b) in enumerate(bridges)]
    open(path, 'w').write('\n'.join(s) + '</g></svg>')

def _arc(p): return float(np.hypot(*np.diff(p, axis=0).T).sum()) if len(p) > 1 else 0.0

def _along(r, s):
    """The point at arc distance s from the start of polyline r (its last point if r is shorter)."""
    for k in range(len(r) - 1):
        d = float(np.hypot(*(r[k + 1] - r[k])))
        if d >= s: return r[k] + (r[k + 1] - r[k]) * (s / max(d, 1e-9))
        s -= d
    return r[-1]

def satins(mask, tuck_px=5.5, turn_max_deg=70, keep=None):
    """-> (columns, info). A column: L, R (rails, px), rungs [(a, b)], poly (int32 outline), width and length in mm,
    inner (which of its two ends lies inside the shape, i.e. meets other line work), tucked_under (indices it lies under)."""
    m = mask.astype(bool); h, w = m.shape
    if m.sum() < 30: return [], dict(junctions=0, through=0, rungs=0)
    shapes = _shapes(m); rungs, bridges, nj, nthrough, mouths = cuts(m, turn_max_deg); rungs, bridges, taken = accepted(m, rungs, bridges, mouths, shapes)
    info = dict(junctions=nj, through=nthrough, rungs=len(rungs), bridges=len(bridges), taken_out=taken, cover=0.0)
    if not rungs: return [], info
    d = keep or tempfile.mkdtemp(prefix='f2s_'); lab, _ = ndi.label(m, np.ones((3, 3), int)); jobs = {}
    def of(a, b): x, y = int(round((a[0] + b[0]) / 2)), int(round((a[1] + b[1]) / 2)); return int(lab[min(max(y, 0), h - 1), min(max(x, 0), w - 1)])
    from shapely.geometry import Polygon
    for sh in shapes:                                                # every connected shape is sent by itself with its own rungs: Ink/Stitch tries every rung on every shape
        q = Polygon(sh[0], sh[1:]).representative_point(); k = int(lab[min(max(int(round(q.y)), 0), h - 1), min(max(int(round(q.x)), 0), w - 1)])
        if k: jobs[k] = dict(shape=sh, rungs=[], bridges=[])
    for r in rungs:
        if of(*r) in jobs: jobs[of(*r)]['rungs'].append(r)
    for b_ in bridges:
        if of(*b_) in jobs: jobs[of(*b_)]['bridges'].append(b_)
    jobs = [j for j in jobs.values() if j['rungs']]
    def one(n):
        j = jobs[n]; src, out = os.path.join(d, f'in{n}.svg'), os.path.join(d, f'out{n}.svg'); _write(m, j['rungs'], j['bridges'], src, [j['shape']])
        for _ in range(2):                                           # a second try: several Xvfb starting at once can collide
            ok, said = ink.run('fill_to_satin', src, out, ids=['all'], limit=300, skip_end_section=False, pull_compensation_mm=0, center=False, contour=False, zigzag=False, keep='none')
            if ok: return open(out, errors='replace').read()
        return None
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as ex: outs = list(ex.map(one, range(len(jobs))))
    info['shapes_sent'] = len(jobs); info['shapes_failed'] = sum(o is None for o in outs)
    cols = []
    for dd in re.findall(r'<path\b[^>]*?\sd="([^"]+)"[^>]*satin_column="True"', ''.join(o or '' for o in outs)):     # other attributes may come before d
        subs = [np.array([[float(v) for v in p.split()] for p in re.findall(r'[\d.\-e]+ [\d.\-e]+', s)]) * PPM for s in dd.split('M') if s.strip()]
        subs = [s for s in subs if len(s) >= 2]
        if len(subs) < 2: continue
        r1, r2 = subs[0], subs[1]
        if np.hypot(*(r1[0] - r2[0])) + np.hypot(*(r1[-1] - r2[-1])) > np.hypot(*(r1[0] - r2[-1])) + np.hypot(*(r1[-1] - r2[0])): r2 = r2[::-1]
        cols.append(dict(L=r1, R=r2, rungs=[(s[0], s[-1]) for s in subs[2:]], poly0=np.vstack([r1, r2[::-1]]).astype(np.float32)))
    got = np.zeros((h, w), np.uint8)                                 # what Ink/Stitch really made a column of: the caller decides what a shortfall means
    for o in cols: cv2.fillPoly(got, [o['poly0'].round().astype(np.int32)], 1)
    info['cover'] = round(float((got > 0)[m].mean()), 3)
    def inside(p): x, y = int(round(p[0])), int(round(p[1])); return 0 <= x < w and 0 <= y < h and m[y, x]
    box = [(float(o['poly0'][:, 0].min()), float(o['poly0'][:, 1].min()), float(o['poly0'][:, 0].max()), float(o['poly0'][:, 1].max())) for o in cols]
    for i, c in enumerate(cols):                                     # an end that lies inside the shape runs on under whatever it meets
        c['inner'] = [False, False]; c['under'] = set()
        for e in (0, 1):
            a, b = (c['L'][0], c['R'][0]) if e == 0 else (c['L'][-1], c['R'][-1]); mid = (a + b) / 2
            back = max(8.0, 0.6 * float(np.hypot(*(a - b))))          # direction of the column at this end: from a point a good half width back along both rails
            la, lb = _along(c['L'] if e == 0 else c['L'][::-1], back), _along(c['R'] if e == 0 else c['R'][::-1], back)
            v = mid - (la + lb) / 2; n = np.hypot(*v)
            if n < 1e-6: continue
            v /= n
            if not inside(mid + v * 3): continue                     # a free tip
            c['inner'][e] = True; wend = float(np.hypot(*(a - b))); gap = None; reach = 0.0
            for st in np.arange(1.0, 81.0, 1.0):                     # Ink/Stitch leaves the strip between a stopping end and the column it meets empty: find that column
                q = mid + v * st
                if not (inside(q) and inside(q + (a - mid) * 0.6) and inside(q + (b - mid) * 0.6)): break      # the whole width must stay on the shape
                reach = st
                hit = [j for j, o in enumerate(cols) if j != i and box[j][0] <= q[0] <= box[j][2] and box[j][1] <= q[1] <= box[j][3]
                       and cv2.pointPolygonTest(o['poly0'], (float(q[0]), float(q[1])), False) >= 0]
                if hit: gap = st; c['under'].add(hit[0]); break
            if gap is None: gap, t = 0.0, min(reach - 1, 1.2 * wend)  # nobody there (a junction no column runs through): the end runs on into it
            else: t = gap + tuck_px
            if t <= 1: continue
            near = [(a + v * gap, b + v * gap)] if gap > 1.5 else []  # full width up to the neighbour, then a tongue a little narrower under it
            far = (a + v * t + (mid - a) * 0.3, b + v * t + (mid - b) * 0.3); add = near + [far]
            if e == 0: c['L'] = np.vstack([p[0] for p in add[::-1]] + [c['L']]); c['R'] = np.vstack([p[1] for p in add[::-1]] + [c['R']])
            else: c['L'] = np.vstack([c['L']] + [p[0] for p in add]); c['R'] = np.vstack([c['R']] + [p[1] for p in add])
    for i, c in enumerate(cols):
        c['under'] = {j for j in c['under'] if i not in cols[j]['under']}      # two ends pushed into each other: neither waits
        c['poly'] = np.vstack([c['L'], c['R'][::-1]]).round().astype(np.int32)
        n = 24; f = lambda r: np.stack([np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(r)), r[:, k]) for k in (0, 1)], 1)
        c['width'] = float(np.median(np.hypot(*(f(c['L']) - f(c['R'])).T))) / PPM; c['length'] = (_arc(c['L']) + _arc(c['R'])) / 2 / PPM
        rl, rr = LineString(c['L']), LineString(c['R']); good = []
        for a, b in c['rungs']:                                      # a rung must cross each rail exactly once
            g = LineString([a, b]); x1, x2 = g.intersection(rl), g.intersection(rr)
            if x1.geom_type == 'Point' and x2.geom_type == 'Point': good.append((a, b))
        c['rungs'] = good[:1] if len(good) == 2 else good            # exactly two rungs cannot be told from rails
    return cols, info
