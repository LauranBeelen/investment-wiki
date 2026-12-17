"""Write the raw capture and the queued stub for the SIF overview of treaty limits."""
import re, json, hashlib
from pathlib import Path

REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/wht2")
SLUG = "sif-treaty-limits-foreign-taxes-2026"
body = (SP / "body.md").read_text(encoding="utf-8").rstrip("\n")
m = json.loads((SP / "meta.json").read_text(encoding="utf-8"))
nums = [int(x) for x in re.findall(r"^\[(\d+)\] ", body, flags=re.M)]
assert nums == list(range(1, m["last"] + 1)), (len(nums), nums[-1])
assert (m["first_table"], m["last_table"], m["first_note"], m["last_note"]) == (4, 103, 104, 182)
assert m["B"][:2] == [183, 190] and m["C"][:2] == [191, 210]
for odd in ("Verrech nungssteuer", "Nettobe trags", "Gutha ben", "weg fällt", "quel lensteuerfrei", "Ungari - schen", "| Cj |", "25 Cn ) |"):
    assert odd in body, odd

def info(p):
    b = p.read_bytes()
    return f"{len(b):,} bytes, sha256 {hashlib.sha256(b).hexdigest()}"
PDF = "https://www.estv.admin.ch/dam/de/sd-web/zmFS2DrRvXKZ/dba-begrenzungen-2026-de.pdf"
PB = "https://www.estv.admin.ch/de/quellensteuer-nach-dba"
PC = "https://www.estv.admin.ch/de/formulare-rueckerstattung-auslaendische-quellensteuer"
DRIVE = "1UArwDQRudzNz_95P89FH8wH_3tqjJGtB"
pdf_info = info(SP / "dl/begrenzungen.pdf")
assert pdf_info.startswith("247,415 bytes, sha256 7b5c69871cacc290375daea38ec6b5887a017a59858bb1f43dac000dd65edb2f")

header = f"""# Raw capture: "Vertragliche Begrenzungen der ausländischen Steuern", overview of the tax rates that Switzerland's double taxation agreements allow the source state, status 1 January 2026, with two pages of the Federal Tax Administration's website

- Part A, the document: "Vertragliche Begrenzungen der ausländischen Steuern (Stand: 1. Januar 2026). Übersicht über die zulässigen Steuersätze in Prozenten", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 7 pages as a PDF. The PDF's properties name the SIF as author and give 16 December 2025 as the date it was made and 19 December 2025 as the date it was last changed.
- Where it is published: on the website of the Swiss Federal Tax Administration, on the page "Quellensteuer nach DBA", which lists it with "Stand: 01.01.2026" and the date 5 January 2026 (Part B, paragraph 189). File: {PDF} (Drive file id {DRIVE}, {pdf_info}).
- Part B, the page that lists the document: {PB} ({info(SP / "quellensteuer-nach-dba.html")}; the page says "{m["B"][2]}").
- Part C, the Federal Tax Administration's page on the forms for reclaiming foreign tax at source: {PC} ({info(SP / "formulare-rueckerstattung-auslaendische-quellensteuer.html")}; the page says "{m["C"][2]}").
- Retrieved: 2026-12-10
- Method, Part A: the words of the PDF and their positions on the page were taken with `pdftotext -bbox-layout`. The table has ten columns; each word was put in a column by its horizontal position, and each row is one numbered paragraph with the cells between upright strokes. A cell that runs over two lines in the PDF is joined into one. An empty cell is empty here. The table's heading is repeated at the top of pages 2 to 4 (on pages 3 and 4 with "Leistungs-" in place of "leistungs-"); the repeats, the footer "047 \\ COO" and the page numbers are dropped. The notes follow, each as one numbered paragraph that begins with the note's two letters; a word divided at a line end is rejoined.
- Check, Part A: the letters and digits of the capture, counted character by character, are the same as those of the PDF's text less the three repeated headings, the footers and the page numbers (12,513 letters and digits with the heading "Anmerkungen"; 12,524 with it). Every mark used in the table has a note. The rows of Germany, France, Ireland, Japan, Luxembourg and the Netherlands and the layout of pages 1 and 2 were compared by eye with an image of the PDF.
- Marks and notes: a mark in the table is two letters and a closing bracket, such as "Ad)"; the list of notes prints the two letters without the bracket. A mark stands here in the column where the PDF prints it, also where the note it points to speaks of another kind of income (the row of Australia). Notes Ab, Ce and Cq are not used in the table; Ce and Cq read "[aufgehoben]". Notes Bg and Br stand beside the names of states.
- Left as printed: stray spaces inside words in the PDF's text ("Verrech nungssteuer", "Nettobe trags", "Gutha ben", "weg fällt", "quel lensteuerfrei", "Ungari - schen"), the mark "Cj" without its bracket in the row of Belgium, and "Cn )" in the row of Portugal.
- Method, Parts B and C: the pages were downloaded and the text of their main part taken, one numbered paragraph for each paragraph or list item, with the pages' own headings kept. Links, navigation and the contact blocks at the end of each page are dropped. In Part C each name in the list of states is a link to that state's page on the same site; the links and those pages are not captured.
- Reading aid: the numbers in square brackets were added at capture and are not in the original. Part A: 1 to 3 the letterhead, title and subtitle, 4 the table's heading, 5 to 103 the rows in the PDF's order (98 states and territories under their German names, and one cross-reference), 104 to 182 the notes. Part B: 183 to 190. Part C: 191 to 210.
- Not captured: the companion overview on relief for Swiss dividends and interest paid to recipients abroad, which Part B lists; the tax administration's pages for single states and the forms on them; the agreements themselves. Versions in other languages were not looked for.
- Language: the text is German and is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above. Capture notes are in square brackets and begin "Capture note".

---

"""
raw = REPO / f"raw/filings/{SLUG}-raw.md"
raw.write_text(header + body + "\n", encoding="utf-8")
print("raw written", raw.stat().st_size, "bytes;", len(body.split()), "words")
assert "paragraph 189" in header and re.search(r"^\[189\] Vertragliche Begrenzungen", body, flags=re.M)

stub = f"""---
type: source
title: "Vertragliche Begrenzungen der ausländischen Steuern: treaty limits on foreign taxes, overview by the State Secretariat for International Finance, status 1 January 2026"
aliases: []
kind: filing
authors: ["Staatssekretariat für internationale Finanzfragen SIF"]
publisher: "Swiss Federal Tax Administration (ESTV) website"
published: 2026-01-01
url: {PDF}
drive_id: {DRIVE}
raw: raw/filings/{SLUG}-raw.md
status: queued
tier:
ingested:
tags: [switzerland, tax, withholding-tax, dividends, tax-treaties, queued]
created: 2026-12-10
updated: 2026-12-10
---

# Vertragliche Begrenzungen der ausländischen Steuern: treaty limits on foreign taxes, status 1 January 2026

Queued, not yet filed. A seven-page overview in German by the State Secretariat for International Finance, published on the Federal Tax Administration's website: for 98 states and territories, the highest rates that Switzerland's double taxation agreements allow the source state on dividends, interest, royalties, private pensions and service fees, and how Switzerland relieves the rest, with 79 notes. The date in the frontmatter is the date of the status it states. The text is captured in [[{SLUG}-raw]], one numbered paragraph for each row of the table and each note, together with two pages of the tax administration's website: the page that lists the document, and the page on reclaiming foreign tax at source. The PDF is in the Drive folder. It was read for the gap on [[withholding-tax]] about what other states withhold from a Swiss resident and what a treaty leaves. Read in full; the takeaways note is with the owner.
"""
(REPO / f"wiki/sources/{SLUG}.md").write_text(stub, encoding="utf-8")
print("stub written")

W = REPO / "wiki"
def once(text, old, new):
    assert text.count(old) == 1, (old[:60], text.count(old))
    return text.replace(old, new)
p = W / "index.md"; t = p.read_text(encoding="utf-8")
t = once(t, "- [[nischa-how-to-invest-for-beginners]]: Nischa Shah's beginner guide, October 2026.\n",
 "- [[nischa-how-to-invest-for-beginners]]: Nischa Shah's beginner guide, October 2026.\n"
 f"- [[{SLUG}]]: the federal overview of the tax rates that Switzerland's double taxation agreements allow other states on dividends, interest and other income, status 1 January 2026, in German. Read; waiting for the owner's reply to the takeaways note.\n")
p.write_text(t, encoding="utf-8")
p = W / "overview.md"; t = p.read_text(encoding="utf-8")
t = once(t, "Another 5 videos are captured and queued.",
 "Another 5 videos and one federal overview of the tax rates that tax treaties allow other states, status 1 January 2026, are captured and queued.")
p.write_text(t, encoding="utf-8")
p = W / "log.md"; t = p.read_text(encoding="utf-8").rstrip("\n")
t += f"""

## [2026-12-10] ingest | queue the federal overview of treaty limits on foreign taxes

- As the owner approved, the next source after the Withholding Tax Act is the overview of treaty limits on foreign taxes.
- Captured: [[{SLUG}]], "Vertragliche Begrenzungen der ausländischen Steuern", status 1 January 2026, seven pages in German by the State Secretariat for International Finance, from the Federal Tax Administration's website. The table is captured row by row, 98 states and territories, with its 79 notes. The capture has the same letters and digits as the PDF's text, counted per character, less the repeated table headings and the footers. The PDF is in the Drive folder.
- Captured with it, as Parts B and C: the text of the tax administration's page that lists the document, and of its page on the forms for reclaiming foreign tax at source, which says in three sentences how the table's rates are used. The takeaways note tells the owner that these two pages were added.
- A first build of the capture lost the last two notes, because a note's line that begins with the word "Quellenstaat" was taken for a repeated table heading. A check against the whole PDF text was added and now passes.
- Read in full.
- Not filed: the takeaways note is with the owner.
"""
p.write_text(t + "\n", encoding="utf-8")
print("index, overview, log updated")
