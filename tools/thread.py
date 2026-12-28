"""The finished work as the eye sees it: the threads of a machine file, drawn where they lie after sewing.

Two things make the needle points of a file no picture of the work. A satin is punched wider than it is drawn (pull compensation), because the thread draws the cloth together at every turn: what is seen is the drawn width again.
And a thread has a breadth of its own. So a picture of the bare needle points shows every line too thick and every gap between two satins too narrow, by up to 0.2 mm on each side.
  threads(dst, origin)   the file as runs of thread: [(colour stop, needle points in px of the canvas, the same points where they lie after the pull)], a new run after every trim, colour change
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

def draw(runs, colours, img, S, x0=0.0, y0=0.0):
    """runs: threads(...); colours: rgb per stop; img: the cloth (RGB, uint8), S px of it to one px of the canvas, its corner at (x0, y0) of the canvas. Drawn in place"""
    H, W = img.shape[:2]; tw = max(2, int(round(R('thread_width_mm') * PPM * S))); light = math.radians(55); sh = 3; f = 1 << sh
    for ci, _, q in runs:
        base = np.array(colours[min(ci, len(colours) - 1)], float); P = (q - np.array([x0, y0])) * S; A, B = P[:-1], P[1:]; k = (np.maximum(A, B).min(1) > -1e9) & (np.maximum(A[:, 0], B[:, 0]) > -20) & (np.minimum(A[:, 0], B[:, 0]) < W + 20) & (np.maximum(A[:, 1], B[:, 1]) > -20) & (np.minimum(A[:, 1], B[:, 1]) < H + 20)
        for a, b in zip(A[k], B[k]):
            ang = math.atan2(-(b[1] - a[1]), b[0] - a[0]); col = base * (0.92 + 0.16 * abs(math.cos(ang - light))) + (14 if base.mean() < 70 else 0); m = float(col.max())
            if m > 255: col = 255 - (255 - col * 255 / m) * 255 / m      # brighter than a screen goes: paler, not another hue (cream rows that catch the light came out yellow)
            ia, ib = (int(round(a[0] * f)), int(round(a[1] * f))), (int(round(b[0] * f)), int(round(b[1] * f)))
            cv2.line(img, ia, ib, tuple(int(v) for v in col * 0.68), tw + 2, cv2.LINE_AA, sh); cv2.line(img, ia, ib, tuple(int(v) for v in col), tw, cv2.LINE_AA, sh)
    return img
