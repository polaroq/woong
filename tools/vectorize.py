"""Turn any flat-colour picture into clean, stacked vector layers (SVG).

usage: python vectorize.py <image> <out_dir> [--mm 100] [--colors 10]

Steps (none of them know what the picture shows):
  1. scale to 10 px per mm of the finished size, find the background
  2. reduce to a few flat colours and remove anti-alias fringes and specks
  3. order the colours bottom to top (broad areas first, thin line colours last) — a placeholder rule;
     this is the step the judgment layer is meant to replace
  4. trace every colour as smooth curves; each layer tucks 0.3 mm under the layers above it
Writes <out_dir>/layers.svg, labels.png, report.json."""
import argparse, json, os, time
import numpy as np, cv2, potrace
from scipy import ndimage as ndi
import finelines as FL

PPM = 10                    # px per mm
TUCK_MM, SPECK_MM2, MERGE_DE = 0.3, 0.6, 12.0
MIN_AREA_MM2 = 1.0          # a colour covering less than this cannot be sewn as its own layer
ACCENT_DE, MIX_PENALTY = 22.0, 4.0
READ_PX = 2000              # the colours of a picture are read from it as it came, reduced only if its longer side has more pixels than this
TRUE = np.array([100 / 255, 1, 1], np.float32)      # OpenCV writes the lightness of a colour as 0-255 for bytes: times this, the three numbers are CIELAB
RULES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rules.json')))
def R(k): return RULES[k]['value']

def seam(c, out, px_mm=0.0):
    """A drawing that was cut out of white paper keeps a seam of that paper, a pixel or two wide, round everything that ends at the cut (white, or what lies between white and the colour beside it). It is no line of the
    drawing: it gets the colour that lies inside it. c: the picture; out: 0 where it is solid (else the distance to that); px_mm: size of a pixel in mm. A white line or a white ground that really is drawn there is
    wider, or goes on inside"""
    deep = cv2.distanceTransform(np.pad(out == 0, 1).astype(np.uint8), cv2.DIST_L2, 5)[1:-1, 1:-1]; n = 2.5 if px_mm <= 0 else min(2.5, max(1.0, 0.3 / px_mm)); rim = (deep > 0) & (deep <= n); core = deep > n
    if not rim.any() or not core.any(): return c
    far, (iy, ix) = ndi.distance_transform_edt(~core, return_indices=True); ys, xs = np.nonzero(rim & (far <= n + 1.5)); lab = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(np.float32); X, I = lab[ys, xs], lab[iy[ys, xs], ix[ys, xs]]
    W = np.array([255, 128, 128], np.float32) - I; L2 = np.maximum((W ** 2).sum(1), 1e-6); t = ((X - I) * W).sum(1) / L2; off = np.linalg.norm(X - I - t[:, None] * W, axis=1); far_ = L2 > 40 ** 2
    light = far_ & (deep[ys, xs] <= 1.5) & (t > 0.7); paper = light & (off < 6)      # (a light line that is drawn along the edge - cream, gold - has a colour of its own; paper is plain white)
    if paper.sum() < max(20, 0.01 * len(ys)) or paper.sum() < 0.8 * light.sum(): return c
    k = far_ & (t > 0.15) & (off < 12); c = c.copy(); c[ys[k], xs[k]] = c[iy[ys[k], xs[k]], ix[ys[k], xs[k]]]; return c

WHOLE = set()      # pictures whose plain ground is sewn too and is not the cloth (the judge's word: "cloth": "none")

def load(path, mm=None):
    """-> picture at 10 px/mm, art mask, how many source pixels one millimetre had, and (pictures without transparency only)
    the art mask with enclosed background-coloured areas taken out. mm None: the picture as it came (at most READ_PX px long)"""
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if im.ndim == 2: im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    # Transparent places are cloth, however small they are next to the picture (the rounded corners of a square badge); a stray transparent pixel or two at the rim do not make a picture transparent. What colour a
    # transparent pixel would have is chance (mostly black): it gets that of the drawing next to it, or enlarging the picture would mix it into the drawing's edge
    clear = im[:, :, 3] < 128 if im.shape[2] == 4 else None; cut = clear is not None and bool(cv2.erode(clear.astype(np.uint8), np.ones((5, 5), np.uint8), borderType=cv2.BORDER_CONSTANT, borderValue=1).any()) and int((im[:, :, 3] < 8).sum()) >= 25      # (nothing in it is really clear: only the noise of a badly saved picture)
    # (and what colour a half transparent one has is that of the ground the drawing was once cut out of, white mostly: a white seam round a black ring. It gets that of the full pixel next to it)
    if cut and not clear.all():
        A = im[:, :, 3]; c = im[:, :, :3].copy(); d, (jy, jx) = ndi.distance_transform_edt(A < 0.8 * np.median(A[~clear]), return_indices=True); soft = (A >= 8) & (d > 0) & (d <= 3) & (ndi.distance_transform_edt(A >= 8) <= 3)      # (at the cut only: glass and shine inside the drawing are half transparent too)
        c[soft] = im[jy[soft], jx[soft], :3]
        c = seam(c, d, mm / max(im.shape[:2]) if mm else 0.0); iy, ix = ndi.distance_transform_edt(A < 8, return_distances=False, return_indices=True); im = np.dstack([c[iy, ix], A])
    s = mm * PPM / max(im.shape[:2]) if mm else min(1.0, READ_PX / max(im.shape[:2]))
    if s != 1:
        big = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
        if s > 1:                                                  # enlarging swings over at every edge and makes tones that are nowhere in the picture (a black darker than its black): no pixel leaves what its surroundings in the picture hold
            n3 = np.ones((3, 3), np.uint8); at = dict(dsize=(big.shape[1], big.shape[0]), interpolation=cv2.INTER_NEAREST); big = np.clip(big, cv2.resize(cv2.erode(im, n3), **at), cv2.resize(cv2.dilate(im, n3), **at))
        im = big
    bgr = im[:, :, :3]
    if cut: return bgr, im[:, :, 3] >= 128, PPM / s, None
    if os.path.abspath(path) in WHOLE: return bgr, np.ones(bgr.shape[:2], bool), PPM / s, None
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32)
    border = np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]); ref = np.median(border, 0)
    near = np.linalg.norm(lab - ref, axis=2) < 14
    cc, _ = ndi.label(near); edge = np.unique(np.concatenate([cc[0], cc[-1], cc[:, 0], cc[:, -1]]))
    return bgr, ~np.isin(cc, edge[edge > 0]), PPM / s, (~near, ref)  # background = border-connected border colour;
                                                                   # last value = (art without any background-coloured pixel, paper colour)

def clear_at(path, b):
    """How much of every pixel of the picture is there (0 clear, 255 full), in the size of b; None: the picture has no transparent places"""
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED); return cv2.resize(im[:, :, 3], (b.shape[1], b.shape[0]), interpolation=cv2.INTER_AREA) if im.ndim == 3 and im.shape[2] == 4 else None

def flat_mask(lab, fg, src_ppm):
    """Pixels whose surroundings are one colour. Edges are blends of two colours and must not vote for the palette;
    the blend is wider when the source was small and had to be enlarged."""
    w = 3 + 2 * int(np.ceil(max(PPM / src_ppm - 1, 0))); ker = np.ones((w, w), np.uint8)
    rng = np.linalg.norm(cv2.dilate(lab, ker) - cv2.erode(lab, ker), axis=2)
    return (rng < 8) & (cv2.erode(fg.astype(np.uint8), ker) > 0), w

def nearest(px, cen):
    f = lambda q: np.argmin(((q[:, None, :] - cen[None]) ** 2).sum(2), 1)
    return f(px) if len(px) < 4e5 else np.concatenate([f(ch) for ch in np.array_split(px, 40)])

def palette(bgr, fg, k, ppm, paper=None):
    """The colours of a picture, read from the picture as it came (load(path)), so that they are the same whatever size it is
    sewn at; ppm: how many of its pixels one millimetre of the finished work has (only for what is too small to be sewn)
    -> the colours (Lab)"""
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32); flat, _ = flat_mask(lab, fg, PPM)
    if flat.sum() < 0.15 * fg.sum(): flat = fg.copy()              # textured picture, or nothing but thin lines: no flat areas to trust
    px = lab[flat]; rng = np.random.default_rng(0); sample = px[rng.choice(len(px), min(len(px), 60000), replace=False)]
    cv2.setRNGSeed(0); _, _, cen = cv2.kmeans(sample, min(k, len(sample)), None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 40, 0.5), 3, cv2.KMEANS_PP_CENTERS)
    while True:                                                    # merge look-alike colours, drop ones too small to sew
        a = nearest(px, cen); area = np.bincount(a, minlength=len(cen)) / ppm ** 2
        d = np.linalg.norm(cen[:, None] - cen[None], axis=2) + np.eye(len(cen)) * 1e9
        i, j = np.unravel_index(np.argmin(d), d.shape)
        if d[i, j] < MERGE_DE and len(cen) > 1:
            cen[i] = (cen[i] * area[i] + cen[j] * area[j]) / max(area[i] + area[j], 1e-9); cen = np.delete(cen, j, 0); continue
        if area.min() < MIN_AREA_MM2 and len(cen) > 1: cen = np.delete(cen, int(np.argmin(area)), 0); continue
        break
    for _ in range(6):                                             # a small accent colour the clustering passed over still gets its own layer
        far = np.zeros(fg.shape, bool); far[flat] = np.linalg.norm(px - cen[nearest(px, cen)], axis=1) > ACCENT_DE
        cc, n = ndi.label(far)
        if not n: break
        size = ndi.sum(far, cc, range(1, n + 1)); big = int(np.argmax(size)) + 1
        if size[big - 1] < MIN_AREA_MM2 * ppm ** 2: break
        cen = np.vstack([cen, lab[cc == big].mean(0)])
    return unmixed(bgr, fg, drawn_tones(lab, flat, cen, ppm), ppm, paper)

def tones(Z, least, most=8):
    """The colours that many of these pixels (CIELAB) have almost exactly, the most frequent first; least: the share of the pixels a tone must have -> [colour]"""
    near = R('tone_even_de'); rest = Z[::max(1, len(Z) // 200000)]; least = max(least * len(rest), 20); out = []
    while len(rest) >= least and len(out) < most:
        b = np.round(rest / near).astype(np.int64) + 200; u, m = np.unique((b[:, 0] * 1000 + b[:, 1]) * 1000 + b[:, 2], return_counts=True); k = int(u[np.argmax(m)]); c = (np.array([k // 1000000, k // 1000 % 1000, k % 1000], np.float32) - 200) * near; at = None
        for _ in range(4):
            at = np.linalg.norm(rest - c, axis=1) <= near
            if at.any(): c = rest[at].mean(0)
        if at.sum() < least: break
        out.append(c); rest = rest[np.linalg.norm(rest - c, axis=1) > near]
    return out

def two_drawn(Z, at, t, u, shape, ppm):
    """Are these two tones of a drawing, side by side? Z: colours (CIELAB) of the flat pixels, at: where they are (flat index), t, u: the two tones. In a drawing there is nothing between the two but the edge itself: hardly
    a pixel is of a colour half-way from one to the other, and the two meet at an edge. Where a colour wanders - painted paper, a gradient, the noise of a compressed picture - most of the pixels are half-way."""
    d = u - t; D = float(d @ d)
    if D < R('tone_apart_de') ** 2: return False
    x = (Z - t) @ d / D; near = np.linalg.norm(Z - t - np.clip(x, 0, 1)[:, None] * d, axis=1) <= 2 * R('tone_even_de'); a, b, mid = near & (x < 0.25), near & (x > 0.75), near & (x >= 0.3) & (x <= 0.7)
    if mid.sum() > R('tone_between_share') * min(a.sum(), b.sum()): return False
    A, B = np.zeros(shape, np.uint8), np.zeros(shape, np.uint8); A.ravel()[at[a]] = 1; B.ravel()[at[b]] = 1; k3 = np.ones((3, 3), np.uint8); r = max(1, int(round(R('tone_speck_mm') * ppm))); o = np.ones((2 * r + 1, 2 * r + 1), np.uint8)
    A, B = cv2.morphologyEx(A, cv2.MORPH_OPEN, o), cv2.morphologyEx(B, cv2.MORPH_OPEN, o)      # (areas, not specks of the one tone in the other)
    rim = (A > 0) & (cv2.erode(A, k3) == 0); return bool((rim & (cv2.dilate(B, k3, iterations=5) > 0)).sum() >= R('tone_border_mm') * ppm)

def drawn_tones(lab, flat, cen, ppm):
    """The clustering knows how far apart two colours are, not what they do in the picture: the lighter slats of a sledge, the gleam on a glass, the shaded side of a face are close to the tone beside them, and it takes both for
    one. Where they are two drawn tones (two_drawn) each of them is a colour of the picture. -> cen with them"""
    at = np.flatnonzero(flat); Z = lab.reshape(-1, 3)[at]; a = nearest(Z, cen); Z = Z * TRUE; out = []
    for c in range(len(cen)):
        m = a == c; n = int(m.sum()); T = tones(Z[m], MIN_AREA_MM2 * ppm ** 2 / max(n, 1)) if n > 2 * MIN_AREA_MM2 * ppm ** 2 else []; kept = T[:1]
        for t in T[1:]:
            if min(float(np.linalg.norm(t - k)) for k in kept) >= R('tone_apart_de') and any(two_drawn(Z[m], at[m], k, t, flat.shape, ppm) for k in kept): kept.append(t)
        out += [k / TRUE for k in kept] if len(kept) > 1 else [cen[c]]
    return np.array(out, np.float32)

def pairs_drawn(bgr, fg, cen, ppm):
    """-> {(i, j)}: the pairs of close colours that are two tones of the drawing (two_drawn); one_shade must not make one of them"""
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32); flat, _ = flat_mask(lab, fg, PPM); out = set()
    if flat.sum() < 0.15 * fg.sum(): return out
    at = np.flatnonzero(flat); Z = lab.reshape(-1, 3)[at]; a = nearest(Z, cen); Z = Z * TRUE
    for i in range(len(cen)):
        for j in range(i):
            if np.linalg.norm(cen[i] - cen[j]) < R('shade_merge_max_de') and (a == i).any() and (a == j).any():
                m = (a == i) | (a == j); T = [tones(Z[a == c], 0.3) for c in (i, j)]
                if T[0] and T[1] and two_drawn(Z[m], at[m], T[0][0], T[1][0], flat.shape, ppm): out.add((j, i))
    return out

def unmixed(bgr, fg, cen, ppm, paper=None, most=4):
    """Colours that are there but have no flat place (the golden knobs of a flower, each of them shaded): the pixels that no blend of two colours of the picture explains. Where such pixels make up things wide enough
    to be sewn, theirs is a colour of the picture. (paper: its colour takes part in the blends; the soft edge towards transparent places does not count. Blends are calculated in the numbers the picture is mixed in, see
    finelines.mixed, what is left over is judged by the eye) -> cen with them added"""
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32); inner = cv2.erode(fg.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=2, borderValue=0) > 0; r = max(1, int(round(R('accent_width_mm') * ppm / 2))); disc = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)); far = R('accent_unmixed_de')
    for _ in range(most):
        P_ = np.vstack([cen, paper[None]]) if paper is not None else cen; C = FL.solid_bgr(P_); at = np.flatnonzero(inner); L = lab.reshape(-1, 3)[at]
        for c in P_: k = np.linalg.norm(L - c, axis=1) > far; at, L = at[k], L[k]
        x = np.concatenate([bgr.reshape(-1, 3)[at], np.full((len(at), 1), 255)], 1).astype(np.float32)
        for i in range(len(C)):
            for j in range(i):
                if len(at) and np.abs(C[i] - C[j]).max() >= 1: k = np.linalg.norm(L - FL.eye(FL.blend(x, C[i], C[j]), (255.0,))[:, 0], axis=1) > far; at, L, x = at[k], L[k], x[k]
        odd = np.zeros(fg.shape, np.uint8); odd.ravel()[at] = 1; odd = cv2.morphologyEx(odd, cv2.MORPH_OPEN, disc) > 0; cc, n = ndi.label(odd)
        if not n: break
        size = ndi.sum(odd, cc, range(1, n + 1)); x = np.median(lab[cc == int(np.argmax(size)) + 1], 0); like = odd & (np.linalg.norm(lab - x, axis=2) < 2 * MERGE_DE)
        if like.sum() < R('accent_area_mm2') * ppm ** 2 or like.sum() < R('accent_share') * fg.sum(): break
        cen = np.vstack([cen, np.median(lab[like], 0)[None]])
    return cen

def quantize(bgr, fg, cen, src_ppm=PPM):
    """Every pixel of the art gets one of the colours -> lbl (-1: nothing is sewn)"""
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32); flat, w = flat_mask(lab, fg, src_ppm)
    if flat.sum() < 0.15 * fg.sum(): flat = fg.copy()
    px = lab[flat]
    # A pixel on an edge or on a hairline is a blend of two colours. Solve it as "colour q that lies next to it, mixed with palette
    # colour C" and give it whichever of the two it is more of. Plain nearest-colour would paint such pixels a third colour.
    lbl = np.full(fg.shape, -1, np.int32); core = np.full(fg.shape, -1, np.int32); core[flat] = nearest(px, cen); K = len(cen)
    ker = np.ones((2 * w + 1, 2 * w + 1), np.uint8)
    near = np.stack([cv2.dilate((core == c).astype(np.uint8), ker) > 0 for c in range(K)], 2)
    for f in (3, 7):                                                # in the middle of a broad blurred place no even colour is near. If it has none of the colours itself, what lies round it further off is what is mixed there: a grey line that
        alone = fg & ~near.any(2); x = lab[alone]                   # fades out between two cream feathers is no thread of a third colour only because that is as light as it
        if len(x): alone[alone] = np.linalg.norm(x - cen[nearest(x, cen)], axis=1) > MERGE_DE
        if not alone.any(): break
        k = np.ones((2 * f * w + 1, 2 * f * w + 1), np.uint8); near |= np.stack([cv2.dilate((core == c).astype(np.uint8), k) > 0 for c in range(K)], 2) & alone[..., None]
    todo = fg & ~flat; X = lab[todo]; N = near[todo]; out = np.empty(len(X), np.int32)
    d = cen[None, :, :] - cen[:, None, :]; dd = (d ** 2).sum(2) + 1e-9                     # d[q, C] = C - q
    for i in range(0, len(X), 60000):
        x, n = X[i:i + 60000], N[i:i + 60000]
        v = x[:, None, None, :] - cen[None, :, None, :]                                   # pixel - q
        t = np.clip((v * d[None]).sum(3) / dd[None], 0, 1); res = np.linalg.norm(v - t[..., None] * d[None], axis=3)
        cost = res + MIX_PENALTY * ~n[:, None, :] + 1e6 * ~n[:, :, None]                    # q must lie next to the pixel; C preferably too
        j = cost.reshape(len(x), -1).argmin(1); q, C = j // K, j % K
        pick = np.where(t.reshape(len(x), -1)[np.arange(len(x)), j] >= 0.45, C, q)
        lone = ~n.any(1); pick[lone] = nearest(x[lone], cen) if lone.any() else pick[lone]
        out[i:i + 60000] = pick
    lbl[flat] = core[flat]; lbl[todo] = out
    return lbl

def dots(lbl, bgr, cen):
    """Small dots somebody drew: the whisker dots on a cheek, the middle of a sucker, the pupil of a small eye. They are as small as the specks a picture leaves behind, and are told from them by what they are, not by their size alone:
    a dot stands out from what goes round it (`dot_ring_share` of that is `dot_contrast_de` and more from its colour; where it lies across a border it is no blend of the two sides), is compact, and in its middle it has its colour pure - a fringe between
    two areas and the blur of a scan have none of that.
    And dots are few: where far more crumbs of that colour, too small for a dot, lie on the same thing it is a texture, the wear of an old print. A dot is never smaller than `speck_max_mm2`.
    -> mask of the dots (each in the colour it has in lbl)"""
    H, W = lbl.shape; out = np.zeros((H, W), bool); lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32); k3 = np.ones((3, 3), np.uint8); lo, hi, crumb = R('speck_max_mm2') * PPM ** 2, 1.5 * SPECK_MM2 * PPM ** 2, 0.02 * PPM ** 2; u = np.array([1 / 2.55, 1, 1], np.float32)
    for c in range(len(cen)):
        cc, n, st, _ = (lambda r: (r[1], r[0], r[2], r[3]))(cv2.connectedComponentsWithStats((lbl == c).astype(np.uint8), connectivity=8)); rows = []; tiny = {}
        for i in range(1, n):
            x, y, w, h, a = (int(v) for v in st[i])
            if a < crumb or a > hi: continue
            x0, y0, x1, y1 = max(x - 3, 0), max(y - 3, 0), min(x + w + 3, W), min(y + h + 3, H); q = cc[y0:y1, x0:x1] == i; near = cv2.dilate(q.astype(np.uint8), k3) > 0; ring = (cv2.dilate(near.astype(np.uint8), k3, iterations=2) > 0) & ~near; v = lbl[y0:y1, x0:x1][ring]
            if not len(v): continue
            g, m = np.unique(v, return_counts=True); on = int(g[m.argmax()])
            if on == c or on < 0: continue
            other = [(int(n_), int(t)) for t, n_ in zip(g, m) if t >= 0 and t != c and np.linalg.norm((cen[c] - cen[t]) * u) >= R('dot_contrast_de')]
            if sum(n_ for n_, _ in other) < R('dot_ring_share') * m.sum(): continue
            if m.max() < R('dot_ring_share') * m.sum():              # it lies across the border of two areas: only if it is no blend of the two
                A, B = (cen[t] * u for _, t in sorted(other)[-2:]); e = B - A; t = float((cen[c] * u - A) @ e / (e @ e + 1e-6))
                if -0.1 < t < 1.1 and np.linalg.norm(cen[c] * u - A - t * e) < 20: continue
            if a < lo: tiny[on] = tiny.get(on, 0) + 1; continue
            ys, xs = np.nonzero(q); (_, (ra, rb), _) = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32)); ra, rb = max(ra, rb) + 1, min(ra, rb) + 1
            if ra > 2.2 * rb or a < 0.6 * ra * rb: continue
            far = np.sort(np.linalg.norm((lab[y0:y1, x0:x1][q] - cen[c]) * u, axis=1)); rows.append((on, float(far[:max(len(far) // 3, 3)].mean()), (slice(y0, y1), slice(x0, x1)), q))
        for on, far, bx, q in rows:
            if far <= R('dot_core_de') and tiny.get(on, 0) <= 2 * sum(v[0] == on for v in rows) + 2: out[bx] |= q
    return out

def tidy(lbl, n, keep=None):
    """Fringes and specks go to what lies round them. keep: mask of small dots that are drawn (dots): they stay as they are"""
    H, W = lbl.shape; raw = lbl
    votes = np.stack([cv2.boxFilter((lbl == c).astype(np.float32), -1, (5, 5)) for c in range(n)])     # majority vote kills fringes
    maj = votes.argmax(0); out = np.where(lbl >= 0, maj, -1)
    for c in range(n):                                                                                  # specks -> nearest other colour
        cc, k = ndi.label(out == c)
        if not k: continue
        small = np.isin(cc, np.flatnonzero(ndi.sum(out == c, cc, range(1, k + 1)) < SPECK_MM2 * PPM * PPM) + 1)
        if small.any():
            hold = (out >= 0) & ~small
            if hold.any():
                _, (iy, ix) = ndi.distance_transform_edt(~hold, return_indices=True); out[small] = out[iy[small], ix[small]]
    return out if keep is None else np.where(keep, raw, out)

def hexlab(c): return '#%02x%02x%02x' % tuple(int(v) for v in cv2.cvtColor(np.asarray(c, np.float32)[None, None].clip(0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB)[0, 0])

def one_shade(lbl, cen, drawn=()):
    """Two shades that are one colour of the drawing: close to each other, and together far fewer pieces than apart - each lies
    in fragments along the shapes of the other (uneven ink, a soft gradient, a scan). The smaller goes into the larger and the
    colour becomes their mix by area. Two colours that are merely close keep their own shapes and stay apart: closeness alone
    (MERGE_DE) cannot tell one thread from two, the shapes can. (drawn: pairs that are two even tones side by side, pairs_drawn: highlights lie in fragments too, and are drawn all the same.)
    -> lbl, cen, [(the colour that went, the colour it went into)] as hex"""
    st = np.ones((3, 3), bool); cen = cen.copy(); joined = []
    while True:
        live = [c for c in range(len(cen)) if (lbl == c).any()]; hit = None
        for x, i in enumerate(live):
            for j in live[x + 1:]:
                if (i, j) in drawn or float(np.linalg.norm(cen[i] - cen[j])) >= R('shade_merge_max_de'): continue
                Mi, Mj = lbl == i, lbl == j; ni, nj, nu = ndi.label(Mi, st)[1], ndi.label(Mj, st)[1], ndi.label(Mi | Mj, st)[1]
                if ni + nj >= R('shade_merge_min_pieces') and nu <= R('shade_merge_join_share') * (ni + nj): hit = (i, j) if Mi.sum() >= Mj.sum() else (j, i); break
            if hit: break
        if not hit: return lbl, cen, joined
        i, j = hit; ai, aj = int((lbl == i).sum()), int((lbl == j).sum()); joined.append((hexlab(cen[j]), hexlab(cen[i])))
        cen[i] = (cen[i] * ai + cen[j] * aj) / (ai + aj); lbl = np.where(lbl == j, i, lbl)

def no_edge(bgr, lbl, cen, src_ppm):
    """Where two colours of the map meet, the picture has an edge: across it the tone steps by the difference of the two colours, within a pixel or two of the source. A patch of one colour that meets a bigger
    one of another without such a step - all round it, or along a part of its rim: the end of a letter - is no thing of its own: the tone of one area drifts there and has come a little nearer to the other colour
    (the lighter end of a cream letter, read as white: white thread on the letter). It belongs to the area it goes over into. So do the bands a soft gradient falls into (a face that is yellow in the middle and darker
    towards its rim): bands that go over into each other are one area, and its colour is what they have in the mean - as long as they are not too far apart to be sewn in one thread (drift_max_de).
    -> lbl, cen, [(the colour it had, the colour it got, mm2, (x, y) in px)]"""
    if len(cen) < 2: return lbl, cen, []
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32); one = max(PPM / src_ppm, 1.0); r = int(np.ceil(3 * one)) + 2; gone = []; k3 = np.ones((3, 3), np.uint8); comp = np.zeros(lbl.shape, np.int32); col = [-1]
    for c in range(len(cen)): cc, k = ndi.label(lbl == c, k3); comp = np.where(cc > 0, cc + len(col) - 1, comp); col += [c] * k
    size = np.bincount(comp.ravel(), minlength=len(col)); boxes = ndi.find_objects(comp); goes = []
    for i, sl in enumerate(boxes, 1):
        b = tuple(slice(max(v.start - r, 0), v.stop + r) for v in sl); w = comp[b]; q = w == i; rim = (cv2.dilate(q.astype(np.uint8), k3) > 0) & ~q; at = w[rim]; far = ndi.distance_transform_edt(~q); least = None
        for j, m in zip(*np.unique(at[at > 0], return_counts=True)):
            if m < 0.2 * len(at) or size[j] < size[i]: continue
            d = cen[col[i]] - cen[col[j]]; t = ((lab[b] - cen[col[j]]) @ d) / float(d @ d); to = ndi.distance_transform_edt(~(rim & (w == j)))
            mine = t[q & (to <= 3 * one + 1)]; its = t[(w == j) & (far > one) & (far <= 3 * one) & (to <= 3 * one + 1)]
            if len(mine) >= 4 and len(its) >= 4: least = min(least or (9.0, j), (float(np.percentile(mine, 90) - np.percentile(its, 25)), j))
        if least is not None and least[0] < R('edge_step_min'): goes.append((i, int(least[1])))
    if not goes: return lbl, cen, []
    tot = size.astype(float); mean = np.stack([np.bincount(comp.ravel(), weights=lab[:, :, k].ravel(), minlength=len(col)) for k in range(3)], 1) / np.maximum(tot, 1)[:, None] * TRUE; up = np.arange(len(col)); crumb = R('drift_small_mm2') * PPM ** 2
    while goes:                                                    # the nearest two first; what has been joined counts with its mean from then on
        g = np.array(goes); g = np.stack([up[g[:, 0]], up[g[:, 1]]], 1); g = g[g[:, 0] != g[:, 1]]
        if not len(g): break
        d = np.linalg.norm(mean[g[:, 0]] - mean[g[:, 1]], axis=1); ok = (d <= R('drift_max_de')) | (np.minimum(tot[g[:, 0]], tot[g[:, 1]]) <= crumb)
        if not ok.any(): break
        i, j = g[np.argmin(np.where(ok, d, 1e9))]; i, j = (i, j) if tot[i] <= tot[j] else (j, i); mean[j] = (mean[i] * tot[i] + mean[j] * tot[j]) / (tot[i] + tot[j]); tot[j] += tot[i]; up[up == i] = j; goes = [tuple(v) for v in g]
    new = np.array(col); cen = [np.asarray(c, np.float32) for c in cen]
    for k in np.unique(up[1:]):
        ids = np.flatnonzero(up == k); ids = ids[ids > 0]
        if len(ids) < 2 or len({col[i] for i in ids}) < 2: continue
        by = np.bincount([col[i] for i in ids], weights=size[ids], minlength=len(cen)); y = int(np.argmax(by))
        if by[y] < R('drift_own_share') * by.sum():                # no colour of the map is the area's own: it gets the mean of its bands
            near = [float(np.linalg.norm(c * TRUE - mean[k])) for c in cen]; y = int(np.argmin(near))
            if near[y] > 1.5 * R('tone_even_de') and tot[k] >= R('drift_new_mm2') * PPM ** 2: cen.append((mean[k] / TRUE).astype(np.float32)); y = len(cen) - 1
        for i in ids:
            if new[i] != y: ys, xs = np.nonzero(comp[boxes[i - 1]] == i); gone.append((hexlab(cen[col[i]]), hexlab(cen[y]), round(float(size[i]) / PPM ** 2, 1), (int(xs.mean()) + boxes[i - 1][1].start, int(ys.mean()) + boxes[i - 1][0].start))); new[i] = y
    out = np.where(comp > 0, new[comp], lbl); live = np.unique(out[out >= 0]); back = np.full(len(cen) + 1, -1); back[live] = np.arange(len(live)); return back[out].astype(lbl.dtype), np.array([cen[c] for c in live], np.float32), gone

def stray(bgr, lbl, cen, src_ppm):
    """A patch in a colour that it does not have. Three ways a painted picture comes to one:
    - the tone of one thing wanders a little: where two cream lines meet, or at the end of one, it comes nearer to another thread's cream, and the net of scales gets knots in a second thread. A patch smaller than `stray_mm2` whose own
      tone in the picture is not that of its thread (more than 1.5 times what a flat tone varies by, `tone_even_de`) goes to the neighbour whose tone is nearest to its thread's, if that one is near (`stray_de`);
    - a shade: the dark that a petal throws on the leaf behind it is a little black in the leaf's green. It has no edge there, it fades: of what lies between its tone and the leaf's, less than `shade_step_share` happens within a pixel
      or two of its border. Up to `shade_mm2` such a patch belongs to the leaf;
    - fine streaks: at the foot of a pink petal dark and light streaks lie so close that every pixel is a blend, and most of them come out as the red of another flower. The patch as a whole is no red: its tone is nearer to the pink
      beside it than to the red (by `patch_nearer_share`). It is pink, however large.
    A small thing that really has the colour (the black dot of an eye, a nose) keeps it; so does a line no wider than three pixels of the picture, whose tone is always a blend.
    -> lbl, [(the colour it had, the colour it got, mm2, (x, y) in px)]"""
    if len(cen) < 2: return lbl, []
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32) * TRUE; true = np.asarray(cen, np.float32) * TRUE; one = max(PPM / src_ppm, 1.0); k3 = np.ones((3, 3), np.uint8); out = lbl.copy(); gone = []; rows = []
    for c in range(len(cen)):
        cc, k = ndi.label(lbl == c, k3); size = np.bincount(cc.ravel(), minlength=k + 1); rows += [(int(size[i]), c, i, sl, cc) for i, sl in enumerate(ndi.find_objects(cc), 1)]
    for n, c, i, sl, cc in sorted(rows, key=lambda r: r[0]):
        r = int(4 * one) + 4; b = tuple(slice(max(v.start - r, 0), v.stop + r) for v in sl); q = cc[b] == i; rim = (cv2.dilate(q.astype(np.uint8), k3) > 0) & ~q; at = out[b][rim]; at, m = np.unique(at[(at >= 0) & (at != c)], return_counts=True); at = at[m >= 0.2 * rim.sum()]
        if not len(at): continue
        d = np.linalg.norm(true[at] - true[c], axis=1); deep = ndi.distance_transform_edt(np.pad(q, 1))[1:-1, 1:-1]; x = np.median(lab[b][q & (deep > min(one, 0.6 * deep.max()))], 0); off = float(np.linalg.norm(x - true[c])); y = int(at[np.argmin(d)])
        if off <= 1.5 * R('tone_even_de'): continue
        if d.min() <= R('stray_de') and (n < R('stray_mm2') * PPM ** 2 or (n < R('shade_mm2') * PPM ** 2 and soft(lab[b], q, rim & (out[b] == y), true[c], true[y], one) < R('shade_step_share'))): pass
        elif deep.max() > 1.5 * one:
            e = np.linalg.norm(true[at] - x, axis=1); y = int(at[np.argmin(e)])
            if e.min() > R('patch_nearer_share') * off: continue
        else: continue
        out[b][q] = y; gone.append((hexlab(cen[c]), hexlab(cen[y]), round(n / PPM ** 2, 1), (int(sl[1].start), int(sl[0].start))))
    return out, gone

def owned(bgr, lbl, cen, src_ppm):
    """All colours of the picture are known only when its thin lines have been read (finelines.read adds the colour they are drawn in), and what was given a colour before that got the nearest of those known then: the dark brown where the
    lines of the stamens run together had become the black of a rope. So every small patch is asked once more which colour it really has. A small patch is blurred with what lies round it - so much the more, the fewer pixels it has - and
    that share is taken off first: its tone in the picture is compared with the blends of each thread colour with the real tones of its surroundings. It changes its colour if its own does not explain what is seen (1.5 `tone_even_de`) and
    another one does so much better (`patch_nearer_share`); not if the surroundings explain it by themselves (there one of them fades into the other), and a mark stays a mark: against what lies round it the new colour has to stand out as the
    old one did (`owned_contrast_share`), unless it is the colour of a neighbour. A piece of a thin line is drawn with the pen of the lines about it: it changes to the colour of a pen that draws more of them (within `owned_pen_reach_mm`)
    than its own, and to no other (of the four lines between the bands of a tassel two do not become black because their tone lies a little nearer to that).
    -> lbl, [(the colour it had, the colour it got, mm2, (x, y) in px)]"""
    if len(cen) < 2: return lbl, []
    see = lambda X: cv2.cvtColor((np.asarray(X, np.float32).reshape(1, -1, 3) / 255).clip(0, 1), cv2.COLOR_BGR2LAB)[0]; solid = FL.solid_bgr(cen)[:, :3]; tone = see(solid); one = max(PPM / src_ppm, 1.0); k3 = np.ones((3, 3), np.uint8); out = lbl.copy(); gone = []; r = int(4 * one) + 3; rows = []; far_ = int(R('owned_pen_reach_mm') * PPM); ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)); fine_ = {}
    def pen(c, b):                                                  # how much of the thin lines about it is drawn in this colour
        if c not in fine_: m = (lbl == c).astype(np.uint8); fine_[c] = (m > 0) & ~(cv2.morphologyEx(m, cv2.MORPH_OPEN, ker) > 0)
        return int(fine_[c][tuple(slice(max(v.start - far_, 0), v.stop + far_) for v in b)].sum())
    for c in range(len(cen)):
        cc, k = ndi.label(lbl == c, k3); size = np.bincount(cc.ravel(), minlength=k + 1); rows += [(int(size[i]), c, i, sl, cc) for i, sl in enumerate(ndi.find_objects(cc), 1) if R('speck_max_mm2') * PPM ** 2 <= size[i] <= R('shade_mm2') * PPM ** 2]
    for n, c, i, sl, cc in sorted(rows, key=lambda v: v[0]):
        b = tuple(slice(max(v.start - r, 0), v.stop + r) for v in sl); q = cc[b] == i; deep = ndi.distance_transform_edt(np.pad(q, 1))[1:-1, 1:-1]; X = np.median(bgr[b][q & (deep > min(one, 0.6 * deep.max()))], 0).astype(np.float32); x = see(X)[0]
        if np.linalg.norm(x - tone[c]) <= 1.5 * R('tone_even_de'): continue
        far = ndi.distance_transform_edt(~q); ring = (far > one) & (far <= 3.5 * one); at, m = np.unique(out[b][ring], return_counts=True); near = {int(y): np.median(bgr[b][ring & (out[b] == y)], 0).astype(np.float32) for y, w in zip(at, m) if y != c and w >= 0.1 * ring.sum()}
        if not near: continue
        t = np.linspace(0, min(max(0.8 - 0.2 * float(deep.max()) / one, 0.0), 0.6), 7)[:, None]
        def off(k): Y = [v for y, v in near.items() if y != k]; return float(np.linalg.norm(see(np.vstack([solid[k][None]] + [(1 - t) * solid[k] + t * v for v in Y])) - x, axis=1).min())
        own = off(c)
        if own <= 1.5 * R('tone_even_de'): continue
        best, k = min((off(k), k) for k in range(len(cen)) if k != c)
        if best > R('patch_nearer_share') * own or (n >= 3 * (2 * float(deep.max())) ** 2 and pen(k, sl) <= pen(c, sl) - n): continue
        if k not in near:
            v = list(near.values()); u = np.linspace(0, 1, 11)[:, None]; ways = [(1 - u) * v[i_] + u * v[j_] for i_ in range(len(v)) for j_ in range(i_)] or [np.stack(v)]
            if float(np.linalg.norm(see(np.vstack(ways)) - x, axis=1).min()) <= best: continue
            Y = see(np.stack(v))
            if np.linalg.norm(Y - tone[k], axis=1).min() < R('owned_contrast_share') * np.linalg.norm(Y - tone[c], axis=1).min(): continue
        out[b][q] = k; gone.append((hexlab(cen[c]), hexlab(cen[k]), round(n / PPM ** 2, 1), (int(sl[1].start), int(sl[0].start))))
    return out, gone

def soft(lab, q, rim, a, b, one):
    """How sudden is the border of the patch q (thread colour a) towards the neighbour (b) that lies along rim: the share of the whole difference that happens within 1.5 pixels of the picture on both sides. 1: an edge; 0.5: a shade"""
    d = a - b; t = ((lab - b) @ d) / float(d @ d); ys, xs = np.nonzero(rim); s = ndi.gaussian_filter(ndi.distance_transform_edt(q) - ndi.distance_transform_edt(~q), 1.0); gy, gx = np.gradient(s); v = np.stack([gx[ys, xs], gy[ys, xs]], 1); v /= np.maximum(np.hypot(*v.T), 1e-6)[:, None]; p = np.stack([xs, ys], 1) + 0.5 * v
    f = lambda k: ndi.map_coordinates(t, [(p + k * one * v)[:, 1], (p + k * one * v)[:, 0]], order=1, mode='nearest'); full = np.max([f(k) for k in (0, 0.5, 1, 1.5, 2, 3)], 0) - np.median([f(k) for k in (-4, -3)], 0); near = f(1.5) - f(-1.5)
    return float(np.median(near) / max(np.median(full), 1e-3))

def halfway(bgr, lbl, cen, src_ppm):
    """A small patch that has none of the drawing's colours: where one of its neighbours fades into the other (a stripe of a tiger that runs out softly), the tones on the way come near a third colour, and a red speck
    stands in the orange cheek. What the patch really shows in the picture tells: it lies between the two neighbours, not at the colour it got. Each pixel goes to the neighbour it is more of.
    -> lbl, [(the colour it had, 'the way from .. to ..', mm2, (x, y) in px)]"""
    if len(cen) < 3: return lbl, []
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32); one = max(PPM / src_ppm, 1.0); r = int(np.ceil(one)) + 2; k3 = np.ones((3, 3), np.uint8); out = lbl.copy(); gone = []
    for c in range(len(cen)):
        cc, _ = ndi.label(lbl == c, k3)
        for i, sl in enumerate(ndi.find_objects(cc), 1):
            b = tuple(slice(max(v.start - r, 0), v.stop + r) for v in sl); q = cc[b] == i; deep = ndi.distance_transform_edt(np.pad(q, 1))[1:-1, 1:-1]; x = np.median(lab[b][q & (deep > min(one, 0.6 * deep.max()))], 0); own = float(np.linalg.norm(x - cen[c]))
            if own < MERGE_DE: continue
            rim = (cv2.dilate(q.astype(np.uint8), k3) > 0) & ~q; w = lbl[b][rim]; nb = [int(y) for y in np.unique(w[w >= 0]) if (w == y).sum() >= 0.1 * rim.sum()]; best = None
            for u, y in enumerate(nb):
                for z in nb[u + 1:]:
                    d = cen[z] - cen[y]; t = float((x - cen[y]) @ d / (d @ d)); off = float(np.linalg.norm(x - cen[y] - t * d))
                    if 0 < t < 1 and (best is None or off < best[0]): best = (off, y, z, d)
            if best is None or best[0] > R('halfway_max_share') * own: continue
            _, y, z, d = best; out[b][q] = np.where((lab[b][q] - cen[y]) @ d / (d @ d) >= 0.5, z, y); gone.append((hexlab(cen[c]), f'on the way from {hexlab(cen[y])} to {hexlab(cen[z])}', round(float(q.sum()) / PPM ** 2, 1), (int(sl[1].start), int(sl[0].start))))
    return out, gone

def paper_rim(lbl, cen, bg, src_ppm):
    """Pixels of the paper's own colour that are joined to the cloth around the drawing are the soft edge between the drawing
    and the paper (a blend; wide when the source was small and had to be enlarged), not a thing: they are not sewn. Where the
    paper's colour is closed in by the drawing it stays a colour like the others.
    -> lbl, the area taken out in mm2"""
    w = 3 + 2 * int(np.ceil(max(PPM / src_ppm - 1, 0))); out = lbl < 0; gone = 0.0      # (the width of a blend: flat_mask)
    if not out.any(): return lbl, 0.0
    d_out = ndi.distance_transform_edt(~out)
    for c in range(len(cen)):
        if float(np.linalg.norm(cen[c] - bg)) >= MERGE_DE: continue
        m = (lbl == c) & (d_out <= w); seed = m & (d_out <= 1.5)
        if not seed.any(): continue
        rim = ndi.binary_propagation(seed, structure=np.ones((3, 3), bool), mask=m); gone += float(rim.sum()); lbl = np.where(rim, -1, lbl)
    return lbl, gone / PPM ** 2

def stack_order(lbl, n):
    """Bottom-to-top guess: broad colours first (largest first), line-like colours last."""
    rows = []
    for c in range(n):
        m = lbl == c
        if not m.any(): continue
        dt = ndi.distance_transform_edt(m); ridge = dt[m & (dt >= ndi.maximum_filter(dt, 3) - 1e-6)]
        rows.append((c, m.sum() / PPM ** 2, 2 * float(np.median(ridge)) / PPM))
    broad = sorted([r for r in rows if r[2] >= 2.0], key=lambda r: -r[1]); thin = sorted([r for r in rows if r[2] < 2.0], key=lambda r: -r[1])
    return broad + thin

def bez(p0, p1, p2, p3, n=10):
    t = np.linspace(0, 1, n)[:, None]; return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3

def trace(mask):
    H, W = mask.shape; d = []; nodes = 0; ras = np.zeros((H, W), np.uint8)
    for curve in potrace.Bitmap(~mask).trace(turdsize=0, alphamax=1.0, opticurve=True, opttolerance=0.4):
        P = lambda q: np.array([q.x, q.y]); s = P(curve.start_point); d.append(f'M{s[0]/PPM:.2f},{s[1]/PPM:.2f}'); cur = s; pts = [s[None]]
        for seg in curve.segments:
            e = P(seg.end_point); nodes += 1
            if seg.is_corner:
                c = P(seg.c); d.append(f'L{c[0]/PPM:.2f},{c[1]/PPM:.2f} L{e[0]/PPM:.2f},{e[1]/PPM:.2f}'); pts += [c[None], e[None]]; nodes += 1
            else:
                c1, c2 = P(seg.c1), P(seg.c2)
                d.append(f'C{c1[0]/PPM:.2f},{c1[1]/PPM:.2f} {c2[0]/PPM:.2f},{c2[1]/PPM:.2f} {e[0]/PPM:.2f},{e[1]/PPM:.2f}'); pts.append(bez(cur, c1, c2, e))
            cur = e
        d.append('Z'); one = np.zeros((H, W), np.uint8); cv2.fillPoly(one, [np.round(np.vstack(pts)).astype(np.int32)], 1); ras ^= one
    return ' '.join(d), nodes, ras.astype(bool)

def outline_drawing(ink, closed):
    """Is a drawing in one colour a thing drawn by its outline? Then all of it is lines (its widest place is narrow next to the
    drawing), and the lines go round a surface that is worth the name next to them. Lettering closes in little, a stencil
    drawing (white shapes on black) has bodies. Shares, not millimetres: what a drawing is does not depend on its size."""
    if not ink.any(): return False
    ys, xs = np.nonzero(ink); long_ = max(np.ptp(ys), np.ptp(xs)) + 1
    return float(cv2.distanceTransform(np.pad(ink, 1).astype(np.uint8), cv2.DIST_L2, 5).max()) * 2 <= R('outline_line_max_share') * long_ and closed.sum() >= R('outline_inside_min_share') * ink.sum()

def analyse(path, mm=100, colors=10, inside=None):
    """Picture -> flat colour map. Returns dict(lbl, rgb, order, src_ppm, paper_color, enclosed, inside_col); lbl is -1 where nothing is sewn.
    The colours are read from the picture as it came: what is a colour of it does not depend on the size it is sewn at.
    inside: 'sewn' | 'open' - what is to happen to places that have the colour of the paper and are closed in by the drawing
    (the judge's word). None: in a drawing in several colours they are sewn in their colour; in a drawing in one colour they are
    holes, unless it is an outline drawing: then they are the surface of the thing drawn, one ground under its lines (inside_col)."""
    bgr, fg, src_ppm, paper = load(path, mm); b0, f0, _, p0 = load(path); ppm0 = max(b0.shape[:2]) / mm; enclosed = None; bg_hex = None; inside_col = None
    if paper is not None:
        strict, _ = paper; strict0, bg = p0; bg_hex = '#%02x%02x%02x' % tuple(int(v) for v in cv2.cvtColor(bg[None, None].astype(np.uint8), cv2.COLOR_LAB2RGB)[0, 0]); closed = fg & ~strict
        cen = palette(b0, strict0, colors, ppm0, bg)
        ink = cen[np.argmax(np.linalg.norm(cen - bg, axis=1))]; d = ink - bg; tt = np.clip((cen - bg) @ d / (d @ d), 0, 1)
        l0 = cv2.cvtColor(b0, cv2.COLOR_BGR2LAB).astype(np.float32); flat, _ = flat_mask(l0, strict0, PPM)
        def solid(c):                                              # does this colour own a real flat area, or is it only edge blend?
            m = flat & (np.linalg.norm(l0 - cen[c], axis=2) < MERGE_DE); cc, n = ndi.label(m)
            return n > 0 and ndi.sum(m, cc, range(1, n + 1)).max() >= 2.0 * ppm0 ** 2
        blends = [c for c in range(len(cen)) if not np.allclose(cen[c], ink) and not solid(c)]
        if len(blends) == len(cen) - 1 and np.linalg.norm(cen - bg - tt[:, None] * d, axis=1).max() < 8:
            # every colour found is the paper colour mixed with one ink: a one-colour drawing. Cut it at the half-way mix.
            t = (cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB).astype(np.float32) - bg) @ d / (d @ d); cen = ink[None]; lbl = np.where(t >= 0.5, 0, -1).astype(np.int32)
            if closed.any():
                if inside == 'sewn' or (inside is None and outline_drawing(lbl == 0, closed)): enclosed = ('the surface of what is drawn: sewn', closed); inside_col = 1; lbl[(lbl < 0) & fg] = 1; cen = np.stack([ink, bg])
                else: enclosed = ('left open', closed)
        elif closed.any() and inside != 'open': enclosed = ('sewn as a colour', closed); cen = palette(b0, f0, colors, ppm0, bg); lbl = quantize(bgr, fg, cen, src_ppm)
        else: lbl = quantize(bgr, strict, cen, src_ppm); enclosed = ('left open', closed) if closed.any() else None
    else: cen = palette(b0, f0, colors, ppm0); lbl = quantize(bgr, fg, cen, src_ppm)
    lbl = tidy(lbl, len(cen), None if os.environ.get('NO_DOTS') else dots(lbl, bgr, cen)); lbl, cen, shades = one_shade(lbl, cen, pairs_drawn(b0, f0, cen, ppm0) if inside_col is None else ()); rim = 0.0; lbl, cen, drifts = no_edge(bgr, lbl, cen, src_ppm) if inside_col is None else (lbl, cen, [])
    if inside_col is None: lbl, ways = halfway(bgr, lbl, cen, src_ppm); lbl, bits = stray(bgr, lbl, cen, src_ppm); drifts = drifts + ways + bits
    if paper is not None and len(cen) > 1: lbl, rim = paper_rim(lbl, cen, bg, src_ppm)
    fine = {}
    al = clear_at(path, b0) if paper is None else None
    if not os.environ.get('NO_FINE'): lbl, fine, cen = FL.read(b0, al, lbl, cen, ppm0, None if paper is None else bg)
    if inside_col is None: lbl, bits = owned(bgr, lbl, cen, src_ppm); drifts = drifts + bits
    if not os.environ.get('NO_TIPS'): lbl, points = FL.tips(lbl, b0, al, cen, ppm0, None if paper is None else bg)
    else: points = {}
    order = stack_order(lbl, len(cen))
    rgb = cv2.cvtColor(cen[None].clip(0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB)[0]
    return dict(lbl=lbl, rgb=rgb, order=order, src_ppm=src_ppm, paper_color=bg_hex, enclosed=enclosed, inside_col=inside_col, shades_joined=shades, drifts=drifts, fine_lines={hexlab(cen[c]): v for c, v in fine.items()}, tips_mm={hexlab(cen[c]): round(v, 1) for c, v in points.items()}, paper_rim_mm2=round(rim, 1))

def run(path, out_dir, mm=100, colors=10):
    t0 = time.time(); os.makedirs(out_dir, exist_ok=True)
    a = analyse(path, mm, colors); lbl, rgb, order, src_ppm, bg_hex, enclosed = a['lbl'], a['rgb'], a['order'], a['src_ppm'], a['paper_color'], a['enclosed']
    H, W = lbl.shape; cen = rgb
    r = max(1, round(TUCK_MM * PPM)); ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    layers, rep = [], []
    for i, (c, area, width) in enumerate(order):
        upper = np.isin(lbl, [o[0] for o in order[i + 1:]]); m = lbl == c
        m = m | (cv2.dilate(m.astype(np.uint8), ker).astype(bool) & upper)
        d, nodes, ras = trace(m); col = '#%02x%02x%02x' % tuple(int(v) for v in rgb[c])
        layers.append(f'<g id="layer{i+1}" inkscape:groupmode="layer" inkscape:label="{i+1} {col}"><path d="{d}" fill="{col}" fill-rule="evenodd"/></g>')
        rep.append(dict(layer=i + 1, color=col, area_mm2=round(area, 1), typical_width_mm=round(width, 2), kind='broad' if width >= 2.0 else 'line-like',
                        nodes=nodes, misfit_mm2=round(float((ras ^ m).sum()) / PPM ** 2, 2)))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="{W/PPM}mm" height="{H/PPM}mm" '
           f'viewBox="0 0 {W/PPM} {H/PPM}">' + ''.join(layers) + '</svg>')
    open(os.path.join(out_dir, 'layers.svg'), 'w').write(svg)
    vis = np.zeros((H, W, 4), np.uint8)
    for c in range(len(cen)): vis[lbl == c] = (*rgb[c][::-1], 255)
    cv2.imwrite(os.path.join(out_dir, 'labels.png'), vis)
    total = dict(image=os.path.basename(path), size_mm=[W / PPM, H / PPM], source_px_per_mm=round(src_ppm, 1), paper_color=bg_hex, colors=len(order), nodes=sum(x['nodes'] for x in rep),
                 art_mm2=round(float((lbl >= 0).sum()) / PPM ** 2, 1),
                 enclosed_background=None if enclosed is None else dict(treated=enclosed[0], area_mm2=round(float(enclosed[1].sum()) / PPM ** 2, 1)), misfit_mm2=round(sum(x['misfit_mm2'] for x in rep), 1), seconds=round(time.time() - t0, 1), layers=rep)
    json.dump(total, open(os.path.join(out_dir, 'report.json'), 'w'), indent=1); return total

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('image'); ap.add_argument('out_dir'); ap.add_argument('--mm', type=float, default=100); ap.add_argument('--colors', type=int, default=10)
    a = ap.parse_args(); t = run(a.image, a.out_dir, a.mm, a.colors)
    print(json.dumps({k: v for k, v in t.items() if k != 'layers'}))
