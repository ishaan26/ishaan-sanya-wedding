import * as T from 'three';
import F from './functions.js';
import * as Wd from './world.js';
import * as Cv from './covers.js';
import { nav } from './nav.js';
import { leave } from './leave.js';
import { sound } from './sound.js';
import { toys } from './toys.js';
import { drawn, stretchy, path } from './squircle.js';

const { D, HZ, GAP, BACK, clamp, ss, soft, U } = Wd, $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const root = document.documentElement, fn = F[document.body.dataset.fn], data = JSON.parse($('#data').textContent), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
$('#map').href = fn.map; $('#cal').href = fn.calendar;

// countdown
const cd = $$('#count b'), tick = () => { const now = Date.now(); if (now >= fn.t0) { $('#count').innerHTML = `<p>${now < fn.t1 ? (fn.allday ? 'Today' : 'Happening now') : 'Thank you for celebrating with us'}</p>`; return clearInterval(clock); } let s = Math.max(0, (Date.parse(fn.start) - Date.now()) / 1000 | 0);[86400, 3600, 60, 1].forEach((n, i) => { cd[i].textContent = String(s / n | 0).padStart(2, '0'); s %= n; }); };
const clock = setInterval(tick, 1000); tick();

// music: starts with the tap on the lotus, pauses when the page is hidden
const song = $('#song'), play = $('#play'), start = () => song.play().catch(() => { });
const label = () => { const on = !song.paused; play.setAttribute('aria-pressed', on); play.setAttribute('aria-label', on ? 'Pause the music' : 'Play the music'); };
let sung = false; const sing = e => { if (!sung && !document.hidden && !e?.target.closest?.('#play,#home')) start(); }; song.addEventListener('play', () => sung = true); for (const k of ['mousedown', 'touchend', 'click', 'keydown']) addEventListener(k, sing, { passive: true }); // the song plays from the start where the browser allows it, otherwise from the first touch
song.addEventListener('play', label); song.addEventListener('pause', label); play.onclick = () => song.paused ? start() : song.pause();
let was = false; document.addEventListener('visibilitychange', () => { if (document.hidden) { was = !song.paused; song.pause(); } else if (was) start(); });

leave(song, fn.bg, calm); stretchy('.nav button'); drawn('.btn,#home,#play,.tip span,#from');

// weak connections: try each file three times
const get = async (u, n = 3) => { try { const r = await fetch(u); if (!r.ok) throw Error('ERR-ASSET-' + u); return r; } catch (e) { if (n < 2) throw e; await new Promise(r => setTimeout(r, 700)); return get(u, n - 1); } };
const RINGS = [[56, 478, 46, [6, 5]], [44, 536, 100, [0, 2], 1], [40, 612, 88, [4, 5]], [44, 694, 132, [9], 1], [24, 776, 128, [10, 7]], [48, 868, 128, [1, 2], 1], [52, 958, 104, [5, 4]], [52, 1060, 140, [9, 0], 1], [44, 1165, 130, [8, 4]], [60, 1280, 140, [11, 2], 1]];
const STOPS = [0, 1 / 3, 2 / 3, 1];
// layers that melt away as you reach them, instead of hitting the camera: [gone, full] distance
const NEAR = { a_words: [19, 24.6], b_ask: [22.4, 26], b_date: [22.4, 26], b_time: [23, 26.7], c_words: [22, 25.4], a_music: fn.music || [4, 8], b_ring0: [8, 14], a_lamps: [5, 9], c_lamps: [5, 9], b_lotus: [6, 11], a_mandap: [4, 8], a_pots: [4, 8], c_pots: [4, 8], a_curtain: [4, 8], c_mandap: [4, 8], c_bank: [4, 8], a_roses: [4, 8], a_toran: [4, 8], b_shade0: [8, 14], b_shade1: [8, 14], c_curtain: [4, 8], b_parat: [6, 11], b_corner: [6, 11], b_mala0: [8, 14], b_mala1: [8, 14], b_arm: [12, 19], b_bars: [14, 20], b_bits: fn.bits, b_bitsh: fn.bits };

const phone = Math.min(innerWidth, innerHeight) < 600, held = () => { try { return Math.max(1, +localStorage.dots || 2); } catch { return 2; } }; // how sharply this phone managed to draw last time

const run = async () => {
  const ren = new T.WebGLRenderer({ canvas: $('#gl'), antialias: devicePixelRatio < 1.5, powerPreference: 'high-performance' }); ren.autoClear = false; ren.setClearColor(fn.bg, 1); ren.outputColorSpace = T.LinearSRGBColorSpace;
  const names = [...Object.keys(data.layers), 'petals'], tex = {}; let n = 0, queue = Promise.resolve(); // one upload per frame keeps the loader moving
  const next = () => new Promise(r => { const t = setTimeout(r, 60); requestAnimationFrame(() => { clearTimeout(t); r(); }); });
  await Promise.all([document.fonts.ready, ...names.map(async k => {
    const im = new Image; im.src = URL.createObjectURL(await (await get(`${phone ? 'm' : 'a'}/${k}.webp?v=${data.v}`)).blob()); await im.decode();
    const t = new T.Texture(im); t.colorSpace = T.NoColorSpace; t.premultiplyAlpha = true; t.anisotropy = 4; t.needsUpdate = true; tex[k] = t;
    await (queue = queue.then(next).then(() => ren.initTexture(t))); window.bloom?.(++n / names.length * .92);
  })]);

  const cam = new T.PerspectiveCamera(40, .5, .2, 160), W = Wd.build(tex, data, fn.round), fx = new T.Scene(), { by, lamps } = W, L3 = data.layers;
  // what the invite is wrapped in stands in front of a camera that never moves; the palace doors stand in the scene itself
  const fcam = new T.PerspectiveCamera(40, .5, .2, 60), front = new T.Scene(), door = fn.cover === 'doors' ? Wd.doors(tex.door, L3.door.r, fn.edge) : Cv.covers[fn.cover](tex, L3, fn), veil = fn.cover === 'leaves' || fn.cover === 'drapes' ? door : fn.moves.some(m => m[0] === 'velvet') ? Cv.velvet(tex, L3) : null, J = Cv.joiner(tex, fn.bg, data.mala);
  if (fn.cover === 'doors') W.scene.add(door.g); else { door.g.position.z = -D; front.add(door.g); } if (veil && veil !== door) { veil.g.position.z = -D; front.add(veil.g); }
  const leaf = by.c_leaf && Wd.leaf(tex.c_leaf, L3.c_leaf, HZ.c); if (leaf) { W.scene.remove(by.c_leaf); W.all.splice(W.all.indexOf(by.c_leaf), 1); W.scene.add(leaf.g); }
  const inner = fn.near && Cv.inner(tex, L3, 28.6, 0); if (inner) W.scene.add(inner.g); const glints = W.all.filter(m => /_gl\d/.test(m.n));
  const fall = Wd.petals(tex.petals, Wd.fallRows(innerWidth < 700 ? 26 : 32), {}, 1), bursts = [0, 1, 2, 3].map(() => Wd.petals(tex.petals, Wd.burstRows(44), { mode: 1 }, 2)), TN = 40;
  const trailM = Wd.petals(tex.petals, Wd.burstRows(TN).map(([, b, c]) => [[0, 0, 0, -99], [b[0] * .8, b[1], b[2], b[3]], c]), { mode: 3 }, 3); fx.add(...bursts, trailM); if (!calm) fx.add(fall);
  const rows = Wd.ringRows(fn.rings || RINGS), zr = HZ.d - 26.45, rings = fn.end !== 'petals' ? [] : [1, 0].map(sh => Wd.petals(tex.petals, rows, { mode: 2, sh, zoff: zr }, 500 + zr * 4 + (1 - sh) * .05)); if (rings.length) W.scene.add(...rings);

  // the stage is a phone-shaped window; design px map to --u
  const stage = $('#stage'); const wide = matchMedia('(min-aspect-ratio:1/1) and (min-width:900px) and (min-height:560px)'); let w = 0, h = 0, u = 1, sh = 0, dpr = Math.min(devicePixelRatio || 1, 2, held()), sw = 0;
  const size = force => {
    const iw = innerWidth, V = innerHeight; if (force !== true && iw === sw && V <= sh && sh - V < 130) return; // ignore a browser bar sliding in and out
    sw = iw; sh = V; const m = wide.matches ? Math.round(V * .075) : 0; h = V - 2 * m; w = Math.min(iw, Math.round(h * .64)); u = Math.min(w / 1080, h / 1920); stage.style.cssText = `width:${w}px;height:${h}px;--u:${u}px` + (m ? `;top:${m}px;clip-path:path("${path(w, h, h * .024)}")` : ''); // on a wide screen the card stands inside its floral border
    ren.setPixelRatio(dpr); ren.setSize(w, h, false); cam.aspect = w / h; const ty = Math.max(9.6, 5.4 / cam.aspect) / D; cam.fov = 2 * Math.atan(ty) * 180 / Math.PI; cam.updateProjectionMatrix();
    fcam.aspect = cam.aspect; fcam.fov = cam.fov; fcam.updateProjectionMatrix(); { const s = ren.getDrawingBufferSize(new T.Vector2()); const k = phone ? .75 : 1; J.size(Math.round(s.x * k), Math.round(s.y * k)); }
    for (const m of [fall, trailM, ...bursts]) m.u.view.value.set(ty * cam.aspect, ty);
  };
  size(true); addEventListener('resize', size); const view = fall.u.view.value;

  // the scene leans gently with the mouse or the phone, never with a finger
  const tilt = { x: 0, y: 0 }, aim = { x: 0, y: 0 };
  addEventListener('pointermove', e => { if (e.pointerType !== 'mouse') return; aim.x = clamp(e.clientX / innerWidth * 2 - 1, -1, 1); aim.y = clamp(e.clientY / innerHeight * 2 - 1, -1, 1); }, { passive: true });
  let g0 = null; addEventListener('deviceorientation', e => { if (e.gamma == null) return; g0 ??= [e.gamma, e.beta]; g0[0] += (e.gamma - g0[0]) * .01; g0[1] += (e.beta - g0[1]) * .01; aim.x = clamp((e.gamma - g0[0]) / 18, -1, 1); aim.y = clamp((e.beta - g0[1]) / 18, -1, 1); });
  const scr = (x, y) => { const r = stage.getBoundingClientRect(); return [(x - r.left) / r.width * 2 - 1, 1 - (y - r.top) / r.height * 2]; };
  let bi = 0, ti = 0; const burst = (x, y, d = 13) => { if (calm) return; const m = bursts[bi++ % 4], [a, b] = scr(x, y); m.u.at.value.set(a * view.x * d, b * view.y * d, -d); m.u.t0.value = U.time.value; };
  const ta = trailM.geometry.attributes.a, trail = (x, y) => { if (calm) return; const [a, b] = scr(x, y); ta.setXYZW(ti++ % TN, a * view.x * 13, b * view.y * 13, 0, U.time.value); ta.needsUpdate = true; };
  const middle = y => { const r = stage.getBoundingClientRect(); return [r.left + w / 2, r.top + h * y]; };

  const snd = sound(() => !song.paused); let t0 = null, p = 0, warm = false;

  // the date is made by touch: lamps catch from the one you lit, laddoos drop where they belong, flowers fly in, a needle drops, two garlands meet
  const ring = lamps.b_ring0, N = ring ? ring.rows.length : 20; let litAt = null, from = 0, lit = 0, rung = 0, want = 0, last = 0;
  const order = i => Math.min((i - from + N) % N, (from - i + N) % N) / Math.floor(N / 2);
  const kindle = (i = 0, x, y) => {
    if (lit === 1) return; last = U.time.value; want = Math.min(1, want + 1 / fn.taps); snd.wake(); if (litAt != null) return; from = i; litAt = last; if (ring) by.b_ring0.u.ang.value = Math.PI / 2 + i / N * 2 * Math.PI; else if (fn.id === 'music') snd.needle();
    if (fn.fly) { const [a, b] = x == null ? [0, -.75] : scr(x, y); for (const n of ['b_bits', 'b_bitsh']) by[n].u.from.value.set(a * view.x * D * 100, b * view.y * D * 100); }
  };
  const aarti = dt => {
    if (litAt == null || lit === 1) return; if (want < 1 && U.time.value - last > 1.2) want = 1; lit = Math.min(want, lit + dt / (calm ? .2 : fn.secs)); if (lit > .9999) lit = 1;
    if (lit < 1 && lit * 1.16 * (N >> 1) >= rung && rung <= N >> 1) snd[fn.note](rung++ * (ring ? 2 : 1));
    if (lit === 1 && !root.classList.contains('wiped')) { root.classList.add('wiped'); $('#light').disabled = true; $('#light').textContent = fn.spoken; snd.temple(...fn.done); burst(...middle(.44), 16); }
  };
  const guide = nav({ stage, back: $('#back'), next: $('#next'), root, calm, stops: STOPS, gate: { label: fn.label, shut: s => litAt == null && Math.abs(s - STOPS[1]) < 1e-6, open: () => kindle() } });
  $('#light').onclick = e => { if (e.detail === 0) kindle(); }; // keyboard and screen readers
  const toy = toys({ W, cam, view, scr, stage, root, rings, guide, snd, burst, trail, kindle, N, dark: () => ring ? litAt == null : lit < 1, calm, boom: i => fw[i] && (fw[i].t = U.time.value), fn });

  $('#seal').onclick = () => {
    if (t0 != null) return; t0 = U.time.value; start(); snd.wake(); root.classList.add('broken'); setTimeout(() => snd.temple(392, .2), 60); burst(...middle(.5), 22);
    setTimeout(() => { root.classList.add('open'); $('#hint').focus({ preventScroll: true }); }, calm ? 500 : (fn.secs0 || 3.7) * 1e3);
  };

  const fw = W.all.filter(m => m.fw != null), box = (...n) => n.filter(k => data.layers[k]).map(k => { const [x, y, w, h] = data.layers[k].r; return [x, y, x + w, y + h]; }); fw.forEach((m, i) => m.t = -i * 1.3); const holes = W.all.filter(m => m.s === 'b' && m.hole);
  const venue = $('#venue'); let vis = null;
  const WORDS = [box('a_words'), fn.keep ? [...fn.keep, ...box('b_time')] : box('b_date', 'b_time'), [[190, box('c_words')[0][1], 890, 1160]], box('d_words')]; // design px kept clear of loose petals at each stop
  // each section fades by its own distance; words are only ever whole or gone
  const place = (cz, vis, ox = 0, oy = 0, still) => {
    cam.position.set(tx + ox, ty + oy, cz); cam.updateMatrixWorld();
    for (const m of W.all) {
      const d = cz - HZ[m.s] + m.d, f = NEAR[m.n]; let a = f ? ss(f[0], f[1], still ? m.d : d) : 1;
      if (m.n === 'b_ask') a *= 1 - ss(0, .3, lit); if (m.n === 'b_date') a *= ss(.62, .95, lit); if (m.n === 'b_time') a *= ss(.8, 1, lit); if (say !== 1 && (m.soft ??= /words|date|time|ask/.test(m.n))) a *= say; if (m.glow != null) a *= m.glow; if (m.lamp != null) a *= m.lamp;
      m.fade = m.u.alpha.value = a; if (m.soft ??= /words|date|time|ask/.test(m.n)) m.u.blur && (m.u.blur.value = calm ? 0 : 1 - a); m.visible = !!vis[m.s] && a > .004 && d > (m.floor ? 5 : .4);
    }
    if (leaf) leaf.g.visible = !!vis.c; for (const m of rings) { m.visible = !!vis.d; m.u.bloom.value = soft(.80, 1, p); } W.drift(cz, vis);
  };
  const shoot = (...a) => { const to = a.pop(); place(...a); ren.setRenderTarget(to); ren.clear(); ren.render(W.scene, cam); ren.setRenderTarget(null); }, AB = 'abcd', PUSH = 1.5;
  let tx = 0, ty = 0, say = 1; // say: how much of the lettering is there while two scenes are joined
  const draw = dt => {
    const k = 1 - Math.exp(-dt * 5); tilt.x += (aim.x - tilt.x) * k; tilt.y += (aim.y - tilt.y) * k; const now = U.time.value;
    const o = t0 == null ? 0 : (now - t0) * (calm ? 9 : 1), far0 = fn.near ? 1 - ss(3.5, 6.2, o) : 0, back = fn.near ? fn.near[0] * far0 + .9 * (1 - soft(.6, 3.6, o)) * far0 : BACK * (1 - ss(.7, 3.9, o)), ease = 1 - Math.abs(back) / (fn.near ? -fn.near[0] : BACK) * .8, cz = -p * GAP * 3 + back;
    tx = tilt.x * .7 * ease; ty = -tilt.y * .45 * ease + (fn.near ? fn.near[1] * far0 : 0); fall.u.camZ.value = cz; const near = Math.round(p * 3), clear = ss(fn.near ? 4.2 : 1.6, fn.near ? 5 : 3, o) * (1 - ss(.05, .16, Math.abs(p - STOPS[near])));
    for (const m of [fall, trailM, ...bursts]) { m.u.clear.value = clear; m.u.word.value.forEach((v, i) => { const q = WORDS[near][i]; if (q) v.set(((q[0] + q[2]) / 2 - 540) / 100 / (D * view.x), (960 - (q[1] + q[3]) / 2) / 100 / (D * view.y), (q[2] - q[0]) / 200 / (D * view.x), (q[3] - q[1]) / 200 / (D * view.y)); else v.set(9, 9, 0, 0); }); }
    const i = Math.min(2, Math.floor(p * 3 + 1e-6)), q = clamp(p * 3 - i), mv = fn.moves[i], open = fn.cover === 'doors' ? soft(.35, 3.1, o) : clamp((o - .12) / 3.5), shut = mv[0] === 'leaves' || mv[0] === 'velvet';
    if (veil && veil !== door) veil.g.visible = false; door.lone?.(open >= 1); door.open(open); aarti(dt);
    inner?.open(soft(3.5, 5.6, o)); if (inner && i > 0) inner.g.visible = false;
    for (const [j, m] of glints.entries()) { const t = o - [2.35, 2.85, 3.2][j], c = t < 2.6 ? t : (t - 2.6) % 5.2, s = calm ? .5 : t < 0 ? 0 : ss(0, .28, c) * (1 - ss(.3, 1.25, c)) * (t < 2.6 ? 1 : .7); m.glow = s; m.scale.set(m.sx * (.25 + .75 * s), m.sy * (.25 + .75 * s), 1); m.rotation.z = .5 * (c - .3); }
    for (const m of holes) if (m.u.mapB.value) m.u.lit.value = ss(0, 1, lit); if (ring) by.b_ring0.u.lit.value = lit;
    for (const n of ['b_bits', 'b_bitsh', 'b_bars']) if (by[n]) by[n].u.lit.value = lit;
    if (by.b_mala0) { const e = 1 - ss(0, .8, lit), k = e * 5.5; by.b_mala0.position.x = by.b_mala0.x0 - k; by.b_mala1.position.x = by.b_mala1.x0 + k; by.b_mala0.rotation.z = e * .1; by.b_mala1.rotation.z = -e * .1; if (by.b_shade0) for (const [i, s] of [-1, 1].entries()) { const m = by[`b_shade${i}`]; m.position.x = m.x0 + s * k; m.rotation.z = -s * e * .1; } }
    if (by.b_arm) { const m = by.b_arm, q = m.d / D / 100, X = 445 * q, Y = 615 * q, a = .5 * (1 - ss(0, .4, lit)), x = m.x0 - X, y = m.y0 - Y; m.rotation.z = a; m.position.x = X + x * Math.cos(a) - y * Math.sin(a); m.position.y = Y + x * Math.sin(a) + y * Math.cos(a); }
    for (const [i, m] of fw.entries()) { let t = now - m.t; if (calm) t = 1; else if (t > 4.6 + (i % 3) * .9) { m.t = now; t = 0; } const e = 1 - Math.exp(-t * 3.2); m.scale.set(m.sx * (.12 + .88 * e), m.sy * (.12 + .88 * e), 1); m.position.y = m.y0 - .05 * t * t; m.glow = ss(0, .12, t) * (1 - ss(1.5, 3.2, t)); }
    if (fn.end === 'swing') { const a = calm ? 0 : .011 * Math.sin(now * .85) + .05 * toy.nudge(); for (const n of ['d_disc', 'd_words']) { const m = by[n], t = 13 * m.d / D, y = m.y0 - t; m.rotation.z = a; m.position.x = m.x0 * Math.cos(a) - y * Math.sin(a); m.position.y = t + m.x0 * Math.sin(a) + y * Math.cos(a); } } // it hangs from above
    if (fn.end === 'bulbs') for (const [j, n] of ['d_tw0', 'd_tw1'].entries()) by[n].lamp = calm ? 1 : clamp(.62 + .38 * Math.sin(now * 2.6 + j * Math.PI) + Math.abs(toy.nudge()));
    for (const L of Object.values(lamps)) if (L.visible || warm) {
      const r = L === ring; L.rows.forEach((_, i) => { const z = L.puff[i] *= Math.exp(-dt * 3.2), l = !r ? 1 : litAt == null ? 0 : ss(0, .12, lit * 1.16 - order(i) * .98); L.b.setX(i, l); L.b.setZ(i, z + (r && l < 1 ? .8 * (1 - l) : 0)); }); L.b.needsUpdate = true;
    }
    // ---- one section gives way to the next
    const A = AB[i], B = AB[i + 1], hole = mv[0] === 'hole', H = hole ? [soft(.225, .90, q) ** 1.7 * 12, soft(.116, .86, q) ** 1.6 * 9, soft(.205, .895, q) ** 1.7 * 12.5][i] : 0; let cl = cz; // cl: the camera's place in the section that carries the buttons
    by.a_sky.u.hole.value = i === 0 ? H : 0; if (by.c_sky) by.c_sky.u.hole.value = i === 2 ? H : 0; leaf?.open(mv[0] === 'door' ? soft(0, .46, q) : 0); for (const m of holes) m.u.hole.value = i === 1 ? H : 0; W.cuts.a.z = W.cuts.c.z = 0;
    if (hole && i !== 1 && H > 0) { // where that opening falls on the screen, a touch outside its gold edge
      const m = i ? by.c_sky : by.a_sky, d = Math.max(.1, cz - m.position.z), q = ren.getPixelRatio() * h / 2 / (view.y * d), v = m.u.mid.value, cy = m.position.y + (v.y - .5) * m.scale.y;
      W.cuts[A].set(w * ren.getPixelRatio() / 2 + (m.position.x + (v.x - .5) * m.scale.x - tx) * q, h * ren.getPixelRatio() / 2 + (cy - ty) * q, (H + .2) * q, 0);
    }
    ren.clear();
    if (hole || q < 1e-5 || q > 1 - 1e-5) { place(cz, q > 1 - 1e-5 ? { [B]: 1 } : { [A]: 1, [B]: H > 0 }); ren.render(W.scene, cam); }
    else if (shut) { // something closes over this section and opens on the next
      const first = q < .5; cl = first ? HZ[A] - q * 2 * PUSH : HZ[B] + (2 - q * 2) * PUSH; place(cl, { [first ? A : B]: 1 }, 0, 0, true); ren.render(W.scene, cam); veil.open(first ? 1 - q * 2 : q * 2 - 1);
    } else if (mv[0] === 'door') { // the door at home opens and you walk in: the next scene is drawn first, then the wall with its doorway over it
      const e = soft(.14, 1, q) ** 1.25; place(HZ[B] + (1 - e) * 9, { [B]: 1 }, 0, 0, true); ren.render(W.scene, cam); place(HZ[A] - e * 26.2, { [A]: 1 }, 0, -3.5 * soft(.05, .6, q)); ren.render(W.scene, cam); cl = HZ[A];
    } else { // both are drawn, then joined
      const [x, y] = mv[0] === 'cloth' ? mv.slice(1).map(v => v * 1.3) : [0, 0], e = q * q * (3 - 2 * q), cut = mv[0] === 'hoop' || mv[0] === 'facets'; if (cut) say = 1 - ss(0, .13, q); shoot(HZ[A] - e * PUSH, { [A]: 1 }, -x * e, -y * e, true, J.A); cl = HZ[B] + (1 - e) * PUSH; if (cut) say = ss(.84, 1, q); shoot(cl, { [B]: 1 }, x * (1 - e), y * (1 - e), true, J.B); say = 1;
      J.u.q.value = q; J.u.m.value = Cv.JOINS[mv[0]]; if (mv[0] === 'bloom') J.u.dir.value.set(0, mv[1]); if (mv[0] === 'cloth') J.u.dir.value.set(mv[1], mv[2]).normalize(); ren.render(J.scene, J.cam);
    }
    if (front.children.some(g => g.visible)) ren.render(front, fcam); ren.render(fx, cam); cam.position.set(tx, ty, cz); cam.updateMatrixWorld(); if (warm) return;
    if (i === 2 && !hole) cl = HZ.c; const sc = D / Math.max(.5, cl - HZ.c + D), a = i === 1 ? (hole ? soft(.755, .95, q) : soft(.86, 1, q)) : i === 2 ? (hole ? 1 - ss(1.04, 1.2, sc) : 1 - soft(0, .1, q)) : 0, live = a > .004, off = !live || sc < .9 || sc > 1.1;
    if (live) { venue.style.opacity = a; venue.style.filter = a < .995 && !calm ? `blur(${((1 - a) * 7).toFixed(1)}px)` : ''; venue.style.transform = `translate3d(${-tx * 100 * u * sc}px,${ty * 100 * u * sc}px,0) scale(${sc})`; }
    if (live !== vis) { vis = live; venue.style.visibility = live ? 'visible' : 'hidden'; } if (venue.inert !== off) venue.inert = off;
    const far = Math.abs(p - STOPS[1]) > .05; if ($('#light').inert !== far) { $('#light').inert = far; $('#light').style.visibility = far ? 'hidden' : 'visible'; } root.classList.toggle('moved', p > .002); root.classList.toggle('last', p > .992);
  };

  let prev = performance.now(), slow = 0, fr = 0, late = 0; U.time.value = 3;
  const frame = now => {
    requestAnimationFrame(frame); const raw = now - prev; prev = now; const dt = Math.min(.05, Math.max(0, raw / 1000)); U.time.value += dt;
    // if pictures come late, draw fewer dots: checked three times a second, remembered for the next invite
    if (t0 != null && dpr > 1 && raw < 200) { slow += raw; if (++fr >= 24) { if (slow / fr > 19.5 && ++late > 1) { dpr = Math.max(1, dpr - (dpr > 1.5 ? .5 : .25)); late = 0; size(true); try { localStorage.dots = dpr; } catch { } } else if (slow / fr <= 19.5) late = 0; slow = fr = 0; } }
    let pv; [p, pv] = guide.step(dt); const sp = calm ? 0 : clamp(pv * 3, -1, 1); U.vel.value += (sp - U.vel.value) * (1 - Math.exp(-dt * 5)); toy.step(dt); draw(dt);
  };
  // rehearse every scene behind the loader so nothing is drawn for the first time while moving, and pick a sharpness this phone can hold
  performance.mark('warm'); warm = true; const gl = ren.getContext(), px1 = new Uint8Array(4), tm = []; await Promise.all([ren.compileAsync(W.scene, cam), ren.compileAsync(fx, cam), ren.compileAsync(front, fcam)]); draw(0); t0 = -50;
  for (const q of [0, .12, .24, 1 / 3, .45, .55, 2 / 3, .78, .9, 1]) for (let i = 0; i < 2; i++) { await next(); p = q; const a = performance.now(); draw(0); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px1); if (i) tm.push(performance.now() - a); }
  tm.sort((a, b) => a - b); const heavy = tm[7]; if (dpr > 1.25 && heavy > 13) { dpr = heavy > 22 ? 1.25 : 1.5; size(true); }
  t0 = null; p = 0; warm = false; draw(0); performance.mark('warmed'); window.bloom?.(1); await window.bloomed; draw(0); root.classList.add('in'); prev = performance.now(); requestAnimationFrame(frame);
  sing(); setTimeout(() => { root.classList.add('stamped'); setTimeout(() => root.classList.add('ready'), calm ? 0 : 700); }, calm ? 0 : 900); // the drawn lotus opens away from the carved one beneath it
};
run().catch(e => { console.error(e); root.className = 'plain'; });
