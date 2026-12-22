# Ishaan & Sanya wedding website

**Large extras** (original songs, hands frames, storyboards, backups) are in Google Drive: https://drive.google.com/drive/folders/1qwgGNdo2pgWZ59frNpLCXpoSmCSap9Gq

## What is here
| Folder | What it is |
|---|---|
| `Invite-OnePage/` | The new one-page invitation: one invitation to both the Cocktail & Ring Ceremony (Sat 6 Feb 2027) and the Wedding (Tue 9 Feb 2027). Svelte 5 + Vite. A preview, not yet published. See its README. |

## Publishing
`Invite-OnePage` is ready to replace the old seven-invitation site but is not live yet. Vercel publishes the `main` branch of `thesakshamgoel/ishaan-sanya-wedding` to https://ishaan-sanya-wedding.in, and its folder setting still has to change. Someone with access to that Vercel project (Saksham) does this:

1. Open a pull request with this version, but don't merge it yet.
2. In the Vercel project's settings, change **Root Directory** from `Invite-Site/deploy` to `Invite-OnePage`, and use Node.js 22 or 24. The install, build, output, redirect and header settings come from `Invite-OnePage/vercel.json`.
3. Merge the pull request straight after. Until then, that `main` has no `Invite-OnePage` folder, so new builds fail and the old site stays up. Check the site once the deployment finishes.

To go back, use Instant Rollback in Vercel to return to the last deployment of the old site.
Never commit a Vercel login token (`.gitignore` keeps `.env*` and `.vercel/` out).

## Getting back the old site
The old site and its docs are in the git history: `git checkout ab1c227 -- Invite-Site docs` brings both back.
