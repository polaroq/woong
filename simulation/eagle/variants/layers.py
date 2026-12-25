"""Blueprint of one colour layer per variant: hatched fills (stitch angle), satin rails with rungs, dashed runs."""
import re, sys, os
from lxml import etree
SVG = '{http://www.w3.org/2000/svg}'; INK = '{http://inkstitch.org/namespace}'; LAB = '{http://www.inkscape.org/namespaces/inkscape}label'
def pts(seg): return [tuple(map(float, p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+', seg)]
def blueprint(svg, layer_names, out, box=None):
    root = etree.parse(svg).getroot(); vb = root.get('viewBox') if box is None else ' '.join(map(str, box)); defs = {}; body = []
    for g in root.iter(SVG + 'g'):
        if g.get(LAB) not in layer_names: continue
        for p in g.iter(SVG + 'path'):
            style = p.get('style'); d = p.get('d')
            if p.get(INK + 'satin_column') == 'true':
                col = re.search(r'stroke:(#\w+)', style).group(1); a, b = [pts(s) for s in d.split('M')[1:3]]
                rungs = ''.join(f'M{x1},{y1} L{x2},{y2} ' for (x1, y1), (x2, y2) in zip(a, b))
                body.append(f'<polygon points="{" ".join(f"{x},{y}" for x, y in a + b[::-1])}" fill="{col}" fill-opacity="0.28" stroke="{col}" stroke-width="0.25"/><path d="{rungs}" stroke="{col}" stroke-width="0.14" fill="none"/>')
            elif 'stroke:none' in style:
                col = re.search(r'fill:(#\w+)', style).group(1); ang = float(p.get(INK + 'angle')); pid = f'h{col[1:]}_{int(ang) % 180}'
                defs[pid] = (f'<pattern id="{pid}" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate({-ang})">'
                             f'<rect width="1.6" height="1.6" fill="{col}" fill-opacity="0.55"/><path d="M0,0.8 H1.6" stroke="{col}" stroke-width="0.35"/></pattern>')
                body.append(f'<path d="{d}" fill="url(#{pid})" fill-rule="evenodd" stroke="{col}" stroke-width="0.25"/>')
            else:
                col = re.search(r'stroke:(#\w+)', style).group(1)
                body.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="0.5" stroke-dasharray="1.2 0.8"/>')
    open(out, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="900"><defs>{"".join(defs.values())}</defs><rect x="-5" y="-5" width="400" height="400" fill="#f4f1ea"/>{"".join(body)}</svg>')
for v in sys.argv[1:]:
    os.makedirs(f'{v}/out', exist_ok=True)
    blueprint(f'{v}/eagle.svg', ['green'], f'{v}/out/layer_green.svg', box=(13, 76, 49, 37))       # the left sleeve
    blueprint(f'{v}/eagle.svg', ['green', 'cream', 'gold', 'rust', 'black', 'charcoal'], f'{v}/out/layer_all.svg', box=(13, 76, 49, 37))
