"""Build the two raw captures of the ESTV circulars from the pdftotext -layout output.

Usage: python3 -I estv_build.py <dir with ks36.txt, ks12.txt, ks12-schema-raw.txt> <out dir>
"""
import re
import sys
from pathlib import Path

src = Path(sys.argv[1])
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

ITEM = re.compile(r"^\s*(?:[-−]\s+|[a-z]\)\s+|\d\)\s+|\d\.\s+\S|Zu [a-c]\)\s+)")
NOJOIN = ("und ", "oder ", "bzw.", "resp.", "sowie ")
ENDS = tuple('.:;!?)»“"”')
HEAD12 = re.compile(r"^(\d{1,2}(?:\.\d{1,2}){0,2})\s+([A-ZÄÖÜ«].*)$")


def join(lines):
    text = ""
    for line in lines:
        line = re.sub(r"\s+", " ", line.strip())
        if not line:
            continue
        if not text:
            text = line
        elif text.endswith("-") and line[0].islower() and not line.startswith(NOJOIN):
            text = text[:-1] + line
        else:
            text = text + " " + line
    return text


def pages_to_lines(pages, pageno):
    """Drop page numbers, glue a paragraph that runs over a page break."""
    result = []
    for page in pages:
        lines = [l.rstrip() for l in page.split("\n") if not pageno.match(l)]
        while lines and not lines[0].strip():
            lines.pop(0)
        while lines and not lines[-1].strip():
            lines.pop()
        if not lines:
            continue
        if result:
            prev = result[-1].strip()
            first = lines[0].strip()
            runs_on = not prev.endswith(ENDS) or prev.endswith("-")
            if not runs_on:
                result.append("")
        result.extend(lines)
    return result


def blocks_of(lines):
    blocks, cur = [], []
    for line in lines:
        if not line.strip():
            if cur:
                blocks.append(cur)
                cur = []
            continue
        if cur and ITEM.match(line):
            blocks.append(cur)
            cur = []
        cur.append(line)
    if cur:
        blocks.append(cur)
    return blocks


# ---------------------------------------------------------------- circular 36
def build36():
    raw = (src / "ks36.txt").read_text(encoding="utf-8")
    pages = raw.split("\f")[1:]  # page 1 is the cover and the table of contents
    pageno = re.compile(r"^\s*\d/8\s*$")
    bodies, notes = [], {}
    for page in pages:
        lines = page.split("\n")
        start = next((i for i, l in enumerate(lines) if re.fullmatch(r"\d", l.strip())), None)
        if start is not None:
            num = None
            for l in lines[start:]:
                if pageno.match(l):
                    continue
                if re.fullmatch(r"\d", l.strip()):
                    num = int(l.strip())
                    notes[num] = []
                elif l.strip():
                    notes[num].append(l)
            lines = lines[:start]
        bodies.append("\n".join(lines))
    lines = pages_to_lines(bodies, pageno)
    head = re.compile(r"^(\d\.\d(?:\.\d)?\s+|\d\.\s{4,})(\S.*)$")
    md, n = [], 0
    for block in blocks_of(lines):
        m = head.match(block[0])
        if m:
            num = m.group(1).strip()
            depth = num.rstrip(".").count(".")
            title = join([m.group(2)] + block[1:])
            md.append("#" * (2 + depth) + " " + num + " " + title)
        else:
            n += 1
            md.append(f"[{n}] " + join(block))
    md.append("## Fussnoten")
    md.append("[Capture note: the five footnotes stand at the foot of pages 2 and 3 in the original. "
              "They are collected here. The number after \"Fussnote\" is the footnote's own number.]")
    for num in sorted(notes):
        n += 1
        md.append(f"[{n}] Fussnote {num}: " + join(notes[num]))
    return md, n


# ---------------------------------------------------------------- circular 12
SINGLE = []
VERB = [  # (first line, last line) in ks12.txt, 1-based, kept with their layout
    (1081, 1105), (1115, 1199), (1211, 1228), (1232, 1235),
]


def build12():
    raw = (src / "ks12.txt").read_text(encoding="utf-8")
    all_lines = raw.replace("\f", "").split("\n")
    pageno = re.compile(r"^\s*-\s?\d+\s?-\s*$")
    start = next(i for i, l in enumerate(all_lines) if re.match(r"^1\s{2,}Einleitung\s*$", l))
    abbr_start = next(i for i, l in enumerate(all_lines) if l.strip() == "Abkürzungen")
    toc = set()
    for l in all_lines[:abbr_start]:
        m = re.match(r"^\s*(\d{1,2}(?:\.\d{1,2}){0,2})\s+(\S)", l)
        if m:
            toc.add((m.group(1), m.group(2).upper()))

    def is_head(line):
        m = HEAD12.match(line)
        return m if m and (m.group(1), m.group(2)[0].upper()) in toc else None
    abbr = [l.rstrip() for l in all_lines[abbr_start + 1:start] if l.strip() and not pageno.match(l)]

    # pass 1: marginal numbers, verbatim regions, page breaks
    expected = 1
    items = []  # ("line", text, marker) | ("verb", [lines]) | ("break",)
    verb = {a - 1: b - 1 for a, b in VERB}
    i = start
    raw_lines = raw.split("\n")
    assert len(raw_lines) == len(all_lines)
    while i < len(all_lines):
        if i in verb:
            keep = [l.rstrip() for l in all_lines[i:verb[i] + 1] if not pageno.match(l)]
            while keep and not keep[0].strip():
                keep.pop(0)
            while keep and not keep[-1].strip():
                keep.pop()
            # squeeze runs of blank lines to one
            sq = []
            for l in keep:
                if l.strip() or (sq and sq[-1].strip()):
                    sq.append(l)
            items.append(("verb", sq))
            i = verb[i] + 1
            continue
        line = all_lines[i].rstrip().replace("\uf0b7\uf020", "- ").replace("\uf0b7", "- ").replace("\uf020", " ")
        if "\f" in raw_lines[i] or pageno.match(line):
            if pageno.match(line):
                items.append(("break",))
                i += 1
                continue
        marker = None
        m = re.search(r"(?:^|\s+)(\d{1,3})$", line)
        if m and int(m.group(1)) == expected:
            if len(m.group(0)) - len(m.group(1)) < 2:
                SINGLE.append(line[-60:])
            marker = expected
            expected += 1
            line = line[:m.start()].rstrip()
        items.append(("line", line, marker))
        i += 1
    found = expected - 1

    # pass 2: glue paragraphs over page breaks, then blocks
    flat = []  # (text, marker) or ("", None) for blank, or ("\0verb", lines)
    k = 0
    while k < len(items):
        it = items[k]
        if it[0] == "verb":
            flat.append(("", None))
            flat.append(("\0verb", it[1]))
            flat.append(("", None))
        elif it[0] == "break":
            # drop blank lines on both sides, decide whether the paragraph runs on
            while flat and flat[-1][0] == "" :
                flat.pop()
            j = k + 1
            while j < len(items) and items[j][0] == "line" and not items[j][1].strip() and items[j][2] is None:
                j += 1
            prev = flat[-1][0].strip() if flat and flat[-1][0] != "\0verb" else ""
            nxt = items[j][1].strip() if j < len(items) and items[j][0] == "line" else ""
            runs_on = bool(prev) and (not prev.endswith(ENDS) or prev.endswith("-")) and not is_head(nxt) and not ITEM.match(nxt)
            if not runs_on:
                flat.append(("", None))
            k = j
            continue
        else:
            flat.append((it[1], it[2]))
        k += 1

    head = HEAD12
    md, pending, problems = [], [], []
    cur, cur_marks = [], []

    def flush():
        nonlocal cur, cur_marks, pending
        if not cur:
            return
        first = cur[0]
        m = is_head(first)
        if m:
            depth = m.group(1).count(".")
            title = join([m.group(2)] + cur[1:])
            md.append("#" * (2 + depth) + " " + m.group(1) + " " + title)
            if len(cur) > 2:
                problems.append("long heading: " + title[:80])
            pending.extend(cur_marks)
        else:
            marks = pending + cur_marks
            pending = []
            if len(marks) > 1:
                problems.append(f"two markers on one block: {marks}")
            text = join(cur)
            md.append((f"[{marks[0]}] " if marks else "") + text)
            for extra in marks[1:]:
                md.append(f"[{extra}] [Capture note: marginal number {extra} stands beside the paragraph above.]")
        cur, cur_marks = [], []

    for text, marker in flat:
        if text == "\0verb":
            flush()
            md.append("```text\n" + "\n".join(marker) + "\n```")
            continue
        if not text.strip():
            if marker is not None:
                cur_marks.append(marker) if cur else pending.append(marker)
            flush()
            continue
        if cur and (ITEM.match(text) or is_head(text)):
            flush()
        elif cur and not text.startswith(" ") and cur[-1].startswith(" ") and cur[-1].rstrip().endswith(ENDS):
            flush()
        cur.append(text)
        if marker is not None:
            cur_marks.append(marker)
    flush()
    if pending:
        problems.append(f"markers left over: {pending}")
    return md, abbr, found, problems


def build_schema():
    raw = (src / "ks12-schema-raw.txt").read_text(encoding="utf-8").replace("\f", "")
    lines = [re.sub(r"\s+", " ", l.strip()) for l in raw.split("\n")]
    # footnotes start at the line that begins "1 Mini-Futures" or is "1" followed by Mini-Futures
    idx = next(i for i, l in enumerate(lines) if "Mini-Futures auf Aktien" in l)
    if lines[idx - 1] == "1":
        idx -= 1
    labels = [l for l in lines[:idx] if l]
    foot = [l for l in lines[idx:] if l]
    return labels, foot


if __name__ == "__main__":
    md36, n36 = build36()
    (out / "ks36-body.md").write_text("\n\n".join(md36) + "\n", encoding="utf-8")
    md12, abbr, found, problems = build12()
    (out / "ks12-body.md").write_text("\n\n".join(md12) + "\n", encoding="utf-8")
    (out / "ks12-abbr.txt").write_text("\n".join(abbr) + "\n", encoding="utf-8")
    labels, foot = build_schema()
    (out / "ks12-schema-labels.txt").write_text("\n".join(labels) + "\n", encoding="utf-8")
    (out / "ks12-schema-foot.txt").write_text("\n".join(foot) + "\n", encoding="utf-8")
    print("circular 36:", n36, "numbered paragraphs")
    print("circular 12:", found, "marginal numbers found;", len(md12), "blocks")
    for p in problems:
        print("  LOOK:", p)
    print("marginal numbers after a single space:")
    for l in SINGLE:
        print("   …" + l)
