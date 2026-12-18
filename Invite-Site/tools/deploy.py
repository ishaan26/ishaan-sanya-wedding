# Prepares the folder that goes on ishaan-sanya-wedding.in: python tools/deploy.py, then "vercel deploy --prod" inside deploy/
# Each function gets its own path, so the wedding and cocktail invites can be added beside /haldi later.
import hashlib, json, os, re, shutil

here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SITE, OUT, HOST = os.path.join(here, 'site'), os.path.join(here, 'deploy'), 'https://ishaan-sanya-wedding.in'
dst = os.path.join(OUT, 'haldi')
shutil.copytree(SITE, dst, dirs_exist_ok=True)

t = open(os.path.join(SITE, 'index.html'), encoding='utf8').read()
tag = hashlib.sha1(open(os.path.join(SITE, 'app.js'), 'rb').read()).hexdigest()[:8]
song = hashlib.sha1(open(os.path.join(SITE, 'a/song.mp3'), 'rb').read()).hexdigest()[:8] # a new song gets a new address
t = re.sub(r'<meta name="claude:search"[^>]*>\n?', '', t).replace('<link rel="artifact-thumbnail" href="thumb.jpg">', '')
pairs = [('content="thumb.jpg">', f'content="{HOST}/haldi/thumb.jpg"><meta property="og:url" content="{HOST}/haldi/"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image"><link rel="canonical" href="{HOST}/haldi/">'),
         ('src="app.js"', f'src="app.js?v={tag}"'),
         ('src="a/song.mp3"', f'src="a/song.mp3?v={song}"')]
for a, b in pairs:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
open(os.path.join(dst, 'index.html'), 'w', encoding='utf8', newline='').write(t)

sec = [{'key': 'X-Content-Type-Options', 'value': 'nosniff'}, {'key': 'X-Frame-Options', 'value': 'DENY'}, {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'},
       {'key': 'X-Robots-Tag', 'value': 'noindex'}]
json.dump({'cleanUrls': True, 'trailingSlash': True,
           'redirects': [{'source': '/:path*', 'has': [{'type': 'host', 'value': 'www.ishaan-sanya-wedding.in'}], 'destination': HOST + '/:path*', 'permanent': True},
                         {'source': '/', 'destination': '/haldi/', 'permanent': False}],
           'headers': [{'source': '/(.*)', 'headers': sec}, {'source': '/haldi/a/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=604800'}]}]},
          open(os.path.join(OUT, 'vercel.json'), 'w'), indent=1)
open(os.path.join(OUT, '404.html'), 'w', encoding='utf8').write(
    '<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found</title>'
    '<style>body{margin:0;min-height:100vh;display:grid;place-content:center;gap:20px;text-align:center;background:#5A0F0F;color:#FFF3D4;font:500 19px/1.5 Georgia,serif;padding:24px}a{color:#5A0F0F;background:#FFF3D4;padding:14px 26px;border-radius:99px;text-decoration:none}</style>'
    '<p>This page is not here.</p><a href="/haldi/">Open the Haldi invitation</a></html>')
print('ready', tag)
