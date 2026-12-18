// node tools/pc.mjs <out> <w> <h> <invite2 ...> : every resting place of the invites at one screen size
import { createRequire } from 'module'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { pathToFileURL } from 'url';
const pp = createRequire(pathToFileURL(path.resolve('../Haldi-Film/package.json')))('puppeteer-core'), [out, w, h, ...fns] = process.argv.slice(2), wait = ms => new Promise(r => setTimeout(r, ms)); fs.mkdirSync(out, { recursive: true });
const MT = { '.html': 'text/html', '.js': 'text/javascript', '.webp': 'image/webp', '.mp3': 'audio/mpeg', '.woff2': 'font/woff2', '.svg': 'image/svg+xml' };
const sv = http.createServer((q, r) => { const f = path.join('site', q.url.split('?')[0].replace(/\/$/, '/index.html')); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': MT[path.extname(f)] || '' }); r.end(fs.readFileSync(f)); }).listen(0); await new Promise(r => sv.on('listening', r));
const b = await pp.launch({ executablePath: 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', headless: true, args: ['--use-angle=d3d11', '--ignore-gpu-blocklist', '--mute-audio'] });
for (const fn of fns) { const g = await b.newPage(); g.on('pageerror', e => console.log('ERR', fn, e.message)); await g.setViewport({ width: +w, height: +h }); const s = k => g.screenshot({ path: `${out}/${fn}_${w}_${k}.jpg`, type: 'jpeg', quality: 90 });
 await g.goto(`http://localhost:${sv.address().port}/${fn}/`); await wait(700); await s('0load'); await g.waitForSelector('html.stamped', { timeout: 60000 }); await wait(1500); await s('1shut'); await g.evaluate(() => document.querySelector('#seal').click()); await g.waitForSelector('html.open'); await wait(1200);
 for (const [p, k] of [[0, '2a'], [1/3, '3b'], [2/3, '4c'], [1, '5d']]) { await g.evaluate(p => invite.jump(p), p); await wait(2600); await s(k); } console.log(fn, 'ok'); await g.close(); }
await b.close(); process.exit();
