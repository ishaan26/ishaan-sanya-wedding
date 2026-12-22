<script>
  import Petals from './Petals.svelte';
  import Venue from './Venue.svelte';
  import Countdown from './Countdown.svelte';
  import { EYE, HAZE, court } from './scenes.js';
  import { arrive, reveal } from './arrive.js';
  let { ev } = $props();

  // One take, from the closed doors to the date and venue. Styles below without a moving timeline are the last picture.
  const near = (d, z) => +(d / (d - z)).toFixed(4);
  // Where a mirrored neighbour goes: the picture is turned over at the left (-180) or right (1260) edge of the drawing.
  const flip = (edge, x, w) => `${((2 * edge - 2 * x - w) / w * 100).toFixed(3)}%`;
  const mandap = court.layers.find(l => l.n === 'mandap').d;
  // The red varmala is drawn twice: its lower half again on top of the white one, so that the two are linked.
  const malas = [['red', 'mala0'], ['white', 'mala1'], ['red over', 'mala0']];
</script>

{#snippet picture(name, side = '')}
  <picture class={side}>
    <source media="(max-width: 760px)" srcset="art/wedding/m/{name}.webp">
    <img src="art/wedding/a/{name}.webp" alt="" loading="lazy" decoding="async">
  </picture>
{/snippet}

<section
  class="wedding" id={ev.id} aria-label="The wedding of Ishaan and Sanya" {@attach arrive}
  style:--m0={near(mandap, court.from)} style:--m1={near(mandap, court.to)} style:--m2={near(mandap, court.end)}
>
  <div class="stage">
    {#each court.layers as { r: [x, y, w, h], n, d, row } (n)}
      <div
        class="layer"
        style:--x={x - 540} style:--y={y} style:--w={w} style:--h={h} style:--ox={EYE[0] - x} style:--oy={EYE[1] - y}
        style:--s0={near(d, court.from)} style:--s1={near(d, court.to)} style:--s2={near(d, court.end)}
        style:--before={flip(-180, x, w)} style:--after={flip(1260, x, w)}
      >
        {@render picture(n)}
        {#if row}
          {@render picture(n, 'before')}
          {@render picture(n, 'after')}
        {/if}
      </div>
    {/each}
    <Petals />
    <div
      class="haze" style:--x={HAZE[0] - 540} style:--y={HAZE[1]} style:--w={HAZE[2]} style:--h={HAZE[3]}
      style:--ox={EYE[0] - HAZE[0]} style:--oy={EYE[1] - HAZE[1]}
    >
      <img src="art/wedding/haze.webp" alt="" loading="lazy" decoding="async">
    </div>

    <div class="title">
      <p>{ev.lead}</p>
      <h2>{ev.title}</h2>
    </div>

    <div class="malas">
      {#each malas as [side, name] (side)}
        <div class={['mala', side]}>{@render picture(name)}</div>
      {/each}
      <p class="date">
        <span class="dow">{ev.weekday}</span>
        <span class="num">{ev.num}</span>
        <span class="mon">{ev.month}<br>{ev.year}</span>
      </p>
    </div>

    <div class="details" onfocusin={reveal}>
      <Venue {ev} />
      <Countdown to={ev.t0} until={ev.t1} />
    </div>

    <div class="doors" aria-hidden="true">
      <div class="leaf left"></div>
      <div class="leaf right"></div>
    </div>
  </div>
</section>

<style>
  /* Lengths are in drawing units, times --u. Phones fit the drawing's height; wider screens crop in to the arch.
     Where things stand, wide screens first: "open" is when the doors have just opened, "end" is the last picture. */
  .wedding {
    --u: max(100svh / 1920, 100vw / 4200, min(100vw / 1000, 100svh / 1560));
    --cy: 1000;
    --on: var(--wine-deep); --on-soft: #65313d; --fill: var(--wine); --fill-hover: var(--wine-deep); --on-fill: #fff6ea;
    --venue-items: center; --venue-text: center;
    --venue-time: clamp(1.4rem, 4svh, 2.1rem); --venue-place: clamp(1.9rem, min(4.2vw, 6svh), 3.2rem); --venue-gap: 3svh;
    --count-size: clamp(2rem, 5.6svh, 3.2rem); --count-words: 1.35rem;
    --aside: min(22vw, 46svh);                  /* how far the varmalas and the words stand either side of the middle */
    --size: 1000; --malas-y: 0svh;              /* the linked varmalas: width in drawing units, and how far below the middle */
    --title-open: 0, calc((410 - var(--cy)) * var(--u)); --title-end: calc(var(--aside) * -1), -26svh; --title-small: 1;
    --words: 36svh; --gap: 4svh;
  }
  @media (max-aspect-ratio: 4/3) { .wedding { --size: 820; } }
  @media (max-aspect-ratio: 1/1) {
    .wedding {
      --cy: 960; --aside: 0px;
      --size: 490; --malas-y: -15svh;
      --title-open: 0, calc((350 - var(--cy)) * var(--u)); --title-end: 0, -42.5svh; --title-small: .8;
      --venue-time: 1.5rem; --venue-place: clamp(1.9rem, min(8.6vw, 5svh), 3rem); --venue-near: .5rem; --venue-gap: 2.2svh;
      --words: 57svh; --gap: 2.6svh;
    }
  }
  @media (max-aspect-ratio: 3/5) { .wedding { --size: 540; } }
  @media (max-aspect-ratio: 1/2) { .wedding { --size: 610; } }
  @media (max-aspect-ratio: 1/1) and (min-width: 600px) { .wedding { --size: 540; --malas-y: -14.5svh; --words: 60svh; } }
  /* Small phones, and phones held sideways. */
  @media (max-height: 720px) and (max-aspect-ratio: 1/1), (max-height: 480px) {
    .wedding { --venue-time: 1.4rem; --venue-place: 1.9rem; --venue-near: .3rem; --venue-gap: .8rem; --venue-btn: 44px; --count-size: 2rem; --count-cap: none; }
  }
  @media (max-height: 600px) and (max-aspect-ratio: 1/1) { .wedding { --size: 470; --malas-y: -18svh; --words: 52svh; --gap: 2svh; } }
  @media (max-width: 350px) { .wedding { --size: 540; --venue-place: 1.7rem; --venue-flow: row; --count-gap: .3rem; } }
  @media (max-height: 480px) and (min-aspect-ratio: 1/1) {
    .wedding { --title-end: calc(var(--aside) * -1), -37svh; --words: 27svh; --gap: 2.5svh; --venue-time: 1.2rem; --venue-place: 1.6rem; --venue-near: .1rem; --venue-gap: .5rem; }
  }

  .stage { position: relative; height: 100svh; overflow: hidden; overflow: clip; isolation: isolate; background: linear-gradient(#e2cfb6, #eee1cf 58%, #ead2b2 62%); }

  .layer, .haze {
    position: absolute;
    left: calc(50% + var(--x) * var(--u)); top: calc(50% + (var(--y) - var(--cy)) * var(--u));
    width: calc(var(--w) * var(--u)); height: calc(var(--h) * var(--u));
    transform-origin: calc(var(--ox) * var(--u)) calc(var(--oy) * var(--u));
  }
  .layer { transform: scale(var(--s2)); }
  .haze { z-index: 1; } /* over the petals, so that none falls across the words */
  .layer picture, .layer img, .haze img { position: absolute; inset: 0; width: 100%; height: 100%; max-width: none; }
  /* The arch wall carries on to both sides as a row of arches. Each neighbour is a mirror image, so the joins do not show. */
  .before { translate: calc(var(--before) + 3px) 0; scale: -1 1; }
  .after { translate: calc(var(--after) - 3px) 0; scale: -1 1; }
  @media (max-aspect-ratio: 1/1) { .before, .after { display: none; } } /* off screen on phones */
  .haze::after { content: ''; position: absolute; inset: 0; background: rgb(248 238 222 / 0.6); }

  .title {
    position: absolute; z-index: 1; left: 0; top: 50%; width: 100%;
    transform: translate(var(--title-end)) translateY(-50%) scale(var(--title-small));
    display: grid; justify-items: center; gap: calc(12 * var(--u)); text-align: center; color: var(--wine-deep); pointer-events: none;
  }
  .title p { font-family: var(--serif); font-size: max(1.1rem, calc(44 * var(--u))); line-height: 1.1; }
  h2 { font-family: var(--serif); font-weight: 600; font-size: calc(116 * var(--u)); line-height: 1; white-space: nowrap; }

  /* The two varmalas, linked around the date. */
  .malas {
    position: absolute; z-index: 1; left: calc(50% + var(--aside)); top: calc(50% + var(--malas-y)); translate: -50% -50%;
    width: calc(var(--size) * var(--u)); aspect-ratio: 1 / 1.29; container-type: inline-size; pointer-events: none;
  }
  .mala { position: absolute; width: 86%; }
  .mala img { width: 100%; }
  .mala:not(.over) img { filter: drop-shadow(0 2.6cqw 2.2cqw rgb(90 60 30 / 0.3)); }
  .red { left: 0; top: 0; }
  .white { right: 0; top: 0.2%; }
  .over { clip-path: inset(50% -10% -10% -10%); }
  .date { position: absolute; inset: 2% 0 0; display: grid; align-content: center; justify-items: center; text-align: center; font-family: var(--serif); color: var(--wine-deep); line-height: 1; }
  .dow { font-size: max(.85rem, 5.8cqw); margin-bottom: -1.5cqw; translate: .7cqw 0; } /* the opening leans right up here */
  .num { font-size: 36cqw; line-height: 0.88; color: var(--wine); font-variant-numeric: lining-nums; margin-bottom: 2cqw; }
  .mon { font-size: max(.85rem, 5.6cqw); line-height: 1.12; }

  .details {
    position: absolute; z-index: 1; left: 0; right: calc(var(--aside) * 2); top: var(--words); padding-inline: 1rem;
    display: grid; gap: var(--gap); justify-items: center;
  }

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

    /* Every move starts and stops at a point between 0 and 100 on the one timeline. */
    .layer, .title, .mala { --from: 0; --to: 100; }
    .leaf { --from: 4; --to: 30; }
    .haze { --from: 48; --to: 82; }
    .date { --from: 78; --to: 86; }
    .details { --from: 82; --to: 91; }

    /* Longhands only: the build tool turns a nameless `animation:` line into `animation: none`. */
    .layer, .haze, .title, .mala, .date, .details, .leaf {
      animation-timing-function: linear; animation-fill-mode: both; animation-play-state: paused;
      animation-delay: calc(var(--from) * .08s); animation-duration: calc((var(--to) - var(--from)) * .08s);
    }
    .wedding:global(.in) :is(.layer, .haze, .title, .mala, .date, .details, .leaf) { animation-play-state: running; }

    .layer { animation-name: walk; }
    .haze { animation-name: soften, follow; }
    .title { animation-name: aside; }
    .mala { animation-name: link; }
    .date { animation-name: appear; }
    .details { animation-name: settle; }
    .left { animation-name: open-left; }
    .right { animation-name: open-right; }

    /* 48 is where the varmalas leave the chairs. Until then they and the mandap grow at the same steady pace. */
    @keyframes walk {
      0% { transform: scale(var(--s0)); }
      48% { transform: scale(var(--s1)); animation-timing-function: ease-out; }
      82%, 100% { transform: scale(var(--s2)); }
    }
    @keyframes soften { from { opacity: 0; } 70%, to { opacity: 1; } }
    @keyframes follow { from { transform: scale(calc(var(--m1) / var(--m2))); animation-timing-function: ease-out; } to { transform: none; } }
    @keyframes aside {
      0%, 52% { transform: translate(var(--title-open)) translateY(-50%) scale(1); animation-timing-function: ease-in-out; }
      80%, 100% { transform: translate(var(--title-end)) translateY(-50%) scale(var(--title-small)); }
    }

    /* Each varmala starts on its own chair: --chair is how far that chair is from the middle, and 417 how far below the
       point the camera walks towards. --side is -1 for the red one on the left, 1 for the white one on the right. */
    .red { --chair: -99; --side: -1; }
    .white { --chair: 95; --side: 1; }
    .mala {
      --home-x: calc(var(--aside) + var(--side) * .07 * var(--size) * var(--u));
      --hung: calc(123 / (.86 * var(--size)));
    }
    @keyframes link {
      0% {
        transform: translate(calc(var(--chair) * var(--m0) * var(--u) - var(--home-x)), calc((1010 - var(--cy) + 417 * var(--m0)) * var(--u) - var(--malas-y)))
          scale(calc(var(--hung) * var(--m0)));
      }
      48% {
        transform: translate(calc(var(--chair) * var(--m1) * var(--u) - var(--home-x)), calc((1010 - var(--cy) + 417 * var(--m1)) * var(--u) - var(--malas-y)))
          scale(calc(var(--hung) * var(--m1)));
        animation-timing-function: ease-in-out;
      }
      65% {
        transform: translate(calc(var(--side) * .34 * var(--size) * var(--u)), calc(.1 * var(--size) * var(--u))) scale(.66) rotate(calc(var(--side) * 14deg));
        animation-timing-function: ease-in-out;
      }
      82%, 100% { transform: translate(0px, 0px) scale(1) rotate(0deg); }
    }
    @keyframes appear { from { opacity: 0; } to { opacity: 1; } }
    @keyframes settle { from { opacity: 0; transform: translateY(5svh); pointer-events: none; animation-timing-function: ease-out; } to { opacity: 1; transform: none; pointer-events: auto; } }
    @keyframes open-left { 0% { transform: none; visibility: visible; } 99% { transform: rotateY(-90deg); visibility: visible; } 100% { transform: rotateY(-94deg); visibility: hidden; } }
    @keyframes open-right { 0% { transform: none; visibility: visible; } 99% { transform: rotateY(90deg); visibility: visible; } 100% { transform: rotateY(94deg); visibility: hidden; } }

    /* Where the browser can tie motion to the scroll, the scene stays on screen and the guest walks it. */
    @supports (animation-timeline: view()) {
      .wedding { height: 420svh; scroll-margin-top: -116svh; view-timeline: --walk block; } /* links land with the doors open */
      .stage { position: sticky; top: 0; }
      .layer, .haze, .title, .mala, .date, .details, .leaf {
        animation-duration: auto; animation-delay: 0s; animation-play-state: running; animation-timeline: --walk;
        animation-range: contain calc(var(--from) * 1%) contain calc(var(--to) * 1%);
      }
    }
  }
</style>
