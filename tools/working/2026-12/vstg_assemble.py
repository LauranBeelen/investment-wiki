"""Write the raw capture and the queued stub for the Withholding Tax Act."""
import re
from pathlib import Path

REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad")
SLUG = "swiss-withholding-tax-act-2025"
body = (SP / "vstg/body.md").read_text(encoding="utf-8").rstrip("\n")
nums = [int(m) for m in re.findall(r"^\[(\d+)\] ", body, flags=re.M)]
assert nums == list(range(1, 377)), (len(nums), nums[-1])
assert body.count("###### ") == 83, body.count("###### ")
assert body.count("¬") == 1

B = "https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/1966/371_385_384/20250101/de"
HTML_URL = f"{B}/html/fedlex-data-admin-ch-eli-cc-1966-371_385_384-20250101-de-html-11.html"
PDF_URL = f"{B}/pdf-a/fedlex-data-admin-ch-eli-cc-1966-371_385_384-20250101-de-pdf-a-3.pdf"
DRIVE = "1rHi2MJXJF27J9zotkVuiTbxZfg_kYo7x"

header = f"""# Raw capture: Swiss Federal Act on Withholding Tax, "Bundesgesetz über die Verrechnungssteuer (Verrechnungssteuergesetz, VStG)", SR 642.21, version of 1 January 2025

- Document: Bundesgesetz über die Verrechnungssteuer (Verrechnungssteuergesetz, VStG) vom 13. Oktober 1965, number 642.21 in the classified compilation of federal law (SR), consolidated version "Stand am 1. Januar 2025", in German, 36 pages as a PDF.
- Published on Fedlex, the publication platform for Swiss federal law. Identifier of the act there: https://fedlex.data.admin.ch/eli/cc/1966/371_385_384 .
- Which version: Fedlex's data service (https://fedlex.data.admin.ch/sparqlendpoint) was asked on the retrieval date for the consolidated versions of this act. The newest it listed is dated 1 January 2025; before it come 1 January 2024, 1 February 2023, 1 January 2023, 1 September 2022, 1 January 2022, 1 January 2020 and older ones. It listed no version with a later date. An amendment that has been passed and is not yet in force would not show in this text.
- Text source: {HTML_URL} (185,991 bytes, sha256 7096e87f062667fa35ea0651cfdf8c006acc93416765117274d7b4ea6772a469). The same version as a PDF: {PDF_URL} (Drive file id {DRIVE}, 450,326 bytes, sha256 2e0a6c9dc1434fc12ad484801f3e8e016da44b53cfa583da9bd3084c781524a0).
- Retrieved: 2026-12-10
- Method: the web version (HTML) was downloaded from fedlex.data.admin.ch and converted by a script. Links, the icons beside them and the page's layout placeholders were dropped; runs of spaces were made one space. Nothing else was changed. Check: the letters and the digits of the capture, in order, are the same as those of the web version's text (59,627 letters, 5,417 digits), leaving aside the numbers in square brackets and the word "Fussnote" added here.
- Reading aid: the numbers in square brackets, 1 to 376, were added at capture and are not in the original. Each paragraph of an article (Absatz) has one, and the lettered and numbered items of a list stand as lines under the paragraph they belong to. A citation should name the article as well, which is the act's own way of pointing to a place.
- The paragraph number that the original prints as a superscript at the start of a paragraph is shown as a superscript digit (¹); a number such as "2bis" stays as printed. A footnote call is shown as a number in curly brackets ({{12}}). The footnotes, which the web version sets under each article, follow the article here, each as a numbered paragraph that begins "Fussnote" and the footnote's own number. Most footnotes give the history of a provision: which act inserted, changed or repealed it, and from when.
- A provision shown as "…" is no longer in the text. Its footnote says why: in most cases a repeal, with the repealing act and the date.
- Headings: the act's own headings are kept, the marginal headings included, which the web version sets above the articles they cover. An article's heading is the line that begins "Art.". The act has 83 articles under such headings.
- One oddity of the web version is left as it is: in paragraph 116 (Art. 16 paragraph 2bis letter b) the word "Ausführungsbestimmungen" carries a "¬" sign inside it.
- Not captured: the French and Italian versions; the versions of other dates; the ordinance that carries the act out (Verrechnungssteuerverordnung), to which the act leaves several points. Fedlex's data service lists files for this version in German, French and Italian and none in English.
- Language: the text is German and is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above. Capture notes are in square brackets and begin "Capture note".

---

"""

raw = REPO / f"raw/filings/{SLUG}-raw.md"
raw.write_text(header + body + "\n", encoding="utf-8")
words = len(body.split())
print("raw written", raw.stat().st_size, "bytes;", words, "words")

stub = f"""---
type: source
title: "Swiss Federal Act on Withholding Tax (VStG, SR 642.21), version of 1 January 2025"
aliases: []
kind: filing
authors: ["Bundesversammlung der Schweizerischen Eidgenossenschaft"]
publisher: "Fedlex, the publication platform for Swiss federal law"
published: 2025-01-01
url: {HTML_URL}
drive_id: {DRIVE}
raw: raw/filings/{SLUG}-raw.md
status: queued
tier:
ingested:
tags: [switzerland, tax, withholding-tax, queued]
created: 2026-12-10
updated: 2026-12-10
---

# Swiss Federal Act on Withholding Tax (VStG, SR 642.21), version of 1 January 2025

Queued, not yet filed. The Bundesgesetz über die Verrechnungssteuer of 13 October 1965 in its consolidated version of 1 January 2025, the newest that Fedlex listed on 10 December 2026: 83 articles in German, 36 pages as a PDF. The date in the frontmatter is the date of that version. The text is captured in [[{SLUG}-raw]], about 12,000 words in 376 paragraphs numbered at capture. The PDF is in the Drive folder. It was read for the first gap on [[withholding-tax]]: what Switzerland's own withholding tax is levied on, at what rate, and how a resident gets it back. The articles on what is taxed, the rates and the refund (Art. 1 to 5, 9 to 16, 21 to 33 and 48 to 56) were read in full and the rest was skimmed; the takeaways note is with the owner.
"""
(REPO / f"wiki/sources/{SLUG}.md").write_text(stub, encoding="utf-8")
print("stub written")
