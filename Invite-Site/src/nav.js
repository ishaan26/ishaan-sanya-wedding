// The page never scrolls. A swipe, wheel turn, arrow key or button press plays one scripted glide to the next or previous section.
const STOPS = [0, .25, .51, .575, .78, 1], HALDI = .51, DATE = .575;

export const nav = ({ stage, back, next, root, calm }) => {
  // the goal travels at a steady pace and a critically damped spring follows it, so speed always changes gradually, even when reversed midway
  let p = 0, v = 0, goal = 0, stop = 0, pace = 1, dir = 0, shown = '', g = null, wheel = 0, quiet = 0;
  const wiped = () => root.classList.contains('wiped'), live = () => root.classList.contains('open'), left = () => Math.abs(stop - p);
  const to = s => { dir = Math.sign(s - stop); stop = s; const d = Math.abs(s - goal); pace = d / (.7 + d * 5.4) || 1; };
  const go = (d, near = .02) => {
    if (!live() || (d === dir && left() > near)) return; // pushing on while already moving changes nothing, so no section is skipped by accident
    const L = STOPS.filter(s => !wiped() || s !== (stop === HALDI ? DATE : HALDI)), s = d > 0 ? L.find(s => s > stop) : L.filter(s => s < stop).pop(); if (s != null) to(s);
  };
  next.onclick = () => go(1); back.onclick = () => go(-1);

  stage.addEventListener('pointerdown', e => { g = !e.isPrimary || e.target.closest('canvas.paste') ? null : { x: e.clientX, y: e.clientY, as: '' }; });
  addEventListener('pointermove', e => {
    if (!g || g.as || !e.isPrimary) return; const dx = e.clientX - g.x, dy = e.clientY - g.y; if (Math.hypot(dx, dy) < 14) return;
    if (Math.abs(dy) > Math.abs(dx) * 1.1) { g.as = 'swipe'; go(dy < 0 ? 1 : -1, .05); } else g.as = 'play';
  }, { passive: true });
  stage.addEventListener('click', e => { if (g?.as === 'swipe') { e.stopPropagation(); e.preventDefault(); } }, true); // a swipe that ends on a button is not a press
  addEventListener('wheel', e => { if (!live()) return; const t = performance.now(); if (t - quiet > 200) wheel = 0; quiet = t; wheel += e.deltaY; if (Math.abs(wheel) > 24) { go(Math.sign(wheel), .004); wheel = 0; } }, { passive: true });
  addEventListener('keydown', e => {
    const d = { ArrowDown: 1, ArrowRight: 1, PageDown: 1, ArrowUp: -1, ArrowLeft: -1, PageUp: -1 }[e.key]; if (d) { e.preventDefault(); if (!e.repeat) go(d); }
    else if (live() && (e.key === 'Home' || e.key === 'End')) { e.preventDefault(); to(e.key === 'Home' ? 0 : 1); }
  });
  window.invite = { jump: s => { stop = s; goal = s; }, at: () => p, v: () => v }; // used by the test tools

  return {
    swiping: () => g?.as === 'swipe',
    step: dt => {
      if (calm) { goal = p = stop; v = 0; }
      const n = Math.max(1, Math.ceil(dt / .006)), q = dt / n, om = 4.6;
      for (let i = 0; i < n; i++) { goal += Math.max(-pace * q, Math.min(pace * q, stop - goal)); v += (om * om * (goal - p) - 2 * om * v) * q; p += v * q; }
      if (Math.abs(stop - p) < 1e-6 && Math.abs(v) < 1e-5) { p = stop; v = 0; } p = Math.min(1, Math.max(0, p));
      const first = stop === 0, last = stop === 1, hide = !wiped() && stop === HALDI, s = `${first}${last}${hide}`;
      if (s !== shown) { shown = s; back.classList.toggle('off', first); next.classList.toggle('off', last); back.inert = first; next.inert = last; next.firstElementChild.textContent = hide ? 'Show the date' : 'Next'; }
      return [p, v];
    },
  };
};
