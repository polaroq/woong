"""Lines too thin for a map that gives every pixel one colour.

A line one or two pixels wide has no pixel of its own colour: all of them are blends with what lies beside it, and a map of colours breaks it into dots (the veins of a leaf, the lines between the feathers of a
crane). Seen as a line it is all there: a ridge that runs on from pixel to pixel. So these lines are followed in the picture as it came and laid into the map afterwards, whole.

  solid     the areas of the map a small disc fits into: what the lines lie on
  amount    how much of a colour a pixel holds beyond what a blend of the one or two areas beside it explains. (The soft edge between two areas is no line: it is all blend)
  ridge     where that amount is highest across and goes on along (the second derivative, after Steger 1998, An unbiased detector of curvilinear structures); its strength is the line's width in pixels
  follow    the ridge points as lines: a line begins where it is plain to see and is followed as far as it can be seen at all
  colour    every line has the one colour that explains it best from end to end; what is drawn on one thing, or runs on as one net, and can be told by one colour has one colour. Lines that no colour of the map
            explains are drawn in a colour of their own: it is added
  grain     on every thing it is looked at how strong the lines are that can be seen on it at all, whatever their colour. Drawn lines are strong (width x contrast: 75-180 px x dE in the middle, measured on the
            things of four illustrations), the grain of a petal is faint (28-37). On a grained thing only a line that stands out from the grain is a line: all of a drawing is read, and nothing of a grain
  join      where a line breaks off and goes on in the same direction, and there is still a trace of it in between, it is one line; a line that ends just before an area of its colour runs into it
  lay       into the map, `fine_line_mm` wide at least; crumbs of other colours beside it, and the dots of lines that are not followed, go to the ground they lie on"""
import math, os, numpy as np, cv2
from scipy import ndimage as ndi
from skimage.morphology import skeletonize
import strokes as ST
PPM = 10
def R(k): return ST.RULES[k]['value']
_K3 = np.ones((3, 3), np.uint8); _K4 = ndi.generate_binary_structure(2, 1); _K8 = _K3

def mixed(bgr, alpha=None):
    """The picture in the numbers its soft edges are mixed in: blue, green and red times the cover, and the cover -> (..., 4), 0..255. (A blend of two colours lies on the straight line between them there, whatever
    the colours, and so does the soft edge towards a transparent place, which is (0, 0, 0, 0); in Lab the way from one colour to another is no straight line)"""
    if alpha is None: a = np.ones((*bgr.shape[:-1], 1), np.float32)
    else: full = float(np.median(alpha[alpha > 200])) if (alpha > 200).any() else 255.0; a = np.minimum(alpha.astype(np.float32) / full, 1)[..., None]
    return np.concatenate([bgr * a, 255 * a], -1).astype(np.float32)

def eye(X, papers=(255.0, 0.0)):
    """What is seen of such colours on white and on black paper -> (..., papers, 3), Lab as OpenCV scales it for bytes"""
    out = []
    if not X.size: return np.zeros((*X.shape[:-1], len(papers), 3), np.float32)
    for g in papers: q = ((X[..., :3] + g * (1 - X[..., 3:] / 255)) / 255).clip(0, 1).astype(np.float32); L = cv2.cvtColor(q.reshape(1, -1, 3), cv2.COLOR_BGR2LAB).reshape(q.shape); L[..., 0] *= 2.55; L[..., 1:] += 128; out.append(L)
    return np.stack(out, -2)

def tint(X):
    """The colours in CIELAB (on white paper), all three in the same units"""
    L = eye(np.asarray(X, np.float32).reshape(-1, 4), (255.0,))[:, 0]; L[:, 0] /= 2.55; return L

def apart(P, Q):
    """How different two colours look (the paper on which they differ most counts)"""
    return np.sqrt(((P - Q) ** 2).sum(-1)).max(-1)

def solid_bgr(lab):
    """Lab (as OpenCV scales it for bytes) -> the colour as `mixed` has it"""
    q = np.asarray(lab, np.float32).reshape(1, -1, 3) - np.array([0, 128, 128], np.float32); q[..., 0] /= 2.55; c = cv2.cvtColor(q, cv2.COLOR_LAB2BGR)[0].clip(0, 1) * 255; return np.concatenate([c, np.full((len(c), 1), 255)], 1).astype(np.float32)

def solid(l0, art, K, r=2):
    """Distance of every pixel to the solid part (a disc of r px fits into it) of every colour, and of the cloth -> (K + 1, H, W)"""
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)); D = np.full((K + 1, *l0.shape), 1e6, np.float32)
    for c in range(K + 1):
        q = cv2.erode(((l0 == c) if c < K else ~art).astype(np.uint8), ker, borderValue=1)
        if q.any(): D[c] = cv2.distanceTransform(1 - q, cv2.DIST_L2, 5)
    return D

def beside(D, K, near=4.5):
    """The area a pixel lies on (a) and, near a border, the other one (b; else a again) -> a, b (K: cloth), two"""
    o = np.argsort(D, 0)[:2]; d2 = np.take_along_axis(D, o[1:2], 0)[0]; a, b = o[0], o[1]; two = d2 <= near; swap = two & (a == K); a, b = np.where(swap, b, a), np.where(swap, a, b); return a, np.where(two, b, a), two

def blend(X, A, B):
    """The blend of A and B that comes nearest to X"""
    e = B - A; return A + np.clip(((X - A) * e).sum(-1, keepdims=True) / ((e * e).sum(-1, keepdims=True) + 1e-6), 0, 1) * e

def amount(X, L, A, B, two, C, papers):
    """How much of the colour C pixels hold beyond what a blend of the areas beside them explains (X, A, B: (n, 4) the pixels and the colours of these areas, L: what is seen of X, C: (4,))
    -> v (0..1), rest (what C does not explain either), left (how far they still are from a blend of the areas with C)"""
    x, c, e = X - A, C - A, B - A; cc = (c * c).sum(1) + 1e-6; xc = (x * c).sum(1); v1 = np.clip(xc / cc, 0, 1); r1 = apart(L, eye(A + v1[:, None] * c, papers)); v, rest, left = v1.copy(), r1.copy(), r1.copy(); i = np.flatnonzero(two)
    if len(i):
        X, L, A, x, c, e, cc, xc, v1, r1 = (q[i] for q in (X, L, A, x, c, e, cc, xc, v1, r1)); ee = (e * e).sum(1) + 1e-6; ec = (e * c).sum(1); xe = (x * e).sum(1); det = ee * cc - ec ** 2; bad = det < 0.03 * ee * cc      # (C lies on the way from A to B: a line of it cannot be told from their blend)
        u2, v2 = (xe * cc - xc * ec) / np.maximum(det, 1e-6), (xc * ee - xe * ec) / np.maximum(det, 1e-6); inside = (u2 >= 0) & (v2 >= 0) & (u2 + v2 <= 1); r0 = apart(L, eye(A + np.clip(xe / ee, 0, 1)[:, None] * e, papers))
        r2 = np.full(len(i), 1e6, np.float32); r2[inside] = apart(L[inside], eye((A + u2[:, None] * e + v2[:, None] * c)[inside], papers)); f = c - e; s = np.clip(((x - e) * f).sum(1) / ((f * f).sum(1) + 1e-6), 0, 1); r3 = apart(L, eye(A + e + s[:, None] * f, papers))
        none = (v2 < 0) | bad; v[i] = np.where(none, 0, np.where(inside, v2, np.where(r1 <= r3, v1, s))); rest[i] = np.where(none, r0, np.where(inside, r2, np.minimum(r1, r3))); left[i] = np.where(inside & ~bad, r2, np.minimum(np.minimum(r1, r3), r0))
    return v, rest, left

def picture(path):
    """The picture as it came, in the numbers its soft edges are mixed in (mixed)"""
    import vectorize as V
    b, _, _, paper = V.load(path); al = cv2.imread(path, cv2.IMREAD_UNCHANGED) if paper is None else None
    return mixed(b, None if al is None or al.ndim < 3 or al.shape[2] < 4 else cv2.resize(al[:, :, 3], (b.shape[1], b.shape[0]), interpolation=cv2.INTER_AREA))

def drawn_widths(path, frame, H, W, lines, colour):
    """How wide lines are drawn (mm), measured in the picture itself: how much of their colour lies across them. (The lines as they were read are no measure: one that is thinner than a pixel or two of the picture was laid into the reading as
    wide as that, `lay`, and a vein would be as thick as the contour.) A line broad enough to be seen as broad (its half height is wider than the picture's blur) is as wide as that, whatever its shade.
    lines: [(points (n, 2) in px of the canvas, width as read in mm)]; frame: where the picture lies in the canvas; colour: (r, g, b) of their thread -> [mm, None where the line is too short to tell]"""
    X = picture(path); h, w = X.shape[:2]; fx, fy, fw, fh = frame or (0.0, 0.0, 1.0, 1.0); ppm = w / (fw * W / PPM); C = np.array([*colour[::-1], 255], np.float32); out = []; step = 0.5
    for pts, wide in lines:
        P = np.asarray(pts, float); s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]) if len(P) > 1 else np.zeros(1)
        if s[-1] < 0.8 * PPM: out.append(None); continue
        cut = min(0.4 * PPM, 0.2 * s[-1]); t = np.arange(cut, s[-1] - cut + 0.01, 3.0); at = lambda v: np.stack([np.interp(v, s, P[:, 0]), np.interp(v, s, P[:, 1])], 1); d = at(t + 3) - at(t - 3); d /= np.hypot(*d.T)[:, None] + 1e-9; N = np.stack([-d[:, 1], d[:, 0]], 1)
        r = wide * PPM / 2 + 0.4 * PPM; u = np.arange(-r, r + 0.01, step); q = at(t)[:, None] + u[None, :, None] * N[:, None]
        g = cv2.remap(X, ((q[..., 0] / W - fx) / fw * w - 0.5).astype(np.float32), ((q[..., 1] / H - fy) / fh * h - 0.5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); k = 4; share = np.ones(g.shape[:2])
        for side in (g[:, :k].mean(1), g[:, -k:].mean(1)): v = (C - side)[:, None]; share = np.minimum(share, np.clip(((g - side[:, None]) * v).sum(-1) / ((v * v).sum(-1) + 1e-6), 0, 1))      # (what neither side explains is the line)
        mass = share.sum(1) * step / PPM; top = share.max(1, keepdims=True); half = ((share >= top / 2) & (top > 0.25)).sum(1) * step / PPM; out.append(float(np.median(np.where(half * ppm >= 2.5, np.maximum(half, mass), mass))))
    return out

def _across(X, at, q, d, r, C, papers, U):
    """How much of the colour C lies across the way d at the places q, up to r px to both sides: more of it than a blend of what lies on the two sides explains. U: -1 ... 1, where it is asked. -> the way across, the places asked (px), the share of the
    colour there, mm of it in all, its middle (px); is one of the sides in that colour itself?"""
    nn = np.stack([-d[:, 1], d[:, 0]], 1); u = U[None] * r[:, None]; p = at(q[:, None] + u[..., None] * nn[:, None]).astype(np.float32); g = cv2.remap(X, p[..., 0], p[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); k = max(int(round(2.0 / (U[1] - U[0]) / r.max())), 2)
    A, B = g[:, :k].mean(1), g[:, -k:].mean(1); own = np.minimum(((A - C) ** 2).sum(1), ((B - C) ** 2).sum(1)) < 40.0 ** 2; f = lambda v: np.repeat(v[:, None], len(U), 1).reshape(-1, 4); x = g.reshape(-1, 4); two = np.repeat(((A - B) ** 2).sum(1) > 20.0 ** 2, len(U))
    v = amount(x, eye(x, papers), f(A), f(B), two, C, papers)[0].reshape(len(q), -1); v = np.clip((v - 0.08) / 0.92, 0, 1)      # (less than 8 % is the noise of the picture)
    w = v * r[:, None] * (U[1] - U[0]); m = w.sum(1); return nn, u, v, m / PPM, np.where(m > 1e-6, (w * u).sum(1) / np.maximum(m, 1e-6), 0.0), own

def _onward(X, at, ends, C, most, least, papers=(255.0, 0.0), there=None, core=0.0):
    """The end of a line followed in the picture X (mixed) as long as as much of its colour C lies across it as a line `least` mm wide has - more of it than a blend of what lies on its two sides explains (amount: along the soft edge between black and
    white runs a grey that nobody drew). at: place on the 10-px-per-mm map -> place in X (px).
    A point only gets thinner: what is wider than the end it goes on from is another thing. there: mask of what the map has in this colour already; the line has arrived where it comes to it.
    core: at least this share of the colour lies in the middle (two lines beside each other have nothing there).
    ends: [(last point, the way it goes (unit vector), width as read (mm))] -> [(further points (n, 2), how much of the colour lies across the line there (mm))]"""
    du = 0.5; ds = 0.4 * PPM; n = len(ends); none = (np.zeros((0, 2)), np.zeros(0))
    if not n: return []
    c = np.array([q for q, _, _ in ends], float); d = np.array([q for _, q, _ in ends], float); r = np.array([w for _, _, w in ends], float) * PPM / 2 + 0.5 * PPM; way = [[] for _ in ends]; C = np.asarray(C, np.float32); go = np.arange(n); hit = set(); U = np.arange(-1.0, 1.0001, du / r.max())
    while len(go) and len(way[go[0]]) * ds < most * PPM:
        q = c[go] + ds * d[go]; nn, u, v, m, o, own = _across(X, at, q, d[go], r[go], C, papers, U); q = q + np.clip(o, -0.12 * PPM, 0.12 * PPM)[:, None] * nn; t = q - c[go]; t /= np.maximum(np.hypot(*t.T), 1e-9)[:, None]
        ok = ~own & (m >= least) & (m <= 1.3 * np.maximum(np.array([way[j][-1][1] if way[j] else ends[j][2] for j in go]), 0.15)) & ((t * d[go]).sum(1) >= 0.8) & (np.where(np.abs(u - o[:, None]) <= 1.6, v, 0).max(1) >= core)       # (what lies beside it has its own colour: it has run into an area of that colour, there is no line there)
        z = at(q); ok &= (z[:, 0] >= 0) & (z[:, 0] <= X.shape[1] - 1) & (z[:, 1] >= 0) & (z[:, 1] <= X.shape[0] - 1)      # (the picture ends there, whatever the line does)
        if there is not None: z = q.round().astype(int); on = there[z[:, 1].clip(0, there.shape[0] - 1), z[:, 0].clip(0, there.shape[1] - 1)]
        else: on = np.zeros(len(go), bool)
        for i, j in enumerate(go):
            if ok[i] and on[i]: way[j].append((q[i], way[j][-1][1] if way[j] else min(m[i], ends[j][2]))); hit.add(j)
            if on[i]: ok[i] = False
            if ok[i]: way[j].append((q[i], m[i])); e = 0.6 * d[j] + 0.4 * t[i]; d[j] = e / np.hypot(*e); c[j] = q[i]
        go = go[ok]
    return [(np.array([q for q, _ in v]), np.array([m for _, m in v])) if len(v) * ds >= 0.6 * PPM or j in hit else none for j, v in enumerate(way)]      # (less than that is no more of the line, unless it closes a gap in it)

def further(path, frame, H, W, ends, colour, most=8.0, least=0.05):
    """Where a drawn line goes on beyond the place where its reading ends. A line that runs out in a point is at its end thinner than a pixel of the picture: it is no line any more for the reading of colours, but its colour is still there, less and
    less of it. It is followed as long as there is as much of it across the line as a line `least` mm wide has, and it goes on the way it goes.
    ends: [(last point (px of the canvas), the way it goes (unit vector), width as read (mm))] -> [further points (n, 2), none if it ends there]"""
    import vectorize as V
    b, _, _, paper = V.load(path); al = cv2.imread(path, cv2.IMREAD_UNCHANGED) if paper is None else None; h, w = b.shape[:2]; fx, fy, fw, fh = frame or (0.0, 0.0, 1.0, 1.0)
    X = mixed(b, None if al is None or al.ndim < 3 or al.shape[2] < 4 else cv2.resize(al[:, :, 3], (w, h), interpolation=cv2.INTER_AREA)); C = np.array([*colour[::-1], 255], np.float32); to = np.array([w / (W * fw), h / (H * fh)]); o = np.array([fx * W, fy * H])
    return [q for q, _ in _onward(X, lambda p: (p - o) * to - 0.5, ends, C, most, least)]

def _facing(ends, across, seen):
    """A line that is lost for a moment on its way: two ends of lines of one colour that point at each other (fine_line_gap_mm apart at most, within fine_line_gap_turn_deg), with a trace of the colour left all along between them (across([places],
    [ways]) -> mm of it; seen: so much of it is a line that can be followed; a dashed line has nothing at all in its gaps) -> [(first point, last point, how wide (mm))]"""
    out = []; turn = math.cos(math.radians(R('fine_line_gap_turn_deg')))
    for i, (p, a, w) in enumerate(ends):
        for q, b, x in ends[:i]:
            g = q - p; far = float(np.hypot(*g))
            if not 1.0 < far <= R('fine_line_gap_mm') * PPM or a @ g < turn * far or -(b @ g) < turn * far: continue
            t = np.linspace(0, 1, max(int(far / (0.2 * PPM)), 2) + 2)[1:-1, None]; m = across(p + g * t, np.repeat(g[None] / far, len(t), 0))
            if m.min() >= R('fine_line_trace') * seen / 2 and m.mean() >= R('fine_line_trace') * seen: out.append((p, q, float(m.mean())))
    return out

def _meet(lbl, c, ends, on, gap):
    """Two lines that run together at a sharp angle go on as one: the contours on both sides of a feather, of a leaf, at its tip. Each of them is read as far as the ground between them is wide enough to be seen (gap: mm of it that may be lost), and what they are
    together from there on - the point itself - got the colour of that ground. Where the colour of the line is there again in the middle ahead of both, and the ground between them ends at that place, they are led to it, and the point is theirs.
    lbl: the map, c: the line's colour, ends: free ends of lines [(point, way, width)], on: follows a list of such ends in the picture (_onward) -> [(mask of what is added, mm)]"""
    out = []; H, W = lbl.shape; ip = lambda v: tuple(int(t) for t in np.round(np.asarray(v) * 16))
    for i, (p, a, w) in enumerate(ends):
        for q, b, x in ends[:i]:
            g = q - p; far = float(np.hypot(*g)); half = math.acos(min(max(float(a @ b), -1.0), 1.0)) / 2
            if not 0 < far <= (0.5 * (w + x) + gap) * PPM or half > math.radians(35) or g @ (a - b) <= 0: continue
            mid = (p + q) / 2; way = (a + b) / np.hypot(*(a + b)); most = min(far / 2 / math.tan(max(half, 0.03)) + 0.4 * PPM, 2.0 * PPM); got = next((v for v in on([(mid + way * t, way, far / PPM + (w + x) / 2) for t in np.arange(0.0, most + 0.1, 0.2 * PPM)]) if len(v[0]) >= 2), None)
            if got is None: continue
            v, ms = got; ms = np.minimum(ms, 0.5 * (w + x) + 0.1); r = int(3 * PPM); al = np.vstack([v, p, q]); x0, y0 = np.maximum(al.min(0).astype(int) - r, 0); x1, y1 = np.minimum(al.max(0).astype(int) + r, [W, H]); o = np.array([x0, y0]); L = lbl[y0:y1, x0:x1]; own = np.zeros(L.shape, np.uint8); v = v - o; tip = own.copy()
            for e, x_ in ((p - o, w), (q - o, x)): cv2.line(own, ip(e), ip(v[0]), 1, max(int(round(min(x_, 0.4) * PPM)), 1), cv2.LINE_8, 4)
            for k in range(1, len(v)): cv2.line(tip, ip(v[k - 1]), ip(v[k]), 1, max(int(round(ms[k] * PPM)), 1), cv2.LINE_8, 4)
            own |= tip; m = np.clip((mid - o - way * 0.3 * PPM).round().astype(int), 0, [L.shape[1] - 1, L.shape[0] - 1]); d = int(L[m[1], m[0]])
            if d == c: continue
            was = ndi.label(L == d, _K8)[0]; was = was == was[m[1], m[0]]; lab, n = ndi.label(was & (own == 0), _K4); yy, xx = np.nonzero((cv2.dilate(tip, _K3) > 0) & (lab > 0)); beside = np.unique(lab[yy, xx][(np.stack([xx, yy], 1) - v[0]) @ way > 0.3 * PPM]); size = np.bincount(lab.ravel(), minlength=n + 1); near = lab[max(m[1] - 3, 0):m[1] + 4, max(m[0] - 3, 0):m[0] + 4]; near = np.bincount(near[near > 0], minlength=n + 1)
            if near.any() and int(near.argmax()) in beside or any(size[t] >= 0.5 * PPM ** 2 for t in beside if t != near.argmax()): continue      # (the ground goes on beyond that place: they do not meet there)
            for t in beside: own[lab == t] = 1                      # (a sliver of the ground's colour beside the point: the soft edge of the line)
            full = np.zeros(lbl.shape, bool); full[y0:y1, x0:x1] = own > 0; out.append((full, _len(v) / PPM))
    return out

def tips(lbl, bgr, alpha, cen, ppm0, paper=None, thin=0.8, least=0.05):
    """A shape that runs out in a point is at its end thinner than a pixel of the picture, and a map that gives a pixel the colour it has most of ends it there, bluntly: the last millimetres of a spike, a crease, the corner of an eye.
    Its colour is still to be seen beyond that end, less and less of it: every thin end (up to `thin` mm) of every colour is followed in the picture to where it stops, and drawn into the map as wide as it is there (a pixel of the map at least).
    -> map, mm added per colour"""
    X = mixed(bgr, alpha if paper is None else None); out = np.ascontiguousarray(lbl.astype(np.int32)); mm = {}; joined = []; k = ppm0 / PPM; C4 = solid_bgr(cen)
    for c in range(len(cen)):
        m = lbl == c
        if not m.any(): continue
        ys, xs = np.nonzero(m); y0, y1, x0, x1 = max(ys.min() - 2, 0), ys.max() + 3, max(xs.min() - 2, 0), xs.max() + 3; q = np.pad(m[y0:y1, x0:x1], 1); d = cv2.distanceTransform(q.astype(np.uint8), cv2.DIST_L2, 5); sk = skeletonize(q); xy, nodes, br = ST.trace(sk); at = {}; ends = []; slim = []
        for i, b in enumerate(br):
            for e in ('a', 'b'):
                if b[e] >= 0: at.setdefault(b[e], []).append((i, e))
        for nn, v in at.items():
            if len(v) != 1 or nodes[nn]['kind'] != 'end': continue
            i, e = v[0]; p = xy[br[i]['pix']].astype(float); p = p if e == 'b' else p[::-1]
            if len(p) < 0.6 * PPM: continue
            w = 2 * float(d[int(p[-1][1]), int(p[-1][0])]) / PPM; j = min(int(PPM), len(p) - 1); way = p[-1] - p[-1 - j]; way /= max(np.hypot(*way), 1e-9)
            if w > thin: continue
            z = p[-1].copy(); n = 0
            while n < 2 * PPM and q[min(max(int(round(z[1] + way[1])), 0), q.shape[0] - 1), min(max(int(round(z[0] + way[0])), 0), q.shape[1] - 1)]: z = z + way; n += 1
            ends.append((z + [x0 - 1, y0 - 1], way, w))
            back = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(p[::-1], axis=0).T))]) / PPM; v_ = p[::-1][(back > 0.3) & (back <= 1.5)].astype(int); slim.append(bool(back[-1] >= 1.2 and 2 * float(d[v_[:, 1], v_[:, 0]].max()) <= thin * PPM))      # (the end of a line; the corner of an area is none)
        joined += [(c, *v) for v in _meet(lbl, c, [e for e, l in zip(ends, slim) if l], lambda st: _onward(X, lambda p: (p + 0.5) * k - 0.5, st, C4[c], 3.0, least, core=0.35), max(0.6, 5.0 / ppm0))]
        to = lambda p: (p + 0.5) * k - 0.5; U = np.arange(-1.0, 1.0001, 1 / 12); found = _facing([e for e, l in zip(ends, slim) if l], lambda q, d: _across(X, to, q, d, np.full(len(q), 6.0), C4[c], (255.0, 0.0), U)[3], R('fine_line_seen_px') / ppm0)
        for p, q, w in found: mm[c] = mm.get(c, 0.0) + float(np.hypot(*(q - p))) / PPM; cv2.line(out, tuple(int(v) for v in np.round(p * 16)), tuple(int(v) for v in np.round(q * 16)), c, max(int(round(w * PPM)), 1), cv2.LINE_8, 4)
        shut = {tuple(np.round(v, 3)) for p, q, _ in found for v in (p, q)}; ends = [e for e in ends if tuple(np.round(e[0], 3)) not in shut]
        for (z, _, _), (p, ms) in zip(ends, _onward(X, lambda p: (p + 0.5) * k - 0.5, ends, C4[c], 8.0, least, there=m)):
            if not len(p): continue
            v = np.vstack([z, p]); mm[c] = mm.get(c, 0.0) + _len(v) / PPM; pts = np.round(v * 16).astype(int)
            for i in range(len(p)): cv2.polylines(out, [pts[i:i + 2].reshape(-1, 1, 2)], False, c, max(int(round(ms[i] * PPM)), 1), cv2.LINE_8, 4)
    for c, own, more in joined: out[own] = c; mm[c] = mm.get(c, 0.0) + more
    return out, mm

def ridge(e, s=1.0):
    """The amount e as a landscape: -> strength (px: width x share of the colour), offset of the crest from the pixel's middle (x, y)"""
    g = lambda ox, oy: ndi.gaussian_filter(e, s, order=(oy, ox)); x, y, xx, yy, xy = g(1, 0), g(0, 1), g(2, 0), g(0, 2), g(1, 1); t = np.sqrt(((xx - yy) / 2) ** 2 + xy ** 2); mid = (xx + yy) / 2; lo, hi = mid - t, mid + t
    ang = 0.5 * np.arctan2(2 * xy, xx - yy) + np.pi / 2; nx, ny = np.cos(ang), np.sin(ang); m = np.maximum(-lo, 0) * s ** 3 * math.sqrt(2 * math.pi); m[np.abs(hi) > 0.6 * np.abs(lo)] *= 0.5
    off = np.clip(-(nx * x + ny * y) / np.minimum(lo, -1e-6), -1, 1); return m, off * nx, off * ny

def follow(m, ox, oy, lo, hi, least):
    """The crest lines of m: followed as far as m >= lo -> [dict(xy (n, 2), m (n,), a, b node ids, -1 for a ring, plain: what hangs together with it is plain to see somewhere)], nodes. least: px, shorter ones are nothing"""
    q = m >= lo; lab, n = ndi.label(q, _K3)
    if not n: return [], []
    size = np.bincount(lab.ravel(), minlength=n + 1); size[0] = 0; good = np.concatenate([[False], ndi.sum(m >= hi, lab, range(1, n + 1)) >= 4]); sk = skeletonize((size >= least)[lab]); xy, nodes, br = ST.trace(sk); out = []
    if not len(xy): return [], []
    p = xy + np.stack([ox[xy[:, 1], xy[:, 0]], oy[xy[:, 1], xy[:, 0]]], 1); mm = m[xy[:, 1], xy[:, 0]]
    for b in br: i = b['pix']; out.append(dict(xy=p[i].astype(float), px=xy[i], m=mm[i].astype(float), a=b['a'], b=b['b'], plain=bool(good[lab[xy[i][0][1], xy[i][0][0]]])))
    return out, nodes

def smooth(p, s=1.5, ring=False):
    """A chain of pixels as a smooth line; its ends stay"""
    if len(p) < 5: return p
    if ring: return ndi.gaussian_filter1d(p, s, axis=0, mode='wrap')
    q = np.concatenate([2 * p[0] - p[1:9][::-1], p, 2 * p[-1] - p[-9:-1][::-1]]); k = min(8, len(p) - 1); return ndi.gaussian_filter1d(q, s, axis=0)[k:k + len(p)]

def _seen(q, tab):
    """How well a colour explains the pixels of a line: what it leaves over of what the areas beside the line do not explain (0: nothing, 1: all of it)"""
    need, left = tab[:2]; y, x = q['px'][:, 1], q['px'][:, 0]; n = float(np.median(need[y, x])); return min(float(np.median(left[y, x])) / n, 1.0) if n > 6 else 1.0

def coloured(found, tabs):
    """The same line is found once for every colour that has a share in it. It keeps the colour that explains it best; where two do so equally well, the one the plain lines of the picture are drawn in"""
    long_ = {c: 0.0 for c in tabs}; keep = []
    for q in found: q['by'] = {c: _seen(q, t) for c, t in tabs.items()}; o = sorted(q['by'].values()); q['best'] = min(q['by'], key=q['by'].get); q['sure'] = len(o) < 2 or o[1] - o[0] > R('fine_line_sure_rest')
    for q in found:
        if q['sure'] and q['c'] == q['best']: long_[q['c']] += float(q['m'].sum())
    for q in found:
        near = [c for c, v in q['by'].items() if v <= min(q['by'].values()) + R('fine_line_sure_rest')]
        if q['c'] == (q['best'] if q['sure'] else max(near, key=long_.get)): keep.append(q)
    return keep

def on_what(br, reg):
    """The thing every line lies on (reg: a number per thing) -> q['on']"""
    for q in br: v = reg[q['px'][:, 1], q['px'][:, 0]]; v = v[v > 0]; q['on'] = int(np.bincount(v).argmax()) if len(v) else 0
    return br

def once(br, shape, most=0.7):
    """The soft edge of a line can look like a second line beside it: what runs along a stronger line, a pixel or two from it, for most of its way is no line of its own"""
    out = []; taken = np.zeros(shape, np.uint8)
    for q in sorted(br, key=lambda q: -q['s'] * _len(q['xy'])):
        if taken[q['px'][:, 1], q['px'][:, 0]].mean() > most: continue
        out.append(q); cv2.polylines(taken, [np.round(q['xy']).astype(int).reshape(-1, 1, 2)], q['a'] == -1, 1, 3)
    return out

def tinted(br, a, b, two, cen):
    """A line on the border of two areas that is neither darker nor lighter than both is no line to the eye, it is the tint of their edge (a picture whose colours were once reduced to a few has such edges all
    over) -> the lines without these. What is wider than a pixel is seen all the same; and beside the cloth, whose colour nobody knows, everything counts"""
    L, K, more = tint(cen)[:, 0], len(cen) - 1, R('fine_line_edge_l'); out = []
    for q in br:
        y, x = q['px'][:, 1], q['px'][:, 0]; A, B = L[a[y, x]], L[b[y, x]]; c = L[q['c']]; edge = two[y, x] & (a[y, x] != b[y, x]) & (b[y, x] != K) & (c > np.minimum(A, B) - more) & (c < np.maximum(A, B) + more)
        if edge.mean() < R('fine_line_edge_share') or np.median(q['m']) > R('fine_line_edge_px'): out.append(q)
    return out

def tails(br, D, l0):
    """A line whose two ends run into areas of the colour that explains it best is the narrow part of these areas (the edge of a belt that gets thin for a stretch), no stroke of a pen: it keeps that colour -> q['tail']"""
    H, W = l0.shape; mine = {}
    for q in br:
        c = q['c']; q['tail'] = False
        if q['a'] == -1 or c != min(q['by'], key=q['by'].get): continue
        if c not in mine: lab, n = ndi.label(l0 == c, _K3); ok = np.zeros(n + 1, bool); ok[np.unique(lab[D[c] <= 0])] = True; ok[0] = False; mine[c] = cv2.dilate(ok[lab].astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        e = np.round(q['xy'][[0, -1]]).astype(int); q['tail'] = bool(mine[c][e[:, 1].clip(0, H - 1), e[:, 0].clip(0, W - 1)].all())
    return br

def alike(keep):
    """A drawing is made with few pens: the colour that explains most of the way of the lines as good as fully takes these lines, the next one takes what it explains of the rest. Then what is drawn on one thing,
    and what runs on from one thing to the next, gets one colour wherever that explains it nearly as well as its own"""
    lim = R('fine_line_ink_rest'); rest = list(keep)
    while rest:
        gain = {c: sum(len(q['m']) * max(lim - q['by'][c], 0) for q in rest) for c in rest[0]['by']}; c = max(gain, key=gain.get)
        if gain[c] <= 0: break
        for q in rest:
            if q['by'][c] < lim and not q['tail']: q['c'] = c
        rest = [q for q in rest if q['by'][c] >= lim]
    for key in ([q['on'] for q in keep], nets(keep, any_colour=True)):
        by = {}; [by.setdefault(k, []).append(q) for k, q in zip(key, keep)]
        for qs in by.values(): _one_pen(qs, R('fine_line_alike_rest'))
    return keep

def _one_pen(qs, most):
    """Of any two colours the one that explains the lines better which one of them can explain at all; it gets the lines of the other that it explains nearly as well. (The narrow parts of an area, `tails`, say
    nothing about the pen; but a line that hangs on one and that its colour explains just as well, a vein on its stem, goes with it)"""
    held = {q['c'] for q in qs if q['tail']}; qs = [q for q in qs if not q['tail']]; long_ = {}; [long_.update({q['c']: long_.get(q['c'], 0) + len(q['m'])}) for q in qs]; use = sorted(long_, key=long_.get, reverse=True)
    for _ in range(3):
        moved = False
        for i, c in enumerate(use):
            for d in use[i + 1:]:
                both = [q for q in qs if min(q['by'][c], q['by'][d]) <= R('fine_line_rest')]; more, less = (c, d) if sum(len(q['m']) * (q['by'][c] - q['by'][d]) for q in both) <= 0 else (d, c)
                for q in qs:
                    if q['c'] == less and q['by'][more] <= q['by'][less] + most: q['c'] = more; moved = True
        if not moved: break
    for q in qs:
        if held: c = min(held, key=q['by'].get); q['c'] = c if q['by'][c] <= q['by'][q['c']] + R('fine_line_sure_rest') / 2 else q['c']

def one_pen(br, l0, ppm):
    """A line may change its tone on its way - black, brown, dark red in one stroke of a brush -, and a map of colours makes three pens of it. Two pens are told from two tones of one pen by where the lines lie between the two colours
    (what the first one leaves over of a line, as a share of what both leave over): drawn with two pens, every line lies near the one or near the other; drawn with one, they fill the way between them (`fine_line_family_share`). Such colours
    are one family, and its lines get one thread: the one that explains them best, but if there is one that the picture has anyway (it owns areas broader than a line, one hundredth of what is sewn or more) and that explains them nearly as well (`fine_line_family_ratio`), that one. Only a drawing by itself
    (lines that touch each other or lie on one thing) that another thread of the family explains far better (`fine_line_family_own`) keeps that. What is the narrow part of an area (`tails`) stays with it, but it has a say in what is drawn with it"""
    own = [q for q in br if not q['tail']]; use = sorted({q['c'] for q in own}); up = {c: c for c in use}; ln = {id(q): _len(q['xy']) for q in br}; r = max(int(round(R('thin_satin_below_mm') * ppm / 2)), 1); ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    area = {c: cv2.morphologyEx((l0 == c).astype(np.uint8), cv2.MORPH_OPEN, ker).sum() >= 0.01 * (l0 >= 0).sum() for c in use}
    def top(c):
        while up[c] != c: c = up[c]
        return c
    for i, c in enumerate(use):
        for d in use[i + 1:]:
            v = [(q['by'][c] / (q['by'][c] + q['by'][d]), ln[id(q)]) for q in own if (q['c'] in (c, d) or min(q['by'][c], q['by'][d]) < 0.2) and q['by'][c] + q['by'][d] >= 0.15]; n = sum(l for _, l in v)
            if n and sum(l for t, l in v if 0.3 <= t <= 0.7) >= R('fine_line_family_share') * n: up[top(d)] = top(c)
    for r in {top(c) for c in use}:
        F = [c for c in use if top(c) == r]; g = [q for q in own if q['c'] in F]
        if len(F) < 2: continue
        all_ = [q for q in br if q['c'] in F]
        cost = lambda qs, k: sum(q['by'][k] * ln[id(q)] for q in qs); best = min(F, key=lambda k: cost(g, k)); f = min([k for k in F if area[k] and cost(g, k) <= R('fine_line_family_ratio') * cost(g, best)], key=lambda k: cost(g, k), default=best); net = nets(all_, any_colour=True); of = {}; by = {}
        def one(n):
            while of.get(n, n) != n: n = of[n]
            return n
        for q, n in zip(all_, net):
            if q['on']: of[one(n)] = one(-q['on'])                                            # (what touches, and what lies on one thing, is one drawing)
        for q, n in zip(all_, net): by.setdefault(one(n), []).append(q)
        for qs in by.values():
            if os.environ.get('FINE_DEBUG'): print('one drawing: mm', round(sum(ln[id(q)] for q in qs) / ppm), 'left over by thread', {k: round(cost(qs, k) / sum(ln[id(q)] for q in qs), 2) for k in F}, 'at', np.round(np.mean([q['xy'].mean(0) for q in qs], 0) / ppm).tolist())
            k = min([k for k in F if area[k]] or [f], key=lambda k: cost(qs, k))
            k = k if cost(qs, k) <= R('fine_line_family_own') * cost(qs, f) else f
            for q in qs: q['c'] = q['c'] if q['tail'] else k
    return br

def own_ink(br, X, L, a, b, cen, ecen, ppm):
    """A colour that is drawn in thin lines only owns no area, so the map does not know it: lines that are plain to see and that no colour of the map explains show it. -> the colours (as in `cen`), the longest first"""
    rows = []; out = []; least = max(R('fine_line_ink_mm'), R('fine_line_ink_share') * sum(_len(q['xy']) for q in br) / ppm)
    for q in br:
        if q['by'][q['c']] > R('fine_line_ink_rest'): y, x = q['px'][:, 1], q['px'][:, 0]; d = np.minimum(apart(L[y, x], ecen[a[y, x]]), apart(L[y, x], ecen[b[y, x]])); c = np.median(X[y, x][d >= np.quantile(d, 0.8)], 0); c = c * 255 / max(c[3], 64); rows.append((_len(q['xy']) / ppm, c, tint(c)[0]))
    while rows:                                                                               # (where the line covers most of the pixel: its own colour, or near it)
        w = np.array([r[0] for r in rows]); E = np.array([r[2] for r in rows]); near = np.linalg.norm(E[:, None] - E[None], axis=2) < R('fine_line_ink_de') / 2; g = near[int((near @ w).argmax())]; mid = np.average(np.array([r[1] for r in rows])[g], 0, w[g]); mid[3] = 255; rows = [r for r, k in zip(rows, g) if not k]
        if w[g].sum() >= least and np.linalg.norm(tint(np.vstack([cen, *out])) - tint(mid), axis=1).min() >= R('fine_line_ink_de'): out.append(mid.clip(0, 255).astype(np.float32))
    return out

def grained(s, a, two, K, reg, ppm):
    """How strong a line has to be on every thing to be one: `fine_line_plain`, and on a thing with a grain as much more as it takes to stand out from it -> {thing: strength (px x dE)}, what was found"""
    s = np.where(two | (a == K), 0, s).astype(np.float32); m, ox, oy = ridge(s); br, _ = follow(m, ox, oy, 12.0, 1e9, 2 * R('fine_line_spur_mm') * ppm); by = {}; out = {}; seen = {}
    for q in br: v = reg[q['px'][:, 1], q['px'][:, 0]]; v = v[v > 0]; by.setdefault(int(np.bincount(v).argmax()) if len(v) else 0, []).append((float(np.median(q['m'])), len(q['m'])))
    for on, rows in by.items():
        w = np.repeat([r[0] for r in rows], [r[1] for r in rows]); mid = float(np.median(w)); plain = R('fine_line_plain'); out[on] = max(plain, R('fine_line_out_of_grain') * mid) if mid < plain else plain; seen[on] = (round(len(w) / ppm), round(mid))
    return out, seen

def thinned(br, ppm, shape):
    """Thread is 0.4 mm wide whatever the line in the picture is: where lines of one colour lie so close that the ground between them would close, some of them are left out, the plainest stay. What counts is how
    broad the ground beside a line is (twice the way to the middle of the cell it closes in), not how near the next line comes: lines that meet at a sharp angle, and small scales, are no crowd"""
    at = R('fine_line_apart_mm') * ppm; out = []; r = int(math.ceil(at)); H, W = shape; t = np.arange(1, r + 1, dtype=float)
    for C in sorted({q['c'] for q in br}):
        own = [q for q in br if q['c'] == C]; cnt = np.zeros(shape, np.int16); px = []
        for q in own: x, y = np.round(q['xy']).astype(int).T; i = np.unique(y.clip(0, H - 1) * W + x.clip(0, W - 1)); px.append(i); cnt.ravel()[i] += 1
        for q, i in sorted(zip(own, px), key=lambda v: float(v[0]['m'].sum())):
            p = q['xy']; n = len(p); e = min(n // 4, r)
            if n < 5: out.append(q); continue
            d = ndi.gaussian_filter1d(np.gradient(p, axis=0), 2, axis=0); d /= np.maximum(np.hypot(*d.T), 1e-6)[:, None]; x0, y0 = np.maximum(p.min(0).astype(int) - 2 * r - 2, 0); x1, y1 = p.max(0).astype(int) + 2 * r + 3; w = cnt[y0:y1, x0:x1]
            T = cv2.distanceTransform((w == 0).astype(np.uint8), cv2.DIST_L2, 5); room = []
            for sg in (1, -1): u = p[e:n - e, None] + sg * np.stack([-d[e:n - e, 1], d[e:n - e, 0]], 1)[:, None] * t[None, :, None]; room.append(2 * T[np.round(u[..., 1] - y0).astype(int).clip(0, w.shape[0] - 1), np.round(u[..., 0] - x0).astype(int).clip(0, w.shape[1] - 1)].max(1))
            if (np.minimum(*room) < at).mean() > R('fine_line_close_share'): cnt.ravel()[i] -= 1
            else: out.append(q)
    return out

def _len(p): return float(np.hypot(*np.diff(p, axis=0).T).sum()) if len(p) > 1 else 0.0

def pruned(br, least):
    """Without the hairs of the skeleton: a short branch that hangs on a line by one end"""
    while True:
        deg = {}
        for q in br:
            for n in (q['a'], q['b']): deg[(q['c'], n)] = deg.get((q['c'], n), 0) + 1
        out = [q for q in br if q['a'] < 0 or _len(q['xy']) >= least or not ((deg[(q['c'], q['a'])] == 1) ^ (deg[(q['c'], q['b'])] == 1))]
        if len(out) == len(br): return br
        br = out

def joined(br, l0, M, ppm):
    """Lines that break off and go on: a free end looks ahead for another end, for a line or for an area of its colour -> [dict(c, xy, m)] the bridges"""
    gap, turn = R('fine_line_gap_mm') * ppm, math.cos(math.radians(R('fine_line_gap_turn_deg'))); more = []; H, W = l0.shape
    for C in sorted({q['c'] for q in br}):
        own = [q for q in br if q['c'] == C]; deg = {}
        for q in own:
            for n in (q['a'], q['b']): deg[n] = deg.get(n, 0) + 1
        P = np.vstack([q['xy'] for q in own]); of = np.concatenate([np.full(len(q['xy']), k) for k, q in enumerate(own)]); area = l0 == C; ends = []
        for k, q in enumerate(own):
            if q['a'] < 0: continue
            for e, n in ((0, q['a']), (-1, q['b'])):
                if deg[n] == 1 and _len(q['xy']) >= R('fine_line_spur_mm') * ppm: p = q['xy'] if e == 0 else q['xy'][::-1]; d = p[0] - p[min(7, len(p) - 1)]; ends.append(dict(k=k, p=p[0], d=d / max(np.hypot(*d), 1e-6), m=float(q['m'].mean()), done=False))
        E = np.array([e['p'] for e in ends]).reshape(-1, 2); cand = []
        for i, e in enumerate(ends):
            v = E - e['p']; r = np.hypot(*v.T); ok = (r > 0) & (r <= gap)
            for j in np.flatnonzero(ok):                                                       # another end that looks this way
                u = v[j] / r[j]
                if u @ e['d'] > turn and -u @ ends[j]['d'] > turn and i < j: cand.append((r[j], i, j, E[j]))
            v = P - e['p']; r = np.hypot(*v.T); ok = (r > 1.5) & (r <= gap) & (of != e['k']); ok[ok] = (v[ok] @ e['d']) / r[ok] > turn
            if ok.any(): j = int(np.flatnonzero(ok)[np.argmin(r[ok])]); cand.append((r[j] + 1.0, i, None, P[j]))
            t = np.arange(1, gap + 1)[:, None] * e['d'] + e['p']; x, y = np.round(t).astype(int).T; x, y = x.clip(0, W - 1), y.clip(0, H - 1); g = np.flatnonzero(area[y, x] & (np.arange(len(x)) >= 1))
            if len(g): cand.append((float(g[0] + 1), i, None, t[g[0]]))
        for r, i, j, to in sorted(cand, key=lambda c: c[0]):
            e = ends[i]
            if e['done'] or (j is not None and ends[j]['done']): continue
            n = max(int(r), 2); w = np.linspace(0, 1, n + 1)[:, None]; p = e['p'] * (1 - w) + to * w; x, y = np.round(p).astype(int).T; trace = float(np.median(M[C][y.clip(0, H - 1), x.clip(0, W - 1)][2:-1])) if n > 5 else 0.0      # (what is to be seen between the two ends, not at them)
            if r > R('fine_line_blind_mm') * ppm and trace < R('fine_line_trace') * R('fine_line_seen_px'): continue
            e['done'] = True; more.append(dict(c=C, xy=p, m=np.full(len(p), e['m']), a=-2, b=-2, bridge=True))
            if j is not None: ends[j]['done'] = True
    return more

def nets(br, near=1.6, any_colour=False):
    """Which lines hang together (they touch, in one colour) -> a number per line"""
    from scipy.spatial import cKDTree
    n = len(br); up = list(range(n))
    def top(i):
        while up[i] != i: up[i] = up[up[i]]; i = up[i]
        return i
    for C in ([None] if any_colour and br else {q['c'] for q in br}):
        own = [i for i, q in enumerate(br) if C is None or q['c'] == C]; P = np.vstack([br[i]['xy'] for i in own]); of = np.concatenate([np.full(len(br[i]['xy']), i) for i in own])
        for a, b in cKDTree(P).query_pairs(near):
            if of[a] != of[b]: up[top(int(of[a]))] = top(int(of[b]))
    return [top(i) for i in range(n)]

def lines(X, cen, l0, ppm, more=True):
    """All thin lines of the picture. X: as it came (`mixed`), ppm: its pixels per mm of the finished work; cen: its colours in the same numbers, the paper's last; l0: its map of colours, -1: nothing is sewn
    -> [dict(c, xy (px of X), m (width x share of the colour, px))], D (distance to the solid areas), rough (where a thing has a grain), the colours (with those that only its lines have)"""
    K = len(cen) - 1; live = [c for c in range(K) if (l0 == c).any() or not more]; papers = (255.0, 0.0) if X[..., 3].min() < 254 else (255.0,); L = eye(X, papers); ecen = eye(cen, papers); D = solid(l0, l0 >= 0, K); a, b, two = beside(D, K); lo, hi = R('fine_line_seen_px'), R('fine_line_sure_px'); found = []; tabs = {}; M = {}; base = 0
    need = apart(L, eye(blend(X, cen[a], cen[b]), papers)).astype(np.float32); at = np.nonzero(need > 3); sub = [q[at] for q in (X, L, cen[a], cen[b], two)]      # (all but these pixels are plain blends of the areas beside them)
    for C in live:
        con = apart(ecen[a], ecen[C]).astype(np.float32); v, rest, left = amount(*sub, cen[C], papers); ok = (a[at] != C) & (b[at] != C) & (con[at] > R('fine_line_contrast_de')) & (rest <= np.maximum(8, R('fine_line_rest') * v * con[at])); e = np.zeros(need.shape, np.float32); e[at] = v * ok; left_ = need.copy(); left_[at] = left
        m, ox, oy = ridge(e); tabs[C] = (need, left_, con); M[C] = m; br, nd = follow(m, ox, oy, lo, hi, 2 * R('fine_line_spur_mm') * ppm)
        for q in br: q.update(c=C, a=q['a'] + base if q['a'] >= 0 else -1, b=q['b'] + base if q['b'] >= 0 else -1); found.append(q)
        base += len(nd)
    N = np.argmin(D, 0); reg = np.zeros(N.shape, np.int32); up = 0
    for c in range(K): cc, n = ndi.label(N == c, _K3); reg[cc > 0] = cc[cc > 0] + up; up += n      # the things: the areas with the lines on them given to them
    least, seen = grained(apart(L, ecen[a]), a, two, K, reg, ppm); rough = np.isin(reg, [k for k, v in least.items() if v > R('fine_line_plain') and k]); br = on_what(pruned(tinted(coloured(found, tabs), a, b, two, cen), R('fine_line_spur_mm') * ppm), reg)
    for q in br: q['s'] = float(np.median(tabs[q['c']][2][q['px'][:, 1], q['px'][:, 0]]) * np.median(q['m']))
    br = alike(tails(once([q for q in br if q['plain'] and q['s'] >= least.get(q['on'], R('fine_line_plain'))], N.shape), D, l0)); ink = own_ink(br, X, L, a, b, cen, ecen, ppm) if more else []
    if ink: del tabs, M, D, sub; return lines(X, np.vstack([cen[:-1], *[i[None] for i in ink], cen[-1:]]), l0, ppm, False)
    br = thinned(one_pen(br, l0, ppm), ppm, N.shape); br = br + (joined(br, l0, M, ppm) if br else [])
    if os.environ.get('FINE_DEBUG'): print('things: (mm of lines to be seen, their strength) needed:', {k: (*v, round(least[k])) for k, v in sorted(seen.items(), key=lambda t: -t[1][0])[:12]})
    if not br: return [], D, rough, cen
    net = nets(br); long_ = {}; to = {}; full = {}
    for q, n in zip(br, net): long_[n] = long_.get(n, 0.0) + _len(q['xy']); full[n] = full.get(n, 0.0) + float(q['m'].sum()); x, y = np.round(q['xy']).astype(int).T; to[n] = to.get(n, False) or bool((D[q['c']][y.clip(0, D.shape[1] - 1), x.clip(0, D.shape[2] - 1)] <= 3.5).any())
    out = []
    for q, n in zip(br, net):
        if long_[n] < R('fine_line_length_mm') * ppm or full[n] < R('fine_line_ink_mm2') * ppm ** 2 * (0.5 if to[n] else 1): continue
        q['net'] = n; q['xy'] = smooth(q['xy'], 1.5, q['a'] == -1); out.append(q)
    return out, D, rough, cen

def lay(lbl, found, D, rough, ppm):
    """The lines drawn into the map (10 px per mm) -> map, mm of lines per colour"""
    K = len(D) - 1; out = lbl.astype(np.int32); k = PPM / ppm; zone = np.zeros(lbl.shape, np.uint8); ink = np.zeros(lbl.shape, np.uint8); mm = {}; least = R('fine_line_mm')
    for q in sorted(found, key=lambda q: float(q['m'].mean())):
        p = (q['xy'] + 0.5) * k - 0.5; w = np.clip(ndi.uniform_filter1d(q['m'], 5) / ppm, least, 2 * least) * PPM; pts = np.round(p * 16).astype(int); mm[q['c']] = mm.get(q['c'], 0.0) + _len(q['xy']) / ppm
        t = np.round((w[1:] + w[:-1]) / 2).astype(int); cut = np.concatenate([[0], np.flatnonzero(np.diff(t)) + 1, [len(t)]])
        for i, j in zip(cut[:-1], cut[1:]):
            cv2.polylines(out, [pts[i:j + 1].reshape(-1, 1, 2)], False, int(q['c']), int(t[i]), cv2.LINE_8, 4); cv2.polylines(ink, [pts[i:j + 1].reshape(-1, 1, 2)], False, 1, int(t[i]), cv2.LINE_8, 4); cv2.polylines(zone, [pts[i:j + 1].reshape(-1, 1, 2)], False, 1, int(t[i] + 2 * round(1.5 * k)), cv2.LINE_8, 4)
    near = cv2.resize(np.argmin(D, 0).astype(np.uint8), (lbl.shape[1], lbl.shape[0]), interpolation=cv2.INTER_NEAREST).astype(np.int32); near[near == K] = -1; line, ink = zone > 0, ink > 0; rough = cv2.resize(rough.astype(np.uint8), (lbl.shape[1], lbl.shape[0]), interpolation=cv2.INTER_NEAREST) > 0
    for c in range(-1, K):                                                                # crumbs beside a line
        m = out == c; cc, n = ndi.label(m, _K3)
        if not n: continue
        size = np.bincount(cc.ravel(), minlength=n + 1); part = np.bincount(cc.ravel(), weights=(line & m).ravel(), minlength=n + 1); bad = (part >= 0.8 * size) & (np.bincount(cc.ravel(), weights=(ink & m).ravel(), minlength=n + 1) == 0); bad[0] = False; q = bad[cc] & (near != c); out[q] = near[q]
    for c in range(K):                                                                    # dots and dashes of lines that are not followed
        m = out == c; cc, n = ndi.label(m, _K3)
        if not n: continue
        size = np.bincount(cc.ravel(), minlength=n + 1); hold = np.bincount(cc.ravel(), weights=(ink & m).ravel(), minlength=n + 1) > 0; wide = np.zeros(n + 1); wide[1:] = 2 * ndi.maximum(cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5), cc, range(1, n + 1))
        thin = max(R('fine_line_dash_mm') * PPM, 2.2 * k); on = np.bincount(cc.ravel(), weights=(rough & m).ravel(), minlength=n + 1) > 0.5 * size      # (on a thing with a grain: its hairs, up to twice as wide)
        bad = ~hold & (wide <= np.where(on, 2 * thin, thin)) & (size >= 3 * np.maximum(wide, 1) ** 2); bad[0] = False; q = bad[cc] & (near != c); out[q] = near[q]
    return out, {c: round(v, 1) for c, v in mm.items()}

def read(bgr, alpha, lbl, cen, ppm0, paper=None):
    """The map of colours with its thin lines whole. bgr, alpha (None: no transparent places): the picture as it came, ppm0 pixels per mm of the finished work; lbl: its map (10 px per mm, -1: nothing is sewn), cen: its colours (Lab), paper: that of the paper
    -> map, {colour: mm of thin lines}, the colours (Lab; those that only the thin lines have at the end)"""
    z = min(1.0, R('fine_line_read_ppm') / ppm0); X = mixed(bgr, alpha if paper is None else None); cloth = np.zeros((1, 4), np.float32) if paper is None else solid_bgr(paper); K = len(cen)
    if z < 1: X = cv2.resize(X, None, fx=z, fy=z, interpolation=cv2.INTER_AREA)
    l0 = cv2.resize(lbl.astype(np.float32), (X.shape[1], X.shape[0]), interpolation=cv2.INTER_NEAREST).astype(np.int32); found, D, rough, c4 = lines(X, np.vstack([solid_bgr(cen), cloth]), l0, ppm0 * z)
    m, mm = lay(lbl, found, D, rough, ppm0 * z); own = [c for c in range(K, len(c4) - 1) if c in mm]      # (a colour that was added and is used by no line is none)
    if not own: return m, mm, cen
    to = np.arange(len(c4) + 1); to[own] = K + np.arange(len(own)); to[-1] = -1; return to[m], {int(to[c]): v for c, v in mm.items()}, np.vstack([cen, eye(c4[own], (255.0,))[:, 0]]).astype(np.float32)
