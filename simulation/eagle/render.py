"""Draw the generated stitches as thread, in sewing order. python3 render.py"""
import pickle, math, os
import numpy as np, cv2
S = 2.4                                   # 24 px per mm
cmds = pickle.load(open('stitches.pkl', 'rb'))
lbl = np.load('labels.npy'); H, W = lbl.shape
RGB = {1: (31, 29, 32), 2: (55, 89, 70), 3: (225, 164, 49), 4: (226, 199, 162), 5: (62, 60, 69), 6: (154, 79, 53)}
rng = np.random.default_rng(3)
def fabric(h, w):
    base = np.full((h, w, 3), (236, 232, 224), np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    weave = 5 * np.sin((xx + yy) * 2 * np.pi / 9) + 3 * np.sin((xx - yy) * 2 * np.pi / 23)
    return np.clip(base + weave[..., None] + rng.normal(0, 2.0, (h, w, 1)), 0, 255).astype(np.uint8)
def draw(cmds, S, view='thread', box=None, only=None):
    """box = (x0, y0, x1, y1) in raster px; returns RGB image"""
    x0, y0, x1, y1 = box or (0, 0, W, H)
    w, h = int((x1 - x0) * S), int((y1 - y0) * S)
    img = fabric(h, w) if view == 'thread' else np.full((h, w, 3), 250, np.uint8)
    tw = max(2, int(round(0.24 * 10 * S)))         # thread about 0.24 mm wide
    color = 2; prev = None
    light = np.deg2rad(55)
    for kind, p, tag in cmds:
        if kind == 'color': color = p; prev = None; continue
        if kind == 'trim': prev = None; continue
        q = ((p[0] - x0) * S, (p[1] - y0) * S)
        if prev is not None and (only is None or tag in only):
            a, b = prev, q
            if not ((a[0] < -50 and b[0] < -50) or (a[1] < -50 and b[1] < -50) or (a[0] > w + 50 and b[0] > w + 50) or (a[1] > h + 50 and b[1] > h + 50)):
                ia, ib = (int(round(a[0])), int(round(a[1]))), (int(round(b[0])), int(round(b[1])))
                base = np.array(RGB[color], float)
                if view == 'thread':
                    ang = math.atan2(-(b[1] - a[1]), b[0] - a[0])
                    sh = 0.80 + 0.38 * abs(math.cos(ang - light))
                    lift = 14 if color in (1, 5) else 0          # dark threads still catch light
                    c = np.clip(base * sh + lift, 0, 255)
                    cv2.line(img, ia, ib, tuple(int(v) for v in c * 0.55), tw + 2, cv2.LINE_AA)
                    cv2.line(img, ia, ib, tuple(int(v) for v in c), tw, cv2.LINE_AA)
                    m1 = (int(a[0] * 0.75 + b[0] * 0.25), int(a[1] * 0.75 + b[1] * 0.25)); m2 = (int(a[0] * 0.25 + b[0] * 0.75), int(a[1] * 0.25 + b[1] * 0.75))
                    cv2.line(img, m1, m2, tuple(int(v) for v in np.clip(c * 1.22 + 16, 0, 255)), max(1, tw // 3), cv2.LINE_AA)
                else:
                    col = tuple(int(v) for v in (base * 0.9 if tag == 'top' else (230, 120, 40) if tag == 'underlay' else (200, 60, 160)))
                    cv2.line(img, ia, ib, col, 1, cv2.LINE_AA)
                    cv2.circle(img, ib, 2, (20, 20, 20), -1, cv2.LINE_AA)
        prev = q
    return img
def save(name, img, q=90):
    cv2.imwrite(name, cv2.cvtColor(img, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, q])
os.makedirs('out', exist_ok=True)
if __name__ == '__main__':
    full = draw(cmds, S)
    save('out/full_24ppm.jpg', full, 92)
    save('out/full_view.jpg', cv2.resize(full, None, fx=0.42, fy=0.42, interpolation=cv2.INTER_AREA), 90)
    CROPS = {'face': (600, 150, 1130, 520), 'belt': (560, 1170, 1040, 1520), 'hand': (170, 1430, 660, 1790),
             'slash': (1130, 170, 1570, 540), 'sleeve': (130, 760, 620, 1130)}
    for nm, (x0, y0, x1, y1) in CROPS.items():
        save(f'out/zoom_{nm}.jpg', full[int(y0 * S):int(y1 * S), int(x0 * S):int(x1 * S)], 92)
    # needle-point view of the eye, larger scale
    save('out/wire_eye.jpg', draw(cmds, 6.0, 'wire', (690, 180, 940, 330)), 92)
    save('out/thread_eye.jpg', draw(cmds, 6.0, 'thread', (690, 180, 940, 330)), 92)
    ul = draw(cmds, 1.2, 'thread', None, only=('underlay',))
    save('out/underlay_only.jpg', ul, 88)
    print(full.shape)
