<script>
  import Venue from './Venue.svelte';
  let { ev } = $props();
</script>

<section class="night" aria-label="{ev.title} date and venue">
  <div class="wrap">
    <div class="band">
      <img src="art/cocktail/solitaire.webp" alt="" width="936" height="1092" loading="lazy" decoding="async">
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
    --on: var(--cream); --on-soft: #dbe9ff; --fill: #fbeadc; --fill-hover: #fff; --on-fill: var(--midnight);
    position: relative; overflow: hidden; overflow: clip; padding: clamp(6.5rem, 15vw, 9rem) 1.5rem clamp(8.5rem, 16vw, 10rem);
    background: #020817;
  }
  .night::before {
    content: ''; position: absolute; inset: 0;
    background: linear-gradient(#020817, transparent 19%), url('/art/cocktail/bar.webp') center / 110% 100% no-repeat;
  }
  .wrap { position: relative; max-width: 1080px; margin: 0 auto; display: grid; grid-template-columns: minmax(0, 1fr); gap: clamp(2.6rem, 7vw, 5.5rem); justify-items: center; align-items: center; }
  /* The 6 sits inside a diamond ring. */
  .band { position: relative; width: min(88vw, 430px); container-type: inline-size; }
  .band img { width: 100%; height: auto; filter: drop-shadow(0 20px 22px rgb(0 0 10 / 0.6)); }
  .date { position: absolute; inset: 16% 0 0; display: grid; align-content: center; justify-items: center; font-family: var(--serif); color: var(--cream); line-height: 1; }
  .dow, .mon { font-size: 8cqw; }
  .num { font-size: 40cqw; line-height: 0.86; font-variant-numeric: lining-nums; margin-bottom: 3cqw; }

  @media (min-width: 900px), (min-width: 560px) and (max-height: 480px) { .wrap { grid-template-columns: auto 1fr; } .band { width: min(37vw, 450px, 76svh); } }

  @media (max-width: 899px) and (min-height: 481px), (max-width: 559px) {
    .night { padding-bottom: max(10.5rem, 28vw); }
    .night::before {
      background: linear-gradient(#020817, transparent 10%), url('/art/cocktail/m/bar.webp') center / 100% 100% no-repeat;
    }
  }
  @media (min-width: 900px) and (max-width: 1240px), (min-width: 560px) and (max-height: 480px) {
    .night::before { background-size: 100% 100%, 128% 100%; }
  }

  @media (prefers-reduced-motion: no-preference) {
    @supports (animation-timeline: view()) {
      .band img { animation: settle linear both; animation-timeline: view(); animation-range: entry 0% cover 45%; }
      @keyframes settle { from { transform: rotateY(-78deg) rotateZ(-14deg); } to { transform: none; } }
    }
  }
</style>
