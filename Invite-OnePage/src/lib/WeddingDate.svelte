<script>
  import Venue from './Venue.svelte';
  import Countdown from './Countdown.svelte';
  let { ev } = $props();
  const malas = [['red', 'mala0'], ['white', 'mala1'], ['red over', 'mala0']];
</script>

<section class="day" aria-label="The wedding, when and where">
  <div class="wrap">
    <div class="malas">
      {#each malas as [c, n] (c)}
        <picture class={c}>
          <source media="(max-width: 760px)" srcset="art/wedding/m/{n}.webp">
          <img src="art/wedding/a/{n}.webp" alt="" loading="lazy" decoding="async">
        </picture>
      {/each}
      <p class="date">
        <span class="dow">{ev.weekday}</span>
        <span class="num">{ev.num}</span>
        <span class="mon">{ev.month}<br>{ev.year}</span>
      </p>
    </div>
    <div class="side">
      <Venue {ev} />
      <Countdown to={ev.t0} until={ev.t1} />
    </div>
  </div>
</section>

<style>
  .day {
    --on: var(--wine-deep); --on-soft: #65313d; --fill: var(--wine); --fill-hover: var(--wine-deep); --on-fill: #fff6ea;
    position: relative; overflow: hidden; overflow: clip; padding: clamp(4.5rem, 10vw, 7rem) 1.5rem clamp(5rem, 11vw, 8rem);
    background: linear-gradient(rgb(243 230 210 / 0.62), rgb(243 230 210 / 0.62)), #efe0ca url('/art/wedding/wall.webp') 50% 0 / max(100%, 620px) auto;
  }
  .wrap { max-width: 1140px; margin: 0 auto; display: grid; grid-template-columns: minmax(0, 1fr); gap: clamp(2.2rem, 6vw, 5rem); justify-items: center; align-items: center; }
  .side { display: grid; gap: clamp(2.6rem, 6vw, 3.6rem); justify-items: center; }

  /* The two varmalas. The date stands where they meet; the red one passes over the white one below, so they are linked. */
  .malas { position: relative; width: min(100vw, 560px); margin-inline: -1.5rem; aspect-ratio: 1 / 1.29; container-type: inline-size; }
  .malas picture { position: absolute; width: 86%; filter: drop-shadow(0 16px 14px rgb(90 60 30 / 0.28)); }
  .malas img { width: 100%; height: auto; }
  .red { left: 0; top: 0; }
  .white { right: 0; top: 0.2%; }
  .over { clip-path: inset(50% -10% -10% -10%); filter: none !important; }
  .date { position: absolute; inset: 2% 0 0; display: grid; align-content: center; justify-items: center; text-align: center; font-family: var(--serif); color: var(--wine-deep); line-height: 1; }
  .dow { font-size: 5.8cqw; }
  .num { font-size: 36cqw; line-height: 0.88; color: var(--wine); font-variant-numeric: lining-nums; margin-bottom: 2cqw; }
  .mon { font-size: 5.6cqw; line-height: 1.12; }

  @media (min-width: 900px), (min-width: 560px) and (max-height: 480px) {
    .wrap { grid-template-columns: minmax(0, 1fr) auto; }
    .malas { order: 2; width: min(46vw, 580px, 74svh); margin: 0; }
    .side { justify-items: start; }
  }

  @media (prefers-reduced-motion: no-preference) {
    @supports (animation-timeline: view()) {
      .malas { view-timeline: --malas block; }
      .malas picture { animation: meet linear both; animation-timeline: --malas; animation-range: entry 10% contain 45%; }
      .date { animation: bloom linear both; animation-timeline: --malas; animation-range: entry 75% contain 30%; }
      @keyframes bloom { from { opacity: 0; } to { opacity: 1; } }
      .red { --out: -46% 0; --lean: -13deg; }
      .white { --out: 46% 0; --lean: 13deg; }
      @keyframes meet { from { translate: var(--out); rotate: var(--lean); } to { translate: 0 0; rotate: 0deg; } }
    }
  }
</style>
