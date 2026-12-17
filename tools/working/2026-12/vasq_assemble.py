"""Write the raw capture and the queued stub for the ordinance on crediting foreign taxes at source."""
import re
from pathlib import Path

REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad")
SLUG = "swiss-foreign-tax-credit-ordinance-2024"
body = (SP / "vasq/body.md").read_text(encoding="utf-8").rstrip("\n")
nums = [int(m) for m in re.findall(r"^\[(\d+)\] ", body, flags=re.M)]
assert nums == list(range(1, 127)), (len(nums), nums[-1])
assert body.count("###### ") == 26

B = "https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/1967/1129_1169_1163/20240101/de"
HTML_URL = f"{B}/html/fedlex-data-admin-ch-eli-cc-1967-1129_1169_1163-20240101-de-html-2.html"
PDF_URL = f"{B}/pdf-a/fedlex-data-admin-ch-eli-cc-1967-1129_1169_1163-20240101-de-pdf-a.pdf"
DRIVE = "10flZwWq6o9Q2LrWIM2nf_KqaW1xnByEE"

header = f"""# Raw capture: Swiss ordinance on crediting foreign taxes at source, "Verordnung über die Anrechnung ausländischer Quellensteuern", SR 672.201, version of 1 January 2024

- Document: Verordnung über die Anrechnung ausländischer Quellensteuern vom 22. August 1967, an ordinance of the Federal Council, number 672.201 in the classified compilation of federal law (SR), consolidated version "Stand am 1. Januar 2024", in German, 14 pages as a PDF.
- Published on Fedlex, the publication platform for Swiss federal law. Identifier of the ordinance there: https://fedlex.data.admin.ch/eli/cc/1967/1129_1169_1163 .
- Which version: Fedlex's data service (https://fedlex.data.admin.ch/sparqlendpoint) was asked on the retrieval date for the consolidated versions of this ordinance. The newest it listed is dated 1 January 2024; before it come 1 January 2022, 1 January 2020, 1 January 2009 and older ones. It listed no version with a later date. An amendment that has been passed and is not yet in force would not show in this text.
- Text source: {HTML_URL} (54,090 bytes, sha256 622305a3e3a05521b426c7158463d319ae6a02981e0afd4341ac21ecdf2b5e39). The same version as a PDF: {PDF_URL} (Drive file id {DRIVE}, 242,189 bytes, sha256 d00770be3065e835d5ce4eadb3cc4a13277ccc740f5ae00952236395d83b94a0).
- Retrieved: 2026-12-10
- Method: the web version (HTML) was downloaded from fedlex.data.admin.ch and converted by a script. Links, the icons beside them and the page's layout placeholders were dropped; runs of spaces were made one space. Nothing else was changed. Check: the letters and the digits of the capture, in order, are the same as those of the web version's text (16,482 letters, 1,357 digits), leaving aside the numbers in square brackets and the word "Fussnote" added here.
- Reading aid: the numbers in square brackets, 1 to 126, were added at capture and are not in the original. Each paragraph of an article (Absatz) has one, and the lettered items of a list stand as lines under the paragraph they belong to. A citation should name the article as well, which is the ordinance's own way of pointing to a place.
- The paragraph number that the original prints as a superscript at the start of a paragraph is shown as a superscript digit (¹); a number such as "2bis" stays as printed. A footnote call is shown as a number in curly brackets ({{12}}). The footnotes, which the web version sets under each article, follow the article here, each as a numbered paragraph that begins "Fussnote" and the footnote's own number. Most footnotes give the history of a provision: which ordinance inserted, changed or repealed it, and from when.
- A provision shown as "…" or as "Aufgehoben" is no longer in the text. Its footnote, where it has one, says why.
- Headings: the ordinance's own headings are kept. An article's heading is the line that begins "Art.". The ordinance has 26 articles under such headings, three of them repealed.
- Not captured: the French and Italian versions; the versions of other dates; the Federal Department of Finance's own ordinance on the same subject (SR 672.201.1), which Fedlex lists and to which Art. 24 points for the rules of procedure and the list of rates; the federal act on carrying out international tax agreements, on which the ordinance rests. Fedlex's data service lists files for this version in German, French and Italian and none in English.
- Language: the text is German and is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above. Capture notes are in square brackets and begin "Capture note".

---

"""
raw = REPO / f"raw/filings/{SLUG}-raw.md"
raw.write_text(header + body + "\n", encoding="utf-8")
print("raw written", raw.stat().st_size, "bytes;", len(body.split()), "words")

stub = f"""---
type: source
title: "Swiss ordinance on crediting foreign taxes at source (SR 672.201), version of 1 January 2024"
aliases: []
kind: filing
authors: ["Schweizerischer Bundesrat"]
publisher: "Fedlex, the publication platform for Swiss federal law"
published: 2024-01-01
url: {HTML_URL}
drive_id: {DRIVE}
raw: raw/filings/{SLUG}-raw.md
status: queued
tier:
ingested:
tags: [switzerland, tax, withholding-tax, tax-treaties, queued]
created: 2026-12-10
updated: 2026-12-10
---

# Swiss ordinance on crediting foreign taxes at source (SR 672.201), version of 1 January 2024

Queued, not yet filed. The Federal Council's Verordnung über die Anrechnung ausländischer Quellensteuern of 22 August 1967 in its consolidated version of 1 January 2024, the newest that Fedlex listed on 10 December 2026: 26 articles in German, 14 pages as a PDF. The date in the frontmatter is the date of that version. The text is captured in [[{SLUG}-raw]], about 3,400 words in 126 paragraphs numbered at capture. The PDF is in the Drive folder. It was read for the gap on [[withholding-tax]] about how Switzerland credits the tax another state keeps under a treaty: who can claim, up to what amount, where and by when. Read in full; the takeaways note is with the owner.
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
 f"- [[{SLUG}]]: the Federal Council's ordinance on crediting foreign taxes at source in its version of 1 January 2024, in German: who can claim the Swiss credit, its ceiling, the 100-franc threshold and the time limit. Read; waiting for the owner's reply to the takeaways note.\n")
p.write_text(t, encoding="utf-8")
p = W / "overview.md"; t = p.read_text(encoding="utf-8")
t = once(t, "Another 5 videos are captured and queued.",
 "Another 5 videos and one federal ordinance, on crediting foreign taxes at source, are captured and queued.")
p.write_text(t, encoding="utf-8")
p = W / "log.md"; t = p.read_text(encoding="utf-8").rstrip("\n")
t += f"""

## [2026-12-10] ingest | queue the ordinance on crediting foreign taxes at source

- As the owner approved, the next source after the overview of treaty limits is the Federal Council's ordinance on crediting foreign taxes at source.
- Captured: [[{SLUG}]], the Verordnung über die Anrechnung ausländischer Quellensteuern of 22 August 1967 in its version of 1 January 2024, the newest that Fedlex listed on the retrieval date, 26 articles in German, in 126 paragraphs numbered at capture. The capture has the same letters and digits, in order, as the web version's text. The PDF is in the Drive folder.
- Not captured: the Federal Department of Finance's own ordinance on the same subject (SR 672.201.1), to which this one points for the rules of procedure and the list of rates.
- Read in full.
- Not filed: the takeaways note is with the owner.
"""
p.write_text(t, encoding="utf-8")
print("index, overview, log updated")
