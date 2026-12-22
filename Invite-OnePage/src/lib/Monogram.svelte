<script>
  // The couple's monogram, kept at the top of the screen. It lifts off the curtain behind the ring of roses, stays through
  // both celebrations, and hands over to the ring of roses in the closing, so there is always one on screen and never two.
  // It belongs to the cover because that scene lies on top of all the others, and it leaves by the cover's own scroll.
  let shown = $state(false);

  // Where the scenes stand one below the other: there is one here whenever none of the large ones is on screen.
  function others() {
    if (!('IntersectionObserver' in window)) return;
    const seen = new Set();
    const io = new IntersectionObserver(entries => {
      for (const e of entries) seen[e.isIntersecting ? 'add' : 'delete'](e.target);
      shown = !seen.size;
    });
    for (const big of document.querySelectorAll('[data-monogram]')) io.observe(big);
    return () => io.disconnect();
  }
</script>

<div class={['mark', { shown }]} aria-hidden="true" {@attach others}>
  <img src="art/IS_logo.svg#curtain" alt="" width="1969" height="2965">
</div>

<style>
  .mark {
    --disc: clamp(44px, 6.9svh, 66px); --h: calc(var(--disc) * .66); --top: max(8px, env(safe-area-inset-top)); --at: calc(var(--top) + var(--disc) / 2);
    /* The box is always the size of the medallion, and never placed by a share of itself: while the monogram in it shrinks,
       Safari would keep the share of the large one and leave it above the screen. */
    position: fixed; top: var(--top); left: calc(50% - var(--disc) / 2); width: var(--disc); height: var(--disc); pointer-events: none;
    display: grid; place-content: center; place-items: center; opacity: 0; transition: opacity .4s var(--ease);
  }
  .shown { opacity: 1; }
  .mark img { position: relative; height: var(--h); width: auto; max-width: none; }
  /* A medallion of the curtain's blue with the edge of the plaque, so flowers, lit stone and passing words never take it over. */
  .mark::before {
    content: ''; position: absolute; inset: 0; border-radius: 50%;
    border: 1.5px solid transparent;
    background: radial-gradient(circle at 50% 35%, #12306a, var(--midnight) 75%) padding-box,
      linear-gradient(125deg, #976018, #ffdc87 22%, #fff2c1 33%, #b5741b 55%, #ffe898 78%, #a86719) border-box;
    box-shadow: 0 6px 16px -6px rgb(2 8 23 / .8);
  }

  /* Phones held sideways: in the corner, clear of the words in the middle. */
  @media (max-height: 499.98px) { .mark { left: max(10px, env(safe-area-inset-left)); } }

  @media (prefers-reduced-motion: reduce) { .mark { transition: none; } }
  @media (prefers-reduced-motion: no-preference) and (min-height: 500px) {
    @supports (animation-timeline: view()) {
      /* Longhands only: the build tool turns a nameless `animation:` line into `animation: none`. */
      .mark, .mark img, .mark::before {
        animation-duration: auto; animation-timing-function: linear; animation-fill-mode: both; animation-timeline: --scene;
        animation-range: contain calc(89 / var(--long) * 100%) contain calc(126 / var(--long) * 100%);
      }
      /* It appears exactly over the one in the ring, which then goes with the cover (Hero.svelte), and only then sets off. */
      .mark {
        opacity: 1; transition: none; animation-name: rise, leave; animation-fill-mode: both, forwards; animation-timeline: --scene, scroll(root);
        /* It goes only as the one in the closing's ring shows through the fading hall, so the two cross halfway. */
        animation-range: contain calc(89 / var(--long) * 100%) contain calc(126 / var(--long) * 100%), calc(100% - 38svh) calc(100% - 22svh);
      }
      .mark img { animation-name: shrink; }
      /* The medallion waits until it has arrived. */
      .mark::before { animation-name: set; animation-timing-function: ease-out; animation-range: contain calc(126 / var(--long) * 100%) contain calc(142 / var(--long) * 100%); }
      @keyframes rise {
        0% { opacity: 0; transform: translateY(calc(var(--center) - var(--at))); }
        2% { opacity: 1; }
        14% { transform: translateY(calc(var(--center) - var(--at))); animation-timing-function: ease-in-out; }
        100% { opacity: 1; transform: none; }
      }
      @keyframes shrink { 0%, 14% { height: var(--crest); animation-timing-function: ease-in-out; } 100% { height: var(--h); } }
      @keyframes set { from { opacity: 0; transform: scale(.72); } to { opacity: 1; transform: none; } }
      @keyframes leave { from { opacity: 1; } to { opacity: 0; } }
    }
  }
</style>
