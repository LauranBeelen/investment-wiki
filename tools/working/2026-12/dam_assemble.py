"""Write the raw capture and the queued stub for the tax administration's leaflet DA-M, and the queue entries."""
import re, json, hashlib
from pathlib import Path
REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad/dam")
SLUG = "estv-leaflet-da-m-foreign-tax-credit-2020"
body = (SP / "work/body.md").read_text(encoding="utf-8").rstrip("\n")
m = json.loads((SP / "work/meta.json").read_text(encoding="utf-8"))
nums = [int(x) for x in re.findall(r"^\[(\d+)\] ", body, flags=re.M)]
assert nums == list(range(1, 74)) and m["last"] == 73 and m["last_body"] == 53, (nums[-1], m)
assert [m["fn1"], m["fn4"]] == [21, 24] and m["calc_rows"] == [56, 57, 58, 59, 60] and m["table_rows"] == [70, 71, 72, 73]
def info(p):
    b = p.read_bytes()
    return f"{len(b):,} bytes, sha256 {hashlib.sha256(b).hexdigest()}"
PDF = "https://www.estv.admin.ch/dam/de/sd-web/i-sMWISTUVAc/vst-mb-da-m-de.pdf"
PAGE = "https://www.estv.admin.ch/de/merkblaetter-verrechnungssteuer"
DRIVE = "1cad_XsjLo1kp8sYpMGiUt8Oy3mkP9zEo"
pdf_info = info(SP / "dl/da-m.pdf")
assert pdf_info.startswith("283,317 bytes, sha256 f0bb60c69c232be95c0c00786092264cea6590d4793a23379fd116fd7dec9db2")
page = (SP / "dl/mvst.html").read_text(encoding="utf-8", errors="replace")
assert "Aktualisiert am 27. Nov. 2026" in page and "9. Oktober 2023" in page and "Merkblatt über die Anrechnung ausländischer Quellensteuern" in page
words = len(body.split())

header = f"""# Raw capture: "DA-M. Merkblatt über die Anrechnung ausländischer Quellensteuern", leaflet of the Swiss Federal Tax Administration on the credit for foreign taxes at source, version of October 2020

- The document: "Merkblatt über die Anrechnung ausländischer Quellensteuern", with the code "DA-M" and the series word "Doppelbesteuerung" at its head, by the Swiss Federal Tax Administration (Eidgenössische Steuerverwaltung ESTV, Hauptabteilung Direkte Bundessteuer, Verrechnungssteuer, Stempelabgaben), in German, 4 pages as a PDF. The foot of each page reads "Merkblatt-DA-M_de / V 10.2020". The PDF's own properties give the title "DA-M Merkblatt über die Anrechnung ausländischer Quellensteuern", the author "Eidgenössische Steuerverwaltung ESTV" and a creation date of 21 October 2020.
- Where it is published: on the website of the Swiss Federal Tax Administration, on its page of leaflets on withholding tax, "Merkblätter zur Schweizerischen Verrechnungssteuer", {PAGE}, which lists it as "DA-M", "Merkblatt über die Anrechnung ausländischer Quellensteuern", PDF, 283.32 kB, with the date 9 October 2023. The page says "Aktualisiert am 27. Nov. 2026". File: {PDF} (Drive file id {DRIVE}, {pdf_info}).
- Retrieved: 2026-12-10
- Three dates, then: the leaflet's own version mark is October 2020, the page lists the file with a date in October 2023, and the page itself was updated in November 2026. The leaflet says of itself that it deals with income that falls due after 31 December 2019 (paragraph 29).
- Method: the PDF's text lines were taken with their positions (`pdftotext -bbox-layout`) and put into numbered paragraphs by a script. Pages 1 to 3 are printed in two columns, read here left column first. Lines that stand at the normal line spacing are one paragraph; a larger space starts a new one. Each lettered item and each item that begins with a dash is a paragraph of its own. A word divided at the end of a line is joined again (75 times); the hyphen is kept where "und" or "oder" follows it. A paragraph that runs over the end of a column or page is joined: paragraph 8 runs from the left to the right column of page 1, and paragraph 33 from the left to the right column of page 2.
- Headings: the ten numbered headings and the heading of the annex are given as headings of the second level, the three lettered headings of section 7 and the headings inside the annex below them. Headings carry no paragraph number. The heading of section 5 is printed in two lines, "5. Anrechenbare ausländische Quellensteuern" and "– Grundsatz", and stands here in one.
- Footnotes: the four footnote calls in the text are shown as {{1}} to {{4}}. The footnotes are printed at the foot of the two columns of page 1 and stand here after the last paragraph of that page, as paragraphs 21 to 24, each beginning "Fussnote" and its number. They therefore stand inside section 4, between its item e (paragraph 20) and its closing paragraph (paragraph 25), which is printed at the top of page 2.
- The annex (page 4, paragraphs 54 to 73) is printed in one column. Its first calculation has five rows of two cells, the label and the amount, given here as paragraphs 56 to 60 with an upright stroke between the cells. Its closing table has a heading row, "Total | Bund | Kanton", whose first column has no heading (paragraph 69), and four rows of four cells (paragraphs 70 to 73). Where a cell is printed in two or three lines, the lines are joined here with a space, top line first. The two notes marked * and ** are paragraphs 62 and 63.
- Check: the letters and the digits of the capture, counted character by character, are the same as those of the PDF's text lines less what is listed as dropped (16,183 letters and digits, 92 of them dropped), leaving aside the numbers in square brackets and the word "Fussnote" added here. For pages 1 to 3 they are also in the same order as the lines read column by column, with the footnotes set apart. A second extraction of the PDF's text, by `pdftotext` without options, has the same letters and digits, counted character by character. The annex was compared by eye with an image of page 4.
- Dropped: at the foot of each page the mark "Merkblatt-DA-M_de / V 10.2020" and the page number. The federal coat of arms at the top of page 1 is an image and is not captured. Bold type is not kept. A soft hyphen inside "Maximalbetrag" in paragraph 33 and a stray control character in one page foot are removed.
- Left as printed: "Anguil-la" in paragraph 21; "bei in der Schweiz ansässigen Person, die" in paragraph 27; the missing full stop after "CHF 140.10" in paragraph 67; the web addresses in paragraphs 48 and 50 to 53, which were not opened. The four addresses under "www.admin.ch/ch/d/sr" are of an older form of the federal law site.
- The letterhead (paragraph 1) is printed in two blocks side by side: the name of the Confederation in four languages, and the department, administration and division. The four language names stand here in one line with strokes between them.
- Reading aid: the numbers in square brackets were added at capture and are not in the original. 1 to 3 the letterhead, code and title; 4 to 6 section 1; 7 section 2; 8 to 11 section 3; 12 to 25 section 4, with the footnotes at 21 to 24; 26 and 27 section 5; 28 section 6; 29 to 36 section 7; 37 to 45 section 8; 46 section 9; 47 to 53 section 10; 54 to 73 the annex.
- Not captured: the ordinances the leaflet names (SR 672.201, 672.201.1 and 672.201.3); the forms DA-1, DA-2 and DA-3; versions in other languages, which were not looked for; the other leaflets on the page that lists it.
- Language: the text is German and is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above.

---

"""
raw = REPO / f"raw/filings/{SLUG}-raw.md"
assert not raw.exists()
raw.write_text(header + body + "\n", encoding="utf-8")
print("raw written", raw.stat().st_size, "bytes;", words, "words")

title = "DA-M: leaflet of the Swiss Federal Tax Administration on the credit for foreign taxes at source, version of October 2020"
stub = f"""---
type: source
title: "{title}"
aliases: []
kind: filing
authors: ["Eidgenössische Steuerverwaltung ESTV"]
publisher: "Swiss Federal Tax Administration (ESTV) website"
published: 2020-10
url: {PDF}
drive_id: {DRIVE}
raw: raw/filings/{SLUG}-raw.md
status: queued
tier:
ingested:
tags: [switzerland, tax, withholding-tax, tax-treaties, foreign-tax-credit, dividends, queued]
created: 2026-12-10
updated: 2026-12-10
---

# {title}

Queued, not yet filed. The tax administration's leaflet "Merkblatt über die Anrechnung ausländischer Quellensteuern" (DA-M): what the Swiss credit for foreign taxes at source is for, which income and which persons it covers, when it is excluded, how the amount and its maximum are worked out, how it is applied for, and an annex with a worked example for an individual who holds Dutch shares. 4 pages in German, with the version mark October 2020, listed on the tax administration's page of leaflets on withholding tax with the date 9 October 2023. The date in the frontmatter is the version mark. The text is captured in [[{SLUG}-raw]], about {words:,} words in 73 paragraphs numbered at capture. The PDF is in the Drive folder. It was read for the gap on [[withholding-tax]] about how the credit works in practice. Read in full; the takeaways note is with the owner.
"""
sp = REPO / f"wiki/sources/{SLUG}.md"
assert not sp.exists()
sp.write_text(stub, encoding="utf-8")

def edit(path, old, new, count=1):
    p = REPO / path; t = p.read_text(encoding="utf-8")
    assert t.count(old) == count, (path, old[:60], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8")
anchor = "- [[nischa-how-to-invest-for-beginners]]: Nischa Shah's beginner guide, October 2026.\n"
edit("wiki/index.md", anchor, anchor + f"- [[{SLUG}]]: the tax administration's leaflet on the credit for foreign taxes at source (DA-M), version of October 2020, in German, with a worked example. Read; waiting for the owner's reply to the takeaways note.\n")
edit("wiki/overview.md", "Another 5 videos are captured and queued.", "Another 5 videos and the tax administration's leaflet on the credit for foreign taxes at source are captured and queued.")
lp = REPO / "wiki/log.md"
lt = lp.read_text(encoding="utf-8").rstrip("\n")
lt += f"""

## [2026-12-10] ingest | queue the tax administration's leaflet on the credit for foreign taxes at source (DA-M)

- As the owner approved, the next source after the broker's pages on tax is the leaflet to which the federal sheet on the agreement with the United States points for the Swiss credit.
- Captured: [[{SLUG}]], 4 pages in German with the version mark October 2020, in 73 paragraphs numbered at capture. The PDF is in the Drive folder.
- Found on the tax administration's page of leaflets on withholding tax, which lists it with the date 9 October 2023. The address that the federal sheet gives for the leaflets no longer exists.
- How the text was taken: pages 1 to 3 are printed in two columns, so the lines were taken with their positions and read column by column. The capture has the same letters and digits as the PDF, counted character by character, less the page feet; the annex's table was compared by eye with an image of the page.
- Read in full.
- Not filed: the takeaways note is with the owner.
"""
lp.write_text(lt, encoding="utf-8")
print("stub, index, overview and log written")
