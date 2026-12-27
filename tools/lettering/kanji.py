"""Kana and kanji as strokes, in writing order: the middle lines of KanjiVG (data.py says where they come from and under which licence)."""
import re, json, functools, numpy as np
from . import data

@functools.lru_cache(None)
def table():
    p = data.path('kanjivg'); return json.load(open(p, encoding='utf8')) if p else {}

def points(d, step=2.0):
    """The path of a stroke (one line of cubic curves) as points about `step` apart"""
    n = [float(x) for x in re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?', d)]; tok = re.findall(r'[A-Za-z]|[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?', d); i = 0; cur = np.zeros(2); ctl = None; out = []; cmd = None
    def num(k): nonlocal i; v = np.array([float(x) for x in tok[i:i + k]]).reshape(-1, 2); i += k; return v
    while i < len(tok):
        if tok[i].isalpha(): cmd = tok[i]; i += 1
        rel = cmd.islower(); c = cmd.upper(); o = cur if rel else 0.0
        if c == 'M': cur = num(2)[0] + o; out.append(cur); cmd = 'l' if rel else 'L'; ctl = None; continue
        if c == 'L': q = num(2)[0] + o; m = max(1, int(np.hypot(*(q - cur)) / step)); out += [cur + (q - cur) * t for t in np.linspace(0, 1, m + 1)[1:]]; cur = q; ctl = None; continue
        if c in 'CS':
            if c == 'C': a, b, q = num(6) + o
            else: b, q = num(4) + o; a = cur if ctl is None else 2 * cur - ctl
            m = max(2, int((np.hypot(*(a - cur)) + np.hypot(*(b - a)) + np.hypot(*(q - b))) / step)); t = np.linspace(0, 1, m + 1)[1:, None]; out += list((1 - t) ** 3 * cur + 3 * (1 - t) ** 2 * t * a + 3 * (1 - t) * t ** 2 * b + t ** 3 * q); ctl = b; cur = q; continue
        raise ValueError(f'a path with {cmd} in it')
    return np.array(out)

@functools.lru_cache(4096)
def paths(ch):
    v = table().get(ch); return [points(d) / 109 for d in v] if v else None

def clusters(P, near=0.045):
    """Strokes that touch or cross hang together"""
    n = len(P); lab = list(range(n))
    for i in range(n):
        for j in range(i):
            if np.hypot(*(P[i][:, None] - P[j][None]).transpose(2, 0, 1)).min() < near: a, b = lab[i], lab[j]; lab = [b if x == a else x for x in lab]
    return lab

def strokes(ch):
    """-> [dict(p: points in a box 0..1, part: which strokes hang together)] in writing order | None"""
    P = paths(ch)
    if P is None: return None
    return [dict(p=p, part=l) for p, l in zip(P, clusters(P))]
