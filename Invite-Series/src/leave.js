// Home button, shared by all six invites: the invite's own colour closes over from the button while the song fades, and the home page opens out of that same colour.
import { fade } from './fade.js';
export const leave = (song, bg, calm) => {
  const a = document.querySelector('#home'); let o = null;
  a.addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return; e.preventDefault(); if (o) return;
    const back = document.referrer === location.origin + '/' && history.length > 1, r = a.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2, s = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y)) / 50 + .2, ms = calm ? 1 : 620;
    try { sessionStorage.home = bg; } catch { }
    o = document.createElement('div'); o.style.cssText = `position:fixed;left:${x - 50}px;top:${y - 50}px;width:100px;height:100px;border-radius:50%;background:${bg};z-index:99;will-change:transform`; document.body.append(o);
    if (!song.paused) fade(song, 0, ms);
    const go = () => { if (back) { history.back(); setTimeout(() => { if (o) location.href = '/'; }, 1500); } else location.href = '/'; };
    o.animate([{ transform: 'scale(0)' }, { transform: `scale(${s})` }], { duration: ms, easing: 'cubic-bezier(.6,0,.25,1)', fill: 'forwards' }).onfinish = go;
  });
  addEventListener('pageshow', e => { if (e.persisted && o) { o.remove(); o = null; fade(song, 1, 600); } }); // came forward to the invite again
};
