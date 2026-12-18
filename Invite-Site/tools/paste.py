# Haldi paste: finger-drawn ridges, gritty turmeric grain, wet highlights. python tools/paste.py <out dir>
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc, label
rng = np.random.default_rng(11); W, H = 1400, 910; y, x = np.mgrid[0:H, 0:W].astype(float)
def noise(sx, sy): n = gf(rng.normal(size=(H, W)), (sy, sx), mode='wrap'); return n / n.std()
warp = 46 * np.sin(x / 330 + .4) + 12 * noise(150, 90)
v = y + warp
# a few broad finger strokes with a raised lip between them
edge = np.array([-120, 190, 470, 735, 1040]); h = np.zeros((H, W))
for i in range(len(edge) - 1):
    c, r = (edge[i] + edge[i + 1]) / 2, (edge[i + 1] - edge[i]) / 2; t = (v + 10 * noise(160, 400) * .5 - c) / r; h = np.where(np.abs(t) <= 1, np.abs(t) ** 7 * 26, h)
streak = noise(90, 1.3); streak = mc(streak, [np.clip(v, 0, H - 1), x], order=1); streak2 = mc(noise(38, .9), [np.clip(v, 0, H - 1), x], order=1)
grit = noise(1.0, 1.0); lumps = np.maximum(noise(2.6, 2.4) - 1.75, 0); pits = np.maximum(noise(2.0, 1.8) - 2.15, 0)
h = gf(h, 2.2) + streak * .22 + grit * .26 + lumps * 2.2 - pits * 2.6 + noise(60, 34) * 3.4 + noise(17, 11) * .9
rx, ry = np.abs(x - W / 2) / (W / 2), np.abs(y - H / 2) / (H / 2)
d = (1 - (rx ** 5 + ry ** 5) ** .2) * 430 - 62 + 9 * noise(34, 12) + 2.5 * mc(noise(60, 6), [np.clip(v, 0, H - 1), x], order=1) + 2.2 * noise(3, 3)
lab, n = label(d > 0); big = lab == np.bincount(lab.ravel())[1:].argmax() + 1; a = gf(big.astype(float), .9)
lip = np.clip(d / 26, 0, 1); h = h * (.35 + .65 * lip) + 20 * np.sqrt(lip * (2 - lip))
gy, gx = np.gradient(gf(h, .45)); nz = 1 / np.sqrt(1 + (gx * .75) ** 2 + (gy * .75) ** 2); nx, ny = -gx * .75 * nz, -gy * .75 * nz
L = np.array([-.48, -.62, .62]); L /= np.linalg.norm(L); dif = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1)
hv = L + [0, 0, 1]; hv /= np.linalg.norm(hv); sp = np.clip(nx * hv[0] + ny * hv[1] + nz * hv[2], 0, 1); sp = sp ** 60 * .34 * np.clip(noise(26, 12) * .5 + .6, 0, 1)
ao = np.clip(1 + (h - gf(h, 9)) * .035, .62, 1.12); k = (.46 + .82 * dif) * ao
c = np.array([255, 182, 20]) * k[..., None] ** np.array([.9, 1.15, 1.6]); speck = np.clip(noise(1.1, 1.1) - 2.1, 0, 1)[..., None]; c = c * (1 - speck * .45) + sp[..., None] * np.array([255, 236, 170])
Image.fromarray(np.dstack([np.clip(c, 0, 255), a * 255]).astype(np.uint8)).save(sys.argv[1] + '/paste.webp', quality=90, method=6)
