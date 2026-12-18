// Fades a playing song. iPhones ignore a page's volume setting, so there the sound is led through a small mixer, made only at the moment a fade is needed.
export const fade = (song, to, ms) => {
  const id = song.fading = (song.fading || 0) + 1, t0 = performance.now(); let set, from;
  if (!song.mix) { const v = song.volume; song.volume = v > .5 ? .4 : .6; const ok = Math.abs(song.volume - v) > .05; song.volume = v; if (!ok && !to) try { const c = new (window.AudioContext || window.webkitAudioContext), g = c.createGain(); c.createMediaElementSource(song).connect(g); g.connect(c.destination); c.resume(); song.mix = [c, g]; } catch { } }
  if (song.mix) { const [c, g] = song.mix; c.resume(); from = g.gain.value; set = v => { g.gain.value = v; }; } else { from = song.volume; set = v => { song.volume = v; }; }
  return new Promise(done => { const go = () => { if (id !== song.fading) return done(); const k = Math.min(1, (performance.now() - t0) / ms), e = k * k * (3 - 2 * k); set(from + (to - from) * e); k < 1 ? setTimeout(go, 16) : done(); }; go(); });
};
