// Temple bells, small bells, a flame catching, water, tabla and harmonium, all made in code
export const sound = loud => {
  let ac, noise; const on = () => ac && noise && loud();
  const wake = () => { try { ac ??= new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); if (!noise) { noise = ac.createBuffer(1, ac.sampleRate, ac.sampleRate); const d = noise.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; } } catch { } };
  const fade = (g, t, vol, up, len) => { g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + up); g.gain.exponentialRampToValueAtTime(.0001, t + len); };
  const tone = (f, len, vol, at = 0, f1 = f, up = .005, type = 'sine') => { const t = ac.currentTime + at, o = ac.createOscillator(), g = ac.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (f1 !== f) o.frequency.exponentialRampToValueAtTime(f1, t + len * .5); fade(g, t, vol, up, len); o.connect(g).connect(ac.destination); o.start(t); o.stop(t + len + .05); };
  const hiss = (f, len, vol) => { const t = ac.currentTime, n = ac.createBufferSource(), b = ac.createBiquadFilter(), g = ac.createGain(); n.buffer = noise; b.type = 'bandpass'; b.frequency.setValueAtTime(f * .6, t); b.frequency.exponentialRampToValueAtTime(f, t + len); fade(g, t, vol, len * .25, len); n.connect(b).connect(g).connect(ac.destination); n.start(t); n.stop(t + len); };
  const SC = [523.3, 587.3, 659.3, 784, 880, 1046.5, 1174.7, 1318.5, 1568, 1760, 2093];
  return {
    wake,
    temple: (f = 392, vol = .16) => { if (on()) for (const [m, l, v] of [[1, 3.4, 1], [2, 2.6, .5], [2.76, 1.8, .36], [4.07, 1.1, .2], [5.4, .6, .12]]) tone(f * m, l, vol * v); },
    bell: (n = 0, vol = .07) => { if (!on()) return; const f = SC[n % 11] * 2; tone(f, 1.1, vol); tone(f * 2.76, .5, vol * .3); },
    light: n => { if (!on()) return; hiss(1500, .28, .07); tone(SC[n % 11], 1.4, .09); tone(SC[n % 11] * 2, .9, .035); },
    puff: () => on() && hiss(1100, .3, .12),
    drop: () => { if (!on()) return; tone(520, .22, .14, 0, 980); tone(760, .16, .06, .07, 1300); },
    tabla: hi => { if (!on()) return; if (hi) { tone(390, .3, .28, 0, 372); hiss(2400, .05, .16); } else { tone(150, .5, .5, 0, 82); hiss(500, .05, .12); } },
    sitar: n => { if (!on()) return; const f = SC[n % 8] / 2; tone(f * 1.03, 1.9, .07, 0, f, .003, 'sawtooth'); tone(f * 2, 1.2, .05, 0, undefined, .003, 'triangle'); tone(f * 3.01, .7, .03, 0, undefined, .003); hiss(3200, .03, .05); },
    sing: n => { if (on()) for (const m of [1, 2]) tone(SC[[0, 2, 3, 4, 3, 2, 4, 5, 4, 3, 5][n % 11]] / 2 * m, .75, .07 / m, 0, undefined, .07, 'triangle'); },
    needle: () => { if (!on()) return; tone(90, .18, .3, 0, 50); hiss(2600, .9, .05); },
    boom: () => { if (!on()) return; tone(110, .5, .3, 0, 45); hiss(1800, .9, .06); },
    reed: n => { if (on()) for (const m of [1, 2, 3]) tone(SC[n % 8] / 2 * m, .8, .05 / m, 0, undefined, .06, 'triangle'); },
  };
};
