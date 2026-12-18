// node tools/boards.mjs <folder with boards.py pictures> <folder with ivory.py pictures> <out> : sets the real words on the storyboard pictures, one sheet per function and one overview
import { createRequire } from 'module'; import fs from 'fs'; import path from 'path'; import { pathToFileURL } from 'url';
const pp = createRequire(pathToFileURL(path.resolve('../Haldi-Film/package.json')))('puppeteer-core'), [, , IN, IV, OUT, ONLY] = process.argv; fs.mkdirSync(OUT, { recursive: true });
const url = p => pathToFileURL(path.resolve(p)).href, font = f => url(`site/home/${f}.woff2`);
// a line of words: [middle in px from the top of a 1080 x 1920 screen, size, words, 'u' for the display face]
const E = [
  { id: 'vyah', name: 'Vyah Hath', when: 'Wednesday 3 February 2027, 11:30 AM onwards', at: 'At home, House no. 1155, Sector 7, Panchkula', song: 'Satranga', look: 'A haveli courtyard in the morning: orange and beige, a touch of red, brass', cols: ['#F0E0C8', '#E6B080', '#D98445', '#BF3528'], ink: '#6B1F14', f: [
    ['Opening', 'Embroidered silk lifts away from the hem', []],
    ['Title', 'The courtyard, seen through a carved arch', [[500, 42, 'You are invited to'], [608, 142, 'Vyah Hath', 'u'], [704, 48, '3 February 2027', 'u']]],
    ['The date', 'One tap, and the laddoos roll into a 3', [[360, 50, 'Wednesday', 'u'], [1520, 118, 'February', 'u'], [1620, 46, '11:30 AM onwards']]],
    ['Venue', 'The front door at home, then it opens', [[330, 124, 'At home', 'u'], [430, 42, 'House no. 1155'], [490, 42, 'Sector 7, Panchkula']]]] },
  { id: 'bhajan', name: 'Bhajan Sandhya', when: 'Thursday 4 February 2027, 5:30 to 8:30 PM', at: 'The Lalit, IT Park, Chandigarh', song: 'Tum Prem Ho', look: 'A marble temple on still water at dusk: purple evening, pearl, pink lotus', cols: ['#EDE6EE', '#CFAAD6', '#503A74', '#EE9DB6'], ink: '#FFF6EA', f: [
    ['Opening', 'A lotus opens, and you go in through its heart', []],
    ['Title', 'The temple across the lake', [[432, 38, 'You are invited to'], [540, 116, 'Bhajan', 'u'], [642, 116, 'Sandhya', 'u']]],
    ['The date', 'One tap, and the lotuses drift into a 4', [[390, 50, 'Thursday', 'u'], [1440, 118, 'February', 'u'], [1540, 46, '5:30 to 8:30 PM']]],
    ['Venue', 'Harmonium and tabla, waiting on the terrace', [[540, 112, 'The Lalit', 'u'], [632, 40, 'IT Park, Chandigarh']]]] },
  { id: 'haldi', name: 'Haldi', when: 'Friday 5 February 2027, 11:30 AM onwards', at: 'Alba, Sector 5, Panchkula. Followed by lunch', song: 'Ranjha', look: 'A white garden at noon: marigold yellow with pink, orange trees', cols: ['#EEE7DB', '#F6B93B', '#F294B4', '#DC4C80'], ink: '#6A3608', f: [
    ['Opening', 'Yellow and pink silk curtains are drawn aside', []],
    ['Title', 'The garden, with a brass bowl of marigolds', [[470, 40, 'Join us for the'], [600, 190, 'Haldi', 'u']]],
    ['The date', 'One tap, and marigolds settle into a 5', [[340, 50, 'Friday', 'u'], [1520, 118, 'February', 'u'], [1620, 46, '11:30 AM onwards']]],
    ['Venue', 'A shaded seat under marigold strings', [[270, 170, 'Alba', 'u'], [386, 42, 'Sector 5, Panchkula'], [446, 42, 'Followed by lunch']]]] },
  { id: 'cocktail', name: 'Cocktail & Ring Ceremony', when: 'Saturday 6 February 2027, time to come', at: 'The Palace of Jewels, opp. Reliance petrol pump, Ferozpur Road, Ludhiana', song: 'O Rangrez, from 1:24', look: 'A jewel-box evening: blush silk, soft ruby, rose gold, champagne and two diamond rings', cols: ['#F3E4DA', '#D98A92', '#862941', '#EDBE8E'], ink: '#5E1F2C', f: [
    ['Opening', 'Ruby dye spreads through blush silk from the jewel, then the silk parts', []],
    ['The rings', 'Both diamonds catch the light, close up, then the velvet draws aside and you ease back', []],
    ['Title', 'The hall, with the rings still in focus. You go through one of them to reach the date', [[496, 40, 'You are invited to'], [592, 132, 'Cocktail', 'u'], [682, 60, '& Ring Ceremony', 'u']]],
    ['The date', 'One tap, and gems set themselves into a 6', [[390, 54, 'Saturday', 'u'], [1470, 118, 'February', 'u'], [1566, 46, 'Time to come']], '#FFF1E6'],
    ['Venue', 'The bar, glasses ready', [[408, 116, 'The Palace of Jewels', 'u'], [512, 42, 'Opp. Reliance petrol pump'], [572, 42, 'Ferozpur Road, Ludhiana']]],
    ['Ending', 'The two rings link round the last words, and sway gently', [[712, 40, 'Join us for'], [804, 120, 'Cocktail', 'u'], [892, 64, '& Ring Ceremony', 'u'], [990, 50, 'The Palace of Jewels', 'u'], [1060, 50, '6 February 2027', 'u']]]] },
  { id: 'sant', name: 'Saint', when: 'Monday 8 February 2027, 10:30 AM onwards', at: 'At home, House no. 1155, Sector 7, Panchkula', song: 'Dil Diyan Gallan', look: 'A quiet white hall: banana leaves, jasmine, one brass kalash', cols: ['#F0EDE2', '#9FB08C', '#5F8A48', '#FFFCF4'], ink: '#2C4527', f: [
    ['Opening', 'Banana leaves swing apart from the middle', []],
    ['Title', 'The hall, with the kalash at its centre', [[500, 40, 'You are invited to'], [630, 190, 'Saint', 'u']]],
    ['The date', 'One tap, and white flowers form the 8', [[330, 50, 'Monday', 'u'], [1600, 118, 'February', 'u'], [1700, 46, '10:30 AM onwards']]],
    ['Venue', 'The same home, now in green and white', [[300, 124, 'At home', 'u'], [400, 42, 'House no. 1155'], [460, 42, 'Sector 7, Panchkula']]]] },
  { id: 'music', name: 'Musical Night', when: 'Monday 8 February 2027, 8 PM onwards', at: 'Ziva Hall, Noura Resort & Villas, Dera Bassi', song: 'Nachde Ne Saare', look: 'A ballroom at night: gold on gold, crystal, mirrors', cols: ['#F3E8D2', '#E3BE86', '#CFA050', '#6A4519'], ink: '#FFF3D8', f: [
    ['Opening', 'Mirror tiles turn over in a wave of light', []],
    ['Title', 'The ballroom, chandelier lit', [[622, 40, 'You are invited to'], [722, 102, 'Musical Night', 'u'], [806, 42, '8 February 2027', 'u']]],
    ['The date', 'One tap drops the needle, and the record spins', [[330, 50, 'Monday', 'u'], [1590, 118, 'February', 'u'], [1690, 46, '8 PM onwards']]],
    ['Venue', 'Walk down the dance floor', [[680, 116, 'Ziva Hall', 'u'], [768, 42, 'Noura Resort & Villas'], [824, 42, 'Dera Bassi']]]] },
  { id: 'wedding', name: 'The Wedding', when: 'Tuesday 9 February 2027, 8 PM onwards', at: 'The Palace Banquet Hall, near Ramgarh Fort, Ramgarh–Derabassi Road', song: 'Kesariya', look: 'The ivory palace in soft beige evening light: ivory and beige roses, a little wine', cols: ['#F8F0E2', '#EFD9BC', '#DDAE78', '#8E1B33'], ink: '#6B1228', f: [
    ['Opening', 'Palace doors with your initials swing open', []],
    ['Title', 'The palace at the end of a rose carpet', [[460, 38, 'You are invited to the wedding of'], [566, 98, 'Ishaan & Sanya', 'u']]],
    ['The date', 'One tap brings the two varmalas together', [[650, 340, '9', 'u'], [1530, 118, 'February', 'u'], [1630, 46, 'Tuesday, 8 PM onwards']], '#6B1228'],
    ['Venue', 'The mandap, ready', [[260, 128, 'The Palace', 'u'], [372, 82, 'Banquet Hall', 'u'], [466, 41, 'Near Ramgarh Fort'], [522, 41, 'Ramgarh–Derabassi Road']]]] },
];
const css = `@font-face{font-family:U;src:url(${font('cormorant-upright-latin-600-normal')})}@font-face{font-family:J;src:url(${font('jost-latin-500-normal')})}*{box-sizing:border-box;margin:0}body{background:#F4EEE3;color:#3C1620;font:500 25px/1.35 J;width:2400px}
.s{position:relative;aspect-ratio:1080/1920;container-type:inline-size;overflow:hidden;border-radius:22px;background-size:cover;background-position:center}.s p{position:absolute;left:0;right:0;text-align:center;transform:translateY(-50%);white-space:nowrap;line-height:1}.u{font-family:U;font-weight:600;font-feature-settings:"lnum"}`;
const words = (e, f) => f[2].map(([y, s, t, u]) => `<p class="${u ? 'u' : ''}" style="top:${y / 19.2}%;font-size:${s / 10.8}cqw;color:${f[3] || e.ink}">${t.replace('&', '&amp;')}</p>`).join('');
const screen = (e, i) => `<div class="s" style="background-image:url(${url(`${IN}/${e.id}${i + 1}.png`)})">${words(e, e.f[i])}${e.id === 'wedding' && !i ? `<img src="${url(`${IV}/crest.png`)}" style="position:absolute;left:37.5%;width:25%;top:50%;transform:translateY(-50%)">` : ''}</div>`;
const sheet = e => `<style>${css}body{padding:64px 72px 60px}h1{font-size:104px;line-height:1}header{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:40px;gap:60px}header p{font-size:29px}.look{max-width:1060px;text-align:right}.c{display:flex;gap:12px;justify-content:flex-end;margin-top:16px}.c i{width:74px;height:40px;border-radius:8px;border:1px solid #3c162026}main{display:grid;grid-template-columns:repeat(${e.f.length},1fr);gap:34px}h2{font-size:38px;margin:20px 0 2px}</style><header><div><h1 class="u">${e.name.replace('&', '&amp;')}</h1><p style="margin-top:18px">${e.when}</p><p>${e.at.replace('&', '&amp;')}</p></div><div class="look"><p>${e.look}</p><p>Song: ${e.song}</p><div class="c">${e.cols.map(c => `<i style="background:${c}"></i>`).join('')}</div></div></header><main>${e.f.map((f, i) => `<div>${screen(e, i)}<h2 class="u">${i + 1}. ${f[0]}</h2>${f[1]}</div>`).join('')}</main>`;
const over = `<style>${css}body{padding:64px 72px;}h1{font-size:104px;line-height:1;margin-bottom:40px}main{display:grid;grid-template-columns:repeat(${E.length},1fr);gap:26px}h2{font-size:42px;margin:18px 0 0}</style><h1 class="u">Seven functions, one family</h1><main>${E.map(e => `<div>${screen(e, 0)}<div style="height:22px"></div>${screen(e, 1)}<h2 class="u">${e.name}</h2></div>`).join('')}</main>`;
const b = await pp.launch({ executablePath: 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', headless: true, args: ['--allow-file-access-from-files'] }), g = await b.newPage(); await g.setViewport({ width: 2400, height: 1300 });
for (const [i, [n, h]] of [['0_overview', over], ...E.map(e => [e.id, sheet(e)])].entries()) { if (ONLY && n !== ONLY) continue;
  const f = path.join(OUT, '_.html'); fs.writeFileSync(f, `<!DOCTYPE html><meta charset="utf-8">${h}`); await g.goto(url(f), { waitUntil: 'load' }); await g.evaluate(() => document.fonts.ready); await new Promise(r => setTimeout(r, 500)); await g.screenshot({ path: path.join(OUT, `${i ? i + '_' : ''}${n}.png`), fullPage: true }); fs.unlinkSync(f); console.log(n);
} await b.close(); process.exit();
