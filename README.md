# Ishaan & Sanya: wedding invitations

The code and finished files behind https://ishaan-sanya-wedding.in: a home page and seven animated invitations (Vyah Hath, Bhajan Sandhya, Haldi, Cocktail & Ring Ceremony, Saint, Musical Night, Wedding), February 2027.

| Folder | What it is |
|---|---|
| `Invite-Series/` | The seven invitations and the home page: `src/` (page code), `tools/` (build and check scripts), `site/` (built pages, art and music) |
| `Invite-Site/deploy/` | Exactly what is online |
| `Invite-Art/` | Python (Blender) scripts that drew the art and the hands |
| `Invite-Home-Ivory/` | The ivory home page design |
| `Haldi-Film/` | The 15-second Haldi film made in code |

Build one invitation: see `Invite-Series/README.md`. Publish: `python Invite-Series/tools/deploy.py`, then `vercel deploy --prod` inside `Invite-Site/deploy`.

Fonts, libraries and music are listed in `CREDITS.md`. The songs are cover versions by other artists and remain theirs.
