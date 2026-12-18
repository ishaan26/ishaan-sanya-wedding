# python logo_one.py <out.png> : one unbroken pen stroke that is the I, the S and the ampersand together. Needs shapely and fonttools (LIBS)
import math, sys
from logo_ideas import Point, box, ball, petal, unary_union, A, Polygon, Image, ImageDraw, ImageFont, draw
def nib(S, thick=12, thin=2.5, ang=32, n=70, ends=(1, 1)): # a broad pen held at one angle: thick and thin come from the direction, as in real lettering
    pts = []
    for p0, c1, c2, p1 in S:
        for i in range(n + (S[-1][3] is p1)): t = i / n; pts.append([sum(c * q[k] for c, q in zip(((1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3), (p0, c1, c2, p1))) for k in (0, 1)])
    W = []
    for i in range(len(pts)): a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]; W.append(thin + (thick - thin) * abs(math.sin(math.atan2(b[1] - a[1], b[0] - a[0]) - math.radians(ang))) ** 1.7)
    for _ in range(40): W = [W[0]] + [(W[i - 1] + 2 * W[i] + W[i + 1]) / 4 for i in range(1, len(W) - 1)] + [W[-1]]
    return pts, W
def ink(pts, W): return unary_union([unary_union([Point(*p).buffer(v / 2), Point(*q).buffer(w / 2)]).convex_hull for p, q, v, w in zip(pts, pts[1:], W, W[1:])])
def path(*K): # knots: (x, y, direction in degrees, reach back, reach on)
    u = lambda k, r, s: (k[0] + s * r * math.cos(math.radians(k[2])), k[1] + s * r * math.sin(math.radians(k[2]))); return [((a[0], a[1]), u(a, a[4], 1), u(b, b[3], -1), (b[0], b[1])) for a, b in zip(K, K[1:])]
def crossed(pts, W, i0, i1, j0, j1, gap=1.6): # the later part passes under the earlier one, with a thin gap
    top = ink(pts[i0:i1], W[i0:i1]); return lambda g: g.difference(top.buffer(gap))
def serif(x, y, w, s=1): q = [(x - w, y), (x - w, y - 2.2 * s)] + [(x - w + (w - 5.6) * t, y - s * (2.2 + 7 * t ** 3)) for t in [i / 12 for i in range(13)]]; return Polygon(q + [(2 * x - a, b) for a, b in q[::-1]]).buffer(.25)

def A1(): # S from its tail up and over, back through itself, into the I, out of the I's foot and up into the arm
    K = [(3, -14, -78, 0, 10), (24, -32, 0, 13, 14), (47, -8, 92, 14, 15), (27, 14, 148, 13, 13), (7, 37, 88, 13, 12), (27, 56, 0, 12, 10), (43, 39, -98, 9, 12), (22, 7, 212, 15, 18), (-27, -26, -90, 26, 12), (-27, -44, -90, 6, 14), (6, -67, 0, 17, 30), (70, -24, 78, 24, 8), (84, -14, -10, 7, 4), (87, -21, -110, 3, 0)]
    S = path(*K); p, w = nib(S); n = 70; front, back = ink(p[:6 * n], w[:6 * n]), ink(p[6 * n:], w[6 * n:]); spine = ink(p[2 * n:4 * n], w[2 * n:4 * n])
    near = box(8, -4, 41, 28); back = unary_union([back.difference(spine.buffer(1.7)), back.difference(near)]); I = unary_union([box(-32.4, -46, -21.6, 60), serif(-27, 62, 16)])
    return [front, unary_union([back, I]), ball(4, -15, 4.2), ball(85.5, -20, 3.8)]
def A2(): # the same stroke with a full round bowl; the I grows out of the bowl's left side
    K = [(8, -10, -80, 0, 8), (27, -26, 0, 11, 13), (48, -3, 92, 13, 14), (29, 18, 147, 13, 13), (10, 40, 88, 13, 11), (29, 58, 0, 11, 10), (44, 42, -98, 9, 12), (21, 9, 208, 15, 22), (-40, -32, -92, 24, 18), (0, -68, 0, 24, 34), (68, -22, 80, 24, 8), (82, -11, -10, 8, 4), (85, -18, -110, 3, 0)]
    S = path(*K); p, w = nib(S); n = 70; front, back = ink(p[:6 * n], w[:6 * n]), ink(p[6 * n:], w[6 * n:]); spine = ink(p[2 * n:4 * n], w[2 * n:4 * n]); near = box(8, -2, 43, 32); back = unary_union([back.difference(spine.buffer(1.7)), back.difference(near)])
    I = unary_union([box(-20.4, -90, -9.6, 60), serif(-15, 62, 16), serif(-15, -92, 16, -1)]); b2 = back.buffer(1.7); up = unary_union([I.difference(b2.intersection(box(-40, -90, 20, -40)))]); back = back.difference(I.buffer(1.7).intersection(box(-40, -40, 8, 20)))
    return [front, up, back, ball(9, -11, 4.2), ball(83.5, -17, 3.8)]
def outline(S, n=60): return Polygon([tuple(sum(c * q[k] for c, q in zip(((1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3), z)) for k in (0, 1)) for z in S for t in [i / n for i in range(n)]]).buffer(0)
def flower(x, y, r, a=90): return unary_union([petal(x + .2 * r * math.cos(math.radians(a + k * 72)), y + .2 * r * math.sin(math.radians(a + k * 72)), a + k * 72, r * .85, r * .3) for k in range(5)])
def B(rich): # the ampersand: its bowl is a paisley with the I cut out of it, its spine is the S, and one line runs through all of it
    K = [(19, -8, -75, 0, 8), (34, -21, 0, 10, 12), (54, 1, 92, 13, 14), (35, 23, 146, 13, 14), (15, 47, 88, 14, 13), (36, 68, 0, 13, 11), (53, 50, -97, 10, 13), (27, 15, 213, 17, 14), (2, 2, 200, 10, 0)]
    p, w = nib(path(*K), 12.5, 2.8); n = 70; front, back = ink(p[:6 * n], w[:6 * n]), ink(p[6 * n:], w[6 * n:]); spine = ink(p[2 * n:4 * n], w[2 * n:4 * n]); near = box(14, 3, 50, 39)
    pod = outline([((17, 9.5), (-10, 2), (-56, 2), (-56, -38)), ((-56, -38), (-56, -64), (-38, -80), (-14, -80)), ((-14, -80), (8, -80), (20, -64), (16, -46)), ((16, -46), (12, -28), (-2, -8), (17, 9.5))])
    ap, aw = nib(path((-30, -77, -18, 0, 12), (10, -80, 4, 14, 26), (66, -34, 72, 24, 12), (82, -20, 0, 8, 0)), 9.5, 2.6); arm = ink(ap, aw)
    back = unary_union([back.difference(spine.buffer(1.8)), back.difference(near)]); h = 25; x, y = -20, -42; I = unary_union([box(x - 4.4, y - h, x + 4.4, y + h), serif(x, y + h, 11.5), serif(x, y - h, 11.5, -1)]); body = unary_union([pod, back, arm]).difference(unary_union([front.buffer(1.8).intersection(box(-60, -90, 20, 12))])); 
    ring = pod.buffer(-4).difference(pod.buffer(-5.1)); body = body.difference(I)
    if rich:
        body = body.difference(ring); e = pod.buffer(-9).exterior; N = 34; dots = [ball(q.x, q.y, 1.05) for q in (e.interpolate(k / N, normalized=True) for k in range(N))]; body = body.difference(unary_union([d for d in dots if d.distance(I) > 2.4]))
    end = flower(87, -20, 11, 20) if rich else ball(84, -21.5, 4.4)
    return [front, body.difference(ring) if not rich else body, ball(20, -9.5, 4.4), end]
if __name__ == '__main__':
    im = Image.new('RGB', (1800, 900), '#FBF6EC')
    for n, r in enumerate((0, 1)): G = B(r); x0, y0, x1, y1 = unary_union(G).bounds; draw(im, G, [], 450 + n * 900 - (x0 + x1) / 2 * 5, 450 + (y0 + y1) / 2 * 5, 5)
    im.save(sys.argv[1])
