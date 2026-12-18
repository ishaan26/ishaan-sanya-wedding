// Home page, ivory palace: two drawn hands meet on paper, a tap goes through the wreath into the courtyard, and the functions wait in a strip of cards.
import events from './events.js'; import { meet } from './meet.js'; import { homesong } from './homesong.js'; import { squircles, drawn } from './squircle.js';
const $ = s => document.querySelector(s), root = document.documentElement, calm = matchMedia('(prefers-reduced-motion: reduce)').matches, wait = ms => new Promise(r => setTimeout(r, ms)), S = { get: k => { try { return sessionStorage[k]; } catch { } }, set: (k, v) => { try { sessionStorage[k] = v; } catch { } }, del: k => { try { sessionStorage.removeItem(k); } catch { } } };
window.frontReady = true; history.scrollRestoration = 'manual'; const tune = homesong(), clamp = (x, a, b) => Math.min(b, Math.max(a, x));

// ---------- which day is it. Days are counted on an Indian calendar, wherever the guest is
const day = t => Math.floor((t + 198e5) / 864e5), words = (e, t) => { if (t >= e.t1) return 'Celebrated'; if (t >= e.t0) return e.allday ? 'Today' : 'Happening now'; const n = day(e.t0) - day(t); return n === 0 ? 'Today' : n === 1 ? 'Tomorrow' : `In ${n} days`; }, lead = t => events.findIndex(e => t < e.t1);
const strip = $('#strip'), C = [...strip.children], D = [...$('#dots').children], N = C.length, wrap = x => ((x + N / 2) % N + N) % N - N / 2; let first = -2, touched = false;
// the countdown in the sky: only the figures that change turn over
const cells = [...document.querySelectorAll('#clock .n')].map(n => [...n.children]), turnto = (c, d) => {
  if (c.now === d) return; const old = c.lastElementChild, quiet = calm || c.now === undefined || document.hidden || !root.classList.contains('on'); c.now = d; if (quiet) return old.textContent = d; const neu = old.cloneNode(); neu.textContent = d; c.append(neu);
  const o = { duration: 520, easing: 'cubic-bezier(.45,0,.2,1)', fill: 'both' }; old.animate([{ transform: 'none', opacity: 1, filter: 'none' }, { transform: 'translateY(-70%)', opacity: 0, filter: 'blur(3px)' }], o).onfinish = () => old.remove(); neu.animate([{ transform: 'translateY(70%)', opacity: 0, filter: 'blur(3px)' }, { transform: 'none', opacity: 1, filter: 'none' }], o);
}, count = (t, l) => {
  const b = $('#count'), e = events[l]; b.hidden = !e; if (!e) return; const on = t >= e.t0, nm = e.id === 'wedding' ? 'The Wedding' : e.name, n = day(e.t0) - day(t), near = e.allday && n < 2, w = near ? `${nm} is ${n === 1 ? 'tomorrow' : 'today'}` : on ? `${nm} is happening now` : `${nm} begins in`; if ($('#what').textContent !== w) $('#what').textContent = w; $('#clock').hidden = on || near; if (on || near) return $('#say').textContent = '';
  const s = Math.ceil((e.t0 - t) / 1e3), P = [s / 86400, s / 3600 % 24, s / 60 % 60, s % 60].map(Math.floor), y = `${P[0]} days, ${P[1]} hours and ${P[2]} minutes`; if ($('#say').textContent !== y) $('#say').textContent = y; P.forEach((v, i) => [...String(Math.min(99, v)).padStart(2, '0')].forEach((d, j) => turnto(cells[i][j], d)));
};
const tick = () => {
  const t = Date.now(), l = lead(t); events.forEach((e, i) => { const g = C[i].querySelector('.tag'), w0 = words(e, t), w = i === l && t < e.t0 ? 'Up next, ' + w0.toLowerCase() : w0; if (g.textContent !== w) g.textContent = w; g.classList.toggle('now', i === l); C[i].classList.toggle('past', t >= e.t1 && l >= 0); C[i].classList.toggle('next', i === l); D[i].classList.toggle('next', i === l); });
  const e = events[l], u = $('#upnext'); u.hidden = !e; if (e) { const w = words(e, t), s = `${t < e.t0 ? 'Up next' : w}: ${e.id === 'wedding' ? 'The Wedding' : e.name}${t < e.t0 ? ', ' + w.toLowerCase() : ''}`; if (u.lastChild.textContent !== s) u.lastChild.textContent = s; }
  count(t, l);
  if (l !== first) { const start = first === -2; first = l; $('#fest h2').textContent = l < 0 ? 'Thank you' : 'The celebrations'; if (start) setX(Math.max(0, l)); else if (!touched && l >= 0) go(Math.round(x) + wrap(l - Math.round(x))); }
};

// ---------- the strip: the middle card faces you, its neighbours are smaller, turned and paler, and it joins end to end
// Place, turn, depth and paleness are smooth curves of the distance from the middle, so nothing changes speed suddenly on the way. Only transforms and opacity move.
let x = 0, to = 0, aim = 0, want = 0, v = 0, W = 1, drag = null, last = 0, cur = -1, raf = 0; const size = () => { W = C[0].offsetWidth; draw(); };
const T = [...$('#tint').children]; let tk = 0; const paintTint = c => { T[tk].classList.remove('at'); tk = 1 - tk; T[tk].style.setProperty('--c', c); T[tk].classList.add('at'); };
const draw = () => {
  C.forEach((c, i) => {
    const o = wrap(i - x), a = Math.abs(o), m = Math.sqrt(a * a + .12) - .346; c.veil ||= c.querySelector('.veil'); const f = clamp((2.9 - a) / .5, 0, 1).toFixed(3); if (c.f !== f) c.style.opacity = c.f = f;
    c.style.transform = `translate3d(${(W * (.72 * o + .17 * Math.tanh(1.9 * o))).toFixed(3)}px,0,${(-190 * m).toFixed(3)}px) rotateY(${(-25 * Math.tanh(1.5 * o)).toFixed(3)}deg)`; c.veil.style.opacity = (.66 * (1 - Math.exp(-1.1 * m))).toFixed(4); const z = 100 - Math.round(a * 10); if (c.z !== z) c.style.zIndex = c.z = z;
  });
  const n = ((Math.round(x) % N) + N) % N; if (n !== cur) { cur = n; D.forEach((d, i) => { d.classList.toggle('at', i === n); i === n ? d.setAttribute('aria-current', 'true') : d.removeAttribute('aria-current'); }); C.forEach((c, i) => { c.tabIndex = i === n ? 0 : -1; c.classList.toggle('mid', i === n); }); paintTint(C[n].dataset.tint); }
};
const run = () => { if (!raf) { last = performance.now(); raf = requestAnimationFrame(step); } };
let soft = 8; const step = t => { // soft: how quickly the strip answers. Taps ease in and out, a swipe carries its own speed on
  raf = 0; let dt = clamp((t - last) / 1e3, 0, .034); last = t; if (drag) { const p = x; x += (want - x) * (1 - Math.exp(-dt * 34)); if (dt) v += ((x - p) / dt - v) * (1 - Math.exp(-dt * 22)); } else { while (dt > 0) { const h = Math.min(dt, .004), w = soft; aim += (to - aim) * (1 - Math.exp(-w * 1.9 * h)); v += (-2 * w * v - w * w * (x - aim)) * h; x += v * h; dt -= h; } } draw();
  if (drag || Math.abs(v) > .002 || Math.abs(x - to) > .0005) raf = requestAnimationFrame(step); else { x = to = aim = ((to % N) + N) % N; v = 0; soft = 8; draw(); }
};
const go = n => { to = n; if (calm) x = aim = n; run(); }, setX = n => { x = to = aim = n; v = 0; draw(); }, by = n => { touched = true; soft = 6; go(Math.round(to) + n); };
strip.addEventListener('pointerdown', e => { if (e.button) return; touched = true; soft = 8; drag = { px: e.clientX, x0: x, id: e.pointerId, moved: false }; want = x; aim = x; v = 0; });
addEventListener('pointermove', e => {
  if (!drag || e.pointerId !== drag.id) return; if (!drag.moved) { if (Math.abs(e.clientX - drag.px) < 8) return; drag.moved = true; drag.px = e.clientX; strip.setPointerCapture(e.pointerId); run(); }
  want = drag.x0 - (e.clientX - drag.px) / W / .88;
});
let moved = false; const up = e => { if (!drag || e.pointerId !== drag.id) return; const m = drag.moved, b = Math.round(drag.x0); drag = null; if (m) { moved = true; setTimeout(() => moved = false, 60); } if (m) { const n = clamp(Math.round(want + v * .2), b - 2, b + 2); aim = n; go(n); } else go(Math.round(to)); }; addEventListener('pointerup', up); addEventListener('pointercancel', up);
strip.addEventListener('dragstart', e => e.preventDefault()); strip.addEventListener('keydown', e => { const k = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (k) { e.preventDefault(); by(k); C[((to % N) + N) % N].focus({ preventScroll: true }); } });
$('#upnext').onclick = () => by(wrap(lead(Date.now()) - Math.round(to))); $('#prev').onclick = () => by(-1); $('#next').onclick = () => by(1); D.forEach((d, i) => d.onclick = () => by(wrap(i - Math.round(to))));

// ---------- the two sheets under the cards: all dates, all directions
document.querySelectorAll('[data-open]').forEach(b => {
  const d = $('#' + b.dataset.open); let t = 0; const shut = () => { if (!d.classList.contains('up')) return; d.classList.remove('up'); root.classList.remove('held'); t = setTimeout(() => d.close(), calm ? 0 : 480); };
  b.onclick = () => { clearTimeout(t); if (!d.open) d.showModal(); d.scrollTop = 0; root.classList.add('held'); void d.offsetHeight; d.classList.add('up'); }; d.addEventListener('cancel', e => { e.preventDefault(); shut(); }); d.onclick = e => { if (e.target === d) shut(); }; d.querySelector('.shut').onclick = shut;
});

// ---------- opening a card: the invite's own colour spreads from it, and draws in again on the way back
const wipe = $('#wipe'); let going = false;
const spot = r => { const X = clamp(r.left + r.width / 2, 0, innerWidth), y = clamp(r.top + r.height * .4, 0, innerHeight), s = Math.hypot(Math.max(X, innerWidth - X), Math.max(y, innerHeight - y)) / 5 + 2, at = `translate(${X}px,${y}px) `; return [at + 'scale(0)', at + `scale(${s})`]; };
const uncover = (el, bg) => {
  S.del('home'); const [a, b] = spot(el.getBoundingClientRect()); wipe.getAnimations().forEach(q => q.cancel()); wipe.style.cssText = `background:${bg};visibility:visible;transform:${b}`; root.classList.remove('back');
  requestAnimationFrame(() => requestAnimationFrame(() => wipe.animate([{ transform: b }, { transform: a }], { duration: calm ? 1 : 760, delay: calm ? 0 : 60, easing: 'cubic-bezier(.6,0,.25,1)', fill: 'both' }).onfinish = () => { wipe.style.visibility = 'hidden'; }));
};
C.forEach((c, i) => {
  const warm = () => { if (c.warm) return; c.warm = 1; const l = document.createElement('link'); l.rel = 'prefetch'; l.href = c.href; document.head.append(l); }; c.addEventListener('pointerenter', warm); c.addEventListener('touchstart', warm, { passive: true });
  c.addEventListener('click', e => {
    if (moved) return e.preventDefault(); if (i !== cur) { e.preventDefault(); return by(wrap(i - Math.round(to))); } if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return; e.preventDefault(); if (going) return; going = true; tune.leave(calm ? 1 : 600); S.set('card', i); S.set('bg', c.dataset.bg);
    const [p, q] = spot(c.getBoundingClientRect()); wipe.getAnimations().forEach(a => a.cancel()); wipe.style.cssText = `background:${c.dataset.bg};visibility:visible`; wipe.animate([{ transform: p }, { transform: q }], { duration: calm ? 1 : 620, easing: 'cubic-bezier(.6,0,.25,1)', fill: 'forwards' }).onfinish = () => location.href = c.href;
  });
});
addEventListener('pageshow', e => { if (!e.persisted) return; going = false; tune.begin(); tick(); S.get('card') != null ? uncover(C[cur], S.get('home') || S.get('bg')) : wipe.style.visibility = 'hidden'; });

// ---------- petals over the courtyard, drawn only while it is on screen
const petals = () => {
  if (calm) return; const pc = $('#petals'), g = pc.getContext('2d'), R = Math.min(2, devicePixelRatio), COL = ['#F3C9C6', '#FFFDF8', '#EBB2B0', '#FBEBDD']; let w, h, on = true, q = 0; const fit = () => { w = pc.clientWidth; h = pc.clientHeight; pc.width = w * R; pc.height = h * R; }; addEventListener('resize', fit); fit();
  const P = Array.from({ length: w > 900 ? 26 : 15 }, (_, i) => ({ x: (i * .381) % 1, y: (i * .617) % 1, s: 5 + i % 4 * 1.6, v: .035 + (i % 5) * .007, p: i * 1.7, c: COL[i % 4] })), t0 = performance.now();
  const f = t => { q = 0; t = (t - t0) / 1e3; g.setTransform(R, 0, 0, R, 0, 0); g.clearRect(0, 0, w, h); for (const p of P) { g.save(); g.translate((p.x + .03 * Math.sin(t * .7 + p.p)) * w, ((p.y + t * p.v) % 1.1 - .05) * h); g.rotate(p.p + t * .6); g.scale(1, .45 + .4 * Math.abs(Math.sin(t * 1.1 + p.p))); g.globalAlpha = Math.min(1, t / 1.5); g.beginPath(); g.moveTo(0, -p.s); g.bezierCurveTo(p.s * 1.1, -p.s * .7, p.s * .9, p.s * .8, 0, p.s); g.bezierCurveTo(-p.s * .9, p.s * .8, -p.s * 1.1, -p.s * .7, 0, -p.s); g.fillStyle = p.c; g.fill(); g.restore(); } if (on) q = requestAnimationFrame(f); };
  new IntersectionObserver(([e]) => { on = e.isIntersecting; if (on && !q) q = requestAnimationFrame(f); }).observe(pc);
};

squircles('.card .halo,.card .skin,.card .pic,.card .veil,.card .tag,.card .go i,#music,#nav>button,#all button,dialog,.main,dialog em', e => e.tagName !== 'DIALOG' || innerWidth >= 700); drawn('.card .go,.pill', 4); drawn('.card.big .skin', 5, '#D3A455');

// ---------- the beginning
const hall = $('#hall img'), ring = $('#ring'), loaded = m => m.decode().catch(() => { });
// one turn that eases in and then never changes speed, written out in full so the phone's compositor runs it alone, whatever else the page is doing
const spin = () => { if (calm) return; const T = 900, up = 2.4, w = 360 / 46, at = t => w * (t < up ? t * t * t / up / up * (1 - t / up / 2) : t - up / 2), K = [...Array.from({ length: 25 }, (_, i) => i / 24 * up), T]; ring.animate(K.map(t => ({ offset: t / T, transform: `rotate(${at(t).toFixed(3)}deg)` })), { duration: T * 1e3, fill: 'both' }); };
// through the wreath: paper with a hole that stays hidden behind the flowers while both grow past the edges of the screen
const through = () => new Promise(done => {
  const cv = $('#paper'), g = cv.getContext('2d'), R = Math.min(2, devicePixelRatio), w = innerWidth, h = $('#hero').clientHeight, b = $('#stage').getBoundingClientRect(), q = $('#hero').getBoundingClientRect(), X = b.left - q.left + b.width / 2, Y = b.top - q.top + b.height / 2, mid = b.width * .43, big = Math.max(5, Math.hypot(Math.max(X, w - X), Math.max(Y, h - Y)) / mid * 1.12);
  cv.width = w * R; cv.height = h * R; g.setTransform(R, 0, 0, R, 0, 0); const arms = $('#arms'), away = [arms, $('#crest'), $('#begin')], ease = p => p * p * p * (p * (6 * p - 15) + 10); for (const q of [...away, $('#turn')]) q.style.transition = 'none';
  const paint = (r, k, soft) => { g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, w, h); g.fillStyle = '#FBF6EC'; g.fillRect(0, 0, w, h); if (k <= 0) return; const q = g.createRadialGradient(X, Y, r * (1 - soft), X, Y, r); q.addColorStop(0, `rgba(0,0,0,${k})`); q.addColorStop(1, 'rgba(0,0,0,0)'); g.globalCompositeOperation = 'destination-out'; g.fillStyle = q; g.fillRect(0, 0, w, h); }; paint(0, 0, .6); $('#sheet').style.background = 'none'; const turn = $('#turn'), t0 = performance.now();
  const f = t => { const p = clamp((t - t0) / 3000, 0, 1), e = ease(p), s = Math.exp(Math.log(big) * e), k = ease(clamp((p - .14) / .42, 0, 1)), a = ease(clamp(p / .3, 0, 1)); turn.style.transform = `scale(${s.toFixed(4)})`; turn.style.opacity = (1 - ease(clamp((p - .56) / .34, 0, 1))).toFixed(3); for (const q of away) { q.style.opacity = (1 - a).toFixed(3); if (q !== arms) q.style.filter = `blur(${(a * 8).toFixed(1)}px)`; } arms.style.transform = `translate(-47%,-42%) scale(${(1 + .16 * a).toFixed(4)})`; paint(mid * s * (.15 + .85 * k) * (1 + .5 * clamp((p - .5) / .5, 0, 1)), k, .62 - .5 * k); p < 1 ? requestAnimationFrame(f) : done(); }; requestAnimationFrame(f);
});
const deal = () => { if (calm || touched) return; const n = Math.round(to); x = aim = n + 2.2; draw(); new IntersectionObserver(([e], o) => { if (!e.isIntersecting) return; o.disconnect(); if (touched) return; soft = 3.2; go(n); }, { threshold: .45 }).observe(strip); };
const see = y => scrollTo({ top: y, behavior: calm ? 'auto' : 'smooth' }); $('#see').onclick = e => { e.preventDefault(); see($('#fest').offsetTop); };
const inside = () => { root.classList.remove('wait'); root.classList.add('on', 'set'); S.set('seen', 1); $('#stage').remove(); $('#sheet').remove(); petals(); for (const c of C) loaded(c.querySelector('img')); if (!root.classList.contains('back')) deal(); };
(async () => {
  tick(); setInterval(tick, 1000); size(); addEventListener('resize', size); document.addEventListener('visibilitychange', () => document.hidden || tick());
  let nav = ''; try { nav = performance.getEntriesByType('navigation')[0].type; } catch { } const bg = S.get('home') || (nav === 'back_forward' && S.get('bg')), card = S.get('card');
  if (bg) { // home from an invite: straight to the card it was opened from
    await Promise.race([Promise.all([document.fonts.ready, loaded(hall)]), wait(1500)]); inside(); if (card != null) { setX(+card); touched = true; scrollTo({ top: $('#fest').offsetTop, behavior: 'instant' }); } tune.begin(); return uncover(card != null ? C[cur] : $('#title'), bg);
  }
  const play = meet($('#hands'), A[innerWidth < 900 || $('#arms').offsetWidth * devicePixelRatio < 1150 ? 'handsm' : 'hands']), sound = tune.begin(true); await Promise.race([Promise.all([document.fonts.ready, loaded(ring), loaded($('#crest'))]), wait(5000)]); root.classList.add('set'); spin();
  let tapped = false; const tap = new Promise(r => { $('#hero').addEventListener('click', () => { tapped = true; r(); }); });
  const held = (async () => { if (calm || !await play(() => tapped)) { if (tapped) return; const s = $('#still'); s.src = A.still; await loaded(s); root.classList.add('still'); await wait(900); } root.classList.add('rest'); })();
  await Promise.race([tap, held.then(() => wait(9000)).then(() => sound).then(on => on ? 0 : tap)]); // with the song already playing it opens by itself; otherwise it waits for a touch anywhere, because only a touch lets a browser play sound
  $('#begin').disabled = true; await Promise.race([loaded(hall), wait(8000)]); root.classList.add('on'); if (!calm) await through(); inside();
})().catch(e => { console.error(e); inside(); });
