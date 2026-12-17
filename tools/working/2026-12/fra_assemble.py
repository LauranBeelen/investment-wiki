"""Write the raw capture and the queued stub for the federal sheet on France, and the queue entries."""
import re, json, hashlib
from pathlib import Path
REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/fra")
SLUG = "sif-france-treaty-effects-2022"
body = (SP / "work/body.md").read_text(encoding="utf-8").rstrip("\n")
m = json.loads((SP / "work/meta.json").read_text(encoding="utf-8"))
nums = [int(x) for x in re.findall(r"^\[(\d+)\] ", body, flags=re.M)]
assert nums == list(range(1, 149)) and m["A_last"] == 66 and m["B"][:2] == [67, 148] and m["table"] == list(range(13, 32)) and m["run"] == [32, 64] and m["footnotes"] == [65, 66] and m["contents"] == list(range(4, 12))
assert m["A_ld"] == 12056 and m["A_drop_ld"] == 100 and len(m["joins"]) == 42
def info(p):
    b = p.read_bytes(); return f"{len(b):,} bytes, sha256 {hashlib.sha256(b).hexdigest()}"
PDF = "https://www.estv.admin.ch/dam/de/sd-web/peZXgR-r2SqC/int-laender-frankreich-de.pdf"
PAGE = "https://www.estv.admin.ch/de/frankreich"
DRIVE = "1s06i2ueynykJOm_aEUk-SExXpht3CY9p"
ia = info(SP / "dl/fra.pdf"); assert ia.startswith("377,284 bytes, sha256 6a9b5881")
assert re.search(r"^\[141\] Frankreich PDF 377\.28 kB 19\. September 2022$", body, flags=re.M)
assert m["skipped_B"] == ["Formular als Drucksache bestellen"] * 2 + ["Snapform Viewer"]
def P(k): return re.search(rf"^\[{k}\] (.*?)(?=\n\n|\Z)", body, flags=re.M | re.S).group(1)
for k, s in ((16, "12,8{2}"), (21, "26.5 | 11.5"), (30, "33,33 | 28,33"), (32, "Artikel 11 Absatz 1 Buchstabe b) ii)"), (34, "Buchstage b) i)"), (34, "in andrer Weise"), (34, "Artikel 11 Absatz 2 Buchstabe b) ii)"), (35, "Entlastungsanspruche"), (36, "Artikel 119ter 3"), (38, "(www.impots.gouv.fr;)"), (42, "B.O.I. 4 J-1-05"), (44, "Dividendenzahlenden Gesellschaften"), (45, "B.O.I. 4 JH-1-05"), (58, "10 rue de Centre-TSA 30012\nF-93 165"), (60, "10 rue de Centre-TSA\nF-93 160"), (61, "bei im Falle von natürlichen Personen"), (64, "verrechnungssteuer//fachinformationen"), (9, "Fristen | 4"), (11, "Pauschale Steueranrechnung (siehe Ziff. 6 hiernach) | 5"), (14, "| II")):
    assert s in P(k), (k, s)
assert body.count("−") == 5 and body.count("•") == 8
words = len(body.split())

header = f"""# Raw capture: "Frankreich", federal sheet on the effects of the double taxation agreement with France, status 1 January 2022, with the Federal Tax Administration's web page for France

- Part A, the sheet: "FRANKREICH", "Stand 1. Januar 2022", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 5 pages as a PDF. File: {PDF} (Drive file id {DRIVE}, {ia}). The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerungsabkomen - Frankreich", the author "Staatssekretariat für internationale Finanzfragen SIF" and a creation date of 6 January 2022.
- Part B, the page that lists it: {PAGE} ({info(SP / "dl/fra-page.html")}; the page says "{m["B"][2]}"). It lists the sheet under "V. Übersicht über die Auswirkungen des Abkommens" as "Frankreich" with the date 19 September 2022 (paragraph 141).
- Retrieved: 2026-12-10, both parts.
- Method, Part A: the characters of the PDF were taken with their positions (the Python library pdfplumber) and put into lines and numbered paragraphs by a script, as for the sheet on the United Kingdom. A space stands only where the file itself has a space character. Lines at the normal line spacing are one paragraph; a larger space starts a new one, and so does a new page. A word divided at the end of a line is joined again (42 times, which is every line that ends with a hyphen).
- Headings: the headings with Roman numbers are given as headings of the second level, "Steuergutschrift" and those with capital letters as the third, those with a number as the fourth and those with a small letter as the fifth. Headings carry no paragraph number. The line "Übersicht über die Auswirkungen des Abkommens", which is printed as a title above section I, is paragraph 12. Paragraph 32 is printed in bold and underlined as a title of four lines; it is given a number here. The items "a)" and "b)" in paragraphs 51 and 52 keep their letter at the start of the paragraph.
- The contents (page 1, paragraphs 4 to 11): each entry is one paragraph, with the page number the print gives after an upright stroke. The entries are not the headings of the sheet word for word: the sheet has no heading "Formulare 5000 – 5003" or "Pauschale Steueranrechnung", and its number 6 is headed "Verschiedenes". The heading "Fristen" stands on page 5 of the file, and the contents give page 4.
- The table (pages 1 and 2, paragraphs 13 to 31) has seven columns: kind of income; French tax, its name; rate in percent; relief by the agreement from, in percent; to, in percent; forms; remarks, see number. Each row is one numbered paragraph with the cells between upright strokes; a cell that is empty in the print is empty here. The heading is printed in two lines: "Französische Steuer" stands above "Bezeichnung" and "Satz %", "Entlastung durch Abkommen" above the three columns from "von %" to "Formulare", and "Bemerkungen" above "Siehe Ziff"; here each of the three is put before the first column it stands above, with a colon. The print repeats the heading at the top of page 2 (paragraph 29). The rows without figures are headings of the rows under them; "Natürliche Personen" and "Juristische Personen" are printed in italics and underlined. The decimal sign is as printed: a comma in "12,8", "33,33" and "28,33" and a point in "26.5" and "11.5".
- Signs: the dash before "Regel", "Beteiligungen ab 10 %", "für Dividenden und Zinsen" and "für Lizenzgebühren" and the dot before the rows with dates are characters of a symbol font in the file (5 dashes and 8 dots). They are given here as "−" and "•". In paragraph 36 the letters "ter" of "119ter" are printed raised; here they stand on the line.
- The footnotes: the title carries a footnote call, shown here as {{1}}, and the figure "12,8" in the column "auf %" of paragraph 16 carries one, shown as {{2}}. The footnotes stand at the foot of page 1, the first in a frame and in italics, and here as paragraphs 65 and 66, the last of Part A, beginning "Fussnote 1:" and "Fussnote 2:".
- Addresses: the letterhead in paragraph 1 and the two postal addresses in paragraphs 58 and 60 keep the print's line breaks.
- Check, Part A: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's characters less what is listed as dropped (12,056 letters and digits, 100 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. The running text of pages 2 to 5 (paragraphs 32 to 64) is also in the same order as the lines of the PDF. A second extraction, by `pdftotext` without options, has the same letters and digits, counted character by character. The table was compared by eye with images of pages 1 and 2.
- Dropped, Part A: at the foot of page 1 the office's name and "www.sif.admin.ch"; on every page the file mark "047 \\ COO", and on pages 2 to 5 the page numbers "2/5" to "5/5". The federal logo is an image and is not captured. Bold and italic type, the wide spacing of the title's letters and underlining are not kept; the print sets in bold the words from "Rückerstattungsanträge" to "Verfahren" in the last sentence of paragraph 45, the opening words of paragraphs 53 and 54, and the first lines of the two addresses.
- Left as printed: "Buchstage" and "in andrer Weise" in paragraph 34; "Entlastungsanspruche" in paragraph 35; "(www.impots.gouv.fr;)" in paragraph 38; "B.O.I. 4 J-1-05" in paragraph 42 beside "B.O.I. 4 JH-1-05" in paragraph 45; "Dividendenzahlenden Gesellschaften" in paragraph 44; "bei im Falle von natürlichen Personen" in paragraph 61; "10 rue de Centre-TSA" in both addresses; the two strokes in the web address in paragraph 64; "Artikel 11 Absatz 1 Buchstabe b) ii)" in the title that is paragraph 32 beside "Artikel 11 Absatz 2 Buchstabe b) ii)" in paragraphs 34 and 36. The web addresses were not opened.
- Method, Part B: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so are two lines that read "Formular als Drucksache bestellen" and one that reads "Snapform Viewer". The page's heading itself, "Frankreich", is not given a number. The page numbers two of its headings "1.a." and has none numbered "1.b."; that is left as it is. In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows. An entry for a file ends with the file's type, size and date as the page shows them.
- Reading aid: the numbers in square brackets were added at capture and are not in the originals. Part A: 1 to 3 the letterhead, title and status, 4 to 11 the contents, 12 the title of the overview, 13 to 31 the table of section I (dividends 14 to 27, interest 28, licence fees 30, pensions 31), 32 to 36 section II, 37 to 64 section III on the procedure (general 37 to 41, the simplified procedure for dividends 42 to 45, the ordinary procedure 46 to 50, the forms 51 to 54, where to send them 55 to 60, time limits 61 and 62, vouchers 63, a pointer to the leaflet DA-M 64), 65 and 66 the footnotes. Part B: 67 to 148, with the sheet at 141 and the forms at 142 to 148.
- Not captured: the agreement of 9 September 1966 and its additional agreements; the mutual agreements and the cantons' agreements that Part B lists; the French forms 5000 to 5003 and their notes, which Part B lists by name; the French directives the sheet names; the leaflet DA-M, which is a source of its own in this wiki; versions in other languages, which were not looked for.
- Language: the text is German, with French names of offices, forms and documents, and some entries of Part B are French. It is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

"""
raw = REPO / f"raw/filings/{SLUG}-raw.md"
assert not raw.exists()
raw.write_text(header + body + "\n", encoding="utf-8")
print("raw written", raw.stat().st_size, "bytes;", words, "words")

title = "Frankreich: effects of the tax agreement with France, overview by the State Secretariat for International Finance, status 1 January 2022"
stub = f"""---
type: source
title: "{title}"
aliases: []
kind: filing
authors: ["Staatssekretariat für internationale Finanzfragen SIF"]
publisher: "Swiss Federal Tax Administration (ESTV) website"
published: 2022-01-01
url: {PDF}
drive_id: {DRIVE}
raw: raw/filings/{SLUG}-raw.md
status: queued
tier:
ingested:
tags: [switzerland, france, tax, withholding-tax, tax-treaties, dividends, queued]
created: 2026-12-10
updated: 2026-12-10
---

# {title}

Queued, not yet filed. The State Secretariat for International Finance's sheet on the double taxation agreement with France, status 1 January 2022: five pages in German with a table of French taxes at source and the relief the agreement gives, a remark on holdings of companies, and the forms, procedure, addresses and time limits. The date in the frontmatter is the sheet's status. Its text is captured in [[{SLUG}-raw]] together with the tax administration's page for France, about {round(words, -2):,} words in 148 paragraphs numbered at capture. The PDF is in the Drive folder. It was read for the gap on [[withholding-tax]] about what France deducts from a Swiss resident's dividends. Read in full; the takeaways note is with the owner.
"""
sp = REPO / f"wiki/sources/{SLUG}.md"
assert not sp.exists()
sp.write_text(stub, encoding="utf-8")

def edit(path, old, new):
    p = REPO / path; t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (path, old[:60], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8")
anchor = "- [[nischa-how-to-invest-for-beginners]]: Nischa Shah's beginner guide, October 2026.\n"
edit("wiki/index.md", anchor, anchor + f"- [[{SLUG}]]: the federal sheet on the tax agreement with France, status 1 January 2022, with the tax administration's page for France, in German. Read; waiting for the owner's reply to the takeaways note.\n")
edit("wiki/overview.md", "Another 5 videos are captured and queued.", "Another 5 videos and the federal sheet on the tax agreement with France are captured and queued.")
lp = REPO / "wiki/log.md"
lt = lp.read_text(encoding="utf-8").rstrip("\n")
lt += f"""

## [2026-12-10] ingest | queue the federal sheet on the agreement with France

- As the owner approved, the next source after the one on the United Kingdom is the federal sheet on the agreement with France.
- Captured: [[{SLUG}]], the sheet of five pages, status 1 January 2022, and the tax administration's page for France, in 148 paragraphs numbered at capture. The PDF is in the Drive folder.
- How the text was taken: from the PDF's characters with their positions, as for the sheet on the United Kingdom. The capture has the same letters and digits as the PDF, less the page feet, and the table was compared by eye with images of the two pages it stands on.
- Recorded as printed: the contents on page 1 do not match the sheet's headings word for word, and a title in section II names paragraph 1 of an article where the text under it names paragraph 2.
- Read in full.
- Not filed: the takeaways note is with the owner.
"""
lp.write_text(lt + "\n", encoding="utf-8")
print("stub, index, overview and log written")
