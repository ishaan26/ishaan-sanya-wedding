// Writes one calendar file per function into public/, from src/lib/event-data.js.
// Run by "npm run build" and "npm run dev".
import { writeFileSync, mkdirSync } from 'node:fs';
import events from '../src/lib/event-data.js';

const NAMES = { cocktail: 'Cocktail & Ring Ceremony', wedding: 'Wedding of Ishaan & Sanya' };
const esc = s => s.replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\n/g, '\\n');
const utc = t => new Date(t).toISOString().replace(/[-:]|\.\d+/g, '');

// Lines may be 75 bytes at most; continuation lines start with one space. Never cut inside a character.
function fold(line) {
  const out = []; let cur = '', size = 0;
  for (const ch of line) {
    const n = Buffer.byteLength(ch);
    if (size + n > (out.length ? 74 : 75)) { out.push(cur); cur = ''; size = 0; }
    cur += ch; size += n;
  }
  out.push(cur);
  return out.map((l, i) => (i ? ' ' : '') + l).join('\r\n');
}

mkdirSync(new URL('../public/', import.meta.url), { recursive: true });
for (const id of Object.keys(NAMES)) {
  const e = events.find(x => x.id === id);
  if (!e) throw new Error('missing event ' + id);
  const where = e.at === 'House no. 1155, Sector 7, Panchkula' ? e.at : `${e.place}, ${e.at}`;
  // A whole-day entry uses the calendar date written in event-data.js (Indian date), and ends on the next day.
  const day = e.start.slice(0, 10), next = new Date(Date.parse(day + 'T00:00:00Z') + 864e5).toISOString().slice(0, 10);
  const compact = d => d.replaceAll('-', '');
  const when = e.allday
    ? [`DTSTART;VALUE=DATE:${compact(day)}`, `DTEND;VALUE=DATE:${compact(next)}`]
    : [`DTSTART:${utc(e.start)}`, `DTEND:${utc(e.end)}`];
  const lines = [
    'BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Ishaan and Sanya//One page invite//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
    'BEGIN:VEVENT', `UID:${id}-onepage@ishaan-sanya-wedding.in`, 'DTSTAMP:20261221T000000Z', ...when,
    `SUMMARY:${esc(NAMES[id])}`, `LOCATION:${esc(where)}`, `DESCRIPTION:${esc(e.time + '.')}`,
    'END:VEVENT', 'END:VCALENDAR',
  ];
  writeFileSync(new URL(`../public/${id}.ics`, import.meta.url), lines.map(fold).join('\r\n') + '\r\n');
  console.log('wrote', `public/${id}.ics`);
}
