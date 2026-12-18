// Scenes made of rendered layers at real depths. The camera travels straight through them.
import * as T from 'three';

export const D = 26.4, GAP = 20, HZ = { a: 0, b: -GAP, c: -2 * GAP, d: -3 * GAP }, BACK = 4; // resting camera z of each scene; the doors are seen from BACK behind the first
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const ss = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * x * (x * (x * 6 - 15) + 10); };
export const soft = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
export const U = { time: { value: 0 }, vel: { value: 0 } };
export const PM = { transparent: true, depthTest: false, depthWrite: false, side: T.DoubleSide, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor };

const VS = `varying vec2 vUv;uniform float sway,kick,kx,kw,time,vel;
void main(){vUv=uv;vec3 p=position;if(sway>0.){float h=pow(1.-uv.y,1.35),n=(uv.x-kx)*kw;p.x+=h*sway*(sin(time*.8+kx*9.+uv.x*kw*2.)*.35+vel*.5+kick*exp(-n*n));}
 gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}`;
// lit mixes in the same picture with its lamps burning: evenly, or round a ring from the lamp that was touched. hole opens a scalloped gold-edged window onto the next scene
const FS = `precision highp float;varying vec2 vUv;uniform sampler2D map,mapB;uniform vec2 size,mid;uniform vec4 cut;uniform float alpha,hole,lit,ring,ang,blur;
// lettering comes and goes softly out of focus: twelve taps on two circles, taken from a smaller copy of the picture
vec4 look(vec2 u){if(blur<.01)return texture2D(map,u);vec2 o=blur*.15/size;float b=blur*2.2;vec4 s=texture2D(map,u,b);for(int i=0;i<12;i++){float a=float(i)*2.4,r=sqrt((float(i)+.5)/12.);s+=texture2D(map,u+vec2(cos(a),sin(a))*r*o,b);}return s/13.;}
void main(){float ck=1.;if(cut.z>0.){vec2 cq=gl_FragCoord.xy-cut.xy;float cr=length(cq);ck=smoothstep(0.,2.,cr-cut.z*(.94+.08*abs(sin(atan(cq.y,cq.x)*6.))));if(ck<=0.)discard;}vec4 c=look(vUv)*ck;vec2 p=(vUv-mid)*size;
 if(lit>0.){float m=lit;if(ring>.5){float a=abs(mod(atan(p.y,p.x)-ang+9.42478,6.28319)-3.14159)/3.14159;m=smoothstep(0.,.14,lit*1.16-a);}c=mix(c,texture2D(mapB,vUv),m);}
 float g=0.;if(hole>0.){float r=length(p),e=hole*(.94+.08*abs(sin(atan(p.y,p.x)*6.))),s=smoothstep(e,e+.04,r);c*=s;g=(1.-smoothstep(.15,.2,r-e))*s*c.a;}
 gl_FragColor=vec4(mix(c.rgb,vec3(.9,.66,.27)*(.75+.4*vUv.y)*c.a,g),c.a)*alpha;}`;
// the water is one real sheet reaching into the distance; its picture is projected back from where it was rendered, and ripples bend it
const WV = `varying vec3 vP;uniform float z0;void main(){vP=vec3(position.xy,-position.z);gl_Position=projectionMatrix*viewMatrix*vec4(position.x,position.y,position.z+z0,1.);}`;
const WF = `precision highp float;varying vec3 vP;uniform sampler2D map;uniform vec4 rect,cut,rip[5];uniform float time,alpha,wet;
void main(){float ck=1.;if(cut.z>0.){vec2 cq=gl_FragCoord.xy-cut.xy;float cr=length(cq);ck=smoothstep(0.,2.,cr-cut.z*(.94+.08*abs(sin(atan(cq.y,cq.x)*6.))));if(ck<=0.)discard;}vec2 q=vP.xz,o=wet*vec2(.02*sin(q.y*2.6+time*1.5+q.x*.6),.035*sin(q.x*1.9-time*1.1+q.y*1.3));float li=0.;
 for(int i=0;i<5;i++){float t=time-rip[i].z;vec2 v=(q-rip[i].xy)*vec2(1.,.62);float r=length(v),w=r-t*1.9,a=exp(-w*w*7.)*exp(-t*1.1)*step(0.,t)*smoothstep(0.,.3,r+t),s=sin(w*9.)*a;o+=v/max(r,.1)*s*.34;li+=s;}
 q+=o;float k=q.y/2640.;vec2 u=(vec2(540.+q.x/k,960.-vP.y/k)-rect.xy)/rect.zw;if(u.y<0.||u.x<0.||u.x>1.||u.y>1.)discard;
 vec4 c=texture2D(map,vec2(u.x,1.-u.y));c.rgb+=vec3(1.,.86,.62)*max(li,0.)*.16*c.a;gl_FragColor=c*alpha*ck;}`;
// one flame: a warm teardrop that leans and breathes; b.x is how brightly it burns
const LV = `attribute vec4 a,b;varying vec2 vU;varying float vS,vL;uniform float time,vel;
void main(){vU=uv;vL=b.x;vS=b.y;float f=.07*sin(time*7.3+b.y*9.)+.05*sin(time*12.7+b.y*23.)+b.z,h=uv.y;vec2 s=vec2(a.w*.62,a.w*1.12*(1.+f*.7))*(.35+.65*b.x)*step(.01,b.x);
 vec3 p=vec3(a.x+position.x*s.x+h*h*a.w*(.1*sin(time*2.7+b.y*5.)+.05*sin(time*6.1+b.y)-vel*.22),a.y+(position.y+.5)*s.y,a.z);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`;
const LF = `precision highp float;varying vec2 vU;varying float vS,vL;uniform vec4 cut;uniform float time,alpha;
float drop(vec2 p,float w){float y=clamp(p.y,0.,1.);return w*pow(y,.5)*pow(1.-y,.95)*2.15-abs(p.x);}
void main(){float ck=1.;if(cut.z>0.){vec2 cq=gl_FragCoord.xy-cut.xy;float cr=length(cq);ck=smoothstep(0.,2.,cr-cut.z*(.94+.08*abs(sin(atan(cq.y,cq.x)*6.))));if(ck<=0.)discard;}vec2 p=vec2(vU.x-.5,vU.y);float n=.012*sin(p.y*17.-time*9.+vS*11.),o=drop(p+vec2(n,0.),.42),i=drop(vec2(p.x+n*.6,p.y*1.65-.06),.25),a=smoothstep(0.,.045,o)*smoothstep(0.,.02,p.y);
 vec3 c=mix(vec3(1.,.72,.2),vec3(.94,.26,.05),smoothstep(.15,.95,p.y));c=mix(c,vec3(1.,.9,.52),smoothstep(0.,.07,i));gl_FragColor=vec4(c,1.)*a*vL*alpha*ck;}`;

const G = new T.PlaneGeometry(1, 1), GS = new T.PlaneGeometry(1, 1, 24, 24), val = o => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, { value: v }]));
const none = new T.Vector4(), cuts = { a: new T.Vector4(), c: new T.Vector4() };

// columns of light: one picture cut into strips, each growing from its own foot
const EV = `attribute float ix;varying vec2 vUv;uniform float kick,time;void main(){vUv=uv;vec3 p=position;float h=1.+.05*sin(time*2.1+ix*1.7)+(.1+.28*abs(sin(ix*2.3+time*5.)))*clamp(kick,0.,1.6)*sin(time*9.+ix*2.);p.y=(p.y+.5)*h-.5;gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}`;
const strips = n => { const g = new T.BufferGeometry(), P = [], V = [], X = [], I = [], w = 12 * .98 + .76; for (let i = 0; i < n; i++) { const a = i * .98 / w, b = (i * .98 + .76) / w, j = i * 4; for (const [x, y] of [[a, 0], [b, 0], [b, 1], [a, 1]]) { P.push(x - .5, y - .5, 0); V.push(x, y); X.push(i); } I.push(j, j + 1, j + 2, j, j + 2, j + 3); } g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(V, 2)); g.setAttribute('ix', new T.Float32BufferAttribute(X, 1)); g.setIndex(I); return g; };
// loose pieces (laddoos, flowers) that drop or fly into the places they were rendered for: a = x, y, size, cell; b = turn, order
const BV = `attribute vec4 a,b;uniform float lit,fly,kk,sh,zz;uniform vec2 from;varying vec2 vU;varying float vA,vL;
void main(){float k=clamp((lit*1.3-b.y)/.3,0.,1.),e=1.-pow(1.-k,3.),t=b.x+(1.-e)*mix(.5,2.6,fly),s=a.z*mix(mix(1.9,1.,e),mix(.35,1.,e),fly);vec2 q=mat2(cos(t),sin(t),-sin(t),cos(t))*position.xy*s,c=vec2(a.x-540.,960.-a.y),f=from;
 c=mix(c,mix(f,c,e)+vec2(-(c-f).y,(c-f).x)*.16*sin(e*3.14159),fly);c+=vec2(7.,-11.)*sh*(1.+(1.-e)*3.);vU=(vec2(mod(a.w,4.),2.-floor(a.w/4.))+mix(vec2(.01),vec2(.99),uv))/vec2(4.,3.);vA=smoothstep(0.,.25,k)*mix(1.,.3,sh);vL=1.-sh;gl_Position=projectionMatrix*viewMatrix*vec4((c+q)*kk,zz,1.);}`;
const BF = `precision highp float;uniform sampler2D map;uniform float alpha;varying vec2 vU;varying float vA,vL;void main(){vec4 c=texture2D(map,vU);gl_FragColor=vec4(c.rgb*vL,c.a)*vA*alpha;}`;
// the song standing up round the record
const RV = `attribute vec4 a;attribute vec3 c;uniform float lit,time,kk,zz,r;uniform vec2 mid;varying vec2 vP;varying vec3 vC;varying float vH;void main(){float g=clamp(lit*1.5-a.z*.5,0.,1.),h=(14.+62.*a.y*(.62+.38*sin(time*(4.+a.w*3.)+a.w*9.)))*g+.01;vC=c;vH=h;vP=vec2(position.x*16.,(position.y+.5)*(h+16.));vec2 q=vec2(vP.x,r+vP.y-8.);float s=sin(a.x),k=cos(a.x);gl_Position=projectionMatrix*viewMatrix*vec4((vec2(mid.x-540.,960.-mid.y)+vec2(k*q.y+s*q.x,s*q.y-k*q.x))*kk,zz,1.);}`;
const RF = `precision highp float;uniform float alpha;varying vec2 vP;varying vec3 vC;varying float vH;void main(){float y=vP.y-8.,d=length(vec2(vP.x,y-clamp(y,0.,vH)));float a=smoothstep(7.5,6.2,d)*step(.2,vH);gl_FragColor=vec4(vC,1.)*a*alpha;}`;
const inst = (geo, n, o) => { const g = new T.InstancedBufferGeometry(); g.index = geo.index; g.setAttribute('position', geo.attributes.position); g.setAttribute('uv', geo.attributes.uv); for (const [k, [s, v]] of Object.entries(o)) g.setAttribute(k, new T.InstancedBufferAttribute(new Float32Array(v), s)); g.instanceCount = n; return g; };

// only the parts of a picture that hold something (listed by tools/pack.py)
const part = ([nx, ny, ...R]) => { const g = new T.BufferGeometry(), P = [], V = [], I = []; for (let i = 0; i < R.length; i += 3) { const x = R[i + 1] / nx, X = R[i + 2] / nx, y = 1 - (R[i] + 1) / ny, Y = 1 - R[i] / ny, j = V.length / 2; for (const [a, b] of [[x, y], [X, y], [X, Y], [x, Y]]) { P.push(a - .5, b - .5, 0); V.push(a, b); } I.push(j, j + 1, j + 2, j, j + 2, j + 3); } g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(V, 2)); g.setIndex(I); return g; };

export const build = (tex, data, round) => {
  const sh = s => round ? s.replace(/\*\(\.94\+\.08\*abs\(sin\(atan\([^)]*\)\*6\.\)\)\)/g, '') : s; // a plain circle where the opening is the moon or a ring of flowers
  const under = n => data.layers[n]?.cut && n[0] !== 'd' ? cuts[n[0]] : none; // what the opening sweeps away
  const scene = new T.Scene(), all = [], by = {}, fires = {}, lamps = {}, rips = Array.from({ length: 5 }, () => new T.Vector4(0, 0, -99, 0)); let ri = 0;
  const keep = (n, m, s, d) => { m.frustumCulled = false; Object.assign(m, { s, d, n, u: m.material.uniforms, fade: 1 }); by[n] = m; all.push(m); scene.add(m); return m; };
  for (const [n, o] of Object.entries(data.layers)) {
    if (!n.includes('_') || /^b_(wall|disc|ring)1$/.test(n)) continue; const s = n[0], [x, y, w, h] = o.r, hz = HZ[s];
    if (o.floor) {
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute([-16, o.floor, -(o.near || D), 16, o.floor, -(o.near || D), 16, o.floor, -35.8, -16, o.floor, -35.8], 3)); g.setIndex([0, 1, 2, 0, 2, 3]);
      const m = keep(n, new T.Mesh(g, new T.ShaderMaterial({ ...PM, vertexShader: WV, fragmentShader: sh(WF), uniforms: { ...val({ map: tex[n], rect: new T.Vector4(x, y, w, h), alpha: 1, z0: hz, rip: rips, wet: o.dry ? 0 : 1, cut: under(n) }), time: U.time } })), s, 35.8); m.renderOrder = 500 + (hz - 35.9) * 4; m.floor = o.floor; m.dry = o.dry; continue;
    }
    const lit = /^b_(wall|disc|ring)0$/.test(n) ? tex[n.slice(0, -1) + '1'] : null, k = o.d / D / 100, kind = /bell|toran|_eq/.exec(n)?.[0], bell = kind === 'bell', c = data.mid[s];
    const m = keep(n, new T.Mesh(kind === '_eq' ? strips(13) : o.swing ? GS : o.t && !lit ? part(o.t) : G, new T.ShaderMaterial({ ...PM, vertexShader: kind === '_eq' ? EV : VS, fragmentShader: sh(FS), uniforms: { ...val({ map: tex[n], cut: under(n), mapB: lit, size: new T.Vector2(w * k, h * k), mid: new T.Vector2((c[0] - x) / w, 1 - (c[1] - y) / h), alpha: 1, blur: 0, hole: 0, lit: 0, ring: +/ring/.test(n), ang: Math.PI / 2, sway: kind ? (bell ? 26 : 16) / w : 0, kick: 0, kx: bell ? .5 : .3, kw: bell ? .01 : 4 }), time: U.time, vel: U.vel } })), s, o.d);
    m.scale.set(w * k, h * k, 1); m.position.set((x + w / 2 - 540) * k, (960 - y - h / 2) * k, hz - o.d); m.renderOrder = 500 + (hz - o.d) * 4; m.kind = kind; m.hole = o.hole; m.fw = o.fw; m.x0 = m.position.x; m.y0 = m.position.y; m.sx = m.scale.x; m.sy = m.scale.y;
  }
  if (data.bits) {
    const { rows, d } = data.bits, n = rows.length, g = inst(G, n, { a: [4, rows.flatMap(r => r.slice(0, 4))], b: [4, rows.flatMap((r, i) => [r[4], i / n, 0, 0])] });
    for (const sh of [1, 0]) { const m = keep(sh ? 'b_bitsh' : 'b_bits', new T.Mesh(g, new T.ShaderMaterial({ ...PM, vertexShader: BV, fragmentShader: BF, uniforms: val({ map: tex.petals, lit: 0, fly: 0, kk: d / D / 100, sh, zz: HZ.b - d, from: new T.Vector2(), alpha: 1 }) })), 'b', d); m.renderOrder = 500 + (HZ.b - d) * 4 + .2 - sh * .1; }
  }
  if (data.bars) {
    const { c, r, n, d, cols } = data.bars, hex = cols.map(h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255)), I = [...Array(n).keys()], g = inst(G, n, { a: [4, I.flatMap(i => [i / n * 6.28319 + 1.5708, .3 + .7 * Math.abs(Math.sin(i * .9) * Math.cos(i * .37 + 1)), i / n, (i * 7 % 11) / 11])], c: [3, I.flatMap(i => hex[i * cols.length / n | 0])] });
    const m = keep('b_bars', new T.Mesh(g, new T.ShaderMaterial({ ...PM, vertexShader: RV, fragmentShader: RF, uniforms: { ...val({ lit: 0, kk: d / D / 100, zz: HZ.b - d, r, mid: new T.Vector2(...c), alpha: 1 }), time: U.time } })), 'b', d); m.renderOrder = 500 + (HZ.b - d) * 4 + .1;
  }
  // flames sit on their lamps, one draw call per lamp layer
  const flames = (rows, order, s, d, cut = none) => {
    const g = new T.InstancedBufferGeometry(), at = f => { const t = new T.InstancedBufferAttribute(new Float32Array(rows.flatMap(f)), 4); t.setUsage(T.DynamicDrawUsage); return t; }; g.index = G.index; g.setAttribute('position', G.attributes.position); g.setAttribute('uv', G.attributes.uv); g.instanceCount = rows.length;
    const a = at(r => r.a), b = at((r, i) => [r.l, i * 1.37 + d, 0, 0]); g.setAttribute('a', a); g.setAttribute('b', b);
    const m = new T.Mesh(g, new T.ShaderMaterial({ ...PM, vertexShader: LV, fragmentShader: sh(LF), uniforms: { time: U.time, vel: U.vel, alpha: { value: 1 }, cut: { value: cut } } }));
    m.frustumCulled = false; m.renderOrder = order; Object.assign(m, { s, d, a, b, rows, u: m.material.uniforms, puff: new Float32Array(rows.length), fade: 1 }); scene.add(m); return m;
  };
  for (const [x, y, h, L, s] of data.flames) (fires[`${s}_${L === 'ring' ? 'ring0' : L}`] ??= []).push([x, y, h]);
  for (const [n, R] of Object.entries(fires)) { const L = by[n], k = L.d / D / 100, m = lamps[n] = flames(R.map(([x, y, h]) => ({ a: [(x - 540) * k, (960 - y) * k, HZ[L.s] - L.d + .01, h * k], l: n === 'b_ring0' ? 0 : 1 })), L.renderOrder + .5, L.s, L.d, under(n)); m.n = n; all.push(m); }
  // little lamps set afloat by touching the water
  const ft = by.c_float, fr = data.layers.c_float?.r, fk = (data.layers.c_float?.d || 0) / D / 100; for (const m of [ft, by.a_float]) if (m) { scene.remove(m); all.splice(all.indexOf(m), 1); }
  const boats = Array.from({ length: ft ? 6 : 0 }, () => { const m = new T.Mesh(G, ft.material.clone()); m.material.uniforms.map.value = tex.c_float; m.frustumCulled = m.visible = false; m.t = -99; scene.add(m); return m; }), bf = ft && data.flames.length && flames(boats.map(() => ({ a: [0, 0, 0, 1], l: 0 })), 0, '', 0);

  return {
    scene, all, by, lamps, cuts, ripple: (x, z) => rips[ri++ % 5].set(x, -z, U.time.value, 0),
    float: (x, y, z, s) => { if (!ft) return; const m = boats.reduce((a, b) => a.t < b.t ? a : b); Object.assign(m, { t: U.time.value, x, y, z, s, v: (Math.random() - .5) * .25 }); },
    drift: (cz, vis) => {
      if (!ft) return;
      if (bf) bf.visible = false; boats.forEach((m, i) => {
        const t = U.time.value - m.t, z = m.z - t * .42, d = m.s ? cz - HZ[m.s] - z : 0, f = t < 9 && vis[m.s] ? ss(0, .5, t) * (1 - ss(7, 9, t)) * ss(2, 5, d) : 0; m.visible = f > .004; bf && bf.b.setX(i, f); if (!m.visible) return; if (bf) bf.visible = true;
        const w = fr[2] * fk * .8, h = fr[3] * fk * .8, y = m.y + .03 * Math.sin(t * 2.1 + i); m.scale.set(w, h, 1); m.position.set(m.x + m.v * t + .05 * Math.sin(t * 1.3), y + h * .42, HZ[m.s] + z); m.material.uniforms.alpha.value = f; m.renderOrder = 500 + m.position.z * 4; if (!bf) return; bf.renderOrder = m.renderOrder + .5; bf.a.setXYZW(i, m.position.x, y + h * .72, m.position.z + .01, .62);
      }); if (bf) bf.a.needsUpdate = bf.b.needsUpdate = true;
    },
  };
};

// carved doors: one picture, two leaves, each turning on its outer edge
export const doors = (tex, r, side = '#6E4316') => {
  const g = new T.Group(), w = r[2] / 200, h = r[3] / 100, set = [-1, 1].map(s => {
    const p = new T.Group(), mk = (geo, mat, o) => { const m = new T.Mesh(geo, mat); m.frustumCulled = false; m.renderOrder = o; p.add(m); return m; };
    const edge = mk(new T.PlaneGeometry(.26, h), new T.MeshBasicMaterial({ color: side, depthTest: false, transparent: true, side: T.DoubleSide }), 4000); edge.rotation.y = Math.PI / 2; edge.position.set(-s * w, 0, -.13);
    const f = mk(new T.PlaneGeometry(w, h), new T.ShaderMaterial({ ...PM, side: T.FrontSide, uniforms: val({ map: tex, o: s > 0 ? .5 : 0, sh: 1, gl: 0 }), vertexShader: 'varying vec2 vUv;uniform float o;void main(){vUv=vec2(uv.x*.5+o,uv.y);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'precision highp float;varying vec2 vUv;uniform sampler2D map;uniform float sh,gl;void main(){vec4 c=texture2D(map,vUv);float e=abs(vUv.x-.5)*2.;gl_FragColor=vec4(c.rgb*sh+vec3(1.,.62,.28)*gl*exp(-e*7.)*(.2+c.rgb)*c.a,c.a);}' }), 4001);
    f.position.x = -s * w / 2; p.position.x = s * w; g.add(p); return { p, f, edge, s };
  });
  g.position.z = BACK - D;
  return { g, set, open: k => { for (const { p, f, edge, s } of set) { p.rotation.y = s * 1.78 * k; f.material.uniforms.sh.value = 1 - .5 * k; f.material.uniforms.gl.value = Math.sin(Math.min(1, k * 2.4) * Math.PI) * .8; edge.visible = k > .01; } g.visible = k < .999; } };
};

// the front door inside a scene: its two leaves swing inward
export const leaf = (tex, { r, d }, hz) => {
  const { g, set } = doors(tex, r, '#4A1C14'), k = d / D; g.scale.setScalar(k); g.position.set((r[0] + r[2] / 2 - 540) / 100 * k, (960 - r[1] - r[3] / 2) / 100 * k, hz - d); g.traverse(m => m.renderOrder = 500 + (hz - d) * 4);
  return { g, open: e => { for (const { p, f, edge, s } of set) { p.rotation.y = -s * 1.5 * e; f.material.uniforms.sh.value = 1 - .45 * e; edge.visible = false; } } };
};

// ---------- petals: one atlas, one draw call per group
const PV = `attribute vec4 a,b,c;uniform float time,mode,bloom,t0,camZ,sh,zoff,spin;uniform vec3 at;uniform vec2 view;uniform vec4 word[2];uniform float clear;varying vec2 vU;varying float vA,vL;
mat3 rot(vec3 r){vec3 s=sin(r),q=cos(r);return mat3(q.z,s.z,0.,-s.z,q.z,0.,0.,0.,1.)*mat3(q.y,0.,-s.y,0.,1.,0.,s.y,0.,q.y)*mat3(1.,0.,0.,0.,q.x,s.x,0.,-s.x,q.x);}
void main(){vec3 p=vec3(position.xy*b.x,0.);vec4 mv;vA=1.;vL=1.;float cell=b.y;
 vU=(vec2(mod(cell,4.),2.-floor(cell/4.))+mix(vec2(.02),vec2(.98),uv))/vec2(4.,3.);
 if(mode<.5){ // falling, and streaming past as the camera moves in
  float d=mod(a.z*22.+camZ,22.)+3.5,hh=d*view.y,hw=d*view.x;vec3 r=c.xyz+time*vec3(b.z,b.w,b.z*.6);p=rot(r)*p;
  float y=fract(a.y-time*c.w/hh*.5)*2.5-1.25;mv=vec4(p+vec3((a.x+.06*sin(time*b.z+a.z*20.))*hw*1.05,y*hh,-d),1.);vA=smoothstep(8.,12.,d)*smoothstep(25.5,22.,d);vL=.78+.3*abs(sin(r.x));
 }else if(mode<1.5){ // burst
  float t=time-t0;vec3 r=c.xyz+t*vec3(b.z,b.w,b.z)*2.2;p=rot(r)*p;float e=1.-exp(-t*2.6);
  mv=vec4(p+at+a.xyz*e*a.w+vec3(0.,-1.9*t*t,0.),1.);vA=(t<0.||t>2.4)?0.:1.-smoothstep(1.5,2.4,t);vL=.8+.3*abs(sin(r.x));
 }else if(mode>2.5){ // dropped along a finger's path
  float t=time-a.w;vec3 r=c.xyz+t*vec3(b.z,b.w,b.z)*1.6;p=rot(r)*p*smoothstep(0.,.12,t);mv=vec4(p+vec3(a.x+b.z*t*.35,a.y-.5*t-1.1*t*t,-13.),1.);vA=t>1.5?0.:1.-smoothstep(.7,1.5,t);vL=.8+.3*abs(sin(r.x));
 }else{ // closing rings
  float k=clamp(bloom*2.1-a.z,0.,1.);k=1.-pow(1.-k,3.);float an=a.y+(1.-k)*a.w+(time*.022+spin*(.35+.65*smoothstep(13.,4.,a.x)))*sign(a.w),r=mix(4.5,a.x,k);
  p=rot(vec3(0.,0.,(b.z>.5?c.x:an+c.x)+(1.-k)*2.))*p*k;mv=viewMatrix*vec4(p+vec3(cos(an)*r+sh*.07,sin(an)*r-sh*.13,zoff),1.);vA=mix(1.,.42,sh);vL=1.-sh;}
 if(mode<1.5||mode>2.5){vec3 m=mv.xyz-p;vec2 q=m.xy/(-m.z*view);for(int i=0;i<2;i++){vec2 o=abs(q-word[i].xy)-word[i].zw;vA*=mix(1.,smoothstep(0.,.09,max(o.x,o.y)),clear);}} // never over words
 gl_Position=projectionMatrix*mv;}`;
const PF = `precision highp float;uniform sampler2D map;varying vec2 vU;varying float vA,vL;void main(){vec4 c=texture2D(map,vU);gl_FragColor=vec4(c.rgb*vL,c.a)*vA;}`;
export const petals = (tex, rows, u, order) => {
  const g = new T.InstancedBufferGeometry(); g.index = G.index; g.setAttribute('position', G.attributes.position); g.setAttribute('uv', G.attributes.uv);
  ['a', 'b', 'c'].forEach((k, i) => g.setAttribute(k, new T.InstancedBufferAttribute(new Float32Array(rows.flatMap(r => r[i])), 4))); g.instanceCount = rows.length;
  const m = new T.Mesh(g, new T.ShaderMaterial({ ...PM, vertexShader: PV, fragmentShader: PF, uniforms: { time: U.time, ...val({ map: tex, mode: 0, bloom: 0, t0: -99, camZ: 0, sh: 0, spin: 0, zoff: 0, at: new T.Vector3(), clear: 0, word: [new T.Vector4(9, 9, 0, 0), new T.Vector4(9, 9, 0, 0)], view: new T.Vector2(1, 1), ...u }) } }));
  m.frustumCulled = false; m.renderOrder = order; m.u = m.material.uniforms; return m;
};
const r = Math.random, KIND = [0, 1, 2, 3, 0, 1, 2, 11, 3];
export const fallRows = n => Array.from({ length: n }, () => [[(r() < .5 ? -1 : 1) * (.7 + r() * .3), r(), r(), 0], [.3 + r() * .26, KIND[r() * 9 | 0], (r() - .5) * 3, (r() - .5) * 3], [r() * 6, r() * 6, r() * 6, 1 + r()]]);
export const burstRows = n => Array.from({ length: n }, () => { const q = r() * 6.283; return [[Math.cos(q), Math.sin(q) * .9 + .35, r() * .9, 1.5 + r() * 4.5], [.4 + r() * .5, KIND[r() * 9 | 0], (r() - .5) * 5, (r() - .5) * 5], [r() * 6, r() * 6, r() * 6, 0]]; });
// closing rings: [count, radius px, size px, cells, petals face outward]
export const ringRows = R => R.flatMap(([n, R, s, c, f], k) => Array.from({ length: n }, (_, i) => [[R / 100, i / n * 6.2832, k * .1 + r() * .06, (k % 2 ? 1 : -1) * (.5 + r() * .2)], [s / 88, c[i % c.length], f ? 0 : 1, 0], [f ? -Math.PI / 2 : i * .93, 0, 0, 0]]));
