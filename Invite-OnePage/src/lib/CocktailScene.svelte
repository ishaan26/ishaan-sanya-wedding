<script>
  import Scene from './Scene.svelte';
  import { salon } from './scenes.js';
  let { ev } = $props();
</script>

<Scene scene={salon} id="cocktail" label={ev.title}>
  {#snippet children()}
    <div class="title">
      <p>{ev.lead}</p>
      <h2>{ev.title}</h2>
    </div>
  {/snippet}
  {#snippet cover()}
    <div class="drape left"><img src="art/cocktail/a/velvet.webp" alt="" loading="lazy" decoding="async"></div>
    <div class="drape right"><img src="art/cocktail/a/velvet.webp" alt="" loading="lazy" decoding="async"></div>
    <!-- The same words in cream on the closed velvet. They fade as the curtains start to move, and the real title is behind. -->
    <div class="title on-velvet" aria-hidden="true">
      <p>{ev.lead}</p>
      <p class="big">{ev.title}</p>
    </div>
  {/snippet}
</Scene>

<style>
  /* Two velvet curtains. They gather towards the sides, so the folds bunch up as real cloth does. */
  .drape { position: absolute; top: 0; bottom: 0; width: 50.4%; overflow: hidden; z-index: 2; background: var(--wine); filter: drop-shadow(0 10px 18px rgb(60 8 24 / 0.45)); }
  .left { left: 0; transform-origin: 0 0; transform: scaleX(0.24); border-bottom-right-radius: 100% 92%; }
  .right { right: 0; transform-origin: 100% 0; transform: scaleX(0.24); border-bottom-left-radius: 100% 92%; }
  .drape img { width: 100%; height: 100%; max-width: none; object-fit: fill; }
  .right img { transform: scaleX(-1); }

  .title {
    position: absolute; z-index: 1; left: 50%; top: calc(50% + (400 - var(--cy)) * var(--u)); translate: -50% 0;
    width: calc(700 * var(--u)); display: grid; justify-items: center; gap: calc(14 * var(--u)); text-align: center; color: var(--wine-deep);
  }
  p { font-family: var(--serif); font-size: max(1.15rem, calc(46 * var(--u))); line-height: 1.1; }
  h2, .big { font-family: var(--serif); font-weight: 600; font-size: calc(104 * var(--u)); line-height: 0.98; text-wrap: balance; }

  .on-velvet { z-index: 3; color: var(--cream); opacity: 0; }

  @media (prefers-reduced-motion: no-preference) {
    /* Written out in full: the build tool turns a nameless `animation:` line into `animation: none`. */
    .drape, .on-velvet { animation-duration: 3.4s; animation-timing-function: var(--ease); animation-fill-mode: both; animation-play-state: paused; }
    .left { animation-name: part-left; }
    .right { animation-name: part-right; }
    .on-velvet { animation-name: fade; }
    @keyframes part-left { 0%, 18% { transform: scaleX(1); border-bottom-right-radius: 0 0; } 72%, 100% { transform: scaleX(0.24); border-bottom-right-radius: 100% 92%; } }
    @keyframes part-right { 0%, 18% { transform: scaleX(1); border-bottom-left-radius: 0 0; } 72%, 100% { transform: scaleX(0.24); border-bottom-left-radius: 100% 92%; } }
    @keyframes fade { 0%, 12% { opacity: 1; } 20%, 100% { opacity: 0; } }
    :global(.scene.in) :is(.drape, .on-velvet) { animation-play-state: running; }
    @supports (animation-timeline: view()) {
      .drape, .on-velvet { animation-duration: auto; animation-timing-function: linear; animation-play-state: running; animation-timeline: --scene; animation-range: contain 0% contain 100%; }
    }
  }
</style>
