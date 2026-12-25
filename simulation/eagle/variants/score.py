"""Score every variant from the DST Ink/Stitch wrote, and draw it. Writes scores.json and <variant>/out/*.jpg."""
import os, sys, json, math
import numpy as np, cv2
from scipy import ndimage as ndi
here = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.join(here, '..')); sys.path.insert(0, '.')
import pyembroidery as pe
import render
lbl = render.lbl; H, W = lbl.shape; design = lbl != 0
ORDER = [2, 4, 3, 6, 1, 5]
ys, xs = np.where(design); centre = np.array([(xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2])
def ell(d_mm):
    r = max(1, int(round(d_mm * 5))); return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
CROPS = {'sleeve': (130, 760, 620, 1130), 'hand': (170, 1430, 660, 1790), 'chest': (560, 560, 1050, 930)}
scores = {}
for v in sys.argv[1:]:
    pat = pe.read(os.path.join(here, v, 'eagle.dst'))
    pts = np.array([(x, y) for x, y, c in pat.stitches if c & 0xFF == pe.STITCH], float)
    shift = centre - (pts.min(0) + pts.max(0)) / 2
    cmds = []; ci = 0; last = None; pending = False; lens = []; trims = 0; n = 0
    cov = np.zeros((H, W), np.uint8); needle = np.zeros((H // 10 + 1, W // 10 + 1), np.int32)
    for x, y, c in pat.stitches:
        c &= 0xFF; p = (x + shift[0], y + shift[1])
        if c in (pe.COLOR_CHANGE, pe.STOP):
            ci += 1; cmds.append(('trim', None, None)); cmds.append(('color', ORDER[min(ci, 5)], None)); last = None; pending = False
        elif c == pe.TRIM: pending = True
        elif c == pe.JUMP:
            if last is not None and math.hypot(p[0] - last[0], p[1] - last[1]) > 30: pending = True
        elif c == pe.STITCH:
            if last is not None and (pending or math.hypot(p[0] - last[0], p[1] - last[1]) > 121):
                cmds.append(('trim', None, None)); trims += 1; last = None
            pending = False
            if last is not None:
                lens.append(math.hypot(p[0] - last[0], p[1] - last[1]) / 10)
                cv2.line(cov, (int(round(last[0])), int(round(last[1]))), (int(round(p[0])), int(round(p[1]))), 1, 3)
            cmds.append(('st', p, 'top')); n += 1; last = p
            iy, ix = int(p[1] // 10), int(p[0] // 10)
            if 0 <= iy < needle.shape[0] and 0 <= ix < needle.shape[1]: needle[iy, ix] += 1
    lens = np.array(lens)
    gap = cv2.morphologyEx((design & (cov == 0)).astype(np.uint8), cv2.MORPH_OPEN, ell(0.3)).astype(bool)
    comps, k = ndi.label(gap); sizes = ndi.sum(gap, comps, range(1, k + 1)) / 100 if k else np.array([])
    spill = (cov > 0) & ~cv2.dilate(design.astype(np.uint8), ell(0.8)).astype(bool)
    cell = cv2.resize(design.astype(np.uint8), (needle.shape[1], needle.shape[0]), interpolation=cv2.INTER_AREA) > 0
    scores[v] = dict(stitches=n, trims=trims, color_changes=ci, minutes=round(n / 750), thread_m=round(float(lens.sum()) / 1000, 1),
                     long_over_7mm=int((lens > 7).sum()), gap_mm2=round(float(gap.sum()) / 100, 1), gap_spots=int((sizes >= 0.5).sum()),
                     spill_mm2=round(float(spill.sum()) / 100, 1), dense_cells_pct=round(float((needle[cell] >= 10).mean()) * 100, 1),
                     needle_p99=int(np.percentile(needle[cell], 99)))
    print(v, scores[v], flush=True)
    out = os.path.join(here, v, 'out'); os.makedirs(out, exist_ok=True)
    S = render.S; full = render.draw(cmds, S)
    render.save(os.path.join(out, 'full_24ppm.jpg'), full, 90)
    render.save(os.path.join(out, 'full_view.jpg'), cv2.resize(full, None, fx=0.34, fy=0.34, interpolation=cv2.INTER_AREA), 88)
    for nm, (x0, y0, x1, y1) in CROPS.items():
        render.save(os.path.join(out, f'zoom_{nm}.jpg'), cv2.resize(full[int(y0 * S):int(y1 * S), int(x0 * S):int(x1 * S)], None, fx=0.75, fy=0.75, interpolation=cv2.INTER_AREA), 88)
    gm = np.full((H, W, 3), 244, np.uint8); gm[design] = (215, 215, 210); gm[gap] = (200, 30, 60)
    cv2.imwrite(os.path.join(out, 'gaps.png'), cv2.cvtColor(gm, cv2.COLOR_RGB2BGR))
json.dump(scores, open(os.path.join(here, 'scores.json'), 'w'), indent=1)
