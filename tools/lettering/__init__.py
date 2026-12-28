"""The lettering part of the engine ("글자 담당").

The judging step asks one question first: is this lettering? What is, is taken out of everything else the engine does with shapes and is handed over
here, because a letter is not sewn like a shape: a puncher knows how an R or a 한 is built and sews it that way whatever the typeface.

  find.py       shapes of one colour that stand on one line; the line rolled out straight; which shape is which character
  read.py       what it says and how sure that is
  closer.py     its shapes read again from the picture, now that they are known for letters: the holes and bays that were too narrow for a drawing
  sew.py        a character and its drawn shape -> satin columns: how it is built comes from the character, every edge from the picture
    strokefit.py  the strokes of the character laid on the shape
    walk.py       the outline walked round: which stroke does each part of it belong to
    ownrails.py   the parts of the outline that belong to a stroke become its two rails
    columns.py    where strokes stop, cross, turn; the sewing order inside a letter
  shadow.py     a second colour that is the letters drawn out or moved: their shadow, and how it is sewn
  hangul.py, kanji.py, latin.py   how characters are built
  data.py       what is fetched once and kept outside the project (KanjiVG, a small reader)"""
import difflib, unicodedata, numpy as np
import rails as RL
from . import closer, find, read, sew, shadow, strokefit as SF

def _worth(text, p):
    """What a reading is worth against another one of the same shapes: every character counts, a doubtful one little"""
    return len(read.same(text)) * max(0.0, (p - 0.75) / 0.25)

def _doubtful(b):
    """A reading that a person would have to confirm: the reader is not sure, or it is Hangul with other signs in between"""
    return b['p'] < 0.95 if b.get('fit') is None else not all('가' <= c <= '힣' for c in b['text'])

def _chosen(got):
    """Of readings that share shapes those that read best. What is read without a doubt is not given up for a longer line that can only be guessed at: two words on the ring of a badge taken for one line, half of it
    upside down; a word and two sleeves beside it"""
    got = [b for b in got if not (_doubtful(b) and any(k.get('clear') and k['colour'] == b['colour'] and k['shapes'] < b['shapes'] for k in got))]; keep = []
    for b in sorted(got, key=lambda b: -b['worth']):
        if not any(b['colour'] == k['colour'] and b['shapes'] & k['shapes'] for k in keep): keep.append(b)
    return keep

def _best(mask, disc, reader, close=0.04):
    """The line a group reads best along: of those that read about equally well the one it stands on most closely -> dict | None"""
    ys, xs = np.nonzero(mask); P = np.stack([xs, ys], 1); body = find.unhollow(mask); v = []
    def look(lines):
        for m in (mask,) + ((body,) if body is not None else ()):
            for g in lines:
                st, back = find.strip(m, g); t, p, ch = reader.read(st)
                if read.same(t): v.append(dict(text=t, p=p, chars=ch, line=g, strip=st, back=back, mask=m, worth=_worth(t, p), high=back['s']))
    look(find.lines_of(P, disc))
    if not v or max(b['p'] for b in v) < 0.98 or len(P) and len(max(v, key=lambda b: b['worth'])['text']) >= 3: look(find.lines_of(P, disc, True))
    if not v: return None
    top = max(b['worth'] for b in v); n = len(read.same(max(v, key=lambda b: b['worth'])['text'])); return min((b for b in v if b['worth'] >= top - n * close / 0.25), key=lambda b: b['high'])

def fits(mask, line, st, back, text, most=4):
    """How well the strokes of these characters explain the shapes that would be theirs -> {place in the text: 0..1} (only the ones whose strokes are known, at most `most` of them), the shapes of each"""
    parts, turn = find.split(mask, line, st, back, text); k = [i for i, c in enumerate(text) if parts[i] is not None and sew.known(c)]; v = {}
    for i in (k if len(k) <= most else [k[j] for j in np.unique(np.linspace(0, len(k) - 1, most).round().astype(int))]):
        ys, xs = parts[i]; m = np.zeros((np.ptp(ys) + 7, np.ptp(xs) + 7), bool); m[ys - ys.min() + 3, xs - xs.min() + 3] = True; u, _, _ = sew.upright(m, turn[i], 96)
        if u is None: continue
        E = RL.Edge(u); v[i] = SF.quick(E, sew.layouts(text[i])) if E.ok and len(E.P) > 24 else 0.0
    return v, parts

def explained(mask, line, st, back, text, most=4):
    """How well the strokes of these characters explain the shapes that would be theirs (0..1) -> (mean, worst) | None"""
    v = list(fits(mask, line, st, back, ''.join(text.split()), most)[0].values()); return (float(np.mean(v)), float(np.min(v))) if v else None

PAIRS = dict(zip('([{<«「『（【', ')]}>»」』）】'))
def _alone(text):
    """Places of brackets at the ends of a line whose partner is missing: strokes of the drawing beside it"""
    back = {v: k for k, v in PAIRS.items()}; return [i for i in {0, len(text) - 1} if text and ((text[i] in PAIRS and PAIRS[text[i]] not in text) or (text[i] in back and back[text[i]] not in text))]

def _proper(b, disc, reader):
    """A line without the shapes that are none of its letters: what no character stands for (a star, the scales of a snake), a bracket without its partner, a shape at the end that its letter does not explain while
    the others explain theirs and the rest reads as well without it (the leg of a heron beside STAY). What is left is read again"""
    own = set(find.claimed(b['lb'], b['shapes'], b['line'], b['back'], [x for _, _, x in b['chars']]) or b['shapes']); t = ''.join(b['text'].split()); of = lambda q: {int(i) for i in np.unique(b['lb'][q])} - {0} if q is not None else set(); ends = _alone(t)
    v, parts = fits(b['mask'], b['line'], b['strip'], b['back'], t, 99 if len(t) >= 4 else 0); ids = [of(q) for q in parts]; band = {}
    for i in ends: own -= ids[i] - set().union(*(ids[j] for j in range(len(t)) if j != i))
    for i, c in enumerate(t):                                        # a letter that is one shape (not i, not j) has no second one above or below it
        if len(ids[i]) < 2 or not c.isascii() or not c.isalnum() or c in 'ij': continue
        for k in ids[i]: y, x = np.nonzero(b['lb'] == k); d = find.uv(np.stack([x, y], 1), b['line'])[1]; band[k] = (len(y), float(d.min()), float(d.max()))
        big = max(ids[i], key=lambda k: band[k][0]); own -= {k for k in ids[i] if band[k][1] >= band[big][2] or band[k][2] <= band[big][1]}
    def again(ids_, want):
        m = np.isin(b['lb'], list(ids_)); q = _best(m, disc, reader) if m.any() else None
        return dict(q, colour=b['colour'], shapes=frozenset(ids_), lb=b['lb'], clear=b.get('clear')) if q is not None and read.same(q['text']) == read.same(want) else None
    w = ''.join(c for i, c in enumerate(t) if i not in ends); out = again(own, w) if own != b['shapes'] else None; out = out if out is not None and out['p'] >= b['p'] - 0.02 else b
    if len(v) >= 4 and not ends:
        for i in (0, len(t) - 1):
            rest = [v[j] for j in v if j != i]
            if i in v and v[i] < 0.7 and np.median(rest) >= 0.8 and ids[i] and not ids[i] & set().union(*(ids[j] for j in range(len(t)) if j != i)):
                q = again(own - ids[i], t[:i] + t[i + 1:])
                if q is not None and q['p'] >= max(b['p'], 0.98): out = q
    if len(read.same(out['text'])) >= 2:                             # small signs that stand between its letters (a hyphen, a colon) and were left out as too low
        ys, xs = np.nonzero(out['mask']); u, d = find.uv(np.stack([xs, ys], 1), out['line']); h = max(float(np.ptp(d)), 1.0); more = set()
        for i in np.unique(b['lb'][ys.min():ys.max() + 1, xs.min():xs.max() + 1]):
            if not i or i in out['shapes']: continue
            y, x = np.nonzero(b['lb'] == i); a, c = find.uv(np.stack([x, y], 1), out['line'])
            if a.min() > u.min() and a.max() < u.max() and c.min() >= d.min() - 0.05 * h and c.max() <= d.max() + 0.12 * h: more.add(int(i))
        q = again(out['shapes'] | more, out['text']) if 0 < len(more) <= 4 else None
        if q is not None and len(q['text']) > len(out['text']) and q['p'] >= 0.9 and not _alone(q['text']): out = q
    return out

def _hangul(b, mask, disc, least=0.30, good=0.86, worst=0.76):
    """A group that may be Hangul: what the first reader makes of Hangul is nonsense, now and then said with confidence (도장 -> 豆). The Korean readers' readings of it, and which one's
    strokes explain the shapes, every character's -> dict like b, with fit (mean), low (the worst character), twice (two readers say it) | None"""
    R = read.korean(); q = _best(mask, disc, R[0]) if R else None
    if q is None or q['p'] < least: return None
    say = [(q['text'], q['p'])] + [r.read(q['strip'])[:2] for r in R[1:]]; v = []
    for t, p in say:
        t = ''.join(c for c in t if c.isalnum())
        if sum(map(read.HANGUL, t)) < max(2, len(t) / 2) or any(0x3130 <= ord(c) <= 0x318F for c in t) or any(t == o['text'] for o in v): continue      # (a letter of Hangul by itself, ㅇ, stands in no word; 5l축 is none either)
        f = explained(q['mask'], q['line'], q['strip'], q['back'], t, 6)
        if f is not None and f[0] >= good and f[1] >= worst: v.append(dict(q, text=t, p=p, fit=f[0], low=f[1], twice=sum(read.same(o) == read.same(t) for o, _ in say) > 1))
    if not v: return None
    q = max(v, key=lambda o: o['fit'] + 0.03 * o['twice'])
    if b is not None and read.same(b['text']):                       # the first reader's reading of the same shapes, held against its strokes too
        f = explained(b['mask'], b['line'], b['strip'], b['back'], b['text'], 6)
        if f is not None and f[0] >= q['fit'] + 0.01: return None
    return q

def _left_over(b):
    """Shapes of the same colour close above or below a line that no character of it has: then it is read only in part (낮잠 read as 나자)"""
    ys, xs = np.nonzero(b['mask']); u, v = find.uv(np.stack([xs, ys], 1), b['line']); h = max(float(np.ptp(v)), 1.0); lb = b['lb']; q = (lb > 0) & ~np.isin(lb, list(b['shapes'])); y, x = np.nonzero(q)
    if not len(y): return False
    a, c = find.uv(np.stack([x, y], 1), b['line']); near = (a > u.min() - 0.1 * h) & (a < u.max() + 0.1 * h) & (c > v.min() - 0.7 * h) & (c < v.max() + 0.7 * h); return float(near.sum()) > 0.04 * len(ys)

def _with_marks(b, ids, ppm):
    """A line of letters chosen out of the shapes `ids`, and what else of them stands in the same line (a colon, a dot, an accent the reader does not need)"""
    ys, xs = np.nonzero(b['mask']); u, v = find.uv(np.stack([xs, ys], 1), b['line']); h = max(float(np.ptp(v)), 1.0); add = set()
    for i in ids - b['shapes']:
        y, x = np.nonzero(b['lb'] == i); a, c = find.uv(np.stack([x, y], 1), b['line'])
        if c.min() >= v.min() - 0.12 * h and c.max() <= v.max() + 0.12 * h and a.max() >= u.min() - 0.35 * h and a.min() <= u.max() + 0.35 * h: add.add(i)
    if not add: return b
    g = b['shapes'] | add; m = b['mask'] | np.isin(b['lb'], list(add)); st, back = find.strip(m, b['line']); return dict(b, shapes=g, mask=m, strip=st, back=back, high=back['s'])

def handed_over(it, M, rgb, ppm, disc):
    """Lettering the judge has named: dict(text, box: [x0, y0, x1, y1] as shares of the picture | None, colour: '#rrggbb' | None). Nobody has to read it any more, only to find which
    shapes are which of its characters, and along which line they stand -> dict like words() makes | None
    A box is not the lettering: that of an arc holds what lies under the arc too (the toes of a bat, a star), and it may be of the same colour. The letters are the shapes in it that stand on
    one line; of all sets of shapes that read as the text about equally well it is the one that fills the lowest strip."""
    text = ''.join(unicodedata.normalize('NFKC', str(it.get('text', ''))).split()); H, W = next(iter(M.values())).shape; box = it.get('box'); best = None
    if not text: return None
    cols = list(M)
    if it.get('colour') and rgb is not None: h = str(it['colour']).lstrip('#'); want = np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float); cols = [min(cols, key=lambda c: float(np.abs(np.asarray(rgb[c], float) - want).sum()))]
    for c in cols:
        S, lb = find.shapes_of(M[c], ppm, least=0.08, most=2.0)
        if box is not None:
            x0, y0, x1, y1 = box[0] * W, box[1] * H, box[2] * W, box[3] * H; g = set()
            for o in S:
                q = lb[o['y0']:o['y1'], o['x0']:o['x1']] == o['i']; ys, xs = np.nonzero(q)
                if ((xs + o['x0'] >= x0) & (xs + o['x0'] <= x1) & (ys + o['y0'] >= y0) & (ys + o['y0'] <= y1)).mean() > 0.6: g.add(o['i'])
            groups = [frozenset(g)] if g else []; all_ = frozenset(g)
            if len(g) > len(text) * 0.6: groups += sorted({q & all_ for q in find.candidates(M[c], ppm, disc)[0]} - {all_, frozenset()}, key=lambda q: (-len(q), sorted(q)))[:12]
        else: groups = find.candidates(M[c], ppm, disc, alone=len(M) == 1)[0][:60]
        v = []
        for n_, g in enumerate(groups):
            mask = np.isin(lb, list(g)); ys, xs = np.nonzero(mask); P = np.stack([xs, ys], 1); body = find.unhollow(mask)
            if box is None: v = []
            for m in (mask,) + ((body,) if body is not None else ()):
                for l in find.lines_of(P, disc) + (find.lines_of(P, disc, True) if len(text) > 2 else []):
                    st, back = find.strip(m, l); like = 0.0; as_drawn = text
                    for r in ([read.first()] if read.first() is not None else []) + (read.korean()[:1] if read.script(text) == 'hangul' else []):
                        t, sure = r.read(st)[:2]; q = difflib.SequenceMatcher(None, read.same(t), read.same(text)).ratio() * (0.5 + 0.5 * sure); like = max(like, q)
                        if len(t) == len(text) and t.upper() == text.upper(): as_drawn = t          # (the judge wrote Wolf, the picture says WOLF: a capital L is wider than a small one)
                    v.append(dict(text=as_drawn, p=like, line=l, strip=st, back=back, mask=m, high=back['s'], colour=c, shapes=g, lb=lb))
            if not v or (box is not None and n_ < len(groups) - 1): continue      # (in a box: all sets of its shapes are held against each other)
            top = max(q['p'] for q in v); near = sorted((q for q in v if q['p'] >= top - 0.08), key=lambda q: q['high'])
            if top < 0.75 and box is None: continue
            if top < 0.75:                                           # nobody can read it (drawn letters, Hangul): along the line on which the strokes of its characters explain the shapes best
                near = sorted(v, key=lambda q: q['high'])[:5]
                for q in near: q['fit'] = (explained(q['mask'], q['line'], q['strip'], q['back'], text, 3) or (0.0, 0.0))[0]
                near.sort(key=lambda q: -q['fit'])
            elif near[0]['line']['type'] == 'arc':                   # which way up they stand on their ring is not for the height of the strip to say: a reader makes something of letters on their heads too (OP:NMT), only not as well
                f = lambda q: (q['shapes'], id(q['mask']), q['line'].get('cx'), q['line'].get('cy')); near = [max((q for q in v if f(q) == f(near[0])), key=lambda q: q['p'])]
            q = near[0] if box is None or len(near[0]['shapes']) == len(all_) else _with_marks(near[0], all_, ppm)
            if best is None or (q['p'], q.get('fit', 0.0)) > (best['p'], best.get('fit', 0.0)): best = q
    return best

def _places(st, text):
    """Where along the strip a reader sees each character of the text it is known to say: [x | None]"""
    r = read.first() if read.script(text) != 'hangul' else (read.korean() or [None])[0]
    if r is None or len(text) < 2: return None
    got = r.read(st)[2]; a, b = ''.join(c[0] for c in got).upper(), text.upper(); out = [None] * len(text)
    if len(a) != len(got): return None
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(n): out[j + k] = got[i + k][2]
    return out

def _finish(b, script, others, state):
    parts, turn = find.split(b['mask'], b['line'], b['strip'], b['back'], b['text'], _places(b['strip'], b['text']))
    return dict(b, script=script, others=others, state=state, cells=[dict(ch=ch, ys=q[0], xs=q[1], turn=t) for ch, q, t in zip(b['text'], parts, turn) if q is not None])

def words(M, ppm, art, told=None, most=60, rgb=None):
    """M: {colour: mask of it}. -> the lines of lettering in the picture: [dict(text, script, p, others: [what a second reader says], state: 'sure' | 'likely' | 'ask', colour, shapes, lb, mask, line, cells: [dict(ch, ys, xs, turn)])]
    sure: two readers agree without a doubt; likely: one is without a doubt (the strokes of its letters have to explain the shapes: sew.py); ask: a person has to say
    told: what the judge says stands there (handed_over): that is lettering, whoever can read it; dict(box, lettering=False): what lies there is none, whatever it reads like. A judge who has
    looked and names nothing here is believed more than one reader: then `likely` is asked too, and an empty list means that there is no lettering at all"""
    disc = find.disc_of(art); reader = read.first(); got = []; out = []; H, W = art.shape
    said = [it for it in told or () if isinstance(it, dict) and it.get('lettering') is not False]; size_ = lambda it: (it['box'][2] - it['box'][0]) * (it['box'][3] - it['box'][1]) if it.get('box') else 9.0; found = {}
    for it in sorted(said, key=size_):                              # (the box of a large word can hold a small one that stands under it: what the small one is made of is not the large one's)
        rest = M
        for b in [b for o, b in found.values() if b is not None and it.get('box') and o.get('box') and min(o['box'][2], it['box'][2]) > max(o['box'][0], it['box'][0]) and min(o['box'][3], it['box'][3]) > max(o['box'][1], it['box'][1])]: rest = {c: m & ~np.isin(b['lb'], list(b['shapes'])) if c == b['colour'] else m for c, m in rest.items()}
        found[id(it)] = (it, handed_over(it, rest, rgb, ppm, disc))
    for it in said:
        b = found[id(it)][1]; out.append(dict(_finish(b, read.script(b['text']), [], 'told'), say=it) if b is not None else dict(text=str(it.get('text', '')), state='not found', cells=[], p=0.0, others=[], script=read.script(str(it.get('text', ''))), colour=next(iter(M)), line=dict(type='line', th=0.0), shapes=frozenset(), lb=None))
    none = [it['box'] for it in told or () if isinstance(it, dict) and it.get('lettering') is False and it.get('box')]; mine = np.zeros((H, W), bool)
    for w in out:
        for q in w['cells']: mine[q['ys'], q['xs']] = True
    if reader is None: return out
    for c, m in M.items():
        groups, lb = find.candidates(m, ppm, disc, alone=len(M) == 1); clear = []
        for g in groups[:most]:
            if len(g) > 60 or any(g < k for k in clear): continue    # (a part of a line that is read without a doubt)
            mask = np.isin(lb, list(g)); ys, xs = np.nonzero(mask)
            if mine[ys, xs].mean() > 0.2 or any((((xs >= x0 * W) & (xs <= x1 * W) & (ys >= y0 * H) & (ys <= y1 * H)).mean() > 0.5) for x0, y0, x1, y1 in none): continue
            b = _best(mask, disc, reader)
            f = explained(b['mask'], b['line'], b['strip'], b['back'], b['text'], 4) if b is not None and b['p'] > 0.985 and len(b['text']) >= 3 else None
            if f is not None and f[0] >= 0.82 and f[1] >= 0.70 and not _alone(b['text']): clear.append(g); b['clear'] = True          # (read, and its strokes are there too: not a line of letters with something else of that colour in the group)
            elif b is not None and 0.3 <= b['p'] and len(g) <= 40:
                q = _hangul(b, mask, disc)
                if q is not None: b = dict(q, worth=len(q['text']) * q['fit'], clear=q['twice'] and q['low'] >= 0.84); clear += [g] if b['clear'] else []
            if b is not None and b['worth'] > 0: got.append(dict(b, colour=c, shapes=g, lb=lb))
    for b in _chosen(got):
        sc = read.script(b['text']); b = b if sc == 'hangul' else _proper(b, disc, reader); n = len(read.same(b['text']))
        if sc == 'hangul':
            whole = all('가' <= c <= '힣' for c in b['text']) and not _left_over(b); out.append(_finish(b, sc, [], 'sure' if whole and b['twice'] and b['low'] >= 0.82 else 'likely' if whole and n >= 3 and b['low'] >= 0.86 and b['p'] >= 0.7 else 'ask')); continue
        if b['p'] < 0.9 or n < (3 if sc == 'latin' else 2): continue
        s2 = read.second(b['strip'], b['text'], sc); agree = any(read.same(t) == read.same(b['text']) for t in s2)
        state = 'sure' if agree and b['p'] >= 0.95 else 'likely' if b['p'] >= 0.95 else 'ask'
        if state == 'likely' and b['text'].isdigit(): state = 'ask'      # (two uprights and a slanted stroke of a drawing are soon read as 171)
        if state == 'likely': f = explained(b['mask'], b['line'], b['strip'], b['back'], b['text'], 5); state = 'likely' if f is not None and f[0] >= 0.82 and f[1] >= 0.70 else 'ask'      # only one reader says so: the strokes of its characters have to say so too
        out.append(_finish(b, sc, s2, state))
    size = lambda w: float(np.ptp(find.uv(np.argwhere(w['mask'])[:, ::-1], w['line'])[1])) + 1; good = [w for w in out if w['state'] in ('sure', 'likely') and w['script'] == 'latin' and len(read.same(w['text'])) >= 3]
    for b in sorted(got, key=lambda b: -b['worth']) if good else ():  # a word of two letters says little by itself, beside a word of the same lettering it does (NO above EASY PASS)
        if len(read.same(b['text'])) != 2 or not b['text'].isalpha() or read.script(b['text']) != 'latin' or b['p'] < 0.95 or any(w['colour'] == b['colour'] and w['shapes'] & b['shapes'] for w in out): continue
        ys, xs = np.nonzero(b['mask']); h = size(b); lean = lambda l, x, y: find.lean(float(find.uv(np.array([[x, y]], float), l)[0][0]), l); c = (float(xs.mean()), float(ys.mean())); f = explained(b['mask'], b['line'], b['strip'], b['back'], b['text'], 2)
        near = [w for w in good if w['colour'] == b['colour'] and max(size(w), h) <= 1.35 * min(size(w), h) and abs((lean(w['line'], *c) - lean(b['line'], *c) + 180) % 360 - 180) < 45 and
                find.apart(b['mask'], w['mask']) <= 1.0 * h]
        if near and f is not None and f[0] >= 0.82 and f[1] >= 0.70: out.append(_finish(b, 'latin', [], 'likely'))
    if told is not None:
        for w in out:
            if w['state'] == 'likely' or (w['state'] == 'sure' and not told): w['state'] = 'ask'
    return out
