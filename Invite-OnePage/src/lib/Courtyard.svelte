<script>
  import Fountain from './Fountain.svelte';
  import Petals from './Petals.svelte';
  import { waterCanvas, reflect } from './water.js';

  let { lettering, children } = $props();
  let pavilion = $state();

  function mirror(canvas) {
    if (!pavilion) return;
    return waterCanvas(canvas, (ctx, time) => {
      if (!pavilion.naturalWidth) return;
      // The centre of the curved lowest step touches the pool at 98.5%.
      reflect(ctx, pavilion, time, 0.985);
    }, pavilion);
  }
</script>

<div class="court">
  <div class="pool" aria-hidden="true">
    <picture>
      <source media="(max-aspect-ratio: 9/10)" srcset="art/courtyard-mobile.webp">
      <img src="art/courtyard.webp" alt="" fetchpriority="low" decoding="async">
    </picture>
    <div class="jet left"><Fountain /></div>
    <div class="jet right"><Fountain /></div>
    <Petals floating />
  </div>

  <div class="breeze"><Petals courtyard /></div>

  <div class="stage">
    <div class="pavilion" aria-hidden="true">
      <img bind:this={pavilion} src="art/pavilion.webp" alt="" width="1254" height="1254" decoding="async">
      <canvas {@attach mirror}></canvas>
      <div class="inscription">{@render lettering()}</div>
    </div>
    {@render children()}
  </div>
</div>

<style>
  .court {
    position: relative; grid-row: 4; width: 100%; height: 100%; overflow: clip;
    pointer-events: none; background: var(--cream);
  }
  .pool, picture, .breeze, .stage { position: absolute; inset: 0; }
  picture img { width: 100%; height: 100%; filter: saturate(0.88); }
  .pavilion {
    position: absolute; left: 50%; top: var(--stage-center); translate: -50% -61%;
    width: var(--stage-size); aspect-ratio: 1;
  }
  .pavilion img {
    position: relative; width: 100%; z-index: 1;
    filter: drop-shadow(1px 3px 2px rgb(49 32 20 / 0.55));
  }
  /* The broad cast shadow falls away from the sun. The narrow one seals the step to the water. */
  .pavilion::before {
    content: ''; position: absolute; inset: 92% -9% -6% -2%;
    background: radial-gradient(closest-side, rgb(30 32 30 / 0.65) 25%, transparent);
  }
  .pavilion canvas {
    position: absolute; top: 98%; width: 100%; left: 0; height: 68%;
    mask-image: linear-gradient(black, rgb(0 0 0 / 0.68) 32%, transparent);
    filter: blur(0.6px);
  }
  .inscription {
    position: absolute; z-index: 1; inset: 22% 0 0; font-size: calc(var(--stage-size) * 0.13);
    color: var(--ivory); text-shadow: 0 2px 4px var(--wine-deep);
  }
  .jet {
    position: absolute; width: min(29vw, 39svh); aspect-ratio: 1 / 1.3;
    top: 73%; translate: -50% -67%;
  }
  .left { left: 19%; }
  .right { left: 81%; }
  .breeze { isolation: isolate; }
  @media (max-aspect-ratio: 9/10) {
    .jet { width: min(41vw, 25svh); top: 72%; }
    .left { left: 15%; }
    .right { left: 85%; }
  }

  @media (prefers-reduced-motion: no-preference) {
    @supports (animation-timeline: view()) {
      .court {
        position: absolute; inset: 0; grid-row: auto; z-index: -1;
        animation-name: open, dawn; animation-timing-function: var(--approach), ease-in-out;
        animation-duration: auto; animation-fill-mode: both;
        animation-timeline: --hero; animation-range: contain 0% contain 100%;
      }
      /* Advance the same camera distance at two depths. The water, jets and
         splash reflections share one plane, with the pavilion just beyond. */
      .pool, .stage {
        transform-origin: 50% var(--stage-center);
        animation-name: advance; animation-timing-function: cubic-bezier(0.35, 0, 0.55, 1);
        animation-duration: auto; animation-fill-mode: both;
        animation-timeline: --hero; animation-range: contain 32% contain 100%;
      }
      .pool { --start: 0; }
      .stage { --start: calc(-1 * var(--travel)); }
      @keyframes advance {
        from { transform: perspective(100svh) translateZ(calc(var(--start) * 100svh)); }
        to { transform: perspective(100svh) translateZ(calc((var(--start) + var(--travel)) * 100svh)); }
      }

      .jet { width: min(24vw, 33svh); top: 68%; }
      .left { left: 25%; }
      .right { left: 75%; }
      @media (max-aspect-ratio: 9/10) {
        .jet { width: min(33vw, 21svh); top: 67%; }
        .left { left: 22%; }
        .right { left: 78%; }
      }
      @keyframes open {
        0% { clip-path: circle(calc(var(--size) * 0.38) at 50% var(--stage-center)); }
        80% { clip-path: circle(calc(var(--size) * 2.66) at 50% var(--stage-center)); }
        90%, 100% { clip-path: circle(120vmax at 50% var(--stage-center)); }
      }
      @keyframes dawn {
        0%, 23% { display: none; opacity: 0; }
        24% { display: block; opacity: 0; }
        32%, 100% { opacity: 1; }
      }
    }
  }
</style>
