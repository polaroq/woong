"""The edge of a patch.

A picture that is a plain shape with a motif and letters on it (a disc, a shield, a banner) is made as a patch, and the edge
of a patch is closed with satin although the drawing shows no line there. It is the one outline that is not copied from the
drawing: all 9 patches among the 198 cases have it, in 6 of them the drawing had none (outline_cases_seen.md, question 7 and
rule R1); 'a wide (generally more than 3mm) full-density satin-stitch-like edge to capture the fibers in your patch material',
sewn after the design (Campbell, how to make patches). Its colour is that of the ground, unless the judge names another.

Where it lies: AROUND the drawing, never over it. The makers of patch software and of patches say the same: the border is laid
round the outside of the design, and clear ground stays between it and what is embroidered - about as much as the border is
wide (Embrilliance; 3 mm, 5 mm in others), at the very least 1.6 mm (A-B Emblem). Hence
  - what floats on the ground (a letter, a motif) keeps patch_clear_mm to the border (on a small patch less, but never less
    than patch_clear_min_mm). Empty ground that the drawing has to spare is where the border may lie; if there is none, the
    ground is made wider;
  - what the edge cuts off (a sleeve, a map that runs out of the picture) runs on under the border to its middle;
  - a border that is drawn (a ring of one width all round) is this border: its inner side is the inner side of what is drawn, in the corners too, and what it lacks to the least width it gets outside. A rim in the colour of
    the ground that a line running round inside it leaves is such a ring as well: the line stays whole beside it, the ground runs on under both;
  - the asked size is the size of the finished patch, border included: the drawing is scaled for that.

  find(...)   is this picture such a shape, and which colour is its ground?
  lay(...)    where the border lies, and the colour map under it

The judge decides (plan: "picture": {"edge": "patch" | "none", "edge_colour": "#rrggbb"}); without a judge the program takes a
picture for a patch only if its silhouette is one plain shape without bays, of one colour nearly all round, and other things
lie on that colour."""
import numpy as np, cv2
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
import punch as P
from lettering import ownrails as OR
PPM, R = P.PPM, P.R
FRAY = 0.3                                                          # mm: so deep the edge of a cut-out picture may be frayed or blended

def _even(r, step):
    r = np.vstack([r, r[:1]]); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(r, axis=0).T))]); n = max(int(s[-1] / step), 12)
    return np.stack([np.interp(np.linspace(0, s[-1], n, endpoint=False), s, r[:, k]) for k in (0, 1)], 1)

def smooth(r, sigma):
    """A closed line, smoothed along itself (sigma in points); its corners are kept: where it turns by more than 35 degrees within 4 mm it stays as it was"""
    n = len(r); k = int(3 * sigma); w = np.exp(-0.5 * (np.arange(-k, k + 1) / sigma) ** 2); w /= w.sum(); q = np.stack([np.convolve(np.concatenate([r[-k:, j], r[:, j], r[:k, j]]), w, 'valid') for j in (0, 1)], 1)
    q += (r - q).mean(0); d = int(2 * PPM / max(np.hypot(*(np.roll(q, -1, 0) - q).T).mean(), 1e-6)); a = q - np.roll(q, d, 0); b = np.roll(q, -d, 0) - q
    turn = np.abs(np.degrees(np.arctan2(a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0], (a * b).sum(1)))); keep = ndi.maximum_filter1d((turn > 35).astype(float), 2 * d + 1, mode='wrap'); keep = ndi.uniform_filter1d(keep, max(d, 1), mode='wrap')[:, None]
    return r * keep + q * (1 - keep)

def _depth(q): return cv2.distanceTransform(np.pad(q, 1).astype(np.uint8), cv2.DIST_L2, 5)[1:-1, 1:-1]

def _reach(q, m, most):
    """Seen from every point of the outline of the shape q: how deep inside the first pixel of m lies (px; inf: deeper than most). -> outline points, depths"""
    c = max(cv2.findContours(q.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)[:, 0].astype(float); dep = _depth(q); ys, xs = np.nonzero(m & q & (dep <= most)); r = np.full(len(c), np.inf)
    if len(ys): np.minimum.at(r, cKDTree(c).query(np.stack([xs, ys], 1))[1], dep[ys, xs])
    return c, ndi.minimum_filter1d(r, 5, mode='wrap')

def _rim(r):
    """Where the ground that is drawn between a thing and the edge is a strip: along 3 mm of the outline and more its width r (_reach) changes by less than 0.4 mm. The wedge beside a line that
    meets the edge at a slant is none"""
    n = 3 * PPM; q = np.where(np.isfinite(r), r, 1e6); flat = ndi.maximum_filter1d(q, n, mode='wrap') - ndi.minimum_filter1d(q, n, mode='wrap') < 0.4 * PPM
    return ndi.maximum_filter1d((flat & (q < 1e6)).astype(np.uint8), n, mode='wrap') > 0

def within(shape, M, ring):
    """The shape without the border that is drawn round it (M: the pixels of its colour, ring: its usual width in mm). It ends where the border really ends, also in the tips that it has in its corners; where a line of the
    same colour joins it, or nothing else lies beside it, or something reaches into it, it is as wide as to the left and to the right of that place"""
    dep = _depth(shape); lim = 1.5 * ring * PPM; c, r = _reach(shape, ~M & (dep > FRAY * PPM), lim); i = np.arange(len(c)); ok = np.isfinite(r); r = np.interp(i, i[ok], r[ok], period=len(c)) if ok.any() else np.full(len(c), ring * PPM)
    r = ndi.median_filter(r, 16 * PPM, mode='wrap')                  # (where a nose or a tail reaches a little into it, it stays as wide as beside that place)
    ys, xs = np.nonzero(shape & (dep <= lim)); rim = np.zeros(shape.shape, bool); k = dep[ys, xs] <= r[cKDTree(c).query(np.stack([xs, ys], 1))[1]] + 0.5; rim[ys[k], xs[k]] = True
    lab, n = ndi.label(M & shape & ~rim, np.ones((3, 3))); far = np.concatenate([[np.inf], np.atleast_1d(ndi.maximum(dep, lab, np.arange(1, n + 1)))]) if n else np.array([np.inf]); at = np.zeros(n + 1, bool); at[np.unique(lab[cv2.dilate(rim.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0])] = True
    q = shape & ~rim & ~((far <= 2 * ring * PPM) & at)[lab]; lab, n = ndi.label(q); return ndi.binary_fill_holes(lab == 1 + int(np.argmax(np.bincount(lab.ravel())[1:]))) if n else q

def _plain(big):
    """What is left of a shape without the parts that stand out over its edge (narrower than a quarter of it): (share of the shape, share of its hull)"""
    r = 0.12 * float(np.sqrt(big.sum())); far = ndi.distance_transform_edt(np.pad(big, 1)) > r
    if not far.any(): return 0.0, 0.0
    lab, n = ndi.label((ndi.distance_transform_edt(~far) <= r)[1:-1, 1:-1] & big); core = lab == 1 + int(np.argmax(np.bincount(lab.ravel())[1:])); c = max(cv2.findContours(core.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)
    return float(core.sum()) / max(int(big.sum()), 1), cv2.contourArea(c) / max(cv2.contourArea(cv2.convexHull(c)), 1.0)

def outline(q):
    """The smoothed outline of a shape as a polygon (px), or None"""
    from shapely.geometry import Polygon
    import layers as L
    rs = L.rings(q); g = Polygon(smooth(_even(rs[0][1], 4.0), 1.5 * PPM / 4.0)).buffer(0) if rs else None; return g if g is not None and g.geom_type == 'Polygon' else None

def border(outer, inner, width):
    """The closed satin between two polygons, one inside the other"""
    A, B = (np.asarray(g.exterior.coords)[:-1] for g in (outer, inner)); area = lambda p: float((p[:, 0] * np.roll(p[:, 1], -1) - p[:, 1] * np.roll(p[:, 0], -1)).sum())
    if area(A) * area(B) < 0: B = B[::-1]
    i0 = int(np.argmax(A[:, 1])); A = np.roll(A, -i0, 0); j0 = int(np.argmin(np.hypot(*(B - A[0]).T))); B = np.roll(B, -j0, 0); cl = lambda p: np.vstack([p, p[:1]])      # it begins and ends below, where a patch is looked at least
    PL, PR = OR.pair(cl(_even(A, 2.0)), cl(_even(B, 2.0)), width * PPM, 6.0, True); j = max(1, int(round(R('loop_overlap_mm') * PPM / 6.0))); PL, PR = np.vstack([PL, PL[1:j + 1]]), np.vstack([PR, PR[1:j + 1]]); C = (PL + PR) / 2
    return dict(kind='satin', c=C, L=PL, R=PR, width=width, length=float(np.hypot(*np.diff(C, axis=0).T).sum()) / PPM, chain=0, poly=np.vstack([PL, PR[::-1]]).round().astype(np.int32), ends=['ring', 'ring'], ring=True, piece=None)

def find(M, colors, ink, art, asked, rgb):
    """M: {colour: its pixels}; ink: the line colour; asked: what the judge says about the picture.
    -> dict(shape: the drawn shape, ground: its colour, ring: width in mm of a border that is drawn, or 0, col: the colour of the border, why) or None"""
    say = (asked or {}).get('edge')
    if say == 'none' or not art.any(): return None
    lab, n = ndi.label(np.pad(art, 1), np.ones((3, 3))); sz = np.bincount(lab.ravel()); sz[0] = 0; big = ndi.binary_fill_holes(lab == sz.argmax())[1:-1, 1:-1]
    k3 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * PPM + 1, 2 * PPM + 1)); big = cv2.morphologyEx(cv2.morphologyEx(np.pad(big, 2 * PPM).astype(np.uint8), cv2.MORPH_CLOSE, k3), cv2.MORPH_OPEN, k3)[2 * PPM:-2 * PPM, 2 * PPM:-2 * PPM] > 0      # (frayed pixels of a cut-out picture are no part of the shape)
    if not big.any(): return None
    dep = _depth(big); most = lambda lo, hi: (lambda q: (lambda v: (max(v, key=v.get), max(v.values())))({c: float((q & M[c]).sum()) / max(int(q.sum()), 1) for c in colors}))((dep > lo * PPM) & (dep <= hi * PPM)); col, share = most(FRAY, 1.0)
    c = max(cv2.findContours(big.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea); full = cv2.contourArea(c) / max(cv2.contourArea(cv2.convexHull(c)), 1.0); other = 1 - float((M[col] & big).sum()) / max(int(big.sum()), 1)
    ground, ring, wmax = col, 0.0, R('satin_max_width_mm'); deep = np.minimum(_reach(big, ~M[col] & (dep > FRAY * PPM), (wmax + 1) * PPM)[1] / PPM, wmax + 1); q1, q5, q9 = np.quantile(deep, (0.1, 0.5, 0.9))
    if R('patch_ring_least_mm') <= q5 <= wmax and q1 >= 0.6 * q5 and q9 <= 1.5 * q5: ring = float(q5); ground = most(ring + 0.5, ring + 6.0)[0]      # the colour of the edge is a line all round: the border is drawn (6 mm: a line may run round inside it)
    # a rim all round with one ground beside it (70 pictures: badges 0.94-1.00 of the rim, animals with an outline 0.43-0.48) is the border of a badge, also where a horn or a tail stands out over a shape that is plain otherwise
    over = full < 0.96 and ring and most(ring + 0.5, ring + 1.5)[1] >= 0.8 and (lambda p: p[0] >= 0.9 and p[1] >= 0.96)(_plain(big))
    if say != 'patch' and (len(colors) < 2 or (col == ink and not ring) or sz.max() < 0.97 * sz.sum() or not (full >= 0.96 or over) or share < 0.6 or other < 0.08 or float(big.sum()) / PPM ** 2 < 300): return None
    why = 'the judge says so: a patch, its edge is closed with satin' if say == 'patch' else f'one plain shape ({full:.0%} of its hull{", with parts that stand out over its edge" if over else ""}), {share:.0%} of its edge in one colour, {other:.0%} of it other things on that colour: a patch. Its edge is closed with satin although no line is drawn there'
    if ring: why = why.split('. Its edge')[0].replace(', its edge is closed with satin', '') + f'. Its border is drawn ({ring:.1f} mm wide): it is sewn there'
    hexc = (asked or {}).get('edge_colour'); rim = col
    if hexc: q = tuple(int(str(hexc).lstrip('#')[k:k + 2], 16) for k in (0, 2, 4)); col = min(colors, key=lambda c_: sum((a - b) ** 2 for a, b in zip(rgb[c_], q)))
    return dict(shape=big, ground=ground, ring=ring, col=col, why=why, rim=rim, inside=within(big, M[rim], ring) if ring else None)

def lay(lbl, e, mm=None):
    """The border of the patch e (find) and the colour map under it.  mm: the size (longer side) that the finished patch is to have; then only what the drawing has to be scaled by for that is found.
    -> e with  scale, box: the drawn shape (px: left, top, right, bottom), outside: mm by which the finished patch is wider than the drawn shape on every side, clear: mm of ground between the border and the
               nearest letter or motif (both as they are after scaling); without mm, the drawing having its size, also
               lbl: the colour map under the border (it ends below its middle), cut: the outer half of the border, zone: all it covers, hides: what it covers of things it does not cut off, obj: the closed satin"""
    H, W = lbl.shape; ring, ground = e['ring'], e['ground']; b = max(R('patch_edge_mm'), ring); shape = e['shape']; ys, xs = np.nonzero(shape); box = np.array([xs.min(), ys.min(), xs.max() + 1, ys.max() + 1]) / PPM
    base = e['inside'] if ring else shape; dep = _depth(base); lab, n = ndi.label(base & (lbl != ground), np.ones((3, 3))); area = np.bincount(lab.ravel(), minlength=n + 1) / PPM ** 2
    near = np.concatenate([[np.inf], np.atleast_1d(ndi.minimum(dep, lab, np.arange(1, n + 1))) / PPM]) if n else np.array([np.inf]); cut = np.zeros(n + 1, bool); most = R('patch_clear_min_mm')
    for j in np.nonzero((area >= R('blob_min_mm2')) & (near <= most))[0]:      # what the edge cuts off shows its inside there: more than one colour meets the edge, or it is wide. A letter that stands near it does neither
        q = lbl[(lab == j) & (dep <= (near[j] + 0.3) * PPM)]; long = len(q) / PPM ** 2 / 0.3; cut[j] = near[j] <= FRAY + 0.1 or long >= 8 or (long >= 3 and (np.unique(q, return_counts=True)[1] >= 0.1 * len(q)).sum() >= 2)
    C, r = _reach(base, cut[lab], (most + 0.5) * PPM); r = np.where(_rim(r), r, np.inf); has = np.isfinite(r) & (r > (FRAY + 0.1) * PPM); gap = float(np.median(r[has])) / PPM if has.any() else 0.0      # ground that is drawn between what the edge cuts off and the edge
    free = float(near[(area >= R('blob_min_mm2')) & ~cut].min(initial=np.inf)); s = 1.0; D = box[2:] - box[:2]
    for _ in range(20):                                              # how far the inner side of the border lies outside the edge that is drawn (mm): what floats keeps its distance
        want = most if ring else max(min(R('patch_clear_mm'), R('patch_clear_mm') / 75 * float((D * s).min())), most); i = max(0.0 if ring else -gap * s if cut.any() else -b, want - free * s); out = i + b - ring * s; was, s = s, float((mm - 2 * out) / D.max()) if mm else 1.0
        if abs(s - was) < 1e-5: break
    if ring and ground == e['rim']: cut[:] = False                     # the rim is ground: nothing is cut off by the edge
    e = dict(e, scale=s, box=[float(v) * PPM for v in box], outside=round(out, 2), clear=round(free * s + i, 2) if np.isfinite(free) else None)
    if mm: return e
    return dict(e, **_under(lbl, e, base, dep, lab, cut, near, C, r, i, b))

def _under(lbl, e, base, dep, lab, cut, near, C, r, i, b):
    """The colour map under a border whose inner side lies i mm outside the shape `base`: what the edge cuts off and the ground run on to the middle of the border"""
    H, W = lbl.shape; g = outline(base); buf = lambda d: g.buffer(d * PPM, join_style=2, mitre_limit=2.0).intersection(g.buffer(1.25 * max(d, 0) * PPM) if d > 0 else g)      # (a sharp point is rounded off a quarter wider than the border: no satin goes round the point of a needle)
    inner, mid, outer = buf(i), buf(i + b / 2), buf(i + b)
    def mask(p): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.asarray(p.exterior.coords).round().astype(np.int32)], 1); return m > 0
    float_ = (lab > 0) & ~cut[lab]; src = base & (dep >= FRAY * PPM) & ~float_ & np.where(lab > 0, dep >= (near[lab] + 0.2) * PPM, True)
    front = ndi.grey_closing(np.where(np.isfinite(r), r, 0), 3 * PPM, mode='wrap'); ys, xs = np.nonzero(base & (lab == 0) & (dep <= front.max() + 1)); k = dep[ys, xs] <= front[cKDTree(C).query(np.stack([xs, ys], 1))[1]] + 1 if len(ys) else np.zeros(0, bool); src[ys[k], xs[k]] = False      # (the narrow strip of ground that is drawn between such a thing and the edge, frayed as it may be, is where the border begins)
    ix = ndi.distance_transform_edt(~src, return_distances=False, return_indices=True); new = lbl[ix[0], ix[1]]; new[float_] = lbl[float_]; new[~mask(mid)] = -1; o = mask(outer)
    zone = o & ~mask(inner); return dict(lbl=new, cut=o & ~mask(mid), zone=zone, hides=zone & float_, obj=border(outer, inner, b))

def fitted(a, x, y, H, W):
    """The reading a of a picture (vectorize.analyse), laid into a canvas of H x W px with its corner at (x, y): what of the picture lies outside is cut off, what of the canvas lies outside the picture is cloth"""
    lbl = np.full((H, W), -1, a['lbl'].dtype); q = a['lbl']; h, w = q.shape; y0, x0, y1, x1 = max(y, 0), max(x, 0), min(y + h, H), min(x + w, W); lbl[y0:y1, x0:x1] = q[y0 - y:y1 - y, x0 - x:x1 - x]
    return dict(a, lbl=lbl)
