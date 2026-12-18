// The quiet song on the home page. Browsers only allow sound after a touch, so it tries the moment the page opens and otherwise starts with the first tap.
import { fade } from './fade.js';
export const homesong = () => {
  const b = document.querySelector('#music'), song = new Audio, S = { get: k => { try { return sessionStorage[k]; } catch { } }, set: (k, v) => { try { sessionStorage[k] = v; } catch { } } }; song.loop = true; song.preload = 'none'; song.src = A.song; let on = false, asked = false;
  const label = () => { b.setAttribute('aria-pressed', on); b.setAttribute('aria-label', on ? 'Pause the music' : 'Play the music'); };
  const start = async ms => { if (on) return; on = true; const at = +S.get('songAt') || 0; if (!song.currentTime && at) song.currentTime = at; if (!song.mix) song.volume = ms ? 0 : 1; try { await song.play(); label(); if (ms) fade(song, 1, ms); } catch { on = false; if (!song.mix) song.volume = 1; label(); } };
  const stop = async ms => { if (!on) return; on = false; label(); S.set('songAt', song.currentTime.toFixed(2)); await fade(song, 0, ms); if (!on) song.pause(); };
  b.onclick = () => { if (on) { S.set('quiet', 1); stop(500); } else { S.set('quiet', ''); start(500); } };
  const tap = e => { if (!asked || on || S.get('quiet') || e.target.closest?.('.card,#music') || document.hidden) return; start(+S.get('songAt') ? 900 : 0); };
  for (const k of ['mousedown', 'touchend', 'click', 'keydown']) addEventListener(k, tap, { passive: true });
  let was = false; document.addEventListener('visibilitychange', () => { if (document.hidden) { was = on; if (on) { on = false; S.set('songAt', song.currentTime.toFixed(2)); song.pause(); } } else if (was) { was = false; start(700); } });
  label(); return {
    begin: async fresh => { asked = true; if (fresh) S.set('quiet', ''); song.preload = 'auto'; if (S.get('quiet')) return true; await start(+S.get('songAt') ? 900 : 0); return on; }, // false: the browser wants a tap first. // the file itself rises over its first moments
    leave: ms => { asked = false; return stop(ms); },
  };
};
