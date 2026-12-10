#!/usr/bin/env python3
"""Check that file paths named in the studio's Markdown resolve.

Scans every .md under agency/ for backticked paths (`tools/today.py`,
`brands/freeport/spec/packaging.md`) and Markdown links to local files.
A path counts if it contains a slash and no spaces; bare names such as
`status.md`, folder names such as `assets/` and extension-less pairs such as
`owner/repo` are skipped because the folder is usually named in prose.
Each is resolved against the repository root, the agency folder and the
file's own folder and each folder above it (a Freeport spec may say
`print/x.svg` meaning `brands/freeport/print/x.svg`); a path that resolves
nowhere is reported.

    python3 tools/path_check.py          # errors only, exit 1 if any
    python3 tools/path_check.py --list   # every path checked
"""
import re
import signal
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent          # agency/
ROOT = HERE.parent                                       # repository
TICK = re.compile(r"`([^`\s]+)`")
LINK = re.compile(r"\]\(([^)\s#]+)(?:#[^)]*)?\)")
EXT = re.compile(r"\.(md|py|js|sh|yaml|yml|json|svg|png|pdf|html|txt|r|rc|cpp|h|jsx|csv|mp4)$", re.I)
SKIP_PREFIX = ("http", "mailto:", "tel:", "/", "~", "<", "$", "-", "python3 ", "sh ", "node ")
# names that look like paths but are placeholders or patterns
IGNORE = re.compile(r"[<>*{}\[\]]|YYYY|-0N\b|-X\.|_template/\w+\.(md|yaml)$|_sample-")

def candidates(text):
    for m in TICK.finditer(text):
        tok = m.group(1).rstrip(",.;:")
        if tok.startswith(SKIP_PREFIX) or IGNORE.search(tok):
            continue
        if "/" not in tok or " " in tok or "=" in tok or "--" in tok or "(" in tok:
            continue
        parts = tok.rstrip("/").split("/")
        if len(parts) == 1 or (not tok.endswith("/") and not EXT.search(tok)):
            continue                     # `assets/` is a folder name; `owner/repo` is not a path
        if "|" in tok:                       # `file.html|pdf`
            head, alts = tok.rsplit("/", 1)
            for a in alts.split("|"):
                yield head + "/" + (a if "." in a else alts.split(".")[0] + "." + a)
            continue
        yield tok
    for m in LINK.finditer(text):
        tok = m.group(1)
        if tok.startswith(("http", "mailto:")) or IGNORE.search(tok):
            continue
        yield tok

def resolves(tok, src):
    tok = tok.rstrip("/")
    bases = [ROOT, HERE] + [p for p in src.parents if p == HERE or HERE in p.parents]
    return any((b / tok).exists() for b in bases)

def main(argv):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # `--list | head` ends quietly
    show = "--list" in argv
    bad, n = [], 0
    for md in sorted(HERE.rglob("*.md")):
        if "node_modules" in md.parts or md.name == "STATUS.md":
            continue
        text = md.read_text(encoding="utf-8")
        for tok in candidates(text):
            n += 1
            ok = resolves(tok, md)
            if show:
                print(("ok   " if ok else "MISS ") + f"{md.relative_to(HERE)}: {tok}")
            if not ok:
                bad.append((md.relative_to(HERE), tok))
    if bad and not show:
        for f, t in bad:
            print(f"{f}: `{t}` does not exist")
    print(f"path_check: {n} paths in Markdown, {len(bad)} missing")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
