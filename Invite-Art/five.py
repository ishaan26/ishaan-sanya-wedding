# Parts shared by the five ivory-look invites (vyah, bhajan, haldi, saant, music)_ivory.py. Scenes come from the approved boards; here they are cut into depth layers.
# python <fn>_ivory.py <out> <a,b,c,d,door,petals or all> [samples]. Words are added by ../Invite-Series/tools/words.mjs
from wedding_ivory import *
import boards_kit as K, boards as B1, boards2 as B2
from three import three


def look(**m):
    """this function's own colours, then the shared stone, gold and leaf"""
    for n, a in m.items(): mat(n, *a)
    return stone()
def floors(mm, z=F_, cut=9.1): # the near floor is a real sheet in the invite; the rest belongs to the far picture
    for tag, y0, y1 in (('floor', -25, cut), ('far', cut, 94)): on(tag); plane(z, mm, y0, y1, 130).visible_shadow = False
def scene(m, s, far='t1 far', hole=0, t1=True, sky_k=.55):
    q = shots_(m, s); c = dict(cut=1) if hole else {}; q('sky', 'sky', 36, sky_k, solid=True, **({'hole': 1} if hole else {}))
    if t1: q('t1', far, 35.4, .8, **c); trim(m, f'{s}_t1')
    return q, c
def flat(world='#EAF0F4', w=.5, e=.05, p=3300, col='#FFF3E2', fill=800): on('x'); soft(p, col, fill); ready(world, w, e)
def rows(ch, cx, cy, h, step, size, cells): return [[round(x, 1), round(y, 1), size, cells[i % len(cells)], round(rnd.uniform(-.5, .5), 2)] for i, (x, y) in enumerate(numeral(ch, cx, cy, h, step))]
def corners(f, lf, mo, a, b, w=100, y=-.2): on('corner'); [cloud(L, f, lf, mo, lambda t, w=w: w, 1.5, y) for L in (a, b)]
LOW = [(-190, 1380), (-60, 1640), (60, 1830), (300, 2010), (620, 2130), (760, 2330), (780, 2560)]; HIGH = [(1270, 560), (1180, 330), (1080, 120), (860, -60), (600, -170), (420, -330), (380, -640)] # flowers in two corners, carried on past the edges for taller phones
def pack_(m, s, mid=(540, 960)): m['mid'] = list(mid); end(m, s)
def wall_shot(m, hole=0, corner=True):
    q = shots_(m, 'b'); C = [o for o in bpy.context.scene.collection.objects if o.get('L') == 'corner']
    q('wall0', 'wall', 27.6, .7, solid=True, **({'hole': 1} if hole else {})); C and q('corner', 'corner', 25.8, .8); return q


def home(m, wall, dcol, f, kind='haveli', W=190, sp=1240):
    """the front door at home, low on the screen so the address has the plain wall above it"""
    lf, mo = green(), mogra(); on('wall'); A = lambda d: arch(kind, 540 - W - d, 540 + W + d, sp, 2500); top = sp - W - 140; filled([(-2400, -2400), (3480, -2400), (3480, 2800), (-2400, 2800)], [A(0)], .6, .3, .04, wall)
    filled([(540 - W - 105, top), (540 + W + 105, top), (540 + W + 105, 2500), (540 - W - 105, 2500)], [A(12)], .1, .2, .05, m); tube([P(a, b, -.14) for a, b in A(32)], .04, gold()); tube([P(a, top, -.05) for a in (540 - W - 130, 540 + W + 130)], .14, m); fw = flowerlet(m, 8, .42); [copy(fw, P(540 + s * (W + 30), top + 78, -.14), s=1.3) for s in (-1, 1)]
    [block(-a, a, -1.2 - i * .7, .2, -7.4 + (2 - i) * .22 - .3, -7.2 + (2 - i) * .22, m, bev=.03) for i, a in enumerate((2.9, 3.4, 3.9))]; o = A(52)[1:-1]; cloud(o[:int(len(o) * .72)], f, lf, mo, lambda t: 12 + 44 * sin(pi * t), 1.6, -.5)
    on('leaf'); K.door(540, W + 4, sp, 1, mat('wood', dcol, .5, coat=.3, bump=.25, bscale=5), kind); on('wall'); return lf, mo
def home_floor(col, y1=.5): on('floor'); plane(F_, mat('tile', col, .55, bump=.1, bscale=3), -25, y1, 130).visible_shadow = False
def seal_shot(m, k=.95): shoot(OUT, m, 'seal', 'seal', 26.4, k)
def go(**parts):
    for n, f in parts.items():
        if PART == 'all' or n in PART.split(','): layers.R0 = FULL; f(); print('done', n, flush=True)
