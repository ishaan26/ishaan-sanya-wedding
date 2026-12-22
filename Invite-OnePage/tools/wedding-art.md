# Wedding hall art

An ivory marble palace hall at night, dressed with fresh flowers, lit by its candles and open to the night sky at its far end. The page builds it from separate pieces, each at its own depth, so scrolling walks the guest through real arches (`src/lib/WeddingScene.svelte`).

I made the bare marble, lamps, candles and sky with Codex's built-in image tool. `hall.py` cleans the cut-outs, turns everything the candles do not reach to moonlit blue, carries the walls past the edges of the picture, dresses them with flowers, makes the strings that hang from the ceiling (`hang-tall.webp`, `hang-wide.webp`), adds the floor's reflection and writes the WebP files in `public/art/wedding/hall/`. To run it again, put the originals and the photographs in one folder under the names below, then from Invite-OnePage:

```sh
uv run --with pillow --with numpy --with opencv-python-headless python tools/hall.py <folder>
```

If an arch is drawn again, change three things in `WeddingScene.svelte`: `--open` (the share of the picture's width that is open), `--lamps` and the positions in `.arch::before` (where the wall lamps flicker). The places where the flowers hang are in `tall()` and `wide()` in `hall.py`.

## The flowers are photographs

Generated flowers looked artificial, so every flower in the hall, the garland around the 9 included, is cut out of a real photograph. `flowers.py` cuts, strings and lights them. The marble, vases, lamps, candles and sky are generated. Never put a finished piece back through an image generator: it repaints the petals.

All six photographs are free to use, with no credit needed (CC0 1.0, checked on Openverse on 22 December 2026). The cutting positions in `flowers.py` only fit these sizes:

| File | Size | Photograph |
|---|---|---|
| `photo-mogra.png` (jasmine strings) | 1152 x 2048 | Makarand Mane, https://wordpress.org/photos/photo/479669baa9/ |
| `photo-tuberose.png` (tuberose and roses) | 1536 x 2048 | Bigul Malayi, https://wordpress.org/photos/photo/24566a3af2/ |
| `photo-bouquets.png` (vases, candles) | 1024 x 683 | rawpixel, https://www.rawpixel.com/image/5924276/photo-image-flower-public-domain-wedding |
| `photo-pink.png` | 1536 x 2048 | Rabin Bhandari, https://wordpress.org/photos/photo/154665bda4/ |
| `photo-ivory.png` | 1024 x 683 | lisafree54, https://www.flickr.com/photos/136594255@N06/28689522126 |
| `photo-white.png` | 1536 x 2048 | Bigul Malayi, https://wordpress.org/photos/photo/91691df939/ |

The two arches, the candles and the ledge were first drawn with flowers on them, then drawn again without. Both prompts are below.

The first arches and the door were drawn with a plain daylight picture of the same hall as the reference. Its prompt comes first.

## reference picture (not on the page)

Tall narrow portrait 9:19 aspect ratio for a phone screen, full bleed. A photographic, quietly cinematic interior of a private audience hall in a royal Mughal-Rajasthani palace, soft overcast daylight: polished pale marble columns and cusped arches repeating one behind another in perfect symmetry, seen dead straight on along a centred axis down one long bare marble aisle. Very fine stone inlay of small botanical sprays runs up the column faces, in muted dusty rose, grey-green and pale sand stones, sparse and delicate, mostly bare marble around it. At the far end a plain low marble dais beneath the last arch in gentle light. Restrained colour only: ivory, warm grey, sand, a whisper of dusty rose and sage. The upper half of the picture is calm shaded marble with little detail. Real stone texture, soft reflections in the floor, slight haze with distance. Immense stillness and scale. No people, no animals, no fresh flowers, no furniture, no chandeliers, no bright gold, no red, no blue, no lettering, no frame, no border.

## first arches (not on the page)

The inlaid marble arches that the flowered arches were drawn on.

### the first arch for phones

Tall narrow portrait 9:19 aspect ratio image with a genuinely transparent background. One single ivory marble wall of a royal Mughal-Rajasthani palace hall, pierced by ONE large cusped (multi-lobed) archway, seen dead straight on, perfectly symmetrical. The marble of the reference photograph, now richly decorated. The open archway is completely transparent, empty, cut clean out. Solid marble wall fills everything else and runs off the top, left and right edges of the image; the wall and pillars stand on the very bottom edge. The archway is centred, about 66 percent of the image width, it starts at the bottom edge and its pointed tip reaches up to 24 percent below the top. Slender carved pillars with lotus bases and capitals flank it. Beautiful fine decoration: delicate pietra dura stone inlay of trailing flower vines on the pillars and across the spandrels above the arch, in muted dusty rose, sage, smoky blue-grey and mother of pearl; low carved relief borders; a small antique bronze wall lamp with a tiny flame on each pillar at one third height; one thin string of white jasmine buds hanging down beside each pillar. It is deep night and the only light is many small candle flames: soft champagne candlelight grazes up the stone from below and from the small lamps, catching the carving and the inlay, and the marble falls away into deep, smoky plum-brown shadow towards the top. Gentle, low, cinematic lighting with rich shadow, never orange, never bright yellow. Photographic, real stone texture. No floor, no people, no red, no bright gold, no lettering.

### the first arch for wide screens

Wide landscape 16:9 image with a genuinely transparent background. One single ivory marble wall of a royal Mughal-Rajasthani palace hall, pierced by ONE large central cusped (multi-lobed) archway, seen dead straight on, perfectly symmetrical. The marble of the reference photograph, now richly decorated. The open archway is completely transparent, empty, cut clean out. Solid marble wall fills everything else and runs off the top, left and right edges of the image; the wall and pillars stand on the very bottom edge. The archway is centred, about 48 percent of the image width, it starts at the bottom edge and its pointed tip reaches up to 14 percent below the top. Slender carved pillars with lotus bases and capitals flank it. On the wall to each side of the arch, one tall shallow cusped niche panel holding a delicate pietra dura vase of flowers in stone inlay, with three small clay oil lamps glowing on its sill. Fine trailing flower vines inlaid on the pillars and across the spandrels, in muted dusty rose, sage, smoky blue-grey and mother of pearl; low carved relief borders; a small antique bronze wall lamp with a tiny flame on each pillar; thin strings of white jasmine buds hanging beside each pillar. It is deep night and the only light is many small candle flames: soft champagne candlelight grazes up the stone from below and from the small lamps, catching the carving and the inlay, and the marble falls away into deep, smoky plum-brown shadow towards the top. Gentle, low, cinematic lighting with rich shadow, never orange, never bright yellow. Photographic, real stone texture. No floor, no people, no red, no bright gold, no lettering.

## arch-tall.png, phones

Reference: the flowered arch for phones, below.

Tall narrow portrait 9:19 aspect ratio image with a genuinely transparent background. Edit the attached picture: remove every flower, leaf, vine, jasmine string and small hanging glass candle cup that has been added to the wall, so that only the bare ivory marble arch and its two pillars remain, with the carved mouldings, capitals and pillar faces fully visible and clean where the flowers were. Also remove the coloured stone-inlay flowers from the marble: the stone faces are plain pale marble with fine natural veining and the low carved relief borders only. Keep everything else exactly as it is, pixel for pixel where possible: the same architecture in the same position and size, the same marble carving, the same bronze lamps and flames, the same warm candlelight on the stone and the same deep midnight-blue night in the shadows, the same framing. The cusped archway stays completely transparent, empty, cut clean out, all the way down to the bottom edge, with a crisp clean edge and no haze. Photographic, real weathered stone. No flowers, no leaves, no lettering.

### the flowered arch for phones (not on the page)

Reference: the first arch for phones.

Tall narrow portrait 9:19 aspect ratio image with a genuinely transparent background. Edit the attached picture. Keep its architecture exactly as it is, in exactly the same position and size: the same ivory marble wall, the same single cusped archway with the same outline, the same pillars, capitals and bases, the same two small bronze wall lamps in the same place, the same framing. The open archway stays completely transparent, empty, cut clean out, all the way down to the bottom edge.

Now dress this wall with fresh flowers for a royal Indian palace wedding. A thick, full garland of flowers and leaves follows the whole cusped curve of the arch, lying on the face of the wall just outside the opening and never hanging down into it. It swells into one large overflowing cluster over each pillar capital, and from each cluster a rich cascade of roses, leaves and jasmine strings tumbles down the face of the pillar to just above the lamp, with three or four tiny clear glass candle cups hanging lit among the strings. Below each lamp, a second slimmer climbing garland of roses and leaves runs down the pillar to its base. A low mound of roses and greenery sits at the foot of each pillar. The centre top of the arch is lighter, with small blooms only. The old jasmine strings are gone. The flower inlay in the marble stays faint and quiet behind.

The flowers are real, fresh, just-cut and dewy, never stone, never silk, never painted: big open garden roses in blush and dusty pink, ivory roses, soft peach ranunculus, white tuberose and jasmine, with plenty of fresh deep-green leaves and a few trailing green tendrils. Lush, deep, layered and generous, like the work of a great wedding florist, with real volume and real shadows on the marble behind them. Mid-tone pinks and greens are clearly visible; it is not a mostly white arrangement. No red, no orange, no marigold, no purple.

It is deep night. Beautiful professional evening lighting: clear warm golden candlelight pools around every lamp and washes up the pillars and over the flowers so that they glow and every petal is well lit and crisp, while the marble between the lights falls away into deep, clean midnight-blue moonlit shadow. Strong contrast between warm light and cool blue dark, rich blacks, no haze, no fog, no flat beige, no grey wash.

Photographic, real stone and petal texture, perfectly symmetrical balance, seen dead straight on. No floor, no people, no bright gold, no lettering.

## arch-wide.png, wide screens

Reference: the flowered arch for wide screens, below.

Wide landscape 16:9 image with a genuinely transparent background. Edit the attached picture: remove every flower, leaf, vine, jasmine string and small hanging glass candle cup that has been added to the wall, so that only the bare ivory marble arch, its two pillars and the two niches remain, with the carved mouldings, capitals and pillar faces fully visible and clean where the flowers were. In each niche the antique silver vase stays in the same place, but it is empty, and the three clay oil lamps stay lit in front of it. Also remove the coloured stone-inlay flowers: the stone faces are plain pale marble with fine natural veining and the low carved relief borders only. Keep everything else exactly as it is, pixel for pixel where possible: the same architecture in the same position and size, the same marble carving, the same bronze lamps and flames, the same warm candlelight on the stone and the same deep midnight-blue night in the shadows, the same framing. The cusped archway stays completely transparent, empty, cut clean out, all the way down to the bottom edge, with a crisp clean edge and absolutely no white haze or glow inside the opening. Photographic, real weathered stone. No flowers, no leaves, no lettering.

### the flowered arch for wide screens (not on the page)

Reference: the first arch for wide screens.

Wide landscape 16:9 image with a genuinely transparent background. Edit the attached picture. Keep its architecture exactly as it is, in exactly the same position and size: the same ivory marble wall, the same central cusped archway with the same outline, the same pillars, capitals and bases, the same niches, the same small bronze wall lamps and clay oil lamps in the same place, the same framing. The open archway stays completely transparent, empty, cut clean out, all the way down to the bottom edge.

Now dress this wall with fresh flowers for a royal Indian palace wedding. A thick, full garland of flowers and leaves follows the whole cusped curve of the arch, lying on the face of the wall just outside the opening and never hanging down into it. It swells into one large overflowing cluster over each pillar capital, and from each cluster a rich cascade of roses, leaves and jasmine strings tumbles down the face of the pillar to just above the lamp, with a few tiny clear glass candle cups hanging lit among the strings. Below each lamp a slimmer climbing garland runs down the pillar to its base. In each niche, instead of the stone-inlay vase, stands a real antique silver-white vase overflowing with a tall, magnificent bouquet of fresh flowers, behind the three lit oil lamps. A soft swag of roses and leaves hangs along the top of each niche frame. The centre top of the arch is lighter, with small blooms only. The old jasmine strings are gone. The outer left and right edges of the picture stay plain marble without flowers.

The flowers are real, fresh, just-cut and dewy, never stone, never silk, never painted: big open garden roses in blush and dusty pink, ivory roses, soft peach ranunculus, white tuberose and jasmine, with plenty of fresh deep-green leaves and a few trailing green tendrils. Lush, deep, layered and generous, like the work of a great wedding florist, with real volume and real shadows on the marble behind them. Mid-tone pinks and greens are clearly visible; it is not a mostly white arrangement. No red, no orange, no marigold, no purple.

It is deep night. Beautiful professional evening lighting: clear warm golden candlelight pools around every lamp and washes up the pillars and over the flowers so that they glow and every petal is well lit and crisp, while the marble between the lights falls away into deep, clean midnight-blue moonlit shadow. Strong contrast between warm light and cool blue dark, rich blacks, no haze, no fog, no flat beige, no grey wash.

Photographic, real stone and petal texture, perfectly symmetrical balance, seen dead straight on. No floor, no people, no bright gold, no lettering.

## door.png

Tall narrow portrait image, aspect ratio 1:3, full bleed, opaque. ONE single leaf of a tall palace door, seen perfectly flat and straight on, filling the entire image edge to edge. Pale ivory-painted old wood, plain and quiet, softly worn, with three simple recessed panels, each with a shallow carved cusped arch outline and one small carved lotus, and small dull antique bronze studs along the rails. It is deep night and the only light is many small candle flames: soft champagne candlelight grazes up the stone from below and from the small lamps, catching the carving and the inlay, and the marble falls away into deep, smoky plum-brown shadow towards the top. Gentle, low, cinematic lighting with rich shadow, never orange, never bright yellow. Muted and calm. No handle rings, no bright gold, no red, no lettering, no wall, no frame around the door.

## floor.png

Square image, opaque, full bleed. A flat, straight-down top view of a polished pale marble palace floor, orthographic, no perspective at all. Large square slabs of ivory-grey marble with fine veining and thin joints, two slabs across; along the left and right edges one slim straight inlaid border of small stone leaves in muted sage, dusty rose and smoky grey. Low, even, dim candlelit exposure, warm ivory-grey, quite dark. The top edge must continue seamlessly into the bottom edge. No objects, no shadows, no reflections, no lamps, no lettering.

## wall.png

What stands behind the last arch: the night sky over a terrace ledge. Reference: the flowered ledge, below.

Square image, opaque, full bleed. Edit the attached picture: remove all the flowers and leaves from the ledge, so that only the row of small clay oil lamps with their flames stands on the plain bare ivory marble ledge, with empty marble between the lamps. Keep the night sky, the stars, the ledge, the lamps, the light and the framing exactly as they are. No flowers, no leaves, no lettering.

### the flowered ledge (not on the page)

Reference: the plain marble wall it replaced, for its ledge.

Square image, opaque, full bleed. The view out of a royal marble palace hall at night, seen dead straight on, very calm and simple, for pale typography to be placed over it later. The upper 82 percent is nothing but a clear, deep midnight-blue night sky: darkest navy at the top, very slightly lighter and bluer towards the horizon, with many very small, faint, delicate stars, natural and unevenly scattered, none large, none with rays. No moon, no clouds, no buildings, no trees, no water. Along the bottom 14 percent runs one low plain ivory marble terrace ledge, as in the attached picture, with a single row of small clay oil lamps with tiny steady flames, and between them a full, low garland of fresh roses in blush, dusty pink and ivory with jasmine and fresh green leaves. The lamps light the flowers and the ledge with clear warm golden light, which stays close to them and does not haze the sky. Perfectly symmetrical. Photographic, crisp, no fog. No arch, no pillars, no people, no lettering.

## lantern.png

Tall portrait image with a genuinely transparent background. One single hanging palace lantern, isolated: a slender bell-shaped clear blown-glass candle lamp (hundi) in a fine, simple antique bronze mount, hanging from three thin chains that join into one chain running straight up out of the top edge. One small candle burns inside with a soft champagne glow in the glass. Seen straight on, perfectly vertical and symmetrical. Photographic, delicate, at night. Dull aged bronze, never bright gold. No background, no wall, no light rays, no halo outside the glass, no lettering.

## candles.png

Reference: the candles in flowers, below.

Square image with a genuinely transparent background. Edit the attached picture: remove every flower, leaf and stem. Only the six plain ivory pillar candles remain, two of them inside clear straight glass cylinders, in the same places and at the same sizes, now fully visible down to their flat bases, which stand on the same floor line near the bottom of the frame. Real used candles photographed at night: slightly uneven tops with a little melted wax and a few soft drips, small steady flames. Photographic. No flowers, no holders, no surface, no shadow, no halo, no lettering.

### the candles in flowers (not on the page)

Reference: a plainer group of the same candles.

Square image with a genuinely transparent background. One isolated floor arrangement in the spirit of the attached picture: six plain ivory pillar candles of different heights standing close together, the tallest at the back, two of them inside simple clear straight glass hurricane cylinders, all lit with small steady soft champagne flames and a warm translucent glow in the wax near each flame. They now rise out of a low, full, generous bed of fresh flowers that spills forward and to both sides and hides the lower third of the candles.

The flowers are real, fresh, just-cut and dewy, never stone, never silk, never painted: big open garden roses in blush and dusty pink, ivory roses, soft peach ranunculus, white tuberose and jasmine, with plenty of fresh deep-green leaves and a few trailing green tendrils. Lush, deep, layered and generous, like the work of a great wedding florist, with real volume and real shadows on the marble behind them. Mid-tone pinks and greens are clearly visible; it is not a mostly white arrangement. No red, no orange, no marigold, no purple.

At night, the flowers lit warmly by the candle flames from above, cool deep blue in the lowest shadows. Seen straight on from slightly above. The group fills the frame and stands on the bottom edge. Photographic, crisp, elegant. No holders in gold, no background, no surface, no shadow, no halo, no lettering.
