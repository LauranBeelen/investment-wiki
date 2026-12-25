import hashlib, re, sys
from pathlib import Path
REPO = Path("/home/user/investment-wiki"); SP = Path("/tmp/claude-0/s/731405281177/scratchpad/fed3")
B = "https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc"
ACTS = [
 ("fzg", "swiss-vested-benefits-act-fzg-2024", "Swiss Federal Act on Vested Benefits in Occupational Old-Age, Survivors' and Disability Pension Provision, \"Bundesgesetz über die Freizügigkeit in der beruflichen Alters-, Hinterlassenen- und Invalidenvorsorge (Freizügigkeitsgesetz, FZG)\"", "831.42", "1 January 2024", "a federal act",
  "1994/2386_2386_2386", f"{B}/1994/2386_2386_2386/20240101/de/html/fedlex-data-admin-ch-eli-cc-1994-2386_2386_2386-20240101-de-html-3.html",
  "The newest it listed is dated 1 January 2024 and is captured here; older ones are dated 1 January 2022 and 1 January 2021."),
]
CHECK = {
 "fzg": "Check: the letters and the digits of the capture, in order, are the same as those of the web version's text.",
}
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
- Method: the web version (HTML) was downloaded from fedlex.data.admin.ch and converted by the script used for the earlier Swiss acts (`tools/working/2026-12/fedlex_build3.py`). Links, the icons beside them and the page's layout placeholders were dropped; runs of spaces were made one space. Nothing else was changed. {CHECK[key]}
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
