"""Sew <variant>/eagle.svg with Ink/Stitch from the command line.
1. satin auto-routing for every group (auto_* freely, keep_* in the given order)
2. export DST
Needs: Ink/Stitch source checkout, its Python dependencies, xvfb-run.
usage: python run.py /path/to/inkstitch <variant dir>
"""
import subprocess, sys, time, re, shutil, os
INK = sys.argv[1]; WORK = os.path.abspath(sys.argv[2])
def call(args, src, dst, limit=1200):
    t = time.time()
    with open(src, 'rb') as fi, open(dst, 'wb') as fo, open(os.path.join(WORK, 'ink_err.txt'), 'ab') as fe:
        fe.write(('\n== ' + ' '.join(args) + '\n').encode())
        r = subprocess.run(['timeout', str(limit), 'xvfb-run', '-a', sys.executable, INK + '/inkstitch.py', *args, src], stdout=fo, stderr=fe, cwd=INK)
    return r.returncode, time.time() - t
import os
here = WORK
cur = os.path.join(here, 'eagle.svg'); open(os.path.join(WORK, 'ink_err.txt'), 'w').close()
groups = re.findall(r'<g id="((?:auto|keep)_[a-z_A-Z0-9]+)">', open(cur).read())
for i, g in enumerate(groups):
    nxt = os.path.join(here, f'_step{i}.svg')
    rc, dt = call([f'--extension=auto_satin', '--trim=true', f'--preserve_order={"true" if g.startswith("keep_") else "false"}', '--keep_originals=false', f'--id={g}'], cur, nxt)
    ok = rc == 0 and os.path.getsize(nxt) > 1000
    print(f'auto_satin {g}: rc={rc} {dt:.0f}s {"ok" if ok else "SKIPPED (kept unrouted)"}', flush=True)
    if ok: cur = nxt
shutil.copy(cur, os.path.join(here, 'eagle_routed.svg'))
rc, dt = call(['--extension=output', '--format=dst'], cur, os.path.join(here, 'eagle.dst'), 2400)
print(f'output dst: rc={rc} {dt:.0f}s bytes={os.path.getsize(os.path.join(here, "eagle.dst"))}', flush=True)
for f in os.listdir(here):
    if f.startswith('_step'): os.remove(os.path.join(here, f))
