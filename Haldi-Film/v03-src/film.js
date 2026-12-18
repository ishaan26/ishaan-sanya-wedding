// Ishaan's Haldi: every frame is a pure function of time t (seconds).
import * as T from 'three';
T.ColorManagement.enabled=false;
const D=26.375,OFF=9.5,DUR=24.5; // OFF = length of the wedding opening; scene times below are counted after it
// // D: distance at which 1080 design px = 10.8 units
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k;
const ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*x*(x*(x*6-15)+10)};
const out=(a,b,x)=>{x=clamp((x-a)/(b-a));return 1-Math.pow(1-x,4)};
const spr=(t,f=1.1,z=.72)=>{if(t<=0)return 0;const w=2*Math.PI*f,d=w*Math.sqrt(1-z*z);return 1-Math.exp(-z*w*t)*(Math.cos(d*t)+z*w/d*Math.sin(d*t))};
let seed=7;const R=()=>{seed=(seed*48271)%2147483647;return seed/2147483647};
// one long glide: speed rises and falls on a cosine, steady in between. No kinks, no reversals.
const glide=(a,b,t,r=.42)=>{const x=clamp((t-a)/(b-a)),v=1/(1-r),I=x=>v*(x/2-r/(2*Math.PI)*Math.sin(Math.PI*x/r));
 return x<r?I(x):x>1-r?1-I(1-x):I(r)+v*(x-r)};
const C1=[0,0],C2=[0,-42],C3=[23,-42],YF=14.55,ZR=-46; // hero camera [y,z]; floor height; rangoli centre
const FLY=[1.6,4.5],RISE=[5.45,7.5],TIP=[9.85,12.15];
const IN=[2.3,5.0],DOWN=[8.35,10.35],YW=25,CW=[YW,1],CP=[YW,43]; // absolute times
const camZ=t=>42*(1-glide(...IN,t+OFF))+1.2-.12*t-42.2*glide(...FLY,t)+(ZR+42.8)*glide(...TIP,t);
const camY=t=>YW*(1-glide(...DOWN,t+OFF))+23*glide(...RISE,t)+(YF+26.6-23)*glide(...TIP,t)+.12*Math.max(0,t-11)**2/(1+Math.max(0,t-11));
const pitch=t=>-Math.PI/2*glide(...TIP,t);
const W=+new URLSearchParams(location.search).get('w')||540,H=W*16/9;
const ren=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});
ren.outputColorSpace=T.LinearSRGBColorSpace;ren.setPixelRatio(1);ren.setSize(W,H);ren.autoClear=false;document.body.append(ren.domElement);
const scene=new T.Scene(),cam=new T.PerspectiveCamera(40,9/16,.15,400);scene.background=new T.Color('#6A1212');
const VS=`varying vec2 vUv;uniform float swing,phase,curt,ct;uniform float side;
float q(float x){x=clamp(x,0.,1.);return x*x*x*(x*(x*6.-15.)+10.);}
varying float vSh;void main(){vUv=uv;vec3 p=position;vSh=1.;
 if(swing!=0.){float h=1.-uv.y;p.x+=swing*pow(h,1.4)*(1.+.25*sin(uv.x*23.+phase));}
 if(side!=0.){ // silk: gathers to its side, hem lags the rail
  float o=q((curt-(1.-uv.y)*.16)/.84);float u=side>0.?uv.x:1.-uv.x; // u: 0 at outer rail, 1 at centre
  float w=mix(1.,.13,o);float f=mix(5.,9.,o),a=mix(.05,.24,o);
  float x=u*w*1.015;p.x=(side>0.?x:1.-x)-.5; float th=u*f*6.283+uv.y*1.1+ct*.9;
  p.z+=sin(th)*.25*(.3+o);vSh=1.+a*cos(th)-.06*o; p.x+= side*.02*sin(ct*1.3+uv.y*3.)*(1.-uv.y)*(1.-o);}
 gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}`;
const FS=`precision highp float;varying vec2 vUv;varying float vSh;uniform sampler2D map;uniform vec4 tint;uniform vec2 blur;uniform float alpha,pin,pout,rad,solid,split;uniform vec2 uvA,uvB;
float ez(float x){x=clamp(x,0.,1.);return 1.-pow(1.-x,4.);}
float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
vec4 tx(vec2 u,float b){vec2 e=step(vec2(0),u)*step(u,vec2(1));vec4 c=texture2D(map,mix(uvA,uvB,u),b);return c*e.x*e.y;}
void main(){vec2 u=vUv;
 if(pin<1.)u.y+=1.04*(1.-ez(pin*(1.+split)-split*vUv.x));
 if(pout>0.)u.y-=1.04*pow(clamp(pout*(1.+split)-split*vUv.x,0.,1.),2.6);
 vec4 c;if(solid>.5){vec2 d=abs(vUv-.5)*2.;float s=1.-smoothstep(.72-.0,.72+max(.06,blur.x*6.),solid>1.5?length(d):max(d.x,d.y));c=vec4(vec3(s),s);}
 else if(blur.x<.0012)c=tx(u,-.35);
 else{float b=log2(max(1.,blur.x*blur.y*.42));c=tx(u,b);for(int i=0;i<12;i++){float a=float(i)*2.39996,r=sqrt((float(i)+.5)/12.);c+=tx(u+vec2(cos(a),sin(a))*r*blur.x,b);}c/=13.;}
 if(rad<2.){float d=length((vUv-.5)*2.)+.35*(ns(vUv*7.)-.5)+.12*(ns(vUv*31.)-.5);c*=1.-smoothstep(rad-.05,rad,d);}
 gl_FragColor=vec4(c.rgb*tint.rgb*vSh,c.a)*alpha;if(tint.a>0.)gl_FragColor.rgb=tint.rgb*gl_FragColor.a;}`;
const TX={},ld=new T.TextureLoader(),G1=new T.PlaneGeometry(1,1),GS=new T.PlaneGeometry(1,1,60,40),meta=await(await fetch('../tex/meta.json')).json();
const load=async n=>{const t=await ld.loadAsync(`../tex/${n}.png`);t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.anisotropy=16;t.colorSpace=T.NoColorSpace;t.premultiplyAlpha=true;TX[n]=t};
const PROPS=['toran','urli','thali','dhol','chowki','kalash','parasol','corner','canopy','couple'],PN=[...Array(12)].map((_,i)=>'p'+String(i+1).padStart(2,'0'));
await Promise.all([...Object.keys(meta),...PROPS,...PN].map(load));
const all=[];
function sprite(n,o={}){const t=n?TX[n]:TX.p01,m=new T.ShaderMaterial({vertexShader:VS,fragmentShader:FS,transparent:true,depthTest:false,depthWrite:false,side:T.DoubleSide,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,
 uniforms:{map:{value:t},tint:{value:new T.Vector4(1,1,1,0)},blur:{value:new T.Vector2(0,t.image.width)},alpha:{value:1},pin:{value:1},pout:{value:0},rad:{value:9},solid:{value:n?0:1},split:{value:.35},uvA:{value:new T.Vector2(0,0)},uvB:{value:new T.Vector2(1,1)},swing:{value:0},phase:{value:R()*6},curt:{value:0},ct:{value:0},side:{value:0}}});
 const s=new T.Mesh(o.bend?GS:G1,m);s.u=m.uniforms;s.frustumCulled=false;s.renderOrder=o.ro||0;s.dof=o.dof??1;scene.add(s);all.push(s);return s}
// place a design rectangle so it matches the storyboard from hero camera C at depth d
function put(n,[x,y,w,h],d,C,o){const s=sprite(n,o),k=d/D/100;s.base=new T.Vector3((x+w/2-540)*k,C[0]+(960-y-h/2)*k,C[1]-d);s.position.copy(s.base);s.sc=new T.Vector3(w*k,h*k,1);s.scale.copy(s.sc);return s}
const bk=(n,d,C,o)=>{const[x,y,w,h]=meta[n];return put(n,[x,y,Math.ceil(w),Math.ceil(h)],d,C,o)};
const prop=(n,x,y,w,d,C,o={})=>{const i=TX[n].image,p=Math.max(i.width,i.height)/1.1*.05,k=w/(i.width-2*p);return put(n,[x-p*k,y-p*k,i.width*k,i.height*k],d,C,o)};
const flip=(s,x,y=1)=>{s.sc.x*=x;s.sc.y*=y;s.scale.copy(s.sc);return s};
// turn about a point given as a fraction of the sprite (0,0 = centre)
const turn=(s,a,k,ax,ay,dx=0,dy=0)=>{const w=s.sc.x*ax,h=s.sc.y*ay,c=Math.cos(a),n=Math.sin(a);s.rotation.z=a;s.scale.set(s.sc.x*k,s.sc.y*k,1);s.position.set(s.base.x+w-(w*c-h*n)*k+dx,s.base.y+h-(w*n+h*c)*k+dy,s.base.z)};

// ---------- SET 1: the gates
const S1=[],S2=[],S3=[],A=(L,s)=>(L.push(s),s);
const top=(n,d,y0)=>{const m=meta[n],h=m[1]+m[3]-y0,s=A(S1,put(n,[m[0],y0,m[2],h],d,C1));s.u.uvB.value.set(1,h/m[3])};top('g1c',31,180);top('g1b',26.4,60);top('g1a',22,-520);
const cur=[1,-1].map(sd=>{const s=A(S1,put('curtain',sd>0?[240,540,300,1000]:[540,540,300,1000],32.6,C1,{bend:1}));s.u.side.value=sd;s.u.uvA.value.set(sd>0?0:.5,0);s.u.uvB.value.set(sd>0?.5:1,1);return s});
const t1a=A(S1,bk('t1a',31.8,C1)),t1b=A(S1,bk('t1b',31.8,C1));for(const s of[t1a,t1b]){s.sc.multiplyScalar(1.3);s.scale.copy(s.sc);s.base.y=(s.base.y-.35)*1.3+.1;s.position.copy(s.base)}
A(S1,bk('st1a',30,C1));const urli=A(S1,prop('urli',310,1065,460,29.2,C1));
A(S1,bk('st1b',21.4,C1));
const par=[A(S1,prop('parasol',-190,600,500,20.8,C1,{bend:1})),A(S1,flip(prop('parasol',770,600,500,20.8,C1,{bend:1}),-1))];
const tor1=A(S1,prop('toran',-60,-120,1200,20,C1,{bend:1}));
const kal1=A(S1,prop('kalash',-60,1340,480,18.6,C1)),dho1=A(S1,prop('dhol',600,1390,520,18,C1));
// ---------- SET 2: the seat
{const m=meta.bg2,s=A(S2,put('bg2',[m[0],-100,m[2],2660],42,C2,{dof:.5,ro:-9}));s.u.uvB.value.set(1,1-540/3200)}const spl=A(S2,bk('splash',33,C2,{ro:-8.5}));
const hall=(z0,z1,ro)=>{const s=A(S2,sprite('hall',{ro,dof:0}));s.rotation.x=-Math.PI/2;s.scale.set(26,z0-z1,1);s.position.set(0,-8.2,(z0+z1)/2);const k=52;s.u.uvA.value.set(0,(z1+84)/k);s.u.uvB.value.set(1,(z0+84)/k)};
hall(-65.4,-84,-8);hall(-32.7,-65.4,-5);spl.sc.multiplyScalar(1.15);
const cho=A(S2,prop('chowki',270,1190,540,28.6,C2,{ro:-7})),can=A(S2,prop('canopy',-150,800,1380,27.6,C2,{bend:1,ro:-7}));
const t2a=A(S2,bk('t2a',27,C2,{ro:-6.5})),t2b=A(S2,bk('t2b',27,C2,{ro:-6.5}));
A(S2,bk('g2',23.4,C2,{ro:-6}));
const c2=[A(S2,flip(prop('corner',-70,-70,430,21.5,C2,{ro:-4}),1,-1)),A(S2,flip(prop('corner',720,-70,430,21.5,C2,{ro:-4}),-1,-1))];
const dho2=A(S2,prop('dhol',-150,1480,500,19,C2,{ro:-4})),url2=A(S2,prop('urli',650,1500,520,18.4,C2,{ro:-4}));
// ---------- SET 3: the emerald storey above
const crop=(n,d,y1,o)=>{const m=meta[n],s=A(S3,put(n,[m[0],m[1],m[2],y1-m[1]],d,C3,o));s.u.uvA.value.set(0,1-(y1-m[1])/m[3]);return s};
crop('bg3',38,1672,{dof:.5,ro:-6.4});crop('g3b',27,2000,{ro:-6.3});
{const s=A(S3,sprite('bg3',{ro:-6.35,dof:0}));s.rotation.x=-Math.PI/2;s.scale.set(20,16,1);s.position.set(0,16.95,C3[1]-30.5);s.u.uvA.value.set(.1,.02);s.u.uvB.value.set(.9,.2)}
const t3={};for(const k of['t3a','t3b','t3c','t3d','t3h','t3e','t3f','t3g'])t3[k]=A(S3,bk(k,28,C3,{ro:-6.2}));
const L=(x,y)=>A(S3,put('lh',[x,y,700,44],28.1,C3,{ro:-6.25})),V=x=>A(S3,put('lv',[x-10,706,20,184],28.1,C3,{ro:-6.25}));
const lh=[L(190,670),L(190,895)],lv=[V(427.8),V(652.2)];
A(S3,bk('g3a',23,C3));
const corn=A(S3,put('cornice',[-660,0,2400,300],22.8,C3));corn.base.y=9.6;corn.position.y=9.6;
const floor=A(S3,sprite('floor',{ro:5,dof:0}));floor.rotation.x=-Math.PI/2;floor.scale.set(30,30,1);floor.position.set(0,YF,ZR);
A(S3,bk('st3',22.9,C3,{ro:10}));
const tor3=A(S3,prop('toran',-60,-185,1200,21,C3,{bend:1,ro:10}));
const tha=A(S3,prop('thali',325,1275,430,22.4,C3,{ro:9})),kal3=A(S3,prop('kalash',-95,1330,500,19.6,C3,{ro:10})),dho3=A(S3,prop('dhol',610,1385,540,19.2,C3,{ro:10}));
const props3=S3.filter(s=>s.renderOrder>8&&s.renderOrder<11);
// ---------- WEDDING: palace front (P) and the couple's hall (W), one storey above the first gates
const SP=[],SW=[];
A(SP,bk('gp',26,CP,{ro:-11}));const doors=[1,-1].map(sd=>{const m=new T.Group();scene.add(m);const s=sprite('door',{ro:-11.5,dof:.6});scene.remove(s);m.add(s);const k=26.6/D/100;s.scale.set(315*k,900*k,1);s.position.x=sd*157.5*k;m.position.set(-sd*315*k,CP[0]+(960-1290)*k,CP[1]-26.6);s.u.uvA.value.set(sd>0?0:.5,0);s.u.uvB.value.set(sd>0?.5:1,1);A(SP,s);m.sd=sd;return m});
A(SP,bk('gpo',22.6,CP,{ro:-9.8}));const pcor=[A(SP,flip(prop('corner',-70,-70,400,21.5,CP,{ro:-9.6}),1,-1)),A(SP,flip(prop('corner',750,-70,400,21.5,CP,{ro:-9.6}),-1,-1))];
const pt=['p1','p2','p3'].map(k=>A(SP,bk(k,25.9,CP,{ro:-10.5})));
A(SP,bk('stp',24,CP,{ro:-10}));
const ppar=[A(SP,prop('parasol',-165,820,430,21.8,CP,{bend:1,ro:-9.5})),A(SP,flip(prop('parasol',815,820,430,21.8,CP,{bend:1,ro:-9.5}),-1))];
const ptor=A(SP,prop('toran',-60,-470,1200,22,CP,{bend:1,ro:-9.5}));
const pk=[A(SP,prop('kalash',-60,1370,430,20,CP,{ro:-9})),A(SP,flip(prop('kalash',710,1370,430,20,CP,{ro:-9}),-1))];
A(SW,bk('bgw',40,CW,{dof:.5,ro:-19}));
const hall2=(z0,z1,ro)=>{const s=A(SW,sprite('hall2',{ro,dof:0}));s.rotation.x=-Math.PI/2;s.scale.set(26,z0-z1,1);s.position.set(0,YW-8.55,(z0+z1)/2);s.u.uvA.value.set(0,(z1+39)/56);s.u.uvB.value.set(1,(z0+39)/56);halls.push(s)};
const halls=[];hall2(-22,-39,-18);hall2(16.3,-22,-15.5);
const cpl=A(SW,prop('couple',180,812,720,25.6,CW,{ro:-17,dof:.3}));
const wt=['w1','w2','w3','w4','w5','w6'].map(k=>A(SW,bk(k,26,CW,{ro:-16.5})));const wl=A(SW,put('lh',[190,575,700,44],26,CW,{ro:-16.5}));
A(SW,bk('gw',23,CW,{ro:-16}));
const wtor=A(SW,prop('toran',-60,-425,1200,21,CW,{bend:1,ro:-14.5}));
const wk=[A(SW,prop('urli',-190,1480,480,19,CW,{ro:-14})),A(SW,prop('urli',790,1480,480,19,CW,{ro:-14}))];
const corn2=A(SW,put('cornice',[-660,0,2400,300],21.8,CW,{ro:1}));corn2.base.y=11.6;corn2.position.y=11.6;
// flower beds along each set's front edge
function bed(Lst,C,d,y,n,ro){for(let i=0;i<n;i++){const s=95+R()*75,fl=R()<.5,nm=fl?(R()<.5?'p05':'p06'):PN[[0,1,2,3,9,10,6,7][R()*8|0]],dd=d+R()*1.6;const m=A(Lst,put(nm,[i/n*1240-90+R()*50,y+R()*75-s/2,s*(fl?1.1:.85),s*(fl?1.1:.85)],dd,C,{ro}));m.rotation.z=R()*6.3;m.bed=1}}
bed(SP,CP,16.6,1890,26,-8.5);bed(SW,CW,16.4,1885,26,-13.5);bed(S1,C1,16.4,1885,26,0);bed(S2,C2,16.4,1890,26,-3.5);bed(S3,C3,16.6,1890,26,10);

// ---------- petal shower: each petal lives in a hero camera's view, streaming around the words
const PET=[0,1,2,3,0,2,9,10,11,1,6,7],CF=['#E8890C','#F4B81E','#E4577F','#6F8F4E','#C98A1B','#FFF6DC','#D4431C'].map(c=>new T.Color(c));
const air=[];
function shower(Lst,C,nP,nC,zones,d0,d1,ro=0){for(let i=0;i<nP+nC;i++){const co=i>=nP,s=sprite(co?null:PN[PET[R()*12|0]],{ro});const near=!co&&i<nP*.07;
 s.air={C,d:near?7+R()*4:mix(d0,d1,R()),x:(R()*2-1)*1.25,y:R()*2.7,v:(co?1.5:1.9)*(.75+R()*.6),a:R()*6.3,b:.5+R()*.9,r:[R()*6,R()*6,R()*6],w:[(R()-.5)*4.4,(R()-.5)*4.4,(R()-.5)*2.4],s:co?.07+R()*.1:near?.42+R()*.16:.36+R()*.4,zones,co};
 if(co){const c=CF[R()*CF.length|0];s.u.tint.value.set(c.r,c.g,c.b,1)}Lst.push(s);air.push(s)}}
const bump=(y,[a,b,w])=>w*(clamp((y-a+.34)/.34)*clamp((b+.34-y)/.34))**.8;
// zones: [bottom, top, half width] in screen units, -1..1
shower(SP,CP,120,110,[[.18,.78,.86]],12,23,-8);shower(SW,CW,120,110,[[.16,.7,.86],[-.5,.2,.5]],12,21,-13);shower(S1,C1,120,110,[[-.02,.2,.5]],13,28);
shower(S2,C2,130,120,[[.28,.76,.84],[-.45,-.2,.4]],12,25,-3);
shower(S3,C3,130,120,[[-.27,.5,.74]],11.5,21,20);
// ---------- haldi powder: bursts behind the seat
const pow=[];for(let i=0;i<170;i++){const s=A(S2,sprite(null,{ro:-7}));const a=R()*6.283,sp=3+R()*9;s.u.solid.value=2;s.pw={a,sp,s:.05+R()*R()*.2,g:.5+R()};const c=new T.Color(['#F6B71C','#FFD35A','#E99A0C'][i%3]);s.u.tint.value.set(c.r,c.g,c.b,1);pow.push(s)}
// ---------- rangoli
const rang=[],ring=(n,r,s,names,face,k)=>{for(let i=0;i<n;i++){const a=i/n*6.2832,nm='p'+names[i%names.length],sh=sprite(nm,{ro:30+k*2,dof:.25}),m=sprite(nm,{ro:31+k*2+(i%2)*.5,dof:.6});
 sh.u.tint.value.set(.2,.03,.01,1);m.rg={r:r/100,a,s:s/100,rot:face==null?i*53/57.3:-a-face/57.2958,t:11.05+k*.12+R()*.3,f:1.05+R()*.45,h:26+R()*9,o:R()*6.3,w:[(R()-.5)*9,(R()-.5)*9,(R()-.5)*7],d:1.5+R()*3,k};m.sh=sh;S3.push(m,sh);rang.push(m)}};
ring(48,436,60,['08','07','09'],null,0);ring(44,497,98,['01','03'],90,1);ring(38,572,104,['06','05'],null,2);ring(40,655,124,['10','12','11'],90,3);
ring(60,722,66,['07','08','09'],null,4);ring(56,800,112,['03','01'],90,5);ring(58,880,104,['05'],null,6);ring(52,965,128,['10','11','12'],90,7);ring(64,1075,118,['05','06'],null,8);
const last=[];for(let i=0;i<34;i++){const nm=PN[PET[R()*12|0]],sh=sprite(nm,{ro:60,dof:.25}),m=sprite(nm,{ro:62,dof:1});sh.u.tint.value.set(.2,.03,.01,1);let a=R()*6.28,r=5+R()*5.6;m.rg={r,a,s:.5+R()*.35,rot:R()*6.3,t:11.9+i*.1,f:1.7+R()*.5,h:24,o:R()*6.3,w:[(R()-.5)*8,(R()-.5)*8,(R()-.5)*6],d:1.6+R()*1.5,k:9};m.sh=sh;S3.push(m,sh);last.push(m)}
const t5={};for(const k of['t5a','t5b','l5','t5c','t5d']){const s=A(S3,bk(k,D,[0,0],{ro:25,dof:0}));s.rotation.x=-Math.PI/2;s.position.set(s.base.x,YF+.01,ZR-s.base.y);t5[k]=s}

const txt=(s,t,a,d,x0=99,xd=.4)=>{s.u.pin.value=clamp((t-a)/d);s.u.pout.value=clamp((t-x0)/xd);s.visible=t>a&&t<x0+xd};
const sway=(t,h,amp,f=.4)=>t<h?0:amp*ss(h,h+.8,t)*Math.exp(-(t-h)*.7)*Math.sin((t-h)*f*6.283);
function pose(abs){const t=abs-OFF;
 const cy=camY(t),cz=camZ(t);cam.position.set(0,cy,cz);cam.rotation.set(pitch(t),0,0);
 const vp=abs<5.1,vw=abs>2.2&&abs<10.5,v1=t<4.5&&abs>8.2,v2=t>1.9&&t<7.6,v3=t>5.3,fl=t>9.7;
 for(const s of SP)s.visible=vp;for(const s of SW)s.visible=vw;for(const s of S1)s.visible=v1;for(const s of S2)s.visible=v2;for(const s of S3)s.visible=v3;
 const br=Math.sin(t*1.5)*.05;
 if(vp){const g=abs;
  ptor.position.y=ptor.base.y+(1-spr(g+1.1,.62,.94))*2.2;ptor.u.swing.value=.005*Math.sin(g*1.5);
  ppar.forEach((p,i)=>{const o=spr(g+1-i*.08,.75,.94);turn(p,(i?-1:1)*(1-o)*.14,1,0,-.45);p.scale.x=p.sc.x*mix(.5,1,o);p.u.swing.value=.008*Math.sin(g*1.6+i)});
  for(const s of pt)txt(s,g,-9,1);
  const o=glide(2.45,4.25,g);for(const m of doors){m.rotation.y=m.sd*1.62*o;m.children[0].u.tint.value.set(1-.35*o,1-.35*o,1-.35*o,0)}
 }
 if(vw){const g=abs;corn2.visible=g>8.2;for(const s of halls)s.visible=cy>YW-8.5;wtor.u.swing.value=.006*Math.sin(g*1.4);
  txt(wt[0],g,4.1,.9);txt(wt[1],g,4.2,1.15);txt(wt[2],g,4.45,.9);const k=out(4.6,5.6,g);wl.scale.x=wl.sc.x*k;wl.visible=k>.001;
  txt(wt[3],g,4.75,1.15);txt(wt[4],g,5.05,.95);txt(wt[5],g,5.2,.95);
 }
 if(v1){
  const dr=spr(t+.12,.62,.94);tor1.position.y=tor1.base.y+(1-dr)*2.8;tor1.u.swing.value=sway(t,-.1,.022)+.006*Math.sin(t*1.7);
  par.forEach((p,i)=>{const o=spr(t+.28-i*.1,.75,.94),sg=i?-1:1;turn(p,sg*(1-o)*.16+.008*Math.sin(t*1.3+i*2),1,0,-.45);p.scale.x=p.sc.x*mix(.5,1,o);p.u.swing.value=.012*Math.sin(t*1.8+i)});
  const pu=spr(t-.05,.8,.94);turn(kal1,0,mix(.9,1,pu),0,-.45);turn(dho1,.03*(1-pu),mix(.9,1,pu),.1,-.4);
  urli.position.y=urli.base.y-.0;urli.rotation.z=.004*Math.sin(t*1.2);
  txt(t1a,t,.1,.8,1.85,.5);txt(t1b,t,.2,.95,1.9,.55);
  const o=clamp((t-2.2)/1.35);for(const c of cur){c.u.curt.value=o;c.u.ct.value=t}
 }
 if(v2){
  spl.u.rad.value=1.5*out(3.3,4.9,t);
  const c=spr(t-3.15,.95,.94);turn(cho,0,mix(.8,1,c),0,-.45,0,(1-c)*1.2);
  can.u.swing.value=.02*Math.sin(t*1.25)+sway(t,3.4,.012);
  txt(t2a,t,3.45,1.0);txt(t2b,t,3.6,1.2);
  c2.forEach((s,i)=>{s.rotation.z=(i?-1:1)*(.03*Math.sin(t*1.1)+.2*(1-spr(t-2.9,.7,.94)))});
  const q=spr(t-3.1,.8,.94);turn(dho2,-.12*(1-q),1,0,-.4,-(1-q)*2.5);turn(url2,0,1,0,-.4,(1-q)*2.5);
  for(const s of pow){const p=s.pw,q=t-3.25;s.visible=q>0&&q<3.2;if(!s.visible)continue;const r=p.sp*(1-Math.exp(-q*2.3))/1.35;s.position.set(Math.cos(p.a)*r*.72,-3.6+Math.sin(p.a)*r-p.g*q*q*.35,C2[1]-30+Math.cos(p.a*3)*4);s.scale.setScalar(p.s*(1+q*.5));s.rotation.z=p.a;s.u.alpha.value=clamp(q*8)*(1-ss(1,3.2,q))*.9}
 }
 if(v3){
  tor3.u.swing.value=sway(t,6.9,.02)+.007*Math.sin(t*1.5);
  txt(t3.t3a,t,6.45,1.0);lh.forEach((s,i)=>{const k=out(6.65+i*.12,7.6+i*.12,t);s.scale.x=s.sc.x*k;s.visible=k>.001});lv.forEach((s,i)=>{const k=out(6.85+i*.08,7.6+i*.08,t);s.scale.y=s.sc.y*k;s.visible=k>.001});
  txt(t3.t3b,t,6.85,.9);txt(t3.t3c,t,6.95,.9);txt(t3.t3d,t,7.05,.9);txt(t3.t3h,t,7.25,.95);txt(t3.t3e,t,7.5,.8);txt(t3.t3f,t,7.55,1.1);txt(t3.t3g,t,7.8,.95);
  const h=spr(t-6.6,.8,.94);turn(tha,(1-h)*.5+.012*Math.sin(t*1.4),mix(.75,1,h),0,0,0,-(1-h)*1.5);
  const q=spr(t-6.2,.8,.94);turn(kal3,0,1,0,-.4,-(1-q)*3);turn(dho3,.015*Math.sin(t*1.1),1,0,-.4,(1-q)*3);
  floor.visible=t>7.4;const up=t<12.1;for(const s of S3)if(s!==floor&&!s.rg&&s.renderOrder<25&&!s.air)s.visible=s.visible&&up;
  for(const m of[...rang,...last]){const g=m.rg,q=clamp((t-g.t+g.f)/g.f),on=fl&&q>0;m.visible=on;m.sh.visible=on&&q>.45;if(!on)continue;
   const l=1-q,fall=Math.pow(l,1.35),h=g.h*fall,spin=.05*Math.max(0,t-10.7)*(g.k==9?0:1),a=g.a+spin;
   const X=Math.cos(a)*g.r+Math.sin(g.o+l*5)*g.d*l,Z=Math.sin(a)*g.r+Math.cos(g.o+l*4)*g.d*l,tl=Math.pow(l,.9);
   m.position.set(X,YF+.04+h,ZR+Z);m.rotation.set(-Math.PI/2+g.w[0]*tl,g.w[1]*tl,g.rot-spin+g.w[2]*tl,'XYZ');
   const im=m.u.map.value.image,k=g.s*1.28/Math.max(im.width,im.height);m.scale.set(im.width*k,im.height*k,1);
   m.sh.rotation.copy(m.rotation);m.sh.scale.copy(m.scale);m.sh.position.set(X+.06+h*.16,YF+.02,ZR+Z+.09+h*.22);m.sh.u.alpha.value=.36*Math.pow(q,3)/(1+h*.5);m.sh.x=.02+h*.05}
  for(const[k,a,d]of[['t5a',11.85,.9],['t5b',11.95,1.15],['t5c',12.25,1.0],['t5d',12.4,1.0]])txt(t5[k],t,a,d);
  const k=out(12.1,13.0,t);t5.l5.scale.x=t5.l5.sc.x*k;t5.l5.visible=k>.001;
 }
 for(const s of air){if(!s.visible)continue;const a=s.air,hh=a.d*Math.tan(Math.PI/9),hw=hh*9/16;
  let y=((a.y-a.v*t/hh/1)%2.7+2.7)%2.7-1.35,x=a.x+.10*Math.sin(a.a+t*a.b*1.7);
  let w=0;for(const z of a.zones)w=Math.max(w,bump(y,z));w+=w>0?s.scale.x*.35/hw*clamp(w*3):0;
  x=Math.sign(a.x)*(w+Math.abs(x)*(1.35-w)/1.35);
  const py=a.C[0]+y*hh;s.position.set(x*hw,py,a.C[1]-a.d);
  if(a.C===C3&&(py<YF+.3||t>11.9)){s.visible=false;continue}
  s.rotation.set(a.r[0]+a.w[0]*t,a.r[1]+a.w[1]*t,a.r[2]+a.w[2]*t);
  if(a.co)s.scale.set(a.s*1.4,a.s,1);else{const im=s.u.map.value.image,k=a.s*1.28/Math.max(im.width,im.height);s.scale.set(im.width*k,im.height*k,1)}}
 // depth of field: focus rides with the subject
 const F=mix(mix(28,27.5,ss(2.5,4.2,t)),25,ss(10,12,t));cam.updateMatrixWorld();const v=new T.Vector3();
 for(const s of all){if(!s.visible)continue;s.getWorldPosition(v);v.applyMatrix4(cam.matrixWorldInverse);const d=Math.max(.3,-v.z);
  let coc=Math.max(0,Math.abs(1/d-1/F)-.004)*.075*s.dof; // fraction of image height at distance d
  let wr=coc*d/Math.max(.05,Math.abs(s.scale.x));if(s.x)wr=s.x;s.u.blur.value.x=Math.min(.1,wr)}
}
// motion blur: average sub-frames across a 180 degree shutter in float, then dither to 8 bit
const rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4,depthBuffer:false}),acc=new T.WebGLRenderTarget(W,H,{type:T.FloatType,depthBuffer:false});
const q=(fs,u,b)=>{const s=new T.Scene(),m=new T.ShaderMaterial({vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy*2.,0.,1.);}',fragmentShader:fs,uniforms:u,depthTest:false,depthWrite:false,...b}),o=new T.Mesh(G1,m);o.frustumCulled=false;s.add(o);return s},oc=new T.Camera();
const add=q('varying vec2 v;uniform sampler2D a;uniform float k;void main(){gl_FragColor=vec4(clamp(texture2D(a,v).rgb,0.,1.)*k,1.);}',{a:{value:rt.texture},k:{value:1}},{blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,transparent:true});
const fin=q('varying vec2 v;uniform sampler2D a;uniform float f;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+f)*43758.5453);}void main(){gl_FragColor=vec4(texture2D(a,v).rgb+(h(gl_FragCoord.xy)-.5)/255.,1.);}',{a:{value:acc.texture},f:{value:0}},{});
window.frame=(i,fps=30,sub=8)=>{const t0=i/fps;add.children[0].material.uniforms.k.value=1/sub;ren.setRenderTarget(acc);ren.setClearColor(0,0);ren.clear();
 for(let j=0;j<sub;j++){pose(Math.max(0,Math.min(DUR,t0+(sub>1?(j/sub-.5)*.72/fps:0))));ren.setRenderTarget(rt);ren.clear();ren.render(scene,cam);ren.setRenderTarget(acc);ren.render(add,oc)}
 fin.children[0].material.uniforms.f.value=i%97;ren.setRenderTarget(null);ren.render(fin,oc)};
window.shot=(i,q=.97,sub=8,fps=30)=>{frame(i,fps,sub);return ren.domElement.toDataURL('image/jpeg',q)};
window.probe=t=>{pose(t);return[cam.position.x,cam.position.y,cam.position.z,cam.rotation.x]};
window.READY=true;
