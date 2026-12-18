// Things to touch: bells, garlands, flames, the harmonium and tabla, the water, the closing rings. No labels: they simply answer.
import { D, GAP, clamp } from './world.js';

export const toys = ({ W, cam, view, scr, stage, root, rings, guide, snd, burst, trail, kindle, N, dark, calm, boom, fn }) => {
  const { by, lamps, all } = W, items = all.filter(m => m.kind).map(m => Object.assign(m, { k: 0, kv: 0 })); let drag = null, moved = 0, spin = 0, sv = 0, beat = 0, nk = 0, nv = 0;
  const here = () => 'abcd'[Math.round(clamp(-cam.position.z / GAP, 0, 3))], open = () => root.classList.contains('open');
  const on = (m, x, y) => { const [a, b] = scr(x, y), d = cam.position.z - m.position.z; return [(a * view.x * d + cam.position.x - m.position.x) / m.scale.x, (b * view.y * d + cam.position.y - m.position.y) / m.scale.y]; };
  const hung = (x, y) => items.filter(m => { if (m.s !== here() || !m.visible || m.kind === '_eq') return false; const [a, b] = on(m, x, y), bell = m.kind === 'bell'; return Math.abs(a) < (bell ? .75 : .5) && b < (bell ? -.18 : .1) && b > -.55; }).sort((a, b) => (a.kind === 'toran') - (b.kind === 'toran'))[0];
  const flameAt = (x, y) => {
    const [a, b] = scr(x, y), s = here(); let best = null, bd = .13;
    for (const L of Object.values(lamps)) if (L.s === s && L.fade > .5) L.rows.forEach((r, i) => { const d = cam.position.z - r.a[2], q = Math.hypot((r.a[0] - cam.position.x) / d / view.x - a, ((r.a[1] + r.a[3] * .3 - cam.position.y) / d / view.y - b) / cam.aspect); if (q < bd) { bd = q; best = [L, i]; } });
    return best;
  };
  const touch = (x, y) => {
    const s = here(), m = hung(x, y), [sx, sy] = scr(x, y);
    if (s === 'b' && dark() && !by.b_ring0) return kindle(0, x, y);
    if (s === 'b' && dark()) { const [a, b] = on(by.b_ring0, x, y); if (Math.hypot(a, b) < .56) { const f = flameAt(x, y); return kindle(f ? f[1] : (Math.round((Math.atan2(b, a) / (2 * Math.PI) - .25) * N) % N + N) % N); } }
    if (m) { if (m.kind === 'bell') { m.kv += sx < 0 ? 5 : -5; snd.temple([392, 440, 494, 587][m.n.slice(-1) % 4]); } else { m.u.kx.value = on(m, x, y)[0] + .5; m.kv += 4; snd.bell(x / 50 | 0); } return; }
    const f = flameAt(x, y); if (f) { f[0].puff[f[1]] = 1.5; s === 'b' ? snd.light(f[1]) : snd.puff(); return; }
    if (s === 'a' && (by.a_music || by.a_mandap)) { // the hero of each opening answers in its own voice
      const M = by.a_music || by.a_mandap, [a, b] = on(M, x, y), hit = Math.abs(a) < .5 && Math.abs(b) < .5;
      if (hit && fn.id === 'saant') { snd.bell(beat++); return burst(x, y, 15); }
      if (hit && fn.id === 'music' && by.a_eq) { by.a_eq.kv += 9; if (a < 0) snd.sitar(beat++ * 3 % 8); else snd.reed(beat++ % 8); return; }
      if (hit) { if (fn.id === 'vyah' ? a < .05 : fn.id === 'bhajan' && a > .05) snd.tabla(beat++ % 3); else if (fn.id === 'bhajan') snd.reed((a + .5) * 14 | 0); else snd.bell(beat++); return burst(x, y, 15); }
    }
    if (by.a_fw0 && sy > .25) { boom((s === 'c' ? 3 : 0) + (sx < -.2 ? 0 : sx > .2 ? 1 : 2)); return snd.boom(); }
    if (s !== 'b' && sy < 0 && by[s + '_floor'] && !by[s + '_floor'].dry) { // set a lamp afloat where the water was touched
      const fl = by[s + '_floor'].floor, d = (fl - cam.position.y) / (sy * view.y), X = sx * view.x * d + cam.position.x;
      if (d > 27 && d < 34 && Math.abs(X) < 4 * d / D) { W.ripple(X, -d); W.float(X, fl, -d, s); return snd.drop(); }
    }
    if (s === 'd') { sv += 1.6; nv += sx < 0 ? 5 : -5; snd.bell(2); } else snd.bell(beat++); burst(x, y);
  };
  stage.addEventListener('pointerdown', e => { moved = 0; drag = e.target.closest('a,button:not(#light)') ? null : { x: e.clientX, y: e.clientY }; });
  stage.addEventListener('pointermove', e => {
    if (!drag || guide.swiping() || !open()) return; const dx = e.clientX - drag.x, dy = e.clientY - drag.y, far = Math.hypot(dx, dy); moved += far; if (moved < 9) return;
    if (here() === 'd' && rings.length) { // turn it like a wheel
      const r = stage.getBoundingClientRect(), X = r.left + r.width / 2, Y = r.top + r.height / 2; let t = Math.atan2(drag.y - Y, drag.x - X) - Math.atan2(e.clientY - Y, e.clientX - X); t = Math.atan2(Math.sin(t), Math.cos(t)); spin += t; sv = sv * .6 + clamp(t * 60, -6, 6) * .4;
    } else { const m = hung(e.clientX, e.clientY); if (m) { if (m.kind === 'toran') m.u.kx.value += (on(m, e.clientX, e.clientY)[0] + .5 - m.u.kx.value) * .5; m.kv += clamp(dx * .08, -1.4, 1.4); if (Math.abs(m.k) < .08 && far > 5) snd.bell(e.clientX / 50 | 0); } }
    if (far > 4) trail(e.clientX, e.clientY); drag.x = e.clientX; drag.y = e.clientY;
  }, { passive: true });
  for (const k of ['pointerup', 'pointercancel']) addEventListener(k, () => drag = null);
  stage.addEventListener('click', e => { if (open() && e.detail !== 0 && moved < 9 && !e.target.closest('a,button:not(#light)')) touch(e.clientX, e.clientY); });
  return {
    nudge: () => nk,
    step: dt => {
      const n = Math.max(1, Math.ceil(dt / .008)), q = dt / n;
      for (const m of items) { for (let i = 0; i < n; i++) { m.kv += (-m.k * 26 - m.kv * 1.5) * q; m.k += m.kv * q; } m.u.kick.value = calm ? 0 : clamp(m.k, -1.6, 1.6); }
      for (let i = 0; i < n; i++) { nv += (-nk * 22 - nv * 2.4) * q; nk += nv * q; }
      if (!drag || here() !== 'd') spin += sv * dt; sv *= Math.exp(-dt * .9); if (!calm) for (const m of rings) m.u.spin.value = spin;
    },
  };
};
