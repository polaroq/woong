"""What the judge says about single places of the picture's colour map, before the engine reads anything from it. A drawing holds more than what is to be sewn - a flaw, a scratch, a crumb of colour -, and the map cannot always tell where one thing ends:
  shown(...)      gaps: what the drawing closes in there shows the cloth
  cloth(...)      a plain ground that runs to the edge of the picture and is the cloth: it is not sewn
  left_out(...)   flaws: that place takes the colour of what lies round it, so the ground goes through
  worn(...)       a drawing that is made to look worn: its scratches are closed and its crumbs go, the shapes stay
  parted(...)     one piece that is two things: it is parted along a line the judge draws
Places are shares of the picture's width and height (frame: where the picture lies in the canvas)."""
import numpy as np, cv2
from scipy import ndimage as ndi
import geom
from strokes import R, PPM

_K3 = np.ones((3, 3), bool)
def _at(p, H, W, frame):
    fx, fy, fw, fh = frame or (0, 0, 1, 1); return min(max(int((fy + p[1] * fh) * H), 0), H - 1), min(max(int((fx + p[0] * fw) * W), 0), W - 1)

def shown(lbl, at, frame):
    """The colour map without the places that the judge says are open: what the drawing closes in there is no thing but a gap one sees the cloth through (between an arm and the body, in a handle)"""
    H, W = lbl.shape; lbl = lbl.copy()
    for p in at:
        r, c = _at(p, H, W, frame)
        if lbl[r, c] >= 0: k = ndi.label(lbl == lbl[r, c], _K3)[0]; lbl[k == k[r, c]] = -1
    return lbl

def cloth(lbl, c):
    """The colour map without colour c, if that is the ground the picture ends with (picture: {"cloth": "#000000"}: a white chess piece on a black square is sewn in white on black cloth; what the drawing closes in and has the same colour
    is a gap in it). A colour that does not run along the edge of the picture (`cloth_edge_share`) is something drawn, whatever colour the shirt has: it stays"""
    rim = np.r_[lbl[0], lbl[-1], lbl[:, 0], lbl[:, -1]]; return np.where(lbl == c, -1, lbl) if c is not None and (rim == c).mean() >= R('cloth_edge_share') else lbl

def left_out(lbl, at, frame):
    """The colour map as if these places had not been drawn: each takes the colour that lies along most of its edge (it may be the cloth). Places beside each other are left out together"""
    H, W = lbl.shape; q = np.zeros((H, W), bool); num = {}
    for p in at:
        r, c = _at(p, H, W, frame)
        if lbl[r, c] < 0: continue
        k = num.setdefault(int(lbl[r, c]), None)
        if k is None: k = num[int(lbl[r, c])] = ndi.label(lbl == lbl[r, c], _K3)[0]
        q |= k == k[r, c]
    return gone(lbl, q)

def gone(lbl, q):
    """The colour map without what is drawn at q (mask): each connected part of it takes the colour that lies along most of its edge"""
    out = lbl.copy(); lab, n = ndi.label(q, _K3)
    for j, sl in enumerate(ndi.find_objects(lab), 1):
        b = tuple(slice(max(s.start - 2, 0), s.stop + 2) for s in sl); m = lab[b] == j; rim = ndi.binary_dilation(m, _K3) & ~m & (lab[b] == 0)
        if rim.any(): v, n_ = np.unique(lbl[b][rim], return_counts=True); out[b][m] = v[int(n_.argmax())]
    return out

def worn(lbl, words=(), frame=None):
    """The colour map of a drawing that is made to look worn (picture: {"worn": "clean"}): scratches and holes narrower than a gap that stays open in thread (`letter_opening_min_mm`) are closed, crumbs that are smaller than the smallest thing one can sew go.
    words: boxes (shares of the picture) of what is written: there only holes are closed, for the narrow gaps between and round letters are what they are read by"""
    art = lbl >= 0; w = R('worn_gap_mm'); k = geom.ell(w); c = np.pad(art.astype(np.uint8), 40); c = cv2.morphologyEx(c, cv2.MORPH_CLOSE, k)[40:-40, 40:-40] > 0
    for q in words: (r0, c0), (r1, c1) = _at(q[:2], *lbl.shape, frame), _at(q[2:], *lbl.shape, frame); b = (slice(r0, r1 + 1), slice(c0, c1 + 1)); c[b] = art[b]
    ix = ndi.distance_transform_edt(~art, return_distances=False, return_indices=True); out = np.where(c, lbl[ix[0], ix[1]], -1)
    hl, n = ndi.label(~(out >= 0)); small = np.bincount(hl.ravel(), minlength=n + 1) < R('worn_hole_mm2') * PPM ** 2; small[0] = False; small[np.unique(np.r_[hl[0], hl[-1], hl[:, 0], hl[:, -1]])] = False; out = np.where(small[hl], lbl[ix[0], ix[1]], out)      # (holes the scratches left)
    al, n = ndi.label(out >= 0, _K3); ln = np.bincount(al.ravel(), minlength=n + 1); ln[0] = 0; out[(ln < R('worn_crumb_mm2') * PPM ** 2)[al] & (al > 0)] = -1; return out

def parted(M, lines, frame):
    """lines: [[[x, y], ...]] - each goes across one coloured piece. M: {colour: mask}. -> [(mask, colour)]: what each line cuts off (the smaller sides), and the numbers of the lines that cut nothing off"""
    H, W = next(iter(M.values())).shape; out = []; no = []
    for i, ln in enumerate(lines):
        p = np.array([_at(v, H, W, frame)[::-1] for v in ln], np.int32); b = np.zeros((H, W), np.uint8); cv2.polylines(b, [p], False, 1, 2); on = b > 0; c = max(M, key=lambda c: int((M[c] & on).sum())); m = M[c].copy()
        for q, d in out: m &= ~(q & (d == c))
        lab, _ = ndi.label(m, _K3); hit = np.bincount(lab[on], minlength=int(lab.max()) + 1); hit[0] = 0
        if not hit.any(): no.append(i); continue
        q = lab == hit.argmax(); side, n = ndi.label(q & ~on); sz = np.bincount(side.ravel(), minlength=n + 1); sz[0] = 0; big = [k for k in np.argsort(-sz) if sz[k] >= R('blob_min_mm2') * PPM ** 2]
        if len(big) < 2: no.append(i); continue
        ix = ndi.distance_transform_edt(~np.isin(side, big), return_distances=False, return_indices=True); near = np.where(q, side[ix[0], ix[1]], 0); out += [(near == k, c) for k in big[1:]]
    return out, no
