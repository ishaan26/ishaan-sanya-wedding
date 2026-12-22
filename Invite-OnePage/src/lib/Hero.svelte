<script>
  import Monogram from './Monogram.svelte';
  import { travel } from './arrive.js';
  let { family, dates } = $props();
  const last = $derived(dates.at(-1));
</script>

<header class="scene hero">
  <div class="pin view">
    <picture class="bg">
      <source media="(max-aspect-ratio: 2/3)" srcset="art/garden-portrait.webp">
      <source media="(max-aspect-ratio: 4/3)" srcset="art/garden-square.webp">
      <img src="art/garden.webp" alt="" width="1672" height="941" fetchpriority="high" decoding="async">
    </picture>

    <!-- The curtain the invitation is written on (Invitation.svelte): the same picture in the same place, so one becomes the other unseen. -->
    <picture class="curtain">
      <source media="(max-aspect-ratio: 4/5)" srcset="art/cocktail/m/curtain.webp">
      <img src="art/cocktail/a/curtain.webp" alt="" decoding="async">
    </picture>

    <div class="wreath">
      <div class="pass">
        <img class="ring" src="art/necklace.webp" alt="" width="1254" height="1254" fetchpriority="high" decoding="async">
      </div>
      <div class="emblem">
        <img class="monogram" data-monogram src="art/IS_logo.svg" alt="" width="1969" height="2965" fetchpriority="high">
        <img class="monogram night" data-monogram src="art/IS_logo.svg#curtain" alt="" width="1969" height="2965">
      </div>
    </div>

    <div class="under">
      <p class="lead">The wedding celebrations of</p>
      <h1>{family.couple[0]} <span>&amp;</span> {family.couple[1]}</h1>
      <p class="dates">
        {#each dates as ev, i (ev.id)}{i ? ' & ' : ''}<time datetime={ev.start}>{ev === last ? `${ev.num} ${ev.month} ${ev.year}` : ev.num}</time>{/each}
      </p>
    </div>

    <a class="cue" href="#invitation" onclick={travel}>
      Open the invitation
      <svg viewBox="0 0 36 22" width="36" height="22" aria-hidden="true" fill="currentColor">
        <path d="M18 0 21 4 18 8 15 4Z" />
        <path d="M2 5Q11 6 18 16Q25 6 34 5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" />
      </svg>
    </a>
  </div>
  <Monogram />
</header>

<style>
  /* The first screen of scrolling goes through the ring of roses to the curtain; in the rest the monogram goes up to its place. */
  .hero {
    --layer: 5; --long: 100; --k: calc(100 / var(--long));
    --size: min(60vw, 55svh, 640px); --eye: 34svh; /* the ring, and how far down its middle is */
    --crest: calc(var(--size) * 0.46);             /* the monogram in it, and on the curtain */
    --center: 50svh;                               /* where the ring opens on the curtain */
    --far: .6;                                     /* how small the curtain is at first */
  }
  @media (min-height: 500px) { .hero { --long: 150; } }
  .view {
    --approach: cubic-bezier(0.58, 0, 0.84, 0.46);
    position: relative; display: grid; grid-template-rows: calc(2 * var(--eye)) 16svh 16svh;
    place-items: center; overflow: hidden; overflow: clip; isolation: isolate;
    text-align: center; color: var(--wine-deep); font-family: var(--serif);
  }

  /* Each composition keeps both sides of the arch in frame. */
  .bg { position: absolute; inset: 0; height: 100svh; z-index: -2; transform-origin: 50% 55%; background: var(--ivory); } /* until the picture is here, or the dark curtain below shows */
  .bg img { width: 100%; height: 100%; }
  @media (min-aspect-ratio: 21/10) {
    .bg img { height: 48vw; }
  }
  .curtain, .night { display: none; }
  .wreath { position: relative; width: var(--size); aspect-ratio: 1; pointer-events: none; }
  .pass { position: absolute; inset: 0; }
  /* Keep the zooming image unfiltered so WebKit retains the full resolution. */
  .ring { width: 100%; height: 100%; }
  .wreath::before {
    content: ''; position: absolute; inset: 12%; border-radius: 50%;
    background: radial-gradient(closest-side, var(--ivory) 60%, transparent);
  }
  .emblem { position: absolute; inset: 0; display: grid; place-items: center; }
  .monogram { grid-area: 1 / 1; height: var(--crest); width: auto; }
  .under { position: relative; display: grid; gap: 0.9svh; line-height: 1; }
  .under::before {
    content: ''; position: absolute; z-index: -1; inset: -70% -50%; pointer-events: none;
    background: radial-gradient(closest-side, var(--ivory) 18%, rgb(251 244 233 / 0.8) 48%, transparent);
  }
  h1 { font-size: min(12vw, 7.5svh, 5.4rem); font-weight: 600; }
  h1 span { color: #90652f; font-size: 0.84em; }
  .lead { font-size: min(5.4vw, 3.1svh, 2rem); line-height: 1.1; }
  .dates { font-size: min(6.6vw, 3.8svh, 2.4rem); font-variant-numeric: lining-nums; color: var(--wine); }
  .cue {
    display: grid; place-items: center; align-content: center; gap: 1svh; min-height: 46px;
    color: var(--wine-deep); text-decoration: none; text-transform: uppercase;
    font: 500 clamp(0.68rem, 1.6svh, 0.94rem)/1.4 var(--sans); letter-spacing: 0.18em;
    padding: 0.3rem 0.5rem max(0.3rem, env(safe-area-inset-bottom));
  }
  .cue:hover, .cue:focus-visible { color: var(--wine); }
  .cue svg { color: var(--wine); animation: nod 2.6s var(--ease) infinite; }
  @keyframes nod { 0%, 100% { transform: translateY(-2px); } 50% { transform: translateY(4px); } }

  @media (max-aspect-ratio: 2/3) {
    .hero { --eye: 32svh; --size: min(76vw, 43svh); --far: .82; }
    .view { grid-template-rows: 64svh 20svh 16svh; }
    .under { align-self: end; padding-bottom: 2svh; gap: 1.3svh; }
    .cue { font-size: clamp(0.625rem, 3vw, 0.9rem); }
  }
  @media (max-height: 520px) {
    .hero { --eye: 30.5svh; --size: 51svh; }
    .view { grid-template-rows: 61svh 21svh 18svh; }
    h1 { font-size: 8svh; }
    .lead { font-size: max(0.95rem, 4svh); }
    .dates { font-size: max(1rem, 4.8svh); }
    .cue { gap: 0; padding-bottom: 0.3rem; }
    .cue svg { width: 26px; }
  }

  @media (prefers-reduced-motion: no-preference) {
    /* Accelerate for four seconds, then turn once every 48 seconds. */
    .ring { animation: start 4s cubic-bezier(0.333, 0, 0.667, 0.333), spin 48s linear 4s infinite; }
    @keyframes start { from { transform: rotate(0deg); } to { transform: rotate(15deg); } }
    @keyframes spin { from { transform: rotate(15deg); } to { transform: rotate(375deg); } }

    @supports (animation-timeline: view()) {
      .bg { height: var(--tall); }
      /* Written out in full: the build tool turns a nameless `animation:` line into `animation: none`. */
      .wreath, .pass, .bg, .curtain, .curtain img, .curtain::after, .monogram, .under, .cue, .wreath::before { animation-duration: auto; animation-timing-function: linear; animation-fill-mode: both; animation-timeline: --scene; animation-range: contain 0% contain calc(100% * var(--k)); }
      .wreath { animation-name: align; animation-timing-function: ease-in-out; }
      .pass { animation-name: through; animation-timing-function: var(--approach); }
      .bg { animation-name: closer; }
      /* The curtain comes up slowly in the opening of the ring, and comes closer until it hangs where the invitation has it. */
      .curtain { display: block; position: absolute; inset: 0; z-index: -1; background: var(--midnight); animation-name: open, dawn; animation-timing-function: var(--approach), linear; }
      .curtain img { width: 100%; height: 100%; max-width: none; transform-origin: 50% var(--center); animation-name: near; }
      /* A light on the velvet while it is still half there: its dark middle would turn the morning grey. */
      .curtain::after { content: ''; position: absolute; inset: 0; background: #1846b0; mix-blend-mode: screen; animation-name: dim; }
      .monogram { animation-name: day; }
      .night { display: block; animation-name: night; }
      .under, .cue, .wreath::before { animation-name: leave; }
      @keyframes align {
        0% { transform: translateY(0); }
        24%, 100% { transform: translateY(calc(var(--center) - var(--eye))); }
      }
      @keyframes through { from { transform: none; } 70% { opacity: 1; } 80%, to { transform: scale(7); opacity: 0; } }
      @keyframes closer { from { transform: none; } to { transform: scale(1.27); } }
      @keyframes open {
        0% { clip-path: circle(calc(var(--size) * 0.38) at 50% var(--center)); }
        80% { clip-path: circle(calc(var(--size) * 2.66) at 50% var(--center)); }
        90%, 100% { clip-path: circle(120vmax at 50% var(--center)); }
      }
      @keyframes dawn { 0%, 22% { opacity: 0; } 52%, 100% { opacity: 1; } }
      /* Never so small that its edges show in the opening. */
      @keyframes near { 0%, 22% { transform: scale(var(--far)); } 44%, 100% { transform: none; } }
      @keyframes dim { 0%, 32% { opacity: 1; } 76%, 100% { opacity: 0; } }
      /* The monogram changes from the garden's colours to the curtain's. */
      @keyframes day { 0%, 32% { opacity: 1; } 46%, 100% { opacity: 0; } }
      @keyframes night { 0%, 30% { opacity: 0; } 44%, 100% { opacity: 1; } }
      @keyframes leave { 0% { opacity: 1; } 17%, 100% { opacity: 0; visibility: hidden; } }
      /* By now the same curtain stands behind this one, and the same monogram over it (Monogram.svelte). */
      @media (min-height: 500px) { .hero > .view { animation-range: contain calc(90% * var(--k)) contain calc(94% * var(--k)); } }
      /* On very short screens the invitation is part of the page: it slides up behind this curtain, and takes over as it arrives. */
      @media (max-height: 499.98px) {
        .hero { margin-bottom: calc(-1 * var(--tall)); pointer-events: none; }
        .hero > .view {
          pointer-events: auto; animation-name: pass-on; animation-duration: auto; animation-timing-function: linear; animation-fill-mode: both;
          animation-timeline: --scene; animation-range: contain 96svh contain 100svh; /* the screen without a phone's toolbar, as the invitation arrives */
        }
        @keyframes pass-on { from { opacity: 1; } to { opacity: 0; visibility: hidden; display: none; } }
      }
    }
  }
  @media (prefers-reduced-motion: reduce) { .cue svg { animation: none; } }
</style>
