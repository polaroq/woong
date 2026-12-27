"""The picture in numbered pieces, for whoever judges it (the AI judge, or a person).

A judge says what the things in a picture are and how each is to be sewn. For that the places of the picture need names that both sides understand: numbers. They come from the engine's
own first reading, made before anybody has said anything about the picture (layers.take_apart without a plan), so the judge speaks about the very parts the engine will sew:

  colour    a patch of colour as the lines and the other colours leave it (1..n, always first)
  area      a flat place in the line colour (tatami: a shadow, a dark ground, the dark body of a thing)
  mark      a place in the line colour that is one satin by itself (a fold, a stripe, a shadow along a contour)
  shape     a shape in the line colour that stands alone; in a drawing of one colour every connected shape
Contours, and the thin marks that hang on them, have no number: they are sewn as they are drawn. A judge who wants to say something about one gives its place ("at"). What the program has read
as lettering has no number either (lettering is not built from pieces); it is framed and listed.

table() numbers the pieces - the same picture at the same size always gives the same numbers -, write() makes pieces.json and the maps. All places in pieces.json are shares of the picture's
width and height, as in the plan."""
import os, json, math, numpy as np, cv2
from scipy import ndimage as ndi

PPM = 10
KIND = dict(colour='a patch of colour', area='a flat place in the line colour (tatami)', mark='a place in the line colour that is a satin by itself', shape='a shape in the line colour that stands alone')
TINT = dict(area=(70, 170, 255), mark=(235, 195, 60), shape=(240, 130, 190))      # BGR: orange, light blue, violet
_K3 = np.ones((3, 3), np.uint8)

def table(PI, one=None):
    """PI: the pieces and the line colour as they are read without a plan (punch.plan_parts, layers.take_apart). one: a drawing in one colour - its mask.
    -> pc (int32: the number of the piece on each of its pixels), kinds (of number 1, 2, ...)"""
    pc = PI['comp'].copy(); kinds = ['colour'] * int(pc.max()); sets = [('shape', one if one is not None else PI['alone'])]
    if one is None: sets = [('area', PI['area'] if PI.get('area') is not None else PI['solid']), ('mark', PI.get('part'))] + sets
    ro = PI.get('roles') or {}; told = dict(area=len(ro.get('areas', ())), mark=len(ro.get('marks', ())))      # (one of them may have no pixel left: its number is not given to the next)
    for name, m in sets:
        if m is None or not (m.any() or told.get(name)): continue
        lab = ndi.label(m, _K3)[0] if m.dtype == bool else m; pc[lab > 0] = lab[lab > 0] + len(kinds); kinds += [name] * max(int(lab.max()), told.get(name, 0))
    return pc, kinds

def _pairs(a): return np.unique(np.concatenate([np.stack([a[:, :-1].ravel(), a[:, 1:].ravel()], 1), np.stack([a[:-1].ravel(), a[1:].ravel()], 1)]), axis=0)

def _labels(im, items, font=0.62):
    """Numbers on a map: inside the piece where there is room, else beside it with a line to it. items: [(number, (x, y), how far from the edge of the piece)] in pixels of the map, most important first"""
    H, W = im.shape[:2]; F = cv2.FONT_HERSHEY_SIMPLEX; boxes = []; pts = np.array([p for _, p, _ in items], float).reshape(-1, 2); hit = lambda b, c: not (b[2] < c[0] or b[0] > c[2] or b[3] < c[1] or b[1] > c[3])
    todo = []
    for i, (x, y), d in items:
        (tw, th), _ = cv2.getTextSize(str(i), F, font, 2); b = (int(x - tw / 2) - 3, int(y - th / 2) - 3, int(x + tw / 2) + 3, int(y + th / 2) + 4)
        if d >= 0.55 * math.hypot(tw, th) and not any(hit(b, c) for c in boxes): boxes.append(b); todo.append((i, (x, y), b, th, False))
        else: todo.append((i, (x, y), None, th, True))
    for k, (i, (x, y), b, th, out) in enumerate(todo):
        if b is None:
            (tw, th), _ = cv2.getTextSize(str(i), F, font, 2); best = None
            for r in range(16, 150, 7):
                for a in np.arange(0, 2 * math.pi, math.pi / 10):
                    cx, cy = x + (r + tw / 2) * math.cos(a), y + (r + th / 2) * math.sin(a); c = (int(cx - tw / 2) - 3, int(cy - th / 2) - 3, int(cx + tw / 2) + 3, int(cy + th / 2) + 4)
                    if c[0] < 0 or c[1] < 0 or c[2] >= W or c[3] >= H or any(hit(c, o) for o in boxes): continue
                    on = ((pts[:, 0] > c[0] - 4) & (pts[:, 0] < c[2] + 4) & (pts[:, 1] > c[1] - 4) & (pts[:, 1] < c[3] + 4)).sum(); v = r + 40 * on
                    if best is None or v < best[0]: best = (v, c)
                if best is not None and best[0] <= r: break
            if best is None: todo[k] = None; continue
            b = best[1]; boxes.append(b); todo[k] = (i, (x, y), b, th, True)
    for t in todo:
        if t and t[4]: (x, y), b = t[1], t[2]; q = (int(min(max(x, b[0]), b[2])), int(min(max(y, b[1]), b[3]))); cv2.line(im, (int(x), int(y)), q, (0, 0, 200), 1, cv2.LINE_AA); cv2.circle(im, (int(x), int(y)), 3, (0, 0, 200), -1, cv2.LINE_AA)
    for t in todo:
        if t: i, _, b, th, _ = t; cv2.rectangle(im, b[:2], b[2:], (255, 255, 255), -1); cv2.rectangle(im, b[:2], b[2:], (120, 120, 120), 1); cv2.putText(im, str(i), (b[0] + 3, b[3] - 4), F, font, (0, 0, 0), 2, cv2.LINE_AA)
    return {t[0] for t in todo if t}

def write(out_dir, lbl, rgb, pc, kinds, ink, roles=None, lettering=(), frame=None, hexof=lambda c: '#%02x%02x%02x' % tuple(int(v) for v in c), tile=1500):
    """pieces.json and its maps: map_colour_<row><column>.jpg (every patch of colour) and map_dark_<row><column>.jpg (what the line colour does). roles: take_apart's (what each dark place lies on, and why it was read
    so). lettering: [dict(text, sure, colour, m: mask)]. frame: (x, y, width, height), the part of the canvas that the picture fills"""
    H, W = lbl.shape; fx, fy, fw, fh = frame or (0.0, 0.0, 1.0, 1.0); art = lbl >= 0; n0 = kinds.count('colour'); n = len(kinds); share = lambda x, y: [round((x / W - fx) / fw, 4), round((y / H - fy) / fh, 4)]
    drop = np.zeros(n + 1, bool); lets = np.zeros((H, W), bool)
    for w in lettering: lets |= w['m']
    if lets.any(): a = np.bincount(pc.ravel(), minlength=n + 1); drop = np.bincount(pc[lets], minlength=n + 1) > 0.5 * np.maximum(a, 1); drop[0] = False
    dark = art & (lbl == ink) if ink is not None else np.zeros((H, W), bool); ix = ndi.distance_transform_edt(pc == 0, return_distances=False, return_indices=True) if (pc > 0).any() else None; reg = np.where(pc > 0, pc, np.where(dark & ~lets, pc[ix[0], ix[1]], 0)) if ix is not None else pc
    direct = {(int(a), int(b)) for a, b in _pairs(np.where(pc > n0, 0, pc)) if a and b and a != b}; across = {(int(a), int(b)) for a, b in _pairs(np.where((reg > 0) & (reg <= n0), reg, 0)) if a and b and a != b}; near = [{} for _ in range(n + 1)]
    for a, b in across: near[a].setdefault(b, 'line'); near[b].setdefault(a, 'line')
    for a, b in direct: near[a][b] = near[b][a] = 'directly'
    for i, sl in enumerate(ndi.find_objects(pc), 1):                 # what a dark place touches
        if sl is None or i <= n0: continue
        bx = (slice(max(sl[0].start - 3, 0), sl[0].stop + 3), slice(max(sl[1].start - 3, 0), sl[1].stop + 3)); q = pc[bx] == i; g = (cv2.dilate(q.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & ~q
        for j in np.unique(pc[bx][g]): j = int(j); (near[i].setdefault(j, 'directly'), near[j].setdefault(i, 'directly')) if j and j != i else None
    cloth = ~art; edge = set(np.unique(reg[cv2.dilate(cloth.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0]).tolist()) - {0}
    given = {}
    if roles:
        lab = roles['lab']; k = n0
        for kind in ('areas', 'marks'):
            for r in roles[kind]: k += 1; given[k] = dict(on=[int(i) for i in np.flatnonzero(np.isin(lab, [l for l in r['on'] if l > 1])) if i], why=r.get('why') or r['kind'])
    out = []; at = {}
    for i, sl in enumerate(ndi.find_objects(pc), 1):
        if sl is None: continue
        q = np.pad(pc[sl] == i, 1); d = ndi.distance_transform_edt(q)[1:-1, 1:-1]; q = q[1:-1, 1:-1]; y, x = np.unravel_index(int(d.argmax()), d.shape); a = int(q.sum()); ys, xs = np.nonzero(q); (_, (ra, rb), _) = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32)); y0, x0 = sl[0].start, sl[1].start
        at[i] = (x + x0, y + y0, float(d.max())); e = dict(id=i, kind=kinds[i - 1], colour=hexof(rgb[int(np.bincount(lbl[sl][q].clip(0)).argmax())]), area_mm2=round(a / PPM ** 2, 1), widest_mm=round(2 * float(d.max()) / PPM, 1), mean_width_mm=round(4 * float(d[q].mean()) / PPM, 1), length_to_width=round((max(ra, rb) + 1) / (min(ra, rb) + 1), 1),
                 at=share(x + x0, y + y0), box=[*share(x0, y0), *share(sl[1].stop, sl[0].stop)], touches_directly=sorted(j for j, v in near[i].items() if v == 'directly'), touches_across_a_line=sorted(j for j, v in near[i].items() if v == 'line'), at_the_cloth=i in edge)
        if drop[i]: e['lettering'] = True
        g = given.get(i)
        if g: e['lies_on'] = g['on']; e['program_reads_it_as'] = {'area': 'fill', 'mark': 'satin'}[kinds[i - 1]]; e['because'] = g['why']
        out.append(e)
    # ---- the maps
    for f in os.listdir(out_dir):
        if (f.startswith('map_colour_') or f.startswith('map_dark_') or f.startswith('pieces_')) and f.endswith('.jpg'): os.remove(os.path.join(out_dir, f))
    S = 3 if max(H * fh, W * fw) <= 1250 else 2; maps = {}; pal = np.array([(255, 255, 255)] + [tuple(int(v) for v in c)[::-1] for c in rgb], float); own = pal[lbl + 1]; line = dark & (pc == 0) & ~lets; X0, Y0, X1, Y1 = int(round(fx * W)), int(round(fy * H)), int(round((fx + fw) * W)), int(round((fy + fh) * H))
    def picture(which):
        im = 0.5 * own + 0.5 * 255 if which == 'colour' else 0.18 * own + 0.82 * 255
        im[dark & ~lets] = (178, 178, 178) if which == 'colour' else (150, 150, 150)
        if which == 'dark':
            for i in range(n0 + 1, n + 1): im[pc == i] = TINT[kinds[i - 1]]
        big = cv2.resize(im.astype(np.uint8), None, fx=S, fy=S, interpolation=cv2.INTER_NEAREST); v = np.where(pc <= n0, pc, 0) if which == 'colour' else np.where(pc > n0, pc, 0); v = cv2.resize(v.astype(np.float32), None, fx=S, fy=S, interpolation=cv2.INTER_NEAREST); big[cv2.morphologyEx(v, cv2.MORPH_GRADIENT, _K3) > 0] = (200, 0, 200)
        for w in lettering:
            ys, xs = np.nonzero(w['m'])
            if len(ys): cv2.rectangle(big, (int(xs.min() - 4) * S, int(ys.min() - 4) * S), (int(xs.max() + 5) * S, int(ys.max() + 5) * S), (0, 140, 0), 2)
        return big
    by = {e['id']: e for e in out}
    for which in ('colour', 'dark'):
        ids = [i for i in at if (i <= n0) == (which == 'colour') and not drop[i]]
        if not ids: continue
        big = picture(which); items = [(i, ((at[i][0] + 0.5) * S, (at[i][1] + 0.5) * S), at[i][2] * S) for i in sorted(ids, key=lambda i: -by[i]['area_mm2'])]; got = _labels(big, items)
        for i in ids: by[i]['numbered_on_the_map'] = i in got
        x0, y0, x1, y1 = X0 * S, Y0 * S, X1 * S, Y1 * S; ny, nx = max(1, math.ceil((y1 - y0) / tile)), max(1, math.ceil((x1 - x0) / tile)); hh, ww = (y1 - y0) / ny, (x1 - x0) / nx; maps[which] = []
        for r in range(ny):
            for c in range(nx):
                a, b, l, t = int(max(x0 + c * ww - 60, x0)), int(min(x0 + (c + 1) * ww + 60, x1)), int(max(y0 + r * hh - 60, y0)), int(min(y0 + (r + 1) * hh + 60, y1))
                if not ((pc[l // S:t // S, a // S:b // S] > 0) & (dark[l // S:t // S, a // S:b // S] == (which == 'dark'))).any(): continue
                name = f'map_{which}_{r + 1}{c + 1}.jpg'; cv2.imwrite(os.path.join(out_dir, name), big[l:t, a:b], [cv2.IMWRITE_JPEG_QUALITY, 90]); maps[which].append(dict(file=name, shows=[*share(a / S, l / S), *share(b / S, t / S)]))
    words = [dict(text=w['text'], sure=w['sure'], colour=hexof(w['colour']), box=[*share(np.nonzero(w['m'])[1].min(), np.nonzero(w['m'])[0].min()), *share(np.nonzero(w['m'])[1].max() + 1, np.nonzero(w['m'])[0].max() + 1)], **({'shadow': w['shadow']} if w.get('shadow') else {})) for w in lettering if w['m'].any()]
    json.dump(dict(about='The pieces of the picture and their numbers (see map_colour_*.jpg and map_dark_*.jpg). Places (at, box, shows) are shares of the picture\'s width and height. Widths in mm at the finished size. Contours have no number.',
                   size_mm=[round((X1 - X0) / PPM, 1), round((Y1 - Y0) / PPM, 1)], line_colour=hexof(rgb[ink]) if ink is not None else None, colours=[dict(colour=hexof(rgb[c]), area_mm2=round(float((lbl == c).sum()) / PPM ** 2, 1)) for c in sorted(set(np.unique(lbl[art]).tolist()), key=lambda c: -int((lbl == c).sum()))],
                   kinds={k: v for k, v in KIND.items() if k in kinds}, maps=maps, read_as_lettering=words, pieces=out), open(os.path.join(out_dir, 'pieces.json'), 'w'), indent=1, ensure_ascii=False)
    return out
