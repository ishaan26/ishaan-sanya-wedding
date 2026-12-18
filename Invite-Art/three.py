# The 3 written in laddoos. python three.py <work/vyah/b.json> puts it into the scene's notes without rendering anything again.
import json, math, random, sys


def three(size=60, gap=52, off=25.5):
    """two rows of laddoos along one pen line: a round upper bowl, a wider lower one, meeting at a short waist. They come in the order the 3 is written"""
    arcs = [(525, 448, 142, 131, 205, 452), (525, 752, 187, 173, -92, 158)]; pts = []
    for k, (cx, cy, rx, ry, a0, a1) in enumerate(arcs):
        for side in (-1, 1):
            X, Y = rx + side * off, ry + side * off; P = [(cx + math.cos(math.radians(a0 + (a1 - a0) * i / 900)) * X, cy + math.sin(math.radians(a0 + (a1 - a0) * i / 900)) * Y) for i in range(901)]; S = [0]
            for p, q in zip(P, P[1:]): S.append(S[-1] + math.dist(p, q))
            n = round(S[-1] / gap); j = 0
            for i in range(n + 1):
                while S[j] < S[-1] * i / n - 1e-6: j += 1
                pts.append((k + j / 900, *P[j], side))
    keep = []
    for p in sorted(pts, key=lambda p: (p[0] < 1, p[0])): # the lower bowl is laid first, the upper one gives way where they meet
        if all(math.dist(p[1:3], q[1:3]) > 41 for q in keep): keep.append(p)
    rnd = random.Random(3); return [[round(x, 1), round(y, 1), size, rnd.choice((6, 7)), round(rnd.uniform(-.3, .3), 2)] for _, x, y, _ in sorted(keep)]


if __name__ == '__main__':
    p = sys.argv[1]; m = json.load(open(p)); m['bits'] = dict(rows=three(), d=m['bits']['d']); json.dump(m, open(p, 'w')); print(len(m['bits']['rows']), 'laddoos')
