import re, pathlib
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
RAW = pathlib.Path("/home/user/investment-wiki/raw")
L93 = {}
for line in (RAW / "articles/berkshire-letter-1993-raw.md").read_text(encoding="utf-8").split("\n"):
    m = re.match(r"\[(\d+)\] (.*)", line)
    if m:
        L93[int(m.group(1))] = m.group(2)
def q(n, s):
    assert s in L93[n], (n, s)
    return '"' + s + '"'
def c93(loc): return f"([[berkshire-letter-1993|Buffett letter 1993]], {loc})"
def c11(loc): return f"([[berkshire-letter-2011|Buffett letter 2011]], {loc})"
def nc(loc): return f"([[nobel-2017-thaler-background|Nobel committee 2017]], {loc})"
assert "index fund" in L93[102] and "five to ten" in L93[103]

p = Page("concepts/index-funds.md")
p.line_after("- Authority is borrowed.",
    "- The phrase Crosshill uses is in Buffett's letter for 1993, twenty years before the letter for 2013. An investor who does not understand the economics of particular businesses should hold a large number of shares and buy over time, and by buying an index fund at intervals can do better than most professionals " + c93("para. 102") + ". The advice has a second half. For an investor who can judge businesses and find five to ten sensibly priced ones, " + q(103, "conventional diversification makes no sense for you") + " " + c93("para. 103") + ". The letter gives no evidence, names no fund and does not mention cost.")
p.save()

p = Page("concepts/stock-return-skew.md")
p.line_after("> The creators and Buffett start from the same fact",
    "> Added 17 December 2026: the wiki now holds that first-hand source, and it carries both rules. In his letter for 1993 the investor who does not understand businesses should own many shares, bought over time, for example through an index fund " + c93("para. 102") + ", and the investor who can judge them should hold five to ten " + c93("para. 103") + ". On that reading the two rules are for different investors and do not conflict. The letter leaves it to readers to say which kind they are. How private investors who pick shares have done is on [[investor-behaviour]].")
p.save()

p = Page("concepts/funded-pensions.md")
p.before("## Switzerland\n",
    "## What research says about compulsory and automatic saving\n\n"
    "From the Nobel committee's survey of Richard Thaler's work ([[nobel-2017-thaler-background|Nobel committee 2017]]; tier 2, a survey that reports other studies' results).\n\n"
    "- A model of a far-sighted planner and a short-sighted doer inside each person predicts that a mandatory pension plan raises total saving, and a study of 2014 supports the prediction " + nc("p. 15") + ".\n"
    "- In Denmark, automatic-enrolment plans \"neither crowd-out other savings nor increase debt\" " + nc("p. 17") + ".\n"
    "- Sweden's Premium Pension system lets people choose funds for part of their public pension. A study of 2004 uses it to show that the way the choice is set up shapes the outcome; the paper gives no figures " + nc("p. 17") + ".\n"
    "- The paper says nothing about Switzerland. How defaults work in workplace plans is on [[tax-advantaged-accounts]].\n\n")
p.save()

p = Page("concepts/dollar-cost-averaging.md")
p.before("### Buying in a drawdown\n",
    "**Two tier 2 sources on the habit.** Buffett's letter for 1993 tells the investor who does not understand businesses to hold many shares and to " + q(102, "space out his purchases") + " " + c93("para. 102") + ". He gives no reason, and no comparison with investing a sum at once. The research on saving gives a reason for fixing the habit in advance: people plan to save later and do not when the time comes, and schemes that commit them ahead of time have raised saving " + nc("pp. 13 and 17") + ". Neither source compares a lump sum with averaging.\n\n")
p.save()

p = Page("concepts/long-run-asset-returns.md")
p.line_after("| 8.5% a year, an S&P 500 index fund, 2008 to 2017",
    "| 5.7% a year, rolling US Treasury bills, 1965 to 2011 | Before inflation and tax. By his arithmetic nothing was left after 4.3 points of inflation and 1.4 of tax at a 25% rate | [[berkshire-letter-2011\\|Buffett letter 2011]], p. 17. Tier 2, figures given with no named source |\n"
    "| 9.2% a year, the S&P 500 with dividends, 1965 to 2011 | Before inflation and costs | [[berkshire-letter-2011\\|Buffett letter 2011]], p. 1. Tier 2 |")
p.save()

p = Page("log.md")
p.text = p.text.rstrip("\n") + """

## [2026-12-17] ingest | Third research batch, follow-up on five more pages

- The pages the previous entry listed as not done are now updated from the same five sources: [[index-funds]] (the advice of 1993 to the investor who does not understand businesses, with its other half for the one who does), [[stock-return-skew]] (the conflict callout now has its first-hand source, which carries both rules), [[funded-pensions]] (compulsory and automatic saving in the research), [[dollar-cost-averaging]] (buying over time, and the research on committing in advance) and [[long-run-asset-returns]] (two US figures for 1965 to 2011 in the table of other return figures).
- No new source and no new conflict.
"""
DONE.append(p)
for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print("pages written:", len(DONE))
