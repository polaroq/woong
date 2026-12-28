"""What is read as lettering is looked at once more, in the picture itself.

When the colours of a picture are read they are cleaned: what is narrower than about half a millimetre is taken for a fringe or a speck and goes to what lies round it. A drawing loses nothing by that, thread closes such
a gap anyway. Small lettering loses what makes a letter that letter: the two holes of a B, the gap between the legs of an R, the bay of an E. A person who sees that a word stands there looks closer; so does this: in and
round every letter there are two colours only, its own and the one that lies round it, and every place belongs to the one it has more of. Nothing is made up: a hole that is not in the picture does not come."""
import numpy as np, cv2
from scipy import ndimage as ndi

_K3 = np.ones((3, 3), np.uint8)

def _seen(X, frame, H, W, y0, y1, x0, x1, k=3):
    """The picture X (float, 4 colours) as it lies on the places y0:y1, x0:x1 of a canvas of H x W: each the mean of k x k points in it"""
    fx, fy, fw, fh = frame or (0.0, 0.0, 1.0, 1.0); h, w = X.shape[:2]; at = lambda a, b: (np.arange(a * k, b * k) + 0.5) / k
    px = ((at(x0, x1) / W - fx) / fw * w - 0.5).astype(np.float32); py = ((at(y0, y1) / H - fy) / fh * h - 0.5).astype(np.float32)
    g = cv2.remap(X, np.repeat(px[None], len(py), 0), np.repeat(py[:, None], len(px), 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return cv2.resize(g, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)

def look(X, frame, lbl, words, ppm, reach=0.5, least=0.05, other=45.0, pure=0.35):
    """The letters of `words` as they are drawn. X: the picture, 4 colours a place (finelines.mixed); frame: where it lies in the canvas; lbl: the colour map (canvas). Lengths in mm:
    reach: how far from what was read as a letter its edge may lie; least: mm2 a hole must have to be one; other: what is further than this from every mix of the two colours is a third one and stays as it was read; pure: a hole
    shows what lies behind the letter, at most this share of the letter's colour is left in its middle.
    -> lbl, words (new lists, where something changed; the old ones stay as they are), [(text, holes opened, mm2 changed)]"""
    H, W = lbl.shape; out = lbl.copy(); new = []; told = []; d = int(round(reach * ppm)); far_ = 3
    for w in words:
        if not w.get('cells'): new.append(w); continue
        c = w['colour']; xs, ys = np.concatenate([q['xs'] for q in w['cells']]), np.concatenate([q['ys'] for q in w['cells']]); pad = d + 12
        y0, y1, x0, x1 = max(int(ys.min()) - pad, 0), min(int(ys.max()) + 1 + pad, H), max(int(xs.min()) - pad, 0), min(int(xs.max()) + 1 + pad, W); sub = out[y0:y1, x0:x1]
        num = np.zeros(sub.shape, np.int32)
        for i, q in enumerate(w['cells'], 1): num[q['ys'] - y0, q['xs'] - x0] = i
        L = num > 0; away = ndi.distance_transform_edt(~L); far = (away >= far_) & (sub != c)
        if not far.any() or L.sum() < 20: new.append(w); continue
        iy, ix = ndi.distance_transform_edt(~far, return_distances=False, return_indices=True); g = _seen(X, frame, H, W, y0, y1, x0, x1); O = g[iy, ix]; ol = sub[iy, ix]
        gap = np.linalg.norm(g - O, axis=2); s = np.sort(gap[L]); P = np.median(g[L & (gap >= s[int(0.8 * (len(s) - 1))])], 0); v = P - O; den = (v * v).sum(2)
        t = ((g - O) * v).sum(2) / np.maximum(den, 1.0); rest = np.linalg.norm(g - O - t[..., None] * v, axis=2); two = (den >= 40.0 ** 2) & (rest <= other)
        lose = L & two & (t < 0.5); gain = ~L & (away <= d) & (sub == ol) & two & (t >= 0.5); N = L & ~lose | gain
        lab, k = ndi.label(N, _K3)                                  # (what was gained has to go on from the letter)
        if k: N &= np.concatenate([[False], np.atleast_1d(ndi.maximum(L & ~lose, lab, range(1, k + 1))) > 0])[lab]
        hl, k = ndi.label(~N); holes = 0                            # holes that were not there before: they show what lies behind the letter, or they are dirt
        if k:
            n_ = np.bincount(hl.ravel(), minlength=k + 1); edge = np.zeros(k + 1, bool); edge[np.unique(np.concatenate([hl[0], hl[-1], hl[:, 0], hl[:, -1]]))] = True; fresh = np.zeros(k + 1, bool)
            for j, sl in enumerate(ndi.find_objects(hl), 1): m = hl[sl] == j; fresh[j] = not edge[j] and L[sl][m].mean() > 0.8
            low = np.concatenate([[1.0], np.atleast_1d(ndi.minimum(t, hl, range(1, k + 1)))]); good = fresh & (n_ >= least * ppm ** 2) & (low <= pure)
            if good.sum() > 2 * len(w['cells']) + 2: good[:] = False      # more holes than letters have: that is wear or a pattern
            N |= (fresh & ~good)[hl]; holes = int(good.sum())
        ch = N != L
        if not ch.any(): new.append(w); continue
        jy, jx = ndi.distance_transform_edt(~L, return_distances=False, return_indices=True); num2 = np.where(N, num[jy, jx], 0); cells = []; lab, k = ndi.label(N, _K3)
        for j, sl in enumerate(ndi.find_objects(lab), 1):           # (a shape that stands by itself now is one letter's, wherever two were cut apart that seemed to touch)
            m = lab[sl] == j; v = np.bincount(num2[sl][m], minlength=len(w['cells']) + 1); num2[sl][m] = v.argmax() if v.max() >= 0.7 * v.sum() else num2[sl][m]
        for i, q in enumerate(w['cells'], 1):
            yy, xx = np.nonzero(num2 == i); cells.append(dict(q, ys=yy + y0, xs=xx + x0) if len(yy) >= 0.5 * len(q['ys']) else q)      # (a letter that would lose half of itself is no letter seen badly, it is seen wrongly: it stays)
            if cells[-1] is q: N[q['ys'] - y0, q['xs'] - x0] = True
        ch = N != L; sub[ch & N] = c; put = ch & ~N; sub[put] = ol[put]; new.append(dict(w, cells=cells)); told.append((w['text'], holes, round(float(ch.sum()) / ppm ** 2, 2)))
    return out, new, told
