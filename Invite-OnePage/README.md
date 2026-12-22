# Invite-OnePage: the one-page invitation

One scrolling page for two functions only: **Cocktail & Ring Ceremony** (Sat 6 Feb 2027) and the **Wedding** (Tue 9 Feb 2027).
Svelte 5 + Vite. Not published: it is a preview until the family says it goes live. The old seven-invite site is only in the git history (see the root README).

## What the guest sees
It is **one invitation to both functions**, told as one journey from a morning garden to a starry night. Only the family invites, and only once.

1. **The cover** (`Hero.svelte`). The couple’s monogram inside a ring of roses, with their names and both dates. Scrolling goes through the ring to a blue velvet curtain, which comes up slowly in its opening. “Open the invitation” does the same by itself in five seconds, and stops at any touch.
2. **The invitation** (`Invitation.svelte`). The family’s words come up on that curtain: the grandparents’ blessings, Anu and Rajesh Goel, the couple’s names. Under them one plaque lists both functions in order. Each row goes straight to that function’s date, place and buttons.
3. **Cocktail & Ring Ceremony** (`CocktailScene.svelte`). The curtain parts on two linked rings in a palace at night. The rings turn on the table, still linked, and stop with the 6 inside his ring and the time, place and buttons beside it.
4. **The Wedding** (`WeddingScene.svelte`). The rings give way to an ivory palace hall. Scrolling walks the guest between open doors and under four carved arches, with the couple’s names in sight all the way, to a jasmine garland around the 9 with the time, place, buttons and countdown.
5. **The closing** (`Closing.svelte`). The hall gives way to its own night sky, and the ring of roses from the cover comes back, signed by the whole family.

The **monogram stays with the guest** (`Monogram.svelte`). It changes colour as the curtain comes up behind it, goes up once the ring has passed, and stays at the top of the screen until the closing’s ring of roses takes it back. Its small blue and gold medallion appears only once it has reached the top. There is always one on screen, never two. Keep the top 9% of the screen free of writing in every scene.

### How the scenes join
The end of `src/app.css` holds the one rule for this. Each `.scene` lies on top of the next, and its `.pin` stays on screen while the guest scrolls through it. For its last `--join` the next scene is already standing still behind it, and it gives way: by fading, or on the invitation by the curtain opening. `--long` is how far the guest scrolls through a scene, and `--from` and `--to` say when each thing moves. Both are in hundredths of a screen, except in the hall, where a move at 0 to 100 stands 60 + 3 times that far down. If you change a scene’s `--long`, keep its `.spot` (where its link lands) at a point where everything has arrived and nothing has begun to leave.

- **Browsers that cannot tie motion to the scroll** (iPhones before iOS 26 among them) show the scenes one below the other; the cocktail and wedding each play once. `arrive.js` starts them by adding the class `in`, so put it only on an element whose own `class` never changes: Svelte rewrites a changing one and the scene would stop.
- **With reduced motion on**, everything is simply there, still.
- **Screens under 500px high** show the invitation, the wedding and the closing still, without joins. Only the cover’s curtain still becomes the invitation’s.
- **In all three of these cases** the monogram’s medallion shows whenever none of the large ones is on screen; on a phone held sideways it sits in the top left corner.
- **If the page's script cannot run at all**, the same facts show in plain writing after six seconds. `vite.config.js` writes them into `index.html` from the event data.

The rings are both 2 carat solitaires, modelled in `tools/rings.blend`. See [the art notes](tools/cocktail-art.md) for the Blender scripts, render settings and background prompts. The hall is real 3D in CSS: every piece has a depth (`--z`), and one animation (`walk`) moves the camera past them. See [the art notes](tools/wedding-art.md) for its pictures and prompts.

## Look at it
    npm install
    npm run dev          # opens on this Mac
    npm run build        # makes dist/ (a plain folder of files)
    npm run preview      # shows dist/

Before it goes out, look at it in Safari as well as Chrome, and on a phone held sideways. Automatic WebKit screenshots (Playwright) flatten the hall's 3D and hide mistakes in moving pieces; a video recording or a real iPhone shows the truth.

## Change something
- **Date, time, place, map link:** `src/lib/event-data.js`, then `npm run build`.
  Everything in that file reaches every guest's phone, so it holds these two functions only. The full list of seven is only in the git history: `git show ab1c227:docs/all-seven-events.mjs`.
  The Cocktail is 8 PM onwards. The Cocktail and Wedding map buttons use the Google Maps links in `MAP_LINKS` in `src/lib/events.js`; an empty entry falls back to a map search.
- **Words on the page:** the family’s words, every name and the two titles are in `src/lib/events.js`. The rest is in `src/lib/` (`Hero.svelte`, `Invitation.svelte`, `Venue.svelte`, `Closing.svelte`).
- **Colours and fonts:** `src/app.css` (the `:root` list at the top). The writing and buttons after dark (`--on`, `--fill` and so on) are shared by every scene.
- **Monogram:** `public/art/IS_logo.svg` uses the garden colours by default. The SVG fragments `#curtain`, `#doors`, `#closing` and `#icon` set the colours for each background. The browser and home screen icons are raster exports of the icon variant.
- **Curtain:** the wide and portrait photographs in `public/art/cocktail/{a,m}/curtain.webp`. The cover and the invitation both show them, in exactly the same place, so that one becomes the other unseen: change them together.
- **Calendar files** (`cocktail.ics`, `wedding.ics`) are made by `tools/ics.mjs` on every build, from event-data.js. Don't edit them by hand.
- **Link preview picture** (what WhatsApp shows): `tools/og.html`, then `./tools/og.sh` (needs Google Chrome).

## Music
The song (`public/art/song.mp3`, Apna Bana Le from 0:06) starts on the guest's first tap anywhere, fades in over 0.8 s and loops. The small button bottom right pauses it. It pauses when the page goes to the background.

## Putting it on the web (when approved)
`vercel.json` holds the settings for https://ishaan-sanya-wedding.in: install, build, headers and redirects. The steps to go live are in the root README. Ask before publishing.
The old `/cocktail/` and `/wedding/` links open this page at that function’s details. The other five old invitations are gone, so their links show `public/404.html`.

The build also works from any folder, because its paths are relative. For the link preview to show in chat apps it needs the full address:

    SITE_URL=https://example.com/invite/ npm run build

The wedding hall uses `public/art/wedding/hall/`, made by `tools/hall.py`. Its flowers are cut from free photographs by `tools/flowers.py`. The hall is an illustration, not the venue. The map and calendar use the Ramgarh venue in the event data.

The ring of roses and song come from the old site's `front` folder. The earlier wedding scene layers come from its `wedding` folder, `m` for phones and `a` for bigger screens. The two `floor.webp` pictures were retouched by `tools/floors.py` to fill holes other layers used to hide. `tools/art.py` cut the two cocktail garlands and made the wedding wall.
