<script>
  import Countdown from './Countdown.svelte';
  import { reveal } from './reveal.js';

  let { wedding } = $props();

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
  <picture class="bg">
    <source media="(max-width: 760px)" srcset="art/hallm.webp">
    <img src="art/hall.webp" alt="" width="3740" height="2337" fetchpriority="high" decoding="async">
  </picture>
  <div class="veil"></div>

  <div class="inner">
    <p class="eyebrow" {@attach reveal(100)}>You are invited</p>

    <div class="wreath" {@attach reveal(250)}>
      <img {@attach spin} class="ring" src="art/ring.webp" alt="" width="900" height="912" decoding="async">
      <h1 class="names" aria-label="Ishaan and Sanya">
        <span aria-hidden="true">Ishaan</span>
        <span class="amp" aria-hidden="true">&amp;</span>
        <span aria-hidden="true">Sanya</span>
      </h1>
    </div>

    <div class="under" {@attach reveal(550)}>
      <p class="lead">Come celebrate with us</p>
      <p class="dates">6 &amp; 9 February 2027</p>
    </div>

    <div class="count" {@attach reveal(750)}>
      <Countdown to={wedding.t0} until={wedding.t1} />
    </div>
  </div>

  <a class="cue" href="#cocktail" aria-label="See the invitations">
    <span class="line"></span>
  </a>
</header>

<style>
  .hero { position: relative; min-height: 100svh; display: grid; place-items: center; overflow: hidden; isolation: isolate; }
  .bg, .bg img { position: absolute; inset: 0; width: 100%; height: 100%; }
  .bg { z-index: -2; }
  .bg img { object-fit: cover; object-position: 50% 62%; }
  /* A pale glow behind the writing, and a soft fade into the page below. */
  .veil {
    position: absolute; inset: 0; z-index: -1;
    background:
      linear-gradient(to bottom, rgb(251 244 233 / 0.35) 0%, rgb(251 244 233 / 0) 22%, rgb(251 244 233 / 0.55) 62%, var(--ivory) 100%),
      radial-gradient(ellipse 60% 42% at 50% 40%, rgb(251 244 233 / 0.82), rgb(251 244 233 / 0) 100%);
  }

  .inner { position: relative; z-index: 1; display: grid; justify-items: center; gap: clamp(0.9rem, 2.6svh, 1.5rem); padding: 2.2rem 1.5rem 5.5rem; text-align: center; }
  .eyebrow, .dates { font-size: 0.74rem; letter-spacing: 0.34em; text-transform: uppercase; color: var(--gold-text); }
  .dates { color: var(--wine); font-size: 0.82rem; letter-spacing: 0.28em; }

  .wreath { position: relative; width: min(86vw, 52svh, 500px); aspect-ratio: 900 / 912; container-type: inline-size; }
  .ring { position: absolute; inset: 0; width: 100%; height: 100%; will-change: transform; filter: drop-shadow(0 14px 22px rgb(80 30 40 / 0.18)); }
  .names {
    position: absolute; inset: 0; display: grid; align-content: center; justify-items: center;
    font-family: var(--serif); font-weight: 600; font-size: 14cqw; line-height: 0.95; color: var(--wine-deep);
  }
  .names .amp { font-size: 10cqw; line-height: 1.1; color: var(--gold); }

  .lead { font-family: var(--serif); font-size: clamp(1.6rem, 5.4vw, 2.1rem); color: var(--wine-deep); line-height: 1.15; }
  .under { display: grid; gap: 0.45rem; justify-items: center; }
  .count { margin-top: 0.4rem; }

  .cue { position: absolute; bottom: 1.2rem; left: 50%; width: 44px; height: 54px; translate: -50% 0; display: grid; place-items: center; }
  .line { width: 1px; height: 30px; background: linear-gradient(var(--gold), transparent); transform-origin: top; animation: drip 2.8s var(--ease) infinite; }
  @keyframes drip { 0% { transform: scaleY(0); opacity: 0; } 35% { opacity: 1; } 70% { transform: scaleY(1); opacity: 1; } 100% { transform: scaleY(1); opacity: 0; } }

  @media (min-width: 761px) {
    .bg img { object-position: 50% 58%; }
    .veil { background:
      linear-gradient(to bottom, rgb(251 244 233 / 0.3) 0%, rgb(251 244 233 / 0) 24%, rgb(251 244 233 / 0.35) 70%, var(--ivory) 100%),
      radial-gradient(ellipse 34% 52% at 50% 44%, rgb(251 244 233 / 0.78), rgb(251 244 233 / 0) 100%); }
  }
  @media (max-height: 640px) { .wreath { width: min(70vw, 62svh); } }
  @media (prefers-reduced-motion: reduce) { .line { animation: none; opacity: 0.8; transform: none; } }
</style>
