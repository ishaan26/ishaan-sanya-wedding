<script>
  import Scene from './Scene.svelte';
  import Petals from './Petals.svelte';
  import { court } from './scenes.js';
  let { ev } = $props();
</script>

<Scene scene={court} id="wedding" label="The wedding of Ishaan and Sanya">
  {#snippet children()}
    <div class="title">
      <p>{ev.lead}</p>
      <h2>{ev.title}</h2>
    </div>
    <Petals />
  {/snippet}
  {#snippet cover()}
    <div class="doors" aria-hidden="true">
      <div class="leaf left"></div>
      <div class="leaf right"></div>
    </div>
  {/snippet}
</Scene>

<style>
  .title {
    position: absolute; z-index: 1; left: 50%; top: calc(50% + (262 - var(--cy)) * var(--u)); translate: -50% 0;
    width: calc(760 * var(--u)); display: grid; justify-items: center; gap: calc(12 * var(--u)); text-align: center; color: var(--wine-deep);
  }
  @media (min-aspect-ratio: 1/1) { .title { top: calc(50% + (322 - var(--cy)) * var(--u)); } }
  p { font-family: var(--serif); font-size: max(1.1rem, calc(44 * var(--u))); line-height: 1.1; }
  h2 { font-family: var(--serif); font-weight: 600; font-size: calc(116 * var(--u)); line-height: 1; white-space: nowrap; }

  /* The palace doors: one picture, cut down the middle, each half hung on its outer edge. */
  .doors { position: absolute; inset: 0; z-index: 4; perspective: 1400px; pointer-events: none; visibility: hidden; }
  .leaf {
    --dw: max(100vw, 100svh * 0.4586); --dh: calc(var(--dw) / 0.4586);
    position: absolute; top: 0; bottom: 0; width: 50.05%; backface-visibility: hidden;
    background: url('/art/wedding/a/door.webp') no-repeat 0 50% / var(--dw) var(--dh);
  }
  .left { left: 0; transform-origin: 0 50%; transform: rotateY(-94deg); background-position: calc((100vw - var(--dw)) / 2) 47%; }
  .right { right: 0; transform-origin: 100% 50%; transform: rotateY(94deg); background-position: calc(-50vw + (100vw - var(--dw)) / 2) 47%; }
  @media (max-width: 760px) { .leaf { background-image: url('/art/wedding/m/door.webp'); } }

  @media (prefers-reduced-motion: no-preference) {
    .doors { visibility: visible; }
    /* Written out in full: the build tool turns a nameless `animation:` line into `animation: none`. */
    .leaf { animation-duration: 3.2s; animation-timing-function: cubic-bezier(0.6, 0, 0.3, 1); animation-fill-mode: both; animation-play-state: paused; }
    .left { animation-name: open-left; }
    .right { animation-name: open-right; }
    @keyframes open-left { 0%, 8% { transform: none; visibility: visible; } 50% { transform: rotateY(-90deg); visibility: visible; } 51%, 100% { transform: rotateY(-94deg); visibility: hidden; } }
    @keyframes open-right { 0%, 8% { transform: none; visibility: visible; } 50% { transform: rotateY(90deg); visibility: visible; } 51%, 100% { transform: rotateY(94deg); visibility: hidden; } }
    :global(.scene.in) .leaf { animation-play-state: running; }
    @supports (animation-timeline: view()) {
      .leaf { animation-duration: auto; animation-timing-function: linear; animation-play-state: running; animation-timeline: --scene; animation-range: contain 0% contain 100%; }
    }
  }
</style>
