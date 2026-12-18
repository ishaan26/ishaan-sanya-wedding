# python wedding_card.py <out> [samples] : the Wedding's picture on the home page, made for the part of the card that is seen. The carved palace, the mandap at the end of a petal aisle,
# a chandelier and an arch wrapped in roses on both sides
import sys; sys.argv = [sys.argv[0], sys.argv[1], 'x', *sys.argv[2:]]
from wedding_ivory import *
from ivory import finish, CARDS

def card():
    m = begin(); s = stone(); lit_win(); f, lf, mo = wfl(), green(), mogra(); court(s, f, lf, mo, 34, .80, 9, (11, 15, 19, 25), (-9, 30, 2.1))
    on('mandap'); n0 = set(bpy.context.scene.collection.objects); mandap([f[0], f[1], f[2]], mo, F_, 1.2); light(V((0, -.6, -3.2)), 420, '#FFD9A0', .5); [bunch((e * 3.9, -1.2, -6.9), 1, f, lf, 120, .6) for e in (-1, 1)]; bpy.context.view_layer.update(); M_ = Matrix.Translation(V((0, 6.5, F_))) @ Matrix.Scale(.86, 4) @ Matrix.Translation(V((0, -.6, -F_)))
    for o in [o for o in bpy.context.scene.collection.objects if o not in n0]: o.matrix_world = M_ @ o.matrix_world
    on('petals'); pe = [add(mesh('pe', *petal(.3, .15, .5, .3), q), (0, 99, 0)) for q in (M['ptr'], mat('pw', '#F8E4D8', .7))]; [copy(pe[i % 3 == 0], (rnd.gauss(0, 1.5) if i % 4 else rnd.uniform(-4, 4), rnd.uniform(-4, 4.5), F_ + .06), (rnd.uniform(-.3, .3), 0, i), rnd.uniform(.6, 1.1)) for i in range(260)]
    on('row'); [bunch((e * 2.75, y, F_ + .35), .62, f, lf, 60, .5) for e in (-1, 1) for y in (-2.2, .4, 3.0)]
    on('gate'); A = portal('palace', s, 452, 1050); on('roses'); [drape_flowers(A, 74, f, lf, mo, 66, -3, a, b) for a, b in ((0, .5), (.5, 1))]; top = toparch(A); on('toran'); strands([(150, 2.6), (186, 1.5), (930, 2.6), (894, 1.5)], top, mo, f, -2.6)
    on('lamp'); chandelier(540, 610, 2.5, .62, 130); on('x'); blue(); ready(); finish('wedding_card', (0, 400, 1080, 1280), .9, 'sky t1 far floor lot1 lot2 mandap petals row gate roses toran lamp')
card()
