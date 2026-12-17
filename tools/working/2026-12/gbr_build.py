"""Build the capture body for the federal sheet on the United Kingdom (status 1 January 2025) and the tax administration's page."""
import re, json, html, sys, collections
from pathlib import Path
sys.path.insert(0, "/tmp/claude-0/s/731405281177/scratchpad/scripts")
import pdfplumber
from gbr_lines import lines_of
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/gbr")
out = []; n = 0; state = {}
def para(text):
    global n; n += 1; out.extend([f"[{n}] {text}", ""]); return n
def head(level, text): out.extend(["#" * level + " " + text, ""])
def ld(s): return "".join(ch for ch in s if ch.isalnum())
joins = []
def join(parts):
    s = parts[0]
    for p in parts[1:]:
        last = s.split()[-1] if s.split() else ""
        if s.endswith("-"):
            if last.startswith("http"): s = s + p                      # inside a web address: hyphen kept as printed
            elif p[:1].islower() and not re.match(r"(und|oder)\b", p): joins.append((s[-16:], p[:14])); s = s[:-1] + p
            else: s = s + p
        else: s = s + " " + p
    return s
pdf = pdfplumber.open(SP / "dl/gbr.pdf")
L = [lines_of(pg) for pg in pdf.pages]
assert len(L) == 4
dropped = []
def text_of(segs): return " ".join(s["t"] for s in segs)

# ---------------------------------------------------------------- page 1
out += ["# Part A. The sheet \"Vereinigtes Königreich\", status 1 January 2025", ""]
p1 = L[0]
def ys(lo, hi): return [(k, segs) for k, segs in p1 if lo <= k < hi]
lh = ys(0, 100); assert len(lh) == 3
para("\n".join(text_of(s) for _, s in lh))
t = ys(150, 175); assert [text_of(s) for _, s in t] == ["1", "VEREINIGTES KÖNIGREICH"], t
state["title"] = para("VEREINIGTES KÖNIGREICH{1}")
st = ys(180, 200); assert len(st) == 1; state["status"] = para(text_of(st[0][1]))
ov = ys(215, 235); assert len(ov) == 1; state["overview"] = para(text_of(ov[0][1]))
h = ys(240, 260); assert text_of(h[0][1]) == "I. Ausmass der Entlastungen"; head(2, "I. Ausmass der Entlastungen")
hdr = ys(262, 290); assert len(hdr) == 2
hdr_txt = " ".join(text_of(s) for _, s in hdr)
header = "Art der Einkünfte | britische Steuer: Satz % | Entlastung durch Abkommen: von % | auf % | Formulare | Andere Abzüge | Bemerkungen unter Ziff."
assert collections.Counter(ld(hdr_txt)) == collections.Counter(ld(header)), (hdr_txt, header)
state["table"] = [para(header)]
COLS = [(0, 200), (200, 262), (262, 300), (300, 328), (328, 420), (420, 490), (490, 2000)]
def cells(k):
    cs = [c for c in pdf.pages[0].chars if abs(round(c["bottom"] * 2) / 2 - k) < 1.6]
    res = []
    for lo, hi in COLS:
        col = sorted([c for c in cs if lo <= c["x0"] < hi], key=lambda c: c["x0"])
        res.append(" ".join("".join(c["text"] for c in col).split()))
    x0 = min(c["x0"] for c in cs if c["text"].strip())
    return res, x0
rows = ys(295, 600)
i = 0
while i < len(rows):
    k = rows[i][0]; r, x0 = cells(k)
    if i + 1 < len(rows) and rows[i + 1][0] - k < 13 and not cells(rows[i + 1][0])[0][0].startswith("−") and r[0].endswith("-"):
        r2, _ = cells(rows[i + 1][0])
        r = [join([a, b]) if a and b else (a or b) for a, b in zip(r, r2)]; i += 1
    if x0 >= 94 and r[0].startswith("− "): r[0] = "− " + r[0]
    state["table"].append(para(" | ".join(r))); i += 1
h = ys(615, 630); assert text_of(h[0][1]) == "II. Besonderheiten"; head(2, "II. Besonderheiten")
h = ys(640, 655); assert text_of(h[0][1]) == "A. Dividenden"; head(3, "A. Dividenden")
it = ys(660, 690); assert len(it) == 2
para(join([text_of(it[0][1]), text_of(it[1][1])]))
fn = ys(705, 775); assert text_of(fn[0][1]) == "1", fn[0]
footnote = "Fussnote 1: " + join([text_of(s) for _, s in fn[1:]])
for k, segs in ys(780, 900): dropped.append(text_of(segs))

# ---------------------------------------------------------------- pages 2 to 4
seq = []          # running text lines in reading order, for the order check
blocks = []       # ["h", level, text] or ["p", [lines]]
for pi in (1, 2, 3):
    prev = None
    for k, segs in L[pi]:
        if k > 800: dropped.append(text_of(segs)); continue
        txt = text_of(segs)
        if segs[0]["bold"]:
            lvl = 2 if re.match(r"(I|II|III|IV|V)\. ", txt) else 3
            blocks.append(["h", lvl, txt]); prev = None; continue
        seq.append(txt)
        if prev is None or k - prev > 18: blocks.append(["p", [txt]])
        else: blocks[-1][1].append(txt)
        prev = k
first_run = n + 1
for b in blocks:
    if b[0] == "h": head(b[1], b[2])
    else: para(join(b[1]))
last_run = n
state["footnote"] = para(footnote)
state["A_last"] = n

# ---------------------------------------------------------------- checks, Part A
body_A = "\n".join(out[2:])
cap = re.sub(r"^\[\d+\] ", "", re.sub(r"^#+ ", "", body_A, flags=re.M), flags=re.M).replace("Fussnote 1: ", "1 ").replace("{1}", "1")
allchars = "".join(c["text"] for pg in pdf.pages for c in pg.chars)
C = collections.Counter
cnt_pdf, cnt_cap, cnt_drop = C(ld(allchars)), C(ld(cap)), C(ld(" ".join(dropped)))
print("Part A paragraphs 1 to", n, "| letters+digits capture", sum(cnt_cap.values()), "+ dropped", sum(cnt_drop.values()), "= PDF", sum(cnt_pdf.values()), "| equal as counts:", cnt_cap + cnt_drop == cnt_pdf)
plain = C(ld((SP / "dl/gbr-plain.txt").read_text(encoding="utf-8").replace("­", "")))
print("  second extraction (pdftotext):", sum(plain.values()), "| equal as counts:", plain == cnt_pdf)
run = "\n".join(l for l in out if re.match(rf"^\[(\d+)\] ", l) and first_run <= int(re.match(r"^\[(\d+)\]", l).group(1)) <= last_run)
run = re.sub(r"^\[\d+\] ", "", run, flags=re.M)
print("  running text of pages 2 to 4 in order:", ld(" ".join(seq)) == ld(run), "| paragraphs", first_run, "to", last_run)
print("  hyphen joins:", len(joins)); print("  dropped:", dropped)
state["joins"] = joins; state["dropped"] = dropped; state["A_ld"] = sum(cnt_pdf.values()); state["A_drop_ld"] = sum(cnt_drop.values())

# ---------------------------------------------------------------- Part B: the page
hh = (SP / "dl/gbr-page.html").read_text(encoding="utf-8", errors="replace")
assert "�" not in hh
upd = re.search(r"Aktualisiert am [^<]{0,40}", hh).group(0).strip()
hh = re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>", " ", hh, flags=re.S)
main = re.search(r"<main.*?</main>", hh, re.S).group(0)
out += ["---", "", "# Part B. The tax administration's page for the United Kingdom (\"Vereinigtes Königreich\")", ""]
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
