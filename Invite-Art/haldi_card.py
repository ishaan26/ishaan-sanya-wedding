# python haldi_card.py <out> [parts] [samples] : one picture for the Haldi card on the home page, in the same style as the other five. The Haldi invite itself is separate (Invite-Site).
from vyah_site import *


def card():
    m = begin(); on('sky'); sky([(0, '#FFF3C9'), (.45, '#FFEDB0'), (.7, '#FFE08A'), (1, '#F7B92E')], 40, 1.1); on('floor'); plane(FZ, mat('stone', '#F2CE86', .7, bump=.3, bscale=2), -14, 30)
    fl = [marigold('#F59A12', 'a'), marigold('#FFC62E', 'y'), marigold('#E2560F', 'b')]; w = marigold('#FFFDF2', 'w'); mo = mogra(); lf = leafy(mat('mango', '#2F7030', .42, vary=.25, coat=.2), .95, .17)
    on('t1'); trees(26, '#B7C76A', 260, 1.5, ((60, 1240, 125), (300, 1250, 95), (540, 1262, 90), (780, 1250, 100), (1020, 1235, 125), (-100, 1240, 110), (1180, 1250, 110)), 1400)
    on('t2') # marigold strings on either side, as behind a haldi seat
    for i, px in enumerate((150, 205, 260, 820, 875, 930)): string(P(px, 60, 15), P(px, 1010 + (i * 37) % 90 + (60 if i in (0, 5) else 0), 15), .02, [fl[i % 3], fl[i % 3], w if i % 2 else fl[(i + 1) % 3]], .42, .78)
    o = V((0, 4.2, FZ)); on('floor')
    for R, n, f, s in ((4.1, 74, fl[0], .5), (3.7, 66, w, .46), (3.3, 60, fl[2], .46)): [copy(f, o + V((cos(i / n * 2 * pi) * R, sin(i / n * 2 * pi) * R, .08)), (0, 0, i), s) for i in range(n)]
    [copy(lf, o + V((cos(i / 44 * 2 * pi) * 4.35, sin(i / 44 * 2 * pi) * 4.35, .05)), (.25, 0, i / 44 * 2 * pi - pi / 2), .95) for i in range(44)]
    on('lot1'); b = o + V((0, 0, .02)); lathe('urli', [(0, .3), (.5, .3), (.62, 0), (.75, 0), (.7, .34), (1.5, .62), (1.95, 1.15), (2.0, 1.5), (2.3, 1.62), (2.32, 1.7), (1.9, 1.62), (1.82, 1.4), (0, 1.3)], brass(), 96, loc=b, s=1.42)
    lathe('paste', [(0, 1.62), (.6, 1.6), (1.2, 1.52), (1.88, 1.46)], mat('paste', '#F5AE0C', .45, coat=.35, bump=.8, bscale=3), 64, .04, 5, b, 1.42)
    [copy(fl[i % 3] if i % 2 else w, b + V((cos(i / 26 * 2 * pi) * 2.95, sin(i / 26 * 2 * pi) * 2.95, 2.45)), (rnd.uniform(-.2, .2), 0, i), .66) for i in range(26)]; [copy(f, b + V((x * 1.4, y * 1.4, 2.36)), (.15, 0, x), .85) for f, x, y in ((fl[2], -.5, -.5), (w, .35, -.75), (fl[0], .1, .3))]
    for s in (-1, 1): # two little bowls: turmeric powder and rose petals
        c = V((s * 2.5, .2, FZ)); lathe('katori', [(0, 0), (.45, 0), (.62, .12), (.85, .55), (.9, .57), (.84, .5), (.5, .14), (0, .12)], brass(), 56, loc=c, s=1.05); col = '#F7B618' if s < 0 else '#C4152F'; lathe('pw', [(0, .78), (.3, .66), (.78, .46)], mat('pw' + col, col, .85, bump=.8, bscale=12), 40, .05, 5, c, 1.05)
    gl = mat('hy', '#EFA412', .7, bump=.3, bscale=6); cr = mat('lime', '#FFF2D2', .85, bump=.35, bscale=5); mg = mat('hm', '#B3243F', .7, bump=.3, bscale=6); g = add(diamond(mat('thread3', '#FFF2D2', .5, sheen=.6)), (0, 99, 0))
    on('gateb'); gate('haveli', 130, 950, 690, 4, cr, None, 3, mm=mg); on('gate'); gate('haveli', 62, 1018, 720, 0, gl, g, 3, pitch=150, mm=mat('hd2', '#B8520C', .7))
    on('toran'); swag_row(-320, 1400, 40, -1.6, 6, 1.35, [fl[2], w], mo, .6, 2.3); [hang(P(px, -690, -1.5), 7.3, mo, fl[2], .5) for px in (-320, 34, 320, 607, 893, 1180)]
    on('pots'); [kalash(P(px, 1690, -2.6), .98, lf, fl[2]) for px in (70, 1010)]
    on('x'); day(); setup(SM, '#FFF0C8', .5); q = shots(m, 'a'); q('sky', 'sky floor', 36, .6, solid=True); q('t1', 't1', 35.4, .7); q('t2', 't2', 34, .8); q('lot1', 'lot1', 32, 1); q('gateb', 'gateb', 31); q('gate', 'gate', 26.6); q('toran', 'toran', 25); q('pots', 'pots', 23.8); end(m, 'a')


if __name__ == '__main__': run(dict(a=card))
