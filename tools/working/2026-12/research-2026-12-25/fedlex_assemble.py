import hashlib, re, sys
from pathlib import Path
REPO = Path("/home/user/investment-wiki"); SP = Path("/tmp/claude-0/s/731405281177/scratchpad/fed")
B = "https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc"
ACTS = [
 ("bvv3", "swiss-pillar-3a-ordinance-bvv3-2025", "Swiss ordinance on the tax deduction of contributions to recognised forms of pension provision, pillar 3a, \"Verordnung über die steuerliche Abzugsberechtigung für Beiträge an anerkannte Vorsorgeformen (BVV 3)\"", "831.461.3", "1 January 2025", "an ordinance of the Federal Council",
  "1985/1778_1778_1778", f"{B}/1985/1778_1778_1778/20250101/de/html/fedlex-data-admin-ch-eli-cc-1985-1778_1778_1778-20250101-de-html-5.html",
  "The newest it listed is dated 1 June 2027, which lay in the future on the retrieval date; the one before it, dated 1 January 2025, is captured here, and older ones are dated 1 March 2024, 1 January 2024 and 1 January 2021."),
 ("bvv2", "swiss-occupational-pensions-ordinance-bvv2-2026", "Swiss ordinance on occupational old-age, survivors' and disability pension provision, \"Verordnung über die berufliche Alters-, Hinterlassenen- und Invalidenvorsorge (BVV 2)\"", "831.441.1", "1 August 2026", "an ordinance of the Federal Council",
  "1984/543_543_543", f"{B}/1984/543_543_543/20260801/de/html/fedlex-data-admin-ch-eli-cc-1984-543_543_543-20260801-de-html.html",
  "The newest it listed is dated 1 January 2027, which lay in the future on the retrieval date; the one before it, dated 1 August 2026, is captured here, and older ones are dated 1 January 2025 and 1 January 2024."),
 ("fidleg", "swiss-financial-services-act-2026", "Swiss Federal Act on Financial Services, \"Bundesgesetz über die Finanzdienstleistungen (Finanzdienstleistungsgesetz, FIDLEG)\"", "950.1", "1 October 2026", "a federal act",
  "2019/758", f"{B}/2019/758/20261001/de/html/fedlex-data-admin-ch-eli-cc-2019-758-20261001-de-html-3.html",
  "The newest it listed is dated 1 October 2026 and is captured here; older ones are dated 1 March 2024, 1 August 2021 and 1 February 2021."),
 ("sthg", "swiss-tax-harmonisation-act-2025", "Swiss Federal Act on the Harmonisation of the Direct Taxes of the Cantons and Communes, \"Bundesgesetz über die Harmonisierung der direkten Steuern der Kantone und Gemeinden (Steuerharmonisierungsgesetz, StHG)\"", "642.14", "1 January 2025", "a federal act",
  "1991/1256_1256_1256", f"{B}/1991/1256_1256_1256/20250101/de/html/fedlex-data-admin-ch-eli-cc-1991-1256_1256_1256-20250101-de-html-12.html",
  "It listed versions dated 1 January 2032, 1 January 2029 and 1 January 2028, all in the future on the retrieval date; the newest in force, dated 1 January 2025, is captured here."),
]
for key, slug, title, sr, stand, what, eli, url, versions in ACTS:
    body = (SP / f"{key}-body.md").read_text(encoding="utf-8").rstrip("\n")
    html = (SP / f"{key}.html").read_bytes()
    nums = [int(m) for m in re.findall(r"^\[(\d+)\] ", body, flags=re.M)]
    assert nums == list(range(1, len(nums) + 1)), (key, len(nums))
    arts = body.count("###### ")
    header = f"""# Raw capture: {title}, SR {sr}, version of {stand}

- Document: {what}, number {sr} in the classified compilation of federal law (SR), consolidated version "Stand am" {stand}, in German.
- Published on Fedlex, the publication platform for Swiss federal law. Identifier there: https://fedlex.data.admin.ch/eli/cc/{eli} .
- Which version: Fedlex's data service (https://fedlex.data.admin.ch/sparqlendpoint) was asked on the retrieval date for the consolidated versions of this text. {versions}
- Text source: {url} ({len(html):,} bytes, sha256 {hashlib.sha256(html).hexdigest()}). The PDF of the same version was not downloaded and nothing is stored in the Drive folder.
- Retrieved: 2026-12-25
- Method: the web version (HTML) was downloaded from fedlex.data.admin.ch and converted by the script used for the earlier Swiss acts (`tools/working/2026-12/fedlex_build3.py`). Links, the icons beside them and the page's layout placeholders were dropped; runs of spaces were made one space. Nothing else was changed. Check: the letters and the digits of the capture, in order, are the same as those of the web version's text ({len(re.sub(r'[^A-Za-z]', '', body)):,} unaccented letters in the capture).
- Reading aid: the numbers in square brackets, 1 to {len(nums)}, were added at capture and are not in the original. Each paragraph of an article (Absatz) has one, and the lettered and numbered items of a list stay with the paragraph that opens them. A wiki page cites them as "para. N".
- The paragraph number that the original prints as a superscript at the start of a paragraph is shown as a superscript digit (¹); a number such as "2bis" stays as printed. A footnote call is shown as a number in curly brackets, and the footnote itself as a paragraph that begins "Fussnote".
- A provision shown as "…" is no longer in the text. Its footnote says why.
- Headings: the text's own headings are kept. An article's heading is the line that begins "Art."; the capture has {arts} such lines.
- Not captured: the French and Italian versions; the versions of other dates; tables and formulas only as the conversion script renders them; annexes only as far as the web version carries them as text.
- Language: the text is German and is left as it is. Nothing here is translated.

Everything below this line is the text as published, unedited apart from what is listed above. Capture notes are in square brackets and begin "Capture note".

---

"""
    raw = REPO / f"raw/filings/{slug}-raw.md"
    assert not raw.exists(), raw
    raw.write_text(header + body + "\n", encoding="utf-8")
    print(slug, raw.stat().st_size, "bytes;", len(body.split()), "words;", len(nums), "paragraphs;", arts, "articles")
