# Studio Instagram profile

*10 December 2026. Draft; Leo picks the name and one bio. Assets from `python3 tools/studio_profile.py --render`
(`assets/profile/`). The account is set up by hand; the API cannot change a profile.*

## Fields

| Field | Value | Note |
|---|---|---|
| Name | High Tide Studios **or** Hitai Studio | the open name question; the name field is searchable, so it carries the public name, not a tagline |
| Handle | with the name; candidates listed once the name is set | |
| Category | Design studio | |
| Avatar | `assets/profile/avatar.png` | the mark alone on paper, per `brand/brand.md`; the circle crop keeps all three lines |
| Link | the site, once the certificate is renewed; until then no link | one link, the site; the Gap Tool page gets its own post, not the bio |
| Pronouns, contact | Leo decides | |

## Bio (150 characters; pick one)

1. `Design studio, New York. Drop graphics, capsules, pop-ups for independent brands. A model designs, a person approves.` (117)
2. `New York design studio. Clothing graphics and pop-ups for small brands, and a label of our own. Designed by a model, cleared by a person.` (137)
3. `Design for brands and for ourselves. New York. Work, process, one rule a post.` (78)

Option 1 is the recommendation: it says what we sell, where, and the AI line once, in the studio's own words.
Option 3 is the brand.md tagline and says the least. No emoji, no line breaks, no hashtags in the bio.

## Highlights (left to right)

| Cover | Name shown | Holds |
|---|---|---|
| `highlight-work.png` | Work | the case-study stories as they are posted |
| `highlight-process.png` | Process | how a job runs (`stories.md`, frames 2 and 3) |
| `highlight-teach.png` | Teach | one rule a post, kept |
| `highlight-offer.png` | Offers | the three jobs and the packages, kept while the prices stand |
| `highlight-studio.png` | Studio | hello, the folder, the model and the person (frames 1, 4, 5, 6) |

Highlights are added after the first story in each is posted (6 January onward, `stories.md`); an empty
highlight is not created.

## First nine posts

The grid preview (`python3 tools/grid_preview.py`, `grid-studio.png`) shows the first nine in order. The rule
from `brand.md` holds: one accent per layout, text sets left, no two reels next to each other in the grid.

## Before it goes live (Leo)

- Name and handle decided; certificate renewed so the link works.
- Credentials to the agency through the secure form, never chat (`tools/instagram_publish.py` explains the token).
- The first post (6 January) approved in its queue file; the AI-label rule decided (`research/2026-12-10-ai-disclosure.md`).
