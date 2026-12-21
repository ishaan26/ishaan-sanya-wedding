<script>
  import Courtyard from './Courtyard.svelte';
  import { cocktail, wedding } from './events.js';
</script>

{#snippet sprig()}
  <svg viewBox="0 0 64 18" fill="currentColor" aria-hidden="true">
    <path d="M1 9Q27 7.5 54 9Q27 10.5 1 9M37 8Q29 8 25 2Q32 2 37 8M37 10Q29 10 25 16Q32 16 37 10M48 8Q41 7 39 1Q45 2 48 8M48 10Q41 11 39 17Q45 16 48 10M49 9Q56 3 63 9Q56 15 49 9" />
  </svg>
{/snippet}

{#snippet monogram(variant = '')}
  <img class="monogram" src="art/IS_logo.svg{variant}" alt="" width="1969" height="2965" fetchpriority="high">
{/snippet}

{#snippet arrow()}
  <svg viewBox="0 0 36 22" width="36" height="22" aria-hidden="true" fill="currentColor">
    <path d="M18 0 21 4 18 8 15 4Z" />
    <path d="M2 5Q11 6 18 16Q25 6 34 5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" />
  </svg>
{/snippet}

{#snippet eventLink(ev)}
  <a class={ev.id} href="#{ev.id}" aria-label="{ev.name}, {ev.day} at {ev.time}">
    <span class="event-name">{ev.name}</span>
    <time datetime={ev.start}>
      <span class="full">{ev.day}</span><span class="short">{ev.num} {ev.month.slice(0, 3)}</span> · {ev.time}
    </time>
    <span class="ornament" aria-hidden="true">{@render sprig()}{@render arrow()}{@render sprig()}</span>
  </a>
{/snippet}

<header class="hero">
  <div id="celebrations"></div>
  <div class="view">
    <picture class="bg">
      <source media="(max-aspect-ratio: 2/3)" srcset="art/garden-portrait.webp">
      <source media="(max-aspect-ratio: 4/3)" srcset="art/garden-square.webp">
      <img src="art/garden.webp" alt="" width="1672" height="941" fetchpriority="high" decoding="async">
    </picture>

    <div class="wreath">
      <div class="pass">
        <img class="ring" src="art/necklace.webp" alt="" width="1254" height="1254" fetchpriority="high" decoding="async">
      </div>
      <div class="emblem">{@render monogram()}</div>
    </div>

    <div class="under">
      <h1>Ishaan <span>&amp;</span> Sanya</h1>
      <p class="invitation">invite you to celebrate their wedding</p>
      <p class="dates">
        <time datetime={cocktail.start}>{cocktail.num}</time> &amp; <time datetime={wedding.start}>{wedding.num} {wedding.month} {wedding.year}</time>
      </p>
    </div>

    <a class="cue" href="#celebrations">
      View celebrations
      {@render arrow()}
    </a>
    <Courtyard {monogram}>
      <nav aria-label="Wedding celebrations">
        {@render eventLink(cocktail)}
        {@render eventLink(wedding)}
      </nav>
    </Courtyard>
  </div>
</header>

<style>
  .hero { position: relative; }
  #celebrations { position: absolute; top: 100svh; }
  nav {
    position: absolute; inset: auto 0 0; height: 100svh; pointer-events: none;
    display: flex; justify-content: center; align-items: center; gap: min(5vw, 3rem);
    padding-top: 64svh;
  }
  nav a {
    position: relative; pointer-events: auto; display: grid; justify-items: center; gap: 0.35rem;
    width: min(43vw, 26rem); padding: clamp(1.05rem, 2.4svh, 1.5rem) 0.4rem 0.75rem;
    border-radius: 999px; text-decoration: none;
    font: 600 clamp(1.4rem, 2.85vw, 1.85rem)/1.1 var(--serif);
    border: 3px solid transparent; outline: 1px solid var(--trim); outline-offset: -7px;
    background: var(--enamel) padding-box,
      linear-gradient(125deg, #976018, #ffdc87 22%, #fff2c1 33%, #b5741b 55%, #ffe898 78%, #a86719) border-box;
  }
  .cocktail {
    color: #fff8e9; --trim: #ffda8c;
    --enamel: linear-gradient(#29589a, #14346f 58%, #081d47);
  }
  .wedding {
    color: #781330; --trim: #b77a20;
    --enamel: linear-gradient(#fff8df, #ffeaca 62%, #ffcda2);
  }
  nav a::before, nav a::after {
    content: ''; position: absolute; width: clamp(4.25rem, 19vw, 5.25rem); aspect-ratio: 1;
    background: url('/art/wedding/m/roses.webp') left top / 140% auto no-repeat;
    mask-image: linear-gradient(black 72%, transparent);
    filter: saturate(1.35) drop-shadow(0 2px 1px rgb(74 16 32 / 0.25)); pointer-events: none;
  }
  nav a::before { left: -0.85rem; top: -0.85rem; }
  nav a::after { right: -0.85rem; bottom: -0.85rem; rotate: 180deg; }
  nav time { font: 500 clamp(0.8rem, 1.6vw, 0.96rem)/1.3 var(--sans); letter-spacing: 0.045em; }
  .ornament { display: flex; align-items: center; gap: 0.25rem; color: var(--trim); }
  .ornament svg { width: 2.25rem; height: auto; }
  .ornament svg:nth-child(2) { width: 1.4rem; }
  .ornament svg:last-child { scale: -1 1; }
  nav a:focus-visible { outline: 3px solid var(--ivory); outline-offset: 2px; box-shadow: 0 0 0 7px var(--wine-deep); }
  .short { display: none; }
  @media (max-aspect-ratio: 9/10) { nav { padding-top: 54svh; } }
  @media (max-width: 760px) {
    .full { display: none; }
    .short { display: inline; }
    .event-name { max-width: 7em; text-wrap: balance; font-size: clamp(1rem, 5vw, 1.625rem); }
    .ornament svg { width: 1.5rem; }
  }
  @media (max-height: 560px) {
    nav { padding-top: 66svh; }
    nav a { width: min(43vw, 23rem); padding-block: 0.75rem; gap: 0.15rem; font-size: 1.3rem; }
    .event-name { font-size: clamp(1rem, 5vw, 1.25rem); }
    nav a::before, nav a::after { width: 3.5rem; }
    .ornament { display: none; }
  }
  @media (max-height: 560px) and (min-width: 540px) {
    nav a { width: min(36vw, 23rem); }
  }
  @media (hover: hover) { nav a:hover { filter: brightness(1.08) saturate(1.15); } }
  nav a:active { filter: brightness(0.92); }
  .view {
    --size: min(60vw, 55svh, 640px); --eye: 34svh;
    /* The necklace settles over the curtain before the opening appears. */
    --stage-size: min(60svh, 57vw);
    --stage-center: calc(68svh - 0.39 * var(--stage-size));
    --travel: 0.2;
    --approach: cubic-bezier(0.58, 0, 0.84, 0.46);
    position: relative; display: grid; grid-template-rows: calc(2 * var(--eye)) 16svh 16svh 100svh;
    place-items: center; overflow: hidden; overflow: clip; isolation: isolate;
    text-align: center; color: var(--wine-deep); font-family: var(--serif);
  }

  /* Each composition keeps both sides of the arch in frame. */
  .bg { position: absolute; inset: 0; height: 100svh; z-index: -2; transform-origin: 50% 55%; }
  .bg img { width: 100%; height: 100%; }
  @media (min-aspect-ratio: 21/10) {
    .bg img { height: 48vw; }
  }
  .wreath { position: relative; width: var(--size); aspect-ratio: 1; pointer-events: none; }
  .pass { position: absolute; inset: 0; }
  /* Keep the zooming image unfiltered so WebKit retains the full resolution. */
  .ring { width: 100%; height: 100%; }
  .wreath::before {
    content: ''; position: absolute; inset: 12%; border-radius: 50%;
    background: radial-gradient(closest-side, var(--ivory) 60%, transparent);
  }
  .emblem { position: absolute; inset: 0; display: grid; place-items: center; }
  .monogram { height: 100%; width: auto; }
  .emblem .monogram { height: calc(var(--size) * 0.46); }
  .under { position: relative; display: grid; gap: 0.9svh; line-height: 1; }
  .under::before {
    content: ''; position: absolute; z-index: -1; inset: -70% -50%; pointer-events: none;
    background: radial-gradient(closest-side, var(--ivory) 18%, rgb(251 244 233 / 0.8) 48%, transparent);
  }
  h1 { font-size: min(12vw, 7.5svh, 5.4rem); font-weight: 600; }
  h1 span { color: #90652f; font-size: 0.84em; }
  .invitation { font-size: min(5.4vw, 3.1svh, 2rem); line-height: 1.1; }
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

  @media (max-aspect-ratio: 9/10) {
    .view { --stage-size: min(77vw, 54svh); --stage-center: calc(60svh - 0.39 * var(--stage-size)); }
  }
  @media (max-aspect-ratio: 2/3) {
    .view { --eye: 32svh; --size: min(76vw, 43svh); grid-template-rows: 64svh 20svh 16svh 100svh; }
    .under { align-self: end; padding-bottom: 2svh; gap: 1.3svh; }
    .cue { font-size: clamp(0.625rem, 3vw, 0.9rem); }
  }
  @media (max-height: 520px) {
    .view { --eye: 30.5svh; --size: 51svh; grid-template-rows: 61svh 21svh 18svh 100svh; }
    h1 { font-size: 8svh; }
    .invitation { font-size: max(0.95rem, 4svh); }
    .dates { font-size: max(1rem, 4.8svh); }
    .cue { gap: 0; padding-bottom: 0.3rem; }
    .cue svg { width: 26px; }
  }

  /* The fourth row is the courtyard. On scroll-capable browsers it moves behind the necklace. */
  @media (prefers-reduced-motion: no-preference) {
    /* Accelerate for four seconds, then turn once every 48 seconds. */
    .ring { animation: start 4s cubic-bezier(0.333, 0, 0.667, 0.333), spin 48s linear 4s infinite; }
    @keyframes start { from { transform: rotate(0deg); } to { transform: rotate(15deg); } }
    @keyframes spin { from { transform: rotate(15deg); } to { transform: rotate(375deg); } }

    @supports (animation-timeline: view()) {
      .hero { height: 200svh; view-timeline: --hero block; }
      .view { position: sticky; top: 0; height: 100svh; }
      /* Written out in full: the build tool turns a nameless `animation:` line into `animation: none`. */
      .wreath, .pass, .bg, .emblem .monogram, .under, .cue, .wreath::before { animation-duration: auto; animation-timing-function: linear; animation-fill-mode: both; animation-timeline: --hero; animation-range: contain 0% contain 100%; }
      .wreath { animation-name: align; animation-timing-function: ease-in-out; }
      .pass { animation-name: through; animation-timing-function: var(--approach); }
      .bg { animation-name: closer; }
      /* Align the two marks as the garden gives way to the pavilion. */
      .emblem .monogram { animation-name: settle; animation-timing-function: ease-in-out; }
      .under, .cue, .wreath::before { animation-name: leave; }
      @keyframes align {
        0% { transform: translateY(0); }
        24%, 100% { transform: translateY(calc(var(--stage-center) - var(--eye))); }
      }
      @keyframes through { from { transform: none; } 70% { opacity: 1; } 80%, to { transform: scale(7); opacity: 0; } }
      @keyframes closer { from { transform: none; } to { transform: scale(1.27); } }
      @keyframes settle {
        0%, 4% { height: calc(var(--size) * 0.46); }
        24%, 100% { height: calc(var(--stage-size) * 0.36 / (1 + var(--travel))); }
        0%, 25% { opacity: 1; }
        32%, 100% { opacity: 0; }
      }
      @keyframes leave { 0% { opacity: 1; } 17%, 100% { opacity: 0; visibility: hidden; } }
    }
  }
  @media (prefers-reduced-motion: reduce) { .cue svg { animation: none; } }
</style>
