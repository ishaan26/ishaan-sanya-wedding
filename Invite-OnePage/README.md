# Invite-OnePage: the one-page invitation

One scrolling page for two functions only: **Cocktail & Ring Ceremony** (Sat 6 Feb 2027) and the **Wedding** (Tue 9 Feb 2027).
Svelte 5 + Vite. Not published: it is a preview until the family says it goes live. The old seven-invite site lives on only as the finished pages in `../Invite-Site/deploy`.

## Look at it
    npm install
    npm run dev          # opens on this Mac
    npm run build        # makes dist/ (a plain folder of files)
    npm run preview      # shows dist/

## Change something
- **Date, time, place, map link:** `src/lib/event-data.js`, then `npm run build`.
  The Cocktail is 8 PM onwards. The Cocktail and Wedding map buttons use the Google Maps links in `MAP_LINKS` in `src/lib/events.js`; an empty entry falls back to a map search.
- **Words on the page:** `src/lib/` (`Hero.svelte`, `EventSection.svelte`, `Closing.svelte`). The two titles are in `src/lib/events.js`.
- **Colours and fonts:** `src/app.css` (the `:root` list at the top).
- **Calendar files** (`cocktail.ics`, `wedding.ics`) are made by `tools/ics.mjs` on every build, from event-data.js. Don't edit them by hand.
- **Link preview picture** (what WhatsApp shows): `tools/og.html`, then `./tools/og.sh` (needs Google Chrome).

## Music
The song (`public/art/song.mp3`, Apna Bana Le from 0:06) starts on the guest's first tap anywhere, fades in over 0.8 s and loops. The small button bottom right pauses it. It pauses when the page goes to the background.

## Putting it on the web (when approved)
The build works from any folder because paths are relative. For the link preview to show in chat apps it needs the full address:

    SITE_URL=https://ishaan-sanya-wedding.in/invite/ npm run build

then copy `dist/` to wherever it should live. Ask before publishing: a push to `main` goes live in under a minute.
Art used (from the old site's `front` folder, now in `public/art`): hall, ring of roses, crest, cocktail and wedding pictures, home song. No photos, no painted couple.
