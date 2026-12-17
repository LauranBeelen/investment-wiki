hdr = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/rw7.py").read().split("LA = paras(")[0]
exec(hdr)

GB = transcript("transcripts/google-talk-greenblatt-little-book-raw.md")


def gb(loc): return f"([[google-talk-greenblatt-little-book|Greenblatt Google talk]], {loc})"


for ts, s in [("08:58", "2,000 largest companies in the US"), ("08:58", "1992 to 2012"), ("10:01", "38%"), ("18:23", "up 18% per year"),
              ("18:23", "2000 to 2010"), ("19:24", "97%"), ("19:24", "79%"), ("19:24", "47%"), ("22:01", "at least 20"),
              ("22:01", "30 or 50 stocks"), ("22:33", "59%"), ("23:05", "62%"), ("23:05", "84%"), ("22:01", "every quarter")]:
    qt(GB, ts, s, span=1)

p = Page("concepts/strategy-decay.md")
p.before("## Telling that a strategy is broken\n",
    "### An edge that lasts because it hurts: Greenblatt\n\n"
    "Joel Greenblatt, a value fund manager (tier 3: he sells funds built on the method he defends, and the talk shows no record).\n\n"
    "- **Why it is not traded away.** If his method worked every month and every year, " + qt(GB, "11:07", "everyone would do it it would stop working") + ". It does not work every year, and in his account that is why it survives " + gb("11:07") + ".\n"
    "- **The cost of waiting.** A bargain that pays at some point in the next two or three years comes with the chance that " + qt(GB, "13:42", "you could lose 20% of your money while you're waiting") + " " + gb("13:42") + ". Those who must show results sooner will not hold it.\n"
    "- **Where he would not know.** Of momentum he says that after two or three bad years he could not tell a rule that is out of favour from one of which the truth is " + qt(GB, "12:08", "it's a crowded trade it's degraded") + " " + gb("12:08") + ". That is the doubt of the next section.\n"
    "- **Set beside Alvarez.** Alvarez expects a published trading rule to lose its edge within months, and also says that discomfort protects an edge. Greenblatt's claim is the second of these applied to valuation over years. Neither shows a measurement (this page's reading).\n\n")
p.save()

p = Page("concepts/investor-behaviour.md")
p.before("### What trading cost households at one broker\n",
    "- A third, with the study unnamed. Joel Greenblatt: the best US mutual fund of 2000 to 2010 was up 18% a year, and its average investor, weighted by when the money was in the fund, " + qt(GB, "18:23", "managed to lose 11% a year") + " " + gb("18:23–18:54") + ". He names neither the fund nor the study. Tier 3.\n\n")
p.save()

p = Page("concepts/index-funds.md")
p.line_after("- **One reason offered: skill that is high and even.**",
    "- **Why good managers are hard to hold.** Joel Greenblatt: of the institutional managers with the best ten-year records for 2000 to 2010, 97% spent at least three of those years in the bottom half of performance, 79% in the bottom quarter and 47% in the bottom tenth " + gb("19:24–19:57") + ". No study is named. Choosing a manager by past returns, he says, is " + qt(GB, "19:57", "chasing your tail") + " " + gb("19:57") + ". Tier 3.")
p.line_after("- **An academic with ties to fund companies:**",
    "- **A manager who sells the opposite:** Joel Greenblatt, citing Buffett: " + qt(GB, "00:37", "the vast majority of people should index and I agree with him") + " " + gb("00:37") + ". He adds that neither of them does so himself.")
p.save()

p = Page("concepts/systematic-investing.md")
p.before("## Criticisms and limits\n",
    "### A value manager's ranking, without the ranking: Greenblatt\n\n"
    "- **What he says he tested.** His firm valued the 2,000 largest US companies each day from 1992 to 2012 and ranked them by their discount to its estimate of value. The cheapest hundredth returned 38% on average over the following year, and the return fell step by step as the price rose " + gb("08:58–10:01") + ". The chart is not in the capture, and no costs or taxes are stated.\n"
    "- **The one rule he states.** Customers of an earlier service of his had to choose at least 20 shares from a ranked list of 30 or 50 and update every quarter " + gb("22:01") + ". Over two years, which he does not date, those who chose for themselves gained 59%, the accounts that bought the list automatically 84%, and the S&P 500 62% " + gb("22:33–23:05") + ". His reading is that the customers' own choices cost them more than the whole advantage of the list.\n"
    "- **The ranking is not given.** Asked for an open version of his measures, he answers " + qt(GB, "54:16", "I think I'm a nice guy but not that nice") + " " + gb("54:16") + ".\n"
    "- Tier 3 and a seller's own results: his firm sells funds that hold the cheap shares and sell the dear ones short. Nothing here can be reproduced.\n\n")
p.save()

p = Page("concepts/margin-of-safety.md")
p.line_after("- **A version in odds.**",
    "- **In a fund manager's summary of Graham:** " + qt(GB, "31:55", "figure out what it's worth pay a lot less") + " " + gb("31:55") + ". No numbers here either. Tier 3.")
p.save()

p = Page("concepts/asset-allocation.md")
p.line_after("- **Few holdings.**",
    "- **What concentration was like for one who practised it.** Joel Greenblatt says of his first ten years that " + qt(GB, "34:01", "six or eight names were 80% of our portfolio") + " " + gb("34:01") + ", and that every two to three years he and his partner woke to find " + qt(GB, "35:05", "we just lost 20 or 30% of our net worth") + " " + gb("35:05") + ". He gives it as the reason he now runs spread portfolios for other people's money. Tier 3; no record is shown.")
p.save()

p = Page("index.md")
p.line_after("- [[google-talk-meb-faber-global-asset-allocation]]:",
    "- [[google-talk-greenblatt-little-book]]: Joel Greenblatt's talk, 2017: why a value method can stay public and keep working, what his customers' own choices cost them, and his firm's tests. The ranking rule itself is not stated.")
p.save()

p = Page("analyses/source-suggestions-2026-12.md")
p.line_after("| [[berkshire-letter-2014]] | Berkshire Hathaway's own site |",
    "| [[google-talk-greenblatt-little-book]] | YouTube | Read in the tenth batch, tier 3. The ranking rule of his book is not in the talk; the book itself would be needed for a strategy page | [[systematic-investing]], [[strategy-decay]] |")
p.save()

p = Page("overview.md")
p.sub("The wiki rests on 110 sources:", "The wiki rests on 111 sources:")
p.sub("42 YouTube videos", "43 YouTube videos")
p.sub("| 3, informed commentary | 22 |", "| 3, informed commentary | 23 |")
p.sub("Talks by Burton Malkiel, Michael Mauboussin and Mebane Faber, and an interview with Jeremy Siegel |",
      "Talks by Burton Malkiel, Michael Mauboussin, Mebane Faber and Joel Greenblatt, and an interview with Jeremy Siegel |")
p.save()

p = Page("log.md")
p.text = p.text.rstrip("\n") + """

## [2026-12-17] ingest | Tenth research batch (one source), and the overview

End of the second research stretch.

- Source: [[google-talk-greenblatt-little-book]] (tier 3: a professional investor in an unreviewed talk, who sells funds built on the method and wrote the books; every figure is his spoken summary of his own tests).
- Changed: [[strategy-decay]] (a view that a known method lasts because its bad years are hard to bear), [[systematic-investing]], [[index-funds]], [[investor-behaviour]], [[margin-of-safety]], [[asset-allocation]], [[source-suggestions-2026-12]], [[index]].
- [[overview]]: a paragraph on options, volatility and leverage under what the wiki holds, and seven entries under where the sources disagree, for the conflicts recorded during the stretch.
- Judgment calls. No strategy page was made: the talk does not state the ranking rule of his book, so nothing could be specified. His figures are recorded as a seller's results. His account is set beside Alvarez's on [[strategy-decay]] as a difference of subject and not marked as a conflict.
- Left out: his remarks on the level of the S&P 500 by his own measure, and the details of his long-short funds.
"""
DONE.append(p)
for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print("pages written:", len(DONE))
