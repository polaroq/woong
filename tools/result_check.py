"""Checks on the sewn result (design.svg of one punch.py output folder), not on the plan: what the eye sees.
  python result_check.py <punch_out_dir> [--map out.jpg --picture picture.png [--box x0 y0 x1 y1]]
1. moves: every move between two objects of one colour stop that is sewn without a trim (0.5-3 mm, no trim_after) - how much
   of it lies on bare cloth or on stitching of another colour that nothing sewn later covers (Q7, J34, J36)
2. satin ends: how the ends of satin columns of one colour meet - tucked under another column (J18-J22: at least two
   thirds of the smallest overlap the rulebook asks for), butted against one with no overlap, open; and stubs: columns shorter than two widths that meet another column (a scrap of a line).
   A short column that stands by itself is a dot, not a stub; all short columns are counted as short_columns.
3. seams: per colour, how many columns touch another column of that colour (a join the eye can find)
--map draws every satin column as its own patch next to the picture (fills grey, runs green).
Exit code 1 if a limit in LIMITS is passed."""
import argparse, collections, json, math, os, re, sys
import numpy as np, cv2
from scipy import ndimage as ndi

RULES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rules.json')))
TUCKED = RULES['overlap_thin_mm']['value'] * 2 / 3      # an end counts as tucked if it lies this deep inside the other column: two thirds of the smallest overlap a rule asks for (J19-J22)

LIMITS = dict(move_on_other_colour_mm=1.0,      # Q7: one untrimmed move may show at most this much on another colour
              butted_share=0.10,                # J21: ends that meet another column overlap it; at most this share may merely butt
              stub_share=0.05)                  # columns shorter than two widths that meet another column

def subpaths(d):
    """Path data (M, L, C, Z as this program writes them) -> the points of every subpath. A curve is followed along itself:
    its two control points are not points of the outline (read as such, a fill would seem to cut its own curved edges)."""
    out = []
    for part in re.split(r'M', d)[1:]:
        pts = []
        for cmd, body in re.findall(r'([LCZ]?)([^LCZ]*)', part):
            q = np.array([[float(a), float(b)] for a, b in re.findall(r'(-?[\d.]+),(-?[\d.]+)', body)]).reshape(-1, 2)
            if cmd != 'C' or not pts: pts += list(q); continue
            for i in range(0, len(q) - 2, 3):
                p0, c1, c2, p3 = pts[-1], q[i], q[i + 1], q[i + 2]; t = np.linspace(0, 1, 9)[1:, None]
                pts += list((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * c1 + 3 * (1 - t) * t ** 2 * c2 + t ** 3 * p3)
        if pts: out.append(np.array(pts))
    return out
arc = lambda p: float(np.hypot(*np.diff(p, axis=0).T).sum())

def read(svg):
    s = open(svg).read(); Wmm, Hmm = [float(x) for x in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups()]
    uses, objs, conn, stop = {}, [], {}, -1
    for tag in re.findall(r'<g id="stop_\d+"[^>]*>|<path[^>]*>|<use[^>]*>', s):
        if tag.startswith('<g'): stop += 1; continue
        i = re.search(r' id="([^"]+)"', tag).group(1)
        if tag.startswith('<use'):
            if 'origin' not in tag: uses[i] = ('start' if 'starting' in tag else 'end', np.array([float(re.search(r' x="([-\d.]+)"', tag).group(1)), float(re.search(r' y="([-\d.]+)"', tag).group(1))]))
        elif i.startswith('k_'): conn[re.search(r'connection-start="#([^"]+)"', tag).group(1)] = re.search(r'connection-end="#([^"]+)"', tag).group(1)
        else:
            col = re.search(r'(?:stroke|fill):(#[0-9a-fA-F]{6})', tag).group(1); kind = 'fill' if 'inkstitch:angle=' in tag else 'satin' if 'satin_column' in tag else 'run'
            objs.append(dict(id=i, stop=stop, col=col, kind=kind, sp=subpaths(re.search(r' d="([^"]*)"', tag).group(1)), trim='trim_after="true"' in tag))
    byid = {o['id']: o for o in objs}
    for u, (k, p) in uses.items():
        if u in conn and conn[u] in byid: byid[conn[u]][k] = p
    for o in objs:
        if o['kind'] == 'satin' and len(o['sp']) >= 2:
            a, b = o['sp'][0], o['sp'][1]
            if np.hypot(*(a[0] - b[-1])) + np.hypot(*(a[-1] - b[0])) < np.hypot(*(a[0] - b[0])) + np.hypot(*(a[-1] - b[-1])): b = b[::-1]      # (both ends are looked at: the rails of a column that runs out in a point end together)
            o['a'], o['b'] = a, b; o['poly'] = np.vstack([a, b[::-1]]); o['len'] = (arc(a) + arc(b)) / 2; o['w'] = abs(cv2.contourArea(o['poly'].astype(np.float32))) / max(o['len'], 1e-6)
    return objs, Wmm, Hmm

def sewable(art, ppm):
    """The part of the drawing a satin can sew: without what is narrower than the narrowest satin (satin_min_draw_mm) - the
    tip of a thorn, a hair. A part that narrow is drawn with a run line or left out; left out, the silhouette is a little
    blunter there. That is not bare cloth inside the design."""
    r = max(1, int(round(RULES['satin_min_draw_mm']['value'] * ppm / 2)))
    return cv2.morphologyEx(np.asarray(art, np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))).astype(bool)

def holes_of(art, cov, ppm, ids=None):
    """What of the drawing nothing covers. cov: what the planned objects cover (a thread is about 0.4 mm wide and pull
    compensation adds more: 0.15 mm of spread is taken off here). ids: which object covers every pixel (0: none).
    -> labels of the bare pieces, hole[label], clipped[label], area mm2[label]
       hole: hole_min_mm2 or more of it lies in the sewable part of the drawing - bare cloth that should be thread
       clipped: a piece that large that is no bare cloth inside the design, only a blunter silhouette:
         - less than that of it could be sewn - a tip too narrow to sew that nothing reaches; or
         - (with ids) a thin skin on the rim of the drawing beside ONE object: nowhere deeper than the narrowest satin
           (satin_min_draw_mm) from the thread and nowhere further than that from the cloth around the drawing. No stitch
           of its own fits in it: it is the corner of a stroke end that its column stops a thread short of - where a
           satin pushes out anyway when it is sewn ('you want your satin to cut short as it pushes out towards the ends',
           Ink/Stitch). Counted, but no hole: a thing is not sewn another way because of it.
           A bare piece between two objects is a gap in the design, however thin: a hole."""
    art = np.asarray(art, bool); thread = ndi.binary_dilation(cov, iterations=max(int(0.15 * ppm), 1)); bare = art & ~thread; lab, k = ndi.label(bare); lim = RULES['hole_min_mm2']['value']
    a = np.bincount(lab.ravel(), minlength=k + 1) / ppm ** 2; a[0] = 0.0
    ac = np.bincount(lab[sewable(art, ppm)], minlength=k + 1) / ppm ** 2; ac[0] = 0.0
    hole = ac >= lim
    if ids is not None and hole.any():
        idx = np.arange(k + 1); thin = RULES['satin_min_draw_mm']['value'] * ppm; H, W = art.shape
        skin = hole & (np.asarray(ndi.maximum(ndi.distance_transform_edt(~thread), lab, idx), float) < thin) & (np.asarray(ndi.maximum(ndi.distance_transform_edt(art), lab, idx), float) < thin)
        for j, sl in enumerate(ndi.find_objects(lab), 1):
            if sl is None or not skin[j]: continue
            bx = tuple(slice(max(s_.start - 4, 0), min(s_.stop + 4, n_)) for s_, n_ in zip(sl, (H, W))); near = ndi.binary_dilation(lab[bx] == j, np.ones((3, 3), bool), iterations=3)
            if len(set(np.unique(ids[bx][near]).tolist()) - {0}) == 1: hole[j] = False
    return lab, hole, (a >= lim) & ~hole, a

def mates(cols):
    """Columns that are one stroke going on under another column (the second bar of an X: sewn as two arms that stop
    under the first bar from either side). cols: [(rail a, rail b, width, [kind of end 0, kind of end -1] | None)] in mm.
    Two ends are such a pair if both lie at another column, face each other within the turn a stroke may take in a
    junction, lie on one line (off by less than half the wider one) and are no further apart than a column they could
    pass under is wide. -> {index: set of indices}"""
    tmax = RULES['junction_turn_max_deg']['value']; ends = []
    def even(p, n):                                                 # n points evenly along a line (the two rails of a column need not have as many nodes)
        p = np.asarray(p, float); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); t = np.linspace(0, s[-1], n)
        return np.stack([np.interp(t, s, p[:, 0]), np.interp(t, s, p[:, 1])], 1)
    for k, (a, b, w, kinds) in enumerate(cols):
        if len(a) < 2 or len(b) < 2: continue
        n = max(len(a), len(b)); c = (np.asarray(a, float) + np.asarray(b, float)) / 2 if len(a) == len(b) else (even(a, n) + even(b, n)) / 2
        s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))])
        for e in (0, -1):
            if kinds is not None and kinds[e] not in ('tucked', 'lapped', 'butted', 'stop'): continue
            back = c[int(np.searchsorted(s, min(max(w, 0.5), s[-1])))] if e == 0 else c[int(np.searchsorted(s, max(s[-1] - max(w, 0.5), 0.0)))]
            d = c[e] - back; n = float(np.hypot(*d))
            if n > 1e-6: ends.append((k, c[e], d / n, w))
    out = {}
    for x in range(len(ends)):
        for y in range(x + 1, len(ends)):
            (k, p, d, w), (m, q, f, v) = ends[x], ends[y]
            if k == m or max(w, v) > 2 * min(w, v): continue
            g = q - p; along = float(g @ d); side = abs(float(d[0] * g[1] - d[1] * g[0])); turn = math.degrees(math.acos(max(-1.0, min(1.0, float(-(d @ f))))))
            if turn < tmax and side <= max(w, v) / 2 and -1.0 <= along <= 2 * max(w, v) + 1.0: out.setdefault(k, set()).add(m); out.setdefault(m, set()).add(k)
    return out

def mask_of(o, H, W, ppm, run_mm=0.4):
    """What an object covers. run_mm: the width a run line is taken to cover (the thread itself, about 0.4 mm)."""
    m = np.zeros((H, W), np.uint8); sp = [(p * ppm).round().astype(np.int32) for p in o['sp']]
    if o['kind'] == 'fill': cv2.fillPoly(m, sp, 1)
    elif 'poly' in o and len(o['a']) == len(o['b']) and len(o['a']) >= 2:      # rung by rung: a column that laps itself (a ring) or crosses itself is covered where it lies twice, too
        a, b = (o['a'] * ppm).round().astype(np.int32), (o['b'] * ppm).round().astype(np.int32)
        for i in range(len(a) - 1): cv2.fillPoly(m, [np.array([a[i], a[i + 1], b[i + 1], b[i]])], 1)
    elif 'poly' in o: cv2.fillPoly(m, [(o['poly'] * ppm).round().astype(np.int32)], 1)
    else:
        for p in sp: cv2.polylines(m, [p], False, 1, max(2, int(round(run_mm * ppm))))
    return m > 0

def moves(objs, Wmm, Hmm, ppm=10):
    W, H = int(Wmm * ppm), int(Hmm * ppm); masks = [mask_of(o, H, W, ppm) for o in objs]; cols = sorted({o['col'] for o in objs}); ci = {c: k + 1 for k, c in enumerate(cols)}
    last = np.zeros((H, W), np.int32) - 1; before = np.zeros((H, W), np.uint8); rows = []
    for k, m in enumerate(masks): last[m] = k
    for k in range(len(objs) - 1):
        A, B = objs[k], objs[k + 1]; before[masks[k]] = ci[A['col']]
        if A['stop'] != B['stop'] or 'end' not in A or 'start' not in B or A['trim']: continue
        a, b = A['end'], B['start']; L = float(np.hypot(*(b - a)))
        if L < 0.5 or L > 3.0: continue
        n = max(int(L * ppm), 2); q = (a + (b - a) * np.linspace(0, 1, n)[:, None]) * ppm; xs = q[:, 0].round().astype(int).clip(0, W - 1); ys = q[:, 1].round().astype(int).clip(0, H - 1)
        free = ~(masks[k][ys, xs] | masks[k + 1][ys, xs]) & ~(last[ys, xs] > k + 1); u = before[ys, xs]
        rows.append(dict(a=A['id'], b=B['id'], colour=A['col'], mm=round(L, 2), on_cloth_mm=round(float((free & (u == 0)).sum()) / n * L, 2),
                         on_other_colour_mm=round(float((free & (u > 0) & (u != ci[A['col']])).sum()) / n * L, 2), at=[round(float(v), 1) for v in (a + b) / 2]))
    return rows

def satin_ends(objs, Wmm, Hmm, ppm=20):
    W, H = int(Wmm * ppm), int(Hmm * ppm); out = {}
    for col in sorted({o['col'] for o in objs if 'poly' in o}):
        cs = [o for o in objs if o['col'] == col and 'poly' in o]; masks = [mask_of(o, H, W, ppm).astype(np.uint8) for o in cs]; cover = np.zeros((H, W), np.int32); res = collections.Counter(); seams = 0
        for m in masks: cover += m
        kinds = []; touches = []
        for k, o in enumerate(cs):
            touch = False; kinds.append([None, None])
            for e in (0, -1):
                mid = (o['a'][e] + o['b'][e]) / 2; w = float(np.hypot(*(o['a'][e] - o['b'][e]))); x, y = int(round(mid[0] * ppm)), int(round(mid[1] * ppm))
                if not (0 <= x < W and 0 <= y < H): continue
                x0, x1, y0, y1 = max(x - 3 * ppm, 0), min(x + 3 * ppm, W), max(y - 3 * ppm, 0), min(y + 3 * ppm, H); oth = (cover[y0:y1, x0:x1] - masks[k][y0:y1, x0:x1]) > 0
                inside = cv2.distanceTransform(oth.astype(np.uint8), cv2.DIST_L2, 3)[y - y0, x - x0] / ppm; away = cv2.distanceTransform((~oth).astype(np.uint8), cv2.DIST_L2, 3)[y - y0, x - x0] / ppm
                kind = 'pointed' if w < 0.4 else 'tucked' if inside >= TUCKED else 'butted' if away <= 0.5 else 'open'
                if kind == 'butted':                                    # a lapped joint has two ends: one tucked under the other column, one lying on top of it. The one on top is no butt joint
                    r = int(max(w, 1.0) * ppm) + 2; u0, u1, v0, v1 = max(x - r, 0), min(x + r, W), max(y - r, 0), min(y + r, H); mine = masks[k][v0:v1, u0:u1]; o2 = ((cover[v0:v1, u0:u1] - mine) > 0).astype(np.uint8)
                    both = np.minimum(cv2.distanceTransform(mine, cv2.DIST_L2, 3), cv2.distanceTransform(o2, cv2.DIST_L2, 3))
                    if both.max() / ppm >= TUCKED: kind = 'lapped'
                res[kind] += 1; touch |= kind in ('tucked', 'butted', 'lapped'); kinds[k][e] = kind
            seams += touch; touches.append(touch)
        mt = mates([(o['a'], o['b'], o['w'], kd) for o, kd in zip(cs, kinds)])      # a stroke that goes on under another is as long as its parts together
        stubs = sum(1 for k, o in enumerate(cs) if touches[k] and o['len'] + sum(cs[m]['len'] for m in mt.get(k, ())) < 2 * o['w'])
        n = len(cs); meet = res['tucked'] + res['butted'] + res['lapped']
        out[col] = dict(columns=n, ends=dict(res), butted_share=round(res['butted'] / meet, 2) if meet else 0.0, stubs=int(stubs), stub_share=round(stubs / n, 2), short_columns=sum(o['len'] < 2 * o['w'] for o in cs), columns_joined_to_another=seams)
    return out

def column_map(objs, Wmm, Hmm, picture, out, box, ppm=24):
    W, H = int(Wmm * ppm), int(Hmm * ppm); im = np.full((H, W, 3), 245, np.uint8); rng = np.random.RandomState(3)
    for o in objs:
        sp = [(p * ppm).round().astype(np.int32) for p in o['sp']]
        if o['kind'] == 'fill': cv2.fillPoly(im, sp, (205, 205, 205)); cv2.polylines(im, sp, True, (120, 120, 120), 2)
        elif 'poly' in o:
            q = (o['poly'] * ppm).round().astype(np.int32); cv2.fillPoly(im, [q], tuple(int(v) for v in rng.randint(40, 230, 3)), lineType=cv2.LINE_AA); cv2.polylines(im, [q], True, (0, 0, 0), 2, cv2.LINE_AA)
        else:
            for p in sp: cv2.polylines(im, [p], False, (0, 150, 0), 3, cv2.LINE_AA)
    p = cv2.imread(picture, cv2.IMREAD_UNCHANGED)
    if p.ndim == 3 and p.shape[2] == 4: al = p[:, :, 3:4] / 255.; p = (p[:, :, :3] * al + 235 * (1 - al)).astype(np.uint8)
    p = cv2.resize(p, (W, H), interpolation=cv2.INTER_CUBIC); x0, y0, x1, y1 = int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H)
    cv2.imwrite(out, np.hstack([p[y0:y1, x0:x1], np.full((y1 - y0, 14, 3), 255, np.uint8), im[y0:y1, x0:x1]]), [cv2.IMWRITE_JPEG_QUALITY, 86])

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('dir'); ap.add_argument('--map'); ap.add_argument('--picture'); ap.add_argument('--box', nargs=4, type=float, default=[0, 0, 1, 1]); a = ap.parse_args()
    objs, Wmm, Hmm = read(a.dir + '/design.svg')
    if a.map: column_map(objs, Wmm, Hmm, a.picture, a.map, a.box); print(a.map); sys.exit(0)
    mv = moves(objs, Wmm, Hmm); ends = satin_ends(objs, Wmm, Hmm); bad = []
    shown = [m for m in mv if m['on_other_colour_mm'] > LIMITS['move_on_other_colour_mm']]; cloth = [m for m in mv if m['on_cloth_mm'] > 0.5]
    print(f"moves sewn without a trim: {len(mv)} | on another colour, total {sum(m['on_other_colour_mm'] for m in mv):.1f} mm, more than {LIMITS['move_on_other_colour_mm']} mm each: {len(shown)} | over bare cloth (more than 0.5 mm): {len(cloth)}, {sum(m['on_cloth_mm'] for m in cloth):.1f} mm")
    if shown: bad.append(f'{len(shown)} untrimmed move(s) show on another colour')
    for col, e in ends.items():
        print(f"{col}: {e['columns']} satin columns | ends {e['ends']} | butted share {e['butted_share']} | stubs {e['stubs']} ({e['stub_share']}) | joined to another column: {e['columns_joined_to_another']}")
        if e['columns'] >= 10 and e['butted_share'] > LIMITS['butted_share']: bad.append(f"{col}: {e['ends'].get('butted', 0)} satin end(s) butt against another column with no overlap")
        if e['columns'] >= 10 and e['stub_share'] > LIMITS['stub_share']: bad.append(f"{col}: {e['stubs']} satin column(s) shorter than two widths")
    json.dump(dict(moves=mv, satin=ends, failed=bad), open(a.dir + '/result_check.json', 'w'), indent=1)
    for b in bad: print('FAIL', b)
    print(f'{len(bad)} failed check(s)'); sys.exit(1 if bad else 0)
