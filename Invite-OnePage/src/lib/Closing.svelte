<footer class="closing">
  <div class="wreath">
    <img class="ring" src="art/ring.webp" alt="" width="900" height="912" loading="lazy" decoding="async">
    <img class="crest" src="art/IS_logo.svg#closing" alt="Ishaan and Sanya" width="1969" height="2965" loading="lazy" decoding="async">
  </div>
  <p class="cap">We look forward to celebrating with you.</p>
  <p class="who">Anu &amp; Rajesh Goel</p>
</footer>

<style>
  .closing {
    display: grid; justify-items: center; align-content: center; text-align: center; color: var(--cream);
    min-height: 100svh; padding: clamp(1.5rem, 8svh, 4.5rem) 1.5rem calc(clamp(1.5rem, 10svh, 5.5rem) + env(safe-area-inset-bottom));
    background: radial-gradient(ellipse 90% 60% at 50% 38%, #8a2140, var(--wine-deep) 100%);
  }
  .wreath { position: relative; width: min(80vw, 50svh, 460px); aspect-ratio: 900 / 912; display: grid; place-items: center; }
  .ring { position: absolute; inset: 0; width: 100%; height: 100%; filter: drop-shadow(0 22px 26px rgb(30 2 12 / 0.5)); }
  .crest { position: relative; width: 29%; height: auto; }
  .cap { text-wrap: balance; margin-top: clamp(1rem, 5svh, 2.4rem); font-family: var(--serif); font-size: 1.5rem; line-height: 1.1; }
  .who { font-family: var(--serif); font-size: clamp(2.2rem, min(9.6vw, 11svh), 3.8rem); line-height: 1.05; margin-top: 0.85rem; }
</style>
