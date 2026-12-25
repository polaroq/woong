"""Any flat-colour picture -> embroidery stitch file (DST), with no setting that depends on what the picture shows.

usage: python punch.py <image> <out_dir> [--mm 100] [--no-sew]
  1. vectorize.analyse  : picture -> flat colour map
  2. split each colour by local width into fill areas, satin strokes and run lines   (thresholds: rules.json)
  3. fills: knock-out with a tuck under what is sewn later; angle from the shape; underlay
  4. strokes: skeleton -> columns; at a junction one stroke runs through and the others stop just inside it and are sewn first
  5. order: fills (largest first), then strokes and lines colour by colour, the most line-like colour last
  6. Ink/Stitch sews the SVG (satin routing per colour, then DST export)
  7. scorecard and thread render from the DST
Writes design.svg, design.dst, render.jpg, plan.json (what was decided) and score.json into <out_dir>."""
import argparse, json, math, os, re, shutil, subprocess, sys, time
import numpy as np, cv2
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import vectorize as V, geom
from geom import mm

RULES = json.load(open(os.path.join(HERE, 'rules.json')))
def R(k): return RULES[k]['value']
INK = os.environ.get('INKSTITCH_DIR', '/home/user/inkstitch/inkstitch')
INK_PY = os.environ.get('INKSTITCH_PYTHON', '/tmp/claude-0/s/364799766322/scratchpad/isv/bin/python')
PPM = V.PPM

def edt(m): return ndi.distance_transform_edt(m)
def hexof(rgb): return '#%02x%02x%02x' % tuple(int(v) for v in rgb)
def P(x, y): return f'{x / PPM:.2f},{y / PPM:.2f}'

# ------------------------------------------------------------------ 2. width split
def split_by_width(m):
    """-> (wide, narrow): wide is where a disc of the widest satin fits, plus narrow rims and stubs that belong to it."""
    r = R('satin_max_width_mm') * PPM / 2; dt = edt(m)
    core = dt > r
    wide = (edt(~core) <= r) & m if core.any() else np.zeros_like(m)
    narrow = m & ~wide
    if wide.any() and narrow.any():
        r2 = R('attach_semi_width_mm') * PPM / 2; core2 = dt > r2; semi = (edt(~core2) <= r2) & m     # where a smaller disc still fits
        cc, n = ndi.label(narrow); near = cv2.dilate(wide.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        for i, sl in enumerate(ndi.find_objects(cc), 1):
            sl = tuple(slice(max(s.start - 1, 0), s.stop + 1) for s in sl); c = cc[sl] == i
            rim = c & ~cv2.erode(c.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
            touch = (rim & near[sl]).sum()
            if not touch: continue
            half = max(float(dt[sl][c].max()), 1.0); ratio = c.sum() / (2 * half) / (2 * half)   # length in widths
            contacts = ndi.label(rim & near[sl], np.ones((3, 3)))[1]
            bridge = contacts >= 2 and (c & semi[sl]).sum() / c.sum() >= R('attach_semi_fraction')   # background left between other things
            if bridge or touch / max(rim.sum(), 1) > R('attach_touch_fraction') or ratio < R('attach_max_ratio'): wide[sl] |= c
        narrow = m & ~wide
    return wide, narrow

# ------------------------------------------------------------------ 3. fills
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
def stroke_objects(mask):
    """Narrow part of one colour -> list of columns (each satin or run), in a sewable order, plus leftover blobs.
    At a junction the most collinear pair of branches becomes one through column if it turns less than the corner limit;
    every other branch stops a little inside the through stroke and must be sewn before it."""
    H, W = mask.shape
    paths, dt = geom.skeleton_paths(mask, R('min_stroke_len_mm'))
    Pth = [dict(pts=np.asarray(p, float), free=[bool(f0), bool(f1)]) for p, f0, f1, r0, r1 in paths if len(p) >= 2]
    def at(p): return float(dt[int(round(p[1])) % H, int(round(p[0])) % W])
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
        for g in groups.values():
            centre = xy[g].mean(0); half = max(at(centre), 1.0); dirs = [inward(*ends[k], 1.5 * half + 6) for k in g]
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
            axis = dirs[a] - dirs[b]; axis /= max(np.hypot(*axis), 1e-9)
            ov = R('overlap_small_mm') if 2 * half / PPM < R('lettering_scale_mm') else R('overlap_design_mm')
            for q, k in enumerate(g):
                if q in (a, b): continue
                ang = math.degrees(math.acos(float(np.clip(abs(dirs[q] @ axis), 0, 1))))
                o = ov * (R('oblique_factor') if ang < R('oblique_below_deg') else 1.0)
                stop[ends[k]] = dict(kind='stop', half=half, cut=max(0.0, half - o * PPM), onto=ends[g[a]][0])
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
    def cut_end(pts, length):                  # drop `length` px of path from its start
        if length <= 0 or len(pts) < 3: return pts
        s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]); k = int(np.searchsorted(s, length))
        return pts[min(k, len(pts) - 2):]
    def extend(pts, length):                   # lengthen the start of a path along its own direction
        k = min(len(pts) - 1, 6); d = pts[0] - pts[k]; n = np.hypot(*d)
        return np.vstack([pts[0] + d / n * length, pts]) if n > 0 and length > 0 else pts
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
    cols, covered, deps = [], np.zeros((H, W), np.uint8), []
    for k, seq in enumerate(chains):
        pts = np.vstack([Pth[c]['pts'] if p == 0 else Pth[c]['pts'][::-1] for c, p in seq])
        e0, e1 = (seq[0][0], seq[0][1]), (seq[-1][0], 1 - seq[-1][1]); f0, f1 = Pth[e0[0]]['free'][e0[1]], Pth[e1[0]]['free'][e1[1]]
        waits = set()
        for end, rev in ((e0, False), (e1, True)):
            s = stop.get(end)
            if s is None or end in link: continue
            q = pts[::-1] if rev else pts
            if s['kind'] == 'stop': q = cut_end(q, s['cut']); waits.add(chain_of[s['onto']])
            else: q = extend(q, 0.9 * s['half'])
            pts = q[::-1] if rev else q
        pieces = split_corners(pts)
        for n, piece in enumerate(pieces):
            g0 = f0 and n == 0; g1 = f1 and n == len(pieces) - 1
            col = geom.column(piece, g0, g1, mask, dt, mm(0.2))
            if col is None: continue
            c, nrm, wl, wr = col; width = float(np.median(wl + wr)) / PPM; length = len(c) * 0.2
            if length < 1.2 * width or length < 1.5: continue
            idx = sorted(set(list(range(0, len(c), 4)) + [len(c) - 1]))
            if len(idx) < 3: continue
            cols.append(dict(c=c[idx], L=(c + nrm * np.maximum(wl, 0.6)[:, None])[idx], R=(c - nrm * np.maximum(wr, 0.6)[:, None])[idx],
                             width=width, length=length, run=width < R('run_max_width_mm'), chain=k))
            deps.append(waits - {k})
            poly = np.vstack([c + nrm * np.maximum(wl, 1.0)[:, None], (c - nrm * np.maximum(wr, 1.0)[:, None])[::-1]]).round().astype(np.int32)
            one = np.zeros((H, W), np.uint8); cv2.fillPoly(one, [poly], 1); covered += one
    # order: nearest neighbour, but a through stroke waits until every stroke that stops on it is sewn
    waiting_on = {}                            # chain -> indices of columns that must come first
    for i, w in enumerate(deps):
        for k in w: waiting_on.setdefault(k, set()).add(i)
    todo, order, pos, done = set(range(len(cols))), [], np.array([W / 2, H / 2]), set()
    while todo:
        ready = [i for i in todo if not (waiting_on.get(cols[i]['chain'], set()) - done)] or list(todo)
        d = [min(np.hypot(*(cols[i]['c'][0] - pos)), np.hypot(*(cols[i]['c'][-1] - pos))) for i in ready]
        i = ready[int(np.argmin(d))]; c = cols[i]
        if np.hypot(*(c['c'][-1] - pos)) < np.hypot(*(c['c'][0] - pos)): c['c'], c['L'], c['R'] = c['c'][::-1], c['R'][::-1], c['L'][::-1]
        order.append(c); pos = c['c'][-1]; todo.discard(i); done.add(i)
    rest = cv2.morphologyEx((mask & (covered == 0)).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(0.6)).astype(bool)
    return order, rest, covered, dict(junctions_through=len(link) // 2, stopped_ends=sum(1 for s in stop.values() if s['kind'] == 'stop'),
                                      corners_met=sum(1 for s in stop.values() if s['kind'] == 'meet') // 2)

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
    return dict(c=cc[idx], L=(cc + nrm * np.maximum(wl, 0.6)[:, None])[idx], R=(cc - nrm * np.maximum(wr, 0.6)[:, None])[idx], width=width, length=len(cc) * 0.2, run=False, chain=-1)

# ------------------------------------------------------------------ SVG pieces
class Doc:
    def __init__(self): self.out, self.n = [], 0
    def nid(self, p): self.n += 1; return f'{p}_{self.n}'
    def fill(self, d, color, angle, underlay):
        self.out.append(f'<path id="{self.nid("fill")}" d="{d}" style="fill:{color};fill-rule:evenodd;stroke:none" inkstitch:angle="{angle:.0f}" '
                        f'inkstitch:max_stitch_length_mm="{R("fill_max_stitch_mm")}" inkstitch:row_spacing_mm="{R("fill_row_spacing_mm")}" inkstitch:expand_mm="{R("fill_expand_mm")}" '
                        f'inkstitch:fill_underlay="{"true" if underlay else "false"}" inkstitch:fill_underlay_inset_mm="{R("fill_underlay_inset_mm")}" '
                        f'inkstitch:fill_underlay_row_spacing_mm="{R("fill_underlay_spacing_mm")}"/>')
    def satin(self, col, color):
        w = col['width']
        if w < R('underlay_center_below_mm'): ul = 'inkstitch:center_walk_underlay="true"'
        elif w < R('underlay_contour_from_mm'): ul = 'inkstitch:zigzag_underlay="true"'
        else: ul = 'inkstitch:contour_underlay="true" inkstitch:contour_underlay_inset_mm="0.4" inkstitch:zigzag_underlay="true"'
        d = 'M ' + ' L '.join(P(x, y) for x, y in col['L']) + ' M ' + ' L '.join(P(x, y) for x, y in col['R'])
        self.out.append(f'<path id="{self.nid("satin")}" d="{d}" style="fill:none;stroke:{color};stroke-width:0.1" inkstitch:satin_column="true" '
                        f'inkstitch:zigzag_spacing_mm="{R("satin_spacing_mm")}" inkstitch:pull_compensation_mm="{R("satin_pull_comp_mm")}" '
                        f'inkstitch:max_stitch_length_mm="{R("satin_max_stitch_mm")}" inkstitch:split_method="staggered" {ul}/>')
    def run(self, col, color):
        r = geom.resample(col['c'], mm(1.0))
        if len(r) < 2: return
        self.out.append(f'<path id="{self.nid("run")}" d="M {" L ".join(P(x, y) for x, y in r)}" style="fill:none;stroke:{color};stroke-width:0.2" '
                        f'inkstitch:stroke_method="running_stitch" inkstitch:running_stitch_length_mm="{R("run_stitch_mm")}" inkstitch:bean_stitch_repeats="{R("run_bean_repeats")}"/>')

# ------------------------------------------------------------------ plan and build
def build(path, out_dir, size_mm):
    a = V.analyse(path, size_mm); lbl, rgb = a['lbl'], a['rgb']; H, W = lbl.shape; geom.init(H, W)
    colors = [c for c, _, _ in a['order']]; art = lbl >= 0
    wide, narrow = {}, {}
    for c in colors: wide[c], narrow[c] = split_by_width(lbl == c)
    narrow_all = np.zeros((H, W), bool)
    for c in colors: narrow_all |= narrow[c]
    dtN = edt(narrow_all)
    share = {c: narrow[c].sum() / max((lbl == c).sum(), 1) for c in colors}
    L = {c: 0.299 * rgb[c][0] + 0.587 * rgb[c][1] + 0.114 * rgb[c][2] for c in colors}
    stroke_order = sorted([c for c in colors if narrow[c].any()], key=lambda c: (round(share[c], 1), -L[c]))   # most line-like last, dark last
    fill_order = sorted([c for c in colors if wide[c].any()], key=lambda c: -wide[c].sum())                    # largest first
    if stroke_order and stroke_order[0] in fill_order and fill_order[-1] != stroke_order[0]:                   # saves one colour stop
        fill_order.remove(stroke_order[0]); fill_order.append(stroke_order[0])
    doc = Doc(); plan = dict(image=os.path.basename(path), size_mm=[W / PPM, H / PPM], paper_color=a['paper_color'], stops=[], colors=len(colors))
    layers = np.zeros((H, W), np.uint8); stops_rgb = []
    def stop(c, kind):
        if not stops_rgb or stops_rgb[-1] != tuple(int(v) for v in rgb[c]): stops_rgb.append(tuple(int(v) for v in rgb[c]))
        plan['stops'].append(dict(color=hexof(rgb[c]), kind=kind)); return plan['stops'][-1]
    # fills
    lap = R('lap_under_stroke_max_mm') * PPM; tuck = R('tuck_under_fill_mm') * PPM; placed = []
    for i, c in enumerate(fill_order):
        F = wide[c]; dF = edt(~F)
        later = np.zeros((H, W), bool)
        for c2 in fill_order[i + 1:]: later |= wide[c2]
        ext = F | (later & (dF <= tuck)) | (narrow_all & (dF <= lap) & (dF <= dtN + 1.5))
        cc, n = ndi.label(ext); s = stop(c, 'fill'); s.update(objects=0, area_mm2=round(float(ext.sum()) / PPM ** 2, 1), angles=[])
        sizes = ndi.sum(ext, cc, range(1, n + 1)) if n else []
        doc.out.append(f'<g id="fills_{i}" inkscape:groupmode="layer" inkscape:label="fill {hexof(rgb[c])}">')
        centre = np.array([H / 2, W / 2]); objs = ndi.find_objects(cc)
        idx = sorted(range(n), key=lambda j: -sizes[j])
        for j in idx:
            if sizes[j] < R('fill_min_mm2') * PPM ** 2: continue
            sl = objs[j]; comp = cc[sl] == j + 1; ang = fill_angle(comp)
            pad = int(R('neighbour_gap_mm') * PPM); box = (max(sl[0].start - pad, 0), sl[0].stop + pad, max(sl[1].start - pad, 0), sl[1].stop + pad)
            near = [p for p in placed if p[0] == c and not (p[2][1] < box[0] or p[2][0] > box[1] or p[2][3] < box[2] or p[2][2] > box[3])]
            for _ in range(3):                                         # same-colour neighbours get a different grain
                if all(min(abs(ang - p[1]) % 180, 180 - abs(ang - p[1]) % 180) >= 20 for p in near): break
                ang = (ang + R('neighbour_angle_step_deg')) % 180
            d = rings_of(comp, (sl[0].start, sl[1].start))
            if not d: continue
            doc.fill(d, hexof(rgb[c]), ang, sizes[j] >= R('fill_underlay_min_mm2') * PPM ** 2)
            placed.append((c, ang, (sl[0].start, sl[0].stop, sl[1].start, sl[1].stop))); s['objects'] += 1; s['angles'].append(round(ang))
        doc.out.append('</g>'); layers += ext.astype(np.uint8)
    # strokes
    groups = []
    for c in stroke_order:
        cols, rest, covered, info = stroke_objects(narrow[c]); s = stop(c, 'strokes'); gid = f'keep_c{c}'; groups.append(gid)
        doc.out.append(f'<g id="{gid}" inkscape:groupmode="layer" inkscape:label="strokes {hexof(rgb[c])}">')
        for col in cols: (doc.run if col['run'] else doc.satin)(col, hexof(rgb[c]))
        doc.out.append('</g>')
        cc, n = ndi.label(rest); dots = pockets = left_out = 0
        doc.out.append(f'<g id="bits_c{c}" inkscape:label="small pieces {hexof(rgb[c])}">')
        for j, sl in enumerate(ndi.find_objects(cc), 1):
            comp = cc[sl] == j; area = comp.sum() / PPM ** 2
            if area < R('blob_min_mm2'): left_out += 1; continue
            full = np.zeros((H, W), bool); full[sl] = comp
            col = blob_column(full, narrow[c]) if area < R('satin_max_width_mm') ** 2 else None
            if col is not None: doc.satin(col, hexof(rgb[c])); dots += 1
            else:
                g = geom.grow(full, 0.2) & narrow[c]; d = rings_of(g, (0, 0))
                if d: doc.fill(d, hexof(rgb[c]), R('fill_default_angle'), False); pockets += 1
            covered[sl] += comp.astype(np.uint8)
        doc.out.append('</g>')
        s.update(satins=sum(not x['run'] for x in cols), runs=sum(x['run'] for x in cols), dots=dots, pocket_fills=pockets, left_out=left_out,
                 area_mm2=round(float(narrow[c].sum()) / PPM ** 2, 1), **info)
        layers += np.minimum(covered, 3)
    plan['color_stops'] = len(stops_rgb); plan['stop_colors'] = [hexof(x) for x in stops_rgb]; plan['objects'] = doc.n
    plan['three_layer_mm2'] = round(float((layers > R('max_cover_layers')).sum()) / PPM ** 2, 1)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
           f'xmlns:inkstitch="http://inkstitch.org/namespace" width="{W / PPM}mm" height="{H / PPM}mm" viewBox="0 0 {W / PPM} {H / PPM}">\n'
           f'<metadata><inkstitch:inkstitch_svg_version>4</inkstitch:inkstitch_svg_version><inkstitch:min_stitch_len_mm>{R("min_stitch_mm")}</inkstitch:min_stitch_len_mm>'
           f'<inkstitch:collapse_len_mm>{R("collapse_jump_mm")}</inkstitch:collapse_len_mm></metadata>\n' + '\n'.join(doc.out) + '\n</svg>\n')
    open(os.path.join(out_dir, 'design.svg'), 'w').write(svg)
    np.save(os.path.join(out_dir, 'art.npy'), art)
    return plan, groups, art, stops_rgb

# ------------------------------------------------------------------ 6. Ink/Stitch
def sew(out_dir, groups, limit_route=600, limit_out=2400):
    log = []; err = os.path.join(out_dir, 'ink_err.txt'); open(err, 'w').close()
    def call(args, src, dst, limit):
        t = time.time()
        with open(src, 'rb') as fi, open(dst, 'wb') as fo, open(err, 'ab') as fe:
            fe.write(('\n== ' + ' '.join(args) + '\n').encode())
            r = subprocess.run(['timeout', str(limit), 'xvfb-run', '-a', INK_PY, INK + '/inkstitch.py', *args, src], stdout=fo, stderr=fe, cwd=INK)
        return r.returncode, round(time.time() - t)
    cur = os.path.join(out_dir, 'design.svg')
    for i, g in enumerate(groups):
        nxt = os.path.join(out_dir, f'_step{i}.svg')
        rc, dt = call(['--extension=auto_satin', '--trim=' + ('true' if R('route_trim_every_gap') else 'false'), '--preserve_order=' + ('true' if R('route_keep_my_order') else 'false'), '--keep_originals=false', f'--id={g}'], cur, nxt, limit_route)
        ok = rc == 0 and os.path.getsize(nxt) > 1000; log.append(dict(step='route ' + g, rc=rc, seconds=dt, ok=ok))
        if ok: cur = nxt
    shutil.copy(cur, os.path.join(out_dir, 'design_routed.svg'))
    dst = os.path.join(out_dir, 'design.dst'); rc, dt = call(['--extension=output', '--format=dst'], cur, dst, limit_out)
    ok = rc == 0 and os.path.exists(dst) and os.path.getsize(dst) > 600; log.append(dict(step='export dst', rc=rc, seconds=dt, ok=ok))
    for f in os.listdir(out_dir):
        if f.startswith('_step'): os.remove(os.path.join(out_dir, f))
    return ok, log

# ------------------------------------------------------------------ 7. score and render
def score(out_dir, art, stops_rgb, paper_hex):
    import pyembroidery as pe
    pat = pe.read(os.path.join(out_dir, 'design.dst')); H, W = art.shape
    pts = np.array([(x, y) for x, y, c in pat.stitches if c & 0xFF == pe.STITCH], float)
    if len(pts) < 2: return None
    ys, xs = np.nonzero(art); centre = np.array([(xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2])
    shift = centre - (pts.min(0) + pts.max(0)) / 2                  # DST is centred on its own extent; good to a pull-comp width
    S = float(np.clip(2000 / max(H, W), 1.0, 3.0)); fabric = (236, 232, 224)
    if paper_hex: fabric = tuple(int(paper_hex[i:i + 2], 16) for i in (1, 3, 5))
    img = np.full((int(H * S), int(W * S), 3), fabric, np.float32); yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    img = np.clip(img + (4 * np.sin((xx + yy) * 2 * np.pi / 9) + 2 * np.sin((xx - yy) * 2 * np.pi / 23))[..., None], 0, 255).astype(np.uint8)
    tw = max(2, int(round(0.26 * PPM * S))); light = np.deg2rad(55)
    cov = np.zeros((H, W), np.uint8); lens = []; ci = trims = n = 0; last = None; pending = False; jump_t = R('trim_jump_mm') * PPM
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
                lens.append(math.hypot(p[0] - last[0], p[1] - last[1]) / PPM)
                cv2.line(cov, (int(round(last[0])), int(round(last[1]))), (int(round(p[0])), int(round(p[1]))), 1, 4)
                base = np.array(stops_rgb[min(ci, len(stops_rgb) - 1)], float); ang = math.atan2(-(p[1] - last[1]), p[0] - last[0])
                col = np.clip(base * (0.80 + 0.38 * abs(math.cos(ang - light))) + (14 if base.mean() < 70 else 0), 0, 255)
                ia, ib = (int(round(last[0] * S)), int(round(last[1] * S))), (int(round(p[0] * S)), int(round(p[1] * S)))
                cv2.line(img, ia, ib, tuple(int(v) for v in col * 0.55), tw + 2, cv2.LINE_AA); cv2.line(img, ia, ib, tuple(int(v) for v in col), tw, cv2.LINE_AA)
            n += 1; last = p
    cv2.imwrite(os.path.join(out_dir, 'render.jpg'), cv2.cvtColor(cv2.resize(img, None, fx=min(1.0, 1400 / max(img.shape[:2])), fy=min(1.0, 1400 / max(img.shape[:2])), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
    lens = np.array(lens); art_cm2 = art.sum() / PPM ** 2 / 100; ext = pts.max(0) - pts.min(0); bbox_cm2 = ext[0] * ext[1] / PPM ** 2 / 100
    gap = cv2.morphologyEx((art & (cov == 0)).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(0.4)).astype(bool)
    spill = (cov > 0) & ~cv2.dilate(art.astype(np.uint8), geom.ell(1.6)).astype(bool)
    minutes = n / R('machine_spm') + trims * R('seconds_per_trim') / 60; per1000 = trims / max(n, 1) * 1000
    flags = []
    if bbox_cm2 >= 150 and n / bbox_cm2 > R('density_warn_bbox_cm2'): flags.append('too dense for its size')
    if per1000 >= R('trims_poor_per_1000'): flags.append('too many trims')
    if ci + 1 != len(stops_rgb): flags.append(f'colour stops in file ({ci + 1}) differ from plan ({len(stops_rgb)})')
    if gap.sum() / max(art.sum(), 1) > 0.02: flags.append('uncovered areas')
    return dict(stitches=n, width_mm=round(ext[0] / PPM, 1), height_mm=round(ext[1] / PPM, 1), st_per_cm2_art=round(n / max(art_cm2, 1e-6), 1),
                st_per_cm2_bbox=round(n / max(bbox_cm2, 1e-6), 1), trims=trims, trims_per_1000=round(per1000, 2), color_stops=ci + 1,
                longest_stitch_mm=round(float(lens.max()), 1), over_7mm=int((lens > 7.05).sum()), under_0_5mm=int((lens < 0.5).sum()),
                uncovered_mm2=round(float(gap.sum()) / PPM ** 2, 1), uncovered_pct=round(float(gap.sum()) / max(art.sum(), 1) * 100, 2),
                spill_mm2=round(float(spill.sum()) / PPM ** 2, 1), minutes=round(minutes, 1), thread_m=round(float(lens.sum()) / 1000, 1), flags=flags)

def punch(path, out_dir, size_mm=100, do_sew=True):
    t0 = time.time(); os.makedirs(out_dir, exist_ok=True)
    plan, groups, art, stops_rgb = build(path, out_dir, size_mm); plan['build_seconds'] = round(time.time() - t0, 1); result = dict(plan=plan, score=None, sew=None)
    if do_sew:
        ok, log = sew(out_dir, groups); result['sew'] = log; plan['sew_seconds'] = sum(x['seconds'] for x in log)
        if ok: result['score'] = score(out_dir, art, stops_rgb, plan['paper_color'])
    json.dump(plan, open(os.path.join(out_dir, 'plan.json'), 'w'), indent=1); json.dump(result, open(os.path.join(out_dir, 'score.json'), 'w'), indent=1)
    return result

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('image'); ap.add_argument('out_dir'); ap.add_argument('--mm', type=float, default=100); ap.add_argument('--no-sew', action='store_true')
    a = ap.parse_args(); r = punch(a.image, a.out_dir, a.mm, not a.no_sew)
    print(json.dumps(dict(image=r['plan']['image'], objects=r['plan']['objects'], stops=r['plan']['color_stops'], sew=r['sew'], score=r['score'])))
