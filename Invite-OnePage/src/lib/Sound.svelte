<script>
  import { onMount } from 'svelte';

  const SRC = 'art/song.mp3';
  const START = 6;      // seconds: where the song begins, and where it comes back to when it loops
  const VOLUME = 0.55;
  const FADE = 800;     // ms

  let playing = $state(false);
  let hinted = $state(true);   // the soft pulse that says "tap for music", until music has been started or stopped
  let audio;
  let fading = 0;
  let fixed = false;           // the page cannot set the volume (iPhone, iPad)
  let pausedByPage = false;    // we paused it only because the page went to the background

  function fade(to, then) {
    cancelAnimationFrame(fading);
    // iPhones keep the volume to themselves: there is nothing to fade, so the song must not run on while we wait.
    if (fixed) return then?.();
    const from = audio.volume, t0 = performance.now();
    const step = now => {
      const k = Math.max(0, Math.min(1, (now - t0) / FADE));
      audio.volume = from + (to - from) * k;
      if (k < 1) fading = requestAnimationFrame(step); else then?.();
    };
    fading = requestAnimationFrame(step);
  }

  async function start() {
    if (audio.currentTime < START) audio.currentTime = START;
    audio.volume = 0;
    try {
      await audio.play();
    } catch {
      return false; // the browser wants a real tap first
    }
    playing = true; hinted = false;
    fade(VOLUME);
    return true;
  }

  function stop() {
    playing = false; hinted = false;
    fade(0, () => audio.pause());
  }

  function toggle() { playing ? stop() : start(); }

  onMount(() => {
    audio = new Audio();
    audio.preload = 'none'; // before the address, or it starts to load at once
    audio.src = SRC;
    audio.volume = VOLUME;
    setTimeout(() => { fixed = audio.volume === 1; }); // a moment later: an iPhone may first repeat what it was told
    audio.addEventListener('ended', () => { audio.currentTime = START; audio.play().catch(() => {}); });

    // Get the song ready once the page has settled, so the first tap starts it at once.
    const ready = () => { audio.preload = 'auto'; audio.load(); };
    if (document.readyState === 'complete') setTimeout(ready, 1200); else addEventListener('load', () => setTimeout(ready, 1200), { once: true });

    // The first tap or key press anywhere starts the music. The sound button is left to do its own job.
    let armed = true;
    const first = async e => {
      if (!armed) return;
      if (e.target instanceof Element && e.target.closest('[data-sound]')) { armed = false; return; }
      if (await start()) armed = false;
    };
    const events = ['click', 'touchend', 'keydown'];
    events.forEach(n => addEventListener(n, first, { passive: true }));

    // Music stops when the page goes to the background and comes back when it returns.
    const vis = () => {
      if (document.hidden) { // also halfway through a fade out, which stands still in the background
        cancelAnimationFrame(fading);
        pausedByPage = playing;
        audio.pause();
      } else if (pausedByPage) {
        pausedByPage = false;
        audio.volume = VOLUME;
        audio.play().catch(() => { playing = false; });
      }
    };
    document.addEventListener('visibilitychange', vis);

    return () => {
      events.forEach(n => removeEventListener(n, first));
      document.removeEventListener('visibilitychange', vis);
      cancelAnimationFrame(fading);
      audio.pause();
    };
  });
</script>

<button class={["sound", hinted && "hint"]} data-sound type="button" aria-label={playing ? 'Pause the music' : 'Play the music'} onclick={toggle}>
  {#if playing}
    <span class="bars" aria-hidden="true"><i></i><i></i><i></i></span>
  {:else}
    <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M9 18V6l10-2v12" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" /><circle cx="6.5" cy="18" r="2.5" fill="currentColor" /><circle cx="16.5" cy="16" r="2.5" fill="currentColor" /></svg>
  {/if}
</button>

<style>
  .sound {
    position: fixed; z-index: 10; right: max(10px, env(safe-area-inset-right)); bottom: max(12px, env(safe-area-inset-bottom));
    width: 44px; height: 44px; display: grid; place-items: center; border-radius: 50%; cursor: pointer;
    color: var(--wine); background: rgb(251 244 233 / 0.82); border: 1px solid rgb(168 124 50 / 0.6);
    -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px);
    box-shadow: 0 8px 20px -10px rgb(74 16 32 / 0.5);
    transition: transform 0.35s var(--ease);
  }
  .sound:hover { transform: scale(1.06); }
  .hint::after { content: ''; position: absolute; inset: -1px; border-radius: 50%; border: 1px solid var(--gold); animation: ring 2.8s var(--ease) infinite; }
  @keyframes ring { 0% { transform: scale(1); opacity: 0.8; } 100% { transform: scale(1.7); opacity: 0; } }

  .bars { display: flex; gap: 3px; align-items: flex-end; height: 16px; }
  .bars i { width: 3px; height: 100%; border-radius: 2px; background: currentColor; transform-origin: bottom; animation: bar 1.4s ease-in-out infinite; }
  .bars i:nth-child(2) { animation-delay: -0.5s; }
  .bars i:nth-child(3) { animation-delay: -0.9s; }
  @keyframes bar { 0%, 100% { transform: scaleY(0.3); } 50% { transform: scaleY(1); } }

  @media (prefers-reduced-motion: reduce) { .hint::after, .bars i { animation: none; } .bars i { transform: scaleY(0.7); } .sound { transition: none; } }
</style>
