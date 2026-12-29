"""Strokes: a shape of one colour read as strokes, and the strokes cut into satin columns the way a digitizer cuts them.

    decompose(mask, near=None, ground=None, all_run=False) -> (objects, rest, covered, info, as_run)

The shape is not cut by distance or by width. It is read as what drew it: strokes, each a centre line with a width, that
meet in hubs.
  1. graph      the skeleton of the shape, the spurs into corners pruned (prune_spur_ratio), as branches between junctions
                and tips.
  2. clean      a branch is a clean ribbon where the chord across it, at right angles to its path, is as long as the circle
                that fits there is wide (zone_chord_tol). Near a junction it is not: the chord runs out into whatever joins
                there, and neither the middle nor the width of the skeleton is the stroke's own. That stretch is the zone of
                the branch. A taper is clean: a wedge is measured up to its mouth.
  3. hubs       junctions joined by a branch that is nowhere clean and shorter than their two circles (hub_merge_factor) are
                one hub: the skeleton splits one meeting place into several.
  4. pairing    at a hub the two branches that continue each other best (turn, width, and - if `near` says what lies on
                either side - an outline with an outline, a mark with a mark) are one stroke running through, if they turn
                less than junction_turn_max_deg. Two branches joined by an edge of the shape that runs on smoothly from
                the one into the other (edge_real_tol) turn by their directions alone: strokes that merge side by side into
                a wider one continue each other although their middles are offset.
                One stroke runs through a hub; every other branch stops there.
                With no such pair the widest branch runs out across the hub and the others stop at it.
                A hub far wider than every stroke that meets in it (blob_hub_ratio) is a thing of its own, a dot: every
                branch stops at it.
  5. strokes    a through stroke is carried across the hub by its own model: each of its two rails a smooth curve from
                where it was last clean to where it is clean again, its middle between them. A stopping stroke goes on
                straight from where it was last clean, with its own taper.
                Rails are the real edge of the shape wherever the edge lies where the model expects it (rail_open_factor);
                where it does not - the mouth of a branch - the rail is the model's: opposite an edge that is there, exactly
                one stroke width from it. So an outline keeps its width past a fold that hangs on it.
  6. ends       a stopping stroke goes under the one it stops at by the rulebook overlap, never past half its width, each
                rail ending where it is deep enough and the last rungs turning into that mitre; it is sewn before the stroke
                it stops at. A tip runs out to the end of the shape. A ring laps its own start.
  7. corners    a stroke that turns more than junction_turn_max_deg within about its own width is cut there: the wider leg
                runs out to the outer edge, the other stops under it.
Every hub is crossed by a stroke or is a dot, so nothing is left to patch: what no column covers is reported (rest), not
filled in. Strokes under run_max_width_mm and small thin lettering are run drawings.
Raster is 10 px/mm; a half width h is the distance from the middle to the edge of the shape (distance transform - 0.5)."""
import contextlib, copy, json, math, os
import numpy as np, cv2
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
from skimage.morphology import skeletonize
import geom, rails as RL
import linework as LW
from lettering import sew as SW

HERE = os.path.dirname(os.path.abspath(__file__))
RULES = json.load(open(os.path.join(HERE, 'rules.json')))
def R(k): return RULES[k]['value']
@contextlib.contextmanager
def said(**kw):
    """Other values of some rules for one reading: the strokes of a letter are satin down to the narrowest one, like those of the other letters of its word"""
    old = {k: RULES[k] for k in kw}; RULES.update({k: dict(old[k], value=v) for k, v in kw.items()})
    try: yield
    finally: RULES.update(old)
RL.NOTCH = R('notch_turn_deg')
PPM = 10.0
STEP = 2.0                                                          # px between samples along a stroke
REL, ZONE, BRIDGE, TIP = 0, 1, 2, 3                                 # measured | run on straight towards a hub | carried across a hub | run out beyond a tip

def arc(p): return float(np.hypot(*np.diff(np.asarray(p, float), axis=0).T).sum()) if len(p) > 1 else 0.0
def unit(v):
    n = float(np.hypot(*v)); return (np.asarray(v, float) / n) if n > 1e-9 else np.array([1.0, 0.0])
def angle(a, b): return math.degrees(math.acos(float(np.clip(unit(a) @ unit(b), -1, 1))))
def resample(pts, step, *vals):
    """Polyline -> points every `step` px along it; vals: per-point arrays carried along (floats interpolated, others nearest)."""
    pts = np.asarray(pts, float); seg = np.hypot(*np.diff(pts, axis=0).T) if len(pts) > 1 else np.zeros(0); s = np.concatenate([[0], np.cumsum(seg)])
    if len(pts) < 2 or s[-1] < 1e-6: return (pts[:1],) + tuple(np.asarray(v)[:1] for v in vals)
    n = max(1, int(round(s[-1] / step))); t = np.linspace(0, s[-1], n + 1)
    out = [np.stack([np.interp(t, s, pts[:, 0]), np.interp(t, s, pts[:, 1])], 1)]
    for v in vals:
        v = np.asarray(v)
        out.append(np.interp(t, s, v) if v.dtype.kind == 'f' else v[np.clip(np.searchsorted(s, t), 0, len(v) - 1)])
    return tuple(out)
# ------------------------------------------------------------------ 1. graph
D8 = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
def trace(sk):
    """A skeleton as a graph. Two pixels are joined if they are 4-neighbours, or diagonal neighbours that no 4-neighbour
    links (so a staircase is a path, not a row of junctions).
    -> xy (n,2 int), nodes [dict(kind 'end'|'junc', pix [pixel index])], branches [dict(pix [pixel index], a, b node ids; -1, -1 for a ring)]"""
    H, W = sk.shape; ys, xs = np.nonzero(sk); n = len(ys)
    if n == 0: return np.zeros((0, 2), int), [], []
    idx = -np.ones((H + 2, W + 2), np.int32); idx[ys + 1, xs + 1] = np.arange(n); nb = np.full((n, 8), -1, np.int32)
    for k, (dy, dx) in enumerate(D8):
        v = idx[ys + 1 + dy, xs + 1 + dx]
        if k >= 4: v = np.where((idx[ys + 1 + dy, xs + 1] >= 0) | (idx[ys + 1, xs + 1 + dx] >= 0), -1, v)
        nb[:, k] = v
    deg = (nb >= 0).sum(1); nbl = [[int(v) for v in row if v >= 0] for row in nb]
    node_of = -np.ones(n, np.int32); nodes = []
    for i in np.nonzero(deg >= 3)[0]:                               # junction pixels that touch are one node
        if node_of[i] >= 0: continue
        st = [int(i)]; node_of[i] = len(nodes); pix = []
        while st:
            u = st.pop(); pix.append(u)
            for v in nbl[u]:
                if deg[v] >= 3 and node_of[v] < 0: node_of[v] = len(nodes); st.append(v)
        nodes.append(dict(kind='junc', pix=pix))
    for i in np.nonzero(deg <= 1)[0]: node_of[i] = len(nodes); nodes.append(dict(kind='end', pix=[int(i)]))
    branches = []; seen = set()
    for i in np.nonzero(node_of >= 0)[0]:
        for v in nbl[i]:
            if node_of[v] == node_of[i] or (int(i), v) in seen: continue
            path = [int(i), v]; prev, cur = int(i), v
            while node_of[cur] < 0:
                nx = [q for q in nbl[cur] if q != prev]
                if not nx: break
                prev, cur = cur, nx[0]; path.append(cur)
            seen.add((path[0], path[1])); seen.add((path[-1], path[-2]))
            branches.append(dict(pix=path, a=int(node_of[path[0]]), b=int(node_of[path[-1]])))
    used = np.zeros(n, bool)
    for b in branches: used[b['pix']] = True
    for i in np.nonzero((node_of < 0) & ~used)[0]:                  # rings without a node
        if used[i]: continue
        path = [int(i)]; used[i] = True; prev, cur = -1, int(i)
        while True:
            nx = [q for q in nbl[cur] if q != prev and not used[q]]
            if not nx: break
            prev, cur = cur, nx[0]; used[cur] = True; path.append(cur)
        if len(path) >= 4: branches.append(dict(pix=path + [path[0]], a=-1, b=-1))
    return np.stack([xs, ys], 1), nodes, branches

def path_tangents(xy, h, ring=False):
    """Unit tangents of a pixel path, each taken over a stretch that grows with the half width there."""
    n = len(xy); k = np.clip(np.round(0.5 * h).astype(int), 2, 12); i = np.arange(n)
    if ring and n > 8: a, b = (i - k) % (n - 1), (i + k) % (n - 1)
    else: a, b = np.clip(i - k, 0, n - 1), np.clip(i + k, 0, n - 1)
    t = xy[b] - xy[a]; return t / np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-6)[:, None]

def clean_flags(mask, raw):
    """b['clean']: where the chord across the branch is as long as the circle that fits there is wide; b['runs']: the
    stretches of it that are long enough to be measured, [(first, last)]."""
    if not raw: return
    H, W = mask.shape; tol = R('zone_chord_tol')
    P_ = np.vstack([b['xy'] for b in raw]); h_ = np.concatenate([b['h'] for b in raw]); T_ = np.vstack([path_tangents(b['xy'], b['h'], b['a'] < 0) for b in raw])
    N_ = np.stack([-T_[:, 1], T_[:, 0]], 1); lim = (1 + tol) * 2 * h_ + 1.5; chord = np.ones(len(P_))
    for sign in (1, -1):
        d = np.zeros(len(P_)); alive = np.ones(len(P_), bool)
        for j in range(1, int(lim.max()) + 2):
            q = (P_ + sign * N_ * j).round().astype(int); g = alive & (j <= lim) & (q[:, 0] >= 0) & (q[:, 0] < W) & (q[:, 1] >= 0) & (q[:, 1] < H)
            g[g] = mask[q[g, 1], q[g, 0]]; alive = g; d[alive] = j
            if not alive.any(): break
        chord += d
    clean = chord <= lim; at = 0
    for b in raw: n = len(b['xy']); b['clean'] = clean[at:at + n]; at += n; b['runs'] = runs_of(b['clean'], b['s'], b['h'])

def runs_of(clean, s, h):
    """The stretches of a branch that are clean and long enough to be measured (at least three quarters of their own width)."""
    e = np.flatnonzero(np.diff(np.concatenate([[0], np.asarray(clean).astype(int), [0]])))
    return [(int(a_), int(z_ - 1)) for a_, z_ in zip(e[::2], e[1::2]) if s[z_ - 1] - s[a_] >= max(4.0, 1.5 * float(h[a_:z_].mean()))]

def build_graph(mask, dt):
    """-> branches [dict(xy (n,2), h (n,) half width, s (n,) arc, ends [(kind, id), (kind, id)], clean, runs)], hubs [dict(c, r, pix)], tips [xy]
       kind: 'hub' | 'tip' | 'ring' (and 'gnd' after cut_rims: it ends where the rim of the ground begins)"""
    sk = skeletonize(mask); ratio = R('prune_spur_ratio'); lo = R('min_stroke_len_mm') * PPM * 0.3
    for _ in range(4):
        xy, nodes, br = trace(sk); kill = False
        for b in br:
            if b['a'] < 0: continue
            ka, kb = nodes[b['a']]['kind'], nodes[b['b']]['kind']
            if (ka == 'end') == (kb == 'end'): continue
            p = xy[b['pix']]; ln = arc(p); tip, j = (p[0], b['b']) if ka == 'end' else (p[-1], b['a'])
            rj = float(dt[xy[nodes[j]['pix'], 1], xy[nodes[j]['pix'], 0]].max())
            if ln + float(dt[tip[1], tip[0]]) < max(lo, ratio * rj):      # a real arm reaches well past the circle that fits in the junction; the spur into a corner does not
                body = p[:-1] if ka == 'end' else p[1:]; sk[body[:, 1], body[:, 0]] = False; kill = True
        if not kill: break
        sk = skeletonize(sk)
    xy, nodes, br = trace(sk)
    for nd in nodes: q = xy[nd['pix']]; d = dt[q[:, 1], q[:, 0]]; nd['c'] = q[int(np.argmax(d))].astype(float); nd['r'] = float(d.max()) - 0.5
    raw = []
    for b in br:
        p = xy[b['pix']].astype(float); raw.append(dict(xy=p, h=dt[xy[b['pix'], 1], xy[b['pix'], 0]].astype(float) - 0.5, a=b['a'], b=b['b'],
                                                        s=np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])))
    clean_flags(mask, raw); par = list(range(len(nodes))); merge = R('hub_merge_factor')
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for b in raw:                                                    # a branch between two junctions that is nowhere a clean ribbon and no longer than their circles: one meeting place
        b['art'] = False
        if b['a'] < 0 or b['runs']: continue
        na, nb_ = nodes[b['a']], nodes[b['b']]
        if na['kind'] != 'junc' or nb_['kind'] != 'junc': continue
        if b['a'] == b['b']: b['art'] = b['s'][-1] < 2.5 * (na['r'] + 0.5)
        elif b['s'][-1] < merge * (na['r'] + nb_['r'] + 1): b['art'] = True; par[find(b['a'])] = find(b['b'])
    hubs, hub_of, tips, tip_of = [], {}, [], {}
    for i, nd in enumerate(nodes):
        if nd['kind'] == 'end': tip_of[i] = len(tips); tips.append(nd['c']); continue
        r = find(i)
        if r not in hub_of: hub_of[r] = len(hubs); hubs.append(dict(pix=[], r=-1.0, c=None))
        h = hubs[hub_of[r]]; h['pix'].append(xy[nd['pix']])
        if nd['r'] > h['r']: h['r'] = nd['r']; h['c'] = nd['c']
    out = []
    for b in raw:
        if b['a'] < 0: ends = [('ring', -1), ('ring', -1)]
        else: ends = [('tip', tip_of[e]) if nodes[e]['kind'] == 'end' else ('hub', hub_of[find(e)]) for e in (b['a'], b['b'])]
        if b['art']: hubs[ends[0][1]]['pix'].append(b['xy'].astype(int)); continue
        out.append(dict(xy=b['xy'], h=b['h'], s=b['s'], ends=ends, clean=b['clean'], runs=b['runs']))
    for h in hubs: h['pix'] = np.vstack(h['pix'])
    return out, hubs, tips

def cut_rims(B, tips, mask, ground):
    """Ink with no edge of its own on one side is no stroke. `ground` is a solid area of the same ink that is sewn before
    the strokes: the line between it and the line work is drawn nowhere, it is only where the area stops being wide.
    The circle that fits at a place of a branch touches what the ink lies between there. A stroke lies between two edges
    of the shape - also where it ends at the ground: its two edges, and the ground ahead. Where the circle touches the
    ground and no more than one edge, the ink lies between that area and one real edge, or inside the area. It is the rim
    of the area: a corner the wide part does not reach into, the horn where an outline leaves it.
    A branch is cut where that begins or ends; what is left of it ends there on the ground (end kind 'gnd').
    -> branches, rim (the ink of those places: in their circles and in no circle of a place that stays)"""
    H, W = mask.shape; out = []; Dr = np.zeros((H, W), np.uint8); Dk = np.zeros((H, W), np.uint8); K = 48; a_ = np.arange(K) * (2 * math.pi / K); dirs = np.stack([np.cos(a_), np.sin(a_)], 1)
    def discs(D, xy, hd, add):
        for (x, y), r in zip(xy.astype(int), hd): cv2.circle(D, (int(x), int(y)), max(int(r + add), 1), 1, -1)
    for b in B:
        xy, h, s = b['xy'], b['h'], b['s']; n = len(xy); hd = h + 0.5; ring = b['ends'][0][0] == 'ring'
        q = (xy[:, None, :] + (hd + 1.5)[:, None, None] * dirs[None]).round().astype(int); inb = (q[..., 0] >= 0) & (q[..., 0] < W) & (q[..., 1] >= 0) & (q[..., 1] < H); x, y = q[..., 0].clip(0, W - 1), q[..., 1].clip(0, H - 1)
        ink = inb & mask[y, x]; gr = inb & ~ink & ground[y, x]; real = ~ink & ~gr; real |= np.roll(real, 1, 1) & np.roll(real, -1, 1)      # around the circle: ink, ground, or an edge of the shape
        rim = (gr.sum(1) >= 2) & ((real & ~np.roll(real, 1, 1)).sum(1) <= 1)
        def stretches(v):
            e = np.flatnonzero(np.diff(np.concatenate([[0], v.astype(int), [0]]))); return [(int(a_), int(z_ - 1)) for a_, z_ in zip(e[::2], e[1::2])]
        short = lambda a_, z_: s[z_] - s[a_] < max(4.0, 2 * float(h[a_:z_ + 1].mean()))
        for a_, z_ in stretches(rim):                               # a place or two by chance is nothing: a rim is at least as long as it is wide
            if short(a_, z_) and not (a_ == 0 and z_ == n - 1): rim[a_:z_ + 1] = False
        if rim.any():
            for a_, z_ in stretches(~rim):                          # and what is left between rims, or between a rim and the end, is a stroke only if it is as long as it is wide
                if short(a_, z_): rim[a_:z_ + 1] = True
        if not rim.any(): out.append(b); discs(Dk, xy, hd, 0); continue
        discs(Dr, xy[rim], hd[rim], 1.5)
        if rim.all(): continue
        discs(Dk, xy[~rim], hd[~rim], 0); clean = np.asarray(b['clean'])
        if ring:                                                     # a ring is opened where a rim begins
            k0 = int(np.flatnonzero(rim)[0]); xy, h, clean, rim = (np.roll(v[:-1], -k0, 0) for v in (xy, h, clean, rim)); n = len(xy); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(xy, axis=0).T))])
        for a_, z_ in stretches(~rim):
            if z_ - a_ < 2: continue
            ends = []
            for at_, e in ((a_, 0), (z_, 1)):
                if not ring and at_ == (0 if e == 0 else n - 1): ends.append(b['ends'][e])
                else: ends.append(('gnd', len(tips))); tips.append(xy[at_].copy())
            nb = dict(xy=xy[a_:z_ + 1].copy(), h=h[a_:z_ + 1].copy(), s=s[a_:z_ + 1] - s[a_], ends=ends, clean=clean[a_:z_ + 1].copy()); nb['runs'] = runs_of(nb['clean'], nb['s'], nb['h']); out.append(nb)
    rim = (Dr > 0) & (Dk == 0) & mask                                # what the fitting circles of the rim cover and those of the strokes do not
    if rim.any():                                                    # ... and hangs on the ground: a crumb between the circles that does not stays with the strokes
        lab, k = ndi.label(rim, np.ones((3, 3))); on = np.zeros(k + 1, bool); on[np.unique(lab[rim & (cv2.dilate(ground.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)])] = True; on[0] = False; rim = on[lab]
    return out, rim

# ------------------------------------------------------------------ 2. where a branch is measured, and its state where that begins
def measure(b):
    rel = b['rel']; b['w'] = 2 * float(np.median(b['h'][rel[0]:rel[1] + 1])); b['zone'] = [float(b['s'][rel[0]]), float(b['s'][-1] - b['s'][rel[1]])]

def state(b, e, hubs, mask):
    """Branch b where its measured stretch begins at its end e (at a hub): p (the place), t (unit vector into the branch,
    away from the hub), w (width there), k (how the width grows towards the hub, px per px), wh (the width its own taper
    gives it at the hub), a and b (the two ends of its rung there, on the edge of the shape: a to the left of t)."""
    s = b['s']; rel = b['rel']; hub = hubs[b['ends'][e][1]]; i = rel[e]; sgn = 1 if e == 0 else -1; p = b['xy'][i]
    def reach(span):
        j = i
        while rel[0] <= j + sgn <= rel[1] and abs(s[j + sgn] - s[i]) <= span: j += sgn
        return j
    j = reach(3.0); w = 2 * float(np.median(b['h'][min(i, j):max(i, j) + 1])); j = reach(max(1.2 * w, 12.0)); t = None
    if abs(s[j] - s[i]) >= 4:
        seg = b['xy'][min(i, j):max(i, j) + 1]; t = np.linalg.svd(seg - seg.mean(0))[2][0]
        if t @ (b['xy'][j] - p) < 0: t = -t
    if t is None:
        o = b['ends'][1 - e]; q = hubs[o[1]]['c'] if o[0] == 'hub' and o[1] != b['ends'][e][1] else b['xy'][-1 if e == 0 else 0]
        t = unit(q - hub['c']) if np.hypot(*(q - hub['c'])) > 2 else unit(p - hub['c'])
    j = reach(max(2.0 * w, 20.0)); k = 0.0
    if abs(s[j] - s[i]) >= 6:
        ii = np.arange(min(i, j), max(i, j) + 1); k = -float(np.polyfit(np.abs(s[ii] - s[i]), 2 * b['h'][ii], 1)[0])
    k = float(np.clip(k, -0.7, 0.7)); n = np.array([-t[1], t[0]]); H, W = mask.shape; far = int(0.75 * w) + 3
    def edge(sgn):                                                   # along the rung to the edge of the shape; an open side keeps the half width
        for j in range(1, far + 1):
            q = p + sgn * n * j; x, y = int(round(q[0])), int(round(q[1]))
            if not (0 <= x < W and 0 <= y < H and mask[y, x]): return p + sgn * n * (j - 0.5)
        return p + sgn * n * w / 2
    return dict(p=p, t=t, w=w, k=k, wh=float(np.clip(w + k * b['zone'][e], 0.5 * w, 2.5 * w)), i=i, a=edge(1), b=edge(-1))

def zones(B, hubs, mask):
    """b['rel'] = [first, last] index of the measured stretch; b['zone'] = how far from each end it begins; b['w'] its width;
    b['st'][e] its state where the measured stretch begins, for an end at a hub."""
    for b in B:
        n = len(b['xy']); k0, k1 = b['ends'][0][0], b['ends'][1][0]; runs = b['runs']
        if k0 != 'hub' and k1 != 'hub': rel = [0, n - 1]
        elif runs: rel = [runs[0][0] if k0 == 'hub' else 0, runs[-1][1] if k1 == 'hub' else n - 1]
        elif k0 == 'hub' and k1 == 'hub': k = int(np.argmin(b['h'])); rel = [k, k]       # between two hubs and nowhere clean: its narrowest place stands for it
        else:                                                        # a stub from a hub to a tip that is nowhere clean (a blunt spike): measured as it is, from where it leaves the hub's circle
            e = 0 if k0 == 'hub' else 1; hub = hubs[b['ends'][e][1]]; far = np.flatnonzero(np.hypot(*(b['xy'] - hub['c']).T) >= 0.9 * hub['r'])
            i = int(far[0] if e == 0 else far[-1]) if len(far) else n // 2; rel = [i, n - 1] if e == 0 else [0, i]
        b['rel'] = rel; measure(b); b['st'] = [None, None]; b['bent'] = [False, False]
        for e in (0, 1):
            if b['ends'][e][0] != 'hub': continue
            st = b['st'][e] = state(b, e, hubs, mask); hub = hubs[b['ends'][e][1]]; v = hub['c'] - st['p']; d = -st['t']
            if b['zone'][e] > hub['r'] + 2 and (float(v @ d) <= 0 or abs(float(v[0] * d[1] - v[1] * d[0])) > max(hub['r'], st['w'] / 2) + 2):
                far = np.flatnonzero(np.hypot(*(b['xy'] - hub['c']).T) >= hub['r'] + 1)      # run on straight it would never come to the hub: the stroke bends before it, and up to the hub's circle its skeleton is its middle
                if len(far):
                    i = int(far[0] if e == 0 else far[-1]); w_ = b['w'] * R('like_width_ratio') + 1.5      # ... but only where it is still as wide as itself: where it widens it runs together with another line (a vein that leaves the rim of a wing at a flat angle), and that width is not its own
                    if (i < rel[0]) if e == 0 else (i > rel[1]): rel[e] = i; b['bent'][e] = True
        if any(b['bent']):
            measure(b)
            for e in (0, 1):
                if b['ends'][e][0] == 'hub': b['st'][e] = state(b, e, hubs, mask)
    return B

def side_labels(B, near, H, W):
    """What lies on either side of every branch (near: for every pixel the label of the nearest pixel outside the shape).
    b['sides'] = (left, right); b['outline'] = they differ."""
    for b in B:
        i0, i1 = b['rel']; ii = np.unique(np.linspace(i0, i1, max(1, min(40, (i1 - i0) // 4 + 1))).astype(int)); xy = b['xy']
        t = np.array([unit(xy[min(i + 3, len(xy) - 1)] - xy[max(i - 3, 0)]) for i in ii]); nrm = np.stack([-t[:, 1], t[:, 0]], 1)
        off = np.maximum(0.6 * b['h'][ii], 1.5)[:, None]; lab = []
        for sgn in (1, -1):
            q = (xy[ii] + sgn * nrm * off).round().astype(int); v = near[q[:, 1].clip(0, H - 1), q[:, 0].clip(0, W - 1)]; v = v[v > 0]
            lab.append(int(np.bincount(v).argmax()) if len(v) else 0)
        b['sides'] = tuple(lab); b['outline'] = lab[0] != lab[1]; b['by'] = [None, None]
        for e in (0, 1):                                             # and at each end, beside the hub (seen from the hub): a long outline goes past several things
            if b['ends'][e][0] != 'hub': continue
            at = i0 if e == 0 else i1; g = np.flatnonzero((np.abs(b['s'][i0:i1 + 1] - b['s'][at]) <= max(1.2 * 2 * float(b['h'][at]), 12.0))) + i0; g = g[np.unique(np.linspace(0, len(g) - 1, min(len(g), 9)).astype(int))]; two = []
            t = np.array([unit(xy[min(i + 3, len(xy) - 1)] - xy[max(i - 3, 0)]) for i in g]); nrm = np.stack([-t[:, 1], t[:, 0]], 1)
            for sgn in (1, -1):
                q = (xy[g] + sgn * nrm * np.maximum(0.6 * b['h'][g], 1.5)[:, None]).round().astype(int); v = near[q[:, 1].clip(0, H - 1), q[:, 0].clip(0, W - 1)]; v = v[v > 0]; two.append(int(np.bincount(v).argmax()) if len(v) else 0)
            b['by'][e] = tuple(two) if e == 0 else tuple(two[::-1])
    return B

# ------------------------------------------------------------------ 3. pairing at the hubs
def hermite(p0, t0, p1, t1, n):
    L = float(np.hypot(*(p1 - p0))); u = np.linspace(0, 1, n + 2)[1:-1, None]
    return (2 * u ** 3 - 3 * u ** 2 + 1) * p0 + (u ** 3 - 2 * u ** 2 + u) * t0 * L + (-2 * u ** 3 + 3 * u ** 2) * p1 + (u ** 3 - u ** 2) * t1 * L

def rung_of(st, into_hub):
    """The rung of a branch where its measured stretch begins: (left end, right end, direction), seen the way a stroke runs
    that comes through this branch into the hub, or leaves the hub through it."""
    return (st['b'], st['a'], -st['t']) if into_hub else (st['a'], st['b'], st['t'])

class Front(dict):
    """Which of two things lies in front of the other: {label: depth} (label 1 is the cloth: behind everything), and `over`: pairs (a, b) the judge named, a in front of b whatever their depths say
    (a sleeve in front of the hand that comes out of it, though the hand lies in front of the belt); `local`: [(x, y, a)], what the judge said about single junctions: there the edge of a runs on whole (two
    things may overlap one way at one place and the other way at the next)"""
    def __init__(self, depth=(), over=(), local=()): super().__init__(depth); self.over = set(over); self.local = list(local)
    def beats(self, a, b):
        """-> True, False, or None: nothing says"""
        if a == b: return None
        if (a, b) in self.over or b == 1: return True
        if (b, a) in self.over or a == 1: return False
        x, y = self.get(a), self.get(b); return None if x is None or y is None or x == y else x > y
    def first(self, labels):
        """The one of them that lies in front of all the others, or None"""
        return next((a for a in labels if all(self.beats(a, b) is True for b in labels if b != a)), None)
    def last(self, labels):
        """The one of them that lies behind all the others, or None"""
        return next((a for a in labels if all(self.beats(b, a) is True for b in labels if b != a)), None)
    def here(self, p, labels):
        """What was said about this very place: the thing whose edge runs on whole at the junction p, or None"""
        d = [(float(np.hypot(x - p[0], y - p[1])), a) for x, y, a in self.local if a in labels]; return min(d)[1] if d and min(d)[0] <= R('judge_point_reach_mm') * PPM else None

def _corner(E, sides, w):
    """How sharply (degrees, over half a width) the edge of the shape turns on its way from the one line to the other, on the side where it runs straight on between them (180: on neither)"""
    v = []
    for a, b in sides:
        d, cid, pos, _, _, _ = E.near([a, b])
        if cid[0] != cid[1] or d.max() > 4: continue
        n = E.curves[int(cid[0])]['n']; way = abs(pos[0] - pos[1]); way = min(way, n - way)
        if way <= 1.6 * float(np.hypot(*(np.asarray(a) - b))) + 2 * w: v.append((way, RL.turns(E, a, b, max(4, int(round(0.5 * w))))))
    return min(v)[1] if v and min(v)[1] is not None else 180.0

def _bend(E, S, by, x, y, back):
    """How sharply the edge of the thing `back` (which lies behind the lines x and y) turns between them: over half a width, on the way from the one to the other and one width along either of them (their
    rungs beside a notch both end on the same side of it). If the dark goes on there (a dark area lies behind them) the lines have no edge of their own on that side, and their middles are asked"""
    w = min(S[x]['w'], S[y]['w'])
    def edge(z): t = S[z]['t']; n = np.array([-t[1], t[0]]) * (1 if by[z][0] == back else -1); return max((S[z]['a'], S[z]['b']), key=lambda q: float((np.asarray(q) - S[z]['p']) @ n))
    a, b = edge(x), edge(y); v = RL.turns(E, a, b, max(4, int(round(0.5 * w))), int(round(w)))
    return v if v is not None else angle(-S[x]['t'], S[y]['t']) if E.near([a, b])[0].max() > 4 else 180.0

def in_front(ends, live, S, B, hub, front, E, edges):
    """Which two of the lines that meet at a hub are one line, by what they are the edges of (three of four teachers say it in the same words, and in 283 of 327 measured junctions it is so:
    the contour of the part that lies in front runs through, the other lines end under it).
    Around the hub lie things, one between each line and the next. A line with the same thing on both sides is a mark on it (a fold): it never is the contour. Two things only: their border runs
    through, whatever marks hang on it - unless it bends there and a mark goes straight on from one of its two arms (one tuft of fur that lies over the next, the crease in which an arm lies on a
    body): then the thing itself has a part in front, whose contour that is, and the border is cut there (a silhouette that bends by less than 20 degrees runs through at 51 of 62 measured
    junctions, one that bends more at 16 of 90). Whether it bends is asked of its free edge, the one on which no mark hangs: a wide mark pulls the middle line in though that edge runs on smoothly.
    edges(x, y): the two pairs of points between which the edges of the shape run on from the one line to the other. Three or more: first what the judge said about this very place (front.here).
    Then the silhouette: the two lines that have the thing behind all the others on one side (the cloth, or what the judge laid lowest) are one line if their edge on it runs on without a bend, however different their
    widths are (the wide rim of a wing goes on in the thin line over the body, not in the vein that starts there; the side of a figure goes on past its belt). This comes before the layers: such a silhouette
    runs through at the same 51 of 62 junctions (82 percent), while one order of all the things of a picture, asked at each junction which contour runs through, is right at 67 percent only: two
    things may overlap one way here and the other way there. In 19 judged pictures the two disagreed at 54 clear junctions; seen by eye the silhouette was right in 20 of 21.
    Then the contour of the one in front, by what the judge said (front: Front; the cloth lies behind everything). Two things that touch in front of a third one (a bubble at the side of a machine): each
    contour goes on as itself - two lines with the same two things on their sides are one line -, the straighter one on top; else none.
    hub['asks'] = (x, y, the thing whose contour runs through by the layers, the one whose contour runs on far straighter): a place for a second look
    -> (x, y, by what) or None"""
    by = {x: B[ends[x][0]]['by'][ends[x][1]] for x in live}
    if any(v is None or 0 in v for v in by.values()): return None
    edge = [x for x in live if by[x][0] != by[x][1]]
    if len(edge) < 2: return None
    of = {}
    for x in edge:
        for v in by[x]: of.setdefault(v, []).append(x)
    def fits(x, y): return max(S[x]['w'], S[y]['w']) < R('line_width_max_ratio') * max(min(S[x]['w'], S[y]['w']), 1.0) and ends[x][0] != ends[y][0]
    if len(edge) == 2:                                               # (however wide the one of them is: that is a fold or a shadow drawn against the line)
        x, y = edge; bend = angle(-S[x]['t'], S[y]['t']); wider = lambda u, z: S[z]['w'] / max(S[u]['w'], 1.0)
        if set(by[x]) != set(by[y]) or ends[x][0] == ends[y][0]: return None
        if bend >= R('border_bend_deg') and not os.environ.get('NO_BEND') and _corner(E, edges(x, y), min(S[x]['w'], S[y]['w'])) >= R('border_bend_deg'):
            on = [angle(-S[u]['t'], S[z]['t']) for z in live if z not in edge for u in edge if ends[u][0] != ends[z][0] and 1 / R('line_swell_ratio') < wider(u, z) < R('line_swell_ratio')]
            if on and min(on) + R('border_bend_deg') <= bend: return None
        return x, y, 'the border of two things'
    top = front.first(list(of)) if front else None; hub.pop('asks', None); p = np.mean([S[x]['p'] for x in edge], axis=0)
    said = front.here(p, list(of)) if front is not None and len(of) > 2 else None
    if said is not None and len(of[said]) == 2 and ends[of[said][0]][0] != ends[of[said][1]][0]: return (*of[said], 'the judge: the edge of this thing runs on here')
    back = 1 if 1 in of else front.last(list(of)) if front and len(of) > 2 else None
    if back is not None and len(of[back]) == 2 and (top is None or not os.environ.get('LAYERS_FIRST')) and not os.environ.get('NO_SIL'):
        x, y = of[back]
        if ends[x][0] != ends[y][0] and angle(-S[x]['t'], S[y]['t']) < R('junction_turn_max_deg') and _bend(E, S, by, x, y, back) < R('border_bend_deg'): return x, y, 'the silhouette runs on'
    if top is not None and len(of[top]) == 2 and fits(*of[top]):
        t = sorted((angle(-S[x]['t'], S[y]['t']), v) for v, xy in of.items() if len(xy) == 2 and ends[xy[0]][0] != ends[xy[1]][0] for x, y in [xy])
        if len(t) > 1 and t[0][1] != top and t[0][0] < R('border_bend_deg') <= t[1][0] - t[0][0]: hub['asks'] = (float(p[0]), float(p[1]), top, t[0][1])
        return (*of[top], 'the contour of the thing in front')
    if len(of) < 3: return None                                      # (with two things only every line has the same two on its sides: that says nothing)
    two = sorted((angle(-S[x]['t'], S[y]['t']), x, y) for n, x in enumerate(edge) for y in edge[n + 1:] if set(by[x]) == set(by[y]) and fits(x, y))
    return (*two[0][1:], 'two things that touch, each with its own contour') if two and not os.environ.get('NO_TOUCH') else None

def pair(B, hubs, labelled, off_edge, keep=(), inside=None, carry=frozenset(), side=None, E=None, front=None, fine=frozenset()):
    """-> link {(b, e): (b, e)} through partners; stop {(b, e): dict(hub, onto=(b, e) | 'blob' | None, main=bool)}
    off_edge(pts): how far the points are from the edge of the shape at most.  keep: branches that are strokes whatever
    their length (what the strokes around them left uncovered showed that they are no spurs).
    carry: links between two junctions of which too little shows between the strokes there for a stroke of its own, and that
    were left uncovered for it: such a link is the last part of one of the strokes that meet in it. It is taken with the
    stroke that goes round the same opening of the shape, else with the one it carries on straightest.
    fine: branches that are drawn like the run lines of this drawing (one_way): they do not carry on as anything thicker.
    side(i): the small openings on the two sides of a branch. Where nothing runs straight through a hub, two branches that
    go round the same small opening are one stroke: a letter's bowl goes back to its stem (the bowl of an R, a P, a B is one
    curved column that ends on the stem, and the leg of the R stops under it).
    hub['hold'] = [(branch, a point on the edge that carries on)]: a tip in which two strokes run together. The stroke that
    is carried on into it keeps its own width beside that edge.
    hub['under'] = (end, end): two such tips that carry each other on: a third stroke runs from the one to the other, under
    the two that run through (the diagonal of an N whose three strokes meet in one place)."""
    tmax = R('junction_turn_max_deg'); run = R('run_max_width_mm') * PPM; hair = R('satin_min_draw_mm') * PPM; OWN = not os.environ.get('OLD_RAILS'); at = {}
    for i, b in enumerate(B):
        b['spur'] = False
        for e in (0, 1):
            if b['ends'][e][0] == 'hub': at.setdefault(b['ends'][e][1], []).append((i, e))
    link, stop = {}, {}; mouth = [bool(b.get('mouth')) for b in B]
    def enter(p0, t, q0, q1, half, far):
        """How far along the ray p0 + k t it comes within `half` of the stretch q0-q1 (inf: not within `far`, or not without leaving the shape)"""
        v = q1 - q0; L2 = max(float(v @ v), 1e-9)
        for k in range(int(far)):
            q = p0 + t * k
            if inside is not None and k > 2 and not inside(q): break
            if np.hypot(*(q - q0 - min(max(float((q - q0) @ v) / L2, 0.0), 1.0) * v)) <= half: return k
        return math.inf
    def spur_like(i, e):
        """A branch that ends in a tip and is nowhere measured over the length of a stroke: the skeleton's way into a corner"""
        b = B[i]; return i not in keep and b['ends'][1 - e][0] in ('tip', 'gnd') and (not b['runs'] or b['s'][b['rel'][1]] - b['s'][b['rel'][0]] < R('min_stroke_len_mm') * PPM)
    carried = {}
    for i in sorted(carry):
        best = None
        for e in (0, 1):
            h = B[i]['ends'][e][1] if B[i]['ends'][e][0] == 'hub' else None
            if h is None or h in carried: continue
            for j, f in at[h]:
                if j == i or j in carry or mouth[i] != mouth[j]: continue
                turn = angle(-B[i]['st'][e]['t'], B[j]['st'][f]['t']); same = bool(side is not None and set(side(i)) & set(side(j)))
                if turn < R('carry_turn_max_deg') and (best is None or (not same, turn) < best[0]): best = ((not same, turn), h, (i, e), (j, f))
        if best is not None: carried[best[1]] = best[2:]
    for h, ends in at.items():
        hub = hubs[h]; S = [B[i]['st'][e] for i, e in ends]; hub['ends'] = ends; hub['blob'] = False; [hub.pop(k_, None) for k_ in ('hold', 'merged', 'under')]
        if len(ends) == 1: stop[ends[0]] = dict(hub=h, onto=None, main=True); hub['through'] = (ends[0],); continue
        on_ = lambda x: any(y != x and not spur_like(*ends[y]) and angle(-S[x]['t'], S[y]['t']) < R('own_end_turn_max_deg') and max(S[x]['w'], S[y]['w']) < R('leg_width_same_ratio') * min(S[x]['w'], S[y]['w']) for y in range(len(ends)))      # a short end that carries a stroke straight on is the end of that stroke (the foot of an R), not a way into a corner
        live = [x for x in range(len(ends)) if not spur_like(*ends[x]) or (len(ends) > 3 and on_(x))]      # what meets here is counted without those: a line that turns back on itself in a cusp is a corner, not a meeting of three
        if len(live) < 2: live = list(range(len(ends)))
        cross = lambda x, y: (lambda p, q: ((p[0], q[0]), (p[1], q[1])))(rung_of(S[x], True), rung_of(S[y], False)); wide = len(live) >= 3 and hub['r'] > R('blob_hub_ratio') * max(S[x]['wh'] for x in live) / 2 and 2 * hub['r'] >= run      # far wider than what meets in it
        body = wide and 2 * hub['r'] >= R('fill_min_width_mm') * PPM         # a flat area has room there: a body, which lines come to and do not cross (inkparts.bands leads a contour on along its edge)
        knows = in_front(ends, live, S, B, hub, front, E, cross) if carried.get(h) is None and labelled and OWN and not body and not os.environ.get('NO_FRONT') else None      # the things around the hub say more than the angles
        if knows is not None and mouth[ends[knows[0]][0]] != mouth[ends[knows[1]][0]]: knows = None
        cand = []; one = {}
        for x in live:
            for y in live:
                if y <= x: continue
                (i, e), (j, f) = ends[x], ends[y]
                if i == j and B[i]['s'][-1] < 6 * hub['r']: continue
                if (S[x]['w'] < (hair if OWN else run)) != (S[y]['w'] < (hair if OWN else run)) or (i in fine) != (j in fine) or mouth[i] != mouth[j]: continue      # a run line does not carry on as a satin
                if max(S[x]['w'], S[y]['w']) >= R('line_width_max_ratio' if OWN else 'pair_width_max_ratio') * max(min(S[x]['w'], S[y]['w']), 1.0): continue      # nor a thin stroke as one several times as wide
                ch = S[y]['p'] - S[x]['p']; (la, ra, da), (lz, rz, dz) = rung_of(S[x], True), rung_of(S[y], False); m_ = max(2, int(max(np.hypot(*(lz - la)), np.hypot(*(rz - ra))) / 2))
                et = max(2.5, R('edge_real_tol') * min(S[x]['w'], S[y]['w'])); sides = tuple(off_edge(hermite(*v, m_)) <= et for v in ((la, da, lz, dz), (ra, da, rz, dz))); real = any(sides); one[(x, y)] = sides, ((la, lz), (ra, rz))
                # an edge of the shape that runs on from the one into the other: they continue each other by their directions,
                # however their middles are offset (two strokes that merge side by side into a wider one). With no such edge
                # the way from middle to middle counts.
                turn = angle(-S[x]['t'], S[y]['t']) if (real or np.hypot(*ch) < 3) else angle(-S[x]['t'], ch) + angle(ch, S[y]['t'])
                if turn >= tmax:                                     # a line that bends round: its outer edge runs on smoothly from the one to the other
                    k_ = int(np.hypot(*(rz - ra)) > np.hypot(*(lz - la))); v_ = RL.turns(E, *(((la, lz), (ra, rz))[k_])) if OWN and E is not None and not real else None; turn = min(turn, angle(-S[x]['t'], S[y]['t'])) if v_ is not None else turn
                    if v_ is None or v_ > R('straight_turn_max_deg') or turn >= R('corner_cut_deg'): continue
                    real = True
                cost = turn / tmax + R('line_width_weight' if OWN else 'pair_width_weight') * abs(math.log(max(S[x]['w'], 1.0) / max(S[y]['w'], 1.0)))
                if labelled and B[i]['outline'] != B[j]['outline']: cost += R('pair_label_penalty')
                cand.append((cost, turn, x, y, real, (S[x]['w'] + S[y]['w']) / 2))
        if knows is None and wide:
            # a thing of its own (a nose, the centre of a star) - unless a line that comes from one junction runs straight through it to the next (a contour that something touches, the stem of a feather)
            # and what it passes there is no wider than something that is drawn against a line
            on = lambda x: B[ends[x][0]]['ends'][1 - ends[x][1]][0] != 'tip'
            stem = [c for c in cand if not body and c[1] < R('straight_turn_max_deg') and on(c[2]) and on(c[3]) and 2 * hub['r'] < R('line_swell_ratio') * max(S[c[2]]['w'], S[c[3]]['w'])]
            if not stem or os.environ.get('OLD_BLOB'):
                hub['blob'] = True
                for x in ends: stop[x] = dict(hub=h, onto='blob', main=False)
                continue
            m_ = min(stem); knows = (m_[2], m_[3], 'a line that goes on to the next junction')
        def notched(x, y):
            """Has the edge that is said to carry on from the one to the other a notch (the waist between the two bowls of a B)?"""
            sd, rl = one.get((min(x, y), max(x, y)), ((False, False), None)); k = [k for k in (0, 1) if sd[k]]
            v = [RL.turns(E, *rl[k_]) for k_ in k] if E is not None else []
            return bool(v) and all(t_ is not None and t_ > R('notch_turn_deg') for t_ in v)
        if side is not None and len(live) >= 3 and all(c[1] >= R('straight_turn_max_deg') or not labelled and (notched(c[2], c[3]) or len(live) == 3 and not c[4]) for c in cand):      # nothing runs straight through (where three strokes of one shape meet, what runs through has an edge that runs on beside it): the stroke that goes round a small opening goes round all of it
            for n, x in enumerate(live):
                for y in live[n + 1:]:
                    (i, e), (j, f) = ends[x], ends[y]
                    if i == j or not set(side(i)) & set(side(j)): continue
                    turn = angle(-S[x]['t'], S[y]['t'])
                    if turn < R('carry_turn_max_deg'): cand = [c for c in cand if (c[2], c[3]) != (x, y)] + [(turn / R('carry_turn_max_deg') - 1.0, turn, x, y, True, (S[x]['w'] + S[y]['w']) / 2)]
        cand.sort(); forced = carried.get(h); hub['why'] = 'the straightest'
        if knows is not None: forced = (ends[knows[0]], ends[knows[1]]); hub['why'] = knows[2]
        if forced is not None: cand = [(-1.0, 0.0, *sorted(ends.index(v) for v in forced), True, 0.0)] + [c for c in cand if not {ends[c[2]], ends[c[3]]} & set(forced)]
        if cand and not cand[0][4]:                                  # two strokes that cross: the one several times as wide is kept whole and the thin one stops at it from either side - unless the thin one runs along an edge of the shape
            for c in cand[1:]:
                if not ({c[2], c[3]} & {cand[0][2], cand[0][3]}) and c[5] >= R('pair_width_max_ratio') * cand[0][5]: cand.remove(c); cand.insert(0, c); break
        taken = set(); first = True
        for cost, turn, x, y, _, _ in cand:
            if x in taken or y in taken: continue
            sd = one.get((min(x, y), max(x, y)), ((False, False), None))[0]; merged = [v for u, v in ((x, y), (y, x)) if sd[0] != sd[1] and B[ends[v][0]]['ends'][1 - ends[v][1]][0] == 'tip' and S[v]['w'] >= R('merged_tip_ratio') * S[u]['w']]
            if not first and not (S[x]['w'] < run and S[y]['w'] < run) and not merged: continue      # one stroke runs through a hub; only run lines may cross - and a stroke that keeps to its own edge beside the first (the two stems of an N)
            link[ends[x]] = ends[y]; link[ends[y]] = ends[x]; taken |= {x, y}
            if first: hub['through'] = (ends[x], ends[y])
            for v in merged:                                         # v is a tip in which two strokes run together (the apex of an N, a V, an M): this one keeps its own width along the edge that carries on; the rest of the tip is the other stroke's
                hub.setdefault('hold', []).append((ends[v][0], np.mean(one[(min(x, y), max(x, y))][1][0 if sd[0] else 1], axis=0)))
                hub.setdefault('merged', []).append(ends[v])
            first = False
        tips_ = [ends.index(v) for v in hub.pop('merged', ())]       # two such tips that carry each other on: a third stroke runs from the one to the other under the two (the diagonal of an N)
        two = [(angle(-S[x]['t'], S[y]['t']), x, y) for n, x in enumerate(tips_) for y in tips_[n + 1:]]
        if two and min(two)[0] < R('straight_turn_max_deg'): hub['under'] = (ends[min(two)[1]], ends[min(two)[2]])
        rest = [x for x in range(len(ends)) if x not in taken]
        if not taken:                                                # nothing runs through: the widest runs out across the hub, the others stop at it
            m = max([x for x in rest if x in live], key=lambda x: (S[x]['w'], B[ends[x][0]]['s'][-1])); stop[ends[m]] = dict(hub=h, onto=None, main=True); hub['through'] = (ends[m],)
            for x in rest:
                if x == m: continue
                stop[ends[x]] = dict(hub=h, onto=ends[m], main=False)
                if spur_like(*ends[x]): B[ends[x][0]]['spur'] = True        # the skeleton's way into a corner of the end of that stroke (an end cut off at a slant has two): no stroke
        else:
            for x in rest:
                stop[ends[x]] = dict(hub=h, onto=hub['through'][0], main=False)
                if x not in live: B[ends[x][0]]['spur'] = True
            mated = set()                                            # two that stop here and would carry each other on are one stroke that goes on under the one running through (the second bar of an X): 'mate'
            for _, _, x, y, _, _ in cand:
                if x in taken or y in taken or x in mated or y in mated: continue
                mated |= {x, y}; stop[ends[x]]['mate'] = ends[y]; stop[ends[y]]['mate'] = ends[x]
            rest = [x for x in rest if x in live]
            if len(rest) > 1:                                        # several stop here: one that runs into a clearly wider one of them before it reaches the stroke that runs through, stops under that one
                ta, tz = (S[ends.index(v)] for v in hub['through']) if len(hub['through']) == 2 else (S[ends.index(hub['through'][0])],) * 2; far = 3 * hub['r'] + 30
                order = sorted(rest, key=lambda x: -S[x]['w']); thr = lambda p0, t: enter(p0, t, ta['p'], tz['p'], (ta['w'] + tz['w']) / 4, far)
                if OWN:                                              # it stops at the first stroke it comes to; where two come to each other first, the one that comes more squarely runs on
                    T_ = {x: thr(S[x]['p'], -S[x]['t']) for x in rest}; to = lambda x, y: enter(S[x]['p'], -S[x]['t'], S[y]['p'], S[y]['p'] - S[y]['t'] * min(2 * hub['r'] + S[y]['w'], T_[y] + 6), S[y]['w'] / 2, far)
                    ax = unit(tz['t'] - ta['t']) if len(hub['through']) == 2 else ta['t']; sq = {x: (round(abs(float(S[x]['t'][0] * ax[1] - S[x]['t'][1] * ax[0])) / 0.1), S[x]['w'], -x) for x in rest}      # how squarely it comes to the stroke that runs through
                    for x in rest:
                        c_ = [(to(x, y), y) for y in rest if y != x]; c_ = [(k, y) for k, y in c_ if k < T_[x] - 2 and (not to(y, x) < T_[y] - 2 or sq[y] > sq[x])]
                        if c_: stop[ends[x]]['onto'] = ends[min(c_)[1]]
                    order = []
                for n, x in enumerate(order[1:], 1):
                    p0, t = S[x]['p'], -S[x]['t']; best = (thr(p0, t), None)
                    for y in order[:n]:
                        if S[y]['w'] < R('stop_under_wider_ratio') * S[x]['w']: continue
                        ky = thr(S[y]['p'], -S[y]['t'])               # the wider one lies only as far as it goes itself: up to the stroke that runs through
                        k = enter(p0, t, S[y]['p'], S[y]['p'] - S[y]['t'] * min(2 * hub['r'] + S[y]['w'], ky + 6), S[y]['w'] / 2, far)
                        if k < best[0]: best = (k, y)
                    if best[1] is not None: stop[ends[x]]['onto'] = ends[best[1]]
    return link, stop

def chain_up(B, link):
    """Branches joined through their links -> chains [[(branch, e_in)]] (e_in: the end it is entered by), closed flags"""
    used, chains, closed = set(), [], []
    for s in range(len(B)):
        if s in used: continue
        cur, port, seen, ring = s, 0, {s}, False                    # walk back from end 0 to the start of the chain
        while (cur, port) in link:
            j, f = link[(cur, port)]
            if j == s and (j, f) == (s, 1): ring = True; break
            if j in seen: break
            seen.add(j); cur, port = j, 1 - f
        if ring: cur, port = s, 0
        seq, c, p = [], cur, port
        while True:
            used.add(c); seq.append((c, p)); out = (c, 1 - p)
            if out not in link: break
            j, f = link[out]
            if j in used: break
            c, p = j, f
        chains.append(seq); closed.append(ring or B[s]['ends'][0][0] == 'ring')
    return chains, closed

# ------------------------------------------------------------------ 4. the middle and the model width of a whole stroke
def run_out(p, t, inside, far):
    """Points from p along t, one px apart, while the shape lasts (at most `far` px)."""
    out = []
    for k in range(1, int(far) + 1):
        q = p + t * k
        if not inside(q): break
        out.append(q)
    return np.array(out).reshape(-1, 2)

def middle(seq, B, hubs, stop, inside, closed, ov, off_edge):
    """The centre line of a chain with its model width and what each point is (REL measured, ZONE run on straight towards a
    hub, BRIDGE carried across a hub, TIP run out beyond the skeleton).
    An end on the ground (the rim of a solid area begins there) runs on by the overlap and is cut off square.
    -> pts, w, flag, [kind of start, kind of end], rung (the direction of the rung from right to left where the model
       gives it - across a hub - and nan elsewhere)"""
    P, Wm, F, N = [], [], [], []
    def add(p, w, f, n=None):
        p = np.asarray(p, float).reshape(-1, 2)
        if len(p): P.append(p); Wm.append(np.broadcast_to(np.asarray(w, float), (len(p),)).copy()); F.append(np.full(len(p), f, np.int8)); N.append(np.full((len(p), 2), np.nan) if n is None else n)
    def across(a, da, z, dz, m):
        """A rail across a hub, from where it was last measured to where it is measured again: the smooth curve tangent to
        the stroke at both ends if the edge of the shape runs there or if the two ends lie nearly in line with the stroke;
        else the straight line (across the mouth of what joins there, the way a digitizer draws it)."""
        ch = z - a; h_ = hermite(a, da, z, dz, m)
        if np.hypot(*ch) < 3 or max(angle(ch, da), angle(ch, dz)) <= 30 or off_edge(h_) <= 2.5: return h_
        return a + np.linspace(0, 1, m + 2)[1:-1, None] * ch
    def tip_out(i, e):
        b = B[i]; n = len(b['xy']); a = 0 if e == 0 else n - 1; k = int(min(max(4, round(b['h'][a] + 2)), n - 1)); tip = b['xy'][a]
        wt = max(2 * float(b['h'][a]), 1.0); return run_out(tip, unit(tip - b['xy'][k if e == 0 else n - 1 - k]), inside, 3 * wt + 20), wt
    def gnd_out(i, e):                                               # an end on the ground: straight on by the overlap, as wide as it is there
        b = B[i]; n = len(b['xy']); a = 0 if e == 0 else n - 1; k = int(min(max(4, round(b['h'][a] + 2)), n - 1))
        return run_out(b['xy'][a], unit(b['xy'][a] - b['xy'][k if e == 0 else n - 1 - k]), lambda q: True, 0 if b.get('swell') else ov), max(2 * float(b['h'][a]), 1.0)      # (a satin that tapers down to a run line: the line begins under it)
    def hub_ray(i, e):
        b = B[i]; st = b['st'][e]; hub = hubs[b['ends'][e][1]]; sp = stop.get((i, e)); main = bool(sp and sp['main'])
        ext = run_out(st['p'], -st['t'], inside, b['zone'][e] + ((3 * hub['r'] + 30) if main else (hub['r'] + ov + 6)))
        return ext, np.clip(st['w'] + st['k'] * np.arange(1, len(ext) + 1), 0.5 * st['w'], 2.5 * st['w']), ('main' if main else 'stop')
    kinds = ['ring', 'ring']
    for n_, (i, e) in enumerate(seq):
        b = B[i]; i0, i1 = b['rel']; fwd = e == 0
        if n_ == 0 and not closed:
            if b['ends'][e][0] == 'hub': ext, w, kinds[0] = hub_ray(i, e); add(ext[::-1], w[::-1], ZONE)
            elif b['ends'][e][0] == 'gnd': ext, wt = gnd_out(i, e); add(ext[::-1], wt, TIP); kinds[0] = 'gnd'
            else: ext, wt = tip_out(i, e); add(ext[::-1], wt, TIP); kinds[0] = 'tip'
        elif b['ends'][e][0] == 'hub':                               # carried across the hub from the branch before
            pi, pe = seq[n_ - 1] if n_ > 0 else seq[-1]; A = B[pi]['st'][1 - pe]; Z = b['st'][e]; L = float(np.hypot(*(Z['p'] - A['p'])))
            if L > 3:                                                # each rail runs from where it was last measured to where it is measured again; the middle lies between the two
                m = max(1, int(L / STEP)); (la, ra, da), (lz, rz, dz) = rung_of(A, True), rung_of(Z, False); l_, r_ = across(la, da, lz, dz, m), across(ra, da, rz, dz, m)
                wd = np.hypot(*(l_ - r_).T); add((l_ + r_) / 2, wd, BRIDGE, (l_ - r_) / np.maximum(wd, 1e-6)[:, None])
        xy, w = b['xy'][i0:i1 + 1], 2 * b['h'][i0:i1 + 1]
        add(xy if fwd else xy[::-1], w if fwd else w[::-1], REL)
        if n_ == len(seq) - 1 and not closed:
            if b['ends'][1 - e][0] == 'hub': ext, w, kinds[1] = hub_ray(i, 1 - e); add(ext, w, ZONE)
            elif b['ends'][1 - e][0] == 'gnd': ext, wt = gnd_out(i, 1 - e); add(ext, wt, TIP); kinds[1] = 'gnd'
            else: ext, wt = tip_out(i, 1 - e); add(ext, wt, TIP); kinds[1] = 'tip'
    pts, w, f, nr = np.vstack(P), np.concatenate(Wm), np.concatenate(F), np.vstack(N)
    keep = np.concatenate([[True], np.hypot(*np.diff(pts, axis=0).T) > 1e-6])
    return pts[keep], w[keep], f[keep], kinds, nr[keep]

# ------------------------------------------------------------------ 5. rails
def rails(c, wm, allowed, flag, fac=None, block=None, me=0, n0=None, gnd=None):
    """Centre line samples with their model width and what each is (REL measured, or carried on by the model) ->
    (normals, reach left, reach right).
    A side is closed if the edge of the shape lies within rail_open_factor model widths of the middle (fac: another factor
    per sample): the rail is that edge. An open side takes the model's rail: one model width from the closed side, or half
    of it if both are open. block: a map of which stroke lies where (0 none); a side that runs into another stroke than
    `me` before it meets an edge is open. gnd: the ground (a solid area of the same ink); a side that ends at it is open
    too: where the ground begins is no edge of the stroke.
    Where the stroke is not measured a rail is a continuous curve. Across a hub (a stretch with a measured part on either
    side) it is the line from the rail before to the rail after, and the edge of the shape only where that edge lies on
    this line (rail_bridge_tol): the edge of what joins there is not its own. At an end it moves out from the measured part
    no faster than rail_flare_max per unit of length."""
    H, W = allowed.shape; n = len(c); k = int(np.clip(round(0.6 * float(np.median(wm)) / STEP), 2, 7)) * 2 + 1
    use = ((flag == BRIDGE) & np.isfinite(n0).all(1)) if n0 is not None else np.zeros(n, bool); t = np.zeros((n, 2)); cut = [0, *(np.flatnonzero(np.diff(use.astype(int))) + 1), n]
    for a, b in zip(cut[:-1], cut[1:]):                             # the direction of the stroke, within each stretch of one kind: across a hub the middle moves at a slant to the rungs, which is not the direction of the stroke next to it
        tt = np.gradient(c[a:b], axis=0) if b - a > 1 else (c[min(a + 1, n - 1)] - c[max(a - 1, 0)])[None].astype(float); tt = tt / np.maximum(np.hypot(tt[:, 0], tt[:, 1]), 1e-6)[:, None]
        if b - a >= k: tt = np.stack([np.convolve(np.pad(tt[:, i], k // 2, mode='edge'), np.ones(k) / k, 'valid') for i in (0, 1)], 1); tt = tt / np.maximum(np.hypot(tt[:, 0], tt[:, 1]), 1e-6)[:, None]
        t[a:b] = tt
    nrm = np.stack([-t[:, 1], t[:, 0]], 1); reach = (R('rail_open_factor') if fac is None else fac) * wm + 1.0
    if use.any():                                                    # across a hub the rungs run from model rail to model rail; next to it they turn into the stroke's own over a good width
        nrm[use] = n0[use] / np.maximum(np.hypot(n0[use, 0], n0[use, 1]), 1e-6)[:, None]; sa = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))])
        for a, b in zip(cut[:-1], cut[1:]):
            if not use[a]: continue
            for i0, step, ref in ((b, 1, nrm[b - 1].copy()), (a - 1, -1, nrm[a].copy())):
                i = i0
                while 0 <= i < n and not use[i]:
                    u = abs(sa[i] - sa[i0]) / max(1.2 * wm[i0], 1e-6)
                    if u >= 1: break
                    u = u * u * (3 - 2 * u); v = (1 - u) * ref + u * nrm[i]; nrm[i] = v / max(float(np.hypot(*v)), 1e-6); i += step
    def ok(p):
        q = p.round().astype(int); inb = (q[:, 0] >= 0) & (q[:, 0] < W) & (q[:, 1] >= 0) & (q[:, 1] < H); g = inb.copy(); g[inb] = allowed[q[inb, 1], q[inb, 0]]; b = np.zeros(len(p), bool)
        if block is not None: v = block[q[g, 1], q[g, 0]]; b[g] = (v > 0) & (v != me)
        if gnd is not None: o_ = inb & ~g; b[o_] = gnd[q[o_, 1], q[o_, 0]]
        return g & ~b, b
    def cast(sign):
        d = np.full(n, -0.5); alive, blocked = ok(c); d[alive] = 0
        for j in range(1, int(reach.max()) + 3):
            g, b = ok(c + sign * nrm * j); g &= j <= reach + 1; blocked |= alive & ~g & b; alive &= g; d[alive] = j
            if not alive.any(): break
        return d + 0.5, blocked
    (dl, bl), (dr, br) = cast(1), cast(-1); ol, orr = (dl > reach) | bl, (dr > reach) | br
    L = np.where(ol & orr, wm / 2, np.where(ol, np.clip(wm - dr, 0, np.where(bl, np.inf, dl)), dl)); Rr = np.where(ol & orr, wm / 2, np.where(orr, np.clip(wm - dl, 0, np.where(br, np.inf, dr)), dr))
    seg = np.concatenate([[0.0], np.hypot(*np.diff(c, axis=0).T)]); ds = seg * R('rail_flare_max'); free = flag != REL
    if free.any() and not free.all():
        s_ = np.cumsum(seg); tol = R('rail_bridge_tol'); edge = np.flatnonzero(np.diff(np.concatenate([[0], free.astype(int), [0]]))); inner = np.zeros(n, bool)
        for a, b in zip(edge[::2], edge[1::2]):                      # a stretch [a, b) that is not measured, with a measured part on either side: the stroke is carried across by its model
            if a == 0 or b == n: continue
            inner[a:b] = True
            for v, d, o_ in ((L, dl, ol), (Rr, dr, orr)):
                m = wm[a:b] / 2 if (flag[a:b] == BRIDGE).all() else np.interp(s_[a:b], [s_[a - 1], s_[b]], [v[a - 1], v[b]]); own = ~o_[a:b] & (d[a:b] <= m * (1 + tol) + 1.0)
                v[a:b] = np.where(own, d[a:b], m)
        for v in (L, Rr):
            for i in range(1, n):                                    # at an end: away from the measured part, forwards and backwards
                if free[i] and not inner[i]: v[i] = min(v[i], v[i - 1] + ds[i])
            for i in range(n - 2, -1, -1):
                if free[i] and not inner[i]: v[i] = min(v[i], v[i + 1] + ds[i + 1])
    for v in (L, Rr):
        if n >= 3: v[:] = np.convolve(np.pad(v, 1, mode='edge'), np.ones(3) / 3, 'valid')
    return nrm, L, Rr

def thick_of(free, d):
    """The parts of a mask that are at least d px thick, with what is left of them around their core."""
    if not free.any(): return free
    core = ndi.distance_transform_edt(np.pad(free, 1))[1:-1, 1:-1] >= (d + 1) / 2
    return free & (ndi.distance_transform_edt(~core) <= (d + 1) / 2 + 1) if core.any() else np.zeros_like(free)

def grow_rails(C, PL, PR, free, wmax, E=None):
    """Ink that no stroke covers and that a rail borders (the pocket in the corner of a hub) belongs to that stroke: the rail
    moves out over it, along its rungs, at most wmax px. It swings out and back smoothly, and never out of the shape (E: its
    outline)."""
    H, W = free.shape; n = len(C); out = []
    for P_ in (PL, PR):
        v = P_ - C; d = np.hypot(v[:, 0], v[:, 1]); u = v / np.maximum(d, 1e-6)[:, None]; g = np.zeros(n); alive = d > 0.5
        for j in range(1, int(wmax.max()) + 1):
            q = (P_ + u * j).round().astype(int); ok = alive & (j <= wmax) & (q[:, 0] >= 0) & (q[:, 0] < W) & (q[:, 1] >= 0) & (q[:, 1] < H); fr = np.zeros(n, bool); fr[ok] = free[q[ok, 1], q[ok, 0]]
            alive = ok & (fr | (j <= 2)); g[alive & fr] = j          # the first two px may still be its own edge
            if not alive.any(): break
        if g.any() and n >= 5:
            s = max(1.0, 0.15 * float(np.median(np.hypot(*(PL - PR).T))) / STEP); k = int(math.ceil(2 * s)); gg = ndi.gaussian_filter1d(ndi.maximum_filter1d(g, 2 * k + 1), s, mode='nearest')
            room = np.full(n, np.inf) if E is None else E.cast(P_ - u * 1.5, u, np.full(n, float(g.max()) + 4)) - 1.5
            g = np.maximum(g, np.minimum(gg, np.clip(room, 0, None)))
        out.append(P_ + u * g[:, None])
    return out

def free_end(PL, PR, C, ok):
    """The free end of a column (its last samples): each rail runs on straight for as long as the shape lasts on its side,
    at most one width. So an end that is cut off at a slant is covered to its corners, and the rungs turn into it.
    ok(q): q is in the shape and in no other stroke. -> PL, PR"""
    n = len(C)
    if n < 3: return PL, PR
    t = unit(C[-1] - C[max(n - 4, 0)]); far = int(max(float(np.hypot(*(PL[-1] - PR[-1]))), 4.0))
    def reach(P_):
        q = C[-1] + 0.85 * (P_[-1] - C[-1]); k = 0                   # a little inside the rail: the rail itself runs along the edge
        while k < far and ok(q + t * (k + 1)): k += 1
        return k
    eL, eR = reach(PL), reach(PR)
    if max(eL, eR) < 2: return PL, PR
    u = np.linspace(0, 1, int(np.ceil(max(eL, eR) / STEP)) + 1)[1:, None]
    return np.vstack([PL, PL[-1] + t * eL * u]), np.vstack([PR, PR[-1] + t * eR * u])

def untangle(C, PL, PR):
    """Where a rail would run backwards (the inside of a bend tighter than the stroke is wide) it waits."""
    for P_ in (PL, PR):
        for i in range(1, len(P_)):
            t = C[i] - C[i - 1]
            if (P_[i] - P_[i - 1]) @ t < 0: P_[i] = P_[i - 1] + unit(t) * 0.05
    return PL, PR

def no_stall(C, P_, step=0.3):
    """The nodes of a rail never coincide (a rail must have a length to be a rail): a node that would sit on the one before
    it moves on by `step` px the way the stroke runs."""
    for i in range(1, len(P_)):
        if np.hypot(*(P_[i] - P_[i - 1])) < step: P_[i] = P_[i - 1] + unit(C[i] - C[i - 1] if np.hypot(*(C[i] - C[i - 1])) > 1e-6 else C[-1] - C[0]) * step
    return P_

def nodes_of(PL, PR, tol=1.0):
    """Which samples become nodes of the column: every fourth, the first and last five, and between them every one
    without which the pair of rails would be off by more than tol px (so a step or a mitre keeps its corner)."""
    n = len(PL); base = sorted(set(range(0, n, 4)) | set(range(min(n, 5))) | set(range(max(0, n - 5), n))); X = np.hstack([PL, PR]); keep = set(base); todo = [(a, b) for a, b in zip(base[:-1], base[1:]) if b - a >= 2]
    while todo:
        a, b = todo.pop(); v = X[b] - X[a]; L = float(np.hypot.reduce(v)); d = X[a + 1:b] - X[a]
        dev = np.sqrt(np.maximum((d ** 2).sum(1) - ((d @ v) / L) ** 2, 0)) if L > 1e-6 else np.sqrt((d ** 2).sum(1)); k = int(np.argmax(dev))
        if dev[k] > tol:
            k += a + 1; keep.add(k)
            if k - a >= 2: todo.append((a, k))
            if b - k >= 2: todo.append((k, b))
    return sorted(keep)

def edge_corner(p, wk, va, vb, shape, tmax, side=1, within=0.7):
    """Does an edge of the shape have a corner where a stroke bends (at p, wk px wide, coming in along va and going out
    along vb)? side 1: the outer edge of the bend, -1: the inner one. A corner: the edge turns more than tmax within
    `within` widths of the stroke of its own length. A stroke that really turns has an outer edge with a radius of its own
    width or more (and an inner one of zero or more); one rounded with less than about half the width is a corner whose
    point is blunted - by the lettering, or by a picture of few pixels - and not a curve. The edge
    is looked at around the line that halves the bend, where the point of a corner lies. shape: the smooth outline
    (rails.Edge): on the staircase of the pixels the same bend is a corner in one letter and a curve in the next."""
    a, b = unit(va), unit(vb); out = (a - b) * side; no = float(np.hypot(*out))
    if no < 1e-6: return False
    out = out / no; leg = max(3, int(round(0.2 * wk))); half = max(1, int(round((within * wk - leg) / 2))); far = 1.6 * wk + 2
    for cv_ in shape.curves:
        q, nq = cv_['p'], cv_['n']
        if nq < 2 * (half + leg) + 3: continue
        d = q - p; dist = np.hypot(d[:, 0], d[:, 1]); i = np.flatnonzero((dist >= 0.3 * wk) & (dist <= far) & (d @ out >= 0.7 * dist))
        if not len(i): continue
        A = q[(i - half) % nq] - q[(i - half - leg) % nq]; Bv = q[(i + half + leg) % nq] - q[(i + half) % nq]
        cs = (A * Bv).sum(1) / np.maximum(np.hypot(A[:, 0], A[:, 1]) * np.hypot(Bv[:, 0], Bv[:, 1]), 1e-9)
        own = (Bv * cv_['out'][(i - half - leg // 2) % nq]).sum(1) * side < 0      # the outer edge has its corner outwards, the inner one inwards: the notch where two strokes meet (the waist of a B) is no corner of the stroke that bends beside it
        for j in np.flatnonzero(own & (np.degrees(np.arccos(np.clip(cs, -1, 1))) > tmax)):      # seen from the middle of the stroke: its own edge, not that of the letter beside it
            k = int(max(dist[i[j]] - 1.5, 0)); v = d[i[j]] / dist[i[j]]
            if all(shape.has(p + v * u) for u in range(1, k + 1)): return True
    return False

def corner_at(c, w, f, tmax, ring=False, shape=None):
    """Where the stroke has a corner: its middle turns more than tmax within about its own width (the directions are taken
    half a width before and after the place), both legs are at least 1.5 widths long, and the edge of the shape (shape: all
    the ink) says so too: the outer edge has a corner there (it turns more than tmax), or the inner edge folds back on a
    point (it turns more than fold_turn_max_deg: the stitches of one column would all turn on that point).
    A bend whose outer edge is round - a U, an O, an S - is no corner however tight it is: it is turned in one column with
    its stitches fanning ('most of the time, professionals prefer to simply turn corners'; curves get short stitches, only
    corners are mitred, lapped or capped).
    -> index of the sharpest such place, or None."""
    n = len(c)
    if n < 10: return None
    i = np.arange(n); m = np.maximum(1, np.round(0.5 * w / STEP)).astype(int); q = np.maximum(2, np.round(0.6 * w / STEP)).astype(int)
    if ring: a0, a1, b0, b1 = (i - m - q) % n, (i - m) % n, (i + m) % n, (i + m + q) % n; good = (2 * (m + q) + 2 < n)
    else:
        leg = np.round(1.5 * w / STEP).astype(int); good = (i - m - q >= 0) & (i + m + q <= n - 1) & (i >= leg) & (n - 1 - i >= leg)
        a0, a1, b0, b1 = np.clip(i - m - q, 0, n - 1), np.clip(i - m, 0, n - 1), np.clip(i + m, 0, n - 1), np.clip(i + m + q, 0, n - 1)
    va, vb = c[a1] - c[a0], c[b1] - c[b0]; na, nb = np.hypot(va[:, 0], va[:, 1]), np.hypot(vb[:, 0], vb[:, 1])
    turn = np.degrees(np.arccos(np.clip((va * vb).sum(1) / np.maximum(na * nb, 1e-9), -1, 1))); turn[~good | (na < 1) | (nb < 1) | (f == BRIDGE)] = 0
    while True:
        k = int(np.argmax(turn))
        if turn[k] <= tmax: return None
        if shape is None or edge_corner(c[k], float(w[k]), va[k], vb[k], shape, tmax, 1, R('corner_within_widths')) or edge_corner(c[k], float(w[k]), va[k], vb[k], shape, R('fold_turn_max_deg'), -1, 0.4): return k
        d = 2 * int(m[k]) + int(q[k]); j = np.arange(k - d, k + d + 1); turn[j % n if ring else j[(j >= 0) & (j < n)]] = 0      # this bend is a curve: the next sharpest place

def leg_first(ca, cb):
    """Two legs of the same width meet at a corner (ca runs into it, cb out of it): does the first run through? The straight one
    does, a curved one stops at it; of two straight ones the clearly longer (a stem, not the arm on it); of two alike the one that is written later - farther to the right, else farther down -
    runs through and is sewn last. (A choice, so that like letters are built alike; the width of a leg read off a raster
    would decide by chance.)"""
    def bend(p): v = p[-1] - p[0]; L = float(np.hypot(*v)); return float(np.abs((p - p[0]) @ np.array([-v[1], v[0]]) / L).max()) / L if L > 1e-6 else 1.0
    a, b = bend(ca), bend(cb)
    if max(a, b) > 0.12 and min(a, b) < 0.4 * max(a, b): return a < b
    la, lb = arc(ca), arc(cb)
    if max(la, lb) > 1.3 * min(la, lb): return la > lb
    d = ca[0] - cb[-1]; return bool(d[0] > 0) if abs(d[0]) >= 0.35 * float(np.hypot(*d)) else bool(d[1] > 0)

def under_two(p, seq, B, hold):
    """A stroke that runs from one tip to another, each of which it shares with a stroke that lies over it (the diagonal of an
    N). In each tip one edge is its own and the other belongs to the stroke above; its two own edges lie on opposite sides, and
    their distance is its width. Sets the piece's rails (straight on beside the edge that is its own) and says where which
    side is not its own: [(first, last + 1, side)]; False if it is no such stroke."""
    at = []
    for i, _ in seq:
        q = next((q for j, q in hold if j == i), None); k = np.flatnonzero(cKDTree(B[i]['xy']).query(p['c'])[0] <= 3.0)
        if q is None or len(k) < 4: return False
        d = [float(np.hypot(*(P_[k] - q).T).min()) for P_ in (p['PL'], p['PR'])]; at.append((k, int(d[1] < d[0])))      # the side that belongs to the stroke above
    if at[0][1] == at[1][1]: return False
    own = [np.asarray((p['PL'], p['PR'])[1 - r])[k] for k, r in at]; n_ = [len(v) for v in own]; own = [own[0][:max(3 * n_[0] // 4, 3)], own[1][min(n_[1] // 4, n_[1] - 3):]]      # (not what lies next to the hub: the edge turns off there)
    ax = []
    for v in own: m = v.mean(0); u = np.linalg.svd(v - m)[2][0]; ax.append((m, u if float(u @ (own[1].mean(0) - own[0].mean(0))) > 0 else -u))
    if angle(ax[0][1], ax[1][1]) > R('straight_turn_max_deg'): return False
    t = unit(ax[0][1] + ax[1][1]); nrm = np.array([-t[1], t[0]]); wd = abs(float((ax[1][0] - ax[0][0]) @ nrm))
    if wd < R('satin_min_draw_mm') * PPM: return False
    s0, s1 = float(((own[0] - ax[0][0]) @ t).min()), float(((own[1] - ax[0][0]) @ t).max()); n = max(int((s1 - s0) / STEP) + 1, 4); u = np.linspace(s0, s1, n)[:, None]; A = ax[0][0] + t * u; B_ = ax[0][0] + t * u + nrm * float((ax[1][0] - ax[0][0]) @ nrm)
    r0 = at[0][1]; p['PL'], p['PR'] = (B_, A) if r0 == 0 else (A, B_)      # the first tip: side r0 is the other one's
    p['c'] = (p['PL'] + p['PR']) / 2; p['w'] = np.full(n, wd); p['f'] = np.full(n, REL, np.int8); p['n0'] = np.full((n, 2), np.nan)
    p['poly1'] = np.vstack([p['PL'], p['PR'][::-1]]).round().astype(np.int32); p['box'] = cv2.boundingRect(p['poly1'])
    near_ = lambda v: int(np.argmin(np.abs(u[:, 0] - float((v - ax[0][0]) @ t)))); m = (near_(own[0][-1]) + near_(own[1][0])) // 2
    return [(0, max(m, 1), r0), (max(m, 1), n, 1 - r0)]

# ------------------------------------------------------------------ thin clusters: what is drawn with run lines
def wide_part(mask, dt, mm):
    """Where the shape is at least mm wide: where a disc of that diameter fits."""
    r = mm * PPM / 2; core = dt >= r + 0.5
    return (ndi.distance_transform_edt(~core) <= r + 0.5) & mask if core.any() else np.zeros_like(mask)

def thin_clusters(mask, dt, B, all_run):
    """Clusters of strokes (a word, a small drawing) that are drawn with run lines, not with satin.
    What a cluster is, is measured on its ink, not along its skeleton: a skeleton runs into every corner of a compact shape,
    and the width along it says nothing of the shape. A drawing of thin lines: less than thin_cluster_share of its ink
    lies in parts as wide as a satin must be (run_max_width_mm). Small lettering: at least three parts, the part that holds
    the middle of its ink lower than run_letter_below_mm, and less than that share of its ink in parts thin_satin_below_mm
    wide or more.
    Sets b['cl'] (its cluster) and b['fat'] (most of its skeleton lies where the shape is thin_satin_below_mm wide or more).
    -> cluster map, {cluster: width mm; under run_max_width_mm: a drawing of run lines, else lettering drawn along its edges}, small text count"""
    H, W = mask.shape; cl, n = ndi.label(cv2.dilate(mask.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * max(1, int(round(R('word_gap_mm') * PPM / 2))) + 1,) * 2)))
    run, thin, share = R('run_max_width_mm'), R('thin_satin_below_mm'), R('thin_cluster_share'); w10, w15 = wide_part(mask, dt, run), wide_part(mask, dt, thin)
    cnt = lambda m_: np.bincount(cl[m_], minlength=n + 1).astype(float); a, a10, a15 = cnt(mask), cnt(w10), cnt(w15)
    per = cnt(mask & ~cv2.erode(mask.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)); gl, _ = ndi.label(mask); parts = {}
    for j, sl in enumerate(ndi.find_objects(gl), 1):
        ys, xs = np.nonzero(gl[sl] == j)
        if len(ys) < 1.0 * PPM ** 2: continue
        parts.setdefault(int(cl[sl][ys[0], xs[0]]), []).append((max(cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32))[1]) / PPM, len(ys)))
    for b in B:
        q = b['xy'].round().astype(int); m_ = q[len(q) // 2]; b['cl'] = int(cl[m_[1], m_[0]]); b['fat'] = float(w15[q[:, 1], q[:, 0]].mean()) >= 0.5
    bean, small = {}, 0
    for k in range(1, n + 1):
        if a[k] <= 0: continue
        w = 2 * a[k] / max(per[k], 1.0) / PPM; ps = sorted(parts.get(k, [])); h = 0.0
        if ps:                                                       # the height of the part that holds the middle of the ink
            acc = np.cumsum([p_[1] for p_ in ps]); h = ps[int(np.searchsorted(acc, 0.5 * acc[-1]))][0]
        if all_run or a10[k] < share * a[k]: bean[k] = min(w, 0.99 * run)
        elif a15[k] < share * a[k] and len(ps) >= 3 and h < R('run_letter_below_mm'): bean[k] = float(np.clip(w, run, 0.999 * thin))
        else: continue
        small += len(ps) >= 2 and h < R('small_letter_warn_mm')
    return cl, bean, small

def pens(B, hubs):
    """Lines that run into each other are one drawing - a net of scales, the barbs of a feather, the creases of a sleeve - and one drawing is made with one pen: all of it is sewn one way, also where a line of it swells or thins out.
    B: the branches. Those thinner than thin_satin_below_mm that meet in a hub belong together. The widths of such a drawing are parted only where they leave a gap (like_width_ratio) with a pen on either side of it: three lines or
    more, or a fair share of the length (pen_min_share); so the creases of an arm are one pen and the outline they hang on another, and one line that swells is no pen of its own. Drawings whose middle widths are alike are made with the
    same pen, wherever they are. The middle width (by length) says how: below run_max_width_mm all of it is run lines, else all of it is satin. Sets b['pen'] = 'run' | 'satin' for the lines of drawings of three lines or more, None else.
    -> the pens: [(middle width, the width at a tenth, at nine tenths of the length: mm)]. A single line as thick as the lines of one of them is drawn with it (one_way)"""
    lim, T, r = R('run_max_width_mm'), R('thin_satin_below_mm'), R('like_width_ratio'); W_, L_, at = {}, {}, {}
    for i, b in enumerate(B):
        b['pen'] = None
        if not b['runs'] or b.get('fat'): continue
        a_, z_ = b['rel']; w = 2 * float(np.percentile(b['h'][a_:z_ + 1], R('taper_width_pct') if any(k == 'tip' for k, _ in b['ends']) else 50)) / PPM
        if w >= T: continue
        W_[i], L_[i] = max(w, 1e-3), max(float(b['s'][z_] - b['s'][a_]) / PPM, 0.1)
        for k, h in b['ends']:
            if k == 'hub': at.setdefault(h, []).append(i)
    up = {i: i for i in W_}
    def root(n):
        while up[n] != n: n = up[n]
        return n
    for h, v in at.items():
        if hubs[h]['r'] > max(R('blob_hub_ratio') * max(W_[i] for i in v), T) * PPM / 2: continue      # a dot they come to, or a thicker line they hang on: that joins no lines. (The small triangle where three scales meet is thinner than a satin)
        for i in v[1:]: up[root(i)] = root(v[0])
    nets = {}
    for i in W_: nets.setdefault(root(i), []).append(i)
    def mid(g): v = sorted((W_[i], L_[i]) for i in g); c = np.cumsum([l for _, l in v]); return v[int(np.searchsorted(c, c[-1] / 2))][0]
    def part(g):
        g = sorted(g, key=W_.get); tot = sum(L_[i] for i in g); pen = lambda q: len(q) >= 3 or sum(L_[i] for i in q) >= R('pen_min_share') * tot; cut = [(W_[g[k]] / W_[g[k - 1]], k) for k in range(1, len(g)) if pen(g[:k]) and pen(g[k:])]
        v, k = max(cut, default=(0, 0)); return part(g[:k]) + part(g[k:]) if v >= r else [g]
    ks = [(q, mid(q)) for g in nets.values() if len(g) >= 3 for q in part(g) if len(q) >= 3]
    while len(ks) > 1:
        v, i, j = min((max(a[1], b[1]) / min(a[1], b[1]), i, j) for i, a in enumerate(ks) for j, b in enumerate(ks[:i]))
        if v > r: break
        g = ks[i][0] + ks[j][0]; ks = [x for k, x in enumerate(ks) if k not in (i, j)] + [(g, mid(g))]
    for g, w in ks:
        for i in g: B[i]['pen'] = 'run' if w < lim else 'satin'
    fine = max((w for _, w in ks if w < lim), default=0.0) * r      # The same pen draws the thin side of a triangle whose corner swells: with the corner it would be one satin, twice as thick as its like in the drawing beside it. So a line no thicker than such a pen, longer than any bolder part it runs into, is a line of it; the swelling is a satin of its own
    size = lambda i: float(B[i]['s'][-1]) / PPM
    for i in W_:
        if B[i]['pen'] or not W_[i] < min(lim, fine) or L_[i] < R('band_min_aspect') * W_[i]: continue
        bold = [j for k, h in B[i]['ends'] if k == 'hub' for j, b in enumerate(B) if j != i and b['runs'] and (b.get('fat') or j not in W_ or W_[j] >= lim) and ('hub', h) in [tuple(e) for e in b['ends']]]
        if bold and L_[i] >= 1.5 * max(size(j) for j in bold): B[i]['pen'] = 'run'; B[i]['joins'] = True
    def at_(g, f): v = sorted((W_[i], L_[i]) for i in g); c = np.cumsum([l for _, l in v]); return v[int(np.searchsorted(c, c[-1] * f))][0]
    return [(w, at_(g, 0.1), at_(g, 0.9)) for g, w in ks]

def swellings(B, hubs, tips, mask, near):
    """A line of a run pen that swells where it comes to the bolder part it hangs on - the brow of an eagle that thins out into one long line, the corner of a triangle - is a run line only as far as it is thin. Where it grows bolder than
    one (run_max_width_mm) the satin begins that tapers down to it: the branch is parted there, the run goes on under the end of the satin (tip_run_under_mm), and the satin ends on it as on a ground. A swelling that no column can be measured
    in keeps the whole line a satin.
    A line can swell on its way too: the contour of a petal drawn with a brush, bold in the middle of its sweep and thin towards its ends. The run goes all along it, and where it is drawn bolder than a run (for line_bold_least_mm and more; let
    go where it gets thinner than line_bold_ends_mm) a satin as wide as it is drawn lies on it and tapers down to it at both ends. (The short arcs of a net of scales have no such stretch.) -> the branches; those with the pen 'under' are the run
    below such a satin: one thread, that stands for nothing"""
    lim, least, tuck = R('run_max_width_mm') * PPM, R('min_stroke_len_mm') * PPM, R('tip_run_under_mm') * PPM; out = []
    def cut(b, i, j, ends):
        q = dict(xy=b['xy'][i:j + 1].copy(), h=b['h'][i:j + 1].copy(), s=b['s'][i:j + 1] - b['s'][i], ends=ends, clean=np.asarray(b['clean'])[i:j + 1].copy(), cl=b['cl']); q['runs'] = runs_of(q['clean'], q['s'], q['h']); q['fat'] = float((2 * q['h'] >= R('thin_satin_below_mm') * PPM).mean()) >= 0.5; return q
    def gnd(b, i): tips.append(b['xy'][i].copy()); return 'gnd', len(tips) - 1
    for b in B:
        if not b.get('joins'): out.append(b); continue
        w = ndi.median_filter(2 * b['h'], 9, mode='nearest'); s_ = b['s']; n = len(w); at = [0, n - 1]; bold = []
        for e in (0, 1):
            if b['ends'][e][0] != 'hub': continue
            v, far = (w, s_) if e == 0 else (w[::-1], s_[-1] - s_[::-1]); wide = np.flatnonzero(v >= lim); k = next((int(i) + 1 for i in wide if i + 1 < n and not (v[i + 1:][far[i + 1:] <= far[i] + 2 * least] >= lim).any()), None)      # from here on it stays thin
            if k is None or far[k] - hubs[b['ends'][e][1]]['r'] < least: continue
            i, j = (0, k) if e == 0 else (n - 1 - k, n - 1); q = cut(b, i, j, [b['ends'][0], None] if e == 0 else [None, b['ends'][1]]); q['pen'] = None; q['swell'] = True; back = int(np.searchsorted(far, far[k] - tuck)); at[e] = back if e == 0 else n - 1 - back; bold.append((e, k if e == 0 else n - 1 - k, q))
        if not bold: out.append(b); continue
        if at[1] - at[0] < least or s_[at[1]] - s_[at[0]] < R('band_min_aspect') * b['w'] or any(not q['runs'] or max(q['s'][z] - q['s'][a] for a, z in q['runs']) < least for _, _, q in bold): b['pen'] = None; b['joins'] = False; out.append(b); continue
        ends = list(b['ends'])
        for e, k, q in bold: q['ends'][1 - e] = gnd(b, k); ends[e] = gnd(b, at[e])
        t = cut(b, at[0], at[1], ends); t['pen'] = 'run'; t['joins'] = True; new = [q for _, _, q in bold] + [t]; zones(new, hubs, mask)
        if near is not None: side_labels(new, near, *mask.shape)
        out += new
    low, need = R('line_bold_ends_mm') * PPM, R('line_bold_least_mm') * PPM; found = {}; come = {}
    for n_, b in enumerate(out):
        if b.get('pen') != 'run' or len(b['xy']) < 10: continue
        w, s_ = ndi.median_filter(2 * b['h'], 9, mode='nearest'), b['s']; n = len(w); ds = np.diff(s_, append=s_[-1]); lab, k = ndi.label(w >= low); r = [hubs[h]['r'] if kd == 'hub' else 0.0 for kd, h in b['ends']]
        for v in range(1, k + 1):
            x = np.flatnonzero(lab == v); i, j = int(x[0]), int(x[-1])
            if float(ds[x][w[x] >= lim].sum()) < need: continue
            to = [s_[i] <= max(r[0], least), s_[-1] - s_[j] <= max(r[1], least)]; i, j = 0 if to[0] else i, n - 1 if to[1] else j; found.setdefault(n_, []).append([i, j, to])
            for e in (0, 1):
                if to[e] and b['ends'][e][0] == 'hub': come.setdefault(b['ends'][e][1], []).append((n_, e))
    if not found: return out
    more = []
    for n_, b in enumerate(out):
        if n_ not in found: more.append(b); continue
        s_ = b['s']; n = len(s_); new = []; at = 0; first = b['ends'][0]
        for i, j, to in found[n_]:
            go = [b['ends'][e] if to[e] and (b['ends'][e][0] == 'tip' or len(come.get(b['ends'][e][1], ())) > 1) else None for e in (0, 1)]      # (it goes on across a hub if the line does so as boldly on the other side; else it ends there on the run)
            q = cut(b, i, j, [go[0] or gnd(b, i), go[1] or gnd(b, j)])
            if not q['runs'] or max(q['s'][z] - q['s'][a] for a, z in q['runs']) < least: continue
            q['pen'] = None; q['swell'] = True; a, z = 0 if to[0] else int(np.searchsorted(s_, s_[i] + tuck)), n - 1 if to[1] else int(np.searchsorted(s_, s_[j] - tuck))
            if z <= a: continue
            if a > at: t = cut(b, at, a, [first, gnd(b, a)]); t['pen'] = 'run'; new.append(t)
            u = cut(b, a, z, [first if a == 0 else gnd(b, a), b['ends'][1] if z == n - 1 else gnd(b, z)]); u['pen'] = 'under'; new += [q, u]; at = z; first = gnd(b, z)
        if not new: more.append(b); continue
        if at < n - 1: t = cut(b, at, n - 1, [first, b['ends'][1]]); t['pen'] = 'run'; new.append(t)
        zones(new, hubs, mask)
        if near is not None: side_labels(new, near, *mask.shape)
        more += new
    return more

def weigh(nets, pens_):
    """How thick a drawing of run lines is drawn (mm): the middle width of its lines, or that of the pen (`pens`) in whose range it lies - what is drawn with one pen gets as many threads everywhere (punch.net_tour). Sets o['mm']"""
    for o in nets:
        v = sorted((w, float(np.hypot(*np.diff(np.asarray(p, float), axis=0).T).sum())) for (_, _, p), w in zip(o['edges'], o.get('wide') or ()) if w > 0)
        if not v: continue
        c = np.cumsum([l for _, l in v]); w = v[int(np.searchsorted(c, c[-1] / 2))][0]; near = [m for m, lo, hi in pens_ if lo <= w <= hi]; o['mm'] = float(min(near, key=lambda m: abs(m - w))) if near else float(w)

def as_drawn(nets, measure):
    """How many threads every line of the run drawings of one colour gets: by how thick it is drawn in the picture itself (measure([(points, width as read)]) -> [mm | None], finelines.drawn_widths). A line goes on through a crossing as the one that
    goes straight on: it has one weight from end to end. A hairline, a thin line and a bold one (run_fine_below_mm, run_bold_from_mm) are told apart where the picture leaves a gap between its lines, within a quarter of these limits: what is
    drawn with one pen is sewn alike. Sets o['drawn'] (mm for every line) and o['threads'] (0 hairline, 1 thin, 2 bold)"""
    todo = [o for o in nets if o.get('wide') and len(o['wide']) == len(o['edges'])]; ls = [(p, w) for o in todo for (_, _, p), w in zip(o['edges'], o['wide'])]
    if not ls: return
    mm = measure(ls); L = [max(float(np.hypot(*np.diff(np.asarray(p, float), axis=0).T).sum()), 1.0) for p, _ in ls]; j = 0; chains = []
    mid = lambda v: (lambda v, c: v[int(np.searchsorted(c, c[-1] / 2))][0])(sorted(v), np.cumsum([l for _, l in sorted(v)]))
    for o in todo:
        n = len(o['edges']); up = list(range(n)); at = {}
        def root(i):
            while up[i] != i: up[i] = up[up[i]]; i = up[i]
            return i
        for i, (a, b, p) in enumerate(o['edges']):
            p = np.asarray(p, float)
            for node, q in ((a, p), (b, p[::-1])):
                k = int(np.searchsorted(np.cumsum(np.hypot(*np.diff(q, axis=0).T)), PPM)) + 1 if len(q) > 1 else 0; d = q[min(k, len(q) - 1)] - q[0]; at.setdefault(node, []).append((i, d / (np.hypot(*d) + 1e-9)))
        for v in at.values():
            used = set()
            for turn, x, y in sorted((math.degrees(math.acos(float(np.clip(-(v[x][1] @ v[y][1]), -1, 1)))), x, y) for x in range(len(v)) for y in range(x) if v[x][0] != v[y][0]):
                if turn <= 40 and not used & {x, y}: used |= {x, y}; up[root(v[x][0])] = root(v[y][0])
        g = {}
        for i in range(n): g.setdefault(root(i), []).append(i)
        for v in g.values(): known = [(mm[j + i], L[j + i]) for i in v if mm[j + i] is not None and o['wide'][i] > 0]; chains.append((o, v, mid(known) if known else None, sum(L[j + i] for i in v)))
        o['drawn'] = [0.0] * n; o['threads'] = [1] * n; j += n
    ws = [(w, l) for _, _, w, l in chains if w is not None]; cut = []
    for T in (R('run_fine_below_mm'), R('run_bold_from_mm')):       # the emptiest place near the limit; the limit itself if they are all alike
        near = [T * 1.25 ** (k / 8) for k in range(-8, 9)]; crowd = [sum(l * max(0.0, 1 - abs(math.log(max(w, 1e-3) / t)) / math.log(1.12)) for w, l in ws) for t in near]; low = min(crowd, default=0); cut.append(min((abs(k - 8), t) for k, (t, c) in enumerate(zip(near, crowd)) if c <= low * 1.05 + 1e-6)[1])
    for o in todo: known = [(w, l) for o_, _, w, l in chains if o_ is o and w is not None]; o['_mid'] = mid(known) if known else None
    for o, v, w, _ in chains:
        w = w if w is not None else o['_mid'] if o['_mid'] is not None else mid([(o['wide'][i], 1.0) for i in v])
        for i in v: o['drawn'][i] = round(float(w), 3); o['threads'][i] = 0 if w < cut[0] or o['wide'][i] == 0 else 2 if w >= cut[1] else 1      # (width 0: the run below a satin, once through)
    for o in todo: del o['_mid']
    return cut

def _free_ends(o):
    """The ends of a run drawing that touch nothing: [(which line, 0 its beginning | 1 its end, node)]"""
    deg = np.bincount([n for a, b, _ in o['edges'] for n in (a, b)], minlength=len(o['nodes'])); return [(k, e, n) for k, (a, b, p) in enumerate(o['edges']) for e, n in ((0, a), (1, b)) if deg[n] == 1 and len(p) > 1 and n not in o.get('under', ())]

def sharp(arms, w):
    """The corner two arms make that run straight up to it: arms [(points, from the corner outwards; way along them)], w: the width of the line (px). Close to the corner their middle line bends towards the other arm (the ink is broader
    there), so they are measured from 1.2 widths on. -> (where their straight parts meet, the outer point of the ink there, [the arms with straight ends up to there]) or None: an arm bends, or they hardly turn"""
    e, q, cut = [], [], []
    for p, s in arms:
        i, j = int(np.searchsorted(s, 1.2 * w)), min(int(np.searchsorted(s, 1.2 * w + 3 * PPM)), len(p) - 1)
        if j - i < 2 or s[j] - s[i] < PPM: return None
        d = unit(p[j] - p[i]); off = p[i:j + 1] - p[i]
        if np.abs(off[:, 0] * d[1] - off[:, 1] * d[0]).max() > 0.12 * PPM: return None
        e.append(d); q.append(p[i]); cut.append(i)
    half = angle(e[0], e[1]) / 2; det = e[0][0] * e[1][1] - e[0][1] * e[1][0]
    if not 7 < half < 75 or abs(det) < 1e-6: return None
    r = q[1] - q[0]; X = q[0] + e[0] * float((r[0] * e[1][1] - r[1] * e[1][0]) / det); return X, X - unit(e[0] + e[1]) * (w / 2 / math.sin(math.radians(half))), [np.vstack([X[None], p[i:]]) for (p, _), i in zip(arms, cut)]

def corners(nets):
    """The point of a corner is no line: where a drawn line turns sharply its outline runs out in a point, and the middle line of the ink sends a spur into it. Two arms meet there, and the needle turns where they meet - the spur
    (as long as such a point is: half the line's width over the sine of half the angle) is not sewn. Arms that come straight meet where their straight parts meet (sharp). -> how many"""
    n_ = 0
    for o in nets:
        while True:
            at = {}; w = o['wide']
            for k, (a, b, p) in enumerate(o['edges']): p = np.asarray(p, float); at.setdefault(a, []).append((k, p)); at.setdefault(b, []).append((k, p[::-1]))
            gone = None
            for n, v in at.items():
                if len(v) != 3: continue
                way = {}
                for k, p in v: s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); j = min(max(int(np.searchsorted(s, 1.5 * PPM)), 1), len(p) - 1); way[k] = (unit(p[j] - p[0]), s[-1] / PPM)
                for k, p in v:
                    a, b, _ = o['edges'][k]; far = b if a == n else a
                    if len(at.get(far, ())) != 1 or a == b or len({q for q, _ in v}) != 3: continue
                    (d1, _), (d2, _) = (way[q] for q, _ in v if q != k); half = angle(d1, d2) / 2; out = -(d1 + d2); arms = [(z, x) for x, z in v if x != k]; t = sharp([(z, np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(z, axis=0).T))])) for z, _ in arms], max(w[x] for _, x in arms) * PPM)
                    if t and np.hypot(*(t[0] - p[0])) <= 1.5 * max(w[x] for _, x in arms) * PPM and way[k][1] * PPM <= np.hypot(*(t[1] - p[0])) + 0.35 * PPM and angle(way[k][0], t[1] - t[0]) <= 30:
                        for (_, x), z in zip(arms, t[2]): a_, b_, _ = o['edges'][x]; o['edges'][x] = (a_, b_, z if a_ == n else z[::-1])
                        o['nodes'] = np.asarray(o['nodes'], float); o['nodes'][n] = t[0]; gone = (k, far); break
                    if half > 75 or np.hypot(*out) < 1e-6 or angle(way[k][0], out) > 30: continue
                    if way[k][1] <= 1.3 * max(w[q] for q, _ in v) / 2 / math.sin(math.radians(max(half, 8.0))) + 0.2: gone = (k, far); break
                if gone: break
            if not gone: break
            k, far = gone; n_ += 1; o['edges'].pop(k); w.pop(k); o['nodes'] = np.delete(np.asarray(o['nodes'], float), far, 0); o['edges'] = [(a - (a > far), b - (b > far), p) for a, b, p in o['edges']]
            for f in ('drawn', 'threads'):
                if o.get(f) and len(o[f]) == len(o['edges']) + 1: o[f].pop(k)
            if 'bpts' in o: o['bpts'] = o['nodes']
    return n_

def to_the_tip(nets, further):
    """Lines that run out in a point go on to where they end in the picture (further([(last point, way, width)]) -> [points], finelines.further): their last piece is too thin for the reading. -> mm added"""
    todo = []; mm = 0.0
    for o in nets:
        for k, e, n in _free_ends(o):
            p = np.asarray(o['edges'][k][2], float); p = p[::-1] if e == 0 else p; s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(p[::-1], axis=0).T))]); j = min(int(np.searchsorted(s, PPM)), len(p) - 1); d = p[-1] - p[-1 - j]
            if np.hypot(*d) > 1e-6 and o['wide'][k] > 0: todo.append((o, k, e, n, p[-1], d / np.hypot(*d), o['wide'][k]))
    for (o, k, e, n, *_), more in zip(todo, further([v[4:] for v in todo]) if todo else ()):
        if len(more) == 0: continue
        a, b, p = o['edges'][k]; p = np.asarray(p, float); mm += arc(np.vstack([p[0 if e == 0 else -1], more])) / PPM; o['edges'][k] = (a, b, np.vstack([more[::-1], p]) if e == 0 else np.vstack([p, more])); o['nodes'] = np.array(o['nodes'], float); o['nodes'][n] = more[-1]
        if 'bpts' in o: o['bpts'] = o['nodes']
    return mm

def taper(nets, measure, cut, piece=1.5, reach=18.0):
    """A line that runs out in a point gets thinner there in thread too: where its last piece (line_taper_min_mm and more) is drawn a class thinner than the rest of it (as_drawn, the limits `cut`), it is cut there, and the piece gets the threads of
    its own class. A line that only wavers in width stays one line"""
    todo = []
    for o in nets:
        if not o.get('threads') or len(o['threads']) != len(o['edges']): continue
        for k, e, n in _free_ends(o):
            p = np.asarray(o['edges'][k][2], float); p = p if e == 0 else p[::-1]; L = arc(p) / PPM; m = int(min(reach, L - R('line_taper_min_mm')) // piece)
            if o['threads'][k] == 0 or m < R('line_taper_min_mm') / piece: continue
            s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]) / PPM; at = lambda v, s=s, p=p: np.stack([np.interp(v, s, p[:, 0]), np.interp(v, s, p[:, 1])], -1); todo.append((o, k, e, n, p, s, [at(np.linspace(i * piece, (i + 1) * piece, 7)) for i in range(m)]))
    if not todo: return 0
    mm = measure([(q, v[0]['wide'][v[1]]) for v in todo for q in v[6]]); j = 0; done = 0; new = {}
    for o, k, e, n, p, s, w in todo:
        v = mm[j:j + len(w)]; j += len(w); top = o['threads'][k]; c = [top if x is None else 0 if x < cut[0] else 2 if x >= cut[1] else 1 for x in v]
        c = [sorted(c[max(i - 1, 0):i + 2])[min(len(c[max(i - 1, 0):i + 2]) // 2, 1)] for i in range(len(c))]; i = 0; last = -1; parts = []
        while i < len(c) and c[i] < top:                            # from the tip inwards: pieces of one class, each thicker than the one before
            f = i
            while f < len(c) and c[f] <= max(c[i], last): f += 1
            parts.append((i, f, c[i])); last = c[i]; i = f
        keep = []; a0 = 0
        for a_, b_, t in parts:
            if (b_ - a0) * piece >= R('line_taper_min_mm'): keep.append((a0, b_, t)); a0 = b_
        if keep: new.setdefault(id(o), []).append((o, k, e, n, p, s, keep, v)); done += 1
    for v in new.values():
        for o, k, e, n, p, s, keep, w in v:
            if e == 1 and any(q[1] == k and q[2] == 0 for q in v): continue      # (a line free at both ends: the tip at its beginning only)
            a, b, _ = o['edges'][k]; far = b if e == 0 else a; at = lambda t: np.array([np.interp(t, s, p[:, 0]), np.interp(t, s, p[:, 1])]); o['nodes'] = np.array(o['nodes'], float); prev = n; t0 = 0.0
            for a_, b_, t in keep:
                t1 = b_ * piece; o['nodes'] = np.vstack([o['nodes'], at(t1)]); nn = len(o['nodes']) - 1; q = np.vstack([at(t0), p[(s > t0) & (s < t1)], at(t1)]); known = [x for x in w[a_:b_] if x is not None]
                o['edges'].append((prev, nn, q)); o['wide'].append(o['wide'][k]); o['threads'].append(t); o['drawn'].append(round(float(np.median(known)), 3) if known else o['drawn'][k]); prev = nn; t0 = t1
            o['edges'][k] = (prev, far, np.vstack([at(t0), p[s > t0]]))
            if 'bpts' in o: o['bpts'] = o['nodes']
    return done

def beside_bolder(nets, bold):
    """A line that runs right along a bolder one of another colour - the dark edge of a cream contour - cannot be sewn as a line of its own: one thread beside three, or three beside four, half a millimetre apart, are pushed aside or covered,
    and here and there one of them shows. The bolder line speaks for both. (A line with that colour on both its sides lies on it: it stays.) nets: run drawings with o['threads']; bold: [mask of the lines of all other colours that are bolder
    than a hairline, mask of those that are bolder than a thin line] -> (the nets without them, mm left out)"""
    H, W = bold[0].shape; out = []; gone = 0.0
    for o in nets:
        T = o.get('threads')
        if not T or min(T) > 1: out.append(o); continue
        keep = []
        for k, (a, b, p) in enumerate(o['edges']):
            if T[k] > 1 or o['wide'][k] == 0: keep.append(k); continue
            q = np.asarray(p, float); d = np.gradient(q, axis=0) if len(q) > 1 else np.zeros((1, 2)); n = np.stack([-d[:, 1], d[:, 0]], 1) / (np.hypot(*d.T)[:, None] + 1e-9); on = []
            for s_ in (1, -1):
                hit = np.zeros(len(q), bool)
                for far in (1.5, 3.0): v = (q + s_ * n * (o['wide'][k] * PPM / 2 + far)).round().astype(int); hit |= bold[T[k]][v[:, 1].clip(0, H - 1), v[:, 0].clip(0, W - 1)]
                on.append(float(hit.mean()))
            if max(on) >= R('hairline_beside_share') and min(on) < R('hairline_beside_share') / 2: gone += float(np.hypot(*np.diff(q, axis=0).T).sum()) / PPM
            else: keep.append(k)
        if len(keep) == len(o['edges']): out.append(o); continue
        if not keep: continue
        deg = {}
        for k in keep:
            for n_ in o['edges'][k][:2]: deg[n_] = deg.get(n_, 0) + 1
        for v in make_nets([(o['edges'][k][2], deg[o['edges'][k][0]] == 1, deg[o['edges'][k][1]] == 1, (o['wide'][k], T[k], o['drawn'][k])) for k in keep], o.get('thin')):
            t3 = v['wide']; v.update(wide=[x[0] for x in t3], threads=[x[1] for x in t3], drawn=[x[2] for x in t3], mm=o.get('mm'), deps=set(o.get('deps', ())), **({'dep_objs': o['dep_objs']} if 'dep_objs' in o else {})); out.append(v)
    return out, gone

def thin_tail(wd, C):
    """A satin that runs out in a long thin tail (line_taper_min_mm and more): the run line draws the tail - out to the tip and back - and the satin starts only where the stroke is as wide as a satin may be ("run out to the tip and back
    first, and start the satin only where the width reaches 1 mm", subjects_and_small_details.md S5). A tail that stays nearly as wide as that (line_bold_ends_mm) is no tail.
    wd: its widths, C: its middle line, a sample every STEP, the tip last -> how many samples stay a satin; 0: it has no such tail"""
    w_ = ndi.median_filter(wd, 9, mode='nearest'); n = k = len(C)
    while k > 0 and w_[k - 1] < R('run_max_width_mm') * PPM: k -= 1
    return k if n > k >= 3 and arc(C[k - 1:]) >= R('line_taper_min_mm') * PPM and arc(C[:k]) >= max(R('min_stroke_len_mm') * PPM, float(np.median(wd[:k]))) and float(np.median(w_[(k + n) // 2:])) < R('line_bold_ends_mm') * PPM else 0

def tails(o):
    """The same for a column that is the whole of its shape (layers.one_column), not one of the strokes that meet in it -> the run lines that draw its thin tails (sewn first, they start under its end), what they stand for (outlines); the satin itself loses them"""
    if o['kind'] != 'satin' or o.get('dot') or o.get('ring') or len(o['c']) < 2: return [], []
    C, L, Rr = (np.asarray(o[k], float) for k in ('c', 'L', 'R')); s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))])
    if s[-1] < R('line_taper_min_mm') * PPM: return [], []
    t = np.linspace(0, s[-1], max(int(s[-1] / STEP), 2) + 1); C, L, Rr = (np.stack([np.interp(t, s, v[:, i]) for i in (0, 1)], 1) for v in (C, L, Rr)); wd = np.hypot(*(L - Rr).T); a, b = 0, len(C); nets, own, thins = [], [], []; tuck = int(round(R('tip_run_under_mm') * PPM / STEP))
    for side in (1, 0):
        v = slice(a, b); wd_, C_, L_, R_ = (q[v] if side else q[v][::-1] for q in (wd, C, L, Rr)); k = thin_tail(wd_, C_)
        if not k: continue
        pts = C_[max(k - 1 - tuck, 0):]; thins.append(C_[k - 1].copy()); own.append(np.vstack([L_[k - 1:], R_[k - 1:][::-1]]).round().astype(np.int32)); nets.append(dict(kind='net', nodes=np.array([pts[0], pts[-1]]), edges=[(0, 1, np.vstack([pts[:-1:2], pts[-1:]]) if len(pts) > 4 else pts.copy())], wide=[float(np.median(wd_[k:])) / PPM], thin=False, root=None, last=None, deps=set(), tip=True, under=(0,)))
        if side: b = a + k
        else: a = b - k
    if not nets: return [], []
    C, L, Rr, wd = C[a:b], L[a:b], Rr[a:b], wd[a:b]; idx = SW.thin(L, Rr, 0.8 * PPM, 0.035 * PPM)
    o.update(c=C[idx], L=L[idx], R=Rr[idx], width=float(np.median(wd)) / PPM, length=arc(C) / PPM, poly=np.vstack([L, Rr[::-1]]).round().astype(np.int32), thins=list(o.get('thins') or []) + thins, dep_objs=list(o.get('dep_objs') or []) + nets); return nets, own

def make_nets(edges, thin):
    """Run lines -> connected drawings. edges: [(pts, free0, free1, width mm)]. Ends that meet (within 0.6 mm) share a node; an end that comes to another line within that distance makes a node there: the needle walks from the one into the other."""
    if not edges: return []
    ends = [(i, e) for i in range(len(edges)) for e in (0, 1)]; cut = {}
    for i, e in ends:
        if edges[i][1 + e]: continue
        q = np.asarray(edges[i][0], float)[0 if e == 0 else -1]; best = None
        if any(np.hypot(*(np.asarray(edges[j][0], float)[0 if f == 0 else -1] - q)) <= 6.0 for j, f in ends if (j, f) != (i, e)): continue
        for j, v in enumerate(edges):
            p_ = np.asarray(v[0], float)
            if j == i or len(p_) < 3: continue
            d = np.hypot(*(p_[1:-1] - q).T); k = int(d.argmin())
            if d[k] <= 6.0 and (best is None or d[k] < best[0]): best = (float(d[k]), j, k + 1)
        if best: cut.setdefault(best[1], set()).add(best[2])
    if cut:
        new = []
        for j, v in enumerate(edges):
            ks = [0] + sorted(cut.get(j, ())) + [len(v[0]) - 1]
            for n, (a, b) in enumerate(zip(ks, ks[1:])): new.append((np.asarray(v[0], float)[a:b + 1], v[1] and n == 0, v[2] and n == len(ks) - 2, v[3]))
        edges = new
    ends = [(i, e) for i in range(len(edges)) for e in (0, 1)]; xy = np.array([edges[i][0][0 if e == 0 else -1] for i, e in ends]); par = list(range(len(ends)))
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for a, b in cKDTree(xy).query_pairs(r=6.0):
        if not (edges[ends[a][0]][1 + ends[a][1]] and edges[ends[b][0]][1 + ends[b][1]]): par[find(a)] = find(b)
    roots = sorted(set(find(k) for k in range(len(ends)))); nid = {r: n for n, r in enumerate(roots)}
    node_xy = np.array([xy[[k for k in range(len(ends)) if find(k) == r]].mean(0) for r in roots]); comp = list(range(len(roots)))
    def cf(a):
        while comp[a] != a: comp[a] = comp[comp[a]]; a = comp[a]
        return a
    E = []
    for i, (pts, f0, f1, w) in enumerate(edges):
        a, b = nid[find(2 * i)], nid[find(2 * i + 1)]; pts = np.array(pts, float); pts[0], pts[-1] = node_xy[a], node_xy[b]
        E.append((a, b, pts, w)); comp[cf(a)] = cf(b)
    nets = {}
    for a, b, pts, w in E: nets.setdefault(cf(a), []).append((a, b, pts, w))
    out = []
    for es in nets.values():
        ids = sorted(set(n for a, b, _, _ in es for n in (a, b))); re_ = {n: k for k, n in enumerate(ids)}
        out.append(dict(kind='net', nodes=node_xy[ids], edges=[(re_[a], re_[b], pts) for a, b, pts, _ in es], wide=[w for *_, w in es], thin=thin, root=None, last=None))
    return out

def dot_column(shape):
    """One satin across a compact shape, along its long axis. -> (C, PL, PR) or None"""
    ys, xs = np.nonzero(shape)
    if len(ys) < 6: return None
    pts = np.stack([xs, ys], 1).astype(float); mu = pts.mean(0); ax = np.linalg.eigh(np.cov((pts - mu).T))[1][:, 1]; t = (pts - mu) @ ax
    c = mu + np.arange(t.min(), t.max() + 0.5, STEP)[:, None] * ax
    if len(c) < 3: return None
    nrm = np.array([-ax[1], ax[0]]); H, W = shape.shape
    def cast(sign):
        d = np.zeros(len(c)); alive = np.ones(len(c), bool)
        for j in range(1, int(np.hypot(H, W))):
            q = (c + sign * nrm * j).round().astype(int); g = alive & (q[:, 0] >= 0) & (q[:, 0] < W) & (q[:, 1] >= 0) & (q[:, 1] < H); g[g] = shape[q[g, 1], q[g, 0]]
            alive = g; d[alive] = j
            if not alive.any(): break
        return d + 0.5
    return c, c + nrm * cast(1)[:, None], c - nrm * cast(-1)[:, None]

# ------------------------------------------------------------------ the whole
def first_reading(mask, dt, near, all_run, graph=None):
    """The graph of the shape (graph: built already), and what of it is drawn with run lines as a cluster (a drawing of thin
    lines, small lettering).
    -> B (the branches that take part in the hubs), hubs, tips, bean, small, claimed (ink that run lines stand for), run_edges, rings, the widths of the pens"""
    H, W = mask.shape; thin = R('thin_satin_below_mm') * PPM
    B, hubs, tips = graph if graph is not None else build_graph(mask, dt); zones(B, hubs, mask)
    if near is not None: side_labels(B, near, H, W)
    cl, bean, small = thin_clusters(mask, dt, B, all_run)
    claimed = np.zeros((H, W), np.uint8); run_edges = []; rings = []; gone = []; most = R('run_max_width_mm') * R('like_width_ratio') * PPM
    for k in bean:
        if bean[k] < R('run_max_width_mm'): continue               # 1.0-1.5 mm strokes of small lettering: two run lines, one along each edge, a quarter width in
        m_ = (cl == k) & mask; claimed[m_] = 1; r_ = max(1, int(round(bean[k] * PPM / 4)))
        inner = cv2.erode(m_.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r_ + 1, 2 * r_ + 1)))
        for cnt in cv2.findContours(inner, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)[0]:
            r = cnt[:, 0, :].astype(float)
            if len(r) < 8: continue
            cut = list(range(0, len(r) - 5, 10)) if len(r) >= 25 else [0, len(r) // 2]; r2 = np.vstack([r, r[:1]]); cut2 = cut + [len(r)]
            rings.append(dict(kind='net', nodes=r[cut], edges=[(i, (i + 1) % len(cut), r2[cut2[i]:cut2[i + 1] + 1]) for i in range(len(cut))], thin=True, root=None, last=None))
    widths = pens(B, hubs); B = swellings(B, hubs, tips, mask, near); mine = {h for b in B if b['pen'] in ('run', 'under') for k, h in b['ends'] if k == 'hub'}; keep = []; own = {}
    for b in B:                                                      # the short links in such a drawing are its own; so is a barb on it that reaches out as far as a stroke is long. (What is shorter is the way of the skeleton into the corners of a blunt end)
        if b['pen'] or b['runs'] or b.get('swell'): continue
        at = [h for k, h in b['ends'] if k == 'hub']
        if at and all(h in mine for h in at): b['pen'] = 'run' if len(at) == 2 or float(b['s'][-1]) - hubs[at[0]]['r'] >= R('min_stroke_len_mm') * PPM else 'spur'
    for b in B:
        if b['pen'] == 'spur':
            e = 0 if b['ends'][0][0] == 'hub' else 1; own.setdefault(b['ends'][e][1], []).append(b['xy'][-1 if e == 0 else 0])
    for b in B:
        if b['pen'] == 'under':                                      # the run below a satin that lies on a line: the thread goes through there, once
            pts = b['xy'].copy()
            for e in (0, 1):
                if b['ends'][e][0] == 'hub': pts[0 if e == 0 else -1] = hubs[b['ends'][e][1]]['c']
            run_edges.append((np.vstack([pts[:-1:3], pts[-1:]]) if len(pts) > 6 else pts, b['ends'][0][0] == 'tip', b['ends'][1][0] == 'tip', 0.0, True)); continue
        run = b['pen'] in ('run', 'spur') and not (b['cl'] in bean and bean[b['cl']] >= R('run_max_width_mm'))
        if run or b['cl'] in bean and (bean[b['cl']] >= R('run_max_width_mm') or not b['fat']):      # in a drawing of run lines a stroke is a run line unless the shape is as wide as a satin there
            if (run or bean[b['cl']] < R('run_max_width_mm')) and b['pen'] != 'spur':
                pts = b['xy'].copy()
                for e in (0, 1):
                    if b['ends'][e][0] == 'hub': pts[0 if e == 0 else -1] = hubs[b['ends'][e][1]]['c']
                q = pts[::3] if len(pts) > 6 else pts
                if (len(pts) - 1) % 3 and len(pts) > 6: q = np.vstack([q, pts[-1:]])
                for e in (0, 1):                                    # an end that opens into a fork: straight on to where the fork ends
                    h = b['ends'][e][1]
                    if b['ends'][e][0] != 'hub' or h not in own or sum(1 for o in B if o['pen'] != 'spur' for k, h_ in o['ends'] if k == 'hub' and h_ == h) != 1: continue
                    c, i_ = q[0 if e == 0 else -1], min(4, len(q) - 1); t = unit(c - q[i_ if e == 0 else -1 - i_]); far = max(float((v - c) @ t) for v in own[h])
                    if far > 0: q = np.vstack([c + t * far, q]) if e == 0 else np.vstack([q, c + t * far])
                run_edges.append((q, b['ends'][0][0] == 'tip', b['ends'][1][0] == 'tip', b['w'] / PPM, True))
                cv2.polylines(claimed, [b['xy'].round().astype(np.int32)], False, 1, max(2, int(min(b['w'], most)) + 3))      # (a run line covers no more than its threads: a pupil on the line of an eye is left over, and sewn by itself)
            b['mouth'] = b['pen'] == 'run'; gone.append(b)          # it takes no part in the hubs ...
        else: keep.append(b)
    meet = {h for b in keep if b['runs'] for k, h in b['ends'] if k == 'hub'}
    for b in gone:                                                   # ... unless a satin goes past there: its side is open where the line comes to it, and it must know (else its edge goes round what the lines close in, the white of an eye)
        at = [k == 'hub' and h in meet for k, h in b['ends']]
        if b['mouth'] and b['runs'] and (any(at) or any(k == 'gnd' for k, _ in b['ends'])): b['ends'] = [v if at[e] else ('tip', -1) for e, v in enumerate(b['ends'])]; keep.append(b)
    B = keep
    return B, hubs, tips, bean, small, claimed, run_edges, rings, widths

def one_way(pieces, pens=()):
    """A run line and a thin satin are a fraction of a millimetre apart, and lines drawn alike must not come out as one here and the other there (the veins of a wing, the barbs of a feather). Of one kind
    are first the strokes of a row: three long ones or more side by side, alike in width and length, each with a free tip (whiskers, lashes), whatever each of them hangs on (one of them starts at the line
    of an eye: it is a whisker all the same). Then the thin strokes that hang on the same stroke; a stroke and the one it stops at, if both are drawn equally thick (one pen); and kinds whose middle width
    (like_width_ratio) and middle length (like_length_ratio) are alike, wherever they are: the left wing and the right one. No kind goes from one width to its double: it is parted where the widths leave the widest gap. The middle width of
    a kind (by length) says how all of it is sewn, as far as it can be: a run line up to run_max_width_mm times like_width_ratio, a satin from satin_min_draw_mm. One line or two as thick as the lines of a net (pens) are drawn with
    its pen, and sewn as the net is. Sets p['run'] of every piece.
    -> how many were changed, the kinds of three long lines (band_min_aspect) and more that are run lines: (middle width, middle length: mm)"""
    lim, r, least = R('run_max_width_mm'), R('like_width_ratio'), R('satin_min_draw_mm'); ids = [n for n, p in enumerate(pieces) if p.get('fin') is not None and p['wrun'] < R('thin_satin_below_mm') and p['w90'] < R('thin_satin_below_mm')]; up = {n: n for n in ids}      # (a line with a body on it - the lid of an eye with its pupil - is no thin line)
    def root(n):
        while up[n] != n: n = up[n]
        return n
    W_, L_ = {n: max(pieces[n]['wrun'], 1e-3) for n in ids}, {n: max(pieces[n]['len'], 1e-3) for n in ids}; ratio = lambda x, y: max(x, y) / min(x, y); hang = {n: {m for m in pieces[n].get('wait') or () if not isinstance(m, tuple)} for n in ids}
    long_ = [n for n in ids if 'tip' in pieces[n]['kinds'] and L_[n] >= R('band_min_aspect') * W_[n]]; at = {n: pieces[n]['fin'][2].mean(0) / PPM for n in long_}; row = {}
    for i, n in enumerate(long_):
        for m in long_[:i]:
            if ratio(W_[n], W_[m]) <= r and ratio(L_[n], L_[m]) <= R('like_length_ratio') and np.hypot(*(at[n] - at[m])) <= max(L_[n], L_[m]): up[root(n)] = root(m)
    for n in long_: row.setdefault(root(n), set()).add(n)
    up = {n: n for n in ids}; row = {n: min(v) for v in row.values() if len(v) >= 3 for n in v}; up.update(row)
    for i, n in enumerate(ids):
        for m in ids[:i]:
            v = ratio(W_[n], W_[m]); one = n in row, m in row
            if (hang[n] & hang[m] and one[0] == one[1] and v <= R('group_shape_ratio') and ratio(L_[n], L_[m]) <= R('group_length_ratio')) or ((m in hang[n] or n in hang[m]) and not any(one) and v <= r and max(W_[n], W_[m]) <= lim * r): up[root(n)] = root(m)
    def mid(g, f):                                                   # the middle by length
        v = sorted((f[n], L_[n]) for n in g); c = np.cumsum([l for _, l in v]); return v[int(np.searchsorted(c, c[-1] / 2))][0]
    def part(g):
        g = sorted(g, key=W_.get)
        if W_[g[-1]] <= 2 * W_[g[0]]: return [g]
        k = max(range(1, len(g)), key=lambda i: W_[g[i]] / W_[g[i - 1]]); return part(g[:k]) + part(g[k:])
    gs = {}
    for n in ids: gs.setdefault(root(n), []).append(n)
    gs = [(q, mid(q, W_), mid(q, L_)) for g in gs.values() for q in part(g)]
    while len(gs) > 1:                                               # like kinds are one kind: the two most alike first
        c = min((max(ratio(a[1], b[1]) / r, ratio(a[2], b[2]) / R('like_length_ratio')), i, j) for i, a in enumerate(gs) for j, b in enumerate(gs[:i]))
        if c[0] > 1: break
        g = gs[c[1]][0] + gs[c[2]][0]; gs = [x for k, x in enumerate(gs) if k not in c[1:]] + [(g, mid(g, W_), mid(g, L_))]
    n_ = 0; kinds = []
    for g, w, l in gs:
        if len(g) >= 3 and w < lim and l >= R('band_min_aspect') * w: kinds.append((w, l))
        if len(g) < 3: w = min(((ratio(w, m), m) for m, lo, hi in pens if lo <= w <= hi or ratio(w, m) <= r), default=(1, w))[1]
        for n in g:
            p = pieces[n]; v = bool(W_[n] < least or (not p.get('pen') and w < lim and W_[n] <= lim * r and (p['run'] or W_[n] >= lim))); n_ += v != p['run']; p['run'] = v      # (a stroke thinner than a run line that is a satin already has a tip that asks for it)
    return n_, kinds

def decompose(mask, near=None, ground=None, all_run=False, debug=None, _pre=None, _keep=frozenset(), _round=1, give=None, rims=True, again=True, _carry=frozenset(), front=None, _fine=frozenset()):
    """mask: the shape (bool).  near: label of the nearest pixel outside the shape, for every pixel (what a stroke separates:
    an outline has two different neighbours, a mark the same one on both sides).  ground: stitching of the same ink sewn
    before these strokes (a solid dark area). Where it begins is no edge: a stroke's free end runs onto it by the rulebook
    overlap, and ink that lies between it and a real edge, or that the strokes leave uncovered next to it, is its rim.
    give: a dict that receives 'ground', the part of the mask that is such a rim (to be sewn with the ground).
    rims=False: the mask was read with its ground before and the rims are taken out of it already: what borders the ground
    now is a stroke that runs along it (only what the strokes leave uncovered next to the ground still goes to it).
    again: what the strokes leave uncovered (hole_min_mm2 or more in one piece) is read once more, by itself, with the ink
    around it as its ground: a thorn on the side of a band is a stroke of its own that hangs on the band. It goes under
    the band by the rulebook overlap and is sewn before it.
    -> objects (satin columns: kind, c, L, R, width mm, length mm, chain, poly, deps, ends[, outline, sides, dot]; run
       drawings: kind 'net'), rest (what no column covers), covered (count per pixel), info, as_run (drawn with run lines)"""
    mask = np.asarray(mask, bool); H, W = mask.shape; ov = R('overlap_design_mm') * PPM; thin = R('thin_satin_below_mm') * PPM
    if _pre is not None: mask, gnd, rim, dt, dto, allowed, B, hubs, tips, bean, small, claimed, run_edges, rings, pens_ = _pre; claimed = claimed.copy(); run_edges = list(run_edges)
    else:
        gnd = None if ground is None or not np.any(ground) else np.asarray(ground, bool); rim = np.zeros((H, W), bool); graph = None
        if gnd is not None and rims:                                 # what is the rim of the ground is taken out first: it is no stroke, and its edge to the ground no edge
            B0, hubs0, tips0 = build_graph(mask, ndi.distance_transform_edt(mask)); B0, rim = cut_rims(B0, tips0, mask, gnd)
            if rim.any(): mask = mask & ~rim; gnd = gnd | rim; graph = (B0, hubs0, tips0)
        dt = ndi.distance_transform_edt(mask); dto = ndi.distance_transform_edt(~mask); allowed = mask if gnd is None else mask | (gnd & (dto <= ov))
    gnd_at = None if gnd is None else cv2.dilate(gnd.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    def hangs(free):
        """The pieces of `free` that touch the ground: ink of the ground's own colour with nothing sewn on it is the ground's."""
        if gnd_at is None or not free.any(): return np.zeros((H, W), bool)
        lab, k = ndi.label(free, np.ones((3, 3))); on = np.zeros(k + 1, bool); on[np.unique(lab[gnd_at & free])] = True; on[0] = False; return on[lab]
    def inside(q):
        x, y = int(round(q[0])), int(round(q[1])); return 0 <= x < W and 0 <= y < H and bool(allowed[y, x])
    if _pre is None: B, hubs, tips, bean, small, claimed, run_edges, rings, pens_ = first_reading(mask, dt, near, all_run, graph)
    _pre = (mask, gnd, rim, dt, dto, allowed, B, hubs, tips, bean, small, claimed.copy(), list(run_edges), rings, pens_)
    def off_edge(pts):
        q = np.asarray(pts).round().astype(int)
        if (q[:, 0] < 0).any() or (q[:, 0] >= W).any() or (q[:, 1] < 0).any() or (q[:, 1] >= H).any(): return 1e9
        return float(np.maximum(dt[q[:, 1], q[:, 0]] - 1, dto[q[:, 1], q[:, 0]]).max())
    ink = mask if gnd is None else (mask | gnd); E = RL.edge_of(ink)
    holes_at = [None]; hole_px = [None]
    def openings(i):
        """The small closed openings of the shape that a branch goes past, seen from its middle (a letter's counter)"""
        if holes_at[0] is None:
            lab, k = ndi.label(np.pad(~ink, 1, constant_values=True)); lab = np.where(lab == lab[0, 0], 0, lab)[1:-1, 1:-1]; holes_at[0] = lab; hole_px[0] = np.bincount(lab.ravel(), minlength=k + 1)
        q = B[i]['xy']; m_ = len(q) // 2; t = unit(q[min(m_ + 4, len(q) - 1)] - q[max(m_ - 4, 0)]); out = []
        for sg in (1, -1):
            for k in range(1, int(3 * B[i]['h'][m_]) + 6):
                x, y = (int(round(v)) for v in q[m_] + sg * k * np.array([-t[1], t[0]]))
                if not (0 <= x < W and 0 <= y < H): break
                if not ink[y, x]:
                    if holes_at[0][y, x] and hole_px[0][holes_at[0][y, x]] <= (R('counter_max_widths') * B[i]['w']) ** 2: out.append(int(holes_at[0][y, x]))
                    break
        return out
    link, stop = pair(B, hubs, near is not None, off_edge, _keep, inside, _carry, openings, E, front, _fine); chains, closed = chain_up(B, link); chain_of = {i: k for k, seq in enumerate(chains) for i, _ in seq}
    lo = R('satin_min_draw_mm') * PPM / 2; tmax = R('junction_turn_max_deg'); pieces = []
    hidden = {}
    for h, hub in enumerate(hubs):
        if hub.get('under'): (i, e), (j, f) = hub['under']; hidden[len(chains)] = h; chains.append([(i, 1 - e), (j, f)]); closed.append(False)
    # ---- every chain: its middle, cut at its sharp corners into pieces
    OWN = not os.environ.get('OLD_RAILS'); mids = {}; tcut = R('corner_cut_deg') if OWN else tmax
    def split(c, w, f, n0, k0, k1, depth=0, a=0):
        i = corner_at(c, w, f, tcut, shape=E) if depth < 6 else None
        if i is None: return [dict(c=c, w=w, f=f, n0=n0, kinds=[k0, k1], ab=(a, a + len(c) - 1))]
        return split(c[:i + 1], w[:i + 1], f[:i + 1], n0[:i + 1], k0, 'corner', depth + 1, a) + split(c[i:], w[i:], f[i:], n0[i:], 'corner', k1, depth + 1, a + i)
    for k, seq in enumerate(chains):
        if all(B[i].get('spur') for i, _ in seq): continue
        pts, wm, fl, kinds, nr = middle(seq, B, hubs, stop, inside, closed[k], ov, off_edge); ring = closed[k] and len(pts) > 8
        if ring and np.hypot(*(pts[0] - pts[-1])) > 1e-6: pts, wm, fl, nr = np.vstack([pts, pts[:1]]), np.concatenate([wm, wm[:1]]), np.concatenate([fl, fl[:1]]), np.vstack([nr, nr[:1]])
        c, w, f, nx, ny = resample(pts, STEP, np.maximum(wm, 1.0), fl, nr[:, 0], nr[:, 1]); n0 = np.stack([nx, ny], 1)
        if len(c) < 2: continue
        if ring:
            cc, wc, fc, nc = c[:-1], w[:-1], f[:-1], n0[:-1]; i = corner_at(cc, wc, fc, tcut, True, E)
            if i is None:                                            # it starts in the middle of its longest measured stretch and laps its start
                rr = np.flatnonzero(np.diff(np.concatenate([[0], (fc == REL).astype(int), [0]]))); best = max(((rr[j + 1] - rr[j], rr[j]) for j in range(0, len(rr), 2)), default=(0, 0))
                at_ = int(best[1] + best[0] // 2); cc, wc, fc, nc = np.roll(cc, -at_, 0), np.roll(wc, -at_), np.roll(fc, -at_), np.roll(nc, -at_, 0); mids[k] = dict(C=np.vstack([cc, cc[:1]]), w=np.append(wc, wc[0]), f=np.append(fc, fc[0]), closed=True); j = min(int(round(R('loop_overlap_mm') * PPM / STEP)) + 1, len(cc) - 1)
                pieces.append(dict(chain=k, c=np.vstack([cc, cc[:j]]), w=np.concatenate([wc, wc[:j]]), f=np.concatenate([fc, fc[:j]]), n0=np.vstack([nc, nc[:j]]), kinds=['ring', 'ring'], body=len(cc) + 1, ab=(0, len(cc)))); continue
            c, w, f, n0 = np.vstack([np.roll(cc, -i, 0), cc[i:i + 1]]), np.concatenate([np.roll(wc, -i), wc[i:i + 1]]), np.concatenate([np.roll(fc, -i), fc[i:i + 1]]), np.vstack([np.roll(nc, -i, 0), nc[i:i + 1]]); kinds = ['corner', 'corner']
        mids[k] = dict(C=c, w=w, f=f, closed=False); segs = split(c, w, f, n0, kinds[0], kinds[1]); base = len(pieces); joints = [(j, j + 1) for j in range(len(segs) - 1)] + ([(len(segs) - 1, 0)] if ring else [])
        for ja, jb in joints:                                        # at a corner each leg is taken from where the bend begins and runs on straight: the wider out to the outer edge, the other under it
            A, Bq = segs[ja], segs[jb]; wc = float(A['w'][-1]); m = max(1, int(round(0.5 * wc / STEP))); q = max(2, int(round(0.6 * wc / STEP)))
            na, nb = max(len(A['c']) - m, min(3, len(A['c']))), min(m, max(len(Bq['c']) - 3, 0)); ca, cb = A['c'][:na], Bq['c'][nb:]
            wa, wb = float(np.median(A['w'][max(na - 3 * q, 0):na])), float(np.median(Bq['w'][nb:nb + 3 * q])); a_main = wa >= wb if max(wa, wb) > R('leg_width_same_ratio') * min(wa, wb) else leg_first(ca, cb)
            far = {True: 1.5 * max(wa, wb) + 20 + m * STEP, False: m * STEP + max(wa, wb) / 2 + ov + 6}
            ext = run_out(ca[-1], unit(ca[-1] - ca[max(na - 1 - q, 0)]), inside, far[a_main])[1::2]
            A['c'], A['w'], A['f'], A['n0'] = np.vstack([ca, ext]), np.concatenate([A['w'][:na], np.full(len(ext), wa)]), np.concatenate([A['f'][:na], np.full(len(ext), ZONE, np.int8)]), np.vstack([A['n0'][:na], np.full((len(ext), 2), np.nan)])
            cb = Bq['c'][nb:]                                        # (a ring with one corner is one piece that meets itself: its start is taken from what its end left of it)
            ext = run_out(cb[0], unit(cb[0] - cb[min(q, len(cb) - 1)]), inside, far[not a_main])[1::2]
            Bq['c'], Bq['w'], Bq['f'], Bq['n0'] = np.vstack([ext[::-1], cb]), np.concatenate([np.full(len(ext), wb), Bq['w'][nb:]]), np.concatenate([np.full(len(ext), ZONE, np.int8), Bq['f'][nb:]]), np.vstack([np.full((len(ext), 2), np.nan), Bq['n0'][nb:]])
            if a_main: A['kinds'][1] = 'main'; Bq['kinds'][0] = ('cstop', base + ja)
            else: Bq['kinds'][0] = 'main'; A['kinds'][1] = ('cstop', base + jb)
        for sg in segs: sg['chain'] = k; sg['body'] = None; pieces.append(sg)
    # ---- pass 1: every piece whole, by its own model
    for p in pieces:
        nrm, L, Rr = rails(p['c'], p['w'], allowed, p['f'], n0=p['n0'], gnd=gnd); p['PL'] = p['c'] + nrm * np.maximum(L, lo)[:, None]; p['PR'] = p['c'] - nrm * np.maximum(Rr, lo)[:, None]
        nb = p['body'] or len(p['c']); p['poly1'] = np.vstack([p['PL'][:nb], p['PR'][:nb][::-1]]).round().astype(np.int32); p['box'] = cv2.boundingRect(p['poly1'])
    for p in pieces:
        if p['chain'] in hidden: p['hide'] = under_two(p, chains[p['chain']], B, hubs[hidden[p['chain']]]['hold'])
    pieces = [p for p in pieces if p.get('hide') is not False]
    if debug is not None: debug['pieces1'] = [dict(c=p['c'].copy(), PL=p['PL'].copy(), PR=p['PR'].copy(), kinds=list(p['kinds']), f=p['f'].copy(), w=p['w'].copy()) for p in pieces]
    by_chain = {}; body1 = np.zeros((H, W), np.int32)               # which stroke lies where, each whole by its own model: where two lie on each other, the one that stops there lies under the one it stops at
    for n_, p in enumerate(pieces): by_chain.setdefault(p['chain'], []).append(n_)
    def lies_at(m_, sp, sl=slice(None)):
        """Is piece m_ the part of the stroke `sp` stops at that lies at that hub? (A stroke cut at its corners has several, and another of them can pass close by: the upper bowl of a B is no part of its stem.)"""
        th = hubs[sp['hub']].get('through', ()); c_ = pieces[m_]['c'][sl]
        if not len(c_): return False
        for j, f in (th if sp['onto'] in th else (sp['onto'],)):
            st = B[j]['st'][f]
            if float(np.hypot(*(c_ - st['p']).T).min()) <= max(4.0, 0.4 * st['w']): return True
        return False
    above = {n_: set() for n_ in range(len(pieces))}                 # the pieces a piece stops under
    stops_at = {}; also = {}
    for n_, p in enumerate(pieces):
        for side in (0, 1):
            kind = p['kinds'][side]
            if isinstance(kind, tuple): above[n_].add(kind[1]); continue
            if kind != 'stop': continue
            seq = chains[p['chain']]; i, e = (seq[0][0], seq[0][1]) if side == 0 else (seq[-1][0], 1 - seq[-1][1]); sp = stop.get((i, e))
            if sp and isinstance(sp['onto'], tuple):
                q = hubs[sp['hub']]['c']; far = hubs[sp['hub']]['r'] + 3 * ov + 10; round_ = {v for b_ in ([b_ for b_, _ in hubs[sp['hub']].get('through', ())]) for v in openings(b_)} & set(openings(i)); stops_at.setdefault(sp['hub'], []).append((-B[i]['st'][e]['w'] * (R('leg_width_same_ratio') if round_ else 1.0), n_, side))      # (a bowl goes back to its stem and the leg stops under it, whichever is a hair wider)
                for m_ in by_chain.get(chain_of.get(sp['onto'][0]), []):
                    x, y, w_, h_ = pieces[m_]['box']
                    if m_ != n_ and x - far <= q[0] <= x + w_ + far and y - far <= q[1] <= y + h_ + far and lies_at(m_, sp): above[n_].add(m_)
    for h, lst in stops_at.items():                                  # strokes that stop at one hub lie on each other too where their bodies meet there: the thinner under the wider. So an end is cut at the first stroke it comes under, whichever that is
        lst.sort()
        for a_, (_, n_, side) in enumerate(lst):
            p = pieces[n_]; nz = int((p['f'] != ZONE).argmax()) if side == 0 else int((p['f'][::-1] != ZONE).argmax())
            if nz < 1: continue
            sl = slice(0, nz) if side == 0 else slice(len(p['c']) - nz, None); pts = np.vstack([p['c'][sl], p['PL'][sl], p['PR'][sl]]).astype(np.float32)
            for _, m_, _ in lst[:a_]:
                if m_ == n_ or m_ in above[n_] or n_ in above[m_]: continue
                x, y, w_, h_ = pieces[m_]['box']; g = (pts[:, 0] >= x) & (pts[:, 0] <= x + w_) & (pts[:, 1] >= y) & (pts[:, 1] <= y + h_)
                if g.any() and any(cv2.pointPolygonTest(pieces[m_]['poly1'], (float(q_[0]), float(q_[1])), False) >= 0 for q_ in pts[g]): above[n_].add(m_); also.setdefault((n_, side), []).append(m_)
    for n_, p in enumerate(pieces):                                  # a stroke that goes under two others: at each end under the one it shares that tip with
        if not p.get('hide'): continue
        p['kinds'] = ['stop', 'stop']; p['onto'] = []; q = hubs[hidden[p['chain']]]['c']; far = hubs[hidden[p['chain']]]['r'] + 3 * ov + 10
        for i, _ in (chains[p['chain']][0], chains[p['chain']][-1]):
            p['onto'].append([m_ for m_ in by_chain.get(chain_of.get(i), []) if m_ != n_ and pieces[m_]['box'][0] - far <= q[0] <= pieces[m_]['box'][0] + pieces[m_]['box'][2] + far and pieces[m_]['box'][1] - far <= q[1] <= pieces[m_]['box'][1] + pieces[m_]['box'][3] + far])
        above[n_] |= {m_ for v in p['onto'] for m_ in v}
    left = set(range(len(pieces))); paint = []
    while left:                                                      # a piece is drawn once everything that stops under it is drawn (a ring of such pieces is broken at its first)
        go = [n_ for n_ in sorted(left) if not any(n_ in above[m_] for m_ in left if m_ != n_)] or [min(left)]
        paint += go; left -= set(go)
    for n_ in paint: geom.cover(body1, pieces[n_]['poly1'], n_ + 1)
    # ---- the dots: hubs far wider than the strokes that meet in them
    blobs = {}
    if any(h.get('blob') for h in hubs):
        skl = np.zeros((H, W), np.int32)
        for i, b in enumerate(B): q = b['xy'].astype(int); skl[q[:, 1], q[:, 0]] = -(i + 1)
        for h, hub in enumerate(hubs):
            if not hub.get('blob'): continue
            skl[hub['pix'][:, 1], hub['pix'][:, 0]] = h + 1
            for i, e in hub['ends']:
                b = B[i]; st = b['st'][e]; idx = np.arange(0, st['i'] + 1) if e == 0 else np.arange(st['i'], len(b['xy'])); q = b['xy'][idx].astype(int); skl[q[:, 1], q[:, 0]] = h + 1
        ix = ndi.distance_transform_edt(skl == 0, return_indices=True)[1]; terr = skl[ix[0], ix[1]]
        for h, hub in enumerate(hubs):
            if not hub.get('blob'): continue
            sh = (terr == h + 1) & mask; col = dot_column(sh)
            if col is not None: blobs[h] = dict(col=col, poly=np.vstack([col[1], col[2][::-1]]).round().astype(np.int32), shape=sh)
    # ---- pass 2: the ends that stop under another stroke are cut there
    crops = {}
    def crop(key, PL, PR, depth):
        """Where a stroke that stops under this column may not go: (x0, y0, deeper than `depth` from its rails, in it or on its rails)"""
        key = (key, int(round(depth * 2)))
        if key not in crops:
            crops[key] = RL.crop(PL, PR, depth, STEP)
        return crops[key]
    def whom(n_, p, side):
        """What the end `side` of piece p stops under: [(piece index | ('blob', hub) | None: itself, the rails of that)]"""
        kind = p['kinds'][side]
        if isinstance(kind, tuple): return [(kind[1], pieces[kind[1]]['rails'])]
        if kind != 'stop': return []
        if p.get('onto'): return [(m_, pieces[m_]['rails']) for m_ in p['onto'][side]]
        seq = chains[p['chain']]; i, e = (seq[0][0], seq[0][1]) if side == 0 else (seq[-1][0], 1 - seq[-1][1]); sp = stop.get((i, e)); out = [(m_, pieces[m_]['rails']) for m_ in also.get((n_, side), ())]
        if sp is None or sp['onto'] is None: return out
        if sp['onto'] == 'blob': return out + ([(('blob', sp['hub']), blobs[sp['hub']]['col'][1:3])] if sp['hub'] in blobs else [])
        q = hubs[sp['hub']]['c']; far = hubs[sp['hub']]['r'] + 3 * ov + 10
        for m_ in by_chain.get(chain_of.get(sp['onto'][0]), []):
            x, y, w_, h_ = pieces[m_]['box']
            if not (x - far <= q[0] <= x + w_ + far and y - far <= q[1] <= y + h_ + far) or not lies_at(m_, sp): continue
            if m_ != n_: out.append((m_, pieces[m_]['rails'])); continue
            nz = int((p['f'][::-1] == ZONE).argmin()) if side == 1 else int((p['f'] == ZONE).argmin()); ne = nz + int(round(3 * B[i]['st'][e]['w'] / STEP)); nb = len(p['rails'][0]) - ne      # it stops at itself (a 6, an e): under the rest of it, not under its own end
            if nb >= 4 and lies_at(m_, sp, slice(0, nb) if side == 1 else slice(ne, None)): out.append((None, tuple(v[:nb] if side == 1 else v[ne:] for v in p['rails'])))
        return out
    def targets(n_, p, side):
        """What the end `side` of piece p stops under: [(crop, piece index | ('blob', hub) | None)]"""
        kind = p['kinds'][side]; out = []
        if isinstance(kind, tuple):
            tp = pieces[kind[1]]; out.append((crop(kind[1], *tp['rails'], min(R('overlap_small_mm') * PPM, max(float(np.median(tp['w'])) / 2 - 1, 0.5))), kind[1])); return out
        if kind != 'stop': return out
        if p.get('onto'): return [(crop(m_, *pieces[m_]['rails'], min(R('overlap_oblique_mm') * PPM, max(float(np.median(pieces[m_]['w'])) / 3, 0.5))), m_) for m_ in p['onto'][side]]
        seq = chains[p['chain']]; i, e = (seq[0][0], seq[0][1]) if side == 0 else (seq[-1][0], 1 - seq[-1][1]); sp = stop.get((i, e))
        if sp is None or sp['onto'] is None: return out
        for m_ in also.get((n_, side), ()):                          # the other strokes that stop there and lie over it
            tp = pieces[m_]; out.append((crop(m_, *tp['rails'], min(R('overlap_small_mm') * PPM, max(float(np.median(tp['w'])) / 2 - 1, 0.5))), m_))
        if sp['onto'] == 'blob':
            if sp['hub'] in blobs: out.append((crop(('blob', sp['hub']), blobs[sp['hub']]['col'][1], blobs[sp['hub']]['col'][2], ov), ('blob', sp['hub'])))
            return out
        st = B[i]['st'][e]; j, f = sp['onto']; tk = chain_of.get(j)
        if tk is None: return out
        wt = B[j]['st'][f]['w']; obl = angle(st['t'], B[j]['st'][f]['t']); obl = min(obl, 180 - obl)
        d = R('overlap_thin_mm') * PPM if (wt <= thin and st['w'] <= thin) else R('overlap_small_mm') * PPM if (wt < R('lettering_scale_mm') * PPM and near is None) else ov
        if obl < R('oblique_below_deg') and d > 0: d = max(d, R('overlap_oblique_mm') * PPM)
        d = min(d, max(wt / 2 - 1, 0.5)); q = hubs[sp['hub']]['c']; far = hubs[sp['hub']]['r'] + 3 * ov + 10; slant[(n_, side)] = obl; depth_of[(n_, side)] = d
        for m_ in by_chain.get(tk, []):
            tp = pieces[m_]; x, y, w_, h_ = tp['box']
            if not (x - far <= q[0] <= x + w_ + far and y - far <= q[1] <= y + h_ + far) or not lies_at(m_, sp): continue
            if m_ != n_: out.append((crop(m_, *tp['rails'], d), m_)); continue
            nz = int((p['f'][::-1] == ZONE).argmin()) if side == 1 else int((p['f'] == ZONE).argmin())      # it stops at itself (a 6, an e): under the rest of it, not under its own end
            ne = nz + int(round(3 * st['w'] / STEP)); nb = len(p['c']) - ne
            sl = slice(0, max(nb, 0)) if side == 1 else slice(ne, None)
            if nb >= 4 and lies_at(m_, sp, sl): out.append((crop((m_, side), p['PL'][sl], p['PR'][sl], d), None))      # (the rest of it must be what runs through there: its own end, carried on into that hub, is not)
        return out
    rw = R('run_max_width_mm') * PPM
    def tip_cut(PL, PR, C, tail=False):
        """A column whose last sample is a tip: the number of samples that stay a satin if the rest, down to the tip, is to be a
        run line; 0 if it is not to be cut. The satin goes on for as long as the stroke is as wide as the narrowest satin
        (below that the rails are held apart, so there their distance is that width). What lies beyond is the stroke's own
        tip and the satin runs out in it, at its narrowest - unless that tip is a line of its own, at least twice as long as
        the stroke is wide (a lash, a whisker: as a satin it would be a bar where the drawing has a hairline). What is left
        of the satin must be a stroke of its own, and not much shorter than the run line.
        tail: a stroke that is a satin all the same runs out in a long thin tail (thin_tail)."""
        wd = np.hypot(*(PL - PR).T); n = len(C); k = n
        while k > 0 and wd[k - 1] <= 2 * lo + 0.5: k -= 1
        if n > k >= 3:
            thin_len, kept, wk = arc(C[k - 1:]), arc(C[:k]), float(np.median(wd[:k]))
            if thin_len >= max(R('tip_run_min_mm') * PPM, 2 * wk) and wk >= rw and kept >= max(R('min_stroke_len_mm') * PPM, 2 * wk) and thin_len <= R('tip_run_max_ratio') * kept: return k
        return thin_tail(wd, C) if tail else 0
    objs, covered = [], np.zeros((H, W), np.uint8); waits = {}; n_stop = 0; slant = {}; depth_of = {}
    # the rails are the outline of the shape (rails.py), not what was measured from the middle: every piece is laid onto it,
    # first by itself (its rails are what other strokes stop under), then with the ends that stop
    short = R('satin_end_short_mm') * PPM
    held = {}
    for hub in hubs:
        for i, q in hub.get('hold', ()): held.setdefault(i, []).append(q)
    def lay(n_, stops=(None, None)):
        """The piece on the outline. stops: for each end, the test of the stroke it stops under (or nothing)"""
        p = pieces[n_]; me = n_ + 1
        def mine(q):
            x, y = int(round(q[0])), int(round(q[1])); return 0 <= x < W and 0 <= y < H and bool(allowed[y, x]) and body1[y, x] in (0, me)
        ends = [('stop', stops[e]) if stops[e] else ('free', mine) if p['kinds'][e] == 'tip' else ('free', inside) if p['kinds'][e] == 'main' else ('keep', None) for e in (0, 1)]      # (the leg that runs through at a corner lies over the other one)
        nb = p['body'] or len(p['PL']); hold = list(p.get('hide') or ())
        for i, _ in (() if p.get('hide') else chains[p['chain']]):
            for q in held.get(i, ()):                                # (the samples that lie on that branch, and beyond it)
                d = cKDTree(B[i]['xy']).query(p['c'][:nb])[0]; k = np.flatnonzero(d <= 3.0)
                if not len(k): continue
                i0, i1 = int(k[0]), int(k[-1]) + 1; m_ = (i0 + i1) // 2; at_ = i0 if m_ > nb // 2 else i1 - 1
                if p['kinds'][1 if m_ > nb // 2 else 0] != 'tip': continue
                r = int(np.hypot(*(p['PR'][at_] - q)) < np.hypot(*(p['PL'][at_] - q))); hold.append((i0, nb, 1 - r) if m_ > nb // 2 else (0, i1, 1 - r))
        return RL.refit(E, p['PL'][:nb], p['PR'][:nb], ends, lo, STEP, short=short, closed=bool(p['body']), hold=hold)
    if OWN:
        E1 = copy.copy(RL.edge_of(mask)); E1.m = ink; LN = LW.Lines(E1, B, chains, mids, STEP); share = R('line_end_under_share')
        if debug is not None and debug.get('only') == 'lines': debug.update(LN=LN, mids=mids, chains=chains, closed=closed, B=B, hubs=hubs, stop=stop, dt=dt, bean=bean, claimed=claimed); return
        def lay_own(n_, tgs=((), ())):
            """The column of piece n_ from its own parts of the outline. tgs: for both ends what it stops under"""
            p = pieces[n_]; k = p['chain']; a, b = p['ab']; f = mids[k]['f']; ends = []
            for e in (0, 1):
                kd = p['kinds'][e]
                if tgs[e]:
                    ok = np.flatnonzero(f[a:b + 1] != ZONE); own_ = (a + int(ok[-1] if e else ok[0])) if len(ok) else (a + b) // 2; at_ = [LN.upto(k, a, b, e, r_, own_) for _, r_ in tgs[e]]; j = int(np.argmin(at_) if e else np.argmax(at_)); ends.append(dict(under=[tgs[e][j][1]] + [r_ for i, (_, r_) in enumerate(tgs[e]) if i != j]))
                    if e: b = at_[j]
                    else: a = at_[j]
                else: ends.append('free' if kd in ('tip', 'main') else dict(over=0.0) if kd == 'gnd' else 'keep')
            return LN.column(k, a, b, ends, short, R('tip_draw_mm') * PPM / 2, share) if b - a >= 2 else None
    for n_, p in enumerate(pieces): p['rails'] = lay_own(n_) if OWN else lay(n_)
    under = RL.under                                                 # q lies the rulebook depth inside one of the strokes this end stops under
    for p in pieces: p['obj'] = None; p['mouth'] = any(B[i].get('mouth') for i, _ in chains[p['chain']])
    left = set(range(len(pieces))); lay_order = []
    while left:                                                      # what others stop under is cut first, so that they stop under it as it is sewn
        go = [n_ for n_ in sorted(left) if not any(m_ in left for m_ in above[n_] if m_ != n_)] or [min(left)]
        lay_order += go; left -= set(go)
    for n_ in lay_order:
        p = pieces[n_]; wait = set(); tgs = [[x for x in whom(n_, p, side) if x[1] is not None] if OWN else targets(n_, p, side) for side in (0, 1)]; res = p['rails']      # (what has no sides of its own - it is too short - is nothing to stop under)
        if OWN and (tgs[0] or tgs[1]):
            for side in (0, 1):
                if tgs[side]: n_stop += p['kinds'][side] == 'stop'; wait |= {m_ for m_, _ in tgs[side] if m_ is not None}
            res = lay_own(n_, tgs)
            if res is not None: p['rails'] = res
        elif tgs[0] or tgs[1]:
            for side in (0, 1):
                if tgs[side]: n_stop += p['kinds'][side] == 'stop'; wait |= {m_ for _, m_ in tgs[side] if m_ is not None}
            res = lay(n_, [under([c_ for c_, _ in tg]) if tg else None for tg in tgs])
            if res is not None: p['rails'] = res
        gone = res is None
        if not gone:
            PL, PR = res; C = (PL + PR) / 2
            if p['body']: j = max(1, int(round((0.4 if OWN else R('loop_overlap_mm')) * PPM / STEP))); PL, PR, C = (np.vstack([v, v[1:j + 1]]) for v in (PL, PR, C))      # a ring laps its start
        p['short'] = not gone and len(C) >= 2 and arc(C) < R('min_stroke_len_mm') * PPM and not any(i in _keep for i, _ in chains[p['chain']])
        if gone or len(C) < 2 or p['short'] or p['mouth']: p['fin'] = None; continue      # too short to be a stroke: its place goes to the strokes around it (pass 3). (The end of a line of a net is drawn with the net)
        wd = np.hypot(*(PL - PR).T) / PPM; p['fin'] = (PL, PR, C); p['wait'] = wait; p['wmed'], p['w90'], p['len'] = float(np.median(wd)), float(np.percentile(wd, 90)), arc(C) / PPM
        # too thin for a satin: by its middle width - a stroke that runs out in a tip (a wedge, a claw, a lash) by its wider part, since half of a wedge is thinner than any limit.
        # And never one of which a tenth is wider than a run line covers: the lid of an eye with its pupil on it
        p['wrun'] = max(float(np.percentile(wd, R('taper_width_pct'))) if 'tip' in p['kinds'] else p['wmed'], p['w90'] / R('like_width_ratio'))
        p['run'] = p['wrun'] < R('run_max_width_mm') and not any(p['kinds'][side] == 'tip' and tip_cut(*((v[::-1] for v in p['fin']) if side == 0 else p['fin'])) for side in (0, 1))
    # one object is sewn one way: a stroke that hangs on the ground with one end and ends free with the other (or lies on it
    # with both) is the part of that area where it runs out narrow - its tail. It is sewn with the area, as a fill, unless
    # it is a hairline (the limits are those for the narrow tips of a fill of any colour).
    tails = 0
    if gnd is not None and rims:
        on_gnd = lambda q: bool(gnd_at[int(np.clip(round(q[1]), 0, H - 1)), int(np.clip(round(q[0]), 0, W - 1))])
        solo = {k for k, v in by_chain.items() if len(v) == 1}; held = {m_ for q_ in pieces for m_ in q_.get('wait', ()) if not isinstance(m_, tuple)}
        for n_, p in enumerate(pieces):
            if p.get('fin') is None or p['run'] or p['chain'] not in solo or n_ in held: continue
            PL, PR, C = p['fin']; on = [any(on_gnd(v) for v in (C[i], PL[i], PR[i])) for i in (0, -1)]; free_ = [kd == 'tip' for kd in p['kinds']]
            if not ((on[0] and (on[1] or free_[1])) or (on[1] and free_[0])): continue
            if p['w90'] >= R('part_tip_stroke_below_mm') or p['len'] < R('part_tip_min_ratio') * p['w90']: p['fin'] = None; p['tail'] = True; tails += 1
    for p in pieces: p['pen'] = any(B[i].get('pen') == 'satin' for i, _ in chains[p['chain']])
    fin = [p for p in pieces if p.get('fin') is not None]; alike, kinds = one_way(pieces, pens_)
    if kinds:                                                        # a branch drawn like the run lines here that was taken for the end of a thicker line (the vein at the root of a wing, for the end of the wing's rim): a line of its own
        W1, L1 = (lambda i: B[i]['w'] / PPM), (lambda i: B[i]['s'][-1] / PPM); like = lambda i, k: max(W1(i), k[0]) <= R('like_width_ratio') * min(W1(i), k[0]) and max(L1(i), k[1]) <= R('like_length_ratio') * min(L1(i), k[1])
        def W0(i, e):                                                # its width where it leaves the thicker one, from where it is a line of its own on (nearer to it the two run together)
            b = B[i]; s_ = b['s']; a_, z_ = (b['runs'][0] if e == 0 else b['runs'][-1]) if b['runs'] else b['rel']; k_ = a_ if e == 0 else z_; g = np.flatnonzero(np.abs(s_[a_:z_ + 1] - s_[k_]) <= max(1.2 * b['w'], 12.0)) + a_
            return 2 * float(np.median(b['h'][g])) / PPM
        more = {i for (i, e), (j, _) in link.items() if i not in _fine and W1(j) > max(W1(i) * R('like_width_ratio'), R('run_max_width_mm')) and any(like(i, k) and W0(i, e) <= k[0] * R('like_width_ratio') for k in kinds)}      # (thin there too: what tapers from the other's width to a point is the end of it)
        if more: return decompose(mask, near, ground, all_run, debug, _pre, _keep, _round, give, rims, again, _carry, front, _fine | more)
    # a stroke that tapers to nothing is a satin to its tip. Only where the tip is a hairline of its own (see tip_cut) the
    # satin ends where the stroke is as thin as a satin may be, and a run line goes on from there: laid first, starting
    # under the end of the satin. (If nearly all of it is that thin it stays whole: one stroke is sewn one way.)
    tip_runs = []; under = int(round(R('tip_run_under_mm') * PPM / STEP))
    for n_, p in enumerate(pieces):
        if p.get('fin') is None or p['run']: continue
        for side in (0, 1):
            if p['kinds'][side] != 'tip': continue
            PL, PR, C = (v[::-1] for v in p['fin']) if side == 0 else p['fin']; k = tip_cut(PL, PR, C, tail=not p['pen'])      # the satin keeps the samples [0, k)
            if not k: continue
            tip_runs.append((n_, C[max(k - 1 - under, 0):].copy(), float(np.median(np.hypot(*(PL - PR).T)[k:])) / PPM)); p.setdefault('thin_at', []).append(0 if side == 0 else -1)
            p['fin'] = tuple(v[:k][::-1] for v in (PL, PR, C)) if side == 0 else (PL[:k], PR[:k], C[:k])
    for _, pts, _ in tip_runs: cv2.polylines(claimed, [pts.round().astype(np.int32)], False, 1, max(2, int(rw) + 2))
    for p in fin:
        PL, PR, C = p['fin']
        if p['run']: cv2.polylines(claimed, [C.round().astype(np.int32)], False, 1, max(2, int(p['wmed'] * PPM) + 2))
        else: nb = min(p['body'] or len(C), len(C)); geom.cover(covered, np.vstack([PL[:nb], PR[:nb][::-1]]))
    for bl in blobs.values(): geom.cover(covered, bl['poly'])
    # ---- pass 3: what no stroke covers goes to the stroke it borders - first to those that stop (they lie under), then to the others
    free = mask & (covered == 0) & (claimed == 0); free &= ~hangs(free); covered[:] = 0      # (what hangs on the ground uncovered is the ground's, not a stroke's)
    if debug is not None: debug['free0'] = free.copy()
    free = thick_of(free, R('hole_min_thick_mm') * PPM)             # (the push of the stitches closes what is thinner; the last fraction of a millimetre at a free end is left on purpose)
    big = thick_of(free, max(R('min_stroke_len_mm') * PPM, 2 * lo))
    if _round < 3 and big.any():                                     # the skeleton's way into a corner is no stroke; but a branch that leaves a place wide enough for a satin uncovered is one: the short middle arm of an E
        lab, k = ndi.label(big)
        more = {i for i, b in enumerate(B) if b.get('spur') and i not in _keep and lab[b['xy'][:, 1].round().astype(int).clip(0, H - 1), b['xy'][:, 0].round().astype(int).clip(0, W - 1)].any()}
        if more: return decompose(mask, near, ground, all_run, debug, _pre, _keep | more, _round + 1, give, rims, again, _carry, front, _fine)
    if _round < 3 and free.any():                                    # a link between two junctions that was left out as too short, and a hole where it was: read again, with the link as part of one of the strokes there
        lk = {seq[0][0] for p in pieces if (p.get('fin') is None and not p.get('tail') and not p['mouth']) for seq in (chains[p['chain']],) if len(seq) == 1 and all(v[0] == 'hub' for v in B[seq[0][0]]['ends']) and seq[0][0] not in _carry
              and cv2.dilate(cv2.polylines(np.zeros((H, W), np.uint8), [p['c'].round().astype(np.int32)], False, 1, 1), np.ones((5, 5), np.uint8))[free].any()}
        if lk: return decompose(mask, near, ground, all_run, debug, _pre, _keep, _round + 1, give, rims, again, _carry | lk, front, _fine)
    free &= ~big                                                     # (that is left for the second reading: a stroke of its own that goes under those around it, the diagonal between the two stems of an N)
    order = sorted(range(len(pieces)), key=lambda n_: not any(kd == 'stop' or isinstance(kd, tuple) for kd in pieces[n_]['kinds']))
    for _ in range(0 if OWN else 3):                                 # (a web between two strokes that stop side by side can be deeper than one move of a rail: once more while that still wins ink)
        left = int(free.sum())
        for n_ in order:
            p = pieces[n_]
            if p.get('fin') is None or p['run'] or not free.any(): continue
            PL, PR, C = p['fin']; x, y, w_, h_ = cv2.boundingRect(np.vstack([PL, PR]).round().astype(np.int32)); m_ = int(0.75 * float(np.hypot(*(PL - PR).T).max())) + 2
            if not free[max(y - m_, 0):y + h_ + m_, max(x - m_, 0):x + w_ + m_].any(): continue
            wd = np.hypot(*(PL - PR).T); PL, PR = grow_rails(C, PL, PR, free, 0.75 * np.maximum(wd, float(np.median(wd))), E)
            if not p['body']:                                        # and straight on where its end was cut under another stroke and ink is left beyond it
                fr = lambda q: bool(free[int(round(q[1])), int(round(q[0]))]) if (0 <= q[0] < W - 0.5 and 0 <= q[1] < H - 0.5) else False
                for side in (0, 1):
                    if not (p['kinds'][side] == 'stop' or isinstance(p['kinds'][side], tuple)) or len(C) < 3: continue
                    if side == 0: PL, PR = (v[::-1] for v in free_end(PL[::-1], PR[::-1], C[::-1], fr))
                    else: PL, PR = free_end(PL, PR, C, fr)
                    C = (PL + PR) / 2
            p['fin'] = (PL, PR, C); nb = min(p['body'] or len(C), len(C)); geom.cover(covered, np.vstack([PL[:nb], PR[:nb][::-1]])); free &= covered == 0; covered[:] = 0
        if left - int(free.sum()) < 0.1 * PPM ** 2: break
    for n_, p in enumerate(pieces):
        if p.get('fin') is None: continue
        PL, PR, C = p['fin']; width = float(np.median(np.hypot(*(PL - PR).T))) / PPM; length = arc(C) / PPM; wait = p['wait']
        if p['run']:                                                 # too thin for satin: a run line along its middle
            run_edges.append((C[::3] if len(C) > 6 else C, p['kinds'][0] == 'tip', p['kinds'][1] == 'tip', p['wrun'], False)); continue
        if not OWN: PL, PR = untangle(C, PL.copy(), PR.copy())
        n = len(C); idx = SW.thin(PL, PR, 0.8 * PPM, 0.035 * PPM) if OWN else nodes_of(PL, PR)
        nb = min(p['body'] or n, n); poly = np.vstack([PL[:nb], PR[:nb][::-1]]).round().astype(np.int32)
        o = dict(kind='satin', c=C[idx], L=no_stall(C[idx], PL[idx]), R=no_stall(C[idx], PR[idx]), width=width, length=length, chain=p['chain'], poly=poly, ends=list(p['kinds']), piece=n_); sq = chains[p['chain']]
        thin_ = [np.asarray(C[k_], float) for k_, (i_, e_), kd in ((0, sq[0], p['kinds'][0]), (-1, (sq[-1][0], 1 - sq[-1][1]), p['kinds'][1])) if kd == 'gnd' and B[i_].get('swell') and B[i_]['ends'][e_][0] == 'gnd']
        thin_ += [np.asarray(C[k_], float) for k_ in p.get('thin_at', ())]
        if thin_: o['thins'] = thin_                                 # (there it goes over into a run line, and is sewn down to that)
        if near is not None:
            b0 = [B[i] for i, _ in chains[p['chain']]]; o['outline'] = sum(b['s'][-1] for b in b0 if b['outline']) >= 0.5 * sum(b['s'][-1] for b in b0)
            lab = [b['sides'] for b in b0 if b['outline'] == o['outline']]; o['sides'] = max(set(lab), key=lab.count) if lab else (0, 0)
        p['obj'] = len(objs); objs.append(o); waits[len(objs) - 1] = wait; covered += geom.cover(np.zeros((H, W), np.uint8), poly)
    for h, bl in blobs.items():
        C, PL, PR = bl['col']; width = float(np.median(np.hypot(*(PL - PR).T))) / PPM; bl['obj'] = None
        if width < R('run_max_width_mm') or len(C) < 3: continue
        idx = sorted(set(list(range(0, len(C), 3)) + [len(C) - 1]))
        PL, PR = (C + (P_ - C) * np.maximum(1, lo / np.maximum(np.hypot(*(P_ - C).T), 1e-6))[:, None] for P_ in (PL, PR))
        bl['obj'] = len(objs); objs.append(dict(kind='satin', c=C[idx], L=PL[idx], R=PR[idx], width=width, length=arc(C) / PPM, chain=-1 - h, poly=bl['poly'], ends=['dot', 'dot'], dot=True, piece=None))
        if near is not None: v = near[bl['shape']]; v = v[v > 0]; objs[-1]['outline'] = False; objs[-1]['sides'] = (int(np.bincount(v).argmax()),) * 2 if len(v) else (0, 0)
        covered += geom.cover(np.zeros((H, W), np.uint8), bl['poly'])
    # ---- a short piece that lies almost wholly under other columns is not sewn
    drop = set()
    for k, o in enumerate(objs):
        if o.get('dot') or o['length'] >= 2 * o['width']: continue
        x, y, w_, h_ = cv2.boundingRect(o['poly']); one = geom.cover(np.zeros((h_ + 1, w_ + 1), np.uint8), o['poly'] - np.array([x, y])); cv_ = covered[y:y + h_ + 1, x:x + w_ + 1]; one = one[:cv_.shape[0], :cv_.shape[1]].astype(bool)
        if one.any() and float((cv_[one] >= 2).mean()) >= 0.85: drop.add(k); cv_[one] -= 1
    for o in objs: o['deps'] = set()
    for k, wait in waits.items():                                    # a stroke that stops is sewn before what it stops under
        for m_ in wait:
            t_ = blobs.get(m_[1], {}).get('obj') if isinstance(m_, tuple) else pieces[m_].get('obj')
            if t_ is not None and t_ != k: objs[t_]['deps'].add(k)
    if drop:
        new = {}; kept = []
        for k, o in enumerate(objs):
            if k not in drop: new[k] = len(kept); kept.append(o)
        for o in kept: o['deps'] = {new[d] for d in o['deps'] if d in new}
        objs = kept
    end_obj = {}                                                     # a stroke that goes on under another one: its two parts name each other ('mates')
    for p in pieces:
        k = p.get('obj'); k = new.get(k) if (drop and k is not None) else k
        if k is None: continue
        seq = chains[p['chain']]
        for side in (0, 1):
            if p['kinds'][side] == 'stop': end_obj[(seq[0][0], seq[0][1]) if side == 0 else (seq[-1][0], 1 - seq[-1][1])] = k
    for be, k in end_obj.items():
        m = end_obj.get((stop.get(be) or {}).get('mate'))
        if m is not None and m != k: objs[k].setdefault('mates', set()).add(m)
    whole = lambda o: o['length'] + sum(objs[m]['length'] for m in o.get('mates', ()))
    nets = make_nets([e[:4] for e in run_edges if e[4]], True) + make_nets([e[:4] for e in run_edges if not e[4]], False) + rings
    weigh(nets, pens_)
    for o in nets: o['deps'] = set()
    for j, nt in enumerate(nets):                                    # a run line ends in the middle of the satin it comes to: that one is sewn after it
        for q in nt['nodes']:
            for o in objs:
                if cv2.pointPolygonTest(np.asarray(o['poly'], np.float32).reshape(-1, 1, 2), (float(q[0]), float(q[1])), False) >= 0: o['deps'].add(len(objs) + j)
    for n_, pts, w_ in tip_runs:                                     # the run line to a tip is sewn before its satin
        k = pieces[n_].get('obj'); k = new.get(k) if (drop and k is not None) else k
        nets.append(dict(kind='net', nodes=np.array([pts[0], pts[-1]]), edges=[(0, 1, np.vstack([pts[:-1:2], pts[-1:]]) if len(pts) > 4 else pts)], wide=[w_], thin=False, root=None, last=None, deps=set(), tip=True, under=(0,)))      # (its beginning lies under the satin)
        if k is not None: objs[k]['deps'].add(len(objs) + len(nets) - 1)
    unc = mask & (covered == 0) & (claimed == 0); to_gnd = hangs(unc)
    r_ = max(1, int(round(0.6 * PPM / 2))); rest = cv2.morphologyEx((unc & ~to_gnd).astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r_ + 1, 2 * r_ + 1))).astype(bool)
    info = dict(satins=len(objs), run_drawings=len(nets), run_lines=sum(len(o['edges']) for o in nets), junctions_through=len(link) // 2, stopped_ends=int(n_stop),
                corners_met=sum(1 for p in pieces for kd in p['kinds'] if isinstance(kd, tuple)), rings=sum(1 for p in pieces if p['body']), run_clusters=len(bean), small_text_clusters=small,
                hubs=len(hubs), dots=sum(1 for b in blobs.values() if b.get('obj') is not None), hubs_without_through=sum(1 for h in hubs if len(h.get('through', ())) == 1 and len(h.get('ends', ())) > 1),
                stubs=sum(1 for o in objs if whole(o) < 2 * o['width'] and not o.get('dot')), dropped_under_others=len(drop), thin_sewn_alike=alike, tips_run=len(tip_runs), uncovered_mm2=round(float(rest.sum()) / PPM ** 2, 2))
    info.update(asks=[h['asks'] for h in hubs if h.get('asks')], spurs_kept=len(_keep), rounds=_round, rim_of_ground_mm2=round(float((rim | to_gnd).sum()) / PPM ** 2, 2), tails_of_ground=tails)
    if _round < 3:                                                   # a spur is what the strokes around it cover. One that left ink uncovered was a stroke: the shape is read again with it
        lab, k = ndi.label(rest)
        if k:
            big = np.concatenate([[False], np.bincount(lab.ravel(), minlength=k + 1)[1:] >= R('pocket_min_mm2') * PPM ** 2])
            def hit(pts): q = np.asarray(pts).reshape(-1, 2).round().astype(int); return bool(len(q)) and bool(big[lab[q[:, 1].clip(0, H - 1), q[:, 0].clip(0, W - 1)]].any())
            def beyond(b):                                           # from the tips of its skeleton on to the edge of the shape
                out = [np.zeros((0, 2))]
                for e in (0, 1):
                    if b['ends'][e][0] == 'tip' and len(b['xy']) > 3: a_ = 0 if e == 0 else len(b['xy']) - 1; out.append(run_out(b['xy'][a_], unit(b['xy'][a_] - b['xy'][min(3, len(b['xy']) - 1) if e == 0 else max(len(b['xy']) - 4, 0)]), inside, 4 * b['h'][a_] + 20))
                return np.vstack(out)
            more = {i for i, b in enumerate(B) if b.get('spur') and i not in _keep and (hit(b['xy']) or hit(beyond(b)))}
            more |= {i for p in pieces if p.get('short') and not p['mouth'] and hit(p['c']) for i, _ in chains[p['chain']]} - _keep
            if more: return decompose(mask, near, ground, all_run, debug, _pre, _keep | more, _round + 1, give, rims, again, _carry, front, _fine)
    if give is not None: give['ground'] = rim | to_gnd
    drawn = np.zeros((H, W), np.uint8)
    for nt in nets:
        for _, _, pts in nt['edges']: cv2.polylines(drawn, [np.asarray(pts).round().astype(np.int32)], False, 1, int(R('thin_satin_below_mm') * PPM) + 2)
    if debug is not None: debug.update(B=B, hubs=hubs, tips=tips, link=link, stop=stop, chains=chains, pieces=pieces, blobs=blobs, mask=mask, gnd=gnd, rim=rim, to_gnd=to_gnd, LN=LN if OWN else None)
    out = objs + nets; as_run = (claimed > 0) & mask & (drawn > 0)
    if again and rest.any():
        lab, k = ndi.label(rest); left = np.concatenate([[False], np.bincount(lab.ravel(), minlength=k + 1)[1:] >= R('hole_min_mm2') * PPM ** 2])[lab]
        if left.any():
            o2, rest2, cov2, _, run2 = decompose(left, near, (mask & ~left) if gnd is None else ((mask & ~left) | gnd), all_run, rims=False, again=False, front=front)
            if o2:
                n2 = len(o2); under = np.zeros((H, W), np.int32)
                for o in o2: o['second'] = True                     # (its chain numbers are those of the second reading)
                for i, o in enumerate(o2):
                    if o['kind'] == 'satin': geom.cover(under, o['poly'], i + 1)
                    else: [cv2.polylines(under, [np.asarray(p).round().astype(np.int32)], False, i + 1, 3) for _, _, p in o['edges']]
                for o in out:
                    o['deps'] = {d + n2 for d in o['deps']}
                    if 'mates' in o: o['mates'] = {m + n2 for m in o['mates']}
                    if o['kind'] != 'satin': continue
                    x, y, w_, h_ = cv2.boundingRect(np.asarray(o['poly'], np.int32)); x0, y0 = max(x - 2, 0), max(y - 2, 0); sub = under[y0:y + h_ + 2, x0:x + w_ + 2]
                    if not sub.any(): continue
                    pm = geom.cover(np.zeros(sub.shape, np.uint8), np.asarray(o['poly'], np.int32) - (x0, y0)); pm = cv2.dilate(pm, np.ones((5, 5), np.uint8))
                    o['deps'] |= {int(v) - 1 for v in np.unique(sub[pm > 0]) if v > 0}      # what lies on a stroke of the second reading is sewn after it
                out = o2 + out; rest = (rest & ~left) | rest2; covered = covered + cov2; as_run = as_run | run2
                info.update(read_again=n2, satins=info['satins'] + sum(o['kind'] == 'satin' for o in o2), run_drawings=info['run_drawings'] + sum(o['kind'] == 'net' for o in o2), uncovered_mm2=round(float(rest.sum()) / PPM ** 2, 2))
    return out, rest, covered, info, as_run
