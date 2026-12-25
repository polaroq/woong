"""Run the vector tool over every picture in the test set and check each result against its picture.

usage: python run_testset.py <testset_dir> <out_dir>
For each picture: layers.svg / labels.png / report.json (from vectorize.py) plus a check that needs no knowledge of the picture:
  lost_mm2   area where the flat colour we chose is clearly not the colour drawn (dE > 22), away from edges
  lost_spots separate places of at least 0.5 mm2 where that happens (a dropped accent colour shows up here)
Writes <out_dir>/summary.json."""
import json, os, sys
import numpy as np, cv2
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vectorize as V

def check(path, out_dir, mm):
    bgr, fg, src, _ = V.load(path, mm); lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32)
    flat = cv2.cvtColor(cv2.imread(os.path.join(out_dir, 'labels.png'))[:, :, :3], cv2.COLOR_BGR2LAB).astype(np.float32)
    sewn = cv2.imread(os.path.join(out_dir, 'labels.png'), cv2.IMREAD_UNCHANGED)[:, :, 3] > 0
    bad = (np.linalg.norm(lab - flat, axis=2) > 22) & fg & sewn
    w = 3 + 2 * int(np.ceil(max(V.PPM / src - 1, 0)))
    bad = ndi.binary_opening(bad, np.ones((w, w)))                 # a rim of blended edge pixels is not a lost colour
    cc, k = ndi.label(bad); sizes = ndi.sum(bad, cc, range(1, k + 1)) / V.PPM ** 2 if k else np.array([])
    cv2.imwrite(os.path.join(out_dir, 'lost.png'), (bad * 255).astype(np.uint8))
    return round(float(sizes[sizes >= 0.5].sum()), 1), int((sizes >= 0.5).sum())

if __name__ == '__main__':
    ts, out = sys.argv[1], sys.argv[2]; rows = []
    for it in json.load(open(os.path.join(ts, 'manifest.json'))):
        o = os.path.join(out, it['id']); t = V.run(os.path.join(ts, it['file']), o, it['mm'])
        lost, spots = check(os.path.join(ts, it['file']), o, it['mm'])
        thin = sum(x['area_mm2'] for x in t['layers'] if x['kind'] == 'line-like')
        rows.append(dict(id=it['id'], kind=it['kind'], mm=it['mm'], colors=t['colors'], nodes=t['nodes'], art_mm2=t['art_mm2'], misfit_mm2=t['misfit_mm2'], source_px_per_mm=t['source_px_per_mm'],
                         lost_mm2=lost, lost_spots=spots, seconds=t['seconds'], palette=[x['color'] for x in t['layers']]))
        print(f"{it['id']:22s} {t['colors']} colours {t['nodes']:5d} nodes  misfit {t['misfit_mm2']:6.1f}  lost {lost:6.1f} mm2 in {spots} spots  {t['seconds']} s", flush=True)
    json.dump(rows, open(os.path.join(out, 'summary.json'), 'w'), indent=1)
