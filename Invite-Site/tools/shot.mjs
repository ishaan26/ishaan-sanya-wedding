// node tools/shot.mjs <outdir> <w> <h> <dpr> name:progress:seconds ...
// seconds "-" = before the tap; under 3.4 = that long after the tap; 9 = opened, at that scroll progress
import { createRequire } from 'module'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)), root = path.join(here, '../site'), pp = createRequire(pathToFileURL(path.join(here, '../../Haldi-Film/package.json')))('puppeteer-core');
const MT = { '.html': 'text/html', '.png': 'image/png', '.ico': 'image/x-icon', '.js': 'text/javascript', '.webp': 'image/webp', '.mp3': 'audio/mpeg', '.woff2': 'font/woff2', '.jpg': 'image/jpeg' };
const sv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': MT[path.extname(f)] }); fs.createReadStream(f).pipe(r); }).listen(0, '127.0.0.1');
await new Promise(r => sv.on('listening', r));
const [out, w, h, d, ...L] = process.argv.slice(2), wait = ms => new Promise(r => setTimeout(r, ms)); fs.mkdirSync(out, { recursive: true });
const b = await pp.launch({ executablePath: 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', headless: true, args: ['--use-angle=d3d11', '--ignore-gpu-blocklist', '--mute-audio'] });
const g = await b.newPage(); g.on('pageerror', e => console.log('ERR', e.message)); g.on('console', m => ['error', 'warn'].includes(m.type()) && console.log(m.text().slice(0, 700))); g.on('requestfailed', r => console.log('FAIL', r.url()));
await g.setViewport({ width: +w, height: +h, deviceScaleFactor: +d, isMobile: +w < 700, hasTouch: +w < 700 });
await g.goto(`http://127.0.0.1:${sv.address().port}/`); await g.waitForSelector('html.ready, html.plain', { timeout: 60000 }); await wait(1400);
console.log('state', await g.evaluate(() => document.documentElement.className)); let tap = 0;
for (const s of L) {
  const [n, p, t] = s.split(':');
  if (t !== '-') {
    if (!tap) { tap = Date.now(); await g.click('#seal'); }
    if (+t < 3.4) await wait(Math.max(0, +t * 1000 - (Date.now() - tap)));
    else { await wait(Math.max(0, 4900 - (Date.now() - tap))); await g.evaluate(p => invite.jump(p), +p); await wait(2600); }
  }
  await g.screenshot({ path: `${out}/${n}.png` });
}
console.log('song playing', await g.evaluate(() => !document.querySelector('#song').paused));
await b.close(); sv.close(); process.exit();
