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

A citation of a captured PDF looks like ([[source-slug|Short name]], p. 12), also
"pp. 12–14" or "pp. 3 and 7". Each number must be a page marked [p. N] in that
source's capture, wherever under raw/ it lies; tools/pdf_capture.py writes those
marks. A capture without page marks is not checked. With --all, the page
numbers a source page gives for its own capture, such as "(p. 12)", are
checked as well.

Exit status is 1 if any locator is not found.
"""
import pathlib
import re
import sys

STAMP = r"\d{1,2}:\d{2}(?::\d{2})?"
CITE = re.compile(
    r"\[\[([a-z0-9-]+)(?:\\?\|[^\]]*)?\]\]\s*,\s*((?:" + STAMP + r"(?:\s*[–-]\s*|\s*,\s*|\s+and\s+)?)+)"
)
NUMBERS = r"((?:\d+(?:\s*[–-]\s*|\s*,\s*(?=\d)|\s+and\s+)?)+)"
PAGE = re.compile(r"\[\[([a-z0-9-]+)(?:\\?\|[^\]]*)?\]\]\s*,\s*pp?\.\s*" + NUMBERS)
OWN_PAGE = re.compile(r"(?<![\w\]])pp?\.\s*" + NUMBERS)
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

    pages: dict[str, set[int]] = {}
    for path in (root / "raw").glob("*/*-raw.md"):
        marks = {int(n) for n in re.findall(r"^\[p\. (\d+)\]$", path.read_text(encoding="utf-8"), re.M)}
        if marks:
            pages[path.stem[: -len("-raw")]] = marks

    total = bad = ptotal = pbad = gtotal = gbad = 0
    for path in sorted((root / "wiki").rglob("*.md")):
        if path.parent.name == "sources" and not check_sources:
            continue
        text = path.read_text(encoding="utf-8")
        linked = []
        for m in PAGE.finditer(text):
            slug = m.group(1)
            linked.append(m.span())
            if slug not in pages:
                continue
            for number in re.findall(r"\d+", m.group(2)):
                gtotal += 1
                if int(number) not in pages[slug]:
                    gbad += 1
                    print(f"PROBLEM: {path.relative_to(root)}: [[{slug}]] has no page {number}")
        if path.parent.name == "sources" and path.stem in pages:
            for m in OWN_PAGE.finditer(text):
                if any(a <= m.start() < b for a, b in linked):
                    continue
                for number in re.findall(r"\d+", m.group(1)):
                    gtotal += 1
                    if int(number) not in pages[path.stem]:
                        gbad += 1
                        print(f"PROBLEM: {path.relative_to(root)}: its capture has no page {number}")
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
    print(f"{gtotal} cited pages checked, {gbad} not found")
    return 1 if bad or pbad or gbad else 0


if __name__ == "__main__":
    sys.exit(main())
