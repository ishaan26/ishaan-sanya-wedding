// What makes each invite behave differently. Facts come from events.js, pictures and positions from a/*.webp and the page's data block.
import events from './events.js';
// cover: what the invite is wrapped in; moves: how each section gives way to the next; end: how the last picture behaves; round: openings are plain circles
// taps: how many touches shape the date (the rest finishes by itself); secs: how long it takes; bits: [gone, full] distance of the loose pieces; back, deep: colours behind the cover
// the folder names end in 2: the older, festive versions of 2026-12 are kept in work/v10_before_ivory_invites
const how = {
  vyah2: { cover: 'cloth', moves: [['cloth', 0, 1], ['cloth', 1, .35], ['door']], end: 'swing', bg: '#EBC9A0', label: 'Shape the laddoos', taps: 1, secs: 3.4, bits: [21, 25.5], note: 'sing', done: [440, .1], keep: [[240, 640, 840, 1290]] },
  bhajan2: { cover: 'lotus', moves: [['hole'], ['ripple'], ['ripple']], round: 1, end: 'moon', bg: '#4A3470', back: '#4A3470', deep: [.62, .42, .74], label: 'Let the lotuses drift', taps: 1, secs: 3.8, bits: [19, 25], fly: 1, note: 'drop', done: [523, .13], keep: [[290, 520, 790, 1250]] },
  haldi2: { cover: 'drapes', moves: [['bloom', 1], ['velvet'], ['bloom', -1]], end: 'drape', bg: '#F3D58C', label: 'Scatter the marigolds', taps: 1, secs: 3.4, bits: [21, 25.5], note: 'tabla', done: [494, .1], keep: [[300, 620, 780, 1300]] },
  cocktail2: { cover: 'dye', secs0: 6.1, near: [-11.5, -2.9], moves: [['hoop'], ['pour'], ['facets']], end: 'swing', bg: '#F5DCD3', label: 'Set the jewels', taps: 1, secs: 3.4, bits: [21, 25.5], note: 'sing', done: [523, .1], keep: [[270, 330, 810, 1200]] },
  saant2: { cover: 'leaves', moves: [['leaves'], ['hole'], ['leaves']], round: 1, end: 'petals', bg: '#EADFB2', back: '#4F7040', label: 'Offer the flowers', taps: 1, secs: 4.2, bits: [19, 25], fly: 1, music: [9, 14], note: 'bell', done: [494, .12], keep: [[330, 560, 750, 1240]], rings: [[40, 480, 60, [4]], [26, 560, 190, [7, 9], 1], [30, 660, 116, [10, 5]], [30, 780, 220, [9, 7], 1], [38, 900, 120, [5, 6]], [38, 1040, 240, [7, 9], 1], [48, 1180, 130, [10, 8]], [46, 1330, 250, [9, 7], 1]] },
  music2: { cover: 'tiles', moves: [['mirrors'], ['bars'], ['record']], end: 'bulbs', bg: '#3E2810', label: 'Drop the needle', taps: 1, secs: 3.4, note: 'sitar', done: [587, .1] },
  wedding2: { cover: 'doors', moves: [['varmala'], ['velvet'], ['hole']], end: 'petals', bg: '#EBDCC4', edge: '#CDBB9D', label: 'Bring them together', taps: 1, secs: 2.6, note: 'bell', done: [523, .14] },
};
export default Object.fromEntries(Object.entries(how).map(([k, h]) => { const e = events.find(e => e.id === k.slice(0, -1)); return [k, { ...e, ...h, spoken: `${e.day} 2027, ${e.time.toLowerCase().startsWith('time') ? e.time.toLowerCase() : e.time}` }]; }));
