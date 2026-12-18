exec(open('work/edit1.py').read().split("ed('tools/relief.py'")[0])
ed('src/main.js',[
("import { toys } from './play.js';","import { toys } from './play.js';\nimport { nav } from './nav.js';"),
("  const wipe = await haldiPatch(","  const guide = nav({ back: $('#back'), next: $('#next'), root, calm, range: () => max, place: () => clamp(scrollY / max), opened: () => root.classList.contains('open') && max > 0 });\n  const wipe = await haldiPatch("),
("    const goal =","    if (max > 0 && root.classList.contains('open')) guide(dt);\n    const goal ="),
])
ed('site/index.html',[
("#play{position:absolute;right:14px;bottom:max(18px,3%);","""/* large, always in the same place, for anyone who would rather not swipe */
.nav{position:absolute;left:14px;right:14px;bottom:calc(14px + env(safe-area-inset-bottom,0px));display:flex;justify-content:space-between;align-items:center;pointer-events:none;opacity:0;visibility:hidden;transition:opacity .6s var(--ease)}
.open .nav{opacity:1;visibility:visible}
.nav button{display:flex;align-items:center;gap:10px;min-height:58px;min-width:116px;justify-content:center;padding:0 22px;border-radius:99px;border:2px solid #E9BC5C;background:#5A0F0F;color:#FFF3D4;font:500 20px/1 J,system-ui,sans-serif;letter-spacing:.02em;cursor:pointer;pointer-events:auto;touch-action:manipulation;transition:scale .18s var(--ease),opacity .4s var(--ease)}
.nav button:active{scale:.95}.nav .off{opacity:0;pointer-events:none}
.nav svg{width:20px;height:20px;flex:none;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
#play{position:absolute;right:14px;top:calc(14px + env(safe-area-inset-top,0px));"""),
(".tip span{display","#hint{right:auto;left:14px;bottom:calc(22px + env(safe-area-inset-bottom,0px))}#hint span{font-size:17px;padding:10px 18px}\n.tip span{display"),
("Swipe up to go inside","Swipe up, or tap Next"),
("#gl,#seal,.tip,#play,","#gl,#seal,.tip,.nav,#play,"),
("<button id=\"play\"","""<nav class="nav" aria-label="Move through the invitation"><button id="back" class="off"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg><span>Back</span></button><button id="next"><span>Next</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></nav>
<button id="play\""""),
])
