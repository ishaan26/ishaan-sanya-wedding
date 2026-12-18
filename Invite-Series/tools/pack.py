# python tools/pack.py <function> : layers from work/<function> become webp files plus one list the page carries
import sys, os, re, json, shutil
import numpy as np
from PIL import Image
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); f = sys.argv[1]; w = sys.argv[2] if len(sys.argv) > 2 else f'{here}/work/{f}'; o = f'{here}/site/{f}/a'; os.makedirs(o, exist_ok=True); L, F, n, D = {}, [], 0, {'mid': {}}
for j in ('a', 'b', 'c', 'd', 'door'):
    m = json.load(open(f'{w}/{j}.json')); L.update(m['layers']); F += m['flames']; D['mid'][j] = m.get('mid', [540, 960])
    for k in ('bits', 'bars', 'mala'):
        if k in m: D[k] = m[k]
if f == 'bhajan': # made before these notes were written into the layers themselves
    D['mid'].update(a=[540, 1085], b=[540, 830], c=[540, 760])
    for k, v in L.items(): v.update({'hole': 1} if k in ('a_sky', 'b_wall0', 'b_disc0', 'c_sky') else {'cut': 1} if k[0] in 'ac' and k[2:] in ('t1', 't2', 'lot1', 'lot2', 'floor') else {})
for k, v in L.items():
    if '_' in k and k[0] in 'ac' and re.fullmatch(r'._(fw\d|ball|canopy)', k): v['cut'] = 1 # swept away with the sky, so nothing hangs over the next scene
keep = {f'{k}.webp' for k in [*L, 'petals']}; [os.remove(f'{o}/{x}') for x in os.listdir(o) if x.endswith('.webp') and x not in keep]
# a/ is for large screens. m/ is for phones: nothing finer than a phone can show, which halves what its graphics chip has to hold. Lettering stays as it is
small = f'{here}/site/{f}/m'; shutil.rmtree(small, ignore_errors=True); os.makedirs(small); mem = [0, 0]
for k in [*L, 'petals']:
    p = f'{o}/{k}.webp'; im = Image.open(f'{w}/{k}.png'); im.save(p, quality=86, method=6); n += os.path.getsize(p); r = L.get(k, {}).get('r'); s = min(1, .72 / (im.width / r[2])) if r and len(r) == 4 and im.width > 420 and not re.search('words|date|time|ask|rings$|_gl', k) else 1
    q = im if s > .95 else im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); q.save(f'{small}/{k}.webp', quality=84, method=6); mem[0] += im.width * im.height; mem[1] += q.width * q.height
    if r and im.mode == 'RGBA' and '_' in k: # which parts of the picture are not empty, so the empty parts are never drawn: columns, rows, then runs of cells [row, from, to]
        a = np.array(im)[..., 3]; nx, ny = max(1, round(r[2] / 60)), max(1, round(r[3] / 60)); R = []
        for j in range(ny):
            row = [a[max(0, j * im.height // ny - 2):(j + 1) * im.height // ny + 2, max(0, i * im.width // nx - 2):(i + 1) * im.width // nx + 2].max() > 1 for i in range(nx)] + [False]; i = 0
            while i < nx:
                if row[i]: e = row.index(False, i); R += [j, i, e]; i = e
                i += 1
        if sum(R[2::3]) - sum(R[1::3]) < .92 * nx * ny: L[k]['t'] = [nx, ny, *R]
print('graphics memory, MB: large', round(mem[0] * 5.33e-6), 'phone', round(mem[1] * 5.33e-6))
S = os.path.join(here, '../Invite-Site/site/a')
own = f'{here}/work/songs/{f.rstrip("2")}.mp3'; shutil.copy(own if os.path.exists(own) else f'{S}/song.mp3', f'{o}/song.mp3')
for k in ('cormorant-upright-latin-600-normal.woff2', 'jost-latin-500-normal.woff2'): shutil.copy(f'{S}/{k}', o)
json.dump(dict(layers=L, flames=F, **D), open(f'{here}/src/{f}.json', 'w'), separators=(',', ':')); print(f, len(L), 'layers', n // 1024, 'KB', len(F), 'flames')
