# Interactive invite
The finished site is the `site` folder: static files, works on any web host.
1. npm install
2. node tools/bake.mjs          palace walls, card cover, curtain (uses the Haldi-Film project and Microsoft Edge)
3. python tools/relief.py "<04 GFX/Cutouts>" "<Cormorant Upright 600 woff2>" I site/a      envelope and seal; "I" is the seal text
4. python tools/paste.py site/a       haldi paste
5. python tools/pack.py ../Haldi-Film/tex       webp files
6. npm run build
Check: node tools/interact.mjs <folder> and node tools/shot.mjs <folder> 390 760 2 a:0:- b:.3:9
Next function: copy this folder, change src/functions.js, the words in site/index.html, the seal letters and the wall colours in bake.mjs.

## Since v03
- The page does not scroll. `src/nav.js` holds the section stops and the glide; `src/reveal.js` cuts the words with the doors, curtain and iris; `src/play.js` holds the things to touch and their sounds (made in code, no files).
- Tests: `tools/toys.mjs` (touch and smoothness), `tools/nav.mjs` (Back and Next only), `tools/keys.mjs` (wheel and keyboard), each with an output folder.

## Going live on ishaan-sanya-wedding.in
1. `npm run build`, then `python tools/deploy.py` (fills `deploy/`, with `/haldi` inside it).
2. In `deploy/`: `vercel deploy --prod`. Vercel project: `ishaan-sanya-wedding`. DNS is managed at Hostinger.
- `tools/loader.mjs` checks the loader and that the camera holds still while the haldi is rubbed.

Note (2026-12-15): the domain now also holds the home page and five more invites. To go live, use `../Invite-Series/tools/deploy.py` (it runs the one here first), not this folder's alone.
