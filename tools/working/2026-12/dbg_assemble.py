"""Write the raw capture and the queued stub for the Direct Federal Tax Act."""
import re, subprocess, sys
from pathlib import Path

REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad")
SLUG = "swiss-direct-federal-tax-act-2026"
B = "https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/1991/1184_1184_1184"
body = (SP / "dbg/v2026/body.md").read_text(encoding="utf-8").rstrip("\n")
last = max(int(m) for m in re.findall(r"^\[(\d+)\] ", body, flags=re.M))
assert last == 974, last

def extract(version, *arts):
    r = subprocess.run([sys.executable, "-I", str(SP / "scripts/fedlex_extract.py"), str(SP / f"dbg/{version}/body.md"), *arts],
                       capture_output=True, text=True, check=True)
    return r.stdout.rstrip("\n")

counter = last
def renumber(text):
    global counter
    def rep(m):
        global counter
        counter += 1
        return f"[{counter}] "
    return re.sub(r"(?m)^\[\d+\] ", rep, text)

b28 = extract("v2028", "Art. 31", "Art. 205i")
assert b28.count("###### ") == 2, b28.count("###### ")
b29 = extract("v2029", "Art. 21", "Art. 32", "Art. 32a", "Art. 33", "Art. 33a", "Art. 205g")
assert b29.count("###### ") == 6, [l for l in b29.split("\n") if l.startswith("######")]
part_b = renumber(b28); first_b, last_b = last + 1, counter
part_c = renumber(b29); first_c, last_c = last_b + 1, counter

header = f"""# Raw capture: Swiss Federal Act on Direct Federal Tax, "Bundesgesetz über die direkte Bundessteuer (DBG)", SR 642.11, version of 2 September 2026, with articles of the versions published for 1 January 2028 and 1 January 2029

- Document: Bundesgesetz über die direkte Bundessteuer (DBG) vom 14. Dezember 1990, number 642.11 in the classified compilation of federal law (SR), consolidated version "Stand am 2. September 2026", in German, 112 pages as a PDF.
- Published on Fedlex, the publication platform for Swiss federal law. Identifier of the act there: https://fedlex.data.admin.ch/eli/cc/1991/1184_1184_1184 .
- Which version: Fedlex's data service (https://fedlex.data.admin.ch/sparqlendpoint) was asked on the retrieval date for the consolidated versions of this act. It listed, newest first, versions dated 1 January 2029, 1 January 2028, 1 January 2027, 2 September 2026, 1 January 2026 and older ones. The version of 2 September 2026 is the newest whose date had passed on the retrieval date. The three later ones are texts published ahead of their date; nothing that is only in them was in force on the retrieval date.
- Part A, the version of 2 September 2026, whole. Text source: {B}/20260902/de/html/fedlex-data-admin-ch-eli-cc-1991-1184_1184_1184-20260902-de-html-1.html (534,156 bytes, sha256 eee5407ae174f1ff381e757c2166952fe85bec52caa97e4e8ad15a432d182b69). The same version as a PDF: {B}/20260902/de/pdf-a/fedlex-data-admin-ch-eli-cc-1991-1184_1184_1184-20260902-de-pdf-a.pdf (Drive file id 1c35n2F3MYkmKN50gK7nsVVZySUeBt7dY, 1,111,599 bytes, sha256 70f2e1afb6821bcf5cdaf7ec10185ec9e3cfa4d574b61d8bc138eb47c6efacd8).
- Part B, two articles of the version published for 1 January 2028, Art. 31 and Art. 205i. Text source: {B}/20280101/de/html/fedlex-data-admin-ch-eli-cc-1991-1184_1184_1184-20280101-de-html.html (533,784 bytes, sha256 cb0ee7d9a985118ada9407d01f872a030124063dd767e9af29b3ded857c11ded). As a PDF: {B}/20280101/de/pdf-a/fedlex-data-admin-ch-eli-cc-1991-1184_1184_1184-20280101-de-pdf-a.pdf (Drive file id 1ssWssbLwZOyGOnHCpKBcyKyMur2meH3n, 1,109,882 bytes, sha256 1685b9e06fcfd5f1ad7cf77110e860d9b9c4347989bdd809c46eb8f8769c9c3e).
- Part C, six articles of the version published for 1 January 2029, Art. 21, 32, 32a, 33, 33a and 205g. Text source: {B}/20290101/de/html/fedlex-data-admin-ch-eli-cc-1991-1184_1184_1184-20290101-de-html-7.html (538,603 bytes, sha256 6d791befe8af52e6d3e1c85c84efbdd4971126c75164ea133b2aab88008158fa). As a PDF: {B}/20290101/de/pdf-a/fedlex-data-admin-ch-eli-cc-1991-1184_1184_1184-20290101-de-pdf-a-6.pdf (Drive file id 1o1ImS_EmH_4i1eAu1Cgn48X6yqiTEdxg, 1,116,792 bytes, sha256 97a8f8b28e848202b082cb8bd68b21047ff63943bd8c433c7269a43e749873cc).
- Retrieved: 2026-12-09
- How the four versions differ, found at capture by comparing the article texts without their footnotes. From 2 September 2026 to 1 January 2027: franc amounts in Art. 14, 24, 33 and 36, and a new paragraph 1bis in Art. 104a. From 2027 to 2028: Art. 6, 31, 52 and 67, and the new Art. 205i and 207c. From 2028 to 2029: Art. 14, 21, 25, 32, 33, 118a and 119, the new Art. 32a, 33a and 205g, and Art. 33a renumbered 33b. The version of 1 January 2027 is not captured.
- Method: the web versions (HTML) were downloaded from fedlex.data.admin.ch and converted by a script. Links, the icons beside them and the page's layout placeholders were dropped; runs of spaces were made one space. Check, for each of the three versions used: the letters and the digits of the converted text, in order, are the same as those of the web version's text, leaving aside the numbers in square brackets, the word "Fussnote" and the capture notes added here (version of 2 September 2026: 180,671 letters and 14,012 digits).
- Reading aid: the numbers in square brackets were added at capture and are not in the original: 1 to {last} in Part A, {first_b} to {last_b} in Part B, {first_c} to {last_c} in Part C. Each paragraph of an article (Absatz) has one, and the lettered and numbered items of a list stand as lines under the paragraph they belong to. A citation should name the article as well, which is the act's own way of pointing to a place.
- The paragraph number that the original prints as a superscript at the start of a paragraph is shown as a superscript digit (¹); a number such as "1bis" stays as printed. A footnote call is shown as a number in curly brackets ({{12}}). The footnotes, which the web version sets under each article, follow the article here, each as a numbered paragraph that begins "Fussnote" and the footnote's own number. Most footnotes give the history of a provision: which act inserted, changed or repealed it, and from when.
- A provision shown as "…" or "..." is no longer in the text. Its footnote says why: in most cases a repeal, with the repealing act and the date.
- Tables: the two tariff tables of Art. 36 stand under their paragraph, one line for each row, with the cells between upright strokes.
- Formulas: Art. 22 paragraph 3 prints two formulas as images. They are not captured; a capture note marks each place.
- Headings: the act's own headings are kept. An article's heading is the line that begins "Art.".
- Not captured: the French and Italian versions; the versions of other dates, apart from the articles in Parts B and C. Fedlex's data service lists files for these versions in German, French and Italian and none in English.
- Language: the text is German and is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above. Capture notes are in square brackets and begin "Capture note".

---

# Part A. Bundesgesetz über die direkte Bundessteuer (DBG), Stand am 2. September 2026

"""

mid_b = f"""

---

# Part B. Two articles of the version published for 1 January 2028 (Stand am 1. Januar 2028)

[Capture note: not in force on the retrieval date. The paragraph numbers {first_b} to {last_b} continue those of Part A; the footnote numbers are those of the 2028 version.]

"""
mid_c = f"""

---

# Part C. Six articles of the version published for 1 January 2029 (Stand am 1. Januar 2029)

[Capture note: not in force on the retrieval date. The paragraph numbers {first_c} to {last_c} continue those of Part B; the footnote numbers are those of the 2029 version.]

"""
raw = REPO / f"raw/filings/{SLUG}-raw.md"
raw.write_text(header + body + mid_b + part_b + mid_c + part_c + "\n", encoding="utf-8")
print("raw written", raw.stat().st_size, "bytes;", len(body.split()), "words in Part A; B", first_b, last_b, "C", first_c, last_c)

stub = f"""---
type: source
title: "Swiss Federal Act on Direct Federal Tax (DBG, SR 642.11), version of 2 September 2026"
aliases: []
kind: filing
authors: ["Bundesversammlung der Schweizerischen Eidgenossenschaft"]
publisher: "Fedlex, the publication platform for Swiss federal law"
published: 2026-09-02
url: {B}/20260902/de/html/fedlex-data-admin-ch-eli-cc-1991-1184_1184_1184-20260902-de-html-1.html
drive_id: [1c35n2F3MYkmKN50gK7nsVVZySUeBt7dY, 1ssWssbLwZOyGOnHCpKBcyKyMur2meH3n, 1o1ImS_EmH_4i1eAu1Cgn48X6yqiTEdxg]
raw: raw/filings/{SLUG}-raw.md
status: queued
tier:
ingested:
tags: [switzerland, tax, income-tax, queued]
created: 2026-12-09
updated: 2026-12-09
---

# Swiss Federal Act on Direct Federal Tax (DBG, SR 642.11), version of 2 September 2026

Queued, not yet filed. The Bundesgesetz über die direkte Bundessteuer of 14 December 1990 in its consolidated version of 2 September 2026, the version in force on 9 December 2026: 240 articles in German, 112 pages as a PDF. The date in the frontmatter is the date of that version. The text is captured in [[{SLUG}-raw]], about {len(body.split()):,} words in {last} paragraphs numbered at capture. Fedlex already publishes versions for 2027, 2028 and 2029; eight articles of the 2028 and 2029 versions that change rules the wiki cites are added as paragraphs {first_b} to {last_c}. The three PDFs are in the Drive folder. It was read for the articles on income from securities; the parts on companies, on tax withheld at source, on procedure and on penalties were read only where they touch that subject. The takeaways note is with the owner.
"""
(REPO / f"wiki/sources/{SLUG}.md").write_text(stub, encoding="utf-8")
print("stub written")
