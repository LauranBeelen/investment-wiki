#!/usr/bin/env python3
"""Check that quotations cited to a page or a numbered paragraph of a capture stand there.

Usage: python3 tools/check_quotes.py [--paras] [--root PATH]

A quotation is text between straight double quotation marks, six characters or
longer. It is checked when a page or paragraph locator follows it on the same line:

    ... calls it "a negative-sum game" ([[source-slug|Short name]], p. 12)
    ... holds it "to be the cornerstone" ([[source-slug|Short name]], para. 85)
    | [[source-slug\\|Short name]], pp. 12–14 | ... |        (not checked: the locator comes first)

and, on the source page itself, when the page's own locator follows it:

    - The fee is "about 1% a year" (p. 12).

The words must be found in the cited pages of the capture, as marked [p. N] by
tools/pdf_capture.py, or in the cited paragraphs, as numbered [N] by
tools/article_capture.py. A range such as "pp. 12–14" is read as all pages from
12 to 14. Case, line breaks, hyphens at line ends, ligatures and the shape of
quotation marks and dashes are ignored. A quotation with an omission, written
... or […], is checked part by part.

Captures with page marks are always checked. Captures with one run of numbered
paragraphs are checked only with --paras: that check is new, and its first run
flagged older quotations that have not yet been gone through one by one (a
term of art in quotation marks, a figure label, a quotation inside a quotation
and a real misquotation all look the same to it). Transcripts, and captures
made of several numbered parts, are not checked by this tool.

Exit status is 1 if a quotation is not found.
"""
import pathlib
import re
import sys

NUMBERS = r"((?:\d+(?:\s*[–-]\s*|\s*,\s*(?=\d)|\s+and\s+)?)+)"
LINKED = re.compile(r"\[\[([a-z0-9-]+)(?:\\?\|[^\]]*)?\]\]\s*,\s*(pp?|paras?)\.\s*" + NUMBERS)
OWN = re.compile(r"(?<![\w\]])(pp?|paras?)\.\s*" + NUMBERS)
PARA_LINE = re.compile(r"(?m)^\[(\d+)\] ")
ANY_CITE = re.compile(r"\[\[[^\]]+\]\]\s*,[^)|]*")
QUOTE = re.compile(r'"([^"]*)"')
LINK = re.compile(r"\[([^\]\[]+)\]\((?:https?://|/|#)[^)\s]*\)")
TIMESTAMP = re.compile(r"\(\d{1,2}:\d{2}(?::\d{2})?[^)]*\)")


def norm(text: str, join_hyphens: bool) -> str:
    text = text.replace("\u00ad", "")
    for a, b in (("ﬁ", "fi"), ("ﬂ", "fl"), ("ﬀ", "ff"), ("ﬃ", "ffi"), ("ﬄ", "ffl"),
                 ("“", '"'), ("”", '"'), ("‘", "'"), ("’", "'"), ("–", "-"), ("—", "-"), ("−", "-")):
        text = text.replace(a, b)
    if join_hyphens:
        text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", text)
    else:
        text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1-\2", text)
    # A quotation inside a quotation is written with single marks on a wiki page and
    # may stand in double marks in the source. The two are compared as one.
    return re.sub(r"\s+", " ", text).strip().lower().replace('"', "'")


def load(root: pathlib.Path) -> tuple[dict[str, dict[int, str]], dict[str, dict[int, str]]]:
    """Captures by slug: those with page marks, and those with numbered paragraphs."""
    pages, paras = {}, {}
    for path in (root / "raw").glob("*/*-raw.md"):
        text = path.read_text(encoding="utf-8")
        slug = path.stem[: -len("-raw")]
        parts = re.split(r"(?m)^\[p\. (\d+)\]$", text)
        if len(parts) >= 3:
            pages[slug] = {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
            continue
        # A paragraph runs from its number to the next number: list items and table
        # rows that belong to it sit on the lines below.
        cut = PARA_LINE.split(text)
        numbers = [int(cut[i]) for i in range(1, len(cut) - 1, 2)]
        # A capture made of several parts numbers its paragraphs afresh in each part,
        # so a bare number does not say which paragraph is meant. Those are left out.
        if numbers and len(set(numbers)) == len(numbers):
            # A block quotation inside a paragraph is wrapped over several lines, each
            # starting with a quotation mark of its own. The marks are not part of the text.
            # A link is kept in the capture as [words](address). Only the words are text.
            paras[slug] = {int(cut[i]): LINK.sub(r"\1", re.sub(r"(?m)^>[ \t]?", "", cut[i + 1]))
                           for i in range(1, len(cut) - 1, 2)}
    return pages, paras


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
    pages, paras = load(root)
    if "--paras" not in args:
        paras = {}
    checked = bad = 0
    for path in sorted((root / "wiki").rglob("*.md")):
        own_slug = path.stem if path.parent.name == "sources" and (path.stem in pages or path.stem in paras) else None
        for number, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
            hits = [(m.start(), m.end(), m.group(1), m.group(2), m.group(3)) for m in LINKED.finditer(line)]
            if own_slug:
                for m in OWN.finditer(line):
                    if not any(a <= m.start() < b for a, b, _, _, _ in hits):
                        hits.append((m.start(), m.end(), own_slug, m.group(1), m.group(2)))
            hits.sort()
            # Where another source's citation ends, the text before it belongs to that source.
            # A bare timestamp in brackets is a citation of the page's own transcript:
            # the words before it belong to the transcript and not to the next source.
            stops = sorted([m.end() for m in ANY_CITE.finditer(line)] + [m.end() for m in TIMESTAMP.finditer(line)]
                           + [b for _, b, _, _, _ in hits])
            for start, end, slug, kind, locator in hits:
                captures = paras if kind.startswith("para") else pages
                if slug not in captures:
                    continue
                earlier = [s for s in stops if s <= start]
                segment = line[(earlier[-1] if earlier else 0):start]
                # Marks are paired in order first and short quotations dropped after, so that
                # a short one does not leave its closing mark to open the next.
                quotes = [found for found in QUOTE.findall(segment) if len(found) >= 6]
                if not quotes:
                    continue
                source = cited_text(captures[slug], locator)
                if source is None:
                    print(f"PROBLEM: {path.relative_to(root)}:{number}: [[{slug}]] has no {'paragraph' if kind.startswith('para') else 'page'} for {locator.strip()!r}")
                    bad += 1
                    continue
                variants = (norm(source, True), norm(source, False))
                for quote in quotes:
                    checked += 1
                    parts = [p for p in re.split(r"\s*(?:\[…\]|\[\.\.\.\]|…|\.\.\.)\s*", quote) if len(p.strip()) >= 3]
                    found = any(all(norm(p, j) in v for p in parts) for v in variants for j in (True, False))
                    if not found:
                        bad += 1
                        print(f"PROBLEM: {path.relative_to(root)}:{number}: not in {kind}. {locator.strip()} of [[{slug}]]: \"{quote}\"")
    print(f"{checked} quotations checked against cited {'pages and paragraphs' if paras else 'pages'}, {bad} not found")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
