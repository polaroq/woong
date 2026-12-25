"""Draw eagle_v2.svg as a blueprint, one picture per colour layer.
Fills are hatched along their stitch angle; satin columns show their two rails and the rungs between them."""
import json, re, os
from lxml import etree
SVG = '{http://www.w3.org/2000/svg}'; INK = '{http://inkstitch.org/namespace}'; LAB = '{http://www.inkscape.org/namespaces/inkscape}label'
t = etree.parse('eagle_v2.svg'); root = t.getroot(); vb = root.get('viewBox')
def pts(seg): return [tuple(map(float, p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+', seg)]
layers = {}; defs = {}
for g in root.iter(SVG + 'g'):
    if g.get(LAB) is None: continue
    name = g.get(LAB); body = []; n = dict(fill=0, satin=0, run=0)
    for p in g.iter(SVG + 'path'):
        style = p.get('style'); d = p.get('d')
        if p.get(INK + 'satin_column') == 'true':
            col = re.search(r'stroke:(#\w+)', style).group(1); a, b = [pts(s) for s in d.split('M')[1:3]]
            poly = ' '.join(f'{x},{y}' for x, y in a + b[::-1])
            rungs = ''.join(f'M{x1},{y1} L{x2},{y2} ' for (x1, y1), (x2, y2) in zip(a, b))
            body.append(f'<polygon points="{poly}" fill="{col}" fill-opacity="0.28" stroke="{col}" stroke-width="0.25"/><path d="{rungs}" stroke="{col}" stroke-width="0.14" fill="none"/>'); n['satin'] += 1
        elif 'stroke:none' in style:
            col = re.search(r'fill:(#\w+)', style).group(1); ang = float(p.get(INK + 'angle'))
            pid = f'h{col[1:]}_{int(ang) % 180}'
            defs[pid] = (f'<pattern id="{pid}" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate({-ang})">'
                         f'<rect width="1.6" height="1.6" fill="{col}" fill-opacity="0.55"/><path d="M0,0.8 H1.6" stroke="{col}" stroke-width="0.35"/></pattern>')
            body.append(f'<path d="{d}" fill="url(#{pid})" fill-rule="evenodd" stroke="{col}" stroke-width="0.25"/>'); n['fill'] += 1
        else:
            col = re.search(r'stroke:(#\w+)', style).group(1)
            body.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="0.5" stroke-dasharray="1.2 0.8"/>'); n['run'] += 1
    layers[name] = (body, n)
head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{{w}}"><defs>{"".join(defs.values())}</defs><rect x="-5" y="-5" width="400" height="400" fill="#f4f1ea"/>'
os.makedirs('layers', exist_ok=True); counts = {}
allb = []
for i, (name, (body, n)) in enumerate(layers.items(), 1):
    open(f'layers/layer_{i}_{name}.svg', 'w').write(head.format(w=972) + ''.join(body) + '</svg>'); counts[name] = n; allb += body
open('layers/layer_0_all.svg', 'w').write(head.format(w=972) + ''.join(allb) + '</svg>')
json.dump(counts, open('layers/counts.json', 'w')); print(counts)
