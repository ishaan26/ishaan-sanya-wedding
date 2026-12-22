<script>
  import Venue from './Venue.svelte';
  import { arrive, reveal } from './arrive.js';
  let { ev } = $props();

  // One take, from the closed curtains to the date and venue. Styles below without a moving timeline are the last picture.
  // On a slow connection each picture stays until the one after it has arrived.
  let turn = $state(false), last = $state(false);
</script>

<section class="cocktail" id={ev.id} aria-label={ev.title} {@attach arrive}>
  <div class="stage">
    <div class="palace">
      <picture>
        <source media="(max-aspect-ratio: 4/5)" srcset="art/cocktail/m/palace.webp">
        <img src="art/cocktail/a/palace.webp" alt="" loading="lazy" decoding="async">
      </picture>
      <picture class="bokeh">
        <source media="(max-aspect-ratio: 4/5)" srcset="art/cocktail/m/bokeh.webp">
        <img src="art/cocktail/a/bokeh.webp" alt="" loading="lazy" decoding="async">
      </picture>
    </div>

    <div class="title">
      <p class="names">{ev.names}</p>
      <p class="lead">{ev.lead}</p>
      <h2>{ev.title}</h2>
    </div>

    <div class={['rings', { 'no-turn': !turn, 'no-last': !last }]}>
      <img class="first" src="art/cocktail/pair.webp" alt="" width="1120" height="1120" loading="lazy" decoding="async">
      <div class="turn"><img src="art/cocktail/turn.webp" alt="" width="3360" height="3360" loading="lazy" decoding="async" onload={() => turn = true}></div>
      <img class="last" src="art/cocktail/date.webp" alt="" width="1120" height="1120" loading="lazy" decoding="async" onload={() => last = true}>
      <p class="date">
        <span class="dow">{ev.weekday}</span>
        <span class="num">{ev.num}</span>
        <span class="mon">{ev.month} {ev.year}</span>
      </p>
    </div>

    <div class="details" onfocusin={reveal}><Venue {ev} /></div>

    {#each ['left', 'right'] as side}
      <picture class="drape {side}">
        <source media="(max-aspect-ratio: 4/5)" srcset="art/cocktail/m/curtain.webp">
        <img src="art/cocktail/a/curtain.webp" alt="" loading="lazy" decoding="async">
      </picture>
    {/each}
  </div>
</section>

<style>
  /* Where things stand, wide screens first. "open" is when the curtains have just parted, "end" is the last picture. */
  .cocktail {
    --on: var(--cream); --on-soft: #dbe9ff; --fill: #fbeadc; --fill-hover: #fff; --on-fill: var(--midnight);
    --venue-items: center; --venue-text: center;
    --venue-time: clamp(1.5rem, min(6vw, 4.1svh), 2.1rem); --venue-place: clamp(2.1rem, min(9vw, 5.4svh), 3rem);
    --wide: max(100%, 123svh);                /* the painting */
    --aside: min(19.5vw, 43svh);              /* how far the rings and the words stand either side of the middle */
    --size: min(50vw, 84svh); --feet: 83svh;  /* the rings at the end */
    --rings-open: 0, 1svh; --rings-small: .7;
    --title-open: 0, -22svh; --title-over: calc(var(--aside) * .6), -30svh; --title-end: var(--aside), -19svh; --title-small: .86;
    --palace-end: -3vw, 0; --palace-big: 1.3;
    --words: 49svh;
  }
  @media (max-aspect-ratio: 4/5) { .cocktail { --wide: 100%; } } /* the tall painting */
  @media (max-aspect-ratio: 1/1) {
    .cocktail {
      --aside: 0px;
      --size: min(112vw, 44svh); --feet: 56svh;
      --rings-open: 0, 25svh; --rings-small: .86;
      --title-open: 0, min(-16svh, -1svh - 30vw); --title-over: 0, -31svh; --title-end: 0, -38svh; --title-small: .84;
      --palace-end: 0, -23svh; --palace-big: 1.16;
      --words: 60.5svh;
    }
  }
  @media (max-aspect-ratio: 1/1) and (min-width: 600px) { .cocktail { --title-small: .77; } }
  /* Small phones, and phones held sideways. */
  @media (max-height: 640px) {
    .cocktail { --venue-time: 1.4rem; --venue-place: 2rem; --venue-gap: .9rem; --venue-near: .4rem; --venue-btn: 44px; }
  }
  @media (max-height: 640px) and (max-aspect-ratio: 1/1) {
    .cocktail { --size: min(100vw, 39svh); --feet: 52svh; --words: 55svh; --title-end: 0, -38.5svh; --title-small: .78; --palace-end: 0, -27svh; }
  }
  @media (max-height: 480px) and (min-aspect-ratio: 1/1) {
    .cocktail { --aside: 21vw; --words: 40svh; --title-over: calc(var(--aside) * .6), -33svh; --title-end: var(--aside), -31svh; }
  }

  .stage { position: relative; height: 100svh; overflow: hidden; overflow: clip; isolation: isolate; background: #020817; }

  /* The tabletop begins at 77% in both paintings; the camera draws in towards that line. */
  .palace {
    position: absolute; left: calc(50% - var(--wide) / 2); width: var(--wide); height: 100%;
    transform-origin: 50% 77%; transform: translate(var(--palace-end)) scale(var(--palace-big));
  }
  .palace img { position: absolute; inset: 0; width: 100%; height: 100%; max-width: none; }
  .palace::after { content: ''; position: absolute; inset: 0; background: linear-gradient(transparent 83%, #020817 99%); }
  .bokeh::after { content: ''; position: absolute; inset: 0; background: rgb(2 8 23 / 0.3); }

  .title {
    position: absolute; z-index: 3; left: 0; top: 50%; width: 100%; padding-inline: 3%;
    transform: translate(var(--title-end)) translateY(-50%) scale(var(--title-small));
    display: grid; justify-items: center; gap: 1svh; text-align: center;
    font-family: var(--serif); color: var(--cream); text-shadow: 0 2px 5px #020817, 0 .06em .28em #020817; pointer-events: none;
  }
  .names {
    font-size: clamp(1.1rem, 3.6svh, 2.3rem); line-height: 1.08; color: #ffdda2;
    text-wrap: balance;
  }
  .lead { font-size: clamp(.95rem, min(4.8vw, 2.9svh), 1.9rem); line-height: 1.1; }
  h2 { font-weight: 600; font-size: min(8.9svh, 6rem); line-height: .98; max-width: 6.5em; text-wrap: balance; }
  @media (max-aspect-ratio: 1/1) {
    h2 { font-size: min(11.6vw, 6.5svh, 6rem); }
    .names { max-width: 11em; font-size: min(6.8vw, 3.2svh); }
  }

  /* The feet of the rings are three quarters down their square picture, above the reflection.
     In date.webp the rings themselves are centred on 46.5% of the width. */
  .rings {
    position: absolute; z-index: 1; left: calc(50% - var(--aside) - var(--size) * .465); top: calc(var(--feet) - var(--size) * .75);
    width: var(--size); height: var(--size); transform-origin: 50% 75%; container-type: inline-size;
  }
  .rings > img, .turn { position: absolute; inset: 0; width: 100%; height: 100%; }
  .turn { overflow: clip; }
  .turn img { position: absolute; left: 0; top: 0; width: 600%; height: 600%; max-width: none; }
  .first, .turn { opacity: 0; }
  /* The opening of his ring, as tools/rings.py prints it. */
  .date { position: absolute; inset: 20.9% 36.3% 29% 13.4%; display: grid; align-content: center; justify-items: center; font-family: var(--serif); color: var(--cream); line-height: 1; }
  .date { translate: -1.4cqw .8cqw; }
  .dow, .mon { font-size: 5.3cqw; }
  .dow { translate: -1.8cqw 0; } /* clear of her diamond */
  .num { font-size: 28cqw; line-height: .84; font-variant-numeric: lining-nums; margin-bottom: 1.4cqw; }

  .details { position: absolute; z-index: 1; left: calc(var(--aside) * 2); right: 0; top: var(--words); padding-inline: 1.5rem; }

  .drape {
    position: absolute; z-index: 2; inset-block: 0; width: 50%; overflow: hidden; pointer-events: none;
    background: var(--midnight); filter: drop-shadow(0 10px 18px rgb(3 14 45 / 0.45));
    transform: translateX(var(--exit)) scaleX(.55);
  }
  .left { left: 0; transform-origin: 0 0; --exit: -56%; }
  .right { right: 0; transform-origin: 100% 0; --exit: 56%; }
  /* Each half shows its own side of a single, continuous photograph. */
  .drape img { width: 200%; max-width: none; height: 100%; }
  .right img { margin-left: -100%; }

  @media (prefers-reduced-motion: no-preference) {
    /* Every move starts and stops at a point between 0 and 100 on the one timeline. */
    .palace, .title, .rings { --from: 0; --to: 100; }
    .drape { --from: 9; --to: 35; }
    .first, .turn, .turn img, .last { --from: 46; --to: 80; }
    .bokeh { --from: 48; --to: 74; }
    .date { --from: 80; --to: 88; }
    .details { --from: 82; --to: 91; }

    /* Longhands only: the build tool turns a nameless `animation:` line into `animation: none`. */
    .palace, .title, .rings, .drape, .first, .turn, .turn img, .last, .bokeh, .date, .details {
      animation-timing-function: linear; animation-fill-mode: both; animation-play-state: paused;
      animation-delay: calc(var(--from) * .08s); animation-duration: calc((var(--to) - var(--from)) * .08s);
    }
    .cocktail:global(.in) :is(.palace, .title, .rings, .drape, .first, .turn, .turn img, .last, .bokeh, .date, .details) { animation-play-state: running; }

    .palace { animation-name: approach; }
    .title { animation-name: rise; }
    .rings { animation-name: near; }
    .drape { animation-name: part; }
    .first { animation-name: go; }
    .last { animation-name: come; }
    .turn { animation-name: during; }
    .no-turn .first { animation-name: late; }
    .no-last .turn { animation-name: stay; }
    .no-turn.no-last .first { animation-name: none; opacity: 1; }
    .turn img { animation-name: across, down; animation-timing-function: steps(6, jump-none); animation-iteration-count: 6, 1; }
    .bokeh, .date { animation-name: appear; }
    .details { animation-name: settle; }
    .turn img { animation-duration: calc((var(--to) - var(--from)) * .08s / 6), calc((var(--to) - var(--from)) * .08s); }

    @keyframes approach {
      0% { transform: scale(1); }
      46% { transform: scale(1.03); animation-timing-function: ease-in-out; }
      80%, 100% { transform: translate(var(--palace-end)) scale(var(--palace-big)); }
    }
    /* One title all the way: on the velvet, above the rings, over his diamond as it swings by, then beside them. */
    @keyframes rise {
      0%, 9% { transform: translate(0, 0) translateY(-50%) scale(1); animation-timing-function: ease-in-out; }
      25%, 46% { transform: translate(var(--title-open)) translateY(-50%) scale(1); animation-timing-function: ease-in; }
      59% { transform: translate(var(--title-over)) translateY(-50%) scale(.9); animation-timing-function: ease-out; }
      76%, 100% { transform: translate(var(--title-end)) translateY(-50%) scale(var(--title-small)); }
    }
    @keyframes near {
      0%, 10% { transform: translate(calc(var(--aside) - var(--size) * .035), 0) translate(var(--rings-open)) scale(calc(var(--rings-small) * .74)); animation-timing-function: ease-out; }
      36%, 46% { transform: translate(calc(var(--aside) - var(--size) * .035), 0) translate(var(--rings-open)) scale(var(--rings-small)); animation-timing-function: ease-in-out; }
      80%, 100% { transform: none; }
    }
    @keyframes part { from { transform: none; animation-timing-function: ease-in-out; } to { transform: translateX(var(--exit)) scaleX(.55); } }
    /* Each picture is fully there before the one it replaces goes, so the rings never thin out. */
    @keyframes go { 0%, 0.1% { opacity: 1; } 0.2%, 100% { opacity: 0; } }
    @keyframes during { 0% { opacity: 0; } 0.1%, 99.9% { opacity: 1; } 100% { opacity: 0; } }
    @keyframes come { 0%, 99.8% { opacity: 0; } 99.9%, 100% { opacity: 1; } }
    @keyframes late { 0%, 99.9% { opacity: 1; } 100% { opacity: 0; } }
    @keyframes stay { 0% { opacity: 0; } 0.1%, 100% { opacity: 1; } }
    @keyframes appear { from { opacity: 0; } to { opacity: 1; } }
    @keyframes settle { from { opacity: 0; transform: translateY(5svh); pointer-events: none; animation-timing-function: ease-out; } to { opacity: 1; transform: none; pointer-events: auto; } }
    /* 36 rendered views on one sheet, six by six. Moved with left and top so that phones never have to hold
       the whole sheet as one enormous layer. */
    @keyframes across { from { left: 0; } to { left: -500%; } }
    @keyframes down { from { top: 0; } to { top: -500%; } }

    /* Where the browser can tie motion to the scroll, the scene stays on screen and the guest plays it. */
    @supports (animation-timeline: view()) {
      .cocktail { height: 420svh; view-timeline: --take block; }
      .stage { position: sticky; top: 0; }
      .palace, .title, .rings, .drape, .first, .turn, .turn img, .last, .bokeh, .date, .details {
        animation-duration: auto; animation-delay: 0s; animation-play-state: running; animation-timeline: --take;
        animation-range: contain calc(var(--from) * 1%) contain calc(var(--to) * 1%);
      }
    }
  }
</style>
