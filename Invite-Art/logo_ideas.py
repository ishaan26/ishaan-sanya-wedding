# python logo_ideas.py <out.png> : four flat ideas for one I & S mark, side by side. Needs shapely and fonttools (LIBS)
import math, sys
from logo import put, over, unary_union, Polygon, A
from shapely.geometry import Point, LineString, box
from PIL import Image, ImageDraw, ImageFont
def curve(P, n=26): # smooth line through points, width carried along
    Q = [P[0]] + P + [P[-1]]; o = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        for j in range(n): t = j / n; o.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in range(3)))
    return o + [P[-1]]
def brush(P): c = curve(P); return unary_union([unary_union([Point(*p[:2]).buffer(max(.4, p[2] / 2)), Point(*q[:2]).buffer(max(.4, q[2] / 2))]).convex_hull for p, q in zip(c, c[1:])])
def weave(a, b, gap, above): # a over b, except where above(x, y) says b is on top
    o = a.intersection(b)
    for g in getattr(o, 'geoms', [o]):
        if g.area < .2: continue
        z = g.buffer(gap * 2.5); x, y = g.centroid.coords[0]
        if above(x, y): a = a.difference(b.buffer(gap).intersection(z))
        else: b = b.difference(a.buffer(gap).intersection(z))
    return a, b
ball = lambda x, y, r: Point(x, y).buffer(r)
def leaf(x, y, a, l, w): q = [(t / 16 * l, w * math.sin(math.pi * (t / 16) ** .8)) for t in range(17)]; return A.translate(A.rotate(Polygon(q + [(u, -v) for u, v in q[::-1]]).buffer(0), a, origin=(0, 0), use_radians=False), x, y)

def bez(S, n=60): # joined bezier pieces: (p0, c1, c2, p1, width at start, width at end)
    g = []
    for p0, c1, c2, p1, w0, w1 in S:
        pt = [(*[(1 - t) ** 3 * p0[k] + 3 * (1 - t) ** 2 * t * c1[k] + 3 * (1 - t) * t * t * c2[k] + t ** 3 * p1[k] for k in (0, 1)], w0 + (w1 - w0) * (3 * t * t - 2 * t ** 3)) for t in [i / n for i in range(n + 1)]]
        g += [unary_union([Point(*p[:2]).buffer(p[2] / 2), Point(*q[:2]).buffer(q[2] / 2)]).convex_hull for p, q in zip(pt, pt[1:])]
    return unary_union(g)
def one(): # the S itself turns into the ampersand: its tip runs on behind it, becomes the bowl and lifts into the arm. The I stands in the bowl
    S = put('S', 98, 15, 19); x1 = S.bounds[2]; tip = min((p for p in S.exterior.coords if p[0] > x1 - 5 and p[1] > 14), key=lambda p: p[1]); a, b = tip[0] - .6, tip[1] + 5
    T = bez([((a, b), (a - 1, b - 22), (6, 8), (-20, -6), 2.4, 4.6), ((-20, -6), (-44, -19), (-58, -34), (-54, -50), 4.6, 9.5), ((-54, -50), (-49, -70), (-16, -72), (8, -68), 9.5, 4), ((8, -68), (42, -62), (58, -38), (62, -16), 4, 4), ((62, -16), (65, -1), (80, 2), (80, -9), 4, 3)]); T = unary_union([T, ball(76.5, -9.5, 5)])
    top = unary_union([S, T]).intersection(box(a - 9, b - 1.5, a + 9, b + 9)); I = put('I', 152, -27, -10, sx=.5); T2, S2 = T, S
    T2 = unary_union([over(S, T, 1.7, 3), T.intersection(box(a - 4, b - 7, a + 4, b + 4))]); S2 = unary_union([S, T2]); i = over(T, over(S, I, 1.7, 3), 1.7, 3); return [S2, i], []
def petal(x, y, a, l, w): q = [(t / 24 * l, w * math.sin(math.pi * (t / 24) ** .72) ** .85) for t in range(25)]; return A.translate(A.rotate(Polygon(q + [(u, -v) for u, v in q[::-1]]).buffer(0), a, origin=(0, 0)), x, y)
def two(): # the ampersand is a garland of roses; the gold I and S are threaded through it
    import random; R = random.Random(5); e = put('&', 108, 0, 0, 1.5); i, s = put('I', 126, -27, 0, 0, .66), put('S', 94, 45, 1); x0, y0, x1, y1 = e.bounds; B = []; L = []
    for size, inset, tries in ((15, 5.2, 2500), (11.5, 3.6, 4000), (8.5, 2.2, 6000), (6, .8, 9000), (4.4, .1, 9000)): # big roses first, smaller ones in the gaps
        core = e.buffer(-inset)
        for _ in range(tries):
            x, y = R.uniform(x0, x1), R.uniform(y0, y1)
            if core.contains(Point(x, y)) and all((x - a) ** 2 + (y - b) ** 2 > ((size + c) * .37) ** 2 for a, b, c in B): B.append((x, y, size))
    for k in range(64): q = e.exterior.interpolate(k / 64, normalized=True); r = e.exterior.interpolate((k + .3) / 64 % 1, normalized=True); a = math.degrees(math.atan2(r.y - q.y, r.x - q.x)); L.append(petal(q.x, q.y, a + R.choice((35, -60)), 7.5, 1.9))
    g = unary_union([e.buffer(-1), *L]); s = over(i, s, 1.5, 60); return [i, s], [(g, '#7E9070', 1)] + [('rose', 5 if R.random() < .8 else 8, x, y, c, R.choice(((1, 1, 1), (1, .84, .82), (.96, .7, .69), (1, .9, .86))), 1) for x, y, c in B]
def three(): # the plain monogram in bloom
    e, i, s = put('&', 100), put('I', 122, -25, 0, 0, .72), put('S', 90, 41, 1); i = over(e, i, 1.4, 2); s = over(e, over(i, s, 1.4, 60), 1.4, 60); L = []; m = unary_union([e, i, s])
    for P in ([((-34, -50), (-66, -44), (-74, 0), (-52, 32), 1.8, .8)], [((40, -50), (84, -48), (92, -4), (76, 26), 1.8, .8)]):
        (p0, c1, c2, p1, *_), = P; L.append(bez(P)); at = lambda t: tuple((1 - t) ** 3 * p0[k] + 3 * (1 - t) ** 2 * t * c1[k] + 3 * (1 - t) * t * t * c2[k] + t ** 3 * p1[k] for k in (0, 1))
        for n in range(1, 8): t = .22 + n * .1; q, r = at(t), at(t + .01); a = math.degrees(math.atan2(r[1] - q[1], r[0] - q[0])); L += [petal(*q, a + z, 13.5 - 5 * t, 3 - t) for z in (44, -44)]
        q, r = at(.99), at(1); L.append(petal(*r, math.degrees(math.atan2(r[1] - q[1], r[0] - q[0])), 10, 2.2))
    g = unary_union(L).difference(m.buffer(1.4)); return [e, i, s], [(g, '#8A9B7C'), ('rose', 5, -45, -44, 30), ('rose', 4, -27, -55, 21), ('rose', 8, -58, -28, 18), ('rose', 5, 52, -48, 26), ('rose', 4, 35, -52, 18), ('rose', 8, 68, -38, 17)]
def four(): # held in a palace arch that rises from a lotus
    e, i, s = put('&', 80, -7.5, 2), put('I', 97, -27.5, 2, 0, .72), put('S', 72, 25.3, 3); i = over(e, i, 1.4, 2); s = over(e, over(i, s, 1.4, 40), 1.4, 40); H = []
    def arch(w, h, y): # a cusped arch: four scallops a side up to a point
        q = [(w, -44), (w, y)]; n = 4; pts = [(w * math.cos(k / n * math.pi / 2) ** .9, y + h * .86 * math.sin(k / n * math.pi / 2)) for k in range(n)]
        for a, b in zip(pts, pts[1:]): mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = b[0] - a[0], b[1] - a[1]; q += [(a[0] + dx * t + dy * .42 * math.sin(math.pi * t), a[1] + dy * t - dx * .42 * math.sin(math.pi * t)) for t in [z / 16 for z in range(1, 17)]]
        a = pts[-1]; q += [tuple((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t * t * p2 + t ** 3 * p3 for p0, p1, p2, p3 in zip(a, (a[0] - 3, a[1] + 13), (4, y + h * .98), (0, y + h * 1.16))) for t in [z / 24 for z in range(1, 25)]]
        return q + [(-x, y) for x, y in q[::-1]]
    for w, h, y, b in ((61, 56, 24, 1.15), (66.5, 62, 24, .5)): H.append(LineString(arch(w, h, y)).buffer(b))
    F = [petal(0, 103, 90, 12, 3.2), ball(0, 100.5, 1.6)]; lot = []
    for a, l, w in ((90, 30, 8.5), (64, 32, 8), (116, 32, 8), (40, 36, 7.5), (140, 36, 7.5), (18, 42, 6.6), (162, 42, 6.6), (2, 50, 5), (178, 50, 5)): p = petal(0, -76, a, l, w); lot.append(p.difference(unary_union(lot).buffer(1.3)) if lot else p)
    H = [unary_union(H).difference(unary_union(lot).buffer(2))]; return [e, i, s] + H + F + lot, []

def draw(im, G, extra, cx, cy, k):
    Z = 3; W = im.size
    def fill(g, col):
        m = Image.new('L', (W[0] * Z, W[1] * Z)); d = ImageDraw.Draw(m); f = lambda R: [((cx + x * k) * Z, (cy - y * k) * Z) for x, y in R.coords]
        for p in getattr(g, 'geoms', [g]):
            if p.geom_type == 'Polygon' and not p.is_empty: d.polygon(f(p.exterior), fill=255); [d.polygon(f(q), fill=0) for q in p.interiors]
        im.paste(col, (0, 0), m.resize(W, Image.LANCZOS))
    for e in extra:
        if e[0] != 'rose' and len(e) == 2: fill(*e)
    for g in G: fill(g, '#A8752F')
    for e in extra:
        if len(e) == 3: fill(*e[:2])
        if e[0] == 'rose':
            c, x, y, s = e[1:5]; tint = e[5] if len(e) > 5 else None; r = Image.open('../Invite-Series/work/wedding2/petals.png').convert('RGBA'); w = r.width // 4; r = r.crop((c % 4 * w, c // 4 * w, c % 4 * w + w, c // 4 * w + w)); r = r.crop(r.getchannel('A').getbbox()); n = int(s * k); r = r.resize((n, n), Image.LANCZOS); r = r.rotate(hash((round(x * 9), round(y * 9))) % 360, Image.BICUBIC) if tint else r; r = Image.merge('RGBA', [q.point(lambda v, f=f: int(v * f)) for q, f in zip(r.split(), (*tint, 1))]) if tint else r; im.paste(r, (int(cx + x * k - n / 2), int(cy - y * k - n / 2)), r)
if __name__ == '__main__':
    im = Image.new('RGB', (1800, 1500), '#FBF6EC')
    for n, f in enumerate((one, two, three, four)): G, e = f(); x0, y0, x1, y1 = unary_union(G + [q[0] for q in e if len(q) == 3]).bounds; draw(im, G, e, 450 + n % 2 * 900 - (x0 + x1) / 2 * 3.8, 375 + n // 2 * 750 + (y0 + y1) / 2 * 3.8, 3.8)
    d = ImageDraw.Draw(im); f = ImageFont.truetype('fonts/u.ttf', 54); [d.text((70 + n % 2 * 900, 50 + n // 2 * 750), str(n + 1), font=f, fill='#6B1228') for n in range(4)]; im.save(sys.argv[1])
