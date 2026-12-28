"""One satin column over a whole shape: a dot, a star, a bar, a crescent, a belt, a ring. Its two rails ARE the smooth outline of that shape (rails.Edge), as with outlines (linework.py) and letters.

across   parallel stitches from edge to edge, square to one axis. The rails are what the outline has farthest left and farthest right at every height on that axis.
along    the column follows the middle line of the shape; its rails are the parts of the outline on either side of it and its last stitches lie along the end edges (linework.column).
best     of the ways that cover the shape the one whose stitches meet its edges squarest and run most evenly: a round dot and a star get parallel stitches, a box stitches along its ends, a crescent
         stitches that turn with it."""
import numpy as np, cv2
from scipy.spatial import cKDTree
import rails as RL, linework as LW
from lettering import sew as SW, ownrails as OR
from strokes import R, PPM
PAD = 6

def _mirror(q, p, ax):
    """How much of the shape falls on itself, folded over along the axis (p: its cells)"""
    m = p.mean(0); v = p - m; r = (2 * (v @ ax)[:, None] * ax - v + m).round().astype(int); ok = (r[:, 0] >= 0) & (r[:, 0] < q.shape[1]) & (r[:, 1] >= 0) & (r[:, 1] < q.shape[0]); return float(q[r[ok, 1], r[ok, 0]].sum()) / len(p)

def _unit(a): return np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])

def folds(q, p, need=0.95):
    """The axes along which the shape falls on itself (none for one that does so along nearly every axis: a disc)"""
    p = p[::max(1, len(p) // 1500)]; A = np.arange(0, 180, 4.0); m = np.array([_mirror(q, p, _unit(a)) for a in A])
    if (m >= need).mean() > 0.6: return []
    out = []
    for k in np.flatnonzero((m >= np.roll(m, 1)) & (m > np.roll(m, -1)) & (m >= need - 0.12)):
        a = max(np.arange(A[k] - 3, A[k] + 3.1, 1.0), key=lambda a: _mirror(q, p, _unit(a)))
        if _mirror(q, p, _unit(a)) >= need: out.append(_unit(a))
    return out

def axes(q):
    """The directions a compact shape may have: its longest way, the sides of the smallest box round it. A shape that is the same on both sides of an axis (a heart, a drop, a star) is sewn the
    same on both sides: along that one or square to it."""
    ys, xs = np.nonzero(q); p = np.stack([xs, ys], 1).astype(np.float32); v = np.linalg.eigh(np.cov((p - p.mean(0)).T))[1][:, 1]
    (_, (a, b), an) = cv2.minAreaRect(p); u = _unit(an); f = folds(q, p); got = []
    for o in [w for g in f for w in (g, np.array([-g[1], g[0]]))] or ([v, u, np.array([-u[1], u[0]])] if a >= b else [v, np.array([-u[1], u[0]]), u]):
        o = np.asarray(o, float)
        if all(abs(float(o @ g)) < 0.995 for g in got): got.append(o)
    return got

def round_(q):
    """A disc or an oval: its area is that of the ellipse in the smallest box round it"""
    ys, xs = np.nonzero(q); (_, (a, b), _) = cv2.minAreaRect(np.stack([xs, ys], 1).astype(np.float32)); return abs(len(xs) / (np.pi / 4 * (a + 1) * (b + 1)) - 1) < 0.1

def across(q, ax, short=None, lo=None):
    """Parallel stitches square to the axis ax, from edge to edge. -> L, R (the same number of points, in the coordinates of q) or None"""
    short = R('satin_end_short_mm') * PPM if short is None else short; lo = R('tip_draw_mm') * PPM if lo is None else lo; E = RL.edge_of(np.pad(q, PAD))
    if not E.ok: return None
    c = max(E.curves, key=lambda c: float(np.ptp(c['p'][:, 0]) * np.ptp(c['p'][:, 1])))['p'] - PAD; ax = np.asarray(ax, float); lat = np.array([-ax[1], ax[0]]); h, x = c @ ax, c @ lat; h1, x1 = np.roll(h, -1), np.roll(x, -1)
    a, b = float(h.min()) + short, float(h.max()) - short
    if b - a < 2: return None
    lv = np.linspace(a, b, max(int(round((b - a) / 2.0)), 2) + 1); m = (h[None] <= lv[:, None]) != (h1[None] <= lv[:, None]); t = (lv[:, None] - h[None]) / np.where(np.abs(h1 - h) < 1e-9, 1e-9, h1 - h)[None]; v = x[None] + t * (x1 - x)[None]
    lo_, hi_ = np.where(m, v, np.inf).min(1), np.where(m, v, -np.inf).max(1); ok = np.isfinite(lo_) & np.isfinite(hi_) & (hi_ - lo_ >= lo)
    if ok.sum() < 3: return None
    i, j = int(np.argmax(ok)), len(ok) - int(np.argmax(ok[::-1])); lv, lo_, hi_ = lv[i:j], lo_[i:j], hi_[i:j]
    if len(lv) < 3 or not (np.isfinite(lo_) & np.isfinite(hi_)).all(): return None
    return lv[:, None] * ax + hi_[:, None] * lat, lv[:, None] * ax + lo_[:, None] * lat

def ring(q):
    """A closed band: its outer and its inner outline, begun side by side. -> L, R (the last pair is the first) or None"""
    E = RL.edge_of(np.pad(q, PAD)); c = sorted((c['p'] for c in E.curves), key=lambda p: -float(np.ptp(p[:, 0]) * np.ptp(p[:, 1])))
    if len(c) != 2: return None
    A, B = c; ar = lambda p: float((p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]).sum()); B = B if ar(A) * ar(B) > 0 else B[::-1]; t = cKDTree(A); d, j = t.query(B); i = int(np.argmin(np.abs(d - np.median(d)))); A = np.roll(A, -int(j[i]), 0); B = np.roll(B, -i, 0)
    L, Rr = OR.pair(np.vstack([A, A[:1]]), np.vstack([B, B[:1]]), float(np.median(d)), LW.STEP, True); return L - PAD, Rr - PAD

def along(q, C, closed=False):
    """A column along the middle line C of the shape q. -> L, R or None"""
    if closed: return ring(q)
    E = RL.edge_of(np.pad(q, PAD)); C = np.asarray(C, float) + PAD
    if not E.ok or len(C) < 3: return None
    L = float(LW._cum(C)[-1]); C = RL._resample_n(C, max(int(round(L / LW.STEP)), 4) + 1); d = np.maximum(E.tree.query(C)[0], 1.0)
    X = LW.Lines(E, [dict(xy=C, h=d, w=2 * float(np.median(d)), s=LW._cum(C), rel=(0, len(C) - 1))], [[(0, 0)]], {0: dict(C=C, w=2 * d, closed=False)})
    A, B = X.column(0, 0, len(C) - 1, ('free', 'free'), R('satin_end_short_mm') * PPM, R('tip_draw_mm') * PPM / 2, R('line_end_under_share'))
    return (A - PAD, B - PAD) if len(A) >= 3 else None

def cost(L, Rr):
    """How far the stitches are from square to the edges (the mean of cos2 of that angle over the length of both rails), and how unevenly the two rails advance (0: the same all along, 1: one stands still)"""
    s = L - Rr; w = np.hypot(*s.T); s = s / np.maximum(w, 1e-6)[:, None]; sm = s[:-1] + s[1:]; sm = sm / np.maximum(np.hypot(*sm.T), 1e-6)[:, None]; tot = sl = 0.0; adv = []
    for P in (L, Rr): d = np.diff(P, axis=0); n = np.hypot(*d.T); sl += float((((d * sm).sum(1) / np.maximum(n, 1e-6)) ** 2 * n).sum()); tot += float(n.sum()); adv.append(np.abs(d[:, 0] * sm[:, 1] - d[:, 1] * sm[:, 0]))
    a, b = adv; m = np.maximum(a, b); return sl / max(tot, 1e-6), float((m - np.minimum(a, b)).sum() / max(float(m.sum()), 1e-6))

def notch(L, Rr):
    """Parallel stitches: how far a rail goes in between two places where it lies further out (px), and the length of the stitch there: the gap between two fingers, the two points of a tuft"""
    lat = L[0] - Rr[0]; lat = lat / max(float(np.hypot(*lat)), 1e-6); a, b = L @ lat, -(Rr @ lat); w = a + b; out = (0.0, 1.0)
    for r in (a, b):
        d = np.minimum(np.maximum.accumulate(r), np.maximum.accumulate(r[::-1])[::-1]) - r; k = int(np.argmax(d / np.maximum(w, 1.0))); out = max(out, (float(d[k]), float(w[k])), key=lambda v: v[0] / max(v[1], 1.0))
    return out

def step(L, Rr):
    """Parallel stitches: how far (px) a rail jumps in or out along the stitches: from the bar of a T to its stem, a part that sticks out with a square end. The end edges of the column, the arm
    of a star (it comes to a point) and a notch (above) are none."""
    lat = L[0] - Rr[0]; lat = lat / max(float(np.hypot(*lat)), 1e-6); ax = np.array([-lat[1], lat[0]]); h = L @ ax; h = np.abs(h - h[0]); a, b = L @ lat, -(Rr @ lat); near = max(4.0, 0.15 * float(np.median(a + b))); most = 0.0
    for r in (a, b):
        g = np.diff(r) / np.maximum(np.diff(h), 1e-6); g = np.where(np.abs(g) >= 2.75, np.sign(g), 0); t = []                # (within 20 degrees of the stitches)
        for k in np.flatnonzero(g):
            if t and t[-1][2] == g[k] and h[k] - h[t[-1][1]] < 3: t[-1][1] = int(k) + 1
            else: t.append([int(k), int(k) + 1, int(g[k])])
        if t and t[0][2] > 0 and h[t[0][0]] < near: t = t[1:]
        if t and t[-1][2] < 0 and h[-1] - h[t[-1][1]] < near: t = t[:-1]
        k = 0
        while k < len(t):
            i, j, sg = t[k]; up = abs(float(r[j] - r[i]))
            if sg > 0 and k + 1 < len(t) and t[k + 1][2] < 0:        # out and back
                i2, j2, _ = t[k + 1]; top = float(r[i:j2 + 1].max()); H = top - max(float(r[i]), float(r[j2])); wd = [float(np.ptp(h[i + np.flatnonzero(r[i:j2 + 1] >= top - v * H)])) for v in (0.2, 0.8)]
                if wd[0] > 0.6 * wd[1]: most = max(most, min(up, abs(float(r[j2] - r[i2]))))
                k += 2; continue
            if (sg < 0 and k + 1 < len(t) and t[k + 1][2] > 0): k += 2; continue
            most = max(most, up); k += 1
    return most

def swell(L, Rr):
    """A column that follows its shape: how many times wider it gets within one width of its length (not at a tip), and how many times wider it is on both sides of its narrowest place"""
    w = np.hypot(*(L - Rr).T); w = np.maximum(np.convolve(np.pad(w, 2, mode='edge'), np.ones(5) / 5, 'valid') if len(w) >= 5 else w, 1.0); C = (L + Rr) / 2; s = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]); most = 1.0
    for v, t in ((w, s), (w[::-1], s[-1] - s[::-1])):                # from a narrow part into a wide one, both ways round
        j = np.minimum(np.searchsorted(t, t + v), len(v) - 1); q = v[j] / v; ok = t >= 1.5 * v[j]; most = max(most, float(q[ok].max()) if ok.any() else 1.0)
    return most, float((np.minimum(np.maximum.accumulate(w), np.maximum.accumulate(w[::-1])[::-1]) / w).max())

def corner(L, Rr):
    """The sharpest turn (degrees) the whole column makes in one place: how much the direction of its edges changes within 0.7 of its width to either side (a corner whose point is blunted is still
    one), taken on the rail that turns less there: round the outside of a bend that rail turns slowly however tight the bend is (80 degrees where the inside has no radius at all)."""
    wd = float(np.median(np.hypot(*(L - Rr).T))); leg = max(3.0, 0.7 * wd); k = max(1.5, 0.15 * wd); out = []
    for P in (L, Rr):
        u = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); keep = np.concatenate([[True], np.diff(u) > 1e-6]); at = lambda v: np.stack([np.interp(v, u[keep], P[keep][:, j]) for j in (0, 1)], 1); dr = lambda v: at(v + k) - at(v - k)
        a, b = dr(u - leg), dr(u + leg); t = np.degrees(np.arccos(np.clip((a * b).sum(1) / np.maximum(np.hypot(*a.T) * np.hypot(*b.T), 1e-6), -1, 1))); t[(u < leg + k) | (u > u[-1] - leg - k)] = 0; out.append(t)
    return float(np.minimum(*out).max())

def crossing(L, Rr, m):
    """How much of its own ground (px2) the column covers twice; m: what it covers"""
    q = np.stack([L[:-1], L[1:], Rr[1:], Rr[:-1]], 1); x, y = q[..., 0], q[..., 1]; return max(0.0, float(np.abs((x * np.roll(y, -1, 1) - np.roll(x, -1, 1) * y).sum(1)).sum() / 2) - float(m.sum()))

def body(L, Rr, shape):
    m = np.zeros(shape, np.uint8)
    for i in range(len(L) - 1): cv2.fillPoly(m, [np.round(np.array([L[i], L[i + 1], Rr[i + 1], Rr[i]]) * 16).astype(np.int32)], 1, cv2.LINE_8, 4)
    return m > 0

def obj(L, Rr, **more):
    C = (L + Rr) / 2; idx = SW.thin(L, Rr, 0.8 * PPM, 0.035 * PPM); w = np.hypot(*(L - Rr).T)
    return dict(kind='satin', c=C[idx], L=L[idx], R=Rr[idx], width=float(np.median(w)) / PPM, length=float(np.hypot(*np.diff(C, axis=0).T).sum()) / PPM, chain=-1, poly=np.vstack([L, Rr[::-1]]).round().astype(np.int32), deps=set(), full=(L, Rr), **more)
