// node tools/build.mjs : one script shared by every invite, copied beside each page
import { build } from 'esbuild'; import fs from 'fs';
await build({ entryPoints: ['src/main.js'], bundle: true, minify: true, format: 'iife', target: 'es2020', outfile: 'work/app.js' });
for (const f of ['vyah2', 'bhajan2', 'haldi2', 'cocktail2', 'saant2', 'music2', 'wedding2']) if (fs.existsSync(`site/${f}/index.html`)) fs.copyFileSync('work/app.js', `site/${f}/app.js`);
console.log('built', (fs.statSync('work/app.js').size / 1024).toFixed(0), 'KB');
