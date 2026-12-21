// Each canvas only covers its own reflection or spray. Keep the water clock
// independent of the scroll timeline, including when the reveal runs backwards.
export function waterCanvas(canvas, draw, source) {
  const ctx = canvas.getContext('2d');
  if (!ctx) return;
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  let frame, visible = false, last = 0;

  function paint(now) {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    draw(ctx, now / 1000);
    last = now;
  }

  function tick(now) {
    if (now - last >= 1000 / 30 - 1) paint(now);
    frame = requestAnimationFrame(tick);
  }

  function update() {
    cancelAnimationFrame(frame);
    if (!visible || document.hidden || !canvas.width || !canvas.height) return;
    paint(performance.now());
    if (!still.matches) frame = requestAnimationFrame(tick);
  }

  const view = new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    update();
  });
  const size = new ResizeObserver(([{ contentRect }]) => {
    const dpr = Math.min(devicePixelRatio, 2, 1000 / contentRect.width);
    canvas.width = Math.round(contentRect.width * dpr);
    canvas.height = Math.round(contentRect.height * dpr);
    update();
  });
  view.observe(canvas);
  size.observe(canvas);
  source?.addEventListener('load', update);
  still.addEventListener('change', update);
  document.addEventListener('visibilitychange', update);
  return () => {
    cancelAnimationFrame(frame);
    view.disconnect();
    size.disconnect();
    source?.removeEventListener('load', update);
    still.removeEventListener('change', update);
    document.removeEventListener('visibilitychange', update);
  };
}

// Sample the reflected scene in horizontal strips. Short cross-waves break
// up the longer swells and their displacement grows towards the camera.
export function reflect(ctx, source, time, waterline, top = 0) {
  const { width, height } = ctx.canvas;
  const sw = source.naturalWidth || source.width;
  const sh = source.naturalHeight || source.height;
  const scale = sw / width;
  const step = Math.max(1, Math.round(width / 360));
  for (let y = 0; y < height - top; y += step) {
    const d = y / width;
    const phase = 380 * Math.log1p(d);
    const swell = Math.sin(phase - time * 2.1) + 0.45 * Math.sin(phase * 2.37 + time * 3);
    const chop = Math.sin(phase * 0.67 + time * 2.4) * Math.cos(phase * 3.23 - time);
    const shift = width * (0.003 + d * 0.08);
    const sy = waterline * sh - scale * (y + shift * (swell + chop) + step);
    ctx.globalAlpha = (top ? 0.52 : 0.7) + 0.055 * swell + 0.14 * chop;
    ctx.drawImage(source, 0, sy, sw, step * scale * 1.8, shift * (chop - swell * 0.3), top + y, width, step);
  }
  ctx.globalAlpha = 1;
}
