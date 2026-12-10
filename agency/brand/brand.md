# Brand: High Tide Studios

Direction D1, paper & ink, chosen 10 Dec 2026 (see `research/2026-12-10-ideation.md`, section 4).
Draft 01: Leo confirms or changes the wordmark before it goes on the site or the feed.

## Identity
- Name: High Tide Studios. Short form: High Tide. Never "HTS" in public.
- Wordmark: `brand/logo.svg` (mark + name), `brand/logo-mark.svg` (mark alone, for avatars and favicons).
  The mark is three tide lines rising left to right; the top line carries the accent. Live type: outline before final use.
- Tagline (working): "Design for brands and for ourselves." Used in bios only, never on the logo.
- Line under the name on documents: "New York".

## Palette (`brand/palette.css`)
| Role | Hex | Use |
|---|---|---|
| Ink | #141414 | text, logo |
| Paper | #f4efe6 | backgrounds |
| Accent | #d8321f | one per layout, max: a word in a headline, a rule, the top tide line |
| Muted | #7a756d | captions, labels, rules |
| Field | #e4ddd0 | image wells and placeholders |

Freeport has its own palette (`brands/freeport/house-codes.md`); the two are related by the red and the paper, on purpose, but never mixed on one layout. Which colour may sit on which, with the measured ratios: `contrast.md`. Muted is a large-text colour only.

## Type
- Display: Helvetica Neue 700 (Helvetica, Arial fallback). Tight: letter-spacing −0.02em. Headlines sentence case.
- Text: Georgia 400 (Times fallback). Body copy, long captions, deck paragraphs.
- Labels: SF Mono 500 (Menlo, Consolas fallback), uppercase, letter-spacing 0.08em. Borrowed from direction D2 for process posts and anything that counts or measures.
- Scale: 12 / 14 / 18 / 24 / 36 / 56 on screen; Instagram posts use 22 label (ink) / 36 body / 104 hook (84 for long hooks, 132 when the hook is alone on the slide).
- Licensed webfonts (Archivo for display, say) are a later decision; the system stack renders identically everywhere today.

## Voice
- Three adjectives: plain, specific, dry.
- Sounds like: a brief written by someone who has done it before. Never sounds like: a launch announcement.
- Caption formula: hook line (8 words or fewer), one idea, one ask. No hashtags in the caption; up to 5 in the first comment.
- No hype words (elevate, unleash, seamless, empower), no exclamation marks in client email, one emoji max on Instagram and only when the caption needs it.
- Say plainly, where relevant, that a model designs and a person approves.

## Layout rules
- Grid: 8 pt. Margins: 1/12 of the short side (90 px on a 1080 post).
- One accent per layout. Photography or illustration, not both.
- Text sets left. Centring only for a single word or a mark.
- Posts and stories: the hook at the top, everything else set up from the foot rule, so the frame is held at both ends (composition A, design pass 10 Dec 2026; route B kept in `samples/routes/`).
- Logo never smaller than 24 px (mark) or 180 px (wordmark) on screen. Clear space: the height of the mark.
- Rule under the content, above the footer, in the accent: the one fixed element on every post and page.

## Files
- `post-template.html`: Instagram feed post, three themes; the paper theme is the brand. `tools/studio_posts.py` builds posts from it.
- `guide.pdf`: this file as one letter page, built by `python3 tools/brand_guide.py`; the template for the one-page guide a Brand Sprint hands over.
- `logo.svg`, `logo-mark.svg`, `palette.css`.
- `samples/`: the same post in three directions, kept for the record.
- Deck template: inside `tools/deck_build.py` (the `/deck` skill builds a folder in `decks/` from it).
