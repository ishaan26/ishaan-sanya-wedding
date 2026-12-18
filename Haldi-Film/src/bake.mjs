import p from 'puppeteer-core';import fs from 'fs';import {fileURLToPath,pathToFileURL} from 'url';import path from 'path';
const dir=path.dirname(fileURLToPath(import.meta.url)),out=path.join(dir,'../tex');
const b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',headless:true,protocolTimeout:300000,args:['--allow-file-access-from-files','--hide-scrollbars']});
const g=await b.newPage();const meta={};
const snap=async(name,js,[x,y,w,h],k)=>{ // design-space box
 await g.setViewport({width:Math.ceil(w),height:Math.ceil(h),deviceScaleFactor:k});
 await g.evaluate(`(()=>{H='';${js};F.innerHTML=H;F.style.cssText='overflow:visible;position:absolute;left:${-x}px;top:${-y}px;width:1080px;height:1920px';document.body.style.height='auto';document.body.style.background='transparent'})()`);
 await g.evaluate(()=>document.fonts.ready);await new Promise(r=>setTimeout(r,250));
 await g.screenshot({path:`${out}/${name}.png`,omitBackground:true});meta[name]=[x,y,w,h];console.log(name,w*k,h*k)};
await g.goto(pathToFileURL(path.join(dir,'art.html')).href+'?s=77');
await g.evaluate(`
window.DEF=H.match(/<defs>[\\s\\S]*?<\\/defs>/g)||[];
window.BT=(c,op,s)=>{let o='';const st=118*s;for(let r=-Math.ceil(640/(st*.62));r*st*.62<2600;r++)for(let k=-Math.ceil(700/st);k*st<1800;k++){const x=k*st+(Math.abs(r)%2)*st/2,y=r*st*.62;o+='<use href="#bt" transform="translate('+x+' '+y+') scale('+s*.8+')"/>'}
 return '<defs><g id="bt"><path d="M0-22C9-12 9-3 0 5C-9-3-9-12 0-22Z"/><path d="M-5 4C-18 2-23-7-22-16C-11-14-5-7-5 4Z"/><path d="M5 4C18 2 23-7 22-16C11-14 5-7 5 4Z"/><path d="M-1.4 6h2.8v15h-2.8z"/><circle cy="27" r="2.8"/><circle cx="-9" cy="15" r="2.4"/><circle cx="9" cy="15" r="2.4"/></g></defs><g fill="'+c+'" opacity="'+op+'">'+o+'</g>'};
window.GOLD='<defs><linearGradient id="au" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1080" y2="1500"><stop offset="0" stop-color="#FFF3C4"/><stop offset=".16" stop-color="#C98F2B"/><stop offset=".3" stop-color="#F9DF93"/><stop offset=".46" stop-color="#A86F18"/><stop offset=".6" stop-color="#FCE9A9"/><stop offset=".78" stop-color="#B57C20"/><stop offset="1" stop-color="#F3D27A"/></linearGradient></defs>';
window.FLT='<defs><filter id="wash" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".0022 .003" numOctaves="5" seed="9"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 2.6 0 0 0 -1.05"/></filter><filter id="rough" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".006" numOctaves="5" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="190" xChannelSelector="R" yChannelSelector="G"/></filter></defs>';
window.ROS=(x,y,r)=>'<g transform="translate('+x+' '+y+')" fill="none" stroke="#E9C46A" stroke-width="3">'+Array.from({length:12},(_,i)=>'<path transform="rotate('+i*30+')" d="M0 '+(-r*.3)+'C'+r*.3+' '+(-r*.55)+' '+r*.2+' '+(-r*.85)+' 0 '+(-r)+'C'+(-r*.2)+' '+(-r*.85)+' '+(-r*.3)+' '+(-r*.55)+' 0 '+(-r*.3)+'Z"/>').join('')+'<circle r="'+r*.24+'"/><circle r="'+r*1.14+'"/></g>';
window.BOX='x="-660" y="-640" width="2400" height="3200"';
window.WG=(c,bc,bo,a,w)=>{const d=arch(...a);svg(GOLD+FLT+'<defs><clipPath id="w"><path clip-rule="evenodd" d="M-660-640H1740V2560H-660Z '+d+'Z"/></clipPath></defs><g clip-path="url(#w)"><rect '+BOX+' fill="'+c+'"/>'+BT(bc,bo,w)+'<rect '+BOX+' filter="url(#wash)" opacity=".1"/>'+(a[6]?ROS(a[0]+10,a[3]+20,a[6])+ROS(a[1]-10,a[3]+20,a[6]):'')+'</g><path d="'+d+'" fill="none" stroke="#5b3208" stroke-width="'+40*w+'"/><path d="'+d+'" fill="none" stroke="url(#au)" stroke-width="'+34*w+'"/><path d="'+d+'" fill="none" stroke="'+c+'" stroke-width="'+19*w+'"/><path d="'+d+'" fill="none" stroke="#FBE3A0" stroke-width="'+9*w+'" stroke-linecap="round" stroke-dasharray="0 '+20*w+'"/>')};
window.BG=(c,mc,mo,my,mr)=>{svg(FLT+'<rect '+BOX+' fill="'+c+'"/><rect '+BOX+' filter="url(#wash)" opacity=".45"/>');mandala(540,my,mr,mc,mo)};
window.ST=(y,n,x0,dx,h)=>{svg(GOLD);stairs(y,n,x0,dx,h,'#F8DDA0','#D59A40')};
`);
const W=[-660,-640,2400,3200];
await snap('g1a',`WG(DM,'#A62F1C',.6,[70,1010,690,285,1960,4,70],1)`,W,2);
await snap('g1b',`WG(RUST,'#D9701F',.5,[165,915,790,440,1960,4,44],.86)`,W,2);
await snap('g1c',`WG(TUR,'#CF7C06',.55,[255,825,900,590,1960,4,0],.72)`,W,2);
await snap('g2',`WG(DM,'#A62F1C',.6,[50,1030,600,85,1960,4,0],1)`,W,2);
await snap('g3a',`WG(EM,'#2F7357',.65,[62,1018,680,285,1960,4,72],1)`,W,2);
await snap('g3b',`WG(TUR,'#CF7C06',.5,[135,945,760,400,1960,4,0],.8)`,W,2);
await snap('bg2',`BG('#FBD675','#D98A12',.5,1130,620)`,W,1.5);
await snap('bg3',`BG('#FFF3D4','#E9BE62',.42,900,560)`,W,1.5);
await snap('st1a',`ST(1400,3,235,0,80)`,[200,1360,680,330],2.4);
await snap('st1b',`ST(1560,8,120,48,80)`,[-260,1520,1600,700],2);
await snap('st2',`ST(1610,7,60,40,85)`,[-240,1570,1560,700],2);
await snap('st3',`ST(1660,3,-400,0,95)`,[-450,1620,1980,360],2);
await snap('splash',`splash(540,1270,330,'#FFF3CF',1)`,[0,700,1080,1140],2);
await snap('curtain',`svg(GOLD+'<defs><clipPath id="cc"><rect x="240" y="540" width="600" height="1000"/></clipPath></defs><g clip-path="url(#cc)"><rect x="240" y="540" width="600" height="1000" fill="#FFF0C9"/>'+BT('#E9C273',.5,.62)+'<g fill="none" stroke="url(#au)"><path d="M533 540V770M547 540V770M533 1060V1540M547 1060V1540" stroke-width="5"/><path d="M522 540V770M558 540V770M522 1060V1540M558 1060V1540" stroke-width="7" stroke-linecap="round" stroke-dasharray="0 16"/></g></g>')`,[240,540,600,1000],3);
await snap('hall',`svg(GOLD+FLT+'<rect x="-760" y="0" width="2600" height="5200" fill="#F0CE8E"/>'+Array.from({length:21},(_,i)=>'<path d="M-760 '+i*260+'H1840" stroke="#D9A95A" stroke-width="5"/>').join('')+Array.from({length:11},(_,i)=>'<path d="M'+(-760+i*260)+' 0V5200" stroke="#D9A95A" stroke-width="5"/>').join('')+'<rect x="-760" y="0" width="2600" height="5200" filter="url(#wash)" opacity=".4"/><rect x="180" y="0" width="720" height="5200" fill="#8E1F16"/><g fill="url(#au)"><rect x="180" y="0" width="26" height="5200"/><rect x="874" y="0" width="26" height="5200"/><rect x="250" y="0" width="10" height="5200"/><rect x="820" y="0" width="10" height="5200"/></g>'+Array.from({length:14},(_,i)=>'<g>'+ROS(540,190+i*380,130)+'</g>').join(''))`,[-760,0,2600,5200],1.2);
await snap('cornice',`svg(GOLD+'<rect x="-660" y="0" width="2400" height="300" fill="#6A1212"/><g fill="url(#au)"><rect x="-660" y="0" width="2400" height="22"/><rect x="-660" y="64" width="2400" height="12"/><rect x="-660" y="230" width="2400" height="14"/><rect x="-660" y="278" width="2400" height="22"/></g>'+Array.from({length:40},(_,i)=>'<g transform="translate('+(-640+i*62)+' 225)" fill="none" stroke="#E9C46A" stroke-width="4"><path d="M-30 0C-34-60-10-100 0-135C10-100 34-60 30 0"/><path d="M-13 0C-15-35-5-60 0-78C5-60 15-35 13 0"/></g><circle cx="'+(-640+i*62)+'" cy="43" r="10" fill="#FBE3A0"/><circle cx="'+(-609+i*62)+'" cy="261" r="8" fill="#FBE3A0"/>').join(''))`,[-660,0,2400,300],2);
await snap('floor',`svg(GOLD+FLT+'<rect x="-960" y="-540" width="3000" height="3000" fill="'+DM+'"/><g transform="translate(-300 100)">'+BT('#A62F1C',.6,1.1)+'</g><rect x="-960" y="-540" width="3000" height="3000" filter="url(#wash)" opacity=".1"/>');mandala(540,960,880,'#D9A33A',.55);svg('<circle cx="540" cy="960" r="448" fill="url(#au)"/><circle cx="540" cy="960" r="412" fill="#FFF0C6"/><circle cx="540" cy="960" r="396" fill="none" stroke="#D9870F" stroke-width="3"/>')`,[-960,-540,3000,3000],2);
const RANI='#8C1246';
await snap('gp',`WG('#FCE6B8','#DDA848',.5,[225,855,1130,850,1960,4,60],.9)`,W,2);
await snap('gpo',`WG(DM,'#A62F1C',.6,[45,1035,560,95,1960,4,0],1)`,W,2);
await snap('gw',`WG('${RANI}','#BF3A72',.6,[55,1025,610,185,1960,4,0],1)`,W,2);
await snap('bgw',`BG('#FFF3D9','#E9BE62',.45,1130,600)`,W,1.5);
await snap('stp',`ST(1700,6,130,60,80)`,[-260,1660,1600,560],2);
await snap('door',`svg(GOLD+[0,1].map(k=>'<g transform="translate('+(k?540:225)+' 840)"><rect width="315" height="900" fill="#7A1414"/><rect x="8" y="8" width="299" height="884" fill="none" stroke="url(#au)" stroke-width="10"/><rect x="26" y="26" width="263" height="848" fill="none" stroke="#E9C46A" stroke-width="3"/>'+[[60,250],[340,220],[590,250]].map(([y,h])=>'<rect x="46" y="'+y+'" width="223" height="'+h+'" fill="#611010" stroke="url(#au)" stroke-width="6"/>'+ROS(157,y+h/2,h*.34)).join('')+Array.from({length:17},(_,i)=>'<circle cx="17" cy="'+(34+i*52)+'" r="5" fill="#FBE3A0"/><circle cx="298" cy="'+(34+i*52)+'" r="5" fill="#FBE3A0"/>').join('')+'<g transform="translate('+(k?30:285)+' 450)"><circle r="17" fill="#C98F2B"/><circle cy="30" r="27" fill="none" stroke="#F3D27A" stroke-width="9"/></g></g>').join(''))`,[225,840,630,900],3);
await snap('hall2',`svg(GOLD+FLT+'<rect x="-760" y="0" width="2600" height="5200" fill="#FBE9C8"/>'+Array.from({length:21},(_,i)=>'<path d="M-760 '+i*260+'H1840" stroke="#E2BF80" stroke-width="5"/>').join('')+Array.from({length:11},(_,i)=>'<path d="M'+(-760+i*260)+' 0V5200" stroke="#E2BF80" stroke-width="5"/>').join('')+'<rect x="180" y="0" width="720" height="5200" fill="${RANI}"/><g fill="url(#au)"><rect x="180" y="0" width="26" height="5200"/><rect x="874" y="0" width="26" height="5200"/><rect x="250" y="0" width="10" height="5200"/><rect x="820" y="0" width="10" height="5200"/></g>'+Array.from({length:14},(_,i)=>ROS(540,190+i*380,130)).join(''))`,[-760,0,2600,5200],1.2);
// type: each line its own plane
const c=(x,w)=>`'left:${x}px;width:${w}px;'`;
const a=200+680*.335,bb=200+680*.665;
const T={p1:[`j('You are invited to',262,33,MAR)`,[200,245,680,72]],p2:[`u('Ishaan’s',318,170,'#A33F08')`,[180,315,720,200]],p3:[`u('Wedding',478,236,MAR)`,[60,480,960,290]],
w1:[`j('Tuesday',322,28,'#A33F08')`,[300,308,480,62]],w2:[`u('9 February',356,156,MAR)`,[130,356,820,186]],w3:[`j('2027',532,28,'#A33F08')`,[380,518,320,62]],
w4:[`u('The Palace Banquet Hall',622,86,MAR)`,[90,618,900,112]],w5:[`j('Near Ramgarh Fort',726,25,MAR)`,[200,712,680,58]],w6:[`j('Ramgarh–Derabassi Road',766,25,MAR)`,[150,752,780,58]],
t1a:[`j('The celebrations',818,25,MAR)`,[300,800,480,66]],t1b:[`u('Begin',862,122,MAR)`,[330,850,420,160]],
t2a:[`u('Ishaan’s',262,138,'#8E3206')`,[260,250,560,180]],t2b:[`u('Haldi',372,330,MAR)`,[130,370,820,370]],
t3a:[`u('February',512,150,MAR)`,[190,502,700,190]],
t3b:[`u('Friday',769,74,MAR,${c(200,a-200)})`,[200,750,a-200-4,110]],
t3c:[`u('5',706,166,'#A33F08',${c(a,bb-a)});j('2027',866,27,MAR,${c(a,bb-a)})`,[a+6,712,bb-a-12,196]],
t3d:[`u('11:30',742,82,MAR,${c(bb,880-bb)});j('AM onwards',839,20,MAR,${c(bb,880-bb)}+'letter-spacing:.14em;')`,[bb+4,735,880-bb-4,145]],
t3h:[`j('Followed by lunch',942,28,'#A33F08')`,[230,929,620,60]],t3e:[`j('at',1004,23,MAR)`,[440,992,200,48]],t3f:[`u('Alba',1026,172,MAR)`,[250,1024,580,200]],t3g:[`j('Sector 5, Panchkula',1216,29,MAR)`,[200,1202,680,62]],
t5a:[`j('Join us for the',672,32,MAR)`,[270,655,540,70]],t5b:[`u('Haldi',712,250,MAR)`,[200,712,680,278]],t5c:[`u('Alba',1030,112,'#A33F08')`,[340,1025,400,130]],t5d:[`u('5 February 2027',1152,72,MAR)`,[230,1145,620,100]],
l5:[`svg('<g fill="#D9790F"><path d="M540 995l13 15-13 15-13-15z"/><path d="M330 1009h180v3H330zM570 1009h180v3H570z"/></g>')`,[320,985,440,50]],
lh:[`svg('<path d="M200 100H880" stroke="#B57C20" stroke-width="4"/><path d="M540 84l14 16-14 16-14-16z" fill="#D9790F"/>')`,[190,78,700,44]],
lv:[`svg('<path d="M100 10V186" stroke="#B57C20" stroke-width="4"/>')`,[90,6,20,184]]};
for(const[k,[js,box]]of Object.entries(T))await snap(k,js,box,4);
fs.writeFileSync(`${out}/meta.json`,JSON.stringify(meta));await b.close();
