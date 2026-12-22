const scrolls = CSS.supports('animation-timeline: view()');

// Attachment: marks an element with "in" the first time a good part of it is on screen.
// Only used by browsers that cannot tie an animation to the scroll: there the scene plays once, by itself.
export const arrive = node => {
  if (scrolls || !('IntersectionObserver' in window)) { node.classList.add('in'); return; }
  const io = new IntersectionObserver(([e]) => {
    if (e.isIntersecting) { node.classList.add('in'); io.disconnect(); }
  }, { threshold: 0.45 });
  io.observe(node);
  return () => io.disconnect();
};

// Someone moving through the page by keyboard can reach a scene's buttons before they are on screen: go to where they are.
// A frame later, because Safari's own scroll to the focused link comes after this event and would cancel ours.
export const reveal = e => {
  if (!e.target.matches(':focus-visible')) return;
  const spot = e.currentTarget.closest('.scene').querySelector('.spot');
  requestAnimationFrame(() => spot.scrollIntoView());
};

// Too far to glide: the place opens over this one, in a circle from the link (app.css). Where the browser cannot do that,
// it is a plain jump.
const leap = async (link, to, hash) => {
  const go = () => { scrollTo({ top: scrollY + to.getBoundingClientRect().top, behavior: 'instant' }); location.assign(hash); };
  if (!document.startViewTransition) return go();
  // Fetch its pictures first, so the circle does not open on an empty hall. A slow connection is not kept waiting.
  const pictures = [...to.closest('.scene').querySelectorAll('img')];
  pictures.forEach(img => { img.loading = 'eager'; });
  await Promise.race([Promise.allSettled(pictures.map(img => img.decode())), new Promise(done => setTimeout(done, 800))]);
  const box = link.getBoundingClientRect(), x = box.left + box.width / 2, y = box.top + box.height / 2;
  const r = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
  for (const [name, px] of Object.entries({ x, y, r })) document.documentElement.style.setProperty(`--leap-${name}`, `${px}px`);
  document.startViewTransition(go);
};

// Every link to a place further down: an unhurried glide there, so each scene on the way can be seen.
// Any touch, wheel or key takes over from it.
export const travel = e => {
  if (e.metaKey || e.ctrlKey || e.shiftKey || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const link = e.currentTarget, { hash } = link, to = document.querySelector(hash);
  const from = scrollY, way = to.getBoundingClientRect().top, screens = Math.abs(way) / innerHeight;
  e.preventDefault();
  if (screens > 5) return leap(link, to, hash);
  const time = Math.max(5000, screens * 1600); // about 1.6s a screen
  let t0, going = true;
  const hands = ['wheel', 'touchstart', 'pointerdown', 'keydown'];
  const stop = () => { going = false; hands.forEach(h => removeEventListener(h, stop)); };
  hands.forEach(h => addEventListener(h, stop, { passive: true }));
  requestAnimationFrame(function step(now) {
    if (!going) return;
    const k = Math.min(1, (now - (t0 ??= now)) / time);
    scrollTo({ top: from + way * (1 - Math.cos(Math.PI * k)) / 2, behavior: 'instant' });
    if (k < 1) return requestAnimationFrame(step);
    stop();
    location.assign(hash); // as a plain link would: the address, and where Tab goes next
  });
};
