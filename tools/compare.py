"""Does the sewn work show what is drawn? Asked of the finished file, not of the plan, and in the same way for every picture: the thread that lies on top at every place (design.dst) against the colour that belongs
there (labels.npz: the picture as it was read, with the border of a patch laid round it), and the reading against the picture itself.
  differs        places where another thread (or the cloth) shows than is drawn: [drawn, seen, mm2, widest mm, x, y (shares of the canvas)], the largest first. A strip along an edge as wide as the pull compensation is none.
  differs_mm2, differs_places, lines_closed (light gaps and thin lines among them), misread_mm2 (the reading shows a colour far from the picture's own)
  seams_mm       length of the borders inside one colour that nobody has drawn: the thread changes its direction by more than 35 degrees, or satin meets tatami. A surface in one technique and direction has none; a patchwork
                 has many. seams_mm_per_cm2: the same for each cm2 of the work; mixed_mm: only where satin meets tatami
  edge_wobble_mm how far the sewn edge leaves the drawn one after its even widening is taken out (95 of 100 places are better)
usage: python compare.py <punch_out_dir> [<picture>] [--view <file.png>]"""
import json, os, sys
import numpy as np, cv2
from scipy import ndimage as ndi
import geom, thread as TH
PPM = 10; RULES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rules.json')))
def R(k): return RULES[k]['value']
hexof = lambda c: '#%02x%02x%02x' % tuple(int(v) for v in c)

def on_top(out_dir, plan, H, W, pen=4):
    """-> (the colour stop whose thread lies on top at every place, 0 = none; its direction there, 0..179 degrees). The threads as they lie after the pull (thread.py): a satin is punched wider than it is meant to be seen"""
    top = np.zeros((H, W), np.uint8); way = np.zeros((H, W), np.uint8)
    for ci, A, B in TH.laid(TH.threads(os.path.join(out_dir, 'design.dst'), plan['origin_px'])):
        for a, b in zip(map(tuple, np.round(A).astype(int).tolist()), map(tuple, np.round(B).astype(int).tolist())):
            if a != b: cv2.line(top, a, b, ci + 1, pen); cv2.line(way, a, b, int(np.degrees(np.arctan2(a[1] - b[1], b[0] - a[0])) % 180), pen)
    return top, way

def compare(out_dir, picture=None, plan=None, view=None):
    plan = plan or json.load(open(os.path.join(out_dir, 'plan.json'))); a = np.load(os.path.join(out_dir, 'labels.npz')); lbl, rgb = a['lbl'].astype(int), a['rgb']; H, W = lbl.shape; hexes = [hexof(c) for c in rgb]; one = np.array([hexes.index(h) for h in hexes] + [-1]); lbl = one[lbl]      # (the plate of a patch and the lines in its colour are one thread: plate.py)
    top, way = on_top(out_dir, plan, H, W); of = np.array([-1] + [hexes.index(c) if c in hexes else -2 for c in plan['stop_colors']] + [-1] * 60); seen = of[top]
    runs = np.load(os.path.join(out_dir, 'runs.npy')); name = lambda c: 'cloth' if c < 0 else hexes[c]
    # ---- another thread than is drawn
    if 'want' in a: want = one[a['want'].astype(int)]                     # (the border of a patch lies round the drawing, over the edge of what is drawn: it is wanted, though nobody has drawn it there)
    else: rim = (lbl < 0) & (seen >= 0) & (cv2.distanceTransform((lbl < 0).astype(np.uint8), cv2.DIST_L2, 5) < ((plan.get('patch') or {}).get('outside', -1) + 1.0) * PPM); want = np.where(rim, seen, lbl)
    border = want != lbl; lbl = want; letters = a['letters'] if 'letters' in a else np.zeros((H, W), bool)
    bad = seen != lbl; k = geom.ell(0.55); bad = cv2.morphologyEx(bad.astype(np.uint8), cv2.MORPH_OPEN, k) > 0; rows = []; closed = 0
    pair = (lbl + 2) * 100 + (seen + 2)
    for v in np.unique(pair[bad]):
        m, n = ndi.label(bad & (pair == v), np.ones((3, 3)))
        for i, sl in enumerate(ndi.find_objects(m), 1):
            q = m[sl] == i; area = q.sum() / PPM ** 2
            if area < 0.25: continue
            if runs[sl][q].mean() > 0.5: continue                    # a line drawn as a run is as thin as the thread
            d = cv2.distanceTransform(np.pad(q, 1).astype(np.uint8), cv2.DIST_L2, 5); y, x = np.unravel_index(int(d.argmax()), d.shape); drawn, s = divmod(int(v), 100)
            # how broad is what was drawn there? (a thin line or a thin gap that has gone, or the corner of a surface)
            y_, x_ = y - 1 + sl[0].start, x - 1 + sl[1].start; w = 80; bx = (slice(max(y_ - w, 0), y_ + w), slice(max(x_ - w, 0), x_ + w)); dd = cv2.distanceTransform(np.pad(lbl[bx] == drawn - 2, 1).astype(np.uint8), cv2.DIST_L2, 5)[1:-1, 1:-1]
            broad = 2 * float(dd[ndi.binary_dilation(m[bx] == i, iterations=2)].max(initial=0)) / PPM; thin = broad < 1.6; closed += thin
            rows.append([name(drawn - 2), name(s - 2), round(float(area), 2), round(2 * float(d.max()) / PPM, 2), round(float(x_ + 0.5) / W, 4), round(float(y_ + 0.5) / H, 4), round(broad, 1)])
    rows.sort(key=lambda r: -r[2])
    # ---- borders that nobody has drawn: inside one colour the thread turns sharply, or satin meets tatami
    fill, sat = np.load(os.path.join(out_dir, 'types.npy')); same = (seen == lbl) & (lbl >= 0); far = cv2.distanceTransform(np.pad(np.where((ndi.maximum_filter(lbl, 3) != lbl) | (ndi.minimum_filter(lbl, 3) != lbl), 0, 1).astype(np.uint8), 1, constant_values=0), cv2.DIST_L2, 5)[1:-1, 1:-1]
    inner = same & (far > 0.35 * PPM); th = np.deg2rad(2.0 * way); c2, s2 = (cv2.medianBlur(np.round((f(th) + 1) * 127).astype(np.uint8), 7).astype(np.float32) / 127 - 1 for f in (np.cos, np.sin)); lab = lbl + 1; seam = np.zeros((H, W), bool); mix = np.zeros((H, W), bool); g = 3
    tech = np.where(fill > 0, 1, np.where(sat > 0, 2, 0)); tech = np.where(ndi.maximum_filter(np.where(runs, 1, 0), 3) > 0, 0, tech)
    for dy, dx in ((0, g), (g, 0)):
        A = (slice(dy, H), slice(dx, W)); B = (slice(0, H - dy), slice(0, W - dx)); ok = inner[A] & inner[B] & (lab[A] == lab[B]); dot = c2[A] * c2[B] + s2[A] * s2[B]; nn = np.hypot(c2[A], s2[A]) * np.hypot(c2[B], s2[B])
        seam[B] |= ok & (nn > 0.5) & (dot < np.cos(np.deg2rad(70)) * nn); mix[B] |= ok & (tech[A] != tech[B]) & (tech[A] > 0) & (tech[B] > 0)
    li = hexes.index(plan['line_colour']) if plan.get('line_colour') in hexes and len(rgb) > 1 and not (plan.get('checks') or {}).get('letters_only') else -9; lined = lbl == li      # (the line colour draws lines that meet, and dark areas with a satin edge: borders there are the rule)
    rest = lined | ndi.binary_dilation(border, iterations=6) | ndi.binary_dilation(letters, iterations=3)      # ... and the strokes of a letter meet too, and a border lies on its ground
    length = lambda m: float(_thin(m).sum()) / PPM; cm2 = max(((lbl >= 0) & ~lined).sum() / PPM ** 2 / 100, 1e-6); s_, x_ = length(seam & ~rest), length(mix & ~rest)
    # ---- the sewn edge against the drawn one
    wob = []
    for c in range(len(rgb)):
        if not (lbl == c).any(): continue
        S = cv2.morphologyEx((seen == c).astype(np.uint8), cv2.MORPH_CLOSE, geom.ell(0.3)); ds = cv2.distanceTransform(S, cv2.DIST_L2, 5) - cv2.distanceTransform(1 - S, cv2.DIST_L2, 5); cs, _ = cv2.findContours((lbl == c).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
        for q in cs:
            q = q[:, 0]
            if len(q) < 60: continue
            v = ds[q[:, 1], q[:, 0]]; v = np.clip(v, -8, 8); wob.append(np.abs(v - ndi.median_filter(v, size=min(41, len(v) // 2 * 2 - 1), mode='wrap')))
    wob = np.concatenate(wob) if wob else np.zeros(1); out = dict(differs_mm2=round(float(sum(r[2] for r in rows)), 1), differs_places=len(rows), lines_closed=closed, seams_mm=round(s_), seams_mm_per_cm2=round(float(s_ / cm2), 1), mixed_mm=round(x_), line_seams_mm=round(length(seam & lined)), edge_wobble_mm=round(float(np.percentile(wob, 95)) / PPM, 2))
    # ---- the reading against the picture itself
    if picture:
        im = cv2.imread(picture, cv2.IMREAD_UNCHANGED); fx, fy, fw, fh = plan.get('frame') or (0, 0, 1, 1); w, h = int(round(fw * W)), int(round(fh * H)); im = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA); x0, y0 = int(round(fx * W)), int(round(fy * H))
        al = im[..., 3] > 127 if im.ndim == 3 and im.shape[2] == 4 else np.ones((h, w), bool); lab_ = cv2.cvtColor((im[..., :3] if im.ndim == 3 else cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)).astype(np.float32) / 255, cv2.COLOR_BGR2LAB); X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
        pal = cv2.cvtColor((rgb[None].astype(np.float32) / 255), cv2.COLOR_RGB2LAB)[0]; L = lbl[Y0:Y1, X0:X1]; P_ = lab_[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; ok = (L >= 0) & al[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; de = np.where(ok, np.linalg.norm(P_ - pal[np.clip(L, 0, None)], axis=2), 0)
        out['misread_mm2'] = round(float(cv2.morphologyEx((de > 28).astype(np.uint8), cv2.MORPH_OPEN, geom.ell(0.55)).sum()) / PPM ** 2, 1); out['colour_off'] = round(float(de[ok].mean()), 1) if ok.any() else 0
    out['differs'] = rows[:40]
    if view:
        im = np.full((H, W, 3), 236, np.uint8); im[seen >= 0] = rgb[seen[seen >= 0]]; im = (im * 0.45 + 140).astype(np.uint8); im[bad] = (255, 0, 0); im[ndi.binary_dilation(seam, iterations=1)] = (0, 90, 255); im[ndi.binary_dilation(mix, iterations=1)] = (255, 0, 255); cv2.imwrite(view, im[..., ::-1])
    return out

def _thin(m):
    """a band of marked places -> about one place per step along it"""
    if not m.any(): return m
    from skimage.morphology import skeletonize
    return skeletonize(m)

if __name__ == '__main__':
    v = sys.argv[1:]; view = None
    if '--view' in v: i = v.index('--view'); view = v[i + 1]; del v[i:i + 2]
    r = compare(v[0], v[1] if len(v) > 1 else None, view=view); d = r.pop('differs'); print(r); [print('  ', x) for x in d[:20]]
