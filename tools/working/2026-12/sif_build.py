"""Build the capture body for the SIF overview of treaty limits (PDF) and two ESTV pages."""
import re, html, sys
from collections import Counter
from pathlib import Path

SP = Path("/tmp/claude-0/s/731405281177/scratchpad/wht2")
t = (SP / "dl/bb.html").read_text(encoding="utf-8")
pages = re.findall(r'<page width="[\d.]+" height="[\d.]+">(.*?)</page>', t, re.S)
assert len(pages) == 7

def vlines(body):
    words = [(float(y), float(x), html.unescape(w)) for x, y, w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="[\d.]+" yMax="[\d.]+">(.*?)</word>', body)]
    words.sort()
    out = []
    for y, x, w in words:
        if out and abs(y - out[-1][0]) <= 3:
            out[-1][1].append((x, w))
        else:
            out.append([y, [(x, w)]])
    return [(y, sorted(ws)) for y, ws in out]

EDGES = [165, 205, 245, 290, 326, 376, 425, 470, 520]
def col(x):
    for i, e in enumerate(EDGES):
        if x < e: return i
    return len(EDGES)

n = 0
out = []          # output lines
kept_words = []   # every word that is meant to be in the capture
dropped = Counter()
def para(text):
    global n
    n += 1
    out.append(f"[{n}] {text}")
    out.append("")
    return n

rows = []; notes = []; head = []; pre = []
mode = "pre"
for pi, body in enumerate(pages, 1):
    lines = vlines(body)
    in_header = False
    for y, ws in lines:
        txt = " ".join(w for _, w in ws)
        if re.fullmatch(r"047 \\ COO( \d/7)?", txt) or re.fullmatch(r"\d/7", txt):
            dropped["footer"] += 1; continue
        if mode != "notes" and ws[0][1] == "Quellenstaat":
            in_header = True
        if in_header:
            if pi == 1: head.append(ws)
            else: dropped["repeated header line"] += 1
            if any(w == "%" for _, w in ws) and any(w == "gung" for _, w in ws):
                in_header = False
                if mode == "pre": mode = "table"
            continue
        if txt == "Anmerkungen":
            mode = "notes"; notes.append(("H", txt)); kept_words += [w for _, w in ws]; continue
        if mode == "pre":
            pre.append(txt); kept_words += [w for _, w in ws]
        elif mode == "table":
            cells = [[] for _ in range(10)]
            for x, w in ws: cells[col(x)].append(w)
            kept_words += [w for _, w in ws]
            parts = [[" ".join(c)] if c else [] for c in cells]
            new = bool(cells[1]) or (cells[0] and cells[0][0] == "Grossbritannien")
            if new: rows.append(parts)
            else:
                for i in range(10): rows[-1][i] += parts[i]
        else:
            kept_words += [w for _, w in ws]
            first_x, first_w = ws[0]
            if first_x < 100 and re.fullmatch(r"[A-D][a-z]", first_w):
                notes.append(["N", first_w, [" ".join(w for _, w in ws[1:])]])
            else:
                assert notes and notes[-1][0] == "N", (pi, txt)
                notes[-1][2].append(txt)

def join_lines(parts):
    s = parts[0]
    for nxt in parts[1:]:
        if re.search(r"[A-Za-zÄÖÜäöüß]-$", s) and re.match(r"[a-zäöü]", nxt):
            s = s[:-1] + nxt
        elif re.search(r"[A-Za-zÄÖÜäöüß]-$", s):
            s = s + nxt
        else:
            s = s + " " + nxt
    return s

# ---- Part A output
out.append("# Part A. Vertragliche Begrenzungen der ausländischen Steuern (Stand: 1. Januar 2026)")
out.append("")
LETTERHEAD = pre[:3]; TITLE = pre[3]; SUB = pre[4]
assert TITLE.startswith("VERTRAGLICHE") and SUB.startswith("Übersicht"), pre
para(" / ".join(LETTERHEAD)); para(TITLE); para(SUB)
# header, restructured by column
hc = [[] for _ in range(10)]
for ws in head:
    line = [[] for _ in range(10)]
    for x, w in ws: line[col(x)].append(w); kept_words.append(w)
    for i in range(10):
        if line[i]: hc[i].append(" ".join(line[i]))
header_ld = None
out.append("[Capture note: the table follows, one numbered paragraph for each row, the cells between upright strokes in the order of the columns. The first numbered paragraph below gives the words of the table's heading, column by column as they stand in the PDF; the heading \"Dividenden\" spans the second to the fifth column, and \"Tochtergesellschaft\" the third and fourth.]")
out.append("")
first_table = para(" | ".join(join_lines(c) if c else "" for c in hc))
row_no = {}
for cells in rows:
    name = join_lines(cells[0])
    k = para(" | ".join([name] + [" ".join(c) for c in cells[1:]]))
    row_no[name] = k
last_table = n
out.append("## Anmerkungen"); out.append("")
first_note = n + 1
note_no = {}
for item in notes[1:]:
    k = para(f"{item[1]} {join_lines(item[2])}")
    note_no[item[1]] = k
last_note = n

# ---- checks, Part A
def ld(s): return re.sub(r"[^0-9A-Za-zÄÖÜäöüßéèàç]", "", s)
body_a = "\n".join(out)
cap = re.sub(r"(?m)^\[Capture note.*$", "", body_a)
cap = re.sub(r"(?m)^\[\d+\] ", "", cap)
cap = re.sub(r"(?m)^#+ .*$", "", cap)          # my own headings (Part A, Anmerkungen)
src_words = [w for w in kept_words if True]
src = ld("".join(src_words))
src = src.replace("Anmerkungen", "", 1) if "Anmerkungen" in "".join(src_words) else src
c1, c2 = Counter(ld(cap)), Counter(src)
print("Part A: rows", len(rows), "| notes", len(notes) - 1, "| paragraphs", n)
print("letters+digits capture", sum(c1.values()), "source", sum(c2.values()), "| equal as counts:", c1 == c2)
if c1 != c2: print("diff", (c1 - c2), (c2 - c1))
print("dropped lines:", dict(dropped))
# independent check against the layout text of the whole PDF
layout = (SP / "dl/b.txt").read_text(encoding="utf-8")
hdr = ld("".join(w for ws in head for _, w in ws))
foot = "047COO" * 7 + "".join(f"{i}7" for i in range(2, 8))
want = Counter(ld(layout)) - Counter(hdr) - Counter(hdr.replace("leistungs", "Leistungs") * 2) - Counter(foot) - Counter("Anmerkungen")
assert "Leistungs" in ld(layout) and ld(layout).count("Leistungs") == 2
print("against the layout text: layout", sum(Counter(ld(layout)).values()), "minus three repeated headings, the footers and the heading Anmerkungen", sum(want.values()), "| capture", sum(c1.values()), "| equal as counts:", want == c1)
if want != c1: print("diff", want - c1, c1 - want)
# every footnote mark used in the table has a note, and the reverse
marks = set(re.findall(r"\b([A-D][a-z])\)", "\n".join(o for o in out if o.startswith("["))[:10**9]))
marks_in_table = set()
for cells in rows:
    for c in cells[1:]: marks_in_table |= set(re.findall(r"\b([A-D][a-z])\b ?\)", " ".join(c)))
marks_in_table = {m for m in marks_in_table if re.fullmatch(r"[A-D][a-z]", m)}
print("marks in table without a note:", sorted(marks_in_table - set(note_no)), "| notes not used in table:", sorted(set(note_no) - marks_in_table - {"Aa"}))

# ---- Parts B and C: two web pages
def page_blocks(slug):
    h = (SP / f"{slug}.html").read_text(encoding="utf-8", errors="replace")
    h = re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>", " ", h, flags=re.S)
    main = re.search(r"<main.*?</main>", h, re.S).group(0)
    upd = re.search(r"Aktualisiert am [^<]{0,40}", h)
    blocks = []
    for m in re.finditer(r"<(h1|h2|h3|p|li)\b[^>]*>(.*?)</\1>", main, re.S):
        tag, inner = m.group(1), m.group(2)
        if tag == "li" and re.search(r"<(p|li)\b", inner):   # nested: handled by inner elements
            pass
        txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", inner))).strip()
        if txt: blocks.append((tag, txt))
    return blocks, (upd.group(0).strip() if upd else None)

def emit_page(title_line, slug, stop_at):
    blocks, upd = page_blocks(slug)
    out.append(""); out.append("---"); out.append(""); out.append(title_line); out.append("")
    first = n + 1
    seen = set()
    for tag, txt in blocks:
        if txt.startswith(stop_at): break
        if txt in seen: continue
        seen.add(txt)
        if tag == "h1": continue
        if tag in ("h2", "h3"):
            out.append("## " + txt); out.append("")
        else:
            para(txt)
    return first, n, upd

b1, b2, updB = emit_page("# Part B. The tax administration's page \"Quellensteuer nach DBA\"", "quellensteuer-nach-dba", "Kontakt")
c1_, c2_, updC = emit_page("# Part C. The tax administration's page \"Formulare zur Rückerstattung der ausländischen Quellensteuer\"", "formulare-rueckerstattung-auslaendische-quellensteuer", "Haben Sie Fragen")
print("Part B paragraphs", b1, "to", b2, updB, "| Part C paragraphs", c1_, "to", c2_, updC)
(SP / "body.md").write_text("\n".join(out).rstrip("\n") + "\n", encoding="utf-8")
import json
(SP / "meta.json").write_text(json.dumps({"first_table": first_table, "last_table": last_table, "first_note": first_note, "last_note": last_note,
    "rows": row_no, "notes": note_no, "B": [b1, b2, updB], "C": [c1_, c2_, updC], "last": n}, ensure_ascii=False, indent=1), encoding="utf-8")
