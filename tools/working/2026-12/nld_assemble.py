"""Write the raw capture and the queued stub for the federal sheet on the Netherlands, and the queue entries."""
import re, json, hashlib
from pathlib import Path
REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/nld")
SLUG = "sif-netherlands-treaty-effects-2022"
body = (SP / "work/body.md").read_text(encoding="utf-8").rstrip("\n")
m = json.loads((SP / "work/meta.json").read_text(encoding="utf-8"))
nums = [int(x) for x in re.findall(r"^\[(\d+)\] ", body, flags=re.M)]
assert nums == list(range(1, 61)) and m["A_last"] == 29 and m["B"][:2] == [30, 60] and m["table"] == list(range(10, 20)) and m["run"] == [20, 28] and m["footnotes"] == [29] and m["contents"] == list(range(4, 9))
assert m["A_ld"] == 3809 and m["A_drop_ld"] == 76 and len(m["joins"]) == 12
def info(p):
    b = p.read_bytes(); return f"{len(b):,} bytes, sha256 {hashlib.sha256(b).hexdigest()}"
PDF = "https://www.estv.admin.ch/dam/de/sd-web/rwFxzn60mWTM/int-laender-niederlande-de.pdf"
PAGE = "https://www.estv.admin.ch/de/niederlande"
DRIVE = "1AfP_cGei2W7pxUOcnwckDVoyMQT-NN_m"
ia = info(SP / "dl/nld.pdf"); assert ia.startswith("336,575 bytes, sha256 6bb7192b")
assert re.search(r"^\[59\] Niederlande PDF 336\.57 kB 19\. September 2022$", body, flags=re.M)
assert m["skipped_B"] == ["Formular als Drucksache bestellen", "Snapform Viewer"]
def P(k): return re.search(rf"^\[{k}\] (.*?)(?=\n\n|\Z)", body, flags=re.M | re.S).group(1)
for k, s in ((7, "Formular R - NL 1 (810)"), (8, "Formular R - NL 1 (810) a"), (13, "Sozialversicherungen | Dividendbelasting | 15 | 15 | 0"), (14, "− Übrige | Dividendbelasting | 15 | - | 15 |  | "), (19, "Einkommenssteuer | 15 |  | 15 |  | II 2"), (21, "Einkommensteuertarif"), (21, "in den Niederlanden unterstellt, aber"), (24, "§ 15 des Zinsbesteuerungsabkommens"), (25, "kann nachträglich im vom Abkommen vorgesehenen Umfang zurückerstattet werden"), (26, "Formular R-NL 1 (810)"), (52, "open endet investment fund")):
    assert s in P(k), (k, s)
assert body.count("−") == 5
words = len(body.split())

header = f"""# Raw capture: "Niederlande", federal sheet on the effects of the double taxation agreement with the Netherlands, status 1 January 2022, with the Federal Tax Administration's web page for the Netherlands

- Part A, the sheet: "NIEDERLANDE", "Stand 1. Januar 2022", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 2 pages as a PDF. File: {PDF} (Drive file id {DRIVE}, {ia}). The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerunsabkommen - Niederlande", the author "Staatssekretariat für internationale Finanzfragen SIF" and a creation date of 14 April 2022.
- Part B, the page that lists it: {PAGE} ({info(SP / "dl/nld-page.html")}; the page says "{m["B"][2]}"). It lists the sheet under "V. Übersicht über die Auswirkungen des Abkommens" as "Niederlande" with the date 19 September 2022 (paragraph 59).
- Retrieved: 2026-12-10, both parts.
- Method, Part A: the characters of the PDF were taken with their positions (the Python library pdfplumber) and put into lines and numbered paragraphs by a script, as for the sheets on the United Kingdom and France. A space stands only where the file itself has a space character. Lines at the normal line spacing are one paragraph; a larger space starts a new one. A word divided at the end of a line is joined again (12 times, which is every line that ends with a hyphen). Paragraph 21 runs from the foot of page 1 to the top of page 2 and is joined.
- Headings: the headings with Roman numbers are given as headings of the second level, and "1. Entlastung:" and "2. Erstattung:" in section III as the third. Headings carry no paragraph number. The line "Übersicht über die Auswirkungen des Abkommens", which is printed as a title above section I, is paragraph 9. The two numbered remarks of section II and the items "a." and "b." of section III keep their number or letter at the start of the paragraph.
- The contents (page 1, paragraphs 4 to 8): each entry is one paragraph. Two entries have a page number in the print, given here after an upright stroke. The two entries that name a form, "Formular R - NL 1 (810)" and "Formular R - NL 1 (810) a", have none, and the file of two pages does not contain those forms.
- The table (page 1, paragraphs 10 to 19) has seven columns: kind of income; Dutch tax, its name; rate in percent; relief by the agreement by, in percent; to, in percent; procedure; remarks under number. Each row is one numbered paragraph with the cells between upright strokes; a cell that is empty in the print is empty here, and a cell with a hyphen has the hyphen. The heading is printed in two lines: "niederländische Steuer" stands above "Bezeichnung" and "Satz %", "Entlastung durch Abkommen" above the three columns from "um %" to "Verfahren", and "Bemerkungen" above "unter Ziff."; here each of the first two is put before the first column it stands above, with a colon, and the last two are one heading. The rows "Dividenden an" and "Zinsen aus" are headings of the rows under them. The first cell of paragraph 13 is printed in two lines.
- Signs: the dash before five rows of the table is a character of a symbol font in the file. It is given here as "−".
- The footnote: the title carries a footnote call, shown here as {{1}}. The footnote stands at the foot of page 1, in a frame and in italics, and here as paragraph 29, the last of Part A, beginning "Fussnote 1:".
- Check, Part A: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's characters less what is listed as dropped (3,809 letters and digits, 76 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. The running text (paragraphs 20 to 28) is also in the same order as the lines of the PDF. A second extraction, by `pdftotext` without options, has the same letters and digits, counted character by character. The table was compared by eye with an image of page 1.
- Dropped, Part A: at the foot of page 1 the office's name and "www.sif.admin.ch"; on both pages the file mark "047 \\ COO", and on page 2 the page number "2/2". The federal logo is an image and is not captured. Bold and italic type, the wide spacing of the title's letters and underlining are not kept; in paragraph 21 the print underlines "Pensionen" and "Sozialversicherungsrenten".
- Left as printed: "Einkommenssteuer" in paragraph 19 beside "Einkommensteuertarif" in paragraph 21; "Formular R - NL 1 (810)" in the contents beside "Formular R-NL 1 (810)" in paragraphs 26 and 27; "Die Erstattung ... kann ... zurückerstattet werden" in paragraph 25; "§ 15 des Zinsbesteuerungsabkommens" in paragraphs 24 and 27. The web addresses were not opened.
- Method, Part B: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so are one line that reads "Formular als Drucksache bestellen" and one that reads "Snapform Viewer". The page's heading itself, "Niederlande", is not given a number. In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows. An entry for a file ends with the file's type, size and date as the page shows them. Three entries are in English, with their spelling as on the page (paragraphs 51 to 53).
- Reading aid: the numbers in square brackets were added at capture and are not in the originals. Part A: 1 to 3 the letterhead, title and status, 4 to 8 the contents, 9 the title of the overview, 10 to 19 the table of section I (dividends 11 to 14, interest 15 to 17, licence fees 18, pensions 19), 20 and 21 the two remarks of section II, 22 to 27 section III on the procedure (relief at source 22 to 24, refund 25 to 27), 28 section IV, a pointer to the leaflet DA-M, 29 the footnote. Part B: 30 to 60, with the sheet at 59 and the one form at 60.
- Not captured: the agreement of 26 February 2010 and the protocol of 2019 that amends it; the mutual agreements that Part B lists; the Dutch form IB 92 Universeel and the form R-NL 1 (810) that the sheet names; the leaflet DA-M, which is a source of its own in this wiki; versions in other languages, which were not looked for.
- Language: the text is German, with Dutch names of a tax and a form, and three entries of Part B are English. It is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

"""
raw = REPO / f"raw/filings/{SLUG}-raw.md"
assert not raw.exists()
raw.write_text(header + body + "\n", encoding="utf-8")
print("raw written", raw.stat().st_size, "bytes;", words, "words")

title = "Niederlande: effects of the tax agreement with the Netherlands, overview by the State Secretariat for International Finance, status 1 January 2022"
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
tags: [switzerland, netherlands, tax, withholding-tax, tax-treaties, dividends, queued]
created: 2026-12-10
updated: 2026-12-10
---

# {title}

Queued, not yet filed. The State Secretariat for International Finance's sheet on the double taxation agreement with the Netherlands, status 1 January 2022: two pages in German with a table of Dutch taxes at source and the relief the agreement gives, two remarks on interest and pensions, and the procedure for relief and for a refund. The date in the frontmatter is the sheet's status. Its text is captured in [[{SLUG}-raw]] together with the tax administration's page for the Netherlands, about {round(words, -2):,} words in 60 paragraphs numbered at capture. The PDF is in the Drive folder. It was read for the gap on [[withholding-tax]] about what the Netherlands deduct from a Swiss resident's dividends. Read in full; the takeaways note is with the owner.
"""
sp = REPO / f"wiki/sources/{SLUG}.md"
assert not sp.exists()
sp.write_text(stub, encoding="utf-8")

def edit(path, old, new):
    p = REPO / path; t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (path, old[:60], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8")
anchor = "- [[nischa-how-to-invest-for-beginners]]: Nischa Shah's beginner guide, October 2026.\n"
edit("wiki/index.md", anchor, anchor + f"- [[{SLUG}]]: the federal sheet on the tax agreement with the Netherlands, status 1 January 2022, with the tax administration's page for the Netherlands, in German. Read; waiting for the owner's reply to the takeaways note.\n")
edit("wiki/overview.md", "Another 5 videos are captured and queued.", "Another 5 videos and the federal sheet on the tax agreement with the Netherlands are captured and queued.")
lp = REPO / "wiki/log.md"
lt = lp.read_text(encoding="utf-8").rstrip("\n")
lt += f"""

## [2026-12-10] ingest | queue the federal sheet on the agreement with the Netherlands

- As the owner approved, the next source after the one on France is the federal sheet on the agreement with the Netherlands.
- Captured: [[{SLUG}]], the sheet of two pages, status 1 January 2022, and the tax administration's page for the Netherlands, in 60 paragraphs numbered at capture. The PDF is in the Drive folder.
- How the text was taken: from the PDF's characters with their positions, as for the sheets on the United Kingdom and France. The capture has the same letters and digits as the PDF, less the page feet, and the table was compared by eye with an image of the page.
- Recorded as printed: the contents name two forms that the file does not contain.
- Read in full.
- Not filed: the takeaways note is with the owner."""
lp.write_text(lt + "\n", encoding="utf-8")
print("stub, index, overview and log written")
