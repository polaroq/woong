"""Check an object plan against the rules that can be measured, before anything is sewn.
  python plan_check.py <dir with pieces.json> <object_plan.json>
Prints one line per broken rule: rule number, object, pieces, what the rule asks.  Exit code 1 if any."""
import json, sys

SATIN = ('satin_band', 'blob', 'strokes')

def check(snap, plan_path):
    P = json.load(open(f'{snap}/pieces.json')); plan = json.load(open(plan_path)); info = {p['id']: p for p in P['pieces']}
    out = []; add = lambda rule, o, ids, msg: out.append((rule, o['name'] if o else '-', ids, msg))
    owner = {i: o for o in plan['objects'] for i in o['pieces']}
    if not plan.get('fabric') or not plan.get('thread'): add('P1', None, [], 'fabric and thread are not written in the plan (ask, or write the default that was used)')
    for o in plan['objects']:
        t = o['type']; ps = [info[i] for i in o['pieces'] if i in info]
        for p in ps:
            w, mw, a = p['widest_mm'], p['mean_width_mm'], p['area_mm2']
            if a < 1: add('A5', o, [p['id']], f'area {a:.1f} mm2: delete or merge into the neighbour')
            elif t in SATIN + ('split_satin',) and mw < 1.0: add('A7/S2', o, [p['id']], f'mean width {mw} mm: a run line or a dot, not satin')
            elif t in SATIN + ('split_satin',) and mw < 1.5 and p['length_to_width'] > 3: add('S3', o, [p['id']], f'mean width {mw} mm and long: triple run (satin this narrow only if short and straight)')
            if t in SATIN and w > 7: add('S5', o, [p['id']], f'widest {w} mm: split satin')
            if t == 'split_satin' and w > 10: add('S6', o, [p['id']], f'widest {w} mm: fill')
            if t == 'fill' and not o.get('base') and len(ps) == 1 and a < 5: add('A6', o, [p['id']], f'area {a:.1f} mm2: not a fill')
        if t == 'fill' and not o.get('base') and len(ps) == 1 and ps[0]['role'] == 'colour piece' and o.get('kind') not in ('garment', 'fur', 'skin', 'ground'):
            p = ps[0]
            if p['widest_mm'] <= 7: add('S4/S9', o, [p['id']], f"widest {p['widest_mm']} mm: satin is possible and preferred (give kind or a reason if fill is meant)")
            elif p['widest_mm'] <= 10 and p['length_to_width'] >= 1.5: add('S7/B13', o, [p['id']], f"a band {p['widest_mm']} mm wide: split satin across it rather than fill (give kind or a reason if fill is meant)")
        d = o['direction']
        if t == 'fill' and isinstance(d, (int, float)) and min(d % 180, 180 - d % 180) < 15: add('M11', o, [], f'angle {d}: tilt 15-20 degrees off horizontal')
    groups = {}
    for o in plan['objects']:
        if o.get('group'): groups.setdefault(o['group'], set()).add('fill' if o['type'] == 'fill' else 'satin')
    for g, ts in groups.items():
        if len(ts) > 1: add('L3', None, [], f'group "{g}" is sewn in different stitch types: {sorted(ts)}')
    fills = [o for o in plan['objects'] if o['type'] == 'fill' and isinstance(o['direction'], (int, float))]
    for k, a in enumerate(fills):
        for b in fills[k + 1:]:
            ca = {info[i]['colour'] for i in a['pieces'] if i in info}; cb = {info[i]['colour'] for i in b['pieces'] if i in info}
            if not ca & cb: continue
            touch = any(x['id'] in b['pieces'] for i in a['pieces'] if i in info for x in info[i]['touches'])
            diff = abs(a['direction'] - b['direction']) % 180; diff = min(diff, 180 - diff)
            if touch and diff < 10: add('D2/G2', a, [], f'touches "{b["name"]}" (same colour) with only {diff} degrees between them: 10 or more')
    for o in plan['objects']:                                      # one thing sewn two ways: an unplanned dark shape stuck to a planned dark fill
        if o['type'] != 'fill' or o.get('base'): continue
        for i in o['pieces']:
            p = info.get(i)
            if not p or p['role'] == 'colour piece': continue
            stuck = [x['id'] for x in p['touches'] if x['id'] in info and info[x['id']]['role'] != 'colour piece' and owner.get(x['id'], {}).get('type') != 'fill']
            if stuck: add('L2/L3', o, [i] + stuck, 'dark fill with dark shapes attached that are sewn as satin: one thing, one stitch type')
    dark_types = {('fill' if o['type'] == 'fill' else 'satin') for o in plan['objects'] if not o.get('base') for i in o['pieces'] if i in info and info[i]['role'] != 'colour piece'}
    if len(dark_types) > 1: add('L3', None, [], 'dark areas (folds, shadows, bands) are sewn partly as fill and partly as satin: say why for each fill')
    if max(P['size_mm']) >= 100 and not plan.get('line_work', {}).get('by_area'): add('M8/G9', None, [], f"design is {max(P['size_mm']):.0f} mm: sew each area's lines right after the area, not all lines at the end")
    listed = set(owner)
    listed |= {i for d in plan.get('dropped', []) for i in d['pieces']}
    for o in plan['objects']:
        if not o.get('kind'): add('-', o, [], 'no kind (garment, fur, skin, limb, belt, lapel, shadow, stripe, dot, ground, eye, hand ...): the rules cannot be looked up')
        if not o.get('rule'): add('-', o, [], 'no rule number given for this choice')
        if o.get('kind') == 'limb' and o['type'] == 'fill' and all(info[i]['widest_mm'] <= 10 for i in o['pieces'] if i in info): add('B13/S7', o, o['pieces'], 'a limb up to 10 mm wide: satin or split satin across it')
        if o.get('kind') == 'garment' and o['type'] != 'fill': add('G1', o, o['pieces'], 'a garment piece is one fill')
        if o.get('kind') == 'hand' and o['type'] != 'fill' and len(o['pieces']) > 2: add('B12', o, o['pieces'], 'fingers are not made one by one: one mitten shape, finger lines on top')
    left = [i for i, p in info.items() if p['role'] not in ('dark shape inside the line work', 'dark mark inside one piece') and i not in listed and p['area_mm2'] >= 1]
    if left: add('-', None, left, 'pieces not given to any object')
    exc = {r for e in plan.get('exceptions', []) for r in e['rule'].replace('/', ' ').split()}
    return [r + (('allowed: ' + next(e['why'] for e in plan['exceptions'] if set(r[0].replace('/', ' ').split()) & set(e['rule'].replace('/', ' ').split()))) if set(r[0].replace('/', ' ').split()) & exc else '',) for r in out]

if __name__ == '__main__':
    res = check(sys.argv[1], sys.argv[2])
    bad = [r for r in res if not r[4]]
    for r in res: print(f"{'open  ' if r[4] else 'BROKEN'} {r[0]:8s} | {r[1]} | {r[2]} | {r[3]}" + (f' | {r[4]}' if r[4] else ''))
    print(len(bad), 'broken rules,', len(res) - len(bad), 'written exceptions'); sys.exit(1 if bad else 0)
