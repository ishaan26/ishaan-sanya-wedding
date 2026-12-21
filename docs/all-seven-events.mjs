// Every function's facts, in date order. Times are Indian time. "end" only decides when the countdown stops saying "happening now".
// The only copy of all seven, kept for reference. Nothing imports it: it holds the home address and the five functions the
// one-page invite does not show, so it must never go into Invite-OnePage/src. That page has its own two events in src/lib/event-data.js.
const maps = q => 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(q), utc = t => new Date(t).toISOString().replace(/[-:]|\.\d+/g, '');
const cal = (t, a, b, l, all) => `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(t)}&dates=${all ? '20270206/20270207' : `${utc(a)}/${utc(b)}`}&location=${encodeURIComponent(l)}`;
const HOME = 'House no. 1155, Sector 7, Panchkula';
export default [
  { id: 'vyah', name: 'Vyah Hath', day: 'Wednesday, 3 February', time: '11:30 AM onwards', place: 'At home', at: HOME, start: '2027-02-03T11:30:00+05:30', end: '2027-02-03T16:00:00+05:30' },
  { id: 'bhajan', name: 'Bhajan Sandhya', day: 'Thursday, 4 February', time: '5:30 to 8:30 PM', place: 'The Lalit', at: 'IT Park, Chandigarh', q: 'The Lalit, Rajiv Gandhi IT Park, Chandigarh', start: '2027-02-04T17:30:00+05:30', end: '2027-02-04T20:30:00+05:30' },
  { id: 'haldi', name: 'Haldi', day: 'Friday, 5 February', time: '11:30 AM onwards', place: 'Alba', at: 'Sector 5, Panchkula', start: '2027-02-05T11:30:00+05:30', end: '2027-02-05T16:00:00+05:30' },
  { id: 'cocktail', name: 'Cocktail', day: 'Saturday, 6 February', time: '8 PM onwards', place: 'The Palace of Jewels', at: 'Opp. Reliance petrol pump, Ferozpur Road, Ludhiana', q: 'The Palace of Jewels, Ferozepur Road, Ludhiana', start: '2027-02-06T20:00:00+05:30', end: '2027-02-07T02:00:00+05:30' },
  { id: 'saant', name: 'Saint', day: 'Monday, 8 February', time: '10:30 AM onwards', place: 'At home', at: HOME, start: '2027-02-08T10:30:00+05:30', end: '2027-02-08T15:00:00+05:30' },
  { id: 'music', name: 'Musical Night', day: 'Monday, 8 February', time: '8 PM onwards', place: 'Ziva Hall', at: 'Noura Resort & Villas, Dera Bassi', q: 'Noura Resort & Villas, Dera Bassi, Punjab', start: '2027-02-08T20:00:00+05:30', end: '2027-02-09T02:00:00+05:30' },
  { id: 'wedding', name: 'Wedding', day: 'Tuesday, 9 February', time: '8 PM onwards', place: 'The Palace Banquet Hall', at: 'Near Ramgarh Fort, Ramgarh–Derabassi Road', q: 'The Palace Banquet Hall, Ramgarh Derabassi Road', start: '2027-02-09T20:00:00+05:30', end: '2027-02-10T03:00:00+05:30' },
].map(e => ({ ...e, t0: Date.parse(e.start), t1: Date.parse(e.end), map: maps(e.q || (e.at === HOME ? HOME : `${e.place}, ${e.at}`)), calendar: cal(e.id === 'wedding' ? 'Wedding of Ishaan & Sanya' : e.id === 'cocktail' ? 'Cocktail & Ring Ceremony' : e.name, e.start, e.end, e.at === HOME ? HOME : `${e.place}, ${e.at}`, e.allday) }));
