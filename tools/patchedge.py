"""The edge of a patch.

A picture that is a plain shape with a motif and letters on it (a disc, a shield, a banner) is made as a patch, and the edge
of a patch is closed with satin although the drawing shows no line there. It is the one outline that is not copied from the
drawing: all 9 patches among the 198 cases have it, in 6 of them the drawing had none (outline_cases_seen.md, question 7 and
rule R1); 'a wide (generally more than 3mm) full-density satin-stitch-like edge to capture the fibers in your patch material',
sewn after the design (Campbell, how to make patches). Its colour is that of the ground, unless the judge names another.

  find(...)   is this picture such a shape, and which colour is its ground?
  -> dict(col, cut: the outer half of the border, taken out of everything under it (a fill or a line ends below the middle of
     the border), zone: all it covers, obj: the closed satin, why)

The judge decides (plan: "picture": {"edge": "patch" | "none", "edge_colour": "#rrggbb"}); without a judge the program takes a
picture for a patch only if its silhouette is one plain shape without bays, of one colour nearly all round, and other things
lie on that colour."""
import math
import numpy as np, cv2
from scipy import ndimage as ndi
import punch as P
from lettering import ownrails as OR
PPM, R = P.PPM, P.R

def _even(r, step):
    r = np.vstack([r, r[:1]]); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(r, axis=0).T))]); n = max(int(s[-1] / step), 12)
    return np.stack([np.interp(np.linspace(0, s[-1], n, endpoint=False), s, r[:, k]) for k in (0, 1)], 1)

def smooth(r, sigma):
    """A closed line, smoothed along itself (sigma in points); its corners are kept: where it turns by more than 35 degrees within 4 mm it stays as it was"""
    n = len(r); k = int(3 * sigma); w = np.exp(-0.5 * (np.arange(-k, k + 1) / sigma) ** 2); w /= w.sum(); q = np.stack([np.convolve(np.concatenate([r[-k:, j], r[:, j], r[:k, j]]), w, 'valid') for j in (0, 1)], 1)
    q += (r - q).mean(0); d = int(2 * PPM / max(np.hypot(*(np.roll(q, -1, 0) - q).T).mean(), 1e-6)); a = q - np.roll(q, d, 0); b = np.roll(q, -d, 0) - q
    turn = np.abs(np.degrees(np.arctan2(a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0], (a * b).sum(1)))); keep = ndi.maximum_filter1d((turn > 35).astype(float), 2 * d + 1, mode='wrap'); keep = ndi.uniform_filter1d(keep, max(d, 1), mode='wrap')[:, None]
    return r * keep + q * (1 - keep)

def border(sil, width):
    """A closed satin inside a shape: its outer side is the smoothed silhouette. -> satin object or None"""
    from shapely.geometry import Polygon
    import layers as L
    rs = L.rings(sil)
    if not rs: return None
    A = smooth(_even(rs[0][1], 4.0), 1.5 * PPM / 4.0); g = Polygon(A).buffer(0)
    if g.geom_type != 'Polygon': return None
    B = g.buffer(-width * PPM, join_style=1)
    if B.geom_type != 'Polygon' or B.is_empty: return None
    A, B = np.asarray(g.exterior.coords)[:-1], np.asarray(B.exterior.coords)[:-1]; area = lambda p: float((p[:, 0] * np.roll(p[:, 1], -1) - p[:, 1] * np.roll(p[:, 0], -1)).sum())
    if area(A) * area(B) < 0: B = B[::-1]
    i0 = int(np.argmax(A[:, 1])); A = np.roll(A, -i0, 0); j0 = int(np.argmin(np.hypot(*(B - A[0]).T))); B = np.roll(B, -j0, 0); cl = lambda p: np.vstack([p, p[:1]])      # it begins and ends below, where a patch is looked at least
    PL, PR = OR.pair(cl(_even(A, 2.0)), cl(_even(B, 2.0)), width * PPM, 6.0, True); j = max(1, int(round(R('loop_overlap_mm') * PPM / 6.0))); PL, PR = np.vstack([PL, PL[1:j + 1]]), np.vstack([PR, PR[1:j + 1]]); C = (PL + PR) / 2
    return dict(kind='satin', c=C, L=PL, R=PR, width=width, length=float(np.hypot(*np.diff(C, axis=0).T).sum()) / PPM, chain=0, poly=np.vstack([PL, PR[::-1]]).round().astype(np.int32), ends=['ring', 'ring'], ring=True, piece=None)

def find(M, colors, ink, art, asked, rgb):
    """M: {colour: its pixels}; ink: the line colour; asked: what the judge says about the picture. -> see above, or None"""
    say = (asked or {}).get('edge')
    if say == 'none' or not art.any(): return None
    width = R('patch_edge_mm'); lab, n = ndi.label(np.pad(art, 1), np.ones((3, 3))); sz = np.bincount(lab.ravel()); sz[0] = 0; big = ndi.binary_fill_holes(lab == sz.argmax())[1:-1, 1:-1]
    k3 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * PPM + 1, 2 * PPM + 1)); big = cv2.morphologyEx(cv2.morphologyEx(np.pad(big, 2 * PPM).astype(np.uint8), cv2.MORPH_CLOSE, k3), cv2.MORPH_OPEN, k3)[2 * PPM:-2 * PPM, 2 * PPM:-2 * PPM] > 0      # (frayed pixels of a cut-out picture are no part of the shape)
    if not big.any(): return None
    dep = cv2.distanceTransform(np.pad(big, 1).astype(np.uint8), cv2.DIST_L2, 5)[1:-1, 1:-1]; ring = (dep > 0.3 * PPM) & (dep <= 1.0 * PPM); share = {c: float((ring & M[c]).sum()) / max(int(ring.sum()), 1) for c in colors}; col = max(share, key=share.get)
    c = max(cv2.findContours(big.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea); full = cv2.contourArea(c) / max(cv2.contourArea(cv2.convexHull(c)), 1.0); other = 1 - float((M[col] & big).sum()) / max(int(big.sum()), 1)
    if say != 'patch' and (len(colors) < 2 or col == ink or sz.max() < 0.97 * sz.sum() or full < 0.96 or share[col] < 0.6 or other < 0.08 or float(big.sum()) / PPM ** 2 < 300): return None
    o = border(big, width)
    if o is None: return None
    why = 'the judge says so: a patch, its edge is closed with satin' if say == 'patch' else f'one plain shape ({full:.0%} of its hull), {share[col]:.0%} of its edge in one colour, {other:.0%} of it other things on that colour: a patch. Its edge is closed with satin although no line is drawn there'
    hexc = (asked or {}).get('edge_colour')
    if hexc: q = tuple(int(str(hexc).lstrip('#')[k:k + 2], 16) for k in (0, 2, 4)); col = min(colors, key=lambda c_: sum((a - b) ** 2 for a, b in zip(rgb[c_], q)))
    cut = art & (dep <= width / 2 * PPM); zone = np.zeros(art.shape, np.uint8); cv2.fillPoly(zone, [o['poly']], 1); zone = zone > 0
    return dict(col=col, cut=cut, zone=zone | cut, obj=o, why=why)
