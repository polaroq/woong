"""A tatami is laid in one sweep, row beside row, from one end of its rows to the other. Ink/Stitch sews it as a loop that ends where the thread leaves (tatami_fill.find_stitch_path): everything is laid towards
that place, and when it lies in the middle of the surface two halves meet there: "it's either a line or a gap if you don't edit your start and your stop positions" (Ricoma, automatic beside manual digitizing).
Hence "start and finish points on opposite sides of the shape" (Embroideres), "opposite each other on the boundary", with the rows across the line that joins them (Wilcom).
seam(o, open_) -> for every point of the outline of the tatami o the mm of row that would lie in the open where halves meet if the thread left there; inf where it lies in the middle of the rows."""
import math, numpy as np, cv2
from collections import deque
PPM, F = 10.0, 0.25                                                 # F: one row of a tatami (0.4 mm) is one px
FEW = 3                                                             # a part of so few rows is no half: it lies at the edge

def runs(q):
    """The rows of q, each unbroken stretch a run with a number of its own (0: none), numbered row by row -> (the numbers, [[run above, run below, px they have in common]])"""
    st = q & ~np.pad(q, ((0, 0), (1, 0)))[:, :-1]; no = np.cumsum(st.ravel()).reshape(q.shape) * q; b = (no[1:] > 0) & (no[:-1] > 0)
    if not b.any(): return no, np.zeros((0, 3), int)
    e, k = np.unique(np.stack([no[:-1][b], no[1:][b]], 1), axis=0, return_counts=True); return no, np.column_stack([e, k])

def seam(o, open_=None):
    a = math.radians(float(o['angle'])); c, s = math.cos(a), math.sin(a); h, w = o['m'].shape; q = np.array([[0, 0], [w, 0], [0, h], [w, h]], float); x, y = q @ [c, -s], q @ [s, c]      # turned so that the rows lie level
    M = np.array([[c * F, -s * F, 3 - x.min() * F], [s * F, c * F, 3 - y.min() * F]]); size = (int(np.ptp(x) * F) + 7, int(np.ptp(y) * F) + 7); turn = lambda m: cv2.warpAffine(m.astype(np.uint8), M, size, flags=cv2.INTER_NEAREST) > 0
    q = turn(o['m']); no, e = runs(q); n = int(no.max()); P = np.asarray(o['bpts'], float) - np.array([o['sl'][1].start, o['sl'][0].start])
    if n < 2 or not len(e): return np.zeros(len(P))
    v = q if open_ is None else q & turn(open_); b = (no[1:] > 0) & (no[:-1] > 0) & v[1:] & v[:-1]; seen = dict(zip(map(tuple, (u := np.unique(np.stack([no[:-1][b], no[1:][b]], 1), axis=0, return_counts=True))[0].tolist()), u[1].tolist())) if b.any() else {}
    nb = [([], []) for _ in range(n + 1)]                           # what lies above each run, and what below: (run, mm of the two that lie open)
    for i, j, _ in e.tolist(): g = seen.get((i, j), 0) / (F * PPM); nb[i][1].append((j, g)); nb[j][0].append((i, g))
    def left_at(r):
        side = {r: None}; todo = deque([r]); order = []; deep = {}
        while todo:
            k = todo.popleft(); order.append(k)
            for d in (0, 1):
                for u, _ in nb[k][d]:
                    if u not in side: side[u] = (k, 1 - d); todo.append(u)      # (from u the thread goes on to k, which lies on side 1 - d of it)
        for k in reversed(order): deep[k] = deep.get(k, 0) + 1; p = side[k] and side[k][0]; deep[p] = max(deep.get(p, 0), deep[k])
        lost = 0.0
        for k in order:
            if side[k] is None: up, dn = (sum(g for u, g in nb[k][d] if side[u] and side[u][0] == k and deep[u] > FEW) for d in (0, 1)); lost += min(up, dn)
            else: p, d = side[k]; lost += sum(g for u, g in nb[k][d] if u != p and side[u] and side[u][0] == k and deep[u] > FEW)      # the rest of what hangs on that side of k is laid towards it from there, the rows of k's own part from the other
        return lost
    val = np.full(n + 1, np.inf)
    for r in range(1, n + 1):
        if nb[r][0] and nb[r][1]: continue
        lost = left_at(r); d = 1 if not nb[r][0] else 0; k = r
        for _ in range(FEW):                                        # an end of the rows, and the few rows next to it
            val[k] = min(val[k], lost); u = nb[k][d]
            if len(u) != 1 or len(nb[u[0][0]][1 - d]) != 1: break
            k = u[0][0]
    big = cv2.dilate(no.astype(np.float32), np.ones((3, 3), np.uint8)).astype(int); z = (np.column_stack([P, np.ones(len(P))]) @ M.T).round().astype(int); at = np.full(len(P), np.inf)
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1): at = np.minimum(at, val[no[(z[:, 1] + dy).clip(0, size[1] - 1), (z[:, 0] + dx).clip(0, size[0] - 1)]])
    return at
