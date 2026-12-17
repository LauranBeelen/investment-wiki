"""Write the raw capture and the queued stub for the federal sheet on Luxembourg, and the queue entries."""
import re, json, hashlib
from pathlib import Path
REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/lux")
SLUG = "sif-luxembourg-treaty-effects-2022"
body = (SP / "work/body.md").read_text(encoding="utf-8").rstrip("\n")
m = json.loads((SP / "work/meta.json").read_text(encoding="utf-8"))
nums = [int(x) for x in re.findall(r"^\[(\d+)\] ", body, flags=re.M)]
assert nums == list(range(1, 46)) and m["A_last"] == 26 and m["B"][:2] == [27, 45] and m["table"] == list(range(9, 19)) and m["run"] == [19, 25] and m["footnotes"] == [26] and m["contents"] == [4, 5, 6, 7] and m["overview"] == 8
assert m["A_ld"] == 2918 and m["A_drop_ld"] == 76 and len(m["joins"]) == 11 and len(m["kept"]) == 0 and len(m["raised"]) == 2
def info(p):
    b = p.read_bytes(); return f"{len(b):,} bytes, sha256 {hashlib.sha256(b).hexdigest()}"
PDF = "https://www.estv.admin.ch/dam/de/sd-web/Nwmd7o6-UFCS/int-laender-luxemburg-de.pdf"
PAGE = "https://www.estv.admin.ch/de/luxemburg"
DRIVE = "1lHGdxEqLSxXNhnJQmZeVCn1sKIX_tEoj"
ia = info(SP / "dl/lux.pdf"); assert ia.startswith("334,855 bytes, sha256 473b6c53")
assert re.search(r"^\[43\] Luxemburg PDF 334\.86 kB 19\. September 2022$", body, flags=re.M)
assert m["skipped_B"] == ["Formular als Drucksache bestellen", "Snapform Viewer"]
def P(k): return re.search(rf"^\[{k}\] (.*?)(?=\n\n|\Z)", body, flags=re.M | re.S).group(1)
for k, s in ((3, "Stand 1. Januar 2022"), (7, "Formular 901bis"), (11, "Quellensteuer | 15 | 15 | 0 | Erstattung/ | II 1"), (12, "Quellensteuer | 15 | 15 | 0 | Entlastung | II 1"), (13, "− übrige | Quellensteuer | 15 | - | 15 |  | "), (15, "− Anleihen und Bankeinlagen | - | - | - | 10 | - | "), (18, "Einkommenssteuer | - | voll | 0 | Befreiung | II 3"), (19, "Artikel 15 des Zinsbesteuerungsabkommens"), (20, "wird als Dividende behandelt"), (23, "Formular 901bis (abrufbar"), (24, "spätestens am 31. Dezember des Jahres, das auf die Ausschüttung der Dividenden folgt"), (45, "901bis - Antrag auf Ermässigung")):
    assert s in P(k), (k, s)
assert body.count("−") == 5
words = len(body.split())

header = f"""# Raw capture: "Luxemburg", federal sheet on the effects of the double taxation agreement with Luxembourg, status 1 January 2022, with the Federal Tax Administration's web page for Luxembourg

- Part A, the sheet: "LUXEMBURG", "Stand 1. Januar 2022", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 2 pages as a PDF. File: {PDF} (Drive file id {DRIVE}, {ia}). The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerungsabkommen - Luxemburg", the author "Staatssekretariat für internationale Finanzfragen SIF", a creation date of 5 April 2022 and a date of change of 11 April 2022.
- Part B, the page that lists it: {PAGE} ({info(SP / "dl/lux-page.html")}; the page says "{m["B"][2]}"). It lists the sheet under "III. Übersicht über die Auswirkungen des Abkommens" as "Luxemburg" with the date 19 September 2022 (paragraph 43).
- Retrieved: 2026-12-10, both parts.
- Method, Part A: the characters of the PDF were taken with their positions (the Python library pdfplumber) and put into lines and numbered paragraphs by a script, as for the sheets on the United Kingdom, France, the Netherlands, Japan and Ireland. A space stands only where the file itself has a space character. Lines at the normal line spacing are one paragraph; a larger space starts a new one. A word divided at the end of a line is joined again (11 times, which is every line of the running text and the footnote that ends with a hyphen). Paragraph 19 runs from the foot of page 1 to the top of page 2 and is joined.
- Raised letters: the form's number is printed as "901" with the letters "bis" raised after it, in the contents and in section III. It is given here as "901bis" (paragraphs 7 and 23). Part B has the same number in one line (paragraph 45).
- Headings: the headings with Roman numbers are given as headings of the second level. Headings carry no paragraph number. The line "Übersicht über die Auswirkungen des Abkommens", which is printed as a title above section I, is paragraph 8. The three numbered remarks of section II keep their number at the start of the paragraph. The line "Entlastung / Rückerstattung der luxemburgischen Quellensteuer auf Dividenden:", which stands above the two paragraphs of section III, is paragraph 22.
- The contents (page 1, paragraphs 4 to 7): each entry is one paragraph. Two entries have a page number in the print, given here after an upright stroke. The entry "Formular 901bis" has none, and the file of two pages does not contain the form.
- The table (page 1, paragraphs 9 to 18) has seven columns: kind of income; Luxembourg tax, its name; rate in percent; relief by the agreement by, in percent; to, in percent; procedure; remarks under number. Each row is one numbered paragraph with the cells between upright strokes; a cell that is empty in the print is empty here, and a cell with a hyphen has the hyphen. The heading is printed in two lines: "luxemburgische Steuer" stands above "Bezeichnung" and "Satz %", "Entlastung durch Abkommen" above the three columns from "um %" to "Verfahren", and "Bemerkungen" above "unter Ziff."; here each of the first two is put before the first column it stands above, with a colon, and the last two are one heading. The rows "Dividenden an:" and "Zinsen von:" are headings of the rows under them. In the column for the procedure, "Erstattung/" stands on the line of paragraph 11 and "Entlastung" on the line of paragraph 12; the table has no rules between its rows, and the two words can be read as one entry for both rows. In paragraph 18 the name of the tax is printed in two lines, "Einkommens-" and "steuer", and is joined here.
- Signs: the dash before five rows of the table is a character of a symbol font in the file. It is given here as "−".
- The footnote: the title carries a footnote call, shown here as {{1}}. The footnote stands at the foot of page 1, in a frame and in italics, and here as paragraph 26, the last of Part A, beginning "Fussnote 1:".
- Check, Part A: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's characters less what is listed as dropped (2,918 letters and digits, 76 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. The running text (paragraphs 19 to 25) is also in the same order as the lines of the PDF. A second extraction, by `pdftotext` without options, has the same letters and digits, counted character by character. The table was compared by eye with an image of page 1.
- Dropped, Part A: at the foot of page 1 the office's name and "www.sif.admin.ch"; on both pages the file mark "047 \\ COO", and on page 2 the page number "2/2". The federal logo is an image and is not captured. Bold and italic type, the wide spacing of the title's letters and underlining are not kept.
- Left as printed: "Zinsen ... wird als Dividende behandelt" in paragraph 20; "für dem betreffenden Vertragsstaat geleistete Arbeit" in paragraph 21; "Artikel 15 des Zinsbesteuerungsabkommens" in paragraph 19. The web addresses were not opened.
- Method, Part B: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so are one line that reads "Formular als Drucksache bestellen" and one that reads "Snapform Viewer". The page's heading itself, "Luxemburg", is not given a number. In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows. An entry for a file ends with the file's type, size and date as the page shows them.
- Reading aid: the numbers in square brackets were added at capture and are not in the originals. Part A: 1 to 3 the letterhead, title and status, 4 to 7 the contents, 8 the title of the overview, 9 to 18 the table of section I (dividends 10 to 13, interest 14 to 16, licence fees 17, pensions 18), 19 to 21 the three remarks of section II, 22 to 24 section III on the procedure, 25 section IV, a pointer to the leaflet DA-M, 26 the footnote. Part B: 27 to 45, with the agreement and its two additional agreements at 28 to 33, the sheet at 43 and the forms at 44 and 45.
- Not captured: the agreement of 21 January 1993 and the additional agreements of 2009 and 2012 that amend it; the Luxembourg form 901bis that the sheet names; the leaflet DA-M, which is a source of its own in this wiki; versions in other languages, which were not looked for.
- Language: the text is German. It is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

"""
raw = REPO / f"raw/filings/{SLUG}-raw.md"
assert not raw.exists()
raw.write_text(header + body + "\n", encoding="utf-8")
print("raw written", raw.stat().st_size, "bytes;", words, "words")

title = "Luxemburg: effects of the tax agreement with Luxembourg, overview by the State Secretariat for International Finance, status 1 January 2022"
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
tags: [switzerland, luxembourg, tax, withholding-tax, tax-treaties, dividends, queued]
created: 2026-12-10
updated: 2026-12-10
---

# {title}

Queued, not yet filed. The State Secretariat for International Finance's sheet on the double taxation agreement with Luxembourg, status 1 January 2022: two pages in German with a table of Luxembourg taxes at source and the relief the agreement gives, three remarks, and the procedure for relief and for a refund. The date in the frontmatter is the sheet's status. Its text is captured in [[{SLUG}-raw]] together with the tax administration's page for Luxembourg, about {round(words, -2):,} words in 45 paragraphs numbered at capture. The PDF is in the Drive folder. It was read for [[withholding-tax]], on what Luxembourg deducts from a Swiss resident's dividends. Read in full; the takeaways note is with the owner.
"""
sp = REPO / f"wiki/sources/{SLUG}.md"
assert not sp.exists()
sp.write_text(stub, encoding="utf-8")

def edit(path, old, new):
    p = REPO / path; t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (path, old[:60], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8")
anchor = "- [[nischa-how-to-invest-for-beginners]]: Nischa Shah's beginner guide, October 2026.\n"
edit("wiki/index.md", anchor, anchor + f"- [[{SLUG}]]: the federal sheet on the tax agreement with Luxembourg, status 1 January 2022, with the tax administration's page for Luxembourg, in German. Read; waiting for the owner's reply to the takeaways note.\n")
edit("wiki/overview.md", "Another 5 videos are captured and queued.", "Another 5 videos and the federal sheet on the tax agreement with Luxembourg are captured and queued.")
lp = REPO / "wiki/log.md"
lt = lp.read_text(encoding="utf-8").rstrip("\n")
lt += f"""

## [2026-12-10] ingest | queue the federal sheet on the agreement with Luxembourg

- As the owner approved, the next source after the one on Ireland is the federal sheet on the agreement with Luxembourg.
- Captured: [[{SLUG}]], the sheet of two pages, status 1 January 2022, and the tax administration's page for Luxembourg, in 45 paragraphs numbered at capture. The PDF is in the Drive folder.
- How the text was taken: from the PDF's characters with their positions, as for the other sheets of the series. The capture has the same letters and digits as the PDF, less the page feet, and the table was compared by eye with an image of the page.
- Recorded as printed: the contents name a form that the file does not contain, and two words in the table's column for the procedure stand on the lines of two rows.
- Read in full.
- Not filed: the takeaways note is with the owner."""
lp.write_text(lt + "\n", encoding="utf-8")
print("stub, index, overview and log written")
