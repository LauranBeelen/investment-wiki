"""Build the body of the raw capture of ESTV circular no. 25 from pdftotext -layout output.

Usage: python3 -I ks25_build.py <ks25.txt> <out body.md>
"""
import re
import sys
from collections import Counter
from pathlib import Path

raw = Path(sys.argv[1]).read_text(encoding="utf-8")
L = raw.split("\n")                      # L[i-1] is line i as grep -n counts it
PAGESTART = {i + 1 for i, l in enumerate(L) if l.startswith("\f")}
L = [l.replace("\f", "") for l in L]

DROP = re.compile(r"^\s*(\d{1,2}/19|1-025-D-2018-d)\s*$")
FOOT = re.compile(r"^(\d) (SR [\d.]+)$")
BULLET = re.compile(r"^(\s*)[" + "".join(chr(c) for c in (0xF0B7, 0x2022, 0xF0A8, 0xF02D)) + r"]\s+")
ITEM = re.compile(r"^\s*(?:-\s+|[a-z]\)\s+|[a-z]\.\s+|\d\.\s+\S)")
NOJOIN = ("und ", "oder ", "bzw.", "resp.", "sowie ")
ENDS = tuple('.:;!?)»“"”')
HEAD = re.compile(r"^(\d(?:\.\d){0,2})\s{3,}(\S.*)$")
LABEL = re.compile(r"^\s*(Gleichstellungsregeln|Erläuterungen zu den Gleichstellungsregeln|Beispiel|Steuerbare Einkünfte aus Anteilen an kollektiven Kapitalanlagen mit direktem Grundbesitz|Entspricht dem Anhang VI des KS Nr\. 24 vom 20\. November 2017):?\s*$")

foots = {}
for i, l in enumerate(L, 1):
    m = FOOT.match(l)
    if m and i < 600:
        foots[int(m.group(1))] = (i, m.group(2))
FOOTLINES = {i for i, _ in foots.values()}


def join(lines):
    text = ""
    for line in lines:
        line = re.sub(r"\s+", " ", line.strip())
        if not line:
            continue
        if not text:
            text = line
        elif text.endswith("-") and not line.startswith(NOJOIN) and (
                line[0].islower() or re.search(r"(?:^|[\s(])[A-Z]{2,}-$", text) and line[0].isupper()):
            text = text[:-1] + line
        else:
            text = text + " " + line
    return text


def kept(a, b):
    """Lines a..b (1-based, inclusive) without page furniture and footnotes; page breaks glued."""
    out, fresh = [], False
    for i in range(a, b + 1):
        l = L[i - 1].rstrip()
        if i in PAGESTART:
            fresh = True
        if DROP.match(l) or i in FOOTLINES:
            continue
        if fresh:
            if not l.strip():
                continue
            while out and not out[-1].strip():
                out.pop()
            if out and out[-1].strip().endswith(ENDS) and not out[-1].strip().endswith("-"):
                out.append("")
            fresh = False
        m = BULLET.match(l)
        if m:
            l = m.group(1) + "- " + l[m.end():]
        out.append(l)
    while out and not out[-1].strip():
        out.pop()
    while out and not out[0].strip():
        out.pop(0)
    return out


def blocks_of(lines):
    blocks, cur, item = [], [], False
    for line in lines:
        if not line.strip():
            if cur:
                blocks.append(cur)
                cur = []
            continue
        is_item = bool(ITEM.match(line))
        indent = len(line) - len(line.lstrip())
        if cur and (is_item or (item and indent == 0 and (len(cur[0]) - len(cur[0].lstrip())) > 0)):
            blocks.append(cur)
            cur = []
        if not cur:
            item = is_item
        cur.append(line)
    if cur:
        blocks.append(cur)
    return blocks


md, n = [], 0


def P(text):
    global n
    n += 1
    md.append(f"[{n}] {text}")


def H(level, text):
    md.append("#" * level + " " + re.sub(r"\s+", " ", text.strip()))


def auto(a, b, heads=False):
    lines = kept(a, b)
    if heads:
        spaced = []
        for l in lines:
            if HEAD.match(l):
                spaced += ["", l, ""]
            else:
                spaced.append(l)
        lines = spaced
    spaced = []
    for l in lines:
        if LABEL.match(l):
            spaced += ["", l, ""]
        else:
            spaced.append(l)
    for block in blocks_of(spaced):
        m = HEAD.match(block[0]) if heads else None
        if m:
            num = m.group(1)
            H(2 + num.count("."), num + " " + join([m.group(2)] + block[1:]))
        else:
            P(join(block))


def verb(a, b, note):
    lines = [l.rstrip() for l in L[a - 1:b] if not DROP.match(l)]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    lines = [l for i, l in enumerate(lines) if l.strip() or (i and lines[i - 1].strip())]
    P(f"[Capture note: {note}]")
    md.append("```text\n" + "\n".join(lines) + "\n```")


def find(pattern, start=1):
    rx = re.compile(pattern)
    return next(i for i in range(start, len(L) + 1) if rx.match(L[i - 1]))


body = find(r"^1\s{3,}Einleitung\s*$", 60)
anh = find(r"^7\s{3,}Anhänge\s*$", body)
ex = find(r"^Ertrag von beispielsweise CHF 100\s*$", body)

# ---- sections 1 to 6
auto(body, ex - 1, heads=True)
verb(ex, ex + 2, "a booking example, kept with the layout of the extracted text.")
auto(ex + 3, anh - 1, heads=True)

# ---- annexes
H(2, "7 Anhänge")
a1 = find(r"^Anhang I\s{3,}", anh)
H(3, L[a1 - 1])
defs = find(r"^Begriffsbestimmungen:\s*$", a1)
abk = find(r"^Abkürzungen:\s*$", defs)
P("Begriffsbestimmungen:")
DEF = re.compile(r"^(Anlagefonds|Anlegerinnen und Anleger|Anteile|Ausschüttungsfonds|Kollektive Kapitalanlage|"
                 r"Offene kollektive Kapitalanlagen|Geschlossene kollektive Kapitalanlagen|Effektenfonds|"
                 r"Gemischte kollektive Kapitalanlagen|Immobilienfonds|"
                 r"Übrige Fonds für traditionelle und für alternative Anlagen|"
                 r"Thesaurierungs- oder Wertzuwachsfonds|Transparenzprinzip|Treuhandlösung):")
cur = []
for l in kept(defs + 1, abk - 1):
    if DEF.match(l) and cur:
        P(join(cur))
        cur = []
    if l.strip():
        cur.append(l)
if cur:
    P(join(cur))
a2 = find(r"^Anhang II\s{3,}", abk)
P("Abkürzungen:")
verb(abk + 1, a2 - 1, "the list of abbreviations, kept with the layout of the extracted text.")

H(3, L[a2 - 1])
star = find(r"^\*\)\s", a2)
tab_end = max(i for i in range(a2, star) if L[i - 1].strip())
tab_start = find(r"^\s*Erfolg\s{3,}Berechnung", a2)
auto(a2 + 1, tab_start - 1)
verb(tab_start, tab_end, "the example of a segment account, a table, kept with the column layout of the extracted text. "
     "The columns are: item, how it is computed, amount for real estate owned directly, amount for the rest, total; amounts in thousands.")
a3 = find(r"^Anhang III\s{3,}", star)
auto(star, a3 - 1)

H(3, L[a3 - 1])
a4 = find(r"^Anhang IV\s{3,}", a3)
verb(a3 + 1, a4 - 1, "a chart of the forms of collective investment schemes and how each is taxed, four columns side by side, "
     "kept with the layout of the extracted text. Lines of neighbouring cells are interleaved; for the chart see the PDF.")

H(3, L[a4 - 1])
a5 = find(r"^\s+Anhang V\s{3,}", a4)
auto(a4 + 1, a5 - 1)

H(3, L[a5 - 1])
leg = find(r"^Legende:\s*$", a5)
tree = find(r"^\s+Liegt eine ausländische\s*$", a5)
auto(a5 + 1, tree - 1)
tree_end = max(i for i in range(tree, leg) if L[i - 1].strip())
verb(tree, tree_end, "a decision tree, a graphic. Its boxes are kept with the layout of the extracted text. "
     "The arrows are graphics and are not in the text, so the tree's logic cannot be read from this block; see the PDF. "
     "The boxes on the right are cut off at the right-hand edge in the PDF's text layer as well.")
a6 = find(r"^Anhang VI\s*$", leg)
P("Legende:")
cur = []
for i in range(leg + 1, a6):
    l = L[i - 1].rstrip()
    if DROP.match(l) or not l.strip():
        continue
    s = l.strip()
    if re.fullmatch(r"\d", s) or re.match(r"^\d\s+\S", s) or s.startswith("- "):
        if cur:
            P(join(cur))
        cur = [s]
    else:
        cur.append(s)
if cur:
    P(join(cur))

for start, end in ((a6, find(r"^Anhang VII\s*$", a6)), (find(r"^Anhang VII\s*$", a6), find(r"^Anhang VIII\s*$", a6)),
                   (find(r"^Anhang VIII\s*$", a6), len(L) + 1)):
    H(3, L[start - 1])
    for l in kept(start + 1, end - 1):
        if l.strip():
            P(l.strip())

H(2, "Fussnoten")
md.append("[Capture note: the six footnotes stand at the foot of pages 2, 7 and 9 in the original. "
          "They are collected here. The number after \"Fussnote\" is the footnote's own number.]")
for k in sorted(foots):
    P(f"Fussnote {k}: {foots[k][1]}")

out = "\n\n".join(md) + "\n"
Path(sys.argv[2]).write_text(out, encoding="utf-8")

# ---- check: same letters and digits as the source from the first section on
def alnum(s):
    return Counter(c for c in s if c.isalnum())
src = "\n".join(l for i, l in enumerate(L, 1) if i >= body and not DROP.match(l))
mine = re.sub(r"\[Capture note:[^\]]*\]", "", out)
mine = re.sub(r"(?m)^\[\d+\] ", "", mine)
mine = re.sub(r"(?m)^#+ ", "", mine).replace("```text", "").replace("Fussnote ", "").replace("## Fussnoten", "")
mine = mine.replace("Fussnoten", "")
a, b = alnum(src), alnum(mine)
print("paragraphs", n, "| letters+digits source", sum(a.values()), "capture", sum(b.values()), "| equal:", a == b)
if a != b:
    print("  only in source:", dict((a - b).most_common(12)))
    print("  only in capture:", dict((b - a).most_common(12)))
