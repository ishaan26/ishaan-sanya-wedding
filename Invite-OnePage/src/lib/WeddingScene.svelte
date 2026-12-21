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
    position: absolute; top: 0; bottom: 0; width: 50.05%; backface-visibility: hidden; overflow: hidden;
    background: url('/art/wedding/a/door.webp') no-repeat 0 50% / var(--dw) var(--dh);
  }
  .left { left: 0; transform-origin: 0 50%; transform: rotateY(-94deg); background-position: calc((100vw - var(--dw)) / 2) 47%; }
  .right { right: 0; transform-origin: 100% 50%; transform: rotateY(94deg); background-position: calc(-50vw + (100vw - var(--dw)) / 2) 47%; }
  @media (max-width: 760px) { .leaf { background-image: url('/art/wedding/m/door.webp'); } }
  /* Centre the new enamel seal on the wreath painted halfway down the door.
     Each leaf carries its own half as it opens. */
  .leaf::after {
    content: ''; position: absolute; width: calc(var(--dw) * 0.197); aspect-ratio: 1;
    top: calc(47% + var(--dh) * 0.03); left: 50vw; translate: -50% -50%;
    border-radius: 50%;
    background: url('/art/IS_logo.svg#doors') center / auto 83% no-repeat,
      radial-gradient(circle, #fff6e1 34%, #f6e6c8 62%, #d8b77c 65%, #88581e 66%, #ffe6a3 68%, #a26c2d 70%);
    box-shadow: 0 0.25vw 0.55vw #40200466;
  }
  .right::after { left: calc(100% - 50vw); }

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
