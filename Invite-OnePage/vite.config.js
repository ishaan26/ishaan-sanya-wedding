import { defineConfig } from 'vite';
import { svelte } from '@sveltejs/vite-plugin-svelte';
import { family, cocktail, wedding } from './src/lib/events.js';

// The invitation in plain writing, for index.html: what a guest sees if the script cannot run.
const safe = s => s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('"', '&quot;');
const plain = `<p>${safe(`${family.hosts} ${family.invite}`)}</p><h1>${safe(family.couple.join(' & '))}</h1>` + [cocktail, wedding].map(e =>
  `<h2>${safe(e.title)}</h2><p>${safe(`${e.day} ${e.year}, from ${e.time}`)}<br>${[e.place, e.landmark, e.road].map(safe).join('<br>')}</p><p><a href="${safe(e.map)}">Get directions</a> · <a href="${safe(e.ics)}">Add to calendar</a></p>`).join('');

// base './' makes the built page work from any folder (/, /invite/, ...).
// SITE_URL (for example https://ishaan-sanya-wedding.in/invite/) only fills in the link-preview addresses, which chat apps need in full.
export default defineConfig({
  base: './',
  plugins: [
    svelte(),
    { name: 'site-url', transformIndexHtml: html => html.replaceAll('%SITE_URL%', process.env.SITE_URL ?? '').replace('%PLAIN%', () => plain) },
  ],
  build: { target: 'es2020' },
});
