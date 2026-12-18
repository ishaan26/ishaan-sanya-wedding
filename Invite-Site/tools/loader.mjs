// Loader and rub checks: node tools/loader.mjs <outdir>. Watches every frame for words showing early, then rubs the haldi and checks the camera holds still.
import { createRequire } from 'module'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)), root = path.join(here, '../site'), pp = createRequire(pathToFileURL(path.join(here, '../../Haldi-Film/package.json')))('puppeteer-core');
const MT = { '.html': 'text/html', '.png': 'image/png', '.ico': 'image/x-icon', '.js': 'text/javascript', '.webp': 'image/webp', '.mp3': 'audio/mpeg', '.woff2': 'font/woff2', '.jpg': 'image/jpeg' };
const sv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': MT[path.extname(f)] }); fs.createReadStream(f).pipe(r); }).listen(0, '127.0.0.1'); await new Promise(r => sv.on('listening', r));
const out = process.argv[2], wait = ms => new Promise(r => setTimeout(r, ms)); fs.mkdirSync(out, { recursive: true });
const b = await pp.launch({ executablePath: 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', headless: true, args: ['--use-angle=d3d11', '--ignore-gpu-blocklist', '--mute-audio'] });
const g = await b.newPage(); let errs = 0; g.on('pageerror', e => { errs++; console.log('ERR', e.message); }); g.on('console', m => m.type() === 'error' && (errs++, console.log(m.text().slice(0, 300))));
await g.evaluateOnNewDocument(() => {
  window.early = 0; window.gaps = []; let l = performance.now();
  const f = n => { gaps.push(n - l); l = n; if (!document.documentElement.classList.contains('open')) for (const s of document.querySelectorAll('.scene')) if (getComputedStyle(s).visibility !== 'hidden' && +getComputedStyle(s).opacity > 0) early++; requestAnimationFrame(f); }; requestAnimationFrame(f);
  window.smears = 0; const o = AudioParam.prototype.setTargetAtTime; AudioParam.prototype.setTargetAtTime = function (...a) { smears++; return o.apply(this, a); };
});
await g.setViewport({ width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true }); const c = await g.createCDPSession(); await c.send('Emulation.setCPUThrottlingRate', { rate: 4 });
let n = 0; const stamp = []; c.on('Page.screencastFrame', async f => { stamp.push(f.metadata.timestamp * 1000); fs.writeFileSync(`${out}/${String(n++).padStart(3, '0')}.jpg`, Buffer.from(f.data, 'base64')); c.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => { }); });
await c.send('Page.startScreencast', { format: 'jpeg', quality: 70, maxWidth: 390, maxHeight: 844, everyNthFrame: 1 });
await g.goto(`http://127.0.0.1:${sv.address().port}/`); await g.waitForSelector('html.in'); const G = await g.evaluate(() => gaps.slice(1)); await g.waitForSelector('html.ready'); await c.send('Page.stopScreencast');
console.log('frames with words showing early', await g.evaluate(() => early), '| loader frame gaps over 50 ms (main thread, 4x slower CPU):', G.filter(x => x > 50).map(x => x | 0).join(' ') || 'none', '| screencast frames', n);
{ const all = stamp.slice(1).map((x, i) => [x - stamp[i], stamp[i] - stamp[0]]).sort((a, b) => b[0] - a[0]), d = all.map(x => x[0]); console.log('when', all.slice(0, 4).map(x => x[1] | 0).join(' ')); console.log('longest gaps between painted frames, ms', d.slice(0, 8).map(x => x | 0).join(' ')); }
console.log(await g.evaluate(() => performance.getEntriesByType('mark').map(m => m.name + ' ' + (m.startTime | 0)).join(', ')));
await c.send('Emulation.setCPUThrottlingRate', { rate: 1 }); await wait(700); await g.touchscreen.tap(195, 422); await wait(5300);
const touch = (type, x, y) => c.send('Input.dispatchTouchEvent', { type, touchPoints: type === 'touchEnd' ? [] : [{ x, y }] });
await g.evaluate(() => invite.jump(.51)); await wait(5000);
const num = s => s.match(/-?[\d.]+(?=px|\))/g).map(Number); let far = 0;
const pos = () => g.evaluate(() => document.querySelectorAll('.scene')[1].style.transform), a = await pos(), s0 = await g.evaluate(() => smears); let moved = 0;
await touch('touchStart', 120, 340); for (let i = 1; i < 40; i++) { await touch('touchMove', 120 + 150 * Math.abs((i / 8) % 2 - 1), 340 + i * 2); await wait(16); const q = await pos(); if (q !== a) moved++; far = Math.max(far, ...num(q).map((v, j) => Math.abs(v - num(a)[j]))); } await touch('touchEnd');
console.log('camera moved during the rub in', moved, 'of 39 checks, at most', far.toFixed(4), 'px | rub sound updates', await g.evaluate(() => smears) - s0); await g.screenshot({ path: out + '/rub.png' });
console.log('errors', errs); await b.close(); sv.close(); process.exit();
