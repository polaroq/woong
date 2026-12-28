"""Where in the picture is lettering? - the shapes that stand together on one line, and that line.

Lettering is not read from the whole picture. The flat shapes are there already, so shapes of one colour and alike in height that stand one after the
other - on a ring round the middle of a badge, on a straight line, on any arc - are taken as a candidate, rolled out straight as black on white, and
read (read.py). What nobody can read is a drawing and stays one.

candidates(...)   groups of shapes that could be a line of lettering
lines_of(P)       the lines a group of shapes could stand on (level, slanted, round the badge, any arc)
strip(...)        a group rolled out along such a line; back from there with uv()
cells(...)        a line and its text -> which shape is which character
A line g: dict(type='line', th) | dict(type='arc', cx, cy, rm, f0, up); up: the tops of the letters point away from the middle"""
import math, numpy as np, cv2
from scipy.optimize import minimize

def uv(p, g):
    """Points of the picture -> along the line, and down from its top edge (picture pixels; along: at half the height of the letters)"""
    x, y = p[:, 0].astype(float), p[:, 1].astype(float)
    if g['type'] == 'line': c, s = math.cos(g['th']), math.sin(g['th']); return x * c + y * s, -x * s + y * c
    dx, dy = x - g['cx'], y - g['cy']; r = np.hypot(dx, dy); f = np.arctan2(dx, -dy if g['up'] else dy); return ((f - g['f0'] + np.pi) % (2 * np.pi) - np.pi) * g['rm'], (-r if g['up'] else r)

def xy(u, v, g):
    if g['type'] == 'line': c, s = math.cos(g['th']), math.sin(g['th']); return u * c - v * s, u * s + v * c
    f = u / g['rm'] + g['f0']; r = -v if g['up'] else v; return g['cx'] + r * np.sin(f), g['cy'] - r * np.cos(f) if g['up'] else g['cy'] + r * np.cos(f)

def lean(u, g):
    """How far a letter standing at u leans clockwise (degrees)"""
    return math.degrees(g['th']) if g['type'] == 'line' else math.degrees(u / g['rm'] + g['f0']) * (1 if g['up'] else -1)

def circle(P, cx, cy, up):
    dx, dy = P[:, 0] - cx, P[:, 1] - cy; r = np.hypot(dx, dy); f = np.arctan2(dx, -dy if up else dy); return dict(type='arc', cx=float(cx), cy=float(cy), up=up, rm=float((r.min() + r.max()) / 2), f0=float(math.atan2(np.sin(f).mean(), np.cos(f).mean())))

def disc_of(art):
    """The middle and radius of a round drawing (a badge) | None"""
    ys, xs = np.nonzero(art)
    if not len(ys): return None
    h = cv2.convexHull(np.stack([xs, ys], 1).astype(np.float32)); (cx, cy), r = cv2.minEnclosingCircle(h); return (cx, cy, r) if cv2.contourArea(h) > 0.86 * math.pi * r * r else None

def lines_of(P, disc=None, free=False):
    """The lines that shapes (P: their points) could stand on: level, along the thinnest band that holds them, round the middle of a badge; free: only the rings
    round any other middle"""
    P = P.astype(float); out = [] if free else [dict(type='line', th=0.0)]; hull = cv2.convexHull(P.astype(np.float32))[:, 0]; wide = lambda t: float(np.ptp(-hull[:, 0] * math.sin(t) + hull[:, 1] * math.cos(t)))
    b, t = min((wide(t), t) for t in np.radians(np.arange(-60, 61, 1.0))); L = float(np.ptp(hull @ np.array([math.cos(t), math.sin(t)])))
    if not free and abs(t) > math.radians(3) and L > 1.25 * b: out.append(dict(type='line', th=float(t)))
    if not free and disc is not None and np.hypot(P[:, 0].mean() - disc[0], P[:, 1].mean() - disc[1]) > 0.35 * disc[2]: out += [circle(P, disc[0], disc[1], u) for u in (True, False)]
    if free and len(hull) > 5:                                       # any other ring: the thinnest that holds all of it
        c = P.mean(0); ext = max(np.ptp(P[:, 0]), np.ptp(P[:, 1])); S = P[np.random.default_rng(0).choice(len(P), min(len(P), 1200), replace=False)]
        def cost(q): r = np.hypot(S[:, 0] - q[0], S[:, 1] - q[1]); lo, hi = np.partition(r, (5, len(r) - 6))[[5, len(r) - 6]]; return hi - lo
        z = min((minimize(cost, c + R_ * np.array([math.cos(a), math.sin(a)]), method='Nelder-Mead', options=dict(maxiter=90, xatol=1, fatol=0.3)) for a in np.radians(np.arange(0, 360, 60)) for R_ in (0.7 * ext, 1.6 * ext)), key=lambda m: m.fun)
        if np.hypot(*(c - z.x)) < 6 * ext and z.fun < 0.93 * b: out += [circle(P, z.x[0], z.x[1], u) for u in (True, False)]
    return out

def strip(mask, g, h=96, pad=0.16):
    """mask (bool) rolled out along the line -> grey picture h high, letters black on white, and what is needed to go back"""
    ys, xs = np.nonzero(mask); u, v = uv(np.stack([xs, ys], 1), g); u0, u1, v0, v1 = u.min(), u.max(), v.min(), v.max(); s = max(v1 - v0, 1.0) * (1 + 2 * pad) / h; top = v0 - pad * (v1 - v0); left = u0 - 0.35 * (v1 - v0); w = int(min(math.ceil((u1 - u0 + 0.7 * (v1 - v0)) / s), 40 * h))
    U, V = np.meshgrid(left + (np.arange(w) + 0.5) * s, top + (np.arange(h) + 0.5) * s); X, Y = xy(U, V, g); m = mask.astype(np.uint8) * 255; m = cv2.GaussianBlur(m, (0, 0), 0.45 * s) if s > 1.2 else m
    return 255 - cv2.remap(m, X.astype(np.float32), Y.astype(np.float32), cv2.INTER_LINEAR, borderValue=0), dict(left=left, top=top, s=s)

def unhollow(mask):
    """Letters drawn only by their outline -> their bodies | None if they are not"""
    cs, hi = cv2.findContours(mask.astype(np.uint8), cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
    if hi is None: return None
    def deep(i):
        d = 0
        while hi[0][i][3] >= 0: i = hi[0][i][3]; d += 1
        return d
    D = [deep(i) for i in range(len(cs))]; out = np.zeros(mask.shape, np.uint8)
    for d, i in sorted(zip(D, range(len(cs)))): cv2.drawContours(out, cs, i, 0 if d % 4 == 3 else 1, -1)
    return out > 0 if out.sum() > 1.6 * mask.sum() else None

# ------------------------------------------------------------------ groups of shapes
def shapes_of(m, ppm, least=0.4, most=0.55):
    """The connected shapes of one colour that could be (parts of) letters -> [dict(i, x0, y0, x1, y1, area)], label map"""
    n, lb, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8); big = most * max(m.shape); return [dict(i=i, x0=int(x), y0=int(y), x1=int(x + w), y1=int(y + h), area=int(a)) for i, (x, y, w, h, a) in enumerate(st) if i and a >= least * ppm * ppm and max(w, h) <= big], lb

def _along(it, wrap=None, hmin=20.0, over=0.22, gap=1.1, like=0.0):
    """it: shapes with u0, u1 (along) and v0, v1 (across) -> sets of shapes that stand one after the other in a band as high as one of them; like: only those that are at least so high themselves, as a share of
    it (letters between the scales of a snake)"""
    out = set()
    for s in it:
        h = s['v1'] - s['v0']
        if h < hmin: continue
        mem = [o for o in it if o['v0'] > s['v0'] - over * h and o['v1'] < s['v1'] + over * h and o['v1'] - o['v0'] >= like * h]; mid = lambda o: (o['u0'] + o['u1']) / 2; d = (lambda a: (a + wrap / 2) % wrap - wrap / 2) if wrap else (lambda a: a); mem.sort(key=lambda o: d(mid(o) - mid(s))); k = next(j for j, o in enumerate(mem) if o['i'] == s['i']); got = {s['i']}
        for way in (1, -1):
            j = k; far = s['u1'] if way > 0 else s['u0']
            while 0 <= j + way < len(mem):
                o = mem[j + way]; g = d(o['u0'] - far) if way > 0 else d(far - o['u1'])
                if g > gap * h: break
                j += way; got.add(o['i']); far = o['u1'] if way > 0 else o['u0']
        if len(got) >= 2: out.add(frozenset(got))
    return out

def _heaps(it, lb, ppm):
    """Shapes that lie close together, whatever their height (the parts of Hangul, kana and kanji): near means less than a share of the size of what has gathered so far"""
    n = len(it); out = set()
    if not 2 <= n <= 160: return out
    from scipy.spatial import cKDTree
    B = []
    for o in it:
        q = (lb[o['y0']:o['y1'], o['x0']:o['x1']] == o['i']).astype(np.uint8); cs, _ = cv2.findContours(q, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); p = max(cs, key=len)[:, 0][::2] + np.array([o['x0'], o['y0']]); B.append(p)
    T = [cKDTree(b) for b in B]; D = np.full((n, n), np.inf)
    for a in range(n):
        for b in range(a):
            q = max(max(it[a]['x0'] - it[b]['x1'], it[b]['x0'] - it[a]['x1']), max(it[a]['y0'] - it[b]['y1'], it[b]['y0'] - it[a]['y1']))
            if q < 15 * ppm: D[a, b] = D[b, a] = float(T[a].query(B[b])[0].min())
    size = np.array([max(o['x1'] - o['x0'], o['y1'] - o['y0']) for o in it], float)
    for share in (0.35, 0.6, 1.0):
        lab = list(range(n))
        for a in range(n):
            for b in range(a):
                if D[a, b] <= share * min(max(size[a], size[b]), 2.5 * min(size[a], size[b])) and lab[a] != lab[b]: x, y = lab[a], lab[b]; lab = [y if v == x else v for v in lab]
        for v in set(lab):
            g = frozenset(it[i]['i'] for i in range(n) if lab[i] == v)
            if len(g) >= 2: out.add(g)
    return out

def candidates(m, ppm, disc=None, hmin=2.0, alone=False):
    """Groups of shapes of one colour that could be a line of lettering -> [(set of labels, label map)]. alone: the picture has only this colour - it may be nothing but lettering"""
    it, lb = shapes_of(m, ppm, most=1.0 if alone else 0.55); sets = {frozenset(o['i'] for o in it)} if alone and it else set()
    if len(it) < 2: return [g for g in sets], lb
    for k in (0.0, 0.6): sets |= _along([dict(o, u0=o['x0'], u1=o['x1'], v0=o['y0'], v1=o['y1']) for o in it], None, hmin * ppm, like=k)
    if disc is not None:
        cx, cy, r = disc; Z = []; rm = 0.75 * r
        for o in it:
            ys, xs = np.nonzero(lb[o['y0']:o['y1'], o['x0']:o['x1']] == o['i']); dx, dy = xs + o['x0'] - cx, ys + o['y0'] - cy; d = np.hypot(dx, dy); f = np.arctan2(dx, -dy); c = math.atan2(np.sin(f).mean(), np.cos(f).mean()); q = (f - c + np.pi) % (2 * np.pi) - np.pi; k = float((d.min() + d.max()) / 2) / rm      # (along: at this shape's own radius)
            Z.append(dict(o, v0=float(d.min()), v1=float(d.max()), u0=(c + q.min()) * rm, u1=(c + q.max()) * rm))
        for k in (0.0, 0.6): sets |= _along(Z, 2 * math.pi * rm, hmin * ppm, like=k)
    sets |= _heaps(it, lb, ppm); return sorted(sets, key=lambda g: (-len(g), sorted(g))), lb

# ------------------------------------------------------------------ which shape is which character
WIDE = dict(zip('ijlI1!.,:;\'|', [.28] * 12)) | dict(zip('ftrJ-"()', [.38] * 8)) | dict(zip('mwMW@%', [.88] * 6)) | {'&': .72}
def width(c):
    """How wide a character usually is, for its height"""
    return WIDE.get(c, 0.95 if ord(c) > 0x2E7F else 0.63 if c.isupper() or c.isdigit() else 0.55)

def cells(st, text):
    """st: a line rolled out, black on white. -> one mask (of the strip) per character: cut where there is little ink and where the usual widths put it; a shape goes whole to the character that holds most of it"""
    ink = st < 155; col = ink.sum(0).astype(float); xs = np.flatnonzero(col); n = len(text)
    if n == 1: return [ink]
    x0, x1 = xs[0], xs[-1] + 1; w = np.array([width(c) for c in text]); W = x1 - x0; hgt = max(1, ink.any(1).sum()); c = np.append(col[x0:x1], 0) / hgt; full = c[:W] > 0; at = np.arange(W + 1)
    nxt = np.append(np.minimum.accumulate(np.where(full, at[:W], W)[::-1])[::-1], W); last = np.append(-1, np.maximum.accumulate(np.where(full, at[:W], -1)))      # the first ink from here on, the last ink before here: a space between two words is nobody's width
    gap = np.diff(np.flatnonzero(full)) - 1; Wi = W - np.maximum(gap - 0.12 * hgt, 0).sum(); E = w / w.sum() * Wi; avg = W / n
    cost = np.full((n + 1, W + 1), 1e9); back = np.zeros((n + 1, W + 1), int); cost[0, 0] = 0
    for i in range(1, n + 1):
        e = E[i - 1]
        for x in ((W,) if i == n else range(1, W)):
            a = max(0, int(x - 2.2 * e - 0.3 * avg - gap.max(initial=0))); b = max(a, int(x - 0.35 * e)); wide = last[x] + 1 - nxt[a:b + 1]; p = cost[i - 1, a:b + 1] + np.where(wide > 0, 1.2 * (wide / e - 1) ** 2, 1e6)
            if len(p): j = int(p.argmin()); cost[i, x] = p[j] + (0 if i == n else 3.0 * c[x]); back[i, x] = a + j
    cut = [W]
    for i in range(n, 0, -1): cut.append(back[i, cut[-1]])
    cut = np.array(cut[::-1]) + x0; k, lb = cv2.connectedComponents(ink.astype(np.uint8), connectivity=8); of = np.clip(np.searchsorted(cut, np.arange(st.shape[1]), side='right') - 1, 0, n - 1); out = [np.zeros(st.shape, bool) for _ in text]
    for q in range(1, k):
        ys, xx = np.nonzero(lb == q); b = np.bincount(of[xx], minlength=n); t = int(b.argmax())
        if b[t] > 0.8 * b.sum(): out[t][ys, xx] = True
        else:                                                        # letters that touch are cut apart
            for t in np.flatnonzero(b): s = of[xx] == t; out[t][ys[s], xx[s]] = True
    return out

def claimed(lb, ids, g, back, places, h=96):
    """The shapes a reading has a character for: those that stand at the place of one (places: along the strip). What nothing stands for - a star, a dot at the end of the line - is an ornament"""
    keep = set(); H = h / (1 + 2 * 0.16)
    for i in ids:
        ys, xs = np.nonzero(lb == i); u, _ = uv(np.stack([xs, ys], 1), g); a, b = (u.min() - back['left']) / back['s'], (u.max() - back['left']) / back['s']
        if any(a - 0.35 * H <= x <= b + 0.35 * H for x in places): keep.add(i)
    return frozenset(keep)

def apart(a, b):
    """How far two masks are from each other (px)"""
    ys, xs = np.nonzero(b); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; p = np.argwhere(a); q = (p[:, 0] >= y0 - 400) & (p[:, 0] < y1 + 400) & (p[:, 1] >= x0 - 400) & (p[:, 1] < x1 + 400); p = p[q]
    if not len(p): return float('inf')
    Y0, X0 = max(min(p[:, 0].min(), y0), 0), max(min(p[:, 1].min(), x0), 0); Y1, X1 = max(p[:, 0].max() + 1, y1), max(p[:, 1].max() + 1, x1); d = cv2.distanceTransform((~b[Y0:Y1, X0:X1]).astype(np.uint8), cv2.DIST_L2, 3); return float(d[p[:, 0] - Y0, p[:, 1] - X0].min())

def split(mask, g, st, back, text):
    """Which part of the picture's mask is which character -> [(ys, xs) | None], how far each leans (degrees)"""
    cs = cells(st, text); ys, xs = np.nonzero(mask); u, v = uv(np.stack([xs, ys], 1), g); a = np.clip(((u - back['left']) / back['s']).astype(int), 0, st.shape[1] - 1); b = np.clip(((v - back['top']) / back['s']).astype(int), 0, st.shape[0] - 1)
    S = np.stack(cs); N = np.stack([cv2.dilate(c.astype(np.uint8), np.ones((3, 3), np.uint8)) for c in cs]); own = N[:, b, a] * 1 + S[:, b, a] * 2; who = own.argmax(0); who[own.max(0) == 0] = -1; out = []; turn = []
    for k in range(len(cs)):
        q = who == k; out.append((ys[q], xs[q]) if q.sum() >= 20 else None); turn.append(lean((u[q].min() + u[q].max()) / 2, g) if q.any() else 0.0)
    return out, turn
