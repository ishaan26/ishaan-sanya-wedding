import * as T from 'three';
import F from './functions.js';
import * as Wd from './world.js';
import * as En from './envelope.js';
import { haldiPatch } from './patch.js';

const { D, H, clamp, mix, ss, U } = Wd, $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const root = document.documentElement, fn = F[document.body.dataset.fn], calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
scrollTo(0, 0);
$('#map').href = fn.map; $('#cal').href = fn.calendar;

// countdown
const cd = $$('#count b'), tick = () => { let s = Math.max(0, (Date.parse(fn.start) - Date.now()) / 1000 | 0);[86400, 3600, 60, 1].forEach((n, i) => { cd[i].textContent = String(s / n | 0).padStart(2, '0'); s %= n; }); };
tick(); setInterval(tick, 1000);

// music: starts with the tap on the seal, pauses when the page is hidden
const song = $('#song'), play = $('#play'), start = () => song.play().catch(() => { });
const label = () => { const on = !song.paused; play.setAttribute('aria-pressed', on); play.setAttribute('aria-label', on ? 'Pause the music' : 'Play the music'); };
song.addEventListener('play', label); song.addEventListener('pause', label); play.onclick = () => song.paused ? start() : song.pause();
let was = false; document.addEventListener('visibilitychange', () => { if (document.hidden) { was = !song.paused; song.pause(); } else if (was) start(); });

// weak connections: try each file three times
const get = async (u, n = 3) => { try { const r = await fetch(u); if (!r.ok) throw Error('ERR-ASSET-' + u); return r; } catch (e) { if (n < 2) throw e; await new Promise(r => setTimeout(r, 700)); return get(u, n - 1); } };
const LIT = ['env_c', 'liner', 'ground', 'seal_l', 'seal_r', 'cover', 'corner_l'], DATA = ['env_n', 'env_m', 'seal_n', 'seal_h', 'seal_m', 'cover_n', 'cover_m'];
const FLAT = ['w1', 'w2', 'w3', 'w4', 'w4b', 'w5', 'w5b', 'bg', 'bg4', 'stairs', 'curtain', 'toran', 'corner', 'parasol', 'kalash', 'dhol', 'urli', 'thali', 'petals'];
// scroll score: [progress, camera z]; it nearly rests wherever there is something to read
const KEYS = [[0, H[0]], [.06, H[0]], [.24, H[1]], [.35, H[1] - .9], [.5, H[2]], [.62, H[2] - .9], [.74, H[3]], [.86, H[3] - .9], [.97, H[4]], [1, H[4]]];
const camZ = x => { for (let i = 1; i < KEYS.length; i++) if (x <= KEYS[i][0]) { const [a, b] = KEYS[i - 1], [c, d] = KEYS[i], k = (x - a) / (c - a); return mix(b, d, Math.abs(d - b) < 2 ? k : ss(0, 1, k)); } return H[4]; };

const run = async () => {
  const ren = new T.WebGLRenderer({ canvas: $('#gl'), antialias: true, powerPreference: 'high-performance' });
  ren.shadowMap.enabled = true; ren.shadowMap.type = T.PCFSoftShadowMap; ren.autoClear = false; ren.setClearColor('#5A0F0F', 1);
  const names = [...LIT, ...DATA, ...FLAT], tex = {}; let n = 0;
  const load = async k => {
    const res = await get(`a/${k === 'corner_l' ? 'corner' : k}.webp`);
    const im = new Image; im.src = URL.createObjectURL(await res.blob()); await im.decode();
    const t = new T.Texture(im); t.colorSpace = LIT.includes(k) ? T.SRGBColorSpace : T.NoColorSpace; t.premultiplyAlpha = FLAT.includes(k); t.anisotropy = 4; t.needsUpdate = true; ren.initTexture(t);
    tex[k] = t; window.bloom?.(++n / names.length);
  };
  await Promise.all([...names.map(load), document.fonts.ready]);

  const desk = new T.Scene(), fx = new T.Scene(), cam = new T.PerspectiveCamera(40, .5, .2, 160), env = En.build(desk, tex, ren), pal = Wd.build(tex);
  const fall = Wd.petals(tex.petals, Wd.fallRows(innerWidth < 700 ? 34 : 40), {}, 1), bursts = [0, 1, 2, 3].map(() => Wd.petals(tex.petals, Wd.burstRows(46), { mode: { value: 1 } }, 2));
  fx.add(...bursts); if (!calm) fx.add(fall);
  const rows = Wd.ringRows(), zr = H[4] - D, rings = [1, 0].map(sh => Wd.petals(tex.petals, rows, { mode: { value: 2 }, sh: { value: sh }, zoff: { value: zr }, clip: U.clip }, 500 + zr * 4 + 2 - sh)); pal.scene.add(...rings);

  // the stage is a phone-shaped window; design px map to --u
  const stage = $('#stage'); let w = 0, h = 0, u = 1, dpr = Math.min(devicePixelRatio || 1, 2), sw = 0;
  const size = force => {
    const W = innerWidth, V = innerHeight; if (force !== true && W === sw && V <= h && h - V < 130) return; // ignore a browser bar sliding in and out
    sw = W; h = V; w = Math.min(W, Math.round(h * (W < 700 ? .72 : .64))); u = Math.min(w / 1080, h / 1920); stage.style.cssText = `width:${w}px;height:${h}px;--u:${u}px`;
    ren.setPixelRatio(dpr); ren.setSize(w, h, false); cam.aspect = w / h; const ty = Math.max(9.6, 5.4 / cam.aspect) / D; cam.fov = 2 * Math.atan(ty) * 180 / Math.PI; cam.updateProjectionMatrix();
    for (const m of [fall, ...bursts]) m.u.view.value.set(ty * cam.aspect, ty);
  };
  size(true); addEventListener('resize', size);

  // the card leans toward your finger
  const tilt = { x: 0, y: 0 }, aim = { x: 0, y: 0 }, rest = () => { aim.x = aim.y = 0; };
  addEventListener('pointermove', e => { aim.x = clamp(e.clientX / innerWidth * 2 - 1, -1, 1); aim.y = clamp(e.clientY / innerHeight * 2 - 1, -1, 1); }, { passive: true });
  addEventListener('pointerup', e => e.pointerType !== 'mouse' && rest()); addEventListener('pointercancel', rest);
  let g0 = null; addEventListener('deviceorientation', e => { if (e.gamma == null) return; g0 ??= [e.gamma, e.beta]; g0[0] += (e.gamma - g0[0]) * .01; g0[1] += (e.beta - g0[1]) * .01; aim.x = clamp((e.gamma - g0[0]) / 18, -1, 1); aim.y = clamp((e.beta - g0[1]) / 18, -1, 1); });
  let bi = 0; const burst = (x, y, d = 13) => { if (calm) return; const m = bursts[bi++ % 4], r = stage.getBoundingClientRect(), v = m.u.view.value; m.u.at.value.set(((x - r.left) / w * 2 - 1) * v.x * d, (1 - (y - r.top) / h * 2) * v.y * d, -d); m.u.t0.value = U.time.value; };
  stage.addEventListener('click', e => { if (root.classList.contains('open') && !e.target.closest('a,button,canvas.paste')) burst(e.clientX, e.clientY); });

  let t0 = null, ti = null, p = 0;
  $('#seal').onclick = () => {
    if (t0 != null) return; t0 = U.time.value; start(); root.classList.add('broken'); const r = stage.getBoundingClientRect();
    setTimeout(() => burst(r.left + w / 2, r.top + h / 2, 24), 260);
    setTimeout(() => { root.classList.add('open'); root.classList.remove('locked'); $('#hint').focus({ preventScroll: true }); }, calm ? 500 : 3300);
  };
  const wipe = await haldiPatch($('canvas.paste'), $('#rub'), root, burst);

  const scenes = $$('.scene').map((el, i) => ({ el, z: H[i + 1] - D, on: [.2, .46, .7, .9][i], live: true })), v3 = new T.Vector3();
  const px = (x, y) => { v3.set(x, y, 0).project(cam); const R = ren.getPixelRatio(); return [(v3.x * .5 + .5) * w * R, (v3.y * .5 + .5) * h * R]; };
  const draw = dt => {
    const k = 1 - Math.exp(-dt * 5); tilt.x += (aim.x - tilt.x) * k; tilt.y += (aim.y - tilt.y) * k;
    const cz = camZ(p), open = ss(.005, .12, p), inn = ss(.03, .2, p), on = p > .004, past = cz < 1.5;
    cam.position.set(tilt.x * .95 * inn, -tilt.y * .6 * inn, cz); cam.updateMatrixWorld(); fall.u.camZ.value = cz;
    env.pose(t0 == null ? null : (U.time.value - t0) * (calm ? 9 : 1), tilt, open, ti == null ? 0 : calm ? 9 : U.time.value - ti); const cardOut = env.card.visible;
    // the palace exists only inside the card's opening until you have passed through it
    if (past || !on) U.clip.value.set(0, 0, 1e5, 1e5); else { const [x, y] = env.size, a = px(-x / 2 + .02, -y / 2 + .02), b = px(x / 2 - .02, y / 2 - .02); U.clip.value.set(...a, ...b); }
    pal.cur[0].u.curt.value = pal.cur[1].u.curt.value = ss(.395, .485, p);
    const h2 = pal.bg2.u.hole.value = ss(.655, .735, p) * 13, h3 = pal.bg3.u.hole.value = ss(.89, .96, p) * 13;
    // draw nothing that is hidden behind a closed backdrop
    const floor = p <= .395 ? pal.cur[0].position.z : h2 <= 0 ? pal.bg2.position.z : h3 <= 0 ? pal.bg3.position.z : -1e3;
    for (const s of pal.all) { const d = cz - s.position.z; s.visible = d > .35 && s.position.z >= floor; if (s.near) s.u.alpha.value = ss(3, s.near + 3, d); }
    for (const m of rings) { m.visible = p > .89; m.u.bloom.value = ss(.9, .995, p); }

    ren.shadowMap.autoUpdate = !on; ren.clear();
    if (!on) ren.render(desk, cam);
    else {
      if (!past) { env.card.visible = false; ren.render(desk, cam); }
      ren.render(pal.scene, cam);
      if (cz > -1) { env.card.visible = cardOut; env.desk.visible = false; ren.clearDepth(); ren.render(desk, cam); env.desk.visible = true; }
    }
    ren.render(fx, cam);

    for (const s of scenes) {
      const sc = D / Math.max(.5, cz - s.z), a = ss(.66, .88, sc) * (1 - ss(1.05, 1.2, sc)), live = a > .01;
      if (live || s.live) { const t = s.el.style; t.opacity = a; t.visibility = live ? 'visible' : 'hidden'; t.transform = `translate(${-cam.position.x * 100 * u * sc}px,${cam.position.y * 100 * u * sc}px) scale(${sc})`; s.el.inert = a < .6; }
      s.live = live; s.el.classList.toggle('on', p > s.on);
    }
    if (p > .635) wipe(); root.classList.toggle('moved', p > .015);
  };
  let prev = performance.now(), slow = 0, fr = 0, landed = false; U.time.value = 3;
  const frame = now => {
    requestAnimationFrame(frame); const raw = now - prev; prev = now; const dt = Math.min(.05, Math.max(0, raw / 1000)); U.time.value += dt;
    if (t0 != null && dpr > 1 && raw < 200) { slow += raw; if (++fr === 70) { if (slow / fr > 21) { dpr = Math.max(1, dpr - .5); size(true); } slow = fr = 0; } } // ease off on slower phones
    const max = root.scrollHeight - innerHeight, goal = root.classList.contains('open') && max > 0 ? clamp(scrollY / max) : 0;
    const was = p; p += (goal - p) * (1 - Math.exp(-dt * (calm ? 40 : 7))); const sp = calm || !dt ? 0 : clamp((p - was) / dt * 9, -1, 1); U.vel.value += (sp - U.vel.value) * (1 - Math.exp(-dt * 5)); if (Math.abs(goal - p) < 1e-5) p = goal; draw(dt);
    if (!landed && ti != null && (calm || U.time.value - ti > 1.55)) { // the stamp lands: loader petals scatter, the seal becomes tappable
      landed = true; root.classList.add('stamped'); const r = stage.getBoundingClientRect(); burst(r.left + w / 2, r.top + h / 2, 24); setTimeout(() => root.classList.add('ready'), calm ? 0 : 350); }
  };
  draw(0); await window.bloomed; draw(0); ren.compile(desk, cam); root.classList.add('in'); prev = performance.now(); requestAnimationFrame(frame);
  setTimeout(() => ti = U.time.value, calm ? 0 : 450); // let the table fade in first
};
run().catch(e => { console.error(e); root.className = 'plain'; });
