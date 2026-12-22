// Attachment: marks an element with "in" the first time a good part of it is on screen.
// Only used by browsers that cannot tie an animation to the scroll: there the scene plays once, by itself.
export const arrive = node => {
  if (CSS.supports('animation-timeline: view()') || !('IntersectionObserver' in window)) { node.classList.add('in'); return; }
  const io = new IntersectionObserver(([e]) => {
    if (e.isIntersecting) { node.classList.add('in'); io.disconnect(); }
  }, { threshold: 0.45 });
  io.observe(node);
  return () => io.disconnect();
};

// Someone moving through the page by keyboard can reach a scene's buttons before its last picture: go to the end of it.
export const reveal = e => { if (e.target.matches(':focus-visible')) e.currentTarget.closest('section').scrollIntoView({ block: 'end' }); };
