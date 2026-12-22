# Invite-OnePage: the one-page invitation

One scrolling page for two functions only: **Cocktail & Ring Ceremony** (Sat 6 Feb 2027) and the **Wedding** (Tue 9 Feb 2027).
Svelte 5 + Vite. Not published: it is a preview until the family says it goes live. The old seven-invite site lives on only as the finished pages in `../Invite-Site/deploy`.

## What the guest sees
1. The couple’s monogram inside a ring of roses, with their names and dates below. Scrolling through the ring reveals the courtyard and links to both celebrations.
2. Velvet curtains part on two linked rings in a palace at night. The rings turn on the table, still linked, while the palace falls out of focus, and stop with the 6 inside his ring and the time, place and buttons beside it. It is one section and one take.
3. Palace doors open on the mandap, with a varmala on each chair. They lift off the chairs, grow and link around the 9 while the courtyard falls out of focus, with the time, place, buttons and countdown beside them. This is one section and one take too.
4. The monogram and a closing message from Anu & Rajesh Goel.

The whole cocktail section is `src/lib/CocktailScene.svelte`. Its first styles are the last picture; `--from` and `--to` say when each thing moves, from 0 (curtains closed) to 100 (everything in place). The rings are both 2 carat solitaires, modelled in `tools/rings.blend`. See [the art notes](tools/cocktail-art.md) for the Blender scripts, render settings and background prompts.

The whole wedding section is `src/lib/WeddingScene.svelte`, built the same way: last picture first, then `--from` and `--to`. Its courtyard is cut into layers from the original 3D art. `src/lib/scenes.js` says where each layer sits, how far away it is and how far the camera walks. After changing that file, run `uv run --with pillow tools/haze.py` to remake the soft courtyard, `haze.webp`.
Browsers that cannot tie motion to the scroll play each scene once instead. With reduced motion on, everything is simply there, still.

## Look at it
    npm install
    npm run dev          # opens on this Mac
    npm run build        # makes dist/ (a plain folder of files)
    npm run preview      # shows dist/

## Change something
- **Date, time, place, map link:** `src/lib/event-data.js`, then `npm run build`.
  Everything in that file reaches every guest's phone, so it holds these two functions only. All seven, with the home address, are in `../docs/all-seven-events.mjs`.
  The Cocktail is 8 PM onwards. The Cocktail and Wedding map buttons use the Google Maps links in `MAP_LINKS` in `src/lib/events.js`; an empty entry falls back to a map search.
- **Words on the page:** `src/lib/` (`Hero.svelte`, `CocktailScene.svelte`, `WeddingScene.svelte`, `Venue.svelte`, `Closing.svelte`). The two titles are in `src/lib/events.js`.
- **Colours and fonts:** `src/app.css` (the `:root` list at the top).
- **Monogram:** `public/art/IS_logo.svg` uses the garden colours by default. The SVG fragments `#pavilion`, `#doors`, `#closing` and `#icon` set the colours for each background. The browser and home screen icons are raster exports of the icon variant.
- **Drapes:** `src/lib/VelvetFilters.svelte` colours the original fabric textures, including the pavilion reflection and the cocktail curtains.
- **Calendar files** (`cocktail.ics`, `wedding.ics`) are made by `tools/ics.mjs` on every build, from event-data.js. Don't edit them by hand.
- **Link preview picture** (what WhatsApp shows): `tools/og.html`, then `./tools/og.sh` (needs Google Chrome).

## Music
The song (`public/art/song.mp3`, Apna Bana Le from 0:06) starts on the guest's first tap anywhere, fades in over 0.8 s and loops. The small button bottom right pauses it. It pauses when the page goes to the background.

## Putting it on the web (when approved)
The build works from any folder because paths are relative. For the link preview to show in chat apps it needs the full address:

    SITE_URL=https://ishaan-sanya-wedding.in/invite/ npm run build

then copy `dist/` to wherever it should live. Ask before publishing: a push to `main` goes live in under a minute.
The ring of roses and song come from the old site's `front` folder. The curtain cloth and wedding scene layers come from its `cocktail` and `wedding` folders, `m` for phones and `a` for bigger screens. The two `floor.webp` pictures were retouched by `tools/floors.py` to fill holes other layers used to hide. `tools/art.py` cut the two cocktail garlands and made the wedding wall.
