src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
import re
ids = {
 "odean-reluctant-to-realize-losses-1998": "1Y8MJXhgLm_tvnAWpCsufsbcLvjsg8SiP",
 "shiller-nobel-lecture-2013": "1_wx7Fo7jzhGZ0mM_PW2skH5ca9Hg8cSS",
 "fama-nobel-lecture-2013": "10nVAYsxYmDspubfqBrGfISiF9B841Ro6",
 "markowitz-nobel-lecture-1990": "1B2hJBURM50pDV8_5NsogI9QJwVhrpcyc",
 "berkshire-owners-manual": "1s3ly6odR25uC-ektcOZrDkHIkr5TvnqK",
}
for s, i in ids.items():
    path = ROOT / "sources" / f"{s}.md"
    t = path.read_text(encoding="utf-8")
    t2, n = re.subn(r"(?m)^drive_id:\s*$", f"drive_id: {i}", t, count=1)
    assert n == 1, (s, n)
    path.write_text(t2, encoding="utf-8")

p = Page("index.md")
p.line_after(
    "- [[berkshire-letter-2017]]:",
    """- [[berkshire-owners-manual]]: Buffett's booklet for Berkshire's shareholders, first issued in 1996 and read in a later undated version: how he defines intrinsic value and how he runs the company.
- [[odean-reluctant-to-realize-losses-1998]]: Odean's study of 10,000 accounts at a discount broker, 1987 to 1993: investors sold winners sooner than losers, and the winners went on to do better.
- [[fama-nobel-lecture-2013]]: Eugene Fama's prize lecture: market efficiency in his own account, no reliable way to predict falls, and what he concedes on momentum and value.
- [[shiller-nobel-lecture-2013]]: Robert Shiller's prize lecture: prices that swing more than dividends justify, his definition of a bubble, and US home prices.
- [[markowitz-nobel-lecture-1990]]: Harry Markowitz's prize lecture on why investors diversify and how far average and variability capture what they want. Theory.
- [[nobel-1997-derivatives-background]]: The Royal Swedish Academy's background text for the 1997 prize: what options are and what decides their value. Theory and history to 1997.""",
)
p.line_after(
    "- [[leverage]]:",
    "- [[options]]: What an option is and what decides its value, from one source of 1997. Nothing yet on outcomes or costs.",
)
p.save()
for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
