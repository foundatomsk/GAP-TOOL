# Package hours check

Estimated hours per step for the draft packages in `CLAUDE.md`, against their prices.
These are the studio's own estimates from the sample client run
(`clients/_sample-marlow-bakes/`) and the tools that now do the mechanical parts;
no client has been timed yet. Leo corrects the hours; the rule at the bottom is the point.
Written 10 Dec 2026.

## Brand Sprint, $1,800, 7 days

| Step | Hours | Note |
|---|---|---|
| Intake and discovery call | 2 | `intake.md`, email 1 and 2 |
| Wordmark, two routes, one revision round | 8 | the real work |
| Palette and type | 2 | `brand.yaml` |
| One-page guide | 0.5 | `tools/brand_guide.py --client` |
| Three post templates | 1.5 | `tools/client_templates.py --client`, then the text pass |
| Revisions and handoff | 3 | email 3 to 5, `handoff.md`, `how-to-use.md` |
| Project time | 2 | scheduling, files, the case-study ask |
| **Total** | **19** | **$95 an hour** |

## Launch Kit, $4,500, 14 days

| Step | Hours | Note |
|---|---|---|
| Brand Sprint | 19 | as above |
| Store set-up, 12 products | 8 | `store-setup.md`; the client supplies photos and copy facts |
| Product-image template | 2 | one HTML, one render |
| Twelve posts | 12 | one hour each with `/post`, including the render and alt text |
| Launch email | 2 | `tools/client_email.py --client`, then the copy |
| Project time | 3 | two more check-ins than a Sprint |
| **Total** | **46** | **$98 an hour** |

## Studio Monthly, $1,200 a month

| Step | Hours | Note |
|---|---|---|
| Twelve posts | 12 | as above; faster from month two with the templates |
| Four reel covers | 3 | |
| Four store graphics | 4 | |
| Monthly review note | 2 | `monthly.md` |
| Project time | 2 | the approval round each week |
| **Total** | **23** | **$52 an hour** |

## Deck, $600, 3 days

| Step | Hours | Note |
|---|---|---|
| Brief and the facts | 1.5 | |
| Build and one revision | 4 | `/deck` from the template |
| **Total** | **5.5** | **$109 an hour** |

## Tooling, from $900

Ten hours for a script of the Gap Tool's size at the "from" price is $90 an hour;
anything bigger is quoted on its own estimate.

## The rule

| Package | Hours | Rate | Floor $60 an hour |
|---|---|---|---|
| Brand Sprint | 19 | $95 | passes |
| Launch Kit | 46 | $98 | passes |
| Studio Monthly | 23 | $52 | **fails** |
| Deck | 5.5 | $109 | passes |
| Tooling | 10 | $90 | passes |

Studio Monthly is under the floor on these estimates. Two ways out, Leo picks:
raise it to $1,500 a month (23 hours at $65), or keep $1,200 and make it eight posts,
two reel covers and four store graphics (16 hours at $75). The second keeps the
price the capabilities deck's smaller clients can say yes to; the first is simpler
to explain. Recommendation: the second, because the monthly client's limit is
usually approval time, not post count.

Re-time this after the first real client; the estimates become a `status.md` line
per job and this table gets a measured column.
