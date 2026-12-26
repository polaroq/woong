"""Checks on the sewn result (design.svg of one punch.py output folder), not on the plan: what the eye sees.
  python result_check.py <punch_out_dir> [--map out.jpg --picture picture.png [--box x0 y0 x1 y1]]
1. moves: every move between two objects of one colour stop that is sewn without a trim (0.5-3 mm, no trim_after) - how much
   of it lies on bare cloth or on stitching of another colour that nothing sewn later covers (Q7, J34, J36)
2. satin ends: how the ends of satin columns of one colour meet - tucked under another column (J18, J21), butted against
   one with no overlap, open; and stubs: columns shorter than two widths that meet another column (a scrap of a line).
   A short column that stands by itself is a dot, not a stub; all short columns are counted as short_columns.
3. seams: per colour, how many columns touch another column of that colour (a join the eye can find)
--map draws every satin column as its own patch next to the picture (fills grey, runs green).
Exit code 1 if a limit in LIMITS is passed."""
import argparse, collections, json, re, sys
import numpy as np, cv2

LIMITS = dict(move_on_other_colour_mm=1.0,      # Q7: one untrimmed move may show at most this much on another colour
              butted_share=0.10,                # J21: ends that meet another column overlap it; at most this share may merely butt
              stub_share=0.05)                  # columns shorter than two widths that meet another column

def subpaths(d):
    out = []
    for part in re.split(r'M', d)[1:]:
        pts = np.array([[float(a), float(b)] for a, b in re.findall(r'(-?[\d.]+),(-?[\d.]+)', part)])
        if len(pts): out.append(pts)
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
            if np.hypot(*(a[0] - b[0])) > np.hypot(*(a[0] - b[-1])): b = b[::-1]
            o['a'], o['b'] = a, b; o['poly'] = np.vstack([a, b[::-1]]); o['len'] = (arc(a) + arc(b)) / 2; o['w'] = abs(cv2.contourArea(o['poly'].astype(np.float32))) / max(o['len'], 1e-6)
    return objs, Wmm, Hmm

def mask_of(o, H, W, ppm):
    m = np.zeros((H, W), np.uint8); sp = [(p * ppm).round().astype(np.int32) for p in o['sp']]
    if o['kind'] == 'fill': cv2.fillPoly(m, sp, 1)
    elif 'poly' in o: cv2.fillPoly(m, [(o['poly'] * ppm).round().astype(np.int32)], 1)
    else:
        for p in sp: cv2.polylines(m, [p], False, 1, max(2, int(0.4 * ppm)))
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
        stubs = 0
        for k, o in enumerate(cs):
            touch = False
            for e in (0, -1):
                mid = (o['a'][e] + o['b'][e]) / 2; w = float(np.hypot(*(o['a'][e] - o['b'][e]))); x, y = int(round(mid[0] * ppm)), int(round(mid[1] * ppm))
                if not (0 <= x < W and 0 <= y < H): continue
                x0, x1, y0, y1 = max(x - 3 * ppm, 0), min(x + 3 * ppm, W), max(y - 3 * ppm, 0), min(y + 3 * ppm, H); oth = (cover[y0:y1, x0:x1] - masks[k][y0:y1, x0:x1]) > 0
                inside = cv2.distanceTransform(oth.astype(np.uint8), cv2.DIST_L2, 3)[y - y0, x - x0] / ppm; away = cv2.distanceTransform((~oth).astype(np.uint8), cv2.DIST_L2, 3)[y - y0, x - x0] / ppm
                kind = 'pointed' if w < 0.4 else 'tucked' if inside >= 0.3 else 'butted' if away <= 0.5 else 'open'; res[kind] += 1; touch |= kind in ('tucked', 'butted')
            seams += touch; stubs += touch and o['len'] < 2 * o['w']
        n = len(cs); meet = res['tucked'] + res['butted']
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
