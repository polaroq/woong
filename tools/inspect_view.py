"""One sewn design as a drawing to look into: its layers, where they lie on each other, the paths of its satin columns.
  python inspect_view.py <punch_out_dir> <out.svg>
Read from design.svg (what is sewn, in sewing order), layers.svg and things.json (the thing each object belongs to, what it
is called and why it is sewn that way), plan.json (the trims) and art.npy / runs.npy (the drawing). Writes one SVG in the
frame of the picture (viewBox in mm, the frame of stitch_view.py and of the picture itself):
  g.t      the objects in sewing order (what is sewn later is drawn later: it lies on top, as on the cloth), every run of
           objects of one layer in a group with the number of the layer (data-n). A layer is the things of one colour stop
           that carry one name - the pieces of one part; the layers are numbered in the order their first stitch is sewn.
           g.f a fill (the grain as a hatch), g.s a satin column (body, rungs: how the stitches lie, axis with an arrow:
           the way it is sewn; data-k: a colour to tell it from its neighbours), path.r a run line
  g.tvs    moves sewn as run stitches that later stitching covers;   g.trims   moves with a trim
  g.ov     where the planned shapes lie on each other: fill on fill (ff), satin and fill (sf), satin on satin (ss), three or
           more (x3); bare drawing: holes and blunt ends as result_check.holes_of finds them
  g.ends   how each end of a satin column meets another column: butted (no overlap) or tucked / lapped (overlap), as
           result_check.satin_ends counts them; a column that is a stub has the class stub
  g.nums   the number of every satin column in sewing order, at the end it is sewn from
data-meta on the root: the layers (number, colour stop, thread colour and a pale tint of it, name, what it is made of, why it
is sewn that way) and the counts (unsewn: things nothing is sewn for - under: the fill of their colour is sewn through under
them and shows there, tiny: smaller than a stitch). The file carries classes and data, no styling: the page that shows it
styles one file as three views and sets the colours (--c thread, --p its tint on every g.t; --k on every g.s). The shapes
are the planned ones (before pull compensation and the expansion of a fill)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from scipy import ndimage as ndi
import result_check as rc

R = lambda k: rc.RULES[k]['value']
HUES = ('#e8590c', '#1c7ed6', '#2f9e44', '#ae3ec9', '#f08c00', '#0c8599', '#d6336c', '#5c7cfa', '#74b816', '#a0522d')      # satin columns told apart: neighbours in sewing order never share one
ROLE = {'thing of colour': '색 면', 'solid dark area': '어두운 면', 'standalone dark piece': '따로 있는 어두운 조각', 'mark on a thing': '면 위의 선·무늬', 'outline': '테두리 선'}
WHY = [(r'^one column covers it$', '사틴 한 줄로 덮임'), (r'^one column per piece covers it$', '조각마다 사틴 한 줄로 덮임'),
       (r'^satin columns along its strokes$', '획을 따라 사틴'), (r'^satin columns along its strokes, as the judge asked$', 'AI 판단대로 획을 따라 사틴'),
       (r'^an object of a figure in one colour that is sewn as tatami: one fill, its tips and narrow parts included$', '단색 그림이라 객체째 타타미 하나 (뾰족한 끝·좁은 곳 포함)'),
       (r'^thinner than a satin: run lines along it$', '사틴보다 가늘어서 러닝'),
       (r'^strokes on one thing: a satin column along each, under the stroke it stops at$', '한 면 위의 선들: 선마다 사틴, 만나는 선 밑으로 넣음'),
       (r'^the judge asked for a fill$', 'AI가 타타미로 판단'), (r'^the judge asked for a satin.*$', 'AI가 사틴으로 판단'),
       (r'^([\d.]+) mm across at its widest: more than a split satin goes$', r'가장 넓은 곳 \1 mm: 분할 사틴 한계를 넘어 타타미'),
       (r'^a dark area that no satin goes along \(too wide, or not strokes\): a fill of its own, cut out of what is under it$', '사틴이 갈 수 없는 어두운 면(너무 넓거나 획이 아님): 따로 타타미, 밑은 파냄'),
       (r'^no fill has room in it: satin columns along its strokes$', '타타미가 들어갈 자리가 없어 획을 따라 사틴'),
       (r'^([\d.]+)% of it is wider than a plain satin goes: a body, not strokes$', r'\1%가 사틴 한계보다 넓음: 획이 아니라 면이라 타타미'),
       (r'^smaller than the smallest sewable dot: sewn at that size$', '박을 수 있는 가장 작은 점보다 작아 그 크기로 박음'),
       (r'^line between two things: satin along its middle, run where thinner than a satin$', '두 면 사이의 선: 가운데를 따라 사틴, 가는 곳은 러닝'),
       (r'^things like it are thin satins: sewn the same way$', '비슷한 것들이 가는 사틴이라 같은 방식'),
       (r'^things like it \(.*\) have to be fills: sewn the same way$', '짝이 되는 것이 타타미여야 해서 같은 방식(타타미)'),
       (r'^every part of it is one band: a column along each$', '부분마다 띠 하나: 각각 사틴 한 줄'),
       (r'^things like it are satin and cannot be fills: satin columns along it, like them$', '비슷한 것들이 사틴이고 타타미가 안 돼서 같이 사틴'),
       (r'^long bands \(.*\): a satin column along each$', '긴 띠 모양: 각각 사틴 한 줄'), (r'^satin columns along it left a hole: one fill$', '사틴으로 하니 구멍이 남아 타타미 하나로'),
       (r'^one column leaves .* uncovered$', '사틴 한 줄로는 다 못 덮음'), (r'^piece \d+: one column leaves .* uncovered$', ''),
       (r'^.*would be columns shorter than two widths: a chunk, not a line drawing: one fill under the lines drawn on it and around it$', '토막 사틴이 되는 덩어리: 타타미 하나, 선은 그 위에'),
       (r'^one of its columns is ([\d.]+) mm wide, more than a split satin goes: one fill$', r'사틴 한 줄이 \1 mm로 너무 넓어 타타미 하나로'),
       (r'^no column and no run line could be made along it: one fill$', '사틴도 러닝도 만들 수 없어 타타미 하나로'),
       (r'^a band ([\d.]+) mm wide under line work, more than a plain satin goes: a flat area$', r'선 밑의 띠가 \1 mm로 넓음: 면')]

def ko_why(s):
    out = []
    for part in (s or '').split('; '):
        for pat, rep in WHY:
            if re.match(pat, part):
                t = re.sub(pat, rep, part)
                if t and t not in out: out.append(t)
                break
    return ' / '.join(out)

def num(v): return ('%.2f' % v).rstrip('0').rstrip('.')
def pts_d(p, close=False): return 'M ' + ' L '.join(f'{num(x)},{num(y)}' for x, y in p) + (' Z' if close else '')
def esc(s): return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')
def tint(hexc, k): return '#' + ''.join('%02x' % int(int(hexc[i:i + 2], 16) * (1 - k) + p * k) for i, p in ((1, 236), (3, 232), (5, 224)))
def dark(hexc): return sum(int(hexc[i:i + 2], 16) * w for i, w in ((1, .299), (3, .587), (5, .114))) < 140

def crop(o, ppm, H, W, run_mm=0.4):
    """What an object covers, as a small mask and where it lies: rc.mask_of on the box of the object alone, pixel for pixel
    what rc.mask_of gives on the whole frame (the points are rounded to pixels first and shifted by whole pixels after)."""
    p = np.vstack(o['sp']) * ppm; m = 3 + (int(np.ceil(run_mm * ppm / 2)) + 1 if o['kind'] == 'run' else 0)
    x0, y0 = int(max(np.floor(p[:, 0].min()) - m, 0)), int(max(np.floor(p[:, 1].min()) - m, 0)); x1, y1 = int(min(np.ceil(p[:, 0].max()) + m + 1, W)), int(min(np.ceil(p[:, 1].max()) + m + 1, H))
    if x1 <= x0 or y1 <= y0: return None
    sh = np.array([x0, y0]); f = lambda s: ((np.asarray(s, float) * ppm).round() - sh) / ppm; q = dict(o); q['sp'] = [f(s) for s in o['sp']]
    for k in ('a', 'b', 'poly'):
        if k in o: q[k] = f(o[k])
    return (slice(y0, y1), slice(x0, x1)), rc.mask_of(q, y1 - y0, x1 - x0, ppm, run_mm)

def ends_of(objs, Wmm, Hmm, ppm=12):
    """rc.satin_ends, kept per column: {object id: ([kind of end 0, kind of end -1], stub)}. The same tests, the same numbers."""
    W, H = int(Wmm * ppm), int(Hmm * ppm); out = {}
    for col in sorted({o['col'] for o in objs if 'poly' in o}):
        cs = [o for o in objs if o['col'] == col and 'poly' in o]; ms = [crop(o, ppm, H, W) for o in cs]; cover = np.zeros((H, W), np.int16)
        for c in ms:
            if c: cover[c[0]] += c[1]
        def win(k, y0, y1, x0, x1):                                # column k inside a window
            w = np.zeros((y1 - y0, x1 - x0), np.uint8); c = ms[k]
            if c:
                (sy, sx), m = c; a0, a1, b0, b1 = max(sy.start, y0), min(sy.stop, y1), max(sx.start, x0), min(sx.stop, x1)
                if a1 > a0 and b1 > b0: w[a0 - y0:a1 - y0, b0 - x0:b1 - x0] = m[a0 - sy.start:a1 - sy.start, b0 - sx.start:b1 - sx.start]
            return w
        kinds = []; touches = []
        for k, o in enumerate(cs):
            touch = False; kinds.append([None, None])
            for e in (0, -1):
                mid = (o['a'][e] + o['b'][e]) / 2; w = float(np.hypot(*(o['a'][e] - o['b'][e]))); x, y = int(round(mid[0] * ppm)), int(round(mid[1] * ppm))
                if not (0 <= x < W and 0 <= y < H): continue
                x0, x1, y0, y1 = max(x - 3 * ppm, 0), min(x + 3 * ppm, W), max(y - 3 * ppm, 0), min(y + 3 * ppm, H); oth = (cover[y0:y1, x0:x1] - win(k, y0, y1, x0, x1)) > 0
                inside = cv2.distanceTransform(oth.astype(np.uint8), cv2.DIST_L2, 3)[y - y0, x - x0] / ppm; away = cv2.distanceTransform((~oth).astype(np.uint8), cv2.DIST_L2, 3)[y - y0, x - x0] / ppm
                kind = 'pointed' if w < 0.4 else 'tucked' if inside >= rc.TUCKED else 'butted' if away <= 0.5 else 'open'
                if kind == 'butted':
                    r = int(max(w, 1.0) * ppm) + 2; u0, u1, v0, v1 = max(x - r, 0), min(x + r, W), max(y - r, 0), min(y + r, H); mine = win(k, v0, v1, u0, u1); o2 = ((cover[v0:v1, u0:u1] - mine) > 0).astype(np.uint8)
                    both = np.minimum(cv2.distanceTransform(mine, cv2.DIST_L2, 3), cv2.distanceTransform(o2, cv2.DIST_L2, 3))
                    if both.max() / ppm >= rc.TUCKED: kind = 'lapped'
                touch |= kind in ('tucked', 'butted', 'lapped'); kinds[k][e] = kind
            touches.append(touch)
        mt = rc.mates([(o['a'], o['b'], o['w'], kd) for o, kd in zip(cs, kinds)])
        for k, o in enumerate(cs): out[o['id']] = (kinds[k], bool(touches[k] and o['len'] + sum(cs[m]['len'] for m in mt.get(k, ())) < 2 * o['w']))
    return out

def outlines(mask, ppm, min_mm2, eps_mm=0.04):
    """A mask as closed paths in mm (outer edge and holes of one patch in one path, even-odd): [(d, area mm2, centre)]."""
    cs, hier = cv2.findContours(mask.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE); out = []
    if hier is None: return out
    for i, c in enumerate(cs):
        if hier[0][i][3] != -1: continue
        a = cv2.contourArea(c) / ppm ** 2
        if a < min_mm2: continue
        ring = lambda q: pts_d(cv2.approxPolyDP(q, eps_mm * ppm, True).reshape(-1, 2) / ppm, True); d = ring(c); j = hier[0][i][2]
        while j != -1:
            if cv2.contourArea(cs[j]) / ppm ** 2 >= min_mm2 / 2 and len(cs[j]) >= 3: d += ' ' + ring(cs[j]); a -= cv2.contourArea(cs[j]) / ppm ** 2
            j = hier[0][j][0]
        m = cv2.moments(c); cx, cy = (m['m10'] / m['m00'], m['m01'] / m['m00']) if m['m00'] else c.reshape(-1, 2).mean(0)
        out.append((d, a, (cx / ppm, cy / ppm)))
    return out

def build(src, out):
    objs, Wmm, Hmm = rc.read(os.path.join(src, 'design.svg')); svg = open(os.path.join(src, 'design.svg')).read(); plan = json.load(open(os.path.join(src, 'plan.json')))
    things = {t['id']: t for t in json.load(open(os.path.join(src, 'things.json')))['things']}; art = np.load(os.path.join(src, 'art.npy')); H, W = art.shape; ppm = W / Wmm
    sid = {}; dd = {}; ang = {}; cur = None                          # the stop, the path and the grain of every object, by its id
    for tag in re.findall(r'<g id="stop_\d+"[^>]*>|<path[^>]*>', svg):
        if tag.startswith('<g'): cur = int(re.search(r'stop_(\d+)', tag).group(1)); continue
        i = re.search(r' id="([^"]+)"', tag).group(1); sid[i] = cur; dd[i] = re.search(r' d="([^"]*)"', tag).group(1); a = re.search(r'inkstitch:angle="(-?[\d.]+)"', tag)
        if a: ang[i] = float(a.group(1))
    # the layers: every thing with its label, in the order of layers.svg; a map of the thing on every pixel, per stop
    order = []; tmap = {}; stops = {}; lay = open(os.path.join(src, 'layers.svg')).read()
    for blk in re.split(r'(?=<g id="stop_\d+")', lay)[1:]:
        s, sname, scol = re.match(r'<g id="stop_(\d+)"[^>]*inkscape:label="\d+ (.*?) (#[0-9a-fA-F]{6})"', blk).groups(); s = int(s) - 1; stops[s] = (sname, scol); tm = tmap.setdefault(s, np.zeros((H, W), np.int32))
        for tid, lab, body in re.findall(r'<g id="thing_(\d+)" inkscape:label="([^"]*)">(.*?)</g>', blk):
            tid = int(tid); vec = re.findall(r' d="([^"]*)"', body); order.append(dict(id=tid, stop=s, label=lab, vec=vec, objs=[]))
            for d in vec:
                m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [(p * ppm).round().astype(np.int32) for p in rc.subpaths(d) if len(p) >= 3], 1); tm[m > 0] = tid
    by = {t['id']: t for t in order}; runs = ndi.binary_dilation(np.load(os.path.join(src, 'runs.npy')), iterations=2); travel = []; nsat = 0
    for k, o in enumerate(objs):
        o['n'] = k + 1; o['sid'] = sid[o['id']]; c = crop(o, ppm, H, W)
        if o['kind'] == 'satin' and 'poly' in o: nsat += 1; o['ns'] = nsat
        if c is None or not c[1].any(): travel.append(o); continue
        ids = tmap.get(o['sid'], np.zeros((H, W), np.int32))[c[0]][c[1]]; cnt = np.bincount(ids[ids > 0]) if (ids > 0).any() else np.zeros(1)
        best = int(cnt.argmax()); share = float(cnt.max()) / max(int(c[1].sum()), 1)
        if o['kind'] == 'run' and float(runs[c[0]][c[1]].mean()) < 0.5: travel.append(o); continue      # a run that no drawn line stands for: a move under later stitching
        if best and share >= 0.2 and best in by: by[best]['objs'].append(o)
        elif o['kind'] == 'run': travel.append(o)
        else:                                                       # a fill or a column outside every silhouette of its stop: kept, as a thing of its own
            t = dict(id=0, stop=o['sid'], label={'fill': '타타미', 'satin': '사틴'}[o['kind']], vec=[], objs=[o]); order.insert(max([i for i, x in enumerate(order) if x['stop'] <= o['sid']] + [-1]) + 1, t)
    ends = ends_of(objs, Wmm, Hmm)
    # the views draw the same shapes: fills, columns, runs
    P2 = 16 if max(Wmm, Hmm) > 150 else 24; H2, W2 = int(round(Hmm * P2)), int(round(Wmm * P2)); nf = np.zeros((H2, W2), np.uint8); nsm = np.zeros((H2, W2), np.uint8)
    cov = np.zeros((H, W), bool); ids = np.zeros((H, W), np.int32)
    for o in objs:
        c = crop(o, ppm, H, W, R('run_max_width_mm'))
        if c: cov[c[0]] |= c[1]; ids[c[0]][c[1]] = o['n']
        if o['kind'] == 'run': continue
        c = crop(o, P2, H2, W2)
        if c: (nf if o['kind'] == 'fill' else nsm)[c[0]] += c[1]
    el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)); op = lambda m: cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, el) > 0      # two shapes that share an edge do not lie on each other
    tot = nf.astype(np.int16) + nsm; x3 = op(tot >= 3); cats = dict(ff=op((nf >= 2) & (tot == 2)), sf=op((nf == 1) & (nsm == 1)), ss=op((nsm >= 2) & (tot == 2)), x3=x3)
    mm2 = {k: round(float(v.sum()) / P2 ** 2, 1) for k, v in cats.items()}
    lab, hole, clip, area = rc.holes_of(art, cov, ppm, ids)
    # the layers: the things of one colour stop that carry one name are one layer (the pieces of one part), in the order their
    # first stitch is sewn. The objects are drawn in sewing order, so what is sewn later lies on top here as on the cloth.
    lays = {}
    for t in order:
        if not t['objs']: continue
        info = things.get(t['id'], {}); role = ROLE.get(info.get('what'), ''); name = t['label'] if ' · ' in t['label'] or not role else t['label'] + ' · ' + role
        L = lays.setdefault((t['stop'], name), dict(stop=t['stop'], label=name, objs=[], why=[], pieces=0)); L['objs'] += t['objs']; L['pieces'] += 1; w = ko_why(info.get('why'))
        if w and w not in L['why']: L['why'].append(w)
        for o in t['objs']: o['lay'] = L
    lays = sorted(lays.values(), key=lambda L: min(o['n'] for o in L['objs']))
    g = []; hatch = set(); nums = []; counts = dict(fill=0, satin=0, run=0)
    def fill_el(o):
        a = int(round(ang.get(o['id'], 0))) % 180; hatch.add(a); counts['fill'] += 1
        return (f'<g class="f" data-i="{o["n"]}"><defs><path id="o{o["n"]}" d="{dd[o["id"]]}" fill-rule="evenodd"/></defs><use class="fb" href="#o{o["n"]}"/>'
                f'<use class="fl" href="#o{o["n"]}" fill="url(#hl{a})"/><use class="fd" href="#o{o["n"]}" fill="url(#hd{a})"/></g>')
    def satin_el(o):
        a, b = o['a'], o['b']; k = max(3, int(round(o['len'] / 0.8)) + 1); f = lambda r: np.stack([np.interp(np.linspace(0, 1, k), np.linspace(0, 1, len(r)), r[:, i]) for i in (0, 1)], 1); A, B = f(a), f(b); ax = (A + B) / 2
        if 'start' in o and np.hypot(*(o['start'] - ax[-1])) < np.hypot(*(o['start'] - ax[0])): ax = ax[::-1]      # sewn from the end its start command lies at
        v = ax[-1] - ax[-2]; ln = float(np.hypot(*v)) or 1.0; v = v / ln; nrm = np.array([-v[1], v[0]]); s = float(min(0.9, max(0.42, o['w'] * 0.55))); tip = ax[-1]; head = [tip, tip - v * 1.7 * s + nrm * 0.7 * s, tip - v * 1.7 * s - nrm * 0.7 * s]
        kinds, stub = ends.get(o['id'], ([None, None], False)); counts['satin'] += 1; p0 = ax[min(1, len(ax) - 1)]
        nums.append(f'<text class="num" x="{num(p0[0])}" y="{num(p0[1])}">{o["ns"]}</text>')
        return (f'<g class="s{" stub" if stub else ""}" data-i="{o["n"]}" data-k="{HUES[(o["ns"] - 1) % len(HUES)]}"><path class="sb" d="{pts_d(np.vstack([a, b[::-1]]), True)}"/>'
                f'<path class="sr" d="{" ".join("M %s,%s L %s,%s" % (num(p[0]), num(p[1]), num(q[0]), num(q[1])) for p, q in zip(A, B))}"/><path class="ax" d="{pts_d(ax)}"/><path class="ah" d="{pts_d(head, True)}"/></g>')
    def run_el(o, cls='r'):
        counts['run'] += cls == 'r'; return f'<path class="{cls}" data-i="{o["n"]}" d="{dd[o["id"]]}"/>'
    info = []
    for n, L in enumerate(lays, 1):
        L['n'] = n; ks = [o['kind'] if o['kind'] != 'satin' or 'poly' in o else 'run' for o in L['objs']]; nf_, ns_, nr_ = ks.count('fill'), ks.count('satin'), ks.count('run'); scol = stops[L['stop']][1]
        info.append(dict(n=n, stop=L['stop'] + 1, kind='fill' if nf_ and not ns_ else 'run' if nr_ and not ns_ and not nf_ else 'satin', label=L['label'], colour=scol, pale=tint(scol, 0.72), cname=stops[L['stop']][0], pieces=L['pieces'],
                         made=' · '.join(x for x in (f'타타미 {nf_}개' if nf_ else '', f'사틴 {ns_}줄' if ns_ else '', f'러닝 {nr_}개' if nr_ else '') if x), why=' / '.join(L['why'])))
    cur = None; buf = ''
    def flush():
        if cur is not None: g.append(f'<g class="t{" dk" if dark(stops[cur["stop"]][1]) else ""}" data-n="{cur["n"]}">{buf}</g>')
    for o in sorted((o for L in lays for o in L['objs']), key=lambda o: o['n']):
        if o['lay'] is not cur: flush(); cur = o['lay']; buf = ''
        buf += fill_el(o) if o['kind'] == 'fill' else satin_el(o) if 'poly' in o else run_el(o)
    flush()
    tv = ''.join(run_el(o, 'tv') for o in travel if o['kind'] == 'run' and o['id'] in dd)
    trims = ''.join(f'<path class="trim" d="M {num(a[0])},{num(a[1])} L {num(b[0])},{num(b[1])}"/>' for *_, a, b in plan.get('route', {}).get('trims_at', []))
    ov = ''.join(f'<path class="{k}" fill-rule="evenodd" d="{d}"/>' for k, m in cats.items() for d, _, _ in outlines(m, P2, 0.03))
    nh = ncl = 0
    for j, sl in enumerate(ndi.find_objects(lab), 1):
        if sl is None or not (hole[j] or clip[j]): continue
        ys, xs = np.nonzero(lab[sl] == j); cx, cy = (xs.mean() + sl[1].start + 0.5) / ppm, (ys.mean() + sl[0].start + 0.5) / ppm
        if hole[j]:
            nh += 1; m = np.zeros((sl[0].stop - sl[0].start + 2, sl[1].stop - sl[1].start + 2), np.uint8); m[1:-1, 1:-1] = lab[sl] == j
            sh = np.array([sl[1].start - 1, sl[0].start - 1]); cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            ov += ''.join(f'<path class="hole" d="{pts_d((c.reshape(-1, 2) + sh + 0.5) / ppm, True)}"/>' for c in cs if len(c) >= 3) + f'<circle class="hring" cx="{num(cx)}" cy="{num(cy)}" r="2.4"/>'
        else: ncl += 1; ov += f'<circle class="cring" cx="{num(cx)}" cy="{num(cy)}" r="1.5"/>'
    em = ''; nb = nst = 0
    for o in objs:
        if o['id'] not in ends: continue
        kinds, stub = ends[o['id']]; nst += stub
        for e, kd in zip((0, -1), kinds):
            if kd not in ('butted', 'tucked', 'lapped'): continue
            x, y = (o['a'][e] + o['b'][e]) / 2; nb += kd == 'butted'
            em += f'<circle class="e {"bt" if kd == "butted" else "ok"}" cx="{num(x)}" cy="{num(y)}" r="{0.42 if kd == "butted" else 0.26}"/>' + (f'<circle class="er" cx="{num(x)}" cy="{num(y)}" r="1.5"/>' if kd == 'butted' else '')
    defs = ''.join(f'<pattern id="h{t}{a}" patternUnits="userSpaceOnUse" width="1.4" height="1.4" patternTransform="rotate({-a})"><rect class="h{t}" width="1.4" height="0.26"/></pattern>' for a in sorted(hatch) for t in 'ld')
    def left(t):                                                    # a thing nothing is sewn for: the fill of its colour goes through under it / smaller than a stitch / anything else
        if t.get('sewn_as') != 'none': return None
        w = t.get('why') or ''; return 'under' if w.startswith('the fill around it') else 'tiny' if w.startswith('smaller than one stitch') else 'other'
    meta = dict(layers=info, things=sum(L['pieces'] for L in lays), fills=counts['fill'], satins=counts['satin'], runs=counts['run'], moves=len([o for o in travel if o['kind'] == 'run']), trims=len(plan.get('route', {}).get('trims_at', [])),
                overlap_mm2=mm2, holes=nh, blunt=ncl, butted=nb, stubs=int(nst), unsewn=dict(under=sum(left(t) == 'under' for t in things.values()), tiny=sum(left(t) == 'tiny' for t in things.values()), other=sum(left(t) == 'other' for t in things.values())))
    open(out, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" class="ins" viewBox="0 0 {num(Wmm)} {num(Hmm)}" preserveAspectRatio="none" data-meta="{esc(json.dumps(meta, ensure_ascii=False, separators=(",", ":")))}">\n<defs>{defs}</defs>\n'
                         f'<rect class="paper" width="{num(Wmm)}" height="{num(Hmm)}"/>\n<g class="things">\n' + '\n'.join(g) + f'\n</g>\n<g class="tvs">{tv}</g>\n<g class="trims">{trims}</g>\n<g class="ov">{ov}</g>\n<g class="ends">{em}</g>\n<g class="nums">{"".join(nums)}</g>\n</svg>\n')
    return meta

if __name__ == '__main__':
    print(json.dumps(build(sys.argv[1], sys.argv[2]), ensure_ascii=False))
