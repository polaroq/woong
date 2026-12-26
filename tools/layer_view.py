"""Show an object plan layer by layer: what is added at each step and whether it is fill (tatami) or satin.
  python layer_view.py <picture> <dir with pieces.json, pieces.npy, art.npy> <object_plan.json> <out.jpg>"""
import json, sys
import cv2, numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont

PPM = 10; PAPER = (236, 233, 226); FONT = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
TYPE_KO = {'fill': '타타미', 'satin_band': '사틴', 'split_satin': '분할 사틴', 'strokes': '사틴(길이 따라)', 'blob': '사틴'}
BLUE, RED, DARK = (40, 120, 200), (225, 50, 50), (70, 70, 70)

def hexrgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))

def hatch(shape, ang_deg, gap_mm, w_mm):
    H, W = shape; a = np.deg2rad(ang_deg); yy, xx = np.mgrid[0:H, 0:W]
    return ((xx * np.sin(a) + yy * np.cos(a)) % (gap_mm * PPM)) < w_mm * PPM

def main(picture, snap, plan_path, out):
    P = json.load(open(f'{snap}/pieces.json')); L = np.load(f'{snap}/pieces.npy'); art = np.load(f'{snap}/art.npy'); H, W = L.shape
    info = {p['id']: p for p in P['pieces']}; plan = json.load(open(plan_path)); line_rgb = hexrgb(P['line_colour'])
    colour_ids = [i for i, p in info.items() if p['role'] == 'colour piece']
    _, (iy, ix) = ndi.distance_transform_edt(~np.isin(L, colour_ids), return_indices=True); near = L[iy, ix]      # the colour piece each pixel is drawn on or around
    used_dark = set(i for o in plan['objects'] for i in o['pieces'] if info[i]['role'] != 'colour piece')
    steps = {}
    for o in plan['objects']: steps.setdefault(o['layer'], []).append(o)
    cum = np.full((H, W, 3), PAPER, np.uint8); tmap = cum.copy(); panels = []
    def lighten(rgb, k=0.35): return tuple(int(v + (255 - v) * k) for v in rgb)
    line_layer = plan.get('line_work', {}).get('layer', 10 ** 6); done = [False]
    def draw_lines():
        done[0] = True
        lines = art & (L == 0) | (art & np.isin(L, [i for i, p in info.items() if p['role'] != 'colour piece' and i not in used_dark]) & (tmap == np.array(PAPER)).all(2))
        prev = (cum * 0.45 + np.array(PAPER) * 0.55).astype(np.uint8); cum[lines] = line_rgb; tmap[lines] = DARK
        pan = prev.copy(); pan[lines] = line_rgb; panels.append((pan, f'{len(panels) + 1}. 선·테두리', '사틴(가는 선은 러닝)', DARK))
    for layer in sorted(steps):
        if layer > line_layer and not done[0]: draw_lines()
        n = len(panels) + 1
        prev = (cum * 0.45 + np.array(PAPER) * 0.55).astype(np.uint8); new = np.zeros((H, W), bool); cap = []
        for o in steps[layer]:
            cids = [i for i in o['pieces'] if info[i]['role'] == 'colour piece']
            if o.get('base') == 'line_colour':
                m = art & np.isin(near, cids) & ~np.isin(L, o.get('knocked_out_by', [])); rgb = line_rgb
                cum[m] = rgb; cum[m & hatch((H, W), o['direction'], 1.4, 0.22)] = lighten(rgb); tmap[m] = BLUE
            elif o['type'] == 'fill':
                m = (art & np.isin(near, cids) & ~np.isin(L, list(used_dark))) if cids else np.isin(L, o['pieces']); rgb = hexrgb(info[o['pieces'][0]]['colour'])
                cum[m] = rgb; cum[m & hatch((H, W), o['direction'], 1.4, 0.22)] = lighten(rgb); tmap[m] = BLUE
            else:
                ids = list(o['pieces'])
                if o.get('with_dark_shapes_on'): ids += [i for i, p in info.items() if p['role'] != 'colour piece' and i not in used_dark]
                m = np.zeros((H, W), bool)
                for i in ids:
                    q = L == i
                    if not q.any(): continue
                    if o.get('with_dark_shapes_on') and info[i]['role'] != 'colour piece' and i not in o['pieces']:
                        ys, xs = np.nonzero(q); host = near[ys[0], xs[0]]
                        w = o['with_dark_shapes_on']; names = None if w is True else set(w if isinstance(w, list) else [w])      # true: on any plain fill object; or the names of the fill objects
                        if not any(host in f['pieces'] and f['type'] == 'fill' and not f.get('base') and (names is None or f['name'] in names) for f in plan['objects']): continue
                    rgb = hexrgb(info[i]['colour']); ys, xs = np.nonzero(q)
                    (_, (ra, rb), ang) = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32)); long_ang = -(ang if ra >= rb else ang + 90)
                    across = o['direction'] == 'across'
                    cum[q] = rgb; cum[q & hatch((H, W), long_ang + (90 if across else 0), 0.7, 0.2)] = lighten(rgb, 0.45); m |= q
                tmap[m] = RED
            new |= m
            d = o['direction']; cap.append((o['name_ko'], TYPE_KO[o['type']] + (f' {d}°' if isinstance(d, (int, float)) else (' · 가로질러' if d == 'across' and o['type'] != 'strokes' else ''))))
        pan = prev.copy(); pan[new] = cum[new]
        names = ' / '.join(c[0] for c in cap); kinds = ' / '.join(dict.fromkeys(c[1] for c in cap))
        panels.append((pan, f'{n}. {names}', kinds, BLUE if 'tatami' in kinds or '타타미' in kinds else RED))
    if not done[0]: draw_lines()
    panels.append((cum.copy(), '완성 모습', '', None)); panels.append((tmap, '종류 지도', '파랑=타타미  빨강=사틴  회색=선·테두리', None))
    src = cv2.cvtColor(cv2.imread(picture, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA); a = src[..., 3:4] / 255.0
    src = (src[..., :3] * a + np.array(PAPER) * (1 - a)).astype(np.uint8); src = cv2.resize(src, (W, H), interpolation=cv2.INTER_AREA); panels.append((src, '원본', '', None))
    cols, s = 4, 0.36; pw, ph = int(W * s), int(H * s); ch = 86; rows = -(-len(panels) // cols)
    sheet = Image.new('RGB', (cols * (pw + 14) + 14, rows * (ph + ch + 14) + 14), 'white'); dr = ImageDraw.Draw(sheet)
    f1, f2 = ImageFont.truetype(FONT, 25), ImageFont.truetype(FONT, 23)
    for k, (im, t1, t2, col) in enumerate(panels):
        x, y = 14 + (k % cols) * (pw + 14), 14 + (k // cols) * (ph + ch + 14)
        sheet.paste(Image.fromarray(cv2.resize(im, (pw, ph), interpolation=cv2.INTER_AREA)), (x, y + ch))
        while dr.textlength(t1, font=f1) > pw and len(t1) > 8: t1 = t1[:-2]
        while dr.textlength(t2, font=f2) > pw and len(t2) > 8: t2 = t2[:-2]
        dr.text((x, y + 6), t1, font=f1, fill='black'); dr.text((x, y + 44), t2, font=f2, fill=col or (90, 90, 90))
    sheet.save(out, quality=88); print(len(panels), 'panels', sheet.size)

if __name__ == '__main__': main(*sys.argv[1:5])
