# Musical Night: a mirrored ballroom. Gold on gold, crystal, champagne flowers
from five import *
MP, EV, mfl, champ, vel = B2.MP, B2.EV, B2.mfl, B2.champ, B2.vel
shine = lambda w='#5E4A30', k_=.55, e=.15, p=3: (on('x'), studio(EV, 3, p), setup(SM, w, k_), setattr(bpy.context.scene.view_settings, 'exposure', e))


def room(Y):
    """the ballroom, then each part on its own layer: far wall and floor, pillars in two rows, the near floor"""
    n = len(bpy.context.scene.collection.objects); on('sky'); B2.ballroom(Y); L = list(bpy.context.scene.collection.objects)[n:]
    for o in L:
        if o.name.startswith('cm') or (o.name.startswith('tube') and False): o['L'] = 'lot1' if o.location.y < 5 else 'lot2' if o.location.y < 10 else 'sky'
    for o in L: # the gold rings on the pillars carry their place in their points
        if o.name.startswith('tube') and len(o.data.splines[0].points) == 40: y = sum(p.co[1] for p in o.data.splines[0].points) / 40; o['L'] = 'lot1' if y < 5 else 'lot2' if y < 10 else 'sky'
        if o.name.startswith('ck'): o['L'] = 'floor'
def back(m, s, k1=.7): q = shots_(m, s); q('sky', 'sky floor', 36, k1, solid=True); q('floor', 'floor', 0, .8, floor=F_, near=12, dry=1); q('lot2', 'lot2', 34.4, behind='floor'); q('lot1', 'lot1', 28.4, behind='floor'); return q


def title():
    m = begin(); s = look(**MP); room(24); on('gate'); A = portal('sheesh', s, 430, 620); on('curtain'); c = mat('gsilk', '#CFA050', .42, .25, sheen=.8); drape(-200, 330, -60, 1980, -1.6, c, 6, .28, .6, 1); drape(750, 1280, -60, 1980, -1.6, c, 6, .28, .6, -1); on('bell0'); chandelier(540, 420, 5, 1.2, 600)
    f, lf = mfl(), green(); on('roses'); [bunch((e * 3.3, -1.5, -6.9), 1.15, f, lf, 130, .62) for e in (-1, 1)]; on('x'); B2.night_light(); shine(); q = back(m, 'a'); q('bell0', 'bell0', 31.4, 1, swing=1); q('curtain', 'curtain', 24.9, .8, behind='gate floor'); q('gate', 'gate', 24.4, behind='floor', without='roses'); q('roses', 'roses', 24.0, .95, behind='floor', without='gate'); pack_(m, 'a')


def record():
    """the needle comes down and the song stands up round the record"""
    m = begin(); look(**MP); on('wall'); face(vel(), 1.4); g = gold(); wd = mat('wal', '#E6CFA2', .5, bump=.1, bscale=4); filled([(34, 350), (1046, 350), (1046, 1370), (34, 1370)], [], 1.1, .25, .1, wd); tube([P(a, b, .78) for a, b in ((66, 382), (1014, 382), (1014, 1338), (66, 1338))], .04, g, True)
    C = P(540, 860, .8); disc(C, 4.2, mat('vin', '#14110F', .42)); D = C + V((0, -.13, 0)); gr = mat('gr', '#2E2824', .4); [tube(ringpts(D, 2.15 + i * .093, 140, 0), .016, gr, True) for i in range(22)]; disc(D, 1.95, g, .02, .05); [tube(ringpts(D, r, 100, -.06), .02, M['ivory'], True) for r in (1.8, 1.72)]
    on('arm'); j = P(985, 345, .7); lathe('piv', [(0, 0), (.58, 0), (.6, .1), (.4, .3), (.3, .5), (.3, .8), (0, .86)], g, 64, loc=j, rot=(pi / 2, 0, 0)); L = [P(985, 345, -.2), P(978, 520, -.28), P(940, 690, -.25), P(885, 806, -.1), P(848, 860, .05)]; Q = []
    for i in range(len(L) - 1):
        a, b1, c1, d = L[max(0, i - 1)], L[i], L[i + 1], L[min(len(L) - 1, i + 2)]
        for j_ in range(10): u = j_ / 10; Q.append(.5 * (2 * b1 + (c1 - a) * u + (2 * a - 5 * b1 + 4 * c1 - d) * u * u + (3 * b1 - a - 3 * c1 + d) * u ** 3))
    tube(Q + [L[-1]], .085, g); copy(sphere(.19, g, 20, (1, 1, 1.6)), L[-1], (0, -.7, 0)); f, lf, mo = mfl(), green(), mogra(); corners(f, lf, mo, LOW, [(700, -640), (720, -330), (800, -120), (960, 30), (1110, 180), (1270, 330)], 90); on('x'); soft(3300, '#FFE6C4', 700); shine('#6B5638', .5, .1); A_ = [o for o in bpy.context.scene.collection.objects if o.get('L') == 'arm']
    for o in A_: o.hide_render = True
    q = wall_shot(m)
    for o in A_: o.hide_render = False
    q('arm', 'arm', 25.9, 1); m['bars'] = dict(c=[540, 860], r=432, n=60, d=26.6, cols=['#F6E3B8', '#E3BE86', '#FFF3D8', '#CFA050', '#F0D29A']); pack_(m, 'b', (540, 860))


def venue():
    """the dance floor, flowers down both sides, two chandeliers lit at the far end"""
    m = begin(); look(**MP); room(26); on('sky'); [chandelier(*q) for q in ((140, 985, 15, .85, 300), (940, 985, 15, .85, 300))]; on('bell0'); chandelier(540, 60, 1, .5, 120); f, lf = mfl(), green()
    for e in (-1, 1):
        for tag, y in (('bank', -1), ('lot1', 5), ('lot2', 11)): on(tag); lathe('std', [(.5, 0), (.5, .1), (.12, .3), (.1, 2.6), (.4, 2.9)], gold(), 32, loc=(e * 4.1, y, F_)); bunch((e * 4.1, y, -4.0), 1.0, f, lf, 100, .58)
    on('x'); B2.night_light(); shine(); q = back(m, 'c'); q('bell0', 'bell0', 27.4, 1, swing=1); q('bank', 'bank', 25.4, .95, behind='floor'); pack_(m, 'c')


def mirrorwall(y, tags, clear): # tiles of 120 px, so the opening can turn them one by one
    B2.mirrors(-660, 1740, -660, 2700, y, 120, clear); T = [o for o in bpy.context.scene.collection.objects if o.name.startswith('tl') and abs(o.location.y - y) < .01]
    for i, o in enumerate(T):
        if i % 7 in (2, 5) and len(tags) > 1: o['L'] = tags[1 + (i % 7 == 5)]
def close():
    """a wall of mirrors catching the light, first some, then others, round a medallion"""
    m = begin(); look(**MP); on('wall'); face(M['ivory']); mirrorwall(.9, ('wall',), lambda x, y: math.hypot(x - 540, y - 960) < 440); on('disc'); C = P(540, 960, .5); disc(C, 4.55, gold()); disc(C, 4.3, mat('emv2', '#4F3314', .75, sheen=1), -.1); b = add(sphere(.07, mat('pearl', '#FFF4E0', .18, coat=.6)), (0, 99, 0)); [copy(b, p) for p in ringpts(C, 4.05, 100, -.26)]; tube(ringpts(C, 3.88, 140, -.24), .03, gold(), True)
    lit = mat('litile', '#FFF0CF', .3, emit=1.5); h = 1.2 * .48 * kit.k(.8) * .62; t = add(mesh('lt', [(-h, 0, 0), (0, 0, -h), (h, 0, 0), (0, 0, h)], [(0, 1, 2, 3)], lit, False), (0, 99, 0)); n = 0
    for r in range(57):
        for c in range(21):
            x, y = -660 + c * 120 + (r % 2) * 60, -660 + r * 60
            if math.hypot(x - 540, y - 960) > 520 and rnd.random() < .16: n += 1; on(f'tw{n % 2}'); copy(t, P(x, y, .62))
    on('x'); soft(2600, '#FFE6C4', 700); shine('#6B5638', .5, .1, 4); hide('tw0'); hide('tw1'); hide('disc'); q = shots_(m, 'd'); q('bg', 'wall', 27.4, .8, solid=True); hide('disc', False); q('disc', 'disc', 26.6, .9)
    for i in (0, 1): hide('tw0', i == 1); hide('tw1', i == 0); q(f'tw{i}', f'tw{i}', 27.2, .7)
    pack_(m, 'd')


def door():
    m = begin(); look(**MP); on('door'); face(M['ivory']); mirrorwall(.9, ('door',), None); on('seal'); C = P(540, 960, .2); disc(C, 2.25, gold()); disc(C, 2.02, vel(), -.1); copy(flowerlet(gold(), 12, .5), C + V((0, -.26, 0)), s=2.2); [tube(ringpts(C, r, 100, -.24), w, gold(), True) for r, w in ((2.02, .06), (1.36, .03))]; b = add(sphere(.07, mat('pearl', '#FFF4E0', .18, coat=.6)), (0, 99, 0)); [copy(b, p) for p in ringpts(C, 1.7, 44, -.26)]
    on('x'); soft(2600, '#FFE6C4', 700); shine('#6B5638', .5, .1, 4); hide('seal'); shoot(OUT, m, 'door', 'door', 26.4, .85, solid=True); hide('seal', False); seal_shot(m); pack_(m, 'door')
def air():
    R = lambda i, s: up(lambda: mfl()[i], s); foil = lambda c, s=.55: lambda x, z: copy(relief([[(-.3, .42), (.3, .42), (.3, -.42), (-.3, -.42)]], mat('fo' + c, c, .25, .9, emit=.25), .02, .03), V((x, 0, z)), (-.15, .1, .3), s * 3)
    cells([foil('#E3BE86'), foil('#FFF1D2', .45), pet('#F3E3C6', 1.7, .44), foil('#CFA050', .5), R(4, 2.5), R(0, 1.75), R(1, 1.75), R(2, 1.75), R(3, 1.75), pet('#7E9270', 1.8, .4, .4, .15, 0), gem('#F0D29A'), foil('#F6DFAE', .4)])


if __name__ == '__main__': go(a=title, b=record, c=venue, d=close, door=door, petals=air)
