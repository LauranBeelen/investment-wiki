"""Build the capture body for the federal sheet on the Netherlands (status 1 January 2022) and the tax administration's page."""
import re, json, html, sys, collections
from pathlib import Path
sys.path.insert(0, "/tmp/claude-0/s/731405281177/scratchpad/scripts")
import pdfplumber
from gbr_lines import lines_of
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/nld")
out = []; n = 0; state = {}
def para(text):
    global n; n += 1; out.extend([f"[{n}] {text}", ""]); return n
def head(level, text): out.extend(["#" * level + " " + text, ""])
def ld(s): return "".join(ch for ch in s if ch.isalnum())
def sym(s): return s.replace("", "−")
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
pdf = pdfplumber.open(SP / "dl/nld.pdf")
L = [lines_of(pg) for pg in pdf.pages]
assert len(L) == 2
dropped = []
def text_of(segs): return sym(" ".join(s["t"] for s in segs))
def ys(pi, lo, hi): return [(k, segs) for k, segs in L[pi] if lo <= k < hi]
COLS = [(0, 225), (225, 300), (300, 335), (335, 365), (365, 395), (395, 488), (488, 2000)]
def cells(pi, k):
    cs = [c for c in pdf.pages[pi].chars if abs(round(c["bottom"] * 2) / 2 - k) < 1.6]
    res = []
    for lo, hi in COLS:
        col = sorted([c for c in cs if lo <= c["x0"] < hi], key=lambda c: c["x0"])
        res.append(sym(" ".join("".join(c["text"] for c in col).split())))
    return res
HEADER = "Art der Einkünfte | niederländische Steuer: Bezeichnung | Satz % | Entlastung durch Abkommen: um % | auf % | Verfahren | Bemerkungen unter Ziff."

# ---------------------------------------------------------------- page 1
out += ["# Part A. The sheet \"Niederlande\", status 1 January 2022", ""]
lh = ys(0, 0, 100); assert len(lh) == 3
para("\n".join(text_of(s) for _, s in lh))
t = ys(0, 150, 175); assert [text_of(s) for _, s in t] == ["1", "NIEDERLANDE"], t
state["title"] = para("NIEDERLANDE{1}")
st = ys(0, 180, 200); assert len(st) == 1; state["status"] = para(text_of(st[0][1]))
c = ys(0, 205, 220); assert text_of(c[0][1]) == "Inhalt"; state["contents"] = [para("Inhalt")]
toc = ys(0, 225, 275); assert len(toc) == 4
for k, segs in toc:
    assert len(segs) in (1, 2), segs
    state["contents"].append(para(" | ".join(sym(s["t"]) for s in segs)))
ov = ys(0, 300, 315); assert len(ov) == 1; state["overview"] = para(text_of(ov[0][1]))
h = ys(0, 325, 340); assert text_of(h[0][1]) == "I. Ausmass der Entlastungen"; head(2, "I. Ausmass der Entlastungen")
hdr = ys(0, 355, 380); assert len(hdr) == 2, hdr
hdr_txt = " ".join(text_of(s) for _, s in hdr)
assert collections.Counter(ld(hdr_txt)) == collections.Counter(ld(HEADER)), (hdr_txt, HEADER)
state["table"] = [para(HEADER)]
rows = ys(0, 390, 560); i = 0
while i < len(rows):
    r = cells(0, rows[i][0])
    if i + 1 < len(rows):
        r2 = cells(0, rows[i + 1][0])
        if r[0].endswith("-") and not any(r2[1:]) and not r2[0].startswith("−"):      # a cell printed in two lines
            r[0] = join([r[0], r2[0]]); i += 1
    state["table"].append(para(" | ".join(r))); i += 1
h = ys(0, 575, 590); assert text_of(h[0][1]) == "II. Besonderheiten"; head(2, "II. Besonderheiten")
seq = []; blocks = []
prev = None
for k, segs in ys(0, 595, 690):
    txt = text_of(segs); seq.append(txt)
    if prev is None or k - prev > 18: blocks.append(["p", [txt]])
    else: blocks[-1][1].append(txt)
    prev = k
fn1 = ys(0, 695, 760); assert text_of(fn1[0][1]) == "1", fn1[0]
footnote1 = "Fussnote 1: " + join([text_of(s) for _, s in fn1[1:]])
for k, segs in ys(0, 780, 900): dropped.append(text_of(segs))

# ---------------------------------------------------------------- page 2
NUM = [(r"^(I|II|III|IV)\.$", 2), (r"^\d\.$", 3)]
first = True
for k, segs in L[1]:
    if k > 800: dropped.append(text_of(segs)); continue
    txt = text_of(segs); lvl = None
    if segs[0]["bold"]:
        for pat, lv in NUM:
            if re.match(pat, segs[0]["t"]): lvl = lv; break
    if lvl: blocks.append(["h", lvl, txt]); prev = None; first = False; continue
    seq.append(txt)
    if first and k < 100: blocks[-1][1].append(txt)            # the paragraph that runs over from page 1
    elif prev is None or k - prev > 18: blocks.append(["p", [txt]])
    else: blocks[-1][1].append(txt)
    if k >= 100: first = False
    prev = k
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
plain = C(ld((SP / "dl/nld-plain.txt").read_text(encoding="utf-8").replace("­", "")))
print("  second extraction (pdftotext):", sum(plain.values()), "| equal as counts:", plain == cnt_pdf)
if plain != cnt_pdf: print("  diff:", plain - cnt_pdf, cnt_pdf - plain)
run = "\n".join(l for l in "\n".join(out).split("\n\n") if re.match(r"^\[(\d+)\] ", l) and first_run <= int(re.match(r"^\[(\d+)\]", l).group(1)) <= last_run)
run = re.sub(r"^\[\d+\] ", "", run, flags=re.M)
print("  running text in order:", ld(" ".join(seq)) == ld(run), "| paragraphs", first_run, "to", last_run)
print("  hyphen joins:", len(joins)); print("  dropped:", dropped)
state["joins"] = joins; state["dropped"] = dropped; state["A_ld"] = sum(cnt_pdf.values()); state["A_drop_ld"] = sum(cnt_drop.values())

# ---------------------------------------------------------------- Part B: the page
hh = (SP / "dl/nld-page.html").read_text(encoding="utf-8", errors="replace")
assert "�" not in hh
upd = re.search(r"Aktualisiert am [^<]{0,40}", hh).group(0).strip()
hh = re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>", " ", hh, flags=re.S)
main = re.search(r"<main.*?</main>", hh, re.S).group(0)
out += ["---", "", "# Part B. The tax administration's page for the Netherlands (\"Niederlande\")", ""]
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
