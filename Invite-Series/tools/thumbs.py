# python tools/thumbs.py [function2 or home ...] : the picture a chat app shows with each link, 1200 x 630. Each function's own opening scene at full width, with the words set large
# in the middle 600 px, because some apps cut the picture down to its middle square
import os, sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); W, H = 1200, 630; art = f'{here}/../Invite-Art'
F = lambda n, s: ImageFont.truetype(f'{here}/work/u_lining.ttf' if n == 'u' else f'{art}/fonts/{n}.ttf', round(s * 2)) # drawn at twice the size
# how many design px wide, the middle, the top edge, colours (small, big), big lines with their size, date, where the words start, layers left out
D = dict(
    vyah2=(1180, 540, 300, '#7C2A18', '#6B1F14', [('Vyah Hath', 116)], 'Wednesday, 3 February 2027', 150, ''),
    bhajan2=(1080, 540, 250, '#FFF6EA', '#FFF6EA', [('Bhajan', 106), ('Sandhya', 106)], 'Thursday, 4 February 2027', 108, ''),
    haldi2=(1180, 540, 290, '#7A3E0A', '#6A3608', [('Haldi', 140)], 'Friday, 5 February 2027', 130, ''),
    cocktail2=(1080, 540, 440, '#7E253E', '#5E1626', [('Cocktail', 108), ('& Ring Ceremony', 50)], 'Saturday, 6 February 2027', 36, 'bell0 tab rings gl0 gl1 gl2'),
    saant2=(1080, 540, 290, '#33502C', '#2C4527', [('Saint', 140)], 'Monday, 8 February 2027', 130, ''),
    music2=(1080, 540, 440, '#FFF3D8', '#FFF3D8', [('Musical Night', 104)], 'Monday, 8 February 2027', 160, 'bell0'),
    wedding2=(1180, 540, 260, '#6B1228', '#6B1228', [('Ishaan & Sanya', 96)], 'Tuesday, 9 February 2027', 104, 'bell0'))
LINE = dict(haldi2='Join us for the', wedding2='You are invited to the wedding of')


def words(im, small, big, lines, date, y, first, gold='#B4812F'):
    t = Image.new('RGBA', (W * 2, H * 2)); d = ImageDraw.Draw(t)
    def put(s, f, c, y, gap): a, b, e, g = d.textbbox((0, 0), s, font=f); d.text((W - (a + e) / 2, y * 2 - b), s, font=f, fill=c); return y + (g - b) / 2 + gap
    if first: y = put(first, F('j', 29), small, y, 22)
    for s, z in lines: y = put(s, F('u', z), big, y, 18)
    y += 8 if 'y' in lines[-1][0] else 18; d.rounded_rectangle([W - 90, y * 2, W + 90, y * 2 + 4], 2, fill=gold); y = put(date, F('u', 41), big, y + 24, 0); print('  words end at', round(y)); return Image.alpha_composite(im, t.resize((W, H), Image.LANCZOS))


def save(im, f): im.convert('RGB').save(f, quality=86, optimize=True, progressive=True); print(os.path.relpath(f, here), os.path.getsize(f) // 1024, 'KB')


def one(f):
    wide, cx, y0, small, big, lines, date, y, out = D[f]; k = W / wide; m = json.load(open(f'{here}/work/{f}/a.json'))['layers']; im = Image.new('RGBA', (W, H)); skip = {'a_words', 'a_float', *[f'a_{q}' for q in out.split()]}
    for n in sorted((n for n in m if n not in skip), key=lambda n: (n != 'a_sky', -(m[n]['d'] or 35.3))):
        a, b, w, h = m[n]['r']; p = Image.open(f'{here}/work/{f}/{n}.png').convert('RGBA').resize((round(w * k), round(h * k)), Image.LANCZOS); t = Image.new('RGBA', im.size); t.paste(p, (round((a - cx) * k + W / 2), round((b - y0) * k))); im = Image.alpha_composite(im, t)
    if f == 'cocktail2': # the two rings, brought up into the red alcove
        x0, y1, w0, h0 = m['a_rings']['r']; g = Image.new('RGBA', (round(w0 * 1.2), round(h0 * 1.2)))
        for n in ('a_rings', 'a_gl0', 'a_gl1', 'a_gl2'): a, b, w, h = m[n]['r']; t = Image.new('RGBA', g.size); t.paste(Image.open(f'{here}/work/{f}/{n}.png').convert('RGBA').resize((round(w * 1.2), round(h * 1.2)), Image.LANCZOS), (round((a - x0) * 1.2), round((b - y1) * 1.2))); g = Image.alpha_composite(g, t)
        g = g.crop(g.getbbox()); im.alpha_composite(g.crop((0, 0, g.width, min(g.height, H - RY))), ((W - g.width) // 2, RY))
    save(words(im, small, big, lines, date, y, LINE.get(f, 'You are invited to')), f'{here}/site/{f}/thumb.jpg')


def home(): # the palace between the arches, with their mark above their names
    im = Image.open(f'{here}/site/front/hallm.webp').convert('RGBA'); k = W / im.width; im = im.resize((W, round(im.height * k)), Image.LANCZOS).crop((0, HOME_Y, W, HOME_Y + H)); c = Image.open(f'{here}/site/front/crest.webp').convert('RGBA'); c = c.resize((124, round(124 * c.height / c.width)), Image.LANCZOS); im.alpha_composite(c, (W // 2 - 60, 30)); save(words(im, '#6B1228', '#6B1228', [('Ishaan & Sanya', 86)], '3 to 9 February 2027', 172, ''), f'{here}/site/front/thumb.jpg')
HOME_Y, RY = 335, 400


for f in sys.argv[1:] or ['home', *D]: home() if f == 'home' else one(f)
