"""Write the raw capture and the queued stub for the federal sheet on Japan, and the queue entries."""
import re, json, hashlib
from pathlib import Path
REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/jpn")
SLUG = "sif-japan-treaty-effects-2023"
body = (SP / "work/body.md").read_text(encoding="utf-8").rstrip("\n")
m = json.loads((SP / "work/meta.json").read_text(encoding="utf-8"))
nums = [int(x) for x in re.findall(r"^\[(\d+)\] ", body, flags=re.M)]
assert nums == list(range(1, 73)) and m["A_last"] == 41 and m["B"][:2] == [42, 72] and m["table"] == list(range(14, 25)) and m["run"] == [25, 40] and m["footnotes"] == [41] and m["contents"] == list(range(4, 13))
assert m["A_ld"] == 5826 and m["A_drop_ld"] == 84 and len(m["joins"]) == 18 and len(m["kept"]) == 3
def info(p):
    b = p.read_bytes(); return f"{len(b):,} bytes, sha256 {hashlib.sha256(b).hexdigest()}"
PDF = "https://www.estv.admin.ch/dam/de/sd-web/BVKujQscyLgg/int-laender-japan-de.pdf"
PAGE = "https://www.estv.admin.ch/de/japan"
DRIVE = "1tKa7qTkO8BsrB4DtpK72yrHRXQut4kTH"
ia = info(SP / "dl/jpn.pdf"); assert ia.startswith("247,821 bytes, sha256 12eca6fd")
assert re.search(r"^\[62\] Japan PDF 247\.82 kB 13\. Juni 2023$", body, flags=re.M)
assert m["skipped_B"] == ["Formular als Drucksache bestellen"] * 4 + ["Snapform Viewer"]
def P(k): return re.search(rf"^\[{k}\] (.*?)(?=\n\n|\Z)", body, flags=re.M | re.S).group(1)
for k, s in ((11, "Formular 9 (Pensionen etc.)"), (12, "Formular 17 (Zusatzformular)"), (15, "Dividenden | Income tax | 20 |  |  | Formular 1 | II 1"), (18, "− übrige Fälle |  |  | 10 | 10 |  | "), (22, "| Voll | 0 |"), (23, "Formular 3 + Formular 17"), (25, "15 % (zuzüglich eines Zuschlags von 2.1 % = 15.315 %)"), (28, "2.1% = 15.315 %"), (30, "von 10%."), (32, "mangels eines Entlastungsantrags die volle japanische Steuer"), (34, "dienstleistun-gen/quellensteuer/japan.html"), (37, "Steuerbörde"), (38, "Steuerbörde"), (39, "dienstleistun-gen/quellensteuer/japan.html"), (40, "merk-blaetter.html"), (45, "vom 16. Juli 2021"), (46, "30. November 2022")):
    assert s in P(k), (k, s)
assert body.count("−") == 5
words = len(body.split())

header = f"""# Raw capture: "Japan", federal sheet on the effects of the double taxation agreement with Japan, status 1 June 2023, with the Federal Tax Administration's web page for Japan

- Part A, the sheet: "JAPAN", "Stand 1. Juni 2023", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 3 pages as a PDF. File: {PDF} (Drive file id {DRIVE}, {ia}). The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerungsabkomen - Japan", the author "Staatssekretariat für internationale Finanzfragen SIF", a creation date of 7 June 2023 and a date of change of 13 June 2023.
- Part B, the page that lists it: {PAGE} ({info(SP / "dl/jpn-page.html")}; the page says "{m["B"][2]}"). It lists the sheet under "III. Übersicht über die Auswirkungen des Abkommens" as "Japan" with the date 13 June 2023 (paragraph 62).
- Retrieved: 2026-12-10, both parts.
- Method, Part A: the characters of the PDF were taken with their positions (the Python library pdfplumber) and put into lines and numbered paragraphs by a script, as for the sheets on the United Kingdom, France and the Netherlands. A space stands only where the file itself has a space character. Lines at the normal line spacing are one paragraph; a larger space starts a new one. A word divided at the end of a line is joined again (18 times). No paragraph runs from one page to the next.
- Web addresses: three web addresses are divided at the end of a line with a hyphen in the print (paragraphs 34, 39 and 40). There the hyphen is kept and the two parts are put together without a space, since the print does not show whether the hyphen belongs to the address: "dienstleistun-gen" in paragraphs 34 and 39, "merk-blaetter.html" in paragraph 40. The web addresses were not opened.
- Headings: the headings with Roman numbers are given as headings of the second level. Headings carry no paragraph number. The line "Übersicht über die Auswirkungen des Abkommens", which is printed as a title above section I, is paragraph 13. The numbered remarks of section II and the numbered and lettered items of section III keep their number or letter at the start of the paragraph; "2. Anträge" is a line of its own in the print and is paragraph 33. Remarks 2 and 4 of section II are each printed as two paragraphs, one for the time to 31 December 2022 and one for the time from 1 January 2023 (paragraphs 26 and 27, 29 and 30). Item a) of section III is printed as four paragraphs (34 to 37).
- The contents (page 1, paragraphs 4 to 12): the entries are printed in two columns of four. Here the left column comes first (paragraphs 5 to 8) and then the right one (9 to 12); each entry is one paragraph. Six entries have a page number in the print, given here after an upright stroke. The entries "Formular 9 (Pensionen etc.)" and "Formular 17 (Zusatzformular)" have none. The file has three pages; the pages 4 to 10 that the contents name, with German translations of the forms 1, 2, 3 and 11, are not in it.
- The table (page 1, paragraphs 14 to 24) has seven columns: kind of income; Japanese tax, its name; rate in percent; relief by the agreement by, in percent; to, in percent; forms; remarks under number. Each row is one numbered paragraph with the cells between upright strokes; a cell that is empty in the print is empty here. The heading is printed in two lines: "japanische Steuer" stands above "Bezeichnung" and "Satz %", "Entlastung durch Abkommen" above "um %" and "auf %", and "Bemerkungen" above "unter Ziff."; here each of the first two is put before the first column it stands above, with a colon, and the last two are one heading. The rows "Dividenden" and "Zinsen (bis 31.12.22)" carry the tax and its rate, and the rows under them, which begin with a dash, carry the relief. In the row for licence fees (paragraph 23) the cell for the forms is printed in two lines, "Formular 3" and under it "+ Formular 17".
- Signs: the dash before five rows of the table is given as "−", as the file has it.
- The footnote: the title carries a footnote call, shown here as {{1}}. The footnote stands at the foot of page 1 and here as paragraph 41, the last of Part A, beginning "Fussnote 1:".
- Check, Part A: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's characters less what is listed as dropped (5,826 letters and digits, 84 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. The running text (paragraphs 25 to 40) is also in the same order as the lines of the PDF. A second extraction, by `pdftotext` without options, has the same letters and digits, counted character by character. The table was compared by eye with an image of page 1.
- Dropped, Part A: at the foot of page 1 the office's name and "www.sif.admin.ch"; on all three pages the file mark "047 \\ COO", and on pages 2 and 3 the page numbers "2/3" and "3/3". The federal logo is an image and is not captured. Bold and italic type and underlining are not kept.
- Left as printed: "Voll" with a capital letter in paragraph 22 beside "voll" in the other rows; "2.1%" and "10%" without a space in paragraphs 28 and 30 beside "2.1 %" elsewhere; "Steuerbörde" in paragraphs 37 and 38; "Income tax" as the name of the Japanese tax, in English.
- Method, Part B: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so are four lines that read "Formular als Drucksache bestellen" and one that reads "Snapform Viewer". The page's heading itself, "Japan", is not given a number. In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows. An entry for a file ends with the file's type, size and date as the page shows them. Ten entries are in English, with their spelling as on the page (paragraphs 63 to 72).
- Reading aid: the numbers in square brackets were added at capture and are not in the originals. Part A: 1 to 3 the letterhead, title and status, 4 to 12 the contents, 13 the title of the overview, 14 to 24 the table of section I (dividends 15 to 18, interest 19 to 22, licence fees 23, pensions 24), 25 to 31 the five remarks of section II, 32 to 39 section III on the procedure (the rule 32, relief at source 34 to 37, pensions 38, refund 39), 40 section IV, a pointer to the leaflet DA-M, 41 the footnote. Part B: 42 to 72, with the agreement and its changes at 43 to 54, the sheet at 62, the forms for persons resident abroad at 63 to 66 and the Japanese forms for persons resident in Switzerland at 67 to 72.
- Not captured: the agreement of 19 January 1971, the protocols of 2010 and 2021 that amend it and the exchanges of letters that Part B lists; the Japanese forms 1, 2, 3, 9, 11 and 17 that the sheet names; the leaflet DA-M, which is a source of its own in this wiki; versions in other languages, which were not looked for.
- Language: the text is German, with the English name of a tax, and ten entries of Part B are English. It is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

"""
raw = REPO / f"raw/filings/{SLUG}-raw.md"
assert not raw.exists()
raw.write_text(header + body + "\n", encoding="utf-8")
print("raw written", raw.stat().st_size, "bytes;", words, "words")

title = "Japan: effects of the tax agreement with Japan, overview by the State Secretariat for International Finance, status 1 June 2023"
stub = f"""---
type: source
title: "{title}"
aliases: []
kind: filing
authors: ["Staatssekretariat für internationale Finanzfragen SIF"]
publisher: "Swiss Federal Tax Administration (ESTV) website"
published: 2023-06-01
url: {PDF}
drive_id: {DRIVE}
raw: raw/filings/{SLUG}-raw.md
status: queued
tier:
ingested:
tags: [switzerland, japan, tax, withholding-tax, tax-treaties, dividends, queued]
created: 2026-12-10
updated: 2026-12-10
---

# {title}

Queued, not yet filed. The State Secretariat for International Finance's sheet on the double taxation agreement with Japan, status 1 June 2023: three pages in German with a table of Japanese taxes at source and the relief the agreement gives, five remarks, and the procedure for relief at source and for a refund. The date in the frontmatter is the sheet's status. Its text is captured in [[{SLUG}-raw]] together with the tax administration's page for Japan, about {round(words, -2):,} words in 72 paragraphs numbered at capture. The PDF is in the Drive folder. It was read for the gap on [[withholding-tax]] about what Japan deducts from a Swiss resident's dividends. Read in full; the takeaways note is with the owner.
"""
sp = REPO / f"wiki/sources/{SLUG}.md"
assert not sp.exists()
sp.write_text(stub, encoding="utf-8")

def edit(path, old, new):
    p = REPO / path; t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (path, old[:60], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8")
anchor = "- [[nischa-how-to-invest-for-beginners]]: Nischa Shah's beginner guide, October 2026.\n"
edit("wiki/index.md", anchor, anchor + f"- [[{SLUG}]]: the federal sheet on the tax agreement with Japan, status 1 June 2023, with the tax administration's page for Japan, in German. Read; waiting for the owner's reply to the takeaways note.\n")
edit("wiki/overview.md", "Another 5 videos are captured and queued.", "Another 5 videos and the federal sheet on the tax agreement with Japan are captured and queued.")
lp = REPO / "wiki/log.md"
lt = lp.read_text(encoding="utf-8").rstrip("\n")
lt += f"""

## [2026-12-10] ingest | queue the federal sheet on the agreement with Japan

- As the owner approved, the next source after the one on the Netherlands is the federal sheet on the agreement with Japan.
- Captured: [[{SLUG}]], the sheet of three pages, status 1 June 2023, and the tax administration's page for Japan, in 72 paragraphs numbered at capture. The PDF is in the Drive folder.
- How the text was taken: from the PDF's characters with their positions, as for the sheets on the United Kingdom, France and the Netherlands. The capture has the same letters and digits as the PDF, less the page feet, and the table was compared by eye with an image of the page.
- Recorded as printed: the contents name pages 4 to 10 with translations of forms, which the file of three pages does not contain; three web addresses are divided at a line end with a hyphen, which is kept.
- Read in full.
- Not filed: the takeaways note is with the owner."""
lp.write_text(lt + "\n", encoding="utf-8")
print("stub, index, overview and log written")
