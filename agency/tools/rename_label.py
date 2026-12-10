#!/usr/bin/env python3
"""Rename the Freeport label everywhere it is a name, in one command.

    python3 tools/rename_label.py --to "Port of Entry"              # dry run: what would change
    python3 tools/rename_label.py --to "Port of Entry" --apply      # do it
    python3 tools/rename_label.py --to "Port of Entry" --apply --regenerate   # and rebuild artwork, posts, kit, deck

What changes
  - the label name in every file under agency/ (FREEPORT, Freeport, freeport), including the one string
    the generators read (tools/freeport_artwork.py NAME / Name)
  - the folder brands/freeport/ and every path that points into it
  - Instagram queue file names (*-freeport-*), the account value, the #freeport hashtag
  - store/catalog.yaml product names and tags
What stays
  - research/, goals/weekly/, goals/decisions.md: history, written when the label was Freeport
  - the script names tools/freeport_*.py and the deck theme called "freeport" (code identifiers)
  - STATUS.md and rendered assets: regenerated, not edited (use --regenerate)
Read afterwards by hand: CLAUDE.md (Known blockers), brands/<new>/open-items.md, brands/<new>/brief.md.
If the new name is "Port of Entry", Drop 001's subtitle is the same words: give the drop a new subtitle by hand
(drop-001.md, the deck and post generators, the campaign brief) or it reads "Port of Entry · Drop 001 · Port of Entry".
"""
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import freeport_artwork as fa  # noqa: E402  (the current name lives there)
SKIP_DIRS = {"research", os.path.join("goals", "weekly"), "__pycache__", "node_modules", ".git"}
SKIP_FILES = {os.path.join("goals", "decisions.md"), "STATUS.md", os.path.join("tools", "rename_label.py")}
TEXT_EXT = {".md", ".yaml", ".yml", ".py", ".html", ".css", ".js", ".txt", ".svg"}
# code identifiers that keep the old word
PROTECT = ["freeport_artwork", "freeport_posts", "freeport_campaign", "freeport_deck", "freeport_popup", "freeport_packaging", "freeport_margin", "freeport_calendar", "freeport_presskit", "freeport_linesheet", "freeport_lookbook", "freeport_drop002", "freeport_stories",
           'theme: freeport', '"theme": "freeport"', '"freeport": dict', '`freeport`', 'editorial or freeport']


def forms(new):
    slug = re.sub(r"[^a-z0-9]+", "-", new.lower()).strip("-")
    return dict(name=new, upper=new.upper(), slug=slug, tag=slug.replace("-", ""))


OLD = forms(fa.Name)
OLD["upper"] = fa.NAME


def is_asset_dir(rel):
    parts = rel.split(os.sep)
    return "assets" in parts or "print" in parts


def convert(text, new):
    sentinels = {}
    for i, tok in enumerate(PROTECT):
        s = f"\x00P{i}\x00"
        sentinels[s] = tok
        text = text.replace(tok, s)
    text = text.replace("#" + OLD["tag"], "#" + new["tag"])
    text = text.replace(OLD["upper"], new["upper"])
    text = text.replace(OLD["name"], new["name"])
    text = text.replace(OLD["slug"], new["slug"])
    for s, tok in sentinels.items():
        text = text.replace(s, tok)
    # a hashtag line may now carry the new tag twice
    def dedupe(m):
        seen, out = set(), []
        for t in m.group(2).split():
            if t not in seen:
                seen.add(t); out.append(t)
        return m.group(1) + " ".join(out)
    text = re.sub(r"^(hashtags:\s*)(.*)$", dedupe, text, flags=re.M)
    text = re.sub(r'^(HASHTAGS = ")(.*)(")$', lambda m: m.group(1) + dedupe(re.match(r"()(.*)", m.group(2))) + m.group(3), text, flags=re.M)
    return text


def walk():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        rel = os.path.relpath(dirpath, ROOT)
        rel = "" if rel == "." else rel
        dirnames[:] = [d for d in dirnames if (os.path.join(rel, d) if rel else d) not in SKIP_DIRS]
        if is_asset_dir(rel):
            continue
        for fn in filenames:
            frel = os.path.join(rel, fn) if rel else fn
            if frel in SKIP_FILES or os.path.splitext(fn)[1] not in TEXT_EXT:
                continue
            yield frel


def main():
    args = sys.argv[1:]
    if "--to" not in args:
        sys.exit(__doc__)
    new = forms(args[args.index("--to") + 1])
    apply = "--apply" in args
    if new["slug"] == OLD["slug"]:
        sys.exit("that is the current name")

    changed = []
    for frel in walk():
        path = os.path.join(ROOT, frel)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        out = convert(text, new)
        if out != text:
            n = sum(text.count(OLD[k]) for k in ("upper", "name", "slug"))
            changed.append((frel, n))
            if apply:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(out)

    # file and folder renames
    renames = []
    queue = os.path.join(ROOT, "marketing", "instagram", "queue")
    for fn in sorted(os.listdir(queue)):
        if f"-{OLD['slug']}-" in fn:
            renames.append((os.path.join("marketing", "instagram", "queue", fn),
                            os.path.join("marketing", "instagram", "queue", fn.replace(f"-{OLD['slug']}-", f"-{new['slug']}-"))))
    old_dir = os.path.join("brands", OLD["slug"])
    if os.path.isdir(os.path.join(ROOT, old_dir)):
        renames.append((old_dir, os.path.join("brands", new["slug"])))
    if apply:
        for a, b in renames:
            shutil.move(os.path.join(ROOT, a), os.path.join(ROOT, b))

    verb = "changed" if apply else "would change"
    for frel, n in changed:
        print(f"{verb} {frel} ({n})")
    for a, b in renames:
        print(f"{'renamed' if apply else 'would rename'} {a} -> {b}")
    print(f"{len(changed)} files, {len(renames)} renames; name {new['name']!r}, slug {new['slug']!r}, hashtag #{new['tag']}")
    if not apply:
        print("dry run; add --apply")
        return
    print("read by hand: CLAUDE.md (Known blockers), brands/%s/open-items.md and brief.md" % new["slug"])
    if "--regenerate" in args:
        py = sys.executable
        for cmd in (["freeport_artwork.py", "--render"], ["freeport_popup.py", "--render"], ["freeport_packaging.py", "--render"], ["freeport_posts.py", "--render"], ["freeport_campaign.py"],
                    ["freeport_deck.py", "--pdf"], ["freeport_presskit.py"], ["freeport_linesheet.py"], ["freeport_lookbook.py"], ["freeport_calendar.py"], ["freeport_drop002.py", "--render"], ["freeport_stories.py", "--render"], ["reels.py", "--render"], ["studio_posts.py", "--render"], ["queue_check.py"], ["grid_preview.py"], ["calendar_preview.py"], ["status_report.py"]):
            print("run", " ".join(cmd))
            subprocess.run([py, os.path.join(HERE, cmd[0])] + cmd[1:], check=True, cwd=ROOT)


if __name__ == "__main__":
    main()
