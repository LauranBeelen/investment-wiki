"""Build the numbered capture body for the federal sheet on Germany (Part A), the leaflet R-D-M it points to (Part B)
and the tax administration's page for Germany (Part C). Reads only data files; run with python3 -I."""
import re, html, json
from collections import Counter
from pathlib import Path
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/deu")
out = []; n = 0; state = {}
def para(text):
    global n
    n += 1; out.append(f"[{n}] {text}"); out.append(""); return n
def head(level, text):
    out.append("#" * level + " " + text); out.append("")
def ld(s): return "".join(ch for ch in s if ch.isalnum())
joins = []
def join(parts, url_keep=False):
    s = ""
    for p in parts:
        p = re.sub(r"\s+", " ", p.strip())
        if not s: s = p; continue
        if s.endswith("­"): joins.append((s[-14:], p[:14])); s = s[:-1] + p
        elif s.endswith("-") and url_keep and "/" in s.split(" ")[-1]: s = s + p
        elif s.endswith("-") and re.match(r"(und|oder) ", p): s = s + " " + p
        elif s.endswith("-") and p[:1].islower(): joins.append((s[-14:], p[:14])); s = s[:-1] + p
        elif s.endswith("-"): s = s + p
        else: s = s + " " + p
    return s

# ================================================================ Part A: the sheet
layout = (SP / "dl/deu.txt").read_text(encoding="utf-8")
assert layout.count("\f") == 1
lines = [l.rstrip() for l in layout.replace("\f", "").split("\n")]
def blocks(ls):
    cur = []
    for l in ls:
        if l.strip() == "":
            if cur: yield cur; cur = []
        else: cur.append(l)
    if cur: yield cur
bl = [[x.strip() for x in b] for b in blocks(lines)]
droppedA = []
assert bl[0] == ["Eidgenössisches Finanzdepartement EFD", "Staatssekretariat für internationale Finanzfragen SIF", "Sektion Bilaterale Steuerfragen und Doppelbesteuerung"]
out += ["# Part A. The sheet \"Bundesrepublik Deutschland\", status 1 December 2023", ""]
n += 1; out.append(f"[{n}] " + bl[0][0]); out += bl[0][1:]; out.append("")
assert bl[1] == ["BUNDESREPUBLIK DEUTSCHLAND1"]; state["A_title"] = para("BUNDESREPUBLIK DEUTSCHLAND{1}")
assert bl[2] == ["(Stand 1.12.2023)"]; state["A_status"] = para(bl[2][0])
assert bl[3] == ["Inhalt"]; head(2, "Inhalt")
n += 1; first = True
for l in bl[4]:
    m = re.match(r"^(.*?)\s{2,}(\d+)$", l)
    out.append((f"[{n}] " if first else "") + "- " + (f"{m.group(1)} | {m.group(2)}" if m else l)); first = False
out.append(""); state["A_contents"] = n; assert len(bl[4]) == 3
i = 5
fn = None
while i < len(bl):
    b = bl[i]
    m = re.match(r"^(I|II|III)\.\s{2,}(.+)$", b[0])
    if m and len(b) == 1: head(2, f"{m.group(1)}. {m.group(2)}"); i += 1; continue
    if b[0].startswith("1 Die Daten und Informationen"):
        fn = para("Fussnote 1: " + join([b[0][2:]] + b[1:])); i += 1; continue
    if b == ["Staatssekretariat für internationale Finanzfragen SIF", "www.sif.admin.ch"]: droppedA += b; i += 1; continue
    if b == ["047 \\ COO"]: droppedA += b; i += 1; continue
    if b[0].startswith("Vgl. Ausführungen zur Steueranrechnung"):
        assert len(b) == 2
        for l in b: para(l)
        i += 1; continue
    para(join(b, url_keep=True)); i += 1
assert fn and len(droppedA) == 3
state["A_fn"] = fn; state["A_last"] = n
srcA = ld("\n".join(lines).replace("­", ""))
capA = "\n".join(out[2:])
capA_ld = ld(re.sub(r"^\[\d+\] ", "", re.sub(r"^#+ ", "", capA, flags=re.M), flags=re.M).replace("Fussnote 1: ", "1").replace("{1}", "1").replace("­", ""))
dropA_ld = ld(" ".join(droppedA))
# the sheet's footnote and page foot come after the text, so the order holds once the dropped foot is cut from the end
print("Part A paragraphs 1 to", n, "| letters+digits source", len(srcA), "capture", len(capA_ld), "dropped", len(dropA_ld), "| same in order:", srcA == capA_ld + dropA_ld)
plainA = ld((SP / "dl/deu-plain.txt").read_text(encoding="utf-8").replace("­", ""))
print("  second extraction:", len(plainA), "| equal as counts:", Counter(plainA) == Counter(capA_ld + dropA_ld))
state["A_ld"] = len(srcA)

# ================================================================ Part B: the leaflet R-D-M
t = (SP / "work/rdm-bbox.html").read_text(encoding="utf-8")
pages = re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', t, flags=re.S)
assert len(pages) == 4
def page_lines(body):
    ls = []
    for m in re.finditer(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>', body, flags=re.S):
        x0, y0, x1, y1 = map(float, m.groups()[:4])
        words = [html.unescape(w) for w in re.findall(r'<word [^>]*>(.*?)</word>', m.group(5), flags=re.S)]
        txt = re.sub(r"[\x00-\x08\x0b-\x1f]", "", " ".join(words).replace("\t", " ")).strip()
        ls.append(dict(x0=x0, y0=y0, x1=x1, y1=y1, text=re.sub(r"\s+", " ", txt)))
    return ls
P = [page_lines(b) for _, _, b in pages]
out += ["---", "", "# Part B. The leaflet \"Merkblatt über die Steuerentlastungen für deutsche Dividenden, Zinsen und Lizenzgebühren\" (R-D-M), version of February 2024", ""]
firstB = n + 1
droppedB = []; seqB = []
p1 = P[0]
def pick(pi, cond): return sorted([l for l in P[pi] if cond(l)], key=lambda l: (round(l["y0"]), l["x0"]))
lh_l = pick(0, lambda l: l["y0"] < 90 and l["x0"] < 190)
lh_r = pick(0, lambda l: l["y0"] < 90 and 190 <= l["x0"] < 400)
tr = pick(0, lambda l: l["y0"] < 90 and l["x0"] >= 400)
assert [l["text"] for l in lh_l] == ["Schweizerische Eidgenossenschaft", "Confédération suisse", "Confederazione Svizzera", "Confederaziun svizra"]
assert [l["text"] for l in lh_r] == ["Eidgenössisches Finanzdepartement EFD", "Eidgenössische Steuerverwaltung ESTV"]
assert [l["text"] for l in tr] == ["Schweizerisch-deutsches", "Doppelbesteuerungsabkommen"]
n += 1
out.append(f"[{n}] Schweizerische Eidgenossenschaft / Confédération suisse / Confederazione Svizzera / Confederaziun svizra")
out.append("Eidgenössisches Finanzdepartement EFD"); out.append("Eidgenössische Steuerverwaltung ESTV"); out.append("")
state["B_letterhead"] = n
state["B_series"] = para("Schweizerisch-deutsches Doppelbesteuerungsabkommen")
ti = pick(0, lambda l: 135 < l["y0"] < 170)
assert [l["text"] for l in ti] == ["Merkblatt über die Steuerentlastungen", "für deutsche Dividenden, Zinsen und Lizenzgebühren"]
state["B_title"] = para("Merkblatt über die Steuerentlastungen für deutsche Dividenden, Zinsen und Lizenzgebühren")
seqB += [l["text"] for l in lh_l + lh_r + tr + ti]

H2 = ["A. Allgemeines", "B. Abkommensberechtigung", "C. Entlastung von der deutschen Steuer auf Dividenden, Zinsen und Lizenzgebühren", "D. Entlastung von schweizerischen Steuern"]
H3 = ["I. Ausmass der Entlastung", "II. Anmerkungen", "III. Verfahren", "I. Steueranrechnung", "II. Schweizerische Vermögensteuern"]
H4 = ["1. Ansässigkeit und Nutzungsrecht im allgemeinen", "2. Sonderbestimmungen für natürliche Personen", "3. Sonderbestimmungen für juristische Personen",
      "4. Kollektiv- und Kommanditgesellschaften", "1. Allgemeines", "2. Antragsformulare", "3. Einreichung und Weiterleitung der Formulare", "4. Frist", "5. Belege",
      "6. Entscheidung des deutschen Bundeszentralamts für Steuern und Rechtsmittel"]
found = []
# the bands of each page, read left column first: (page, ymin, ymax, split x)
BANDS = [(0, 175, 300, 300), (0, 300, 790, 300), (1, 0, 300, 300), (1, 300, 360, 1000), (2, 0, 790, 300), (3, 0, 790, 300)]
body = []   # [kind, [lines]] with kind "p" or "h"
def feed(ls):
    prev = None; first = True
    for l in ls:
        gap = None if prev is None else l["y0"] - prev["y0"]
        if prev is not None and abs(gap) < 3:      # a second piece on the same line
            body[-1][1][-1] = body[-1][1][-1] + " " + l["text"]; seqB.append(l["text"]); continue
        if first:
            last = body[-1] if body else None
            new = not (last and last[0] == "p" and not re.search(r"[.:;?)]$|^www\.\S+$", join(last[1]).rstrip()))
        else:
            new = gap > 13
        if first and not new: print("JOIN ACROSS BREAK:", join(last[1])[-60:], "<<>>", l["text"][:50])
        if new: body.append(["p", [l["text"]]])
        else: body[-1][1].append(l["text"])
        seqB.append(l["text"]); prev = l; first = False
for (pi, y0, y1, split) in BANDS:
    for lo, hi in ((0, split), (split, 2000)):
        ls = pick(pi, lambda l: y0 <= l["y0"] < y1 and lo <= l["x0"] < hi)
        if ls: feed(ls)
    if (pi, y0) == (1, 300): body.append(["table", []])
for pi in range(4):
    for l in P[pi]:
        if l["y0"] >= 790:
            assert l["text"] in ("605.030.45d", "R-D-M (2.24)"), l
            droppedB.append(l["text"])
# the table on page 2
T = pick(1, lambda l: l["y0"] >= 360)
COLS = [(0, 360), (360, 425), (425, 485), (485, 2000)]
def cell(ya, yb, k):
    ls = [l for l in T if ya - 3 <= l["y0"] <= yb + 3 and COLS[k][0] <= l["x0"] < COLS[k][1]]
    for l in ls: l["used"] = True
    s = " ".join(l["text"] for l in sorted(ls, key=lambda l: (round(l["y0"]), l["x0"])))
    s = re.sub(r"^(25|15) 3$", r"\1{3}", s)
    s = s.replace("Dividenden 1, 2", "Dividenden{1, 2}").replace("(aktienähnliche) 4", "(aktienähnliche){4}").replace("(obligationenähnliche) 4", "(obligationenähnliche){4}")
    return s
ROWS = [(368.3, 401.3), (416.0, 416.1), (430.8, 430.8), (445.6, 445.6), (460.3, 460.3), (475.1, 475.1), (504.5, 504.5), (519.3, 530.3), (545.1, 545.1), (574.5, 574.6)]
table = [[cell(a, b, k) for k in range(4)] for a, b in ROWS]
assert all(l.get("used") for l in T), [l for l in T if not l.get("used")]
assert table[0] == ["Art der Erträge", "Satz der deutschen Steuer %", "Entlastung durch Abkommen %", "Verbleibende deutsche Steuer %"], table[0]
marks = sum(c.count("{") for r in table for c in r); assert marks == 8, marks

state["B_table"] = []
for kind, ls in body:
    if kind == "table":
        for r in table: state["B_table"].append(para(" | ".join(r)))
        continue
    s = join(ls).replace("­", "")
    if s in H2: head(2, s); found.append(s)
    elif s in H3: head(3, s); found.append(s)
    elif s in H4: head(4, s); found.append(s)
    else: para(s)
assert sorted(found) == sorted(H2 + H3 + H4), sorted(set(H2 + H3 + H4) - set(found))
state["B"] = [firstB, n]
capB = "\n".join(out[out.index("# Part B. The leaflet \"Merkblatt über die Steuerentlastungen für deutsche Dividenden, Zinsen und Lizenzgebühren\" (R-D-M), version of February 2024"):][1:])
capB_txt = re.sub(r"^\[\d+\] ", "", re.sub(r"^#+ ", "", capB, flags=re.M), flags=re.M)
capB_ld = Counter(ld(re.sub(r"\{([\d, ]+)\}", r"\1", capB_txt)))
bboxB = Counter(ld(" ".join(l["text"] for pg in P for l in pg).replace("­", "")))
dropB = Counter(ld(" ".join(droppedB)))
print("Part B paragraphs", firstB, "to", n, "| letters+digits capture", sum(capB_ld.values()), "+ dropped", sum(dropB.values()), "= PDF lines", sum(bboxB.values()), "| equal as counts:", capB_ld + dropB == bboxB)
if capB_ld + dropB != bboxB:
    d = capB_ld + dropB; d.subtract(bboxB); print({k: v for k, v in d.items() if v})
plainB = Counter(ld((SP / "dl/rdm-plain.txt").read_text(encoding="utf-8").replace("­", "")))
print("  second extraction:", sum(plainB.values()), "| equal as counts:", plainB == capB_ld + dropB)
if plainB != capB_ld + dropB:
    d = Counter(plainB); d.subtract(capB_ld + dropB); print({k: v for k, v in d.items() if v})
# in order, without the table: the lines read band by band and column by column
tab_at = [i for i, o in enumerate(out) if o.startswith(f"[{state['B_table'][0]}] ")][0]
tab_end = [i for i, o in enumerate(out) if o.startswith(f"[{state['B_table'][-1]}] ")][0]
startB = out.index("# Part B. The leaflet \"Merkblatt über die Steuerentlastungen für deutsche Dividenden, Zinsen und Lizenzgebühren\" (R-D-M), version of February 2024") + 1
no_table = out[startB:tab_at] + out[tab_end + 1:]
nt = re.sub(r"^\[\d+\] ", "", re.sub(r"^#+ ", "", "\n".join(no_table), flags=re.M), flags=re.M).replace(" / ", " ")
print("  text outside the table in order:", ld(" ".join(seqB).replace("­", "")) == ld(nt))
state["B_ld"] = sum(bboxB.values()); state["B_dropped"] = droppedB
print("  hyphen joins:", len(joins))

# ================================================================ Part C: the tax administration's page for Germany
h = (SP / "dl/deu-page.html").read_text(encoding="utf-8", errors="replace")
upd = re.search(r"Aktualisiert am [^<]{0,40}", h).group(0).strip()
h = re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>", " ", h, flags=re.S)
main = re.search(r"<main.*?</main>", h, re.S).group(0)
out += ["---", "", "# Part C. The tax administration's page for Germany (\"Deutschland\")", ""]
firstC = n + 1
SKIP = {"Formular als Drucksache bestellen", "Snapform Viewer"}
skipped = []
for m in re.finditer(r"<(h1|h2|h3|h4|p|li)\b[^>]*>(.*?)</\1>", main, re.S):
    tag, inner = m.group(1), m.group(2)
    txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", inner))).strip()
    if not txt: continue
    if tag == "h2" and txt == "Inhaltsverzeichnis": break
    if tag == "h1": state["h1"] = txt; continue
    if txt in SKIP: skipped.append(txt); continue
    if tag in ("h2", "h3", "h4"): head({"h2": 2, "h3": 3, "h4": 4}[tag], txt)
    else: para(txt)
state["C"] = [firstC, n, upd]; state["skipped_C"] = skipped
print("Part C paragraphs", firstC, "to", n, "|", upd, "| h1:", state.get("h1"), "| skipped", len(skipped))
(SP / "work/body.md").write_text("\n".join(out).rstrip("\n") + "\n", encoding="utf-8")
state["last"] = n; state["A_dropped"] = droppedA
(SP / "work/meta.json").write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
