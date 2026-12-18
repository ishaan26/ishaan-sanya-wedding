def ed(p,L):
    s=open(p,encoding='utf8').read()
    for a,b in L:
        assert a in s,(p,a[:70]); s=s.replace(a,b)
    open(p,'w',encoding='utf8',newline='\n').write(s)
ed('tools/relief.py',[(",(.35,170,16,'f')]","]"),("(30-np.abs(d))/4","(19-np.abs(d))/3"),("(4.5-np.abs(np.abs(d)-19))/1.5","(2.6-np.abs(np.abs(d)-13))/1.2"),
 ("(4.5-np.abs(edge-17))/1.5","(2.6-np.abs(edge-14))/1.2"),("(28-edge)/4","(21-edge)/3"),("(5.5-np.hypot(","(3.6-np.hypot("),("%22)-11)","%18)-9)"),
 ("lo,mid,hi=np.array([176,92,8]),np.array([236,160,24]),np.array([255,205,84])","lo,mid,hi=np.array([226,150,38]),np.array([243,184,66]),np.array([252,214,116])"),
 ("ao=np.clip(1-(b1(H,14)-H)*1.5,.35,1.12)","ao=np.clip(1-(b1(H,14)-H)*1.05,.6,1.08)"),
 ("q=rng.normal(size=(Hh+160,W));k=70;p_=np.cumsum(np.pad(q,((0,0),(k,k)),'edge'),1)","q=rng.normal(size=(Hh+160,W+140));k=70;p_=np.cumsum(q,1)"),
 ("st=b1(p_[:,2*k:]-p_[:,:-2*k],4.5);st=st[:,:W]","st=b1(p_[:,2*k:]-p_[:,:-2*k],4.5)"),
 ("+13*n+3*st;al","+13*n+2.2*st;al"),("*15+st*3.2+n*5","*13+st*2.1+n*5"),("np.array([238,164,14])*L_","np.array([242,172,26])*L_")])
ed('tools/bake.mjs',[("const W=[-180,-320,1440,2560];","const W=[-180,-900,1440,3140],Q=.75;")]+[(f"await snap('{n}',`WG(",f"await snap('{n}',`WG(") for n in ['w1']]+
 [("0],1)`,W);","0],1)`,W,Q);"),("0],.9)`,W);","0],.9)`,W,Q);"),("70],1)`,W);","70],1)`,W,Q);") if False else ("0],.8)`,W);","0],.8)`,W,Q);"),
 (".42)`,W,.8);",".42)`,W,.6);"),("stroke-width=\"3\"/>')`,W);","stroke-width=\"3\"/>')`,[-180,-320,1440,2560],.9);"),
 ("`ST(1660,8,-500,0,95)`,[-250,1640,1580,660]);","`svg(GOLD+'<rect x=\"-250\" y=\"1640\" width=\"1580\" height=\"1500\" fill=\"#E7BE76\"/>');ST(1660,2,-500,0,120);svg('<rect x=\"-250\" y=\"1900\" width=\"1580\" height=\"1240\" fill=\"#F3D9A2\"/><rect x=\"-250\" y=\"1900\" width=\"1580\" height=\"8\" fill=\"url(#au)\"/>')`,[-250,1640,1580,1500],.6);"),
 ("[0,0,1080,1920]);","[0,0,1080,1920],.8);"),
 ("BT('#A62F1C',.6,1)+'<rect x=\"-660\" y=\"-640\" width=\"2400\" height=\"3200\" filter=\"url(#wash)\" opacity=\".1\"/>')`,[-460","BT('#7E1C16',1,1))`,[-460"),
 ("height=\"3200\" fill=\"#7A1414\"/>'+BT('#E9C46A',.75,.8))","height=\"3200\" fill=\"#FFF1D2\"/>'+BT('#DDAE55',.8,.8))")])
ed('src/envelope.js',[("vAt(u, 30)","vAt(u, 19)"),("environmentIntensity = .42","environmentIntensity = .3"),("'#FFF1D6', 2.5","'#FFF3DE', 2.35"),("'#FFE9C4', '#6A1212', .55","'#FFEBD0', '#4A0C0C', .3"),
 ("new T.Vector2(1.15, 1.15)","new T.Vector2(.95, .95)"),("new T.PlaneGeometry(3.7, 3.7, 110, 110)","new T.PlaneGeometry(4.7, 4.7, 110, 110)"),("displacementScale: .42","displacementScale: .5"),("envMapIntensity: 2.2","envMapIntensity: 3.2")])
ed('src/world.js',[("[-250, 1640, 1580, 660]","[-250, 1640, 1580, 1500]"),
 ("'toran', -60, -90,","'toran', -60, -255,"),("'toran', -60, -80,","'toran', -60, -250,"),
 ("uniform float side,curt,swing,time;","uniform float side,curt,swing,time,vel;"),("p.x+=swing*pow(1.-uv.y,1.4)*sin(time*.9+uv.x*9.);","{float h=pow(1.-uv.y,1.4);p.x+=h*(swing*sin(time*.9+uv.x*9.)+vel*.05*sin(uv.x*14.+1.));p.y+=h*abs(vel)*.05;}"),
 ("time: { value: 0 } };","time: { value: 0 }, vel: { value: 0 } };"),("clip: U.clip, time: U.time, uA","clip: U.clip, time: U.time, vel: U.vel, uA"),
 ("[[r() * 2 - 1, r(), r(), 0], [.35 + r() * .4,","[[(r() < .5 ? -1 : 1) * (.66 + r() * .34), r(), r(), 0], [.26 + r() * .26,"),
 ("hw*1.2,y*hh","hw*1.05,y*hh"),("vA=smoothstep(3.5,6.5,d)","vA=smoothstep(8.,12.,d)")])
ed('src/main.js',[("innerWidth < 700 ? 80 : 110","innerWidth < 700 ? 34 : 40"),("(1 - ss(1.1, 1.45, sc))","(1 - ss(1.05, 1.2, sc))"),("ss(.36, .47, p)","ss(.395, .485, p)"),("p <= .36 ?","p <= .395 ?"),
 ("ss(.625, .72, p) * 13","ss(.655, .735, p) * 13"),("ss(.865, .95, p) * 13","ss(.89, .96, p) * 13"),("m.visible = p > .865","m.visible = p > .89"),("ss(.87, .985, p)","ss(.9, .995, p)"),
 ("tilt.x * .55 * inn, -tilt.y * .4 * inn","tilt.x * .95 * inn, -tilt.y * .6 * inn"),("if (p > .655) wipe()","if (p > .635) wipe()"),
 ("p += (goal - p) * (1 - Math.exp(-dt * (calm ? 40 : 7)));","const was = p; p += (goal - p) * (1 - Math.exp(-dt * (calm ? 40 : 7))); const sp = calm || !dt ? 0 : clamp((p - was) / dt * 9, -1, 1); U.vel.value += (sp - U.vel.value) * (1 - Math.exp(-dt * 5));"),
 ("  let bi = 0;","  let g0 = null; addEventListener('deviceorientation', e => { if (e.gamma == null) return; g0 ??= [e.gamma, e.beta]; g0[0] += (e.gamma - g0[0]) * .01; g0[1] += (e.beta - g0[1]) * .01; aim.x = clamp((e.gamma - g0[0]) / 18, -1, 1); aim.y = clamp((e.beta - g0[1]) / 18, -1, 1); });\n  let bi = 0;")])
ed('site/index.html',[("<style>\n@font","<link rel=\"icon\" href=\"data:,\">\n<style>\n@font"),
 ("opacity:0;transform:translateY(calc(var(--u)*46));transition:opacity .7s var(--ease),transform .9s var(--ease);","clip-path:inset(-10% -10% 100%);transform:translateY(calc(var(--u)*70));transition:clip-path 1s var(--ease),transform 1.1s var(--ease),opacity .7s var(--ease);"),
 (".scene.on>*{opacity:1;transform:none}",".scene.on>*{clip-path:inset(-10% -10% -25%);transform:none}"),
 (".plain .scene>*{position:static;",".plain .scene>*{position:static;clip-path:none;"),
 ("width:34%;aspect-ratio","width:42%;aspect-ratio")])
