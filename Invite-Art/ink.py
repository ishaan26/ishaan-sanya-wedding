# python ink.py <folder with dNNN.npz> <out> : draws the flat data from hands2d.py as a 2D illustration, ink line and painted wash. Writes iNNN.png (transparent, half size)
import sys, os, glob, numpy as np
from PIL import Image
from scipy import ndimage as N
src, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
hx = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32); lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
PAL = [('#A87455', '#D8A27C'), ('#DCAE8E', '#F6D6BF'), ('#F4E3C0', '#FFF8EA'), ('#FFF4E0', '#FFFDF6'), ('#FFF0D8', '#FFF6E4'), ('#B30F26', '#B23A4C'), ('#8E0F26', '#CF8F8A'), ('#E0163A', '#8E2436'), ('#D9A183', '#EFC3A4'), ('#A80F28', '#B23A4C')]
A, B = np.array([lin(hx(a)) for a, _ in PAL]), np.array([hx(b) for _, b in PAL]); INK, HENNA, GOLD = hx('#7A4A2C'), hx('#A4492B'), hx('#CFA257')
st = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))


def wash(shape, seed, r): # uneven pigment, as in a watercolour
    g = np.random.default_rng(seed).normal(size=(shape[0] // 8 + 2, shape[1] // 8 + 2)); g = sum(N.gaussian_filter(g, r / q) / N.gaussian_filter(g, r / q).std() * q ** -.5 for q in (1, 3)); return N.zoom(g, 8, order=1)[:shape[0], :shape[1]] / 2


def draw(f, name):
    d = {k: v.astype(np.float32) for k, v in np.load(f).items()}; al = d['al'] > .5; H, W = al.shape; u = H / 1400; col = d['col']
    q = ((col[:, :, None] - A) ** 2).sum(-1); i = q.argmin(-1); c = B[i].copy(); far = q.min(-1)
    her = lin(hx('#DCAE8E')); ink = lin(hx('#6E2412')); ax = ink - her; t = ((col - her) @ ax) / (ax @ ax); off = np.abs(col - her - t[..., None] * ax).max(-1); m = (off < .02) & (t > -.05); c[m] = B[1]; t = np.where(m, np.clip(t, 0, 1), 0)
    gold = (col[..., 0] > col[..., 2] * 3.2) & (col[..., 1] > col[..., 0] * .42) & ~m & (far > .0015); c[gold] = GOLD
    # light: three flat tones with a soft painted edge
    L = d['lit'].mean(-1); L = np.where(al, L, 1); L = N.gaussian_filter(L, 3 * u); hi = np.percentile(L[al], 93); L = L / hi; sh = .55 * (1 - st(.52, .62, L)) + .45 * (1 - st(.28, .4, L))
    g = wash((H, W), 4, 16); tone = np.array([.80, .60, .56], np.float32); c = c * (1 - sh[..., None] * (1 - tone) * .85); c = c * (1 + .022 * g[..., None])
    c = c * (1 - t[..., None] * .92) + HENNA * t[..., None] * .92
    # line: where the part, the distance or the surface changes
    z = np.where(al, d['dep'] * 60, 99); n = np.where(al[..., None], d['nor'] * 2 - 1, 0); p = np.where(al, d['part'], -1); e = np.zeros((H, W), np.float32); fine = np.zeros((H, W), np.float32)
    for a in (0, 1):
        s = lambda x: np.roll(x, -1, a); dz = np.abs(s(z) - z); e = np.maximum(e, np.maximum(dz > .16, (s(al) != al))); bend = 1 - (s(n) * n).sum(-1); skin_ = (i < 2) & (s(i) == i); bend = np.where(skin_ & (s(p) != p), 0, bend); fine = np.maximum(fine, np.where(al & s(al), np.maximum(st(.02, .10, bend), ((s(p) != p) & ~skin_) * .9), 0))
    e[-2:] = 0; e[:, -2:] = 0; fine[:, -2:] = 0; fine[-2:] = 0; e = e * (N.uniform_filter(e, 5) > 0); w1 = 2.1 * u; w2 = 1.0 * u
    press = .72 + .28 * np.clip(wash((H, W), 9, 10), -1, 1) # the pen leans and lifts
    line = np.clip(N.gaussian_filter(e, w1) * w1 * 3.1 * press, 0, 1); line = st(.22, .62, line); thin = st(.2, .7, np.clip(N.gaussian_filter(fine, w2) * w2 * 2.4, 0, 1)) * .75
    edge = np.clip(N.gaussian_filter(e, 9 * u) * 9 * u * 1.1, 0, 1) * .16; c = c * (1 - edge[..., None] * (1 - tone)) # pigment gathers at the edge of a wash
    k = np.maximum(line, thin)[..., None]; dark = np.where((c.mean(-1) < .62)[..., None], INK * .62, INK); bg = N.grey_dilation(np.zeros(1), 1) if 0 else None
    inside = al.astype(np.float32); idx = N.distance_transform_edt(~al, return_indices=True, return_distances=False); c = c[idx[0], idx[1]]; o = c * (1 - k) + dark[idx[0], idx[1]] * k; a = np.maximum(inside, line)
    im = np.dstack([o * a[..., None], a]); h2, w2_ = H // 2, W // 2; im = im[:h2 * 2, :w2_ * 2].reshape(h2, 2, w2_, 2, 4).mean((1, 3)); im[..., :3] /= np.maximum(im[..., 3:], 1e-4); Image.fromarray((np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)).save(f'{out}/{name}.png')


for f in sorted(glob.glob(src + '/d*.npz')): draw(f, 'i' + os.path.basename(f)[1:4])
