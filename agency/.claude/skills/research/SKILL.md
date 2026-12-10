---
name: research
description: Dated research briefs with sources: competitors, trends, platform changes, a client's market, or a weekly digest.
---

# /research

Modes: `brief <topic>`, `competitors <niche>`, `client <name>`, `digest` (routine).

## Method
1. Define the question in one sentence at the top of the file.
2. Search broadly, then read the three best sources properly. Prefer primary sources (the platform's own docs, the company's own pages) over commentary.
3. Write `research/YYYY-MM-DD-<topic>.md`: question, findings (each with a source link), "So what" (what we do about it), which goal in `goals/current-quarter.md` it serves.
4. If a finding changes how we work, add a line to `goals/decisions.md` or propose a change to `CLAUDE.md`.

## Digest (weekly)
- Instagram and Squarespace: feature, API or policy changes that affect us.
- Three competitors: what they posted, launched or changed.
- One trend worth a post or a service.
- End with two concrete suggestions.

Fan out to the `researcher` agent for parallel topics; assemble and edit the result yourself.
