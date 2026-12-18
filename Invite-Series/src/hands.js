// Two hands meet. A 60-a-second video with its own see-through mask (tools/hands.py), joined on the canvas; phones that refuse to play video get 48 small pictures instead.
const FPS = 60, N = 150, HOLD = 10, PER = 6, STRIPS = 8;
const VS = 'attribute vec2 p;varying vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0.,1.);}';
const FS = 'precision mediump float;varying vec2 v;uniform sampler2D m;void main(){float y=clamp(v.y,.004,.996)*.5;float a=clamp((texture2D(m,vec2(v.x,y)).r-.02)/.96,0.,1.);gl_FragColor=vec4(min(texture2D(m,vec2(v.x,y+.5)).rgb,vec3(a)),a);}';
const wait = ms => new Promise(r => setTimeout(r, ms));

export const hands = cv => {
  const slim = innerWidth / cv.getBoundingClientRect().width < .57, S = slim ? 29 : 6, END = (N - S - .5) / FPS, LIFT = (N - S + HOLD) / FPS, [X, W] = slim ? [463, 1342] : [0, 2268]; // where this film sits in the whole picture
  const V = document.createElement('video'), ready = new Promise(r => V.oncanplaythrough = r); V.muted = V.playsInline = true; for (const a of ['muted', 'playsinline']) V.setAttribute(a, ''); V.preload = 'auto'; fetch(A[slim ? 'handsm' : 'hands']).then(r => r.ok ? r.blob() : Promise.reject()).then(f => { V.src = URL.createObjectURL(f); V.load(); }).catch(() => { }); // fetched whole, so a tap can jump to the second part on any connection
  let busy = false, strips = null;

  // ---------- the film
  const film = () => {
    const g = cv.getContext('webgl', { alpha: true, antialias: false, powerPreference: 'high-performance' }); if (!g) throw Error('ERR-GL');
    const P = g.createProgram(); for (const [k, s] of [[g.VERTEX_SHADER, VS], [g.FRAGMENT_SHADER, FS]]) { const o = g.createShader(k); g.shaderSource(o, s); g.compileShader(o); g.attachShader(P, o); } g.linkProgram(P); if (!g.getProgramParameter(P, g.LINK_STATUS)) throw Error('ERR-GL-LINK'); g.useProgram(P);
    g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.bindAttribLocation(P, 0, 'p'); g.vertexAttribPointer(g.getAttribLocation(P, 'p'), 2, g.FLOAT, false, 0, 0);
    g.bindTexture(g.TEXTURE_2D, g.createTexture()); for (const [k, v] of [[g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE], [g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR]]) g.texParameteri(g.TEXTURE_2D, k, v);
    g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL, true); g.viewport(X, 0, W, cv.height);
    return () => { if (V.readyState < 2) return; g.texImage2D(g.TEXTURE_2D, 0, g.RGB, g.RGB, g.UNSIGNED_BYTE, V); g.drawArrays(g.TRIANGLES, 0, 3); };
  };
  let paint; const each = f => V.requestVideoFrameCallback ? V.requestVideoFrameCallback(f) : requestAnimationFrame(f);
  const run = till => new Promise(done => { const t0 = performance.now(); let end = false; const stop = () => { if (end) return; end = true; V.pause(); done(); }, go = () => { if (end) return; paint(); V.currentTime >= till ? stop() : each(go); }; each(go); (function watch() { if (end) return; V.ended || V.currentTime >= till || performance.now() - t0 > 14000 ? stop() : setTimeout(watch, 30); })(); });

  // ---------- the pictures
  const flip = async (rest, speed) => {
    const c2 = cv.cloneNode(); cv.replaceWith(c2); cv = c2; cv.width = 980; cv.height = 280; const c = cv.getContext('2d'), [x, w] = slim ? [200, 580] : [0, 980], all = Array.from({ length: STRIPS }, (_, i) => { const m = new Image; m.src = A[`hands${slim ? 'm' : ''}${i}`]; return m.decode().then(() => m); });
    const m = await Promise.race([Promise.all([...all, rest]), wait(12000)]); if (!m) return; strips = f => { c.clearRect(0, 0, 980, 280); c.drawImage(m[f / PER | 0], 0, f % PER * 280, w, 280, x, 0, w, 280); };
    await new Promise(done => { const t0 = performance.now(), go = t => { const f = Math.min(47, Math.max(0, Math.round((t - t0) / 2000 * speed * 47))); strips(f); f < 47 ? requestAnimationFrame(go) : done(); }; requestAnimationFrame(go); });
  };

  return {
    // rest: what else must be in before the hands may meet
    meet: async (rest, speed) => {
      try {
        paint = film(); const t0 = performance.now(); await Promise.race([Promise.all([ready, rest]), wait(12000)]); if (V.readyState < 3) return; // a very slow line: the finished picture is shown instead
        V.playbackRate = speed; await V.play(); await run(END); paint();
      } catch (e) { paint = null; await flip(rest, speed); }
    },
    press: root => { // her hand lifts a little and settles back
      if (busy || (!paint && !strips)) return; busy = true; const off = () => { busy = false; root.classList.remove('press'); };
      if (paint) { V.playbackRate = 1; V.onseeked = () => { V.onseeked = null; paint(); root.classList.add('press'); V.play().then(() => run(LIFT + 55 / FPS)).then(off, off); }; V.currentTime = LIFT + .004; return; }
      const t0 = performance.now(), go = t => { const p = Math.min(1, Math.max(0, t - t0) / 900); strips(47 - Math.round(Math.sin(p * Math.PI) ** 2 * 9)); if (p < 1) requestAnimationFrame(go); else off(); }; root.classList.add('press'); requestAnimationFrame(go);
    },
  };
};
