// What lies over each card's window, and how it opens. One canvas per card: a phone carries one layer instead of forty.
const { PI, sin, cos, hypot, abs, min, max } = Math, clamp = (x, a = 0, b = 1) => min(b, max(a, x)), soft = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); }, inn = x => x * x, range = n => [...Array(n).keys()], rad = d => d * PI / 180;
const load = n => { const m = new Image; m.src = A[n]; return m.decode().then(() => m); };
const sheet = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d')); return c; };
const dim = (m, k) => sheet(m.width, m.height, c => { c.drawImage(m, 0, 0); c.globalCompositeOperation = 'source-atop'; c.fillStyle = `rgba(0,0,0,${k})`; c.fillRect(0, 0, m.width, m.height); });

// each: the pictures it needs, how long it runs (ms), and how it looks t ms in, on a w x h window
const lids = {
  // the phulkari is drawn up like a blind, highest in the middle
  vyah: { ms: 1750, draw: (c, w, h, [m], t) => { const n = Math.round(w / 5); for (let i = 0; i < n; i++) { const x = i / n * w, p = clamp((t - inn(abs(i / n - .5) * 2) * 330) / 1400), y = .014 * sin(min(1, p / .2) * PI) * (p < .2) - 1.04 * soft(.1, 1, p) * (.4 + .6 * p); c.drawImage(m, i / n * m.width, 0, m.width / n, m.height, x, y * h, w / n + .6, h * 1.005); } } },
  // a lotus: sixteen petals turn outward
  bhajan: { ms: 1650, prep: ([m]) => [m, dim(m, .18)], draw: (c, w, h, [m, d], t) => {
    c.globalAlpha = 1 - soft(250, 800, t); c.fillStyle = '#8E1B57'; c.fillRect(0, 0, w, h); c.globalAlpha = 1; const W = w * .52, H = W * 693 / 380;
    for (const i of range(16)) { const a = i % 8 * 45 + (i < 8 ? 22.5 : 0), p = clamp((t - (i < 8 ? 200 : 0) - i % 8 * 28) / 1250), e = soft(.12, 1, p) * (.55 + .45 * p), g = sin(min(1, p / .3) * PI / 2) * 8; if (p >= 1) continue; c.save(); c.translate(w / 2, h / 2); c.rotate(rad(a + g + e * 42)); c.translate(0, -e * 1.35 * H); const s = 1 + .03 * sin(min(1, p * 3) * PI) - .2 * e; c.drawImage(i < 8 ? d : m, -W / 2 * s, -H * s, W * s, H * s); c.restore(); }
  } },
  // two silk halves are gathered to the sides
  haldi: { ms: 1750, draw: (c, w, h, [m], t) => { for (const j of [0, 1]) { const p = clamp((t - j * 70) / 1650), k = 1 - .7 * soft(0, .62, p) - .16 * soft(.55, 1, p), x = -.06 * soft(.6, .85, p) - .3 * soft(.75, 1, p), q = rad(8 * sin(clamp(p / .85) * PI)); c.save(); c.translate(j ? w * 1.01 : -w * .01, -h * .01); c.scale(j ? -1 : 1, 1); c.translate(x * w * .53, 0); c.transform(k, 0, Math.tan(q) * k * .5, 1, 0, 0); c.drawImage(m, 0, 0, w * .53, h * 1.02); c.restore(); } } },
  // banana leaves are parted by hand
  saant: { ms: 1650, prep: ([m]) => [m, dim(m, .2)], draw: (c, w, h, [m, d], t) => {
    c.globalAlpha = 1 - soft(300, 800, t); c.fillStyle = '#143D22'; c.fillRect(0, 0, w, h); c.globalAlpha = 1; const W = w * .39, H = W * 866 / 260;
    for (const up of [1, 0]) for (const i of range(6)) { const s = i < 3 ? -1 : 1, a = up ? s : -s, p = clamp((t - (3 - abs(i - 2.5)) * 55 - up * 120) / 1350), e = soft(.12, 1, p) * p; if (p >= 1) continue; c.save(); c.translate(w * (-.11 + i * .166) + W / 2 + s * e * 1.5 * W, up ? h * 1.12 : -h * .12); c.rotate(rad(-a * 3 * sin(min(1, p / .3) * PI) + a * 62 * e)); if (up) c.scale(1, -1); c.drawImage(up ? d : m, -W / 2, 0, W, H); c.restore(); }
  } },
  // mirror tiles flip away from the centre outwards; the cells follow the picture's own tiles
  music: { ms: 1500, draw: (c, w, h, [m], t) => {
    const X = [0, 70, 310, 550, 790, 1030, 1220], Y = [0, 90, 330, 570, 810, 1050, 1290, 1500];
    for (let j = 0; j < 7; j++) for (let i = 0; i < 6; i++) { const a = X[i], b = Y[j], W = X[i + 1] - a, H = Y[j + 1] - b, p = clamp((t - hypot(a + W / 2 - 610, b + H / 2 - 750) * .95) / 560), e = soft(0, 1, p) * (.5 + .5 * p); if (p >= 1) continue; const k = cos(e * PI / 2), s = 1 - .16 * e, kx = (i + j) % 2 ? k * s : s, ky = (i + j) % 2 ? s : k * s, x = (a + W / 2) / 1220 * w, y = (b + H / 2) / 1500 * h, ww = W / 1220 * w * kx + .7, hh = H / 1500 * h * ky + .7, q = m.width / 1220, r = m.height / 1500; c.drawImage(m, a * q, b * r, W * q, H * r, x - ww / 2, y - hh / 2, ww, hh); if (p > 0) { c.fillStyle = `rgba(255,236,200,${.5 * sin(e * PI) ** 2})`; c.fillRect(x - ww / 2, y - hh / 2, ww, hh); } }
  } },
  // two carved doors swing inward
  wedding: { ms: 1700, draw: (c, w, h, [m], t) => {
    const p = clamp(t / 1700), a = rad(3 * sin(min(1, p / .3) * PI) + 94 * soft(.1, 1, p) * (.6 + .4 * p)), P = 3 * w, n = Math.round(w / 2 / 4); if (p >= 1) return;
    for (const s of [-1, 1]) for (let i = n - 1; i >= 0; i--) { const at = u => { const z = u * w / 2 * sin(a), k = P / (P + z); return [w / 2 + s * (w / 2 - u * w / 2 * cos(a)) * k, k]; }, [x0, k] = at(i / n), [x1] = at((i + 1) / n), u = s < 0 ? i / n / 2 : 1 - (i + 1) / n / 2; if ((x1 - x0) * -s <= 0) continue; c.drawImage(m, u * m.width, 0, m.width / n / 2, m.height, min(x0, x1) - .4, h / 2 - h / 2 * k, abs(x1 - x0) + .8, h * k); }
    if (p > 0) { c.globalCompositeOperation = 'source-atop'; c.fillStyle = `rgba(27,3,8,${.6 * p})`; c.fillRect(0, 0, w, h); c.globalCompositeOperation = 'source-over'; }
  } },
};
// the lock: [move right, move down, turn, size, see-through] p of the way through, in its own widths
const drop = r => p => { const u = sin(min(1, p / .6) * PI) * (p < .6), f = inn(max(0, p - .28) / .72); return [0, -.09 * u + 3.3 * f, r * f, 1 + .07 * u, 1]; };
const locks = { vyah: drop(46), saant: drop(-50), bhajan: p => [0, 0, 120 * p * p, p < .55 ? 1 + .18 * soft(0, .55, p) : 1.18 - .98 * soft(.55, 1, p), 1 - soft(.6, 1, p)], music: p => [2.6 * inn(max(0, p - .4) / .6), 0, 200 * soft(0, .45, p) * (p < .45) + (p >= .45) * (200 + 420 * ((p - .45) / .55) ** 1.4), 1 + .08 * sin(min(1, p / .7) * PI), 1] };

export const lid = (win, id, bg) => {
  const cv = document.createElement('canvas'), r = win.getBoundingClientRect(), k = min(devicePixelRatio || 1, 2), w = win.offsetWidth, h = win.offsetHeight, c = cv.getContext('2d'), L = lids[id]; cv.className = 'cov'; cv.width = w * k; cv.height = h * k; c.scale(k, k); c.fillStyle = bg; c.fillRect(0, 0, w, h); win.append(cv); let pics = null, seal = null, S = w * .38;
  const at = t => { if (!pics) return; c.clearRect(0, 0, w, h); L.draw(c, w, h, pics, t); if (seal) { const p = clamp(t / 1100); if (p < 1) { const [x, y, a, s, o] = locks[id](p); c.save(); c.globalAlpha = o; c.translate(w / 2 + x * S, h / 2 + y * S); c.rotate(rad(a)); c.drawImage(seal, -S * .75 * s, -S * .75 * s, S * 1.5 * s, S * 1.5 * s); c.restore(); } } };
  const ready = Promise.all([load(id + '_cover'), locks[id] && load(id + '_seal')]).then(([a, b]) => { pics = L.prep ? L.prep([a]) : [a]; if (b) { const q = Math.round(S * 1.5 * k); seal = sheet(q, q, c => { c.shadowColor = '#0006'; c.shadowBlur = 6 * k; c.shadowOffsetY = 7 * k; c.drawImage(b, q / 6, q / 6, q / 1.5, q / 1.5); }); } at(0); });
  cv.at = at; cv.ms = L.ms; // used by the test tools
  return { cv, open: () => ready.then(() => new Promise(done => { let t = 0, l = performance.now(); const go = n => { t += min(34, max(0, n - l)); l = n; at(t); t < L.ms ? requestAnimationFrame(go) : done(); }; requestAnimationFrame(go); })).catch(() => { }).then(() => cv.remove()) };
};
