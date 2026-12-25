"""Steps 2-6 of the pipeline run on the eagle mascot, measured in millimetres.
Usage: python3 analyze.py  -> writes labels.npy, measurements.json, figures/*.png"""
import json, os, sys
import numpy as np, cv2
from scipy import ndimage as ndi
from skimage.morphology import skeletonize, disk
from skimage.color import deltaE_ciede2000

HEIGHT_MM = 200.0          # assumed finished height
PX_PER_MM = 10.0           # working raster
OUT = 'figures'; os.makedirs(OUT, exist_ok=True)

# palette found by k-means on flat pixels (explore.py), background first
NAMES = ['bg', 'black', 'green', 'gold', 'cream', 'charcoal', 'rust']
KO    = ['배경', '검정', '녹색', '금색', '크림', '차콜', '적갈색']
HEX   = ['#ffffff', '#1f1d20', '#375946', '#e1a431', '#e2c7a2', '#3e3c45', '#9a4f35']
def hex2rgb(h): return [int(h[i:i+2], 16) for i in (1, 3, 5)]
PAL_RGB = np.array([hex2rgb(h) for h in HEX], np.uint8)
PAL_LAB = cv2.cvtColor(PAL_RGB.reshape(1, -1, 3), cv2.COLOR_RGB2LAB)[0].astype(np.float32)

# ---- step 2: load, flatten on white, crop to design, resample to 10 px/mm
im = cv2.imread('input.png', cv2.IMREAD_UNCHANGED)
a = im[..., 3:4].astype(float) / 255
rgb = (im[..., 2::-1].astype(float) * a + 255 * (1 - a)).astype(np.uint8)
gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
ys, xs = np.where(gray < 245)
x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
crop = rgb[y0:y1, x0:x1]
scale = HEIGHT_MM * PX_PER_MM / crop.shape[0]
W = int(round(crop.shape[1] * scale)); H = int(round(HEIGHT_MM * PX_PER_MM))
big = cv2.resize(crop, (W, H), interpolation=cv2.INTER_LANCZOS4)
pad = 40
big = cv2.copyMakeBorder(big, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=(255, 255, 255))

# ---- step 4: snap every pixel to the palette, then clean edge noise
lab = cv2.cvtColor(big, cv2.COLOR_RGB2LAB).astype(np.float32)
d = ((lab[:, :, None, :] - PAL_LAB[None, None]) ** 2).sum(-1)
lbl = d.argmin(-1).astype(np.uint8)
raw_lbl = lbl.copy()
# majority filter 0.5 mm: removes anti-alias fringes that picked a third colour
k = 5
votes = np.stack([cv2.boxFilter((lbl == i).astype(np.float32), -1, (k, k)) for i in range(len(NAMES))], -1)
lbl = votes.argmax(-1).astype(np.uint8)

# ---- step 5: drop specks below 0.6 mm^2 into their surroundings
MIN_AREA = int(0.6 * PX_PER_MM ** 2)
removed = 0
for i in range(len(NAMES)):
    cc, n = ndi.label(lbl == i)
    if n == 0: continue
    sizes = ndi.sum(np.ones_like(cc), cc, np.arange(1, n + 1))
    small = np.isin(cc, np.where(sizes < MIN_AREA)[0] + 1)
    removed += int((sizes < MIN_AREA).sum())
    lbl[small] = 255
if (lbl == 255).any():
    known = lbl != 255
    idx = ndi.distance_transform_edt(~known, return_distances=False, return_indices=True)
    lbl = lbl[idx[0], idx[1]]
np.save('labels.npy', lbl)

mm2 = 1 / PX_PER_MM ** 2
def local_classes(mask, px_per_mm, run_max=1.2, satin_max=7.0):
    """Split a colour mask into run / satin / tatami by the widest disc that fits."""
    def opened(diam_mm):
        r = max(1, int(round(diam_mm * px_per_mm / 2)))
        return cv2.morphologyEx(mask.astype(np.uint8), cv2.MORPH_OPEN,
                                cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))).astype(bool)
    core = opened(satin_max)
    # let fill cores reclaim their own corners (geodesic growth of 1.5 mm)
    grow = int(round(1.5 * px_per_mm))
    tat = core.copy()
    se = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    for _ in range(grow):
        tat = cv2.dilate(tat.astype(np.uint8), se).astype(bool) & mask
    sat = opened(run_max) & mask & ~tat
    # satin also reclaims its tips (0.4 mm)
    for _ in range(int(round(0.4 * px_per_mm))):
        sat = cv2.dilate(sat.astype(np.uint8), se).astype(bool) & mask & ~tat
    run = mask & ~tat & ~sat
    return run, sat, tat

def skeleton_len_mm(mask, px_per_mm):
    if not mask.any(): return 0.0
    return float(skeletonize(mask).sum()) / px_per_mm * 1.12   # diagonal correction

res = {'height_mm': HEIGHT_MM, 'width_mm': round((W) / PX_PER_MM, 1), 'px_per_mm': PX_PER_MM,
       'source_px_per_mm': round(1 / scale * PX_PER_MM, 2), 'specks_removed': removed, 'colors': {}}
classmap = np.zeros(lbl.shape, np.uint8)  # 0 bg 1 run 2 satin 3 tatami
design_area = float((lbl != 0).sum()) * mm2
for i, name in enumerate(NAMES):
    if i == 0: continue
    m = lbl == i
    run, sat, tat = local_classes(m, PX_PER_MM)
    classmap[run] = 1; classmap[sat] = 2; classmap[tat] = 3
    cc, n = ndi.label(m)
    dt = ndi.distance_transform_edt(sat)
    sk = skeletonize(sat)
    sat_len = float(sk.sum()) / PX_PER_MM * 1.12
    sat_w = float(np.median(dt[sk]) * 2 / PX_PER_MM) if sk.any() else 0
    perim = float((m & ~cv2.erode(m.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)).sum()) / PX_PER_MM
    res['colors'][name] = dict(
        ko=KO[i], hex=HEX[i], area_mm2=round(float(m.sum()) * mm2), share=round(float(m.sum()) * mm2 / design_area, 3),
        components=int(n), perimeter_mm=round(perim),
        run_mm2=round(float(run.sum()) * mm2), satin_mm2=round(float(sat.sum()) * mm2), tatami_mm2=round(float(tat.sum()) * mm2),
        run_len_mm=round(skeleton_len_mm(run, PX_PER_MM)), satin_len_mm=round(sat_len), satin_median_width_mm=round(sat_w, 2))
res['design_area_mm2'] = round(design_area)
np.save('classmap.npy', classmap)

# ---- what size does to the drawing: same shapes at other finished heights
res['by_size'] = {}
for h in (80, 120, 200, 300):
    ppm = PX_PER_MM * HEIGHT_MM / h      # same raster, more px per mm when smaller
    tot = dict(run=0, satin=0, tatami=0, lost=0)
    for i in range(1, len(NAMES)):
        m = lbl == i
        run, sat, tat = local_classes(m, ppm)
        # "lost": thinner than 0.5 mm -> cannot be a clean line of thread
        r = max(1, int(round(0.5 * ppm / 2)))
        keep = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1, 2*r+1))).astype(bool)
        lost = run & ~keep
        tot['run'] += int((run & keep).sum()); tot['satin'] += int(sat.sum()); tot['tatami'] += int(tat.sum()); tot['lost'] += int(lost.sum())
    s = sum(tot.values())
    res['by_size'][str(h)] = {k: round(v / s, 3) for k, v in tot.items()}

# ---- black: which parts are wide enough to need a knock-out underneath
blk = lbl == 1
r = int(round(3.0 * PX_PER_MM / 2))
wide = cv2.morphologyEx(blk.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1, 2*r+1))).astype(bool)
res['black_wide_share'] = round(float(wide.sum()) / float(blk.sum()), 3)
np.save('black_wide.npy', wide)

# ---- thread matching (screen colour -> nearest chart colour, CIEDE2000)
def load_gpl(path):
    out = []
    for line in open(path, encoding='utf-8', errors='ignore'):
        p = line.split()
        if len(p) >= 4 and p[0].isdigit() and p[1].isdigit() and p[2].isdigit():
            out.append(((int(p[0]), int(p[1]), int(p[2])), ' '.join(p[3:])))
    return out
pdir = '/home/user/inkstitch/inkstitch/palettes/'
res['threads'] = {}
if os.path.isdir(pdir):
    for chart in ('Madeira Polyneon', 'Isacord Polyester', 'Marathon Polyester'):
        ent = load_gpl(pdir + f'InkStitch {chart}.gpl')
        rgbs = np.array([e[0] for e in ent], np.uint8)
        labs = cv2.cvtColor(rgbs.reshape(1, -1, 3), cv2.COLOR_RGB2LAB)[0].astype(np.float32)
        labs[:, 0] *= 100 / 255; labs[:, 1:] -= 128
        res['threads'][chart] = {}
        for i in range(1, len(NAMES)):
            t = PAL_LAB[i].copy(); t[0] *= 100 / 255; t[1:] -= 128
            de = deltaE_ciede2000(np.tile(t, (len(labs), 1)), labs)
            j = int(de.argmin())
            res['threads'][chart][NAMES[i]] = dict(name=ent[j][1], rgb='#%02x%02x%02x' % ent[j][0], dE=round(float(de[j]), 1))

json.dump(res, open('measurements.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))

# ---- figures
flat = PAL_RGB[lbl]
cv2.imwrite(f'{OUT}/01_quantized.png', cv2.cvtColor(flat, cv2.COLOR_RGB2BGR))
cv2.imwrite(f'{OUT}/00_source.png', cv2.cvtColor(big, cv2.COLOR_RGB2BGR))
CLS = np.array([[255, 255, 255], [214, 96, 77], [67, 147, 195], [200, 200, 200]], np.uint8)
cv2.imwrite(f'{OUT}/03_classes.png', cv2.cvtColor(CLS[classmap], cv2.COLOR_RGB2BGR))
for i in range(1, len(NAMES)):
    layer = np.full(flat.shape, 244, np.uint8); layer[lbl == i] = PAL_RGB[i]
    cv2.imwrite(f'{OUT}/02_layer_{NAMES[i]}.png', cv2.cvtColor(layer, cv2.COLOR_RGB2BGR))
