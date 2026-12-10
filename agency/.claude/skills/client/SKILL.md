---
name: client
description: Run a client job end to end: scaffold the folder, intake, brief, quote, the five emails, deliverables, handoff, status.
---

# /client

Input: a lead that said yes, or a client name and the package they asked about. Output: a folder under
`clients/<slug>/` that carries the whole job, deliverables built by the tools, and a status line after every session.

## Order of work
1. **Scaffold.** `python3 tools/new_client.py "Name"` (add `--lead` if there is no row in `pipeline/leads.md`).
   It copies `clients/_template/` and fills the name and date.
2. **Intake.** Ask the ten questions in `intake.md` on the call or by email; write the answers in the client's words.
3. **Brief.** Fill `brief.md`: contact, business, engagement (the package and price from `CLAUDE.md`, nothing else),
   goal in their words, audience, must have / must avoid, references, assets received. No invented facts.
4. **Quote.** Email 1 from `emails.md` as a Gmail draft. Leo sends. Half on signing, half at handoff, as the template says.
5. **Kickoff.** Email 2; the "what we need from you" list comes from the intake gaps.
6. **Make.** By package:
   - Brand Sprint: fill `brand.yaml`; wordmark into `clients/<slug>/assets/logo.svg` and `logo-mark.svg` (the sample client shows the shape); then
     `python3 tools/brand_guide.py --client <slug>` and `python3 tools/client_templates.py --client <slug> --render`.
     Two routes for the first look (email 3), one recommended and why.
   - Launch Kit: Brand Sprint plus `store-setup.md`; products as drafts through `/sync-store` on the client's
     own account; twelve posts with `/post` into the client's queue folder; the launch email from
     `python3 tools/client_email.py --client <slug> --render` (brackets filled, copy as `.md` beside it).
   - Studio Monthly: `monthly.md` each month; `/post` for the twelve; four reel covers and four store graphics; the
     monthly review note.
   - Deck: `/deck`.
   - Tooling: scoped in writing first; the Gap Tool is the reference.
7. **Handoff.** Tick `handoff.md` line by line; email 4 with the files; the case-study permission recorded.
8. **A month on.** Email 5; `status.md` line; the lead row set to `won`; a case study with `/deck` if permitted.

## Rules
- Prices only from `CLAUDE.md`. Scope changes are a new quote, in writing, before the work.
- Credentials: the client's own account, the secure form, never chat; we hold nothing after handoff.
- Anything with another company's mark or a lyric is flagged and never shipped; the handoff rights line is ticked by a person.
- Every session ends with one line in `clients/<slug>/status.md`, then `python3 tools/status_report.py`.
- The sample job (`clients/_sample-marlow-bakes/`) shows a filled folder; it is fictional and never quoted as a case study.
