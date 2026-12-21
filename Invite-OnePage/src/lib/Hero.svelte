<script>
  // The ring of roses turns once in 48 s, easing in from rest over 4 s. It stays still when motion is reduced.
  const spin = node => {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const turn = node.animate([{ transform: 'rotate(0deg)' }, { transform: 'rotate(360deg)' }], { duration: 48000, iterations: Infinity });
    turn.playbackRate = 0;
    let raf, t0;
    const ramp = ts => {
      t0 ??= ts;
      const k = Math.min(1, (ts - t0) / 4000);
      turn.playbackRate = k * k * (3 - 2 * k);
      if (k < 1) raf = requestAnimationFrame(ramp);
    };
    raf = requestAnimationFrame(ramp);
    return () => { cancelAnimationFrame(raf); turn.cancel(); };
  };
</script>

<header class="hero">
  <div class="view">
    <picture class="bg">
      <source media="(max-width: 760px)" srcset="art/hallm.webp">
      <img src="art/hall.webp" alt="" width="3740" height="2337" fetchpriority="high" decoding="async">
    </picture>
    <div class="glow"></div>

    <div class="inner">
      <div class="wreath">
        <div class="pass"><img {@attach spin} class="ring" src="art/ring.webp" alt="" width="900" height="912" decoding="async"></div>
        <h1 class="names" aria-label="Ishaan and Sanya">
          <span aria-hidden="true">Ishaan</span>
          <span class="amp" aria-hidden="true">&amp;</span>
          <span aria-hidden="true">Sanya</span>
        </h1>
      </div>
      <div class="under">
        <p class="lead">You are invited</p>
        <p class="dates">Come celebrate with us<br>6 &amp; 9 February 2027</p>
      </div>
    </div>

    <a class="cue" href="#cocktail" aria-label="See the invitations">
      <svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path d="M5 9l7 7 7-7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" /></svg>
    </a>
  </div>
</header>

<style>
  .hero { position: relative; }
  .view { position: relative; height: 100svh; display: grid; place-items: center; overflow: hidden; overflow: clip; isolation: isolate; }
  .bg, .bg img { position: absolute; inset: 0; width: 100%; height: 100%; max-width: none; }
  .bg { z-index: -2; transform-origin: 50% 52%; }
  .bg img { object-fit: cover; object-position: 50% 62%; }
  /* Pale light behind the writing only, so the garden keeps its colour. */
  .glow { position: absolute; inset: 0; z-index: -1; background:
    radial-gradient(ellipse 46% 25% at 50% 40%, rgb(253 247 238 / 0.9) 40%, rgb(253 247 238 / 0) 100%),
    radial-gradient(ellipse 80% 21% at 50% 76%, rgb(251 244 233 / 0.95) 35%, rgb(251 244 233 / 0) 100%); }

  .inner { display: grid; justify-items: center; gap: clamp(1rem, 3svh, 1.9rem); padding: 0 1.5rem 3.4rem; text-align: center; }
  .wreath { position: relative; width: min(92vw, 56svh, 600px); aspect-ratio: 900 / 912; container-type: inline-size; }
  .pass { position: absolute; inset: 0; }
  .ring { width: 100%; height: 100%; will-change: transform; }
  .names {
    position: absolute; inset: 0; display: grid; align-content: center; justify-items: center;
    font-family: var(--serif); font-weight: 600; font-size: 14.6cqw; line-height: 0.92; color: var(--wine-deep);
  }
  .amp { font-size: 11cqw; line-height: 1; color: var(--gold); }
  .under { display: grid; gap: 0.5rem; justify-items: center; color: var(--wine-deep); }
  .lead { font-family: var(--serif); font-size: clamp(2.2rem, 9vw, 3.2rem); line-height: 1; }
  .dates { font-size: 1.1rem; line-height: 1.4; }

  .cue { position: absolute; bottom: max(0.7rem, env(safe-area-inset-bottom)); left: 50%; width: 48px; height: 48px; margin-left: -24px; display: grid; place-items: center; color: var(--wine); }
  .cue svg { animation: nod 2.6s var(--ease) infinite; }
  @keyframes nod { 0%, 100% { transform: translateY(-3px); } 50% { transform: translateY(5px); } }

  @media (min-width: 761px) {
    .bg img { object-position: 50% 58%; }
    .glow { background:
      radial-gradient(ellipse 21% 32% at 50% 39%, rgb(253 247 238 / 0.9) 40%, rgb(253 247 238 / 0) 100%),
      radial-gradient(ellipse 32% 23% at 50% 81%, rgb(251 244 233 / 0.95) 30%, rgb(251 244 233 / 0) 100%); }
  }

  /* A phone held sideways: the ring and the words stand side by side. */
  @media (max-height: 480px) and (min-width: 560px) {
    .inner { grid-auto-flow: column; align-items: center; gap: 2.4rem; padding: 0 1rem; }
    .wreath { width: min(80svh, 44vw); }
    .lead { font-size: 2.3rem; }
    .cue { display: none; }
    .glow { background: radial-gradient(ellipse 62% 70% at 50% 50%, rgb(251 244 233 / 0.88) 45%, rgb(251 244 233 / 0) 100%); }
  }

  /* Scrolling walks through the ring of roses, into the garden. */
  @media (prefers-reduced-motion: no-preference) {
    @supports (animation-timeline: view()) {
      .hero { height: 170svh; view-timeline: --hero block; }
      .view { position: sticky; top: 0; }
      /* Written out in full: the build tool turns a nameless `animation:` line into `animation: none`. */
      .pass, .bg, .names, .under, .cue, .glow { animation-duration: auto; animation-timing-function: linear; animation-fill-mode: both; animation-timeline: --hero; animation-range: contain 0% contain 100%; }
      .pass { animation-name: through; }
      .bg { animation-name: closer; }
      .names { animation-name: names; }
      .under, .cue, .glow { animation-name: leave; }
      @keyframes through { from { transform: none; } 85%, to { transform: scale(5.6); } }
      @keyframes closer { from { transform: none; } to { transform: scale(1.5); } }
      @keyframes names { 0% { opacity: 1; transform: none; } 45%, 100% { opacity: 0; transform: scale(1.9); } }
      @keyframes leave { 0% { opacity: 1; } 28%, 100% { opacity: 0; visibility: hidden; } }
    }
  }
  @media (prefers-reduced-motion: reduce) { .cue svg { animation: none; } }
</style>
