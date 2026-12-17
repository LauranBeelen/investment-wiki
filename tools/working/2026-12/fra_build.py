"""Build the capture body for the federal sheet on France (status 1 January 2022) and the tax administration's page."""
import re, json, html, sys, collections
from pathlib import Path
sys.path.insert(0, "/tmp/claude-0/s/731405281177/scratchpad/scripts")
import pdfplumber
from gbr_lines import lines_of
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/fra")
out = []; n = 0; state = {}
def para(text):
    global n; n += 1; out.extend([f"[{n}] {text}", ""]); return n
def head(level, text): out.extend(["#" * level + " " + text, ""])
def ld(s): return "".join(ch for ch in s if ch.isalnum())
SYM = {"": "−", "": "•"}
def sym(s):
    for a, b in SYM.items(): s = s.replace(a, b)
    return s
joins = []
def join(parts):
    s = parts[0]
    for p in parts[1:]:
        last = s.split()[-1] if s.split() else ""
        if s.endswith("-"):
            if last.startswith("http"): s = s + p
            elif p[:1].islower() and not re.match(r"(und|oder)\b", p): joins.append((s[-16:], p[:14])); s = s[:-1] + p
            else: s = s + p
        else: s = s + " " + p
    return s
pdf = pdfplumber.open(SP / "dl/fra.pdf")
L = [lines_of(pg) for pg in pdf.pages]
assert len(L) == 5
dropped = []
def text_of(segs): return sym(" ".join(s["t"] for s in segs))
def ys(pi, lo, hi): return [(k, segs) for k, segs in L[pi] if lo <= k < hi]
COLS = [(0, 200), (200, 275), (275, 325), (325, 368), (368, 404), (404, 460), (460, 2000)]
def cells(pi, k, tol=1.6):
    cs = [c for c in pdf.pages[pi].chars if abs(round(c["bottom"] * 2) / 2 - k) < tol]
    res = []
    for lo, hi in COLS:
        col = sorted([c for c in cs if lo <= c["x0"] < hi], key=lambda c: c["x0"])
        res.append(sym(" ".join("".join(c["text"] for c in col).split())))
    return res
HEADER = "Art der Einkünfte | Französische Steuer: Bezeichnung | Satz % | Entlastung durch Abkommen: von % | auf % | Formulare | Bemerkungen: Siehe Ziff"
def table_header(pi, lo, hi):
    hdr = ys(pi, lo, hi); assert len(hdr) == 2, hdr
    hdr_txt = " ".join(text_of(s) for _, s in hdr)
    assert collections.Counter(ld(hdr_txt)) == collections.Counter(ld(HEADER)), (hdr_txt, HEADER)
    return para(HEADER)

# ---------------------------------------------------------------- page 1
out += ["# Part A. The sheet \"Frankreich\", status 1 January 2022", ""]
lh = ys(0, 0, 100); assert len(lh) == 3
para("\n".join(text_of(s) for _, s in lh))
t = ys(0, 150, 175); assert [text_of(s) for _, s in t] == ["1", "FRANKREICH"], t
state["title"] = para("FRANKREICH{1}")
st = ys(0, 180, 200); assert len(st) == 1; state["status"] = para(text_of(st[0][1]))
c = ys(0, 205, 220); assert text_of(c[0][1]) == "Inhalt"; state["contents"] = [para("Inhalt")]
toc = ys(0, 225, 310); assert len(toc) == 7
for k, segs in toc:
    assert len(segs) == 2, segs
    state["contents"].append(para(f'{sym(segs[0]["t"])} | {segs[1]["t"]}'))
ov = ys(0, 340, 355); assert len(ov) == 1; state["overview"] = para(text_of(ov[0][1]))
h = ys(0, 365, 380); assert text_of(h[0][1]) == "I. Ausmass der Entlastungen"; head(2, "I. Ausmass der Entlastungen")
state["table"] = [table_header(0, 400, 425)]
rows = ys(0, 435, 640)
sup = None
for k, segs in rows:
    if len(segs) == 1 and segs[0]["size"] < 6:            # the raised footnote call above the next row
        assert segs[0]["t"] == "2" and 385 < segs[0]["x0"] < 400, segs; sup = "{2}"; continue
    r = cells(0, k)
    if sup: assert r[4] == "12,8", r; r[4] += sup; sup = None
    state["table"].append(para(" | ".join(r)))
fn1 = ys(0, 670, 735); assert text_of(fn1[0][1]) == "1", fn1[0]
footnote1 = "Fussnote 1: " + join([text_of(s) for _, s in fn1[1:]])
fn2 = ys(0, 740, 785); assert text_of(fn2[0][1]) == "2", fn2[0]
footnote2 = "Fussnote 2: " + join([text_of(s) for _, s in fn2[1:]])
for k, segs in ys(0, 785, 900): dropped.append(text_of(segs))
# ---------------------------------------------------------------- page 2, the end of the table
state["table"].append(table_header(1, 80, 100))
for k, segs in ys(1, 110, 160): state["table"].append(para(" | ".join(cells(1, k))))

# ---------------------------------------------------------------- pages 2 to 5, running text
seq = []; blocks = []
NUM = [(r"^(I|II|III)\.$", 2), (r"^[A-Z]\.$", 3), (r"^\d\.$", 4), (r"^[a-z]\.$", 5)]
for pi in (1, 2, 3, 4):
    prev = None; lines = [(k, segs) for k, segs in L[pi] if not (pi == 1 and k < 160)]
    i = 0
    while i < len(lines):
        k, segs = lines[i]
        if k > 800: dropped.append(text_of(segs)); i += 1; continue
        if i + 1 < len(lines) and lines[i + 1][0] - k < 6:          # raised letters: read the two lines as one, by position
            k2 = lines[i + 1][0]
            cs = sorted([c for c in pdf.pages[pi].chars if k - 1.6 < round(c["bottom"] * 2) / 2 < k2 + 1.6], key=lambda c: c["x0"])
            txt = sym(" ".join("".join(c["text"] for c in cs).split())); state.setdefault("raised", []).append(txt); k = k2; i += 2
            seq.append(txt)
            if prev is None or k - prev > 18: blocks.append(["p", [txt]])
            else: blocks[-1][1].append(txt)
            prev = k; continue
        txt = text_of(segs); i += 1
        lvl = None
        if segs[0]["bold"]:
            for pat, lv in NUM:
                if re.match(pat, segs[0]["t"]): lvl = lv; break
            if txt == "Steuergutschrift": lvl = 3
        if lvl: blocks.append(["h", lvl, txt]); prev = None; continue
        seq.append(txt)
        if prev is None or k - prev > 18: blocks.append(["p", [txt]])
        else: blocks[-1][1].append(txt)
        prev = k
first_run = n + 1
for b in blocks:
    if b[0] == "h": head(b[1], b[2])
    elif b[1][0].startswith("Direction des Résidents"): para("\n".join(b[1]))
    else: para(join(b[1]))
last_run = n
state["footnotes"] = [para(footnote1), para(footnote2)]
state["A_last"] = n

# ---------------------------------------------------------------- checks, Part A
body_A = "\n".join(out[2:])
cap = re.sub(r"^\[\d+\] ", "", re.sub(r"^#+ ", "", body_A, flags=re.M), flags=re.M)
cap = cap.replace("Fussnote 1: ", "1 ").replace("Fussnote 2: ", "2 ").replace("{1}", "1").replace("{2}", "2")
allchars = "".join(c["text"] for pg in pdf.pages for c in pg.chars)
C = collections.Counter
cnt_pdf, cnt_cap, cnt_drop = C(ld(allchars)), C(ld(cap)), C(ld(" ".join(dropped)))
print("Part A paragraphs 1 to", n, "| letters+digits capture", sum(cnt_cap.values()), "+ dropped", sum(cnt_drop.values()), "= PDF", sum(cnt_pdf.values()), "| equal as counts:", cnt_cap + cnt_drop == cnt_pdf)
if cnt_cap + cnt_drop != cnt_pdf: print("  diff:", (cnt_cap + cnt_drop) - cnt_pdf, cnt_pdf - (cnt_cap + cnt_drop))
plain = C(ld((SP / "dl/fra-plain.txt").read_text(encoding="utf-8").replace("­", "")))
print("  second extraction (pdftotext):", sum(plain.values()), "| equal as counts:", plain == cnt_pdf)
if plain != cnt_pdf: print("  diff:", plain - cnt_pdf, cnt_pdf - plain)
run = "\n".join(l for l in "\n".join(out).split("\n\n") if re.match(r"^\[(\d+)\] ", l) and first_run <= int(re.match(r"^\[(\d+)\]", l).group(1)) <= last_run)
run = re.sub(r"^\[\d+\] ", "", run, flags=re.M)
print("  running text of pages 2 to 5 in order:", ld(" ".join(seq)) == ld(run), "| paragraphs", first_run, "to", last_run)
print("  hyphen joins:", len(joins)); print("  dropped:", dropped); print("  raised:", state.get("raised"))
state["joins"] = joins; state["dropped"] = dropped; state["A_ld"] = sum(cnt_pdf.values()); state["A_drop_ld"] = sum(cnt_drop.values())

# ---------------------------------------------------------------- Part B: the page
hh = (SP / "dl/fra-page.html").read_text(encoding="utf-8", errors="replace")
assert "�" not in hh
upd = re.search(r"Aktualisiert am [^<]{0,40}", hh).group(0).strip()
hh = re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>", " ", hh, flags=re.S)
main = re.search(r"<main.*?</main>", hh, re.S).group(0)
out += ["---", "", "# Part B. The tax administration's page for France (\"Frankreich\")", ""]
firstB = n + 1; SKIP = {"Formular als Drucksache bestellen", "Snapform Viewer"}; skipped = []
for m in re.finditer(r"<(h1|h2|h3|h4|p|li)\b[^>]*>(.*?)</\1>", main, re.S):
    tag, inner = m.group(1), m.group(2)
    txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", inner))).strip()
    if not txt: continue
    if tag == "h2" and txt == "Inhaltsverzeichnis": break
    if tag == "h1": state["h1"] = txt; continue
    if txt in SKIP: skipped.append(txt); continue
    if tag in ("h2", "h3", "h4"): head({"h2": 2, "h3": 3, "h4": 4}[tag], txt)
    else: para(txt)
state["B"] = [firstB, n, upd]; state["skipped_B"] = skipped; state["run"] = [first_run, last_run]
print("Part B paragraphs", firstB, "to", n, "|", upd, "| h1:", state.get("h1"), "| skipped", skipped)
(SP / "work/body.md").write_text("\n".join(out).rstrip("\n") + "\n", encoding="utf-8")
(SP / "work/meta.json").write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
for a, b in joins: print("   join:", a, "|", b)
