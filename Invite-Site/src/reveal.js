// Words belong to the palace: the same doors, curtain and flower iris that uncover a scene also cut its words.
import { D, H, clamp, ss } from './world.js';

const K = 2.05, CW = 5.2, ZC = H[1] - 33.6, Z2 = H[2] - 36, Z3 = H[3] - 36;
const q = x => { x = clamp(x); return x * x * x * (x * (x * 6 - 15) + 10); };
const ring = (R, dx, dy, u) => { let s = ''; for (let i = 0; i < 72; i++) { const a = i / 72 * 6.28319, r = R * (.93 + .09 * Math.abs(Math.sin(a * 6))); s += (i ? 'L' : 'M') + ((540 + dx + Math.cos(a) * r) * u).toFixed(1) + ' ' + ((960 + dy + Math.sin(a) * r) * u).toFixed(1); } return s + 'Z'; };
const slab = (x, gt, gb, u) => `M${(540 + x - gt) * u} ${-200 * u}L${(540 + x + gt) * u} ${-200 * u}L${(540 + x + gb) * u} ${2120 * u}L${(540 + x - gb) * u} ${2120 * u}Z`;
const BIG = u => { const a = -3000 * u, b = 5000 * u; return `M${a} ${a}L${b} ${a}L${b} ${b}L${a} ${b}Z`; };

// each gate returns the opening as a path in the words' own px, true when fully open, or null when shut
const doors = (s, zt) => {
  const th = K * s.doors; if (th <= 0) return null; const z = CW * Math.sin(th), d = s.cz - z; if (d < .4 || s.cz < 3) return true;
  const f = (s.cz - zt) / d, g = CW * (1 - Math.cos(th)) * f * 100; return g > 900 ? true : slab(s.cx * 100 * (1 - f), g, g, s.u);
};
const silk = (s, zt) => {
  if (s.curt <= 0) return null; const d = s.cz - ZC; if (d < .4) return true; const f = (s.cz - zt) / d;
  const gap = y => { const v = (1220 + y / f * D / 33.6) / 2440, o = q((s.curt - v * .16) / .84); return Math.max(0, 700 - 710.5 * (1 - .9 * o)) * 33.6 / D * f; };
  const a = gap(-1160), b = gap(1160); return Math.min(a, b) > 900 ? true : slab(s.cx * 100 * (1 - f), a, b, s.u);
};
const iris = (key, zb, s, zt, rim) => {
  const h = s[key]; if (h <= 0) return null; const d = s.cz - zb; if (d < .4) return true; const f = (s.cz - zt) / d, R = (h + rim) * 100 * f;
  return R > 1300 ? true : ring(R, s.cx * 100 * (1 - f), -s.cy * 100 * (1 - f), s.u);
};
const GATE = [doors, silk, (s, z, r) => iris('h2', Z2, s, z, r), (s, z, r) => iris('h3', Z3, s, z, r)];

export const reveal = els => {
  const L = els.map((el, i) => ({ el, i, z: H[i + 1] - D, live: null, cp: '' }));
  return s => {
    for (const w of L) {
      const dist = s.cz - w.z, sc = D / Math.max(.5, dist), into = GATE[w.i](s, w.z, 0), out = GATE[w.i + 1]?.(s, w.z, .29) ?? null;
      const a = dist < 1 || !into || out === true ? 0 : 1 - (w.i ? ss(1.09, 1.36, sc) : ss(1.12, 1.6, sc)), live = a > .004, t = w.el.style;
      if (live) {
        const cp = out ? `path(evenodd,"${BIG(s.u)}${out}")` : into === true ? 'none' : `path("${into}")`;
        if (cp !== w.cp) t.clipPath = w.cp = cp;
        t.opacity = a; t.transform = `translate3d(${-s.cx * 100 * s.u * sc}px,${s.cy * 100 * s.u * sc}px,0) scale(${sc})`;
      }
      if (live !== w.live) { w.live = live; t.visibility = live ? 'visible' : 'hidden'; }
      const off = !live || sc < .86 || sc > 1.2; if (off !== w.off) w.el.inert = w.off = off;
    }
  };
};
