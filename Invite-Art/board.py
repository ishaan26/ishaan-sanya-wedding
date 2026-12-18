# python board.py <storyboard folder> : labelled board of every function, opening frame above, date frame below
import sys, os
from PIL import Image, ImageDraw, ImageFont
d = sys.argv[1]; F = lambda n, s: ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', n + '.ttf'), s)
L = [('vyah', 'Vyah Hath', 'Wed 3 Feb, 11:30 AM, at home', 'Each tap shapes a laddoo', 'and sings a note. They fill', 'the cloth and become the 3.'),
     ('bhajan', 'Bhajan Sandhya', 'Thu 4 Feb, 5:30 to 8:30 PM, The Lalit', 'Light one diya and the flame', 'passes from lamp to lamp until', 'the aarti thali shows the date.'),
     ('saant', 'Sant', 'Mon 8 Feb, 10:30 AM, at home', 'Offer flowers to the havan. The', 'fire rises and the flowers settle', 'into a rangoli around the date.'),
     ('music', 'Musical Night', 'Mon 8 Feb, 8 PM, Ziva Hall', 'Strum the sitar and the columns', 'of light jump. Drop the needle:', 'the record spins up the date.'),
     ('wedding', 'Wedding', 'Tue 9 Feb, 8 PM, The Palace', 'Bring the two varmalas together.', 'They meet, petals burst, and', 'the date is in the middle.')]
w, h, g, m = 560, 996, 40, 70; W = m * 2 + 5 * w + 4 * g; H = 190 + h + 190 + h + 60; c = Image.new('RGB', (W, H), '#FBF5E9'); t = ImageDraw.Draw(c)
for i, (n, a, b, *r) in enumerate(L):
    x = m + i * (w + g); t.text((x, 40), a, '#2B1A14', F('u', 66)); t.text((x, 126), b, '#6A4B3C', F('j', 28))
    for f, y in (('1_opening', 190), ('2_date', 190 + h + 190)): c.paste(Image.open(f'{d}/{f}/{n}.png').convert('RGB').resize((w, h), Image.LANCZOS), (x, y))
    for j, s in enumerate(r): t.text((x, 190 + h + 28 + j * 44), s, '#2B1A14', F('j', 33))
c.save(f'{d}/{os.path.basename(os.path.normpath(d))}.png')
