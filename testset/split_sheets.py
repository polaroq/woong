"""Cut the two multi-design sheets into one picture per design.
usage: python split_sheets.py   (run from the testset folder's parent or anywhere)"""
import os, cv2, numpy as np
from scipy import ndimage as ndi
here = os.path.dirname(os.path.abspath(__file__))

def bands(profile, min_len, gap):
    """runs of non-zero in a 1-D profile, merging runs separated by less than gap"""
    on = np.flatnonzero(profile > 0); out = []
    if not len(on): return out
    s = p = on[0]
    for v in on[1:]:
        if v - p > gap: out.append((s, p)); s = v
        p = v
    out.append((s, p)); return [b for b in out if b[1] - b[0] >= min_len]

# --- flash sheet: light symbols on a dark page, 5 x 5 --------------------------------------------
im = cv2.imread(f'{here}/sheets/stitch_flash_sheet.png'); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
sym = g > 215; sym[:115] = False                               # symbols are near-white; grey numbers and header drop out
rows = bands(sym.sum(1), 120, 30); n = 0
for (y0, y1) in rows:
    for (x0, x1) in bands(sym[y0:y1 + 1].sum(0), 60, 40):
        ys = np.flatnonzero(sym[y0:y1 + 1, x0:x1 + 1].sum(1)); a, b = y0 + ys[0], y0 + ys[-1]; n += 1; pad = 6
        crop = im[max(a - pad, 0):b + pad, max(x0 - pad, 0):x1 + pad]
        crop = cv2.copyMakeBorder(crop, 10, 10, 10, 10, cv2.BORDER_CONSTANT, value=[int(v) for v in np.median(im[120:140, 5:25].reshape(-1, 3), 0)])
        cv2.imwrite(f'{here}/flash/flash_{n:02d}.png', crop)
print('flash symbols', n, 'rows', len(rows))

# --- lettering sheet: 12 cards, lettering sits between the small labels and the rule -------------
im = cv2.imread(f'{here}/sheets/gi_lettering_sheet.png'); lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
page = np.median(lab[5:40, 5:40].reshape(-1, 3), 0)
card = np.linalg.norm(lab - page, axis=2) > 2.5                # cards are a shade lighter than the page
cc, k = ndi.label(ndi.binary_opening(card, np.ones((25, 25)))); boxes = []
for i, sl in enumerate(ndi.find_objects(cc)):
    h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
    if 300 < h < 450 and 450 < w < 600: boxes.append((sl[0].start, sl[1].start, h, w))
boxes.sort(key=lambda b: (round(b[0] / 100), b[1])); print('cards', len(boxes))
for n, (y, x, h, w) in enumerate(boxes, 1):
    sub = lab[y:y + h, x:x + w]; bg = np.median(sub[5:15, w // 2 - 40:w // 2 + 40].reshape(-1, 3), 0)
    ink = np.linalg.norm(sub - bg, axis=2) > 12
    rule = np.flatnonzero(ink[:, 30:w - 30].mean(1) > 0.9)       # the thin rule under the lettering
    rule = rule[rule > h * 0.5][0] if (rule > h * 0.5).any() else int(h * 0.75)
    ink[rule - 4:] = False
    c2, k2 = ndi.label(ink)
    for j, sl in enumerate(ndi.find_objects(c2), 1):
        if sl[0].stop < 50: ink[c2 == j] = False                 # the "01" and level labels in the top corners
    ys, xs = np.nonzero(ink); pad = 12
    a, b, c, d = max(ys.min() - pad, 0), min(ys.max() + pad, rule - 5), max(xs.min() - pad, 0), min(xs.max() + pad, w)
    out = im[y:y + h, x:x + w].copy(); out[~ink] = (255, 255, 255)   # white page, only the lettering kept
    cv2.imwrite(f'{here}/lettering/sheet_{n:02d}.png', out[a:b, c:d])
