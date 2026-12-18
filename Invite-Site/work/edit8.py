exec(open('work/edit1.py',encoding='utf8').read().split("ed('tools/relief.py'")[0])
ed('src/world.js',[("export const U = {","export const soft = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); }; // gentler than ss: lower top speed\nexport const U = {")])
ed('src/main.js',[
 ("[.06, H[0]], [.24, H[1]], [.35, H[1] - .9], [.5, H[2]], [.62, H[2] - .9], [.74, H[3]], [.86, H[3] - .9], [.97, H[4]]","[.04, H[0]], [.24, H[1]], [.32, H[1] - .9], [.5, H[2]], [.59, H[2] - .9], [.75, H[3]], [.83, H[3] - .9], [.98, H[4]]"),
 ("? k : ss(0, 1, k))","? k : Wd.soft(0, 1, k))"),
 ("ss(.395, .485, p)","Wd.soft(.37, .485, p)"),("p <= .395 ?","p <= .37 ?"),("ss(.655, .735, p) * 13","Wd.soft(.63, .745, p) ** 1.4 * 13"),("ss(.89, .96, p) * 13","Wd.soft(.868, .972, p) ** 1.4 * 13"),
 ("m.visible = p > .89;","m.visible = p > .868;"),("ss(.9, .995, p)","Wd.soft(.885, .998, p)"),("[.2, .46, .7, .9][i]","[.19, .45, .7, .915][i]"),("if (p > .635) wipe()","if (p > .59) wipe()"),
 ("open = ss(.005, .12, p)","open = Wd.soft(.004, .155, p)"),("calm ? 40 : 7","calm ? 40 : 4.2"),
 ("(U.time.value - t0) * (calm ? 9 : 1)","(U.time.value - t0) * (calm ? 9 : .74)"),("calm ? 500 : 3300","calm ? 500 : 4450"),("24), 260)","24), 350)"),
 ("calm ? 9 : U.time.value - ti)","calm ? 9 : (U.time.value - ti) * .68)"),("U.time.value - ti > 1.55)","(U.time.value - ti) * .68 > 1.55)"),
 ("calm ? 0 : 350); }","calm ? 0 : 600); }"),("calm ? 0 : 450); // let","calm ? 0 : 650); // let")])
ed('src/envelope.js',[("x < .5 ? 4 * x * x * x : 1 - Math.pow(2 - 2 * x, 3) / 2","x * x * (3 - 2 * x) * .5 + x * x * x * (x * (x * 6 - 15) + 10) * .5")])
ed('site/index.html',[("#run{height:1150vh}","#run{height:1400vh}"),("clip-path 1s var(--ease),transform 1.1s var(--ease),opacity .7s","clip-path 1.5s var(--ease),transform 1.6s var(--ease),opacity .9s"),("var(--i,0)*90ms","var(--i,0)*130ms"),
 ("--ease:cubic-bezier(.2,.8,.2,1)","--ease:cubic-bezier(.3,.7,.2,1)"),("transition-duration:1s}","transition-duration:1.5s}"),("opacity:0;transition:opacity .7s var(--ease)}","opacity:0;transition:opacity 1.1s ease-in-out}"),
 ("transition:transform .95s cubic-bezier(.2,.7,.3,1),opacity .8s ease-out","transition:transform 1.5s cubic-bezier(.25,.6,.3,1),opacity 1.25s ease-in-out"),(".55)*d",".42)*d")])
for f in('tools/shot.mjs','tools/interact.mjs'):
    s=open(f,encoding='utf8').read().replace('3700 -','4900 -').replace('await wait(3900)','await wait(5000)').replace('await wait(1800); }','await wait(2600); }').replace('await wait(2000); await g.screenshot','await wait(2800); await g.screenshot').replace('await wait(2200);','await wait(3000);');open(f,'w',encoding='utf8').write(s)
