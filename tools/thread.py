"""The finished work as the eye sees it: the threads of a machine file, drawn where they lie after sewing.

Two things make the needle points of a file no picture of the work. A satin is punched wider than it is drawn (pull compensation), because the thread draws the cloth together at every turn: what is seen is the drawn width again.
And a thread has a breadth of its own. So a picture of the bare needle points shows every line too thick and every gap between two satins too narrow, by up to 0.2 mm on each side.
  threads(dst, origin)   the file as runs of thread: [(colour stop, needle points in px of the canvas, the same points where they lie after the pull)], a new run after every trim, colour change
  laid(threads)          every stitch of them where it lies, also beside another one that goes the same way
  draw(...)              these threads as a picture, light and shade along every stitch
What is drawn here is an expectation, not a photograph: the cloth, its backing and the tension of the machine decide how much is really pulled in."""
import json, math, os
import numpy as np, cv2
RULES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rules.json')))
def R(k): return RULES[k]['value']
PPM = 10

def pulled(p):
    """Needle points of one run of thread (px) -> where they lie when the thread is tight: where it turns back (by more than 120 degrees: the edge of a satin) the point moves in, by a share of the stitch, at most as far as a
    satin is widened for it"""
    p = np.asarray(p, float); q = p.copy()
    if len(p) < 3: return q
    u, v = p[:-2] - p[1:-1], p[2:] - p[1:-1]; a, b = np.hypot(*u.T), np.hypot(*v.T); ok = (a > 0.6 * PPM) & (b > 0.6 * PPM); a_, b_ = np.maximum(a, 1e-6)[:, None], np.maximum(b, 1e-6)[:, None]
    ok &= ((u / a_) * (v / b_)).sum(1) > 0.5; d = u / a_ + v / b_; d /= np.maximum(np.hypot(*d.T), 1e-6)[:, None]
    q[1:-1] += np.where(ok[:, None], d * np.minimum(R('pull_in_share') * np.minimum(a, b), R('pull_in_max_mm') * PPM)[:, None], 0); return q

def threads(dst, origin):
    import pyembroidery as pe
    out = []; run = []; ci = 0; pat = pe.read(dst) if isinstance(dst, str) else dst; jumped = False
    def end():
        if len(run) > 1: p = np.array(run, float) + np.asarray(origin, float); out.append((ci, p, pulled(p)))
        run.clear()
    for x, y, c in pat.stitches:
        c &= 0xFF
        if c in (pe.COLOR_CHANGE, pe.STOP): end(); ci += 1
        elif c == pe.TRIM: end()
        elif c == pe.STITCH: run.append((x, y))
    end(); return out

def laid(runs):
    """threads(...) -> [(colour stop, points where the stitches begin, where they end)] as they lie: two threads have no room in one place, so a stitch that goes where one of the same colour lies already (a line that is
    gone along two or three times: the triple run) lies beside it, on this side and on that by turns, thread_beside_share of a thread away. That is what makes such a line look heavier than a single one"""
    from scipy.spatial import cKDTree
    A = [q[:-1] for _, _, q in runs]; B = [q[1:] for _, _, q in runs]
    if not A: return []
    a, b = np.vstack(A), np.vstack(B); c = np.concatenate([np.full(len(v), ci) for (ci, _, _), v in zip(runs, A)]); d = b - a; ln = np.hypot(*d.T); k = np.flatnonzero((ln > 0.4 * PPM) & (ln < 5 * PPM)); mid = (a + b) / 2; step = np.zeros(len(a), int)
    if len(k) > 1:
        e = k[cKDTree(mid[k]).query_pairs(2.6 * PPM, output_type='ndarray')]; i, j = e.min(1), e.max(1); m = c[i] == c[j]; i, j = i[m], j[m]      # (j is sewn later)
        t = ((mid[j] - a[i]) * d[i]).sum(1) / ln[i] ** 2; off = np.abs((mid[j] - a[i])[:, 0] * d[i][:, 1] - (mid[j] - a[i])[:, 1] * d[i][:, 0]) / ln[i]; cos = np.abs((d[i] * d[j]).sum(1)) / (ln[i] * ln[j])
        np.add.at(step, j[(t > -0.05) & (t < 1.05) & (off < 0.12 * PPM) & (cos > 0.95)], 1)
    n = np.stack([-d[:, 1], d[:, 0]], 1) / np.maximum(ln, 1e-6)[:, None]; n *= np.where((n[:, 0] < -1e-9) | ((np.abs(n[:, 0]) <= 1e-9) & (n[:, 1] < 0)), -1, 1)[:, None]      # the same side for a stitch there and one back
    u = np.minimum(step, 4); u = np.where(u % 2 == 1, (u + 1) // 2, -(u // 2)); w = n * (u * R('thread_beside_share') * R('thread_width_mm') * PPM)[:, None]; a, b = a + w, b + w; cut = np.cumsum([0] + [len(v) for v in A])
    return [(ci, a[cut[x]:cut[x + 1]], b[cut[x]:cut[x + 1]]) for x, (ci, _, _) in enumerate(runs)]

def draw(runs, colours, img, S, x0=0.0, y0=0.0):
    """runs: threads(...); colours: rgb per stop; img: the cloth (RGB, uint8), S px of it to one px of the canvas, its corner at (x0, y0) of the canvas. Drawn in place"""
    H, W = img.shape[:2]; tw = max(2, int(round(R('thread_width_mm') * PPM * S))); light = math.radians(55); sh = 3; f = 1 << sh
    for ci, A, B in laid(runs):
        base = np.array(colours[min(ci, len(colours) - 1)], float); A, B = (A - np.array([x0, y0])) * S, (B - np.array([x0, y0])) * S; k = (np.maximum(A, B).min(1) > -1e9) & (np.maximum(A[:, 0], B[:, 0]) > -20) & (np.minimum(A[:, 0], B[:, 0]) < W + 20) & (np.maximum(A[:, 1], B[:, 1]) > -20) & (np.minimum(A[:, 1], B[:, 1]) < H + 20)
        for a, b in zip(A[k], B[k]):
            ang = math.atan2(-(b[1] - a[1]), b[0] - a[0]); col = base * (0.92 + 0.16 * abs(math.cos(ang - light))) + (14 if base.mean() < 70 else 0); m = float(col.max())
            if m > 255: col = 255 - (255 - col * 255 / m) * 255 / m      # brighter than a screen goes: paler, not another hue (cream rows that catch the light came out yellow)
            ia, ib = (int(round(a[0] * f)), int(round(a[1] * f))), (int(round(b[0] * f)), int(round(b[1] * f)))
            cv2.line(img, ia, ib, tuple(int(v) for v in col * 0.68), tw + 2, cv2.LINE_AA, sh); cv2.line(img, ia, ib, tuple(int(v) for v in col), tw, cv2.LINE_AA, sh)
    return img
