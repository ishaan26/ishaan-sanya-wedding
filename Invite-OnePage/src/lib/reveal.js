// Attachment: fades an element up once, the first time it scrolls into view. Nothing is worked out per scroll step.
// Use as {@attach reveal()} or {@attach reveal(200)} (the number is a delay in milliseconds).
export const reveal = (delay = 0) => node => {
  node.classList.add('reveal');
  node.style.setProperty('--delay', delay + 'ms');
  if (!('IntersectionObserver' in window)) { node.classList.add('in'); return; }
  const io = new IntersectionObserver(([e]) => {
    if (e.isIntersecting) { node.classList.add('in'); io.disconnect(); }
  }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
  io.observe(node);
  return () => io.disconnect();
};
