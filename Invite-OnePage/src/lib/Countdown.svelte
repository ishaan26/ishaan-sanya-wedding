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
    ['minutes', Math.floor(left / 6e4) % 60],
    ['seconds', Math.floor(left / 1e3) % 60],
  ]);
</script>

{#if now < to}
  <div class="count" role="timer" aria-label="Time until the wedding">
    <p class="cap">Countdown to the wedding</p>
    <div class="row">
      {#each parts as [label, n] (label)}
        <div class="cell">
          <span class="n">{String(n).padStart(2, '0')}</span>
          <span class="l">{n === 1 ? label.slice(0, -1) : label}</span>
        </div>
      {/each}
    </div>
  </div>
{:else if now < until}
  <p class="done">The wedding celebrations are under way.</p>
{:else}
  <p class="done">Thank you for celebrating with us.</p>
{/if}

<style>
  /* The --count- values are for a section that needs other sizes. */
  .count { display: grid; justify-items: inherit; gap: 0.6rem; }
  .cap { display: var(--count-cap, block); font-family: var(--serif); font-size: var(--count-words, 1.5rem); line-height: 1.1; color: var(--wine-deep); }
  .row { display: flex; gap: var(--count-gap, clamp(0.6rem, 3.5vw, 1.8rem)); }
  .cell { display: grid; justify-items: center; min-width: 3rem; }
  .n { font-family: var(--serif); font-size: var(--count-size, clamp(2.6rem, 10vw, 3.4rem)); line-height: 1; color: var(--wine); font-variant-numeric: lining-nums tabular-nums; }
  .l { margin-top: 0.15rem; font-size: clamp(0.82rem, 4vw, 0.95rem); color: var(--on-soft, var(--wine-deep)); }
  .done { font-family: var(--serif); font-size: 1.7rem; color: var(--wine); }
</style>
