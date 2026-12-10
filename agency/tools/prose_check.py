#!/usr/bin/env python3
"""Prose check for everything a client or the public might read.

    python3 tools/prose_check.py            # exit 1 on errors
    python3 tools/prose_check.py --all      # also warn on internal files

Reads the Markdown under marketing/site, brands/*/copy, brands/*/press, brands/*/stockists.md,
store/policies.md, clients/*/emails.md and clients/*/emails-sent.md (the outward set; --all adds the
rest of the agency Markdown as warnings only) and flags, per the voice rules in CLAUDE.md and brand/brand.md:

  errors (outward set): hype words from queue_check.HYPE; an exclamation mark outside a quote or code;
         a doubled word ("the the"); a leftover scaffold placeholder _(client)_ outside clients/_template;
         "TODO" or "TBD" in copy
  warnings: a double space; a sentence over 45 words; trailing whitespace

No external dependency. A spelling pass (pyspellchecker) is run by hand when available; this is the
cheap gate that runs in check.sh.
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import queue_check  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUTWARD = ["marketing/site/*.md", "brands/*/copy/*.md", "brands/*/press/*.md", "brands/*/stockists.md",
           "store/policies.md", "clients/*/emails.md", "clients/*/emails-sent.md",
           "marketing/campaigns/*/drop-list.md"]
SKIP_DIRS = ("node_modules", ".git", "goals/packets")
WORD_RE = re.compile(r"\b([a-z]{2,})\s+\1\b", re.I)
PLACEHOLDER_RE = re.compile(r"_\((client|name|date|month)\)_")


def strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    text = re.sub(r"https?://\S+", "", text)
    return text


def check(path, outward):
    rel = os.path.relpath(path, ROOT)
    raw = open(path, encoding="utf-8").read()
    text = strip_code(raw)
    errors, warnings = [], []
    low = text.lower()
    for h in queue_check.HYPE:
        if re.search(r"\b" + re.escape(h) + r"\b", low):
            errors.append(f"hype word: {h}")
    in_code = False
    prose = []
    for n, ln in enumerate(raw.splitlines(), 1):
        s = ln.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or s.startswith(">") or s.startswith("<!--"):
            continue
        plain = strip_code(s)
        if "!" in plain and not re.search(r"\[!\[|!\[", plain) and "exclamation" not in plain.lower():
            errors.append(f"line {n}: exclamation mark")
        m = WORD_RE.search(plain)
        if m and m.group(1).lower() not in {"that", "had", "very"}:
            errors.append(f"line {n}: doubled word \"{m.group(1)}\"")
        if "  " in s and not s.startswith("|"):
            warnings.append(f"line {n}: double space")
        if re.search(r"\b(TODO|TBD)\b", plain):
            errors.append(f"line {n}: {re.search(r'TODO|TBD', plain).group(0)} in copy")
        if s and not re.match(r"[|#*\-\d>]", s):
            prose.append(plain)
    if PLACEHOLDER_RE.search(text) and "clients/_template" not in rel:
        errors.append("scaffold placeholder left in")
    for sent in re.split(r"(?<=[.?!])\s+", " ".join(prose)):
        if len(sent.split()) > 45:
            warnings.append(f"sentence of {len(sent.split())} words: \"{sent[:50]}…\"")
            break
    if raw != raw.rstrip() + "\n" and raw.endswith(" \n"):
        warnings.append("trailing whitespace")
    if not outward:
        warnings, errors = warnings + errors, []
    return rel, errors, warnings


def main():
    files = []
    for pat in OUTWARD:
        files += [(f, True) for f in sorted(glob.glob(os.path.join(ROOT, pat)))]
    if "--all" in sys.argv:
        outward = {f for f, _ in files}
        for f in sorted(glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)):
            if f not in outward and not any(d in f for d in SKIP_DIRS):
                files.append((f, False))
    n_err = 0
    for path, outward in files:
        rel, errors, warnings = check(path, outward)
        for e in errors:
            print(f"ERROR {rel}: {e}")
        for w in warnings:
            print(f"warn  {rel}: {w}")
        n_err += len(errors)
    print(f"{len(files)} files, {n_err} errors")
    sys.exit(1 if n_err else 0)


if __name__ == "__main__":
    main()
