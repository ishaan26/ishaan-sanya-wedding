# Haldi film
Every frame is computed from time in src/film.js (camera keys near the top, per-scene timing in pose()).
1. npm install
2. python src/props.py "<Haldi_Decor_Transparent_4K>" "<04 GFX/Cutouts>" tex
3. node src/bake.mjs   (walls, floors and text; wording is in the T list)
4. node src/render.mjs 2160 24 out.mp4 all 60   (silent film at 60 fps; use 720 8 for a quick preview)
5. Add music with ffmpeg: -ss 17.05 -t 24.5, volume +2.8 dB, fade out from 22.4 s.
Needs Microsoft Edge, a GPU, Python with Pillow and numpy, and ffmpeg.

v04 (2026-12-16): the wedding opening shows `tex/mandap.png`, rendered with `../Invite-Art/film_mandap.py <out> x 160` and given a 5% empty edge. v03's script is in v03-src.
