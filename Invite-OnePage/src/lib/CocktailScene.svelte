<script>
  import Venue from './Venue.svelte';
  import { arrive, reveal } from './arrive.js';
  let { ev } = $props();

  // The first evening, behind the curtain: one take to the date and venue. Styles below without a moving timeline are the last picture.
  // On a slow connection each picture stays until the one after it has arrived.
  // Then the way out: the rings go round to face the guest, and the wedding is on the other side of his.
  let turn = $state(false), last = $state(false), dive = $state(false), face = $state(false);
</script>

<!-- "arrive" sits on the stage, whose class never changes: on the section, "ready" would wipe the class it adds. -->

<section class={['scene', 'cocktail', { ready: turn && last && dive && face }]} aria-label={ev.title}>
  <div class="spot" id={ev.id}></div>
  <div class="pin stage" {@attach arrive}>
    <div class="backdrop">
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
    </div>

    <h2 class="title">{ev.title}</h2>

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

    <div class="dive" aria-hidden="true">
      <div class="sheet"><img src="art/cocktail/dive.webp" alt="" width="3360" height="3360" loading="lazy" decoding="async" onload={() => dive = true}></div>
      <img class="face" src="art/cocktail/face.webp" alt="" width="2240" height="2240" loading="lazy" decoding="async" onload={() => face = true}>
    </div>

    <div class="details" onfocusin={reveal}><Venue {ev} /></div>
  </div>
</section>

<style>
  /* Where things stand, wide screens first. "open" is when the curtain has just parted, "end" is the last picture. */
  .cocktail {
    --layer: 3; --long: 392;
    --venue-items: center; --venue-text: center;
    --venue-time: clamp(1.5rem, min(6vw, 4.1svh), 2.1rem); --venue-place: clamp(2.1rem, min(9vw, 5.4svh), 3rem);
    --wide: max(100%, 123svh);                /* the painting */
    --aside: min(19.5vw, 43svh);              /* how far the rings and the words stand either side of the middle */
    --size: min(50vw, 84svh); --feet: 83svh;  /* the rings at the end */
    --rings-open: 0, 1svh; --rings-small: .7;
    --title-open: 0, -27svh; --title-over: calc(var(--aside) * .6), -30svh; --title-end: var(--aside), -20svh; --title-small: .92;
    --palace-end: -3vw, 0; --palace-big: 1.3;
    --words: 43svh;
  }
  @media (max-aspect-ratio: 4/5) { .cocktail { --wide: 100%; } } /* the tall painting */
  @media (max-aspect-ratio: 1/1) {
    .cocktail {
      --aside: 0px;
      --size: min(112vw, 44svh); --feet: 56svh;
      --rings-open: 0, 25svh; --rings-small: .86;
      --title-open: 0, min(-19svh, -4svh - 30vw); --title-over: 0, -32svh; --title-end: 0, -34svh; /* midway between the monogram and the diamond */ --title-small: .95;
      --palace-end: 0, -23svh; --palace-big: 1.16;
      --words: 60.5svh;
    }
  }
  @media (min-width: 600px) and (max-aspect-ratio: 1/1) { .cocktail { --title-end: 0, -35.2svh; } } /* the title is larger on tablets */
  /* Small phones, and phones held sideways. */
  @media (max-height: 640px) {
    .cocktail { --venue-time: 1.4rem; --venue-place: 2rem; --venue-gap: .9rem; --venue-near: .4rem; --venue-btn: 44px; }
  }
  @media (max-height: 640px) and (max-aspect-ratio: 1/1) {
    .cocktail { --size: min(100vw, 39svh); --feet: 52svh; --words: 55svh; --title-small: .92; --palace-end: 0, -27svh; }
  }
  @media (max-height: 480px) and (min-aspect-ratio: 1/1) {
    .cocktail { --aside: 21vw; --words: 35svh; --title-over: calc(var(--aside) * .6), -33svh; --title-end: var(--aside), -30svh; }
  }
  /* This scene stays pinned however short the screen is, so everything in it has to fit, clear of the sound button. */
  @media (max-height: 340px) and (min-aspect-ratio: 1/1) {
    .cocktail { --venue-time: 1.2rem; --venue-place: 1.6rem; --venue-gap: .5rem; --venue-near: .2rem; }
  }
  @media (max-height: 290px) and (min-aspect-ratio: 1/1) {
    .cocktail { --title-end: calc(var(--aside) - 1.5rem), -37svh; --title-small: .7; --words: 25svh; }
    .cocktail .details { right: 3rem; }
  }
  @media (max-width: 360px) and (max-height: 640px) { .cocktail { --venue-flow: row; } }
  @media (max-width: 360px) and (max-height: 500px) { .cocktail { --feet: 50svh; --words: 52svh; --venue-gap: .5rem; --venue-near: .2rem; } }

  .spot { position: absolute; top: 0; }
  .stage { position: relative; height: 100svh; overflow: hidden; overflow: clip; isolation: isolate; }
  .backdrop { position: absolute; inset: 0; background: #020817; }

  /* The tabletop begins at 77% in both paintings; the camera draws in towards that line. */
  .palace {
    position: absolute; left: calc(50% - var(--wide) / 2); width: var(--wide); height: 100svh;
    transform-origin: 50% 77%; transform: translate(var(--palace-end)) scale(var(--palace-big));
  }
  .palace img { position: absolute; inset: 0; width: 100%; height: 100%; max-width: none; }
  .palace::after { content: ''; position: absolute; inset: 0; background: linear-gradient(transparent 83%, #020817 99%); }
  .bokeh::after { content: ''; position: absolute; inset: 0; background: rgb(2 8 23 / 0.3); }

  .title {
    position: absolute; z-index: 3; left: 0; right: 0; top: 50svh; margin-inline: auto; width: min-content; min-width: 6.5em; max-width: 94%;
    transform: translate(var(--title-end)) translateY(-50%) scale(var(--title-small));
    text-align: center; text-wrap: balance; font: 600 min(8.9svh, 6rem)/.98 var(--serif);
    color: var(--on); text-shadow: 0 2px 5px #020817, 0 .06em .28em #020817; pointer-events: none;
  }
  @media (max-aspect-ratio: 1/1) { .title { font-size: min(11.6vw, 6.5svh, 6rem); } }

  /* The feet of the rings are three quarters down their square picture, above the reflection.
     In date.webp the rings themselves are centred on 46.5% of the width. */
  .rings {
    position: absolute; z-index: 1; left: calc(50% - var(--aside) - var(--size) * .465); top: calc(var(--feet) - var(--size) * .75);
    width: var(--size); height: var(--size); transform-origin: 50% 75%;
  }
  .rings > img, .turn { position: absolute; inset: 0; width: 100%; height: 100%; }
  .turn { overflow: clip; }
  .turn img { position: absolute; left: 0; top: 0; width: 600%; height: 600%; max-width: none; }
  .first, .turn { opacity: 0; }
  .dive { position: absolute; z-index: 1; visibility: hidden; pointer-events: none; width: calc(var(--size) * 1.25); aspect-ratio: 1; left: calc(50% - var(--aside) - var(--size) * .59); top: calc(var(--feet) - var(--size) * .875); }
  .sheet, .face { position: absolute; inset: 0; width: 100%; height: 100%; }
  .sheet { overflow: clip; }
  .sheet img { position: absolute; left: calc(var(--col, 0) * -100%); top: calc(var(--row, 0) * -100%); width: 600%; height: 600%; max-width: none; }
  .face { opacity: 0; }
  /* The opening of his ring, as tools/rings.py prints it. */
  .date { position: absolute; inset: 20.9% 36.3% 29% 13.4%; display: grid; align-content: center; justify-items: center; font-family: var(--serif); color: var(--cream); line-height: 1; font-variant-numeric: lining-nums; }
  .date { translate: calc(var(--size) * -.014) calc(var(--size) * .008); }
  .dow, .mon { font-size: calc(var(--size) * .053); }
  .dow { translate: calc(var(--size) * -.018) 0; } /* clear of her diamond */
  .num { font-size: calc(var(--size) * .28); line-height: .84; margin-bottom: calc(var(--size) * .014); }

  .details { position: absolute; z-index: 1; left: calc(var(--aside) * 2); right: 0; top: var(--words); padding-inline: 1.5rem; }
  @media (max-width: 760px) and (min-aspect-ratio: 1/1), (max-width: 360px) and (max-height: 640px) { /* both buttons side by side */
    .details { padding-inline: .5rem; }
    .details :global(.btn) { padding-inline: .8rem; font-size: .9rem; }
  }

  @media (prefers-reduced-motion: no-preference) {
    /* Every move starts and stops at a distance scrolled, in hundredths of the screen. 0 is when the curtain begins to part. */
    .palace, .title, .rings { --from: 0; --to: 227; }
    .first, .turn, .turn img, .last { --from: 118; --to: 227; }
    .bokeh { --from: 125; --to: 208; }
    .date { --from: 227; --to: 253; }
    .details { --from: 234; --to: 262; }

    /* Longhands only: the build tool turns a nameless `animation:` line into `animation: none`. */
    .palace, .title, .rings, .first, .turn, .turn img, .last, .bokeh, .date, .details {
      animation-timing-function: linear; animation-fill-mode: both; animation-play-state: paused;
      animation-delay: calc(var(--from) * .025s); animation-duration: calc((var(--to) - var(--from)) * .025s);
    }
    .stage:global(.in) :is(.palace, .title, .rings, .first, .turn, .turn img, .last, .bokeh, .date, .details) { animation-play-state: running; }

    .palace { animation-name: approach; }
    .title { animation-name: rise; }
    .rings { animation-name: near; }
    .first { animation-name: go; }
    .last { animation-name: come; }
    .turn { animation-name: during; }
    .no-turn .first { animation-name: late; }
    .no-last .turn { animation-name: stay; }
    .no-turn.no-last .first { animation-name: none; opacity: 1; }
    .turn img { animation-name: across, down; animation-timing-function: steps(6, jump-none); animation-iteration-count: 6, 1; }
    .bokeh, .date { animation-name: appear; }
    .details { animation-name: settle; }
    .turn img { animation-duration: calc((var(--to) - var(--from)) * .025s / 6), calc((var(--to) - var(--from)) * .025s); }

    @keyframes approach {
      0% { transform: scale(1); }
      52% { transform: scale(1.03); animation-timing-function: ease-in-out; }
      100% { transform: translate(var(--palace-end)) scale(var(--palace-big)); }
    }
    /* One title all the way: above the rings, over his diamond as it swings by, then beside them. */
    @keyframes rise {
      0%, 52% { transform: translate(var(--title-open)) translateY(-50%) scale(1); animation-timing-function: ease-in; }
      70% { transform: translate(var(--title-over)) translateY(-50%) scale(.96); animation-timing-function: ease-out; }
      94%, 100% { transform: translate(var(--title-end)) translateY(-50%) scale(var(--title-small)); }
    }
    @keyframes near {
      0% { transform: translate(calc(var(--aside) - var(--size) * .035), 0) translate(var(--rings-open)) scale(calc(var(--rings-small) * .74)); animation-timing-function: ease-out; }
      38%, 52% { transform: translate(calc(var(--aside) - var(--size) * .035), 0) translate(var(--rings-open)) scale(var(--rings-small)); animation-timing-function: ease-in-out; }
      100% { transform: none; }
    }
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

    /* Someone using the keyboard gets the last picture at once, not a button that is still on its way. */
    @supports not (animation-timeline: view()) {
      .stage:has(:global(:focus-visible)) :is(.palace, .title, .rings, .first, .turn, .turn img, .last, .bokeh, .date, .details) { animation: none; }
    }

    /* Where the browser can tie motion to the scroll, the scene stays on screen and the guest plays it. */
    @supports (animation-timeline: view()) {
      .cocktail { --long: 420; } /* see --join below */
      .spot { top: 280svh; }
      .stage { height: var(--tall); }
      .palace, .title, .rings, .first, .turn, .turn img, .last, .bokeh, .date, .details {
        animation-duration: auto; animation-delay: 0s; animation-play-state: running; animation-timeline: --scene;
        animation-range: contain calc(var(--from) / var(--long) * 100%) contain calc(var(--to) / var(--long) * 100%);
      }
      /* The writing goes first, so it never stands over the hall's. */
      @media (min-height: 500px) {
        .title, .date, .details {
          animation-fill-mode: both, forwards; animation-timing-function: linear;
          animation-range: contain calc(var(--from) / var(--long) * 100%) contain calc(var(--to) / var(--long) * 100%), contain calc(283 / var(--long) * 100%) contain calc(299 / var(--long) * 100%);
        }
        .title { animation-name: rise, gone; }
        .date { animation-name: appear, gone; }
        .details { animation-name: settle, gone; }
        @keyframes gone { from { opacity: 1; } to { opacity: 0; pointer-events: none; } }

        /* Through his ring. The wedding stands still behind from 310 (--long less --join). From 300 the pair turns,
           36 pictures to 356, while the middle of his opening comes to the middle of the screen. Edge-on there is
           nothing to see through it; as it opens again the hall is inside. From 328 it comes nearer, and goes through by 412. */
        .cocktail { --join: 110; }
        .cocktail.ready .stage {
          --bx: calc(50% - var(--aside) + var(--size) * .035); --by: calc(var(--feet) - var(--size) * .25); /* the middle of the box */
          --tx: calc(var(--aside) - var(--size) * .035); --ty: calc(var(--tall) / 2 - var(--by));          /* and its way to mid-screen */
          animation-name: spin, centre, through, done; animation-duration: auto; animation-timeline: --scene;
          animation-timing-function: linear; animation-fill-mode: both, both, both, forwards;
          animation-range: contain calc(300 / var(--long) * 100%) contain calc(356 / var(--long) * 100%), contain calc(300 / var(--long) * 100%) contain calc(356 / var(--long) * 100%),
            contain calc(328 / var(--long) * 100%) contain calc(412 / var(--long) * 100%), contain calc(413 / var(--long) * 100%) contain calc(415 / var(--long) * 100%);
        }
        .ready .backdrop { /* the opening, a little under the gold so no edge of the palace shows inside it */
          mask-image: radial-gradient(
            max(.01px, var(--rx, 0) * var(--size) * .0131 * var(--zoom)) max(.01px, var(--ry, 0) * var(--size) * .0131 * var(--zoom))
            at calc(var(--bx) + var(--move) * var(--tx) + (var(--cx, 50) - 50) * var(--size) * .0125 * var(--zoom))
               calc(var(--by) + var(--move) * var(--ty) + (var(--cy, 50) - 50) * var(--size) * .0125 * var(--zoom)),
            transparent 99.5%, #000);
        }
        .ready .dive {
          transform: translate(calc(var(--move) * var(--tx)), calc(var(--move) * var(--ty))) scale(var(--zoom));
          animation-name: shown, gone; animation-duration: auto; animation-timing-function: linear; animation-fill-mode: none, forwards; animation-timeline: --scene;
          animation-range: contain calc(300 / var(--long) * 100%) contain 100%, contain calc(403 / var(--long) * 100%) contain calc(413 / var(--long) * 100%); /* nothing of either ring is left in a corner */
        }
        .ready .rings { /* its last picture hands over to the first of the turn */
          animation-name: near, unseen; animation-fill-mode: both, forwards; animation-timing-function: linear;
          animation-range: contain calc(var(--from) / var(--long) * 100%) contain calc(var(--to) / var(--long) * 100%), contain calc(300 / var(--long) * 100%) contain calc(301 / var(--long) * 100%);
        }
        .ready :is(.sheet, .face) { animation-duration: auto; animation-timeline: --scene; animation-fill-mode: forwards; animation-range: contain calc(355.8 / var(--long) * 100%) contain calc(356 / var(--long) * 100%); }
        .ready .sheet { animation-name: hidden; }
        .ready .face { animation-name: seen; }
        @keyframes shown { from, to { visibility: visible; } }
        @keyframes hidden { from, to { visibility: hidden; } }
        @keyframes seen { from, to { opacity: 1; } }
        @keyframes unseen { from, to { opacity: 0; } }
        /* Out of sight but still in the page, so the keyboard can go back to its buttons. */
        @keyframes done { from, to { opacity: 0; pointer-events: none; } }
        @keyframes centre { from { --move: 0; animation-timing-function: ease-in-out; } to { --move: 1; } }
        /* They come nearer while still going round, then faster and faster through. */
        @keyframes through { 0% { --zoom: 1; animation-timing-function: ease-in; } 33.3% { --zoom: 1.35; } 55% { --zoom: 2.2; } 77% { --zoom: 3.9; } 100% { --zoom: 7; } }
        @keyframes spin {
          0.000% { --col: 0; --row: 0; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          2.778% { --col: 1; --row: 0; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          5.556% { --col: 2; --row: 0; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          8.333% { --col: 3; --row: 0; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          11.111% { --col: 4; --row: 0; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          13.889% { --col: 5; --row: 0; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          16.667% { --col: 0; --row: 1; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          19.444% { --col: 1; --row: 1; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          22.222% { --col: 2; --row: 1; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          25.000% { --col: 3; --row: 1; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          27.778% { --col: 4; --row: 1; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          30.556% { --col: 5; --row: 1; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          33.333% { --col: 0; --row: 2; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          36.111% { --col: 1; --row: 2; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          38.889% { --col: 2; --row: 2; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          41.667% { --col: 3; --row: 2; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          44.444% { --col: 4; --row: 2; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          47.222% { --col: 5; --row: 2; --cx: 50; --cy: 50; --rx: 0; --ry: 0; }
          50.000% { --col: 0; --row: 3; --cx: 45.57; --cy: 48.57; --rx: 0.0; --ry: 20.55; }
          52.778% { --col: 1; --row: 3; --cx: 46.34; --cy: 48.67; --rx: 0.0; --ry: 20.51; }
          55.556% { --col: 2; --row: 3; --cx: 46.43; --cy: 48.74; --rx: 1.41; --ry: 20.45; }
          58.333% { --col: 3; --row: 3; --cx: 46.53; --cy: 48.82; --rx: 4.28; --ry: 20.38; }
          61.111% { --col: 4; --row: 3; --cx: 46.66; --cy: 48.91; --rx: 7.0; --ry: 20.32; }
          63.889% { --col: 5; --row: 3; --cx: 46.83; --cy: 49.01; --rx: 9.51; --ry: 20.27; }
          66.667% { --col: 0; --row: 4; --cx: 47.04; --cy: 49.11; --rx: 11.77; --ry: 20.22; }
          69.444% { --col: 1; --row: 4; --cx: 47.29; --cy: 49.22; --rx: 13.74; --ry: 20.18; }
          72.222% { --col: 2; --row: 4; --cx: 47.58; --cy: 49.34; --rx: 15.41; --ry: 20.15; }
          75.000% { --col: 3; --row: 4; --cx: 47.89; --cy: 49.46; --rx: 16.79; --ry: 20.13; }
          77.778% { --col: 4; --row: 4; --cx: 48.22; --cy: 49.57; --rx: 17.9; --ry: 20.11; }
          80.556% { --col: 5; --row: 4; --cx: 48.53; --cy: 49.68; --rx: 18.75; --ry: 20.09; }
          83.333% { --col: 0; --row: 5; --cx: 48.83; --cy: 49.77; --rx: 19.38; --ry: 20.09; }
          86.111% { --col: 1; --row: 5; --cx: 49.1; --cy: 49.85; --rx: 19.82; --ry: 20.08; }
          88.889% { --col: 2; --row: 5; --cx: 49.41; --cy: 49.91; --rx: 20.03; --ry: 20.08; }
          91.667% { --col: 3; --row: 5; --cx: 49.73; --cy: 49.96; --rx: 20.06; --ry: 20.08; }
          94.444% { --col: 4; --row: 5; --cx: 49.93; --cy: 49.99; --rx: 20.07; --ry: 20.08; }
          97.222%, 100% { --col: 5; --row: 5; --cx: 50.0; --cy: 50.0; --rx: 20.07; --ry: 20.08; }
        }
      }
    }
  }
  @property --move { syntax: '<number>'; inherits: true; initial-value: 0; }
  @property --zoom { syntax: '<number>'; inherits: true; initial-value: 1; }
  @media (max-height: 499.98px) { .cocktail { --long: 300; } }
</style>
