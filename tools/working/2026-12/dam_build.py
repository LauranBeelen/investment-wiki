"""Build the numbered capture body for the tax administration's leaflet DA-M from its PDF.
Reads only data files; run with python3 -I."""
import re, html, json
from collections import Counter
from pathlib import Path
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/dam")
t = (SP / "work/bbox.html").read_text(encoding="utf-8")
pages = re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', t, flags=re.S)
assert len(pages) == 4
def page_lines(body):
    ls = []
    for m in re.finditer(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>', body, flags=re.S):
        x0, y0, x1, y1 = map(float, m.groups()[:4])
        words = [html.unescape(w) for w in re.findall(r'<word [^>]*>(.*?)</word>', m.group(5), flags=re.S)]
        ls.append(dict(x0=x0, y0=y0, x1=x1, y1=y1, text=re.sub(r"[\x00-\x08\x0b-\x1f]", "", " ".join(words).replace("\t", " ")).strip()))
    return ls
P = [page_lines(b) for _, _, b in pages]

out = []; n = 0; joins = []; dropped = []; source_seq = []
def para(text):
    global n
    n += 1; out.append(f"[{n}] {text}"); out.append(""); return n
def head(level, text):
    out.append("#" * level + " " + text); out.append("")

def join(parts):
    s = ""
    for p in parts:
        p = re.sub(r"\s+", " ", p.strip())
        if not s: s = p; continue
        if s.endswith("-") and re.match(r"(und|oder) ", p): s = s + " " + p
        elif s.endswith("-") and p[:1].islower(): joins.append((s[-14:], p[:14])); s = s[:-1] + p
        elif s.endswith("-"): s = s + p
        else: s = s + " " + p
    return s

FOOT = "Merkblatt-DA-M_de / V 10.2020"
# ---------------------------------------------------------------- page 1 head
p1 = P[0]
letter_l = [l for l in p1 if l["y0"] < 70 and l["x0"] < 190]
letter_r = [l for l in p1 if l["y0"] < 70 and 190 <= l["x0"] < 400]
code = [l for l in p1 if l["y0"] < 70 and l["x0"] >= 400]
assert [l["text"] for l in sorted(letter_l, key=lambda l: l["y0"])] == ["Schweizerische Eidgenossenschaft", "Confédération suisse", "Confederazione Svizzera", "Confederaziun svizra"]
assert [l["text"] for l in sorted(letter_r, key=lambda l: l["y0"])] == ["Eidgenössisches Finanzdepartement EFD", "Eidgenössische Steuerverwaltung ESTV", "Hauptabteilung Direkte Bundessteuer,", "Verrechnungssteuer, Stempelabgaben"]
assert [l["text"] for l in sorted(code, key=lambda l: l["y0"])] == ["DA-M", "Doppelbesteuerung"]
n += 1
out.append(f"[{n}] Schweizerische Eidgenossenschaft / Confédération suisse / Confederazione Svizzera / Confederaziun svizra")
out.append("Eidgenössisches Finanzdepartement EFD")
out.append("Eidgenössische Steuerverwaltung ESTV")
out.append("Hauptabteilung Direkte Bundessteuer, Verrechnungssteuer, Stempelabgaben"); out.append("")
state = {"letterhead": n}
source_seq += ["Schweizerische Eidgenossenschaft", "Confédération suisse", "Confederazione Svizzera", "Confederaziun svizra",
               "Eidgenössisches Finanzdepartement EFD", "Eidgenössische Steuerverwaltung ESTV", "Hauptabteilung Direkte Bundessteuer,", "Verrechnungssteuer, Stempelabgaben"]
state["code"] = para("DA-M / Doppelbesteuerung"); source_seq += ["DA-M", "Doppelbesteuerung"]
title = [l for l in p1 if 95 < l["y0"] < 110]
assert len(title) == 1 and title[0]["text"] == "Merkblatt über die Anrechnung ausländischer Quellensteuern"
state["title"] = para(title[0]["text"]); source_seq.append(title[0]["text"])

# ---------------------------------------------------------------- body columns, pages 1 to 3
def column(pi, lo, hi, ymin=0):
    ls = [l for l in P[pi] if lo <= l["x0"] < hi and l["y0"] >= ymin]
    return sorted(ls, key=lambda l: (round(l["y0"]), l["x0"]))
cols = [(0, 0, 300, 120), (0, 300, 600, 120), (1, 0, 290, 0), (1, 290, 600, 0), (2, 0, 300, 0), (2, 300, 600, 0)]
body = []        # list of (kind, lines) with kind in {"h2","h3","p"}; a paragraph may continue over a column break
footnotes = {}   # number -> text lines
for (pi, lo, hi, ymin) in cols:
    ls = column(pi, lo, hi, ymin)
    # footers and page numbers
    keep = []
    for l in ls:
        if l["y0"] > 810:
            assert l["text"] == FOOT or re.fullmatch(r"\d/4", l["text"]), l
            dropped.append(l["text"]); continue
        keep.append(l)
    ls = keep
    # footnotes: a small figure followed by smaller text, at the foot of a column
    fn_start = None
    for i, l in enumerate(ls):
        if l["y1"] - l["y0"] < 10 and (re.fullmatch(r"\d", l["text"]) or l["y1"] - l["y0"] < 9.6) and l["y0"] > 600 and pi == 0:
            fn_start = i; break
    notes = ls[fn_start:] if fn_start is not None else []
    ls = ls[:fn_start] if fn_start is not None else ls
    cur = None
    for l in sorted(notes, key=lambda l: (round(l["y0"] - (1.0 if re.fullmatch(r"\d", l["text"]) else 0)), l["x0"])):
        if re.fullmatch(r"\d", l["text"]): cur = int(l["text"]); footnotes[cur] = []
        else: footnotes[cur].append(l["text"])
    prev = None; first = True
    for l in ls:
        gap = None if prev is None else l["y0"] - prev["y0"]
        txt = l["text"]
        new = False
        if first:
            # the top of a column continues the paragraph before it unless that one ended a sentence or an item
            last = body[-1] if body else None
            new = not (last and last[0] == "p" and not re.search(r"[.:;?)]$|\{\d\}$", last[1][-1].rstrip()))
        elif gap > 12 and not (l["y1"] - l["y0"] > 15):
            new = True
        elif re.match(r"– ", txt) and body[-1][0] == "p":
            new = True
        if new:
            kind = "p"
            if re.match(r"\d{1,2}\. [A-ZÄÖÜ]", txt) and (gap is None or gap > 18): kind = "h2"
            elif re.match(r"[a-c]\) [A-ZÄÖÜ]", txt) and gap is not None and gap > 18: kind = "h3"
            body.append([kind, [txt]])
        else:
            body[-1][1].append(txt)
        source_seq.append(txt)
        prev = l; first = False
# a heading's second line follows at the normal spacing and was appended to it above; a heading ends where the gap is 15, which starts a new block
MARK = [("können. 1", "können.{1}"), ("(VStA). 2 Eine", "(VStA).{2} Eine"), ("Quellensteuern 3 aufgelisteten", "Quellensteuern{3} aufgelisteten"), ("gewährt wird. 4", "gewährt wird.{4}")]
marks_done = set()
sections = []
for kind, ls in body:
    s = join(ls).replace("­", "")
    for a, b in MARK:
        if a in s: s = s.replace(a, b); marks_done.add(a)
    if kind == "h2": head(2, s); sections.append(s)
    elif kind == "h3": head(3, s)
    else:
        k = para(s)
        if s.startswith("e. für Bagatellfälle"):
            # the footnotes of page 1 follow the page's text
            for num in sorted(footnotes):
                state[f"fn{num}"] = para(f"Fussnote {num}: " + join(footnotes[num]))
assert len(marks_done) == 4, marks_done
assert sorted(footnotes) == [1, 2, 3, 4], footnotes
state["last_body"] = n
state["sections"] = sections

# ---------------------------------------------------------------- page 4, the annex
p4 = sorted(P[3], key=lambda l: (round(l["y0"]), l["x0"]))
def at(y, lo=0, hi=600):
    return [l for l in p4 if abs(l["y0"] - y) < 3 and lo <= l["x0"] < hi]
used = set()
def take(ls):
    for l in ls: used.add(id(l))
    return ls
def textblock(y0, y1):
    ls = [l for l in p4 if y0 - 3 <= l["y0"] <= y1 + 3 and l["x0"] < 250]
    return take(ls)
H2 = at(24.9); assert len(H2) == 1 and H2[0]["text"].startswith("Anhang – Anwendungsbeispiel"); take(H2)
head(2, H2[0]["text"])
def one(y, startswith):
    ls = at(y, 0, 250); assert len(ls) == 1 and ls[0]["text"].startswith(startswith), (y, ls); take(ls); return ls[0]["text"]
head(3, one(44.9, "Sachverhalt"))
blk = textblock(60.0, 110.0); assert blk[0]["text"].startswith("K (natürliche Person)") and len(blk) == 6, [b["text"][:30] for b in blk]
state["facts"] = para(join([l["text"] for l in blk]))
head(3, one(129.9, "Lösung"))
head(4, one(149.9, "Berechnung der Residualsteuer"))
blk = textblock(165.0, 165.0); assert len(blk) == 1
state["residual"] = para(blk[0]["text"])
head(4, one(184.9, "Berechnung des Maximalbetrags"))
rows1 = []
for y in (200.0, 210.0, 220.0, 230.0, 245.0):
    ls = take(sorted(at(y), key=lambda l: l["x0"]))
    label = ls[0]["text"]; val = " ".join(l["text"] for l in ls[1:])
    assert ls[0]["x0"] < 100 and val.startswith("CHF"), ls
    rows1.append((label, val)); k = para(f"{label} | {val}")
    state.setdefault("calc_rows", []).append(k)
blk = textblock(260.0, 260.0); assert len(blk) == 1 and blk[0]["text"].startswith("Der Maximalbetrag gemäss")
state["max"] = para(blk[0]["text"])
blk = [l for l in p4 if 272 <= l["y0"] <= 300 and l["x0"] < 250]; take(blk); assert blk[0]["text"].startswith("* Abzug der Schuldzinsen"), blk[0]
state["star1"] = para(join([l["text"] for l in blk]))
blk = [l for l in p4 if 307 <= l["y0"] <= 345 and l["x0"] < 250]; take(blk); assert blk[0]["text"].startswith("** Abzug der Vermögensverwaltungskosten"), blk[0]
state["star2"] = para(join([l["text"] for l in blk]))
h = [l for l in p4 if 357 <= l["y0"] <= 372 and l["x0"] < 250]; take(h); assert h[0]["text"].startswith("Anrechnungsbetrag und Verteilung")
head(4, join([l["text"] for l in h]))
blk = [l for l in p4 if 373 <= l["y0"] <= 475 and l["x0"] < 250]; take(blk)
cur = []
for l in blk:
    if l["text"].startswith("– ") and cur: para(join(cur)); cur = []
    cur.append(l["text"])
para(join(cur))
blk = textblock(485.0, 485.0); assert blk[0]["text"].startswith("(Nachfolgend ist diese Aufteilung")
state["table_intro"] = para(blk[0]["text"])
# the table of the split between Confederation and canton
def cell(y0, y1, lo, hi):
    ls = sorted([l for l in p4 if y0 - 3 <= l["y0"] <= y1 + 3 and lo <= l["x0"] < hi], key=lambda l: (round(l["y0"]), l["x0"]))
    take(ls); return " ".join(l["text"] for l in ls)
COLS = [(0, 300), (300, 380), (380, 470), (470, 545)]
hdr = [cell(504.9, 504.9, lo, hi) for lo, hi in COLS]
assert hdr == ["", "Total", "Bund", "Kanton"], hdr
state["table_head"] = para(" | ".join(["(ohne Überschrift)"] + hdr[1:]).replace("(ohne Überschrift) | ", "| ", 1).lstrip("| ") if False else "Total | Bund | Kanton")
state["table_rows"] = []
table = []
for (y0, y1) in ((519.9, 539.9), (559.9, 570.0), (589.9, 600.0), (619.9, 619.9)):
    cells = [cell(y0, y1, lo, hi) for lo, hi in COLS]
    assert all(cells), cells
    table.append(cells); state["table_rows"].append(para(" | ".join(cells)))
for l in p4:
    if id(l) in used: continue
    assert l["y0"] > 810 and (l["text"] == FOOT or l["text"] == "4/4"), l
    dropped.append(l["text"])
state["last"] = n

# ---------------------------------------------------------------- checks
def ld(s): return "".join(ch for ch in s if ch.isalnum())
cap = "\n".join(out)
cap_txt = re.sub(r"^\[\d+\] ", "", re.sub(r"^#+ ", "", cap, flags=re.M), flags=re.M)
cap_txt = re.sub(r"Fussnote (\d): ", r"\1", cap_txt)
cap_ld = Counter(ld(re.sub(r"\{(\d)\}", r"\1", cap_txt)))
bbox_all = Counter(ld(" ".join(l["text"] for pg in P for l in pg).replace("­", "")))
drop_ld = Counter(ld(" ".join(dropped)))
print("paragraphs", n, "| headings", sum(1 for o in out if o.startswith("#")))
print("letters+digits: capture", sum(cap_ld.values()), "+ dropped", sum(drop_ld.values()), "= PDF lines", sum(bbox_all.values()), "| equal as counts:", cap_ld + drop_ld == bbox_all)
if cap_ld + drop_ld != bbox_all:
    d = (cap_ld + drop_ld); d.subtract(bbox_all); print({k: v for k, v in d.items() if v})
# in order, pages 1 to 3: the text lines in column order against the capture, footnotes apart
seq = ld(" ".join(source_seq).replace("­", ""))
cap13 = "\n".join(out)
cut = cap13.index("## Anhang")
c13 = re.sub(r"^\[\d+\] ", "", re.sub(r"^#+ ", "", cap13[:cut], flags=re.M), flags=re.M)
c13 = "\n".join(l for l in c13.split("\n") if not l.startswith("Fussnote "))
c13 = ld(c13.replace(" / ", " "))
# the footnote figures in the running text sit in the line text as plain digits
c13 = c13.replace("können1", "können1")
print("pages 1-3 in order:", seq == ld(re.sub(r"\{(\d)\}", r"\1", "X")) or seq == c13.replace("{", "").replace("}", ""), "| lengths", len(seq), len(c13))
if seq != c13:
    for k, (a, b) in enumerate(zip(seq, c13)):
        if a != b: print("first difference at", k, repr(seq[max(0,k-50):k+50]), repr(c13[max(0,k-50):k+50])); break
# second check: character counts against pdftotext without -layout
plain = (SP / "dl/da-m-plain.txt").read_text(encoding="utf-8").replace("­", "")
pl = Counter(ld(plain))
print("plain text letters+digits", sum(pl.values()), "| capture + dropped", sum((cap_ld + drop_ld).values()), "| equal as counts:", pl == cap_ld + drop_ld)
if pl != cap_ld + drop_ld:
    d = Counter(pl); d.subtract(cap_ld + drop_ld); print({k: v for k, v in d.items() if v})
print("dropped:", Counter(dropped))
print("hyphen joins:", len(joins))
for a, b in joins: print("   ", a, "+", b)
(SP / "work/body.md").write_text("\n".join(out).rstrip("\n") + "\n", encoding="utf-8")
(SP / "work/meta.json").write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
