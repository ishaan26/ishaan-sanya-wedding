exec(open('work/edit1.py').read().split("ed('tools/relief.py'")[0])
ed('src/world.js',[
("side,curt,swing,time,vel;\nfloat q","side,curt,swing,time,vel,kick,kx,hop;\nfloat q"),
("p.y+=h*abs(vel)*.05;}","p.y+=h*abs(vel)*.05;\n  float n=(uv.x-kx)*2.6;p.x+=h*kick*exp(-n*n);}\n if(hop!=0.){p.y=(p.y+.5)*(1.+hop)-.5;p.x*=1.-hop*.6;}"),
("swing: { value: o.swing || 0 } } });","swing: { value: o.swing || 0 }, kick: { value: 0 }, kx: { value: .5 }, hop: { value: 0 } } });"),
("return sprite(n, [x - pad * k, y - pad * k, pw * k, ph * k], d, hz, o); };","const s = sprite(n, [x - pad * k, y - pad * k, pw * k, ph * k], d, hz, o); if (n !== 'corner') { s.kind = n; s.hz = hz; s.swings = !!o?.swing; } return s; };"),
("uniform float time,mode,bloom,t0,camZ,sh,zoff;","uniform float time,mode,bloom,t0,camZ,sh,zoff,spin;"),
(" }else{ // rangoli rings"," }else if(mode>2.5){ // petals dropped along a finger's path\n  float t=time-a.w;vec3 r=c.xyz+t*vec3(b.z,b.w,b.z)*1.6;p=rot(r)*p*smoothstep(0.,.12,t);mv=vec4(p+vec3(a.x+b.z*t*.35,a.y-.5*t-1.1*t*t,-13.),1.);vA=t>1.5?0.:1.-smoothstep(.7,1.5,t);vL=.85+.3*abs(sin(r.x));\n }else{ // rangoli rings"),
("+time*.022*sign(a.w)","+(time*.022+spin*(.35+.65*smoothstep(13.,4.,a.x)))*sign(a.w)"),
("sh: { value: 0 }, zoff","sh: { value: 0 }, spin: { value: 0 }, zoff"),
])
ed('src/main.js',[
("import { haldiPatch } from './patch.js';","import { haldiPatch } from './patch.js';\nimport { reveal } from './reveal.js';\nimport { toys } from './play.js';"),
("""// scroll score: [progress, camera z]; it nearly rests wherever there is something to read
const KEYS = [[0, H[0]], [.04, H[0]], [.24, H[1]], [.32, H[1] - .9], [.5, H[2]], [.59, H[2] - .9], [.75, H[3]], [.83, H[3] - .9], [.98, H[4]], [1, H[4]]];
const camZ = x => { for (let i = 1; i < KEYS.length; i++) if (x <= KEYS[i][0]) { const [a, b] = KEYS[i - 1], [c, d] = KEYS[i], k = (x - a) / (c - a); return mix(b, d, Math.abs(d - b) < 2 ? k : Wd.soft(0, 1, k)); } return H[4]; };""",
"""// scroll score: [progress, camera z, speed]. One continuous curve: it drifts where there is something to read and never stops dead
const KEYS = [[0, H[0], -30], [.22, H[1], -18], [.31, H[1] - 1.6, -18], [.49, H[2], -18], [.58, H[2] - 1.6, -18], [.74, H[3], -18], [.82, H[3] - 1.6, -18], [.97, H[4], 0], [1, H[4], 0]];
const camZ = x => { for (let i = 1; i < KEYS.length; i++) if (x <= KEYS[i][0]) { const [a, b, m] = KEYS[i - 1], [c, d, n] = KEYS[i], l = c - a, k = (x - a) / l, e = k * k * (3 - 2 * k); return b + (d - b) * e + l * (m * k * (1 - k) * (1 - k) - n * k * k * (1 - k)); } return H[4]; };"""),
("fx.add(...bursts);","const TN = 40, trailM = Wd.petals(tex.petals, Wd.burstRows(TN).map(([, b, c]) => [[0, 0, 0, -99], [b[0] * .8, b[1], b[2], b[3]], c]), { mode: { value: 3 } }, 3);\n  fx.add(...bursts, trailM);"),
("let w = 0, h = 0, u = 1, dpr","let w = 0, h = 0, u = 1, max = 0, dpr"),
("for (const m of [fall, ...bursts]) m.u.view.value.set(ty * cam.aspect, ty);","for (const m of [fall, trailM, ...bursts]) m.u.view.value.set(ty * cam.aspect, ty); max = $('#run').offsetHeight - h;"),
("  stage.addEventListener('click', e => { if (root.classList.contains('open') && !e.target.closest('a,button,canvas.paste')) burst(e.clientX, e.clientY); });",
"""  let ti8 = 0; const ta = trailM.geometry.attributes.a, trail = (x, y) => { if (calm || !root.classList.contains('open')) return; const r = stage.getBoundingClientRect(), v = trailM.u.view.value, i = ti8++ % TN; ta.setXYZW(i, ((x - r.left) / w * 2 - 1) * v.x * 13, (1 - (y - r.top) / h * 2) * v.y * 13, 0, U.time.value); ta.needsUpdate = true; };
  const toy = toys({ pal, rings, cam, view: fall.u.view.value, stage, burst, trail, loud: () => !song.paused, calm });
  stage.addEventListener('click', e => { if (root.classList.contains('open') && !e.target.closest('a,button,canvas.paste') && !toy.tap(e.clientX, e.clientY)) burst(e.clientX, e.clientY); });
  for (const b of $$('.cap')) b.onclick = () => { toy.poke(b.dataset.toy); b.classList.add('done'); };"""),
("start(); root.classList.add('broken');","start(); toy.wake(); root.classList.add('broken');"),
("root.classList.add('open'); root.classList.remove('locked');","root.classList.add('open'); root.classList.remove('locked'); max = $('#run').offsetHeight - h;"),
("const scenes = $$('.scene').map((el, i) => ({ el, z: H[i + 1] - D, on: [.19, .45, .7, .915][i], live: true })), v3","const words = reveal($$('.scene')), v3"),
("Wd.soft(.004, .155, p)","Wd.soft(.004, .14, p)"),
("pal.cur[1].u.curt.value = Wd.soft(.37, .485, p);","pal.cur[1].u.curt.value = Wd.soft(.315, .47, p);"),
("Wd.soft(.63, .745, p) ** 1.4 * 13","Wd.soft(.58, .725, p) ** 1.4 * 13"),("Wd.soft(.868, .972, p) ** 1.4 * 13","Wd.soft(.82, .955, p) ** 1.4 * 13"),
("p <= .37 ?","p <= .315 ?"),("p > .868;","p > .82;"),("Wd.soft(.885, .998, p)","Wd.soft(.85, .995, p)"),
("""    for (const s of scenes) {
      const sc = D / Math.max(.5, cz - s.z), a = ss(.66, .88, sc) * (1 - ss(1.05, 1.2, sc)), live = a > .01;
      if (live || s.live) { const t = s.el.style; t.opacity = a; t.visibility = live ? 'visible' : 'hidden'; t.transform = `translate(${-cam.position.x * 100 * u * sc}px,${cam.position.y * 100 * u * sc}px) scale(${sc})`; s.el.inert = a < .6; }
      s.live = live; s.el.classList.toggle('on', p > s.on);
    }
    if (p > .59) wipe(); root""","""    words({ cz, cx: cam.position.x, cy: cam.position.y, u, doors: open, curt: pal.cur[0].u.curt.value, h2, h3 });
    if (warm) return; if (p > .572) wipe(); root"""),
("let prev = performance.now(), slow = 0, fr = 0, landed = false;","let prev = performance.now(), slow = 0, fr = 0, landed = false, pv = 0;"),
("if (slow / fr > 21) {","if (slow / fr > 21 && Math.abs(pv) < .002) {"),
("if (++fr === 70)","if (++fr >= 70)"),
("""    const max = root.scrollHeight - innerHeight, goal =""","""    const goal ="""),
("const was = p; p += (goal - p) * (1 - Math.exp(-dt * (calm ? 40 : 4.2))); const sp = calm || !dt ? 0 : clamp((p - was) / dt * 9, -1, 1);","// a critically damped spring: every swipe changes the speed gradually, never in a jolt\n    const om = calm ? 40 : 7, n = Math.max(1, Math.ceil(dt / .006)), q = dt / n; for (let i = 0; i < n; i++) { pv += (om * om * (goal - p) - 2 * om * pv) * q; p += pv * q; } p = clamp(p); toy.step(dt); const sp = calm ? 0 : clamp(pv * 9, -1, 1);"),
("if (Math.abs(goal - p) < 1e-5) p = goal;","if (Math.abs(goal - p) < 1e-6 && Math.abs(pv) < 1e-5) { p = goal; pv = 0; }"),
("  draw(0); await window.bloomed; draw(0); ren.compile(desk, cam);","""  // rehearse every scene behind the loader so nothing is drawn for the first time while scrolling, and pick a sharpness this phone can hold
  warm = true; const gl = ren.getContext(), px1 = new Uint8Array(4), tm = [], next = () => new Promise(r => { const t = setTimeout(r, 60); requestAnimationFrame(() => { clearTimeout(t); r(); }); });
  t0 = -50; for (const q of [.02, .1, .2, .38, .5, .64, .75, .88, 1]) for (let i = 0; i < 2; i++) { await next(); p = q; const a = performance.now(); draw(0); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px1); if (i) tm.push(performance.now() - a); }
  tm.sort((a, b) => a - b); const heavy = tm[6]; if (dpr > 1.25 && heavy > 13) { dpr = heavy > 22 ? 1.25 : 1.5; size(true); }
  t0 = null; p = 0; warm = false; draw(0); await window.bloomed; draw(0); ren.compile(desk, cam);"""),
("let t0 = null, ti = null, p = 0;","let t0 = null, ti = null, p = 0, warm = false;"),
])
ed('site/index.html',[
("opacity:0;visibility:hidden;pointer-events:none;text-align:center}","opacity:0;visibility:hidden;pointer-events:none;text-align:center;will-change:transform}"),
("clip-path:inset(-10% -10% 100%);transform:translateY(calc(var(--u)*70));transition:clip-path 1.5s var(--ease),transform 1.6s var(--ease),opacity .9s var(--ease);transition-delay:calc(var(--i,0)*130ms)}\n.scene.on>*{clip-path:inset(-10% -10% -25%);transform:none}\n","transition:opacity .9s var(--ease),transform 1.5s var(--ease)}\n"),
(".wiped .scene.on canvas.paste",".wiped canvas.paste"),
("\n#seal{position:absolute","""
/* small invitations to play; each is also a real button */
.cap{left:50%!important;right:auto!important;translate:-50% 0;border:0;background:none;font:500 calc(var(--u)*40)/1.2 J,sans-serif;letter-spacing:.04em;color:var(--rust);min-height:44px;padding:0 18px;white-space:nowrap;cursor:pointer;touch-action:manipulation}
.cap:active{scale:.95}
.cap svg{display:inline-block;width:1em;height:1em;vertical-align:-.14em;margin-right:.4em;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}

#seal{position:absolute"""),
("<span>Ishaan’s</span>Haldi</h1>\n","<span>Ishaan’s</span>Haldi</h1>\n <button class=\"cap\" data-toy=\"urli\" style=\"--y:1140\">Tap the flowers</button>\n"),
("<small>sec</small></div></div>\n","<small>sec</small></div></div>\n <button class=\"cap\" data-toy=\"dhol\" style=\"--y:1290\">Tap the dhol</button>\n"),
("5 February 2027</p>\n</section>\n<button id=\"seal\"","5 February 2027</p>\n <button class=\"cap\" data-toy=\"rangoli\" style=\"--y:1232\">Spin the rangoli</button>\n</section>\n<button id=\"seal\""),
(".paste,#rub){display:none}",".paste,#rub,.cap){display:none}"),
(".scene>*{position:static;clip-path:none;",".scene>*{position:static;clip-path:none!important;"),
])
