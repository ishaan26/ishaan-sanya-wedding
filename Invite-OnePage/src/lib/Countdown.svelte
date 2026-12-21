<script>
  let { to, until } = $props(); // milliseconds: when it starts, when it ends

  let now = $state(Date.now());
  $effect(() => {
    const t = setInterval(() => (now = Date.now()), 1000);
    return () => clearInterval(t);
  });

  const left = $derived(Math.max(0, to - now));
  const parts = $derived([
    ['days', Math.floor(left / 864e5)],
    ['hours', Math.floor(left / 36e5) % 24],
    ['min', Math.floor(left / 6e4) % 60],
    ['sec', Math.floor(left / 1e3) % 60],
  ]);
</script>

{#if now < to}
  <div class="count" role="timer" aria-label="Time until the wedding">
    <p class="cap">Until the wedding</p>
    <div class="row">
      {#each parts as [label, n] (label)}
        <div class="cell">
          <span class="n">{String(n).padStart(2, '0')}</span>
          <span class="l">{label}</span>
        </div>
      {/each}
    </div>
  </div>
{:else if now < until}
  <p class="done">The wedding is happening now</p>
{:else}
  <p class="done">Thank you for celebrating with us</p>
{/if}

<style>
  .count { display: grid; justify-items: center; gap: 0.5rem; }
  .cap, .l { font-size: 0.68rem; letter-spacing: 0.22em; text-transform: uppercase; color: var(--muted); }
  .row { display: flex; gap: clamp(0.9rem, 4vw, 1.6rem); }
  .cell { display: grid; justify-items: center; min-width: 2.6rem; }
  .n { font-family: var(--serif); font-size: clamp(1.9rem, 6vw, 2.5rem); line-height: 1; color: var(--wine); font-variant-numeric: lining-nums tabular-nums; }
  .l { margin-top: 0.2rem; font-size: 0.6rem; }
  .done { font-family: var(--serif); font-size: 1.4rem; color: var(--wine); }
</style>
