"""The palace out of focus, for when the camera draws in on the rings. Run from Invite-OnePage:

blender -b -P tools/bokeh.py
"""
from pathlib import Path

import bpy
import numpy as np

ART = Path(__file__).resolve().parent.parent / 'public/art/cocktail'
bpy.context.scene.view_settings.view_transform = 'Standard'

for folder, width, radius in (('a', 960, 17), ('m', 540, 13)):
    image = bpy.data.images.load(str(ART / folder / 'palace.webp'))
    image.scale(width, round(width * image.size[1] / image.size[0]))
    w, h = image.size
    pixels = np.empty(w * h * 4, np.float32)
    image.pixels.foreach_get(pixels)
    # A lens blurs light, not colour codes: the lamps have to outshine everything else to open into discs.
    light = pixels.reshape(h, w, 4)[..., :3] ** 2.2
    light *= 1 + 16 * np.clip(light.max(-1, keepdims=True) - .4, 0, 1) ** 2 * np.array((1, .62, .26))  # candle colour
    pad = radius * 2
    light = np.pad(light, ((pad, pad), (pad, pad), (0, 0)), 'edge')
    y, x = np.ogrid[:light.shape[0], :light.shape[1]]
    far = np.hypot(np.minimum(y, light.shape[0] - y), np.minimum(x, light.shape[1] - x))
    disc = np.clip(radius + .5 - far, 0, 1) * (.8 + .2 * far / radius)  # a slightly brighter rim, like a real lens
    disc /= disc.sum()
    lens = np.fft.rfft2(disc)
    soft = np.stack([np.fft.irfft2(np.fft.rfft2(light[..., c]) * lens, disc.shape) for c in range(3)], -1)
    soft = soft[pad:-pad, pad:-pad]
    soft = np.clip(soft, 0, None)
    soft = soft / (1 + .25 * soft.max(-1, keepdims=True))
    out = np.ones((h, w, 4), np.float32)
    out[..., :3] = np.clip(soft, 0, 1) ** (1 / 2.2)
    new = bpy.data.images.new(folder, w, h)
    new.pixels.foreach_set(out.ravel())
    new.file_format = 'WEBP'
    new.save(filepath=str(ART / folder / 'bokeh.webp'), quality=82)
