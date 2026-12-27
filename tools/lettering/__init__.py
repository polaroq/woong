"""The lettering part of the engine ("글자 담당").

The judging step asks one question first: is this lettering? What is, is taken out of everything else the engine does with shapes and is handed over
here, because a letter is not sewn like a shape: a puncher knows how an R or a 한 is built and sews it that way whatever the typeface.

  find.py       shapes of one colour that stand on one line; the line rolled out straight; which shape is which character
  read.py       what it says and how sure that is
  sew.py        a character and its drawn shape -> satin columns: how it is built comes from the character, every edge from the picture
    strokefit.py  the strokes of the character laid on the shape
    walk.py       the outline walked round: which stroke does each part of it belong to
    ownrails.py   the parts of the outline that belong to a stroke become its two rails
    columns.py    where strokes stop, cross, turn; the sewing order inside a letter
  hangul.py, kanji.py, latin.py   how characters are built
  data.py       what is fetched once and kept outside the project (KanjiVG, a small reader)"""
import difflib, unicodedata, numpy as np
import rails as RL
from . import find, read, sew, strokefit as SF

def _worth(text, p):
    """What a reading is worth against another one of the same shapes: every character counts, a doubtful one little"""
    return len(read.same(text)) * max(0.0, (p - 0.75) / 0.25)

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

def explained(mask, line, st, back, text, most=4):
    """How well the strokes of these characters explain the shapes that would be theirs (0..1; only the ones whose strokes are known, at most `most` of them) -> (mean, worst) | None"""
    text = ''.join(text.split()); parts, turn = find.split(mask, line, st, back, text); k = [i for i, c in enumerate(text) if parts[i] is not None and sew.known(c)]; v = []
    for i in (k if len(k) <= most else [k[j] for j in np.unique(np.linspace(0, len(k) - 1, most).round().astype(int))]):
        ys, xs = parts[i]; m = np.zeros((np.ptp(ys) + 7, np.ptp(xs) + 7), bool); m[ys - ys.min() + 3, xs - xs.min() + 3] = True; u, _, _ = sew.upright(m, turn[i], 96)
        if u is None: continue
        E = RL.Edge(u); v.append(SF.best_fit(E, sew.layouts(text[i]), starts=SF.STARTS[:3], keep=1)[0] if E.ok and len(E.P) > 24 else 0.0)
    return (float(np.mean(v)), float(np.min(v))) if v else None

def _hangul(b, mask, disc, good=0.84):
    """A group that may be Hangul: what the first reader makes of Hangul is nonsense, now and then said with confidence (도장 -> 豆). The Korean readers' readings, and which one's
    strokes explain the shapes -> dict like b | None"""
    v = []; got = []
    for r in read.korean():
        q = _best(mask, disc, r)
        if q is not None and read.script(q['text']) == 'hangul' and len(q['text']) >= 2: got.append(q)
    for q in got:
        t = ''.join(c for c in q['text'] if c.isalnum())
        if len(t) < 2 or any(read.same(t) == read.same(o['text']) for o in v): continue
        f = explained(q['mask'], q['line'], q['strip'], q['back'], t)
        if f is not None and f[0] >= good and f[1] >= good - 0.14: v.append(dict(q, text=t, fit=f[0], chars=q['chars'], twice=sum(read.same(o['text']) == read.same(t) for o in got) > 1))
    if not v: return None
    q = max(v, key=lambda o: (o['fit'] + 0.03 * o['twice'], o['p']))
    if b is not None and read.same(b['text']):                       # the first reader's reading of the same shapes, held against its strokes too
        f = explained(b['mask'], b['line'], b['strip'], b['back'], b['text'])
        if f is not None and f[0] >= q['fit'] + 0.01: return None
    return q

def handed_over(it, M, rgb, ppm, disc):
    """Lettering the judge has named: dict(text, box: [x0, y0, x1, y1] as shares of the picture | None, colour: '#rrggbb' | None). Nobody has to read it any more, only to find which
    shapes are which of its characters, and along which line they stand -> dict like words() makes | None"""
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
            groups = [frozenset(g)] if g else []
        else: groups = find.candidates(M[c], ppm, disc, alone=len(M) == 1)[0][:60]
        for g in groups:
            mask = np.isin(lb, list(g)); ys, xs = np.nonzero(mask); P = np.stack([xs, ys], 1); body = find.unhollow(mask); v = []
            for m in (mask,) + ((body,) if body is not None else ()):
                for l in find.lines_of(P, disc) + (find.lines_of(P, disc, True) if len(text) > 2 else []):
                    st, back = find.strip(m, l); like = 0.0
                    for r in ([read.first()] if read.first() is not None else []) + (read.korean()[:1] if read.script(text) == 'hangul' else []): like = max(like, difflib.SequenceMatcher(None, read.same(r.read(st)[0]), read.same(text)).ratio())
                    v.append(dict(text=text, p=like, line=l, strip=st, back=back, mask=m, high=back['s'], colour=c, shapes=g, lb=lb))
            if not v: continue
            top = max(q['p'] for q in v); near = sorted((q for q in v if q['p'] >= top - 0.08), key=lambda q: q['high'])
            if top < 0.75 and box is None: continue
            if top < 0.75:                                           # nobody can read it (drawn letters, Hangul): along the line on which the strokes of its characters explain the shapes best
                near = sorted(v, key=lambda q: q['high'])[:5]
                for q in near: q['fit'] = (explained(q['mask'], q['line'], q['strip'], q['back'], text, 3) or (0.0, 0.0))[0]
                near.sort(key=lambda q: -q['fit'])
            q = near[0]
            if best is None or (q['p'], q.get('fit', 0.0)) > (best['p'], best.get('fit', 0.0)): best = q
    return best

def _finish(b, script, others, state):
    parts, turn = find.split(b['mask'], b['line'], b['strip'], b['back'], b['text'])
    return dict(b, script=script, others=others, state=state, cells=[dict(ch=ch, ys=q[0], xs=q[1], turn=t) for ch, q, t in zip(b['text'], parts, turn) if q is not None])

def words(M, ppm, art, told=(), most=60, rgb=None):
    """M: {colour: mask of it}. -> the lines of lettering in the picture: [dict(text, script, p, others: [what a second reader says], state: 'sure' | 'likely' | 'ask', colour, shapes, lb, mask, line, cells: [dict(ch, ys, xs, turn)])]
    sure: two readers agree without a doubt; likely: one is without a doubt (the strokes of its letters have to explain the shapes: sew.py); ask: a person has to say
    told: what the judge says stands there (handed_over): that is lettering, whoever can read it; dict(box, lettering=False): what lies there is none, whatever it reads like"""
    disc = find.disc_of(art); reader = read.first(); got = []; out = []; H, W = art.shape
    for it in told or ():
        if not isinstance(it, dict) or it.get('lettering') is False: continue
        b = handed_over(it, M, rgb, ppm, disc); out.append(_finish(b, read.script(b['text']), [], 'told') if b is not None else dict(text=str(it.get('text', '')), state='not found', cells=[], p=0.0, others=[], script=read.script(str(it.get('text', ''))), colour=next(iter(M)), line=dict(type='line', th=0.0), shapes=frozenset(), lb=None))
    none = [it['box'] for it in told or () if isinstance(it, dict) and it.get('lettering') is False and it.get('box')]; mine = np.zeros((H, W), bool)
    for w in out:
        for q in w['cells']: mine[q['ys'], q['xs']] = True
    if reader is None: return out
    for c, m in M.items():
        groups, lb = find.candidates(m, ppm, disc, alone=len(M) == 1)
        for g in groups[:most]:
            if len(g) > 60: continue
            mask = np.isin(lb, list(g)); ys, xs = np.nonzero(mask)
            if mine[ys, xs].mean() > 0.2 or any((((xs >= x0 * W) & (xs <= x1 * W) & (ys >= y0 * H) & (ys <= y1 * H)).mean() > 0.5) for x0, y0, x1, y1 in none): continue
            b = _best(mask, disc, reader)
            if b is not None and 0.4 <= b['p'] and not (b['p'] > 0.985 and len(b['text']) >= 3) and len(g) <= 40: q = _hangul(b, mask, disc); b = dict(q, worth=len(q['text']) * q['fit']) if q is not None else b
            if b is not None and b['worth'] > 0: got.append(dict(b, colour=c, shapes=g, lb=lb))
    got.sort(key=lambda b: -b['worth']); keep = []
    for b in got:                                                    # of groups that share shapes those that read best
        if not any(b['colour'] == k['colour'] and b['shapes'] & k['shapes'] for k in keep): keep.append(b)
    for b in keep:
        sc = read.script(b['text']); n = len(read.same(b['text']))
        if sc == 'hangul': out.append(_finish(b, sc, [], 'sure' if b['twice'] and b['fit'] >= 0.88 else 'likely' if b['fit'] >= 0.88 and (b['twice'] or n >= 3) else 'ask')); continue
        if b['p'] < 0.9 or n < (3 if sc == 'latin' else 2): continue
        s2 = read.second(b['strip'], b['text'], sc); agree = any(read.same(t) == read.same(b['text']) for t in s2); own = find.claimed(b['lb'], b['shapes'], b['line'], b['back'], [x for _, _, x in b['chars']]) or b['shapes']
        if own != b['shapes']: m = np.isin(b['lb'], list(own)); b = dict(b, shapes=own, mask=m); st, back = find.strip(m, b['line']); b.update(strip=st, back=back)
        out.append(_finish(b, sc, s2, 'sure' if agree and b['p'] >= 0.95 else 'likely' if b['p'] >= 0.95 else 'ask'))
    return out
