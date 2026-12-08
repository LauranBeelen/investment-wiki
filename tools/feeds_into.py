"""Rebuild the "Feeds into" section of every ingested source page.

    python3 tools/feeds_into.py

The section lists the concept, entity, strategy, indicator and analysis pages
that actually link to the source, grouped by type. A hand-written line that
starts "- Not yet on any page:" is kept as it is.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
GROUPS = [
    ("concepts", "Concepts"),
    ("entities", "Entities"),
    ("strategies", "Strategies"),
    ("indicators", "Indicators"),
    ("analyses", "Analyses"),
]
KEEP = "- Not yet on any page:"


def main():
    pages = {}
    for folder, _ in GROUPS:
        for path in sorted((WIKI / folder).glob("*.md")):
            pages[path.stem] = (folder, path.read_text(encoding="utf-8"))
    overview = (WIKI / "overview.md").read_text(encoding="utf-8")

    changed = 0
    for src in sorted((WIKI / "sources").glob("*.md")):
        text = src.read_text(encoding="utf-8")
        if not re.search(r"^status: ingested", text, re.M):
            continue
        head = re.search(r"^## Feeds into\s*\n", text, re.M)
        if not head:
            print(f"{src.name}: no 'Feeds into' section")
            continue
        rest = text[head.end():]
        nxt = re.search(r"^## ", rest, re.M)
        section = rest[: nxt.start()] if nxt else rest
        tail = rest[nxt.start():] if nxt else ""

        link = re.compile(r"\[\[" + re.escape(src.stem) + r"(\\?\||#|\]\])")
        lines = []
        for folder, label in GROUPS:
            hits = sorted(name for name, (f, body) in pages.items() if f == folder and link.search(body))
            if hits:
                lines.append(f"- {label}: " + ", ".join(f"[[{h}]]" for h in hits))
        if link.search(overview):
            lines.append("- [[overview]]")
        lines += [l for l in section.splitlines() if l.startswith(KEEP)]
        if not lines:
            lines = ["- Nothing yet."]

        new = text[: head.start()] + "## Feeds into\n\n" + "\n".join(lines) + "\n" + (("\n" + tail) if tail else "")
        if new != text:
            src.write_text(new, encoding="utf-8")
            changed += 1
    print(f"{changed} source page(s) updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
