// The front door: two hands meet, the evening opens round them, and below it one card per function, always in step with today's date.
import events from './events.js'; import { hands } from './hands.js'; import { deck } from './deck.js'; import { homesong } from './homesong.js';
const $ = s => document.querySelector(s), root = document.documentElement, calm = matchMedia('(prefers-reduced-motion: reduce)').matches, touch = matchMedia('(pointer: coarse)').matches, wait = ms => new Promise(r => setTimeout(r, ms));
window.homeReady = true; const li = Object.fromEntries(events.map(e => [e.id, $(`#c-${e.id}`)])), clamp = (x, a, b) => Math.min(b, Math.max(a, x));
const tilt = { x: 0, y: 0, tx: 0, ty: 0 }, D = deck($('#up'), tilt, calm); let dirty = true; const look = () => { dirty = true; };

// ---------- which day is it: coming up, happening now, done. Days are counted on an Indian calendar, wherever the guest is
const day = t => Math.floor((t + 198e5) / 864e5);
const status = (e, t) => t >= e.t1 ? 'done' : t >= e.t0 ? 'now' : 'up';
const words = (e, t) => { const s = status(e, t), n = day(e.t0) - day(t); return s === 'done' ? 'Celebrated' : s === 'now' ? 'Happening now' : n === 0 ? 'Today' : n === 1 ? 'Tomorrow' : `In ${n} days`; };
let key = '', nextUp = () => false;
const place = t => {
  const st = events.map(e => status(e, t)), over = st.every(s => s === 'done'), open = events.filter((_, i) => st[i] !== 'done'), lead = open[0];
  // the current or next day comes first; finished days fold into a short list at the end; after the wedding the whole week is shown again
  for (const e of open) $('#up').append(li[e.id]);
  events.forEach((e, i) => { if (st[i] === 'done') $(over ? '#up' : '#done').append(li[e.id]); li[e.id].classList.toggle('now', st[i] === 'now'); li[e.id].classList.toggle('next', e === lead && st[i] === 'up'); $(`#r-${e.id}`).classList.toggle('old', st[i] === 'done' && !over); });
  const some = !over && open.length < events.length, n = lead ? day(lead.t0) - day(t) : 0; $('#done').hidden = $('#doneh').hidden = !some; nextUp = e => e === lead && status(e, t) === 'up';
  $('#line').textContent = over ? 'Thank you for celebrating with us' : st.includes('now') ? `${lead.name} is happening now` : n === 0 ? `${lead.name} is today` : n === 1 ? `${lead.name} is tomorrow` : lead === events[0] ? `The celebrations begin in ${n} days` : `Next is ${lead.name}, in ${n} days`;
  D.measure(); look();
};
const tick = () => {
  const t = Date.now(), k = events.map(e => status(e, t)).join() + day(t);
  if (k !== key) { const first = !key; key = k; if (!first && document.startViewTransition && !calm && !document.hidden) document.startViewTransition(() => place(t)); else place(t); if (!first) setTimeout(() => $('#say').textContent = $('#line').textContent, 500); }
  for (const e of events) {
    const el = li[e.id], s = el.querySelector('.state'), w = words(e, t); if (s.textContent !== w) s.textContent = w;
    if (nextUp(e)) { let x = Math.max(0, Math.ceil((e.t0 - t) / 1000)); const b = el.querySelectorAll('.count b');[86400, 3600, 60, 1].forEach((q, i) => { const v = String(x / q | 0).padStart(2, '0'); if (b[i].textContent !== v) b[i].textContent = v; x %= q; }); }
  }
};

// ---------- depth: lean with the mouse, drift with the scroll
const layer = Object.fromEntries(['#stage', '#palace', '#sky .stars', '#lanterns', '#head'].map(s => [s, $(s)])), px = (s, x, y, k = 1) => { layer[s].style.transform = `translate3d(${x.toFixed(2)}px,${y.toFixed(2)}px,0) scale(${k.toFixed(4)})`; };
let away = false; const frame = () => {
  const dx = tilt.tx - tilt.x, dy = tilt.ty - tilt.y; if (Math.abs(dx) + Math.abs(dy) > .002) { tilt.x += dx * .08; tilt.y += dy * .08; dirty = true; }
  if (dirty) {
    dirty = false; const Y = scrollY, H = innerHeight; D.draw(Y, H); if (away !== Y > H * 1.1) $('#hero').classList.toggle('away', away = Y > H * 1.1);
    if (!calm && !touch && Y < H && root.classList.contains('idle')) { const p = Y / H, u = innerWidth * .012; px('#stage', -tilt.x * u * .5, p * 30, 1 - p * .06); px('#palace', tilt.x * u, p * 46); px('#sky .stars', tilt.x * u * 1.8, p * 90); px('#lanterns', tilt.x * u * 1.5, p * -70); px('#head', -tilt.x * u * .3, p * 30); }
  }
  requestAnimationFrame(frame);
};
addEventListener('resize', () => { D.measure(); look(); }); addEventListener('scroll', look, { passive: true });
if (!calm) {
  addEventListener('pointermove', e => { if (e.pointerType === 'mouse') { tilt.tx = e.clientX / innerWidth * 2 - 1; tilt.ty = e.clientY / innerHeight * 2 - 1; } }, { passive: true });
}
const go = y => scrollTo({ top: y, behavior: calm ? 'auto' : 'smooth' });
for (const e of events) $(`#r-${e.id}`).addEventListener('click', v => { v.preventDefault(); const el = li[e.id], y = D.at(el); go(y ?? el.getBoundingClientRect().top + scrollY - 40); el.querySelector('a').focus({ preventScroll: true }); });
$('#up').addEventListener('focusin', e => { const y = D.at(e.target.closest('li')); if (e.target.matches(':focus-visible') && y != null && Math.abs(y - scrollY) > 40) go(y); });
$('#totop').onclick = e => { e.preventDefault(); go(0); };

// ---------- opening a card: its own colour spreads from the window, and the invite's loader is already that colour
const wipe = $('#wipe'), tune = homesong(); let going = false;
// where the colour starts from, or goes back to: the middle of a card's window
const spot = r => { const x = r.left + r.width / 2, y = clamp(r.top + r.height * .45, 0, innerHeight), s = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y)) / 5 + 2, at = `translate(${x}px,${y}px) `; return [at + 'scale(0)', at + `scale(${s})`]; };
const uncover = (el, bg) => { // the way back: the invite's colour draws in again to where it came from
  try { sessionStorage.removeItem('home'); } catch { } const [a, b] = spot(el.getBoundingClientRect()); wipe.getAnimations().forEach(x => x.cancel()); wipe.style.cssText = `background:${bg};visibility:visible;transform:${b}`; root.classList.remove('back');
  requestAnimationFrame(() => requestAnimationFrame(() => wipe.animate([{ transform: b }, { transform: a }], { duration: calm ? 1 : 760, delay: calm ? 0 : 60, easing: 'cubic-bezier(.6,0,.25,1)', fill: 'both' }).onfinish = () => { wipe.style.visibility = 'hidden'; })); // a page woken from memory needs a frame before its clock is right
};
for (const e of events) {
  const a = li[e.id].querySelector('a'), warm = () => { if (a.warm) return; a.warm = 1; const l = document.createElement('link'); l.rel = 'prefetch'; l.href = a.href; document.head.append(l); };
  a.addEventListener('pointerenter', warm); a.addEventListener('touchstart', warm, { passive: true });
  a.addEventListener('click', v => {
    if (v.metaKey || v.ctrlKey || v.shiftKey || v.button) return; v.preventDefault(); if (going) return; going = true; tune.leave(calm ? 1 : 600); try { sessionStorage.card = e.id; sessionStorage.bg = a.dataset.bg; } catch { }
    const [p, q] = spot(a.querySelector('.art').getBoundingClientRect()); wipe.getAnimations().forEach(x => x.cancel());
    wipe.style.cssText = `background:${a.dataset.bg};visibility:visible`; wipe.animate([{ transform: p }, { transform: q }], { duration: calm ? 1 : 620, easing: 'cubic-bezier(.6,0,.25,1)', fill: 'forwards' }).onfinish = () => location.href = a.href;
  });
}
addEventListener('pageshow', e => { if (e.persisted) { going = false; tune.begin(); tick(); look(); let c = null; try { c = li[sessionStorage.card]; } catch { } if (c) uncover(c.querySelector('.art'), c.querySelector('a').dataset.bg); else wipe.style.visibility = 'hidden'; } });

// ---------- petals and lanterns
const rnd = (a, b) => a + Math.random() * (b - a), cell = i => `${i / 7 * 100}%`;
const bit = (p, c, css) => { const i = document.createElement('i'); i.className = 'f'; i.style.cssText = `background-position:${cell(c)} 0;--bp:${cell(c)};${css}`; p.append(i); return i; };
const burst = (x, y, n, far) => {
  for (let i = 0; i < n; i++) {
    const b = bit($('#air'), i % 6, ''), a = i / n * 6.283 + rnd(-.1, .1), d = rnd(.45, 1) * far, q = rnd(-200, 200), to = (k, y2, w) => `translate(${x + Math.cos(a) * d * k}px,${y + Math.sin(a) * d * k * .8 + y2}px) rotate(${w}deg)`; b.className = 'f bit';
    b.animate([{ transform: to(.1, 0, 0) + ' scale(.3)', opacity: 1, easing: 'cubic-bezier(.1,.7,.4,1)' }, { transform: to(1, 0, q) + ' scale(1)', opacity: 1, offset: .42, easing: 'cubic-bezier(.5,0,.8,.6)' }, { transform: to(1.2, 260, q * 2) + ' scale(1)', opacity: 0 }], { duration: rnd(1500, 2300), fill: 'both' }).onfinish = () => b.remove();
  }
};
if (!calm) {
  // lanterns rise from behind the palace; on a phone they fade before they reach the names, on a wide screen the outer ones go right up
  const wide = innerWidth > 900, lanes = wide ? [5, 13, 21, 79, 87, 95, 30, 70, 9, 91] : [8, 90, 20, 78, 94]; let h = '';
  lanes.forEach((x, i) => { const d = rnd(15, 24); h += `<span class="lan" style="left:${x}%;--s:${rnd(wide ? 46 : 30, wide ? 84 : 52) | 0}px;--up:-${wide && (x < 22 || x > 78) ? rnd(58, 70) | 0 : rnd(34, 42) | 0}svh;--d:${d.toFixed(1)}s;--o:-${(i / lanes.length * d + rnd(0, 1)).toFixed(1)}s"><img src="${A.lantern}" alt=""></span>`; }); $('#lanterns').innerHTML = h;
  document.querySelectorAll('.fall').forEach(f => { const c = f.dataset.c.split(','); for (let i = 0; i < 7; i++) bit(f, +c[i % c.length], `background:none;left:${[12, 80, 15, 83, 9, 78, 86][i]}%;--t:${rnd(7, 12)}s;--d:-${rnd(0, 12)}s`); });
}

// ---------- the beginning: the hands reach in, hold, and the flowers close round them
const L = $('#lhalf'), Rt = $('#rhalf'), H = hands($('#reel'));
const middle = () => { const r = $('#hold').getBoundingClientRect(), q = $('#hero').getBoundingClientRect(); return [r.left - q.left + r.width * .5, r.top - q.top + r.height * .45]; }, reach = () => Math.min(innerWidth * .6, 420);
const open = async () => {
  tick(); setInterval(tick, 1000); document.addEventListener('visibilitychange', () => document.hidden || tick()); requestAnimationFrame(frame);
  const again = root.classList.contains('again'), still = $('#still'), over = () => { root.className = 'js set' + (calm ? '' : ' idle'); D.measure(); look(); D.close(); try { sessionStorage.seen = 1; } catch { } };
  // coming back from an invite: straight to the card that was opened
  let from = null; try { from = performance.getEntriesByType('navigation')[0]?.type === 'back_forward' && li[sessionStorage.card]; } catch { }
  if (from) { await Promise.race([document.fonts.ready, wait(800)]); const bg = root.style.getPropertyValue('--from'); over(); const y = D.at(from); y == null ? from.scrollIntoView() : scrollTo({ top: y, behavior: 'instant' }); look(); tune.begin(); return uncover(from.querySelector('.art'), bg || from.querySelector('a').dataset.bg); }
  if (root.classList.contains('back')) uncover($('#hold'), root.style.getPropertyValue('--from'));
  if (scrollY > 200 || calm) { await Promise.race([still.decode().catch(() => { }), wait(4000)]); tune.begin(); return over(); }
  const back = root.classList.contains('back'), sound = tune.begin(); await Promise.race([document.fonts.ready, wait(1500)]); root.classList.remove('hold');
  // no sound without a tap: the names ask for one, and that tap starts the song and the hands together. Nobody is left waiting: after a while they come in anyway
  if (!back && await Promise.race([sound, wait(1200)]) === false) { root.classList.add('named', 'ask'); await new Promise(r => { for (const k of ['click', 'keydown']) addEventListener(k, r, { once: true }); setTimeout(r, 7000); }); root.classList.remove('ask'); }
  await H.meet(Promise.all([still, L, Rt].map(i => i.decode().catch(() => { }))), again ? 1.9 : 1);
  tune.begin(); burst(...middle(), innerWidth > 700 ? 40 : 28, reach()); root.classList.remove('load'); root.classList.add('set');
  for (const [m, s] of [[L, -1], [Rt, 1]]) m.animate([{ transform: `translate(${s * 46}%,6%) rotate(${s * 64}deg) scale(.8)`, opacity: 0 }, { opacity: 1, offset: .25 }, { transform: 'translate(0%,0%) rotate(0deg) scale(1)', opacity: 1 }], { duration: again ? 800 : 1150, easing: 'cubic-bezier(.3,1.2,.45,1)', fill: 'backwards' });
  await wait(1300); over();
};
$('#hold').onclick = () => { if (calm || root.classList.contains('load')) return; burst(...middle(), 22, reach()); H.press(root); };
open().catch(e => { console.error(e); root.className = 'js set'; });
