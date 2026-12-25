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
TUCK_MM, SPECK_MM2, MERGE_DE, MIN_SHARE = 0.3, 0.6, 12.0, 0.004

def load(path, mm):
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if im.ndim == 2: im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    s = mm * PPM / max(im.shape[:2])
    im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    bgr = im[:, :, :3]
    if im.shape[2] == 4 and (im[:, :, 3] < 128).mean() > 0.02: return bgr, im[:, :, 3] >= 128
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32)
    border = np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]); ref = np.median(border, 0)
    near = np.linalg.norm(lab - ref, axis=2) < 14
    cc, _ = ndi.label(near); edge = np.unique(np.concatenate([cc[0], cc[-1], cc[:, 0], cc[:, -1]]))
    return bgr, ~np.isin(cc, edge[edge > 0])                       # background = border-connected border colour

def quantize(bgr, fg, k):
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32); px = lab[fg]
    rng = np.random.default_rng(0); sample = px[rng.choice(len(px), min(len(px), 60000), replace=False)]
    _, _, cen = cv2.kmeans(sample, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 40, 0.5), 3, cv2.KMEANS_PP_CENTERS)
    assign = lambda c: np.argmin(((px[:, None, :] - c[None]) ** 2).sum(2), 1) if len(px) < 4e5 else np.concatenate(
        [np.argmin(((ch[:, None, :] - c[None]) ** 2).sum(2), 1) for ch in np.array_split(px, 40)])
    while True:                                                    # merge look-alike colours, drop tiny ones
        a = assign(cen); share = np.bincount(a, minlength=len(cen)) / len(a)
        d = np.linalg.norm(cen[:, None] - cen[None], axis=2) + np.eye(len(cen)) * 1e9
        i, j = np.unravel_index(np.argmin(d), d.shape)
        if d[i, j] < MERGE_DE and len(cen) > 2:
            cen[i] = (cen[i] * share[i] + cen[j] * share[j]) / max(share[i] + share[j], 1e-9); cen = np.delete(cen, j, 0); continue
        if share.min() < MIN_SHARE and len(cen) > 2: cen = np.delete(cen, int(np.argmin(share)), 0); continue
        break
    lbl = np.full(fg.shape, -1, np.int32); lbl[fg] = a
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

def run(path, out_dir, mm=100, colors=10):
    t0 = time.time(); os.makedirs(out_dir, exist_ok=True)
    bgr, fg = load(path, mm); lbl, cen = quantize(bgr, fg, colors); lbl = tidy(lbl, len(cen)); order = stack_order(lbl, len(cen))
    H, W = lbl.shape; rgb = cv2.cvtColor(cen[None].clip(0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB)[0]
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
    vis = np.full((H, W, 3), 255, np.uint8)
    for c in range(len(cen)): vis[lbl == c] = rgb[c]
    cv2.imwrite(os.path.join(out_dir, 'labels.png'), cv2.cvtColor(vis, cv2.COLOR_RGB2BGR))
    total = dict(image=os.path.basename(path), size_mm=[W / PPM, H / PPM], colors=len(order), nodes=sum(x['nodes'] for x in rep),
                 art_mm2=round(float((lbl >= 0).sum()) / PPM ** 2, 1), misfit_mm2=round(sum(x['misfit_mm2'] for x in rep), 1), seconds=round(time.time() - t0, 1), layers=rep)
    json.dump(total, open(os.path.join(out_dir, 'report.json'), 'w'), indent=1); return total

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('image'); ap.add_argument('out_dir'); ap.add_argument('--mm', type=float, default=100); ap.add_argument('--colors', type=int, default=10)
    a = ap.parse_args(); t = run(a.image, a.out_dir, a.mm, a.colors)
    print(json.dumps({k: v for k, v in t.items() if k != 'layers'}))
