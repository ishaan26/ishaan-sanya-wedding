# python wedding_ivory.py <out> [a,b,c,d,door,petals or all] [samples] : the Wedding invite in the ivory palace look, cut into depth layers.
# Words are not drawn here: node ../Invite-Series/tools/words.mjs adds them. door_crest() lays their initials on the doors.
from boards_kit import *
import boards2
from boards2 import wfl, blue, lit_win, BLUE
from series import ending, cells, pet, up, doors, hide
from PIL import Image, ImageFilter
layers.R0 = FULL = (-180, -610, 1440, 3140); F_ = -7.2
CARPET = '#A34A50'


def court(m, fl, lf, mo, Y, size, near, rows, walk):
    """the courtyard, each part on its own layer: sky, palace t1, floor (with the carpet), far hedges lot2, near hedges lot1, urns"""
    from palace import palace2
    on('sky'); sky(BLUE, 95, 1).scale = (2.2, 1, 2); on('t1'); palace2(Y, size)
    for o in bpy.context.scene.collection.objects:
        if o.name.startswith('dome') and abs(o.location.x) < .1: o.location.y += 3
        if o.type == 'LIGHT': o.data.energy = 0
    # the near floor is a real sheet in the invite, up to Y 9; beyond that it belongs to the palace picture.
    mb = mat('marble', '#E6DED1', .35, coat=.2, bump=.04, bscale=2); a, b, w = walk; c = mat('carpet', CARPET, .85, sheen=.6, bump=.15, bscale=16)
    for tag, y0, y1 in (('floor', -25, 9.1), ('far', 9.1, 94)):
        on(tag); plane(F_, mb, y0, y1, 130); p, q = max(a, y0), min(b, y1); add(mesh('carpet', [(-w, p, F_ + .03), (w, p, F_ + .03), (w, q, F_ + .03), (-w, q, F_ + .03)], [(0, 1, 2, 3)], c, False))
        for s in (-1, 1): block(s * w - .16, s * w + .16, p - (.1 if p == a else 0), q, F_, F_ + .07, m, bev=0); tube([V((s * (w - .34), p, F_ + .05)), V((s * (w - .34), q, F_ + .05))], .03, gold())
    for o in bpy.context.scene.collection.objects:
        if o.get('L') in ('floor', 'far') and o.name.startswith(('floor', 'carpet')): o.visible_shadow = False
    hd = mat('hedge', '#7F9073', .9, bump=.9, bscale=9, sheen=.3); cm = mat('cyp', '#7C8C74', .95, bump=1, bscale=7); cyp = lambda x, y, s=1: lathe('cyp', [(.05, 0), (.8, .5), (1.05, 1.6), (.85, 3.6), (.45, 5.4), (.02, 6.8)], cm, 40, loc=V((x, y, F_ + .4)), s=s)
    for s in (-1, 1):
        for tag, y0, y1 in (('lot1', near, 12), ('lot2', 12, 29)):
            on(tag); block(s * 4.9 - .75, s * 4.9 + .75, y0, y1, F_, F_ + 1.1, hd, bev=.12)
            for i in range(int((y1 - y0) * 12)): copy(fl[rnd.choice((0, 0, 1, 2))], (s * 4.9 + rnd.uniform(-.8, .8), rnd.uniform(y0, y1), F_ + 1.12 + rnd.uniform(0, .12)), (rnd.uniform(-.5, .7), rnd.uniform(-.5, .5), i), rnd.uniform(.42, .7))
        for yy in rows: on('lot1' if yy < 12 else 'lot2'); cyp(s * 7.7, yy)
        on('lot2'); block(s * 19 - 11, s * 19 + 11, 22, 24, F_, F_ + 1.5, hd, bev=.12); [cyp(s * x, 25, 1.15) for x in (10, 13, 16, 19, 22, 25)]
def urns(m, fl, lf, y=4.2):
    on('urns')
    for s in (-1, 1): c = V((s * 3.75, y, F_)); lathe('urn', [(.62, 0), (.66, .15), (.3, .4), (.24, .75), (.5, 1.0), (.85, 1.5), (.92, 1.75), (.8, 1.85)], m, 48, .04, 14, c); bunch(c + V((0, 0, 2.05)), .95, fl, lf, 100, .6)
def gateway(m, f, lf, mo):
    on('gate'); A = portal('palace', m, 440, 640); top = toparch(A); on('roses'); drape_flowers(A, 72, f, lf, mo, 78, -3, 0, .62); cloud([(20, 1320), (22, 960), (52, 640)], f, lf, mo, lambda t: 18 + 50 * t, 1.6, -3); drape_flowers(A, 72, f, lf, mo, 46, -3, .74, 1)
    on('toran'); strands([(118, 4.2), (150, 3), (180, 1.6), (966, 3.4), (934, 2.2), (904, 1.1)], top, mo, f, -2.6); return A
def base(m, s):
    q = shots_(m, s); q('sky', 'sky', 36, .55, solid=True, hole=1); q('t1', 't1 far', 35.4, .8, cut=1); q('floor', 'floor far', 0, .75, floor=F_, near=12, dry=1, cut=1); q('lot2', 'lot2', 35, cut=1); q('lot1', 'lot1', 31, cut=1); trim(m, f'{s}_t1'); return q
def trim(m, n): # the last dark row, where the far floor was cut, goes; the near floor lies under it
    im = Image.open(f'{OUT}/{n}.png'); r = m['layers'][n]['r']; h = int((1492.5 - r[1]) * im.height / r[3]); im = im.crop((0, 0, im.width, h)); r[3] = round(r[3] * h / Image.open(f'{OUT}/{n}.png').height, 1); im.save(f'{OUT}/{n}.png')
def shots_(m, s):
    def q(n, tags, d, k=.75, behind='', without='', **kw): # behind: layers that hide parts of this one, as they would in life. without: layers taken away, where one runs into the other and would leave it black
        G = [o for o in bpy.context.scene.collection.objects if without and o.get('L') in without.split()]
        for o in G: o.hide_render = True
        H = [o for o in bpy.context.scene.collection.objects if behind and o.get('L') in behind.split()]
        for o in H: o.is_holdout = True
        shoot(OUT, m, f'{s}_{n}', f'{tags} {behind}', d, k, **kw)
        for o in H: o.is_holdout = False
        for o in G: o.hide_render = False
    return q
def ready(world='#F4EADC', w=.5, e=.08): on('x'); studio(WHITE, 3, 2.2); setup(SM, world, w); bpy.context.scene.view_settings.exposure = e


def title():
    m = begin(); s = stone(); lit_win(); f, lf, mo = wfl(), green(), mogra(); court(s, f, lf, mo, 34, .86, 5, (7, 13, 19, 25), (1, 30, 2.5)); urns(s, f, lf); gateway(s, f, lf, mo)
    on('bell0'); chandelier(540, 290, -1.4, .62, 150); on('x'); blue(); ready(); q = base(m, 'a'); q('urns', 'urns', 30); q('bell0', 'bell0', 25, 1, swing=1); q('gate', 'gate', 24.4, behind='floor far'); q('toran', 'toran', 23.8, .9, behind='gate', swing=1); q('roses', 'roses', 23.4, .85, behind='gate'); m['mid'] = [540, 1010]; end(m, 'a')


def varmala():
    """two garlands are brought together round the 9"""
    m = begin(); s = stone(); on('wall'); face(s); gm = flowerlet(s, 8, .4); f, lf, mo = wfl(), green(), mogra()
    for r in range(-6, 24):
        for c in range(-2, 9):
            x, y = 60 + c * 160 + (r % 2) * 80, 40 + r * 116
            if not (abs(x - 540) < 460 and 1380 < y < 1800) and not (abs(x - 540) < 300 and 480 < y < 1010): copy(gm, P(x, y, 1.08), s=.8)
    for i, (cx, fs, y) in enumerate(((425, [f[2], f[2], f[2]], .1), (655, [f[0], f[1], f[0]], -.5))):
        on(f'mala{i}'); n = 400; L = [(cx + 372 * sin(a) * (1 - .16 * cos(a)), 690 - 590 * cos(a)) for a in [i / n * 2 * pi for i in range(n + 1)]]; cloud(L, fs + [fs[0], f[4]], lf, mo, lambda t: 31, 1.9, y); e = P(cx, 1285, y - .2); copy(fs[0], e, (pi / 2, 0, 0), 1.7); [hang(e + V((x, .1, -.4)), 1.1 - abs(x) * .6, mo, fs[1], .5) for x in (-.45, -.15, .15, .45)]
    on('x'); soft(3600); ready('#EAF0F4', .5, .05); q = shots_(m, 'b'); mal = [o for o in bpy.context.scene.collection.objects if str(o.get('L')).startswith('mala')]
    for o in mal: o.hide_render = True
    q('wall0', 'wall', 27.6, .7, solid=True, hole=1)
    for i in (0, 1): # they move, so each is drawn alone and carries its own soft shadow
        for o in mal: o.hide_render = o.get('L') != f'mala{i}'
        q(f'mala{i}', f'mala{i}', 26.5 - .6 * i, .95, behind='wall'); shade(m, i)
    m['mid'] = [540, 690]; m['mala'] = [.6717, .5, .527, .376, .4]; end(m, 'b') # mala: width over height of the first garland, then the middle and radii of its ring
def shade(m, i):
    im = Image.open(f'{OUT}/b_mala{i}.png'); r = m['layers'][f'b_mala{i}']['r']; k = im.width / r[2]; p = 90; a = im.getchannel('A'); s = .4; w, h = round((r[2] + 2 * p) * k * s), round((r[3] + 2 * p) * k * s); b = Image.new('L', (w, h)); b.paste(a.resize((round(im.width * s), round(im.height * s))), (round(p * k * s), round(p * k * s))); b = b.filter(ImageFilter.GaussianBlur(13 * k * s)).point(lambda v: int(v * .42)); o = Image.new('RGBA', (w, h), (92, 66, 46, 0)); o.putalpha(b); o.save(f'{OUT}/b_shade{i}.png'); m['layers'][f'b_shade{i}'] = dict(r=[r[0] - p + 26, r[1] - p + 38, r[2] + 2 * p, r[3] + 2 * p], d=27.5 - .02 * i)


def venue():
    """the mandap at the end of the courtyard; the upper half is left clear for the address, the buttons and the countdown"""
    m = begin(); s = stone(); lit_win(); f, lf, mo = wfl(), green(), mogra(); court(s, f, lf, mo, 52, .38, 14, (7, 13, 19, 25), (-.4, 30, 1.5))
    on('mandap'); mandap([f[0], f[1], f[2]], mo, F_, 1.2); light(V((0, -.6, -3.2)), 260, '#FFD9A0', .5); [setattr(o, 'visible_glossy', False) for o in bpy.context.scene.collection.objects if o.type == 'LIGHT']; on('bank'); [bunch((e * 3.9, -1.2, -6.9), 1, f, lf, 120, .6) for e in (-1, 1)]; [bunch((e * 5.6, -1.9, -7.1), 1.15, f, lf, 130, .64) for e in (-1, 1)]
    on('floor'); pe = add(mesh('pe', *petal(.3, .15, .5, .3), M['ptr']), (0, 99, 0)); [copy(pe, (rnd.gauss(0, 2.6), rnd.uniform(-6.5, -.8), F_ + .05), (rnd.uniform(-.3, .3), 0, i), rnd.uniform(.7, 1.2)) for i in range(150)]
    on('x'); blue(); ready(); q = base(m, 'c'); q('mandap', 'mandap', 27.6, .95, cut=1); q('bank', 'bank', 25.4, .9, cut=1); under(m, q); m['mid'] = [540, 1180]; end(m, 'c')
def under(m, q): # the floor right under the mandap is never black: it is drawn again without it, and the shadow may only go so deep
    import numpy as np
    for o in bpy.context.scene.collection.objects:
        if o.get('L') in ('mandap', 'bank'): o.hide_render = True
    f = f'{OUT}/c_floor.png'; a = np.asarray(Image.open(f), float); r = m['layers']['c_floor']['r'][:]; q('floor', 'floor far', 0, .75, floor=F_, near=12, dry=1, cut=1); b = np.asarray(Image.open(f), float); assert a.shape == b.shape and r == m['layers']['c_floor']['r']; a[..., :3] = np.maximum(a[..., :3], b[..., :3] * .7); Image.fromarray(a.astype('uint8')).save(f)


def door():
    def lock(C): f, lf, mo = wfl(), green(), mogra(); disc(C + V((0, -.2, 0)), 2.1, gold()); cloud(circle(225), f, lf, mo, lambda t: 50, 1.8, -.8); disc(C + V((0, -.4, 0)), 1.6, M['ivory']); [cloud([(-660 + i * 600 + t * 20, 50 + 760 * t / 30 * (1 - t / 30)) for t in range(31)], f, lf, mo, lambda t: 48, 1.3, -.8) for i in range(4)]; [hang(P(-660 + i * 600, 60, -.8), 4 if i % 2 else 3, mo, f[i % 2], .5) for i in range(5)]
    doors('palace', stone, lambda: mat('dv', '#D8CBB8', .6, bump=.2), lambda g: flowerlet(g, 8, .42), lock, '#EAF0F4', lights=((3600, '#FFF1DE'), (900, '#FFE9E0')), cards=WHITE, wstr=.45)
    m = json.load(open(f'{OUT}/door.json')); im = Image.open(f'{OUT}/door.png').convert('RGBA'); im.convert('RGB').save(f'{OUT}/door_plain.png'); r = m['layers']['door']['r']; k = im.width / r[2]; c = Image.open(os.path.join(here, 'logo/monogram.png')).convert('RGBA'); w = round(196 * k); c = c.resize((w, round(w * c.height / c.width)), Image.LANCZOS); im.alpha_composite(c, (round((540 - r[0]) * k - c.width / 2), round((960 - r[1]) * k - c.height / 2))); im.convert('RGB').save(f'{OUT}/door.png') # their initials
    begin(); s = stone(); on('velvet'); drape(-420, 640, -700, 2700, 0, mat('silk', '#E9D8C0', .6, sheen=.5, sss=.1), 7, 1.0); g = gold(); [tube([P(x, -700 + i * 170, -.55 - .1 * sin(i)) for i in range(21)], .05, g) for x in (603, 628)]
    b = add(sphere(.09, mat('prl', '#FFF8EC', .2, coat=.7), 12), (0, 99, 0)); [copy(b, P(616, -690 + i * 21, -.72)) for i in range(160)]; f = wfl(); [copy(f[(0, 2, 1)[i % 3]], P(585, -660 + i * 118, -.8), (pi / 2, i, 0), 1.0) for i in range(29)]
    on('x'); area((-13, -12, 13), (0, 0, 0), 4200, '#FFF1DE', 3); area((12, -14, -2), (0, 0, 0), 500, '#FFE9E0', 8); ready('#F4EADC', .3, .05); shoot(OUT, m, 'velvet', 'velvet', 26.4, .75); end(m, 'door')


def close():
    def ground(): s = stone(); face(s); gm = flowerlet(s, 8, .4); [copy(gm, P(60 + c * 160 + (r % 2) * 80, 40 + r * 116, 1.08), s=.8) for r in range(-6, 24) for c in range(-2, 9)]
    ending(ground, lambda: mat('dsc', '#F6EEDF', .5, coat=.15, bump=.06), [('.', 960, 40, lambda: mat('dot', '#6B1228'), 0, 'j')], '#EAF0F4', ((3400, '#FFF3E2'), (900, '#FFF0EA')), WHITE, .5)
def air():
    R = lambda i, s: up(lambda: wfl()[i], s)
    cells([pet('#8E1B33'), pet('#F3D6C8', 1.6, .5), pet('#FFF6EA', 1.7, .44), pet('#EFD9BC', 1.6, .46), R(2, 1.75), R(0, 1.75), R(4, 2.5), R(3, 1.75), R(1, 1.75), pet('#7E9270', 1.8, .4, .4, .15, 0), R(1, 1.6), pet('#DDB98E', 1.7, .42, .5, .2, 0)])


if __name__ == '__main__':
    for n, f in dict(a=title, b=varmala, c=venue, d=close, door=door, petals=air).items():
        if PART == 'all' or n in PART.split(','): layers.R0 = FULL; f()
