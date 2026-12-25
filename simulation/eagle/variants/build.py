"""Build one way of splitting the eagle into layers, as an SVG Ink/Stitch can sew.

usage: python build.py <variant>
  tight   green only where it is drawn, plus 0.3 mm tucked under the black
  bridge  green also runs under black narrower than 3 mm (the second-edition sheet)
  solid   green runs under all the black on the uniform; black sits on top
  five    bridge, without the charcoal layer (black base shows instead)
"""
import json, math, sys
import numpy as np, cv2
from scipy import ndimage as ndi
sys.path.insert(0, '../v2')
VARIANT = sys.argv[1]; import os; os.makedirs(VARIANT, exist_ok=True)
import geom
from geom import mm, grow, ell

Z = np.load('../objects.npz'); lbl = Z['lbl']; H, W = lbl.shape
geom.init(H, W)
PANELS = json.load(open('../panels.json')); PNAMES = list(PANELS.keys())
SHEET = json.load(open('../v2/sheet.json'))
COL = {'black': 1, 'green': 2, 'gold': 3, 'cream': 4, 'charcoal': 5, 'rust': 6}
HEX = {'green': '#375946', 'cream': '#e2c7a2', 'gold': '#e1a431', 'rust': '#9a4f35', 'black': '#1f1d20', 'charcoal': '#3e3c45'}
panel_of = Z['panel_of'].copy(); cc = Z['cc']
TAT_PANELS = [PNAMES.index(n) + 1 for n in ('body_L', 'body_R', 'leg_L', 'leg_R', 'cuff', 'skirt')]
if VARIANT == 'tight':
    keep = grow(lbl == 2, 0.3)
    panel_of[np.isin(panel_of, TAT_PANELS) & ~keep] = 0
elif VARIANT == 'solid':
    tat = np.isin(panel_of, TAT_PANELS)
    _, (iy, ix) = ndi.distance_transform_edt(~tat, return_indices=True)
    inside = ndi.distance_transform_edt(lbl != 0) > 8          # stay 0.8 mm inside the outer outline
    add = Z['gblk'] & (panel_of == 0) & inside
    panel_of[add] = panel_of[iy[add], ix[add]]
if VARIANT == 'five':
    SHEET['stops'] = [st for st in SHEET['stops'] if st['color'] != 'charcoal']
MASKS = {'black_wide': Z['f_tat'] | Z['g_tat'], 'black_sat': Z['f_sat'] | Z['g_sat'], 'black_run': Z['f_run'] | Z['g_run']}
MASKS['black_lines'] = MASKS['black_sat'] | MASKS['black_run']
on_green = panel_of > 0
SEEDS = np.array([(800, 1385), (800, 1010), (330, 1010), (430, 1590), (400, 1860), (1240, 1860), (1200, 1590), (1260, 1050), (790, 330)], float)

def P(x, y): return f'{x / 10:.2f},{y / 10:.2f}'
out = []; log = []; uid = [0]
def nid(prefix):
    uid[0] += 1; return f'{prefix}_{uid[0]}'

def select(sel):
    if 'panel' in sel: m = panel_of == PNAMES.index(sel['panel']) + 1
    elif 'cc' in sel: m = np.isin(cc, sel['cc']) & (panel_of > 0); m = grow(np.isin(cc, sel['cc']), 0.25) & np.isin(panel_of, [PNAMES.index('lapel_L') + 1, PNAMES.index('lapel_R') + 1])
    elif 'mask' in sel: m = MASKS[sel['mask']].copy()
    else: m = lbl == COL[sel['color']]
    if 'y' in sel and 'mask' in sel:                    # one connected network: cut it at the band edge
        y0, y1 = sel['y']; band = np.zeros_like(m); band[y0:y1] = True; m &= band
    elif 'y' in sel:
        y0, y1 = sel['y']; band = np.zeros_like(m); band[y0:y1] = True
        comps, n = ndi.label(m); keep = np.zeros_like(m)
        for i in range(1, n + 1):                  # a piece belongs to the band its centre is in
            c = comps == i; ys = np.where(c)[0]
            if y0 <= ys.mean() < y1: keep |= c
        m = keep
    return m

# ---------------------------------------------------------------- fills
def fill_path(mask, color, angle, underlay=True, expand=0.0):
    cs, hier = cv2.findContours(mask.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    if hier is None: return 0
    n = 0
    for i, c in enumerate(cs):
        if hier[0][i][3] != -1 or cv2.contourArea(c) < mm(1.5) ** 2: continue
        d = ''
        rings = [c] + [cs[j] for j in range(len(cs)) if hier[0][j][3] == i and cv2.contourArea(cs[j]) > mm(1.0) ** 2]
        for r in rings:
            r = cv2.approxPolyDP(r, 1.0, True)[:, 0, :]
            if len(r) < 3: continue
            d += 'M ' + ' L '.join(P(x, y) for x, y in r) + ' Z '
        if not d: continue
        ul = 'true' if underlay is True else 'false'
        out.append(f'<path id="{nid("fill")}" d="{d}" style="fill:{HEX[color]};fill-rule:evenodd;stroke:none" '
                   f'inkstitch:angle="{angle:.0f}" inkstitch:max_stitch_length_mm="4" inkstitch:row_spacing_mm="0.25" '
                   f'inkstitch:fill_underlay="{ul}" inkstitch:fill_underlay_inset_mm="0.4" inkstitch:pull_compensation_mm="0.2" inkstitch:expand_mm="{expand}"/>')
        n += 1
    return n

def axis_angle(mask):
    ys, xs = np.where(mask); pts = np.stack([xs, ys], 1).astype(float); pts -= pts.mean(0)
    w, v = np.linalg.eigh(np.cov(pts.T)); ax = v[:, 1]
    return math.degrees(math.atan2(-ax[1], ax[0])) % 180

# ---------------------------------------------------------------- satins
def columns(mask, min_mm=1.0, thin_ok=False):
    """Every skeleton branch becomes one column: (centre, left rail, right rail, width, length)."""
    paths, dt = geom.skeleton_paths(mask, min_mm)
    cols = []; covered = np.zeros((H, W), np.uint8)
    for pts, f0, f1, r0, r1 in paths:
        # a branch that ends in a junction reaches into it, so neighbours overlap instead of leaving a pocket
        for end, free in ((0, f0), (-1, f1)):
            if free or len(pts) < 6: continue
            p = pts[end]; q = pts[5] if end == 0 else pts[-6]
            d = p - q; n = np.hypot(*d); w = dt[int(round(p[1])) % H, int(round(p[0])) % W]
            if n > 0:
                ext = p + d / n * w * 0.8
                pts = np.vstack([ext, pts]) if end == 0 else np.vstack([pts, ext])
        col = geom.column(pts, f0, f1, mask, dt, mm(0.2))
        if col is None: continue
        c, n, wl, wr = col
        width = float(np.median(wl + wr)) / 10; length = len(c) * 0.2
        if length < 1.2 * width or length < 1.5: continue
        thin = thin_ok and float(np.percentile(wl + wr, 75)) / 10 < 1.2     # thin along most of its length
        k = 5                                           # a rail node about every millimetre
        idx = sorted(set(list(range(0, len(c), k)) + [len(c) - 1]))
        if len(idx) < 3: continue
        Lr = (c + n * np.maximum(wl, 0.6)[:, None])[idx]; Rr = (c - n * np.maximum(wr, 0.6)[:, None])[idx]
        cols.append(dict(c=c[idx], L=Lr, R=Rr, width=width, length=length, thin=thin))
        cv2.fillPoly(covered, [np.vstack([c + n * wl[:, None], (c - n * wr[:, None])[::-1]]).round().astype(np.int32)], 1)
    rest = cv2.morphologyEx((mask & (covered == 0)).astype(np.uint8), cv2.MORPH_OPEN, ell(0.9)).astype(bool)
    return cols, rest

def satin_path(col, color, on_fill):
    w = col['width']
    if on_fill is None: on_fill = False
    if on_fill or w <= 2.5: ul = 'inkstitch:center_walk_underlay="true"'
    elif w < 4.0: ul = 'inkstitch:contour_underlay="true" inkstitch:contour_underlay_inset_mm="0.4"'
    else: ul = 'inkstitch:contour_underlay="true" inkstitch:contour_underlay_inset_mm="0.4" inkstitch:zigzag_underlay="true"'
    d = 'M ' + ' L '.join(P(x, y) for x, y in col['L']) + ' M ' + ' L '.join(P(x, y) for x, y in col['R'])
    return (f'<path id="{nid("satin")}" d="{d}" style="fill:none;stroke:{HEX[color]};stroke-width:0.1" inkstitch:satin_column="true" '
            f'inkstitch:zigzag_spacing_mm="0.4" inkstitch:pull_compensation_mm="0.2" inkstitch:max_stitch_length_mm="7" inkstitch:split_method="staggered" {ul}/>')

def run_path(pts, color):
    return (f'<path id="{nid("run")}" d="M {" L ".join(P(x, y) for x, y in pts)}" style="fill:none;stroke:{HEX[color]};stroke-width:0.2" '
            f'inkstitch:stroke_method="running_stitch" inkstitch:running_stitch_length_mm="2.5" inkstitch:bean_stitch_repeats="1"/>')

def is_on_fill(col, flag):
    if flag is True: return True
    pi = col['c'].round().astype(int)
    return bool(on_green[pi[:, 1].clip(0, H - 1), pi[:, 0].clip(0, W - 1)].mean() > 0.5)

def satin_item(it, color, mask):
    cols, rest = columns(mask, thin_ok=bool(it.get('thin_as_run')))
    if it.get('order') == 'top_down': cols.sort(key=lambda c: c['c'][:, 1].mean())
    else:                                               # rough nearest-neighbour order; the auto-router refines it
        todo = cols[:]; cols = []; pos = None
        while todo:
            j = 0 if pos is None else min(range(len(todo)), key=lambda i: min(np.hypot(*(todo[i]['c'][0] - pos)), np.hypot(*(todo[i]['c'][-1] - pos))))
            cols.append(todo.pop(j)); pos = cols[-1]['c'][-1]
    gid = 'auto_' + it['id']
    out.append(f'<g id="{gid}">')
    for c in cols: out.append(run_path(c['c'], color) if c['thin'] else satin_path(c, color, is_on_fill(c, it.get('on_fill'))))
    out.append('</g>')
    # pockets no column reached: a small fill, sewn after the columns of this item
    comps, n = ndi.label(rest); nf = 0
    for i in range(1, n + 1):
        m = comps == i
        if m.sum() >= mm(1.6) ** 2: nf += fill_path(grow(m, 0.3) & mask, color, 45, underlay=False)
    return sum(not c['thin'] for c in cols), sum(c['thin'] for c in cols), nf

def run_item(it, color, mask):
    paths, _ = geom.skeleton_paths(mask, 0.8); n = 0; pos = None
    todo = [p[0] for p in paths]
    while todo:
        j = 0 if pos is None else min(range(len(todo)), key=lambda i: min(np.hypot(*(todo[i][0] - pos)), np.hypot(*(todo[i][-1] - pos))))
        pts = todo.pop(j)
        if pos is not None and np.hypot(*(pts[-1] - pos)) < np.hypot(*(pts[0] - pos)): pts = pts[::-1]
        r = geom.resample(pts, mm(1.0)); pos = r[-1]
        if len(r) < 2: continue
        out.append(f'<path id="{nid("run")}" d="M {" L ".join(P(x, y) for x, y in r)}" style="fill:none;stroke:{HEX[color]};stroke-width:0.2" '
                   f'inkstitch:stroke_method="running_stitch" inkstitch:running_stitch_length_mm="2.5" inkstitch:bean_stitch_repeats="1"/>')
        n += 1
    return n

# ---------------------------------------------------------------- walk the sheet
yy, xx = np.mgrid[0:H, 0:W]
region = np.argmin(np.stack([(xx - sx) ** 2 + (yy - sy) ** 2 for sx, sy in SEEDS]), 0)
for stop in SHEET['stops']:
    color = stop['color']
    out.append(f'<g id="stop_{color}" inkscape:groupmode="layer" inkscape:label="{color}">')
    for it in stop['items']:
        m = select(it['sel']); res = {}
        if it['kind'] == 'tatami':
            comps, n = ndi.label(m)
            order = sorted(range(1, n + 1), key=lambda i: -int((comps == i).sum()))
            if it.get('order') == 'regions':            # centre outwards, head last
                def key(i):
                    ys, xs = np.where(comps == i); return int(region[int(ys.mean()), int(xs.mean())])
                order.sort(key=key)
            nf = 0; angles = []
            for i in order:
                c = comps == i
                if c.sum() < mm(1.5) ** 2: continue
                a = it['angle']
                if a == 'across': a = (axis_angle(c) + 90) % 180
                elif a == 'feather75_gi15': a = 75 if (c & Z['fbase']).sum() > c.sum() / 2 else 15
                ul = it.get('underlay') != 'none' and not (color == 'black' and (c & on_green).mean() > 0.5)   # no underlay on top of a fill
                nf += fill_path(c, color, a, underlay=ul); angles.append(round(a))
            res = dict(fills=nf, angles=angles)
        elif it['kind'] in ('satin', 'satin_pieces'):
            nc, nr, nf = satin_item(it, color, m); res = dict(columns=nc, runs=nr, pocket_fills=nf)
        elif it['kind'] == 'run':
            res = dict(runs=run_item(it, color, m))
        log.append(dict(id=it['id'], what=it['what'], kind=it['kind'], area_mm2=round(float(m.sum()) / 100), **res))
        print(log[-1])
    out.append('</g>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
       f'xmlns:inkstitch="http://inkstitch.org/namespace" width="{W / 10}mm" height="{H / 10}mm" viewBox="0 0 {W / 10} {H / 10}">\n'
       f'<metadata><inkstitch:inkstitch_svg_version>4</inkstitch:inkstitch_svg_version><inkstitch:min_stitch_len_mm>0.4</inkstitch:min_stitch_len_mm><inkstitch:collapse_len_mm>3.0</inkstitch:collapse_len_mm></metadata>\n' + '\n'.join(out) + '\n</svg>\n')
open(f'{VARIANT}/eagle.svg', 'w').write(svg)
json.dump(log, open(f'{VARIANT}/build_log.json', 'w'), ensure_ascii=False, indent=1)
np.save(f'{VARIANT}/green_base.npy', panel_of > 0)
print('objects:', uid[0], 'bytes:', len(svg))
