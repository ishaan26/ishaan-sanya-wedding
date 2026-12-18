// node tools/border.mjs : the flat floral border round the tall card on wide screens, one drawing per invite (site/<invite>/a/border.svg)
// Units: the card is 640 x 1000. The drawing is 1060 x 1176, the card in its middle, so it scales with the card and never moves.
import fs from 'fs'; import { path } from '../src/squircle.js';
const W = 640, H = 1000, MX = 210, MY = 88, PAD = 15, f = v => +v.toFixed(1), R = d => d * Math.PI / 180;
let seed = 7; const rnd = (a = 0, b = 1) => { seed = (seed * 16807) % 2147483647; return a + (b - a) * seed / 2147483647; };
const at = (x, y, a, s) => `<g transform="translate(${f(x)} ${f(y)}) rotate(${f(a)}) scale(${s})">${'%'}</g>`, put = (x, y, a, s, d) => at(x, y, a, f(s * 100) / 100).replace('%', d);
const ring = (n, d, q, o = 0) => Array.from({ length: n }, (_, i) => `<path transform="rotate(${f(o + i * 360 / n)})" d="${d}" ${q}/>`).join('');
// petals point up from the middle; a flower is about 100 across
const ROUND = 'M0 0C-16-8-27-24-23-38C-20-50-8-51 0-46C8-51 20-50 23-38C27-24 16-8 0 0Z', WIDE = 'M0 0C-22-8-32-24-27-37C-21-50-9-50 0-48C9-50 21-50 27-37C32-24 22-8 0 0Z', POINT = 'M0 0C-17-14-18-34 0-53C18-34 17-14 0 0Z', FRILL = 'M0 0L-11-42Q-9-50-4-47Q0-53 4-47Q9-50 11-42Z';
const K = (c, e, w = 1.3) => `fill="${c}" stroke="${e}" stroke-width="${w}" stroke-linejoin="round"`, sc = (s, d) => `<g transform="scale(${s})">${d}</g>`;
const flower = {
  rose: ([a, b, c, e]) => ring(6, WIDE, K(a, e)) + sc(.78, ring(5, WIDE, K(b, e, 1.6), 24)) + sc(.54, ring(5, WIDE, K(c, e, 2.2), 58)) + sc(.32, ring(3, WIDE, K(b, e, 3.4), 10)) + `<path d="M-5 2C-6-6 5-8 6-1C6 4 0 5-1 1" fill="none" stroke="${e}" stroke-width="1.5" stroke-linecap="round"/>`,
  open: ([a, b, c, e], m) => ring(5, ROUND, K(a, e)) + ring(5, 'M0-12V-31M-5-12L-9-27M5-12L9-27', `fill="none" stroke="${b}" stroke-width="1.8" stroke-linecap="round"`) + `<circle r="9.5" fill="${m}"/>` + ring(9, 'M0-14.5V-14.4', `stroke="${m}" stroke-width="4.4" stroke-linecap="round"`),
  marigold: ([a, b, c, e]) => ring(16, FRILL, K(a, e, 1)) + sc(.77, ring(14, FRILL, K(b, e, 1.3), 9)) + sc(.54, ring(11, FRILL, K(c, e, 1.8))) + sc(.3, ring(8, FRILL, K(b, e, 3), 20)),
  lotus: ([a, b, c, e], m) => ring(9, POINT, K(a, e)) + sc(.8, ring(8, POINT, K(b, e, 1.5), 20)) + sc(.56, ring(7, POINT, K(c, e, 2))) + `<circle r="8" fill="${m}"/>`,
};
const LEAF = 'M0 0C-15-14-15-38 0-58C15-38 15-14 0 0Z', leaf = (x, y, a, s, [g, v]) => put(x, y, a, s, `<path d="${LEAF}" fill="${g}"/><path d="M0 0V-46M0-15L-6-23M0-15L6-23M0-28L-5-35M0-28L5-35" fill="none" stroke="${v}" stroke-width="1.5" stroke-linecap="round"/>`);
// a bending stem with paired leaves and a bud or berries at its tip
const sprig = (x, y, a, L, bend, P, tip) => {
  let s = '', px = x, py = y, d = `M${f(x)} ${f(y)}`, n = Math.max(3, Math.round(L / 21)), q = L / n, t = a, out = '';
  for (let i = 1; i <= n; i++) { t += bend / n; px += Math.sin(R(t)) * q; py -= Math.cos(R(t)) * q; d += `L${f(px)} ${f(py)}`; const k = .62 - .26 * i / n, g = P.leaf[i % P.leaf.length]; if (i < n) out += leaf(px, py, t - 52, k, g) + leaf(px, py, t + 52, k, g); }
  s += `<path d="${d}" fill="none" stroke="${P.stem}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>` + out;
  if (tip === 'bud') { const c = P.f[1][1]; s += put(px, py, t, .42, `<path d="M0 6C-20 0-19-28 0-42C19-28 20 0 0 6Z" ${K(c[0], c[3], 2.4)}/><path d="M0 6C-4-10 2-26 0-42C19-28 20 0 0 6Z" fill="${c[1]}"/><path d="M0 8C-15 8-17-6-15-14C-9-8-5-6 0-9C5-6 9-8 15-14C17-6 15 8 0 8Z" fill="${P.leaf[0][0]}"/>`); }
  else if (tip === 'berry') s += [[0, -7], [-8, -1], [8, -1]].map(([u, v]) => put(px, py, t, 1, `<circle cx="${u}" cy="${v}" r="4.6" fill="${P.dot}"/><circle cx="${u - 1.3}" cy="${v - 1.5}" r="1.4" fill="${P.mat}"/>`)).join(''); else s += leaf(px, py, t, .5, P.leaf[0]);
  return s;
};
const GREEN = [['#6F8A62', '#A9BD9A'], ['#8DA57E', '#C2D0B4'], ['#587350', '#93AB86']];
const RED = ['#8F1F38', '#A92D48', '#C0455D', '#661024'], BLUSH = ['#EDB9B4', '#F4CDC6', '#FAE0DA', '#CF8F8B'], IVORY = ['#F7EBDB', '#FDF6EA', '#FFFDF7', '#D4B999'];
const D = { // f: the flowers, largest first
  vyah2: { f: [['rose', ['#D9652B', '#E98444', '#F4A566', '#A9431A']], ['rose', ['#F9E9D6', '#FFF6E9', '#FFFDF8', '#D9A67C']], ['open', ['#B93A26', '#8C2416', '', '#8C2416'], '#F6C877'], ['open', ['#FFF6E9', '#E8B98C', '', '#D9A67C'], '#D9652B']], leaf: GREEN, stem: '#6A8059', dot: '#B93A26', mat: '#FFF8EC', line: '#B9793F' },
  bhajan2: { f: [['lotus', ['#D67FA8', '#EBA3C0', '#F9CCDB', '#A9557F'], '#F2CF86'], ['lotus', ['#E9D8F1', '#F5EAF8', '#FFFAFF', '#AE92C4'], '#F2CF86'], ['open', ['#B99AD8', '#8D6DB2', '', '#7F5FA6'], '#F2CF86'], ['open', ['#FBEFF6', '#D9A9C6', '', '#C48FB2'], '#E9B65C']], leaf: [['#7FA08E', '#B4CBBF'], ['#9AB8A6', '#CADBD1'], ['#678A78', '#9DBBAB']], stem: '#8DAE9B', dot: '#F2CF86', mat: '#FBF4FA', line: '#C9A45E' },
  haldi2: { f: [['marigold', ['#E58A12', '#F2A426', '#FBBF4A', '#B8600A']], ['rose', ['#D9477F', '#E76A99', '#F394B5', '#A92A5C']], ['marigold', ['#FBC23A', '#FFD35F', '#FFE08A', '#CF8A12']], ['open', ['#FFFDF6', '#F0C777', '', '#DDAF62'], '#E58A12']], leaf: GREEN, stem: '#66804F', dot: '#D9477F', mat: '#FFF9E8', line: '#B9791F' },
  cocktail2: { f: [['rose', RED], ['rose', ['#E79AA2', '#F0B4B6', '#F8D0CE', '#C06A77']], ['open', ['#FFF7F0', '#E3B3A6', '', '#D39C90'], '#C9965A'], ['open', ['#C6566B', '#8F2A41', '', '#8F2A41'], '#F0C684']], leaf: [['#B98B57', '#E3C79D'], ['#CFA873', '#F0DDBD'], ['#A27645', '#D3B184']], stem: '#A98050', dot: '#8F1F38', mat: '#FFF8F3', line: '#C9965A' },
  saant2: { f: [['rose', ['#F6F0DC', '#FDFAEE', '#FFFFFB', '#C5BC8C']], ['open', ['#FFFFFB', '#D9CF97', '', '#C5BC8C'], '#E0B33C'], ['rose', ['#EDD27A', '#F5E09A', '#FBEDBF', '#BE9C3C']], ['open', ['#F3DC8C', '#CFAE4A', '', '#BE9C3C'], '#8F7A2C']], leaf: [['#5C8048', '#9DB98A'], ['#7C9C66', '#B6CBA4'], ['#456737', '#86A475']], stem: '#557742', dot: '#E0B33C', mat: '#FFFEF6', line: '#A99A50' },
  music2: { f: [['rose', ['#C98B34', '#DDA750', '#EFC57E', '#8A5A1B']], ['rose', ['#F1DFBE', '#F9EDD5', '#FFF9EC', '#C39D63']], ['open', ['#8E3B22', '#5F2112', '', '#5F2112'], '#F0D29A'], ['open', ['#F9EDD5', '#D6AE6B', '', '#C39D63'], '#B9772A']], leaf: [['#9A7238', '#C9A669'], ['#B58D4F', '#DEC391'], ['#7D5A29', '#B18D55']], stem: '#A67D42', dot: '#F0D29A', mat: '#F8ECD4', line: '#C79A4C' },
  wedding2: { f: [['rose', RED], ['rose', BLUSH], ['rose', IVORY], ['open', ['#FFFBF3', '#E6C9A6', '', '#D4B999'], '#C9A05A']], leaf: GREEN, stem: '#6A8059', dot: '#8F1F38', mat: '#FFFBF3', line: '#C4A068' },
};
for (const [id, P] of Object.entries(D)) {
  seed = 7; const F = (i, x, y, r, a = rnd(0, 72)) => put(x, y, a, r / 50, flower[P.f[i][0]](P.f[i][1], P.f[i][2])); let back = '', top = '';
  // one corner, drawn at the top left: x runs out to the left, y out to the top. big: the fuller of the two kinds
  const corner = big => {
    const S = big ? 1 : .8, [A, B] = big ? [0, 1] : [1, 0], g = (x, y) => [x * S, y * S];
    let b = '', t = ''; for (const [x, y, a, L, c, tip] of [[-30, 60, -78, 128, 34, 'bud'], [-30, 120, -108, 112, -40, 'berry'], [-20, 10, -48, 104, -26, 'berry'], [-36, 190, -168, 120, 24, 'bud'], [80, -22, 66, 118, 26, 'berry'], [150, -18, 96, 100, -12, 'bud'], [-40, 150, -130, 96, 18, '']]) b += sprig(...g(x, y), a, L * S, c, P, tip);
    for (const [x, y, a, k] of [[-52, 4, -70, 1.15], [-46, -18, -38, .95], [26, -34, 14, .72], [-62, 62, -98, 1.1], [-40, 128, -140, .95], [98, -26, 52, .85], [-58, 96, -116, 1]]) b += leaf(...g(x, y), a, k * S, P.leaf[(x & 3) % 3]);
    for (const [i, x, y, r] of [[2, -62, 104, 25], [3, 62, -38, 21], [B, -30, 82, 41], [B, 72, -8, 34], [A, -14, 6, 62], [3, -70, 42, 20], [2, 118, -14, 22], [3, -24, 138, 23], [2, -12, 172, 16], [3, 148, -8, 14]]) t += F(i, ...g(x, y), r * S);
    return [b, t];
  };
  for (const [big, m] of [[1, `translate(-15 -10)`], [0, `translate(${W + 14} -10) scale(-1 1)`], [0, `translate(-14 ${H + 10}) scale(1 -1)`], [1, `translate(${W + 15} ${H + 10}) rotate(180)`]]) { const [b, t] = corner(big); back += `<g transform="${m}">${b}</g>`; top += `<g transform="${m}">${t}</g>`; }
  // between the corners: a slow wave of stem along each side, its leaves turning with it, a small flower at each crest
  const run = (x0, y0, x1, y1, n, amp, off, k) => {
    const L = Math.hypot(x1 - x0, y1 - y0), ux = (x1 - x0) / L, uy = (y1 - y0) / L, nx = uy, ny = -ux, P2 = t => { const w = off + amp * Math.sin(t * n * Math.PI); return [x0 + ux * L * t + nx * w, y0 + uy * L * t + ny * w]; }; let d = ''; const N = n * 12;
    for (let i = 0; i <= N; i++) d += (i ? 'L' : 'M') + P2(i / N).map(f).join(' '); back += `<path d="${d}" fill="none" stroke="${P.stem}" stroke-width="2.4" stroke-linecap="round"/>`;
    const deg = Math.atan2(ux, -uy) * 180 / Math.PI, M = Math.round(L / 19); for (let i = 1; i < M; i++) { const [x, y] = P2(i / M), [a, b] = P2((i + .2) / M), g = Math.atan2(a - x, -(b - y)) * 180 / Math.PI; back += leaf(x, y, g + (i % 2 ? 48 : -48), (i % 3 ? .58 : .7) * k, P.leaf[i % 3]); }
    for (let i = 0; i < n; i++) { const [x, y] = P2((i + .5) / n), q = i % 2 ? 1 : 0, o = q ? 13 : -13; top += F(q ? 2 : 3, x + nx * -o * .4, y + ny * -o * .4, (q ? 22 : 19) * k) + F(q ? 3 : 2, x + ux * 25 * k, y + uy * 25 * k + (ux ? -5 : 0), 11 * k); }
  };
  run(0, H - 190, 0, 190, 5, 11, 42, 1); run(W, 190, W, H - 190, 5, 11, 42, 1); run(170, 0, W - 150, 0, 3, 7, 30, .86); run(W - 170, H, 150, H, 3, 7, 30, .86);
  const mat = `<path transform="translate(${-PAD} ${-PAD})" d="${path(W + 2 * PAD, H + 2 * PAD, 24 + PAD)}" fill="${P.mat}"/><path transform="translate(-6 -6)" d="${path(W + 12, H + 12, 30)}" fill="none" stroke="${P.line}" stroke-width="1.6"/>`;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${-MX} ${-MY} ${W + 2 * MX} ${H + 2 * MY}">${back}${top}${mat}</svg>`.replace(/undefined/g, 'none'); fs.writeFileSync(`site/${id}/a/border.svg`, svg); console.log(id, (svg.length / 1024).toFixed(0), 'KB');
}
