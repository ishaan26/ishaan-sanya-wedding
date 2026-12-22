# Its input, the old site, is only in the git history. To run this again, first do this in the repo root: git checkout ab1c227 -- Invite-Site
# Cuts the cocktail garlands apart and makes the wedding wall, from the old site. Run in Invite-OnePage:
# uv run --with pillow python tools/art.py ../Invite-Site/deploy public/art
import sys
from PIL import Image
D,P=sys.argv[1:3]
# the two diagonal rose garlands of the cocktail wall, cut apart so each can sit in its own corner
im=Image.open(f'{D}/cocktail/a/b_corner.webp').convert('RGBA'); W,H=im.size
for n,box in (('top',(0,0,W,H//2)),('bottom',(0,H//2,W,H))):
    c=im.crop(box); c=c.crop(c.getbbox()); c.thumbnail((900,1100)); c.save(f'{P}/cocktail/garland-{n}.webp',quality=84,method=6); print(n,c.size)
w=Image.open(f'{D}/wedding/a/b_wall0.webp').convert('RGB'); print('wall',w.size)
w.save(f'{P}/wedding/wall.webp',quality=80,method=6)
