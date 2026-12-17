"""Build the numbered capture body for the SIF country sheet on the United States (Part A, PDF)
and the tax administration's page for the United States (Part B, web page)."""
import re, html, json, sys
from pathlib import Path
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/usa")
layout = (SP / "dl/usa.txt").read_text(encoding="utf-8")
pages = layout.split("\f")
out = []; n = 0
def para(text):
    global n
    n += 1
    out.append(f"[{n}] {text}"); out.append("")
    return n
def head(level, text):
    out.append("#" * level + " " + text); out.append("")

FOOT = re.compile(r"^\s*047 \\ COO(\s+\d/\d)?\s*$")
lines = []
dropped = []
for pi, pg in enumerate(pages):
    pl = pg.split("\n")
    if pi == 0:
        # the foot of page 1: the office's name and its web address
        idx = max(i for i, l in enumerate(pl) if l.strip() == "www.sif.admin.ch")
        assert pl[idx - 1].strip() == "Staatssekretariat für internationale Finanzfragen SIF"
        dropped += [pl[idx - 1].strip(), pl[idx].strip()]
        del pl[idx - 1: idx + 1]
    for l in pl:
        if FOOT.match(l):
            dropped.append(l.strip()); continue
        lines.append(l.rstrip())
    lines.append("")   # a page break ends a block

def join(parts):
    s = ""
    for p in parts:
        p = re.sub(r"\s+", " ", p.strip())
        if not s: s = p; continue
        if s.endswith("-") and p[:1].islower(): s = s[:-1] + p
        elif s.endswith("-"): s = s + p
        elif re.search(r"(https?://\S*|\S*/\S*)$", s) and "/" in s.split(" ")[-1] and not p.startswith(("Link", "Die", "Der")) and re.match(r"^[a-z0-9./_-]+$", p): s = s + p
        else: s = s + " " + p
    return s

def blocks(ls):
    cur = []
    for l in ls:
        if l.strip() == "":
            if cur: yield cur; cur = []
        else: cur.append(l)
    if cur: yield cur

def split_short(block):
    """Split a block where a line ends a sentence well short of the block's width and the next begins a new one."""
    width = max(len(l) for l in block)
    cur = []
    for i, l in enumerate(block):
        cur.append(l)
        if i + 1 < len(block) and l.rstrip().endswith(".") and len(l) < width - 12 and block[i + 1].strip()[:1].isupper():
            yield cur; cur = []
    if cur: yield cur

section = None
state = {}
bl = list(blocks(lines))
i = 0
# ---- letterhead, title, status, contents
assert [x.strip() for x in bl[0]] == ["Eidgenössisches Finanzdepartement EFD", "Staatssekretariat für internationale Finanzfragen SIF", "Sektion Bilaterale Steuerfragen und Doppelbesteuerung"]
n += 1; out.append(f"[{n}] " + bl[0][0].strip()); out += [x.strip() for x in bl[0][1:]]; out.append("")
assert bl[1][0].strip() == "VEREINIGTE STAATEN VON AMERIKA 1"
state["title"] = para("VEREINIGTE STAATEN VON AMERIKA{1}")
assert bl[2][0].strip() == "Stand: 1. Januar 2020"
state["status"] = para("Stand: 1. Januar 2020")
assert bl[3][0].strip() == "Inhalt"
head(2, "Inhalt")
n += 1; first = True
for l in bl[4]:
    m = re.match(r"^\s*(.*?)\s{2,}(\d+)\s*$", l)
    txt = f"{m.group(1)} | {m.group(2)}" if m else l.strip()
    out.append((f"[{n}] " if first else "") + "- " + txt); first = False
out.append("")
state["contents"] = n
assert bl[5][0].strip() == "Übersicht über die Auswirkungen des Abkommens vom 2. Oktober 1996"
state["subtitle"] = para(bl[5][0].strip())
i = 6
table_rows = []
while i < len(bl):
    b = bl[i]; first_line = b[0].strip()
    m = re.match(r"^(I|II|III|IV)\.\s{2,}(.+)$", first_line)
    if m and len(b) == 1:
        section = m.group(1); head(2, f"{section}. {m.group(2)}"); i += 1; continue
    if section == "I":
        if first_line.startswith("Art der Einkünfte"):
            assert len(b) == 2
            h1 = ["Art der Einkünfte", "amerikanische Steuer", "Entlastung durch Abkommen", "Bemerkungen"]
            h2 = ["Bezeichnung", "Satz %", "um %", "auf %", "Verfahren", "unter Ziff."]
            assert re.sub(r"\s+", "", b[0]) == re.sub(r"\s+", "", "".join(h1)), b[0]
            assert re.sub(r"\s+", "", b[1]) == re.sub(r"\s+", "", "".join(h2)), b[1]
            n += 1; out.append(f"[{n}] " + " | ".join(h1)); out.append(" | ".join(h2)); out.append("")
            state["table_head"] = n
        else:
            for l in b:
                cells = re.split(r"\s{2,}", l.strip())
                cells = [c.replace("\uf02d", "–") for c in cells]
                if len(cells) == 1:
                    k = para(cells[0]); table_rows.append((k, cells))
                else:
                    assert len(cells) == 7, cells
                    k = para(" | ".join(cells)); table_rows.append((k, cells))
        i += 1; continue
    if section == "III":
        m3 = re.match(r"^(\d)\.\s{2,}(\S.*)$", first_line)
        m4 = re.match(r"^([a-c])\.\s{2,}(\S.*)$", first_line)
        if m3 and len(b) == 1:
            head(3, f"{m3.group(1)}. {m3.group(2)}"); i += 1; continue
        if m4 and len(b) == 1:
            head(4, f"{m4.group(1)}. {m4.group(2)}"); i += 1; continue
        assert not (m3 or m4), b
    # the footnote at the foot of page 1
    if first_line == "1" and len(b) > 1 and b[1].strip().startswith("Die Daten und Informationen"):
        state["footnote"] = para("Fussnote 1: " + join(b[1:])); i += 1; continue
    # item 5 of section II has two lettered parts in one block or two
    if section == "II" and re.match(r"^5\.\s+a\)", first_line):
        parts = []; cur = []
        for l in b:
            if re.match(r"^\s*b\)\s", l) and cur: parts.append(cur); cur = []
            cur.append(l)
        parts.append(cur)
        for p_ in parts: para(join(p_))
        i += 1; continue
    if section == "II" and re.match(r"^b\)\s", first_line):
        para(join(b)); i += 1; continue
    for sub in split_short(b):
        para(join(sub))
    i += 1
state["last_A"] = n
state["rows"] = [(k, c) for k, c in table_rows]

# ---- check, Part A: letters and digits in order
def ld(s): return "".join(ch for ch in s if ch.isalnum())
src = ld("\n".join(lines))
capA = "\n".join(out)
capA_ld = ld(re.sub(r"^\[\d+\] ", "", re.sub(r"^#+ ", "", capA, flags=re.M), flags=re.M).replace("Fussnote 1: ", "1 ").replace("{1}", "1"))
print("Part A paragraphs", n, "| letters+digits source", len(src), "capture", len(capA_ld), "| same in order:", src == capA_ld)
if src != capA_ld:
    for k, (a, b_) in enumerate(zip(src, capA_ld)):
        if a != b_: print("first difference at", k, repr(src[k-40:k+40]), repr(capA_ld[k-40:k+40])); break
# second check against pdftotext without -layout: same characters, counted
from collections import Counter
plain = (SP / "work/plain.txt").read_text(encoding="utf-8")
plain_ld = ld(plain); drop_ld = ld(" ".join(dropped))
ca, cb = Counter(plain_ld), Counter(src + drop_ld)
print("plain text letters+digits", len(plain_ld), "| layout kept + dropped", len(src) + len(drop_ld), "| equal as counts:", ca == cb)
if ca != cb: print("diff", (ca - cb), (cb - ca))
print("dropped:", dropped)

# ---- Part B: the tax administration's page for the United States
h = (SP / "dl/usa-page.html").read_text(encoding="utf-8", errors="replace")
upd = re.search(r"Aktualisiert am [^<]{0,40}", h).group(0).strip()
h = re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>", " ", h, flags=re.S)
main = re.search(r"<main.*?</main>", h, re.S).group(0)
out += ["---", "", "# Part B. The tax administration's page for the United States (\"USA\")", ""]
firstB = n + 1
SKIP = {"Formular als Drucksache bestellen", "Snapform Viewer"}
skipped = []
for m in re.finditer(r"<(h1|h2|h3|h4|p|li)\b[^>]*>(.*?)</\1>", main, re.S):
    tag, inner = m.group(1), m.group(2)
    txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", inner))).strip()
    if not txt: continue
    if tag == "h2" and txt == "Inhaltsverzeichnis": break
    if tag == "h1": state["h1"] = txt; continue
    if txt in SKIP: skipped.append(txt); continue
    if tag in ("h2", "h3", "h4"):
        head({"h2": 2, "h3": 3, "h4": 4}[tag], txt)
    else:
        para(txt)
state["B"] = [firstB, n, upd]; state["skipped_B"] = skipped
print("Part B paragraphs", firstB, "to", n, "|", upd, "| h1:", state.get("h1"), "| skipped", len(skipped))
(SP / "work/body.md").write_text("\n".join(out).rstrip("\n") + "\n", encoding="utf-8")
state["last"] = n; state["dropped"] = dropped; state["ld_A"] = len(src)
(SP / "work/meta.json").write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
