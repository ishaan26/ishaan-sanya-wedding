# Invite-OnePage: the one-page invitation

One scrolling page for two functions only: **Cocktail & Ring Ceremony** (Sat 6 Feb 2027) and the **Wedding** (Tue 9 Feb 2027).
Svelte 5 + Vite. Not published: it is a preview until the family says it goes live. The old seven-invite site lives on only as the finished pages in `../Invite-Site/deploy`.

## What the guest sees
1. The garden, their names in the ring of roses. Scrolling walks through the ring.
2. Velvet curtains part on the rings. Then the 6, inside a diamond ring, with time, place and buttons.
3. Palace doors open on the mandap. Then the 9, where two varmalas meet, with time, place, buttons and the countdown.
4. The monogram and With Regards.

The scenes are cut into layers from the original 3D art. `src/lib/scenes.js` says where each layer sits and how far away it is; `Scene.svelte` walks the camera.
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
- **Calendar files** (`cocktail.ics`, `wedding.ics`) are made by `tools/ics.mjs` on every build, from event-data.js. Don't edit them by hand.
- **Link preview picture** (what WhatsApp shows): `tools/og.html`, then `./tools/og.sh` (needs Google Chrome).

## Music
The song (`public/art/song.mp3`, Apna Bana Le from 0:06) starts on the guest's first tap anywhere, fades in over 0.8 s and loops. The small button bottom right pauses it. It pauses when the page goes to the background.

## Putting it on the web (when approved)
The build works from any folder because paths are relative. For the link preview to show in chat apps it needs the full address:

    SITE_URL=https://ishaan-sanya-wedding.in/invite/ npm run build

then copy `dist/` to wherever it should live. Ask before publishing: a push to `main` goes live in under a minute.
Art used (from the old site, now in `public/art`): hall, ring of roses, crest and home song from its `front` folder; the scene layers from its `cocktail` and `wedding` folders, `m` for phones and `a` for bigger screens. The two `floor.webp` pictures were retouched by `tools/floors.py` to fill holes other layers used to hide; `tools/art.py` cut the two cocktail garlands and made the wedding wall. No photos, no painted couple.
