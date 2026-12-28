"""Read a judge's plan (judge_guide.md) against the numbered pieces of the picture, before anything is sewn.
  python3 plan_check.py <dir with pieces.json> <object_plan.json>
  python3 plan_check.py <first_look.json>                           only the first look, before there are any numbers
ERROR: the program could not do as the plan says (a number that does not exist, a name nobody has, a misspelt field, a point that is not where it should be).  Exit code 1 if there is one.
LOOK:  allowed, but worth a second look (a piece nobody named, a pair sewn two ways, a fill where there is no room for one, neighbours with the same direction).
ORDER: what the plan says lies in front of what, for the things that touch: read it against the picture."""
import json, math, os, re, sys

TYPES = ('fill', 'satin_band', 'split_satin', 'strokes', 'blob', 'open', 'leave_out', 'default')
LINES = ('keep', 'over', 'part', 'grain')
FIELDS = dict(plan={'picture', 'objects', 'lettering', 'line_work', 'questions', 'notes', 'unsure', 'anchors', 'size_mm', 'judge', 'dropped', 'exceptions', 'junctions', 'cuts'},
              picture={'kind', 'texture', 'inside', 'line_colour', 'edge', 'edge_colour', 'what', 'why', 'unsure', 'version', 'worn', 'cloth'},
              object={'lines', 'grows_from', 'box', 'colour', 'name', 'name_ko', 'pieces', 'at', 'type', 'direction', 'direction_fixed', 'layer', 'depth', 'group', 'of', 'out_of', 'on', 'base', 'why', 'unsure', 'rule', 'kind'},
              lettering={'text', 'box', 'colour', 'shadow', 'lettering', 'small', 'why', 'unsure'},
              junction={'at', 'edge_of', 'why', 'unsure'})
PICTURE = (('kind', ('figure', 'illustration')), ('texture', ('fill', 'satin')), ('inside', ('sewn', 'open')), ('edge', ('patch', 'none')), ('version', ('lines', 'both', 'grain')), ('worn', ('clean',)))
num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
spot = lambda p, a=0, b=1: isinstance(p, (list, tuple)) and len(p) == 2 and all(num(v) and a <= v <= b for v in p)
boxed = lambda b: isinstance(b, (list, tuple)) and len(b) == 4 and all(num(v) and 0 <= v <= 1 for v in b) and b[0] < b[2] and b[1] < b[3]
colour = lambda v: isinstance(v, str) and re.fullmatch(r'#[0-9a-fA-F]{6}', v) is not None
listed = lambda v: [v] if isinstance(v, str) else list(v or [])
plain = lambda t: ''.join(c for c in str(t).upper() if c.isalnum())
apart = lambda a, b: math.dist([int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)])
SATIN, SPLIT, ROOM, REACH = 7.0, 10.0, 5.0, 1.5      # mm: how wide a satin goes, a split satin; how wide a tatami has to be somewhere; how far from a point in the line colour the program looks for it

def ground_at(where):
    """where: what pieces.npz holds. -> f(x, y) (shares of the picture): (number there, is it the line colour?, how far the line colour is, how wide it is there (the largest circle in it that holds the point),
    both mm, which of the broad places in the line work it lies in, 0: none)"""
    import numpy as np
    from scipy import ndimage as ndi
    pc, lbl, ink, broad = where['pc'], where['lbl'], where['ink'], where.get('broad'); H, W = pc.shape; fx, fy, fw, fh = where['frame']; edt = ndi.distance_transform_edt(np.pad(lbl == ink, 1))[1:-1, 1:-1] if ink is not None else None
    def f(x, y):
        c, r = min(max(int((fx + x * fw) * W), 0), W - 1), min(max(int((fy + y * fh) * H), 0), H - 1); none = int(pc[r, c]), False, math.inf, 0.0, 0
        if ink is None: return none
        k = int(REACH * 10) + 1; y0, x0 = max(r - k, 0), max(c - k, 0); ys, xs = np.nonzero(lbl[y0:r + k + 1, x0:c + k + 1] == ink)
        if not len(ys): return none
        i = int(np.hypot(ys + y0 - r, xs + x0 - c).argmin()); a, b = int(ys[i]) + y0, int(xs[i]) + x0; m = 150; t, l = max(a - m, 0), max(b - m, 0); d = edt[t:a + m + 1, l:b + m + 1]      # (a, b): the nearest place in the line colour
        yy, xx = np.mgrid[t:t + d.shape[0], l:l + d.shape[1]]; holds = d > np.hypot(yy - a, xx - b) - 0.5; return int(pc[r, c]), bool(lbl[r, c] == ink), math.hypot(a - r, b - c) / 10, 0.2 * float(d[holds].max()), int(broad[a, b]) if broad is not None else 0
    return f

def renumber(plan, there):
    """A plan that was made for an earlier reading of the picture carries the place of every piece it names ("anchors"): its numbers are read again there, as the engine does it. -> the plan"""
    at = plan.get('anchors') if isinstance(plan, dict) else None
    if not at or there is None: return plan
    objs = []
    for o in plan.get('objects') or []:
        if isinstance(o, dict) and o.get('pieces'):
            ids, pts = [], list(o.get('at') or [])
            for i in o['pieces']:
                a = at.get(str(i)); j = there(a[0], a[1])[0] if a else i
                if j: ids.append(j)
                elif a and a[2]: pts.append([a[0], a[1]])       # (a dark place that has no number of its own now)
            o = {**{k: v for k, v in o.items() if k != 'at'}, 'pieces': list(dict.fromkeys(ids)), **({'at': pts} if pts else {})}
        objs.append(o)
    return dict(plan, objects=objs)

def whole(pic, err):
    """What is said about the picture as a whole"""
    for f in sorted(set(pic) - FIELDS['picture']): err('picture', f'there is no field "{f}"')
    for f, ok in PICTURE:
        if pic.get(f) is not None and pic[f] not in ok: err('picture', f'{f}: one of {", ".join(ok)}')
    for f in ('line_colour', 'edge_colour', 'cloth'):
        if pic.get(f) is not None and not colour(pic[f]) and not (f == 'line_colour' and pic[f] == 'none'): err('picture', f'{f}: "#rrggbb"' + (' or "none"' if f == 'line_colour' else ''))

def cuts_ok(cuts, err):
    if not isinstance(cuts, list) or not all(isinstance(c, list) and len(c) >= 2 and all(spot(p) for p in c) for c in cuts): err('cuts', '[[[x, y], [x, y], ...], ...]: lines of two points or more, shares of the width and height, 0..1')

def first(look):
    """The first look (first_look.json): the picture as a whole, before there are any numbers -> [('ERROR' | 'LOOK', about, what)]"""
    out = []; err = lambda about, what: out.append(('ERROR', about, what)); see = lambda about, what: out.append(('LOOK', about, what)); pic = look.get('picture')
    for f in sorted(set(look) - {'picture', 'lettering', 'cuts', 'questions', 'notes'}): err('first look', f'there is no field "{f}"')
    if not isinstance(pic, dict): err('picture', 'nothing is said about the picture'); pic = {}
    whole(pic, err)
    if pic.get('line_colour') is None: err('picture', 'line_colour: always to be said: "#rrggbb", or "none"')
    if pic.get('kind') is None: see('picture', 'kind: figure or illustration?')
    if pic.get('edge') is None: see('picture', 'edge: is it a patch or not?')
    if pic.get('cloth') is not None and not look.get('questions'): see('picture', 'cloth: whether a plain ground is the cloth or is sewn is for the customer to say (questions)')
    if pic.get('worn') and not look.get('questions'): see('picture', 'worn: the customer has to know that the old look goes (questions)')
    if not isinstance(look.get('lettering'), list): err('lettering', 'a list; [] if nothing is written there')
    for w in look.get('lettering') if isinstance(look.get('lettering'), list) else []:
        n = f'"{w.get("text", "")}"' if isinstance(w, dict) else str(w)
        if not isinstance(w, dict): err(n, 'an entry is an object'); continue
        for f in sorted(set(w) - FIELDS['lettering']): err(n, f'there is no field "{f}"')
        if not boxed(w.get('box')): err(n, 'box: [left, top, right, bottom] as shares, 0..1')
        if w.get('lettering') is not False and not w.get('text'): err(n, 'no text')
        for f in ('colour', 'shadow'):
            if w.get(f) not in (None, False) and not colour(w[f]): err(n, f'{f}: "#rrggbb"')
    if look.get('cuts'): cuts_ok(look['cuts'], err)
    return out

def check(pieces, plan, where=None):
    """pieces: what pieces.json holds; plan: the judge's plan; where: what pieces.npz holds (the numbers per pixel), if it is there -> [('ERROR' | 'LOOK', about, what)]"""
    out = []; err = lambda about, what: out.append(('ERROR', about, what)); look = lambda about, what: out.append(('LOOK', about, what)); info = {p['id']: p for p in pieces['pieces']}; objs = plan.get('objects'); pic = plan.get('picture'); there = ground_at(where) if where is not None else None
    def fields(d, kind, about):
        for f in sorted(set(d) - FIELDS[kind]): err(about, f'there is no field "{f}"')
    fields(plan, 'plan', 'plan'); made = pieces.get('made_with') or {}      # (what the first look said holds, unless the plan says it differently)
    if isinstance(made.get('picture'), dict): pic = {**made['picture'], **(pic if isinstance(pic, dict) else {})}
    plan = {**{k: v for k, v in made.items() if k != 'picture'}, **plan}
    if plan.get('cuts'): cuts_ok(plan['cuts'], err)
    if not isinstance(objs, list) or not all(isinstance(o, dict) for o in objs): err('plan', '"objects" must be a list of objects'); return out
    plan = renumber(plan, there); objs = plan['objects']
    # ---- the picture
    read = pieces.get('line_colour'); say = pic.get('line_colour') if isinstance(pic, dict) else None; no_line = say == 'none' if say is not None else read is None
    if isinstance(pic, dict):
        whole(pic, err)
        if say is not None and (say == 'none') != (read is None) or (colour(say) and read is not None and apart(say, read) > 60): look('picture', f'line_colour {say}: the numbers were made with {read or "no line colour"}. They stay valid, but what is dark in your reading and not in the program\'s has the number of a coloured piece, or none')
    kind, inner = (pic.get('kind'), pic.get('inside')) if isinstance(pic, dict) else (None, None); outline = str(pieces.get('read_as', '')).startswith('outline'); many = len(pieces.get('colours', [])) > 1
    if kind == 'figure' and many and not outline and inner != 'sewn': look('picture', f'kind "figure" is one colour of thread; {len(pieces["colours"])} colours were read: an illustration (or lettering in two threads)')
    if outline and inner is None: look('picture', 'the program takes this for an outline drawing: what its lines go round is sewn as one ground in the colour of the paper, the lines on top. Say so (inside: "sewn") or let the cloth show (inside: "open")')
    if inner is not None and many and not outline: look('picture', 'inside: only for a drawing in one colour of thread')
    if isinstance(pic, dict) and pic.get('texture') and kind != 'illustration':
        other = [str(o.get('name')) for o in objs if o.get('type') in TYPES[:5] and (o['type'] == 'fill') != (pic['texture'] == 'fill')]
        if other: look('picture', f'texture "{pic["texture"]}" is said for the whole figure, but these objects say another: {", ".join(other)}')
    patch = pieces.get('patch', {}).get('read_as'); edge = pic.get('edge') if isinstance(pic, dict) else None
    if patch == 'patch' and edge is None: look('picture', f'the program takes this for a patch and lays a satin border round it ({pieces["patch"]["border_colour"]}): say so (edge: "patch") or deny it (edge: "none")')
    if patch == 'none' and edge == 'patch': look('picture', 'edge "patch": the program did not see one plain shape that everything lies on')
    # ---- the objects, one by one
    names = [o.get('name') for o in objs]; owner = {}; spoken_open = set(); spoken = {0}; line_mm = pieces.get('line_width_mm') or 1.5; last = (plan.get('line_work') or {}).get('layer') if isinstance(plan.get('line_work'), dict) else None
    for q in plan.get('junctions') or []:
        if not isinstance(q, dict): err('junctions', 'a list of {"at": [x, y], "edge_of": "<name>" | "cloth"}'); continue
        fields(q, 'junction', 'junctions'); p = q.get('at')
        if not (isinstance(p, (list, tuple)) and len(p) == 2 and all(num(v) and 0 <= v <= 1 for v in p)): err('junctions', f'at {p}: two shares of the width and height, 0..1'); continue
        if q.get('edge_of') != 'cloth' and q.get('edge_of') not in names: err('junctions', f'at {p}: edge_of: nobody is called "{q.get("edge_of")}"')
        if there is not None and there(*p)[2] > REACH: err('junctions', f'at {p}: no lines meet there')
    for j, o in enumerate(objs):
        n = o.get('name') or f'object {j + 1}'; fields(o, 'object', n); ids = o.get('pieces') or []; base = o.get('base'); t = o.get('type'); d = o.get('direction')
        if t == 'leave_out':                                         # a flaw: what lies round it closes over it
            if not ids and not o.get('at'): err(n, 'type "leave_out": which places? Name them by their numbers')
            for i in ids:
                if i not in info: err(n, f'there is no piece {i}')
                elif i in owner: err(n, f'piece {i} is already part of "{owner[i].get("name")}"')
                else: spoken_open.add(i)
            big = [i for i in ids if i in info and info[i].get('widest_mm', 0) > 4]
            if big: look(n, f'{", ".join(map(str, big))}: wider than 4 mm: a flaw of the picture, or something drawn?')
            continue
        if t == 'open':                                              # a gap in the drawing: nothing is sewn there
            if not o.get('name'): err(n, 'it has no name')
            if not ids or o.get('at'): err(n, 'type "open": a place that the drawing closes in and that shows the cloth. Name it by its numbers')
            for i in ids:
                if i not in info: err(n, f'there is no piece {i}'); continue
                if i in owner: err(n, f'piece {i} is already part of "{owner[i].get("name")}"')
                if info[i]['kind'] != 'colour': err(n, f'piece {i} is drawn in the line colour: it is sewn')
                elif colour(pieces.get('cloth')) and apart(pieces['cloth'], info[i]['colour']) > 60: look(n, f'piece {i} is {info[i]["colour"]}, the cloth is {pieces["cloth"]}: nothing will be sewn there')
                spoken_open.add(i)
            continue
        if not o.get('name'): err(n, 'it has no name')
        elif names.count(n) > 1 and names.index(n) == j: err(n, f'{names.count(n)} objects have this name: others cannot point at one of them')
        if not ids and not o.get('at') and not o.get('box'): err(n, 'neither pieces nor "at": it is nowhere')
        if o.get('lines') is not None and o['lines'] not in LINES: err(n, f'lines "{o["lines"]}": one of {", ".join(LINES)}')
        if o.get('box') is not None and not boxed(o['box']): err(n, 'box: [left, top, right, bottom] as shares, 0..1')
        if o.get('box') is not None and o.get('lines') is None: look(n, 'a box says where "lines" holds: which word?')
        if o.get('grows_from') is not None and not spot(o['grows_from'], -0.5, 1.5): err(n, 'grows_from: [x, y] in shares of the width and height')
        if o.get('colour') is not None:
            if not colour(o['colour']): err(n, 'colour: "#rrggbb"')
            elif pieces.get('colours') and min(apart(o['colour'], c['colour']) for c in pieces['colours']) > 60: look(n, f'colour {o["colour"]}: no thread of the picture is near it ({", ".join(c["colour"] for c in pieces["colours"])}): the nearest is taken')
        grows = o.get('lines') or {'both': 'over', 'grain': 'part'}.get(pic.get('version') if isinstance(pic, dict) else None)
        if grows in ('over', 'part') and o.get('grows_from') is None and sum(info[i]['kind'] == 'colour' for i in ids if i in info) >= 4 and t is None: look(n, 'several pieces that grow, and no "grows_from": a flower, a bud, a shell has a middle its petals come from (a leaf or a wing has none)')
        if grows in ('over', 'part', 'grain') and num(d) and not o.get('direction_fixed'): look(n, f'direction {d}: what grows finds the way of each piece by itself')
        if base is not None and base != 'line_colour': err(n, 'base: only "line_colour"')
        if base is not None and no_line: err(n, 'a ground in the line colour, but there is no line colour: name it by its numbers, like every coloured thing')
        for i in ids:
            if i not in info: err(n, f'there is no piece {i}')
            elif base is None or info[i]['kind'] != 'colour':      # (the coloured pieces of a ground in the line colour are what lies on it: they are things of their own)
                if i in owner: err(n, f'piece {i} is already part of "{owner[i].get("name")}"')
                else: owner[i] = o
        for p in o.get('at') or []:
            if not (isinstance(p, (list, tuple)) and len(p) == 2 and all(num(v) and 0 <= v <= 1 for v in p)): err(n, f'at {p}: two shares of the width and height, 0..1'); continue
            if there is None: continue
            i, dark, far, room, sign = there(*p); spoken.add(sign)
            if no_line and read is None: err(n, f'at {p}: "at" is for places in the line colour, and there is none: use the number' + (f' ({i})' if i else ''))
            elif far > REACH: err(n, f'at {p}: nothing in the line colour there' + (f', it is piece {i} ({info[i]["colour"]})' if i in info else ''))
            elif dark and i in info: owner.setdefault(i, o); look(n, f'at {p}: this place has a number, {i}: name that')
            elif not dark: look(n, f'at {p}: the point lies {far:.1f} mm beside the line colour' + (f', on piece {i}' if i else ', on bare cloth') + ': put it into the dark place you mean')
            elif t == 'fill' and base is None and room < ROOM: look(n, f'at {p}: the dark is at most {room:.1f} mm wide there: a fill has no room')
            elif base is not None and room < 1.5 * line_mm: look(n, f'at {p}: only a line there ({room:.1f} mm wide): a ground does not go along a contour, its outer edge is outlined by itself')
            elif base is None and t in ('satin_band', 'split_satin', 'strokes', 'blob') and not sign and room < 1.5 * line_mm: look(n, f'at {p}: only a line of the usual width there ({room:.1f} mm): it is sewn as it is drawn, whether you name it or not')
        if t is not None and t not in TYPES: err(n, f'type "{t}": one of {", ".join(TYPES[:-1])}')
        if d is not None and not num(d) and d not in ('along', 'across', 'default'): err(n, f'direction "{d}": degrees, along or across')
        for f in ('layer', 'depth'):
            if o.get(f) is not None and not num(o[f]): err(n, f'{f}: a number')
        if o.get('layer') is None: look(n, 'no layer: nobody knows when it is sewn')
        elif num(o['layer']) and num(last) and o['layer'] > last: look(n, f'layer {o["layer"]} lies above the line work ({last}): contours are sewn last all the same')
        for f in ('of', 'on', 'out_of'):
            for x in listed(o.get(f)):
                if x not in names: err(n, f'{f}: nobody is called "{x}"')
                elif x == n: err(n, f'{f}: itself')
        ps = [info[i] for i in ids if i in info]; mine = [p for p in ps if p['kind'] == 'colour']; wide = max((p.get('widest_mm', 0) for p in ps), default=0)
        if base is None and mine and len(mine) < len(ps): look(n, f'dark pieces {[p["id"] for p in ps if p["kind"] != "colour"]} are named together with coloured ones: they are taken as places on it, sewn as "{t}"')
        if base is not None: continue
        if t in ('satin_band', 'blob', 'strokes') and wide > SPLIT: look(n, f'{wide:.0f} mm at its widest: no satin goes that far, all of it will be a fill')
        elif t in ('satin_band', 'blob') and wide > SATIN: look(n, f'{wide:.1f} mm at its widest: a split satin there')
        elif t == 'strokes' and wide > SATIN: look(n, f'{wide:.1f} mm at its widest: a satin stroke goes to {SATIN:.0f} mm; if one part of it is wider, all of it will be a fill')
        if t == 'split_satin' and wide > 1.3 * SPLIT: look(n, f'{wide:.0f} mm at its widest: too wide for a split satin, all of it will be a fill')
        if t == 'fill' and ps and 0 < wide < ROOM and not (o.get('at') or []): look(n, f'none of its pieces is {ROOM:.0f} mm wide anywhere (at most {wide:.1f}): a fill only if they are one surface with lines drawn over it')
        if t == 'fill' and num(d) and min(d % 180, 180 - d % 180) < 15 and wide > SATIN: look(n, f'direction {d}: a broad fill is tilted at least 15 degrees off the horizontal')
    # ---- what belongs together, what lies on what
    groups = {}
    for o in objs:
        if o.get('group') and o.get('type') not in (None, 'default'): groups.setdefault(o['group'], {}).setdefault('fill' if o['type'] == 'fill' else 'satin', []).append(o.get('name'))
    for g, v in groups.items():
        if len(v) > 1: look(f'group "{g}"', f'fill: {", ".join(map(str, v["fill"]))}; satin: {", ".join(map(str, v["satin"]))}: what is alike is sewn alike, all of them will be fills')
    seen = set(); at_ = lambda o: o.get('layer') if num(o.get('layer')) else None
    for i, o in owner.items():
        u = owner.get(info[i].get('inside'))
        if u is not None and u is not o and None not in (at_(o), at_(u)) and at_(o) <= at_(u) and (id(o), id(u), 'in') not in seen: seen.add((id(o), id(u), 'in')); look(o['name'], f'it lies inside "{u["name"]}" but is not sewn after it (layer {at_(o)}, {at_(u)}): right only if the other goes round it, like a frame round a pane')
        for k in info[i].get('touches_directly', []) + info[i].get('touches_across_a_line', []):
            u = owner.get(k); key = frozenset((id(o), id(u)))
            if u is None or u is o or key in seen: continue
            seen.add(key); kin = o.get('of') == u.get('name') or u.get('of') == o.get('name') or (o.get('group') and o.get('group') == u.get('group'))
            if info[i]['colour'] == info[k]['colour'] and o.get('type') == 'fill' and u.get('type') == 'fill' and num(o.get('direction')) and num(u.get('direction')) and not kin and o.get('base') is None and u.get('base') is None:
                a = abs(o['direction'] - u['direction']) % 180; a = min(a, 180 - a)
                if a < 25: look(o['name'], f'beside "{u["name"]}", same colour, {a:.0f} degrees apart: the seam between them will hardly be seen')
            if o.get('type') in ('satin_band', 'split_satin') and u.get('type') in ('satin_band', 'split_satin') and at_(o) is not None and at_(o) == at_(u) and o.get('depth') == u.get('depth') and not kin: look(o['name'], f'beside "{u["name"]}", both bands, both on layer {at_(o)}: which one lies in front?')
    under = {}                                                      # a thing lies on the thing whose piece closes it in, or on the dark ground it is listed with
    for i, o in owner.items():
        u = owner.get(info[i].get('inside'))
        if u is not None and u is not o: under[id(o), id(u)] = o, u
    for u in objs:
        if u.get('base') is not None:
            for i in u.get('pieces') or []:
                o = owner.get(i)
                if o is not None and o is not u: under[id(o), id(u)] = o, u
    for o, u in under.values():
        if o.get('type') == u.get('type') == 'fill' and num(o.get('direction')) and num(u.get('direction')) and None not in (at_(o), at_(u)) and at_(o) > at_(u):
            a = abs(o['direction'] - u['direction']) % 180; a = min(a, 180 - a)
            if a < 15 and (id(o), id(u), 'same') not in seen and max((info[i].get('widest_mm', 0) for i in o.get('pieces') or [] if i in info), default=0) > 8: seen.add((id(o), id(u), 'same')); look(o['name'], f'it lies on "{u["name"]}" and both threads run the same way ({a:.0f} degrees apart): turn one of them by 45 degrees')
            if a < 30 and max((info[i].get('widest_mm', 0) for i in o.get('pieces') or [] if i in info), default=99) <= 8: look(o['name'], f'it is small, lies on "{u["name"]}" and its thread runs nearly the same way ({a:.0f} degrees apart): it sinks into it. Turn it by 45 degrees or more')
    # ---- who is in front: said once more in words, to be read against the picture
    front = {}
    for key in (k for k in seen if isinstance(k, frozenset) and len(k) == 2):
        a, b = sorted((o for o in objs if id(o) in key), key=lambda o: -(o.get('depth') if num(o.get('depth')) else at_(o) if at_(o) is not None else -1))
        va, vb = ((o.get('depth') if num(o.get('depth')) else at_(o)) for o in (a, b))
        if a.get('name') in listed(b.get('out_of')) or va == vb: continue
        if b.get('name') in listed(a.get('out_of')): a, b = b, a
        front.setdefault(str(a.get('name')), []).append(str(b.get('name')))
    for n, v in front.items(): out.append(('ORDER', n, 'in front of ' + ', '.join(sorted(v))))
    # ---- lettering
    words = [w for w in plan.get('lettering') or [] if isinstance(w, dict)]; said = [w for w in words if w.get('box') and w.get('lettering') is not False]; known = pieces.get('read_as_lettering', []); inside = lambda c, b: b[0] <= c[0] <= b[2] and b[1] <= c[1] <= b[3]; mid = lambda b: ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
    for w in words:
        n = f'"{w.get("text", "")}"'; fields(w, 'lettering', n); b = w.get('box')
        if b is not None and not (isinstance(b, (list, tuple)) and len(b) == 4 and all(num(v) and 0 <= v <= 1 for v in b) and b[0] < b[2] and b[1] < b[3]): err(n, 'box: [left, top, right, bottom] as shares, 0..1'); continue
        if w.get('lettering') is False:
            if b is None: err(n, 'what is no lettering is pointed at with a box')
            continue
        if not w.get('text'): err(n, 'no text')
        if b is None: err(n, 'no box')
        for f in ('colour', 'shadow'):
            if w.get(f) not in (None, False) and not colour(w[f]): err(n, f'{f}: "#rrggbb"')
        for r in known:
            if b is not None and r.get('sure') == 'sure' and w.get('text') and inside(mid(r['box']), b) and (not colour(w.get('colour')) or apart(w['colour'], r['colour']) < 60) and plain(r['text']) != plain(w['text']): look(n, f'the program read "{r["text"]}" there without a doubt: letter by letter the same?')
        if b is None: continue
        there_ = [r for r in known if inside(mid(r['box']), b)]; letters = [r for r in there_ if r.get('sure') != 'shadow']; signs_ = lambda t: [c for c in str(t) if not c.isalnum() and not c.isspace()]
        if w.get('text') and len(letters) == 1 and len(signs_(letters[0]['text'])) > len(signs_(w['text'])): look(n, f'the program read a mark there that you leave out ("{letters[0]["text"]}"): a hyphen, a colon, a dot is sewn too')
        if w.get('shadow') is False and len(there_) > len(letters): look(n, f'shadow: false, but the program saw one there ({", ".join(r["colour"] for r in there_ if r.get("sure") == "shadow")})')
        if colour(w.get('colour')) and pieces.get('colours') and min(apart(w['colour'], c['colour']) for c in pieces['colours']) > 60: look(n, f'colour {w["colour"]}: no such colour was read in the picture ({", ".join(c["colour"] for c in pieces["colours"])})')
        elif colour(w.get('colour')) and letters and min(apart(w['colour'], r['colour']) for r in letters) > 60: look(n, f'colour {w["colour"]}: the letters read there are {", ".join(sorted({r["colour"] for r in letters}))}')
        for r in [r for r in letters if plain(r['text']) == plain(w.get('text'))] or letters:      # (a large word may have smaller ones inside its box)
            small = [t for t, v, least in ((f'{r.get("height_mm")} mm high (satin letters need about 5)', r.get('height_mm'), 5.0), (f'an opening of only {r.get("narrowest_opening_mm")} mm (below 0.8 it closes up)', r.get('narrowest_opening_mm'), 0.8)) if v and v < least]
            if small and not plan.get('questions'): look(n, f'{" and ".join(small)}: something to ask the customer (questions)')
    if isinstance(plan.get('lettering'), list):
        for r in known:
            if r.get('sure') != 'shadow' and not any(w.get('box') and inside(mid(r['box']), w['box']) for w in words): look(f'"{r["text"]}"', f'read as lettering by the program ({r["sure"]}), not named and not denied')
    # ---- what nobody named
    new = [w for w in said if not any(r.get('sure') != 'shadow' and inside(mid(r['box']), w['box']) for r in known)]      # words the program has not found itself: which pieces are letters is known by colour and place only
    on_letters = lambda p: p.get('lettering') or p.get('opening_in_a_letter') or any(inside(p['at'], w['box']) and (not colour(w.get('colour')) or min(apart(p['colour'], c) for c in (w['colour'], w.get('shadow')) if colour(c)) < 60) for w in new); mm2 = lambda p: f'{p["area_mm2"]:.0f} mm2'
    drawn = outline and inner != 'open'; under_ = str(pieces.get('read_as', '')).rsplit(' ', 1)[-1] if drawn else None      # an outline drawing: what its lines go round is one ground, and all the rest is line work
    left = [p for p in info.values() if p['kind'] == 'colour' and p['id'] not in owner and p['id'] not in spoken_open and p['area_mm2'] >= 1 and not on_letters(p) and p['colour'] != under_]
    if left: look('pieces', 'coloured pieces nobody named: ' + ', '.join(f'{p["id"]} ({p["colour"]}, {mm2(p)})' for p in left))
    dark = [p for p in info.values() if p['kind'] in ('area', 'mark', 'shape') and p['id'] not in owner and not on_letters(p)]
    for u in objs:                                                  # beside something that lies on a dark ground: most likely that ground
        if u.get('base') is None: continue
        its = {str(i) for i in u.get('pieces') or []}; near = [p for p in dark if its & set(p.get('beside_it') or {})]; dark = [p for p in dark if p not in near]
        if near: look(u.get('name'), 'dark places beside what lies on this ground, which nobody named: ' + ', '.join(f'{p["id"]} ({mm2(p)})' for p in near) + '. Part of it? Then list them with it (the program carries the ground on to them only where no line and no other colour lies between)')
    if dark: look('pieces', 'dark places nobody explained: ' + ', '.join(f'{p["id"]} (read as {p.get("program_reads_it_as", "?")}, {mm2(p)})' for p in dark))
    marks = [p for p in info.values() if p['kind'] == 'stroke' and p['id'] not in owner and not on_letters(p)]; big = [p for p in marks if p.get('widest_mm', 0) >= 2 or p['area_mm2'] >= 10]
    if marks and not drawn: big = marks if len(marks) <= 12 else big; look('pieces', f'{len(marks)} dark marks nobody spoke of; they are sewn as line work, as wide as they are drawn' + (': ' + ', '.join(f'{p["id"]} ({mm2(p)})' for p in big) if big else '') + (f' and {len(marks) - len(big)} small ones' if big and len(big) < len(marks) else ''))
    free = [e for k, e in enumerate(pieces.get('broad_places_in_the_line_work') or [], 1) if k not in spoken]
    if free and where is not None and not drawn: look('pieces', 'places without a number where the line work is far broader than a line, and nobody spoke of them: ' + ', '.join(f'{e["sign"]} ({e["width_mm"]} mm wide, {e["length_mm"]} long, at {e["at"]})' for e in free) + '. A thing (a handle, a bar, a foot)? Name it with "at". Part of a dark ground you named, or only the contour? Then nothing')
    return out

def load(d):
    """The directory with the maps -> (pieces, the numbers per pixel | None)"""
    pieces = json.load(open(os.path.join(d, 'pieces.json'))); f = os.path.join(d, 'pieces.npz')
    if not os.path.exists(f): return pieces, None
    import numpy as np
    z = np.load(f); return pieces, dict(pc=z['pc'], lbl=z['lbl'], frame=[float(v) for v in z['frame']], broad=z['broad'] if 'broad' in z else None, ink=int(z['ink']) if int(z['ink']) >= 0 else None)

if __name__ == '__main__':
    if len(sys.argv) == 2 and os.path.exists(sys.argv[1]) and '"objects"' in open(sys.argv[1]).read(): print('ERROR | an object plan is checked against its pieces: plan_check.py <dir with pieces.json> <object_plan.json>'); sys.exit(1)
    if len(sys.argv) == 2:
        try: res = first(json.load(open(sys.argv[1])))
        except ValueError as e: print(f'ERROR | first look | no valid JSON: {e}'); sys.exit(1)
        for r in res: print(f'{r[0]:5s} | {r[1]} | {r[2]}')
        k = sum(r[0] == 'ERROR' for r in res); print(f'{k} errors, {len(res) - k} to look at again'); sys.exit(1 if k else 0)
    d, f = sys.argv[1:3]
    try: plan = json.load(open(f))
    except ValueError as e: print(f'ERROR | plan | no valid JSON: {e}'); sys.exit(1)
    pieces, where = load(d); res = check(pieces, plan if isinstance(plan, dict) else dict(objects=plan), where)
    for r in res: print(f'{r[0]:5s} | {r[1]} | {r[2]}')
    k = sum(r[0] == 'ERROR' for r in res); res = [r for r in res if r[0] != 'ORDER']; print(f'{k} errors, {len(res) - k} to look at again'); sys.exit(1 if k else 0)
