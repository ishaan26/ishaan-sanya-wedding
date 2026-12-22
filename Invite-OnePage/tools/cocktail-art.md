# Cocktail night background

I used the built-in ImageGen tool to create these two scenes. Each is encoded as WebP at quality 89. Keep the tabletop about three quarters down the frame so the rings sit on it.

## Curtains · public/art/cocktail/a/curtain.webp and m/curtain.webp

Built-in ImageGen, encoded as WebP at quality 91. Each picture spans both halves of the stage. Keep the seam in the middle so the panels can slide apart. The names and title are live text.

For the wide image, start with “Wide landscape 16:9 aspect ratio.” For the phone image, start with “Tall narrow portrait 9:19 aspect ratio for a phone screen.” Both prompts continue with the same description.

A head-on, full bleed PHOTOGRAPH of closed midnight sapphire-blue velvet theater curtains in a luxurious ballroom, to fill an entire wedding cocktail invitation screen. Absolutely no lettering. Camera dead straight on, exact bilateral composition. The rich blue velvet fills every pixel edge to edge from top to bottom, no gaps at all, two heavy hanging panels touching in a very narrow dark straight vertical seam at exactly 50% width. Beautiful deep full-length irregular vertical fluted pleats, dense soft velvet nap, tactile fine pile and micro wrinkles, natural weight. A very elegant shallow scalloped blue velvet swag with fine antique champagne gold braided edge and short intricate bullion fringe sweeps across the top corners, confined to the top 16 percent like a luxurious pelmet. A thin line of gold embroidered trim along the very bottom hem. Two very distinct theatrical spotlights from off-camera at upper left and upper right, shafts of luminous pale champagne light clearly visible slanting inward through faint stage haze with tiny dust motes, forming two bright soft-edged pools of silvery blue light on the dimensional pleats either side of center, spotlight highlights glancing on the raised folds and disappearing in the creases. Moody high contrast, deep inky navy shadows, glowing sapphire ridges. Keep the middle dark enough for white type to be placed later. Cinematic realism, actual physical materials, incredibly detailed and sharp, opulent but restrained. No people, no text, no graphics, no floor, no wall, no visible lamps or fixtures, no opening, no side tiebacks.

## Wide · public/art/cocktail/a/palace.webp

Create a wide cinematic 16:9 full bleed background plate for a luxury Indian wedding cocktail night invitation, editorial high-end photorealistic 3D art, dramatic rich dark high contrast midnight navy blue with warm honey champagne gold accents. A head-on symmetric view across a glossy deep blue-black lacquer tabletop towards a lavish outdoor Indian palace garden reception party after dark. The tabletop is completely empty, very dark and gleaming, spans the whole width in the lower 26% of frame with gorgeous out of focus gold and blue sparkling reflections on the sides. No lip or rim. Enormous open dark midnight blue negative space in the central 46 percent width, from top to bottom for later compositing jewelry and type, do NOT add any type, objects or jewelry in this area. On BOTH SIDE EDGES only, elaborate luminous warm golden crystal chandeliers with hundreds of cut crystal drops hang at different heights among hanging strands of thousands of tiny golden fairy lights and dark leafy branches, ornate palace colonnades with cusped arches, lush deep burgundy roses and blush peonies, candlelit arrangements and towers of delicate stacked champagne coupes sparkling in the lower far left and right, luxurious wedding party styling. Warm overhead festoon lights drape in graceful shallow swooping arcs across the very top of the frame. Distant dark blue night sky with faint stars and a subtle wash of indigo atmospheric stage light beams rising diagonally from behind the flowers on either side, subtle atmospheric haze. Bokeh, twinkling lights, cinematic depth, romantic, believable materials, sophisticated, rich and intricate at the edges, very dark and simple in the center. No people, no lettering, no logo, no rings, no moon, no central chandelier.

## Portrait · public/art/cocktail/m/palace.webp

With the wide scene as the reference image, I used this prompt.

Recompose this background as a tall 9:19 portrait phone wallpaper. Keep the same gorgeous photorealistic details, rich deep midnight navy palette and sparkling warm lights, but give even MORE width to the dark empty center. Move the chandeliers up to high in the two topmost corners. Let the swags of pinlights hang gracefully down from above at the top 12%. Keep flowers and champagne coupe towers at the extreme side edges below 60%, framing a wide empty space. The empty reflective tabletop begins 76 percent down the image. Center 75% width from 22% down to the very bottom of the image is unobstructed, dark rich inky blue negative space with an atmospheric glimmer of stars and subtle indigo stage beams along the edges. No words, no jewelry, no people.

## Out of focus · public/art/cocktail/a/bokeh.webp and m/bokeh.webp

`bokeh.py` makes these two from the scenes above, the way a lens would: the lamps open into discs of light. The page fades to them as the camera draws in on the rings. If a palace picture changes, run it again (two seconds):

```sh
blender -b -P tools/bokeh.py
```

## Jewelry

`rings.py` models two solitaires in real sizes (one Blender unit is 10 mm). Each holds one 2 carat round brilliant, 8.1 mm across, cut facet by facet to ideal proportions and rendered with diamond's own refraction and dispersion. Hers is a slim polished 18k gold band with six platinum claws. His is a 5 mm brushed band with polished edges and four broad claws. The rings pass through each other without touching; the script prints `RINGS CUT INTO EACH OTHER: 0` when that holds. The gold reflects `a/palace.webp`, so it belongs in the scene.

To rebuild from Invite-OnePage (Blender 5.3, about six minutes on an M5; run them one after the other, two at once can run out of graphics memory):

```sh
blender -b -P tools/rings.py -- /tmp pair 1120 128 "$PWD/tools/rings.blend"
blender -b -P tools/rings.py -- /tmp date 1120 96
blender -b -P tools/rings.py -- /tmp turn 560 24
blender -b -P tools/rings.py -- /tmp dive 560 24
blender -b -P tools/rings.py -- /tmp face 2240 64
cp /tmp/pair.webp /tmp/date.webp /tmp/turn.webp /tmp/dive.webp /tmp/face.webp public/art/cocktail/
```

The WebP files come out at their final size and quality. The last argument of the first command saves the editable scene. To look at a few views only, name them: `turn 320 12 0,11,23,35`. With 0 samples it renders nothing and just checks that the rings do not touch.

- `pair.webp` is the first view, as the curtains part. The feet stand three quarters down the frame, with the reflection in the table below.
- `turn.webp` is the turn: 36 views, six across and six down, from `pair.webp` to `date.webp`. The page steps through it as the guest scrolls.
- `date.webp` is the last view, with his ring facing the guest. The script prints where its opening is; `.date` in `CocktailScene.svelte` uses those numbers.

- `dive.webp` is the way out to the wedding: 36 views from `date.webp`, the pair going round together until his ring faces the guest squarely, photographed a quarter wider. The script prints where his opening is in each; the `spin` keyframes in `CocktailScene.svelte` hold those numbers.
- `face.webp` is its last view, large enough to go through.

If the angles or the frame change, render them all again.
