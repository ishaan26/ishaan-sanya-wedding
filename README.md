# Ishaan & Sanya wedding website

**Large extras** (original songs, hands frames, storyboards, backups) are in Google Drive: https://drive.google.com/drive/folders/1qwgGNdo2pgWZ59frNpLCXpoSmCSap9Gq

## What is here
| Folder | What it is |
|---|---|
| `Invite-OnePage/` | The new one-page invitation for the Cocktail & Ring Ceremony (Sat 6 Feb 2027) and the Wedding (Tue 9 Feb 2027). Svelte 5 + Vite. A preview, not yet published. See its README. |
| `Invite-Site/deploy/` | The finished pages of the earlier seven-invitation site, as live at https://ishaan-sanya-wedding.in. Only the built files remain. The source and art scripts that made them were removed (they are still in the git history). |
| `docs/` | Design rules, status notes, change log and credits. Written for the earlier seven-invitation site, so parts are out of date. |

## Publishing
Vercel publishes `Invite-Site/deploy` from the `main` branch of `thesakshamgoel/ishaan-sanya-wedding`. A push to `main` is live in under a minute.
Do not run `vercel deploy` inside `Invite-Site/deploy`. Never commit a Vercel login token (`.gitignore` keeps `.env*` and `.vercel/` out).
Pushing needs write access: ask Saksham.

## Getting back the old source
Everything that was removed is in git. `git log --diff-filter=D --name-only` lists what went, and
`git checkout <commit before the removal> -- Invite-Series` brings a folder back (the same works for `Invite-Art`, `Invite-Home-Ivory`, `Haldi-Film` and the other `Invite-Site` folders).
