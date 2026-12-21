// The facts for the two functions on this page. Times are Indian time. "end" only decides when the countdown stops saying "happening now".
// Everything in this file is sent to every guest's phone, so keep the other functions and the home address out of it.
// (All seven are in docs/all-seven-events.mjs.)
const maps = q => 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(q), utc = t => new Date(t).toISOString().replace(/[-:]|\.\d+/g, '');
const cal = (t, a, b, l) => `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(t)}&dates=${utc(a)}/${utc(b)}&location=${encodeURIComponent(l)}`;
export default [
  { id: 'cocktail', name: 'Cocktail & Ring Ceremony', day: 'Saturday, 6 February', time: '8 PM onwards', place: 'The Palace of Jewels', at: 'Opp. Reliance petrol pump, Ferozpur Road, Ludhiana', q: 'The Palace of Jewels, Ferozepur Road, Ludhiana', start: '2027-02-06T20:00:00+05:30', end: '2027-02-07T02:00:00+05:30' },
  { id: 'wedding', name: 'Wedding of Ishaan & Sanya', day: 'Tuesday, 9 February', time: '8 PM onwards', place: 'The Palace Banquet Hall', at: 'Near Ramgarh Fort, Ramgarh–Derabassi Road', q: 'The Palace Banquet Hall, Ramgarh Derabassi Road', start: '2027-02-09T20:00:00+05:30', end: '2027-02-10T03:00:00+05:30' },
].map(e => ({ ...e, t0: Date.parse(e.start), t1: Date.parse(e.end), map: maps(e.q), calendar: cal(e.name, e.start, e.end, `${e.place}, ${e.at}`) }));
