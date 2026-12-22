// The facts for the two functions on this page. Times are Indian time. "end" only decides when the countdown stops saying "under way".
// Everything in this file is sent to every guest's phone, so keep the other functions and the home address out of it.
// (All seven are only in the git history; see the README.)
const maps = q => 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(q), utc = t => new Date(t).toISOString().replace(/[-:]|\.\d+/g, '');
const cal = (t, a, b, l) => `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(t)}&dates=${utc(a)}/${utc(b)}&location=${encodeURIComponent(l)}`;
export default [
  { id: 'cocktail', name: 'Cocktail & Ring Ceremony', day: 'Saturday, 6 February', time: '8:00 PM', place: 'The Palace of Jewels', landmark: 'Opposite the Reliance petrol pump', road: 'Ferozpur Road, Ludhiana', q: 'The Palace of Jewels, Ferozepur Road, Ludhiana', start: '2027-02-06T20:00:00+05:30', end: '2027-02-07T02:00:00+05:30' },
  { id: 'wedding', name: 'Wedding of Ishaan & Sanya', day: 'Tuesday, 9 February', time: '8:00 PM', place: 'The Palace Banquet Hall', landmark: 'Near Ramgarh Fort', road: 'Ramgarh–Derabassi Road', q: 'The Palace Banquet Hall, Ramgarh Derabassi Road', start: '2027-02-09T20:00:00+05:30', end: '2027-02-10T03:00:00+05:30' },
].map(e => {
  const location = [e.place, e.landmark, e.road].join(', ');
  const summary = e.id === 'cocktail' ? `Ishaan & Sanya’s ${e.name}` : e.name;
  return { ...e, location, summary, t0: Date.parse(e.start), t1: Date.parse(e.end), map: maps(e.q), calendar: cal(summary, e.start, e.end, location) };
});
