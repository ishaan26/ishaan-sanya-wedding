# Invite-OnePage: the one-page invitation

One scrolling page for two functions only: **Cocktail & Ring Ceremony** (Sat 6 Feb 2027) and the **Wedding** (Tue 9 Feb 2027).
Svelte 5 + Vite. Not published: it is a preview until the family says it goes live. The old seven-invite site is only in the git history (see the root README).

## What the guest sees
1. The couple’s monogram inside a ring of roses, with their names and dates below. Scrolling through the ring reveals the courtyard and links to both celebrations.
2. Velvet curtains part on two linked rings in a palace at night. The rings turn on the table, still linked, while the palace falls out of focus, and stop with the 6 inside his ring and the time, place and buttons beside it. It is one section and one take.
3. Gilded doors open onto a painted lakeside palace. A rose and jasmine garland frames the 9. Scroll on or choose “Venue & time” to reveal the address, directions, calendar and countdown.
4. The monogram and a closing message from Anu & Rajesh Goel.

The whole cocktail section is `src/lib/CocktailScene.svelte`. Its first styles are the last picture; `--from` and `--to` say when each thing moves, from 0 (curtains closed) to 100 (everything in place). The rings are both 2 carat solitaires, modelled in `tools/rings.blend`. See [the art notes](tools/cocktail-art.md) for the Blender scripts, render settings and background prompts.

The wedding scene lives in `src/lib/WeddingScene.svelte`. The `--from` and `--to` values place each movement on one timeline. The Wedding link lands at 40% with the doors open. Short screens show the details immediately.
Browsers that cannot tie motion to the scroll play each scene once instead. With reduced motion on, everything is simply there, still.

## Look at it
    npm install
    npm run dev          # opens on this Mac
    npm run build        # makes dist/ (a plain folder of files)
    npm run preview      # shows dist/

## Change something
- **Date, time, place, map link:** `src/lib/event-data.js`, then `npm run build`.
  Everything in that file reaches every guest's phone, so it holds these two functions only. The full list of seven is only in the git history: `git show ab1c227:docs/all-seven-events.mjs`.
  The Cocktail is 8 PM onwards. The Cocktail and Wedding map buttons use the Google Maps links in `MAP_LINKS` in `src/lib/events.js`; an empty entry falls back to a map search.
- **Words on the page:** `src/lib/` (`Hero.svelte`, `CocktailScene.svelte`, `WeddingScene.svelte`, `Venue.svelte`, `Closing.svelte`). The two titles and the names on the cocktail curtain are in `src/lib/events.js`.
- **Colours and fonts:** `src/app.css` (the `:root` list at the top).
- **Monogram:** `public/art/IS_logo.svg` uses the garden colours by default. The SVG fragments `#pavilion`, `#doors`, `#closing` and `#icon` set the colours for each background. The browser and home screen icons are raster exports of the icon variant.
- **Drapes:** `src/lib/VelvetFilters.svelte` colours the pavilion and its reflection. The cocktail curtains use the wide and portrait photographs in `public/art/cocktail/{a,m}/curtain.webp`.
- **Calendar files** (`cocktail.ics`, `wedding.ics`) are made by `tools/ics.mjs` on every build, from event-data.js. Don't edit them by hand.
- **Link preview picture** (what WhatsApp shows): `tools/og.html`, then `./tools/og.sh` (needs Google Chrome).

## Music
The song (`public/art/song.mp3`, Apna Bana Le from 0:06) starts on the guest's first tap anywhere, fades in over 0.8 s and loops. The small button bottom right pauses it. It pauses when the page goes to the background.

## Putting it on the web (when approved)
`vercel.json` holds the settings for https://ishaan-sanya-wedding.in: install, build, headers and redirects. The steps to go live are in the root README. Ask before publishing.
The old `/cocktail/` and `/wedding/` links open those sections of this page. The other five old invitations are gone, so their links show `public/404.html`.

The build also works from any folder, because its paths are relative. For the link preview to show in chat apps it needs the full address:

    SITE_URL=https://example.com/invite/ npm run build

The painted wedding scene uses `public/art/wedding/palace/`. It has three lake views, two sizes of doors and one transparent garland. The lake is an illustration. The map and calendar use the Ramgarh venue in the event data.

The ring of roses and song come from the old site's `front` folder. The earlier wedding scene layers come from its `wedding` folder, `m` for phones and `a` for bigger screens. The two `floor.webp` pictures were retouched by `tools/floors.py` to fill holes other layers used to hide. `tools/art.py` cut the two cocktail garlands and made the wedding wall.
