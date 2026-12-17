"""Build the body of the raw capture of ESTV circular no. 24.

Sections 1 to 3 come from `pdftotext -bbox-layout` (line positions give the paragraph breaks);
tables, charts and the annexes come from `pdftotext -layout` and are kept as blocks.

Usage: python3 -I ks24_build.py <ks24_bbox.html> <ks24.txt> <out body.md>
"""
import html
import re
import sys
from collections import Counter
from pathlib import Path

bbox = Path(sys.argv[1]).read_text(encoding="utf-8")
lay = Path(sys.argv[2]).read_text(encoding="utf-8").replace("\f", "").split("\n")
BUL = chr(0xF0B7)
DROP = re.compile(r"^\s*(\d{1,2}/43|1-024-VS-2017-d|1-024-VS-2017-d\s+43/43)\s*$")
NOJOIN = ("und ", "oder ", "bzw.", "resp.", "sowie ")
ENDS = tuple('.:;!?)»“"”')
NUM = re.compile(r"^\d(?:\.\d{1,2}){0,4}$")
HEAD1 = re.compile(r"^(\d(?:\.\d{1,2}){2,4}) ([A-ZÄÖÜ].*)$")          # "2.1.1.1 Basisdokumente" in one piece
ITEM = re.compile(r"^(?:- |[a-z]\) |[a-z]\. |\d\. |\d\) )")

# ---------------------------------------------------------------- rows of the body pages
pages = re.findall(r"<page [^>]*>(.*?)</page>", bbox, re.S)
LINE = re.compile(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>', re.S)


def rows_of(pn):
    rows = {}
    for m in LINE.finditer(pages[pn - 1]):
        x0, y0 = float(m.group(1)), float(m.group(2))
        words = " ".join(html.unescape(w) for w in re.findall(r"<word[^>]*>(.*?)</word>", m.group(5), re.S))
        key = next((k for k in rows if abs(k - y0) < 3), y0)
        rows.setdefault(key, []).append((x0, words))
    out = []
    for y in sorted(rows):
        segs = sorted(rows[y])
        out.append((y, segs))
    return out


def join(parts):
    text = ""
    for line in parts:
        line = re.sub(r"\s+", " ", line.strip())
        if not line:
            continue
        if not text:
            text = line
        elif text.endswith("-") and not text.endswith(" -") and not line.startswith(NOJOIN) and (
                line[0].islower() or re.search(r"(?:^|[\s(])[A-Z]{2,}-$", text) and line[0].isupper()):
            text = text[:-1] + line
        else:
            text = text + " " + line
    return text


md, n = [], 0
used_layout = []          # layout line ranges that went into blocks (for the check)


def P(text):
    global n
    n += 1
    md.append(f"[{n}] {text}")


def H(num, text):
    md.append("#" * min(2 + num.count("."), 6) + f" {num} {text}")


def lfind(pattern, start=1):
    rx = re.compile(pattern)
    return next(i for i in range(start, len(lay) + 1) if rx.search(lay[i - 1]))


def verb(a, b, note):
    lines = [l.rstrip() for l in lay[a - 1:b] if not DROP.match(l)]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    lines = [l for i, l in enumerate(lines) if l.strip() or (i and lines[i - 1].strip())]
    P(f"[Capture note: {note}]")
    md.append("```text\n" + "\n".join(lines) + "\n```")
    used_layout.append((a, b))


# ---------------------------------------------------------------- sections 1 to 3
cur = None                # dict(kind, parts, x)
body_text = []            # every body row as it went in, for the check


def flush():
    global cur
    if cur:
        if cur["kind"] == "head":
            H(cur["num"], join(cur["parts"]))
        else:
            P(join(cur["parts"]))
    cur = None


t21 = lfind(r"^\s*Einzelquote in % GFV", 1000)
t21_end = lfind(r"renz hinzugerechnet werden", t21)
c33 = lfind(r"^\s*Ist die ausländische kollektive\s+Publikation", 1700)
c33_end = lfind(r"^\s*genügt\s*$", c33)

for pn in range(5, 35):
    prev_y = None
    first = True
    for y, segs in rows_of(pn):
        text = " ".join(s for _, s in segs)
        if DROP.match(text):
            continue
        if pn == 33:
            # the whole chart of page 33 is one block
            if first:
                flush()
                verb(c33, c33_end, "a flow chart on what a foreign collective investment scheme has to file, a graphic. "
                     "Its boxes are kept with the layout of the extracted text: questions on the left, outcomes on the right, "
                     "the words Ja and Nein between them. The arrows are graphics and are not in the text; see the PDF.")
                first = False
            continue
        if pn == 21 and any("Einzelquote in % GFV" in s for _, s in segs):
            flush()
            verb(t21, t21_end, "a table on the de minimis rule for target funds, kept with the layout of the extracted text. "
                 "Rows: the single holding as a share of total fund assets; columns: all such holdings together.")
            skip21 = y
            prev_y = None
            continue
        if pn == 21 and "skip21" in globals() and y > skip21:
            continue
        body_text.append(text)
        x0 = segs[0][0]
        gap = (y - prev_y) if prev_y is not None else None
        newpage = prev_y is None
        prev_y = y
        # headings
        if len(segs) >= 2 and NUM.match(segs[0][1]):
            flush()
            cur = {"kind": "head", "num": segs[0][1], "parts": [" ".join(s for _, s in segs[1:])], "x": segs[1][0]}
            continue
        m = HEAD1.match(text)
        if m and x0 < 90 and (newpage or gap is None or gap > 16):
            flush()
            cur = {"kind": "head", "num": m.group(1), "parts": [m.group(2)], "x": x0}
            continue
        if cur and cur["kind"] == "head":
            if gap is not None and gap < 16 and (abs(x0 - cur["x"]) < 4 or 120 < x0 < 135):
                cur["parts"].append(text)
                continue
            flush()
        # bullets and items
        if segs[0][1] == BUL or text.startswith(BUL + " "):
            flush()
            rest = " ".join(s for _, s in segs[1:]) if segs[0][1] == BUL else text[2:]
            tx = segs[1][0] if len(segs) > 1 else x0 + 20
            cur = {"kind": "item", "parts": ["- " + rest], "x": tx}
            continue
        if ITEM.match(text):
            flush()
            cur = {"kind": "item", "parts": [text], "x": x0 + 15}
            continue
        if cur is None:
            cur = {"kind": "para", "parts": [text], "x": x0}
            continue
        if newpage:
            last = cur["parts"][-1].strip()
            if last.endswith(ENDS) and not last.endswith("-"):
                flush()
                cur = {"kind": "para", "parts": [text], "x": x0}
            else:
                cur["parts"].append(text)
            continue
        if gap > 16 or (cur["kind"] == "item" and x0 < cur["x"] - 10):
            flush()
            cur = {"kind": "para", "parts": [text], "x": x0}
        else:
            cur["parts"].append(text)
flush()

# ---------------------------------------------------------------- annexes
ANX = [("Anhang IA", r"^Anhang IA\s*$"), ("Anhang IB", r"^Anhang IB\s*$"), ("Anhang II", r"^Anhang II\s*$"),
       ("Anhang III", r"^Anhang III\s*$"), ("Anhang IV", r"^Anhang IV\s*$"), ("Anhang V", r"^Anhang V\s*$"),
       ("Anhang VI", r"^Anhang VI\s*$"), ("Anhang VII", r"^Anhang VII\s*$"), ("Anhang VIII", r"^Anhang VIII\s*$"),
       ("Anhang", r"^Anhang\s*$")]
NOTE = {
    "Anhang IA": "a form for the Swiss custodian, kept with the layout of the extracted text.",
    "Anhang IB": "a form for the foreign custodian, kept with the layout of the extracted text.",
    "Anhang II": "a form for the collective investment scheme, kept with the layout of the extracted text.",
    "Anhang III": "a table of treaty states for relief by refund, as at 1 January 2017, two pages wide, kept with the column layout "
                  "of the extracted text. Columns: treaty state, kind of income, tax at source in percent, relief in percent, "
                  "claim forms, entitled forms of scheme, time limit. Small raised numbers are footnote marks; the footnotes follow each page.",
    "Anhang IV": "a table of treaty states for relief at source, as at 1 January 2017, kept with the column layout of the extracted text. "
                 "Columns: treaty state, kind of income, tax at source in percent, relief in percent, declaration form, "
                 "entitled forms of scheme, time limit.",
    "Anhang V": "the list of countries, set in four columns that each run from top to bottom, kept with the layout of the extracted text.",
    "Anhang VI": "a decision tree, a graphic, with its legend. The boxes are kept with the layout of the extracted text. "
                 "The arrows are graphics and are not in the text, so the tree's logic cannot be read from this block; see the PDF.",
    "Anhang VII": "names and addresses of two spreadsheet templates, kept line by line.",
    "Anhang VIII": "names and addresses of two spreadsheet templates, kept line by line.",
    "Anhang": "name and address of one spreadsheet template, kept line by line.",
}
starts, pos = [], 1880
for name, rx in ANX:
    pos = lfind(rx, pos)
    starts.append((name, pos))
    pos += 1
md.append("## Anhänge")
for k, (name, a) in enumerate(starts):
    b = (starts[k + 1][1] - 1) if k + 1 < len(starts) else len(lay)
    md.append("### " + name)
    used_layout.append((a, a))
    if name in ("Anhang III", "Anhang IV", "Anhang V", "Anhang VI"):
        # title lines up to the first blank line are a paragraph
        e = a + 1
        while lay[e - 1].strip():
            e += 1
        P(join(lay[a:e - 1]))
        used_layout.append((a + 1, e - 1))
        verb(e, b, NOTE[name])
    else:
        verb(a + 1, b, NOTE[name])

abk = lfind(r"^Abkürzungen\s*$", 150)
abk_end = max(i for i in range(abk, lfind(r"^1\s{3,}Einleitung / Geltungsbereich\s*$", 200)) if lay[i - 1].strip() and not DROP.match(lay[i - 1]))
md.append("## Abkürzungen")
used_layout.append((abk, abk))
verb(abk + 1, abk_end, "the list of abbreviations, kept with the layout of the extracted text. In the original it stands on pages 3 and 4, "
     "before section 1; it is placed at the end here so that the paragraph numbers of the text start at section 1.")

out = "\n\n".join(md) + "\n"
Path(sys.argv[3]).write_text(out, encoding="utf-8")

# ---------------------------------------------------------------- check: same letters and digits
def alnum(s):
    return Counter(c for c in s if c.isalnum())

src = "\n".join(body_text)
for a, b in used_layout:
    src += "\n" + "\n".join(l for l in lay[a - 1:b] if not DROP.match(l))
mine = re.sub(r"\[Capture note:[^\]]*\]", "", out)
mine = re.sub(r"(?m)^\[\d+\] ", "", mine)
mine = re.sub(r"(?m)^## Anhänge$", "", mine)
mine = re.sub(r"(?m)^## Abkürzungen$", "Abkürzungen", mine)
mine = re.sub(r"(?m)^#+ ", "", mine).replace("```text", "")
a, b = alnum(src), alnum(mine)
print("paragraphs", n, "| letters+digits source", sum(a.values()), "capture", sum(b.values()), "| equal:", a == b)
if a != b:
    print("  only in source:", dict((a - b).most_common(12)))
    print("  only in capture:", dict((b - a).most_common(12)))
# second check: the body rows against the layout text of the same pages
body_start = lfind(r"^1\s{3,}Einleitung / Geltungsbereich\s*$", 200)
anx_start = starts[0][1]
laysrc = "\n".join(l for i, l in enumerate(lay, 1) if body_start <= i < anx_start and not DROP.match(l)
                   and not (t21 <= i <= t21_end) and not (c33 <= i <= c33_end))
c, d = alnum(laysrc), alnum("\n".join(body_text))
print("body rows against layout text: layout", sum(c.values()), "rows", sum(d.values()), "| equal:", c == d)
if c != d:
    print("  only in layout:", dict((c - d).most_common(12)))
    print("  only in rows:", dict((d - c).most_common(12)))
