"""The gate for every change: all test pictures at once, not one picture by eye.
  python all_check.py <dir with one punch.py output folder per picture> [baseline.json]
Per picture, from design.svg and art.npy: holes (drawn area no planned object covers, pieces of 0.3 mm2 or more; curves are
followed along themselves, a column that laps itself counts where it lies twice, a run line stands for run_max_width_mm), how satin
column ends meet (tucked under another column / lapped: lying on one that is tucked under it / butted / open), stub columns,
leftover patches, leftovers the planner itself left unsewn, and run lines that go on from the end of a satin to a tip
(a few belong to lashes and whiskers; many of them are hairs sticking out of every pointed end - no other number shows that).
With a baseline: lists every picture that got worse and exits 1."""
import sys, os, json, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, result_check as rc
from scipy import ndimage as ndi
R = sys.argv[1]; out = []
for d in sorted(glob.glob(R + '/*/')):
    n = os.path.basename(d[:-1])
    try:
        objs, Wmm, Hmm = rc.read(d + 'design.svg'); art = np.load(d + 'art.npy'); H, W = art.shape; ppm = W / Wmm
        cov = np.zeros((H, W), bool)
        for o in objs: cov |= rc.mask_of(o, H, W, ppm, rc.RULES['run_max_width_mm']['value'])      # a run line stands for a line as wide as a run line may be drawn for (ink further from it than that is a hole)
        cov = ndi.binary_dilation(cov, iterations=max(int(0.15 * ppm), 1))                    # a thread is about 0.4 mm wide; pull compensation adds more
        hole = art & ~cov; cc, k = ndi.label(hole); sz = np.bincount(cc.ravel())[1:] / ppm ** 2; big = sz[sz >= rc.RULES['hole_min_mm2']['value']]
        ends = rc.satin_ends(objs, Wmm, Hmm, 12); e = collections.Counter(); cols = stubs = 0
        for v in ends.values():
            e.update(v['ends']); cols += v['columns']; stubs += v['stubs']
        p = json.load(open(d + 'plan.json')); st = p.get('strokes', {})
        out.append(dict(name=n, art_mm2=round(float(art.sum()) / ppm ** 2), holes=int(len(big)), holes_mm2=round(float(big.sum()), 1), biggest=round(float(big.max()), 1) if len(big) else 0,
                        columns=cols, butted=e['butted'], tucked=e['tucked'], lapped=e['lapped'], open=e['open'], stubs=stubs,
                        patches=sum(v.get('blobs', 0) + v.get('pocket_fills', 0) for v in st.values()), left_out=sum(v.get('left_out', 0) for v in st.values()),
                        corners_met=sum(v.get('corners_met', 0) for v in st.values()), through=sum(v.get('junctions_through', 0) for v in st.values()),
                        tip_runs=sum(v.get('tips_run', 0) for v in st.values())))
        print(out[-1], flush=True)
    except Exception as ex: print('ERR', n, ex, flush=True)
json.dump(out, open(R + '/all_check.json', 'w'), indent=1)
S = lambda k: sum(r[k] for r in out)
print(f"{len(out)} pictures | holes {S('holes')} ({S('holes_mm2'):.0f} mm2) in {sum(r['holes'] > 0 for r in out)} pictures | satin columns {S('columns')}: butted ends {S('butted')}, stubs {S('stubs')} | leftover patches {S('patches')}, left unsewn {S('left_out')} | run lines to tips {S('tip_runs')}")
if len(sys.argv) > 2:
    base = {r['name']: r for r in json.load(open(sys.argv[2]))}; worse = []
    for r in out:
        b = base.get(r['name'])
        if b: worse += [f"{r['name']}: {k} {b[k]} -> {r[k]}" for k in ('holes', 'butted', 'stubs', 'left_out', 'tip_runs') if k in b and r[k] > b[k]]
    for w in worse: print('WORSE', w)
    sys.exit(1 if worse else 0)
