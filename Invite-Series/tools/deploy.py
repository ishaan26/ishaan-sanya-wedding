# Puts everything into the folder that goes on ishaan-sanya-wedding.in: python tools/deploy.py, then "vercel deploy --prod" inside ../Invite-Site/deploy
# The first Haldi invite is prepared by its own script; the ivory-look one then takes its place at /haldi/.
import hashlib, json, os, re, shutil, subprocess, sys
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); HS = os.path.join(here, '../Invite-Site'); S, O, HOST = os.path.join(here, 'site'), os.path.join(HS, 'deploy'), 'https://ishaan-sanya-wedding.in'; F = ['vyah', 'bhajan', 'cocktail', 'saant', 'music', 'wedding']; NEW = ['vyah', 'bhajan', 'haldi', 'cocktail', 'saant', 'music', 'wedding'] # in the ivory look: built as site/<name>2, published as /<name>/; the older look stays beside it
F += [f for f in NEW if f not in F]; at = lambda f: f'{S}/{f}2' if f in NEW else f'{S}/{f}'
subprocess.run([sys.executable, os.path.join(HS, 'tools/deploy.py')], check=True)
sha = lambda p: hashlib.sha1(open(p, 'rb').read()).hexdigest()[:8]


def page(src, dst, url, pic, extra=()):
    t = open(src, encoding='utf8').read(); V = sha(os.path.join(os.path.dirname(src), pic)) # a new picture gets a new address, so chat apps fetch it again
    for a, b in [(f'content="{pic}">', f'content="{HOST}{url}{pic}?v={V}"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="An ivory palace invitation"><meta property="og:site_name" content="Ishaan &amp; Sanya"><meta name="twitter:image" content="{HOST}{url}{pic}?v={V}"><meta property="og:url" content="{HOST}{url}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image"><link rel="canonical" href="{HOST}{url}">'), *extra]: assert t.count(a) == 1, (src, a); t = t.replace(a, b)
    open(dst, 'w', encoding='utf8', newline='\n').write(t)


for f in F:
    d = os.path.join(O, f); shutil.rmtree(d, ignore_errors=True); shutil.copytree(at(f), d); page(f'{at(f)}/index.html', f'{d}/index.html', f'/{f}/', 'thumb.jpg', [('src="app.js"', f'src="app.js?v={sha(at(f) + "/app.js")}"')])
shutil.rmtree(os.path.join(O, 'home'), ignore_errors=True); d = os.path.join(O, 'front'); shutil.rmtree(d, ignore_errors=True); shutil.copytree(f'{S}/front', d); page(f'{S}/index.html', f'{O}/index.html', '/', 'front/thumb.jpg') # site/home is the old home page, kept here only
I = ('favicon.ico', 'icon.png', 'apple-touch-icon.png'); [shutil.copy(f'{S}/{n}', O) for n in I]
v = json.load(open(f'{O}/vercel.json')); v['redirects'] = [{'source': '/(.*)', 'has': [{'type': 'host', 'value': 'www.ishaan-sanya-wedding.in'}], 'destination': HOST + '/$1', 'permanent': True}, *[{'source': q, 'destination': '/saant/', 'permanent': False} for q in ('/sant', '/sant/', '/saint', '/saint/')]]; keep = [{'key': 'Cache-Control', 'value': 'public, max-age=86400, stale-while-revalidate=604800'}]
v['headers'] += [{'source': f'/{f}/{k}/(.*)', 'headers': keep} for f in F for k in 'am'] + [{'source': '/front/(.*)', 'headers': keep}]; json.dump(v, open(f'{O}/vercel.json', 'w'), indent=1)
p = f'{O}/404.html'; t = open(p, encoding='utf8').read().replace('<a href="/haldi/">Open the Haldi invitation</a>', '<a href="/">See all invitations</a>'); assert 'href="/"' in t; open(p, 'w', encoding='utf8').write(t)
bad = [os.path.join(r, n) for r, _, N in os.walk(O) for n in N if n not in I and n.endswith(('.py', '.map', '.psd', '.png'))]; assert not bad, bad
print('ready:', ', '.join(['/'] + [f'/{f}/' for f in F]), '|', sum(os.path.getsize(os.path.join(r, n)) for r, _, N in os.walk(O) for n in N) // 1048576, 'MB')
