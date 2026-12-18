# Invite series and home page
Live at ishaan-sanya-wedding.in: home page at `/`, invites at `/vyah`, `/bhajan`, `/haldi`, `/saant`, `/music`, `/wedding`. Haldi has its own project, `../Invite-Site`.

**Change a date, time or place:** `src/events.js` feeds the home cards, countdowns, map and calendar links. The words inside the pictures live in `../Invite-Art/<function>_site.py` and need a new render.

1. Pictures: `../Invite-Art/<vyah|bhajan|saant|music|wedding>_site.py <work/function> [a,b,c,d,door,petals|all] [samples]`, run with Blender's Python module (bpy 5.2). Final quality is 160 samples. Haldi's home card: `haldi_card.py work/haldi a 160`.
   Openings, endings and the home garlands: `../Invite-Art/openings.py <work/function> <function>_door,<function>_d 160` (run after the line above; list at the top of that file).
2. Invites: `npm install`, `python tools/pack.py <function>`, `python tools/page.py`, `npm run build`. Share pictures: `python tools/thumbs.py`.
3. Home page (ivory, since 16 December 2026): text and layout in `tools/front.html` and `tools/front.css`, behaviour in `src/front.js`, hands player in `src/meet.js`, pictures in `site/front`. Build: `node tools/front.mjs`. Share picture: `node tools/homethumb.mjs`. Full check: `node tools/frontcheck.mjs <out> [url]`.
   The old home page is kept in `work/v07_before_ivory`; `tools/home.mjs`, `homecheck`, `ring`, `tune`, `notap` and `homeward` belong to it.
4. How each invite opens and moves is set by `cover`, `moves` and `end` in `src/functions.js`; the effects are in `src/covers.js`. `node tools/seams.mjs <out>` proves no move starts or ends with a jump.
5. Checks: `node tools/walk.mjs <out> 390 844 /<function>/`, `node tools/check.mjs <out> <function>`, `node tools/homecheck.mjs <out>` (plays seven different days).
6. Go live: `python tools/deploy.py`, then `vercel deploy --prod` inside `../Invite-Site/deploy`. Do not use Invite-Site's own deploy.py alone: it points `/` back to Haldi.

**Songs:** start times and the 0.5 s fade are in `tools/songs.py`; it cuts all six from the files in the main folder, Haldi's included. Then pack, page, deploy.
**Hands (home page):** `../Invite-Art/README.md` says how they are drawn, then `python tools/fronthands.py <folder with i000 to i323>`. The older rendered hands: `../Invite-Art/hands.py` and `tools/hands.py`. `tools/hero.py` packs the lantern, lamp, garland, palace and card covers.
**The laddoo 3:** `python ../Invite-Art/three.py work/vyah/b.json`, then pack. **Icon:** `node tools/icon.mjs`.
**More checks:** `tools/spin.mjs <out>` (home opening as pictures, and how steadily the wreath turns), `tools/glide.mjs` (one transition as a sheet), `tools/openings.mjs` (every card opening), `tools/extra.mjs` (video refused, tap, Home button), `tools/load.mjs` (how heavy each page is), `tools/slow.mjs` (the live site on slow lines).

**Home song file:** `python tools/songs.py home`.

**Home extras:** `node tools/smooth.mjs [url]` measures how evenly the cards move. `tools/front.mjs` also writes `site/front/dates.ics`. Wedding sample: words `node tools/words.mjs wedding2`, checks `node tools/endcheck.mjs <out> wedding2 [w] [h]`.

**Ivory invites (live since 16 December 2026):** ids end in 2 (`vyah2`, `bhajan2`, `haldi2`, `saant2`, `music2`, `wedding2`, `cocktail2`) and are published without the 2; `NEW` in `tools/deploy.py` lists them. Build one: `node tools/words.mjs <id>`, `python tools/pack.py <id>`, `python tools/page.py <id>`, `node tools/build.mjs`, `python tools/thumbs.py <id>`. Check: `node tools/endcheck.mjs <out> <id> [w] [h]`. Publish: `python tools/deploy.py`, then `vercel deploy --prod` in `../Invite-Site/deploy`.

**Link previews:** `python tools/thumbs.py <id or home>` draws the 1200x630 picture (the words stay in the middle 600 px, so a square crop still reads). `tools/deploy.py` writes the tags and adds `?v=` to the picture address, so apps fetch a new one when it changes. **Wedding card on the home page:** `../Invite-Art/wedding_card.py <out> 64`. `node tools/cards.mjs <out>` takes pictures of the next card and the Wedding card at five sizes.

**Music check:** `node tools/musiccheck.mjs [url]` tries the home page and one invite with sound allowed and with sound blocked. **Wreath on computers:** `site/front/ringpc.webp` is `ring.webp` made 700 px wide and slightly softened, so its edges do not flicker when shrunk; make it again if the wreath changes.

Floral border on wide screens: `node tools/border.mjs`, then `python tools/page.py` and `node tools/build.mjs`. Look at it with `node tools/pc.mjs <out> <w> <h> <invite2 ...>`.
