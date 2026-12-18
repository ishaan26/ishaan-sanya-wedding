// Things to touch: the dhol, the bells, the flower bowl, the parasols, a petal trail and a rangoli that spins.
import { H, U, clamp } from './world.js';

export const toys = ({ pal, rings, cam, view, stage, burst, trail, swiping, loud, calm }) => {
  let ac, noise, spin = 0, sv = 0, drag = null, moved = 0, beat = 0; const items = pal.all.filter(s => s.kind).map(s => Object.assign(s, { k: 0, kv: 0, h: 0, hv: 0 }));
  const wake = () => { try { ac ??= new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); if (!noise) { noise = ac.createBuffer(1, ac.sampleRate * .2, ac.sampleRate); const d = noise.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; } } catch { } };
  const tone = (f0, f1, len, vol, at = 0, type = 'sine') => {
    const t = ac.currentTime + at, o = ac.createOscillator(), g = ac.createGain(); o.type = type; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + len * .35);
    g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + .004); g.gain.exponentialRampToValueAtTime(.0001, t + len); o.connect(g).connect(ac.destination); o.start(t); o.stop(t + len + .02);
  };
  const slap = (f, vol, len) => { const t = ac.currentTime, n = ac.createBufferSource(), b = ac.createBiquadFilter(), g = ac.createGain(); n.buffer = noise; b.type = 'bandpass'; b.frequency.value = f; b.Q.value = 1.2; g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.0001, t + len); n.connect(b).connect(g).connect(ac.destination); n.start(t); n.stop(t + len); };
  const on = () => ac && noise && loud();
  const dhol = hi => { if (!on()) return; if (hi) { tone(430, 300, .16, .3, 0, 'triangle'); slap(2600, .4, .06); } else { tone(165, 64, .42, .75); slap(700, .3, .05); } };
  const bell = (n = 0) => { if (!on()) return; const f = [1568, 1760, 2093, 2349, 2637][n % 5]; tone(f, f, 1.1, .07); tone(f * 2.76, f * 2.76, .5, .022); };

  // haldi under a finger: soft filtered noise whose loudness and brightness follow the speed of the rub
  let smear; const smearOn = () => {
    if (smear) return smear; const n = ac.sampleRate * 2, buf = ac.createBuffer(1, n, ac.sampleRate), d = buf.getChannelData(0); let a = 0, b = 0;
    for (let i = 0; i < n; i++) { const w = Math.random() * 2 - 1; a = .97 * a + .03 * w; b = .8 * b + .2 * w; d[i] = (a * 3.2 + b * .55) * (.75 + .25 * Math.sin(i / n * 6.2832 * 23)); }
    const s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = buf; s.loop = true; f.type = 'bandpass'; f.frequency.value = 700; f.Q.value = .6; g.gain.value = 0; s.connect(f).connect(g).connect(ac.destination); s.start(); return smear = { f, g };
  };
  const rub = speed => { if (!on()) return; const { f, g } = smearOn(), t = ac.currentTime, k = clamp(speed); g.gain.cancelScheduledValues(t); g.gain.setTargetAtTime(.12 + .5 * k, t, .03); g.gain.setTargetAtTime(0, t + .07, .07); f.frequency.setTargetAtTime(520 + 900 * k, t, .05); };
  const reveal = () => { if (!on()) return; rub(.8); [0, 2, 4].forEach((n, i) => setTimeout(() => bell(n), 120 + i * 130)); };

  // where a finger lands, measured on a layer's own plane
  const at = (s, x, y) => { const r = stage.getBoundingClientRect(), d = cam.position.z - s.position.z; return [(((x - r.left) / r.width * 2 - 1) * view.x * d + cam.position.x - s.position.x) / s.scale.x, ((1 - (y - r.top) / r.height * 2) * view.y * d + cam.position.y - s.position.y) / Math.abs(s.scale.y)]; };
  const here = () => items.filter(s => s.visible && Math.abs(cam.position.z - s.hz) < 3.5);
  const hit = (x, y) => here().filter(s => { const [a, b] = at(s, x, y); return Math.abs(a) < .45 && Math.abs(b) < .45; }).sort((a, b) => (a.kind === 'toran') - (b.kind === 'toran') || b.position.z - a.position.z)[0];
  const spot = s => { const r = stage.getBoundingClientRect(), d = cam.position.z - s.position.z; return [r.left + r.width * (.5 + (s.position.x - cam.position.x) / d / view.x / 2), r.top + r.height * (.5 - (s.position.y - cam.position.y) / d / view.y / 2)]; };
  const ended = () => cam.position.z < H[4] + 4;

  const touch = (s, x, y) => {
    const c = spot(s); x ??= c[0]; y ??= c[1];
    if (s.kind === 'dhol') { dhol(beat++ % 3 === 2); s.hv -= 2.6; if (beat % 2) burst(c[0], c[1] - 10, 17); }
    else if (s.kind === 'toran') { s.u.kx.value = at(s, x, y)[0] + .5; s.kv += 1.1; bell(x / 60 | 0); }
    else if (s.kind === 'parasol') { s.kv += 1.4; bell(1); }
    else { s.hv -= 2; bell(s.kind === 'kalash' ? 3 : 0); burst(c[0], c[1], s.kind === 'urli' ? 12 : 17); }
  };
  stage.addEventListener('pointerdown', e => { moved = 0; drag = e.target.closest('a,button,canvas.paste') ? null : { x: e.clientX, y: e.clientY, s: hit(e.clientX, e.clientY) }; });
  stage.addEventListener('pointermove', e => {
    if (!drag || swiping()) return; const dx = e.clientX - drag.x, dy = e.clientY - drag.y, far = Math.hypot(dx, dy); moved += far; if (moved < 9) return;
    if (ended()) { // turn it like a wheel
      const r = stage.getBoundingClientRect(), X = r.left + r.width / 2, Y = r.top + r.height / 2, a = Math.atan2(drag.y - Y, drag.x - X), b = Math.atan2(e.clientY - Y, e.clientX - X); let t = a - b; t = Math.atan2(Math.sin(t), Math.cos(t));
      spin += t; sv = sv * .6 + clamp(t * 60, -6, 6) * .4;
    } else { const s = hit(e.clientX, e.clientY); if (s?.swings) { s.u.kx.value += (at(s, e.clientX, e.clientY)[0] + .5 - s.u.kx.value) * .5; s.kv += clamp(dx * .035, -.6, .6); if (Math.abs(s.k) < .05 && far > 5) bell(e.clientX / 60 | 0); } }
    if (far > 4) trail(e.clientX, e.clientY, dx, dy); drag.x = e.clientX; drag.y = e.clientY;
  }, { passive: true });
  for (const k of ['pointerup', 'pointercancel']) addEventListener(k, () => drag = null);

  return {
    wake, rub, reveal,
    tap: (x, y) => { if (moved > 9) return true; if (ended()) { sv += 1.6; bell(2); return false; } const s = hit(x, y); if (s) touch(s, x, y); return !!s; },
    step: dt => {
      const n = Math.max(1, Math.ceil(dt / .008)), q = dt / n;
      for (const s of items) {
        if (!s.k && !s.kv && !s.h && !s.hv) continue;
        for (let i = 0; i < n; i++) { s.kv += (-s.k * 34 - s.kv * 2.1) * q; s.k += s.kv * q; s.hv += (-s.h * 420 - s.hv * 13) * q; s.h += s.hv * q; }
        if (Math.abs(s.k) + Math.abs(s.kv) + Math.abs(s.h) + Math.abs(s.hv) < 1e-4) s.k = s.kv = s.h = s.hv = 0;
        const g = calm ? 0 : 1; s.u.kick.value = clamp(s.k, -.5, .5) * .16 * g; s.u.hop.value = clamp(s.h, -.14, .14) * g;
      }
      if (!drag || !ended()) spin += sv * dt; sv *= Math.exp(-dt * .9); if (!calm) for (const m of rings) m.u.spin.value = spin;
    },
  };
};
