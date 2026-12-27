"""Turn any flat-colour picture into clean, stacked vector layers (SVG).

usage: python vectorize.py <image> <out_dir> [--mm 100] [--colors 10]

Steps (none of them know what the picture shows):
  1. scale to 10 px per mm of the finished size, find the background
  2. reduce to a few flat colours and remove anti-alias fringes and specks
  3. order the colours bottom to top (broad areas first, thin line colours last) — a placeholder rule;
     this is the step the judgment layer is meant to replace
  4. trace every colour as smooth curves; each layer tucks 0.3 mm under the layers above it
Writes <out_dir>/layers.svg, labels.png, report.json."""
import argparse, json, os, time
import numpy as np, cv2, potrace
from scipy import ndimage as ndi

PPM = 10                    # px per mm
TUCK_MM, SPECK_MM2, MERGE_DE = 0.3, 0.6, 12.0
MIN_AREA_MM2 = 1.0          # a colour covering less than this cannot be sewn as its own layer
ACCENT_DE, MIX_PENALTY = 22.0, 4.0
RULES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rules.json')))
def R(k): return RULES[k]['value']

def load(path, mm):
    """-> picture at 10 px/mm, art mask, how many source pixels one millimetre had, and (pictures without transparency only)
    the art mask with enclosed background-coloured areas taken out"""
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if im.ndim == 2: im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    s = mm * PPM / max(im.shape[:2])
    im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    bgr = im[:, :, :3]
    if im.shape[2] == 4 and (im[:, :, 3] < 128).mean() > 0.02: return bgr, im[:, :, 3] >= 128, PPM / s, None
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32)
    border = np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]); ref = np.median(border, 0)
    near = np.linalg.norm(lab - ref, axis=2) < 14
    cc, _ = ndi.label(near); edge = np.unique(np.concatenate([cc[0], cc[-1], cc[:, 0], cc[:, -1]]))
    return bgr, ~np.isin(cc, edge[edge > 0]), PPM / s, (~near, ref)  # background = border-connected border colour;
                                                                   # last value = (art without any background-coloured pixel, paper colour)

def flat_mask(lab, fg, src_ppm):
    """Pixels whose surroundings are one colour. Edges are blends of two colours and must not vote for the palette;
    the blend is wider when the source was small and had to be enlarged."""
    w = 3 + 2 * int(np.ceil(max(PPM / src_ppm - 1, 0))); ker = np.ones((w, w), np.uint8)
    rng = np.linalg.norm(cv2.dilate(lab, ker) - cv2.erode(lab, ker), axis=2)
    return (rng < 8) & (cv2.erode(fg.astype(np.uint8), ker) > 0), w

def nearest(px, cen):
    f = lambda q: np.argmin(((q[:, None, :] - cen[None]) ** 2).sum(2), 1)
    return f(px) if len(px) < 4e5 else np.concatenate([f(ch) for ch in np.array_split(px, 40)])

def quantize(bgr, fg, k, src_ppm=PPM):
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32); flat, w = flat_mask(lab, fg, src_ppm)
    if flat.sum() < 0.15 * fg.sum(): flat = fg.copy()              # textured picture: no flat areas to trust
    px = lab[flat]; rng = np.random.default_rng(0); sample = px[rng.choice(len(px), min(len(px), 60000), replace=False)]
    _, _, cen = cv2.kmeans(sample, min(k, len(sample)), None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 40, 0.5), 3, cv2.KMEANS_PP_CENTERS)
    while True:                                                    # merge look-alike colours, drop ones too small to sew
        a = nearest(px, cen); area = np.bincount(a, minlength=len(cen)) / PPM ** 2
        d = np.linalg.norm(cen[:, None] - cen[None], axis=2) + np.eye(len(cen)) * 1e9
        i, j = np.unravel_index(np.argmin(d), d.shape)
        if d[i, j] < MERGE_DE and len(cen) > 1:
            cen[i] = (cen[i] * area[i] + cen[j] * area[j]) / max(area[i] + area[j], 1e-9); cen = np.delete(cen, j, 0); continue
        if area.min() < MIN_AREA_MM2 and len(cen) > 1: cen = np.delete(cen, int(np.argmin(area)), 0); continue
        break
    for _ in range(6):                                             # a small accent colour the clustering passed over still gets its own layer
        far = np.zeros(fg.shape, bool); far[flat] = np.linalg.norm(px - cen[nearest(px, cen)], axis=1) > ACCENT_DE
        cc, n = ndi.label(far)
        if not n: break
        size = ndi.sum(far, cc, range(1, n + 1)); big = int(np.argmax(size)) + 1
        if size[big - 1] < MIN_AREA_MM2 * PPM ** 2: break
        cen = np.vstack([cen, lab[cc == big].mean(0)])
    # A pixel on an edge or on a hairline is a blend of two colours. Solve it as "colour q that lies next to it, mixed with palette
    # colour C" and give it whichever of the two it is more of. Plain nearest-colour would paint such pixels a third colour.
    lbl = np.full(fg.shape, -1, np.int32); core = np.full(fg.shape, -1, np.int32); core[flat] = nearest(px, cen); K = len(cen)
    ker = np.ones((2 * w + 1, 2 * w + 1), np.uint8)
    near = np.stack([cv2.dilate((core == c).astype(np.uint8), ker) > 0 for c in range(K)], 2)
    todo = fg & ~flat; X = lab[todo]; N = near[todo]; out = np.empty(len(X), np.int32)
    d = cen[None, :, :] - cen[:, None, :]; dd = (d ** 2).sum(2) + 1e-9                     # d[q, C] = C - q
    for i in range(0, len(X), 60000):
        x, n = X[i:i + 60000], N[i:i + 60000]
        v = x[:, None, None, :] - cen[None, :, None, :]                                   # pixel - q
        t = np.clip((v * d[None]).sum(3) / dd[None], 0, 1); res = np.linalg.norm(v - t[..., None] * d[None], axis=3)
        cost = res + MIX_PENALTY * ~n[:, None, :] + 1e6 * ~n[:, :, None]                    # q must lie next to the pixel; C preferably too
        j = cost.reshape(len(x), -1).argmin(1); q, C = j // K, j % K
        pick = np.where(t.reshape(len(x), -1)[np.arange(len(x)), j] >= 0.45, C, q)
        lone = ~n.any(1); pick[lone] = nearest(x[lone], cen) if lone.any() else pick[lone]
        out[i:i + 60000] = pick
    lbl[flat] = core[flat]; lbl[todo] = out
    return lbl, cen

def tidy(lbl, n):
    H, W = lbl.shape
    votes = np.stack([cv2.boxFilter((lbl == c).astype(np.float32), -1, (5, 5)) for c in range(n)])     # majority vote kills fringes
    maj = votes.argmax(0); out = np.where(lbl >= 0, maj, -1)
    for c in range(n):                                                                                  # specks -> nearest other colour
        cc, k = ndi.label(out == c)
        if not k: continue
        small = np.isin(cc, np.flatnonzero(ndi.sum(out == c, cc, range(1, k + 1)) < SPECK_MM2 * PPM * PPM) + 1)
        if small.any():
            hold = (out >= 0) & ~small
            if hold.any():
                _, (iy, ix) = ndi.distance_transform_edt(~hold, return_indices=True); out[small] = out[iy[small], ix[small]]
    return out

def hexlab(c): return '#%02x%02x%02x' % tuple(int(v) for v in cv2.cvtColor(np.asarray(c, np.float32)[None, None].clip(0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB)[0, 0])

def one_shade(lbl, cen):
    """Two shades that are one colour of the drawing: close to each other, and together far fewer pieces than apart - each lies
    in fragments along the shapes of the other (uneven ink, a soft gradient, a scan). The smaller goes into the larger and the
    colour becomes their mix by area. Two colours that are merely close keep their own shapes and stay apart: closeness alone
    (MERGE_DE) cannot tell one thread from two, the shapes can.
    -> lbl, cen, [(the colour that went, the colour it went into)] as hex"""
    st = np.ones((3, 3), bool); cen = cen.copy(); joined = []
    while True:
        live = [c for c in range(len(cen)) if (lbl == c).any()]; hit = None
        for x, i in enumerate(live):
            for j in live[x + 1:]:
                if float(np.linalg.norm(cen[i] - cen[j])) >= R('shade_merge_max_de'): continue
                Mi, Mj = lbl == i, lbl == j; ni, nj, nu = ndi.label(Mi, st)[1], ndi.label(Mj, st)[1], ndi.label(Mi | Mj, st)[1]
                if ni + nj >= R('shade_merge_min_pieces') and nu <= R('shade_merge_join_share') * (ni + nj): hit = (i, j) if Mi.sum() >= Mj.sum() else (j, i); break
            if hit: break
        if not hit: return lbl, cen, joined
        i, j = hit; ai, aj = int((lbl == i).sum()), int((lbl == j).sum()); joined.append((hexlab(cen[j]), hexlab(cen[i])))
        cen[i] = (cen[i] * ai + cen[j] * aj) / (ai + aj); lbl = np.where(lbl == j, i, lbl)

def paper_rim(lbl, cen, bg, src_ppm):
    """Pixels of the paper's own colour that are joined to the cloth around the drawing are the soft edge between the drawing
    and the paper (a blend; wide when the source was small and had to be enlarged), not a thing: they are not sewn. Where the
    paper's colour is closed in by the drawing it stays a colour like the others.
    -> lbl, the area taken out in mm2"""
    w = 3 + 2 * int(np.ceil(max(PPM / src_ppm - 1, 0))); out = lbl < 0; gone = 0.0      # (the width of a blend: flat_mask)
    if not out.any(): return lbl, 0.0
    d_out = ndi.distance_transform_edt(~out)
    for c in range(len(cen)):
        if float(np.linalg.norm(cen[c] - bg)) >= MERGE_DE: continue
        m = (lbl == c) & (d_out <= w); seed = m & (d_out <= 1.5)
        if not seed.any(): continue
        rim = ndi.binary_propagation(seed, structure=np.ones((3, 3), bool), mask=m); gone += float(rim.sum()); lbl = np.where(rim, -1, lbl)
    return lbl, gone / PPM ** 2

def stack_order(lbl, n):
    """Bottom-to-top guess: broad colours first (largest first), line-like colours last."""
    rows = []
    for c in range(n):
        m = lbl == c
        if not m.any(): continue
        dt = ndi.distance_transform_edt(m); ridge = dt[m & (dt >= ndi.maximum_filter(dt, 3) - 1e-6)]
        rows.append((c, m.sum() / PPM ** 2, 2 * float(np.median(ridge)) / PPM))
    broad = sorted([r for r in rows if r[2] >= 2.0], key=lambda r: -r[1]); thin = sorted([r for r in rows if r[2] < 2.0], key=lambda r: -r[1])
    return broad + thin

def bez(p0, p1, p2, p3, n=10):
    t = np.linspace(0, 1, n)[:, None]; return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3

def trace(mask):
    H, W = mask.shape; d = []; nodes = 0; ras = np.zeros((H, W), np.uint8)
    for curve in potrace.Bitmap(~mask).trace(turdsize=0, alphamax=1.0, opticurve=True, opttolerance=0.4):
        P = lambda q: np.array([q.x, q.y]); s = P(curve.start_point); d.append(f'M{s[0]/PPM:.2f},{s[1]/PPM:.2f}'); cur = s; pts = [s[None]]
        for seg in curve.segments:
            e = P(seg.end_point); nodes += 1
            if seg.is_corner:
                c = P(seg.c); d.append(f'L{c[0]/PPM:.2f},{c[1]/PPM:.2f} L{e[0]/PPM:.2f},{e[1]/PPM:.2f}'); pts += [c[None], e[None]]; nodes += 1
            else:
                c1, c2 = P(seg.c1), P(seg.c2)
                d.append(f'C{c1[0]/PPM:.2f},{c1[1]/PPM:.2f} {c2[0]/PPM:.2f},{c2[1]/PPM:.2f} {e[0]/PPM:.2f},{e[1]/PPM:.2f}'); pts.append(bez(cur, c1, c2, e))
            cur = e
        d.append('Z'); one = np.zeros((H, W), np.uint8); cv2.fillPoly(one, [np.round(np.vstack(pts)).astype(np.int32)], 1); ras ^= one
    return ' '.join(d), nodes, ras.astype(bool)

def analyse(path, mm=100, colors=10):
    """Picture -> flat colour map. Returns dict(lbl, rgb, order, src_ppm, paper_color, enclosed); lbl is -1 where nothing is sewn."""
    bgr, fg, src_ppm, paper = load(path, mm); enclosed = None; bg_hex = None
    if paper is not None:
        strict, bg = paper; bg_hex = '#%02x%02x%02x' % tuple(int(v) for v in cv2.cvtColor(bg[None, None].astype(np.uint8), cv2.COLOR_LAB2RGB)[0, 0])
        lbl, cen = quantize(bgr, strict, colors, src_ppm)
        ink = cen[np.argmax(np.linalg.norm(cen - bg, axis=1))]; d = ink - bg; tt = np.clip((cen - bg) @ d / (d @ d), 0, 1)
        lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32); flat, _ = flat_mask(lab, strict, src_ppm)
        def solid(c):                                              # does this colour own a real flat area, or is it only edge blend?
            m = flat & (np.linalg.norm(lab - cen[c], axis=2) < MERGE_DE); cc, n = ndi.label(m)
            return n > 0 and ndi.sum(m, cc, range(1, n + 1)).max() >= 2.0 * PPM ** 2
        blends = [c for c in range(len(cen)) if not np.allclose(cen[c], ink) and not solid(c)]
        if len(blends) == len(cen) - 1 and np.linalg.norm(cen - bg - tt[:, None] * d, axis=1).max() < 8:
            # every colour found is the paper colour mixed with one ink: a one-colour drawing. Cut it at the half-way mix;
            # paper-coloured areas closed in by the drawing are holes, not a second colour.
            t = (lab - bg) @ d / (d @ d)
            if (fg & ~strict).any(): enclosed = ('left open', fg & ~strict)
            cen = ink[None]; lbl = np.where(t >= 0.5, 0, -1).astype(np.int32)
        elif (fg & ~strict).any():                                 # a multi-colour drawing: closed-in paper colour is sewn as a colour
            enclosed = ('sewn as a colour', fg & ~strict); lbl, cen = quantize(bgr, fg, colors, src_ppm)
    else: lbl, cen = quantize(bgr, fg, colors, src_ppm)
    lbl = tidy(lbl, len(cen)); lbl, cen, shades = one_shade(lbl, cen); rim = 0.0
    if paper is not None and len(cen) > 1: lbl, rim = paper_rim(lbl, cen, bg, src_ppm)
    order = stack_order(lbl, len(cen))
    rgb = cv2.cvtColor(cen[None].clip(0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB)[0]
    return dict(lbl=lbl, rgb=rgb, order=order, src_ppm=src_ppm, paper_color=bg_hex, enclosed=enclosed, shades_joined=shades, paper_rim_mm2=round(rim, 1))

def run(path, out_dir, mm=100, colors=10):
    t0 = time.time(); os.makedirs(out_dir, exist_ok=True)
    a = analyse(path, mm, colors); lbl, rgb, order, src_ppm, bg_hex, enclosed = a['lbl'], a['rgb'], a['order'], a['src_ppm'], a['paper_color'], a['enclosed']
    H, W = lbl.shape; cen = rgb
    r = max(1, round(TUCK_MM * PPM)); ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    layers, rep = [], []
    for i, (c, area, width) in enumerate(order):
        upper = np.isin(lbl, [o[0] for o in order[i + 1:]]); m = lbl == c
        m = m | (cv2.dilate(m.astype(np.uint8), ker).astype(bool) & upper)
        d, nodes, ras = trace(m); col = '#%02x%02x%02x' % tuple(int(v) for v in rgb[c])
        layers.append(f'<g id="layer{i+1}" inkscape:groupmode="layer" inkscape:label="{i+1} {col}"><path d="{d}" fill="{col}" fill-rule="evenodd"/></g>')
        rep.append(dict(layer=i + 1, color=col, area_mm2=round(area, 1), typical_width_mm=round(width, 2), kind='broad' if width >= 2.0 else 'line-like',
                        nodes=nodes, misfit_mm2=round(float((ras ^ m).sum()) / PPM ** 2, 2)))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="{W/PPM}mm" height="{H/PPM}mm" '
           f'viewBox="0 0 {W/PPM} {H/PPM}">' + ''.join(layers) + '</svg>')
    open(os.path.join(out_dir, 'layers.svg'), 'w').write(svg)
    vis = np.zeros((H, W, 4), np.uint8)
    for c in range(len(cen)): vis[lbl == c] = (*rgb[c][::-1], 255)
    cv2.imwrite(os.path.join(out_dir, 'labels.png'), vis)
    total = dict(image=os.path.basename(path), size_mm=[W / PPM, H / PPM], source_px_per_mm=round(src_ppm, 1), paper_color=bg_hex, colors=len(order), nodes=sum(x['nodes'] for x in rep),
                 art_mm2=round(float((lbl >= 0).sum()) / PPM ** 2, 1),
                 enclosed_background=None if enclosed is None else dict(treated=enclosed[0], area_mm2=round(float(enclosed[1].sum()) / PPM ** 2, 1)), misfit_mm2=round(sum(x['misfit_mm2'] for x in rep), 1), seconds=round(time.time() - t0, 1), layers=rep)
    json.dump(total, open(os.path.join(out_dir, 'report.json'), 'w'), indent=1); return total

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('image'); ap.add_argument('out_dir'); ap.add_argument('--mm', type=float, default=100); ap.add_argument('--colors', type=int, default=10)
    a = ap.parse_args(); t = run(a.image, a.out_dir, a.mm, a.colors)
    print(json.dumps({k: v for k, v in t.items() if k != 'layers'}))
