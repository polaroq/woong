"""Demo: cut the line colour at every junction by the chords between the points where the largest circle at the junction
touches the edge (the concave corners). python junction_demo.py <picture> <pieces dir> <out.jpg> x0 y0 x1 y1"""
import sys, json, numpy as np, cv2
from scipy import ndimage as ndi
from skimage.morphology import skeletonize
pic, d, out = sys.argv[1:4]; bx = [float(v) for v in sys.argv[4:8]]
pc = np.load(d + '/pieces.npy'); H, W = pc.shape
im0 = cv2.imread(pic, cv2.IMREAD_UNCHANGED); al = im0[..., 3:4] / 255. if im0.shape[2] == 4 else 1
im0 = (im0[..., :3] * al + 235 * (1 - al)).astype(np.uint8); im0 = cv2.resize(im0, (W, H), interpolation=cv2.INTER_AREA)
ink = cv2.cvtColor(im0, cv2.COLOR_BGR2GRAY) < 75; ink = ndi.binary_opening(ink, np.ones((3, 3), bool))
y0, y1, x0, x1 = int(bx[1] * H), int(bx[3] * H), int(bx[0] * W), int(bx[2] * W); m = ink[y0:y1, x0:x1]; S = 6
dt = ndi.distance_transform_edt(m); sk = skeletonize(m); sk &= dt > 2.5
nb = ndi.convolve(sk.astype(int), np.ones((3, 3), int), mode='constant') - 1
jl, jn = ndi.label(ndi.binary_dilation(sk & (nb >= 3), np.ones((3, 3), bool), 2) & sk, np.ones((3, 3), int))
edge = m & ~ndi.binary_erosion(m, np.ones((3, 3), bool)); ey, ex = np.nonzero(edge)
im = cv2.resize((im0[y0:y1, x0:x1] * 0.3 + 255 * 0.7).astype(np.uint8), None, fx=S, fy=S, interpolation=cv2.INTER_NEAREST)
big = cv2.resize(m.astype(np.uint8), None, fx=S, fy=S, interpolation=cv2.INTER_NEAREST) > 0; im[big] = (165, 165, 165)
sy, sx = np.nonzero(sk)
for y, x in zip(sy, sx): cv2.circle(im, (x * S + S // 2, y * S + S // 2), 1, (255, 255, 255), -1)
n_ok = 0
for j in range(1, jn + 1):
    yy, xx = np.nonzero(jl == j); k = int(np.argmax(dt[yy, xx])); cy, cx, r = yy[k], xx[k], dt[yy[k], xx[k]]
    if r < 4: continue                                                # thinner than 0.8 mm: run stitch, no cut needed
    dist = np.hypot(ey - cy, ex - cx); near = dist <= r + 1.6
    if near.sum() < 3: continue
    ang = np.arctan2(ey[near] - cy, ex[near] - cx); o = np.argsort(ang); ang = ang[o]; py = ey[near][o]; px = ex[near][o]; dd = dist[near][o]
    gaps = np.diff(np.concatenate([ang, [ang[0] + 2 * np.pi]])); cut = np.nonzero(gaps > 0.5)[0]          # touching points fall into groups, one per corner
    if len(cut) < 3: continue
    groups = [np.arange(cut[i - 1] + 1, cut[i] + 1) % len(ang) if i else np.concatenate([np.arange(cut[-1] + 1, len(ang)), np.arange(0, cut[0] + 1)]) for i in range(len(cut))]
    pts = [(int(px[g[np.argmin(dd[g])]]), int(py[g[np.argmin(dd[g])]])) for g in groups if len(g)]
    poly = np.array([(x * S + S // 2, y * S + S // 2) for x, y in pts], np.int32)
    ov = im.copy(); cv2.fillPoly(ov, [poly], (90, 200, 255)); im = cv2.addWeighted(ov, 0.55, im, 0.45, 0)
    cv2.polylines(im, [poly], True, (0, 0, 230), 3, cv2.LINE_AA)
    for q in poly: cv2.circle(im, tuple(int(v) for v in q), 6, (0, 0, 230), -1)
    n_ok += 1
cv2.imwrite(out, im, [cv2.IMWRITE_JPEG_QUALITY, 88]); print(jn, 'junctions,', n_ok, 'cut', im.shape)
