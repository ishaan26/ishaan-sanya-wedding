// Attachment: turns the picture of the garland into a soft one. Its flowers are cut into short lengths and threaded
// round a loop that hangs from the top and bends as one smooth piece, more the lower it goes. It drifts a little,
// gives when the scrolling starts or stops, and a finger or a mouse can set it swinging.
// Until that works, and with reduced motion, the still picture stays.

// Where things are in garland.webp: the middle of the ring, its radius, half the width of its flowers, and its tassel.
const CX = 449, CY = 408, R = 349, HALF = 52, TASSEL = { x: 395, y: 787, w: 108, h: 105, top: 449 };
const N = 56;          // lengths of flowers round the string
const EDGE = .1;       // room to swing, each side, as a share of the picture

export const sway = img => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;
  const canvas = document.createElement('canvas'), ctx = canvas.getContext('2d'), hands = img.parentElement;
  if (!ctx) return;
  canvas.width = canvas.height = 1; // square from the start: draw() leaves a canvas of about the right width alone, and a new one is 300 x 150
  canvas.setAttribute('aria-hidden', 'true');
  Object.assign(canvas.style, { position: 'absolute', left: `${-EDGE * 100}%`, top: `${-EDGE * 100}%`, width: `${100 + EDGE * 200}%`, aspectRatio: '1', pointerEvents: 'none' });

  // At rest it hangs as a garland does: gathered in towards the top, full at the bottom.
  const nodes = Array.from({ length: N }, (_, i) => {
    const a = i / N * 2 * Math.PI, depth = (1 - Math.cos(a)) / 2;
    const x = CX + R * 1.03 * Math.sin(a) * (.64 + .36 * depth), y = CY - R * Math.cos(a);
    return { a, hx: x, hy: y, x, y, bend: depth ** 1.5 };
  });
  const low = nodes[N / 2];
  // Only three things move, each slow and well damped: the swing to the side, the give downwards, and the tassel.
  const side = { at: 0, v: 0 }, down = { at: 0, v: 0 }, tail = { at: 0, v: 0 };

  let pieces, gone = false, frame = 0, then = 0, at = scrollY, speed = 0, seen = false, hand = null;

  // Each length, straightened so that it lies along the string.
  const cut = () => nodes.map(n => {
    const piece = document.createElement('canvas'), c = piece.getContext('2d');
    piece.width = Math.ceil(2 * Math.PI * (R + HALF) / N) + 4; piece.height = HALF * 2;
    c.translate(piece.width / 2, HALF); c.rotate(-n.a);
    c.drawImage(img, -(CX + R * Math.sin(n.a)), -(CY - R * Math.cos(n.a)), 900, 900);
    return piece;
  });

  const spring = (s, stiff, damp, force, most, dt) => {
    s.v += (force - stiff * s.at - damp * s.v) * dt;
    s.at = Math.max(-most, Math.min(most, s.at + s.v * dt));
  };
  const move = (dt, t, jolt) => {
    side.v += jolt * .04; down.v += jolt * .08;
    spring(side, 5, 2.2, .06 * Math.sin(t * .8), .06, dt); // shares of the radius
    spring(down, 30, 7, 0, .025, dt);
    spring(tail, 12, 1.8, -side.v * 6, .3, dt);            // radians
    nodes.forEach(n => { n.x = n.hx + R * side.at * n.bend; n.y = n.hy + R * down.at * n.bend; });
  };

  const draw = () => {
    const size = Math.min(1500, Math.round(img.clientWidth * (1 + 2 * EDGE) * Math.min(2, devicePixelRatio)));
    if (Math.abs(size - canvas.width) > size * .03) canvas.width = canvas.height = size;
    const k = canvas.width / (900 * (1 + 2 * EDGE)), edge = 900 * EDGE;
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, canvas.width, canvas.height);
    const place = (x, y, turn) => { ctx.setTransform(k, 0, 0, k, (x + edge) * k, (y + edge) * k); ctx.rotate(turn); };
    place(low.x, low.y, tail.at);
    ctx.drawImage(img, TASSEL.x, TASSEL.y, TASSEL.w, TASSEL.h, TASSEL.x - TASSEL.top, TASSEL.y - CY - R, TASSEL.w, TASSEL.h);
    nodes.forEach((n, i) => {
      const before = nodes[(i + N - 1) % N], after = nodes[(i + 1) % N];
      place(n.x, n.y, Math.atan2(after.y - before.y, after.x - before.x));
      ctx.drawImage(pieces[i], -pieces[i].width / 2, -HALF);
    });
  };

  const step = now => {
    const dt = Math.min(1 / 30, (now - then) / 1000 || 1 / 60);
    // How much the scrolling has just sped up or slowed, evened out so that the steps of a mouse wheel do not show.
    const fast = Math.max(-3, Math.min(3, (scrollY - at) / innerHeight / dt)), was = speed;
    speed += (fast - speed) * (1 - Math.exp(-dt / .25));
    const jolt = speed - was;
    at = scrollY; then = now;
    move(dt, now / 1000, jolt);
    draw();
    frame = requestAnimationFrame(step);
  };
  const run = () => {
    cancelAnimationFrame(frame);
    if (!seen || !pieces) return;
    at = scrollY; speed = 0; then = performance.now();
    frame = requestAnimationFrame(step);
  };

  // Loaded is not yet drawable: until it is decoded, Safari cuts empty pieces from it and the garland is gone.
  const ready = async () => {
    await img.decode().catch(() => {});
    if (pieces || gone || !img.naturalWidth) return;
    pieces = cut();
    img.after(canvas);
    img.style.opacity = 0;
    run();
  };
  img.addEventListener('load', ready);
  if (img.complete) ready();

  // Brushing across it sets it swinging, gently.
  const push = e => {
    const x = e.clientX / img.clientWidth;
    if (e.type === 'pointermove' && hand !== null) side.v += Math.max(-.1, Math.min(.1, x - hand)) * .5;
    if (e.type === 'pointerdown') side.v += x * img.clientWidth < img.getBoundingClientRect().x + img.clientWidth / 2 ? .08 : -.08;
    hand = x;
  };
  const leave = () => hand = null;
  hands.addEventListener('pointerdown', push);
  hands.addEventListener('pointermove', push);
  hands.addEventListener('pointerleave', leave);

  // It only moves while it can be seen.
  const io = new IntersectionObserver(([e]) => { seen = e.isIntersecting; run(); });
  io.observe(hands);

  return () => {
    gone = true;
    cancelAnimationFrame(frame); io.disconnect(); canvas.remove(); img.style.opacity = '';
    img.removeEventListener('load', ready);
    hands.removeEventListener('pointerdown', push); hands.removeEventListener('pointermove', push); hands.removeEventListener('pointerleave', leave);
  };
};
