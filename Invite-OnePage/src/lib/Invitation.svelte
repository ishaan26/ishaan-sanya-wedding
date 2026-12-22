<script>
  import { reveal, travel } from './arrive.js';

  // The one invitation, for both celebrations. The ring of roses has opened on this curtain; the family's words and the two
  // dates stand on it, and then it parts on the first evening, which is already waiting behind it.
  let { family, events } = $props();
</script>

<section class="scene brief invitation" aria-label="The invitation">
  <div class="spot" id="invitation"></div>
  <div class="pin stage">
    {#each ['left', 'right'] as side (side)}
      <picture class="drape {side}">
        <source media="(max-aspect-ratio: 4/5)" srcset="art/cocktail/m/curtain.webp">
        <img src="art/cocktail/a/curtain.webp" alt="" decoding="async">
      </picture>
    {/each}

    <div class="card">
      <div class="words">
        <p>With the blessings of</p>
        {#each family.blessings as [one, two] (one)}
          <p class="elders">{one} &amp; {two}</p>
        {/each}
        <p class="hosts">{family.hosts}</p>
        <p>{family.invite}</p>
        <p class="couple">{family.couple[0]} <span>&amp;</span> {family.couple[1]}</p>
      </div>

      <nav class="programme" aria-label="The celebrations" onfocusin={reveal}>
        {#each events as ev (ev.id)}
          <a href="#{ev.id}" onclick={travel} aria-label="{ev.title}, {ev.day} at {ev.time}">
            <span class="day"><span class="num">{ev.num}</span>{ev.month.slice(0, 3)}</span>
            <span class="what"><span class="name">{ev.title}</span>{ev.weekday}, {ev.time}</span>
            <svg viewBox="0 0 36 14" width="26" height="11" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">
              <path d="M2 2Q12 3 18 11Q24 3 34 2" />
            </svg>
          </a>
        {/each}
      </nav>
    </div>
  </div>
</section>

<style>
  .invitation {
    --layer: 4; --long: 250;
    --words: min(2.9svh, 1.75rem); --elders: min(3.2svh, 1.95rem); --hosts: min(5.4svh, 3.2rem); --couple: min(9svh, 5.6rem);
    --top: 17svh; /* below the gathered top of the curtain */
  }
  @media (max-aspect-ratio: 4/5) {
    .invitation { --words: min(2.35svh, 4.9vw, 1.7rem); --elders: min(2.6svh, 5.2vw, 1.9rem); --hosts: min(4.2svh, 8.4vw, 3rem); --couple: min(6.6svh, 13.4vw, 5rem); --top: 13svh; }
  }

  .spot { position: absolute; top: 0; }
  .stage { position: relative; height: 100svh; overflow: hidden; overflow: clip; isolation: isolate; color: var(--on); }
  .drape { position: absolute; z-index: -1; inset-block: 0; width: calc(50% + 1px); overflow: hidden; pointer-events: none; background: var(--midnight); }
  .left { left: 0; transform-origin: 0 0; --exit: -56%; }
  .right { right: 0; transform-origin: 100% 0; --exit: 56%; }
  /* Each half shows its own side of a single, continuous photograph. */
  .drape img { width: 200%; max-width: none; height: 100%; }
  .right img { margin-left: -100%; }

  .card {
    position: absolute; inset: var(--top) 0 auto; height: calc(95svh - var(--top)); padding-inline: 1.25rem;
    display: grid; justify-items: center; align-content: center; gap: clamp(1.1rem, 4svh, 2.6rem);
  }
  .words {
    display: grid; justify-items: center; row-gap: .7svh; text-align: center;
    font: 600 var(--words)/1.2 var(--serif); font-variant-numeric: lining-nums; text-shadow: 0 1px 3px #020817, 0 0 .6em #020817cc;
  }
  /* The spotlights fall off behind the words. */
  .card::before {
    content: ''; position: absolute; z-index: -1; inset: -4svh 50% -2svh; width: min(150vw, 60rem); translate: -50% 0;
    background: radial-gradient(closest-side, rgb(2 8 23 / .66) 45%, transparent); pointer-events: none;
  }
  .words p { max-width: 21em; text-wrap: balance; }
  .words .elders { max-width: none; font-size: var(--elders); color: var(--on-gold); }
  .words .hosts { margin-top: 1.9svh; font-size: var(--hosts); line-height: 1.05; }
  .words .couple { margin-top: .6svh; max-width: none; font-size: var(--couple); line-height: 1; white-space: nowrap; }
  .couple span { font-size: .84em; color: var(--on-gold); }

  /* Both dates on one plaque: a programme, in order, not a choice between two invitations. */
  .programme {
    position: relative; display: grid; width: min(100%, 28rem); padding: .3rem 1.35rem; border-radius: 1.6rem;
    color: #5d1128; border: 3px solid transparent; outline: 1px solid #b77a20; outline-offset: -8px;
    background: linear-gradient(#fff8df, #ffeaca 62%, #ffd9b0) padding-box,
      linear-gradient(125deg, #976018, #ffdc87 22%, #fff2c1 33%, #b5741b 55%, #ffe898 78%, #a86719) border-box;
    box-shadow: 0 18px 30px -12px rgb(2 8 23 / .75);
  }
  .programme::before, .programme::after {
    content: ''; position: absolute; z-index: 1; width: clamp(3.8rem, 9svh, 5rem); aspect-ratio: 1; pointer-events: none;
    background: url('/art/wedding/m/roses.webp') left top / 140% auto no-repeat;
    mask-image: linear-gradient(black 72%, transparent);
    filter: saturate(1.35) drop-shadow(0 2px 1px rgb(74 16 32 / .25));
  }
  .programme::before { left: -1.05rem; top: -1.05rem; }
  .programme::after { right: -1.05rem; bottom: -1.05rem; rotate: 180deg; }
  .programme a {
    display: grid; grid-template-columns: 3.2rem 1fr auto; align-items: center; column-gap: .9rem; padding: clamp(.6rem, 1.5svh, .95rem) .5rem;
    text-decoration: none; font-size: .95rem; line-height: 1.3;
  }
  .programme a + a { border-top: 1px solid #b77a2099; }
  .day, .what { display: grid; }
  .day { justify-items: center; font-size: .9rem; line-height: 1.1; }
  .num { font: 600 2.5rem/.86 var(--serif); font-variant-numeric: lining-nums; }
  .name { font: 600 clamp(1.35rem, 6vw, 1.6rem)/1.08 var(--serif); color: var(--wine-deep); text-wrap: balance; margin-bottom: .15rem; }
  .programme svg { color: #a06a1c; transition: transform .35s var(--ease); }
  @media (hover: hover) {
    .programme a:hover .name { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: .18em; }
    .programme a:hover svg { transform: translateY(3px); }
  }
  .programme a:active { opacity: .75; }
  .programme a:focus-visible { outline-color: var(--wine); outline-offset: -4px; border-radius: 1.1rem; }
  @media (max-width: 370px), (max-height: 499.98px) and (min-width: 640px) and (max-width: 799.98px) {
    .programme { padding-inline: .8rem; }
    .programme a { grid-template-columns: 2.6rem 1fr auto; column-gap: .6rem; }
    .name { font-size: 1.25rem; }
  }

  /* On very short screens this slides up behind the cover's curtain as that one goes: no page may show above it. */
  @media (max-height: 499.98px) { .stage { box-shadow: 0 -5svh var(--midnight); } }
  /* Phones held sideways: the words, and the dates beside them. */
  @media (max-height: 499.98px) and (min-width: 640px) {
    .invitation { --top: 16svh; --words: 4.2svh; --elders: 4.4svh; --hosts: 7.4svh; --couple: 11.5svh; }
    .card { grid-template-columns: auto minmax(0, min(23rem, 48vw)); justify-content: center; align-items: center; column-gap: 4vw; }
    .words p { max-width: 16em; } /* no wider than the names, so the dates get the room */
  }
  @media (max-height: 499.98px) and (min-width: 640px) and (max-width: 799.98px) { .card { padding-right: 4.2rem; } } /* clear of the sound button */
  @media (max-height: 499.98px) and (max-width: 639.98px) {
    .stage { height: auto; min-height: 100svh; }
    .card { position: relative; inset: auto; height: auto; padding-block: 5.5rem 3rem; }
    .invitation { --words: 1rem; --elders: 1.05rem; --hosts: 1.7rem; --couple: 2.6rem; }
  }

  @media (prefers-reduced-motion: no-preference) and (min-height: 500px) {
    @supports (animation-timeline: view()) {
      .spot { top: 118svh; }
      .invitation > .stage { height: var(--tall); pointer-events: none; animation-name: none; } /* it does not fade: the curtain opens */
      .programme { pointer-events: auto; }
      .words p, .programme, .card::before, .drape {
        animation-timing-function: linear; animation-fill-mode: both; animation-duration: auto; animation-timeline: --scene;
        animation-range: contain calc(var(--from) / var(--long) * 100%) contain calc(var(--to) / var(--long) * 100%);
      }
      /* The lines come up one after another once the monogram has gone up, and lift away together before the curtain parts. */
      .words p, .programme, .card::before {
        --from: calc(46 + var(--i, 0) * 5.4); --to: calc(var(--from) + 18); animation-name: come, go; animation-fill-mode: both, forwards;
        animation-range: contain calc(var(--from) / var(--long) * 100%) contain calc(var(--to) / var(--long) * 100%), contain calc(156 / var(--long) * 100%) contain calc(178 / var(--long) * 100%);
      }
      .words p:nth-child(2) { --i: 1; } .words p:nth-child(3) { --i: 1.6; } .words p:nth-child(4) { --i: 2.6; } .words p:nth-child(5) { --i: 3.4; }
      .words p:nth-child(6) { --i: 4.2; } .programme { --i: 5.6; }
      .drape { --from: 170; --to: 240; animation-name: part; filter: drop-shadow(0 10px 18px rgb(3 14 45 / .45)); }
      /* Nothing can be tapped before it can be seen. */
      @keyframes come { from { opacity: 0; transform: translateY(2.2svh); pointer-events: none; animation-timing-function: ease-out; } to { opacity: 1; transform: none; } }
      @keyframes go { from { opacity: 1; transform: none; } to { opacity: 0; transform: translateY(-5svh); pointer-events: none; } }
      @keyframes part { from { transform: none; animation-timing-function: ease-in-out; } to { transform: translateX(var(--exit)) scaleX(.55); } }
    }
  }
</style>
