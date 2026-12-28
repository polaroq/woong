"""The picture in numbered pieces, for whoever judges it (the AI judge, or a person).

A judge says what the things in a picture are and how each is to be sewn. For that the places of the picture need names that both sides understand: numbers. They come from the engine's
own first reading, made before anybody has said anything about the picture (layers.take_apart without a plan), so the judge speaks about the very parts the engine will sew:

  colour    a patch of colour as the lines and the other colours leave it (1..n, always first)
  area      a flat place in the line colour (tatami: a shadow, a dark ground, the dark body of a thing)
  mark      a place in the line colour that is one satin by itself (a fold, a stripe, a shadow along a contour)
  shape     a shape in the line colour that stands alone; in a drawing of one colour every connected shape
  stroke    what stays with the line work but is a thing one can point at: an eye, a mouth, a slot, a dash, a fold (last, so that the numbers before it do not depend on them)
Contours have no number: they are sewn as they are drawn. A judge who wants to say something about one gives its place ("at"). What the program has read as lettering has no number on the maps either
(lettering is not built from pieces), nor have the openings of the letters: the ground shows there. Lettering is framed and listed.

table() numbers the pieces - the same picture at the same size always gives the same numbers -, write() makes pieces.json, the maps, and pieces.npz (the numbers per pixel, for plan_check.py). All
places in pieces.json are shares of the picture's width and height, as in the plan."""
import os, json, math, numpy as np, cv2
from scipy import ndimage as ndi
import geom, punch as P

PPM, R = P.PPM, P.R
KIND = dict(colour='a patch of colour', area='a flat place in the line colour: tatami, unless you say otherwise', mark='a place in the line colour that is a satin by itself: laid first, the contour beside it runs on over its edge',
            shape='a shape in the line colour that stands alone', stroke='an eye, a mouth, a slot, a dash, a fold in the line colour: it is sewn with the line work, a satin as wide as it is drawn (a run line where it is thinner than about 1 mm)')
READS = dict(area='fill', mark='satin', stroke='line work')
TINT = dict(area=(70, 170, 255), mark=(235, 195, 60), shape=(240, 130, 190), stroke=(110, 200, 110))      # BGR: orange, light blue, violet, green
_K3 = np.ones((3, 3), np.uint8)

def _free(line, pc, n0):
    """Shapes in the line colour that stand free and have no number yet: they touch no other line and go round nothing (a mouth, a dash). A contour goes round something: what it closes in is more than half
    as large as it is itself. -> their labels"""
    lab, _ = ndi.label(line | (pc > n0), _K3); out = np.zeros(pc.shape, np.int32); k = 0
    for j, sl in enumerate(ndi.find_objects(lab), 1):
        q = lab[sl] == j; a = int(q.sum()); r = q & (pc[sl] == 0)
        if a < R('blob_min_mm2') * PPM ** 2 or 2 * r.sum() <= a or 2 * (ndi.binary_fill_holes(q) & ~q).sum() > a: continue
        k += 1; out[sl][r] = k
    return out

def table(PI, one=None):
    """PI: the pieces and the line colour as they are read without a plan (punch.plan_parts, layers.take_apart). one: a drawing in one colour - its mask.
    -> pc (int32: the number of the piece on each of its pixels), kinds (of number 1, 2, ...)"""
    pc = PI['comp'].copy(); n0 = int(pc.max()); kinds = ['colour'] * n0; ro = PI.get('roles') or {}
    sets = [('shape', lambda: one, 0)] if one is not None else [('area', lambda: PI['area'] if PI.get('area') is not None else PI['solid'], len(ro.get('areas', ()))), ('mark', lambda: PI.get('part'), len(ro.get('marks', ()))), ('shape', lambda: PI['alone'], 0),
                                                                ('stroke', lambda: ro.get('stroke'), len(ro.get('strokes', ()))), ('stroke', lambda: _free(PI['line'], pc, n0) if ro else None, 0)]
    for name, m, told in sets:                                       # (told: one of them may have no pixel left: its number is not given to the next)
        m = m()
        if m is None or not (m.any() or told): continue
        lab = ndi.label(m, _K3)[0] if m.dtype == bool else m; pc[lab > 0] = lab[lab > 0] + len(kinds); kinds += [name] * max(int(lab.max()), told)
    return pc, kinds

def _broad(free, w0=None):
    """Where the line work that has no number is far broader than a line: a handle, a bar, the side of a thing, a foot, a corner. Where lines meet it is a little broader too: that is none.
    w0: the usual width of the drawn lines (mm), if it is known. -> that width, [dict(at (px), width_mm, length_mm)], the longest first, and which pixel lies in which of them (1, 2, ...)"""
    where = np.zeros(free.shape, np.int8)
    if not free.any(): return None, [], where
    w0 = w0 or geom.mid_width(free); core = cv2.morphologyEx(np.pad(free.astype(np.uint8), 1), cv2.MORPH_OPEN, geom.ell(max(1.7 * w0, 2.0)))[1:-1, 1:-1] > 0; lab, _ = ndi.label(core, _K3); out = []
    for j, sl in enumerate(ndi.find_objects(lab), 1):
        q = np.pad(lab[sl] == j, 1); d = ndi.distance_transform_edt(q); y, x = np.unravel_index(int(d.argmax()), d.shape); w = geom.mid_width(q); ln = float(q.sum()) / PPM ** 2 / max(w, 0.1)
        if 2 * d.max() / PPM >= 2.5 * w0 or ln >= 2.5 * w: out.append(dict(j=j, at=(x - 1 + sl[1].start, y - 1 + sl[0].start), r=float(d.max()), width_mm=round(w, 1), length_mm=round(ln, 1)))
    out = sorted(out, key=lambda e: -e['length_mm'] * e['width_mm'])[:26]
    for k, e in enumerate(out, 1): where[lab == e['j']] = k
    return round(w0, 1), out, where

def _openings(m):
    """How wide the strokes of lettering are, and the narrowest opening in a letter (mm): below 0.8-1 mm it closes up"""
    h = ndi.binary_fill_holes(m) & ~m; lab, k = ndi.label(h); v = np.atleast_1d(ndi.maximum(ndi.distance_transform_edt(np.pad(h, 1))[1:-1, 1:-1], lab, range(1, k + 1))) * 2 / PPM if k else []; v = [float(x) for x in v if x >= 0.2]
    return dict(stroke_mm=round(geom.mid_width(m), 1), **({'narrowest_opening_mm': round(min(v), 1)} if v else {}))

def _ruler(im, x0, y0, x1, y1):
    """The map with a scale round it: the shares of the picture's width and height, as `at` and `box` want them"""
    h, w = im.shape[:2]; m = 34; out = np.full((h + 2 * m, w + 2 * m, 3), 255, np.uint8); out[m:m + h, m:m + w] = im; F = cv2.FONT_HERSHEY_SIMPLEX
    for lo, hi, n, flat in ((x0, x1, w, True), (y0, y1, h, False)):
        step = next(v for v in (0.01, 0.02, 0.05, 0.1) if v / max(hi - lo, 1e-6) * n >= 26); k = math.ceil(lo / step - 1e-6)
        while k * step <= hi + 1e-6:
            p = m + int(round((k * step - lo) / (hi - lo) * n)); t = f'{k * step:.2f}'; big = step >= 0.05 or k % 5 == 0; ln = 9 if big else 4
            for a in (m, m + (h if flat else w)):
                s = -1 if a == m else 1; cv2.line(out, (p, a) if flat else (a, p), (p, a + s * ln) if flat else (a + s * ln, p), (0, 0, 0), 1)
                if big: cv2.putText(out, t[1:] if t[0] == '0' else t[:3], (p - 10, a - 13 if s < 0 else a + 22) if flat else (a - 32 if s < 0 else a + 11, p + 4), F, 0.38, (0, 0, 0), 1, cv2.LINE_AA)
            k += 1
    return out

def _pairs(a): return np.unique(np.concatenate([np.stack([a[:, :-1].ravel(), a[:, 1:].ravel()], 1), np.stack([a[:-1].ravel(), a[1:].ravel()], 1)]), axis=0)

def _labels(im, items, font=0.62, beside=True):
    """Numbers on a map: inside the piece where there is room, else beside it with a line to it (beside: or not at all). items: [(number, (x, y), how far from the edge of the piece)] in pixels of the map, most
    important first. -> the numbers that have a label"""
    H, W = im.shape[:2]; F = cv2.FONT_HERSHEY_SIMPLEX; boxes = []; pts = np.array([p for _, p, _ in items], float).reshape(-1, 2); hit = lambda b, c: not (b[2] < c[0] or b[0] > c[2] or b[3] < c[1] or b[1] > c[3])
    todo = []
    for i, (x, y), d in items:
        (tw, th), _ = cv2.getTextSize(str(i), F, font, 2); b = (int(x - tw / 2) - 3, int(y - th / 2) - 3, int(x + tw / 2) + 3, int(y + th / 2) + 4)
        if d >= 0.55 * math.hypot(tw, th) and not any(hit(b, c) for c in boxes): boxes.append(b); todo.append((i, (x, y), b, th, False))
        elif beside: todo.append((i, (x, y), None, th, True))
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

def write(out_dir, lbl, rgb, pc, kinds, ink, roles=None, lettering=(), frame=None, hexof=lambda c: '#%02x%02x%02x' % tuple(int(v) for v in c), tile=1700, edge=None, shades=(), taken_for=None, cloth=None):
    """pieces.json and its maps: map_colour_<row><column>.jpg (every patch of colour) and map_dark_<row><column>.jpg (what the line colour does), and of each the whole picture (_all). roles: take_apart's (what
    each dark place lies on, and why it was read so). lettering: [dict(text, sure, colour, m: mask)]. frame: (x, y, width, height), where the picture lies in the canvas. edge: the edge of a patch (patchedge.py).
    shades: [(a colour that went into another, that one)]. taken_for, cloth: what kind of picture the program takes it for, and what it takes for the cloth"""
    H, W = lbl.shape; fx, fy, fw, fh = frame or (0.0, 0.0, 1.0, 1.0); art = lbl >= 0; n0 = kinds.count('colour'); n = len(kinds); share = lambda x, y: [round((x / W - fx) / fw, 4), round((y / H - fy) / fh, 4)]
    mm2 = np.bincount(pc.ravel(), minlength=n + 1); drop = np.zeros(n + 1, bool); lets = np.zeros((H, W), bool); sls = ndi.find_objects(pc, n)
    for w in lettering: lets |= w['m']
    if lets.any(): drop = np.bincount(pc[lets], minlength=n + 1) > 0.5 * np.maximum(mm2, 1); drop[0] = False
    dark = art & (lbl == ink) if ink is not None else np.zeros((H, W), bool); ix = ndi.distance_transform_edt(pc == 0, return_distances=False, return_indices=True) if (pc > 0).any() else None; reg = np.where(pc > 0, pc, np.where(dark & ~lets, pc[ix[0], ix[1]], 0)) if ix is not None else pc
    box = lambda sl, d: (slice(max(sl[0].start - d, 0), min(sl[0].stop + d, H)), slice(max(sl[1].start - d, 0), min(sl[1].stop + d, W)))
    w0, broad, broad_at = _broad(dark & (pc == 0) & ~lets, ((roles or {}).get('usual') or 0) / PPM)
    # ---- what touches what
    direct = {(int(a), int(b)) for a, b in _pairs(np.where(pc > n0, 0, pc)) if a and b and a != b}; across = {(int(a), int(b)) for a, b in _pairs(np.where((reg > 0) & (reg <= n0), reg, 0)) if a and b and a != b}; near = [{} for _ in range(n + 1)]
    for a, b in across: near[a].setdefault(b, 'line'); near[b].setdefault(a, 'line')
    for a, b in direct: near[a][b] = near[b][a] = 'directly'
    beside = {}; opening = np.zeros(n + 1, bool)
    for i, sl in enumerate(sls, 1):
        if sl is None or drop[i]: continue
        bx = box(sl, 3); q = pc[bx] == i; g = (cv2.dilate(q.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & ~q; opening[i] = i <= n0 and lets.any() and lets[bx][g].mean() >= 0.9
        if i <= n0: continue
        c = np.bincount(pc[bx][g], minlength=n + 1) / max(int(g.sum()), 1); beside[i] = {**{str(j): round(float(c[j]), 2) for j in np.argsort(-c) if j and c[j] >= 0.05}, **{k_: round(float((g & m).sum() / g.sum()), 2) for k_, m in (('contour', dark[bx] & (pc[bx] == 0)), ('cloth', ~art[bx])) if (g & m).sum() >= 0.05 * g.sum()}}
        for j in np.unique(pc[bx][g]): j = int(j); (near[i].setdefault(j, 'directly'), near[j].setdefault(i, 'directly')) if j and j != i else None
    outer = set(np.unique(reg[cv2.dilate((~art).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0]).tolist()) - {0}; given = {}; lies = {}
    if roles:
        for kind, what in (('area', 'areas'), ('mark', 'marks'), ('stroke', 'strokes')):
            for i, r in zip([i for i, k_ in enumerate(kinds, 1) if k_ == kind], roles.get(what, ())): given[i] = r.get('why') or r.get('kind'); lies[i] = r.get('lies') or []
    # ---- every piece as a whole: with the lines that are drawn on it and the small things that lie on it. How wide is it, and what does it close in?
    whole = {}; holds = {}; close = geom.ell(2.5)
    for i, sl in enumerate(sls, 1):
        if sl is None: continue
        bx = box(sl, 3); q = pc[bx] == i; c = q | (cv2.morphologyEx(np.pad(q.astype(np.uint8), 30), cv2.MORPH_CLOSE, close)[30:-30, 30:-30] > 0) & dark[bx] & (reg[bx] == i) | np.isin(pc[bx], lies.get(i, [])); full = ndi.binary_fill_holes(c); hl, k = ndi.label(full & ~c)
        if k: small = np.bincount(hl.ravel(), minlength=k + 1) <= 0.5 * q.sum(); small[0] = False; small[np.unique(hl[~art[bx]])] = False; c = c | small[hl]
        whole[i] = c; cnt = np.bincount(pc[bx][full], minlength=n + 1); holds[i] = (int(full.sum()), [int(j) for j in np.flatnonzero((cnt >= 0.95 * mm2) & (mm2 > 0)) if j and j != i])
    inside = {}
    for i, (a, v) in sorted(holds.items(), key=lambda t: -t[1][0]):
        for j in v: inside[j] = i                                   # (the smallest that closes it in comes last)
    out = []; at = {}
    for i, sl in enumerate(sls, 1):
        if sl is None: continue
        q = pc[sl] == i; d = ndi.distance_transform_edt(np.pad(q, 1))[1:-1, 1:-1]; y, x = np.unravel_index(int(d.argmax()), d.shape); y0, x0 = sl[0].start, sl[1].start; at[i] = (x + x0, y + y0, float(d.max()))
        e = dict(id=i, kind=kinds[i - 1], colour=hexof(rgb[int(np.bincount(lbl[sl][q].clip(0)).argmax())]), area_mm2=round(int(q.sum()) / PPM ** 2, 1), at=share(x + x0, y + y0)); out.append(e)
        if drop[i]: e['lettering'] = True; continue
        if opening[i]: e['opening_in_a_letter'] = True; continue
        c = whole[i]; ys, xs = np.nonzero(c); ra, rb = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32))[1]; usual = geom.mid_width(c); long = float(c.sum()) / PPM ** 2 / max(usual, 0.1)
        e.update(size_mm=[round((max(ra, rb) + 1) / PPM, 1), round((min(ra, rb) + 1) / PPM, 1)], widest_mm=round(2 * float(ndi.distance_transform_edt(np.pad(c, 1)).max()) / PPM, 1), usual_width_mm=round(usual, 1), **({'length_mm': round(long, 1)} if long >= 3 * usual else {}), box=[*share(x0, y0), *share(sl[1].stop, sl[0].stop)])
        if i in inside: e['inside'] = inside[i]
        v = [j for j in sorted(holds[i][1]) if inside[j] == i and not drop[j] and not opening[j]]
        if v: e['closes_in'] = v
        if i <= n0: e.update(touches_directly=sorted(j for j, v in near[i].items() if v == 'directly'), touches_across_a_line=sorted(j for j, v in near[i].items() if v == 'line'))
        else: e['beside_it'] = beside[i]
        if i in outer: e['at_the_outer_edge'] = True
        if i in given: e['program_reads_it_as'] = READS[kinds[i - 1]]; e['because'] = given[i]
        elif kinds[i - 1] == 'stroke': e['program_reads_it_as'] = READS['stroke']; e['because'] = 'it stands free: line work'
    # ---- the maps
    for f in os.listdir(out_dir):
        if (f.startswith('map_colour_') or f.startswith('map_dark_') or f.startswith('pieces_')) and f.endswith('.jpg'): os.remove(os.path.join(out_dir, f))
    X0, Y0, X1, Y1 = max(int(round(fx * W)), 0), max(int(round(fy * H)), 0), min(int(round((fx + fw) * W)), W), min(int(round((fy + fh) * H)), H); S = 3 if max(Y1 - Y0, X1 - X0) <= 1250 else 2; maps = {}; pal = np.array([(255, 255, 255)] + [tuple(int(v) for v in c)[::-1] for c in rgb], float); own = pal[lbl + 1]
    hide = drop | opening | (mm2 < R('speck_max_mm2') * PPM ** 2); hide[0] = True; kind_of = np.array([''] + list(kinds)); shown = {w: ~hide & ((kind_of == 'colour') == (w == 'colour')) for w in ('colour', 'dark')}
    def picture(which):
        im = 0.5 * own + 0.5 * 255 if which == 'colour' else 0.18 * own + 0.82 * 255
        if which == 'dark': im[:] = im.mean(2, keepdims=True)         # (only what the line colour does has a colour here)
        im[dark & ~lets] = (178, 178, 178) if which == 'colour' else (150, 150, 150)
        im[~art] = np.where(((np.arange(H)[:, None] // 12 + np.arange(W)[None, :] // 12) % 2)[..., None] > 0, (244, 238, 230), (226, 214, 200))[~art]      # (the cloth in checks: on a white one nobody can tell what is painted white from what is not there)
        if which == 'dark':
            for i in np.flatnonzero(shown['dark']): im[pc == i] = TINT[kinds[i - 1]]
        big = cv2.resize(im.astype(np.uint8), None, fx=S, fy=S, interpolation=cv2.INTER_NEAREST); v = cv2.resize(np.where(shown[which][pc], pc, 0).astype(np.float32), None, fx=S, fy=S, interpolation=cv2.INTER_NEAREST); big[cv2.morphologyEx(v, cv2.MORPH_GRADIENT, _K3) > 0] = (200, 0, 200)
        for w in lettering:
            ys, xs = np.nonzero(w['m'])
            if len(ys): cv2.rectangle(big, (int(xs.min() - 4) * S, int(ys.min() - 4) * S), (int(xs.max() + 5) * S, int(ys.max() + 5) * S), (0, 140, 0), 2)
        return big
    by = {e['id']: e for e in out}
    for which in ('colour', 'dark'):
        ids = [i for i in np.flatnonzero(shown[which]) if i in at]; maps[which] = []
        signs = [(chr(97 + k), ((e['at'][0] + 0.5) * S, (e['at'][1] + 0.5) * S), e['r'] * S) for k, e in enumerate(broad)] if which == 'dark' else []      # (broad places of the line work: letters instead of numbers)
        if not ids and not signs and (which == 'dark' or shown['dark'].any() or not lettering): continue      # (nothing but lettering: one picture, with what was read as such in its frames)
        big = picture(which); got = set(); ids.sort(key=lambda i: -mm2[i])
        f = min(1.0, tile / (S * max(Y1 - Y0, X1 - X0))); im = cv2.resize(big[Y0 * S:Y1 * S, X0 * S:X1 * S], None, fx=f, fy=f, interpolation=cv2.INTER_AREA); _labels(im, [(k, ((x - X0 * S) * f, (y - Y0 * S) * f), d * f) for k, (x, y), d in signs] + [(i, ((at[i][0] + 0.5 - X0) * S * f, (at[i][1] + 0.5 - Y0) * S * f), at[i][2] * S * f) for i in ids], 0.55, False); im = _ruler(im, *share(X0, Y0), *share(X1, Y1))
        name = f'map_{which}_all.jpg'; cv2.imwrite(os.path.join(out_dir, name), im, [cv2.IMWRITE_JPEG_QUALITY, 90]); maps[which].append(dict(file=name, shows=[*share(X0, Y0), *share(X1, Y1)], what='the whole picture; only the larger pieces have their number here' if ids else 'the whole picture: all of it was read as lettering, nothing has a number'))
        if not ids and not signs: continue
        ny, nx = max(1, math.ceil((Y1 - Y0) * S / tile)), max(1, math.ceil((X1 - X0) * S / tile)); hh, ww = (Y1 - Y0) / ny, (X1 - X0) / nx
        for r in range(ny):
            for c in range(nx):
                a, b, l, t = int(max(X0 + c * ww - 30, X0)), int(min(X0 + (c + 1) * ww + 30, X1)), int(max(Y0 + r * hh - 30, Y0)), int(min(Y0 + (r + 1) * hh + 30, Y1)); v = pc[l:t, a:b]; items = []
                for i, sl in enumerate(ndi.find_objects(v, n), 1):   # a number for every piece that can be seen here, on the part of it that can be seen
                    if sl is None or not shown[which][i]: continue
                    m = v[sl] == i
                    if m.sum() < min(R('blob_min_mm2') * PPM ** 2, 0.5 * mm2[i]): continue
                    d = ndi.distance_transform_edt(np.pad(m, 1))[1:-1, 1:-1]; y, x = np.unravel_index(int(d.argmax()), d.shape); items.append((i, ((x + sl[1].start + 0.5) * S, (y + sl[0].start + 0.5) * S), float(d.max()) * S))
                here = [(k, (x - a * S, y - l * S), d) for k, (x, y), d in signs if a * S <= x < b * S and l * S <= y < t * S]
                if not items and not here: continue
                im = big[l * S:t * S, a * S:b * S].copy(); got |= _labels(im, here + sorted(items, key=lambda t_: -mm2[t_[0]])); im = _ruler(im, *share(a, l), *share(b, t)); name = f'map_{which}_{r + 1}{c + 1}.jpg'; cv2.imwrite(os.path.join(out_dir, name), im, [cv2.IMWRITE_JPEG_QUALITY, 90]); maps[which].append(dict(file=name, shows=[*share(a, l), *share(b, t)]))
        for i in ids:
            if i not in got: by[i]['numbered_on_the_map'] = False
    words = [dict(text=w['text'], sure=w['sure'], colour=hexof(w['colour']), box=[*share(np.nonzero(w['m'])[1].min(), np.nonzero(w['m'])[0].min()), *share(np.nonzero(w['m'])[1].max() + 1, np.nonzero(w['m'])[0].max() + 1)], **{k: w[k] for k in ('shadow', 'height_mm', 'too_small') if w.get(k)}, **_openings(w['m'])) for w in lettering if w['m'].any()]
    ys, xs = np.nonzero(art | edge['zone'] if edge else art); fin = [round(float(np.ptp(v) + 1) / PPM, 1) for v in (xs, ys)] if len(ys) else [0.0, 0.0]
    patch = dict(read_as='patch', border_colour=hexof(rgb[edge['col']]), border_mm=round(max(R('patch_edge_mm'), edge['ring']), 1), border_is_drawn=bool(edge['ring']), why=edge['why'], note='The satin border lies round the drawing; the ground is carried on under it, so on the maps it is a little larger than in the picture.') if edge else dict(read_as='none')
    json.dump(dict(about='The pieces of the picture and their numbers (map_colour_*.jpg: patches of colour, map_dark_*.jpg: places in the line colour). Checks are the cloth: nothing is drawn there; what is painted white is plain white. Places (at, box, shows) are shares of the picture\'s width and height. All millimetres are those of the finished work, whose size is finished_mm '
                   '(the border of a patch included). widest_mm (the largest circle in it), usual_width_mm (how wide it is where most of it lies) and size_mm (long and short side) are those of the piece as a whole: with the lines drawn on it and the small things lying on it closed up. inside: the piece that '
                   'closes this one in; closes_in: the other way round (what is closed in lies on it, or in an opening of it). beside_it: what a place in the line colour touches, as shares of its outline. Ordinary contours have no number. broad_places_in_the_line_work (letters on the dark map): places without a number where the line work is far broader than a line: a handle, a bar, the side of a thing, a foot? Point at them with `at`.',
                   finished_mm=fin, **({'read_as': taken_for} if taken_for else {}), **({'cloth': cloth} if cloth else {}), line_colour=hexof(rgb[ink]) if ink is not None else None, **({'line_width_mm': w0} if w0 else {}), patch=patch, colours=[dict(colour=hexof(rgb[c]), area_mm2=round(float((lbl == c).sum()) / PPM ** 2, 1)) for c in sorted(set(np.unique(lbl[art]).tolist()), key=lambda c: -int((lbl == c).sum()))],
                   **({'shades_read_as_one_colour': [list(v) for v in shades]} if shades else {}), kinds={k: v for k, v in KIND.items() if k in kinds}, maps=maps, **({} if maps['dark'] else {'no_dark_map': 'the program found no line colour in this picture' if ink is None else 'nothing in the line colour has a number: all of it is ' + ('lettering' if lets.any() and not (dark & ~lets).any() else 'contours')}),
                   **({'broad_places_in_the_line_work': [dict(sign=chr(97 + k), at=share(*e['at']), width_mm=e['width_mm'], length_mm=e['length_mm']) for k, e in enumerate(broad)]} if broad else {}), read_as_lettering=words, pieces=out), open(os.path.join(out_dir, 'pieces.json'), 'w'), indent=1, ensure_ascii=False)
    np.savez_compressed(os.path.join(out_dir, 'pieces.npz'), pc=pc.astype(np.int16), lbl=lbl.astype(np.int16), lets=lets, broad=broad_at, frame=np.array([fx, fy, fw, fh]), ink=-1 if ink is None else ink)
    return out
