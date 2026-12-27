"""Whose edge is which part of the outline: the outline is walked round and at every point it is decided which place of which stroke is passed.
Walking on, the place moves on along the same stroke (one side forwards, the other side back; round a free end from one side to the other); to pass over to
another stroke costs something, little where the outline has a notch (there two strokes meet), much where it runs on smoothly."""
import numpy as np
def _u(v): return v / np.maximum(np.hypot(v[..., 0], v[..., 1]), 1e-9)[..., None]
MOVES = ((0, 0.05), (1, 0.0), (2, 0.05), (3, 0.2), (5, 0.5), (8, 0.9), (13, 1.4)); PAD = 13; CAP = 5.0

def walk(E, L, every=2):
    """L: strokes (dicts with C, H, T, closed). -> segs: [dict(k: stroke, way: 1 the outline runs with the stroke there | -1 against it, i: indices into E.P in the order of
    the outline, s: the sample of the stroke at each, turn: (does it begin with, end with a turn round the stroke's end))], own: the stroke of every point of E.P (-1: none)"""
    K = len(L); off = []; o = PAD
    for l in L: off.append(o); o += len(l['C']) + PAD
    n1 = o; S = 2 * n1; k_of = np.full(n1, -1); s_of = np.zeros(n1, int); C = np.full((n1, 2), 1e6); T = np.zeros((n1, 2)); H = np.ones(n1)
    for k, l in enumerate(L): a, b = off[k], off[k] + len(l['C']); k_of[a:b] = k; s_of[a:b] = np.arange(b - a); C[a:b], T[a:b], H[a:b] = l['C'], l['T'], l['H']
    real = k_of >= 0; N = np.stack([-T[:, 1], T[:, 0]], 1)            # N: to the right of the way the stroke runs (y downwards)
    c0 = E.curves[0]; sg = 1.0 if float((np.stack([-c0['d'][:, 1], c0['d'][:, 0]], 1) * c0['out']).sum()) > 0 else -1.0      # on which side of the way the outline runs the open ground lies: the same for every curve
    segs = []; own = np.full(len(E.P), -1); base = 0
    ends = [(off[k], off[k] + len(l['C']) - 1) for k, l in enumerate(L)]; closed = [l['closed'] for l in L]
    for cv in E.curves:
        n = cv['n']; j = np.arange(0, n, every); m = len(j); Q, O = cv['p'][j], cv['out'][j]; d = Q[:, None] - C[None]; al = (d * T[None]).sum(2); la = (d * N[None]).sum(2); on = O @ N.T; obs = np.empty((m, S)); sh, sa = 0.35 * H + 1.0, 0.25 * H + 2.0
        for w, q in ((0, sg), (1, -sg)): obs[:, w * n1:(w + 1) * n1] = ((la * q - H) / sh) ** 2 + (al / sa) ** 2 + 3.0 * (1 - on * q)      # way 0: the outline runs with the stroke
        for k, (a, b) in enumerate(ends):                            # at the end of a stroke the end edge counts as well
            if closed[k]: continue
            for i, t in ((a, -T[a]), (b, T[b])): z = Q - C[i]; h = H[i]; lat = np.abs(z @ N[i]); x = (np.maximum(lat - 0.9 * h, 0) / (0.35 * h + 1)) ** 2 + ((z @ t) / (0.6 * h + 2)) ** 2 + 3.0 * (1 - O @ t); obs[:, i] = np.minimum(obs[:, i], x); obs[:, n1 + i] = np.minimum(obs[:, n1 + i], x)
        q_ = Q - O * 1.6; block = np.zeros((m, n1), bool)            # an edge is the edge of a stroke only if ink leads straight from the one to the other (not across open ground)
        for f in (0.0, 0.25, 0.5, 0.75):
            g_ = np.round(q_[:, None] * (1 - f) + C[None] * f); x_, y_ = g_[..., 0], g_[..., 1]; ok = (x_ >= 0) & (y_ >= 0) & (x_ < E.W) & (y_ < E.H); v_ = np.zeros((m, n1), bool); v_[ok] = E.m[y_[ok].astype(int), x_[ok].astype(int)]; block |= ~v_ & real[None]
        block = np.concatenate([block, block], 1); obs = np.where(block, np.maximum(obs, CAP), np.minimum(obs, CAP)); obs = np.minimum(obs, CAP + 1.0); obs[:, np.concatenate([~real, ~real])] = np.inf
        g = max(2, int(round(6.0 / every))); a_, b_ = _u(Q - np.roll(Q, g, 0)), _u(np.roll(Q, -g, 0) - Q); tn = np.degrees(np.arccos(np.clip((a_ * b_).sum(1), -1, 1))); notch = ((b_ - a_) * O).sum(1) > 0; sw = np.where(notch, np.clip(3.0 - tn / 18.0, 0.3, 3.0), np.clip(3.0 - tn / 36.0, 1.2, 3.0)) * 2.0
        R = 2 * m; D = obs[0].copy(); B = np.zeros((R, S), np.int16); W = np.zeros((R, S), np.int8); nm = len(MOVES); inf = np.full(S, np.inf)
        for x in range(1, R):
            y = x % m; best = np.full(S, np.inf); fr = np.zeros(S, np.int16); kd = np.zeros(S, np.int8); ar = np.arange(S)
            for q, (dl, co) in enumerate(MOVES):
                v = np.full(S, np.inf); v[dl:n1] = D[:n1 - dl] + co; v[n1:S - dl] = D[n1 + dl:] + co; z = v < best; best = np.where(z, v, best); fr = np.where(z, np.concatenate([ar[:n1] - dl, ar[n1:] + dl]), fr)
            for k, (a, b) in enumerate(ends):
                if closed[k]:
                    for i0, i1 in ((b, a), (n1 + a, n1 + b)):
                        if D[i0] < best[i1]: best[i1] = D[i0]; fr[i1] = i0; kd[i1] = 3
                else:
                    if D[b] < best[n1 + b]: best[n1 + b] = D[b]; fr[n1 + b] = b; kd[n1 + b] = 2
                    if D[n1 + a] < best[a]: best[a] = D[n1 + a]; fr[a] = n1 + a; kd[a] = 2
            i = int(D.argmin()); z = D[i] + sw[y] < best; best = np.where(z, D[i] + sw[y], best); fr = np.where(z, i, fr); kd = np.where(z, 1, kd); D = best + obs[y]; B[x] = fr; W[x] = kd
        st = np.zeros(R, int); how = np.zeros(R, int); st[-1] = int(D.argmin())
        for x in range(R - 1, 0, -1): st[x - 1] = B[x][st[x]]; how[x] = W[x][st[x]]
        a = m // 2; st, how = np.concatenate([st[m:m + a], st[a:m]]), np.concatenate([how[m:m + a], how[a:m]])      # the middle of two rounds
        k_, s_, way = k_of[st % n1], s_of[st % n1], np.where(st < n1, 1, -1); full = np.minimum(np.arange(n) // every, m - 1); own[base:base + n] = k_[full]
        jump = np.array([how[x] in (1, 2) or k_[x] != k_[x - 1] or way[x] != way[x - 1] for x in range(m)]); cut = np.flatnonzero(jump)
        if not len(cut): cut = np.array([0]); jump[0] = False
        for x, y in zip(cut, np.append(cut[1:], cut[0] + m)):
            v = np.arange(x, y) % m; p0, p1 = int(j[x]), int(j[y % m]) + (n if y >= m else 0); p1 = p1 if p1 > p0 else p1 + n; i = np.arange(p0, p1) % n
            whole = len(cut) == 1 and not jump[cut[0]]; segs.append(dict(k=int(k_[x]), way=int(way[x]), i=base + i, s=s_[full[i]], turn=(how[x] == 2, how[y % m] == 2), whole=whole))
        base += n
    return segs, own
