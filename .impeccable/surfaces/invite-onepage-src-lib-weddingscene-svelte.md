---
version: 1
slug: "invite-onepage-src-lib-weddingscene-svelte"
primary_target: "Invite-OnePage/src/lib/WeddingScene.svelte"
related_targets: []
---

# Wedding section

Changed on 22 December 2026: the user found that the page read as two invites (“the website should be a single invite for both functions. ensure consistancy of the flow”). The families' invitation now stands once, on the curtain before both functions (`Invitation.svelte`), and this scene is the second function of that one invitation.

Experience. Guests scroll from the Cocktail to the wedding, then check the time, get directions or save the date. Keep the links, timer, music and reduced-motion access.

The previous version (red and gold doors, lake, peacocks) was replaced because it was too loud, above all its doors and strong colours.

The way in changed on the same day: the user found the fade from the Cocktail “not that fun” and asked for the rings to “rotate into the camera and reveal that section”. The pair now turns until his ring faces the guest, the hall shows inside it, and the camera goes through (`CocktailScene.svelte`). Browsers without scroll-driven motion, and reduced motion, are unchanged.

## Direction contract

THESIS — One slow walk through an ivory palace hall at night, lit only by its candles, to the invitation under the last arch. Not another view of a palace.

OWN-WORLD — Ivory marble dressed with real flowers cut from photographs, never generated ones: strings of jasmine and tuberose do most of the work, with small knots of dusty pink roses where they are tied. Rows of the same strings hang from the ceiling. Plain ivory doors, glass lanterns and ivory candles, against deep midnight blue and a starry sky at the far end. Warm light stays in clear pools around its lamps; everything else is cool blue dark, never beige haze. No crimson, marigold, bright gold or peacock blue. Richness comes from flowers, carving, depth and light. Retain the invitation's local typefaces.

STORY — The rings give way to the hall. The couple's names come up in the first arch, walk in as the hall lights up, see the garland with the 9 from afar, arrive at the venue, buttons and countdown. The hall then gives way to its own night sky and the closing.

FIRST VIEWPORT — “The Wedding of Ishaan & Sanya” inside the flowered first arch, the hall still dark behind it. No blessings, hosts or invitation wording here: the user gave that wording, and it stands on the curtain at the start. The Wedding link lands on the finished picture, like the Cocktail link.

FORM — One continuous scroll scene in real CSS 3D: four arches at their own depths, one camera. The names never fade: one title stays on screen for the whole walk and settles under the last arch (the user asked for this). The user picked it from three pictures of palace settings: “2. Inlaid marble hall”, then “add beautiful decor to the walls pillars etc. make this also a night theme with awesome lighting”, and later “add beautiful fresh flower decor on the walls. also make it night theme but with proper lighting”, then “the flowers look too ai generated. also add some ceiling hangings”. seed:f2cbbf854a62cc43

FINISH — Reviewed in the build session against captures in Chrome and WebKit at phone, tablet and desktop sizes. Not done: an independent finish review, DESIGN.md, and a walk-through on a real iPhone. Prompts and photo sources for every picture are in Invite-OnePage/tools/wedding-art.md.
