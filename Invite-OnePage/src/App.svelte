<script>
  import Hero from './lib/Hero.svelte';
  import Invitation from './lib/Invitation.svelte';
  import CocktailScene from './lib/CocktailScene.svelte';
  import WeddingScene from './lib/WeddingScene.svelte';
  import Closing from './lib/Closing.svelte';
  import Sound from './lib/Sound.svelte';
  import { family, cocktail, wedding } from './lib/events.js';
</script>

<!-- One invitation: the cover, the family's words and both dates, the two celebrations in order, the family's closing.
     How one scene becomes the next is at the end of app.css. -->
<main>
  <Hero dates={[cocktail, wedding]} {family} />
  <Invitation {family} events={[cocktail, wedding]} />
  <CocktailScene ev={cocktail} />
  <WeddingScene ev={wedding} {family} />
</main>
<Closing {family} />
<Sound />
