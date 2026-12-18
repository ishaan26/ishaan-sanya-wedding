exec(open('work/edit1.py').read().split("ed('tools/relief.py'")[0])
import re
m=open('src/main.js',encoding='utf8').read()
a=m.index("    if (max > 0 && root.classList"); b=m.index("toy.step(dt);",a)
m=m[:a]+"    let pv; [p, pv] = guide.step(dt); "+m[b:]
a=m.index("if (Math.abs(goal - p) < 1e-6"); b=m.index("draw(dt);",a); m=m[:a]+m[b:]
a=m.index("  const guide = nav("); b=m.index("\n",a); m=m[:a]+"  const guide = nav({ stage, back: $('#back'), next: $('#next'), root, calm });"+m[b:]
open('src/main.js','w',encoding='utf8',newline='').write(m)
ed('src/main.js',[
(", pv = 0;",";"),(" && Math.abs(pv) < .002",""),
(" max = $('#run').offsetHeight - h;\n  };\n  size(true)","\n  };\n  size(true)"),
(" root.classList.remove('locked'); max = $('#run').offsetHeight - h;",""),
("u = 1, max = 0, dpr","u = 1, dpr"),
("if ('scrollRestoration' in history) history.scrollRestoration = 'manual';\nscrollTo(0, 0);\n",""),
("U.time.value - t0)","U.time.value - t0)") if False else ("stage, burst, trail, loud","stage, burst, trail, swiping: () => guide.swiping(), loud"),
])
ed('src/play.js',[("burst, trail, loud","burst, trail, swiping, loud"),("if (!drag) return; const dx","if (!drag || swiping()) return; const dx")])
ed('site/index.html',[
("#run{height:1400vh}.locked #run{height:100%}\n",""),("<div id=\"run\"></div>",""),(":is(#run,#load",":is(#load"),
("touch-action:pan-y;","touch-action:none;"),(".locked,.locked body{overflow:hidden;height:100%}",".locked,.locked body{overflow:hidden;height:100%;overscroll-behavior:none}"),
("then scroll through","then go through"),
])
for f in ['shot','interact','toys','nav']:
    t=open(f'tools/{f}.mjs',encoding='utf8').read()
    t=t.replace("scrollTo(0, p * (document.documentElement.scrollHeight - innerHeight))","invite.jump(p)").replace("+(scrollY / (document.documentElement.scrollHeight - innerHeight)).toFixed(3)","+invite.at().toFixed(3)").replace("(scrollY / (document.documentElement.scrollHeight - innerHeight))","invite.at()").replace("g.evaluate(() => scrollY)","g.evaluate(() => +invite.at().toFixed(3))")
    open(f'tools/{f}.mjs','w',encoding='utf8',newline='').write(t)
# toys: scripted glides measured for speed jumps
t=open('tools/toys.mjs',encoding='utf8').read(); a=t.index("await jump(0); await g.evaluate(() => { window.S"); b=t.index("console.log('progress'")
t=t[:a]+"""await jump(0); await wait(1500); await g.evaluate(() => { window.S = []; let l = performance.now(); const f = n => { S.push([n - l, invite.at(), invite.v()]); l = n; requestAnimationFrame(f); }; requestAnimationFrame(f); });
await c.send('Emulation.setCPUThrottlingRate', { rate: 4 }); const at = [];
for (let i = 0; i < 4; i++) { await drag(340, 640, 340, 480, 6); await touch('touchEnd'); await wait(i ? 3400 : 3400); at.push((await Y()).toFixed(3)); } console.log('one swipe each ->', at.join(' '));
await drag(340, 440, 340, 640, 6); await touch('touchEnd'); await wait(700); await drag(340, 640, 340, 480, 6); await touch('touchEnd'); await wait(3500); console.log('back, then changed mind ->', await Y());
console.log(await g.evaluate(() => { const d = S.map(s => s[0]).slice(3), o = [...d].sort((a, b) => a - b), V = S.map(s => Math.abs(s[2])), top = Math.max(...V); let j = 0; for (let i = 4; i < S.length; i++) j = Math.max(j, Math.abs(S[i][2] - S[i - 1][2]) / Math.max(4, S[i][0])); return `frames ${d.length}, median ${o[o.length >> 1].toFixed(1)} ms, 99% ${o[o.length * .99 | 0].toFixed(1)} ms, worst ${o.at(-1).toFixed(1)} ms | top speed ${top.toFixed(3)}/s, biggest speed change per 16 ms ${(j * 16 / top * 100).toFixed(1)}% of top`; }));
"""+t[b:]
open('tools/toys.mjs','w',encoding='utf8',newline='').write(t)
