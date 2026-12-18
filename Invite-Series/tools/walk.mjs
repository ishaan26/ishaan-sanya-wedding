// Walks through an invite like a guest: node tools/walk.mjs <outdir> [w] [h] [path=/bhajan/] [full url]
// Saves a picture at every rest and several during each glide, checks buttons, the lamps, and errors.
import { createRequire } from 'module'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)), root = path.join(here, '../site'), pp = createRequire(pathToFileURL(path.join(here, '../../Haldi-Film/package.json')))('puppeteer-core');
const MT = { '.html': 'text/html', '.png': 'image/png', '.ico': 'image/x-icon', '.js': 'text/javascript', '.webp': 'image/webp', '.mp3': 'audio/mpeg', '.mp4': 'video/mp4', '.woff2': 'font/woff2', '.jpg': 'image/jpeg' };
const sv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': MT[path.extname(f)] }); fs.createReadStream(f).pipe(r); }).listen(0, '127.0.0.1'); await new Promise(r => sv.on('listening', r));
const [out, w = 390, h = 844, at = '/bhajan/', url] = process.argv.slice(2), wait = ms => new Promise(r => setTimeout(r, ms)), small = +w < 700; fs.mkdirSync(out, { recursive: true });
const b = await pp.launch({ executablePath: 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', headless: true, args: ['--use-angle=d3d11', '--ignore-gpu-blocklist', '--mute-audio'] });
const g = await b.newPage(); let errs = 0, n = 0; g.on('pageerror', e => { errs++; console.log('ERR', e.message); }); g.on('console', m => m.type() === 'error' && (errs++, console.log(m.text().slice(0, 900)))); g.on('requestfailed', r => console.log('FAIL', r.url(), r.failure()?.errorText));
await g.setViewport({ width: +w, height: +h, deviceScaleFactor: small ? 2 : 1, isMobile: small, hasTouch: small });
const snap = async k => { await g.screenshot({ path: `${out}/${String(n++).padStart(2, '0')}_${k}.jpg`, type: 'jpeg', quality: 88 }); };
await g.goto(url || `http://127.0.0.1:${sv.address().port}${at}`); await wait(350); await snap('loader'); await g.waitForSelector('html.ready, html.plain', { timeout: 60000 }); await wait(1300); console.log('state', await g.evaluate(() => document.documentElement.className)); await snap('doors');
const press = s => small ? g.tap(s) : g.click(s);
const st = () => g.evaluate(() => { const top = s => { const e = document.querySelector(s), q = e.getBoundingClientRect(); return e.classList.contains('off') ? 'hidden' : `${q.width | 0}x${q.height | 0}${document.elementFromPoint(q.x + q.width / 2, q.y + q.height / 2)?.closest('button') === e ? '' : ' BLOCKED'}`; }; return `at ${invite.at().toFixed(3)} | Back ${top('#back')} | ${document.querySelector('#next').textContent} ${top('#next')} | date ${document.documentElement.classList.contains('wiped')}`; });
const rest = async k => { console.log(k, await st()); await snap(k); };
await press('#seal'); for (const t of [700, 700, 800]) { await wait(t); await snap('opening'); } await wait(2400); await rest('title');
const glide = async k => { for (let i = 0; i < 4; i++) { await wait(430); await snap(k); } await wait(2300); };
await press('#next'); await glide('to_date'); await rest('thali');
{ const [x, y] = await g.evaluate(() => { const r = document.querySelector('#stage').getBoundingClientRect(), u = parseFloat(getComputedStyle(document.querySelector('#stage')).getPropertyValue('--u')); return [r.left + r.width / 2 + 250 * u, r.top + r.height / 2 + 150 * u]; }); small ? await g.touchscreen.tap(x, y) : await g.mouse.click(x, y); }
for (let i = 0; i < 3; i++) { await wait(800); await snap('lighting'); } await wait(2600); await rest('date');
await press('#next'); await glide('to_venue'); await rest('venue'); console.log('links', await g.evaluate(() => ['#map', '#cal'].map(s => { const e = document.querySelector(s), q = e.getBoundingClientRect(); return `${s} ${q.width | 0}x${q.height | 0} ${document.elementFromPoint(q.x + q.width / 2, q.y + q.height / 2) === e ? 'ok' : 'BLOCKED'}`; }).join(' ')));
await press('#next'); await glide('to_end'); await rest('end');
for (const k of ['b_venue', 'b_date', 'b_title']) { await press('#back'); await wait(4600); console.log(k, await st()); } await snap('b_title');
console.log('song playing', await g.evaluate(() => !document.querySelector('#song').paused), '| sharpness', await g.evaluate(() => document.querySelector('#gl').width), '| errors', errs); await b.close(); sv.close(); process.exit();
