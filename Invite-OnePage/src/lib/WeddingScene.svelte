<script>
  import Venue from './Venue.svelte';
  import Countdown from './Countdown.svelte';
  import { arrive, reveal } from './arrive.js';

  // An ivory palace hall at night. Every piece stands at its own depth and one camera walks past them all,
  // so near arches go by faster than far ones. The invitation hangs under the last arch, and the names stay
  // in sight all the way to it.
  let { ev } = $props();
  let scene;
  const names = $derived(ev.title.split(' & '));
  const arches = [0, 1, 2, 3];
  const bays = arches.slice(0, -1);
  const last = bays.length - 1; // everything before this is behind the guest once they have arrived
</script>

{#snippet couple()}
  <span class="lead">{ev.lead}</span>
  <span class="names">{names[0]}{#if names[1]} <span class="amp">&amp;</span> {names[1]}{/if}</span>
{/snippet}

{#snippet arch(n, more)}
  <picture class={['arch', more]} style:--n={n} aria-hidden="true">
    <source media="(max-aspect-ratio: 19/20)" srcset="art/wedding/hall/arch-tall.webp">
    <img src="art/wedding/hall/arch-wide.webp" alt="" loading="lazy" decoding="async">
  </picture>
{/snippet}

{#snippet candles(n, side, more)}
  <div class={['candles', side, more]} style:--n={n} aria-hidden="true"><img src="art/wedding/hall/candles.webp" alt="" loading="lazy" decoding="async"></div>
{/snippet}

{#snippet hang(n, more)}
  <picture class={['hang', more]} style:--n={n} aria-hidden="true">
    <source media="(max-aspect-ratio: 19/20)" srcset="art/wedding/hall/hang-tall.webp">
    <img src="art/wedding/hall/hang-wide.webp" alt="" loading="lazy" decoding="async">
  </picture>
{/snippet}

<section class="wedding" aria-label={ev.name} style:--bays={bays.length} bind:this={scene}>
  <!-- The families' words end on "their son", and the names finish the sentence. They stand in the first arch and rise
       away as the walk begins. Where nothing can follow the scroll, that arch (the porch) stands still above the last one. -->
  <div class="family">
    <div class="porch" aria-hidden="true">
      {@render arch(0)}
      {@render hang(0)}
      {#each ['left', 'right'] as side (side)}{@render candles(0, side)}{/each}
    </div>
    <div class="lines">
      <p>With the blessings of</p>
      {#each ev.blessings as [one, two] (one)}
        <p class="elders">{one} &amp; {two}</p>
      {/each}
      <p class="hosts">{ev.hosts}</p>
      <p>joyfully invite you to celebrate the wedding of their son</p>
    </div>
  </div>
  <div class="spot" id={ev.id}></div>

  <div class="stage" {@attach arrive}>
    <div class="space" aria-hidden="true"><div class="walk"><div class="floor"></div></div></div>

    <div class="space">
      <div class="walk">
        <div class="wall" aria-hidden="true"></div>

        <div class="letter">
          <h2 class="title">{@render couple()}</h2>
          <div class="garland">
            <img src="art/wedding/hall/garland.webp" alt="" width="900" height="900" loading="lazy" decoding="async">
            <time class="date" datetime={ev.start}>
              <span>{ev.weekday}</span>
              <span class="day">{ev.num}</span>
              <span>{ev.month} {ev.year}</span>
            </time>
          </div>
          <div class="place" onfocusin={reveal}><Venue {ev} /></div>
          <div class="countdown"><Countdown to={ev.t0} until={ev.t1} /></div>
        </div>

        {#each arches.toReversed() as n (n)}
          {#if n < bays.length}
            {#each ['left', 'right'] as side (side)}
              <div class={['lantern', side, n < last ? 'passed' : 'near']} style:--n={n} aria-hidden="true"><img src="art/wedding/hall/lantern.webp" alt="" loading="lazy" decoding="async"></div>
              {@render candles(n, side, { passed: n < last })}
            {/each}
            {@render hang(n, { passed: n < last, final: n === last - 1 })}
          {/if}
          {@render arch(n, { passed: n <= last, final: n === last })}
          <div class="night" style:--n={n} aria-hidden="true"></div>
        {/each}

        <div class="dusk" aria-hidden="true"></div>
        <div class="door left passed" aria-hidden="true"></div>
        <div class="door right passed" aria-hidden="true"></div>
        {@render hang(-1, 'first passed')}
      </div>
    </div>

    <div class="welcome">
      <p class="title" aria-hidden="true">{@render couple()}</p>
      <button class="cue" onclick={() => scene.scrollIntoView({ block: 'end' })}>
        Venue &amp; time
        <svg viewBox="0 0 36 14" width="32" height="13" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">
          <path d="M2 2Q12 3 18 11Q24 3 34 2" />
        </svg>
      </button>
    </div>
  </div>
</section>

<style>
  /* The families' words, in the first arch: their last line ends at --line. */
  .family { position: relative; z-index: 2; height: var(--H); background: var(--night); }
  .porch { position: absolute; inset: 0; overflow: hidden; }
  .lines {
    position: absolute; bottom: calc(100% - var(--line) - var(--sink, 7) * var(--u)); left: calc(50% - var(--way) * .42); width: calc(var(--way) * .84);
    display: grid; justify-items: center; row-gap: calc(.7 * var(--u)); padding-bottom: calc(1.2 * var(--u)); text-align: center;
    color: var(--on); font: 600 var(--words)/1.2 var(--serif); font-variant-numeric: lining-nums;
  }
  .lines p { max-width: 21em; text-wrap: balance; }
  .lines .elders { font-size: var(--elders); color: #dcc09a; white-space: nowrap; }
  .lines .hosts { margin-top: calc(1.6 * var(--u)); font-size: var(--hosts); line-height: 1.05; }
  /* The dark runs over the join with the next arch, and over the end of the scene before this one. */
  .family::after { content: ''; position: absolute; inset: calc(100% - 8 * var(--u)) 0 -12svh; background: linear-gradient(transparent, var(--night) 40%, transparent); pointer-events: none; }
  .wedding::before { content: ''; position: absolute; z-index: 2; inset: 0 0 auto; height: 24svh; background: linear-gradient(var(--night), transparent); pointer-events: none; }

  /* The hall is measured on the picture the guest ends on. --H is its height, and depths are in the same unit:
     an arch at --gap stands that many screen heights behind the one before it. */
  .wedding {
    position: relative; --H: max(100svh, 560px); --u: calc(var(--H) / 100);
    --base: 93;                                  /* where the floor meets the last arch, in hundredths of the height */
    --eye: 60;                                   /* eye level, where everything in the distance meets */
    --gap: .55; --start: .25;                    /* between two arches; how far back the walk begins */
    --aw: 110vw; --ah: calc(103 * var(--u));      /* the arch picture, without its extra wall and reflection */
    --leaf: .19; --side: .15; --over: .4; --open: .45;/* extra wall at each side and above; share of the width that is open */
    --way: calc(var(--aw) * var(--open)); --lamps: 43% 0 17%; --halo: calc(34 * var(--u)); --hang: 902 / 912; --low: 28; --last: 37;
    --line: calc(48 * var(--u)); --words: min(calc(2.9 * var(--u)), calc(var(--way) * .047)); --elders: min(calc(3.5 * var(--u)), calc(var(--way) * .047)); --hosts: min(calc(5.4 * var(--u)), calc(var(--way) * .096)); /* the families' lines, never wider than the first arch */
    --night: #05091a; --ivory-lit: #f8eddc;
    --on: var(--ivory-lit); --on-soft: #e6d6c2; --fill: var(--ivory-lit); --fill-hover: #fff; --on-fill: #33211f;
    --wine: var(--ivory-lit); --wine-deep: var(--ivory-lit); /* the countdown's own two colours */
    --ring: calc(21 * var(--u));
    --top: calc(15.5 * var(--u)); --lead: calc(2.7 * var(--u)); --names: min(calc(6.6 * var(--u)), calc(var(--way) * .1));
    --large: 1.45; --lift: calc(13 * var(--u)); /* the names at the door: how much larger, and how much lower */
    --venue-items: center; --venue-text: center;
    --venue-time: calc(2.8 * var(--u)); --venue-place: min(calc(4.6 * var(--u)), calc(var(--way) * .089));
    --venue-near: calc(.9 * var(--u)); --venue-gap: calc(1.8 * var(--u)); --venue-btn: clamp(44px, calc(5 * var(--u)), 52px);
    background: var(--night);
    --count-size: calc(4 * var(--u)); --count-words: calc(2.2 * var(--u)); --count-gap: 1.6rem;
  }
  .stage { position: relative; height: var(--H); overflow: hidden; overflow: clip; isolation: isolate; background: var(--night); color: var(--on); }
  .space { position: absolute; inset: 0 0 auto; height: var(--H); perspective: var(--H); perspective-origin: 50% calc(var(--eye) * 1%); }
  .walk { position: absolute; inset: 0; transform-style: preserve-3d; transform: translateZ(calc(var(--bays) * var(--gap) * var(--H))); }
  .floor, .wall, .letter, .arch, .hang, .night, .lantern, .candles { position: absolute; transform: translateZ(calc(var(--z) * -1 * var(--H))); }
  .space :not(.letter, .letter :global(*)) { pointer-events: none; }
  .walk, .space { pointer-events: none; }
  .letter { pointer-events: auto; }

  .floor {
    --z: calc(var(--bays) * var(--gap) + .2);
    left: -40vw; width: 180vw; top: calc(var(--base) * var(--u)); height: calc((var(--bays) * var(--gap) + 1.2) * var(--H));
    transform-origin: 50% 0; transform: translateZ(calc(var(--z) * -1 * var(--H))) rotateX(90deg);
    background:
      radial-gradient(closest-side, #ffb566a6, #ff9f4640 45%, transparent) calc(50% - var(--way) * .44) calc(var(--gap) * .4 * var(--H)) / calc(var(--way) * .9) calc(var(--gap) * var(--H)) repeat-y,
      radial-gradient(closest-side, #ffb566a6, #ff9f4640 45%, transparent) calc(50% + var(--way) * .44) calc(var(--gap) * .4 * var(--H)) / calc(var(--way) * .9) calc(var(--gap) * var(--H)) repeat-y,
      url('/art/wedding/hall/floor.webp') 50% 0 / var(--way) auto;
  }
  .wall {
    --z: calc(var(--bays) * var(--gap) + .12);
    left: calc(50% - var(--way) * .6); width: calc(var(--way) * 1.2); bottom: calc((95 - var(--base) - var(--drop, 0)) * var(--u)); height: calc((107 + var(--drop, 0)) * var(--u));
    background: url('/art/wedding/hall/wall.webp') 50% 100% / cover;
  }
  .arch {
    --z: calc(var(--n) * var(--gap) + .02);
    left: calc(50% - var(--aw) * (.5 + var(--side))); width: calc(var(--aw) * (1 + 2 * var(--side)));
    top: calc(var(--base) * var(--u) - var(--ah) * (1 + var(--over))); height: calc(var(--ah) * (1.25 + var(--over)));
  }
  /* The dark between two arches. It lifts as the candles in that part of the hall are lit. */
  .night {
    --z: calc(var(--n) * var(--gap) - .02); --air: calc(.07 * min(1, var(--bays) - var(--n)));
    display: none; opacity: var(--air);
    /* Drawn small and stretched ten times: at full size these would fill a phone's graphics memory. */
    left: 35vw; width: 30vw; bottom: calc((100 - var(--base)) * var(--u)); height: calc(20 * var(--u));
    transform: translateZ(calc(var(--z) * -1 * var(--H))) scale(10); transform-origin: 50% 100%;
  }
  .night::before {
    content: ''; position: absolute; inset: 0; background: linear-gradient(to top, transparent, var(--night) calc(1.4 * var(--u)));
  }

  /* Strings of jasmine and tuberose from the ceiling, in front of the next arch. Short in the middle: the names go there. */
  .hang {
    --z: calc((var(--n) + .8) * var(--gap));
    left: calc(50% - var(--way) * .5); width: var(--way); aspect-ratio: var(--hang); bottom: calc((100 - var(--eye) + var(--low)) * var(--u));
  }
  .hang:is(.first, :not(.passed)) { --low: var(--last); } /* the first and last rows hang higher, clear of the words */

  .left { --x: -1; }
  .right { --x: 1; }
  .arch img, .hang img, .lantern img, .candles img { position: absolute; inset: 0; width: 100%; height: 100%; max-width: none; }
  .lantern::before, .candles::before {
    content: ''; position: absolute; left: 50%; top: var(--flame); width: var(--halo); aspect-ratio: 1; translate: -50% -50%;
    z-index: -1; background: radial-gradient(closest-side, #ffc67a8c, #ffac553d 24%, #ff9a4512 58%, transparent);
  }
  /* The wall lamps, and on wide screens the oil lamps in the niches: where each one shines in the picture. */
  .arch::before {
    content: ''; position: absolute; z-index: 1; inset: var(--lamps); --light: #ffb8641f, #ffae5a3d 16%, #ffa24a1f 48%, transparent;
    background: radial-gradient(circle calc(15 * var(--u)) at 30.2% 36%, var(--light)), radial-gradient(circle calc(15 * var(--u)) at 69.8% 36%, var(--light)),
      radial-gradient(calc(17 * var(--u)) calc(12 * var(--u)) at 19.8% 67%, var(--light)), radial-gradient(calc(17 * var(--u)) calc(12 * var(--u)) at 80.2% 67%, var(--light));
  }
  .lantern {
    --z: calc((var(--n) + .5) * var(--gap)); --flame: 72%;
    height: calc(17 * var(--u)); aspect-ratio: 280 / 900; bottom: calc((100 - var(--eye) + 21) * var(--u));
    left: calc(50% + var(--x) * var(--way) * .27); translate: -50% 0;
  }
  .lantern::after { /* the rest of its chain, up into the dark */
    content: ''; position: absolute; left: calc(50% - 1px); width: 2px; bottom: 99%; height: calc(60 * var(--u)); background: #3d2f24;
  }
  .candles {
    --z: calc((var(--n) + .6) * var(--gap)); --flame: 28%;
    height: calc(14 * var(--u) * 1.3); aspect-ratio: 838 / 988; top: calc((var(--base) - 14) * var(--u));
    left: calc(50% + var(--x) * var(--way) * .42); translate: -50% 0;
  }

  /* Plain ivory doors, already open: each leaf is folded back into the hall from the edge of the first arch. */
  .door {
    position: absolute; bottom: calc((100 - var(--base)) * var(--u)); height: calc(var(--ah) * .57); width: calc(var(--ah) * var(--leaf));
    background: url('/art/wedding/hall/door.webp') center / 100% 100%;
    left: calc(50% + var(--x) * var(--way) * .5); transform-origin: 0 50%;
    transform: translateZ(calc(-.03 * var(--H))) rotateY(77deg);
  }
  .door.right { transform: translateZ(calc(-.03 * var(--H))) rotateY(103deg); }

  /* The invitation, on the wall under the last arch. */
  .title { font: 600 1rem/1.05 var(--serif); display: grid; justify-items: center; text-align: center; margin: 0; }
  .lead { font-size: var(--lead); }
  .names { white-space: nowrap; font-size: var(--names); }
  .amp { margin-left: .16em; font-size: .84em; color: #dcc09a; }
  .letter {
    --z: calc(var(--bays) * var(--gap)); inset: var(--top) 0 calc(20 * var(--u)); display: grid; justify-items: center; align-content: space-between;
    text-align: center;
  }
  .garland { position: relative; width: var(--ring); container-type: inline-size; }
  .garland img { width: 100%; height: auto; }
  .date {
    position: absolute; inset: 0 0 12%; display: grid; place-content: center;
    font: 600 max(.75rem, 7.6cqw)/1.05 var(--serif); font-variant-numeric: lining-nums;
  }
  .day { font-size: 34cqw; line-height: .88; margin-bottom: .5cqw; }
  .place :global(.addr) { line-height: 1.4; }
  .place :global(.place) { margin-top: .25rem; }
  .place :global(.btn) { border-radius: 3px; border-width: 1px; }
  .countdown :global(.count) { gap: calc(.7 * var(--u)); }
  .countdown :global(.l) { margin: 0; font-size: .85rem; color: var(--on); }
  .countdown :global(.cap) { color: var(--on-soft); }

  @media (max-width: 360px) {
    .wedding { --venue-flow: row; --count-gap: .6rem; }
    .place :global(.btn) { padding-inline: .6rem; font-size: .86rem; }
  }

  .welcome, .passed, .dusk { display: none; }

  @media (max-aspect-ratio: 19/20) {
    .wedding {
      --H: max(100svh, 600px); --gap: .42; --aw: min(106vw, calc(66 * var(--u))); /* on a tablet the roses must stay round */ --ah: calc(109 * var(--u)); --side: .22; --over: .15; --open: .738; --lamps: 48% 0 29%; --halo: calc(22 * var(--u)); --hang: 761 / 1200; --low: 32; --last: 40; --leaf: .16; --ring: calc(22.5 * var(--u));
      --top: calc(16.5 * var(--u)); --lead: calc(2.3 * var(--u)); --names: min(calc(4.8 * var(--u)), 9.8vw); --large: 1.12;
      --line: calc(55 * var(--u)); --words: min(calc(2.5 * var(--u)), calc(var(--way) * .057)); --elders: min(calc(2.75 * var(--u)), calc(var(--way) * .057)); /* each couple fits on one line between the garlands */ --hosts: min(calc(3.9 * var(--u)), 7.5vw);
      --venue-time: calc(2.8 * var(--u)); --venue-place: min(calc(3.8 * var(--u)), 7vw);
      --venue-btn: 46px; --count-gap: 1.1rem; --count-size: calc(3.9 * var(--u)); --count-words: calc(2.2 * var(--u));
    }
    .letter { inset-block-end: calc(19.5 * var(--u)); }
    .arch::before { background: radial-gradient(circle calc(15 * var(--u)) at 19.2% 50%, var(--light)), radial-gradient(circle calc(15 * var(--u)) at 80.8% 50%, var(--light)); }
    .lantern.near { display: none; } /* it would hang in front of the names */
    .place :global(.btn) { padding-inline: .8rem; font-size: .92rem; }
  }
  @media (max-height: 800px) {
    .wedding { --ring: calc(22.5 * var(--u)); --count-cap: none; --venue-btn: 44px; --venue-gap: .6rem; --drop: 3.5; /* lamps clear of the countdown */ }
    .letter { inset-block-end: calc(18.5 * var(--u)); }
    .place :global(.addr) { font-size: .95rem; line-height: 1.35; margin-top: .25rem; }
  }

  @media (prefers-reduced-motion: no-preference) and (min-height: 500px) {
    /* One pair of names for the whole walk. They start large, and end exactly where the invitation keeps their place. */
    .welcome {
      position: absolute; inset: calc(var(--top) + var(--lift)) 0 auto; display: grid; justify-items: center; gap: calc(3 * var(--u));
      pointer-events: none; text-shadow: 0 1px 3px #03050fcc, 0 2px 14px #03050fcc;
    }
    .welcome .title {
      position: relative; transform-origin: 50% 0; transform: translateY(calc(-1 * var(--lift))) scale(calc(1 / var(--large)));
      --from: 6; --to: 62; animation-name: settle;
    }
    .welcome .title::before { /* night air behind them, so the lit stone never takes them over */
      content: ''; position: absolute; z-index: -1; inset: -45% -22%; background: radial-gradient(closest-side, #05091ad9, #05091ab3 48%, transparent);
    }
    .welcome .names { font-size: calc(var(--names) * var(--large)); }
    .welcome .lead { font-size: calc(var(--lead) * var(--large)); }
    .letter > .title { opacity: 0; }
    .cue {
      display: none; justify-items: center; gap: .3rem; padding: .5rem 1.8rem; pointer-events: auto; cursor: pointer;
      color: var(--on); background: radial-gradient(closest-side, #05091ab3 60%, transparent); /* a lantern can hang right behind it */ border: 0; font: 500 1rem/1.3 var(--sans); text-shadow: inherit;
    }
    .cue:hover { color: #fff; text-decoration: underline; text-underline-offset: .2em; }

    .walk { --from: 8; --to: 84; animation-name: walk; will-change: transform; }
    .passed { display: block; }
    .night { display: block; --from: calc(3 + var(--n) * 6); --to: calc(17 + var(--n) * 6); animation-name: light; }
    /* and it clears for good as the camera comes up to it. */
    .night::before { --from: calc(5 + 69 * (var(--n) * var(--gap) + var(--start)) / (var(--bays) * var(--gap) + var(--start))); --to: calc(var(--from) + 12); animation-name: clear; }
    /* A piece is put away once the camera has gone past it. The last bay stays. */
    .passed {
      --past: calc((var(--z) + .72 + var(--start)) / (var(--bays) * var(--gap) + var(--start)));
      --from: calc(5 + 69 * var(--past)); --to: calc(6 + 69 * var(--past)); animation-name: past;
    }
    .door { --z: .3; }
    :is(.arch, .hang).final { --from: 74; --to: 83; animation-name: clear; } /* its edges would still show in the corners */
    .cue { --from: 4; --to: 14; animation-name: leave; }
    .place { --from: 72; --to: 86; animation-name: arrive; }
    .countdown { --from: 78; --to: 91; animation-name: arrive; }

    .walk, .night, .night::before, .arch, .hang, .door, .lantern, .candles, .welcome .title, .cue, .place, .countdown {
      animation-timing-function: linear; animation-fill-mode: both; animation-play-state: paused;
      animation-delay: calc(var(--from) * .095s); animation-duration: calc((var(--to) - var(--from)) * .095s);
    }
    .stage:global(.in) :is(.walk, .night, .arch, .hang, .door, .lantern, .candles, .welcome .title, .cue, .place, .countdown) { animation-play-state: running; }
    .stage:global(.in) .night::before { animation-play-state: running; }
    @keyframes walk {
      from { transform: translateZ(calc(-1 * var(--start) * var(--H))); }
      80% { transform: translateZ(calc((.88 * (var(--bays) * var(--gap) + var(--start)) - var(--start)) * var(--H))); animation-timing-function: cubic-bezier(.4, .73, .7, 1); }
      to { transform: translateZ(calc(var(--bays) * var(--gap) * var(--H))); }
    }
    @keyframes light { from { opacity: calc(.14 + var(--n) * .18); } to { opacity: var(--air); } }
    @keyframes clear { from { opacity: 1; } to { opacity: 0; } }
    @keyframes past { from { visibility: visible; } 90%, to { visibility: hidden; } }
    @keyframes settle { from { transform: none; } }
    @keyframes gather { from { transform: translateY(var(--fall)); } 18% { transform: none; } }
    @keyframes rise { to { transform: translateY(calc(-1 * var(--fall))); } }
    @keyframes show { from { opacity: 0; } }
    @keyframes leave { from { opacity: 1; } to { opacity: 0; visibility: hidden; } }
    @keyframes arrive { from { opacity: 0; pointer-events: none; } to { opacity: 1; pointer-events: auto; } } /* still reachable by keyboard */

    .lantern::before, .candles::before, .arch::before { animation: flicker 3.4s calc(var(--n) * -1.3s + var(--x, .4) * .8s - 2s) ease-in-out infinite; }
    @keyframes flicker { 0%, 100% { opacity: .82; } 23% { opacity: 1; } 41% { opacity: .74; } 68% { opacity: .95; } }

    @supports (animation-timeline: view()) {
      /* The Wedding link lands on the finished invitation. */
      .wedding { --tall: max(100lvh, var(--H)); --long: 300svh; --start: 0; height: calc(var(--tall) + var(--long)); view-timeline: --hall block; }
      .spot { scroll-margin-top: calc(11svh - var(--long)); }
      .stage { position: sticky; top: 0; height: var(--tall); } /* the floor runs on under a phone's toolbar when it slides away */

      /* The whole invitation stands in the first arch: the families' lines, then the names at --line. */
      .wedding { --fall: calc(var(--line) - var(--top) - var(--lift) - var(--lead) * var(--large) * 1.05); }
      .family { position: sticky; top: 0; height: 0; --sink: 0; pointer-events: none; }
      .porch, .family::after { display: none; }
      .lines { --from: 3; --to: 13; animation-name: rise; }
      .lines p { --from: calc(3 + var(--i, 0) * 1.3); --to: calc(var(--from) + 4); animation-name: leave; }
      .lines p:nth-child(2) { --i: 1; } .lines p:nth-child(3) { --i: 2; } .lines p:nth-child(4) { --i: 3; } .lines p:nth-child(5) { --i: 4; }
      .welcome .title { --from: 3; animation-name: gather; }
      .welcome .lead { --from: 12; --to: 17; animation-name: show; } /* only once "the wedding of their son" has gone */
      .cue { display: grid; transform: translateY(var(--fall)); }
      /* Behind the words the hall is still dark. Only the candles on its floor show. */
      .dusk {
        --z: .025; display: block; position: absolute; left: calc(50% - var(--way) * .55); width: calc(var(--way) * 1.1); top: 0; height: calc(var(--base) * var(--u));
        transform: translateZ(calc(var(--z) * -1 * var(--H))); background: linear-gradient(to top, transparent 4%, #05091ae6 32%, #05091af2); --from: 5; --to: 20; animation-name: leave;
      }
      .walk, .night, .night::before, .arch, .hang, .dusk, .door, .lantern, .candles, .lines, .lines p, .welcome .title, .welcome .lead, .cue, .place, .countdown {
        animation-timing-function: linear; animation-fill-mode: both; animation-duration: auto; animation-delay: 0s; animation-play-state: running;
        animation-timeline: --hall; animation-range: contain calc(var(--from) * 1%) contain calc(var(--to) * 1%);
      }
      /* The hall is only kept in memory near the screen: from most of a screen before it, so it is drawn by the time it arrives. The letter stays, so its buttons can be reached by keyboard. */
      .walk {
        visibility: hidden; animation-name: walk, near; animation-fill-mode: both, none;
        animation-range: contain calc(var(--from) * 1%) contain calc(var(--to) * 1%), cover -80svh cover calc(100% + 80svh);
      }
      .letter { visibility: visible; }
      .passed { animation-fill-mode: forwards; }
      @keyframes near { from, to { visibility: visible; } }
      .wedding:has(.stage :global(:focus-visible:not(.cue))) :is(.family, .dusk) { display: none; }
      .stage:has(:global(:focus-visible:not(.cue))) .welcome .lead { animation: none; }
    }
    /* Someone using the keyboard gets the finished invitation at once. */
    .stage:has(:global(:focus-visible:not(.cue))) :is(.cue, .night) { display: none; }
    .stage:has(:global(:focus-visible:not(.cue))) :is(.walk, .welcome .title, .place, .countdown) { animation: none; }
  }
</style>
