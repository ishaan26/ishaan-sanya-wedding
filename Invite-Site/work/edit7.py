exec(open('work/edit1.py',encoding='utf8').read().split("ed('tools/relief.py'")[0])
ed('src/envelope.js',[
 ("  const back = new T.Mesh(","  const pack = new T.Group(); desk.add(pack); // the envelope itself, so it can slide in over the table\n  const back = new T.Mesh("),
 ("back.receiveShadow = back.castShadow = true; desk.add(back);","back.receiveShadow = back.castShadow = true; pack.add(back);"),
 ("hinge.position.set(hx, hy, z); desk.add(hinge);","hinge.position.set(hx, hy, z); pack.add(hinge);"),
 ("m.castShadow = true; desk.add(m); return m;","m.castShadow = true; pack.add(m); return m;"),
 ("const pose = (t, tilt, open) => {\n","""const pose = (t, tilt, open, intro = 9) => {
    // arrival: the envelope slides up onto the table, then the wax seal is stamped where the loader bloomed
    const e = 1 - Math.pow(1 - clamp(intro / 1.25), 4), f = clamp((intro - 1.1) / .45), drop = (1 - f * f * f) * 13, hit = intro > 1.55 ? Math.exp(-(intro - 1.55) * 7) * Math.sin((intro - 1.55) * 16) : 0;
    pack.position.set(0, (1 - e) * -27, (1 - e) * 5 - hit * .22); pack.rotation.set((1 - e) * -.5 + hit * .02, 0, (1 - e) * .16); pack.visible = intro > 0;
"""),
 ("m.visible = q < 1.5;","m.visible = q < 1.5 && f > 0;"),(".27 - press * .12 + q * 5.5)",".27 - press * .12 + q * 5.5 + drop)")])
ed('src/main.js',[
 ("$('#load i').style.transform = `scaleX(${++n / names.length})`;","window.bloom?.(++n / names.length);"),
 ("let prev = performance.now(), slow = 0, fr = 0;","let prev = performance.now(), slow = 0, fr = 0, landed = false;"),
 ("tilt, open); const cardOut","tilt, open, ti == null ? 0 : calm ? 9 : U.time.value - ti); const cardOut"),
 ("let t0 = null, p = 0;","let t0 = null, ti = null, p = 0;"),
 ("draw(dt);\n  };","draw(dt);\n    if (!landed && ti != null && (calm || U.time.value - ti > 1.55)) { // the stamp lands: loader petals scatter, the seal becomes tappable\n      landed = true; root.classList.add('stamped'); const r = stage.getBoundingClientRect(); burst(r.left + w / 2, r.top + h / 2, 24); setTimeout(() => root.classList.add('ready'), calm ? 0 : 350); }\n  };"),
 ("draw(0); root.classList.add('ready'); requestAnimationFrame(frame);","draw(0); await window.bloomed; draw(0); ren.compile(desk, cam); root.classList.add('in'); prev = performance.now(); requestAnimationFrame(frame);\n  setTimeout(() => ti = U.time.value, calm ? 0 : 450); // let the table fade in first")])
L='''/* loader: the seal drawn flat, at the exact place and size the wax one will land */
#load{--r:calc(min(100vw/1080,100vh/1920)*338);position:absolute;inset:0;pointer-events:none}
#load svg{position:absolute;left:50%;top:50%;width:var(--r);height:var(--r);translate:-50% -50%;overflow:visible}
#load .p{transform:rotate(var(--a)) scale(var(--k,0))}
#load .p path{transition:transform .95s cubic-bezier(.2,.7,.3,1),opacity .8s ease-out}
#load p{position:absolute;left:0;right:0;top:calc(50% + var(--r)*1.2);text-align:center;color:#FFF3D4;font:600 30px/1.2 U,Georgia,serif;transition:opacity .4s var(--ease)}
#core{transition:opacity .12s}
.in #load p,.stamped #core{opacity:0}
.stamped #load .p path{transform:translateY(-1.5px) rotate(70deg) scale(.5);opacity:0}
.ready #load{visibility:hidden}
'''
s=open('site/index.html',encoding='utf8').read()
a=s.index('#load{position');b=s.index('/* no WebGL');s=s[:a]+L+'\n'+s[b:]
s=s.replace('.ready #gl{opacity:1}','.in #gl{opacity:1}').replace('transition:opacity 1s var(--ease)}.in','transition:opacity .7s var(--ease)}.in')
s=s.replace('<div id="load">Ishaan’s Haldi<div><i></i></div></div>','''<div id="load" role="progressbar" aria-label="Opening Ishaan’s Haldi invitation" aria-valuemin="0" aria-valuemax="100"><svg viewBox="-1 -1 2 2" aria-hidden="true"><defs><path id="pt" d="M0-.3C.2-.5.3-.82.17-1.02C.12-1.1.06-1.03 0-1.12C-.06-1.03-.12-1.1-.17-1.02C-.3-.82-.2-.5 0-.3Z"/></defs><g id="fl"></g><g id="core"><circle r=".37" fill="#8E1B14"/><circle r=".345" fill="none" stroke="#F0CB70" stroke-width=".022"/><text y=".135" text-anchor="middle" font-family="U,Georgia,serif" font-weight="600" font-size=".42" fill="#FFD98A">I</text></g></svg><p>Ishaan’s Haldi</p></div>''')
s=s.replace('<script src="app.js">','''<script>
// marigold loader: 44 petals in three rings open one after another as files arrive
{const N=[[18,1.5,'#D9570F'],[14,1.14,'#EE8412'],[12,.82,'#F9B51E']],f=document.getElementById('fl'),bar=document.getElementById('load');let h='';
N.forEach(([n,s,c],r)=>{for(let i=0;i<n;i++)h+=`<g class="p" data-s="${s}" data-o="${(2-r)*.26+i/n*.4}" style="--a:${(i+r*.5)*360/n}deg"><path d="M0-.3C.2-.5.3-.82.17-1.02C.12-1.1.06-1.03 0-1.12C-.06-1.03-.12-1.1-.17-1.02C-.3-.82-.2-.5 0-.3Z" fill="${c}" stroke="#8A2F08" stroke-width=".012"/></g>`});f.innerHTML=h;
const P=[...f.children];let goal=.12,v=0,last=performance.now(),done;window.bloomed=new Promise(r=>done=r);window.bloom=x=>goal=Math.max(goal,x);
const go=t=>{const d=Math.min(.05,(t-last)/1000);last=t;v=Math.min(goal,v+Math.max(.25*(goal-v),.55)*d*(goal>v?1:0));bar.setAttribute('aria-valuenow',Math.round(v*100));
for(const e of P){const k=Math.max(0,Math.min(1,(v-e.dataset.o)/.08)),b=1-Math.pow(1-k,3);e.style.setProperty('--k',b*e.dataset.s)}v>.999?done():requestAnimationFrame(go)};requestAnimationFrame(go)}
</script><script src="app.js">''')
open('site/index.html','w',encoding='utf8',newline='\n').write(s)
