#!/usr/bin/env python3
"""Check that locators cited beside a source link exist in that source's raw capture.

Usage: python3 tools/check_locators.py [--all] [--root PATH]

A citation looks like ([[source-slug|Short name]], 12:34) or, in a table,
[[source-slug\\|Short name]], 12:34. Each timestamp must be the start of a
caption block or of a chapter in raw/transcripts/<source-slug>-raw.md.
Source pages are skipped unless --all is given, because they cite their own
transcript without a link.

A citation of a captured article or filing looks like ([[source-slug|Short name]], para. 12),
also "paras. 3–5" or "paras. 3 and 7". Each number must be a numbered paragraph
in raw/articles/<source-slug>-raw.md or raw/filings/<source-slug>-raw.md.

Exit status is 1 if any locator is not found.
"""
import pathlib
import re
import sys

STAMP = r"\d{1,2}:\d{2}(?::\d{2})?"
CITE = re.compile(
    r"\[\[([a-z0-9-]+)(?:\\?\|[^\]]*)?\]\]\s*,\s*((?:" + STAMP + r"(?:\s*[–-]\s*|\s*,\s*|\s+and\s+)?)+)"
)
PARA = re.compile(
    r"\[\[([a-z0-9-]+)(?:\\?\|[^\]]*)?\]\]\s*,\s*paras?\.\s*((?:\d+(?:\s*[–-]\s*|\s*,\s*(?=\d)|\s+and\s+)?)+)"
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

    paragraphs: dict[str, set[int]] = {}
    for kind in ("articles", "filings"):
        for path in (root / "raw" / kind).glob("*-raw.md"):
            text = path.read_text(encoding="utf-8")
            paragraphs[path.stem[: -len("-raw")]] = {int(n) for n in re.findall(r"^\[(\d+)\] ", text, re.M)}

    total = bad = ptotal = pbad = 0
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
        for m in PARA.finditer(path.read_text(encoding="utf-8")):
            slug = m.group(1)
            if slug not in paragraphs:
                continue
            for number in re.findall(r"\d+", m.group(2)):
                ptotal += 1
                if int(number) not in paragraphs[slug]:
                    pbad += 1
                    print(f"PROBLEM: {path.relative_to(root)}: [[{slug}]] has no paragraph {number}")
    print(f"{total} cited timestamps checked, {bad} not found")
    print(f"{ptotal} cited paragraphs checked, {pbad} not found")
    return 1 if bad or pbad else 0


if __name__ == "__main__":
    sys.exit(main())
