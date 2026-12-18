// The sculpted envelope, the wax seal and the gatefold card, properly lit.
import * as T from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { clamp, mix, ss } from './world.js';

const W = 5.8, H = 8.9, K = 486; // half sizes; K is the px scale of the fold distance baked by relief.py
const vAt = (u, d) => clamp(u - (d - 9 * Math.sin(2 * Math.PI * u)) / K, -.12, 1);

export const build = (scene, tex, ren) => {
  const pm = new T.PMREMGenerator(ren); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .3; pm.dispose();
  const sun = new T.DirectionalLight('#FFF3DE', 2.35); sun.position.set(-9, 13, 15); sun.target.position.set(0, 0, -7); sun.castShadow = true;
  sun.shadow.mapSize.set(1024, 1024); Object.assign(sun.shadow.camera, { left: -16, right: 16, top: 20, bottom: -20, near: 1, far: 60 }); sun.shadow.bias = -.0006; sun.shadow.normalBias = .03; sun.shadow.radius = 5;
  scene.add(sun, sun.target, new T.HemisphereLight('#FFEBD0', '#4A0C0C', .3));
  const std = o => new T.MeshStandardMaterial(o);

  const desk = new T.Group(); desk.position.z = -7; scene.add(desk);
  const ground = new T.Mesh(new T.PlaneGeometry(44, 57.2), std({ map: tex.ground, roughness: .92 })); ground.position.z = -.2; ground.receiveShadow = true; desk.add(ground);
  const face = std({ map: tex.env_c, normalMap: tex.env_n, normalScale: new T.Vector2(.95, .95), roughnessMap: tex.env_m, metalnessMap: tex.env_m, metalness: 1, roughness: 1 });
  const inside = std({ map: tex.liner, roughness: .8, side: T.BackSide, emissive: '#FFE3B0', emissiveMap: tex.liner, emissiveIntensity: .42 });
  const planar = g => { const p = g.attributes.position, u = g.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, (p.getX(i) + W) / (2 * W), (p.getY(i) + H) / (2 * H)); return g; };
  const pack = new T.Group(); desk.add(pack); // the envelope itself, so it can slide in over the table
  const back = new T.Mesh(planar(new T.PlaneGeometry(2 * W, 2 * H)), std({ map: tex.liner, roughness: .7 })); back.receiveShadow = back.castShadow = true; pack.add(back);

  // flowers on the table, framing two corners
  for (const [s, t] of [[-1, 1], [1, -1]]) for (const sh of [1, 0]) {
    const m = new T.Mesh(new T.PlaneGeometry(6.6, 6.6 * tex.corner_l.image.height / tex.corner_l.image.width), new T.MeshBasicMaterial({ map: tex.corner_l, transparent: true, depthWrite: false, color: sh ? '#2A0303' : '#fff', opacity: sh ? .4 : 1 }));
    m.scale.set(-s, -t, 1); m.position.set(s * 5.2 + sh * .18, t * 12 - sh * .28, -.17 + (sh ? 0 : .02)); m.material.side = T.DoubleSide; desk.add(m);
  }

  // four flaps, each turning about its own edge
  const flap = (pts, [hx, hy], z) => {
    const hinge = new T.Group(), g = planar(new T.ShapeGeometry(new T.Shape(pts.map(p => new T.Vector2(...p)))));
    for (const m of [face, inside]) { const o = new T.Mesh(g, m); o.castShadow = o.receiveShadow = true; o.position.set(-hx, -hy, 0); hinge.add(o); }
    hinge.position.set(hx, hy, z); pack.add(hinge); return hinge;
  };
  const us = Array.from({ length: 41 }, (_, i) => 1 - i / 40), su = us.slice(0, -1).reverse();
  const tall = s => [[-W, s * H], ...us.map(u => [-u * W, s * vAt(u, 19) * H]), ...su.map(u => [u * W, s * vAt(u, 19) * H]), [W, s * H]];
  const wide = s => [...us.map(u => [s * u * W, vAt(u, -64) * H]), ...us.slice().reverse().map(u => [s * u * W, -vAt(u, -64) * H])];
  const left = flap(wide(-1), [-W, 0], .12), right = flap(wide(1), [W, 0], .12), low = flap(tall(-1), [0, -H], .18), top = flap(tall(1), [0, H], .24);

  // wax seal in two halves, so it can crack
  const sg = new T.PlaneGeometry(4.7, 4.7, 110, 110);
  const seal = ['seal_l', 'seal_r'].map(n => {
    const m = new T.Mesh(sg, new T.MeshPhysicalMaterial({ map: tex[n], normalMap: tex.seal_n, normalScale: new T.Vector2(1.1, 1.1), displacementMap: tex.seal_h, displacementScale: .5, roughnessMap: tex.seal_m, metalnessMap: tex.seal_m, metalness: 1, roughness: 1.15, clearcoat: .55, clearcoatRoughness: .28, alphaTest: .5, side: T.DoubleSide }));
    m.castShadow = true; pack.add(m); return m;
  });

  // the card: two leaves that open like palace doors
  const CW = 5.2, CH = 17.2, card = new T.Group(); scene.add(card);
  const leaf = [-1, 1].map(s => {
    const g = new T.Group(), pg = new T.PlaneGeometry(CW, CH), u = pg.attributes.uv; for (let i = 0; i < u.count; i++) u.setX(i, u.getX(i) * .5 + (s > 0 ? .5 : 0));
    const front = new T.Mesh(pg, std({ map: tex.cover, normalMap: tex.cover_n, roughnessMap: tex.cover_m, metalnessMap: tex.cover_m, metalness: 1, roughness: 1, envMapIntensity: 3.2 }));
    const rear = new T.Mesh(pg, inside), edge = new T.Mesh(new T.BoxGeometry(.06, CH, .08), std({ color: '#E0AE4E', metalness: 1, roughness: .3 }));
    front.position.x = rear.position.x = -s * CW / 2; edge.position.x = -s * CW; edge.position.z = -.05; front.castShadow = true; g.add(front, rear, edge); g.position.x = s * CW; card.add(g); return g;
  });

  // t = seconds since the seal was tapped (null = closed); open = how far scroll has opened the card
  const turn = (o, a, d) => { const x = clamp((o - a) / d); return 3.05 * (x * x * (3 - 2 * x) * .5 + x * x * x * (x * (x * 6 - 15) + 10) * .5); };
  const pose = (t, tilt, open, intro = 9) => {
    // arrival: the envelope slides up onto the table, then the wax seal is stamped where the loader bloomed
    const e = 1 - Math.pow(1 - clamp(intro / 1.25), 4), f = clamp((intro - 1.1) / .45), drop = (1 - f * f * f) * 13, hit = intro > 1.55 ? Math.exp(-(intro - 1.55) * 7) * Math.sin((intro - 1.55) * 16) : 0;
    pack.position.set(0, (1 - e) * -27, (1 - e) * 5 - hit * .22); pack.rotation.set((1 - e) * -.5 + hit * .02, 0, (1 - e) * .16); pack.visible = intro > 0;
    const o = t ?? -1;
    desk.rotation.set(tilt.y * .26, tilt.x * .3, 0);
    const press = ss(0, .16, o) - ss(.16, .34, o), q = Math.max(0, o - .3), gap = ss(.2, .32, o);
    seal.forEach((m, i) => { const s = i ? 1 : -1; m.visible = q < 1.5 && f > 0; m.castShadow = q < .12; m.position.set(s * (.06 * gap + q * 2.6), -q * 1.4 - q * q * 5, .27 - press * .12 + q * 5.5 + drop); m.rotation.set(-q * 2.2, s * q * 2.4, -s * (.03 * gap + q * 1.3)); });
    top.rotation.x = -turn(o, .55, 1.25); low.rotation.x = turn(o, .8, 1.25); left.rotation.y = -turn(o, 1, 1.2); right.rotation.y = turn(o, 1.08, 1.2);
    const r = ss(1.5, 3.3, o), arc = Math.sin(r * Math.PI); card.visible = o >= 0;
    card.position.set(0, -arc * .6, mix(-6.95, 0, r)); card.rotation.set(-arc * .16 + tilt.y * .22 * r * (1 - open), arc * .1 + tilt.x * .26 * r * (1 - open), 0);
    leaf.forEach((g, i) => g.rotation.y = (i ? 1 : -1) * 2.05 * open);
  };
  return { card, desk, pose, size: [2 * CW, CH] };
};
