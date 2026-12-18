# Ishaan & Sanya: wedding invitations

Everything behind **https://ishaan-sanya-wedding.in**: a home page and seven animated invitations, one per function, February 2027.
Start with this page. It says what is where, how to see it running, how to change something, how to check it and how to publish it.

**Large extras** (original songs, hands frames, storyboards, backups) are in Google Drive: https://drive.google.com/drive/folders/1qwgGNdo2pgWZ59frNpLCXpoSmCSap9Gq

## The functions (all 2027)

| Page | Function | When | Where |
|---|---|---|---|
| `/vyah/` | Vyah Hath | Wed 3 Feb, 11:30 AM onwards | At home, House no. 1155, Sector 7, Panchkula |
| `/bhajan/` | Bhajan Sandhya | Thu 4 Feb, 5:30 to 8:30 PM | The Lalit, IT Park, Chandigarh |
| `/haldi/` | Haldi | Fri 5 Feb, 11:30 AM onwards, followed by lunch | Alba, Sector 5, Panchkula |
| `/cocktail/` | Cocktail & Ring Ceremony | Sat 6 Feb, time not decided yet | The Palace of Jewels, opp. Reliance petrol pump, Ferozpur Road, Ludhiana |
| `/saant/` | Saint | Mon 8 Feb, 10:30 AM onwards | At home |
| `/music/` | Musical Night | Mon 8 Feb, 8 PM onwards | Ziva Hall, Noura Resort & Villas, Dera Bassi |
| `/wedding/` | Wedding | Tue 9 Feb, 8 PM onwards | The Palace Banquet Hall, near Ramgarh Fort, Ramgarh–Derabassi Road |

These facts live in `Invite-Series/src/events.js` (cards, countdowns, map and calendar links). Words drawn inside the pictures need a new render (see "Pictures" below).

## See it running (2 minutes)

The live site is the folder `Invite-Site/deploy`, exactly as it is online (pages, pictures, songs, fonts, calendar file).

```
git clone https://github.com/thesakshamgoel/ishaan-sanya-wedding.git
cd ishaan-sanya-wedding
npx serve Invite-Site/deploy
```

Open the address it prints. Phones: same Wi-Fi, use the computer's network address. Sound starts after the first tap; browsers block it before that.

## What is where

| Folder | What it is |
|---|---|
| `Invite-Site/deploy/` | **The live site.** Made by `Invite-Series/tools/deploy.py`; do not edit by hand, it is rebuilt each time. |
| `Invite-Series/` | The seven invitations and the home page. `src/` page code (three.js, bundled by esbuild), `tools/` build and check scripts, `site/` built pages, `work/<id>2/` the source pictures each invite is packed from. |
| `Invite-Series/README.md` | **Every command**, one paragraph per job. Read it before changing anything. |
| `Invite-Art/` | Python scripts that render the art in Blender (palace scenes, hands, logo, border flowers are in `Invite-Series/tools/border.mjs`). See its README. |
| `Invite-Site/` | The first Haldi invitation's project; also holds `deploy/`. |
| `Invite-Home-Ivory/` | The design prototype of the current home page. |
| `Haldi-Film/` | The 15-second Haldi film made in code. Its `npm install` also brings the browser driver that all check scripts use. |
| `docs/` | `design-rules.md` (every design decision, newest section wins), `STATUS.md` (where things stand), `CHANGES.txt` (what changed and when), `CREDITS.md` (fonts, libraries, music). Snapshots from 18 Dec 2026. |

Invitation ids end in 2 inside the project (`vyah2`, `bhajan2`, `haldi2`, `cocktail2`, `saant2`, `music2`, `wedding2`) and are published without the 2.

## Set up to make changes (Windows)

1. Node 20 or newer, Python 3.11 or newer with `pip install pillow numpy`.
2. `npm install` inside `Invite-Series`, `Invite-Site` and `Haldi-Film`.
3. Checks drive Microsoft Edge at `C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe` (change the path in a script if yours differs).
4. Only for new art: Blender's Python module (bpy 5.2) plus `scipy`, `shapely`, `fonttools`. Not needed for text, timing or layout changes.

## Common jobs

- **Change a date, time or place:** `Invite-Series/src/events.js`, then rebuild (below). If the change appears inside a picture, that picture needs a new render.
- **Rebuild one invitation** (from `Invite-Series`): `node tools/words.mjs <id>`, `python tools/pack.py <id>`, `python tools/page.py <id>`, `node tools/build.mjs`, `python tools/thumbs.py <id>`.
- **Home page:** layout `tools/front.html` and `tools/front.css`, behaviour `src/front.js`; build `node tools/front.mjs`.
- **Check before publishing:** `node tools/endcheck.mjs <out> <id>` (every stop of one invite as pictures, errors counted), `node tools/frontcheck.mjs <out>` (home page), `node tools/pc.mjs <out> 1920 1080 <id>` (computer screen), `node tools/buttons.mjs <out> <id>` (buttons change smoothly). Look at the pictures; a passing count is not enough.
- **Publish:** `python tools/deploy.py` (copies the built site into `Invite-Site/deploy`), then commit and push to `main`. Vercel publishes `Invite-Site/deploy` from `main` by itself in under a minute; check the site afterwards. To push you need write access to this repo (ask Saksham). Do not run `vercel deploy` inside `Invite-Site/deploy`: the project now publishes only from GitHub.

## Rules the family agreed (do not undo without asking)

- No photos and no painted couple anywhere. No lanterns, diyas, kites or festival colours: carved ivory stone, garden roses, a little gold.
- Each function keeps its own colour: Vyah Hath orange and beige, Bhajan purple, Haldi yellow with pink, Cocktail blush and maroon, Saint green and white, Musical Night gold (never green), Wedding light beige.
- No two invites share an opening, a transition or an ending. Movements are smooth and eased: nothing pops, jumps or shakes.
- Back and Next stay small; a Home button on every invite, top left. No "tap here" hint buttons beyond the opening one.
- Readable on phones first; also check a 1920 x 1080 computer screen.
- "With Regards, Anu & Rajesh Goel" closes each invite. Spelling: Vyah Hath, Saint, laddoos.
- Full list with reasons: `docs/design-rules.md` (its last section wins).

## Still open (from docs/STATUS.md)

Cocktail start time (page says "Time to be announced"), Google Maps link for The Palace of Jewels, names on the Cocktail card, whether champagne and bottles are fine for elders, rings on both hands, a test on real phones, song volumes, the final yes.

## Not in this repo

These are in the shared Google Drive folder, with a READ ME that says where each goes: https://drive.google.com/drive/folders/1qwgGNdo2pgWZ59frNpLCXpoSmCSap9Gq (songs, hands frames, storyboards, backups, old festive versions).

- Original song files (cover versions, see `docs/CREDITS.md`): `Invite-Series/tools/songs.py` expects them in the folder that contains this repo. The cut songs the site plays are already in `Invite-Series/site` and `Invite-Site/deploy`.
- Rendered frame sequences, the old festive versions, backups, family photos and films: on Saksham's computer.
- The Vercel login token: never commit one. `.gitignore` keeps `.env*` and `.vercel/` out.

The songs are cover versions by other artists and remain theirs; everything here is for the family's invitations.
