"""Write the raw capture and the queued stub for the federal sheet on Ireland, and the queue entries."""
import re, json, hashlib
from pathlib import Path
REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/irl")
SLUG = "sif-ireland-treaty-effects-2022"
body = (SP / "work/body.md").read_text(encoding="utf-8").rstrip("\n")
m = json.loads((SP / "work/meta.json").read_text(encoding="utf-8"))
nums = [int(x) for x in re.findall(r"^\[(\d+)\] ", body, flags=re.M)]
assert nums == list(range(1, 48)) and m["A_last"] == 21 and m["B"][:2] == [22, 47] and m["table"] == list(range(5, 14)) and m["run"] == [14, 20] and m["footnotes"] == [21] and m["overview"] == 4
assert m["A_ld"] == 3240 and m["A_drop_ld"] == 76 and len(m["joins"]) == 9 and len(m["kept"]) == 1
def info(p):
    b = p.read_bytes(); return f"{len(b):,} bytes, sha256 {hashlib.sha256(b).hexdigest()}"
PDF = "https://www.estv.admin.ch/dam/de/sd-web/yRyaCCFi09qg/int-laender-irland-de.pdf"
PAGE = "https://www.estv.admin.ch/de/irland"
DRIVE = "1a92VBw5D9CL505YfS0OHTgNqrFdS-dlv"
ia = info(SP / "dl/irl.pdf"); assert ia.startswith("368,614 bytes, sha256 237f998e")
assert re.search(r"^\[45\] Irland PDF 368\.61 kB 19\. September 2022$", body, flags=re.M)
assert m["skipped_B"] == ["Formular als Drucksache bestellen", "Snapform Viewer"]
def P(k): return re.search(rf"^\[{k}\] (.*?)(?=\n\n|\Z)", body, flags=re.M | re.S).group(1)
for k, s in ((3, "Stand: 1. Januar 2022"), (6, "Dividenden | DWT | 0/25 |  |  |  | II 1"), (7, "− Regel |  |  | 0/10 | 0/15 | Erstattung oder Befreiung | "), (10, "Zinsen | Withholding Tax | 20 | voll | 0 | do. | II 2"), (13, "PSWT / RCT | variabel | voll | 0 | do. | "), (14, "von 25 (20 % vor dem 1. Januar 2020). Prozent."), (14, "wird gemäss innerstaatlichem Recht keine Quellensteuer erhoben"), (14, "begründen daher keinen Anspruch auf Anrechnung ausländischer Quellensteuern in der Schweiz"), (17, "„Dividend Withholding Tax (DWT) Forms“"), (17, "international/claim-forms.html)"), (19, "nutzungsberechtige Person"), (44, "17./.18. September 2015"), (47, "International Claim Forms")):
    assert s in P(k), (k, s)
assert body.count("−") == 3
words = len(body.split())

header = f"""# Raw capture: "Irland", federal sheet on the effects of the double taxation agreement with Ireland, status 1 January 2022, with the Federal Tax Administration's web page for Ireland

- Part A, the sheet: "IRLAND", "Stand: 1. Januar 2022", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 2 pages as a PDF. File: {PDF} (Drive file id {DRIVE}, {ia}). The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerungsabkommen - Irland", the author "Staatssekretriat für internationale Finanzfragen SIF", a creation date of 23 February 2022 and a date of change of 25 February 2022.
- Part B, the page that lists it: {PAGE} ({info(SP / "dl/irl-page.html")}; the page says "{m["B"][2]}"). It lists the sheet under "IV. Übersicht über die Auswirkungen des Abkommens" as "Irland" with the date 19 September 2022 (paragraph 45).
- Retrieved: 2026-12-10, both parts.
- Method, Part A: the characters of the PDF were taken with their positions (the Python library pdfplumber) and put into lines and numbered paragraphs by a script, as for the sheets on the United Kingdom, France, the Netherlands and Japan. A space stands only where the file itself has a space character. Lines at the normal line spacing are one paragraph; a larger space starts a new one. A word divided at the end of a line is joined again (9 times). No paragraph runs from one page to the next: remark 3 of section II begins at the top of page 2.
- Web addresses: one web address is divided at the end of a line after a hyphen in the print (paragraph 17, "claim-" and "forms.html"). There the hyphen is kept and the two parts are put together without a space, since the print does not show whether the hyphen belongs to the address. The web addresses were not opened.
- Headings: the headings with Roman numbers are given as headings of the second level. Headings carry no paragraph number. The line "Übersicht über die Auswirkungen des Abkommens", which is printed as a title above section I, is paragraph 4. The three numbered remarks of section II keep their number at the start of the paragraph. The sheet has no list of contents.
- The table (page 1, paragraphs 5 to 13) has seven columns: kind of income; Irish tax, its name; rate in percent; relief by the agreement by, in percent; to, in percent; procedure; remarks under number. Each row is one numbered paragraph with the cells between upright strokes; a cell that is empty in the print is empty here. The heading is printed in two lines: "irische Steuer" stands above "Bezeichnung" and "Satz %", "Entlastung durch Abkommen" above the three columns from "um %" to "Verfahren", and "Bemerkungen" above "unter Ziff."; here each of the first two is put before the first column it stands above, with a colon, and the last two are one heading. The row "Dividenden" carries the tax and its rate, and the three rows under it, which begin with a dash, carry the relief. In two rows (paragraphs 7 and 12) the cell for the procedure is printed in two lines, "Erstattung oder" and under it "Befreiung".
- Signs: the dash before three rows of the table is a character of a symbol font in the file. It is given here as "−". The German quotation marks in paragraph 17 are kept.
- The footnote: the title carries a footnote call, shown here as {{1}}. The footnote stands at the foot of page 1, in a frame and in italics, and here as paragraph 21, the last of Part A, beginning "Fussnote 1:".
- Check, Part A: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's characters less what is listed as dropped (3,240 letters and digits, 76 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. The running text (paragraphs 14 to 20) is also in the same order as the lines of the PDF. A second extraction, by `pdftotext` without options, has the same letters and digits, counted character by character. The table was compared by eye with an image of page 1.
- Dropped, Part A: at the foot of page 1 the office's name and "www.sif.admin.ch"; on both pages the file mark "047 \\ COO", and on page 2 the page number "2/2". The federal logo is an image and is not captured. Bold and italic type and the wide spacing of the title's letters are not kept.
- Left as printed: "von 25 (20 % vor dem 1. Januar 2020). Prozent." in paragraph 14, where the word for percent stands after the bracket and a full stop; "nutzungsberechtige" in paragraph 19; "do." in the cells for the procedure in paragraphs 10 and 13; the English names of the Irish taxes, "DWT", "Withholding Tax", "PAYE" and "PSWT / RCT".
- Method, Part B: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so are one line that reads "Formular als Drucksache bestellen" and one that reads "Snapform Viewer". The page's heading itself, "Irland", is not given a number. In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows. An entry for a file ends with the file's type, size and date as the page shows them. "17./.18. September 2015" in paragraph 44 is as on the page.
- Reading aid: the numbers in square brackets were added at capture and are not in the originals. Part A: 1 to 3 the letterhead, title and status, 4 the title of the overview, 5 to 13 the table of section I (dividends 6 to 9, interest 10, licence fees 11, pensions 12, certain income from work 13), 14 to 16 the three remarks of section II, 17 to 19 section III on the procedure, 20 section IV, a pointer to the leaflet DA-M, 21 the footnote. Part B: 22 to 47, with the agreement and its protocols at 23 to 31, a mutual agreement at 44, the sheet at 45 and the forms at 46 and 47.
- Not captured: the agreement of 8 November 1966 and the protocols of 1980, 2012 and 2019 that amend it; the mutual agreement of 2015 that Part B lists; the Irish forms that the sheet points to; the leaflet DA-M, which is a source of its own in this wiki; versions in other languages, which were not looked for.
- Language: the text is German, with English names of Irish taxes and documents, and one entry of Part B is English. It is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

"""
raw = REPO / f"raw/filings/{SLUG}-raw.md"
assert not raw.exists()
raw.write_text(header + body + "\n", encoding="utf-8")
print("raw written", raw.stat().st_size, "bytes;", words, "words")

title = "Irland: effects of the tax agreement with Ireland, overview by the State Secretariat for International Finance, status 1 January 2022"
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
tags: [switzerland, ireland, tax, withholding-tax, tax-treaties, dividends, queued]
created: 2026-12-10
updated: 2026-12-10
---

# {title}

Queued, not yet filed. The State Secretariat for International Finance's sheet on the double taxation agreement with Ireland, status 1 January 2022: two pages in German with a table of Irish taxes at source and the relief the agreement gives, three remarks, and a short section on the procedure. The date in the frontmatter is the sheet's status. Its text is captured in [[{SLUG}-raw]] together with the tax administration's page for Ireland, about {round(words, -2):,} words in 47 paragraphs numbered at capture. The PDF is in the Drive folder. It was read for [[withholding-tax]], on what Ireland deducts from a Swiss resident's dividends. Read in full; the takeaways note is with the owner.
"""
sp = REPO / f"wiki/sources/{SLUG}.md"
assert not sp.exists()
sp.write_text(stub, encoding="utf-8")

def edit(path, old, new):
    p = REPO / path; t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (path, old[:60], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8")
anchor = "- [[nischa-how-to-invest-for-beginners]]: Nischa Shah's beginner guide, October 2026.\n"
edit("wiki/index.md", anchor, anchor + f"- [[{SLUG}]]: the federal sheet on the tax agreement with Ireland, status 1 January 2022, with the tax administration's page for Ireland, in German. Read; waiting for the owner's reply to the takeaways note.\n")
edit("wiki/overview.md", "Another 5 videos are captured and queued.", "Another 5 videos and the federal sheet on the tax agreement with Ireland are captured and queued.")
lp = REPO / "wiki/log.md"
lt = lp.read_text(encoding="utf-8").rstrip("\n")
lt += f"""

## [2026-12-10] ingest | queue the federal sheet on the agreement with Ireland

- As the owner approved, the next source after the one on Japan is the federal sheet on the agreement with Ireland.
- Captured: [[{SLUG}]], the sheet of two pages, status 1 January 2022, and the tax administration's page for Ireland, in 47 paragraphs numbered at capture. The PDF is in the Drive folder.
- How the text was taken: from the PDF's characters with their positions, as for the sheets on the United Kingdom, France, the Netherlands and Japan. The capture has the same letters and digits as the PDF, less the page feet, and the table was compared by eye with an image of the page.
- Recorded as printed: a garbled sentence on the rate in the first remark, and one web address divided at a line end after a hyphen, which is kept.
- Read in full.
- Not filed: the takeaways note is with the owner."""
lp.write_text(lt + "\n", encoding="utf-8")
print("stub, index, overview and log written")
