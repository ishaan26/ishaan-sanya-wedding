<script>
  import { reveal } from './reveal.js';

  let { ev, id, tone, flip = false, image, alt, width, height } = $props();
  // Android (and the chat apps' own browsers on it) save a .ics file without offering to add it, so they get the
  // Google Calendar link. iPhones, iPads and computers open the .ics in their own calendar.
  const android = /Android/i.test(navigator.userAgent);
  const calHref = $derived(android ? ev.calendar : ev.ics);
  const soon = $derived(ev.allday || ev.time.startsWith('Time to'));
</script>

<section {id} class={["event", tone, flip && "flip"]}>
  <div class="wrap">
    <figure class="art" style:--ar={width / height} {@attach reveal()}>
      <div class="frame">
        <img class="pic" src={image} {alt} {width} {height} loading="lazy" decoding="async">
      </div>
    </figure>

    <div class="text">
      <p class="lead" {@attach reveal()}>{ev.lead}</p>
      <h2 class="title" {@attach reveal(120)}>{ev.title}</h2>

      <svg class="rule" {@attach reveal(200)} viewBox="0 0 200 14" width="200" height="14" aria-hidden="true">
        <path d="M0 7h82M118 7h82" stroke="currentColor" stroke-width="1" fill="none" />
        <path d="M100 1l6 6-6 6-6-6z" fill="currentColor" />
      </svg>

      <div class="date" {@attach reveal(280)}>
        <span class="dow">{ev.weekday}</span>
        <span class="num">{ev.num}</span>
        <span class="mon">{ev.month} {ev.year}</span>
      </div>

      <p class={["time", soon && "soon"]} {@attach reveal(340)}>{ev.time}</p>

      <p class="venue" {@attach reveal(400)}>
        <span class="place">{ev.place}</span>
        <span class="addr">{ev.at}</span>
      </p>

      <div class="actions" {@attach reveal(480)}>
        <a class="btn primary" href={ev.map} target="_blank" rel="noopener">Directions</a>
        <a class="btn" href={calHref} target={android ? '_blank' : undefined} rel={android ? 'noopener' : undefined}>Add to calendar</a>
      </div>
    </div>
  </div>
</section>

<style>
  .event { position: relative; padding: clamp(3.5rem, 9vw, 7rem) 1.5rem; }
  .blush { background: linear-gradient(to bottom, var(--ivory) 0%, var(--blush) 14%, var(--blush) 86%, var(--cream) 100%); }
  .cream { background: linear-gradient(to bottom, var(--cream) 0%, #efe0c8 16%, #efe0c8 84%, var(--ivory) 100%); }

  .wrap { max-width: 1080px; margin: 0 auto; display: grid; gap: clamp(2rem, 6vw, 3.2rem); justify-items: center; align-items: center; }

  .art { margin: 0; width: min(100%, 400px, calc(70svh * var(--ar))); }
  .frame {
    position: relative; border-radius: 26px; overflow: hidden;
    box-shadow: 0 0 0 1px rgb(168 124 50 / 0.5), 0 0 0 9px var(--ivory), 0 0 0 10px rgb(168 124 50 / 0.45), 0 28px 50px -18px rgb(74 16 32 / 0.35);
  }
  .pic { width: 100%; height: auto; }
  /* The picture drifts a touch slower than the page, where the browser supports it. */
  @supports (animation-timeline: view()) {
    @media (prefers-reduced-motion: no-preference) {
      .pic { transform: scale(1.07); animation: drift linear both; animation-timeline: view(); animation-range: cover; }
      @keyframes drift { from { translate: 0 3%; } to { translate: 0 -3%; } }
    }
  }

  .text { display: grid; justify-items: center; text-align: center; gap: 0.2rem; width: 100%; max-width: 30rem; }
  .lead { font-size: 0.76rem; letter-spacing: 0.3em; text-transform: uppercase; color: var(--gold-text); text-wrap: balance; }
  .title { font-family: var(--serif); font-weight: 600; font-size: clamp(2.5rem, 9.5vw, 3.7rem); line-height: 1.02; color: var(--wine-deep); margin-top: 0.5rem; text-wrap: balance; }
  .rule { margin: 1.3rem 0 1.1rem; color: var(--gold); }

  .date { display: grid; justify-items: center; line-height: 1; }
  .dow { font-size: 0.82rem; letter-spacing: 0.32em; text-transform: uppercase; color: var(--muted); }
  .num { font-family: var(--serif); font-size: clamp(5.4rem, 24vw, 7.4rem); color: var(--wine); line-height: 0.95; margin: 0.15rem 0 0.2rem; font-variant-numeric: lining-nums; }
  .mon { font-family: var(--serif); font-size: clamp(1.5rem, 5.6vw, 1.9rem); color: var(--wine-deep); }

  .time { margin-top: 1.1rem; font-size: 1rem; letter-spacing: 0.14em; text-transform: uppercase; color: var(--wine-deep); }
  .time.soon { font-family: var(--serif); font-size: 1.45rem; letter-spacing: 0.02em; text-transform: none; color: var(--muted); }

  .venue { margin-top: 1.1rem; display: grid; gap: 0.15rem; }
  .place { font-family: var(--serif); font-size: clamp(1.55rem, 5.4vw, 1.9rem); color: var(--wine-deep); line-height: 1.15; }
  .addr { color: var(--muted); font-size: 0.98rem; text-wrap: balance; }

  .actions { display: flex; flex-wrap: wrap; justify-content: center; gap: 0.8rem; margin-top: 1.7rem; }
  .btn {
    display: inline-flex; align-items: center; justify-content: center; min-height: 48px; padding: 0 1.5rem;
    border-radius: 999px; border: 1px solid var(--gold); color: var(--wine-deep); text-decoration: none;
    font-size: 0.78rem; letter-spacing: 0.18em; text-transform: uppercase; background: transparent;
    transition: transform 0.35s var(--ease), background-color 0.35s var(--ease), color 0.35s var(--ease), box-shadow 0.35s var(--ease);
  }
  .btn:hover { transform: translateY(-2px); background: rgb(168 124 50 / 0.12); }
  .btn.primary { background: var(--wine); border-color: var(--wine); color: var(--ivory); box-shadow: 0 10px 22px -12px rgb(123 26 51 / 0.7); }
  .btn.primary:hover { background: var(--wine-deep); }

  @media (max-width: 440px) {
    .lead { letter-spacing: 0.2em; }
    .actions { gap: 0.6rem; }
    .btn { padding: 0 1.05rem; letter-spacing: 0.12em; font-size: 0.74rem; }
  }
  @media (min-width: 900px) {
    .wrap { grid-template-columns: 1fr 1fr; gap: clamp(3rem, 7vw, 6rem); }
    .art { width: min(100%, 440px); justify-self: center; }
    .flip .art { order: 2; }
  }
  @media (prefers-reduced-motion: reduce) { .btn { transition: none; } .btn:hover { transform: none; } }
</style>
