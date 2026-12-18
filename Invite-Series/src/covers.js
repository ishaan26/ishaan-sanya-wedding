// What each invite is wrapped in, and how it lets you in: a cloth that lifts, a lotus that opens, leaves that swing aside, tiles that turn, velvet that parts.
// All are drawn in front of everything, on a plane D away from a still camera, in the same units as the scenes. open(0) is shut, open(1) is gone.
import * as T from 'three';
import { D, ss, soft, U, PM, clamp } from './world.js';

const val = o => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, { value: v }])), G = new T.PlaneGeometry(1, 1);
const VS = 'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', FS = 'precision highp float;varying vec2 vUv;uniform sampler2D map;uniform float tone,alpha;uniform vec3 deep;void main(){vec4 c=texture2D(map,vUv);gl_FragColor=vec4(c.rgb*mix(deep,vec3(1.),tone),c.a)*alpha;}';
const box = r => ({ x: (r[0] + r[2] / 2 - 540) / 100, y: (960 - r[1] - r[3] / 2) / 100, w: r[2] / 100, h: r[3] / 100 });
const pic = (tex, order, extra = {}) => { const m = new T.Mesh(extra.geo || G, new T.ShaderMaterial({ ...PM, vertexShader: extra.vs || VS, fragmentShader: extra.fs || FS, uniforms: { ...val({ map: tex, tone: 1, alpha: 1, deep: new T.Vector3(), ...extra.u }), time: U.time } })); m.frustumCulled = false; m.renderOrder = order; m.u = m.material.uniforms; return m; };
const plain = (col, order) => { const m = new T.Mesh(G, new T.MeshBasicMaterial({ color: col, transparent: true, depthTest: false, depthWrite: false })); m.scale.set(60, 60, 1); m.frustumCulled = false; m.renderOrder = order; return m; };
// the lock in the middle, its own object so it can fall, spin or roll away
const SHADE = 'precision highp float;varying vec2 vUv;uniform float alpha;void main(){float r=length(vUv-.5)*2.;gl_FragColor=vec4(.05,.01,.03,1.)*.62*smoothstep(1.,.62,r)*alpha;}';
const lock = (g, tex, r, order) => { const b = box(r), s = pic(tex, order), h = pic(null, order - .5, { fs: SHADE }); g.add(h); s.scale.set(b.w, b.h, 1); s.position.set(b.x, b.y, 0); g.add(s); return Object.assign(s, { w: b.w, h: b.h, x0: b.x, y0: b.y, to: (x, y, rot, k) => { s.position.set(b.x + x, b.y + y, 0); s.rotation.z = rot; s.scale.set(b.w * k, b.h * k, 1); s.visible = k > .002 && Math.abs(x) < 12 && y > -20; h.position.set(b.x + x + .22, b.y + y - .34, 0); h.scale.set(b.w * k * 1.22, b.h * k * 1.22, 1); h.visible = s.visible; }, off: () => { s.visible = h.visible = false; } }); };

// the flowers along the top edge go up last
const border = (g, tex, L) => { if (!L.swag) return () => { }; const b = box(L.swag.r), m = pic(tex.swag, 4006); m.scale.set(b.w, b.h, 1); g.add(m); return k => { m.position.set(b.x, b.y + 12 * soft(.42, .98, k), 0); m.visible = k < .98; }; };
const CLOTH = `uniform float k,time;uniform vec4 b;varying vec2 vUv;varying float vS;void main(){vUv=uv;float s=(1.-uv.y)*b.w,top=b.y+b.w*.5,x=b.x+(uv.x-.5)*b.z;
 float L=mix(b.w+1.,2.6,k)-k*(1.-k)*(4.4*cos(x*.42+.5)-1.5),o=max(0.,s-L),f=sin(o*2.4+x*.12);vS=1.+.05*sin(x*1.7+s*.35+time*1.1);
 float y=s<L?s:L-.2-.55*f*min(1.,o);vS*=s<L?1.-.28*exp(-(L-s)*1.6)*step(.001,k):.72+.34*cos(o*2.4+x*.12);
 float sw=k*(1.-k)*4.;x+=sw*.22*sin(s*.5-time*3.2)*smoothstep(0.,12.,s)+.05*sin(s*.4+time*.9);y-=smoothstep(.8,1.,k)*7.;gl_Position=projectionMatrix*modelViewMatrix*vec4(x,top-y,0.,1.);}`;
const CLOTHF = 'precision highp float;varying vec2 vUv;varying float vS;uniform sampler2D map;void main(){gl_FragColor=vec4(texture2D(map,vUv).rgb*vS,1.);}';
const cloth = (tex, L) => {
  const g = new T.Group(), b = box(L.door.r), c = pic(tex.door, 4000, { geo: new T.PlaneGeometry(1, 1, 36, 150), vs: CLOTH, fs: CLOTHF, u: { k: 0, b: new T.Vector4(b.x, b.y, b.w, b.h) } }); g.add(c); const s = lock(g, tex.seal, L.seal.r, 4010), w = border(g, tex, L);
  return { g, open: k => { w(k); const e = soft(0, .34, k); s.to(0, 1.1 * Math.sin(Math.min(1, e * 2.6) * Math.PI) * (e < .385 ? .35 : 0) - 26 * Math.max(0, e - .2) ** 2, -.35 * e, 1); c.u.k.value = soft(.14, 1, k); c.visible = k < .999; g.visible = k < .999; } };
};

const PETAL = 'varying vec2 vUv;uniform float pin;void main(){vUv=uv;vec3 p=position;p.x*=mix(1.,sin(1.5708*smoothstep(-.015,.62,uv.y)),pin);gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}'; // the foot narrows to a point as a petal comes away
const lotus = (tex, L, fn) => {
  const g = new T.Group(), back = plain(fn.back, 3990), r = L.petal.r, w = r[2] / 100, h = r[3] / 100, P = []; g.add(back); const geo = new T.PlaneGeometry(1, 1, 6, 30); geo.translate(0, .5, 0);
  [[12, 1.5, .3, .13], [11, 1.12, .55, 0], [10, .82, .78, .2], [9, .55, 1, 0]].forEach(([n, sc, tone, off], j) => { for (let i = 0; i < n; i++) { const m = pic(tex.petal, 4000 + j * 20 + i % 2 * 10 + i * .1, { geo, vs: PETAL, u: { pin: 0 } }), a = (i + off) / n * 2 * Math.PI; m.u.tone.value = tone * (i % 2 ? 1 : .86); m.u.deep.value.set(...fn.deep); m.a = a; m.j = j; m.sc = sc; g.add(m); P.push(m); } });
  const s = lock(g, tex.seal, L.seal.r, 4100);
  return { g, open: k => {
    back.material.opacity = 1 - ss(.28, .5, k); s.to(0, 0, -2.2 * soft(0, .3, k), 1 - soft(.02, .3, k)); g.visible = k < .999;
    for (const m of P) { const d = (3 - m.j) * .13, e = soft(d, d + .6, k), a = m.a + e * .55 * (m.j % 2 ? 1 : -1), R = e * e * 21, z = m.sc * (1 + e * .5); m.position.set(-Math.sin(a) * R, Math.cos(a) * R, 0); m.rotation.z = a; m.scale.set(w * z * (1 + .18 * Math.sin(e * 3.14)), h * z * (1 - .25 * Math.sin(e * 3.14)), 1); m.u.pin.value = ss(0, .22, e); m.visible = e < .999; }
  } };
};

const leaves = (tex, L, fn) => {
  const g = new T.Group(), back = plain(fn.back, 3990), r = L.leaf.r, w = r[2] / 100, h = r[3] / 100, geo = new T.PlaneGeometry(1, 1), P = []; geo.translate(0, .5, 0); g.add(back);
  const n = 8; for (let i = 0; i < n * 2; i++) { const s = i % 2 ? 1 : -1, j = i >> 1, m = pic(tex.leaf, 4000 + (i * 7 % 16), { geo }); m.u.tone.value = .72 + (i * 5 % 7) * .05; Object.assign(m, { s, j, y0: -15.5 + j * 3.9 + (s > 0 ? 1.9 : 0), a0: s * (1.18 + (i * 3 % 5) * .06) }); g.add(m); P.push(m); }
  const s = lock(g, tex.seal, L.seal.r, 4100);
  return { g, lone: on => { s.lone = on; }, open: k => { // the middle leaves go first
    back.material.opacity = 1 - ss(.18, .5, k); g.visible = k < .999; if (s.lone) s.off(); else s.to(0, 0, 2.6 * soft(0, .34, k), 1 - soft(.02, .34, k));
    for (const m of P) { const d = Math.abs(m.j - 3.5) / 3.5 * .26, e = soft(d, d + .72, k); m.rotation.z = m.a0 * (1 - e * .72) + m.s * .03 * Math.sin(U.time.value * 1.2 + m.j); m.position.set(m.s * (8.4 + e * 6.5), m.y0 - e * 5.5, 0); m.scale.set(w * m.s * .92, h * .86, 1); m.visible = e < .999; }
  } };
};

const TV = `attribute vec4 a;uniform float k;uniform vec4 b;varying vec2 vUv;varying float vS;void main(){float e=clamp((k*1.5-a.z*.5),0.,1.),th=e*e*(3.-2.*e)*1.62;vec3 p=vec3(position.xy*1.2,0.);vUv=(a.xy+p.xy-b.xy)/b.zw+.5;vec2 r=mod(a.w,2.)<.5?vec2(1.,0.):vec2(0.,1.);
 float q=dot(p.xy,vec2(r.y,r.x));vec2 o=vec2(r.y,r.x);p.xy+=o*(q*cos(th)-q);p.z=q*sin(th)+sin(min(th,1.57))*2.6;vS=.45+.55*cos(th)+.9*exp(-pow((e-.28)*9.,2.))*step(.001,e);gl_Position=projectionMatrix*modelViewMatrix*vec4(vec3(a.xy,0.)+p,1.);if(e>.985)gl_Position=vec4(2.,2.,2.,1.);}`;
const tiles = (tex, L) => {
  const g = new T.Group(), b = box(L.door.r), A = []; for (let r = -13; r <= 14; r++) for (let c = -5; c <= 5; c++) A.push(c * 1.2, 9.6 - 9.6 - r * 1.2, Math.min(1, Math.hypot(c * 1.2, r * 1.2) / 13), (c + r + 40));
  const i = new T.InstancedBufferGeometry(); i.index = G.index; i.setAttribute('position', G.attributes.position); i.setAttribute('uv', G.attributes.uv); i.setAttribute('a', new T.InstancedBufferAttribute(new Float32Array(A), 4)); i.instanceCount = A.length / 4;
  const c = pic(tex.door, 4000, { geo: i, vs: TV, fs: CLOTHF, u: { k: 0, b: new T.Vector4(b.x, b.y, b.w, b.h) } }); g.add(c); const s = lock(g, tex.seal, L.seal.r, 4100);
  return { g, open: k => { const e = soft(.02, .62, k), x = 13 * e * e; s.to(x, .9 * Math.sin(Math.min(1, e * 1.6) * Math.PI) * .6, -x / 2.1 - 5 * soft(0, .3, k), 1); c.u.k.value = soft(.1, 1, k); g.visible = k < .999; } };
};

const VV = `uniform float k,side,time;uniform vec4 b;varying vec2 vUv;varying float vS;void main(){vUv=uv;float u=uv.x,e=clamp(k*1.22-(1.-uv.y)*.22,0.,1.);e=e*e*(3.-2.*e);float w=mix(1.,.02,e),x=b.x-b.z*.5+u*b.z*w-e*2.6+.06*sin(uv.y*6.+time*1.3)*(1.-uv.y);vS=1.-.3*e+.12*e*sin(u*44.);gl_Position=projectionMatrix*modelViewMatrix*vec4(x*side,b.y+(uv.y-.5)*b.w,0.,1.);}`;
const VF = 'precision highp float;varying vec2 vUv;varying float vS;uniform sampler2D map;void main(){vec4 c=texture2D(map,vUv);gl_FragColor=vec4(c.rgb*vS,c.a);}';
export const velvet = (tex, L) => { const g = new T.Group(), b = box(L.velvet.r), M = [1, -1].map((s, i) => { const m = pic(tex.velvet, 4200 + i, { geo: new T.PlaneGeometry(1, 1, 40, 40), vs: VV, fs: VF, u: { k: 0, side: s, b: new T.Vector4(b.x, b.y, b.w, b.h) } }); g.add(m); return m; }); return { g, open: k => { for (const m of M) m.u.k.value = k; g.visible = k < .999; } }; };
// two silks on each side: the yellow is drawn first, the pink behind it follows
const drapes = (tex, L) => {
  const g = new T.Group(), M = [['under', 4000, .12], ['velvet', 4004, 0]].flatMap(([n, o, late]) => [1, -1].map((s, i) => { const b = box(L[n].r), m = pic(tex[n], o + i, { geo: new T.PlaneGeometry(1, 1, 40, 40), vs: VV, fs: VF, u: { k: 0, side: s, b: new T.Vector4(b.x, b.y, b.w, b.h) } }); m.late = late; g.add(m); return m; })), w = border(g, tex, L), s = lock(g, tex.seal, L.seal.r, 4100);
  return { g, lone: on => { s.lone = on; }, open: k => { const e = soft(0, .34, k); if (s.lone) s.off(); else s.to(0, 1.1 * Math.sin(Math.min(1, e * 2.6) * Math.PI) * (e < .385 ? .35 : 0) - 26 * Math.max(0, e - .2) ** 2, .3 * e, 1); for (const m of M) m.u.k.value = s.lone ? clamp(k * 1.12 - m.late) : soft(.1 + m.late, .88 + m.late, k); w(k); g.visible = k < .999; } };
};
// dye runs through pale silk from a brooch, then the silk parts and the brooch leaves with its left half
const DV = VV.replace('uniform float k', 'varying vec2 vT;uniform float k').replace('vUv=uv;', 'vUv=uv;vT=vec2(side>0.?uv.x*.505:1.-uv.x*.505,uv.y);').replace('+.06*sin(uv.y*6.+time*1.3)', '+e*.12*sin(uv.y*6.+time*1.3)'); // each half runs a little past the middle, so no line shows before they part
const DF = `precision highp float;varying vec2 vT;varying float vS;uniform sampler2D map,run;uniform vec2 size;uniform float s;
void main(){vec3 c=texture2D(map,vT).rgb;float n=texture2D(run,vT).r,r=length((vT-.5)*size),f=(r+6.2*(n-.5))/12.-s;
 vec3 t=mix(vec3(.60,.18,.28),vec3(.70,.24,.36),smoothstep(-.3,.02,f));t=mix(t,vec3(.83,.43,.49),smoothstep(0.,.075,f));t=mix(t,vec3(.94,.74,.72),smoothstep(.06,.1,f));t=mix(t,vec3(1.),smoothstep(.09,.2,f));gl_FragColor=vec4(c*t*vS,1.);}`;
const dye = (tex, L) => {
  const g = new T.Group(), b = box(L.door.r), h = b.w / 2, M = [1, -1].map((s, i) => { const m = pic(tex.door, 4000 + i, { geo: new T.PlaneGeometry(1, 1, 40, 40), vs: DV, fs: DF, u: { k: 0, side: s, s: 0, run: tex.dye, size: new T.Vector2(b.w, b.h), b: new T.Vector4(-h * .495, b.y, h * 1.01, b.h) } }); g.add(m); return m; }), w = border(g, tex, L), l = lock(g, tex.seal, L.seal.r, 4100);
  return { g, open: k => {
    const run = soft(0, .56, k), o = soft(.46, 1, k); for (const m of M) { m.u.s.value = .2 + 1.45 * run * run + .012 * Math.sin(U.time.value * .9); m.u.k.value = o; }
    let e = clamp(o * 1.22 - .11); e = e * e * (3 - 2 * e); l.to(-h + h * (1 - .98 * e) - e * 2.6, .25 * Math.sin(Math.min(1, e * 1.5) * Math.PI), .7 * e, 1 + .05 * Math.sin(soft(0, .22, k) * Math.PI)); w(k); g.visible = k < .999;
  } };
};
// velvet that stands inside a scene, behind its subject, and is drawn aside
export const inner = (tex, L, d, hz) => { const v = velvet(tex, L); v.g.scale.setScalar(d / D); v.g.position.z = hz - d; v.g.children.forEach(m => m.renderOrder = 500 + (hz - d) * 4); return v; };
export const covers = { cloth, lotus, leaves, tiles, drapes, dye };

// ---------- moving from one scene to the next: both are drawn, then joined by this
const JOIN = `precision highp float;varying vec2 vUv;uniform sampler2D A,B,C;uniform float q,asp,time;uniform int m;uniform vec2 dir,ring;uniform vec3 bg,mala;
float hash(float n){return fract(sin(n*91.7)*4375.5);}
vec3 a(vec2 u){return texture2D(A,u).rgb;}vec3 b(vec2 u){return texture2D(B,u).rgb;}
void main(){vec2 v=vUv,p=(v-.5)*vec2(asp,1.);vec3 c;
 if(m==0){ // a length of cloth is drawn across, and the next scene is behind it
  float s=dot(v-.5,dir)+.5,r=dot(v-.5,vec2(-dir.y,dir.x)),e=mix(-.9,1.24,q),w1=.026*sin(r*8.+q*7.)+.012*sin(r*19.-q*9.),w2=.03*sin(r*6.-q*8.)+.012*sin(r*17.+q*7.),lo=e+w1,hi=e+.64+w2;
  if(s>hi)c=a(v)*(1.-.45*exp(-(s-hi)*26.));else if(s<lo)c=b(v)*(1.-.45*exp(-(lo-s)*26.));
  else{float t=(s-lo)/(hi-lo),f=sin((s-e)*30.+2.6*sin(r*4.+q*5.));vec2 u=vec2(.14+.72*v.x,.2+.6*v.y)-dir*e*vec2(.72,.6)+dir*f*.008;c=texture2D(C,u).rgb*(.8+.22*f);float g=min(s-lo,hi-s);c=mix(vec3(.96,.72,.28)*(.8+.3*f),c,smoothstep(.011,.014,g));c=mix(c*.55,c,smoothstep(.014,.03,g)*.6+.4);}
 }else if(m==1){ // a ring spreads on water
  vec2 d=p-vec2(0.,-.1);float l=length(d),R=q*1.3-.12,w=l-R,k=exp(-w*w*70.)*sin(w*58.)+.45*exp(-pow(w+.16,2.)*120.)*sin(w*70.),on=smoothstep(0.,.1,q)*smoothstep(1.,.86,q);vec2 o=d/max(l,.02)*k*.015*on/vec2(asp,1.);c=mix(b(v+o),a(v+o),smoothstep(-.035,.035,w));c+=vec3(1.,.9,.75)*max(k,0.)*.26*on;
 }else if(m==2){ // a wall of small mirrors turns over
  float n=7.,h=floor(n/asp+.5);vec2 g=vec2(n,h),i=floor(v*g),f=fract(v*g)-.5,ce=(i+.5)/g;float dl=clamp(length((ce-.5)*vec2(asp,1.))/.62,0.,1.)*.8+.2*hash(i.x+i.y*7.),k=clamp(q*2.3-dl*1.3,0.,1.);k=k*k*(3.-2.*k);float co=cos(k*3.14159),ax=mod(i.x+i.y,2.),z=ax<.5?f.x:f.y,zz=z/max(abs(co),.001);
  int ji=int(mod(i.x*3.+i.y*2.,5.));vec3 jw=ji==0?vec3(.89,.74,.52):ji==1?vec3(.69,.48,.22):ji==2?vec3(.97,.9,.76):ji==3?vec3(.81,.62,.31):vec3(.45,.3,.13);
  if(abs(zz)>.5)c=mix(bg*.6,(k<.5?a(v):b(v))*.45,.75);else{vec2 u=ce+(ax<.5?vec2(zz,f.y):vec2(f.x,zz))/g;c=k<.5?a(u):b(u);float mv=4.*k*(1.-k);c=mix(c,jw*(.7+.5*abs(co)),.82*smoothstep(0.,.75,mv))+vec3(.9,.95,1.)*.5*exp(-pow((zz*2.+co*2.2),2.)*3.)*mv;float ed=max(abs(f.x),abs(f.y));c=mix(c,vec3(.95,.75,.35),smoothstep(.465,.475,ed)*min(1.,mv*2.));}
 }else if(m==3){ // the sound bars rise and leave the next scene standing
  float n=13.,i=floor(v.x*n),x=fract(v.x*n)-.5,dl=.5+.5*sin(i*2.4+.6),t=(q*1.6-dl*.36)*1.28-.04+.03*sin(time*9.+i*1.9)*(1.-q)*step(.02,q),gw=.41,cw=asp/n,yy=(t-v.y)/cw;float cap=length(vec2(x,min(0.,yy-gw))/vec2(1.,1.));bool inb=abs(x)<gw&&yy>0.&&cap<gw+.001;int ci=int(mod(i,5.));vec3 cc=ci==0?vec3(.89,.74,.52):ci==1?vec3(.81,.62,.31):ci==2?vec3(1.,.95,.84):ci==3?vec3(.69,.48,.22):vec3(.95,.84,.62);
  float tail=.2+.1*dl;c=inb&&t-v.y<tail?cc*(.82+.3*smoothstep(gw,0.,abs(x+.12))):t-v.y>tail-gw*cw?b(v):a(v);
 }else if(m==5){ // a wedding garland is lowered over the title; the next scene is already there inside it, and you pass through
  float dn=1.-pow(1.-min(1.,q/.52),2.3),g=pow(clamp((q-.2)/.8,0.,1.),1.5),h=.62*pow(4.6,g),sw=.3*sin(q*10.)*exp(-q*4.5),tu=cos(1.15*(1.-dn));vec2 d=p-vec2(0.,mix(.54+h*.56,0.,dn));
  d=mat2(cos(sw),sin(sw),-sin(sw),cos(sw))*d;d.x/=tu;vec2 t=d/vec2(mala.x*h,h)+mala.yz;bool in_=length((t-mala.yz)/ring)<1.;vec2 so=t+vec2(-.022,.03);
  vec4 f=texture2D(C,t)*step(abs(t.x-.5),.499)*step(abs(t.y-.5),.499);float s=texture2D(C,so).a*step(abs(so.x-.5),.499)*step(abs(so.y-.5),.499);c=(in_?b(v):a(v))*(1.-.42*s);c=c*(1.-f.a)+f.rgb*(.78+.22*tu);
 }else if(m==6){ // flowers open one after another until they cover the screen, and close again on the next scene
  float u=asp/3.3;vec2 g=p/u;float H=.5/u;c=q<.5?a(v):b(v);float r0=floor(g.y/.8+.5);
  for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){float y=r0+float(j),o=mod(y,2.)*.5,x=floor(g.x-o+.5)+float(i);vec2 ce=vec2(x+o,y*.8);float h=hash(x*3.7+y*17.3+5.),dl=clamp(.5+.5*ce.y*dir.y/H,0.,1.)*.75+.25*h,s=smoothstep(0.,1.,(q-dl*.17)/.33)*(1.-smoothstep(0.,1.,(q-.5-dl*.17)/.33));if(s<.01)continue;
   float t=h*6.28+(1.-s)*1.6;vec2 d=mat2(cos(t),sin(t),-sin(t),cos(t))*(g-ce)/(s*1.75);if(max(abs(d.x),abs(d.y))>.49)continue;float n=floor(h*2.99)+5.;vec4 f=textureLod(C,(vec2(mod(n,4.),2.-floor(n/4.))+d*.98+.5)/vec2(4.,3.),0.);c=c*(1.-f.a)+f.rgb*(.84+.16*hash(h*9.));}
 }else if(m==7){ // one of the rings on the cushion comes up to meet you, and you go through it
  float H=max(1920.,1080./asp),g=smoothstep(0.,1.,q),R=96.*pow(19.,pow(g,1.15)),an=.5*(1.-smoothstep(0.,.45,q))-.1*sin(q*6.28)*(1.-q),tu=cos(an);vec2 d=p-vec2(-62.,-372.)/H*(1.-smoothstep(0.,.6,q));
  vec2 e=vec2(d.x/tu,d.y)*H/R;bool in_=length(e)<1.;vec2 t=e*ring+mala.yz,so=t+vec2(-.012,.02);float on=smoothstep(0.,.1,q);vec4 f=texture2D(C,t)*step(abs(t.x-.5),.499)*step(abs(t.y-.5),.499)*on;float s=texture2D(C,so).a*step(abs(so.x-.5),.499)*step(abs(so.y-.5),.499)*on;
  vec3 A0=a(v),B0=b((p-d*(1.-g)*.35)/vec2(asp,1.)+.5);c=in_?mix(A0,B0,smoothstep(.02,.16,q)):A0*(1.-.12*g);c*=1.-.3*s;c=c*(1.-f.a)+f.rgb;
 }else if(m==8){ // champagne fills the glass you are looking through, then drains away upward
  float wv=.012*sin(v.x*9.+q*14.)+.007*sin(v.x*21.-q*19.),hi=mix(-.12,1.16,smoothstep(0.,.52,q))+wv,lo=mix(-.16,1.14,smoothstep(.48,1.,q))+.012*sin(v.x*8.-q*15.)+.006*sin(v.x*19.+q*11.);
  if(v.y>hi)c=a(v);else if(v.y<lo)c=b(v);else{vec2 w=vec2(.008*sin(v.y*30.+q*20.),.004*sin(v.x*26.+q*12.));vec3 bk=q<.5?a(v+w):b(v+w);float th=min(1.,min(hi-v.y,v.y-lo)*7.+.25);c=mix(bk,mix(vec3(.91,.62,.30),vec3(.99,.83,.54),v.y*.75+.2),mix(.5,1.,th));
   for(int j=0;j<3;j++){float N=8.+float(j)*5.;vec2 g=p*N;g.y-=q*(7.+float(j)*3.);vec2 i=floor(g);float h=hash(i.x*3.1+i.y*17.7+float(j)*5.);if(h>.5)continue;vec2 o=fract(g)-.5-vec2(hash(h*31.)-.5,hash(h*57.)-.5)*.5;float l=length(o),r=.07+.15*h;c=mix(c,vec3(1.,.93,.76),.6*smoothstep(.035,0.,abs(l-r))+.2*smoothstep(r,r*.3,l));c+=.5*smoothstep(.04,0.,length(o-vec2(-.35,.35)*r));}
   float ed=min(hi-v.y,v.y-lo);c=mix(vec3(1.,.95,.84),c,smoothstep(.004,.012,ed));}
 }else if(m==9){ // seen through a cut diamond: every facet turns to the next scene in its own moment
  float l=length(p)/max(.5,.5*sqrt(1.+asp*asp)),an=atan(p.y,p.x)+.35*smoothstep(0.,1.,q),n=8.,x=an/6.28319*n,i0=floor(x),fx=abs(fract(x)-.5)*2.,id;float r1=.2+.07*fx,r2=.46+.16*(1.-fx),r3=.8-.2*(1.-fx);
  float e1=l-r1,e2=l-r2,e3=l-r3;id=e1<0.?0.:e2<0.?1.+i0:e3<0.?20.+floor(x*2.):50.+i0;float dl=e1<0.?0.:e2<0.?.22:e3<0.?.5:.78,h=hash(id*1.37+2.),k=clamp(q*2.5-dl*1.1-.28*h,0.,1.);k=k*k*(3.-2.*k);float mv=sin(3.14159*q),tn=4.*k*(1.-k);
  vec2 o=vec2(cos(h*40.),sin(h*71.))*.1*mv*mv;vec2 u=v+o;c=k<.5?a(u):b(u);c*=1.+(h*.26-.07)*mv;c=mix(c,vec3(1.,.985,.97),.72*tn*tn);float ew=min(min(abs(e1),abs(e2)),abs(e3)),sp=(.5-abs(fract(x)-.5))*l*.75;ew=min(ew,l<r1?1.:sp);c=mix(c,vec3(1.),.55*mv*smoothstep(.006,.001,ew));
 }else{ // the record grows until you are inside it
  float l=length(p),R=q*q*1.1+q*.12,in_=R-.15*min(1.,q*5.),an=atan(p.y,p.x);if(l>R)c=a(v)*(1.-.4*exp(-(l-R)*30.)*step(.001,q));else if(l>in_){float gr=.5+.5*sin(l*520.),hl=pow(abs(cos(an*1.-time*.8-q*6.)),26.);c=vec3(.05,.038,.026)+.035*gr+vec3(.86,.68,.4)*hl*(.25+.25*gr);c=mix(c,vec3(.9,.66,.27),smoothstep(R-.006,R-.003,l)+smoothstep(in_+.006,in_+.003,l));}
  else{float t=3.4*pow(1.-q,2.6),z=mix(.72,1.,smoothstep(0.,.9,q));vec2 u=mat2(cos(t),-sin(t),sin(t),cos(t))*p/z;c=b(u/vec2(asp,1.)+.5);}
 }gl_FragColor=vec4(c,1.);}`;
export const joiner = (tex, bg, g = [.6733, .4977, .545, .379, .4]) => {
  const rt = () => new T.WebGLRenderTarget(4, 4, { depthBuffer: false, wrapS: T.MirroredRepeatWrapping, wrapT: T.MirroredRepeatWrapping }), A = rt(), B = rt(), s = new T.Scene(), c = new T.OrthographicCamera(-.5, .5, .5, -.5, 0, 1);
  const u = val({ A: A.texture, B: B.texture, C: tex.hoop || tex.b_mala0 || tex.door || tex.petals, q: 0, asp: .5, m: 0, dir: new T.Vector2(0, 1), mala: new T.Vector3(g[0], g[1], g[2]), ring: new T.Vector2(g[3], g[4]), bg: new T.Vector3(...[1, 3, 5].map(i => parseInt(bg.slice(i, i + 2), 16) / 255)) }); u.time = U.time;
  const m = new T.Mesh(G, new T.ShaderMaterial({ uniforms: u, vertexShader: 'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy*2.,0.,1.);}', fragmentShader: JOIN, depthTest: false, depthWrite: false })); m.frustumCulled = false; s.add(m);
  return { A, B, u, scene: s, cam: c, size: (w, h) => { A.setSize(w, h); B.setSize(w, h); u.asp.value = w / h; } };
};
export const JOINS = { cloth: 0, ripple: 1, mirrors: 2, bars: 3, record: 4, varmala: 5, bloom: 6, hoop: 7, pour: 8, facets: 9 };
export { clamp, D };
