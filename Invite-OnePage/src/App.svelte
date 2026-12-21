<script>
  import Hero from './lib/Hero.svelte';
  import EventSection from './lib/EventSection.svelte';
  import Closing from './lib/Closing.svelte';
  import Sound from './lib/Sound.svelte';
  import { cocktail, wedding } from './lib/events.js';
</script>

<main>
  <Hero {wedding} />
  <EventSection ev={cocktail} id="cocktail" tone="blush" image="art/cocktail.webp" alt="Two gold rings with diamonds on a wine velvet cushion, between curtains and roses" width={760} height={1351} />
  <EventSection ev={wedding} id="wedding" tone="cream" flip image="art/wedding.webp" alt="A mandap with two chairs under an arch of roses, in front of a palace" width={972} height={1152} />
  <Closing />
</main>
<Sound />
