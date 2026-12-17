"""Write the raw capture and the queued stub for the Stamp Duties Act."""
import re
from pathlib import Path

REPO = Path("/home/user/investment-wiki")
SP = Path("/tmp/claude-0/s/731405281177/scratchpad")
SLUG = "swiss-stamp-duties-act-2024"
body = (SP / "fedlex/stg-body.md").read_text(encoding="utf-8").rstrip("\n")
last = max(int(m) for m in re.findall(r"^\[(\d+)\] ", body, flags=re.M))
assert last == 299, last

HTML_URL = "https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/1974/11_11_11/20240101/de/html/fedlex-data-admin-ch-eli-cc-1974-11_11_11-20240101-de-html-3.html"
PDF_URL = "https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/1974/11_11_11/20240101/de/pdf-a/fedlex-data-admin-ch-eli-cc-1974-11_11_11-20240101-de-pdf-a.pdf"
PDF10_URL = "https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/1974/11_11_11/20100101/de/pdf-a/fedlex-data-admin-ch-eli-cc-1974-11_11_11-20100101-de-pdf-a.pdf"

header = f"""# Raw capture: Swiss Federal Act on Stamp Duties, "Bundesgesetz über die Stempelabgaben (StG)", SR 641.10, version of 1 January 2024, with three provisions of the version of 1 January 2010

- Document: Bundesgesetz über die Stempelabgaben (StG) vom 27. Juni 1973, number 641.10 in the classified compilation of federal law (SR), consolidated version "Stand am 1. Januar 2024", in German, 30 pages as a PDF.
- Published on Fedlex, the publication platform for Swiss federal law. Identifier of the act there: https://fedlex.data.admin.ch/eli/cc/1974/11_11_11 .
- Which version: Fedlex's data service (https://fedlex.data.admin.ch/sparqlendpoint) was asked on the retrieval date for the consolidated versions of this act. The newest it listed is dated 1 January 2024; before it come 1 January 2023, 1 January 2022, 1 January 2020 and older ones. An amendment that has been passed and is not yet in force would not show in this text.
- Part A, the version of 1 January 2024, whole. Text source: {HTML_URL} (176,082 bytes, sha256 1b2dfa6091d7924654fa5f46fbdf0ef91b130a46cc9abbc97fbed693c77e6058). The same version as a PDF: {PDF_URL} (Drive file id 1ALnX_C7LnxmbM-0F01njDNVyj22n3FTT, 378,984 bytes, sha256 cb55f3c4486e08aba4cb18e288aa7d7c2bc266a3d6d126790034b9f78f72ad43).
- Part B, three provisions of the version of 1 January 2010 that were repealed with effect from 1 July 2010: {PDF10_URL} (Drive file id 19upRFT5bm6NS0XvKBIAdaWwqXSsDNGWP, 565,387 bytes, sha256 e5802690dc3437b81943e52144c0881c8223a4fc674c51036548f7e582a58e31). Fedlex lists this version as a PDF only.
- Retrieved: 2026-12-09
- Method, Part A: the web version (HTML) was downloaded from fedlex.data.admin.ch and converted by a script. Links, the icons beside them and the page's layout placeholders were dropped; runs of spaces were made one space. Nothing else was changed. Check: the letters and the digits of the capture, in order, are the same as those of the web version's text (44,934 letters, 5,949 digits), leaving aside the numbers in square brackets and the word "Fussnote" added here.
- Method, Part B: the PDF's text was taken with `pdftotext -layout`; the lines of each provision were joined and a word divided at a line end rejoined. In one place the extraction ran two words together ("Dievon"); they are set apart here as the PDF shows them.
- Reading aid: the numbers in square brackets, 1 to 299 in Part A and 300 to 306 in Part B, were added at capture and are not in the original. Each paragraph of an article (Absatz) has one, and the lettered and numbered items of a list stand as lines under the paragraph they belong to. A citation should name the article as well, which is the act's own way of pointing to a place.
- The paragraph number that the original prints as a superscript at the start of a paragraph is shown as a superscript digit (¹). A footnote call is shown as a number in curly brackets ({{12}}). The footnotes, which the web version sets under each article, follow the article here, each as a numbered paragraph that begins "Fussnote" and the footnote's own number. Most footnotes give the history of a provision: which act inserted, changed or repealed it, and from when.
- A provision shown as "…" is no longer in the text. Its footnote says why: in most cases a repeal, with the repealing act and the date.
- Headings: the act's own section and chapter headings are kept. An article's heading is the line that begins "Art.".
- Not captured: the French and Italian versions; the versions of other dates, apart from the three provisions in Part B. Fedlex lists files for the version of 1 January 2024 in German, French and Italian and none in English.
- Language: the text is German and is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above. Capture notes are in square brackets and begin "Capture note".

---

# Part A. Bundesgesetz über die Stempelabgaben (StG), Stand am 1. Januar 2024

"""

part_b = """

---

# Part B. Three provisions of the version of 1 January 2010 (Stand am 1. Januar 2010)

[Capture note: the version of 1 January 2024 shows Art. 13 paragraph 3 letter e, Art. 17 paragraph 4 and Art. 19 paragraph 2 as repealed with effect from 1 July 2010 (footnotes 79, 104 and 113 in Part A). Below is how the three read in the version of 1 January 2010, with their footnotes. Nothing else of that version is captured.]

[Capture note: from Art. 13 "Regel", paragraph 3, the list that begins "Effektenhändler sind:". Only letter e is captured.]

[300] e.{70} ausländische Mitglieder einer schweizerischen Börse für die an dieser Börse gehandelten inländischen Titel;

[301] Fussnote 70: Eingefügt durch Ziff. I des BB vom 19. März 1999 über dringliche Massnahmen im Bereich der Umsatzabgabe, in Kraft bis zum 31. Dez. 2002 (AS 1999 1287; BBl 1999 1025) und verlängert durch Ziff. I des BG vom 21. Juni 2002 bis zum 31. Dez. 2005 (AS 2002 3645; BBl 2002 3597). Fassung gemäss Ziff. I des BG vom 18. März 2005, in Kraft seit 1. Jan. 2006 (AS 2005 3577; BBl 2004 4899).

[Capture note: from Art. 17 "Regel", paragraph 4.]

[302] ⁴ Die von Effektenhändlern nach Artikel 13 Absatz 3 Buchstabe e geschuldete Abgabe wird durch die betreffende schweizerische Börse entrichtet.{95}

[303] Fussnote 95: Eingefügt durch Ziff. I des BB vom 19. März 1999 über dringliche Massnahmen im Bereich der Umsatzabgabe, in Kraft bis zum 31. Dez. 2002 (AS 1999 1287; BBl 1999 1025) und verlängert durch Ziff. I des BG vom 21. Juni 2002 bis zum 31. Dez. 2005 (AS 2002 3645; BBl 2002 3597). Fassung gemäss Ziff. I des BG vom 18. März 2005, in Kraft seit 1. Jan. 2006 (AS 2005 3577; BBl 2004 4899).

[Capture note: Art. 19{101} "Geschäfte mit ausländischen Banken und Börsenagenten", paragraphs 1 and 2, which are the whole article in that version.]

[304] ¹ Ist beim Abschluss eines Geschäftes eine ausländische Bank oder ein ausländischer Börsenagent Vertragspartei, so entfällt die diese Partei betreffende halbe Abgabe. Das Gleiche gilt für Titel, die von einer als Gegenpartei auftretenden Börse bei der Ausübung von standardisierten Derivaten übernommen oder geliefert werden.

[305] ² Die halbe Abgabe entfällt auch für das ausländische Mitglied einer inländischen Börse, soweit dieses Mitglied inländische Titel für eigene Rechnung handelt.

[306] Fussnote 101: Fassung gemäss Ziff. I des BG vom 18. März 2005, in Kraft seit 1. Jan. 2006 (AS 2005 3577; BBl 2004 4899).
"""

raw = REPO / f"raw/filings/{SLUG}-raw.md"
raw.write_text(header + body + part_b, encoding="utf-8")
words_a = len(body.split())
print("raw written", raw.stat().st_size, "bytes;", words_a, "words in Part A")

stub = f"""---
type: source
title: "Swiss Federal Act on Stamp Duties (StG, SR 641.10), version of 1 January 2024"
aliases: []
kind: filing
authors: ["Bundesversammlung der Schweizerischen Eidgenossenschaft"]
publisher: "Fedlex, the publication platform for Swiss federal law"
published: 2024-01-01
url: {HTML_URL}
drive_id: [1ALnX_C7LnxmbM-0F01njDNVyj22n3FTT, 19upRFT5bm6NS0XvKBIAdaWwqXSsDNGWP]
raw: raw/filings/{SLUG}-raw.md
status: queued
tier:
ingested:
tags: [switzerland, tax, stamp-duty, queued]
created: 2026-12-09
updated: 2026-12-09
---

# Swiss Federal Act on Stamp Duties (StG, SR 641.10), version of 1 January 2024

Queued, not yet filed. The Bundesgesetz über die Stempelabgaben of 27 June 1973 in its consolidated version of 1 January 2024, the newest that Fedlex listed on 9 December 2026: 61 articles in German, 30 pages as a PDF. The date in the frontmatter is the date of that version. The text is captured in [[{SLUG}-raw]], about 10,100 words in 299 paragraphs numbered at capture, with three provisions of the version of 1 January 2010 added as paragraphs 300 to 306 because the current text shows them only as repealed. Both PDFs are in the Drive folder. It was read for the gaps on [[swiss-securities-transfer-duty]]: today's rates, the list of securities dealers and the trade through a broker abroad. Read in full; the takeaways note is with the owner.
"""
(REPO / f"wiki/sources/{SLUG}.md").write_text(stub, encoding="utf-8")
print("stub written")
