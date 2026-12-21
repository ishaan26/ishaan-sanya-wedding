# Cocktail night background

I used the built-in ImageGen tool to create these two scenes. Each is encoded as WebP at quality 89. Keep the tabletop about three quarters down the frame so the rings sit on it.

## Wide · public/art/cocktail/a/palace.webp

Create a wide cinematic 16:9 full bleed background plate for a luxury Indian wedding cocktail night invitation, editorial high-end photorealistic 3D art, dramatic rich dark high contrast midnight navy blue with warm honey champagne gold accents. A head-on symmetric view across a glossy deep blue-black lacquer tabletop towards a lavish outdoor Indian palace garden reception party after dark. The tabletop is completely empty, very dark and gleaming, spans the whole width in the lower 26% of frame with gorgeous out of focus gold and blue sparkling reflections on the sides. No lip or rim. Enormous open dark midnight blue negative space in the central 46 percent width, from top to bottom for later compositing jewelry and type, do NOT add any type, objects or jewelry in this area. On BOTH SIDE EDGES only, elaborate luminous warm golden crystal chandeliers with hundreds of cut crystal drops hang at different heights among hanging strands of thousands of tiny golden fairy lights and dark leafy branches, ornate palace colonnades with cusped arches, lush deep burgundy roses and blush peonies, candlelit arrangements and towers of delicate stacked champagne coupes sparkling in the lower far left and right, luxurious wedding party styling. Warm overhead festoon lights drape in graceful shallow swooping arcs across the very top of the frame. Distant dark blue night sky with faint stars and a subtle wash of indigo atmospheric stage light beams rising diagonally from behind the flowers on either side, subtle atmospheric haze. Bokeh, twinkling lights, cinematic depth, romantic, believable materials, sophisticated, rich and intricate at the edges, very dark and simple in the center. No people, no lettering, no logo, no rings, no moon, no central chandelier.

## Portrait · public/art/cocktail/m/palace.webp

With the wide scene as the reference image, I used this prompt.

Recompose this background as a tall 9:19 portrait phone wallpaper. Keep the same gorgeous photorealistic details, rich deep midnight navy palette and sparkling warm lights, but give even MORE width to the dark empty center. Move the chandeliers up to high in the two topmost corners. Let the swags of pinlights hang gracefully down from above at the top 12%. Keep flowers and champagne coupe towers at the extreme side edges below 60%, framing a wide empty space. The empty reflective tabletop begins 76 percent down the image. Center 75% width from 22% down to the very bottom of the image is unobstructed, dark rich inky blue negative space with an atmospheric glimmer of stars and subtle indigo stage beams along the edges. No words, no jewelry, no people.

## Date and venue · public/art/cocktail/bar.webp

With the wide scene as the reference image, I used this prompt and encoded the result at quality 87.

Create a companion background plate to this outdoor wedding cocktail party image. Now change the composition entirely to a CLOSE-UP, looking across a cocktail bar at night. Wide 16:9, cinematic luxe photorealistic 3D. Focus at the very edges: exquisite vintage etched crystal coupe glasses of pale gold champagne on the extreme LEFT bottom corner catching the light with delicate bubbles, a lush arrangement of deep burgundy red roses spilling over the extreme RIGHT bottom corner with fluted gold candle holders, tiny warm glowing tealights. Cropped close in the foreground. Everything hugs the very EDGES. A few suspended strands of shimmering out of focus amber and golden fairy light bokeh at the top right edge and top left edge like a curtain of lights. Background is a very dark, midnight blue, nearly black softly lit rich velvet curtain in the distance with subtle draped folds and deep shadows. Central 75% of frame must be wide open uninterrupted inky dark velvet negative space for compositing typography later. Very low key lighting. There are NO props at all in that center 75%. Full bleed. No letters, no symbols, no jewelry, no people, no buildings, no bright center light.

## Stacked date and venue · public/art/cocktail/m/bar.webp

With the landscape bar scene as the reference image, I used this prompt and encoded the result at quality 87.

Recompose this image as a very tall vertical 9:20 portrait phone wallpaper. Deeply dark navy-black velvet with subtle natural folds. In the uppermost corners: beautiful dangling golden bokeh lights on threads at slightly different lengths, hugging the left and right edges. At the very base, in the bottom 14% of the frame ONLY, two small foreground cropped vintage crystal champagne coupes on the left with pale golden bubbles and a sumptuous arrangement of dark red roses and votives on the bottom right. Large open nearly black navy velvet negative space in the entire middle from 15% down to 85% down the frame. No words or lettering, no sparkles in center, no people.

## Jewelry

The two views share one Blender model. The pair command also saves the editable rings.blend scene in the output folder. To rebuild the transparent renders from Invite-OnePage, run

```sh
blender -b -P tools/rings.py -- /tmp pair 1400 84
blender -b -P tools/rings.py -- /tmp date 1080 48
```

Resize /tmp/pair.png and /tmp/date.png to 1120 and 936 pixels wide respectively, then encode them as WebP at quality 91 in public/art/cocktail, named pair.webp and solitaire.webp respectively. Keep the original transparent margins for positioning the highlights, date and reflection.
