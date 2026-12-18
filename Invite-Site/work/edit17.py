read = lambda p: open(p, encoding='utf8', newline='').read()


def ed(p, pairs):
    t = read(p)
    for a, b in pairs:
        assert t.count(a) == 1, (p, t.count(a), a[:90])
        t = t.replace(a, b)
    open(p, 'w', encoding='utf8', newline='').write(t)


# ---- loader: petals are separate layers moved by the compositor, so loading work cannot stall them
t = read('site/index.html')
a = t.index("// marigold loader:")
b = t.index("</script><script src=\"app.js\">")
t = t[:a] + """// marigold loader: 44 petals in three rings open one after another as files arrive. Each opening runs as a CSS transition, off the main thread
{const N=[[18,1.5,'%23D9570F'],[14,1.14,'%23EE8412'],[12,.82,'%23F9B51E']],f=document.getElementById('fl'),bar=document.getElementById('load');let h='';
N.forEach(([n,s,c],r)=>{const u=`url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='-.33 -1.14 .66 .9'%3E%3Cpath d='M0-.3C.2-.5.3-.82.17-1.02C.12-1.1.06-1.03 0-1.12C-.06-1.03-.12-1.1-.17-1.02C-.3-.82-.2-.5 0-.3Z' fill='${c}' stroke='%238A2F08' stroke-width='.012'/%3E%3C/svg%3E")`;for(let i=0;i<n;i++)h+=`<i data-o="${(2-r)*.26+i/n*.4}" style='--a:${(i+r*.5)*360/n}deg;--s:${s}'><b style='background-image:${u}'></b></i>`});f.innerHTML=h;
const P=[...f.children];let goal=.12,v=0,last=performance.now(),done;window.bloomed=new Promise(r=>done=r);window.bloom=x=>goal=Math.max(goal,x);
const go=t=>{const d=Math.min(.05,(t-last)/1000);last=t;v=Math.min(goal,v+Math.max(.25*(goal-v),.5)*d*(goal>v?1:0));bar.setAttribute('aria-valuenow',Math.round(v*100));
for(const e of P)if(!e.className&&v>+e.dataset.o)e.className='on';v>.999?setTimeout(done,450):requestAnimationFrame(go)};requestAnimationFrame(go)}
""" + t[b:]
open('site/index.html', 'w', encoding='utf8', newline='').write(t)
ed('site/index.html', [
    ("#load .p{transform:rotate(var(--a)) scale(var(--k,0))}\n#load .p path{transition:transform 1.5s cubic-bezier(.25,.6,.3,1),opacity 1.25s ease-in-out}\n",
     "#fl{position:absolute;left:50%;top:50%;--q:calc(var(--r)/2)}\n"
     "#fl i,#fl b{position:absolute;width:calc(var(--q)*var(--s)*.66);height:calc(var(--q)*var(--s)*.9);transform-origin:50% calc(var(--q)*var(--s)*1.14)}\n"
     "#fl i{left:calc(var(--q)*var(--s)*-.33);top:calc(var(--q)*var(--s)*-1.14);transform:rotate(calc(var(--a) - 24deg)) scale(0);transition:transform .75s cubic-bezier(.22,.8,.3,1);will-change:transform}\n"
     "#fl i.on{transform:rotate(var(--a)) scale(1)}\n"
     "#fl b{left:0;top:0;background-size:100% 100%;transition:transform 1.5s cubic-bezier(.25,.6,.3,1),opacity 1.25s ease-in-out}\n"),
    (".stamped #load .p path{transform:translateY(-1.5px) rotate(70deg) scale(.5);opacity:0}", ".stamped #fl b{transform:translateY(calc(var(--q)*var(--s)*-1.5)) rotate(70deg) scale(.5);opacity:0}"),
    ("<g id=\"fl\"></g>", ""),
    ("aria-valuemax=\"100\"><svg", "aria-valuemax=\"100\"><div id=\"fl\"></div><svg"),
    ("\n.scene>*{position:absolute", "\nhtml.locked:not(.open) .scene{visibility:hidden!important}\n.scene>*{position:absolute"),
])

# ---- main: no words during the rehearsal, uploads one per frame, and a still camera while a finger is working
ed('src/main.js', [
    ("    words({ cz,", "    if (warm) return;\n    words({ cz,"),
    ("    if (warm) return; if (p > .55)", "    if (p > .55)"),
    ("t.needsUpdate = true; ren.initTexture(t);\n    tex[k] = t; window.bloom?.(++n / names.length);",
     "t.needsUpdate = true; tex[k] = t;\n    await (queue = queue.then(next).then(() => ren.initTexture(t))); window.bloom?.(++n / names.length * .9);"),
    ("tex = {}; let n = 0;", "tex = {}; let n = 0, queue = Promise.resolve(); // one upload per frame keeps the loader moving\n"
     "  const next = () => new Promise(r => { const t = setTimeout(r, 60); requestAnimationFrame(() => { clearTimeout(t); r(); }); });"),
    (", next = () => new Promise(r => { const t = setTimeout(r, 60); requestAnimationFrame(() => { clearTimeout(t); r(); }); });\n  t0 = -50;",
     ";\n  await Promise.all([ren.compileAsync(desk, cam), ren.compileAsync(pal.scene, cam), ren.compileAsync(fx, cam)]);\n  t0 = -50;"),
    ("performance.mark('warmed'); await window.bloomed;", "performance.mark('warmed'); window.bloom?.(1); await window.bloomed;"),
    ("rest = () => { aim.x = aim.y = 0; };", "rest = () => { aim.x = aim.y = 0; }; let still = false;"),
    ("addEventListener('pointermove', e => { aim.x =", "addEventListener('pointermove', e => { if (still || (root.classList.contains('open') && (e.buttons || e.pointerType !== 'mouse'))) return; aim.x ="),
    ("if (e.gamma == null) return;", "if (e.gamma == null || still) return;"),
    ("$('#rub'), root, burst);", "$('#rub'), root, burst, { rub: toy.rub, done: toy.reveal, hold: on => still = on });"),
])

# ---- sound: a soft wet smear that follows the finger, and three bells when the date appears
ed('src/play.js', [
    ("  // where a finger lands,", """  // haldi under a finger: soft filtered noise whose loudness and brightness follow the speed of the rub
  let smear; const smearOn = () => {
    if (smear) return smear; const n = ac.sampleRate * 2, buf = ac.createBuffer(1, n, ac.sampleRate), d = buf.getChannelData(0); let a = 0, b = 0;
    for (let i = 0; i < n; i++) { const w = Math.random() * 2 - 1; a = .97 * a + .03 * w; b = .8 * b + .2 * w; d[i] = (a * 3.2 + b * .55) * (.75 + .25 * Math.sin(i / n * 6.2832 * 23)); }
    const s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = buf; s.loop = true; f.type = 'bandpass'; f.frequency.value = 700; f.Q.value = .6; g.gain.value = 0; s.connect(f).connect(g).connect(ac.destination); s.start(); return smear = { f, g };
  };
  const rub = speed => { if (!on()) return; const { f, g } = smearOn(), t = ac.currentTime, k = clamp(speed); g.gain.cancelScheduledValues(t); g.gain.setTargetAtTime(.12 + .5 * k, t, .03); g.gain.setTargetAtTime(0, t + .07, .07); f.frequency.setTargetAtTime(520 + 900 * k, t, .05); };
  const reveal = () => { if (!on()) return; rub(.8); [0, 2, 4].forEach((n, i) => setTimeout(() => bell(n), 120 + i * 130)); };

  // where a finger lands,"""),
    ("    wake,", "    wake, rub, reveal,"),
])
ed('src/patch.js', [
    ("root, burst) =>", "root, burst, fx) =>"),
    ("btn.disabled = true;", "btn.disabled = true; fx.hold(false); fx.done();"),
    ("    last = [x, y];", "    const now = performance.now(); if (last) fx.rub(Math.hypot(x - a[0], y - a[1]) / Math.max(8, now - when) / 5); when = now;\n    last = [x, y];"),
    ("last = null;\n  im.src", "last = null, when = 0;\n  im.src"),
    ("last = null; rub(e); });", "last = null; fx.hold(true); rub(e); });"),
    ("cv.addEventListener(k, () => last = null);", "cv.addEventListener(k, () => { last = null; fx.hold(false); });"),
])
