// The palace inside the card: flat painted layers at real depths, all sharing one shader.
import * as T from 'three';
import meta from './meta.json';

export const D = 26.375; // at this distance 1080 design px = 10.8 units
export const H = [30, 10, -9, -32, -55]; // resting camera z: card, title, date, venue, rangoli
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const mix = (a, b, k) => a + (b - a) * k;
export const ss = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * x * (x * (x * 6 - 15) + 10); };
export const soft = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); }; // gentler than ss: lower top speed
export const U = { clip: { value: new T.Vector4(0, 0, 1e5, 1e5) }, time: { value: 0 }, vel: { value: 0 } };
const PM = { transparent: true, depthTest: false, depthWrite: false, side: T.DoubleSide, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor };
const CLIP = 'if(gl_FragCoord.x<clip.x||gl_FragCoord.y<clip.y||gl_FragCoord.x>clip.z||gl_FragCoord.y>clip.w)discard;';

const VS = `varying vec2 vUv;varying float vSh;uniform float side,curt,swing,time,vel,kick,kx,hop;
float q(float x){x=clamp(x,0.,1.);return x*x*x*(x*(x*6.-15.)+10.);}
void main(){vUv=uv;vSh=1.;vec3 p=position;
 if(swing>0.){float h=pow(1.-uv.y,1.4);p.x+=h*(swing*sin(time*.9+uv.x*9.)+vel*.05*sin(uv.x*14.+1.));p.y+=h*abs(vel)*.05;
  float n=(uv.x-kx)*2.6;p.x+=h*kick*exp(-n*n);}
 if(hop!=0.){p.y=(p.y+.5)*(1.+hop)-.5;p.x*=1.-hop*.6;}
 if(side!=0.){ // silk gathers to its side, the hem lags the rail
  float o=q((curt-(1.-uv.y)*.16)/.84),u=side>0.?uv.x:1.-uv.x,w=mix(1.,.1,o),f=mix(5.,9.,o),a=mix(.05,.24,o),x=u*w*1.015;
  p.x=(side>0.?x:1.-x)-.5;float th=u*f*6.283+uv.y*1.1+time*.5;vSh=1.+a*cos(th)-.06*o;}
 gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}`;
const FS = `precision highp float;varying vec2 vUv;varying float vSh;uniform sampler2D map;uniform vec4 clip,shade;uniform vec2 uA,uB,size;uniform float alpha,hole,soft,mid;
void main(){${CLIP}
 vec4 c=texture2D(map,mix(uA,uB,vUv),soft);float g=0.;
 if(hole>0.){vec2 p=(vUv-vec2(.5,mid))*size;float r=length(p),e=hole*(.93+.09*abs(sin(atan(p.y,p.x)*6.))),s=smoothstep(e,e+.05,r);c*=s;g=(1.-smoothstep(.22,.27,r-e))*s;}
 vec3 col=mix(c.rgb*vSh,vec3(.86,.62,.24)*(.8+.35*vUv.y),g);col=mix(col,shade.rgb*c.a,shade.a);gl_FragColor=vec4(col,c.a)*alpha;}`;
const G = new T.PlaneGeometry(1, 1), GS = new T.PlaneGeometry(1, 1, 48, 24);

// only the parts of a picture that hold something (listed in meta.json under t)
const part = ([nx, ny, ...R]) => { const g = new T.BufferGeometry(), P = [], V = [], I = []; for (let i = 0; i < R.length; i += 3) { const x = R[i + 1] / nx, X = R[i + 2] / nx, y = 1 - (R[i] + 1) / ny, Y = 1 - R[i] / ny, j = V.length / 2; for (const [a, b] of [[x, y], [X, y], [X, Y], [x, Y]]) { P.push(a - .5, b - .5, 0); V.push(a, b); } I.push(j, j + 1, j + 2, j, j + 2, j + 3); } g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(V, 2)); g.setIndex(I); return g; };

export const build = tex => {
  const scene = new T.Scene(), all = [];
  // place a design rectangle so it lines up from resting camera hz at depth d
  const sprite = (n, [x, y, w, h], d, hz, o = {}) => {
    const k = d / D / 100;
    const m = new T.ShaderMaterial({ ...PM, vertexShader: VS, fragmentShader: FS, uniforms: {
      map: { value: tex[n] }, clip: U.clip, time: U.time, vel: U.vel, uA: { value: new T.Vector2(...(o.uA || [0, 0])) }, uB: { value: new T.Vector2(...(o.uB || [1, 1])) },
      size: { value: new T.Vector2(w * k, h * k) }, alpha: { value: o.alpha ?? 1 }, hole: { value: 0 }, mid: { value: 1 - (960 - y) / h }, soft: { value: o.soft ?? 0 },
      shade: { value: new T.Vector4(...(o.shade || [0, 0, 0, 0])) }, side: { value: o.side || 0 }, curt: { value: 0 }, swing: { value: o.swing || 0 }, kick: { value: 0 }, kx: { value: .5 }, hop: { value: 0 } } });
    const s = new T.Mesh(o.side || o.swing ? GS : meta.t[n] && !o.soft ? part(meta.t[n]) : G, m);
    s.u = m.uniforms; s.frustumCulled = false; s.near = o.near || 0;
    s.scale.set(w * k * (o.flip ? -1 : 1), h * k * (o.flop ? -1 : 1), 1);
    s.position.set((x + w / 2 - 540) * k + (o.dx || 0), (960 - y - h / 2) * k + (o.dy || 0), hz - d);
    s.renderOrder = 500 + s.position.z * 4; scene.add(s); all.push(s); return s;
  };
  // a cut-paper wall and the soft shadow it throws on whatever is behind
  const wall = (n, d, hz) => { sprite(n, meta.r[n], d + .7, hz, { shade: [.16, .02, 0, 1], alpha: .34, soft: 4, dx: .22, dy: -.4 }); return sprite(n, meta.r[n], d, hz); };
  const prop = (n, x, y, w, d, hz, o) => { const [pw, ph, pad] = meta.p[n], k = w / (pw - 2 * pad); const s = sprite(n, [x - pad * k, y - pad * k, pw * k, ph * k], d, hz, o); if (n !== 'corner') { s.kind = n; s.hz = hz; s.swings = !!o?.swing; } return s; };
  const steps = hz => sprite('stairs', [-250, 1640, 1580, 1500], 22.6, hz);

  // gates seen through the opened card
  wall('w1', 32.4, H[0]); wall('w2', 35.6, H[0]);
  // title, with a silk curtain behind it
  const cur = [1, -1].map(s => sprite('curtain', s > 0 ? [-160, -260, 700, 2440] : [540, -260, 700, 2440], 33.6, H[1], { side: s, uA: [s > 0 ? 0 : .5, 0], uB: [s > 0 ? .5 : 1, 1] }));
  wall('w3', 23.4, H[1]); steps(H[1]);
  prop('urli', 300, 1290, 480, 22, H[1], { near: 5 });
  prop('parasol', -290, 690, 470, 21.6, H[1], { swing: .01 }); prop('parasol', 900, 690, 470, 21.6, H[1], { swing: .01, flip: 1 });
  prop('toran', -60, -255, 1200, 21, H[1], { swing: .012 });
  prop('kalash', -90, 1350, 440, 19.4, H[1]); prop('dhol', 660, 1400, 480, 19, H[1]);
  // date
  const bg2 = sprite('bg', meta.r.bg, 36, H[2]); wall('w4b', 27.4, H[2]); wall('w4', 23.4, H[2]); steps(H[2]);
  prop('thali', 325, 1275, 430, 21.8, H[2], { near: 5 }); prop('toran', -60, -250, 1200, 21, H[2], { swing: .012 });
  prop('kalash', -80, 1370, 430, 19.4, H[2]); prop('kalash', 730, 1370, 430, 19.4, H[2], { flip: 1 });
  // venue
  const bg3 = sprite('bg', meta.r.bg, 36, H[3]); wall('w5b', 27.4, H[3]); wall('w5', 23.4, H[3]); steps(H[3]);
  prop('corner', -70, -40, 420, 21.5, H[3], { flop: 1 }); prop('corner', 730, -40, 420, 21.5, H[3], { flip: 1, flop: 1 });
  prop('dhol', 300, 1380, 470, 21.6, H[3], { near: 5 }); prop('urli', -190, 1470, 460, 19.4, H[3]); prop('urli', 810, 1470, 460, 19.4, H[3]);
  // rangoli floor
  sprite('bg4', meta.r.bg4, D, H[4]);
  return { scene, all, cur, bg2, bg3 };
};

// ---------- petals: one atlas, one draw call per group
const PV = `attribute vec4 a,b,c;uniform float time,mode,bloom,t0,camZ,sh,zoff,spin;uniform vec3 at;uniform vec2 view;varying vec2 vU;varying float vA,vL;
mat3 rot(vec3 r){vec3 s=sin(r),q=cos(r);return mat3(q.z,s.z,0.,-s.z,q.z,0.,0.,0.,1.)*mat3(q.y,0.,-s.y,0.,1.,0.,s.y,0.,q.y)*mat3(1.,0.,0.,0.,q.x,s.x,0.,-s.x,q.x);}
void main(){vec3 p=vec3(position.xy*b.x,0.);vec4 mv;vA=1.;vL=1.;float cell=b.y;
 vU=(vec2(mod(cell,4.),2.-floor(cell/4.))+mix(vec2(.02),vec2(.98),uv))/vec2(4.,3.);
 if(mode<.5){ // falling, and streaming past as the camera moves in
  float d=mod(a.z*22.+camZ,22.)+3.5,hh=d*view.y,hw=d*view.x;vec3 r=c.xyz+time*vec3(b.z,b.w,b.z*.6);p=rot(r)*p;
  float y=fract(a.y-time*c.w/hh*.5)*2.5-1.25;mv=vec4(p+vec3((a.x+.06*sin(time*b.z+a.z*20.))*hw*1.05,y*hh,-d),1.);
  vA=smoothstep(8.,12.,d)*smoothstep(25.5,22.,d);vL=.82+.3*abs(sin(r.x));
 }else if(mode<1.5){ // burst
  float t=time-t0;vec3 r=c.xyz+t*vec3(b.z,b.w,b.z)*2.2;p=rot(r)*p;float e=1.-exp(-t*2.6);
  mv=vec4(p+at+a.xyz*e*a.w+vec3(0.,-1.9*t*t,0.),1.);vA=(t<0.||t>2.4)?0.:1.-smoothstep(1.5,2.4,t);vL=.85+.3*abs(sin(r.x));
 }else if(mode>2.5){ // petals dropped along a finger's path
  float t=time-a.w;vec3 r=c.xyz+t*vec3(b.z,b.w,b.z)*1.6;p=rot(r)*p*smoothstep(0.,.12,t);mv=vec4(p+vec3(a.x+b.z*t*.35,a.y-.5*t-1.1*t*t,-13.),1.);vA=t>1.5?0.:1.-smoothstep(.7,1.5,t);vL=.85+.3*abs(sin(r.x));
 }else{ // rangoli rings
  float k=clamp(bloom*2.1-a.z,0.,1.);k=1.-pow(1.-k,3.);float an=a.y+(1.-k)*a.w+(time*.022+spin*(.35+.65*smoothstep(13.,4.,a.x)))*sign(a.w),r=mix(4.5,a.x,k);
  p=rot(vec3(0.,0.,(b.z>.5?c.x:an+c.x)+(1.-k)*2.))*p*k;mv=viewMatrix*vec4(p+vec3(cos(an)*r+sh*.07,sin(an)*r-sh*.11,zoff),1.);vA=mix(1.,.36,sh);vL=1.-sh;}
 gl_Position=projectionMatrix*mv;}`;
const PF = `precision highp float;uniform sampler2D map;uniform vec4 clip;varying vec2 vU;varying float vA,vL;void main(){${CLIP}vec4 c=texture2D(map,vU);gl_FragColor=vec4(c.rgb*vL,c.a)*vA;}`;
const open = { value: new T.Vector4(0, 0, 1e5, 1e5) };
export const petals = (tex, rows, u, order) => {
  const g = new T.InstancedBufferGeometry(); g.index = G.index; g.setAttribute('position', G.attributes.position); g.setAttribute('uv', G.attributes.uv);
  ['a', 'b', 'c'].forEach((k, i) => g.setAttribute(k, new T.InstancedBufferAttribute(new Float32Array(rows.flatMap(r => r[i])), 4))); g.instanceCount = rows.length;
  const m = new T.Mesh(g, new T.ShaderMaterial({ ...PM, vertexShader: PV, fragmentShader: PF, uniforms: { map: { value: tex }, time: U.time, clip: open, mode: { value: 0 }, bloom: { value: 0 }, t0: { value: -99 }, camZ: { value: 0 }, sh: { value: 0 }, spin: { value: 0 }, zoff: { value: 0 }, at: { value: new T.Vector3() }, view: { value: new T.Vector2(1, 1) }, ...u } }));
  m.frustumCulled = false; m.renderOrder = order; m.u = m.material.uniforms; return m;
};
const r = Math.random, KIND = [0, 1, 2, 3, 0, 1, 9, 10, 11, 6, 7, 4, 5];
export const fallRows = n => Array.from({ length: n }, () => [[(r() < .5 ? -1 : 1) * (.66 + r() * .34), r(), r(), 0], [.26 + r() * .26, KIND[r() * 13 | 0], (r() - .5) * 3, (r() - .5) * 3], [r() * 6, r() * 6, r() * 6, 1.1 + r() * 1.1]]);
export const burstRows = n => Array.from({ length: n }, () => { const q = r() * 6.283; return [[Math.cos(q), Math.sin(q) * .9 + .35, r() * .9, 1.5 + r() * 4.5], [.35 + r() * .5, KIND[r() * 13 | 0], (r() - .5) * 5, (r() - .5) * 5], [r() * 6, r() * 6, r() * 6, 0]]; });
// rings match the film's closing rangoli: [count, radius px, size px, petal cells, petals face outward]
const RINGS = [[48, 436, 62, [7, 6, 8], 0], [44, 497, 104, [0, 2], 1], [38, 572, 112, [5, 4], 0], [40, 655, 130, [9, 11, 10], 1], [60, 722, 72, [6, 7, 8], 0], [56, 800, 118, [2, 0], 1], [58, 880, 112, [4], 0], [52, 965, 134, [9, 10, 11], 1], [64, 1075, 126, [4, 5], 0], [60, 1180, 130, [0, 2], 1], [70, 1290, 130, [5, 4], 0]];
export const ringRows = () => RINGS.flatMap(([n, R, s, c, f], k) => Array.from({ length: n }, (_, i) => [[R / 100, i / n * 6.2832, k * .1 + r() * .06, (k % 2 ? 1 : -1) * (.5 + r() * .2)], [s / 91, c[i % c.length], f ? 0 : 1, 0], [f ? -Math.PI / 2 : i * .93, 0, 0, 0]]));
