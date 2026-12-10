# Contrast: what may sit on what

Measured 10 Dec 2026 with the WCAG 2 formula from the hex values in `palette.css`
and `brands/freeport/house-codes.md`. AA is 4.5:1 for body text and 3:1 for large
text (18 px regular or 14 px bold and up; on a 1080 px post, anything over 28 px).
Graphics and rules need 3:1. Re-run the numbers if a colour changes.

## Studio

| Pair | Ratio | Grade | Use |
|---|---|---|---|
| ink on paper | 16.1:1 | AAA | body, headings, anything |
| ink on field | 13.6:1 | AAA | text inside a field or table cell |
| paper on accent | 4.2:1 | AA large | a label or button in accent: large type only |
| ink on accent | 3.9:1 | AA large | large type only; prefer paper on accent |
| ink on muted | 4.0:1 | AA large | avoid; muted is a text colour, not a ground |
| paper on muted | 4.0:1 | AA large | avoid |
| accent on field | 3.5:1 | AA large | a large number or rule in accent on a field |
| muted on field | 3.4:1 | AA large | captions in a field: 28 px and up on a post |
| paper on field | 1.2:1 | fails | never as text; field is a ground for ink |
| accent on muted | 1.0:1 | fails | never |

Muted (`#7a756d`) on paper is 4.0:1: it passes only as large text. Captions and
footers in muted stay at 28 px or more on a 1080 px frame and 12 pt or more in
print, which the templates already do. For small text use ink.

## Freeport

| Pair | Ratio | Grade | Use |
|---|---|---|---|
| BLACK on PAPER | 16.0:1 | AAA | forms, labels, the declaration |
| red 001 on PAPER | 5.3:1 | AA | red type on paper garments and cards: body size is fine, small print in BLACK |
| red 001 on BLACK | 3.0:1 | graphic only | the red ink on a BLACK garment is a mark, not text; any words on BLACK that must be read go in PAPER |
| mute on PAPER | 5.8:1 | AA | form captions and the small print |
| mute on field | 5.2:1 | AA | captions inside a field |
| red 001 on field | 4.8:1 | AA | a red stamp on a field |

The one-ink rule stands: these numbers decide only how large the red type is set
and where the second colour is PAPER rather than red.

## One thing to fix

The pillar label on the studio post template ("Teach · 01", the handle) is 22 px
muted on paper: 4.0:1 at a size that is small text. It reads as decoration, but
the cheap fix is ink at 22 px or muted at 28 px. Decision for Leo; the 25 queued
studio posts regenerate with one command (`python3 tools/studio_posts.py`) once
the template changes. The tape and night themes pass at the same sizes (muted on
tape paper 4.3:1, night 5.7:1).

## Checking a new pair

```
python3 tools/contrast.py '#7a756d' '#f4efe6'
```
