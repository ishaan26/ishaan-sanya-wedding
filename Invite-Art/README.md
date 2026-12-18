# Invite-Art
3D pictures for the invites, made in Blender as a Python module (bpy 5.2.6). Run with that Python from this folder.
- `ivory.py`: ivory palace parts and the home background. `boards_kit.py`, `boards.py`, `boards2.py`: storyboard pictures for the six functions.
- `hold.py`: the two hands for the new home page. `python hold.py <out> cloth` first (simulates sleeves and dupatta), then `K=1.9 python hold.py <out> passes 0,1,2` . Frames go up to 161.5 in halves: 324 pictures, 60 a second. `LIFT`, `THUMB`, `LT` and `END` (top of the file) try other thumb paths and end poses.
- `handskin.py`: shape of both hands (`finer`) and their painted skin, lines and mehndi (`paint`).
- `ink2.py`: turns those into a 2D drawing (plain Python with numpy, Pillow, scipy): `python ink2.py <out> <pictures>`.
- `hands.py`: the 3D hands on the live site. `hands2d.py`, `ink.py`: first 2D try, not used (`hold.py` borrows one function from `hands2d.py`).

**Palace and logo:** `palace.py <out> hall,logo,look [samples]` (Blender's Python; K=1 for the full-size hall). `logo.py` draws the monogram outlines, `logo_ideas.py <png>` the alternatives (both need shapely and fonttools, folder in LIBS). `wedding_ivory.py` renders the Wedding layers.

**Ivory invites:** `five.py` holds the shared parts; `vyah_ivory.py`, `bhajan_ivory.py`, `haldi_ivory.py`, `saant_ivory.py`, `music_ivory.py`, `wedding_ivory.py` draw the layers (`<file> <out> <a,b,c,d,door,petals or all> [samples]`, Blender's Python).
**Mark (current):** `logo_amp.py <png>` draws the "&" with the S and I and writes `logo/amp.svg`, `amp-small.svg`, `amp.json` (needs shapely, fonttools, scipy). `palace.py <out> amp` makes it in gold (`logo/amp.png`).
