#!/usr/bin/env python3
"""Check that timestamps cited beside a source link exist in that source's raw transcript.

Usage: python3 tools/check_locators.py [--all] [--root PATH]

A citation looks like ([[source-slug|Short name]], 12:34) or, in a table,
[[source-slug\\|Short name]], 12:34. Each timestamp must be the start of a
caption block or of a chapter in raw/transcripts/<source-slug>-raw.md.
Source pages are skipped unless --all is given, because they cite their own
transcript without a link. Exit status is 1 if any timestamp is not found.
"""
import pathlib
import re
import sys

STAMP = r"\d{1,2}:\d{2}(?::\d{2})?"
CITE = re.compile(
    r"\[\[([a-z0-9-]+)(?:\\?\|[^\]]*)?\]\]\s*,\s*((?:" + STAMP + r"(?:\s*[–-]\s*|\s*,\s*|\s+and\s+)?)+)"
)


def seconds(stamp: str) -> int:
    parts = [int(x) for x in stamp.split(":")]
    while len(parts) < 3:
        parts.insert(0, 0)
    return parts[0] * 3600 + parts[1] * 60 + parts[2]


def main() -> int:
    args = sys.argv[1:]
    root = pathlib.Path(__file__).resolve().parent.parent
    if "--root" in args:
        root = pathlib.Path(args[args.index("--root") + 1])
    check_sources = "--all" in args

    valid: dict[str, set[int]] = {}
    for path in (root / "raw" / "transcripts").glob("*-raw.md"):
        text = path.read_text(encoding="utf-8")
        stamps = {seconds(m.group(1)) for m in re.finditer(r"^\[(" + STAMP + r")\]", text, re.M)}
        stamps |= {seconds(m.group(1)) for m in re.finditer(r"^- (" + STAMP + r") ", text, re.M)}
        valid[path.stem[: -len("-raw")]] = stamps

    total = bad = 0
    for path in sorted((root / "wiki").rglob("*.md")):
        if path.parent.name == "sources" and not check_sources:
            continue
        for m in CITE.finditer(path.read_text(encoding="utf-8")):
            slug = m.group(1)
            if slug not in valid:
                continue
            for stamp in re.findall(STAMP, m.group(2)):
                total += 1
                if seconds(stamp) not in valid[slug]:
                    bad += 1
                    print(f"PROBLEM: {path.relative_to(root)}: [[{slug}]] has no block at {stamp}")
    print(f"{total} cited timestamps checked, {bad} not found")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
