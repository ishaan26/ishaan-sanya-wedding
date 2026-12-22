<script>
  import Petals from './Petals.svelte';
  import Venue from './Venue.svelte';
  import Countdown from './Countdown.svelte';
  import { arrive, reveal } from './arrive.js';

  let { ev } = $props();
  let scene;
  const names = $derived(ev.title.split(' & '));
</script>

<section class="wedding" id={ev.id} aria-label={ev.name} bind:this={scene} {@attach arrive}>
  <div class="stage">
    <div class="lake" aria-hidden="true">
      <picture>
        <source media="(max-aspect-ratio: 2/3)" srcset="art/wedding/palace/lake-portrait.webp">
        <source media="(max-aspect-ratio: 5/4)" srcset="art/wedding/palace/lake-square.webp">
        <img src="art/wedding/palace/lake.webp" alt="" loading="lazy" decoding="async">
      </picture>
      <div class="light">
        {#each Array(16) as _, i}
          <i style:left="{(i * 37) % 100}%" style:top="{(i * 51) % 100}%" style:animation-delay="{-i * .73}s"></i>
        {/each}
      </div>
    </div>
    <Petals />

    <div class="invitation">
      <h2 class="title">
        <span class="lead">{ev.lead}</span>
        <span class="names">
          {names[0]}{#if names[1]} <span class="amp">&amp;</span> {names[1]}{/if}
        </span>
      </h2>

      <div class="garland">
        <img class="flowers" src="art/wedding/palace/varmala.webp" alt="" width="900" height="900" loading="lazy" decoding="async">
        <time class="date" datetime={ev.start}>
          <span>{ev.weekday}</span>
          <span class="day">{ev.num}</span>
          <span>{ev.month} {ev.year}</span>
        </time>
        <button class="cue" onclick={() => scene.scrollIntoView({ block: 'end' })}>
          Venue &amp; time
          <svg viewBox="0 0 36 14" width="32" height="13" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">
            <path d="M2 2Q12 3 18 11Q24 3 34 2" />
          </svg>
        </button>
      </div>

      <div class="details" onfocusin={reveal}>
        <div class="place"><Venue {ev} /></div>
        <div class="countdown"><Countdown to={ev.t0} until={ev.t1} /></div>
      </div>
    </div>

    <div class="doors" aria-hidden="true">
      {#each ['left', 'right'] as side}
        <div class="leaf {side}">
          <picture>
            <source media="(max-aspect-ratio: 1/1)" srcset="art/wedding/palace/doors-portrait.webp">
            <img src="art/wedding/palace/doors.webp" alt="" loading="lazy" decoding="async">
          </picture>
          <div class="seal"></div>
        </div>
      {/each}
    </div>
  </div>
</section>

<style>
  .wedding {
    --on: var(--wine-deep); --on-soft: #62333a; --fill: var(--wine); --fill-hover: var(--wine-deep); --on-fill: var(--ivory);
    --venue-items: center; --venue-text: center;
    --venue-time: clamp(1.25rem, 3svh, 2rem); --venue-place: clamp(1.8rem, min(3.35vw, 4.7svh), 3rem);
    --venue-near: .65svh; --venue-gap: 1.8svh; --venue-btn: clamp(44px, 5.6svh, 52px);
    --count-size: clamp(1.85rem, 4.2svh, 3rem); --count-words: clamp(1.15rem, 2.5svh, 1.55rem);
    --count-gap: min(2vw, 1.6rem);
    --spread: min(16.5vw, 26svh); /* centers of the two columns, measured from the seam */
    --diameter: min(31vw, 34svh);
    --title-start: var(--spread), -1.7svh;
    --date-start: var(--spread), 0svh;
    --title-zoom: 1.35; --date-zoom: .88;
    --seal: min(10vw, 18svh);
    --cy: 960; --u: calc(100svh / 1000);
  }
  .stage {
    position: relative; isolation: isolate; overflow: clip;
    background: #ffeed7; color: var(--on); text-align: center;
  }
  .lake, .lake img, .doors { position: absolute; inset: 0; width: 100%; height: 100%; }
  .lake { pointer-events: none; }
  .light { position: absolute; inset: 84% 42% 5% 35%; }
  .light i {
    position: absolute; width: .8rem; height: 2px; border-radius: 50%; opacity: 0;
    background: #fffde1; box-shadow: 0 1px 4px #ffdb74;
  }
  .invitation {
    position: relative; z-index: 2; margin: auto; min-height: 100svh; padding-block: max(15svh, 5rem) max(36svh, 14rem);
    display: grid; grid-template-columns: repeat(2, calc(2 * var(--spread)));
    justify-content: center; justify-items: center; align-content: center; row-gap: 1.8svh;
  }
  .title, .date { font: 600 1rem/1 var(--serif); }
  .title { grid-column: 1; display: grid; gap: .5svh; }
  .lead { font-size: clamp(1.25rem, 3svh, 2rem); }
  .names { white-space: nowrap; font-size: min(4.75vw, 7svh, 5.75rem); color: var(--wine); }
  .amp { margin-inline: .14em 0; color: #996119; font-size: .84em; }
  .garland {
    grid-area: 2 / 1; align-self: center;
    position: relative; width: var(--diameter); container-type: inline-size;
  }
  .flowers { width: 100%; filter: drop-shadow(0 1.4cqw 1.25cqw #66220940); }
  .date {
    position: absolute; inset: 0 0 14%; display: grid; place-content: center;
    font-size: max(.875rem, 7.4cqw); font-variant-numeric: lining-nums;
  }
  .day { color: var(--wine); font-size: 32cqw; line-height: .94; margin-bottom: 1cqw; }
  .details, .countdown { display: grid; justify-items: center; }
  .details { grid-area: 1 / 2 / 3; align-self: center; gap: 3.4svh; }
  .place :global(.btn) {
    border-radius: 3px; border: 1px solid #a57231; background: #fff3df;
    padding: 0 clamp(.7rem, 1.6vw, 1.6rem); font-size: clamp(.9rem, 1.18vw, 1.06rem);
    box-shadow: inset 0 0 0 3px #fff3df, inset 0 0 0 4px #c79a58;
  }
  .place :global(.btn.primary), .place :global(.btn:hover) {
    background: var(--wine); color: var(--ivory);
    box-shadow: inset 0 0 0 3px var(--wine), inset 0 0 0 4px #d7af71;
  }
  .place :global(.btn.primary:hover) { background: var(--wine-deep); }
  .place :global(.time) { display: flex; gap: .6em; align-items: center; }
  .place :global(.time)::before, .place :global(.time)::after {
    content: ''; width: 2.4em; height: .32em; background: #ae7827;
    clip-path: polygon(0 50%, 82% 40%, 91% 0, 100% 50%, 91% 100%, 82% 60%);
  }
  .place :global(.time)::after { scale: -1 1; }
  .countdown :global(.count) { gap: .7svh; }
  .countdown :global(.l) { margin: 0; font-size: .83rem; }

  /* Two halves of the same painting and enamel seal, each hinged along its outer edge. */
  .doors { z-index: 4; perspective: 115vw; pointer-events: none; display: none; }
  .leaf {
    position: absolute; inset-block: 0; width: 50.05%; overflow: hidden; backface-visibility: hidden;
    background: var(--wine-deep); transform-origin: left center;
  }
  .leaf img { width: 200%; max-width: none; height: 100%; }
  .right { right: 0; transform-origin: right center; }
  .right img { translate: -50% 0; }
  .seal {
    position: absolute; width: var(--seal); aspect-ratio: 1; left: 100%; top: 50%; translate: -50% -50%;
    border-radius: 50%; box-shadow: 0 5px 12px #270810aa;
    background: url('/art/IS_logo.svg#doors') center / auto 67% no-repeat,
      radial-gradient(circle, #fff7e7 32%, #ffebc9 57%, #a86a1b 58%, #ffe4a1 60%, #aa6914 62%, #611f09 64%, #ffd786 65%, #ae6b1f 68%, #592416 70%);
  }
  .right .seal { left: 0; }
  .cue {
    position: absolute; z-index: 3; left: 50%; translate: -50% 0; top: calc(100% + 1.3svh); white-space: nowrap;
    display: none; justify-items: center; gap: .25rem; padding: .35rem .9rem;
    color: var(--wine-deep); background: none; border: 0; cursor: pointer; font: 500 calc(.95rem / var(--date-zoom))/1.3 var(--sans);
  }
  .cue:hover { color: var(--wine); text-decoration: underline; text-underline-offset: .2em; }

  @media (max-aspect-ratio: 5/4) {
    .light { inset: 94% 42% 2% 35%; }
    .invitation { padding-block: 17svh 23svh; }
  }
  @media (max-aspect-ratio: 1/1), (max-width: 760px) {
    .wedding {
      --diameter: clamp(180px, 26svh, 59vw); --seal: min(17vw, 13svh);
      --title-start: 0, 8svh; --date-start: 0, 15svh;
      --title-zoom: 1.15; --date-zoom: 1.25;
      --venue-place: clamp(1.65rem, min(7.8vw, 4.1svh), 3.1rem);
      --count-gap: min(4vw, 1.8rem);
    }
    .invitation { grid-template-columns: 88%; row-gap: 1.4svh; padding-block: max(9svh, 3.8rem) max(18svh, 7.5rem); }
    .title, .details, .garland { grid-area: auto; }
    .names { font-size: min(10.6vw, max(2.4rem, 6svh)); }
    .details { gap: 2svh; }
    .place :global(.btn) { padding-inline: min(4vw, 1.4rem); }

    .cue { top: calc(100% + 2.8svh); }
  }
  @media (max-aspect-ratio: 2/3) {
    .light { inset: 92% 42% 3% 35%; }
  }
  @media (max-height: 760px) {
    .wedding { --venue-gap: 1.35svh; --venue-near: .3rem; --count-cap: none; }
    .place :global(.addr) { font-size: .95rem; line-height: 1.35; }
    .details { gap: 1.6svh; }
  }
  @media (min-width: 761px) and (max-width: 980px) and (min-aspect-ratio: 1/1) {
    .wedding { --spread: 18.5vw; }
    .place :global(.btn) { padding-inline: .65rem; }
  }
  @media (min-aspect-ratio: 1/1) and (min-width: 761px) and (max-height: 639px) {
    .wedding { --diameter: max(185px, 34svh); --spread: 19vw; }
    .names { font-size: min(5vw, 3rem); }
    .invitation { min-height: 620px; }
  }
  @media (max-width: 360px) {
    .wedding { --venue-flow: row; --count-gap: .55rem; }
    .place :global(.btn) { padding-inline: .65rem; font-size: .85rem; }
  }

  /* The unanimated layout above is also the reading view for short screens and reduced motion. */
  @media (prefers-reduced-motion: no-preference) and (min-height: 640px) {
    .doors { display: block; }
    .light i { animation: glint 3.7s ease-in-out infinite; }
    .leaf { --from: 2; --to: 32; animation-name: open; --angle: 120deg; }
    .right { --angle: -120deg; }
    .leaf::after {
      content: ''; position: absolute; inset: 0;
      background: linear-gradient(90deg, #200008dc, #34020a44 85%, #ffd78244);
      animation: inherit; animation-name: shade;
    }
    .right::after { scale: -1 1; }
    @keyframes shade { from { opacity: 0; } to { opacity: 1; } }
    .lake { --from: 3; --to: 62; animation-name: approach; }
    .title { --from: 46; --to: 73; animation-name: lift; }
    .garland { --from: 46; --to: 75; animation-name: move; }
    .flowers { --from: 11; --to: 36; animation-name: unfurl; }
    .date { --from: 18; --to: 33; animation-name: arrive; }
    .place { --from: 66; --to: 82; animation-name: arrive; }
    .countdown { --from: 73; --to: 89; animation-name: arrive; }

    .leaf, .lake, .title, .garland, .flowers, .date, .place, .countdown, .cue {
      animation-timing-function: cubic-bezier(.42, 0, .2, 1); animation-fill-mode: both;
      animation-delay: calc(var(--from) * .065s); animation-duration: calc((var(--to) - var(--from)) * .065s);
      animation-play-state: paused;
    }
    .wedding:global(.in) :is(.leaf, .lake, .title, .garland, .flowers, .date, .place, .countdown) { animation-play-state: running; }
    @keyframes open {
      from { transform: rotateY(0); }
      to { transform: rotateY(var(--angle)); }
    }
    @keyframes approach { from { transform: scale(1.1); } to { transform: none; } }
    @keyframes lift { from { transform: translate(var(--title-start)) scale(var(--title-zoom)); } to { transform: none; } }
    @keyframes move { from { transform: translate(var(--date-start)) scale(var(--date-zoom)); } to { transform: none; } }
    @keyframes unfurl { from { opacity: 0; transform: scale(.62) rotate(-28deg); } to { opacity: 1; transform: none; } }
    @keyframes arrive {
      from { opacity: 0; transform: translateY(2.5svh); pointer-events: none; }
      to { opacity: 1; transform: none; pointer-events: auto; }
    }
    @keyframes glint {
      0%, 44%, 100% { opacity: 0; transform: scaleX(.15); }
      68% { opacity: .95; transform: scaleX(1); }
    }
    @keyframes cue {
      0%, 100% { opacity: 0; visibility: hidden; }
      25%, 75% { opacity: 1; visibility: visible; }
    }
    @supports (animation-timeline: view()) {
      .wedding { height: 360svh; scroll-margin-top: -104svh; view-timeline: --walk block; }
      .stage { position: sticky; top: 0; }
      .cue { display: grid; --from: 29; --to: 53; animation-name: cue; }
      .leaf, .lake, .title, .garland, .flowers, .date, .place, .countdown, .cue {
        animation-duration: auto; animation-delay: 0s; animation-play-state: running;
        animation-timeline: --walk; animation-range: contain calc(var(--from) * 1%) contain calc(var(--to) * 1%);
      }
    }
    .stage:has(:focus-visible:not(.cue)) :is(.leaf, .cue) { display: none; }
    .stage:has(:focus-visible:not(.cue)) :is(.title, .garland, .flowers, .date, .place, .countdown) { animation: none; }
  }
</style>
