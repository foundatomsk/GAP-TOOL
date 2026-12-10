# Handoff: _(client)_

Checked off before the final invoice. Everything in `deliverables/` with the source file next to each export.

- [ ] Wordmark: SVG, PNG on light and dark, one-colour version
- [ ] Palette and type: `guide.pdf` (one page) with hex values and font names and where to get them; built with `tools/brand_guide.py` from the client's facts
- [ ] Post templates: the three from `python3 tools/client_templates.py --client <slug> --render` (hook, photo, list; HTML sources plus one render each at 1080 x 1350), text replaced with the client's own
- [ ] Store: products pushed as drafts, image template, the client's own login on their own account (we hold no credentials after handoff)
- [ ] Copy: site copy as `.md`, final; the launch email from `python3 tools/client_email.py --client <slug> --render` with every bracket replaced, test sent to the client
- [ ] Rights: fonts licensed in the client's name; photos credited; nothing using another company's mark or a lyric
- [ ] A half-page "how to use this" note in plain words (`how-to-use.md`, filled for the client)
- [ ] Case-study permission asked (name, photos, numbers): yes / no / later, recorded in `status.md`
- [ ] Final status line and the row in `pipeline/leads.md` set to `won`
