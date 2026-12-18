# python logo_amp.py <out.png> : the "&" of Ishaan & Sanya as one mark. Its heavy stroke is an S, its bowl closes round an I, one line runs through all of it. Needs shapely and fonttools
import sys, math
import numpy as np
from logo_one import nib, ink, path, ball, box, unary_union, Polygon, Image, draw
from logo_ideas import petal
from scipy.interpolate import CubicSpline
def flow(P, W, n=420): # a smooth line through points, its thickness carried along
    P = np.array(P, float); t = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T) ** .5)]; u = np.linspace(0, t[-1], n); p = CubicSpline(t, P)(u); s = np.interp(u, t, t); w = np.interp(u, np.interp(np.linspace(0, 1, len(W)), np.linspace(0, 1, len(t)), t), W)
    for _ in range(60): w = np.r_[w[0], (w[:-2] + 2 * w[1:-1] + w[2:]) / 4, w[-1]]
    return p.tolist(), w.tolist()
def leaf(x, y, a, L, B, bend=.16): # one leaf: a pointed blade with a slight bend, growing from (x, y)
    t = np.linspace(0, 1, 40); c = bend * L * np.sin(np.pi * t); h = B * np.sin(np.pi * t ** .8) ** .9; u, v = math.cos(math.radians(a)), math.sin(math.radians(a)); P = [(L * q, d + e) for q, d, e in zip(t, c, h)] + [(L * q, d - e) for q, d, e in zip(t[::-1], c[::-1], h[::-1])]
    return Polygon([(x + p * u - q * v, y + p * v + q * u) for p, q in P]).buffer(.35)
def stem(x, y0, y1, w, s): # a Roman I with soft brackets
    def q(y, k): return Polygon([(x - s, y), (x - s, y + 1.6 * k)] + [(x - s + (s - w / 2) * t, y + k * (1.6 + 6 * t ** 2.6)) for t in np.linspace(0, 1, 16)] + [(x + s - (s - w / 2) * t, y + k * (1.6 + 6 * t ** 2.6)) for t in np.linspace(1, 0, 16)] + [(x + s, y + 1.6 * k), (x + s, y)])
    return unary_union([box(x - w / 2, y0, x + w / 2, y1), q(y0, 1), q(y1, -1)])
def mark(small=False): # small: for the browser tab, no leaves and a heavier line
    S = [(4, -30), (8, -46), (28, -56), (52, -47), (60, -22), (45, 1), (22, 20), (9, 39), (13, 56), (28, 64), (43, 56), (47, 40)]; T = [(39, 20), (20, 5), (-8, -6), (-32, -22), (-44, -46), (-35, -72), (-8, -85), (30, -82), (64, -62), (84, -36), (96, -10)]
    W = [5, 4, 4, 8, 13.5, 15, 13.5, 11, 8, 3.4, 2.8, 3, 3.2, 3.2, 3, 4, 8.5, 11, 9, 4.5, 3.4, 3.2, 2.8, 1.6]; W = [max(v, 6) + 1 for v in W] if small else W
    p, w = flow(S + T, W, 900); P = np.array(p); cut = int(np.argmin(np.hypot(*(P - S[-1]).T))); front = unary_union([ink(p[:cut + 1], w[:cut + 1]), ball(4, -30, 6.4 if small else 5.6)]); back = ink(p[cut:], w[cut:]); g = 2.6 if small else 1.7; spine = ink(p[int(cut * .42):int(cut * .72)], w[int(cut * .42):int(cut * .72)])
    back = back.difference(spine.buffer(g)); i = stem(-18, -76.2, -16.4, 9.5 if small else 8, 11.5); L = [] if small else [leaf(95.5, -11, 62, 21, 4.6, .1), leaf(90, -24, 10, 19, 4.2, -.18), leaf(88.5, -28, 118, 18, 4.0, .18), leaf(78.5, -44, 2, 15, 3.4, -.18)]
    return [unary_union([front, back, i, *L])]
def svg(G, colour='#A8752F', pad=4):
    x0, y0, x1, y1 = G.bounds; f = lambda R: 'M' + 'L'.join(f'{x - x0 + pad:.2f} {y1 - y + pad:.2f}' for x, y in R.simplify(.03).coords[:-1]) + 'Z'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {x1 - x0 + 2 * pad:.1f} {y1 - y0 + 2 * pad:.1f}"><path fill="{colour}" fill-rule="evenodd" d="' + ''.join(f(p.exterior) + ''.join(f(q) for q in p.interiors) for p in getattr(G, 'geoms', [G])) + '"/></svg>'
if __name__ == '__main__':
    im = Image.new('RGB', (1800, 1000), '#FBF6EC')
    for n in (0, 1): G = mark(n == 1); x0, y0, x1, y1 = unary_union(G).bounds; draw(im, G, [], 450 + n * 900 - (x0 + x1) / 2 * 5.4, 500 + (y0 + y1) / 2 * 5.4, 5.4)
    for n, q in enumerate((32, 64, 120)): G = mark(n < 2); x0, y0, x1, y1 = unary_union(G).bounds; k = q / (y1 - y0); draw(im, G, [], 830 + n * 100 - (x0 + x1) / 2 * k, 930 + (y0 + y1) / 2 * k, k)
    im.save(sys.argv[1]); [open(f'logo/amp{e}.svg', 'w').write(svg(mark(e != '')[0])) for e in ('', '-small')]
    G = mark()[0]; import json; json.dump([[(round(x, 3), round(y, 3)) for x, y in r.simplify(.02).coords[:-1]] for q in getattr(G, 'geoms', [G]) for r in (q.exterior, *q.interiors)], open('logo/amp.json', 'w')) # outlines for palace.py, which makes it in gold
