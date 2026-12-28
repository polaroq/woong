"""The two jobs of the colour of a ground.

On a badge the colour of the ground is used twice. It is the plate everything lies on, and it draws the lines inside the light figures: the edge of a lapel, the feathers of a wing, the scales of a snake. In the picture
both run into each other without an edge, and whoever reads them as one thing gets one of them wrong: the whole colour a ground - and the fine lines close up when it is sewn; the whole colour a line - and a contour that
nobody has drawn runs round every letter and eats into it.

What separates them is what thread can do. Two things that are sewn beside each other leave a gap between them; below about a millimetre it closes ('openings under 0.8-1 mm close', lettering_details.md, LD 31). There
the light thing is sewn through and the line goes on top of it, in the colour of the ground. Every wider place is the plate: it is laid first, as one tatami, the things go on it, it shows between them - and no line
runs along it ('a colour that meets another without a line: nothing', 64 of 72 cases, outline_cases_seen.md).

  drawn(...)   which places of the ground's colour are drawn ON things:
    lines      a strip between two things, or into one, is a line from end to end or it is none: it is one if a third of its length (or 3 mm of it) is narrower than `plate_line_mm`; the knots where several of them
               meet belong to them. A fold runs from its tip to its mouth, where the thing it lies on ends (`plate_fold_opens_mm`); a gap that opens into the ground (between two feathers) is a line only as
               far as it would close when it is sewn, from there on the ground shows (carried). A short notch that opens to the ground at one end only (`plate_notch_min_length_mm`) is a corner of the ground: it stays open
    marks      closed in by one thing (a nostril, the inside of an ear, an eye with its white), up to `detail_on_top_max_mm` wide: larger ones show the plate. And whatever dark place the judge named, as far as the
               thing it lies on reaches round it (a fold that opens to the ground)
Letters and a frame that runs round everything draw no lines: beside them, and inside a letter, the plate shows."""
import numpy as np, cv2
from scipy import ndimage as ndi
from skimage.morphology import skeletonize
import punch as P, strokes as ST
PPM, R = P.PPM, P.R
_K3 = np.ones((3, 3), np.uint8)

def _disc(mm): r = max(int(round(mm * PPM)), 1); r += 1 - r % 2; return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))
def closed(q, mm):
    """q with every gap filled that a disc of mm does not get into"""
    p = int(mm * PPM) + 2; return cv2.morphologyEx(np.pad(q.astype(np.uint8), p), cv2.MORPH_CLOSE, _disc(mm))[p:-p, p:-p] > 0
def _crop(sl, pad, H, W): return tuple(slice(max(s.start - pad, 0), min(s.stop + pad, l)) for s, l in zip(sl, (H, W)))
def _wide(q): return 2 * float(cv2.distanceTransform(np.pad(q, 1).astype(np.uint8), cv2.DIST_L2, 5).max()) / PPM

def frames(lab, n, art):
    """The pieces that run round everything as a line: what they enclose is nearly half of the picture or more, they themselves are a quarter of that at most. -> bool per piece"""
    out = np.zeros(n + 1, bool); A = float(art.sum())
    for j, sl in enumerate(ndi.find_objects(lab, n), 1):
        if sl is None or (sl[0].stop - sl[0].start) * (sl[1].stop - sl[1].start) < 0.45 * A: continue
        m = lab[sl] == j; f = float(ndi.binary_fill_holes(m).sum()); out[j] = f > 0.45 * A and m.sum() < 0.25 * f
    return out

def thin_mm(I, T, art):
    """How much of the colour I (its pixels) are lines: mm of strips of it that lie between places of the colour T nearer to each other than a line may swell to; what runs round everything is a frame, no line"""
    lab, n = ndi.label(I, _K3); fr = frames(lab, n, art); q = closed(T, R('plate_line_swells_mm')) & I & ~fr[lab]; sk = skeletonize(q); lc, k = ndi.label(sk, _K3); L = np.bincount(lc.ravel(), minlength=k + 1)[1:] / PPM; return float(L[L >= R('plate_notch_min_length_mm')].sum())

def strips(far, thin):
    """far: the gaps narrower than a line may swell to, thin: those that would close. Strip by strip (from knot to knot, along the middle): is it a line? -> mask of the lines"""
    sk = skeletonize(far); nb = ndi.convolve(sk.astype(np.int16), _K3.astype(np.int16), mode='constant') - 1; node = sk & (nb >= 3); br, k = ndi.label(sk & ~node, _K3)
    if not k: return np.zeros(far.shape, bool)
    L = np.bincount(br.ravel(), minlength=k + 1); t = np.bincount(br[thin], minlength=k + 1); ok = (t >= L / 3) | (t >= R('plate_notch_min_length_mm') * PPM); ok[0] = False; short = L < R('plate_line_min_length_mm') * PPM; short[0] = False
    lc, m = ndi.label(far, _K3); best = np.zeros(m + 1, bool); best[np.unique(lc[ok[br]])] = True; best[0] = False                  # a short bit between two knots goes with the strips it joins
    d, (iy, ix) = ndi.distance_transform_edt(br == 0, return_indices=True); own = br[iy, ix]; long_no = ~ok & ~short; return far & best[lc] & ~long_no[own]

def carried(line, I, keep_off):
    """A line does not stop where it gets a little wider than the others: a fold is drawn in one go from its tip to the place where it opens into the ground. line: the strips that are lines; keep_off: letters, frames, cloth.
    Every strip that begins at a tip goes on along the middle of its gap to the next knot, or to the mouth, where its sides part (`plate_fold_opens_ratio`) - if it comes there before it is wider than `plate_fold_opens_mm`. One that comes
    from a knot goes on to the next knot only, and only if what is added is no longer than the line itself: else the gap is a wide one with one narrow place. Where it opens into the ground instead (the gap between two feathers), the two
    things part: from where the gap is wide enough to stay open (`plate_line_mm`) it shows the plate, and the line ends there, no thicker than it was. -> the mask with these parts"""
    if not line.any(): return line
    B, hubs, tips = ST.build_graph(I, ndi.distance_transform_edt(I)); off = ndi.distance_transform_edt(~keep_off) if keep_off.any() else np.full(I.shape, 1e9); at = np.full(I.shape, -1, np.int32); add = []; off_ = []; n = 0
    for b in B:
        q = b['xy'].round().astype(int); m = len(q); at[q[:, 1], q[:, 0]] = np.arange(n, n + m); on = line[q[:, 1], q[:, 0]]; ok = np.zeros(m, bool); cut = np.zeros(m, bool); add.append(ok); off_.append(cut); n += m
        if not on.any() or on.all(): continue
        w, s, free = 2 * b['h'] / PPM, b['s'] / PPM, off[q[:, 1], q[:, 0]] > b['h'] + 1.5; k_ = np.flatnonzero(on); i0, i1 = int(k_[0]), int(k_[-1]); own = float(s[i1] - s[i0])
        for d, i, end in ((-1, i0, 0), (1, i1, m - 1)):
            k, hub, mouth = i, b['ends'][0 if d < 0 else 1][0] == 'hub', False
            while k != end and w[k + d] <= R('plate_fold_opens_mm') and free[k + d]:
                f = min(max(k + 8 * d, 0), m - 1)                   # its two sides part: the mouth of the gap. Up to a knot close by it goes all the same: there it meets the others
                if w[f] - w[k] > R('plate_fold_opens_ratio') * abs(s[f] - s[k]) and not (hub and abs(s[end] - s[k]) <= 1.5 * w[k] and w[min(k, end):max(k, end) + 1].max() <= R('plate_fold_opens_mm')): mouth = True; break
                k += d
            tip = b['ends'][1 if d < 0 else 0][0] == 'tip' and ((i1 >= m - 1 - 5) if d < 0 else i0 <= 5)
            if k != i and (k == end or mouth and tip) and (tip or abs(s[k] - s[i]) <= max(own, R('plate_line_min_length_mm'))): ok[min(i, k):max(i, k) + 1] = True
            elif not tip and i != end:                              # it opens into the ground: back to where the gap would close
                k = i
                while abs(s[k] - s[i]) < own / 2 and w[k] > R('plate_line_mm'): k -= d
                if k != i and w[k] <= R('plate_line_mm'): cut[min(i, k + d):max(i, k + d) + 1] = True; cut[i:] |= d > 0; cut[:i + 1] |= d < 0
    add, off_ = np.concatenate(add), np.concatenate(off_)
    if not add.any() and not off_.any(): return line
    d, (iy, ix) = ndi.distance_transform_edt(at < 0, return_indices=True); a_ = at[iy, ix]; return (line & ~off_[a_]) | (I & add[a_] & (d <= R('plate_fold_opens_mm') * PPM))

def drawn(I, lab, n, skip, one, said, art):
    """I: the pixels of the ground's colour.  lab: the pieces of every other colour (1..n), 0 elsewhere.  skip: per piece, is it a letter, the shadow of one?  one: per piece the thing it is part of, as far as somebody said.
    said: [dict(x, y (px), hosts: [pieces] or None, name)] - the places of this colour that the judge named as things of their own.  -> mask of the lines and marks, rows for the report"""
    H, W = I.shape; skip = skip | frames(lab, n, art); T = (lab > 0) & ~skip[lab]; rows = []
    if not T.any(): return np.zeros((H, W), bool), rows
    # ---- lines: where a gap would close
    un, _ = ndi.label(I, _K3); thin = closed(T, R('plate_line_mm')) & I; far = closed(T, R('plate_line_swells_mm')) & I; line = strips(far, thin)
    if line.any():                                                  # the knots where they meet
        rc, k = ndi.label(I & ~line, _K3); knot = np.zeros(k + 1, bool)
        for j, sl in enumerate(ndi.find_objects(rc), 1):
            b = _crop(sl, 2, H, W); q = rc[b] == j
            if q.sum() > (2 * R('plate_line_swells_mm') * PPM) ** 2 or _wide(q) > 1.4 * R('plate_line_swells_mm'): continue
            rim = (cv2.dilate(q.astype(np.uint8), _K3) > 0) & ~q; knot[j] = not (rim & (skip[lab[b]] | ~art[b])).any() and (rim & line[b]).sum() >= 0.25 * rim.sum()
        line |= knot[rc]
        lc, k = ndi.label(line, _K3); keep = np.zeros(k + 1, bool)  # a notch: it opens to the ground at one place only
        for j, sl in enumerate(ndi.find_objects(lc), 1):
            b = _crop(sl, 2, H, W); q = lc[b] == j; _, mouths = ndi.label((cv2.dilate(q.astype(np.uint8), _K3) > 0) & I[b] & ~q, _K3); n_ = skeletonize(np.pad(q, 1)).sum() / PPM
            keep[j] = n_ >= (R('plate_notch_min_length_mm') if mouths == 1 else R('plate_line_min_length_mm')) if mouths else q.sum() >= R('blob_min_mm2') * PPM ** 2
        line = keep[lc]
        line = carried(line, I, (skip[lab] & (lab > 0)) | ~art)
    # ---- marks: closed in by one thing (what lies inside the mark itself, the white of an eye, is on it)
    mark = np.zeros((H, W), bool)
    for j, sl in enumerate(ndi.find_objects(un), 1):
        b = _crop(sl, 2, H, W); q = un[b] == j; full = ndi.binary_fill_holes(q); rim = (cv2.dilate(full.astype(np.uint8), _K3) > 0) & ~full; v = lab[b][rim]; v = v[v > 0]
        if (rim & ~art[b]).any() or not len(v) or skip[v].any() or skip[np.unique(lab[b][full & ~q])].any(): continue
        if np.bincount(one[v]).max() >= 0.8 * int(rim.sum()) and _wide(full) <= R('detail_on_top_max_mm'): mark[b] |= q
    tot = np.bincount(lab.ravel(), minlength=n + 1)
    for s in said:                                                  # the judge named it: the thing it lies on reaches round it that far
        y, x = min(max(int(s['y']), 0), H - 1), min(max(int(s['x']), 0), W - 1)
        if not I[y, x] or mark[y, x]: continue
        h = np.isin(lab, s['hosts']) if s.get('hosts') else T; got = None
        if s.get('hosts'):                                          # and what lies on that thing beside it
            on = ~skip & (tot > 0) & (np.bincount(lab[closed(h, R('plate_mark_max_mm'))], minlength=n + 1) >= 0.9 * tot); on[0] = False; h = h | on[lab]
        for mm in np.arange(1.0, R('plate_mark_max_mm') + 0.01, 0.5):
            if closed(h, mm)[y, x]: got = mm; break
        if got is None: rows.append(dict(what='a named place of the ground', name=s.get('name'), at_mm=[round(x / PPM, 1), round(y / PPM, 1)], why='nothing reaches round it: it is the plate itself')); continue
        q, _ = ndi.label(closed(h, 1.2 * got) & I, _K3); m = q == q[y, x]; mark |= m; rows.append(dict(what='a named place of the ground', name=s.get('name'), at_mm=[round(x / PPM, 1), round(y / PPM, 1)], area_mm2=round(float(m.sum()) / PPM ** 2, 1), why=f'drawn on the thing that reaches round it ({got:.1f} mm wide)'))
    D = line | mark; rows.append(dict(what='the colour of the ground', lines_mm2=round(float(line.sum()) / PPM ** 2, 1), marks_mm2=round(float((mark & ~line).sum()) / PPM ** 2, 1), plate_mm2=round(float((I & ~D).sum()) / PPM ** 2, 1)))
    return D, rows
