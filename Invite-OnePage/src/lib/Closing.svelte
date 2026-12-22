<script>
  let { family } = $props();
</script>

<!-- The same ring of roses and monogram that opened the invitation, now under the sky at the end of the hall. -->
<footer class="scene brief closing">
  <div class="pin sky">
    <div class="wreath">
      <img class="ring" src="art/necklace.webp" alt="" width="1254" height="1254" loading="lazy" decoding="async">
      <img class="crest" data-monogram src="art/IS_logo.svg#closing" alt="Ishaan and Sanya" width="1969" height="2965" loading="lazy" decoding="async">
    </div>
    <p class="cap">We look forward to celebrating with you.</p>
    <p class="who">{family.before}<br>{family.hosts}</p>
    <p class="with">{family.with}</p>
  </div>
</footer>

<style>
  .closing { --layer: 1; --long: var(--join); }
  .sky {
    overflow: hidden; overflow: clip; /* the turning ring's corners must not widen the page */
    display: grid; justify-items: center; align-content: center; text-align: center; color: var(--on); font-family: var(--serif);
    min-height: 100svh; padding: clamp(1.5rem, 6svh, 4.5rem) 1.5rem calc(clamp(1.5rem, 8svh, 5.5rem) + env(safe-area-inset-bottom));
    /* The hall's own sky, without the ledge along the bottom of its picture. */
    background: var(--night) url('/art/wedding/hall/wall.webp') 50% 0 / max(100vw, 122lvh) auto no-repeat;
  }
  .wreath { position: relative; width: min(84vw, 50svh, 480px); aspect-ratio: 1; display: grid; place-items: center; }
  .ring { position: absolute; inset: 0; width: 100%; height: 100%; }
  .crest { position: relative; width: 29%; height: auto; }
  .cap { text-wrap: balance; margin-top: clamp(.9rem, 4svh, 2.2rem); font-size: clamp(1.25rem, 2.9svh, 1.6rem); line-height: 1.15; }
  .who { font-size: clamp(min(1.9rem, 8.4vw), min(8.4vw, 6svh), 3.4rem); line-height: 1.05; margin-top: 2svh; }
  .with { text-wrap: balance; margin-top: .9svh; font-size: clamp(1.15rem, 2.8svh, 1.6rem); line-height: 1.2; color: var(--on-gold); }

  /* The same slow turn as on the cover. */
  @media (prefers-reduced-motion: no-preference) {
    .ring { animation: spin 48s linear infinite; }
    @keyframes spin { to { transform: rotate(360deg); } }
    @supports (animation-timeline: view()) {
      @media (min-height: 500px) {
        .wreath, .cap, .who, .with { /* once the hall's writing has gone */
          animation-name: come; animation-duration: auto; animation-timing-function: linear; animation-fill-mode: both; animation-timeline: --scene;
          animation-range: contain calc(var(--from) / var(--join) * 100%) contain calc((var(--from) + 22) / var(--join) * 100%); --from: 36;
        }
        .cap { --from: 46; } .who { --from: 52; } .with { --from: 56; }
        @keyframes come { from { opacity: 0; } to { opacity: 1; } }
      }
    }
  }
</style>
