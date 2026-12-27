"""The gate for every change: all test pictures at once, not one picture by eye.
  python all_check.py <dir with one punch.py output folder per picture> [baseline.json]
Per picture, from design.svg and art.npy: holes (bare cloth where thread should be: drawn area that no planned object covers,
hole_min_mm2 or more of it in the part of the drawing that can be sewn at all; curves are followed along themselves, a column
that laps itself counts where it lies twice, a run line stands for run_max_width_mm), clipped tips (as much bare drawing of
which less than that could be sewn: the tip of a thorn, a hair - or a thin skin on the rim beside one object, the corner of
a stroke end that its column stops a thread short of - the silhouette is blunter there), narrow fills (the part of
every fill that is narrower than fill_narrow_part_mm: tatami where a satin belongs) and fills without room (fills in which
no disc of fill_min_width_mm fits anywhere: a shape that narrow is satin, not tatami), how satin
column ends meet (tucked under another column / lapped: lying on one that is tucked under it / butted / open), stub columns,
leftover patches, leftovers the planner itself left unsewn, and run lines that go on from the end of a satin to a tip
(a few belong to lashes and whiskers; many of them are hairs sticking out of every pointed end - no other number shows that).
For a picture in one colour of thread: one_colour_mixed_mm2, the area sewn in the other texture than most of it (satin
columns in a tatami figure, fills in a satin one). One colour is one surface: a patchwork of satin and tatami in it is the
fault of choosing the stitch by local width, and no other number shows it (holes and column ends were fine when it happened).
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
        cov = np.zeros((H, W), bool); ids = np.zeros((H, W), np.int32)
        for k_, o in enumerate(objs, 1): m_ = rc.mask_of(o, H, W, ppm, rc.RULES['run_max_width_mm']['value']); cov |= m_; ids[m_] = k_      # a run line stands for a line as wide as a run line may be drawn for (ink further from it than that is a hole)
        _, hole, clip, a = rc.holes_of(art, cov, ppm, ids); big = a[hole]
        thin = 0.0; noroom = 0; noroom_mm2 = 0.0; rr = max(1, int(round(rc.RULES['fill_narrow_part_mm']['value'] * ppm / 2))); el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * rr + 1, 2 * rr + 1)); room = rc.RULES['fill_min_width_mm']['value'] * ppm / 2
        for o in objs:                                               # the part of a fill that no disc as wide as the narrowest part of a fill fits into; and the fills no disc of the narrowest fill fits into at all
            if o['kind'] != 'fill': continue
            m = rc.mask_of(o, H, W, ppm).astype(np.uint8); nar = cv2.morphologyEx((m & ~cv2.morphologyEx(m, cv2.MORPH_OPEN, el)), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); thin += float(nar.sum()) / ppm ** 2
            if m.any() and float(cv2.distanceTransform(np.pad(m, 1), cv2.DIST_L2, 5).max()) < room: noroom += 1; noroom_mm2 += float(m.sum()) / ppm ** 2
        mixed = 0.0
        if len({o['col'] for o in objs}) == 1:                       # one colour of thread: how much of it is sewn in the other texture
            tex = {k: np.zeros((H, W), bool) for k in ('fill', 'satin')}
            for o in objs:
                if o['kind'] in tex: tex[o['kind']] |= rc.mask_of(o, H, W, ppm)
            mixed = min(float(tex['fill'].sum()), float(tex['satin'].sum())) / ppm ** 2
        ends = rc.satin_ends(objs, Wmm, Hmm, 12); e = collections.Counter(); cols = stubs = 0
        for v in ends.values():
            e.update(v['ends']); cols += v['columns']; stubs += v['stubs']
        p = json.load(open(d + 'plan.json')); st = p.get('strokes', {})
        out.append(dict(name=n, art_mm2=round(float(art.sum()) / ppm ** 2), holes=int(len(big)), holes_mm2=round(float(big.sum()), 1), biggest=round(float(big.max()), 1) if len(big) else 0,
                        clipped=int(clip.sum()), clipped_mm2=round(float(a[clip].sum()), 1), narrow_fill_mm2=round(thin, 1), fills_no_room=noroom, fills_no_room_mm2=round(noroom_mm2, 1),
                        columns=cols, butted=e['butted'], tucked=e['tucked'], lapped=e['lapped'], open=e['open'], stubs=stubs,
                        patches=sum(v.get('blobs', 0) + v.get('pocket_fills', 0) for v in st.values()), left_out=sum(v.get('left_out', 0) for v in st.values()),
                        corners_met=sum(v.get('corners_met', 0) for v in st.values()), through=sum(v.get('junctions_through', 0) for v in st.values()),
                        tip_runs=sum(v.get('tips_run', 0) for v in st.values()), one_colour_mixed_mm2=round(mixed)))
        print(out[-1], flush=True)
    except Exception as ex: print('ERR', n, ex, flush=True)
json.dump(out, open(R + '/all_check.json', 'w'), indent=1)
S = lambda k: sum(r[k] for r in out)
print(f"{len(out)} pictures | holes {S('holes')} ({S('holes_mm2'):.0f} mm2) in {sum(r['holes'] > 0 for r in out)} pictures, clipped tips {S('clipped')} ({S('clipped_mm2'):.0f} mm2) | fills without room {S('fills_no_room')} ({S('fills_no_room_mm2'):.0f} mm2), narrow parts of fills {S('narrow_fill_mm2'):.0f} mm2 | satin columns {S('columns')}: butted ends {S('butted')}, stubs {S('stubs')} | leftover patches {S('patches')}, left unsewn {S('left_out')} | run lines to tips {S('tip_runs')} | one colour in two textures {S('one_colour_mixed_mm2')} mm2 in {sum(r['one_colour_mixed_mm2'] > 0 for r in out)} pictures")
if len(sys.argv) > 2:
    base = {r['name']: r for r in json.load(open(sys.argv[2]))}; worse = []
    for r in out:
        b = base.get(r['name'])
        if b: worse += [f"{r['name']}: {k} {b[k]} -> {r[k]}" for k in ('holes', 'butted', 'stubs', 'left_out', 'tip_runs', 'one_colour_mixed_mm2') if k in b and r[k] > b[k]]
    for w in worse: print('WORSE', w)
    sys.exit(1 if worse else 0)
