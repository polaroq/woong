"""Close-up thread render of one punched design, next to the picture, cut into bands so each can be read at full size.
usage: python zoom_render.py <picture> <punch_out_dir_of_that_picture> <out_prefix> [--bands 3] [--px_per_mm 16]"""
import argparse, json, math, os
import numpy as np, cv2, pyembroidery as pe
ap = argparse.ArgumentParser(); ap.add_argument('picture'); ap.add_argument('dir'); ap.add_argument('out'); ap.add_argument('--bands', type=int, default=3); ap.add_argument('--px_per_mm', type=float, default=16)
a = ap.parse_args(); plan = json.load(open(os.path.join(a.dir, 'plan.json'))); Wmm, Hmm = plan['size_mm']; S = a.px_per_mm / 10.0   # the file is in 0.1 mm
W, H = int(Wmm * a.px_per_mm), int(Hmm * a.px_per_mm); shift = np.array(plan['origin_px'], float)
fabric = tuple(int(plan['paper_color'][i:i + 2], 16) for i in (1, 3, 5)) if plan.get('paper_color') else (236, 232, 224)
img = np.full((H, W, 3), fabric, np.uint8); cols = [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in plan['stop_colors']]
tw = max(2, int(round(0.26 * a.px_per_mm))); light = math.radians(55); ci = 0; last = None
for x, y, c in pe.read(os.path.join(a.dir, 'design.dst')).stitches:
    c &= 0xFF; p = ((x + shift[0]) * S, (y + shift[1]) * S)
    if c in (pe.COLOR_CHANGE, pe.STOP): ci += 1; last = None
    elif c in (pe.TRIM, pe.JUMP): last = None if c == pe.TRIM or last is None or math.hypot(p[0] - last[0], p[1] - last[1]) > 30 * S else last
    elif c == pe.STITCH:
        if last is not None:
            base = np.array(cols[min(ci, len(cols) - 1)], float); ang = math.atan2(-(p[1] - last[1]), p[0] - last[0])
            col = np.clip(base * (0.80 + 0.38 * abs(math.cos(ang - light))) + (14 if base.mean() < 70 else 0), 0, 255)
            ia, ib = (int(round(last[0])), int(round(last[1]))), (int(round(p[0])), int(round(p[1])))
            cv2.line(img, ia, ib, tuple(int(v) for v in col * 0.55), tw + 2, cv2.LINE_AA); cv2.line(img, ia, ib, tuple(int(v) for v in col), tw, cv2.LINE_AA)
        last = p
o = cv2.imread(a.picture, cv2.IMREAD_UNCHANGED)
if o.ndim == 3 and o.shape[2] == 4: al = o[:, :, 3:4] / 255.; o = (o[:, :, :3] * al + np.array(fabric[::-1]) * (1 - al)).astype(np.uint8)
o = cv2.resize(o, (W, H), interpolation=cv2.INTER_CUBIC); img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
for b in range(a.bands):
    y0, y1 = H * b // a.bands, H * (b + 1) // a.bands; pair = np.hstack([o[y0:y1], np.full((y1 - y0, 12, 3), 255, np.uint8), img[y0:y1]])
    cv2.imwrite(f'{a.out}_{b + 1}.jpg', pair, [cv2.IMWRITE_JPEG_QUALITY, 85])
print(a.out, img.shape)
