"""A drawing without its lines: every feather, petal and scale a piece of its own, sewn the way it grows and parted from the next without a drawn line.

A line is drawn because paper is flat. Where the threads of two neighbours lie in two directions, or a furrow runs between them, the eye parts them without it. How the trade does that (reports: 결로 표현하는 자수 규칙집):
one feather, one petal = one piece with a direction of its own; direction alone is hardly ever enough (1 of 105): a gap, a second shade or a piece lying higher goes with it. Whether a picture, or a thing in it, is sewn so
is a judgement (plan: picture "version": "grain", or "lines": "part" | "grain" | "keep" of an object); where nobody says so the lines are sewn as they are drawn.
  divide(...)    all of the following, for the places a plan speaks about
  areas_of(...)  what of the line colour is an area
  cells(...)     the pieces the lines go round; a line that ends a little before the next one is run on to it
  veins(...)     lines that part nothing but show how a thing grows (the side veins of a leaf): the pieces between them are one, and are sewn along them
  flow(...)      the way every piece grows, from its foot to its tip
  parted(...)    the pieces with the lines taken away: each up to the middle of the line round it; between two of one thread that lie nearly the same way a gap is left
  sew(...)       the columns of a piece: the stitches slant from the shaft like the barbs of a feather; a broad one is two halves"""
import numpy as np, cv2
from scipy import ndimage as ndi
from skimage.morphology import skeletonize
from scipy.spatial import cKDTree
import geom, strokes as ST, inkparts as IP
from punch import R
PPM = 10
_K3 = np.ones((3, 3), np.uint8); _K4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], np.uint8)
edt = ndi.distance_transform_edt
WHY = []                                                            # why a line is a vein or not, for looking at

def _unit(v): return np.asarray(v, float) / max(float(np.hypot(*v)), 1e-9)
def _len(p): return float(np.hypot(*np.diff(p, axis=0).T).sum()) if len(p) > 1 else 0.0

# ------------------------------------------------------------------ the pieces
def areas_of(q):
    """The areas of the line colour, tips and dots included; what is left of it is lines"""
    core = IP._opened(q, R('thin_satin_below_mm')); core = (cv2.dilate(core.astype(np.uint8), geom.ell(0.6)) > 0) & q; lab, k = ndi.label(q & ~core, _K3)
    if not k: return core
    ln = np.bincount(lab[skeletonize(q & ~core)], minlength=k + 1); by = np.zeros(k + 1, bool); by[np.unique(lab[(cv2.dilate(core.astype(np.uint8), _K3) > 0)])] = True; sz = np.bincount(lab.ravel(), minlength=k + 1)
    dot = ~by & (sz >= R('blob_min_mm2') * PPM ** 2) & (ln ** 2 <= 2 * sz); ok = (by & (ln < R('dark_line_min_mm') * PPM)) | dot; ok[0] = False; return core | ok[lab]

def merged(reg, mine, line, cloth):
    """Places of the line colour that are no areas but lines that run together. Where two veins meet at a sharp angle they are, side by side, as broad as both of them for a while: no broader than that (`grain_meet_ratio`), short, and at least
    three lines leave it. And the lines on both sides of a tip that run into one: no broader than two lines beside each other, short, with cloth all round them but where the lines come in from one side.
    mine: the numbers of the areas in the line colour. -> those that are such a place"""
    sk = skeletonize(line); w0 = 2 * float(np.median(edt(line)[sk])) if sk.any() else 0.0; out = []; box = ndi.find_objects(reg); H, W = reg.shape; far = int(1.6 * PPM)
    for i in mine:
        sl = box[i - 1] if 0 < i <= len(box) else None
        if sl is None or max(v.stop - v.start for v in sl) > R('grain_tip_mm') * PPM * 1.5: continue
        b = tuple(slice(max(v.start - far - 4, 0), min(v.stop + far + 4, n)) for v, n in zip(sl, (H, W))); q = reg[b] == i; ln = line[b]; d = edt(np.pad(q | ln, 1))[1:-1, 1:-1]; broad_ = 2 * float(d[q].max()); dq = edt(~q); rim = (dq > 0) & (dq < 1.5); on = rim & ln
        if not on.any(): continue
        lab, k = ndi.label(ln & (dq <= far), _K3); at = sk[b] & (dq > 0.6 * PPM) & (lab > 0); arms = sorted((2 * float(np.median(d[at & (lab == j)])) for j in np.unique(lab[on]) if (at & (lab == j)).any()), reverse=True)      # (the lines that leave it, how broad each of them is a little farther on)
        if len(arms) >= 3 and broad_ <= R('grain_meet_ratio') * (arms[0] + arms[1]): out.append(int(i)); continue
        free = rim & cloth[b]
        if 2 * float(edt(np.pad(q, 1)).max()) > 2.3 * w0 or free.sum() < 0.4 * rim.sum(): continue
        ys, xs = np.nonzero(q); m = np.array([xs.mean(), ys.mean()]); ys, xs = np.nonzero(on); v = np.stack([xs, ys], 1) - m; v = v / np.maximum(np.hypot(*v.T), 1e-6)[:, None]; u = _unit(v.mean(0))
        if float((v @ u).min()) > 0.0: out.append(int(i))           # (all lines come in within a half circle: an eye on the contour has them on both sides)
    return out

def _way(p, mm=1.5):
    """The direction a branch leaves its first point in (unit vector)"""
    k = min(len(p) - 1, int(mm * PPM)); return _unit(p[k] - p[0])

def _run_on(p, d, most, rad, reg):
    """From the free end p of a line on in about its direction d to the next edge. -> (cost, length, first pixel, last pixel, the area it crosses) or None"""
    H, W = reg.shape; best = None
    for a in range(-60, 61, 10):
        c, s = np.cos(np.radians(a)), np.sin(np.radians(a)); u = np.array([d[0] * c - d[1] * s, d[0] * s + d[1] * c]); t = np.arange(0, most + 8, 0.5); q = (p + t[:, None] * u).round().astype(int); ok = (q[:, 0] >= 0) & (q[:, 0] < W) & (q[:, 1] >= 0) & (q[:, 1] < H); q, t = q[ok], t[ok]
        v = reg[q[:, 1], q[:, 0]]; i = np.flatnonzero(v > 0)
        if not len(i) or t[i[0]] > 4 + 1.5 * rad: continue           # (the line itself lies between its middle and its tip)
        own = np.flatnonzero((v == 0) & (t <= rad + 1.5)); i = i[i > (own[-1] if len(own) else -1)]      # (a ray that grazes its own round tip has not left it yet)
        if not len(i): continue
        i0 = i[0]; j = np.flatnonzero(v[i0:] != v[i0])
        if not len(j): continue
        L = float(t[i0 + j[0]] - t[i0]); cost = L * (1 + 0.8 * (a / 60) ** 2)
        if L <= most and (best is None or cost < best[0]): best = (cost, L, tuple(int(x) for x in q[i0]), tuple(int(x) for x in q[i0 + j[0] - 1]), int(v[i0]))
    return best

def cells(reg, line, last=None):
    """reg: number of the area every pixel belongs to (0: a line, or cloth); line: the drawn lines; last: the last number given so far (the area that had it may be gone), new ones follow it.
    -> (the same with the areas cut where a line ends shortly before the next edge, the cuts [(first pixel, last pixel)], number of free ends)"""
    reg = reg.copy(); H, W = reg.shape; sk = skeletonize(line); xy, _, br = ST.trace(sk); thick = edt(line); cuts = []; ends = 0; deg = {}
    for b in br:
        for e in ('a', 'b'): deg[b[e]] = deg.get(b[e], 0) + 1
    for b in br:
        p = xy[b['pix']].astype(float); ln = _len(p)
        if ln < 1.5 * PPM: continue
        for e, q in (('a', p), ('b', p[::-1])):
            if deg[b[e]] != 1: continue
            ends += 1; most = min(max(min(R('grain_close_mm'), 0.6 * ln / PPM), R('grain_close_share') * ln / PPM), R('grain_close_most_mm')) * PPM; c = _run_on(q[0], -_way(q), most, float(thick[int(q[0][1]), int(q[0][0])]), reg)
            if c: cuts.append(c)
    n = int(reg.max()) if last is None else last; base = reg.copy(); cuts.sort(); keep = list(range(len(cuts)))
    for _ in range(12):                                             # all of them together (a line may be free at both ends); then what parts nothing, or not two pieces of some size, is taken back
        if not keep: break
        cut = np.zeros((H, W), np.uint8)
        for i in keep: cv2.line(cut, cuts[i][2], cuts[i][3], 1, 2)
        now = np.where(cut > 0, 0, base); lab = np.zeros((H, W), np.int32); m = 0; box = ndi.find_objects(base)
        for r in sorted({cuts[i][4] for i in keep}): sl = box[r - 1]; l_, k = ndi.label(now[sl] == r, _K4); lab[sl][l_ > 0] = l_[l_ > 0] + m; m += k
        if not m: break
        sz = np.bincount(lab.ravel(), minlength=m + 1); wd = np.zeros(m + 1); bad = []
        for j, sl in enumerate(ndi.find_objects(lab), 1): wd[j] = 2 * float(edt(np.pad(lab[sl] == j, 1)).max())
        for i in keep:
            _c, L, a, b_, r = cuts[i]; y0, y1, x0, x1 = max(min(a[1], b_[1]) - 9, 0), max(a[1], b_[1]) + 10, max(min(a[0], b_[0]) - 9, 0), max(a[0], b_[0]) + 10
            z = np.zeros((min(y1, H) - y0, min(x1, W) - x0), np.uint8); cv2.line(z, (a[0] - x0, a[1] - y0), (b_[0] - x0, b_[1] - y0), 1, 15); v = lab[y0:y1, x0:x1][z > 0]; c = np.bincount(v[v > 0], minlength=m + 1); o = np.argsort(c)[::-1][:2]
            if c[o[1]] < 0.2 * c[o[0]] or sz[o].min() < R('grain_cell_min_mm2') * PPM ** 2 or wd[o].min() < 1.2 * PPM or L > 0.8 * wd[o].min(): bad.append((L, i))
        if not bad: break
        gone = {i for _, i in sorted(bad)[-max(1, len(bad) // 2):]}; keep = [i for i in keep if i not in gone]      # (the longest first: without it the others may do)
    for i in keep: cv2.line(reg, cuts[i][2], cuts[i][3], 0, 2)
    box = ndi.find_objects(base)
    for r in sorted({cuts[i][4] for i in keep}):
        sl = box[r - 1]; l_, k = ndi.label((reg[sl] == r), _K4)
        for j in range(2, k + 1): n += 1; reg[sl][l_ == j] = n
    return reg, [(cuts[i][2], cuts[i][3]) for i in keep], ends

# ------------------------------------------------------------------ one piece with several tips
def notches(q):
    """Where the edge of a piece turns sharply inwards between two points that stick out: two tips, two toes. (Between the bumps of a cloud it turns as sharply, but a bump is round.)
    -> [(point (x, y), the two ways its edge goes on into the piece there, how sharply it turns)], the sharpest first"""
    cs, _ = cv2.findContours(np.pad(q, 1).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); c = max(cs, key=len)[:, 0].astype(float) - 1; n = len(c)
    if n < 60: return []
    s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(np.vstack([c, c[:1]]), axis=0).T))]); m = int(s[-1] / 2); t = np.linspace(0, s[-1], m, endpoint=False); c = np.stack([np.interp(t, s, np.append(c[:, k], c[0, k])) for k in (0, 1)], 1); c = ndi.gaussian_filter1d(c, 1.2, axis=0, mode='wrap')
    k = int(R('grain_notch_reach_mm') * PPM / 2); x, y = c.T; way = np.sign((x * np.roll(y, -1) - np.roll(x, -1) * y).sum()); out = []
    def turns(k):
        a, b = c - np.roll(c, k, 0), np.roll(c, -k, 0) - c; a, b = a / np.maximum(np.hypot(*a.T), 1e-6)[:, None], b / np.maximum(np.hypot(*b.T), 1e-6)[:, None]; return a, b, np.degrees(np.arctan2(a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0], (a * b).sum(1))) * way
    a, b, turn = turns(k); sharp = (turn >= R('grain_point_deg')) | (turns(2 * k)[2] >= R('grain_point_deg')); bay = turn <= -R('grain_notch_deg')      # (twice as far too: the end of a feather that its neighbour cuts off is blunt)
    def point(i, s):                                                # along the edge from the notch i on: does a point come before the next notch, and how far does it stick out?
        for j in range(k, len(c) // 2):
            e = (i + s * j) % len(c)
            if bay[e] and j > 2 * k: return False
            if sharp[e] and np.hypot(*(c[e] - c[i])) >= R('grain_point_out_mm') * PPM: return True
        return False
    for i in np.argsort(turn):
        if not bay[i]: break
        if all(np.hypot(*(c[i] - v[0])) > 1.5 * k * 2 for v in out) and point(i, 1) and point(i, -1): out.append((c[i], a[i], -b[i], -float(turn[i])))
    return out

def _inwards(q, p, d, edge, along):
    """From the notch p into the piece q in about the direction d, then on between its two sides, as they run, to the other edge. edge, along: the points of its edge and the way it runs there. -> points or None"""
    H, W = q.shape; p = np.asarray(p, float); d = _unit(d); out = [p]; r = np.arange(2, R('grain_most_mm') * 2 * PPM, 1.0); x = p + d * 3; ins = lambda v: 0 <= int(round(v[0])) < W and 0 <= int(round(v[1])) < H and q[int(round(v[1])), int(round(v[0]))]
    for _ in range(6):
        if ins(x): break
        x = x + d
    if not ins(x): return None
    for _ in range(400):
        out.append(x.copy()); g = np.zeros(2)
        for s in (1, -1):
            u = np.array([-d[1], d[0]]) * s; z = (x + r[:, None] * u).round().astype(int); ok = (z[:, 0] >= 0) & (z[:, 0] < W) & (z[:, 1] >= 0) & (z[:, 1] < H); o = np.flatnonzero(~ok | ~q[np.clip(z[:, 1], 0, H - 1), np.clip(z[:, 0], 0, W - 1)])
            if not len(o): continue
            D = r[o[0]]; j = int(np.argmin(((edge - (x + D * u)) ** 2).sum(1))); w = along[j]; w = w if float(w @ d) >= 0 else -w; g += w / max(D, 4)
        if np.hypot(*g) > 1e-6: d = _unit(0.75 * d + 0.25 * _unit(g))
        x = x + 3 * d
        if not ins(x): out.append(x.copy()); return np.array(out)
    return None

def tips(q, fits, most=24):
    """The piece q divided at the notches between its tips, each part running on to the foot it has in common with the others, if every part can then be sewn as one column (fits(part) -> bool). A feather with two tips is two feathers of
    which one covers the foot of the other; the toes of a claw are parted from the leg in the same way. What has round bays instead (a cloud, a body) stays whole. -> (mask of the cuts, number of parts) or None"""
    todo = [most]
    def go(m, deep):
        """-> [cuts] or None"""
        if todo[0] <= 0: return None
        todo[0] -= 1
        if fits(m): return []
        if deep == 0: return None
        cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); c = max(cs, key=len)[:, 0].astype(float); k = 8; al = np.roll(c, -k, 0) - np.roll(c, k, 0); al = al / np.maximum(np.hypot(*al.T), 1e-6)[:, None]
        for p, a, b, _ in notches(m)[:5]:
            seen = []
            for d in (a + b, a, b):
                w = _inwards(m, p, d, c, al)
                if w is None or any(len(w) == len(o) and np.abs(w - o).max() < 4 for o in seen): continue
                seen.append(w); z = np.zeros(m.shape, np.uint8); cv2.polylines(z, [w.round().astype(np.int32)], False, 1, 2); lab, n = ndi.label(m & (z == 0), _K4); sz = np.bincount(lab.ravel(), minlength=n + 1); sz[0] = 0; big = np.flatnonzero(sz >= R('blob_min_mm2') * PPM ** 2)
                if len(big) != 2: continue
                parts = [lab == i for i in sorted(big, key=lambda i: sz[i])]
                if any(shape_of(v)[3] < 1.2 * shape_of(v)[4] for v in parts): continue
                got = []
                for v in parts:
                    r = go(v, deep - 1)
                    if r is None and v.sum() < R('grain_cell_min_mm2') * PPM ** 2: r = []      # (a barb at the edge of a feather, thinner than a satin: the feather goes without it)
                    if r is None: break
                    got += r
                else: return got + [w]
        return None
    cuts = go(q, 4)
    if not cuts: return None
    z = np.zeros(q.shape, np.uint8); [cv2.polylines(z, [w.round().astype(np.int32)], False, 1, 2) for w in cuts]; return z > 0, len(cuts) + 1

# ------------------------------------------------------------------ lines that part nothing
class Net:
    """The lines between the pieces as a graph: branches with the piece on either side, and which two of them go on as one line where several meet"""
    def __init__(self, reg, col, line, cuts):
        self.H, self.W = reg.shape; self.reg, self.col = reg, col; net = line.astype(np.uint8).copy()
        for a, b in cuts: cv2.line(net, a, b, 1, 2)
        self.net = net > 0; xy, _, self.br = ST.trace(skeletonize(self.net)) if net.any() else (None, None, []); self.thick = edt(self.net); self.P = [xy[b['pix']].astype(float) for b in self.br]; self.ln = [_len(p) for p in self.P]
        self.sd = [self.beside(p) if len(p) > 6 else [0, 0] for p in self.P]; self.same = [a > 0 and b > 0 and col[a] == col[b] for a, b in self.sd]; self.at = {}
        for i, b in enumerate(self.br): self.at.setdefault(b['a'], []).append((i, 0)); self.at.setdefault(b['b'], []).append((i, 1))
        turn = np.cos(np.radians(180 - R('grain_vein_host_turn_deg'))); self.through = {}
        for n, v in self.at.items():
            if n < 0 or len(v) < 2: continue
            d = [self.leaves(i, e) for i, e in v]; best = min((float(d[x] @ d[y]), x, y) for x in range(len(v)) for y in range(x))
            if best[0] < turn: self.through[n] = (v[best[1]], v[best[2]])
        self.join = list(range(len(col))); self.ways = {}; self.done = set(); self.vein = np.zeros((self.H, self.W), np.uint8)
    def beside(self, p):
        i = np.linspace(0.2, 0.8, 9) * (len(p) - 1); k = max(3, min(8, len(p) // 4)); out = []; c = p[i.round().astype(int)]; t = p[np.minimum(i + k, len(p) - 1).round().astype(int)] - p[np.maximum(i - k, 0).round().astype(int)]; t = t / np.maximum(np.hypot(*t.T), 1e-6)[:, None]; r = self.thick[c[:, 1].astype(int), c[:, 0].astype(int)]
        for s in (1, -1):
            q = (c + s * (r + 2.5)[:, None] * np.stack([-t[:, 1], t[:, 0]], 1)).round().astype(int); q[:, 0] = np.clip(q[:, 0], 0, self.W - 1); q[:, 1] = np.clip(q[:, 1], 0, self.H - 1); out.append(int(np.bincount(self.reg[q[:, 1], q[:, 0]]).argmax()))
        return out
    def leaves(self, i, e): return _way(self.P[i] if e == 0 else self.P[i][::-1])
    def root(self, i):
        while self.join[i] != i: self.join[i] = self.join[self.join[i]]; i = self.join[i]
        return i
    def chains(self, idx):
        """The branches idx that go on as one line -> {branch: number of its line}"""
        up = {i: i for i in idx}
        def top(i):
            while up[i] != i: i = up[i]
            return i
        for (i, _), (j, _) in self.through.values():
            if i in up and j in up: up[top(i)] = top(j)
        return {i: top(i) for i in idx}
    def take(self, i):
        """Branch i is a vein: the pieces on its two sides are one, and it says which way that grows"""
        self.done.add(i); r1, r2 = self.root(self.sd[i][0]), self.root(self.sd[i][1]); q = _unit(self.P[i][-1] - self.P[i][0]); cv2.polylines(self.vein, [self.P[i].round().astype(np.int32)], False, 1, 3); self.ways.setdefault(r1, []); self.ways.setdefault(r2, []); self.ways[r1].append((q, self.ln[i]))
        if r1 != r2: self.join[r2] = r1; self.ways[r1] += self.ways.pop(r2)
    def joined(self):
        """-> (the pieces with those between veins joined, {piece: direction of its veins}, mask of the veins)"""
        if not self.vein.any(): return self.reg, {}, np.zeros((self.H, self.W), bool)
        reg = np.array([self.root(i) for i in range(len(self.col))])[self.reg]; w = {}
        for i, v in self.ways.items():
            if self.root(i) != i or not v: continue
            m = (np.array([[q[0] ** 2 - q[1] ** 2, 2 * q[0] * q[1]] for q, _ in v]) * np.array([l for _, l in v])[:, None]).sum(0); t = 0.5 * np.arctan2(m[1], m[0]); w[i] = np.array([np.cos(t), np.sin(t)])
        vm = (cv2.dilate(self.vein, geom.ell(1.2)) > 0) & self.net; ix = edt(reg == 0, return_distances=False, return_indices=True); near = reg[ix[0], ix[1]]; mine = np.isin(near, list(w)); reg = np.where(vm & mine & (reg == 0), near, reg); return reg, w, vm & mine

def veins(G, which):
    """Side veins, found where nobody has spoken about the lines (which: the pieces that may be meant). Such a line leaves a long line inside the thing (its midrib) and ends at the smooth edge of the thing, or shortly before it; at least
    `grain_veins_least` of them leave the same line on the same side. (The line between two feathers ends in the notch between their tips.)"""
    P, ln, sd, br, at, through = G.P, G.ln, G.sd, G.br, G.at, G.through; body = np.where(G.reg > 0, G.col[G.reg], -1); full = {}; WHY.clear()
    def notch(c, p):                                                # share of a disc round p that the thing fills: about half on a smooth edge, more in a notch
        if c not in full: full[c] = cv2.morphologyEx((body == c).astype(np.uint8), cv2.MORPH_CLOSE, geom.ell(2.0))
        r = int(R('grain_notch_mm') * PPM); y, x = int(p[1]), int(p[0]); y0, x0 = max(y - r, 0), max(x - r, 0); g = full[c][y0:y + r + 1, x0:x + r + 1]; yy, xx = np.mgrid[y0:y0 + g.shape[0], x0:x0 + g.shape[1]]; m = (yy - y) ** 2 + (xx - x) ** 2 <= r * r; return float(g[m].mean())
    def inner(h, e):                                                # does a line, from its end e on, run inside the thing? (its first 2.5 mm; a bit between two veins that leave it almost at one place is too short to tell)
        L = I = 0.0; seen = set()
        while h not in seen and L < 2.5 * PPM:
            seen.add(h); L += ln[h]; I += ln[h] * G.same[h]; v = through.get(br[h]['b'] if e == 0 else br[h]['a'], ())
            if (h, 1 - e) not in v: break
            h, e = v[0] if v[1] == (h, 1 - e) else v[1]
        return I >= 0.5 * L and I >= PPM
    top = G.chains(range(len(br))); hosts = {}; may = lambda i: G.same[i] and ln[i] >= R('grain_vein_min_mm') * PPM and which[sd[i][0]] and which[sd[i][1]]
    for i, b in enumerate(br):
        if not may(i): WHY.append((P[i], 'short' if G.same[i] else 'sides')); continue
        for e, n, m in ((0, b['a'], b['b']), (1, b['b'], b['a'])):
            if n not in through or i in [x for x, _ in through[n]]: WHY.append((P[i], 'nohost')); continue
            (h1, e1), (h2, e2) = through[n]; end = P[i][-1] if e == 0 else P[i][0]
            if not (inner(h1, e1) or inner(h2, e2)): WHY.append((P[i], 'hostout')); continue
            if len(at.get(m, [])) > 1 and all(inner(x, k) for x, k in at[m] if x != i): WHY.append((P[i], 'inner')); continue      # from one inner line to another: it goes round something
            if notch(G.col[sd[i][0]], end) > R('grain_notch_share'): WHY.append((P[i], 'notch')); continue
            WHY.append((P[i], 'yes')); hosts.setdefault(top[h1], []).append((i, G.leaves(i, e), G.leaves(h1, e1), P[i][0] if e == 0 else P[i][-1])); break
    for h, v in hosts.items():                                      # the two sides of the host: every vein leaves it to one of them; the host is walked in one direction
        c = np.array([x[3] for x in v]); a = np.linalg.svd(c - c.mean(0), full_matrices=False)[2][0] if len(v) > 1 else v[0][2]; side = []
        for i, w, u, p in v: t = u if float(u @ a) > 0 else -u; side.append(1 if t[0] * w[1] - t[1] * w[0] > 0 else -1)
        for s in (1, -1):
            g = [x for x, z in zip(v, side) if z == s]
            if len(g) >= R('grain_veins_least') or (len(g) >= 2 and len(v) >= 2 * R('grain_veins_least') - 1): [G.take(i) for i, _, _, _ in g]
    for _ in range(20 if G.done else 0):                            # the next lines beside them, about parallel, whose midrib lies hidden under something else
        more = False
        for i in range(len(br)):
            if not may(i) or i in G.done: continue
            r1, r2 = G.root(sd[i][0]), G.root(sd[i][1]); q = _unit(P[i][-1] - P[i][0])
            if r1 == r2: continue
            v = max((x for r in (r1, r2) for x in G.ways.get(r, [])), key=lambda x: abs(float(x[0] @ q)), default=None)
            if v is None or abs(float(v[0] @ q)) < np.cos(np.radians(30)) or max(notch(G.col[sd[i][0]], P[i][0]), notch(G.col[sd[i][0]], P[i][-1])) > R('grain_notch_share'): continue
            G.take(i); more = True; WHY.append((P[i], 'yes'))
        if not more: break

def combed(G, group):
    """The things whose lines the judge calls grain (group: number of the thing per piece, 0: none): veins, barbs, strands. Their inner lines part nothing (but the midrib of a leaf, the shaft of a feather: `midribs`)"""
    [G.take(i) for i, (a, b) in enumerate(G.sd) if G.same[i] and group[a] and group[a] == group[b]]

def necks(reg, claims, n):
    """Two things of one colour that touch (a leaf that lies over the end of a belt, both black) are one area of the picture. Where the places that somebody named in it belong to different things, it is parted at the necks between
    them: every place belongs to the thing that it hangs together with by the wider way (watershed on the distance from the edge). claims: {area: [(thing, x, y)]}; n: the last number given so far (the area that had it may be gone). -> reg with the parts cut off numbered on, [(number, area it was cut
    from or is, thing)] of every part"""
    from skimage.segmentation import watershed
    reg = reg.copy(); parts = []; box = ndi.find_objects(reg)
    for i, v in claims.items():
        ks = sorted({k for k, _, _ in v})
        if len(ks) < 2: continue
        sl = box[i - 1]; q = reg[sl] == i; d = edt(np.pad(q, 1))[1:-1, 1:-1]; mark = np.zeros(q.shape, np.int32)
        for k, x, y in v:                                           # (each place named: the widest spot within 2 mm of it)
            yy, xx = int(y) - sl[0].start, int(x) - sl[1].start; r = int(2 * PPM); b = (slice(max(yy - r, 0), max(yy + r + 1, 1)), slice(max(xx - r, 0), max(xx + r + 1, 1))); t = np.where(q[b], d[b], -1)
            if t.size and t.max() > 0: m = np.unravel_index(int(t.argmax()), t.shape); mark[m[0] + b[0].start, m[1] + b[1].start] = ks.index(k) + 1
        got = watershed(-ndi.gaussian_filter(d, 1.0), mark, mask=q); here = [j for j in range(1, len(ks) + 1) if (got == j).any()]
        for j in here:
            if j == here[0]: parts.append((i, i, ks[j - 1])); continue
            n += 1; reg[sl][got == j] = n; parts.append((n, i, ks[j - 1]))
    return reg, parts

def pinched(r2, which, n):
    """Petals of one colour that hang together by a narrow place (the line between them does not run on to the edge) are petals of their own: where an area has several broad bodies (grain_body_mm) and nothing wider than a neck (grain_neck_mm)
    joins them, it is parted at the necks. r2: the areas, changed here. which: numbers of the areas to be looked at; n: the last number given so far. -> [the area it was cut from] for every new number, in order"""
    from skimage.segmentation import watershed
    old = []; box = ndi.find_objects(r2)
    for i in which:
        if box[i - 1] is None: continue
        q = r2[box[i - 1]] == i; d = edt(np.pad(q, 1))[1:-1, 1:-1]; lab, k = ndi.label(d >= R('grain_neck_mm') * PPM / 2, _K3)
        if k < 2: continue
        far = ndi.maximum(d, lab, range(1, k + 1)); body = [j for j in range(1, k + 1) if far[j - 1] >= R('grain_body_mm') * PPM / 2]
        if len(body) < 2: continue
        mark = np.zeros(k + 1, np.int32); mark[body] = np.arange(1, len(body) + 1); got = watershed(-ndi.gaussian_filter(d, 1.0), mark[lab], mask=q)
        for j in range(2, len(body) + 1): n += 1; old.append(int(i)); r2[box[i - 1]][got == j] = n
    return old

def midrib(q, ln):
    """The line that goes through a thing from one of its ends to the other: the midrib of a leaf, the shaft of a feather. q: the thing with the lines in it, ln: those lines (crops). -> its points (px), or None if no drawn line goes that way"""
    from skimage.graph import MCP_Geometric
    k = 3; small = lambda m: cv2.resize(m.astype(np.float32), (max(m.shape[1] // k, 4), max(m.shape[0] // k, 4)), interpolation=cv2.INTER_AREA); Q = np.pad(small(q) > 0.5, 2); lab, n = ndi.label(Q, _K3)
    if n > 1: Q = lab == 1 + int(np.argmax(ndi.sum(Q, lab, range(1, n + 1))))
    if Q.sum() < 30: return None
    L = np.pad(small(ln) > 0.2, 2) & Q; d = edt(Q); go = lambda c, p: (lambda m: (m.find_costs([p])[0], m))(MCP_Geometric(np.where(Q, c, -1.0)))
    far = lambda c: np.unravel_index(int(np.where(Q & np.isfinite(c), c, -1).argmax()), Q.shape); p0 = far(go(1.0, tuple(np.unravel_index(int(d.argmax()), d.shape)))[0]); p1 = far(go(1.0, p0)[0])
    way = np.array(go(np.where(L, 1.0, 5.0 + 6.0 / np.maximum(d, 1.0)), p0)[1].traceback(p1)); on = np.flatnonzero(edt(~L)[way[:, 0], way[:, 1]] <= 1) if L.any() else np.zeros(0, int)
    if len(on) < 5: return None
    way = way[on[0]:on[-1] + 1]
    if (edt(~L)[way[:, 0], way[:, 1]] <= 1).mean() < 0.6 or len(way) < 0.4 * len(on) or np.hypot(*(way[-1] - way[0])) * k < 0.45 * np.hypot(*(np.subtract(p1, p0))) * k: return None
    p = ((way[:, ::-1] - 2) * k + (k - 1) / 2).astype(float); m = max(int(1.0 * PPM / k), 1); p = np.stack([ndi.uniform_filter1d(p[:, c], 2 * m + 1, mode='nearest') for c in (0, 1)], 1); out = [p]      # (its two ends run straight on to the edge of the thing)
    for e in (0, -1):
        t = _unit(p[e] - p[min(int(3 * PPM / k), len(p) - 1) if e == 0 else max(-1 - int(3 * PPM / k), -len(p))]); z = p[e] + t[None] * np.arange(1, 400, 2)[:, None]; z = z[(z[:, 0] >= 0) & (z[:, 1] >= 0) & (z[:, 0] < q.shape[1]) & (z[:, 1] < q.shape[0])]; i = q[z[:, 1].astype(int), z[:, 0].astype(int)]
        z = z[:int(np.argmin(i))] if len(i) and not i.all() else z; out = [z[::-1]] + out if e == 0 else out + [z]
    return np.vstack(out)

def midribs(G, r2, ways):
    """A leaf, a feather with a shaft: two halves, one on each side of its midrib, each with the way of its own veins. -> [(piece, mask of the cut (whole canvas), mask of its second half, the way of the first, the way of the second)]"""
    out = []; box = ndi.find_objects(r2)
    for i in sorted(ways):
        sl = box[i - 1] if i <= len(box) else None
        if sl is None: continue
        q = r2[sl] == i; o = np.array([sl[1].start, sl[0].start]); w = midrib(q, (G.vein[sl] > 0) & q)
        if w is None: continue
        cut = np.zeros(q.shape, np.uint8); cv2.polylines(cut, [w.round().astype(np.int32)], False, 1, 3); lab, n = ndi.label(q & (cut == 0), _K4)
        if n < 2: continue
        # which side of the line is every part of it on?
        t = cKDTree(w); ys, xs = np.nonzero(lab); pick = np.arange(0, len(ys), max(len(ys) // 20000, 1)); P_ = np.stack([xs[pick], ys[pick]], 1); j = t.query(P_)[1]; k = np.clip(j, 1, len(w) - 2); u = w[k + 1] - w[k - 1]; v = P_ - w[j]; left = u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0] > 0; l = lab[P_[:, 1], P_[:, 0]]
        side = np.array([False] + [bool(left[l == x].mean() > 0.5) if (l == x).any() else False for x in range(1, n + 1)]); two = side[lab] & (lab > 0); share = two.sum() / max((lab > 0).sum(), 1)
        if not 0.12 <= share <= 0.88: continue
        # the veins on both sides of it, by their length
        m = [0j, 0j]; near = cKDTree(w)
        for b_ in G.done:
            p = G.P[b_] - o; c = p[len(p) // 2].round().astype(int)
            if G.root(G.sd[b_][0]) != i or not (0 <= c[0] < q.shape[1] and 0 <= c[1] < q.shape[0]) or np.median(near.query(p)[0]) <= 1.0 * PPM: continue
            z = complex(*_unit(p[-1] - p[0])); m[int(two[c[1], c[0]])] += G.ln[b_] * z * z
        axis = complex(*_unit(w[-1] - w[0])); axis = axis * axis
        for a, b_ in ((0, 1), (1, 0)):
            if abs(m[a]) < R('grain_vein_min_mm') * PPM: m[a] = axis * axis * np.conj(m[b_])      # (no vein is to be seen on that side: like the other one in a mirror)
        if min(abs(m[0]), abs(m[1])) < 1e-6: continue
        m = [z / abs(z) for z in m]
        if np.degrees(np.arccos(np.clip((m[0] * np.conj(m[1])).real, -1, 1))) / 2 < R('grain_halves_apart_deg'): continue
        full = np.zeros(r2.shape, bool); full[sl] = two; line = np.zeros(r2.shape, bool); line[sl] = (cut > 0) & q; h = [np.array([np.cos(np.angle(z) / 2), np.sin(np.angle(z) / 2)]) for z in m]; out.append((i, line, full, h[0], h[1]))
    return out

# ------------------------------------------------------------------ the way they grow, and what parts them
def shape_of(q, cloth=None, off=(0, 0)):
    """Middle, long axis (unit vector, x y), how much longer than wide, length and breadth in px, and how plainly the axis runs from the foot to the tip (-1..1): what the piece q is like. The tip is the end that points out into the cloth
    (cloth: mask of the whole canvas, off: where q lies in it) - the wide end of the ray of a fin, the narrow end of a feather -; where neither does or both do, the narrow end"""
    ys, xs = np.nonzero(q); p = np.stack([xs, ys], 1).astype(float); m = p.mean(0); w, v = np.linalg.eigh(np.cov((p - m).T) + 1e-6 * np.eye(2)); a = v[:, 1]; t = (p - m) @ a; lo, hi = np.quantile(t, 0.005), np.quantile(t, 0.995); k = 0.35 * (hi - lo); n0, n1 = (t < lo + k).sum(), (t > hi - k).sum(); to = float(n0 - n1) / max(n0 + n1, 1)
    if cloth is not None:
        c = []
        for g in (-1, 1):
            u = g * t; h = np.quantile(u, (0.8, 0.95)); e, b = p[u >= h[1]].mean(0), p[(u >= h[0]) & (u < h[1])].mean(0); d = _unit(e - b); z = (e + d * np.arange(0.5, 3.6, 0.25)[:, None] * PPM + np.array([off[1], off[0]])).round().astype(int); z = z[(z >= 0).all(1) & (z[:, 0] < cloth.shape[1]) & (z[:, 1] < cloth.shape[0])]; c.append(float(cloth[z[:, 1], z[:, 0]].mean()) if len(z) else 1.0)
        if abs(c[1] - c[0]) >= 0.3: to = c[1] - c[0]
    return m, a, float(np.sqrt(w[1] / max(w[0], 1e-6))), 4 * float(np.sqrt(w[1])), 4 * float(np.sqrt(w[0])), to

def bows(G, n):
    """Which way the scales of a coat lie. What one sees of a scale or a covert feather is a crescent, often lying across the way it grows: its own long axis says nothing. But the line round its tip is a bow, and the bow bulges towards the tip.
    -> n vectors (x, y): the sum over the bows round every piece, on whose hollow side it lies, as long as the bows are wide"""
    out = np.zeros((n, 2))
    for i, p in enumerate(G.P):
        if not G.same[i] or len(p) < 8: continue
        c = p[-1] - p[0]; w = float(np.hypot(*c))
        if w < R('grain_bow_min_mm') * PPM: continue
        u = c / w; k = np.array([-u[1], u[0]]); h = (p - p[0]) @ k; j = int(np.argmax(np.abs(h))); r = abs(float(h[j])) / w
        if r < R('grain_bow_share'): continue
        v = k * np.sign(h[j]); a, b = G.sd[i]; m = len(p) // 2; t = _unit(p[min(m + 4, len(p) - 1)] - p[max(m - 4, 0)]); left = np.array([-t[1], t[0]]); hollow = b if float(left @ v) > 0 else a      # (sd: the piece at its left first)
        out[G.root(hollow)] += v * w * min(r / (2 * R('grain_bow_share')), 1.0)
    return out

def flow(pcs, ways=None, src=None, cloth=None, bow=None):
    """The way things grow, for every piece: a long one has its own, foot to tip; a compact one (a scale, a small feather) takes that of the long ones round it, the nearer the more: a coat is combed one way in one place.
    ways: {piece: direction of its veins}; src: {piece: the place it grows from (the middle of the flower)}; cloth: where nothing is drawn; bow: `bows`.
    -> {piece: [middle, way (unit vector, foot to tip), ratio, length, breadth, is it known which end is the tip?]}"""
    out = {}; ids = []; tip = []; src = {k: v for k, v in (src or {}).items() if v is not None}; ways = ways or {}
    for i, s in enumerate(ndi.find_objects(pcs), 1):
        if s is None: continue
        q = pcs[s] == i
        if q.sum() < 30: continue
        m, a, r, ln, br, to = shape_of(q, cloth, (s[0].start, s[1].start)); m = m + np.array([s[1].start, s[0].start])
        if i in src:                                                # (a long petal has its own axis, a round one grows straight away from the middle)
            f = _unit(m - np.asarray(src[i], float)); a = f if r < R('grain_long_ratio') else a if float(a @ f) >= 0 else -a; to = 1.0
        elif to < 0: a, to = -a, -to
        out[i] = [m, a, r, ln, br, True]; ids.append(i); tip.append(to)
    if not ids: return out
    M = np.array([out[i][0] for i in ids]); A = np.array([out[i][1] for i in ids]); r = np.array([out[i][2] for i in ids]); size = np.array([np.sqrt(out[i][3] * out[i][4]) for i in ids]); tip = np.array(tip); own = np.where([i in src for i in ids], 1.0, np.clip((r - 1.3) / 0.9, 0, 1))
    if bow is not None:                                             # a piece that is not plainly long and has a bow round its tip lies the way that bulges
        for k, i in enumerate(ids):
            b = bow[i]; n = float(np.hypot(*b)); c = min(n / max(size[k], 1.0), 1.0)
            if i in src or r[k] >= R('grain_plain_ratio') or c < 0.3: continue
            A[k] = b / n; own[k] = max(c, 0.5); tip[k] = 1.0; out[i][2] = min(out[i][2], R('grain_long_ratio') - 0.01) if abs(float(out[i][1] @ A[k])) < 0.7 else out[i][2]; out[i][1] = A[k]
    dbl = np.stack([A[:, 0] ** 2 - A[:, 1] ** 2, 2 * A[:, 0] * A[:, 1]], 1); d = np.hypot(*(M[:, None] - M[None]).transpose(2, 0, 1)); K = np.exp(-(d / (1.5 * np.maximum(size[:, None], size[None]))) ** 2) * size[None]; np.fill_diagonal(K, 0); v = dbl * own[:, None]
    for _ in range(60):
        g = (K @ v) / np.maximum(K.sum(1), 1e-9)[:, None]; n = np.hypot(*g.T); g = g / np.maximum(n, 1e-6)[:, None]; v = own[:, None] * dbl + (1 - own)[:, None] * g
    t = 0.5 * np.arctan2(v[:, 1], v[:, 0]); axis = np.stack([np.cos(t), np.sin(t)], 1); axis = np.where(((axis * A).sum(1) < 0)[:, None], -axis, axis); sure = own * np.clip(tip / 0.25, 0, 1); s = axis * sure[:, None]
    for _ in range(60):                                             # which end is the tip: from those of which one sees it
        g = (K @ s) / np.maximum(K.sum(1), 1e-9)[:, None]; side = np.sign((g * axis).sum(1)); s = np.where((sure >= 0.5)[:, None], axis * sure[:, None], axis * (side * np.minimum(np.hypot(*g.T), 1))[:, None])
    for k, i in enumerate(ids):
        c = float(s[k] @ axis[k]); out[i][1] = axis[k] if c >= 0 else -axis[k]; out[i][5] = bool(abs(c) > 0.02)
        if i in ways: w = ways[i]; out[i][1] = w if float(w @ out[i][1]) >= 0 else -w
    return out

def parted(reg, col, line, gap_mm, fl, top=None):
    """reg: the pieces, col: thread of every piece, fl: flow, top: which of them have the drawn lines sewn on top (between two of these no gap is needed: the line parts them, and where none is drawn nothing is to be parted). The lines go to the piece next to them, half to each side. Between two pieces of one thread a gap is left, unless they grow `grain_no_gap_deg` apart or more. Two that lie side by
    side (two feathers) meet at their feet, and the gap opens towards the tips; where the tip of one ends on the next one (scales) it is a gap all along. Where three of one thread meet, the gap runs out to nothing, as a drawn line does at
    the corner of a scale: no hole in the cloth's colour, and the thread goes from one to the next there without being cut. Two that stand apart less than the gap (just before two tips part) are cut back to it.
    -> piece of every pixel (0: cloth)"""
    H, W = reg.shape; zone = (reg > 0) | line; ix = edt(reg == 0, return_distances=False, return_indices=True); near = reg[ix[0], ix[1]]; own = np.where(zone, near, 0); near = np.where(zone | (edt(~zone) <= gap_mm * PPM / 2), near, 0); half = np.zeros((H, W), np.float32); pair = {}
    g3 = [near[:H - 1, :W - 1], near[1:, :W - 1], near[:H - 1, 1:], near[1:, 1:]]; node = np.zeros((H, W), bool); same = np.all([(v > 0) & (col[v] == col[g3[0]]) for v in g3], 0); q = np.sort(np.stack(g3), 0); node[:H - 1, :W - 1] = same & (((q[1:] != q[:-1]).sum(0)) >= 2); dn = np.minimum(edt(~node) / (R('grain_node_mm') * PPM), 1) if node.any() else np.ones((H, W))
    def rule(i, j):
        """-> None (no gap), or whether the gap opens from the feet on"""
        if top is not None and top[i] and top[j]: return None
        a, b = fl.get(i), fl.get(j)
        if a is None or b is None: return False
        c = float(a[1] @ b[1])
        if abs(c) <= np.cos(np.radians(R('grain_no_gap_deg'))): return None
        w = _unit(a[1] + b[1]); d = b[0] - a[0]; return bool(c > 0 and a[5] and b[5] and min(a[2], b[2]) >= R('grain_long_ratio') and abs(float(d @ w)) < 0.6 * float(np.hypot(*d)))
    for dy, dx in ((0, 1), (1, 0)):
        a, b = near[:H - dy, :W - dx], near[dy:, dx:]; ys, xs = np.nonzero((a != b) & (a > 0) & (b > 0) & (col[a] == col[b]))
        if not len(ys): continue
        A, B = a[ys, xs], b[ys, xs]; g = np.zeros(len(ys), np.float32); k = np.minimum(A, B).astype(np.int64) * len(col) + np.maximum(A, B); o = np.argsort(k, kind='stable')
        for v in np.split(o, np.flatnonzero(np.diff(k[o])) + 1):
            i, j = sorted((int(A[v[0]]), int(B[v[0]])))
            if (i, j) not in pair: pair[(i, j)] = rule(i, j)
            r = pair[(i, j)]
            if r is None: continue
            t = 1.0
            if r: p = np.stack([xs[v], ys[v]], 1); t = np.clip(np.min([((p - fl[n][0]) @ fl[n][1]) / fl[n][3] + 0.5 for n in (i, j)], 0) / R('grain_foot_share'), 0, 1)      # (0 at the foot of either)
            g[v] = gap_mm * PPM / 2 * t
        for y, x in ((ys, xs), (ys + dy, xs + dx)): half[y, x] = np.maximum(half[y, x], g)
    half *= dn; out = own; seam = half > 0.5
    if seam.any(): d, ix = edt(~seam, return_indices=True); out[d < half[ix[0], ix[1]]] = 0
    return out

def closed_up(reg, pcs, col, line, gap_mm, fl, top=None):
    """Where a piece runs out between two others of its thread - the foot of a feather between its neighbours, a ray of a fin near its root - what is left of it between the two gaps is soon narrower than a satin. It ends there, and the two
    beside it close up. Of several such ends side by side every other one goes first: the rays of a fan become fewer towards the middle. A tip that stands out into the cloth stays as it is; a sliver between others goes altogether.
    -> (reg, line, pcs) after that, number of ends that were given up"""
    H, W = reg.shape; r = R('grain_least_mm') * PPM / 2; half = gap_mm * PPM / 2; gone = 0; reg, line = reg.copy(), line.copy(); zone = (reg > 0) | line; dc = edt(zone); look = None; halves_ = np.where(top, 0, half) if top is not None else np.full(len(col), half)
    for _ in range(6):
        ix = edt(reg == 0, return_distances=False, return_indices=True); own = np.where(zone, reg[ix[0], ix[1]], 0); got = []
        for i, sl in enumerate(ndi.find_objects(own), 1):
            if sl is None or (look is not None and i not in look): continue
            b = tuple(slice(max(v.start - 4, 0), min(v.stop + 4, n)) for v, n in zip(sl, (H, W))); t = own[b] == i; q = pcs[b] == i; core = edt(np.pad(q, 1))[1:-1, 1:-1] >= r
            thin = t & (edt(~core) > r + halves_[i] + 1.5) if core.any() else t; lab, k = ndi.label(thin, _K3)
            for j in range(1, k + 1):
                m = lab == j; a = int(m.sum()); ys, xs = np.nonzero(m); ln = max(float(np.hypot(np.ptp(xs), np.ptp(ys))), 1.0)
                if core.any() and ln < 0.6 * PPM or (dc[b][m] <= 0.8 * PPM).mean() > 0.35: continue
                nb = own[b][(cv2.dilate(m.astype(np.uint8), geom.ell(0.7)) > 0) & ~t]; nb = nb[nb > 0]
                if not len(nb) or (col[nb] == col[i]).mean() < 0.8: continue
                got.append((a / ln, i, b, m, (float(xs.mean()) + b[1].start, float(ys.mean()) + b[0].start), ln, set(int(v) for v in np.unique(nb))))
        if not got: break
        got.sort(key=lambda v: v[0]); took = []; look = set()
        for w, i, b, m, at, ln, nb in got:
            look |= nb | {i}
            if any(np.hypot(at[0] - o[0], at[1] - o[1]) < 0.5 * (ln + l2) and (i in n2 or j2 in nb) for o, l2, j2, n2 in took): continue      # (its neighbour goes in this round; the next round shows whether this one has room now)
            took.append((at, ln, i, nb)); reg[b][m] = 0; line[b][m] = True
        gone += len(took); pcs = parted(reg, col, line, gap_mm, fl, top)
    return reg, line, pcs, gone

def apart(pcs, col):
    """Pieces of one thread that touch get different numbers (0, 1, 2 ...), so that each stays a thing of its own. -> number of every piece"""
    n = len(col); H, W = pcs.shape; nb = [set() for _ in range(n)]; k = np.zeros(n, int)
    for dy, dx in ((0, 1), (1, 0), (1, 1), (0, 2), (2, 0)):
        a, b = pcs[:H - dy, :W - dx], pcs[dy:, dx:]; m = (a != b) & (a > 0) & (b > 0) & (col[a] == col[b])
        if m.any(): [(nb[x].add(int(y)), nb[y].add(int(x))) for x, y in np.unique(np.stack([a[m], b[m]], 1), axis=0)]
    for i in range(1, n):
        used = {k[j] for j in nb[i] if j < i}
        while k[i] in used: k[i] += 1
    return k

# ------------------------------------------------------------------ which places are sewn so
WORDS = ('keep', 'part', 'grain')
def words(op, W, H):
    """What a plan says about the lines of its things: "lines": "keep" (sewn as they are drawn), "part" (they go round pieces that lie on each other: feathers, petals, scales, strands), "grain" (they show how it grows: veins, barbs),
    "over" (they part the pieces, each of which is sewn along the way it grows, and are sewn on top of them as they are drawn: a flower with drawn contours; a picture may say it of everything: "version": "both").
    "box" (x0, y0, x1, y1: shares): the word is about everything drawn in there; for things that are themselves nothing but lines (the stamens of a flower, whiskers): kept.
    -> [(its number among the objects, word, its places in px, the place it grows from in px or None, box in px or None)], the word for everything nobody speaks about"""
    if not isinstance(op, dict): return [], None
    pic = op.get('picture') if isinstance(op.get('picture'), dict) else {}; every = {'grain': 'part', 'both': 'over'}.get(pic.get('version')); at = op.get('anchors') or {}; out = []
    for k, o in enumerate(op.get('objects') or []):
        if not isinstance(o, dict): continue
        pts = [at[str(i)][:2] for i in o.get('pieces') or [] if str(i) in at] + [v[:2] for v in o.get('at') or []]; w = o.get('lines') if o.get('lines') in (*WORDS, 'over') else every; f = o.get('grows_from'); q = o.get('box')
        q = tuple(int(round(v * m)) for v, m in zip(q, (W, H, W, H))) if isinstance(q, (list, tuple)) and len(q) == 4 else None
        if (pts or q) and w: out.append((k, w, [(x * W, y * H) for x, y in pts], (f[0] * W, f[1] * H) if isinstance(f, (list, tuple)) and len(f) == 2 else None, q))
    return out, every

def beside(reg, ids, line):
    """The strips among the areas ids that run along the drawn lines: no wider than a line (`dark_line_max_mm`), at least four times as long as wide, and next to a line (0.3 mm) on at least `pen_line_edge_share` of their edge"""
    box = ndi.find_objects(reg); near = cv2.dilate(line.astype(np.uint8), geom.ell(0.6)) > 0; out = []
    for i in ids:
        if i < 1 or i > len(box) or box[i - 1] is None: continue
        b = tuple(slice(max(v.start - 2, 0), v.stop + 2) for v in box[i - 1]); q = reg[b] == i; w = 2 * float(edt(np.pad(q, 1)).max()) / PPM
        if w > R('dark_line_max_mm') or q.sum() / PPM ** 2 < 4 * w * w: continue
        rim = (cv2.dilate(q.astype(np.uint8), _K3) > 0) & ~q
        if near[b][rim].mean() >= R('pen_line_edge_share'): out.append(int(i))
    return out

def within(sk, box):
    """The middle lines that lie wholly in a box, from one of their ends or crossings to the next. -> mask of them"""
    k = np.ones((3, 3), np.float32); cross = sk & (cv2.filter2D(sk.astype(np.uint8), cv2.CV_16S, k, borderType=cv2.BORDER_CONSTANT) > 3); arms, n = ndi.label(sk & ~(cv2.dilate(cross.astype(np.uint8), _K3) > 0), _K3); inside = np.ones(n + 1, bool); inside[0] = False
    inside[np.unique(arms[~box])] = False; got = inside[arms]; return got | (sk & (arms == 0) & (cv2.dilate(got.astype(np.uint8), geom.ell(0.5)) > 0) & box)

def fades(pc, col, rgb):
    """A petal that goes over from one tone into the next is two or three areas of the map and one petal all the same: pieces in tones near each other (`grain_fade_de`) that border on each other without a line between them, along at least
    `grain_fade_share` of what the smaller one is broad. -> {piece: all pieces of its petal, the largest first}"""
    if rgb is None: return {}
    lab = cv2.cvtColor(np.float32([[np.asarray(rgb[c], float) / 255 if c >= 0 else (0, 0, 0) for c in col]]), cv2.COLOR_RGB2LAB)[0]; n = len(col); sz = np.bincount(pc.ravel(), minlength=n); by = {}
    for a, b in ((pc[:, :-1], pc[:, 1:]), (pc[:-1], pc[1:])):
        m = (a != b) & (a > 0) & (b > 0) & (col[a] != col[b]); k, c = np.unique(np.minimum(a[m], b[m]).astype(np.int64) * n + np.maximum(a[m], b[m]), return_counts=True)
        for v, w in zip(k, c): by[int(v)] = by.get(int(v), 0) + int(w)
    top = {}
    def root(i):
        while top.get(i, i) != i: i = top[i]
        return i
    for v, w in by.items():
        i, j = divmod(v, n)
        if np.hypot(*(lab[i] - lab[j])[1:]) ** 2 + (lab[i] - lab[j])[0] ** 2 <= R('grain_fade_de') ** 2 and w / 1.27 >= R('grain_fade_share') * np.sqrt(min(sz[i], sz[j])): top[root(i)] = root(j)      # (1.27: steps of the pixels to the length of the edge)
    all_ = {}
    for i in {k for v in by for k in divmod(v, n)}: all_.setdefault(root(i), []).append(i)
    return {i: sorted(v, key=lambda k: -sz[k]) for v in all_.values() if len(v) > 1 for i in v}

def divide(M, colors, ink, marks, art, free, op, gap_mm, ground=None, fits=None, kin=(), rgb=None):
    """The places of the picture whose lines are left out, divided into the pieces that grow there.
    M: the colours of the picture; ink: the line colour; marks: colours that are nothing but drawn lines (layers: lit, pens); free: what may be divided at all (no lettering); op: the plan, its places in shares of this canvas; ground: the
    colour of a patch's plate (it stays what it is unless somebody speaks about it); fits: mask of a piece -> can one column of satin be sewn over it?; kin: colours that draw lines somewhere in the picture (marks are numbers of their own for
    their lines): where a strip of one runs along the lines, it is one of them, also where it was not told apart as a line before (the second line of a double contour, towards the cloth)
    -> None (nothing of the kind is asked for) or dict(piece (0: none), col (colour of every piece), flow, line (the lines left out), num (`apart`), told {number of the object: its pieces}, veined, pieces, cuts, ends, veins (mm))"""
    H, W = art.shape; said, every = words(op, W, H); on_top = {k + 1 for k, w, _, _, _ in said if w == 'over'}; said = [(k, 'part' if w == 'over' else w, *v) for k, w, *v in said]; all_top = every == 'over'; every = 'part' if all_top else every
    if not every and all(w == 'keep' for _, w, _, _, _ in said): return None
    line = np.zeros((H, W), bool); reg = np.zeros((H, W), np.int32); col = [-1]
    for c in marks: line |= M[c] & free
    for c in colors:
        if c in marks: continue
        q = M[c] & free
        if c == ink: ar = areas_of(q); line |= q & ~ar; q = ar
        lab, k = ndi.label(q, _K4); reg[lab > 0] = lab[lab > 0] + len(col) - 1; col += [c] * k
    for i in beside(reg, np.flatnonzero(np.isin(col, list(kin))), line): q = reg == i; line |= q; reg[q] = 0
    if ink is not None and line.any():
        for i in merged(reg, np.flatnonzero(np.array(col) == ink), line, ~art): q = reg == i; line |= q; reg[q] = 0
    col = np.array(col); word = np.full(len(col), WORDS.index(every or 'keep')); told = np.zeros(len(col), int); src = {}; claims = {}
    if ground is not None: word[col == ground] = 0
    d, ix = edt(reg == 0, return_indices=True)
    for k, w, pts, f, _ in said:
        for x, y in pts:
            p = min(max(int(y), 0), H - 1), min(max(int(x), 0), W - 1); i = int(reg[ix[0][p], ix[1][p]])
            if i and d[p] <= R('judge_point_reach_mm') * PPM: word[i] = WORDS.index(w); told[i] = k + 1; src[k + 1] = f; claims.setdefault(i, []).append((k + 1, x, y))
    hold = np.zeros((H, W), bool); every_ = np.bincount(reg.ravel(), minlength=len(col))
    for k, w, _, _, q in said:                                      # (a word about everything drawn in a box: the areas that lie in it for the most part, and that nobody has named by a place of their own)
        if q is None: continue
        b = (slice(max(q[1], 0), max(q[3], 0)), slice(max(q[0], 0), max(q[2], 0))); n_in = np.bincount(reg[b].ravel(), minlength=len(col)); mine = np.flatnonzero((n_in > 0.5 * every_) & (told == 0)); mine = mine[mine > 0]; word[mine] = WORDS.index(w); told[mine] = k + 1; src[k + 1] = src.get(k + 1)
        if w == 'keep': hold[b] = True
    reg, parts = necks(reg, claims, len(col) - 1)
    if parts:
        cut = [i for n, i, _ in parts if n != i]; col, word, told = (np.concatenate([v, v[cut]]) if cut else v for v in (col, word, told))
        for n, i, k in parts: told[n] = k; word[n] = WORDS.index(next(w for j, w, _, _, _ in said if j + 1 == k))
        claims = {n: [(k, x, y) for k_, x, y in claims[i] if k_ == k] for n, i, k in parts}
    word[0] = 0
    if not word.any(): return None
    # a line is left out where a thing whose lines go lies on one side of it and no thing that keeps its lines on the other: the outline of what is kept stays whole
    th = edt(line); sk = skeletonize(line); jx = edt(~sk, return_distances=False, return_indices=True) if sk.any() else None; wide = 2 * th[jx[0], jx[1]] + 2.5 if jx is not None else th; go = word[reg] > 0; stay = ((reg > 0) & ~go) | (art & ~free & ~line)
    out = line & (edt(~go) <= wide)
    if stay.any(): out &= edt(~stay) > wide
    out = (cv2.morphologyEx(out.astype(np.uint8), cv2.MORPH_CLOSE, geom.ell(1.5)) > 0) & line
    if hold.any() and jx is not None: out &= ~within(sk, hold)[jx[0], jx[1]]      # (the stamens of a flower: lines that begin and end in the box stay; one that only runs through it, the contour of a petal, does as elsewhere)
    lab, k = ndi.label(line & ~out, _K3)                            # and the point of a feather: where the lines on both sides of it have run into one, that is the feather's own tip
    if k:
        a = np.zeros(k + 1, bool); b = a.copy(); a[np.unique(lab[cv2.dilate(out.astype(np.uint8), geom.ell(0.5)) > 0])] = True; b[np.unique(lab[cv2.dilate(stay.astype(np.uint8), geom.ell(0.5)) > 0])] = True; tip = a & ~b; tip[0] = False
        for i, sl in enumerate(ndi.find_objects(lab), 1): tip[i] &= max(v.stop - v.start for v in sl) <= R('grain_tip_mm') * PPM
        out |= tip[lab]
    drawn = out.copy(); reg = np.where(go, reg, 0); n = len(col) - 1; r2, cuts, ends = cells(reg, out, n)
    if r2.max() > n:                                                # (a piece that was cut off has the colour, and the word, of the one it was cut from)
        old = np.array([reg[p] for p in ndi.minimum_position(np.zeros((H, W)), r2, range(n + 1, int(r2.max()) + 1))]); col, word, told = (np.concatenate([v, v[old]]) for v in (col, word, told))
        for i, v in claims.items():                                 # (one area of the picture, and two things of it were spoken about: the petals of two flowers that run into each other. Each piece belongs to the one whose place lies in it, or nearest to it)
            if len({k for k, _, _ in v}) < 2: continue
            for j in [i] + [int(j) for j in np.flatnonzero(old == i) + n + 1]:
                ys, xs = np.nonzero(r2 == j)
                if len(ys): told[j] = min(v, key=lambda c: float(np.hypot(xs[::7] - c[1], ys[::7] - c[2]).min()))[0]; word[j] = WORDS.index(next(w for k, w, _, _, _ in said if k + 1 == told[j]))
    G = Net(r2, col, out, cuts); combed(G, np.where(word == 2, told + (told == 0) * (len(told) + 1), 0)); veins(G, (word == 1) & (told == 0)); r2, ways, vm = G.joined(); out &= ~vm
    for i, ln_, two, h1, h2 in midribs(G, r2, ways):
        col, word, told = (np.append(v, v[i]) for v in (col, word, told)); r2[two] = len(col) - 1; r2[ln_] = 0; out |= ln_; ways[i] = h1; ways[len(col) - 1] = h2
    sz = np.bincount(r2.ravel(), minlength=len(col)); crumbs = sz < R('blob_min_mm2') * PPM ** 2; crumbs[0] = False; r2[crumbs[r2]] = 0; out |= (r2 == 0) & go
    old = pinched(r2, [int(i) for i in np.unique(r2) if i and i not in ways and src.get(int(told[i])) is not None], len(col) - 1)
    if old: col, word, told = (np.concatenate([v, v[old]]) for v in (col, word, told))
    tops = lambda: np.array([bool(i) and (all_top or t in on_top) for i, t in enumerate(told)]) if on_top or all_top else None      # (the pieces whose lines are sewn on top)
    bow = bows(G, len(col)); from_ = lambda: {i: src.get(int(told[i])) for i in np.unique(r2) if i}; fl = flow(r2, ways, from_(), ~art, bow); pc = parted(r2, col, out, gap_mm, fl, tops()); r2, out, pc, shut = closed_up(r2, pc, col, out, gap_mm, fl, tops())
    # what the gaps have parted is two; and a piece with several tips is divided at the notches between them (once more after that: the gaps between the new pieces change the shape of the others)
    split = 0
    for _ in range(3):
        n = len(col) - 1; more = []; wide_ = broad([int(i) for i in np.unique(pc) if i], told, from_(), fl, pc, set(ways))      # (a broad petal whose stitches run out from the middle of the flower is never one column: it needs no cut for that)
        for i, sl in enumerate(ndi.find_objects(pc), 1):
            if sl is None: continue
            b = tuple(slice(max(v.start - 8, 0), min(v.stop + 8, m)) for v, m in zip(sl, (H, W))); q = pc[b] == i; lab, k = ndi.label(q, _K3); big = [1]
            if k > 1:
                sz = np.bincount(lab.ravel(), minlength=k + 1); sz[0] = 0; big = [int(j) for j in np.argsort(-sz)[:k] if sz[j] >= R('grain_cell_min_mm2') * PPM ** 2] or [int(sz.argmax())]; ix = edt(~np.isin(lab, big), return_distances=False, return_indices=True); near = lab[ix[0], ix[1]]; mine = r2[b] == i
                for j in big[1:]: n += 1; more.append(i); r2[b][mine & (near == j)] = n
            for num, m in [(int(np.bincount(r2[b][lab == j]).argmax()), lab == j) for j in big]:
                if fits is None or word[i] != 1 or i in ways or i in wide_ or m.sum() < R('grain_cell_min_mm2') * PPM ** 2 or fits(m): continue
                t = tips(m, fits)
                if t is None: continue
                split += 1; cut = cv2.dilate(t[0].astype(np.uint8), _K3) > 0; left, k2 = ndi.label(m & ~cut, _K4); sz = np.bincount(left.ravel(), minlength=k2 + 1); sz[0] = 0; big2 = [int(j) for j in np.argsort(-sz)[:k2] if sz[j] >= R('blob_min_mm2') * PPM ** 2]
                ix = edt(~np.isin(left, big2), return_distances=False, return_indices=True); near = left[ix[0], ix[1]]; mine = r2[b] == num
                for j in big2[1:]: n += 1; more.append(i); r2[b][mine & (near == j)] = n
                r2[b][mine & cut] = 0; out[b] |= mine & cut
        if not more: break
        old = np.array(more); col, word, told = (np.concatenate([v, v[old]]) for v in (col, word, told)); ways = {**ways, **{len(col) - len(old) + k: ways[o] for k, o in enumerate(old) if o in ways}}; bow = np.vstack([bow, np.zeros((len(old), 2))]); fl = flow(r2, ways, from_(), ~art, bow); pc = parted(r2, col, out, gap_mm, fl, tops())
    ids = [int(i) for i in np.unique(pc) if i]; back = np.zeros((H, W), bool)
    if drawn.any() and (on_top or all_top):                         # lines that are to be seen: they lie on top of the pieces they part, or of the grain they are, as they are drawn. (A piece reaches under them, like every surface under its outline; what has grown together over a line is one piece all the same)
        top_ = tops(); ix = edt(~top_[pc], return_distances=False, return_indices=True) if top_[pc].any() else None
        if ix is not None: d_ = np.hypot(ix[0] - np.arange(H)[:, None], ix[1] - np.arange(W)[None]); back = drawn & (d_ <= wide); pc = np.where(back, 0, pc)
    petal = fades(pc, col, rgb)
    for i, v in petal.items():                                      # (all of it grows one way: that of its largest part)
        if i != v[0] and i in fl and v[0] in fl and i not in ways: fl[i][1] = fl[v[0]][1]
    return dict(petal=petal, over=back, fan=broad(ids, told, from_(), fl, pc, set(ways)), shut=shut, split=split, piece=pc, col=col, flow=fl, line=out, num=apart(pc, col), told={k: [i for i in ids if told[i] == k + 1] for k in {int(told[i]) - 1 for i in ids} if k >= 0}, veined=set(ways), pieces=len(ids), cuts=len(cuts), ends=ends, veins=round(sum(G.ln[i] for i in G.done) / PPM, 1), gone=(out | go) & (pc == 0) & ~back)

def points(pcs):
    """A point well inside every piece, in px -> {piece: (x, y)}"""
    out = {}
    for i, sl in enumerate(ndi.find_objects(pcs), 1):
        if sl is None: continue
        d = edt(np.pad(pcs[sl] == i, 1))[1:-1, 1:-1]; y, x = np.unravel_index(int(d.argmax()), d.shape); out[i] = (x + sl[1].start + 0.5, y + sl[0].start + 0.5)
    return out

def broad(ids, told, src, fl, pc, veined):
    """The pieces whose stitches run out from the middle of their flower. One flower is sewn one way: a daisy, whose petals are long and no broader than a satin, with satin across each of them; a camellia, a peony or a rose with
    stitches that run out from its middle, the narrow rims of petals behind others too. -> {piece: the place it grows from}"""
    out = {}; sz = np.bincount(pc.ravel(), minlength=max(ids, default=0) + 1)
    for k in sorted({int(told[i]) for i in ids if told[i]}):
        v = [i for i in ids if told[i] == k and src.get(i) is not None and i in fl and i not in veined]; f = {i: _unit(fl[i][0] - np.asarray(src[i], float)) for i in v}
        slim = sum(int(sz[i]) for i in v if fl[i][2] >= R('grain_long_ratio') and fl[i][4] <= R('satin_max_width_mm') * PPM and abs(float(shape_axis(pc, i) @ f[i])) > 0.7)
        if v and slim < 0.5 * sum(int(sz[i]) for i in v): out.update({i: np.asarray(src[i], float) for i in v})
    return out

def shape_axis(pc, i):
    ys, xs = np.nonzero(pc == i); return np.linalg.eigh(np.cov(np.stack([xs, ys]).astype(float)))[1][:, 1]

# ------------------------------------------------------------------ how every piece is sewn
def _at(P_, s, t): return np.stack([np.interp(t, s, P_[:, 0]), np.interp(t, s, P_[:, 1])], 1)
def slanted(L, Rr, ahead, deg):
    """The same two edges, the stitches between them slanting like the barbs of a feather: one end ahead by so much that they stand at deg to the shaft; square again at both ends. ahead: +1 the left edge runs ahead, -1 the right one"""
    C = (L + Rr) / 2; s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]); tot = s[-1]; w = np.hypot(*(L - Rr).T)
    if tot < 1.2 * float(np.median(w)): return L, Rr
    n = max(int(tot / 4), 8); t = np.linspace(0, tot, n + 1); wt = np.interp(t, s, w); wt = np.convolve(np.pad(wt, 3, mode='edge'), np.ones(7) / 7, 'valid'); ram = np.clip(np.minimum(t, tot - t) / np.maximum(1.2 * float(np.median(w)), 1), 0, 1); dl = wt / np.tan(np.radians(deg)) * ram / 2
    a, b = t + ahead * dl, t - ahead * dl; a, b = np.maximum.accumulate(np.clip(a, 0, tot)), np.maximum.accumulate(np.clip(b, 0, tot)); return _at(L, s, a), _at(Rr, s, b)

def halves(L, Rr, deg):
    """A broad feather or leaf: two columns along the shaft, their stitches running out from it to the tip on both sides; where it gets narrow one of them goes on alone"""
    C = (L + Rr) / 2; w = np.hypot(*(L - Rr).T) / PPM; n = len(L); k = max(3, n // 20) | 1; C = np.stack([np.convolve(np.pad(C[:, j], k // 2, mode='edge'), np.ones(k) / k, 'valid') for j in (0, 1)], 1); g = np.zeros(n); hi, lo = R('grain_half_to_mm'), 0.75 * R('grain_half_to_mm')
    for rng in (range(n), range(n - 1, -1, -1)):                    # from either end inwards: as long as it is narrow
        for i in rng:
            if w[i] >= hi: break
            g[i] = np.clip((hi - w[i]) / (hi - lo), 0, 1)
    I = C + g[:, None] * (Rr - C); a = (L, I); keep = np.flatnonzero(g < 1)
    if len(keep) < 5: return [slanted(L, Rr, 1, deg)]
    b = (I[keep[0]:keep[-1] + 1], Rr[keep[0]:keep[-1] + 1]); return [slanted(*a, 1, deg), slanted(*b, -1, deg)]

def bulge(L, Rr):
    """Which edge is the outer one of a bent feather: +1 the left, -1 the right, 0 a straight one"""
    C = (L + Rr) / 2; ch = C[-1] - C[0]; n = float(np.hypot(*ch)); m = C[len(C) // 2] - (C[0] + C[-1]) / 2; h = L[len(L) // 2] - Rr[len(L) // 2]; return 0 if float(np.hypot(*m)) < 0.03 * n else 1 if float(m @ h) > 0 else -1

def _off(q):
    """How much of a piece its column may leave out, or cover beside it (mm2)"""
    return max(R('column_off_max_mm2'), min(R('grain_off_share') * float(q.sum()) / PPM ** 2, R('grain_cell_min_mm2')))

def fitting(one_column):
    """-> fits(mask of a piece): can one column of satin be sewn over it, as `sew` does it, or is it a line?"""
    return lambda q: _whole(q, one_column)[0] is not None or a_line(q, one_column)

def a_line(q, one_column):
    """A piece too thin for a satin, but long: a single barb at the edge of a feather. It is sewn as a line"""
    if not (_whole(q, one_column)[1] or '').startswith('thinner'): return False
    _, _, _, ln, _, _ = shape_of(q); return ln >= R('grain_line_min_mm') * PPM and ln >= 4 * float(q.sum()) / max(ln, 1)

_done = {}
def _whole(q, one_column):
    """One column over the whole piece (asked for the same piece when it is divided and when it is sewn)"""
    ys, xs = np.nonzero(q); y0, x0 = int(ys.min()), int(xs.min()); c = q[y0:int(ys.max()) + 1, x0:int(xs.max()) + 1]; key = (c.shape, hash(c.tobytes()))
    if key not in _done:
        if len(_done) > 4000: _done.clear()
        _done[key] = one_column(np.pad(c, 4), least=R('satin_min_draw_mm'), limit=R('grain_most_mm'), off=_off(c), swell=R('grain_swell_ratio'), bridge=max(R('column_off_max_mm2'), R('grain_notch_share') * float(c.sum()) / PPM ** 2))
    col, why = _done[key]
    if col is None: return None, why
    d = np.array([x0 - 4, y0 - 4], float); return dict(col, L=np.asarray(col['L'], float) + d, R=np.asarray(col['R'], float) + d), None

def seen(o, vis, over, SG):
    """A column under drawn lines that are sewn on top of it ends where they meet: beyond that nothing of it is to be seen but the ends of its stitches beside the line. grain_under_mm of it stay under the lines as the seam, as far as they cover it there.
    vis: what is to be seen of the piece, over: the lines on top (masks, the column's own places) -> the column, None if nothing of it is to be seen"""
    L, Rr = (np.asarray(v, float) for v in o.get('full') or (o['L'], o['R'])); C = (L + Rr) / 2; s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))])
    if s[-1] < 1e-6: return o
    n = max(int(s[-1] / 1.0), 8); t = np.linspace(0, s[-1], n + 1); A, B = _at(L, s, t), _at(Rr, s, t); u = np.linspace(0.1, 0.9, 9)[None, :, None]; p = np.round(A[:, None] * (1 - u) + B[:, None] * u).astype(int); H, W = over.shape; at = lambda m: m[p[..., 1].clip(0, H - 1), p[..., 0].clip(0, W - 1)]
    bare = np.flatnonzero(at(vis).any(1)); hid = at(over | vis).all(1); k = int(R('grain_under_mm') * PPM / (s[-1] / n))
    if not len(bare): return None
    a, b = int(bare[0]), int(bare[-1])
    for _ in range(k): a -= a > 0 and hid[a - 1]; b += b < n and hid[b + 1]
    if a == 0 and b == n: return o
    a, b = t[a], t[b]; m = (s > a) & (s < b); q = lambda P_: np.vstack([_at(P_, s, [a]), P_[m], _at(P_, s, [b])]); new = SG.obj(q(L), q(Rr)); return dict(o, **{k_: new[k_] for k_ in ('c', 'L', 'R', 'width', 'length', 'poly', 'full')})

def sew(q, way, one_column, SG, veined=False, middle=None):
    """The columns of one piece (crop q). way: the way it grows, foot to tip; veined: that is the way of its veins, and the stitches lie along them; middle: the place its stitches run out from (`broad`): a satin only where its
    stitches do so, on a narrow rim round the flower. -> list of satin objects or None (no satin goes there: a fill), why not"""
    if middle is not None:
        col, _ = _whole(q, one_column)
        if col is not None:
            L, Rr = np.asarray(col['L'], float), np.asarray(col['R'], float); v, m = L - Rr, (L + Rr) / 2 - np.asarray(middle, float); w = np.hypot(*v.T); c = np.abs((v * m).sum(1)) / np.maximum(w * np.hypot(*m.T), 1e-6)
            if np.percentile(w, 90) <= R('satin_max_width_mm') * PPM and float((c * w).sum() / w.sum()) > 0.8: return [col], None
        return None, 'its rows run out from the middle of the flower'
    _, _, r, _, _, _ = shape_of(q); way = np.asarray(way, float); deg = R('grain_slant_deg'); off = _off(q)
    if veined:
        col, why = one_column(q, axis=np.array([-way[1], way[0]]), off=off)
        if col is not None: return [col], None
    if r < R('grain_long_ratio'):
        t = np.radians(90 - deg); c, s = np.cos(t), np.sin(t); col, why = one_column(q, axis=np.array([way[0] * c - way[1] * s, way[0] * s + way[1] * c]), off=off)
        if col is None: col, why = one_column(q, axis=way, off=off)
        if col is None: col, why = one_column(q, off=off)
        return ([col], None) if col is not None else (None, why)
    col, why = _whole(q, one_column)
    if col is None: return None, why
    L, Rr = np.asarray(col['L'], float), np.asarray(col['R'], float); C = (L + Rr) / 2; s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]); t = np.linspace(0, s[-1], max(int(s[-1] / 4), 10) + 1); L, Rr = _at(L, s, t), _at(Rr, s, t); w = np.hypot(*(L - Rr).T) / PPM
    if float((L[-1] + Rr[-1] - L[0] - Rr[0]) @ way) < 0: L, Rr = Rr[::-1], L[::-1]      # the shaft runs to the tip
    out = halves(L, Rr, deg) if float(np.percentile(w, 80)) > R('grain_two_halves_mm') else [slanted(L, Rr, bulge(L, Rr) or 1, deg)]
    return [SG.obj(x, y) for x, y in out if len(x) >= 3], None
