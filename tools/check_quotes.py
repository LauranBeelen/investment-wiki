#!/usr/bin/env python3
"""Check that quotations cited to a page of a captured PDF stand on that page.

Usage: python3 tools/check_quotes.py [--root PATH]

A quotation is text between straight double quotation marks, six characters or
longer. It is checked when a page locator follows it on the same line:

    ... calls it "a negative-sum game" ([[source-slug|Short name]], p. 12)
    | [[source-slug\\|Short name]], pp. 12–14 | ... |        (not checked: the locator comes first)

and, on the source page itself, when the page's own locator follows it:

    - The fee is "about 1% a year" (p. 12).

The words must be found in the cited pages of the capture, as marked [p. N] by
tools/pdf_capture.py. A range such as "pp. 12–14" is read as all pages from 12
to 14. Case, line breaks, hyphens at line ends, ligatures and the shape of
quotation marks and dashes are ignored. A quotation with an omission, written
... or […], is checked part by part.

Only captures with page marks are covered. Transcripts and numbered articles
are not yet checked by this tool.

Exit status is 1 if a quotation is not found.
"""
import pathlib
import re
import sys

NUMBERS = r"((?:\d+(?:\s*[–-]\s*|\s*,\s*(?=\d)|\s+and\s+)?)+)"
LINKED = re.compile(r"\[\[([a-z0-9-]+)(?:\\?\|[^\]]*)?\]\]\s*,\s*pp?\.\s*" + NUMBERS)
OWN = re.compile(r"(?<![\w\]])pp?\.\s*" + NUMBERS)
ANY_CITE = re.compile(r"\[\[[^\]]+\]\]\s*,[^)|]*")
QUOTE = re.compile(r'"([^"]{6,})"')


def norm(text: str, join_hyphens: bool) -> str:
    text = text.replace("\u00ad", "")
    for a, b in (("ﬁ", "fi"), ("ﬂ", "fl"), ("ﬀ", "ff"), ("ﬃ", "ffi"), ("ﬄ", "ffl"),
                 ("“", '"'), ("”", '"'), ("‘", "'"), ("’", "'"), ("–", "-"), ("—", "-"), ("−", "-")):
        text = text.replace(a, b)
    if join_hyphens:
        text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", text)
    else:
        text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1-\2", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def load(root: pathlib.Path) -> dict[str, dict[int, str]]:
    captures = {}
    for path in (root / "raw").glob("*/*-raw.md"):
        text = path.read_text(encoding="utf-8")
        parts = re.split(r"(?m)^\[p\. (\d+)\]$", text)
        if len(parts) < 3:
            continue
        captures[path.stem[: -len("-raw")]] = {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
    return captures


def cited_text(pages: dict[int, str], locator: str) -> str | None:
    wanted = []
    for piece in re.split(r"\s*,\s*|\s+and\s+", locator.strip()):
        ends = [int(n) for n in re.findall(r"\d+", piece)]
        if not ends:
            continue
        wanted += list(range(ends[0], ends[-1] + 1)) if len(ends) > 1 else ends
    if not wanted or any(n not in pages for n in wanted):
        return None
    return "\n".join(pages[n] for n in wanted)


def main() -> int:
    args = sys.argv[1:]
    root = pathlib.Path(__file__).resolve().parent.parent
    if "--root" in args:
        root = pathlib.Path(args[args.index("--root") + 1])
    captures = load(root)
    checked = bad = 0
    for path in sorted((root / "wiki").rglob("*.md")):
        own_slug = path.stem if path.parent.name == "sources" and path.stem in captures else None
        for number, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
            hits = [(m.start(), m.end(), m.group(1), m.group(2)) for m in LINKED.finditer(line)]
            if own_slug:
                for m in OWN.finditer(line):
                    if not any(a <= m.start() < b for a, b, _, _ in hits):
                        hits.append((m.start(), m.end(), own_slug, m.group(1)))
            hits.sort()
            # Where another source's citation ends, the text before it belongs to that source.
            stops = sorted([m.end() for m in ANY_CITE.finditer(line)] + [b for _, b, _, _ in hits])
            for start, end, slug, locator in hits:
                if slug not in captures:
                    continue
                earlier = [s for s in stops if s <= start]
                segment = line[(earlier[-1] if earlier else 0):start]
                quotes = QUOTE.findall(segment)
                if not quotes:
                    continue
                source = cited_text(captures[slug], locator)
                if source is None:
                    print(f"PROBLEM: {path.relative_to(root)}:{number}: [[{slug}]] has no page for {locator.strip()!r}")
                    bad += 1
                    continue
                variants = (norm(source, True), norm(source, False))
                for quote in quotes:
                    checked += 1
                    parts = [p for p in re.split(r"\s*(?:\[…\]|\[\.\.\.\]|…|\.\.\.)\s*", quote) if len(p.strip()) >= 3]
                    found = any(all(norm(p, j) in v for p in parts) for v in variants for j in (True, False))
                    if not found:
                        bad += 1
                        print(f"PROBLEM: {path.relative_to(root)}:{number}: not on {locator.strip()} of [[{slug}]]: \"{quote}\"")
    print(f"{checked} quotations checked against cited pages, {bad} not found")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
