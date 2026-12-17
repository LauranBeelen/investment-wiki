"""Write the raw capture and the queued stub for the federal sheet on the United Kingdom, and the queue entries."""
import re, json, hashlib
from pathlib import Path
REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/gbr")
SLUG = "sif-uk-treaty-effects-2025"
body = (SP / "work/body.md").read_text(encoding="utf-8").rstrip("\n")
m = json.loads((SP / "work/meta.json").read_text(encoding="utf-8"))
nums = [int(x) for x in re.findall(r"^\[(\d+)\] ", body, flags=re.M)]
assert nums == list(range(1, 145)) and m["A_last"] == 47 and m["B"][:2] == [48, 144] and m["table"] == list(range(5, 23)) and m["run"] == [24, 46] and m["footnote"] == 47
assert m["A_ld"] == 9955 and m["A_drop_ld"] == 92 and len(m["joins"]) == 29
def info(p):
    b = p.read_bytes(); return f"{len(b):,} bytes, sha256 {hashlib.sha256(b).hexdigest()}"
PDF = "https://www.estv.admin.ch/dam/de/sd-web/jA0SSSPNGUHl/int-laender-grossbritannien-de.pdf"
PAGE = "https://www.estv.admin.ch/de/vereinigtes-koenigreich"
DRIVE = "1kH2LXU4VSRzlIdQ2gIlLIKv30FcNiE73"
ia = info(SP / "dl/gbr.pdf"); assert ia.startswith("214,132 bytes, sha256 bac37f3b")
assert re.search(r"^\[132\] Grossbritannien PDF 214\.13 kB 7\. April 2025$", body, flags=re.M)
assert m["skipped_B"] == ["Formular als Drucksache bestellen"] * 3 + ["Snapform Viewer"]
for k, s in ((24, "(Real Investment Trusts = REITs)"), (30, "hat der HMRC auf ihrer Website"), (31, "“Double Taxation: UK-Switzerland” “ unter:"), (31, "united-kingdomswitzerland"), (33, "an die Eidgenössischen Steuerverwaltung weiter"), (36, "an der ESTV gerichtet"), (37, "real-estate-invest-ment-trusts"), (40, "publica-tions"), (42, "Antragsstellenden"), (43, "to-re-ceive"), (45, "Antragsstellenden"), (46, "fachinformatio-nen")):
    assert s in re.search(rf"^\[{k}\] (.*)$", body, flags=re.M).group(1), (k, s)
words = len(body.split())

header = f"""# Raw capture: "Vereinigtes Königreich", federal sheet on the effects of the double taxation agreement with the United Kingdom, status 1 January 2025, with the Federal Tax Administration's web page for the United Kingdom

- Part A, the sheet: "VEREINIGTES KÖNIGREICH", "Stand: 1. Januar 2025", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 4 pages as a PDF. File: {PDF} (Drive file id {DRIVE}, {ia}). The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerungsabkommen - Vereinigtes Königreich", the author "Staatssekretariat für internationale Finanzfragen SIF" and a creation date of 7 April 2025.
- Part B, the page that lists it: {PAGE} ({info(SP / "dl/gbr-page.html")}; the page says "{m["B"][2]}"). It lists the sheet under "VI. Übersicht über die Auswirkungen des Abkommens" as "Grossbritannien" with the date 7 April 2025 (paragraph 132).
- Retrieved: 2026-12-10, both parts.
- Method, Part A: the characters of the PDF were taken with their positions (the Python library pdfplumber) and put into lines and numbered paragraphs by a script. The usual text extraction of this file (`pdftotext`) puts spaces inside words where the print only has a little more room between two letters, most often after an f, as in "Verf ahren" for "Verfahren". Here a space stands only where the file itself has a space character. Lines at the normal line spacing are one paragraph; a larger space starts a new one. A word divided at the end of a line is joined again (29 times); the hyphen is kept where the next line begins with a capital letter, as in "UK-Switzerland".
- Web addresses: an address that runs over the end of a line is joined, and a hyphen at the end of the line is kept as printed, because the print does not show whether it belongs to the address. That gives "publica-tions" in paragraph 40, "invest-ment" in paragraph 37, "re-ceive" in paragraph 43 and "fachinformatio-nen" in paragraph 46, where the hyphen probably only divides a word, and "si-1978-number", "form-uk-reit", "form-dt-company" and "in-the-uk" in paragraphs 31, 37 and 40, where it probably belongs to the address. The addresses were not opened.
- Headings: the headings with Roman numbers are given as headings of the second level and those with capital letters as the third. Headings carry no paragraph number. The line "Übersicht über die Auswirkungen des Abkommens", which is printed as a title above section I, is paragraph 4. Numbered items keep their number at the start of the paragraph.
- The table (page 1, paragraphs 5 to 22) has seven columns: kind of income; British tax, rate in percent; relief by the agreement from, in percent; to, in percent; forms; other deductions; remarks under number. Each row is one numbered paragraph with the cells between upright strokes; a cell that is empty in the print is empty here. The heading is printed in two lines: "britische Steuer" stands above "Satz %", and "Entlastung durch Abkommen" above the four columns from "von %" to "Andere Abzüge"; here each of the two is put before the first column it stands above, with a colon. The rows "Dividenden" and "Zinsen" are headings of the rows under them. A row that the print sets in by a second step, under "aus UK-REIT" and under the rule for interest, begins with two dashes here. The row of paragraph 22 is printed in two lines. The word "Keine" in that row stands in the column "von %". The hyphens and dashes in the cells are as printed.
- Check, Part A: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's characters less what is listed as dropped (9,955 letters and digits, 92 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. The running text of pages 2 to 4 (paragraphs 24 to 46) is also in the same order as the lines of the PDF. A second extraction, by `pdftotext` without options, has the same letters and digits, counted character by character. The table was compared by eye with an image of page 1.
- The footnote: the title carries a footnote call, shown here as {{1}}. The footnote stands at the foot of page 1 and here as paragraph 47, the last of Part A, beginning "Fussnote 1:".
- Dropped, Part A: at the foot of page 1 the office's name and "www.sif.admin.ch"; on every page the file mark "047 \\ COO", and on pages 2 to 4 the page numbers "2/4", "3/4" and "4/4". The federal logo is an image and is not captured. Bold and italic type, the wide spacing of the title's letters and underlining are not kept; in paragraph 23 the print underlines "Dividenden" and "keiner Quellensteuer".
- Left as printed: "(Real Investment Trusts = REITs)" in paragraph 24; "hat der HMRC auf ihrer Website" in paragraph 30; the stray quotation mark in "“Double Taxation: UK-Switzerland” “ unter:" and "united-kingdomswitzerland" in the address in paragraph 31; "an die Eidgenössischen Steuerverwaltung" in paragraph 33; "an der ESTV gerichtet" in paragraph 36; "Antragsstellenden" in paragraphs 42 and 45; "DT Company /DTTP 1" in paragraph 15 beside "DTTP1" in the text. The table's remarks column points to numbers "II, A1", "II, A2" and "II, A3" (paragraphs 6, 8 and 9), and section II A has two numbered items (paragraphs 23 and 24).
- Method, Part B: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so are three lines that read "Formular als Drucksache bestellen" and one that reads "Snapform Viewer". The page's heading itself, "Vereinigtes Königreich", is not given a number. In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows. An entry for a file ends with the file's type, size and date as the page shows them.
- Reading aid: the numbers in square brackets were added at capture and are not in the originals. Part A: 1 to 4 the letterhead, title, status and the title of the overview, 5 to 22 the table of section I, 23 to 28 section II (dividends 23 and 24, interest 25, public pensions 26, trusts 27, other income 28), 29 to 45 section III on the procedure (general 29 and 30, the forms DT Individual and DT Company 31 to 33, DTTP1 34 to 36, the UK-REIT forms 37 to 39, R43 40 to 42, R105 43 to 45), 46 section IV on the credit, 47 the footnote. Part B: 48 to 144, with the sheet at 132 and the forms at 133 to 144.
- Not captured: the agreement of 8 December 1977 and its protocols; the mutual agreements, the ordinance and the forms that Part B lists; the British tax authority's forms and pages that the sheet names; versions in other languages, which were not looked for.
- Language: the text is German, with English names of forms and documents, and is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

"""
raw = REPO / f"raw/filings/{SLUG}-raw.md"
assert not raw.exists()
raw.write_text(header + body + "\n", encoding="utf-8")
print("raw written", raw.stat().st_size, "bytes;", words, "words")

title = "Vereinigtes Königreich: effects of the tax agreement with the United Kingdom, overview by the State Secretariat for International Finance, status 1 January 2025"
stub = f"""---
type: source
title: "{title}"
aliases: []
kind: filing
authors: ["Staatssekretariat für internationale Finanzfragen SIF"]
publisher: "Swiss Federal Tax Administration (ESTV) website"
published: 2025-01-01
url: {PDF}
drive_id: {DRIVE}
raw: raw/filings/{SLUG}-raw.md
status: queued
tier:
ingested:
tags: [switzerland, united-kingdom, tax, withholding-tax, tax-treaties, dividends, queued]
created: 2026-12-10
updated: 2026-12-10
---

# {title}

Queued, not yet filed. The State Secretariat for International Finance's sheet on the double taxation agreement with the United Kingdom, status 1 January 2025: four pages in German with a table of British taxes at source and the relief the agreement gives, remarks on dividends, property companies, interest and trusts, and the forms and procedure. The date in the frontmatter is the sheet's status. Its text is captured in [[{SLUG}-raw]] together with the tax administration's page for the United Kingdom, about {round(words, -2):,} words in 144 paragraphs numbered at capture. The PDF is in the Drive folder. It was read for the gap on [[withholding-tax]] about what the United Kingdom deducts from a Swiss resident's dividends. Read in full; the takeaways note is with the owner.
"""
sp = REPO / f"wiki/sources/{SLUG}.md"
assert not sp.exists()
sp.write_text(stub, encoding="utf-8")

def edit(path, old, new):
    p = REPO / path; t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (path, old[:60], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8")
anchor = "- [[nischa-how-to-invest-for-beginners]]: Nischa Shah's beginner guide, October 2026.\n"
edit("wiki/index.md", anchor, anchor + f"- [[{SLUG}]]: the federal sheet on the tax agreement with the United Kingdom, status 1 January 2025, with the tax administration's page for the United Kingdom, in German. Read; waiting for the owner's reply to the takeaways note.\n")
edit("wiki/overview.md", "Another 5 videos are captured and queued.", "Another 5 videos and the federal sheet on the tax agreement with the United Kingdom are captured and queued.")
lp = REPO / "wiki/log.md"
lt = lp.read_text(encoding="utf-8").rstrip("\n")
lt += f"""

## [2026-12-10] ingest | queue the federal sheet on the agreement with the United Kingdom

- As the owner approved, the next source after the one on Germany is the federal sheet on the agreement with the United Kingdom.
- Captured: [[{SLUG}]], the sheet of four pages, status 1 January 2025, and the tax administration's page for the United Kingdom, in 144 paragraphs numbered at capture. The PDF is in the Drive folder.
- How the text was taken: from the PDF's characters with their positions, because the usual extraction of this file puts spaces inside words. The capture has the same letters and digits as the PDF, less the page feet, and the table was compared by eye with an image of the page.
- Recorded as printed: the table's remarks column points to three numbered remarks on dividends and the text has two.
- Read in full.
- Not filed: the takeaways note is with the owner.
"""
lp.write_text(lt + "\n" if not lt.endswith("\n") else lt, encoding="utf-8")
print("stub, index, overview and log written")
