"""Read the DST Ink/Stitch wrote, count it, and draw it with the same renderer and crops as the first run."""
import os, sys, json, math
import numpy as np, cv2
here = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.join(here, '..')); sys.path.insert(0, '.')
import pyembroidery as pe
import render
lbl = render.lbl; H, W = lbl.shape
pat = pe.read(os.path.join(here, 'eagle_v2_inkstitch.dst'))
ORDER = [2, 4, 3, 6, 1, 5]; NAMES = {2: '녹색', 4: '크림', 3: '금색', 6: '적갈색', 1: '검정', 5: '차콜'}
pts = np.array([(x, y) for x, y, c in pat.stitches if c & 0xFF == pe.STITCH], float)
ys, xs = np.where(lbl != 0)
shift = np.array([(xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2]) - (pts.min(0) + pts.max(0)) / 2
cmds = []; ci = 0; stats = {c: dict(stitches=0, trims=0) for c in ORDER}; last = None; pending = False; lens = []
for x, y, c in pat.stitches:
    c &= 0xFF; p = (x + shift[0], y + shift[1])
    if c == pe.COLOR_CHANGE or c == pe.STOP:
        ci += 1; cmds.append(('trim', None, None)); cmds.append(('color', ORDER[min(ci, 5)], None)); last = None; pending = False
    elif c == pe.TRIM: pending = True
    elif c == pe.JUMP:
        if last is not None and math.hypot(p[0] - last[0], p[1] - last[1]) > 30: pending = True
    elif c == pe.STITCH:
        if last is not None and (pending or math.hypot(p[0] - last[0], p[1] - last[1]) > 121):
            cmds.append(('trim', None, None)); stats[ORDER[min(ci, 5)]]['trims'] += 1; last = None
        pending = False
        if last is not None: lens.append(math.hypot(p[0] - last[0], p[1] - last[1]) / 10)
        cmds.append(('st', p, 'top')); stats[ORDER[min(ci, 5)]]['stitches'] += 1; last = p
lens = np.array(lens)
summary = dict(total=sum(s['stitches'] for s in stats.values()), trims=sum(s['trims'] for s in stats.values()), color_changes=ci,
               colors=[dict(name=NAMES[c], **stats[c]) for c in ORDER],
               stitch_len_mm=dict(median=round(float(np.median(lens)), 2), max=round(float(lens.max()), 2), under_1mm=int((lens < 1).sum()), over_7mm=int((lens > 7).sum())),
               size_mm=[round(float(np.ptp(pts[:, 0])) / 10, 1), round(float(np.ptp(pts[:, 1])) / 10, 1)])
summary['minutes_at_750'] = round(summary['total'] / 750, 1)
json.dump(summary, open(os.path.join(here, 'stitches_v2.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(summary, ensure_ascii=False))
out = os.path.join(here, 'out'); os.makedirs(out, exist_ok=True)
S = render.S
full = render.draw(cmds, S)
render.save(os.path.join(out, 'full_24ppm.jpg'), full, 92)
render.save(os.path.join(out, 'full_view.jpg'), cv2.resize(full, None, fx=0.42, fy=0.42, interpolation=cv2.INTER_AREA), 90)
CROPS = {'face': (600, 150, 1130, 520), 'belt': (560, 1170, 1040, 1520), 'hand': (170, 1430, 660, 1790),
         'slash': (1130, 170, 1570, 540), 'sleeve': (130, 760, 620, 1130), 'tail': (640, 1380, 1040, 1830)}
for nm, (x0, y0, x1, y1) in CROPS.items():
    render.save(os.path.join(out, f'zoom_{nm}.jpg'), full[int(y0 * S):int(y1 * S), int(x0 * S):int(x1 * S)], 92)
render.save(os.path.join(out, 'thread_eye.jpg'), render.draw(cmds, 6.0, 'thread', (690, 180, 940, 330)), 92)
# the first run, same extra crop
old = cv2.cvtColor(cv2.imread('out/full_24ppm.jpg'), cv2.COLOR_BGR2RGB)
x0, y0, x1, y1 = CROPS['tail']; render.save('out/zoom_tail.jpg', old[int(y0 * S):int(y1 * S), int(x0 * S):int(x1 * S)], 92)
