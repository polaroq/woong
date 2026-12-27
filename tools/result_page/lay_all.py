"""The inspection drawing (layers, overlaps, satin paths) of every picture of a run, checked against the checker's numbers.
  python lay_all.py <run folder: one punch_out folder per picture + all_check.json> <page folder>
Writes <page folder>/lay/<id>.svg (the id is the picture's name with - for _) and lay_meta.json beside them (the counts of
every drawing; not part of the page). Every drawing's holes, blunt ends, butted ends, stubs and columns must equal what
all_check.py found for that picture: a difference is printed and counted."""
import json, os, sys, glob
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def one(a):
    import inspect_view
    run, page, n = a
    try: return n, inspect_view.build(f'{run}/{n}', f'{page}/lay/{n.replace("_", "-")}.svg'), None
    except Exception:
        import traceback; return n, None, traceback.format_exc()[-600:]
if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    run, page = sys.argv[1].rstrip('/'), sys.argv[2].rstrip('/'); os.makedirs(page + '/lay', exist_ok=True)
    names = sorted(os.path.basename(p[:-1]) for p in glob.glob(run + '/*/')); chk = {r['name']: r for r in json.load(open(run + '/all_check.json'))}; out = {}; bad = 0
    with Pool(3) as p:
        for n, meta, err in p.imap_unordered(one, [(run, page, n) for n in names]):
            if err: print('ERR', n, err, flush=True); bad += 1; continue
            out[n] = meta; c = chk[n]; diff = [f"{k} {meta[a]} != {c[k]}" for a, k in (('holes', 'holes'), ('blunt', 'clipped'), ('butted', 'butted'), ('stubs', 'stubs'), ('satins', 'columns')) if meta[a] != c[k]]
            if diff: print('DIFF', n, diff, flush=True); bad += 1
    json.dump(out, open(page + '/lay_meta.json', 'w'), ensure_ascii=False, indent=1)
    sz = [os.path.getsize(f) for f in glob.glob(page + '/lay/*.svg')]
    print('done', len(out), 'pictures,', bad, 'with a difference or error | files', len(sz), 'total MB', round(sum(sz) / 1e6, 1), 'largest KB', round(max(sz) / 1e3))
