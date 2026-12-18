// node tools/home.mjs : writes site/index.html, one readable page with every card in it even before any script runs
import { build } from 'esbuild'; import fs from 'fs'; import { createHash } from 'crypto';
const ver = f => createHash('sha1').update(fs.readFileSync(`site/${f}`)).digest('hex').slice(0, 8); // new pictures always get a new address, so nobody sees old ones
const ev = await build({ entryPoints: ['src/events.js'], bundle: true, format: 'esm', write: false }), { default: events } = await import('data:text/javascript;base64,' + Buffer.from(ev.outputFiles[0].text).toString('base64'));
// y: where the name sits in the window, s: its size, k: its colour, bg: the colour its own loader uses
// w: the colour behind the card, p: the card, i: its text, a: numerals and trim, b and x: the button and its text. Day functions are light, evenings are dark
const D = '#8C1B10', how = {
  vyah: { y: 42, s: 18.5, k: D, bg: '#1F4A38', t: ['Vyah', 'Hath'], live: 'a-kite', c: ['#7C1F14', '#FFF1D2', '#4A150C', '#B3261E', '#B3261E', '#FFF3DC'] },
  bhajan: { y: 31, s: 14.6, k: '#FFF1CF', bg: '#171B52', t: ['Bhajan', 'Sandhya'], live: 'a-fire', top: 1, c: ['#10143F', '#1E2366', '#FFF1CF', '#FFC66B', '#FFC66B', '#171B52'] },
  haldi: { y: 36, s: 15.5, k: D, bg: '#5A0F0F', t: ['Haldi'], fall: '6,7,7', c: ['#E59A14', '#FFF6DC', '#5A0F0F', '#B5420E', '#8C1B10', '#FFF3DC'] },
  saant: { y: 36, s: 19.5, k: D, bg: '#274F34', t: ['Sant'], live: 'a-fire', c: ['#1C4A2D', '#F3F0D2', '#17381F', '#2C6B3C', '#1F5A33', '#FFF8DF'] },
  music: { y: 39, s: 15, k: '#FFC06A', bg: '#241037', t: ['Musical', 'Night'], mid: 'a-eq', live: 'a-ball', c: ['#190A2B', '#32145A', '#FFEFD9', '#FFB45A', '#FFB45A', '#2A0F49'] },
  wedding: { y: 30.5, s: 15.5, k: '#FFE3A1', bg: '#5A0A18', t: ['Wedding'], mid: 'a-fw', live: 'a-fire', top: 1, fall: '0,1,2', c: ['#4A0615', '#6E0D20', '#FFF1CF', '#FFD27A', '#FFE3A1', '#5A0A18'] },
};
const esc = s => s.replace(/&/g, '&amp;'), img = (f, c) => fs.existsSync(`site/home/${f}.webp`) ? `<img${c ? ` class="live ${c}"` : ''} src="home/${f}.webp" alt="" width="952" height="1170" loading="lazy">` : '', wrap = (cls, inner) => inner && `<div class="${cls}">${inner}</div>`;
const left = ['days', 'hours', 'min', 'sec'].map(x => `<div><b>00</b><small>${x}</small></div>`).join(''), date = e => e.day.match(/^(\w+), (\d+) (\w+)$/).slice(1), vars = h => ['q', 'p', 'i', 'a', 'b', 'x'].map((n, j) => `--${n}:${h.c[j]}`).join(';');
const cards = events.map(e => {
  const h = how[e.id], live = wrap(h.top ? 'over' : 'mid', img(`${e.id}_live`, h.live)), [wd, n, mo] = date(e);
  return `<li id="c-${e.id}" style="${vars(h)};view-transition-name:c-${e.id}"><a class="card" href="${e.id}/" data-bg="${h.bg}"><div class="art" style="--c:${h.bg}"><div class="win" style="--y:${h.y}%;--s:${h.s}cqw;--k:${h.k}">${wrap('far', img(`${e.id}_far`))}${wrap('mid', img(`${e.id}_mid`, h.mid))}${h.top ? '' : live}${h.fall ? `<div class="fall" data-c="${h.fall}"></div>` : ''}<h3>${h.t.map(x => `<span>${x}</span>`).join(' ')}</h3>${wrap('gate', img(`${e.id}_near`))}${h.top ? live : ''}</div></div>
<div class="info"><span class="state">2027</span><b class="num" aria-hidden="true">${n}</b><div><p class="u nm">${e.name}</p><p class="u dt"><span class="sr">${n} </span>${mo}</p><p class="w">${wd}, ${e.time}</p></div><div class="where"><p class="pl">${esc(e.place)}</p><p class="p">${esc(e.at).replace('no. ', 'no.&nbsp;')}</p></div><div class="count" role="timer" aria-label="Time left">${left}</div><span class="open">Open invitation <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></span></div><span class="shade"></span></a></li>`;
}).join('\n');
const rail = events.map(e => `<a id="r-${e.id}" href="#c-${e.id}" style="${vars(how[e.id])}"><b>${date(e)[1]}</b><span>${e.name}</span></a>`).join('');
const lamps = [9, 24, 76, 91].map((x, i) => `<span style="left:${x}%${i % 3 ? ';scale:.72;transform-origin:50% 100%' : ''}"><svg viewBox="0 0 24 50" style="animation-delay:-${(i * .37).toFixed(2)}s"><path d="M12 1C14 12 23 22 23 34a11 15 0 0 1-22 0C1 22 10 12 12 1Z" fill="#FF8A1E"/><path d="M12 18c2 7 6 11 6 18a6 10 0 0 1-12 0c0-7 4-11 6-18Z" fill="#FFE08A"/></svg><img src="home/lamp.webp" alt=""></span>`).join('');
const js = (await build({ entryPoints: ['src/home.js'], bundle: true, minify: true, format: 'iife', target: 'es2020', write: false })).outputFiles[0].text.replace(/<\/script/g, '<\\/script');
const files = Object.fromEntries(fs.readdirSync('site/home').filter(f => /^(handsm?\d|lantern|\w+_(cover|seal))\.webp$|\.mp[34]$/.test(f)).map(f => [f.split('.')[0], `home/${f}`]));
let t = fs.readFileSync('tools/home.html', 'utf8'); for (const [k, v] of Object.entries({ css: fs.readFileSync('tools/home.css', 'utf8'), lamps, rail, cards, files: JSON.stringify(files), js })) t = t.replace(`{{${k}}}`, () => v);
t = t.replace(/home\/(\w+)\.(webp|mp4|mp3)/g, m => `${m}?v=${ver(m)}`); fs.writeFileSync('site/index.html', t);
for (const f of ['cormorant-upright-latin-600-normal.woff2', 'jost-latin-500-normal.woff2']) fs.copyFileSync(`site/vyah/a/${f}`, `site/home/${f}`);
console.log('home', (t.length / 1024).toFixed(0), 'KB');
