<script>
  import Venue from './Venue.svelte';
  let { ev } = $props();
</script>

<section class="night" aria-label="{ev.title}, when and where">
  <img class="garland top" src="art/cocktail/garland-top.webp" alt="" width="837" height="893" loading="lazy" decoding="async">
  <img class="garland bottom" src="art/cocktail/garland-bottom.webp" alt="" width="875" height="1014" loading="lazy" decoding="async">
  <div class="wrap">
    <div class="band">
      <img src="art/cocktail/a/hoop.webp" alt="" width="790" height="898" loading="lazy" decoding="async">
      <p class="date">
        <span class="dow">{ev.weekday}</span>
        <span class="num">{ev.num}</span>
        <span class="mon">{ev.month} {ev.year}</span>
      </p>
    </div>
    <Venue {ev} />
  </div>
</section>

<style>
  .night {
    --on: var(--cream); --on-soft: #f3d6cd; --fill: #fbeadc; --fill-hover: #fff; --on-fill: var(--wine-deep);
    position: relative; overflow: hidden; overflow: clip; padding: clamp(6.5rem, 15vw, 9rem) 1.5rem clamp(8.5rem, 16vw, 10rem);
    background: linear-gradient(rgb(94 16 40 / 0.62), rgb(74 12 32 / 0.8)), url('/art/cocktail/a/velvet.webp') 50% 0 / auto 100%, var(--wine);
  }
  .wrap { position: relative; max-width: 1080px; margin: 0 auto; display: grid; grid-template-columns: minmax(0, 1fr); gap: clamp(2.6rem, 7vw, 5.5rem); justify-items: center; align-items: center; }
  .garland { position: absolute; width: clamp(170px, 34vw, 460px); height: auto; filter: drop-shadow(0 16px 16px rgb(40 4 16 / 0.45)); }
  .top { top: -2.2rem; right: -1.8rem; }
  .bottom { bottom: -2.2rem; left: -1.8rem; }

  /* The 6 sits inside a diamond ring. */
  .band { position: relative; width: min(82vw, 400px); container-type: inline-size; }
  .band img { width: 100%; height: auto; filter: drop-shadow(0 20px 22px rgb(40 4 16 / 0.5)); }
  .date { position: absolute; inset: 12% 0 0; display: grid; align-content: center; justify-items: center; font-family: var(--serif); color: var(--cream); line-height: 1; }
  .dow, .mon { font-size: 9cqw; }
  .num { font-size: 47cqw; line-height: 0.86; font-variant-numeric: lining-nums; margin-bottom: 3cqw; }

  @media (min-width: 900px), (min-width: 560px) and (max-height: 480px) { .wrap { grid-template-columns: auto 1fr; } .band { width: min(38vw, 440px, 76svh); } }

  @media (prefers-reduced-motion: no-preference) {
    @supports (animation-timeline: view()) {
      .band img { animation: settle linear both; animation-timeline: view(); animation-range: entry 0% cover 45%; }
      @keyframes settle { from { transform: rotateY(-78deg) rotateZ(-14deg); } to { transform: none; } }
      .garland { animation: hang linear both; animation-timeline: view(); animation-range: entry 0% cover 50%; }
      .top { --out: 22% -22%; }
      .bottom { --out: -22% 22%; }
      @keyframes hang { from { translate: var(--out); } to { translate: 0 0; } }
    }
  }
</style>
