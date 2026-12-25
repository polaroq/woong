"""Step 7 (object plan) and a dry-run of steps 8-10 for the eagle mascot.
Reads labels.npy from analyze.py. Writes plan.json and figures/1x_*.png.
Nothing here writes a machine file: stitches are estimated, not generated."""
import json
import numpy as np, cv2
from scipy import ndimage as ndi
from skimage.morphology import skeletonize

PPM = 10.0
lbl = np.load('labels.npy'); H, W = lbl.shape
BG, BLACK, GREEN, GOLD, CREAM, CHAR, RUST = range(7)
RGB = {BLACK: (31, 29, 32), GREEN: (55, 89, 70), GOLD: (225, 164, 49), CREAM: (226, 199, 162), CHAR: (62, 60, 69), RUST: (154, 79, 53)}
mm2 = 1 / PPM ** 2
def ell(d_mm):
    r = max(1, int(round(d_mm * PPM / 2))); return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
def opened(m, d): return cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, ell(d)).astype(bool)
def closed(m, d): return cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, ell(d)).astype(bool)
def grown(m, d): return cv2.dilate(m.astype(np.uint8), ell(2 * d)).astype(bool)   # grow by d mm
def widths(m):
    """median and max local width (mm) of a mask, measured on its skeleton"""
    if not m.any(): return 0, 0, 0
    dt = ndi.distance_transform_edt(m); sk = skeletonize(m)
    v = dt[sk] * 2 / PPM
    return float(np.median(v)), float(v.max()), float(sk.sum()) / PPM * 1.12

# ---- semantic split of black: feathers (head, hands) vs uniform (gi, belt)
nonblack = (lbl != BLACK) & (lbl != BG)
idx = ndi.distance_transform_edt(~nonblack, return_distances=False, return_indices=True)
near = lbl[idx[0], idx[1]]
blk = lbl == BLACK
fblk = blk & np.isin(near, [CREAM, CHAR])
gblk = blk & ~fblk

# ---- green pieces -> panels (ids are the connected components seen in explore2.py)
cc, n = ndi.label(lbl == GREEN)
PANELS = {
    'body_L':  dict(ko='왼쪽 몸판·소매',  ids=[7],          kind='tatami', angle=60),
    'body_R':  dict(ko='오른쪽 몸판·소매', ids=[9],          kind='tatami', angle=120),
    'leg_L':   dict(ko='왼쪽 다리',       ids=[21],         kind='tatami', angle=150),
    'leg_R':   dict(ko='오른쪽 다리',     ids=[20],         kind='tatami', angle=30),
    'cuff':    dict(ko='소매 끝단',       ids=[11, 12],     kind='tatami', angle=90),
    'lapel_L': dict(ko='아래쪽 깃(4줄)',   ids=[1, 2, 4, 5], kind='satin'),
    'lapel_R': dict(ko='위쪽 깃(3줄)',     ids=[3, 6, 8],    kind='satin'),
}
used = sum((p['ids'] for p in PANELS.values()), [])
PANELS['skirt'] = dict(ko='허리 아래 자락', ids=[i for i in range(1, n + 1) if i not in used], kind='tatami', angle=0)

plan = {'panels': {}, 'measures': {}}
green_base = np.zeros((H, W), bool)
panel_of = np.zeros((H, W), np.uint8)
wide_gblk = opened(gblk, 3.0)              # black wide enough to get its own hole
for k, (name, p) in enumerate(PANELS.items(), 1):
    m = np.isin(cc, p['ids'])
    # the fill runs under black lines narrower than 3 mm, and 0.5 mm under everything else black
    base = (closed(m, 3.0) & (m | (gblk & ~wide_gblk))) | (grown(m, 0.5) & (m | gblk)) | m
    base &= ~(green_base)
    green_base |= base; panel_of[base] = k
    med, mx, ln = widths(m)
    plan['panels'][name] = dict(ko=p['ko'], kind=p['kind'], angle=p.get('angle'), drawn_mm2=round(float(m.sum()) * mm2),
                                base_mm2=round(float(base.sum()) * mm2), median_w=round(med, 1), max_w=round(mx, 1),
                                pieces=len(p['ids']), skeleton_len=round(ln))
    p['base'] = base

# ---- per-piece widths that drive stitch-type calls
def piece_report(mask, label):
    c2, n2 = ndi.label(mask); out = []
    for i in range(1, n2 + 1):
        m = c2 == i; a = float(m.sum()) * mm2
        if a < 15: continue
        med, mx, ln = widths(m); ys, xs = np.where(m)
        out.append(dict(area=round(a), median_w=round(med, 1), max_w=round(mx, 1), len=round(ln), cx=int(xs.mean()), cy=int(ys.mean())))
    plan['measures'][label] = sorted(out, key=lambda d: -d['area'])
for nm, c in (('gold', GOLD), ('cream', CREAM), ('rust', RUST), ('charcoal', CHAR)):
    piece_report(lbl == c, nm)
for nm in ('lapel_L', 'lapel_R', 'cuff'):
    piece_report(np.isin(cc, PANELS[nm]['ids']), nm)
# outer contour: black within 3.5 mm of the background
outer = blk & grown(lbl == BG, 3.5)
med, mx, ln = widths(outer); plan['measures']['outer_outline'] = dict(median_w=round(med, 1), max_w=round(mx, 1))

# ---- black, as it will be sewn: width classes
def classes(mask):
    core = opened(mask, 7.0); tat = core.copy()
    for _ in range(15): tat = cv2.dilate(tat.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & mask
    sat = opened(mask, 1.2) & mask & ~tat
    for _ in range(4): sat = cv2.dilate(sat.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & mask & ~tat
    return mask & ~tat & ~sat, sat, tat
# feather black is laid as one base under the charcoal highlights
fbase = fblk | (lbl == CHAR)
f_run, f_sat, f_tat = classes(fbase)
g_run, g_sat, g_tat = classes(gblk)

# ---- stitch estimates (starting values: rows 0.4 mm Wilcom-style, 4 mm stitch; satin 0.4 mm)
TAT = (1.25, 1.94)      # stitches per mm^2: geometric low, Coats rule-of-thumb high
SAT = 5.0               # stitches per mm of column
def est_tatami(mask, underlay=True):
    a = float(mask.sum()) * mm2
    per = float((mask & ~cv2.erode(mask.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)).sum()) / PPM
    u = (a / (1.2 * 3.0) + per / 2.5) if underlay else 0
    return a * TAT[0] + u, a * TAT[1] + u
def est_satin(mask, on_fill=False):
    med, mx, ln = widths(mask)
    u = ln / 2.5 * (1 if (on_fill or med < 2.5) else 2)
    return ln * SAT + u, ln * SAT * 1.1 + u, ln
def est_run(mask):
    _, _, ln = widths(mask); return ln / 2.5 * 3

rows = []
def add(stop, name, lo, hi, note=''):
    rows.append(dict(stop=stop, name=name, lo=round(lo), hi=round(hi), note=note))
gt = np.zeros((H, W), bool)
for nm, p in PANELS.items():
    if p['kind'] == 'tatami': gt |= p['base']
lo, hi = est_tatami(gt); add('1 녹색', '도복 다다미 면', lo, hi)
lap = PANELS['lapel_L']['base'] | PANELS['lapel_R']['base']
lo, hi, ln = est_satin(np.isin(cc, PANELS['lapel_L']['ids'] + PANELS['lapel_R']['ids'])); add('1 녹색', '깃 사틴 7줄', lo, hi, f'{ln:.0f} mm')
cr_run, cr_sat, cr_tat = classes(lbl == CREAM)
lo, hi, ln = est_satin((lbl == CREAM) & ~cr_run); add('2 크림', '깃털·부리 사틴', lo, hi, f'{ln:.0f} mm')
add('2 크림', '가는 끝 런닝', est_run(cr_run), est_run(cr_run))
lo, hi, ln = est_satin(lbl == GOLD); add('3 금색', '띠 사틴(꼬리는 분할 사틴), 눈', lo, hi, f'{ln:.0f} mm')
lo, hi, ln = est_satin(lbl == RUST); add('4 적갈색', '빗금 2개 사틴', lo, hi, f'{ln:.0f} mm')
lo, hi = est_tatami(f_tat | g_tat); add('5 검정', '넓은 면 다다미', lo, hi)
lo, hi, ln = est_satin(f_sat | g_sat, on_fill=False); add('5 검정', '윤곽·주름 사틴', lo, hi, f'{ln:.0f} mm')
add('5 검정', '가는 선 3중 런닝', est_run(f_run | g_run), est_run(f_run | g_run))
lo, hi, ln = est_satin(lbl == CHAR, on_fill=True); add('6 차콜', '깃털 하이라이트 사틴', lo, hi, f'{ln:.0f} mm')
plan['stitches'] = rows
plan['total'] = dict(lo=sum(r['lo'] for r in rows), hi=sum(r['hi'] for r in rows))

# ---- how many thread layers end up on each spot
layers = np.zeros((H, W), np.uint8)
layers += green_base
layers += (lbl == GOLD); layers += (lbl == CREAM); layers += (lbl == RUST)
layers += grown(blk | (lbl == CHAR), 0.0) if False else (fbase | gblk)
layers += (lbl == CHAR)
des = lbl != BG
plan['layers'] = {str(i): round(float(((layers == i) & des).sum()) / float(des.sum()), 3) for i in (1, 2, 3)}
plan['black'] = dict(feather_mm2=round(float(fblk.sum()) * mm2), uniform_mm2=round(float(gblk.sum()) * mm2),
                     uniform_wide_share=round(float(wide_gblk.sum()) / float(gblk.sum()), 3),
                     tatami_mm2=round(float((f_tat | g_tat).sum()) * mm2), satin_mm2=round(float((f_sat | g_sat).sum()) * mm2),
                     run_mm2=round(float((f_run | g_run).sum()) * mm2))
plan['green_base_mm2'] = round(float(green_base.sum()) * mm2)
plan['green_drawn_mm2'] = round(float((lbl == GREEN).sum()) * mm2)

# ---- trims: clusters of same-colour objects more than 3 mm apart need a trim between them
def clusters(mask):
    return int(ndi.label(grown(mask, 1.5))[1])
plan['clusters'] = dict(green=clusters(lbl == GREEN), cream=clusters(lbl == CREAM), gold=clusters(lbl == GOLD),
                        rust=clusters(lbl == RUST), black=clusters(blk), charcoal=clusters(lbl == CHAR))
json.dump(plan, open('plan.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(plan, ensure_ascii=False, indent=1))

# ---- preview frames: thread-like texture, one frame per colour stop
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def hatch(angle_deg, pitch_mm=0.9):
    t = np.deg2rad(angle_deg)
    u = (-xx * np.sin(t) - yy * np.cos(t)) / (pitch_mm * PPM)      # coordinate across the rows
    return 0.86 + 0.14 * np.cos(2 * np.pi * u)
def sheen(mask):
    dt = ndi.distance_transform_edt(mask)
    return 0.78 + 0.34 * np.clip(dt / (1.3 * PPM), 0, 1)
canvas = np.full((H, W, 3), 246, np.float32)
def paint(mask, color, tex):
    for c in range(3): canvas[..., c][mask] = np.clip(color[c] * tex[mask], 0, 255)
def frame(name):
    out = cv2.resize(canvas.astype(np.uint8), None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'figures/{name}.png', cv2.cvtColor(out, cv2.COLOR_RGB2BGR))
# stop 1 green
for nm, p in PANELS.items():
    if p['kind'] == 'tatami': paint(p['base'], RGB[GREEN], hatch(p['angle']))
    else:
        col = grown(np.isin(cc, p['ids']), 0.25) & p['base']
        paint(p['base'], tuple(c * 0.8 for c in RGB[GREEN]), np.ones((H, W), np.float32))
        paint(col, tuple(min(255, c * 1.12) for c in RGB[GREEN]), sheen(col))
frame('10_stop1_green')
# stop 2 cream
m = lbl == CREAM; paint(m, RGB[CREAM], sheen(m)); frame('11_stop2_cream')
# stop 3 gold: belt pieces get their own direction (across each piece's long axis)
c3, n3 = ndi.label(lbl == GOLD)
for i in range(1, n3 + 1):
    m = c3 == i; ys, xs = np.where(m)
    if len(xs) < 50: paint(m, RGB[GOLD], sheen(m)); continue
    pts = np.stack([xs - xs.mean(), -(ys - ys.mean())], 1)
    w, v = np.linalg.eigh(np.cov(pts.T)); ax = v[:, 1]
    ang = (np.rad2deg(np.arctan2(ax[1], ax[0])) + 90) % 180
    paint(m, RGB[GOLD], hatch(ang, 0.8))
frame('12_stop3_gold')
m = lbl == RUST; paint(m, RGB[RUST], sheen(m)); frame('13_stop4_rust')
# stop 5 black
paint(f_tat, RGB[BLACK], hatch(75) * 1.25); paint(g_tat, RGB[BLACK], hatch(15) * 1.25)
s = f_sat | g_sat | f_run | g_run; paint(s, RGB[BLACK], sheen(s) * 1.15)
frame('14_stop5_black')
m = lbl == CHAR; paint(m, RGB[CHAR], sheen(m) * 1.1); frame('15_stop6_charcoal')

# ---- object-type map of the plan (same legend as figures/03_classes.png)
T = np.full((H, W, 3), 255, np.uint8)
TATC, SATC, RUNC = (205, 205, 205), (67, 147, 195), (214, 96, 77)
T[gt] = TATC; T[f_tat | g_tat] = (150, 150, 150)
T[np.isin(cc, PANELS['lapel_L']['ids'] + PANELS['lapel_R']['ids'])] = SATC
T[(lbl == GOLD) | (lbl == CREAM) | (lbl == RUST)] = SATC
T[f_sat | g_sat] = (33, 102, 172); T[lbl == CHAR] = (146, 197, 222)
T[f_run | g_run | cr_run] = RUNC
cv2.imwrite('figures/16_plan_types.png', cv2.cvtColor(cv2.resize(T, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR))
# ---- layer-count map
L = np.full((H, W, 3), 255, np.uint8)
L[(layers == 1) & des] = (222, 235, 247); L[(layers == 2) & des] = (107, 174, 214); L[(layers >= 3) & des] = (8, 81, 156)
cv2.imwrite('figures/17_layers.png', cv2.cvtColor(cv2.resize(L, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR))
# ---- green base with knock-outs
K = np.full((H, W, 3), 246, np.uint8)
K[green_base] = RGB[GREEN]; K[green_base & blk] = (120, 190, 150)
cv2.imwrite('figures/18_green_base.png', cv2.cvtColor(cv2.resize(K, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR))

# ---- sewing order of the black stop, drawn over a faded final frame
fin = cv2.cvtColor(cv2.imread('figures/15_stop6_charcoal.png'), cv2.COLOR_BGR2RGB).astype(np.float32)
fin = (fin * 0.35 + 255 * 0.65).astype(np.uint8)
ORDER = [(800, 1385), (800, 1010), (330, 1010), (430, 1590), (400, 1860), (1240, 1860), (1200, 1590), (1260, 1050), (790, 330)]
pts = [(int(x / 2), int(y / 2)) for x, y in ORDER]
for a, b in zip(pts, pts[1:]):
    cv2.arrowedLine(fin, a, b, (176, 36, 58), 3, cv2.LINE_AA, tipLength=0.07)
for i, p in enumerate(pts, 1):
    cv2.circle(fin, p, 19, (255, 255, 255), -1, cv2.LINE_AA); cv2.circle(fin, p, 19, (176, 36, 58), 3, cv2.LINE_AA)
    tw = cv2.getTextSize(str(i), cv2.FONT_HERSHEY_SIMPLEX, 0.8, 2)[0][0]
    cv2.putText(fin, str(i), (p[0] - tw // 2, p[1] + 9), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (26, 34, 48), 2, cv2.LINE_AA)
cv2.imwrite('figures/19_black_order.png', cv2.cvtColor(fin, cv2.COLOR_RGB2BGR))

# ---- masks for the stitch generator (stitch.py)
np.savez_compressed('objects.npz', lbl=lbl, panel_of=panel_of, cc=cc, f_tat=f_tat, g_tat=g_tat, f_sat=f_sat, g_sat=g_sat,
                    f_run=f_run, g_run=g_run, cr_run=cr_run, fbase=fbase, gblk=gblk)
json.dump({k: dict(kind=v['kind'], angle=v.get('angle'), ids=v['ids']) for k, v in PANELS.items()}, open('panels.json', 'w'))
