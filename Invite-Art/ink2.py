# python ink2.py <folder with dNNN.npz> <out> : draws the flat data from hold.py as a 2D illustration, ink line and painted wash. Writes iNNN.png (transparent, half size)
import sys, os, glob, numpy as np
from PIL import Image
from scipy import ndimage as N
src, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
hx = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32); lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
n_ = lambda v: (v / np.linalg.norm(v)).astype(np.float32)
INK = hx('#7A4A2C')
st = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))


def wash(shape, seed, r): # uneven pigment, as in a watercolour
    g = np.random.default_rng(seed).normal(size=(shape[0] // 8 + 2, shape[1] // 8 + 2)); g = sum(N.gaussian_filter(g, r / q) / N.gaussian_filter(g, r / q).std() * q ** -.5 for q in (1, 3)); return N.zoom(g, 8, order=1)[:shape[0], :shape[1]] / 2


def draw(f, name):
    d = {k: v.astype(np.float32) for k, v in np.load(f).items()}; al = d['al'] > .5; H, W = al.shape; u = H / 1400; col = d['col']
    c = np.where(col <= .0031308, col * 12.92, 1.055 * np.maximum(col, 1e-6) ** (1 / 2.4) - .055).astype(np.float32) # colours are painted on in hold.py
    c0 = c.copy()
    # light: three flat tones with a soft painted edge
    L = d['lit'].mean(-1); L = np.where(al, L, 1); L = N.gaussian_filter(L, 3 * u); hi = np.percentile(L[al], 93); L = L / hi; sh = .55 * (1 - st(.52, .62, L)) + .45 * (1 - st(.28, .4, L))
    g = wash((H, W), 4, 16); tone = np.array([.80, .60, .56], np.float32); skn = ((c0[..., 0] > .80) & (c0[..., 0] > c0[..., 2] * 1.16) & (c0[..., 0] < c0[..., 2] * 1.95) & (c0[..., 1] < .88) & (c0[..., 1] > .55)).astype(np.float32); skn = N.gaussian_filter(skn, 2 * u)[..., None]; t_ = tone * (1 - skn) + np.array([.90, .74, .68], np.float32) * skn; c = c * (1 - sh[..., None] * (1 - t_) * .85) # skin stays clear and warm in the shade; c = c * (1 + .022 * g[..., None])
    # line: where the part, the distance or the surface changes
    z = np.where(al, d['dep'] * 60, 99); n = np.where(al[..., None], d['nor'] * 2 - 1, 0); p = np.where(al, d['part'], -1); e = np.zeros((H, W), np.float32); fine = np.zeros((H, W), np.float32)
    for a in (0, 1):
        s = lambda x: np.roll(x, -1, a); dz = np.abs(s(z) - z); e = np.maximum(e, np.maximum(dz > .16, (s(al) != al))); bend = 1 - (s(n) * n).sum(-1); skin_ = (np.abs(s(c0) - c0).max(-1) < .03) & (c0[..., 0] > c0[..., 2] * 1.25) & (c0[..., 2] > .42) & (c0[..., 1] < .86); bend = np.where(skin_ & (s(p) != p), 0, bend); fine = np.maximum(fine, np.where(al & s(al), np.maximum(st(.02, .10, bend), ((s(p) != p) & ~skin_) * .9), 0))
    e[-2:] = 0; e[:, -2:] = 0; fine[:, -2:] = 0; fine[-2:] = 0; e = e * (N.uniform_filter(e, 5) > 0); w1 = 2.1 * u; w2 = 1.0 * u
    press = .72 + .28 * np.clip(wash((H, W), 9, 10), -1, 1) # the pen leans and lifts
    line = np.clip(N.gaussian_filter(e, w1) * w1 * 3.1 * press, 0, 1); line = st(.22, .62, line); thin = st(.2, .7, np.clip(N.gaussian_filter(fine, w2) * w2 * 2.4, 0, 1)) * (.75 - .3 * skn[..., 0] * (1 - N.maximum_filter(np.maximum((np.roll(p, -1, 0) != p), (np.roll(p, -1, 1) != p)).astype(np.float32), 7))) # folds of the skin are drawn lighter than cloth
    lb, nl = N.label(thin > .12, np.ones((3, 3))); sz = np.bincount(lb.ravel(), minlength=nl + 1) < 420 * u * u; sz[0] = False; thin = np.where(sz[lb], 0, thin) # no stray specks
    edge = np.clip(N.gaussian_filter(e, 9 * u) * 9 * u * 1.1, 0, 1) * .16; c = c * (1 - edge[..., None] * (1 - tone)) # pigment gathers at the edge of a wash
    nz = n @ n_(np.array([-.42, -.42, .80])); near = lambda h, q: (np.abs(c0 - hx(h)).max(-1) < q).astype(np.float32); gl = (near('#C9606A', .1) + near('#AE3346', .1) + near('#D0A050', .09) + near('#FFF6E6', .03) * .0) * st(.972, .993, nz) * .6
    c = c + (1 - c) * N.gaussian_filter(np.clip(gl, 0, 1), 1.1 * u)[..., None]
    k = np.maximum(line, thin)[..., None]; dark = np.where((c.mean(-1) < .62)[..., None], INK * .62, INK); bg = N.grey_dilation(np.zeros(1), 1) if 0 else None
    inside = al.astype(np.float32); idx = N.distance_transform_edt(~al, return_indices=True, return_distances=False); c = c[idx[0], idx[1]]; o = c * (1 - k) + dark[idx[0], idx[1]] * k; a = np.maximum(inside, line)
    im = np.dstack([o * a[..., None], a]); h2, w2_ = H // 2, W // 2; im = im[:h2 * 2, :w2_ * 2].reshape(h2, 2, w2_, 2, 4).mean((1, 3)); im[..., :3] /= np.maximum(im[..., 3:], 1e-4); Image.fromarray((np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)).save(f'{out}/{name}.png')


for f in sorted(glob.glob(src + '/d*.npz')): draw(f, 'i' + os.path.basename(f)[1:4])
