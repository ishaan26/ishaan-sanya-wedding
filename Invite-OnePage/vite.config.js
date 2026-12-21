import { defineConfig } from 'vite';
import { svelte } from '@sveltejs/vite-plugin-svelte';

// base './' makes the built page work from any folder (/, /invite/, ...).
// SITE_URL (for example https://ishaan-sanya-wedding.in/invite/) only fills in the link-preview addresses, which chat apps need in full.
export default defineConfig({
  base: './',
  plugins: [
    svelte(),
    { name: 'site-url', transformIndexHtml: html => html.replaceAll('%SITE_URL%', process.env.SITE_URL ?? '') },
  ],
  build: { target: 'es2020' },
});
