"""Write the two raw captures and the queued stubs into the repo."""
import re
import sys
from pathlib import Path

build = Path(sys.argv[1])
repo = Path(sys.argv[2])
layout_schema = Path(sys.argv[3]).read_text(encoding="utf-8")

S36 = "estv-circular-36-securities-trading-2012"
S12 = "estv-circular-12-transfer-duty-2011"

# ------------------------------------------------------------------ raw 36
body36 = (build / "ks36-body.md").read_text(encoding="utf-8").rstrip("\n")
n36 = len(re.findall(r"^\[\d+\] ", body36, re.M))
raw36 = f"""# Raw capture: Swiss Federal Tax Administration, circular no. 36, "Gewerbsmässiger Wertschriftenhandel" (27 July 2012)

- Document: Kreisschreiben Nr. 36, "Gewerbsmässiger Wertschriftenhandel", Bern, 27. Juli 2012, document number 1-036-D-2012-d, 8 pages, in German. Its last section says it replaces Kreisschreiben Nr. 8 of 21 June 2005.
- Publisher: Eidgenössische Steuerverwaltung ESTV (Swiss Federal Tax Administration), Hauptabteilung Direkte Bundessteuer, Verrechnungssteuer, Stempelabgaben. Series: Direkte Bundessteuer (direct federal tax).
- List page: https://www.estv.admin.ch/de/kreisschreiben-direkten-bundessteuer . The circular stood on that list on the retrieval date; the list shows the date 10 October 2023 beside the entry.
- PDF: https://www.estv.admin.ch/dam/de/sd-web/oOz28af293pZ/dbst-ks-2012-1-036-d-de.pdf (Drive file id 12N8eQGWCXWwXFkbIAyes0SbNyBnZrxrM, 260,863 bytes, sha256 9f1d4a9d70a7049cbb9d91050fd1e1d538d8f6f0accddde8574c1008e6773841). The same file, byte for byte, is served at https://www.estv2.admin.ch/dvs/kreisschreiben/dbst-ks-2012-1-036-d-de.pdf .
- Retrieved: 2026-12-09
- Method: the PDF was downloaded from www.estv.admin.ch and its text taken with `pdftotext -layout`. Page numbers were removed, the lines of each paragraph joined, words divided at a line end rejoined, and a paragraph that runs over a page break put back together.
- Reading aid: the number in square brackets at the start of a paragraph is a running paragraph number added at capture, {n36} in all. It is not in the original. Each item of a list has its own number. The circular's own section numbers ("4.3.2") are kept in the headings.
- Footnotes: a footnote mark appears in the text as a bare number after a word ("1990 1 über", "werden darf 3."). The five footnotes are collected at the end as paragraphs 52 to 56.
- Not captured: the letterhead and address block of page 1 and the table of contents.
- Language: the text is German and is left as it is. Nothing here is translated.

Everything below this line is the extracted text, unedited apart from what is listed above. Capture notes are in square brackets and begin "Capture note".

---

[Capture note: title block of page 1. "Direkte Bundessteuer. Bern, 27. Juli 2012. Kreisschreiben Nr. 36. Gewerbsmässiger Wertschriftenhandel". The table of contents follows in the original and is left out.]

{body36}
"""
(repo / "raw/filings" / f"{S36}-raw.md").write_text(raw36, encoding="utf-8")

# ------------------------------------------------------------------ raw 12
body12 = (build / "ks12-body.md").read_text(encoding="utf-8").rstrip("\n")
abbr = (build / "ks12-abbr.txt").read_text(encoding="utf-8").rstrip("\n")
labels = (build / "ks12-schema-labels.txt").read_text(encoding="utf-8").rstrip("\n").split("\n")
labels = [l for l in labels if l != "1"]
# the four footnotes of the schema, from the -layout text, which keeps them in order
tail = layout_schema[layout_schema.index("1 Mini-Futures auf Aktien"):]
tail = re.sub(r"\s+", " ", tail.replace("\f", " ")).strip()
m = re.match(r"1 (Mini-Futures.*?Abs\. 2/3\)\.) 2 (Rohstoffe.*?Edelmetalle\.) 3 (Sofern.*?Abs\. 3\)\.) 4 (Von einem.*?StG\)\.)$", tail)
assert m, tail[:200]
foot = [m.group(i) for i in range(1, 5)]
raw12 = f"""# Raw capture: Swiss Federal Tax Administration, circular no. 12, "Umsatzabgabe" (10 March 2011), with its schema on derivatives

- Document: Kreisschreiben Nr. 12, "Umsatzabgabe", Bern, 10. März 2011, document number 1-012-S-2011-d, 34 pages, in German. Its first paragraph says it replaces the edition of 20 December 2005. The list page says the circular is completed by the schema captured here as Part B.
- Publisher: Eidgenössische Steuerverwaltung ESTV (Swiss Federal Tax Administration), Hauptabteilung Direkte Bundessteuer, Verrechnungssteuer, Stempelabgaben. Series: Stempelabgaben (stamp duties).
- List page: https://www.estv.admin.ch/de/kreisschreiben-stempelabgaben . The circular and the schema stood on that list on the retrieval date; the list shows the date 10 October 2023 beside the entry.
- Part A, the circular: https://www.estv.admin.ch/dam/de/sd-web/fAxNm-AJNOVW/dbst-ks-2011-1-012-s-de.pdf (Drive file id 1WMuJxYUeb7qSFkofeMlLSxD3PQ2pFawg, 471,351 bytes, sha256 f4cabdf842b6c4569e9aae80bc9e5ae1a9b8c1e603cb95534f8735cd4ce1fee4). The same file, byte for byte, is served at https://www.estv2.admin.ch/dvs/kreisschreiben/dbst-ks-2011-1-012-s-de.pdf .
- Part B, the schema "Umsatzabgabe (UA) bei derivativen Finanzinstrumenten im Sekundärmarkt", one page: https://www.estv.admin.ch/dam/de/sd-web/FcdvqculJq4-/dbst-ks-2011-1-012-s-schema-de.pdf (Drive file id 1TrOepfkwhTSp2446YjBltkCZVKQj16UB, 77,398 bytes, sha256 dd52c6ac99a9a9495932ebc0068bf426bdf0dce0b879fcb9739c10de8eae4a45).
- Retrieved: 2026-12-09
- Method: the PDFs were downloaded from www.estv.admin.ch and their text taken with `pdftotext -layout` (the labels of Part B without `-layout`). Page numbers were removed, the lines of each paragraph joined, words divided at a line end rejoined, and a paragraph that runs over a page break put back together. Bullet marks set in a symbol font were replaced by a dash.
- Reading aid, Part A: the number in square brackets is the circular's own marginal number, 1 to 117, printed in the right margin of the original and cited inside the circular as "Ziffer". It is placed at the start of the paragraph or list item beside which it stands. Where it stands beside a heading, it is placed at the start of the first paragraph under that heading. A paragraph without a number belongs to the marginal number above it. The circular's own section numbers ("6.2.1") are kept in the headings.
- Reading aid, Part B: the numbers 118 to 121 were added at capture for the schema's four footnotes. They are not in the original.
- Tables and the diagram: the two tables of half duties (marginal numbers 80 and 81), the diagram of an example (82) and the list under it are shown as blocks with the column layout of the extracted text. A cell value that the extraction put on the line between a row label's two lines belongs to that label. The diagram's arrows are graphics and are not in the text.
- Line breaks inside a paragraph are not kept. In a few places the original sets a short line of its own, such as a label in brackets or a sub-heading, without space around it; such a line may stand joined to its neighbour here.
- Not captured: the letterhead and address block of page 1; the table of contents; the bars in the left margin that mark changes against the 2005 edition (they are not in the text layer); the arrows of the flow chart in Part B, without which the chart's logic cannot be read from the text. For the chart, see the PDF in Drive.
- Language: the text is German and is left as it is. Nothing here is translated.

Everything below this line is the extracted text, unedited apart from what is listed above. Capture notes are in square brackets and begin "Capture note".

---

# Part A. Kreisschreiben Nr. 12, Umsatzabgabe

[Capture note: title block of page 1. "Stempelabgaben. Bern, 10. März 2011. Kreisschreiben Nr. 12. Umsatzabgabe". The table of contents follows in the original and is left out.]

## Abkürzungen

```text
{abbr}
```

{body12}

# Part B. Schema: Umsatzabgabe (UA) bei derivativen Finanzinstrumenten im Sekundärmarkt

[Capture note: a one-page flow chart. It leads from four groups of products at the top (capital-protected products; reverse convertibles and discount certificates; index and basket certificates; futures) through yes/no questions to one of two results at the bottom, "nicht der UA unterliegend" or "der UA unterliegend". The text layer holds only the labels of the boxes, in the order below. The arrows are not captured, so the order of the labels says nothing about the chart's logic.]

```text
{chr(10).join(labels)}
```

[Capture note: the four footnotes of the schema follow. In the chart, footnote 1 is called at "Hebel ≥ 4", footnote 2 at "Übrige", footnote 3 at "Ja" and footnote 4 at "Nein" under "Emittent in Schweiz / Liechtenstein".]

[118] Fussnote 1: {foot[0]}

[119] Fussnote 2: {foot[1]}

[120] Fussnote 3: {foot[2]}

[121] Fussnote 4: {foot[3]}
"""
(repo / "raw/filings" / f"{S12}-raw.md").write_text(raw12, encoding="utf-8")

# ------------------------------------------------------------------ stubs
def stub(slug, title, published, url, drive, text):
    return f"""---
type: source
title: "{title}"
aliases: []
kind: filing
authors: ["Eidgenössische Steuerverwaltung ESTV"]
publisher: "Swiss Federal Tax Administration (Eidgenössische Steuerverwaltung ESTV)"
published: {published}
url: {url}
drive_id: {drive}
raw: raw/filings/{slug}-raw.md
status: queued
tier:
ingested:
tags: [switzerland, tax, queued]
created: 2026-12-09
updated: 2026-12-09
---

# {title}

{text}
"""

T36 = "Swiss Federal Tax Administration, circular no. 36: when private securities trading counts as a business (2012)"
T12 = "Swiss Federal Tax Administration, circular no. 12: the securities transfer duty (2011)"
(repo / "wiki/sources" / f"{S36}.md").write_text(stub(
    S36, T36, "2012-07-27",
    "https://www.estv.admin.ch/dam/de/sd-web/oOz28af293pZ/dbst-ks-2012-1-036-d-de.pdf",
    "12N8eQGWCXWwXFkbIAyes0SbNyBnZrxrM",
    f"Queued, not yet filed. Kreisschreiben Nr. 36, \"Gewerbsmässiger Wertschriftenhandel\", of 27 July 2012: eight pages in German from the direct federal tax series, on telling the private management of one's own securities from trading them as a business. The PDF is in the Drive folder; its text is captured in [[{S36}-raw]] with {n36} numbered paragraphs, about 2,600 words. It was read for the Swiss gaps on [[day-trading]], [[leverage]] and [[llm-trading-agents]]. Read in full; the takeaways note is with the owner."),
    encoding="utf-8")
(repo / "wiki/sources" / f"{S12}.md").write_text(stub(
    S12, T12, "2011-03-10",
    "https://www.estv.admin.ch/dam/de/sd-web/fAxNm-AJNOVW/dbst-ks-2011-1-012-s-de.pdf",
    "[1WMuJxYUeb7qSFkofeMlLSxD3PQ2pFawg, 1TrOepfkwhTSp2446YjBltkCZVKQj16UB]",
    f"Queued, not yet filed. Kreisschreiben Nr. 12, \"Umsatzabgabe\", of 10 March 2011: 34 pages in German from the stamp duties series, on the duty charged when securities change hands through a Swiss securities dealer, with a one-page schema on derivatives. Both PDFs are in the Drive folder; the text is captured in [[{S12}-raw]] under the circular's own 117 marginal numbers, about 7,700 words. It was read for the Swiss gaps on [[interactive-brokers]] and [[etfs-for-european-investors]]. Read in full; the takeaways note is with the owner."),
    encoding="utf-8")
print("raw 36:", n36, "paragraphs;", len(raw36.split()), "words")
print("raw 12:", len(re.findall(r"^\[\d+\] ", raw12, re.M)), "numbered;", len(raw12.split()), "words")
