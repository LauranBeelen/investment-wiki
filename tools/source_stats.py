#!/usr/bin/env python3
"""Count the wiki's sources from the frontmatter of the source pages.

Usage:
    python3 tools/source_stats.py            # counts by status, tier and kind
    python3 tools/source_stats.py --list     # one line per source as well
    python3 tools/source_stats.py --tier 2   # list only the sources of one tier

The overview states how many sources the wiki rests on and how many there are
in each tier. Those figures are written by hand; this tool gives the numbers
to check them against. It reads only `wiki/sources/*.md` and changes nothing.

A source counts as ingested when its page has `status: ingested`. A page with
`status: queued` is captured and not yet read, and is counted apart.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "wiki" / "sources"
FIELD = re.compile(r"^([A-Za-z_]+):\s*(.*)$")


def frontmatter(path: Path) -> dict[str, str]:
    """Return the top-level frontmatter fields of a page as plain strings."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    fields: dict[str, str] = {}
    for line in text[4:end].split("\n"):
        m = FIELD.match(line)
        if m:
            fields[m.group(1)] = m.group(2).strip().strip('"')
    return fields


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true", help="also print one line per source")
    ap.add_argument("--tier", help="list only the ingested sources of this tier")
    args = ap.parse_args()

    pages = []
    for path in sorted(SOURCES.glob("*.md")):
        fm = frontmatter(path)
        if fm.get("type") != "source":
            print(f"note: {path.name} has no `type: source` and is not counted", file=sys.stderr)
            continue
        pages.append((path.stem, fm))

    ingested = [(s, fm) for s, fm in pages if fm.get("status") == "ingested"]
    queued = [(s, fm) for s, fm in pages if fm.get("status") == "queued"]
    other = [(s, fm) for s, fm in pages if fm.get("status") not in ("ingested", "queued")]

    if args.tier:
        for slug, fm in ingested:
            if fm.get("tier") == args.tier:
                print(f"{slug}\t{fm.get('kind', '?')}\t{fm.get('published', '')}")
        return 0

    print(f"{len(ingested)} ingested, {len(queued)} queued, {len(other)} with another status")
    by_tier = Counter(fm.get("tier") or "none" for _, fm in ingested)
    print("By tier:  " + ", ".join(f"tier {t}: {n}" for t, n in sorted(by_tier.items())))
    by_kind = Counter(fm.get("kind") or "none" for _, fm in ingested)
    print("By kind:  " + ", ".join(f"{k}: {n}" for k, n in sorted(by_kind.items(), key=lambda kv: (-kv[1], kv[0]))))
    no_drive = [s for s, fm in ingested if fm.get("raw", "").split("/")[1:2] in (["papers"], ["books"], ["reports"], ["letters"], ["filings"]) and not fm.get("drive_id")]
    if no_drive:
        print("PDF captures with no Drive id on the source page: " + ", ".join(no_drive))
    for slug, fm in other:
        print(f"note: {slug} has status {fm.get('status')!r}")

    if args.list:
        print()
        for slug, fm in sorted(ingested, key=lambda p: (p[1].get("tier", "9"), p[0])):
            print(f"tier {fm.get('tier', '?')}\t{fm.get('kind', '?')}\t{slug}")
        for slug, _ in queued:
            print(f"queued\t\t{slug}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
