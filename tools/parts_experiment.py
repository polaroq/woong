"""Experiment: find whole parts first (paint regions that own the dark line work lying on them), then type each part as a whole."""
import sys, os, json
sys.path.insert(0, '/home/user/woong/tools')
import numpy as np, cv2
from scipy import ndimage as ndi
import vectorize as V
PPM = 10

def parts(path, mm):
    a = V.analyse(path, mm); lbl, rgb = a['lbl'], a['rgb']; H, W = lbl.shape
    cols = [c for c, _, _ in a['order']]; art = lbl >= 0
    area = {c: int((lbl == c).sum()) for c in cols}
    # line colour: the colour whose pixels are mostly thin and which borders the most boundary length of the other colours
    k3 = np.ones((3, 3), np.uint8); contact = {}
    for c in cols:
        ring = (cv2.dilate((lbl == c).astype(np.uint8), k3) > 0) & art & (lbl != c)
        contact[c] = ring.sum() / max(sum((cv2.dilate((lbl == d).astype(np.uint8), k3) > 0).sum() - area[d] for d in cols if d != c), 1)
    ink = max(cols, key=lambda c: contact[c]); lum = {c: 0.299 * rgb[c][0] + 0.587 * rgb[c][1] + 0.114 * rgb[c][2] for c in cols}
    has_ink = contact[ink] > 0.35 and lum[ink] == min(lum.values())
    paint = art & (lbl != ink) if has_ink else art
    # paint pieces
    comp = np.zeros((H, W), np.int32); n = 0; info = []
    for c in cols:
        if has_ink and c == ink: continue
        cc, k = ndi.label(lbl == c); comp[cc > 0] = cc[cc > 0] + n; info += [c] * k; n += k
    # every ink pixel goes to the nearest paint piece (the piece it is drawn on or around)
    own = comp.copy()
    if has_ink:
        inkm = lbl == ink
        _, (iy, ix) = ndi.distance_transform_edt(comp == 0, return_indices=True)
        own[inkm] = comp[iy, ix][inkm]
    # parts: same-colour pieces joined through the ink they own
    part = np.zeros((H, W), np.int32); pinfo = []; n = 0
    for c in cols:
        if has_ink and c == ink: continue
        ids = [i + 1 for i, d in enumerate(info) if d == c]
        m = np.isin(own, ids); cc, k = ndi.label(m)
        for j in range(1, k + 1):
            q = cc == j; A = q.sum() / PPM ** 2
            if A < 1: continue
            n += 1; part[q] = n
            wmax = 2 * ndi.distance_transform_edt(q).max() / PPM
            pinfo.append(dict(id=n, color=int(c), area=round(float(A), 1), paint=round(float((q & (lbl == c)).sum()) / PPM ** 2, 1), width=round(float(wmax), 1)))
    return lbl, rgb, part, pinfo, (ink if has_ink else None)

if __name__ == '__main__':
    path, mm, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    lbl, rgb, part, pinfo, ink = parts(path, mm); H, W = lbl.shape
    src = np.full((H, W, 3), 236, np.uint8)
    for c in np.unique(lbl[lbl >= 0]): src[lbl == c] = rgb[c][::-1]
    # map 1: each part in its own colour, flat (the base it would get)
    base = np.full((H, W, 3), 236, np.uint8)
    for p in pinfo: base[part == p['id']] = rgb[p['color']][::-1]
    edge = cv2.morphologyEx(part.astype(np.float32), cv2.MORPH_GRADIENT, np.ones((3, 3))) > 0; base[edge] = (255, 255, 255)
    # map 2: type by whole part: blue = fill, red = satin (whole part narrower than 7 mm)
    typ = np.full((H, W, 3), 236, np.uint8)
    for p in pinfo: typ[part == p['id']] = (200, 120, 40) if p['width'] > 7 else (50, 50, 225)
    typ[edge] = (255, 255, 255)
    g = np.full((H, 12, 3), 255, np.uint8); s = 0.5
    cv2.imwrite(out, cv2.resize(np.hstack([src, g, base, g, typ]), None, fx=s, fy=s, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 88])
    big = sorted(pinfo, key=lambda p: -p['area'])
    print(os.path.basename(path), 'ink', ink, 'parts', len(pinfo), 'fill parts', sum(p['width'] > 7 for p in pinfo),
          'area in fill parts %.0f%%' % (100 * sum(p['area'] for p in pinfo if p['width'] > 7) / max(sum(p['area'] for p in pinfo), 1)))
