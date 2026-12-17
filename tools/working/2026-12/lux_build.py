"""Build the capture body for the federal sheet on Luxembourg (status 1 January 2022) and the tax administration's page."""
import re, json, html, sys, collections
from pathlib import Path
sys.path.insert(0, "/tmp/claude-0/s/731405281177/scratchpad/scripts")
import pdfplumber
from gbr_lines import lines_of
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/lux")
out = []; n = 0; state = {}
def para(text):
    global n; n += 1; out.extend([f"[{n}] {text}", ""]); return n
def head(level, text): out.extend(["#" * level + " " + text, ""])
def ld(s): return "".join(ch for ch in s if ch.isalnum())
joins = []; kept = []
def join(parts):
    s = parts[0]
    for p in parts[1:]:
        last = s.split()[-1] if s.split() else ""
        if s.endswith("-"):
            if "http" in last: kept.append((s[-26:], p[:16])); s = s + p
            elif p[:1].islower() and not re.match(r"(und|oder)\b", p): joins.append((s[-16:], p[:14])); s = s[:-1] + p
            else: kept.append((s[-22:], p[:16])); s = s + p
        else: s = s + " " + p
    return s
pdf = pdfplumber.open(SP / "dl/lux.pdf")
L = [lines_of(pg) for pg in pdf.pages]
assert len(L) == 2
# raised letters: a line that is only "bis", just above the line it belongs to, is put after the word it follows
raised = []
for pi in range(2):
    res = []; i = 0
    while i < len(L[pi]):
        k, segs = L[pi][i]
        if len(segs) == 1 and segs[0]["t"] == "bis" and i + 1 < len(L[pi]) and L[pi][i + 1][0] - k <= 4:
            k2, segs2 = L[pi][i + 1]
            left = [s for s in segs2 if s["x0"] < segs[0]["x0"]]
            assert left, segs2
            tgt = max(left, key=lambda s: s["x0"]); assert tgt["t"].endswith("901"), tgt
            tgt["t"] = tgt["t"] + "bis"; raised.append((pi + 1, k2, tgt["t"][-18:]))
            i += 1; continue
        res.append((k, segs)); i += 1
    L[pi] = res
assert len(raised) == 2, raised
dropped = []
def fix(t): return t.replace("", "−")
def text_of(segs): return fix(" ".join(s["t"] for s in segs))
def ys(pi, lo, hi): return [(k, segs) for k, segs in L[pi] if lo <= k < hi]
EDGES = [232, 304, 340, 375, 410, 474]
def cells(segs):
    res = [[] for _ in range(7)]
    for s in segs:
        res[sum(1 for e in EDGES if s["x0"] >= e)].append(" ".join(fix(s["t"]).split()))
    return [" ".join(c) for c in res]
HEADER = "Art der Einkünfte | luxemburgische Steuer: Bezeichnung | Satz % | Entlastung durch Abkommen: um % | auf % | Verfahren | Bemerkungen unter Ziff."

# ---------------------------------------------------------------- page 1
out += ["# Part A. The sheet \"Luxemburg\", status 1 January 2022", ""]
lh = ys(0, 0, 100); assert len(lh) == 3
para("\n".join(text_of(s) for _, s in lh))
t = ys(0, 150, 175); assert [text_of(s) for _, s in t] == ["1", "LUXEMBURG"], t
state["title"] = para("LUXEMBURG{1}")
st = ys(0, 180, 200); assert len(st) == 1; state["status"] = para(text_of(st[0][1]))
c = ys(0, 205, 225); assert text_of(c[0][1]) == "Inhalt"; state["contents"] = [para("Inhalt")]
toc = ys(0, 230, 270); assert len(toc) == 3, toc
for k, segs in toc: state["contents"].append(para(" | ".join(fix(s["t"]) for s in segs)))
ov = ys(0, 290, 305); assert len(ov) == 1; state["overview"] = para(text_of(ov[0][1]))
h = ys(0, 315, 330); assert text_of(h[0][1]) == "I. Ausmass der Entlastungen", h; head(2, "I. Ausmass der Entlastungen")
hdr = ys(0, 348, 375); assert len(hdr) == 2, hdr
hdr_txt = " ".join(text_of(s) for _, s in hdr)
assert collections.Counter(ld(hdr_txt)) == collections.Counter(ld(HEADER)), (hdr_txt, HEADER)
state["table"] = [para(HEADER)]
tab = []; two = []
for k, segs in ys(0, 385, 560):
    r = cells(segs)
    if not r[0]:                                  # a second line of the row above
        assert tab
        tab[-1] = [(a[:-1] + b if a.endswith("-") and b[:1].islower() else (a + " " + b).strip()) for a, b in zip(tab[-1], r)]; two.append(tab[-1][0])
    else: tab.append(r)
for r in tab: state["table"].append(para(" | ".join(r)))
state["two_line_rows"] = two
seq = []; blocks = []
def feed(lines, cont=False):
    prev = None
    for j, (k, segs) in enumerate(lines):
        txt = text_of(segs)
        if segs[0]["bold"] and re.match(r"^(I|II|III|IV)\.$", segs[0]["t"]):
            blocks.append(["h", 2, txt]); prev = None; continue
        seq.append(txt)
        if j == 0 and cont: blocks[-1][1].append(txt)
        elif prev is None or k - prev > 15: blocks.append(["p", [txt]])
        else: blocks[-1][1].append(txt)
        prev = k
feed(ys(0, 580, 690))
assert blocks[-1][0] == "p" and blocks[-1][1][-1].endswith("Artikel 15")
fn1 = ys(0, 695, 760); assert text_of(fn1[0][1]) == "1", fn1[0]
footnote1 = "Fussnote 1: " + join([text_of(s) for _, s in fn1[1:]])
for k, segs in ys(0, 780, 900): dropped.append(text_of(segs))
# ---------------------------------------------------------------- page 2
p2 = [(k, segs) for k, segs in L[1] if k <= 800]
assert text_of(p2[0][1]).startswith("des Zinsbesteuerungsabkommens")
feed(p2, cont=True)
for k, segs in L[1]:
    if k > 800: dropped.append(text_of(segs))
first_run = n + 1
for b in blocks:
    if b[0] == "h": head(b[1], b[2])
    else: para(join(b[1]))
last_run = n
state["footnotes"] = [para(footnote1)]
state["A_last"] = n

# ---------------------------------------------------------------- checks, Part A
body_A = "\n".join(out[2:])
cap = re.sub(r"^\[\d+\] ", "", re.sub(r"^#+ ", "", body_A, flags=re.M), flags=re.M)
cap = cap.replace("Fussnote 1: ", "1 ").replace("{1}", "1")
allchars = "".join(c["text"] for pg in pdf.pages for c in pg.chars)
C = collections.Counter
cnt_pdf, cnt_cap, cnt_drop = C(ld(allchars)), C(ld(cap)), C(ld(" ".join(dropped)))
print("Part A paragraphs 1 to", n, "| letters+digits capture", sum(cnt_cap.values()), "+ dropped", sum(cnt_drop.values()), "= PDF", sum(cnt_pdf.values()), "| equal as counts:", cnt_cap + cnt_drop == cnt_pdf)
if cnt_cap + cnt_drop != cnt_pdf: print("  diff:", (cnt_cap + cnt_drop) - cnt_pdf, cnt_pdf - (cnt_cap + cnt_drop))
plain = C(ld((SP / "dl/lux-plain.txt").read_text(encoding="utf-8").replace("­", "").replace("", "")))
print("  second extraction (pdftotext):", sum(plain.values()), "| equal as counts:", plain == cnt_pdf)
if plain != cnt_pdf: print("  diff:", plain - cnt_pdf, cnt_pdf - plain)
run = "\n".join(l for l in "\n".join(out).split("\n\n") if re.match(r"^\[(\d+)\] ", l) and first_run <= int(re.match(r"^\[(\d+)\]", l).group(1)) <= last_run)
run = re.sub(r"^\[\d+\] ", "", run, flags=re.M)
print("  running text in order:", ld(" ".join(seq)) == ld(run), "| paragraphs", first_run, "to", last_run)
print("  hyphen joins:", len(joins), "| hyphens kept at a line end:", kept); print("  dropped:", dropped); print("  two-line rows:", two, "| raised:", raised)
state["joins"] = joins; state["kept"] = kept; state["dropped"] = dropped; state["A_ld"] = sum(cnt_pdf.values()); state["A_drop_ld"] = sum(cnt_drop.values()); state["raised"] = raised

# ---------------------------------------------------------------- Part B: the page
hh = (SP / "dl/lux-page.html").read_text(encoding="utf-8", errors="replace")
assert "�" not in hh
upd = re.search(r"Aktualisiert am [^<]{0,40}", hh).group(0).strip()
hh = re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>", " ", hh, flags=re.S)
main = re.search(r"<main.*?</main>", hh, re.S).group(0)
out += ["---", "", "# Part B. The tax administration's page for Luxembourg (\"Luxemburg\")", ""]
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
