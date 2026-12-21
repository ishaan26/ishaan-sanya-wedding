<script>
  import Scene from './Scene.svelte';
  let { ev } = $props();
</script>

<Scene id="cocktail" label={ev.title}>
  {#snippet children()}
    <picture class="palace">
      <source media="(max-aspect-ratio: 4/5)" srcset="art/cocktail/m/palace.webp">
      <img src="art/cocktail/a/palace.webp" alt="" loading="lazy" decoding="async">
    </picture>
    <div class="title">
      <p>{ev.lead}</p>
      <h2>{ev.title}</h2>
    </div>
    <div class="rings" aria-hidden="true">
      <img src="art/cocktail/pair.webp" alt="" width="1120" height="1120" loading="lazy" decoding="async">
      <img class="glint stone" src="art/cocktail/a/gl0.webp" alt="" loading="lazy" decoding="async">
      <img class="glint band" src="art/cocktail/a/gl1.webp" alt="" loading="lazy" decoding="async">
    </div>
  {/snippet}
  {#snippet cover()}
    <div class="drape left"><img src="art/cocktail/a/velvet.webp" alt="" loading="lazy" decoding="async"></div>
    <div class="drape right"><img src="art/cocktail/a/velvet.webp" alt="" loading="lazy" decoding="async"></div>
    <div class="title on-velvet" aria-hidden="true">
      <p>{ev.lead}</p>
      <p class="big">{ev.title}</p>
    </div>
  {/snippet}
</Scene>

<style>
  .palace {
    position: absolute; left: 50%; translate: -50% 0;
    width: max(100%, 123svh); height: 100%; transform-origin: 50% 77%;
  }
  .palace img { width: 100%; height: 100%; }
  .palace::after {
    content: ''; position: absolute; inset: 0;
    background: linear-gradient(transparent 83%, #020817);
  }

  /* The tabletop begins at 77% in both paintings. The feet of the rings
     are three quarters down their transparent frame, above the reflection. */
  .rings {
    position: absolute; left: 50%; top: 84%; translate: -50% -75%;
    width: min(53vw, 58svh); transform-origin: 50% 75%;
  }
  .rings > img:first-child { mask-image: linear-gradient(black 79%, transparent 91%); }
  .glint { position: absolute; translate: -50% -50%; }
  .stone { width: 26%; left: 23%; top: 9%; }
  .band { width: 17%; left: 90%; top: 30%; }

  .title {
    position: absolute; z-index: 1; left: 50%; top: 28%; translate: -50% -50%;
    width: 94%; display: grid; justify-items: center; gap: 1svh; text-align: center;
    font-family: var(--serif); color: var(--cream); text-shadow: 0 .06em .28em #020817;
  }
  p { font-size: clamp(1.1rem, min(5.4vw, 4svh), 2.6rem); line-height: 1.1; }
  h2, .big { font-weight: 600; font-size: min(11.6vw, 8.9svh, 6rem); line-height: .98; max-width: 6.5em; text-wrap: balance; }

  @media (max-aspect-ratio: 4/5) {
    .palace { width: 100%; }
    .title { top: min(34%, calc(49% - 30vw)); }
    .rings { width: min(86vw, 54svh); top: 81%; }
  }

  .drape {
    position: absolute; inset-block: 0; width: 50.4%; overflow: hidden; z-index: 2;
    background: var(--midnight); filter: drop-shadow(0 10px 18px rgb(3 14 45 / 0.45));
    transform: translateX(var(--exit)) scaleX(.26);
    border-radius: 0 0 50% 50%;
  }
  .left { left: 0; transform-origin: 0 0; --exit: -27%; }
  .right { right: 0; transform-origin: 100% 0; --exit: 27%; }
  .drape img { width: 100%; height: 100%; filter: url(#sapphire) brightness(.58); }
  .right img { transform: scaleX(-1); }
  .on-velvet { z-index: 3; top: 50%; opacity: 0; }

  @media (prefers-reduced-motion: no-preference) {
    .drape, .on-velvet, .palace, .rings {
      animation-duration: 3.4s; animation-timing-function: var(--ease); animation-fill-mode: both; animation-play-state: paused;
    }
    .drape { animation-name: part; }
    .on-velvet { animation-name: fade; }
    .palace { animation-name: approach; }
    .rings { animation-name: focus; }
    @keyframes part {
      0%, 15% { transform: translateX(0) scaleX(1); border-radius: 0; }
      74%, 100% { transform: translateX(var(--exit)) scaleX(.26); border-radius: 0 0 50% 50%; }
    }
    @keyframes fade { 0%, 10% { opacity: 1; } 20%, 100% { opacity: 0; } }
    @keyframes approach { from { transform: scale(1); } to { transform: scale(1.045); } }
    @keyframes focus { 0%, 15% { transform: scale(.69); } to { transform: scale(1); } }
    :global(.scene.in) :is(.drape, .on-velvet, .palace, .rings) { animation-play-state: running; }
    @supports (animation-timeline: view()) {
      .drape, .on-velvet, .palace, .rings {
        animation-duration: auto; animation-timing-function: linear; animation-play-state: running;
        animation-timeline: --scene; animation-range: contain 0% contain 100%;
      }
    }
    .glint { animation: glint 5.8s ease-in-out infinite both; }
    .band { animation-delay: 1.8s; }
    @keyframes glint {
      0%, 78%, 100% { opacity: 0; transform: scale(.35) rotate(-20deg); }
      86% { opacity: 1; transform: none; }
    }
  }
</style>
