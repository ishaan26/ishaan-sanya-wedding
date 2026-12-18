import * as T from 'three';
import F from './functions.js';
import * as Wd from './world.js';
import * as En from './envelope.js';
import { haldiPatch } from './patch.js';
import { reveal } from './reveal.js';
import { toys } from './play.js';
import { nav } from './nav.js';
import { leave } from '../../Invite-Series/src/leave.js';

const { D, H, clamp, mix, ss, U } = Wd, $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const root = document.documentElement, fn = F[document.body.dataset.fn], calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
$('#map').href = fn.map; $('#cal').href = fn.calendar;

// countdown
const cd = $$('#count b'), tick = () => { let s = Math.max(0, (Date.parse(fn.start) - Date.now()) / 1000 | 0);[86400, 3600, 60, 1].forEach((n, i) => { cd[i].textContent = String(s / n | 0).padStart(2, '0'); s %= n; }); };
tick(); setInterval(tick, 1000);

// music: starts with the tap on the seal, pauses when the page is hidden
const song = $('#song'), play = $('#play'), start = () => song.play().catch(() => { });
const label = () => { const on = !song.paused; play.setAttribute('aria-pressed', on); play.setAttribute('aria-label', on ? 'Pause the music' : 'Play the music'); };
song.addEventListener('play', label); song.addEventListener('pause', label); play.onclick = () => song.paused ? start() : song.pause();
let was = false; document.addEventListener('visibilitychange', () => { if (document.hidden) { was = !song.paused; song.pause(); } else if (was) start(); });

leave(song, '#5A0F0F', calm);

// weak connections: try each file three times
const get = async (u, n = 3) => { try { const r = await fetch(u); if (!r.ok) throw Error('ERR-ASSET-' + u); return r; } catch (e) { if (n < 2) throw e; await new Promise(r => setTimeout(r, 700)); return get(u, n - 1); } };
const LIT = ['env_c', 'liner', 'ground', 'seal_l', 'seal_r', 'cover', 'corner_l'], DATA = ['env_n', 'env_m', 'seal_n', 'seal_h', 'seal_m', 'cover_n', 'cover_m'];
const FLAT = ['w1', 'w2', 'w3', 'w4', 'w4b', 'w5', 'w5b', 'bg', 'bg4', 'stairs', 'curtain', 'toran', 'corner', 'parasol', 'kalash', 'dhol', 'urli', 'thali', 'petals'];
// scroll score: [progress, camera z, speed]. One continuous curve: it drifts where there is something to read and never stops dead
const KEYS = [[0, H[0], -30], [.22, H[1], -18], [.31, H[1] - 1.6, -18], [.49, H[2], -18], [.58, H[2] - 1.6, -18], [.74, H[3], -18], [.82, H[3] - 1.6, -18], [.97, H[4], 0], [1, H[4], 0]];
const camZ = x => { for (let i = 1; i < KEYS.length; i++) if (x <= KEYS[i][0]) { const [a, b, m] = KEYS[i - 1], [c, d, n] = KEYS[i], l = c - a, k = (x - a) / l, e = k * k * (3 - 2 * k); return b + (d - b) * e + l * (m * k * (1 - k) * (1 - k) - n * k * k * (1 - k)); } return H[4]; };

const phone = Math.min(innerWidth, innerHeight) < 600, held = () => { try { return Math.max(1, +localStorage.dots || 2); } catch { return 2; } }; // how sharply this phone managed to draw last time

const run = async () => {
  const ren = new T.WebGLRenderer({ canvas: $('#gl'), antialias: devicePixelRatio < 1.5, powerPreference: 'high-performance' });
  ren.shadowMap.enabled = true; ren.shadowMap.type = T.PCFSoftShadowMap; ren.autoClear = false; ren.setClearColor('#5A0F0F', 1);
  const names = [...LIT, ...DATA, ...FLAT], tex = {}; let n = 0, queue = Promise.resolve(); // one upload per frame keeps the loader moving
  const next = () => new Promise(r => { const t = setTimeout(r, 60); requestAnimationFrame(() => { clearTimeout(t); r(); }); });
  const load = async k => {
    const res = await get(`${phone ? 'm' : 'a'}/${k === 'corner_l' ? 'corner' : k}.webp`);
    const im = new Image; im.src = URL.createObjectURL(await res.blob()); await im.decode();
    const t = new T.Texture(im); t.colorSpace = LIT.includes(k) ? T.SRGBColorSpace : T.NoColorSpace; t.premultiplyAlpha = FLAT.includes(k); t.anisotropy = 4; t.needsUpdate = true; tex[k] = t;
    await (queue = queue.then(next).then(() => ren.initTexture(t))); window.bloom?.(++n / names.length * .9);
  };
  await Promise.all([...names.map(load), document.fonts.ready]);

  const desk = new T.Scene(), fx = new T.Scene(), cam = new T.PerspectiveCamera(40, .5, .2, 160), env = En.build(desk, tex, ren), pal = Wd.build(tex);
  const fall = Wd.petals(tex.petals, Wd.fallRows(innerWidth < 700 ? 34 : 40), {}, 1), bursts = [0, 1, 2, 3].map(() => Wd.petals(tex.petals, Wd.burstRows(46), { mode: { value: 1 } }, 2));
  const TN = 40, trailM = Wd.petals(tex.petals, Wd.burstRows(TN).map(([, b, c]) => [[0, 0, 0, -99], [b[0] * .8, b[1], b[2], b[3]], c]), { mode: { value: 3 } }, 3);
  fx.add(...bursts, trailM); if (!calm) fx.add(fall);
  const rows = Wd.ringRows(), zr = H[4] - D, rings = [1, 0].map(sh => Wd.petals(tex.petals, rows, { mode: { value: 2 }, sh: { value: sh }, zoff: { value: zr }, clip: U.clip }, 500 + zr * 4 + 2 - sh)); pal.scene.add(...rings);

  // the stage is a phone-shaped window; design px map to --u
  const stage = $('#stage'); let w = 0, h = 0, u = 1, dpr = Math.min(devicePixelRatio || 1, 2, held()), sw = 0;
  const size = force => {
    const W = innerWidth, V = innerHeight; if (force !== true && W === sw && V <= h && h - V < 130) return; // ignore a browser bar sliding in and out
    sw = W; h = V; w = Math.min(W, Math.round(h * (W < 700 ? .72 : .64))); u = Math.min(w / 1080, h / 1920); stage.style.cssText = `width:${w}px;height:${h}px;--u:${u}px`;
    ren.setPixelRatio(dpr); ren.setSize(w, h, false); cam.aspect = w / h; const ty = Math.max(9.6, 5.4 / cam.aspect) / D; cam.fov = 2 * Math.atan(ty) * 180 / Math.PI; cam.updateProjectionMatrix();
    for (const m of [fall, trailM, ...bursts]) m.u.view.value.set(ty * cam.aspect, ty);
  };
  size(true); addEventListener('resize', size);

  // the card leans toward your finger
  const tilt = { x: 0, y: 0 }, aim = { x: 0, y: 0 }, rest = () => { aim.x = aim.y = 0; }; let still = false;
  addEventListener('pointermove', e => { if (still || (root.classList.contains('open') && (e.buttons || e.pointerType !== 'mouse'))) return; aim.x = clamp(e.clientX / innerWidth * 2 - 1, -1, 1); aim.y = clamp(e.clientY / innerHeight * 2 - 1, -1, 1); }, { passive: true });
  addEventListener('pointerup', e => e.pointerType !== 'mouse' && rest()); addEventListener('pointercancel', rest);
  let g0 = null; addEventListener('deviceorientation', e => { if (e.gamma == null || still) return; g0 ??= [e.gamma, e.beta]; g0[0] += (e.gamma - g0[0]) * .01; g0[1] += (e.beta - g0[1]) * .01; aim.x = clamp((e.gamma - g0[0]) / 18, -1, 1); aim.y = clamp((e.beta - g0[1]) / 18, -1, 1); });
  let bi = 0; const burst = (x, y, d = 13) => { if (calm) return; const m = bursts[bi++ % 4], r = stage.getBoundingClientRect(), v = m.u.view.value; m.u.at.value.set(((x - r.left) / w * 2 - 1) * v.x * d, (1 - (y - r.top) / h * 2) * v.y * d, -d); m.u.t0.value = U.time.value; };
  let ti8 = 0; const ta = trailM.geometry.attributes.a, trail = (x, y) => { if (calm || !root.classList.contains('open')) return; const r = stage.getBoundingClientRect(), v = trailM.u.view.value, i = ti8++ % TN; ta.setXYZW(i, ((x - r.left) / w * 2 - 1) * v.x * 13, (1 - (y - r.top) / h * 2) * v.y * 13, 0, U.time.value); ta.needsUpdate = true; };
  const toy = toys({ pal, rings, cam, view: fall.u.view.value, stage, burst, trail, swiping: () => guide.swiping(), loud: () => !song.paused, calm });
  stage.addEventListener('click', e => { if (root.classList.contains('open') && !e.target.closest('a,button,canvas.paste') && !toy.tap(e.clientX, e.clientY)) burst(e.clientX, e.clientY); });

  let t0 = null, ti = null, p = 0, warm = false, leant = 0;
  $('#seal').onclick = () => {
    if (t0 != null) return; t0 = U.time.value; start(); toy.wake(); root.classList.add('broken'); const r = stage.getBoundingClientRect();
    setTimeout(() => burst(r.left + w / 2, r.top + h / 2, 24), 350);
    setTimeout(() => { root.classList.add('open'); $('#hint').focus({ preventScroll: true }); }, calm ? 500 : 4450);
  };
  const guide = nav({ stage, back: $('#back'), next: $('#next'), root, calm });
  const wipe = await haldiPatch($('canvas.paste'), $('#rub'), root, burst, { rub: toy.rub, done: toy.reveal, hold: on => still = on });

  const words = reveal($$('.scene')), v3 = new T.Vector3();
  const px = (x, y) => { v3.set(x, y, 0).project(cam); const R = ren.getPixelRatio(); return [(v3.x * .5 + .5) * w * R, (v3.y * .5 + .5) * h * R]; };
  const draw = dt => {
    const k = 1 - Math.exp(-dt * 5); tilt.x += (aim.x - tilt.x) * k; tilt.y += (aim.y - tilt.y) * k;
    const cz = camZ(p), open = Wd.soft(.004, .14, p), inn = ss(.03, .2, p), on = p > .004, past = cz < 1.5;
    cam.position.set(tilt.x * .95 * inn, -tilt.y * .6 * inn, cz); cam.updateMatrixWorld(); fall.u.camZ.value = cz;
    env.pose(t0 == null ? null : (U.time.value - t0) * (calm ? 9 : .74), tilt, open, ti == null ? 0 : calm ? 9 : (U.time.value - ti) * .76); const cardOut = env.card.visible;
    // the palace exists only inside the card's opening until you have passed through it
    let hid = false; // the table is drawn only while some of it can still be seen round the opening
    if (past || !on) U.clip.value.set(0, 0, 1e5, 1e5); else { const [x, y] = env.size, a = px(-x / 2 + .02, -y / 2 + .02), b = px(x / 2 - .02, y / 2 - .02); U.clip.value.set(...a, ...b); const R = ren.getPixelRatio(); hid = a[0] < 0 && a[1] < 0 && b[0] > w * R && b[1] > h * R; }
    pal.cur[0].u.curt.value = pal.cur[1].u.curt.value = Wd.soft(.315, .47, p);
    const h2 = pal.bg2.u.hole.value = Wd.soft(.602, .735, p) ** 1.4 * 13, h3 = pal.bg3.u.hole.value = Wd.soft(.842, .962, p) ** 1.4 * 13;
    // draw nothing that is hidden behind a closed backdrop
    const floor = p <= .315 ? pal.cur[0].position.z : h2 <= 0 ? pal.bg2.position.z : h3 <= 0 ? pal.bg3.position.z : -1e3;
    for (const s of pal.all) { const d = cz - s.position.z; s.visible = d > .35 && s.position.z >= floor; if (s.near) s.u.alpha.value = ss(3, s.near + 3, d); }
    for (const m of rings) { m.visible = p > .842; m.u.bloom.value = Wd.soft(.862, .995, p); }

    const lean = tilt.x + tilt.y * 3, busy = warm || ti == null || U.time.value - ti < 4 || (t0 != null && U.time.value - t0 < 8) || Math.abs(lean - leant) > .002; ren.shadowMap.autoUpdate = !on && busy; if (busy) leant = lean; ren.clear();
    if (!on) ren.render(desk, cam);
    else {
      if (!past && !hid) { env.card.visible = false; ren.render(desk, cam); }
      ren.render(pal.scene, cam);
      if (cz > -1) { env.card.visible = cardOut; env.desk.visible = false; ren.clearDepth(); ren.render(desk, cam); env.desk.visible = true; }
    }
    ren.render(fx, cam);

    if (warm) return;
    words({ cz, cx: cam.position.x, cy: cam.position.y, u, doors: open, curt: pal.cur[0].u.curt.value, h2, h3 });
    if (p > .55) wipe(); root.classList.toggle('moved', p > .015);
  };
  let prev = performance.now(), slow = 0, fr = 0, late = 0, landed = false; U.time.value = 3;
  const frame = now => {
    requestAnimationFrame(frame); const raw = now - prev; prev = now; const dt = Math.min(.05, Math.max(0, raw / 1000)); U.time.value += dt;
    // if pictures come late, draw fewer dots: checked three times a second, remembered for the next invite
    if (t0 != null && dpr > 1 && raw < 200) { slow += raw; if (++fr >= 24) { if (slow / fr > 19.5 && ++late > 1) { dpr = Math.max(1, dpr - (dpr > 1.5 ? .5 : .25)); late = 0; size(true); try { localStorage.dots = dpr; } catch { } } else if (slow / fr <= 19.5) late = 0; slow = fr = 0; } }
    let pv; [p, pv] = guide.step(dt); toy.step(dt); const sp = calm ? 0 : clamp(pv * 9, -1, 1); U.vel.value += (sp - U.vel.value) * (1 - Math.exp(-dt * 5)); draw(dt);
    if (!landed && ti != null && (calm || (U.time.value - ti) * .76 > 1.55)) { // the stamp lands: loader petals scatter, the seal becomes tappable
      landed = true; root.classList.add('stamped'); const r = stage.getBoundingClientRect(); burst(r.left + w / 2, r.top + h / 2, 24); setTimeout(() => root.classList.add('ready'), calm ? 0 : 350); }
  };
  // rehearse every scene behind the loader so nothing is drawn for the first time while scrolling, and pick a sharpness this phone can hold
  performance.mark('warm'); warm = true; const gl = ren.getContext(), px1 = new Uint8Array(4), tm = [];
  await Promise.all([ren.compileAsync(desk, cam), ren.compileAsync(pal.scene, cam), ren.compileAsync(fx, cam)]);
  t0 = -50; for (const q of [.02, .1, .2, .38, .5, .64, .75, .88, 1]) for (let i = 0; i < 2; i++) { await next(); p = q; const a = performance.now(); draw(0); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px1); if (i) tm.push(performance.now() - a); }
  tm.sort((a, b) => a - b); const heavy = tm[6]; if (dpr > 1.25 && heavy > 13) { dpr = heavy > 22 ? 1.25 : 1.5; size(true); }
  t0 = null; p = 0; warm = false; draw(0); performance.mark('warmed'); window.bloom?.(1); await window.bloomed; performance.mark('bloomed'); draw(0); ren.compile(desk, cam); root.classList.add('in'); prev = performance.now(); requestAnimationFrame(frame);
  setTimeout(() => ti = U.time.value, calm ? 0 : 450); // let the table fade in first
};
run().catch(e => { console.error(e); root.className = 'plain'; });
