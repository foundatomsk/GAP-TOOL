#!/usr/bin/env python3
"""Start a client folder from the template.

    python3 tools/new_client.py "Marlow Bakes"            # creates clients/marlow-bakes/ from clients/_template/
    python3 tools/new_client.py "Marlow Bakes" --lead     # also adds a `new` row to pipeline/leads.md

Copies every template file, fills the _(client)_ and _(name)_ placeholders
with the name, adds the empty assets/ and deliverables/ folders, writes the
first status line dated today, and prints what to do next. Refuses to
overwrite an existing folder.
"""
import os
import re
import shutil
import sys
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
TEMPLATE = os.path.join(ROOT, "clients", "_template")


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if not args:
        sys.exit(__doc__)
    name = args[0]
    dest = os.path.join(ROOT, "clients", slug(name))
    if os.path.exists(dest):
        sys.exit(f"{os.path.relpath(dest, ROOT)} exists; nothing written")
    os.makedirs(dest)
    for f in sorted(os.listdir(TEMPLATE)):
        src = os.path.join(TEMPLATE, f)
        if not os.path.isfile(src):
            continue
        text = open(src, encoding="utf-8").read().replace("_(client)_", name).replace("_(name)_", name).replace("_(date)_", date.today().strftime("%-d %B %Y")).replace("_(month)_", date.today().strftime("%B %Y"))
        if f == "status.md":
            text = re.sub(r"- YYYY-MM-DD: .*", f"- {date.today().isoformat()}: Folder opened. Next: intake call, then brief.md and the quote. Ball: agency.", text)
        with open(os.path.join(dest, f), "w", encoding="utf-8") as fh:
            fh.write(text)
    for d in ("assets", "deliverables"):
        os.makedirs(os.path.join(dest, d))
        with open(os.path.join(dest, d, ".gitkeep"), "w") as fh:
            fh.write("")
    print(f"wrote clients/{slug(name)}/ ({', '.join(sorted(f for f in os.listdir(dest)))})")
    if "--lead" in sys.argv:
        leads = os.path.join(ROOT, "pipeline", "leads.md")
        text = open(leads, encoding="utf-8").read()
        row = f"| {name} | | client folder | new | | {date.today().isoformat()} | Folder opened with tools/new_client.py; fill the business and source. |\n"
        lines = text.split("\n")
        last = max(i for i, l in enumerate(lines) if l.startswith("| "))
        lines.insert(last + 1, row.rstrip("\n"))
        with open(leads, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
        print("added a row to pipeline/leads.md")
    print("next: ask the ten questions in intake.md, write brief.md, quote from CLAUDE.md, draft email 1 from emails.md.")


if __name__ == "__main__":
    shutil  # noqa: B018  (kept for a future --copy-assets option)
    main()
