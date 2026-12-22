// The two functions on this page. Dates, times, places and map links come from event-data.js (next to this file).
import all from './event-data.js';

// A Google Maps link for a place, once the family has one. It wins over the automatic map search.
// Example: cocktail: 'https://maps.app.goo.gl/...'
const MAP_LINKS = {
  cocktail: 'https://maps.app.goo.gl/nCscLwtVFmG5qWop6',
  wedding: 'https://maps.app.goo.gl/77gcocs6qWqNx5G66',
};

const pick = id => {
  const e = all.find(x => x.id === id);
  if (!e) throw new Error('event-data.js has no event called ' + id);
  const [, weekday, num, month] = e.day.match(/^(\w+), (\d+) (\w+)$/);
  return { ...e, weekday, num, month, year: 2027, ics: `${id}.ics`, map: MAP_LINKS[id] || e.map };
};

// One invitation from one family, for both functions: these words stand once, before either of them.
export const family = {
  blessings: [['Smt. Saroj Goel', 'Late Sh. V.G. Goel'], ['Sh. M.L. Garg', 'Smt. Krishna Garg']],
  hosts: 'Anu and Rajesh Goel',
  invite: 'joyfully invite you to celebrate the wedding of their son', // the couple's names finish the sentence
  couple: ['Ishaan', 'Sanya'],
  before: 'Shalini and Sanjay Goel', // sign the closing above the hosts
  with: 'Sarthak & Akshita, Tushar and Saksham', // sign the closing with the hosts
};
export const cocktail = { ...pick('cocktail'), title: 'Cocktail & Ring Ceremony' };
export const wedding = { ...pick('wedding'), title: 'The Wedding' };
