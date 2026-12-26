"""Thread view of a sewn design where single stitches can be seen: every stitch is one thread with a shadow edge and a needle point.
usage: python stitch_view.py <punch_out_dir> <out_prefix> [--px_per_mm 30] [--box name x0 y0 x1 y1 ...]   (box corners as fractions of the design)
Writes <out_prefix>_whole.jpg and one <out_prefix>_<name>.jpg per box."""
import argparse, json, math, os
import numpy as np, cv2, pyembroidery as pe
ap = argparse.ArgumentParser(); ap.add_argument('dir'); ap.add_argument('out'); ap.add_argument('--px_per_mm', type=float, default=30)
ap.add_argument('--box', nargs=5, action='append', default=[]); a = ap.parse_args()
plan = json.load(open(os.path.join(a.dir, 'plan.json'))); Wmm, Hmm = plan['size_mm']; S = a.px_per_mm / 10.0; shift = np.array(plan['origin_px'], float)
W, H = int(Wmm * a.px_per_mm), int(Hmm * a.px_per_mm); fabric = (236, 232, 224)
img = np.full((H, W, 3), fabric, np.uint8); cols = [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in plan['stop_colors']]
tw = max(2, int(round(0.30 * a.px_per_mm))); light = math.radians(55); ci = 0; last = None; n = 0
for x, y, c in pe.read(os.path.join(a.dir, 'design.dst')).stitches:
    c &= 0xFF; p = ((x + shift[0]) * S, (y + shift[1]) * S)
    if c in (pe.COLOR_CHANGE, pe.STOP): ci += 1; last = None
    elif c in (pe.TRIM, pe.JUMP): last = None if c == pe.TRIM or last is None or math.hypot(p[0] - last[0], p[1] - last[1]) > 30 * S else last
    elif c == pe.STITCH:
        if last is not None:
            base = np.array(cols[min(ci, len(cols) - 1)], float); ang = math.atan2(-(p[1] - last[1]), p[0] - last[0])
            col = np.clip(base * (0.78 + 0.42 * abs(math.cos(ang - light))) + (22 if base.mean() < 70 else 0), 0, 255)
            ia, ib = (int(round(last[0])), int(round(last[1]))), (int(round(p[0])), int(round(p[1])))
            cv2.line(img, ia, ib, tuple(int(v) for v in col * 0.45), tw + 3, cv2.LINE_AA); cv2.line(img, ia, ib, tuple(int(v) for v in col), tw, cv2.LINE_AA)
            cv2.line(img, ia, ib, tuple(int(v) for v in np.clip(col * 1.18 + 10, 0, 255)), max(1, tw // 3), cv2.LINE_AA)
            cv2.circle(img, ib, max(1, tw // 3), tuple(int(v) for v in col * 0.35), -1, cv2.LINE_AA); n += 1
        last = p
img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
cv2.imwrite(a.out + '_whole.jpg', cv2.resize(img, (int(W * 2400 / H), 2400), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 88])
for name, x0, y0, x1, y1 in a.box:
    x0, y0, x1, y1 = float(x0), float(y0), float(x1), float(y1)
    cv2.imwrite(f'{a.out}_{name}.jpg', img[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)], [cv2.IMWRITE_JPEG_QUALITY, 88])
print(n, 'stitches drawn', img.shape)
