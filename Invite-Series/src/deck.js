// The cards: each arrives closed, opens its own way, and then the next one slides over it.
import { lid } from './lids.js';
const clamp = (x, a, b) => Math.min(b, Math.max(a, x)), touch = matchMedia('(pointer: coarse)').matches;

export const deck = (ul, tilt, calm) => {
  let C = [], S = 0, h = 1, act = null;
  const all = [...document.querySelectorAll('li[id^=c-]')].map(el => { const q = s => el.querySelector(s); return { el, id: el.id.slice(2), card: q('.card'), shade: q('.shade'), art: q('.art'), win: q('.win'), far: q('.far'), mid: [...el.querySelectorAll('.win>.mid')], gate: q('.gate'), over: q('.over'), h: q('.win h3'), open: null }; });
  const tr = (el, x, y, s) => { if (el) el.style.transform = `translate3d(${x.toFixed(2)}px,${y.toFixed(2)}px,0) scale(${s.toFixed(4)})`; };
  // where each card rests, counted from the top of the page as if nothing were pinned
  const measure = () => {
    C = [...ul.children].map(el => all.find(c => c.el === el)); if (!C.length) return;
    for (const c of C) { c.el.style.position = 'relative'; c.el.style.top = 0; }
    for (const c of C) c.y = c.el.getBoundingClientRect().top + scrollY;
    h = C[0].el.offsetHeight; for (const c of C) c.el.style.position = c.el.style.top = ''; S = parseFloat(getComputedStyle(C[0].el).top) || 0;
  };
  const world = id => { if (id === act) return; act = id; document.querySelector('#world').style.backgroundColor = document.querySelector(`#c-${id}`).style.getPropertyValue('--q'); };
  const reveal = c => { const o = c.open; c.open = null; o.open(); };
  return {
    measure, at: el => { const c = C.find(c => c.el === el); return c ? c.y - S : null; },
    close: () => { // put the covers on, but never on a card that is already being looked at
      if (calm) return;
      for (const c of all) {
        if (c.el.parentNode !== ul || c.seen || c.el.getBoundingClientRect().top < innerHeight * .8) continue;
        c.open = lid(c.win, c.id, c.card.dataset.bg);
      }
    },
    draw: (Y, H) => {
      let on = C[0];
      C.forEach((c, i) => {
        const nx = C[i + 1], far = C[i + 2], a = clamp((c.y - S - Y) / (H * .95), 0, 1), v = nx ? 1 - clamp((nx.y - S - Y) / h, 0, 1) : 0, vis = a < 1 && v < 1; if (a < .5) on = c;
        // pictures that are far below, or fully covered, are not carried at all
        const here = c.y - S - Y < H * 1.5 && !(far && far.y - S - Y < h * .5); if (c.here !== here) { c.here = here; c.art.style.visibility = here ? '' : 'hidden'; } if (c.vis !== vis) { c.vis = vis; c.art.classList.toggle('on', vis); }
        if (a < .13 && Y > 60) { c.seen = 1; if (c.open) reveal(c); }
        // on a phone the cards lean and sink by themselves when they pass a point, so nothing has to be worked out while the finger moves
        if (touch) { const st = a > .62 ? 'low' : v > .4 ? 'under' : ''; if (!calm && c.st !== st) { c.card.classList.remove('low', 'under'); if (st) c.card.classList.add(st); c.st = st; } return; }
        if (calm || a >= 1 || (v === 1 && c.v === 1)) return; c.v = v;
        const e = a * a * (3 - 2 * a), s = i % 2 ? 1 : -1; c.card.style.transform = `translate3d(0,${(v * 5).toFixed(2)}px,0) rotateX(${(v * 3 - e * 13).toFixed(3)}deg) rotateZ(${(e * s * 3.2).toFixed(3)}deg) scale(${(1 - v * .065 - e * .03).toFixed(4)})`; const o = (v * .5).toFixed(2); if (c.o !== o) c.shade.style.opacity = c.o = o;
        if (!vis) return;
        const w = c.art.offsetWidth, t = a - v * .6, k = 1 - Math.abs(t), X = tilt.x * w, Z = tilt.y * w, near = 1.02 + k * .05;
        tr(c.far, -X * .016, -t * h * .03 - Z * .01, 1.05); for (const m of c.mid) tr(m, -X * .004, -t * h * .012, 1.02 + k * .03); tr(c.h, 0, -t * h * .02, 1); tr(c.gate, X * .014, Z * .01, near); tr(c.over, X * .014, Z * .01, near);
      });
      if (on) world(on.id);
    },
  };
};
