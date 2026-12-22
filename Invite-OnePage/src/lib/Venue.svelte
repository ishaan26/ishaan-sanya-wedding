<script>
  let { ev } = $props();
  // Android (and the chat apps' own browsers on it) save a .ics file without offering to add it, so they get the
  // Google Calendar link. iPhones, iPads and computers open the .ics in their own calendar.
  const android = /Android/i.test(navigator.userAgent);
  const calHref = $derived(android ? ev.calendar : ev.ics);
</script>

<div class="venue">
  <time class="time" datetime={ev.start}>From {ev.time}</time>
  <p class="place">{ev.place}</p>
  <p class="addr">{ev.landmark}<br>{ev.road}</p>
  <div class="actions">
    <a class="btn primary" href={ev.map} target="_blank" rel="noopener" aria-label="Get directions to {ev.place}">Get directions</a>
    <a class="btn" href={calHref} target={android ? '_blank' : undefined} rel={android ? 'noopener' : undefined} aria-label="Add to calendar, {ev.name}">Add to calendar</a>
  </div>
</div>

<style>
  /* Colours come from the section: --on is the writing, --fill and --on-fill the main button. The --venue- values are
     for a section that needs other sizes; without them these are the page's own. */
  .venue { display: grid; justify-items: center; text-align: center; color: var(--on); }
  .time { font-family: var(--serif); font-size: var(--venue-time, clamp(1.7rem, 6.4vw, 2.3rem)); line-height: 1.1; font-variant-numeric: lining-nums; }
  .place { font-family: var(--serif); font-size: var(--venue-place, clamp(2.4rem, min(10vw, 12svh), 4rem)); line-height: 1; margin-top: 0.5rem; text-wrap: balance; }
  .addr { font-size: 1.06rem; margin-top: var(--venue-near, 0.9rem); max-width: 24rem; text-wrap: balance; color: var(--on-soft); }
  .actions { display: flex; flex-wrap: wrap; justify-content: center; gap: 0.75rem; margin-top: var(--venue-gap, 2rem); }
  .btn {
    display: inline-flex; align-items: center; justify-content: center; min-height: var(--venue-btn, 50px); padding: 0 1.5rem;
    border-radius: 999px; border: 1.5px solid currentColor; color: var(--on); text-decoration: none; font-size: 1.02rem;
    transition: transform 0.35s var(--ease), background-color 0.35s var(--ease), color 0.35s var(--ease);
  }
  @media (max-width: 420px) { .btn { padding: 0 1rem; font-size: 0.95rem; } }
  @media (max-width: 350px) {
    .actions { flex-direction: var(--venue-flow, column); }
    .addr { font-size: 1rem; }
  }
  .btn.primary { background: var(--fill); border-color: var(--fill); color: var(--on-fill); }
  @media (hover: hover) {
    .btn:hover { background: var(--on); color: var(--on-fill); transform: translateY(-2px); }
    .btn.primary:hover { background: var(--fill-hover); }
  }
  .btn:active { transform: scale(0.97); }
  @media (min-width: 900px), (min-width: 560px) and (max-height: 480px) {
    .venue { justify-items: var(--venue-items, start); text-align: var(--venue-text, left); }
    .actions { justify-content: var(--venue-items, flex-start); }
  }
  @media (prefers-reduced-motion: reduce) { .btn { transition: none; } .btn:hover, .btn:active { transform: none; } }
</style>
