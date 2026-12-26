"""Ink/Stitch as a toolbox: every tool of Ink/Stitch that runs without a window, callable on an SVG file.
    ink.run('auto_satin', 'in.svg', 'out.svg', ids=['s1', 's2'], preserve_order=False)
    ink.export('in.svg', 'out.dst')            # any format Ink/Stitch writes: dst pes jef exp vp3 xxx u01 ...
    ink.picture('in.svg', 'out.png')           # thread-like picture of the stitches
The tools change the SVG (new satins, new order, connecting runs, trims ...); the result is written to the output file.
What each tool is for and what it needs is listed in reports/인크스티치 기능 목록.md"""
import os, subprocess
INK = os.environ.get('INKSTITCH_DIR', '/home/user/inkstitch/inkstitch')
INK_PY = os.environ.get('INKSTITCH_PYTHON', '/tmp/claude-0/s/364799766322/scratchpad/isv/bin/python')
NS = 'xmlns:inkstitch="http://inkstitch.org/namespace"'

def run(tool, src, dst, ids=(), limit=600, **opts):
    """-> (ok, what Ink/Stitch said). Options are the tool's own (see the list); True/False are written the way Inkscape does."""
    args = [f'--extension={tool}'] + [f'--id={i}' for i in ids]
    args += [f'--{k}={str(v).lower() if isinstance(v, bool) else v}' for k, v in opts.items()]
    with open(dst, 'wb') as fo:
        r = subprocess.run(['timeout', str(limit), 'xvfb-run', '-a', INK_PY, INK + '/inkstitch.py'] + args + [os.path.abspath(src)], stdout=fo, stderr=subprocess.PIPE, cwd=INK)
    said = r.stderr.decode(errors='replace').strip()
    return r.returncode == 0 and os.path.getsize(dst) > 0, said

def export(src, dst): return run('output', src, dst, format=os.path.splitext(dst)[1][1:])
def picture(src, dst, realistic=True): return run('png_realistic' if realistic else 'png_simple', src, dst)
def read_stitch_file(src, dst): return run('input', src, dst)      # a dst/pes/... file -> SVG with its stitches as paths

def check(src, tmp=None):
    """Ink/Stitch's own check of a file. -> {message: how many objects} (errors and warnings together)"""
    import re, collections, tempfile
    out = tmp or tempfile.mktemp(suffix='.svg'); ok, said = run('troubleshoot', src, out)
    if not ok: return {'could not run': 1}
    t = open(out, errors='replace').read(); i = t.find('Troubleshoot'); seg = t[i:] if i > 0 else ''
    c = collections.Counter(re.findall(r'<tspan[^>]*>([^<]{3,80})</tspan>', seg)); skip = ('Troubleshoot', 'Warnings', 'Errors', 'Possible solutions', 'Type Warnings')
    if not tmp: os.remove(out)
    return {k: v for k, v in c.items() if k not in skip and not k.startswith('*') and not k.rstrip().endswith(('.', ',')) and (v > 1 or len(k) < 45) and k[0].isupper() and ' ' in k and len(k.split()) < 7}

def lettering(text, font, dst_zip, scale=100, formats='dst,svg', empty=None):
    """A word in one of Ink/Stitch's ready-made embroidery fonts (names: the 'name' in each font.json). -> zip with the files"""
    import tempfile
    e = empty or tempfile.mktemp(suffix='.svg')
    open(e, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" {NS} width="100mm" height="40mm" viewBox="0 0 100 40"><metadata><inkstitch:inkstitch_svg_version>4</inkstitch:inkstitch_svg_version></metadata></svg>')
    return run('batch_lettering', e, dst_zip, **{'text': text, 'font': font, 'scale': scale, 'file-formats': formats, 'trim': 'off', 'color-sort': 'off', 'text-align': 'left'})
