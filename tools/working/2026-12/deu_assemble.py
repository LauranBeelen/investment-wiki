"""Write the raw capture and the queued stub for the federal sheet on Germany with the leaflet R-D-M and the country page, and the queue entries."""
import re, json, hashlib
from pathlib import Path
REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/deu")
SLUG = "sif-germany-treaty-effects-2023"
body = (SP / "work/body.md").read_text(encoding="utf-8").rstrip("\n")
m = json.loads((SP / "work/meta.json").read_text(encoding="utf-8"))
nums = [int(x) for x in re.findall(r"^\[(\d+)\] ", body, flags=re.M)]
assert nums == list(range(1, 184)) and m["A_last"] == 11 and m["B"] == [12, 67] and m["C"][:2] == [68, 183], (nums[-1], m["A_last"], m["B"], m["C"])
assert m["B_table"] == list(range(32, 42)) and m["A_fn"] == 11
def info(p):
    b = p.read_bytes()
    return f"{len(b):,} bytes, sha256 {hashlib.sha256(b).hexdigest()}"
PDF_A = "https://www.estv.admin.ch/dam/de/sd-web/1ZIPMYDHOhvW/int-laender-deutschland-2026-de.pdf"
PDF_B = "https://www.estv.admin.ch/dam/de/sd-web/Pnb4LYYUAu9K/vst-mb-r-d-m-de.pdf"
PAGE = "https://www.estv.admin.ch/de/deutschland"
DRIVE_A = "1v-1SbHqqLPJpOaW9Rx6dIprt5_mAuecP"
DRIVE_B = "1jK92iw3sV7Q_8H74Mx4_INqdf4DqD9y2"
ia, ib = info(SP / "dl/deu.pdf"), info(SP / "dl/rdm.pdf")
assert ia.startswith("157,576 bytes, sha256 6c47772b") and ib.startswith("159,494 bytes, sha256 7a455c80")
assert re.search(r"^\[163\] Deutschland PDF 157\.58 kB 13\. Dezember 2023$", body, flags=re.M)
assert re.search(r"^\[177\] Merkblatt über die Steuerentlastungen von deutschen Dividenden, Zinsen und Lizenzgebühren PDF 159\.49 kB 6\. Februar 2024$", body, flags=re.M)
words = len(body.split())

header = f"""# Raw capture: "Bundesrepublik Deutschland", federal sheet on the effects of the double taxation agreement with Germany, status 1 December 2023, with the leaflet on relief from German tax on dividends, interest and royalties (R-D-M, February 2024) and the Federal Tax Administration's web page for Germany

- Part A, the sheet: "Bundesrepublik Deutschland (Stand 1.12.2023)", by the State Secretariat for International Finance (Staatssekretariat für internationale Finanzfragen SIF, Sektion Bilaterale Steuerfragen und Doppelbesteuerung) in the Federal Department of Finance, in German, 1 page as a PDF. File: {PDF_A} (Drive file id {DRIVE_A}, {ia}). The PDF's own properties give the title "Steuerentlastungen auf Grund von Doppelbesteuerungsabkommen - Deutschland", the author as "Staatsserketariat für internationale Finanzfragen SIF", spelt so, and a creation date of 13 November 2026.
- Part B, the leaflet the sheet points to and names in its contents list: "Merkblatt über die Steuerentlastungen für deutsche Dividenden, Zinsen und Lizenzgebühren", headed "Schweizerisch-deutsches Doppelbesteuerungsabkommen", by the Swiss Federal Tax Administration (Eidgenössische Steuerverwaltung ESTV), in German, 4 pages as a PDF. The foot of its first page reads "605.030.45d" and "R-D-M (2.24)". File: {PDF_B} (Drive file id {DRIVE_B}, {ib}). The PDF's own properties give the author "Eidgenössische Steuerverwaltung ESTV" and a creation date of 6 February 2024.
- Part C, the page that lists both: {PAGE} ({info(SP / "dl/deu-page.html")}; the page says "{m["C"][2]}"). It lists the sheet under "VI. Übersicht über die Auswirkungen des Abkommens" with the date 13 December 2023 (paragraph 163) and the leaflet under "VII. Formulare" with the date 6 February 2024 (paragraph 177).
- Retrieved: 2026-12-10, all three parts.
- The dates of the sheet, then: it states the position on 1 December 2023, the page lists it with a date in December 2023, and the file was made in November 2026 and has "2026" in its name. The leaflet's version mark and its file are of February 2024.
- Why three parts in one capture: the sheet has one page and says that the effects of the agreement on German tax on dividends, interest and royalties are to be found in the leaflet (paragraph 5); its contents list names the leaflet as its third item (paragraph 4). The page is where both were found.
- Method, Part A: the PDF's text was taken with `pdftotext -layout` and put into numbered paragraphs by a script. Lines of one paragraph are joined, and a word divided at the end of a line is joined again. The web address in paragraph 5 is divided over two lines after a hyphen; the two pieces are joined and the hyphen is kept as printed. A page number in the contents list stands after an upright stroke; the third item has none.
- Check, Part A: the letters and the digits of the capture, in order, are the same as those of the PDF's text less what is listed as dropped (2,250 letters and digits, 68 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. A second extraction without the layout option has the same letters and digits, counted character by character.
- The footnote of Part A: the title carries a footnote call, shown here as {{1}}. The footnote stands at the foot of the page and here as paragraph 11, beginning "Fussnote 1:".
- Dropped, Part A: at the foot of the page the office's name and "www.sif.admin.ch", and the file mark "047 \\ COO". The federal logo is an image and is not captured.
- Method, Part B: the PDF's text lines were taken with their positions (`pdftotext -bbox-layout`) and put into numbered paragraphs by a script. The leaflet is printed in two columns, read here left column first. On page 1, section A is set in two columns of its own above section B, and is read before it. Lines at the normal line spacing are one paragraph; a larger space starts a new one. A word divided at the end of a line is joined again; the hyphen is kept where "und" or "oder" follows it. That applies to the two web addresses in paragraphs 56 and 58 as well, which are printed over three lines with hyphens at the line ends. Three paragraphs run over the end of a column and are joined: paragraph 22 on page 1, and paragraphs 54 and 55 are separate although one follows the other across a column break.
- Headings, Part B: the four lettered headings are given as headings of the second level, those with Roman numbers as the third and those with Arabic numbers as the fourth. Headings carry no paragraph number. Numbered and lettered items of the running text keep their number or letter at the start of the paragraph.
- The table of Part B (page 2, paragraphs 32 to 41) has four columns: kind of income; rate of the German tax in percent; relief by the agreement in percent; remaining German tax in percent. Each row is one numbered paragraph with the cells between upright strokes; a cell that is empty in the print is empty here. The heading row is printed in four lines and stands here in one. The rows "Dividenden" (paragraph 33) and "Zinsen" (paragraph 38) are headings of the rows under them; the row "Dividenden" also carries the rate, 25, for those rows. The small raised figures in the table refer to the four notes under "II. Anmerkungen" (paragraphs 42 to 45) and are shown in braces, as in "25{{3}}" and "Dividenden{{1, 2}}". The dashes in the cells are as printed.
- Check, Part B: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's text lines less what is listed as dropped (10,142 letters and digits, 15 of them dropped). Outside the table they are also in the same order as the lines read column by column. A second extraction of the PDF's text, by `pdftotext` without options, has the same letters and digits, counted character by character. The table was compared by eye with an image of page 2.
- Dropped, Part B: at the foot of page 1 the marks "605.030.45d" and "R-D-M (2.24)". The federal coat of arms is an image and is not captured. Bold and italic type are not kept; in the print the catchwords at the start of the lettered items are in italics. Soft hyphens and two tab characters are removed.
- Left as printed, Part B: paragraph 27 is headed "a) Sitz in Deutschland." and then has the wording of the item on abuse, which paragraph 28 repeats under its own catchword; nothing under that heading speaks of a seat in Germany. Also "teueranrechnung" in paragraph 22, "Deutsch- lands" in paragraph 27, "dassdie" in paragraph 28, "vom18." in paragraph 30, "bezogen geworden sind" in paragraph 60, "mit der Steuerbescheinigungen" and the missing space after a full stop in paragraph 62, and "partiarischen" without a comma before it in paragraph 39. The web addresses were not opened.
- Left as printed, Part A: "Rentenversichertungsträger" in paragraph 7 and "mit der zuständigen Behörden" in paragraph 11. The web address in paragraphs 5 and 8 is of an older form of the tax administration's site and was not opened.
- Method, Part C: the page was downloaded and the text of its main part taken, one numbered paragraph for each paragraph or list item, with the page's own headings kept. Links, navigation, the page's own table of contents and the contact block at its end are dropped, and so is one link "Formular als Drucksache bestellen". In many entries the first words are the label of a link, often a number in the compilation of federal law, and the description follows. An entry for a file ends with the file's type, size and date as the page shows them.
- Reading aid: the numbers in square brackets were added at capture and are not in the originals. Part A: 1 to 3 the letterhead, title and status, 4 the contents list, 5 to 7 section I, 8 section II, 9 and 10 section III, 11 the footnote. Part B: 12 to 14 the letterhead, series and title, 15 to 17 section A, 18 to 31 section B, 32 to 63 section C with the table at 32 to 41, the notes at 42 to 45 and the procedure at 46 to 63, 64 to 67 section D. Part C: 68 to 183, with the forms at 164 to 183.
- Not captured: the agreement of 11 August 1971 and its protocols; the consultation and mutual agreements, the ordinance and the forms that Part C lists; the German forms and pages the leaflet names; versions in other languages, which were not looked for.
- Language: the text is German and is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

"""
raw = REPO / f"raw/filings/{SLUG}-raw.md"
assert not raw.exists()
raw.write_text(header + body + "\n", encoding="utf-8")
print("raw written", raw.stat().st_size, "bytes;", words, "words")

title = "Bundesrepublik Deutschland: effects of the tax agreement with Germany, federal sheet of 1 December 2023 with the leaflet on relief from German tax (R-D-M, February 2024)"
stub = f"""---
type: source
title: "{title}"
aliases: []
kind: filing
authors: ["Staatssekretariat für internationale Finanzfragen SIF", "Eidgenössische Steuerverwaltung ESTV"]
publisher: "Swiss Federal Tax Administration (ESTV) website"
published: 2023-12-01
url: {PDF_A}
drive_id: {DRIVE_A}
raw: raw/filings/{SLUG}-raw.md
status: queued
tier:
ingested:
tags: [switzerland, germany, tax, withholding-tax, tax-treaties, dividends, queued]
created: 2026-12-10
updated: 2026-12-10
---

# {title}

Queued, not yet filed. The State Secretariat for International Finance's sheet on the double taxation agreement with Germany, status 1 December 2023, is one page and sends the reader to a leaflet for everything on dividends. That leaflet, the Federal Tax Administration's "Merkblatt über die Steuerentlastungen für deutsche Dividenden, Zinsen und Lizenzgebühren" (R-D-M, version of February 2024, 4 pages), says what Germany deducts, what the agreement leaves it, and how and by when the difference is reclaimed in Germany. Both are in German. The date in the frontmatter is the sheet's status. The text of both is captured in [[{SLUG}-raw]] together with the tax administration's page for Germany, about 5,200 words in 183 paragraphs numbered at capture. Both PDFs are in the Drive folder; the leaflet's Drive file id is {DRIVE_B}. They were read for the gap on [[withholding-tax]] about what Germany deducts from a Swiss resident's dividends and how the agreed rate is obtained. Read in full; the takeaways note is with the owner.
"""
sp = REPO / f"wiki/sources/{SLUG}.md"
assert not sp.exists()
sp.write_text(stub, encoding="utf-8")

def edit(path, old, new, count=1):
    p = REPO / path; t = p.read_text(encoding="utf-8")
    assert t.count(old) == count, (path, old[:60], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8")
anchor = "- [[nischa-how-to-invest-for-beginners]]: Nischa Shah's beginner guide, October 2026.\n"
edit("wiki/index.md", anchor, anchor + f"- [[{SLUG}]]: the federal sheet on the tax agreement with Germany, status 1 December 2023, with the leaflet it points to on relief from German tax on dividends (R-D-M, February 2024) and the tax administration's page for Germany, in German. Read; waiting for the owner's reply to the takeaways note.\n")
edit("wiki/overview.md", "Another 5 videos are captured and queued.", "Another 5 videos and the federal sheet on the tax agreement with Germany, with the leaflet it points to, are captured and queued.")
lp = REPO / "wiki/log.md"
lt = lp.read_text(encoding="utf-8").rstrip("\n")
lt += f"""

## [2026-12-10] ingest | queue the federal sheet on the agreement with Germany, with the leaflet R-D-M

- As the owner approved, the next source after the leaflet on the credit is the federal sheet on the agreement with Germany.
- The sheet turned out to be one page, status 1 December 2023, that says nothing on German dividends itself and points to a leaflet of the Federal Tax Administration, which its contents list names as its third item. The leaflet (R-D-M, February 2024, 4 pages) was therefore captured with it, as one source in three parts: the sheet, the leaflet, and the tax administration's page for Germany.
- Captured: [[{SLUG}]], in 183 paragraphs numbered at capture. Both PDFs are in the Drive folder.
- How the text was taken: the sheet from its layout text; the leaflet, which is printed in two columns, from its lines with their positions. Both have the same letters and digits as their PDFs, less the page feet; the leaflet's table was compared by eye with an image of the page.
- Recorded as printed: one item of the leaflet is headed as being about a seat in Germany and carries the wording of the item on abuse.
- Read in full.
- Not filed: the takeaways note is with the owner, who is asked to confirm that the sheet and the leaflet are filed as one source.
"""
lp.write_text(lt, encoding="utf-8")
print("stub, index, overview and log written")
