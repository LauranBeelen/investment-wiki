# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml"]
# ///
"""Mechanical health check for the wiki. Run from the repo root:

    uv run tools/wiki_lint.py

Reports broken links, orphan pages, pages missing from the index, duplicate
file names and frontmatter problems. Exits 1 if it finds any.

Notes under docs/ are not wiki pages. Only their links are checked, and a wiki
page must not link to them.
"""

import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
DOCS = ROOT / "docs"
LINKABLE_DIRS = [WIKI, ROOT / "raw", DOCS]

REQUIRED = {
    "meta": [],
    "source": ["kind", "status"],
    "concept": [],
    "entity": ["entity_kind"],
    "strategy": ["status"],
    "indicator": ["category"],
    "analysis": ["question"],
}
REQUIRED_DIR = {
    "source": "sources",
    "concept": "concepts",
    "entity": "entities",
    "strategy": "strategies",
    "indicator": "indicators",
    "analysis": "analyses",
}
COMMON = ["title", "created", "updated"]
INGESTED_SOURCE = ["tier", "ingested"]

FENCE = re.compile(r"```.*?```", re.S)
INLINE_CODE = re.compile(r"`[^`\n]*`")
# Inside a table Obsidian needs the pipe escaped: [[page\|shown text]].
LINK = re.compile(r"\[\[([^\]\|#\\]+)(?:#[^\]\|\\]*)?(?:\\?\|[^\]]*)?\]\]")


def split_frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    return text[4:end], text[end + 4 :]


def link_targets(body):
    body = INLINE_CODE.sub("", FENCE.sub("", body))
    return {m.group(1).strip() for m in LINK.finditer(body)}


def main():
    problems = []
    notes = []

    # Everything a link may point at, keyed by file name.
    by_name = defaultdict(list)
    for base in LINKABLE_DIRS:
        if base.exists():
            for path in base.rglob("*"):
                if path.is_file() and not path.name.startswith("."):
                    by_name[path.name].append(path)
                    if path.suffix == ".md":
                        by_name[path.stem].append(path)

    pages = sorted(WIKI.rglob("*.md"))
    for name, paths in sorted(by_name.items()):
        if name.endswith(".md") and len(paths) > 1:
            where = ", ".join(str(p.relative_to(ROOT)) for p in paths)
            problems.append(f"duplicate file name {name}: {where}")

    inbound = defaultdict(set)
    index_links = set()
    queued = set()

    for page in pages:
        rel = page.relative_to(ROOT)
        raw_meta, body = split_frontmatter(page.read_text(encoding="utf-8"))
        if raw_meta is None:
            problems.append(f"{rel}: no frontmatter")
            meta = {}
        else:
            try:
                meta = yaml.safe_load(raw_meta) or {}
            except yaml.YAMLError as err:
                problems.append(f"{rel}: frontmatter does not parse ({err})")
                meta = {}

        kind = meta.get("type")
        if meta and kind not in REQUIRED:
            problems.append(f"{rel}: unknown or missing type {kind!r}")
        elif meta:
            needed = COMMON + REQUIRED[kind]
            if kind == "source" and meta.get("status") == "ingested":
                needed = needed + INGESTED_SOURCE
            for field in needed:
                if meta.get(field) in (None, "", []):
                    problems.append(f"{rel}: frontmatter field '{field}' is empty")
            if kind == "source" and meta.get("status") == "queued":
                queued.add(page)
            expected_dir = None if kind == "meta" else WIKI / REQUIRED_DIR[kind]
            if expected_dir and page.parent != expected_dir:
                problems.append(
                    f"{rel}: a {kind} page belongs in {expected_dir.relative_to(ROOT)}/"
                )

        for target in link_targets(body):
            name = target.split("/")[-1]
            hits = by_name.get(name) or by_name.get(name + ".md")
            if not hits:
                problems.append(f"{rel}: broken link [[{target}]]")
                continue
            # The log is a record of what happened, so its old entries may
            # name pages that have since moved out of the wiki.
            if page.name != "log.md" and any(DOCS in hit.parents for hit in hits):
                problems.append(f"{rel}: links to [[{target}]], which is a docs note, not a wiki page")
                continue
            for hit in hits:
                if page.name == "index.md":
                    index_links.add(hit)
                elif page.name != "log.md" and hit != page:
                    inbound[hit].add(page)

    for page in pages:
        if page.parent == WIKI:  # index, log, overview
            continue
        rel = page.relative_to(ROOT)
        if page not in index_links:
            problems.append(f"{rel}: not listed in wiki/index.md")
        # A queued source is only in the index until it is read.
        if not inbound[page] and page not in queued:
            problems.append(f"{rel}: orphan, no other page links to it")

    # Notes under docs/ only need links that resolve.
    doc_notes = sorted(DOCS.rglob("*.md")) if DOCS.exists() else []
    doc_notes = [p for p in doc_notes if not p.name.endswith("-raw.md")]
    for note_path in doc_notes:
        _, body = split_frontmatter(note_path.read_text(encoding="utf-8"))
        for target in link_targets(body):
            name = target.split("/")[-1]
            if not (by_name.get(name) or by_name.get(name + ".md")):
                problems.append(f"{note_path.relative_to(ROOT)}: broken link [[{target}]]")

    if queued:
        notes.append(f"{len(queued)} source(s) queued and not yet ingested")
    if doc_notes:
        notes.append(f"{len(doc_notes)} docs note(s) checked for broken links only")

    print(f"Checked {len(pages)} wiki page(s).")
    for note in notes:
        print(f"note: {note}")
    for problem in problems:
        print(f"PROBLEM: {problem}")
    if not problems:
        print("No problems found.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
