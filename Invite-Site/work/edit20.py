p='site/index.html'; t=open(p,encoding='utf8',newline='').read()
for a,b in [("--q:calc(var(--r)/2)}\n","--q:calc(var(--r)/2);animation:turn 40s linear infinite}\n@keyframes turn{to{transform:rotate(1turn)}}\n.ready #fl{animation:none}\n"),
 ("{transition-duration:.01s!important;transition-delay:0s!important}","{transition-duration:.01s!important;transition-delay:0s!important;animation:none!important}")]:
    assert t.count(a)==1,a; t=t.replace(a,b)
open(p,'w',encoding='utf8',newline='').write(t)
p='tools/loader.mjs'; t=open(p,encoding='utf8').read()
t=t.replace("const d = stamp.slice(1).map((x, i) => x - stamp[i]).sort((a, b) => b - a);","const all = stamp.slice(1).map((x, i) => [x - stamp[i], stamp[i] - stamp[0]]).sort((a, b) => b[0] - a[0]), d = all.map(x => x[0]); console.log('when', all.slice(0, 4).map(x => x[1] | 0).join(' '));")
open(p,'w',encoding='utf8').write(t)
