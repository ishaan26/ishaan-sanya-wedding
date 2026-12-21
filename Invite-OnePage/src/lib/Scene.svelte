<script>
  import { EYE } from './scenes.js';
  import { arrive } from './arrive.js';

  // One full-screen scene that stays put while the guest scrolls, and walks its camera forward.
  let { scene, id, label, cover, children } = $props();
  const near = (d, z) => (d / (d - z)).toFixed(4);
  // Where a mirrored neighbour goes: the picture is turned over at the left (-180) or right (1260) edge of the drawing.
  const flip = (edge, x, w) => `${((2 * edge - 2 * x - w) / w * 100).toFixed(3)}%`;
</script>

<section class={['scene', scene.dir]} {id} aria-label={label} {@attach arrive}>
  <div class="stage">
    {#each scene.layers as { r: [x, y, w, h], ...l } (l.n)}
      <div
        class={['layer', l.n, 'twinkle' in l && 'twinkle']}
        style:--x={x - 540} style:--y={y} style:--w={w} style:--h={h}
        style:--ox={EYE[0] - x} style:--oy={EYE[1] - y}
        style:--s0={near(l.d, scene.from)} style:--s1={near(l.d, scene.to)}
        style:clip-path={l.top ? `inset(${l.top}% -200% 0)` : null}
        style:--before={flip(-180, x, w)} style:--after={flip(1260, x, w)}
        style:--late={l.twinkle != null ? `${l.twinkle}s` : null}
      >
        {#each l.row ? ['', 'before', 'after'] : [''] as side (side)}
          <picture class={side}>
            <source media="(max-width: 760px)" srcset="art/{scene.dir}/m/{l.n}.webp">
            <img src="art/{scene.dir}/a/{l.n}.webp" alt="" loading="lazy" decoding="async">
          </picture>
        {/each}
      </div>
    {/each}
    {@render children()}
    {@render cover()}
  </div>
</section>

<style>
  /* Lengths are in drawing units, times --u. Phones fit the drawing's height; wider screens crop in to the arch. */
  .stage {
    --u: max(100svh / 1920, 100vw / 4200, min(100vw / 1000, 100svh / 1560));
    --cy: 960;
    position: relative; height: 100svh; overflow: hidden; overflow: clip; isolation: isolate;
  }
  @media (min-aspect-ratio: 1/1) { .stage { --cy: 1000; } }
  .cocktail .stage { background: linear-gradient(#e8bdac 55%, #f7dac9 60%); }
  .wedding .stage { background: linear-gradient(#e2cfb6, #eee1cf 58%, #ead2b2 62%); }

  .layer {
    position: absolute;
    left: calc(50% + var(--x) * var(--u)); top: calc(50% + (var(--y) - var(--cy)) * var(--u));
    width: calc(var(--w) * var(--u)); height: calc(var(--h) * var(--u));
    transform-origin: calc(var(--ox) * var(--u)) calc(var(--oy) * var(--u));
    transform: scale(var(--s1));
  }
  .layer picture, .layer img { position: absolute; inset: 0; width: 100%; height: 100%; max-width: none; }
  /* The arch wall carries on to both sides as a row of arches. Each neighbour is a mirror image, so the joins do not show. */
  .before { translate: calc(var(--before) + 1px) 0; scale: -1 1; }
  .after { translate: calc(var(--after) - 1px) 0; scale: -1 1; }
  @media (max-aspect-ratio: 1/1) { .before, .after { display: none; } } /* off screen on phones */
  .twinkle img { animation: twinkle 4.2s var(--late) ease-in-out infinite both; }
  @keyframes twinkle { 0%, 60%, 100% { opacity: 0; transform: scale(0.4) rotate(-20deg); } 75% { opacity: 1; transform: none; } }

  @media (prefers-reduced-motion: no-preference) {
    .layer { animation: walk 4s var(--ease) both paused; }
    @keyframes walk { from { transform: scale(var(--s0)); } to { transform: scale(var(--s1)); } }
    .scene:global(.in) .layer { animation-play-state: running; }

    /* Where the browser can tie motion to the scroll itself, the scene is held on screen and the guest walks it. */
    @supports (animation-timeline: view()) {
      /* Anchor links land with the curtains and doors already open. */
      .scene { height: 300svh; scroll-margin-top: -150svh; view-timeline: --scene block; }
      .stage { position: sticky; top: 0; }
      .layer { animation: walk linear both; animation-timeline: --scene; animation-range: contain 0% contain 100%; }
    }
  }
  @media (prefers-reduced-motion: reduce) { .twinkle img { animation: none; } }
</style>
