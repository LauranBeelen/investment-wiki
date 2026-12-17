"""Write the raw capture and the queued stub for the SIF country sheet on the United States."""
import re, json, hashlib
from pathlib import Path
REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/usa")
SLUG = "sif-usa-treaty-effects-2020"
body = (SP / "work/body.md").read_text(encoding="utf-8").rstrip("\n")
m = json.loads((SP / "work/meta.json").read_text(encoding="utf-8"))
nums = [int(x) for x in re.findall(r"^\[(\d+)\] ", body, flags=re.M)]
assert nums == list(range(1, m["last"] + 1)) and m["last"] == 83 and m["last_A"] == 35 and m["B"][:2] == [36, 83], (nums[-1], m["last_A"], m["B"])
assert m["ld_A"] == 6135 and "" not in body
def info(p):
    b = p.read_bytes()
    return f"{len(b):,} bytes, sha256 {hashlib.sha256(b).hexdigest()}"
PDF = "https://www.estv.admin.ch/dam/de/sd-web/UmnFC98dOny8/int-laender-usa-de.pdf"
PB = "https://www.estv.admin.ch/de/usa"
DRIVE = "1ZHYbsQ6mwHdbACYr1qGktKBEPRKsfMKL"
pdf_info = info(SP / "dl/usa.pdf")
assert pdf_info.startswith("322,339 bytes, sha256 c9b103c01f2b45bd86a13c8e7a857deaf68cd43ae6320e6e75a7e38b33642547")
assert re.search(r"^\[76\] Vereinigte Staaten von Amerika PDF 322\.34 kB 19\. September 2022$", body, flags=re.M)
assert re.search(r"^\[68\] Verständigungsvereinbarung Verständigungsvereinbarung", body, flags=re.M)

header = f"""# Raw capture: "Vereinigte Staaten von Amerika", overview of the effects of the double taxation agreement of 2 October 1996 with the United States, status 1 January 2020, with the Federal Tax Administration's web page for the United States

- Part A, the document: "Vereinigte Staaten von Amerika. Stand: 1. Januar 2020", with the "Übersicht über die Auswirkungen des Abkommens vom 2. Oktober 1996", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 3 pages as a PDF. The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerungsabkommen - Vereinigte Staaten von Amerika", the author "Staatssekretariat für internationale Finanzfragen SIF" and a creation date of 22 July 2021.
- Where it is published: on the website of the Swiss Federal Tax Administration, on its page for the United States, which lists it under "V. Übersicht über die Auswirkungen des Abkommens" with the date 19 September 2022 (Part B, paragraph 76). File: {PDF} (Drive file id {DRIVE}, {pdf_info}).
- Part B, the page that lists the document: {PB} ({info(SP / "dl/usa-page.html")}; the page says "{m["B"][2]}").
- Retrieved: 2026-12-10
- Three dates, then: the document states the position on 1 January 2020, the file was made in July 2021, and the page lists it with a date in September 2022. The page itself was updated in November 2026.
- Method, Part A: the PDF's text was taken with `pdftotext -layout` and put into numbered paragraphs by a script. Lines of one paragraph are joined; a word divided at the end of a line is joined again, and a web address divided over two lines is joined. The table has seven columns, and each row is one numbered paragraph with the cells between upright strokes. Its heading is printed in two lines and stands here as paragraph 6 in the same two lines: the upper line names four groups, the lower line the columns under them. Read together the columns are: kind of income; American tax, name; American tax, rate in percent; relief by the agreement, by percent; relief by the agreement, to percent; procedure; remarks under number. The row "Dividenden" (paragraph 7) has no cells and is the heading of the three rows under it. The dash before those three rows is printed in a symbol font and is given here as a dash.
- Check, Part A: the letters and the digits of the capture, in order, are the same as those of the PDF's text less what is listed as dropped (6,135 letters and digits), leaving aside the numbers in square brackets and the word "Fussnote" added here. A second extraction of the PDF's text without the layout option has the same letters and digits, counted character by character. The table was compared by eye with the first page of the PDF.
- The footnote: the title carries a footnote call, shown here as {{1}}. The footnote is printed at the foot of page 1 and stands here where the page has it, as paragraph 16, between items 1 and 2 of section II. It begins "Fussnote 1:".
- Dropped, Part A: at the foot of page 1 the office's name and "www.sif.admin.ch"; on each page the file mark "047 \\ COO" and the page number. The federal logo at the top of page 1 is an image and is not captured. Underlining is not kept.
- Left as printed: the sentence in paragraph 24 that has no verb ("Der zusätzliche Steuerrückbehalt in gleicher Weise ... angerechnet."), "Betriebstätte" in paragraph 15, and the two web addresses in paragraphs 29 and 34, which were not opened.
- The contents list (paragraph 4) names a leaflet and six forms as parts of the document. The PDF has three pages and holds the overview only; the leaflet and the forms are not in it. A page number in that list stands after an upright stroke.
- Method, Part B: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so are the link "Formular als Drucksache bestellen", which follows each of four forms, and the link "Snapform Viewer". In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows; paragraph 68 has one word twice for that reason. An entry for a file ends with the file's type, size and date as the page shows them.
- Reading aid: the numbers in square brackets were added at capture and are not in the original. Part A: 1 to 3 the letterhead, title and status, 4 the contents list, 5 the overview's title, 6 to 14 the table, 15 to 21 section II with the footnote at 16, 22 to 33 section III, 34 and 35 section IV. Part B: 36 to 83.
- Not captured: the agreement of 2 October 1996 and the protocol of 2009 that amends it; the mutual agreements, the ordinance and the forms that Part B lists; the leaflet on the additional tax retention (S-02.142, paragraph 83) and the leaflet DA-M to which paragraph 34 points; versions in other languages, which were not looked for.
- Language: the text is German, with English names of forms, and is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above. Capture notes are in square brackets and begin "Capture note".

---

# Part A. The overview "Vereinigte Staaten von Amerika", status 1 January 2020

"""
raw = REPO / f"raw/filings/{SLUG}-raw.md"
raw.write_text(header + body + "\n", encoding="utf-8")
print("raw written", raw.stat().st_size, "bytes;", len(body.split()), "words")

stub = f"""---
type: source
title: "Vereinigte Staaten von Amerika: effects of the tax agreement with the United States, overview by the State Secretariat for International Finance, status 1 January 2020"
aliases: []
kind: filing
authors: ["Staatssekretariat für internationale Finanzfragen SIF"]
publisher: "Swiss Federal Tax Administration (ESTV) website"
published: 2020-01-01
url: {PDF}
drive_id: {DRIVE}
raw: raw/filings/{SLUG}-raw.md
status: queued
tier:
ingested:
tags: [switzerland, united-states, tax, withholding-tax, tax-treaties, dividends, queued]
created: 2026-12-10
updated: 2026-12-10
---

# Vereinigte Staaten von Amerika: effects of the tax agreement with the United States, status 1 January 2020

Queued, not yet filed. The State Secretariat for International Finance's overview of what the double taxation agreement of 2 October 1996 with the United States does to the American tax on dividends, interest and other income, and how relief is obtained: 3 pages in German, status 1 January 2020, listed on the Federal Tax Administration's page for the United States with the date 19 September 2022. The date in the frontmatter is the date of that status. The text is captured in [[{SLUG}-raw]] together with the tax administration's page for the United States, about {len(body.split()):,} words in 83 paragraphs numbered at capture. The PDF is in the Drive folder. It was read for the gap on [[withholding-tax]] about what the United States deducts from a Swiss resident's dividends and how the agreed rate is obtained. Read in full; the takeaways note is with the owner.
"""
(REPO / f"wiki/sources/{SLUG}.md").write_text(stub, encoding="utf-8")
print("stub written")
