"""Side-by-side sheets (picture | stitch render) for a punch_testset run.  usage: python punch_contact_sheet.py <testset_dir> <out_dir>"""
import json, os, sys, cv2, numpy as np
ts, T = sys.argv[1], sys.argv[2]
man = json.load(open(f'{ts}/manifest.json')); summ = {x['id']: x for x in json.load(open(f'{T}/summary.json'))}
def fit(im, S, bg):
    h, w = im.shape[:2]; s = S / max(h, w); im = cv2.resize(im, (max(1, round(w * s)), max(1, round(h * s))), interpolation=cv2.INTER_AREA)
    c = np.full((S, S, 3), bg, np.uint8); y = (S - im.shape[0]) // 2; x = (S - im.shape[1]) // 2; c[y:y + im.shape[0], x:x + im.shape[1]] = im; return c
def orig(f):
    a = cv2.imread(f, cv2.IMREAD_UNCHANGED)
    if a.ndim == 3 and a.shape[2] == 4: al = a[:, :, 3:4] / 255.; a = (a[:, :, :3] * al + 255 * (1 - al)).astype(np.uint8)
    return a
def sheet(items, cols, S, out):
    cells = []
    for it in items:
        o = orig(f"{ts}/{it['file']}"); bg = [int(v) for v in o[2, 2]]; row = summ[it['id']]; s = row.get('score'); f = f"{T}/{it['id']}/render.jpg"
        cell = np.full((S + 34, 2 * S + 16, 3), 255, np.uint8); cell[:S, :S] = fit(o, S, bg)
        if s and os.path.exists(f): r = cv2.imread(f); cell[:S, S + 8:2 * S + 8] = fit(r, S, [int(v) for v in r[2, 2]])
        txt = f"{it['id']}  {s['stitches']} st  {s['trims']} trims  {s['color_stops']} stops" if s else f"{it['id']}  FAILED"
        cv2.putText(cell, txt, (6, S + 22), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (60, 60, 60), 1, cv2.LINE_AA)
        cv2.rectangle(cell, (0, 0), (cell.shape[1] - 1, cell.shape[0] - 1), (210, 210, 210), 1); cells.append(cell)
    while len(cells) % cols: cells.append(np.full_like(cells[0], 255))
    cv2.imwrite(out, np.vstack([np.hstack(cells[i:i + cols]) for i in range(0, len(cells), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 88]); print(out)
g = lambda k: [m for m in man if m['kind'] == k]
sheet(g('patches'), 3, 300, f'{T}/stitch_sheet_patches.jpg'); sheet(g('mascots'), 2, 460, f'{T}/stitch_sheet_mascots.jpg')
sheet(g('lettering'), 3, 300, f'{T}/stitch_sheet_lettering.jpg'); sheet(g('flash'), 5, 180, f'{T}/stitch_sheet_flash.jpg')
