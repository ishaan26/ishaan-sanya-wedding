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
export const reveal = e => { if (e.target.matches(':focus-visible')) e.currentTarget.closest('.scene').querySelector('.spot').scrollIntoView(); };

// The link on the cover: an unhurried way through the garden to the invitation. Any touch, wheel or key takes over from it.
export const travel = e => {
  if (!scrolls || e.metaKey || e.ctrlKey || e.shiftKey || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const from = scrollY, way = document.querySelector(e.currentTarget.hash).getBoundingClientRect().top;
  e.preventDefault();
  let t0, going = true;
  const stop = () => { going = false; hands.forEach(h => removeEventListener(h, stop)); };
  const hands = ['wheel', 'touchstart', 'pointerdown', 'keydown'];
  hands.forEach(h => addEventListener(h, stop, { passive: true }));
  requestAnimationFrame(function step(now) {
    if (!going) return;
    const k = Math.min(1, (now - (t0 ??= now)) / 5000);
    scrollTo({ top: from + way * (1 - Math.cos(Math.PI * k)) / 2, behavior: 'instant' });
    if (k < 1) requestAnimationFrame(step); else stop();
  });
};
