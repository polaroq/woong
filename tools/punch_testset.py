"""Punch every picture in a test set and collect the scorecards.

usage: python punch_testset.py <testset_dir> <out_dir> [--jobs 4] [--only kind]
Each picture runs punch.py in its own process (sizes come from manifest.json). Writes <out_dir>/summary.json:
one row per picture with the plan, the Ink/Stitch step log and the scorecard, or the reason it failed."""
import argparse, json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))

def one(ts, out, it, limit):
    o = os.path.join(out, it['id']); t = time.time(); row = dict(id=it['id'], kind=it['kind'], mm=it['mm'])
    try:
        r = subprocess.run([sys.executable, os.path.join(HERE, 'punch.py'), os.path.join(ts, it['file']), o, '--mm', str(it['mm'])], capture_output=True, text=True, timeout=limit)
        if r.returncode != 0: row.update(failed='punch.py error', detail=r.stderr.strip().splitlines()[-1:] if r.stderr else [])
        else:
            res = json.load(open(os.path.join(o, 'score.json'))); row.update(plan={k: v for k, v in res['plan'].items() if k != 'stops'}, sew=res['sew'], score=res['score'])
            bad = [x['step'] for x in res['sew'] if not x['ok']]
            if res['score'] is None: row['failed'] = 'no stitch file: ' + ', '.join(bad or ['empty'])
            elif bad: row['partly_failed'] = bad
    except subprocess.TimeoutExpired: row['failed'] = f'timed out after {limit} s'
    row['seconds'] = round(time.time() - t); s = row.get('score')
    print(f"{it['id']:20s} " + (f"{s['stitches']:6d} st {s['trims']:4d} trims ({s['trims_per_1000']}/1000) {s['color_stops']} stops {row['seconds']} s {s['flags']}" if s else 'FAILED ' + str(row.get('failed'))), flush=True)
    return row

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('testset'); ap.add_argument('out'); ap.add_argument('--jobs', type=int, default=4); ap.add_argument('--only'); ap.add_argument('--limit', type=int, default=3600)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    items = [it for it in json.load(open(os.path.join(a.testset, 'manifest.json'))) if not a.only or it['kind'] == a.only]
    with ThreadPoolExecutor(a.jobs) as ex: rows = list(ex.map(lambda it: one(a.testset, a.out, it, a.limit), items))
    json.dump(rows, open(os.path.join(a.out, 'summary.json'), 'w'), indent=1)
    import statistics as st
    for kind in sorted(set(r['kind'] for r in rows)):
        ok = [r['score'] for r in rows if r['kind'] == kind and r.get('score')]; n = sum(r['kind'] == kind for r in rows)
        if not ok: print(kind, 'all failed'); continue
        med = lambda k: round(st.median(x[k] for x in ok), 2); mx = lambda k: max(x[k] for x in ok)
        print(f"{kind:10s} {len(ok)}/{n} sewn | stitches med {med('stitches')} max {mx('stitches')} | st/cm2 art med {med('st_per_cm2_art')} bbox med {med('st_per_cm2_bbox')} max {mx('st_per_cm2_bbox')} | "
              f"trims/1000 med {med('trims_per_1000')} max {mx('trims_per_1000')} | stops med {med('color_stops')} max {mx('color_stops')} | longest {mx('longest_stitch_mm')} mm, >7mm med {med('over_7mm')} max {mx('over_7mm')} | "
              f"<0.5mm med {med('under_0_5mm')} | uncovered % med {med('uncovered_pct')} max {mx('uncovered_pct')} | minutes med {med('minutes')} max {mx('minutes')}")
        has = [x for x in ok if x.get('mixed_worst') is not None]; g = lambda k: [x[k] for x in ok if x.get(k) is not None]
        if has and g('two_stop_mm2'):
            print(f"{'':10s} one texture per part: worst share {min(x['mixed_worst'] for x in has)}, parts below 0.95: {sum(x['mixed_below_0_95'] for x in has)} of {sum(x['parts_checked'] for x in has)} | "
                  f"groups sewn in two textures: {sum(x['groups_mixed'] for x in ok)} | satin objects med {med('satin_objects')} max {mx('satin_objects')} | satin share of sewn area med {med('satin_share')} max {mx('satin_share')} | "
                  f"two stops deep mm2 med {round(st.median(g('two_stop_mm2')))} max {round(max(g('two_stop_mm2')))} | three stops med {round(st.median(g('three_stop_mm2')))} max {round(max(g('three_stop_mm2')))} | "
                  f"round pieces under 0.8 overlap: {sum(g('blobs_below_0_8'))} of {sum(g('blobs'))} | bare connectors: {sum(x.get('connectors_bare', 0) for x in ok)}")
