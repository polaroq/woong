"""Stitch-type map of one punched design: tatami fill = blue, satin = red, run = green.
Writes picture | thread render | type map for a region given as fractions of the design.
  python type_map.py <picture> <punch_out_dir> <out.jpg> [--box x0 y0 x1 y1] [--px_per_mm 12]"""
import argparse, json, os, re, subprocess, sys, tempfile
import cv2, numpy as np

BLUE, RED, GREEN = (200, 120, 40), (50, 50, 225), (60, 170, 60)      # BGR

def subpaths(d):
    out = []
    for part in re.split(r'M', d)[1:]:
        pts = np.array([[float(a), float(b)] for a, b in re.findall(r'(-?[\d.]+),(-?[\d.]+)', part)])
        if len(pts): out.append(pts)
    return out

def type_map(svg, size_mm, ppm, paper):
    W, H = int(round(size_mm[0] * ppm)), int(round(size_mm[1] * ppm))
    im = np.full((H, W, 3), paper, np.uint8)
    for e in re.findall(r'<path[^>]*>', open(svg).read()):
        sp = [(p * ppm).round().astype(np.int32) for p in subpaths(re.search(r' d="([^"]*)"', e).group(1))]
        if 'inkstitch:angle=' in e:
            cv2.fillPoly(im, sp, BLUE, lineType=cv2.LINE_AA)
            ang = np.deg2rad(float(re.search(r'inkstitch:angle="(-?[\d.]+)"', e).group(1)))      # hatch along the rows
            m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, sp, 1)
            yy, xx = np.mgrid[0:H, 0:W]; h = ((xx * np.sin(ang) + yy * np.cos(ang)) % (1.2 * ppm)) < 0.12 * ppm
            im[(m > 0) & h] = (235, 185, 130)
        elif 'satin_column' in e and len(sp) >= 2:
            a, b = sp[0], sp[1]
            if np.hypot(*(a[0] - b[0])) > np.hypot(*(a[0] - b[-1])): b = b[::-1]
            cv2.fillPoly(im, [np.vstack([a, b[::-1]])], RED, lineType=cv2.LINE_AA)
            n = max(2, int(len(a) / 3))                                                           # a few stitches across the column
            for t in np.linspace(0, 1, n):
                p, q = a[int(t * (len(a) - 1))], b[int(t * (len(b) - 1))]
                cv2.line(im, tuple(int(v) for v in p), tuple(int(v) for v in q), (150, 150, 255), 1, cv2.LINE_AA)
        elif 'stroke_method' in e:
            for p in sp: cv2.polylines(im, [p], False, GREEN, max(1, int(0.25 * ppm)), cv2.LINE_AA)
    return im

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('picture'); ap.add_argument('out_dir'); ap.add_argument('out')
    ap.add_argument('--box', type=float, nargs=4, default=[0, 0, 1, 1]); ap.add_argument('--px_per_mm', type=float, default=12)
    a = ap.parse_args(); plan = json.load(open(os.path.join(a.out_dir, 'plan.json')))
    paper = (226, 233, 236)
    tm = type_map(os.path.join(a.out_dir, 'design.svg'), plan['size_mm'], a.px_per_mm, paper)
    with tempfile.TemporaryDirectory() as t:
        subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'zoom_render.py'), a.picture, a.out_dir,
                        os.path.join(t, 'z'), '--bands', '1', '--px_per_mm', str(a.px_per_mm)], check=True, stdout=subprocess.DEVNULL)
        z = cv2.imread(os.path.join(t, 'z_1.jpg'))
    w = (z.shape[1] - 12) // 2; pic, thread = z[:, :w], z[:, w + 12:w + 12 + w]
    tm = cv2.resize(tm, (w, z.shape[0]), interpolation=cv2.INTER_AREA)
    x0, y0, x1, y1 = a.box; H = z.shape[0]; sl = (slice(int(y0 * H), int(y1 * H)), slice(int(x0 * w), int(x1 * w)))
    gap = np.full((sl[0].stop - sl[0].start, 10, 3), 255, np.uint8)
    cv2.imwrite(a.out, np.hstack([pic[sl], gap, thread[sl], gap, tm[sl]]), [cv2.IMWRITE_JPEG_QUALITY, 88])
