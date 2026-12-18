# python tools/stack.py <work folder> <out.png> : every scene put back together at rest, as a tall phone sees it
import sys, json
from PIL import Image
w, out = sys.argv[1:3]; k = .5; X0, Y0, W, H = 0, -210, 1080, 2340; c = Image.new('RGB', (int(W * k) * 6 + 50, int(H * k)))
def put(n, L, hide=()):
    if not __import__('os').path.exists(f'{w}/{L}.json'): return
    m = json.load(open(f'{w}/{L}.json'))['layers']; im = Image.new('RGBA', (int(W * k), int(H * k)))
    for a, v in sorted(m.items(), key=lambda q: -(q[1]['d'] or 33)):
        if any(a.endswith(h) for h in hide): continue
        x, y, ww, hh = v['r']; p = Image.open(f'{w}/{a}.png').convert('RGBA').resize((max(1, round(ww * k)), max(1, round(hh * k)))); t = Image.new('RGBA', im.size); t.paste(p, (round((x - X0) * k), round((y - Y0) * k))); im = Image.alpha_composite(im, t)
    c.paste(im.convert('RGB'), (n * (int(W * k) + 10), 0))
put(0, 'door'); put(1, 'a'); put(2, 'b', ('1', 'date', 'time')); put(3, 'b', ('ring0', 'ask')); put(4, 'c'); put(5, 'd'); c.save(out)
