// Goes through the whole invitation with only Back and Next: node tools/nav.mjs <outdir> [w] [h]
import { createRequire } from 'module'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)), root = path.join(here, '../site'), pp = createRequire(pathToFileURL(path.join(here, '../../Haldi-Film/package.json')))('puppeteer-core');
const MT = { '.html': 'text/html', '.png': 'image/png', '.ico': 'image/x-icon', '.js': 'text/javascript', '.webp': 'image/webp', '.mp3': 'audio/mpeg', '.woff2': 'font/woff2', '.jpg': 'image/jpeg' };
const sv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': MT[path.extname(f)] }); fs.createReadStream(f).pipe(r); }).listen(0, '127.0.0.1'); await new Promise(r => sv.on('listening', r));
const [out, w = 390, h = 844] = process.argv.slice(2), wait = ms => new Promise(r => setTimeout(r, ms)); fs.mkdirSync(out, { recursive: true });
const b = await pp.launch({ executablePath: 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', headless: true, args: ['--use-angle=d3d11', '--ignore-gpu-blocklist', '--mute-audio'] });
const g = await b.newPage(); let errs = 0; g.on('pageerror', e => { errs++; console.log('ERR', e.message); }); g.on('console', m => m.type() === 'error' && (errs++, console.log(m.text().slice(0, 300))));
await g.setViewport({ width: +w, height: +h, deviceScaleFactor: 2, isMobile: true, hasTouch: true }); await g.goto(process.argv[5] || `http://127.0.0.1:${sv.address().port}/`); await g.waitForSelector('html.ready'); await wait(500); await g.tap('#seal'); await wait(5300);
const st = () => g.evaluate(() => { const top = s => { const e = document.querySelector(s), q = e.getBoundingClientRect(); return e.classList.contains('off') ? 'hidden' : `${q.width | 0}x${q.height | 0}${document.elementFromPoint(q.x + q.width / 2, q.y + q.height / 2)?.closest('button') === e ? '' : ' BLOCKED'}`; }; return `at ${invite.at().toFixed(3)} | Back ${top('#back')} | ${document.querySelector('#next').textContent} ${top('#next')} | date shown ${document.documentElement.classList.contains('wiped')}`; });
let n = 0; const log = async k => { console.log(k, await st()); await g.screenshot({ path: `${out}/${String(n++).padStart(2, '0')}_${k}.png` }); };
await log('start');
for (let i = 0; i < 5; i++) { await g.tap('#next'); await wait(120); await g.evaluate(() => document.querySelector('#next').click()); await wait(4700); await log('next' + i); } // the second press must be ignored
for (let i = 0; i < 4; i++) { await g.tap('#back'); await wait(4700); await log('back' + i); }
console.log('errors', errs); await b.close(); sv.close(); process.exit();
