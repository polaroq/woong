"""Drawn test shapes for the stroke maker (strokes.py): every shape must be covered (rest 0.0), and the shapes with an
expected number of columns must give that number: a corner of the outer edge cuts a stroke, a round bend does not.
  python synth_test.py [shape names]          exits 1 if a shape fails
  SYNTH_OUT=<dir> python synth_test.py        also writes a picture of every shape with its columns and rungs"""
import sys, os, math, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import strokes as ST

def canvas(w=400, h=300): return np.zeros((h, w), np.uint8)
def line(m, a, b, w): cv2.line(m, tuple(int(v) for v in a), tuple(int(v) for v in b), 1, int(w), cv2.LINE_8)
def poly(m, pts): cv2.fillPoly(m, [np.array(pts, np.int32)], 1)
def curve(m, pts, w): cv2.polylines(m, [np.array(pts, np.int32)], False, 1, int(w))

def shapes():
    S = {}
    m = canvas(); line(m, (30, 200), (370, 200), 20); poly(m, [(170, 195), (230, 195), (200, 60)]); S['wedge_on_outline'] = m
    m = canvas(); line(m, (30, 200), (370, 200), 20); line(m, (200, 200), (200, 50), 20); S['T_equal'] = m
    m = canvas(); line(m, (30, 200), (370, 200), 24); line(m, (200, 200), (200, 50), 10); S['T_thin_branch'] = m
    m = canvas(); line(m, (30, 200), (370, 200), 20); poly(m, [(120, 192), (250, 192), (330, 150), (240, 175)]); S['thorn_oblique'] = m
    m = canvas(); line(m, (40, 40), (360, 260), 20); line(m, (40, 260), (360, 40), 20); S['X'] = m
    m = canvas(); line(m, (200, 150), (200, 280), 20); line(m, (200, 150), (80, 40), 20); line(m, (200, 150), (320, 40), 20); S['Y'] = m
    m = canvas(); line(m, (60, 60), (60, 240), 22); line(m, (60, 240), (340, 240), 22); S['L_90'] = m
    m = canvas(); line(m, (60, 60), (200, 250), 22); line(m, (200, 250), (340, 60), 22); S['V_acute'] = m
    m = canvas(400, 400)
    for a in range(0, 360, 72): line(m, (200, 200), (200 + 160 * math.cos(math.radians(a)), 200 + 160 * math.sin(math.radians(a))), 18)
    S['star5'] = m
    m = canvas(400, 400); cv2.circle(m, (200, 200), 120, 1, 20); poly(m, [(200, 85), (200, 140), (290, 200), (250, 130)]); S['ring_wedge'] = m
    m = canvas(600, 400); pts = [(40 + i * 5, 300 - 180 * math.sin(i / 104 * math.pi)) for i in range(105)]; curve(m, pts, 20)
    for i in (20, 34, 48, 62, 76):
        x, y = pts[i]; x2, y2 = pts[i + 2]; t = np.array([x2 - x, y2 - y]); t /= np.hypot(*t); n = np.array([t[1], -t[0]]) * -1
        poly(m, [(x - t[0] * 22, y - t[1] * 22), (x + t[0] * 22, y + t[1] * 22), (x + n[0] * 110 + t[0] * 30, y + n[1] * 110 + t[1] * 30)])
    S['comb_on_curve'] = m
    m = canvas(); line(m, (40, 80), (360, 80), 20); cv2.line(m, (40, 160), (360, 160), 1, 20, cv2.LINE_AA); poly(m, [(40, 230), (360, 222), (360, 238)]); cv2.circle(m, (40, 160), 10, 1, -1); cv2.circle(m, (360, 160), 10, 1, -1); S['ends'] = m
    m = canvas(); cv2.circle(m, (200, 150), 34, 1, -1); line(m, (40, 150), (360, 150), 12); line(m, (200, 150), (300, 40), 12); S['dot_with_lines'] = m
    m = canvas(); line(m, (30, 150), (370, 150), 20); poly(m, [(150, 145), (200, 145), (175, 60)]); poly(m, [(205, 155), (255, 155), (230, 250)]); S['two_sides'] = m
    m = canvas(500, 300); curve(m, [(30, 250), (150, 240), (250, 200), (330, 120), (360, 40)], 20); curve(m, [(250, 200), (330, 190), (420, 200), (470, 230)], 20); S['outline_bends_fold_straight'] = m
    m = canvas(500, 300); line(m, (30, 150), (470, 150), 20); poly(m, [(100, 142), (260, 142), (255, 126), (180, 120)]); S['rim_shadow'] = m
    m = canvas(); line(m, (40, 150), (360, 150), 60); line(m, (360, 150), (360, 40), 14); S['fat_and_thin'] = m
    m = canvas(500, 300); line(m, (30, 200), (470, 200), 22)                       # an outline with three claws: short spikes on its side
    for x in (150, 250, 350): poly(m, [(x - 9, 195), (x + 9, 195), (x + 6, 166)])
    S['claws_on_outline'] = m
    m = canvas(500, 400); poly(m, [(40, 205), (250, 160), (460, 190), (460, 215), (250, 245), (40, 215)]); line(m, (250, 30), (240, 370), 13); S['thin_crosses_fat'] = m      # a fat spindle crossed by a thin line
    m = canvas(); poly(m, [(60, 60), (110, 150), (90, 215), (180, 190), (140, 150)]); S['flared_fin'] = m      # a spike on a flared foot
    m = canvas(); poly(m, [(60, 60), (78, 140), (90, 215), (180, 190), (115, 140)]); S['fin'] = m      # a compact shape with three corners, one side hollow
    m = canvas(600, 300)                                               # a drawing of thin lines with a compact triangle in it
    for y in (60, 100, 140, 180, 220): line(m, (40, y), (420, y + 20), 7)
    line(m, (40, 60), (40, 220), 7); poly(m, [(420, 100), (470, 150), (420, 190)]); S['thin_drawing_with_triangle'] = m
    m = canvas(500, 400); line(m, (250, 40), (250, 360), 14); poly(m, [(60, 200), (243, 150), (243, 250)]); poly(m, [(257, 165), (257, 235), (440, 200)]); S['two_fat_wedges_on_thin_line'] = m
    # corners and curves: only a corner of the outer edge (or a fold of the inner one) cuts a stroke
    m = canvas(); poly(m, [(49, 60), (71, 60), (71, 229), (340, 229), (340, 251), (49, 251)]); S['L_square'] = m
    m = canvas(); poly(m, [(47, 66), (67, 52), (200, 232), (333, 52), (353, 66), (200, 272)]); S['V_sharp'] = m
    m = canvas(); line(m, (150, 40), (200, 250), 22); line(m, (200, 250), (250, 40), 22); S['hairpin_round'] = m
    m = canvas(); line(m, (120, 40), (120, 180), 30); line(m, (280, 40), (280, 180), 30); cv2.ellipse(m, (200, 180), (80, 80), 0, 0, 180, 1, 30); S['U_round'] = m
    m = canvas(400, 420); cv2.ellipse(m, (200, 130), (70, 70), 0, 90, 360, 1, 34); cv2.ellipse(m, (200, 270), (70, 70), 0, -90, 180, 1, 34); S['S_bold'] = m
    m = canvas(400, 400); cv2.circle(m, (200, 200), 70, 1, 44); S['O_bold'] = m
    m = canvas(400, 400); cv2.ellipse(m, (140, 200), (120, 120), 0, -90, 90, 1, 40); m[:, :140] = 0; cv2.rectangle(m, (100, 60), (142, 340), 1, -1); S['D_bold'] = m
    m = canvas(400, 400); cv2.rectangle(m, (65, 65), (335, 335), 1, -1); cv2.rectangle(m, (96, 96), (304, 304), 0, -1); S['square_ring'] = m
    m = canvas(400, 400); m2 = canvas(400, 400); cv2.rectangle(m2, (120, 120), (280, 280), 1, -1); m = cv2.dilate(m2, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (121, 121))) - cv2.dilate(m2, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))); S['round_rect_ring'] = m
    m = canvas(400, 400); poly(m, [(200, 40), (330, 250), (200, 360), (70, 250)]); m2 = canvas(400, 400); poly(m2, [(200, 100), (290, 248), (200, 322), (110, 248)]); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))); m[m2 > 0] = 0
    m3 = canvas(400, 400); cv2.circle(m3, (200, 250), 110, 1, -1); cv2.circle(m3, (200, 250), 75, 0, -1); poly(m3, [(200, 30), (296, 196), (104, 196)]); m4 = canvas(400, 400); poly(m4, [(200, 100), (266, 215), (134, 215)]); cv2.circle(m4, (200, 250), 75, 1, -1); m3[m4 > 0] = 0; S['drop_ring'] = m3      # a ring with one corner: a drop
    return S

EXPECT = {'L_square': 2, 'V_sharp': 2, 'hairpin_round': 2, 'U_round': 1, 'S_bold': 1, 'O_bold': 1, 'round_rect_ring': 1, 'square_ring': 4, 'D_bold': 2, 'drop_ring': 2, 'L_90': 1, 'V_acute': 1}

def render(m, objs, dbg, scale=3):
    H, W = m.shape; im = np.full((H * scale, W * scale, 3), 255, np.uint8); im[cv2.resize(m, (W * scale, H * scale), interpolation=cv2.INTER_NEAREST) > 0] = (225, 225, 225)
    rng = np.random.RandomState(3)
    for k, o in enumerate(objs):
        if o['kind'] != 'satin':
            for _, _, pts in o['edges']: cv2.polylines(im, [(np.asarray(pts) * scale).astype(np.int32)], False, (0, 150, 0), 2)
            continue
        col = tuple(int(v) for v in rng.randint(40, 200, 3)); L, Rr = np.asarray(o['L']) * scale, np.asarray(o['R']) * scale
        ov = im.copy(); cv2.fillPoly(ov, [(np.asarray(o['poly'], float) * scale).astype(np.int32)], col); im = cv2.addWeighted(ov, 0.45, im, 0.55, 0)
        cv2.polylines(im, [L.astype(np.int32)], False, col, 2, cv2.LINE_AA); cv2.polylines(im, [Rr.astype(np.int32)], False, col, 2, cv2.LINE_AA)
        for a, b in zip(L, Rr): cv2.line(im, tuple(int(v) for v in a), tuple(int(v) for v in b), col, 1, cv2.LINE_AA)
        c = np.asarray(o['c']) * scale; cv2.putText(im, str(k), tuple(int(v) for v in c[len(c) // 2]), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
    for h in dbg.get('hubs', []):
        cv2.circle(im, tuple(int(v * scale) for v in h['c']), int(h['r'] * scale), (0, 0, 255) if not h.get('blob') else (255, 0, 255), 1, cv2.LINE_AA)
    for b in dbg.get('B', []):
        q = (b['xy'] * scale).astype(np.int32); cv2.polylines(im, [q], False, (150, 150, 255), 1)
        i0, i1 = b['rel']; cv2.polylines(im, [q[i0:i1 + 1]], False, (255, 120, 0), 1)
    return im

if __name__ == '__main__':
    only = sys.argv[1:]; out = os.environ.get('SYNTH_OUT'); bad = 0
    if out: os.makedirs(out, exist_ok=True)
    for name, m in shapes().items():
        if only and name not in only: continue
        dbg = {}; objs, rest, cov, info, as_run = ST.decompose(m > 0, debug=dbg)
        sat = [o for o in objs if o['kind'] == 'satin']; ok = info['uncovered_mm2'] == 0 and len(sat) == EXPECT.get(name, len(sat)); bad += not ok
        print(f'{"ok  " if ok else "FAIL"} {name:28s} columns {len(sat)}{" (expected %d)" % EXPECT[name] if name in EXPECT else ""} widths {[round(o["width"], 1) for o in sat]} uncovered {info["uncovered_mm2"]} mm2 hubs {info["hubs"]} through {info["junctions_through"]} stubs {info["stubs"]} dots {info["dots"]}')
        if out: im = render(m, objs, dbg); cv2.putText(im, name, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 2); cv2.imwrite(os.path.join(out, name + '.png'), im)
    print(f'{bad} failed' if bad else 'all shapes pass'); sys.exit(1 if bad else 0)
