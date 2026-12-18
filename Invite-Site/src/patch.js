// The haldi smear over the date. Rub it away, tap the line above it, or just keep scrolling: it always clears.
export const haldiPatch = async (cv, btn, root, burst, fx) => {
  const cx = cv.getContext('2d'), im = new Image, seen = new Set; let done = false, last = null, when = 0;
  im.src = URL.createObjectURL(await (await fetch('a/paste.webp')).blob()); await im.decode(); cx.drawImage(im, 0, 0, cv.width, cv.height);
  const wipe = () => { if (done) return; done = true; root.classList.add('wiped'); btn.textContent = 'Save the date'; btn.disabled = true; fx.hold(false); fx.done(); const r = cv.getBoundingClientRect(); burst(r.left + r.width / 2, r.top + r.height / 2, 15); };
  const rub = e => {
    const r = cv.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * cv.width, y = (e.clientY - r.top) / r.height * cv.height;
    cx.globalCompositeOperation = 'destination-out'; const a = last || [x, y], n = Math.ceil(Math.hypot(x - a[0], y - a[1]) / 20) || 1;
    for (let i = 1; i <= n; i++) {
      const X = a[0] + (x - a[0]) * i / n, Y = a[1] + (y - a[1]) * i / n;
      for (let j = 0; j < 7; j++) { const q = Math.random() * 6.28, d = Math.random() * 64; cx.beginPath(); cx.arc(X + Math.cos(q) * d, Y + Math.sin(q) * d, 28 + Math.random() * 30, 0, 7); cx.fill(); }
      seen.add((X / 112 | 0) + '_' + (Y / 112 | 0));
    }
    const now = performance.now(); if (last) fx.rub(Math.hypot(x - a[0], y - a[1]) / Math.max(8, now - when) / 5); when = now;
    last = [x, y]; if (seen.size > 42) wipe();
  };
  btn.onclick = wipe;
  cv.addEventListener('pointerdown', e => { cv.setPointerCapture(e.pointerId); last = null; fx.hold(true); rub(e); });
  cv.addEventListener('pointermove', e => last && rub(e));
  for (const k of ['pointerup', 'pointercancel']) cv.addEventListener(k, () => { last = null; fx.hold(false); });
  return wipe;
};
