"""Measurements taken from a sewn file and its picture, the same for any run:
  two_stop_mm2 / three_stop_mm2  area covered by the stitches of two / three or more colour stops (each stop drawn with a 0.5 mm pen)
  blobs, blob_worst, blobs_below_0_8  for every compact round piece of the picture (dot, bead, scale) above the smallest sewable
      size: sewn shape (where its colour is the top thread, near the piece) against drawn shape, overlap = common area / joint area
usage: python stitch_measure.py <picture> <punch_out_dir_of_that_picture> <mm>"""
import json, os, sys
import numpy as np, cv2, pyembroidery as pe
from scipy import ndimage as ndi
import vectorize as V
RULES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rules.json')))
def R(k): return RULES[k]['value']
PPM = 10

def is_blob(q):
    area = int(q.sum())
    if area < R('blob_min_mm2') * PPM ** 2: return False
    ys, xs = np.nonzero(q); pts = np.stack([xs, ys], 1).astype(np.int32); hull = cv2.convexHull(pts)
    hm = np.zeros(q.shape, np.uint8); cv2.fillConvexPoly(hm, hull, 1); (_, (a, b), _) = cv2.minAreaRect(pts)
    return area / max(int(hm.sum()), 1) >= R('blob_solidity') and (max(a, b) + 1) / (min(a, b) + 1) <= R('blob_max_aspect')

def measure(picture, out_dir, size_mm, plan=None):
    plan = plan or json.load(open(os.path.join(out_dir, 'plan.json'))); f = os.path.join(out_dir, 'labels.npz'); cv2.setRNGSeed(0); a = np.load(f) if os.path.exists(f) else V.analyse(picture, size_mm); lbl, rgb = a['lbl'], a['rgb']; H, W = lbl.shape      # (the colour map the design was made from)
    shift = np.array(plan['origin_px'], float); hexes = ['#%02x%02x%02x' % tuple(int(v) for v in c) for c in rgb]
    count = np.zeros((H, W), np.uint8); cur = np.zeros((H, W), np.uint8); thin = np.zeros((H, W), np.uint8); top_c = np.full((H, W), -1, np.int16); ci = 0; last = None
    stop_col = plan['stop_colors']; k7 = np.ones((7, 7), np.uint8)
    def flush():
        nonlocal cur, thin
        count[cur > 0] += 1; cur = np.zeros((H, W), np.uint8)
        solid = cv2.morphologyEx(thin, cv2.MORPH_CLOSE, k7) > 0; thin = np.zeros((H, W), np.uint8)      # the stop's thread as a surface: stitch lines, neighbouring rows joined
        if ci < len(stop_col) and stop_col[ci] in hexes: top_c[solid] = hexes.index(stop_col[ci])
    for x, y, c in pe.read(os.path.join(out_dir, 'design.dst')).stitches:
        c &= 0xFF; p = (int(round(x + shift[0])), int(round(y + shift[1])))
        if c in (pe.COLOR_CHANGE, pe.STOP): flush(); ci += 1; last = None
        elif c in (pe.TRIM, pe.JUMP): last = None
        elif c == pe.STITCH:
            if last is not None: cv2.line(cur, last, p, 1, 5); cv2.line(thin, last, p, 1, 1)
            last = p
    flush()
    ratios = []; detail = []; pad = int(1.5 * PPM)
    for c in sorted(set(np.unique(lbl)) - {-1}):
        m = lbl == c; lab, n = ndi.label(m)
        for j, sl in enumerate(ndi.find_objects(lab), 1):
            if not is_blob(lab[sl] == j): continue
            s2 = tuple(slice(max(s.start - pad, 0), min(s.stop + pad, lim)) for s, lim in zip(sl, (H, W)))
            blob = lab[s2] == j; d1 = cv2.distanceTransform((~blob).astype(np.uint8), cv2.DIST_L2, 3); oth = m[s2] & ~blob
            win = (d1 <= pad) & ((d1 < cv2.distanceTransform((~oth).astype(np.uint8), cv2.DIST_L2, 3)) if oth.any() else True); sewn = (top_c[s2] == c) & win      # nearer to this piece than to any other of its colour
            ratios.append(float((sewn & blob).sum()) / max(int((sewn | blob).sum()), 1)); over = np.bincount(top_c[s2][blob & ~sewn] + 1, minlength=len(hexes) + 1); detail.append((round(ratios[-1], 2), hexes[c], 'under ' + (hexes[int(over.argmax()) - 1] if over.argmax() else 'nothing'), round(blob.sum() / PPM ** 2, 1), round(float((blob & ~sewn).sum()) / blob.sum(), 2), round(float((sewn & ~blob).sum()) / blob.sum(), 2)))
    return dict(two_stop_mm2=round(float((count >= 2).sum()) / PPM ** 2, 1), three_stop_mm2=round(float((count >= 3).sum()) / PPM ** 2, 1),
                blobs=len(ratios), blob_worst=round(min(ratios), 2) if ratios else None, blobs_below_0_8=int(sum(r < 0.8 for r in ratios)), blob_detail=sorted(detail)[:12])

if __name__ == '__main__':
    print(json.dumps(measure(sys.argv[1], sys.argv[2], float(sys.argv[3]))))
