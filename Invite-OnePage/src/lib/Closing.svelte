<script>
  import { reveal } from './reveal.js';
</script>

<footer class="closing">
  <img class="crest" src="art/crest.webp" alt="" width="560" height="543" loading="lazy" decoding="async" {@attach reveal()}>
  <p class="cap" {@attach reveal(150)}>With Regards</p>
  <p class="who" {@attach reveal(250)}>Anu &amp; Rajesh Goel</p>
</footer>

<style>
  .closing { display: grid; justify-items: center; gap: 0.5rem; text-align: center; padding: clamp(3rem, 8vw, 5rem) 1.5rem calc(5rem + env(safe-area-inset-bottom)); background: var(--ivory); }
  .crest { width: clamp(88px, 22vw, 120px); height: auto; margin-bottom: 1rem; }
  .cap { font-size: 0.76rem; letter-spacing: 0.32em; text-transform: uppercase; color: var(--gold-text); }
  .who { font-family: var(--serif); font-size: clamp(1.9rem, 7vw, 2.5rem); color: var(--wine-deep); line-height: 1.1; }
</style>
