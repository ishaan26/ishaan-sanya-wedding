<script>
  let { courtyard = false, floating = false } = $props();

  // The wedding scene keeps its petals along the edges, below the title.
  const edges = [
    { x: 3, c: 0, s: 20, t: 13, d: -2 }, { x: 11, c: 1, s: 16, t: 17, d: -9 }, { x: 6, c: 2, s: 15, t: 15, d: -13 }, { x: 15, c: 0, s: 13, t: 19, d: -5 },
    { x: 95, c: 1, s: 19, t: 14, d: -6 }, { x: 88, c: 0, s: 15, t: 18, d: -1 }, { x: 92, c: 2, s: 17, t: 16, d: -11 }, { x: 84, c: 1, s: 13, t: 20, d: -15 },
  ];

  // Stagger size, position and phase so the pattern stays stable when scrolling back.
  const list = $derived(courtyard || floating
    ? Array.from({ length: floating ? 20 : 28 }, (_, i) => ({
        x: (i * 37 + 4) % 99, y: (i * 53 + i * i + 17) % 100,
        c: [0, 1, 0, 2, 1][i % 5], s: 14 + i * 7 % 13,
        t: (floating ? 5 : 11) + i * 5 % 9, d: -i * 2.73,
      }))
    : edges);
</script>

<div class={['petals', { courtyard, floating }]} aria-hidden="true">
  {#each list as p, i (i)}
    <i style:left="{p.x}%" style:top={floating ? p.y + '%' : null} style:--c={p.c} style:--s="{p.s}px" style:--t="{p.t}s" style:--d="{p.d}s"></i>
  {/each}
</div>

<style>
  .petals {
    position: absolute; inset: calc(50% + (520 - var(--cy)) * var(--u)) 0 0; overflow: hidden; pointer-events: none; z-index: 1;
    -webkit-mask-image: linear-gradient(transparent, #000 18%); mask-image: linear-gradient(transparent, #000 18%);
  }
  @media (max-height: 480px) { .petals { top: 45%; } }
  .courtyard { inset: 0; }
  i {
    position: absolute; top: -6%; width: var(--s); aspect-ratio: 1;
    background: url('/art/petals.webp') calc(var(--c) * 100% / 3) 0 / 400% 300%;
    animation: fall var(--t) var(--d) linear infinite;
  }
  @keyframes fall {
    0% { transform: translate(0, 0) rotate3d(1, 0.4, 0.2, 0deg); }
    33% { transform: translate(14px, 37svh) rotate3d(1, 0.4, 0.2, 200deg); }
    66% { transform: translate(-10px, 74svh) rotate3d(1, 0.4, 0.2, 380deg); }
    100% { transform: translate(8px, 112svh) rotate3d(1, 0.4, 0.2, 600deg); }
  }
  .floating {
    inset: 63% 0 10%; overflow: visible; mask-image: none;
  }
  .floating i {
    scale: 1 0.42; rotate: -12deg;
    filter: drop-shadow(0 4px 2px rgb(62 21 23 / 0.5));
    animation: drift var(--t) var(--d) ease-in-out infinite alternate;
  }
  .floating i:nth-child(even) { rotate: 9deg; animation-direction: alternate-reverse; }
  @keyframes drift {
    from { transform: translate(-12px, 2px) rotate(-50deg); }
    50% { transform: translate(2px, -6px) rotate(15deg); }
    to { transform: translate(15px, 4px) rotate(75deg); }
  }
  @media (prefers-reduced-motion: reduce) { .petals { display: none; } }
</style>
