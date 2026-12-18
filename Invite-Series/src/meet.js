// The drawn hands: a 60-a-second video, colour on top and its see-through mask below (tools/fronthands.py), joined on a small WebGL canvas. The soft ends of the sleeves are drawn here too: as a CSS mask they could slip off the moving picture and leave a hard strip.
const VS = 'attribute vec2 p;varying vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0.,1.);}', FS = 'precision mediump float;varying vec2 v;uniform sampler2D m;uniform vec4 y4,x4;float soft(float a,float b,float c,float d,float t){return smoothstep(a,b,t)*(1.-smoothstep(c,d,t));}void main(){float y=clamp(v.y,.004,.996)*.5;float a=clamp((texture2D(m,vec2(v.x,y)).r-.02)/.96,0.,1.);gl_FragColor=vec4(min(texture2D(m,vec2(v.x,y+.5)).rgb,vec3(a)),a)*soft(y4.x,y4.y,y4.z,y4.w,1.-v.y)*soft(x4.x,x4.y,x4.z,x4.w,v.x);}', wait = ms => new Promise(r => setTimeout(r, ms));
export const meet = (cv, src) => {
  const V = document.createElement('video'), ready = new Promise(r => V.oncanplaythrough = r); V.muted = V.playsInline = true; for (const a of ['muted', 'playsinline']) V.setAttribute(a, ''); V.preload = 'auto';
  const got = fetch(src).then(r => r.ok ? r.blob() : Promise.reject(Error('ERR-HANDS-' + r.status))).then(f => { V.src = URL.createObjectURL(f); V.load(); });
  const film = () => {
    const g = cv.getContext('webgl', { alpha: true, antialias: false, preserveDrawingBuffer: true }); if (!g) throw Error('ERR-GL'); cv.width = V.videoWidth; cv.height = V.videoHeight / 2; g.viewport(0, 0, cv.width, cv.height); const P = g.createProgram();
    for (const [k, s] of [[g.VERTEX_SHADER, VS], [g.FRAGMENT_SHADER, FS]]) { const o = g.createShader(k); g.shaderSource(o, s); g.compileShader(o); g.attachShader(P, o); } g.linkProgram(P); if (!g.getProgramParameter(P, g.LINK_STATUS)) throw Error('ERR-GL-LINK'); g.useProgram(P);
    g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); const l = g.getAttribLocation(P, 'p'); g.enableVertexAttribArray(l); g.vertexAttribPointer(l, 2, g.FLOAT, false, 0, 0);
    g.bindTexture(g.TEXTURE_2D, g.createTexture()); for (const [k, v] of [[g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE], [g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR]]) g.texParameteri(g.TEXTURE_2D, k, v); g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL, true);
    const wide = matchMedia('(min-aspect-ratio:1/1)'), Y4 = g.getUniformLocation(P, 'y4'), X4 = g.getUniformLocation(P, 'x4'), fades = () => wide.matches ? (g.uniform4f(Y4, .01, .15, .8, .99), g.uniform4f(X4, .01, .24, .86, .985)) : (g.uniform4f(Y4, .005, .13, .86, .995), g.uniform4f(X4, -1, -.5, 1.5, 2)); fades(); wide.addEventListener('change', () => { fades(); g.drawArrays(g.TRIANGLES, 0, 3); });
    return () => { if (V.readyState < 2) return; g.texImage2D(g.TEXTURE_2D, 0, g.RGB, g.RGB, g.UNSIGNED_BYTE, V); g.drawArrays(g.TRIANGLES, 0, 3); };
  };
  const each = f => V.requestVideoFrameCallback ? V.requestVideoFrameCallback(f) : requestAnimationFrame(f);
  return async stop => { // plays once and stays on the last picture. false: this phone or line will not play it
    try {
      await Promise.race([got.then(() => ready), wait(9000)]); if (V.readyState < 3 || stop()) return false; const paint = film(); let end = false; const go = () => { if (end) return; paint(); each(go); }; each(go); await V.play();
      await new Promise(r => { V.onended = r; const t0 = performance.now(); (function w() { V.ended || stop() || performance.now() - t0 > 12000 ? r() : setTimeout(w, 60); })(); }); paint(); end = true; return true;
    } catch (e) { console.warn(e.message); return false; }
  };
};
