<script>
  // Map the folds' original intensity to the shadows and highlights of the new velvet.
  const peacock = '0.05 0 0 0 0   1.05 0 0 0 0.025   1.10 0 0 0 -0.012   0 0 0 1 0';
  const sapphire = '0.24 0 0 0 -0.08   0.67 0 0 0 -0.21   1.24 0 0 0 -0.32   0 0 0 1 0';
  const redVelvet = '0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  12 -45 20 0 -0.18';
</script>

<!-- The cloth is painted into the pavilion. Use the red
     fabric as a mask to keep the stone and gold trim in their original colours. -->
{#snippet tint(matrix)}
  <feColorMatrix in="SourceGraphic" values={matrix} />
  <feComposite in2="cloth" operator="in" />
  <feComposite in2="SourceGraphic" operator="over" />
{/snippet}

<svg width="0" height="0" aria-hidden="true" style="position:absolute">
  <defs>
    <filter id="sapphire" color-interpolation-filters="sRGB" x="0" y="0" width="100%" height="100%">
      <feColorMatrix values={sapphire} />
    </filter>
    <filter id="peacock" color-interpolation-filters="sRGB">
      <!-- The centre opening and two slivers of cloth between the pillars. -->
      <feColorMatrix in="SourceGraphic" x="24%" y="33%" width="52%" height="51%" values={redVelvet} result="centre" />
      <feColorMatrix in="SourceGraphic" x="19%" y="47%" width="62%" height="20%" values={redVelvet} />
      <feComposite in2="centre" operator="over" result="cloth" />
      {@render tint(peacock)}
    </filter>
    <filter id="reflection" color-interpolation-filters="sRGB">
      <feColorMatrix x="19%" y="20%" width="62%" height="80%" values={redVelvet} result="cloth" />
      {@render tint(peacock)}
    </filter>
  </defs>
</svg>
