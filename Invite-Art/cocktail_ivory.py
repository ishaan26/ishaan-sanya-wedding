# Cocktail & Ring Ceremony: a jewel box in the evening. Blush silk, soft ruby, rose gold, cut gems and two diamond rings
# python cocktail_ivory.py <out> <a,b,c,d,door,petals or all> [samples]. Same colours and things as the approved boards3.py
from five import *
import boards3 as B3, numpy as np
from PIL import ImageDraw
B3.floorz = lambda *a: None # the floor is cut in two here, see floors()
CP, CV = B3.CP, B3.CV; FLO = lambda: mat('flo', '#F8EBE3', .14, coat=.4, vary=.08); SILK = lambda: mat('bsilk', '#FAE6DE', .3, sheen=.5, coat=.2, bump=.05, bscale=40); VEL = lambda n='vel': mat(n, '#86293F', .9, sheen=.25, sss=.05)
def dress(e, w=.6, p=3, world='#FFEDE6'): on('x'); studio(CV, 3, p); setup(SM, world, w); bpy.context.scene.view_settings.exposure = e
def dim(n, r): # softly out of focus, so the rings stay the sharpest thing in the hall. r in design px
    f = f'{OUT}/{n}.png'; im = Image.open(f); k = im.width / META['layers'][n]['r'][2]; a = np.asarray(im.convert('RGBA'), float); a[..., :3] *= a[..., 3:] / 255; b = np.stack([np.asarray(Image.fromarray(a[..., i].astype('uint8')).filter(ImageFilter.GaussianBlur(r * k)), float) for i in range(4)], -1); b[..., :3] = np.where(b[..., 3:] > 0, b[..., :3] / np.maximum(b[..., 3:], 1) * 255, 0); Image.fromarray(b.clip(0, 255).astype('uint8')).convert(im.mode).save(f)
META = {}
def near_only(x0, y0, x1, y1): # render just this part of the frame (design px), so it can be very fine
    r = bpy.context.scene.render; X, Y_, W, H = layers.R0; r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = (x0 - X) / W, (x1 - X) / W, 1 - (y1 - Y_) / H, 1 - (y0 - Y_) / H
def star(m, n, x, y, R, d): # a crisp sparkle, drawn flat
    k, S = 2.2, 4; s = round(R * 2 * k); im = Image.new('L', (s * S, s * S)); c = s * S / 2; pts = []
    for i in range(16): a = i / 16 * 2 * pi; q = c * (1 if i % 8 == 4 else .74 if i % 8 == 0 else .3 if i % 4 == 2 else .052); pts.append((c + sin(a) * q, c - cos(a) * q))
    ImageDraw.Draw(im).polygon(pts, fill=255); ImageDraw.Draw(im).ellipse([c - c * .11] * 2 + [c + c * .11] * 2, fill=255); a = im.resize((s, s), Image.LANCZOS); o = Image.new('RGBA', (s, s), (255, 255, 255, 0)); o.putalpha(a); o.save(f'{OUT}/{n}.png'); m['layers'][n] = dict(r=[x - R, y - R, 2 * R, 2 * R], d=d)


def title():
    global META
    m = META = begin(); s = look(**CP); on('sky'); B3.salon(wide=75); floors(FLO()); on('gate'); portal('palace', s, 430, 640); on('bell0'); chandelier(540, 350, 6, .9, 420); g = gold(); v = VEL()
    on('curtain'); drape(-200, 340, -700, 1990, -1.6, v, 6, .3, .6, 1); drape(740, 1280, -700, 1990, -1.6, v, 6, .3, .6, -1)
    on('tab')
    for e in (-1, 1): lathe('tab', [(0, 0), (.9, 0), (.9, .1), (.2, .25), (.17, 1.6), (.35, 1.8), (1.45, 1.9), (1.5, 1.98), (1.5, 2.06), (0, 2.06)], g, 64, loc=(e * 3.75, 5, F_)); B3.tower((e * 3.75, 5, -5.14), 3, .72)
    on('rings'); lathe('ped', [(1.7, 0), (1.7, .16), (1.4, .28), (1.15, .5), (1.05, 1.5), (1.25, 1.72), (1.62, 1.84), (1.68, 2.0), (0, 2.0)], s, 160, loc=(0, -2.6, F_)); B3.cushion((0, -2.6, -4.84), 1.0); z = -4.44
    B3.band((-.58, -2.85, z + .86), .84, .125, (0, 0, .42), .36); B3.band((.58, -2.55, z + .9), .88, .15, (0, 0, -.42), .34)
    f, lf = B3.cfl(), green(); on('pots'); [bunch((e * 3.45, -1.5, -6.9), 1.05, f, lf, 120, .6) for e in (-1, 1)]
    on('x'); B3.evening(); area((-5, -13, 4), (0, -2.6, -3.4), 300, '#FFFFFF', 1.6); area((6, -11, 1), (0, -2.6, -3.4), 220, '#FFE9D6', 1.2); dress(.24)
    q = shots_(m, 'a'); q('sky', 'sky far', 36, .6, solid=True); q('bell0', 'bell0', 32.4, .9, swing=1); q('tab', 'tab', 31.4, .8); q('floor', 'floor far', 0, .75, floor=F_, near=12, dry=1); q('curtain', 'curtain', 24.8, .8, behind='floor far'); q('pots', 'pots', 24.6, 1.1); q('gate', 'gate', 24.4, .8, behind='floor far', without='pots curtain')
    f_ = f'{OUT}/a_floor.png'; a0 = np.asarray(Image.open(f_), float); r0 = m['layers']['a_floor']['r'][:]; hide('rings'); hide('pots'); q('floor', 'floor far', 0, .75, floor=F_, near=12, dry=1); b0 = np.asarray(Image.open(f_), float); assert a0.shape == b0.shape and r0 == m['layers']['a_floor']['r']; a0[..., :3] = np.maximum(a0[..., :3], b0[..., :3] * .8); Image.fromarray(a0.astype('uint8')).save(f_); hide('rings', False); hide('pots', False) # no black under the stand
    near_only(300, 1050, 780, 1900); q('rings', 'rings', 23.75, 1.9); bpy.context.scene.render.use_border = False
    [dim(f'a_{n}', r) for n, r in (('sky', 5), ('bell0', 2.5), ('tab', 3.5))]; star(m, 'a_gl0', 474, 1226, 92, 23.1); star(m, 'a_gl1', 624, 1214, 74, 23.1); star(m, 'a_gl2', 560, 1312, 40, 23.1); pack_(m, 'a')


def six():
    """jewels set themselves one by one into a 6"""
    m = begin(); look(**CP); g = gold(); on('wall'); drape(-420, 1500, -900, 2700, 1.9, VEL(), 10, .62); C = P(540, 900, .5); disc(C, 4.35, g, .1, .2); disc(C, 4.2, mat('tray', '#F6E6DC', .4, coat=.3, sheen=.2), 0, .14); pb = add(sphere(.1, mat('prl', '#FFF4EA', .18, coat=.8), 16), (0, 99, 0)); [copy(pb, p, s=1.35) for p in ringpts(C, 4.02, 96, -.2)]
    f, lf, mo = B3.cfl(), green(), mogra(); corners(f, lf, mo, LOW, [(1270, 420), (1180, 250), (1080, 60), (860, -100), (600, -210), (420, -370), (380, -680)], 92); on('x'); soft(3300, '#FFF2E6', 800); dress(.2, .55, 3, '#FFEEE8'); wall_shot(m); m['bits'] = dict(rows=rows('6', 540, 900, 540, 54, 84, (8, 5, 8, 6)), d=26.75); pack_(m, 'b')


def venue():
    """the bar, glasses ready; the plain wall above it is for the address"""
    m = begin(); s = look(**CP); g = gold(); big = [(-3000, -2400), (4000, -2400), (4000, 2600), (-3000, 2600)]; Y = 6; floors(FLO(), cut=5.9); on('sky'); A = lambda i, d=0: arch('palace', 540 + i * 330 - 140 - d, 540 + i * 330 + 140 + d, 1070, 2500)
    filled(big, [A(i) for i in range(-3, 4)], Y, .3, .05, mat('hw', '#F6DFD7', .7, bump=.08, bscale=3)); filled(big, [], Y + 1.4, .1, 0, mat('lit', '#F8DDBB', .6, emit=.5)); [tube([P(a, b, Y - .3) for a, b in A(i, 13)], .06, g) for i in range(-3, 4)]; put = B3.coupe()
    h_ = lambda y: P(0, y, Y + .7).z; bt = [(.26, 0), (.28, .05), (.28, .95), (.1, 1.35), (.1, 1.75), (.13, 1.78), (0, 1.8)]
    for i, c in enumerate(('#7E253E', '#C45A74', '#C98F52', '#3E1220')): lathe(f'bot{i}', bt, mat(f'bo{i}', c, .06, coat=1, trans=.35), 32, loc=(0, 99, i))
    bo = [o for o in bpy.context.scene.collection.objects if o.name.startswith('bot')]
    for i in range(-2, 3):
        for r, py in enumerate((1095, 1225)):
            h = h_(py); cx = P(540 + i * 330, py, Y + .7).x; block(cx - 1.7, cx + 1.7, Y + .35, Y + 1.2, h - .09, h, g, bev=.02)
            for j in range(5): x = cx - 1.2 + j * .6; put((x, Y + .7, h), .52) if (i + r) % 2 else copy(bo[(i + j + r) % 4], (x, Y + .7, h), s=.62)
    on('bar'); bar = F_ + 3.3; block(-9, 9, 2.2, 3.6, F_, bar - .25, mat('mar', '#7E253E', .25, coat=.8, bump=.05), bev=.05); block(-9.2, 9.2, 1.9, 3.8, bar - .25, bar, M['ivory'], bev=.06); [tube([V((x - .8, 2.12, -6.9)), V((x - .8, 2.12, bar - .9)), V((x, 2.12, bar - .45)), V((x + .8, 2.12, bar - .9)), V((x + .8, 2.12, -6.9))], .04, g) for x in [i * 1.9 for i in range(-4, 5)]]
    B3.tower((0, 2.9, bar), 3, .62); [put((x, 2.6, bar), .62) for x in (-3.2, -2.5, 2.5, 3.2)]; f, lf = B3.cfl(), green(); [bunch((e * 4.2, 1.6, bar + .3), .85, f, lf, 100, .52) for e in (-1, 1)]; on('sto'); vs = mat('vel3', '#9A344D', .6, sheen=1)
    for e in (-1, 1): lathe('sto', [(.62, 0), (.62, .08), (.08, .16), (.08, 2.1), (.3, 2.2), (.62, 2.25), (.7, 2.4), (.66, 2.6), (0, 2.68)], vs, 48, loc=(e * 1.75, -.4, F_)); tube([V((e * 1.75 + cos(a / 40 * 2 * pi) * .63, -.4 + sin(a / 40 * 2 * pi) * .63, -4.95)) for a in range(40)], .05, g, True)
    on('x'); B3.evening(1300); dress(.24); q = shots_(m, 'c'); q('sky', 'sky far', 36, .75, solid=True); q('floor', 'floor', 0, .75, floor=F_, near=12, dry=1); q('bar', 'bar', 28.8, .95); q('sto', 'sto', 26, .95); pack_(m, 'c')


def close():
    """the two rings, linked, round the last words"""
    m = begin(); look(**CP); on('bg'); drape(-420, 1500, -900, 2700, 1.4, SILK(), 9, .5); f, lf, mo = B3.cfl(), green(), mogra(); [cloud(L, f, lf, mo, lambda t: 88, 1.5, .5) for L in ([(-190, 1480), (-60, 1700), (80, 1860), (300, 2010), (620, 2130), (760, 2330), (780, 2560)], [(1270, 420), (1180, 250), (1080, 60), (860, -100), (600, -210), (420, -370), (380, -680)])]
    on('disc'); B3.band(P(540, 800, -.4), 3.75, .32, (0, 0, 0), .84); B3.band(P(596, 1268, -.4), 1.5, .24, (pi - .1, 0, .75), .56); on('x'); soft(3300, '#FFF3E8', 800); dress(.2, .55, 3, '#FFF0EA'); q = shots_(m, 'd'); q('bg', 'bg', 27.8, .7, solid=True); q('disc', 'disc', 26, 1.05); pack_(m, 'd')


def door():
    """the silk (the site lets the dye run through it), the brooch that pins it, strings of stones, the velvet behind the rings, and one ring to go through"""
    m = begin(); look(**CP); on('silk'); drape(-420, 1500, -900, 2700, .9, SILK(), 9, .55); on('seal'); S = B3.brooch(P(540, 960, -1.2), 1.02); on('swag'); B3.chain((-180, 215), (1260, 215), 215, -.9, S); B3.chain((-180, 95), (1260, 95), 155, -.9, S); on('x'); soft(3300, '#FFF3E8', 800); dress(.2, .55, 3, '#FFF0EA')
    shoot(OUT, m, 'door', 'silk', 26.4, .75, solid=True); shoot(OUT, m, 'seal', 'seal', 26.4, 1.1); shoot(OUT, m, 'swag', 'swag', 26.4, .9)
    begin(); look(**CP); on('velvet'); drape(-420, 640, -900, 2700, 0, VEL('vel2'), 7, .5); on('x'); soft(3600, '#FFF1E6', 900); dress(.25, .6); shoot(OUT, m, 'velvet', 'velvet', 26.4, .7)
    f = f'{OUT}/velvet.png'; im = Image.open(f); r = m['layers']['velvet']['r']; k = im.height / r[3]; im.crop((0, 0, im.width, round((1625 - r[1]) * k))).save(f); r[3] = 1625 - r[1] # its hem stands on the floor of the hall
    begin(); look(**CP); on('silk'); drape(-420, 1500, -900, 2700, 1.4, SILK(), 9, .5); on('hoop'); B3.band(P(540, 960, 0), 4.0, .34, (0, 0, 0), .86); on('x'); soft(3300, '#FFF3E8', 800); dress(.2, .55, 3, '#FFF0EA'); shoot(OUT, m, 'hoop', 'hoop', 26.4, .9); x, y, w, h = m['layers']['hoop']['r']; m['mala'] = [round(v, 4) for v in (w / h, (540 - x) / w, 1 - (960 - y) / h, 415 / w, 415 / h)]
    rg = np.random.default_rng(6); W, H = 400, 872; n = sum(np.asarray(Image.fromarray(rg.random((max(2, int(H / c)), max(2, int(W / c))), np.float32)).resize((W, H), Image.BICUBIC)) * a for c, a in ((95, 1), (48, .62), (24, .4), (12, .25), (6, .15), (3, .09))); n = (n - n.min()) / (n.max() - n.min()); Image.fromarray((n * 255).astype('uint8')).convert('RGB').save(f'{OUT}/dye.png'); m['layers']['dye'] = dict(r=list(FULL), d=26.4) # how unevenly the dye runs
    pack_(m, 'door')
def air():
    def st(i, n=8): # one set stone, seen from the front, in its own gold rim
        def g(x, z): C = V((x, 0, z)); copy(B3.gem(f'ag{i}', (B3.RUBY, B3.ROSE, B3.PEARL)[i], n), C, s=.82); tube(ringpts(C, .84, 40, .02), .06, gold(), True)
        return g
    look(**CP); R = lambda i, s: up(lambda: B3.cfl()[i], s); cells([pet('#A3344F'), pet('#F7CFC8', 1.6, .5), pet('#FFF3EA', 1.7, .44), pet('#EDBE8E', 1.4, .42), R(2, 1.75), st(1), st(2), R(0, 1.75), st(0, 10), pet('#7E9270', 1.8, .4, .4, .15, 0), R(1, 1.75), st(2)])


if __name__ == '__main__': go(a=title, b=six, c=venue, d=close, door=door, petals=air)
