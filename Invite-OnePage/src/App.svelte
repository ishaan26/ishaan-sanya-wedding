<script>
  import VelvetFilters from './lib/VelvetFilters.svelte';
  import Hero from './lib/Hero.svelte';
  import CocktailScene from './lib/CocktailScene.svelte';
  import CocktailDate from './lib/CocktailDate.svelte';
  import WeddingScene from './lib/WeddingScene.svelte';
  import WeddingDate from './lib/WeddingDate.svelte';
  import Closing from './lib/Closing.svelte';
  import Sound from './lib/Sound.svelte';
  import { cocktail, wedding } from './lib/events.js';
</script>

<VelvetFilters />
<main>
  <Hero />
  <CocktailScene ev={cocktail} />
  <CocktailDate ev={cocktail} />
  <WeddingScene ev={wedding} />
  <WeddingDate ev={wedding} />
</main>
<Closing />
<Sound />
