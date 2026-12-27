"""Read a judge's plan (judge_guide.md) against the numbered pieces of the picture, before anything is sewn.
  python3 plan_check.py <dir with pieces.json> <object_plan.json>
ERROR: the program could not do as the plan says (a number that does not exist, a name nobody has, a misspelt field).  Exit code 1 if there is one.
LOOK:  allowed, but worth a second look (a piece nobody named, a pair sewn two ways, neighbours with the same direction)."""
import json, os, re, sys

TYPES = ('fill', 'satin_band', 'split_satin', 'strokes', 'blob', 'default')
FIELDS = dict(plan={'picture', 'objects', 'lettering', 'line_work', 'questions', 'anchors', 'size_mm', 'judge', 'dropped', 'exceptions'},
              picture={'kind', 'texture', 'line_colour', 'edge', 'edge_colour', 'what', 'unsure'},
              object={'name', 'name_ko', 'pieces', 'at', 'type', 'direction', 'direction_fixed', 'layer', 'depth', 'group', 'of', 'out_of', 'on', 'base', 'why', 'unsure', 'rule', 'kind'},
              lettering={'text', 'box', 'colour', 'shadow', 'lettering', 'why'})
num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
colour = lambda v: isinstance(v, str) and re.fullmatch(r'#[0-9a-fA-F]{6}', v) is not None
listed = lambda v: [v] if isinstance(v, str) else list(v or [])

def check(pieces, plan):
    """pieces: what pieces.json holds; plan: the judge's plan -> [('ERROR' | 'LOOK', about, what)]"""
    out = []; err = lambda about, what: out.append(('ERROR', about, what)); look = lambda about, what: out.append(('LOOK', about, what))
    info = {p['id']: p for p in pieces['pieces']}; size = max(pieces['size_mm']); objs = plan.get('objects')
    def fields(d, kind, about):
        for f in sorted(set(d) - FIELDS[kind]): err(about, f'there is no field "{f}"')
    fields(plan, 'plan', 'plan')
    if not isinstance(objs, list) or not all(isinstance(o, dict) for o in objs): err('plan', '"objects" must be a list of objects'); return out
    pic = plan.get('picture')
    if isinstance(pic, dict):
        fields(pic, 'picture', 'picture')
        for f, ok in (('kind', ('figure', 'illustration')), ('texture', ('fill', 'satin')), ('edge', ('patch', 'none'))):
            if pic.get(f) is not None and pic[f] not in ok: err('picture', f'{f}: one of {", ".join(ok)}')
        for f in ('line_colour', 'edge_colour'):
            if pic.get(f) is not None and not colour(pic[f]) and not (f == 'line_colour' and pic[f] == 'none'): err('picture', f'{f}: "#rrggbb"' + (' or "none"' if f == 'line_colour' else ''))
    # ---- the objects, one by one
    names = [o.get('name') for o in objs]; owner = {}
    for j, o in enumerate(objs):
        n = o.get('name') or f'object {j + 1}'; fields(o, 'object', n); ids = o.get('pieces') or []; base = o.get('base'); t = o.get('type'); d = o.get('direction')
        if not o.get('name'): err(n, 'it has no name')
        elif names.count(n) > 1 and names.index(n) == j: err(n, f'{names.count(n)} objects have this name: others cannot point at one of them')
        if not ids and not o.get('at'): err(n, 'neither pieces nor "at": it is nowhere')
        if base is not None and base != 'line_colour': err(n, 'base: only "line_colour"')
        for i in ids:
            if i not in info: err(n, f'there is no piece {i}')
            elif base is None:
                if i in owner: err(n, f'piece {i} is already part of "{owner[i].get("name")}"')
                else: owner[i] = o
            elif info[i]['kind'] != 'colour': err(n, f'piece {i} is dark: a ground in the line colour is named by the coloured pieces that lie on it (or by "at")')
        for p in o.get('at') or []:
            if not (isinstance(p, (list, tuple)) and len(p) == 2 and all(num(v) and 0 <= v <= 1 for v in p)): err(n, f'at {p}: two shares of the width and height, 0..1')
        if t is not None and t not in TYPES: err(n, f'type "{t}": one of {", ".join(TYPES)}')
        if d is not None and not num(d) and d not in ('along', 'across', 'default'): err(n, f'direction "{d}": degrees, along or across')
        for f in ('layer', 'depth'):
            if o.get(f) is not None and not num(o[f]): err(n, f'{f}: a number')
        if o.get('layer') is None and base is None: look(n, 'no layer: nobody knows when it is sewn')
        for f in ('of', 'on', 'out_of'):
            for x in listed(o.get(f)):
                if x not in names: err(n, f'{f}: nobody is called "{x}"')
                elif x == n: err(n, f'{f}: itself')
        ps = [info[i] for i in ids if i in info]; mine = [p for p in ps if p['kind'] == 'colour']
        if base is None and mine and len(mine) < len(ps): look(n, f'dark pieces {[p["id"] for p in ps if p["kind"] != "colour"]} are named together with coloured ones: they are taken as places on it, sewn as "{t}"')
        if t in ('satin_band', 'blob', 'strokes') and any(p['mean_width_mm'] > 10 for p in ps): look(n, 'more than 10 mm wide: no satin goes that far, all of it will be a fill')
        elif t in ('satin_band', 'blob') and any(p['mean_width_mm'] > 7 for p in ps): look(n, 'more than 7 mm wide: a split satin')
        if t == 'fill' and num(d) and min(d % 180, 180 - d % 180) < 15 and any(p['widest_mm'] > 7 for p in ps): look(n, f'direction {d}: a broad fill is tilted at least 15 degrees off the horizontal')
    # ---- what belongs together
    groups = {}
    for o in objs:
        if o.get('group') and o.get('type') not in (None, 'default'): groups.setdefault(o['group'], {}).setdefault('fill' if o['type'] == 'fill' else 'satin', []).append(o.get('name'))
    for g, v in groups.items():
        if len(v) > 1: look(f'group "{g}"', f'fill: {", ".join(map(str, v["fill"]))}; satin: {", ".join(map(str, v["satin"]))}: what is alike is sewn alike, all of them will be fills')
    seen = set()
    for i, o in owner.items():
        for k in info[i].get('touches_directly', []) + info[i].get('touches_across_a_line', []):
            u = owner.get(k); key = frozenset((id(o), id(u)))
            if u is None or u is o or key in seen or info[i]['colour'] != info[k]['colour'] or o.get('type') != 'fill' or u.get('type') != 'fill' or not num(o.get('direction')) or not num(u.get('direction')): continue
            seen.add(key); a = abs(o['direction'] - u['direction']) % 180; a = min(a, 180 - a)
            if a < 25 and not (o.get('of') == u.get('name') or u.get('of') == o.get('name') or (o.get('group') and o.get('group') == u.get('group'))): look(o['name'], f'beside "{u["name"]}", same colour, {a:.0f} degrees apart: the seam between them will hardly be seen')
    # ---- what nobody named
    words = [w for w in plan.get('lettering') or [] if isinstance(w, dict)]; boxes = [w['box'] for w in words if w.get('box') and w.get('lettering') is not False]
    within = lambda p, b: b[0] <= p['at'][0] <= b[2] and b[1] <= p['at'][1] <= b[3]; on_letters = lambda p: p.get('lettering') or any(within(p, b) for b in boxes)
    left = [p for p in info.values() if p['kind'] == 'colour' and p['id'] not in owner and p['area_mm2'] >= 1 and not on_letters(p)]
    if left: look('pieces', 'coloured pieces nobody named: ' + ', '.join(f'{p["id"]} ({p["colour"]}, {p["area_mm2"]:.0f} mm2)' for p in left))
    dark = [p for p in info.values() if p['kind'] != 'colour' and p['id'] not in owner and not on_letters(p)]
    if dark: look('pieces', 'numbered dark places nobody explained: ' + ', '.join(f'{p["id"]} (read as {p.get("program_reads_it_as", "?")}, {p["area_mm2"]:.0f} mm2)' for p in dark))
    # ---- lettering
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
    if isinstance(plan.get('lettering'), list):
        for r in pieces.get('read_as_lettering', []):
            b = r['box']; c = ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
            if r.get('sure') != 'shadow' and not any(w.get('box') and w['box'][0] <= c[0] <= w['box'][2] and w['box'][1] <= c[1] <= w['box'][3] for w in words): look(f'"{r["text"]}"', f'read as lettering by the program ({r["sure"]}), not named and not denied')
    return out

if __name__ == '__main__':
    d, f = sys.argv[1:3]
    try: plan = json.load(open(f))
    except ValueError as e: print(f'ERROR | plan | no valid JSON: {e}'); sys.exit(1)
    res = check(json.load(open(os.path.join(d, 'pieces.json'))), plan if isinstance(plan, dict) else dict(objects=plan))
    for r in res: print(f'{r[0]:5s} | {r[1]} | {r[2]}')
    k = sum(r[0] == 'ERROR' for r in res); print(f'{k} errors, {len(res) - k} to look at again'); sys.exit(1 if k else 0)
