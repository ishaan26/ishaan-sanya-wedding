exec(open('work/edit1.py',encoding='utf8').read().split("ed('tools/relief.py'")[0])
ed('src/world.js',[("vec2 p=(vUv-.5)*size;","vec2 p=(vUv-vec2(.5,mid))*size;"),("uniform float alpha,hole,soft;","uniform float alpha,hole,soft,mid;"),("hole: { value: 0 }, soft","hole: { value: 0 }, mid: { value: 1 - (960 - y) / h }, soft"),
 ("'parasol', -200, 700, 470","'parasol', -290, 690, 470"),("'parasol', 810, 700, 470","'parasol', 900, 690, 470")])
ed('src/envelope.js',[("std({ map: tex.liner, roughness: .7, side: T.BackSide })","std({ map: tex.liner, roughness: .8, side: T.BackSide, emissive: '#FFE3B0', emissiveMap: tex.liner, emissiveIntensity: .42 })"),
 ("  // four flaps,","""  // flowers on the table, framing two corners
  for (const [s, t] of [[-1, 1], [1, -1]]) for (const sh of [1, 0]) {
    const m = new T.Mesh(new T.PlaneGeometry(6.6, 6.6 * tex.corner_l.image.height / tex.corner_l.image.width), new T.MeshBasicMaterial({ map: tex.corner_l, transparent: true, depthWrite: false, color: sh ? '#2A0303' : '#fff', opacity: sh ? .4 : 1 }));
    m.scale.set(-s, -t, 1); m.position.set(s * 5.2 + sh * .18, t * 12 - sh * .28, -.17 + (sh ? 0 : .02)); m.material.side = T.DoubleSide; desk.add(m);
  }

  // four flaps,""")])
ed('src/main.js',[("'seal_r', 'cover'];","'seal_r', 'cover', 'corner_l'];"),("fetch(`a/${k}.webp`)","fetch(`a/${k === 'corner_l' ? 'corner' : k}.webp`)")])
ed('site/index.html',[("--y:590;--s:318","--y:596;--s:292"),("font-size:calc(var(--u)*146)","font-size:calc(var(--u)*140)")])
ed('tools/relief.py',[("**.2)*250-26+13*n+2.2*st","**.2)*250-44+12*n+1.2*st"),("+st*2.1+n*5","+st*1.5+n*4"),("L_=np.clip(.80+sh*.32,.45,1.35)","L_=np.clip(.88+sh*.26,.6,1.2)")])
