// Continuous corners, as on an iPhone: the curve eases into each side instead of starting at once. One shape in every browser.
// A corner inside another always has the outer radius less the space between them (see --r and --pad in front.css).
const rad = d => d * Math.PI / 180;
export const path = (w, h, r, foot = true, s = .6) => {
  const p = Math.min((1 + s) * r, w / 2, h / 2); r = Math.min(r, p); s = Math.max(0, Math.min(s, p / r - 1)); const arc = 90 * (1 - s), L = Math.sin(rad(arc / 2)) * r * Math.SQRT2, t = r * Math.tan(rad((90 - arc) / 4)), c = t * Math.cos(rad(45 * s)), d = c * Math.tan(rad(45 * s)), b = (p - L - c - d) / 3, a = 2 * b, f = v => v.toFixed(2), n = (...q) => q.map(f).join(' ');
  const turn = [[a, 0, a + b, 0, a + b + c, d], [L, L], [d, c, d, b + c, d, a + b + c]], at = ([x, y], k) => [[x, y], [-y, x], [-x, -y], [y, -x]][k], corner = k => { const g = v => v.reduce((o, _, i) => i % 2 ? o : [...o, ...at([v[i], v[i + 1]], k)], []); return `c${n(...g(turn[0]))}a${f(r)} ${f(r)} 0 0 1 ${n(...g(turn[1]))}c${n(...g(turn[2]))}`; };
  return `M${f(w - p)} 0${corner(0)}${foot ? `L${n(w, h - p)}${corner(1)}L${n(p, h)}${corner(2)}` : `L${n(w, h)}L0 ${f(h)}`}L0 ${f(p)}${corner(3)}Z`;
};
export const squircles = (sel, foot = () => true) => {
  const cut = e => { const w = e.offsetWidth, h = e.offsetHeight; if (!w || !h) return; e.style.clipPath = `path("${path(w, h, parseFloat(getComputedStyle(e).borderTopLeftRadius), foot(e))}")`; }, o = new ResizeObserver(L => L.forEach(q => cut(q.target)));
  document.querySelectorAll(sel).forEach(e => { e.classList.add('sq'); o.observe(e, { box: 'border-box' }); });
};
// the same shape with a thin line: the element's own border, or (line > 0) a hairline that many px inside the edge, its corners kept concentric
// the same shape for a button whose width changes while it is on the screen: corners drawn once, only the middle stretches, so nothing is redrawn or blinks
export const stretchy = sel => document.querySelectorAll(sel).forEach(e => {
  const c = getComputedStyle(e), r = parseFloat(c.borderTopLeftRadius), b = parseFloat(c.borderTopWidth), fill = c.backgroundColor, line = c.borderTopColor, X = Math.ceil(r * 1.6) + 1; let H = 0; e.classList.add('sd');
  const cut = () => { const h = e.offsetHeight, w = X * 2 + 10, k = 3; if (!h || h === H) return; H = h; const s = `<svg xmlns="http://www.w3.org/2000/svg" width="${w * k}" height="${h * k}" viewBox="0 0 ${w} ${h}"><path transform="translate(${b / 2} ${b / 2})" d="${path(w - b, h - b, r - b / 2)}" fill="${fill}" stroke="${line}" stroke-width="${b}"/></svg>`;
    e.style.background = 'none'; e.style.borderColor = 'transparent'; e.style.borderImage = `url("data:image/svg+xml,${encodeURIComponent(s)}") ${h * k / 2} ${X * k} fill / ${h / 2}px ${X}px stretch`; };
  new ResizeObserver(cut).observe(e, { box: 'border-box' }); cut();
});
export const drawn = (sel, inset = 0, gold = '#E3BE86') => {
  const cut = e => {
    const w = e.offsetWidth, h = e.offsetHeight; if (!w || !h) return; const c = getComputedStyle(e), k = e.ink ??= { f: c.backgroundColor, l: inset ? gold : c.borderTopColor, b: inset ? 1 : parseFloat(c.borderTopWidth) || 0 }, r = parseFloat(c.borderTopLeftRadius), o = inset || k.b / 2;
    const g = (d, q) => `<path transform="translate(${o} ${o})" d="${d}" ${q}/>`, full = `<path d="${path(w, h, r)}" fill="${k.f}"/>`, rim = k.b ? g(path(w - 2 * o, h - 2 * o, Math.max(2, r - o)), `fill="${inset ? 'none' : k.f}" stroke="${k.l}" stroke-width="${k.b}"`) : '';
    e.style.background = `url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}">${inset || !k.b ? full : ''}${rim}</svg>`)}") border-box 0 0/100% 100% no-repeat`; e.style.borderColor = 'transparent'; if (inset) e.style.clipPath = `path("${path(w, h, r)}")`;
  }, o = new ResizeObserver(L => L.forEach(q => cut(q.target)));
  document.querySelectorAll(sel).forEach(e => { e.classList.add('sd'); o.observe(e, { box: 'border-box' }); });
};
