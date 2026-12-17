# ============================================================ Buffett letter 2014
if "b14" in ON:
    B14 = pages("letters/berkshire-letter-2014-raw.md")

    def b14(loc): return f"([[berkshire-letter-2014|Buffett letter 2014]], {loc})"

    for n, s in [(1, "19.4%"), (1, "21.6%"), (1, "9.9%"), (17, "87%"), (17, "84 to 2,059"), (18, "inadequate diversification"),
                 (34, "at least $20 billion"), (33, "at least five years"), (18, "borrowed money")]:
        assert nrm(s) in B14[n], (n, s)

    f = WIKI / "sources" / "berkshire-letter-2014.md"
    t = f.read_text(encoding="utf-8")
    assert t.count("\ndrive_id:\n") == 1
    DRIVE = (f, t.replace("\ndrive_id:\n", "\ndrive_id: 1WcK-H_3uXDy36d6bLSnm9z82IjiSgXaD\n"))

    P("concepts/asset-allocation.md").line_after("- **Risk is not volatility.**",
        "- **The same in 2015, with its limit.** " + q(B14, 17, "Volatility is far from synonymous with risk.") + " Over fifty years in which the dollar lost 87% of its purchasing power, he writes, a spread of American businesses was far safer than Treasuries " + b14("p. 17") + ". He grants the short run: " + q(B14, 17, "owning equities for a day or a week or a year is far riskier (in both nominal and purchasing-power terms) than leaving funds in cash-equivalents") + " " + b14("p. 17") + ". And he counts too little diversification among the ways investors make shares risky for themselves " + b14("p. 18") + ".")
    P("concepts/volatility.md").line_after("- **Whether volatility is risk at all**",
        "- **Buffett's fullest statement** is in the letter for 2014. Using volatility as a stand-in for risk " + q(B14, 17, "is dead wrong: Volatility is far from synonymous with risk.") + " " + b14("p. 17") + ". He grants that over a day, a week or a year shares are riskier than cash; see [[asset-allocation]].")
    tm = P("concepts/time-in-the-market.md")
    tm.replace_line("- The only source above tier 4 that argues for the claim is an asset manager",
        "- Until 17 December 2026 the only source above tier 4 that argued for the claim was an asset manager, which gains when investors stay invested. Buffett's letter for 2014 now argues it in writing (tier 2, above), from a company that holds shares. Bogle and Siegel argue it too, each with a stake. The creator videos repeat one another and count as one voice.")
    tm.before("## Criticisms and limits\n",
        "### The long run in writing: Buffett's letter for 2014\n\n"
        "- From 1964 to 2014 the S&P 500 rose from 84 to 2,059, and over the same years the dollar lost 87% of its purchasing power " + b14("p. 17") + ". His conclusion: " + q(B14, 17, "it has been far safer to invest in a diversified collection of American businesses than to invest in securities – Treasuries, for example – whose values have been tied to American currency") + " " + b14("p. 17") + ".\n"
        "- For whom: investors with " + q(B14, 17, "a multi-decade horizon, quotational declines are unimportant") + " " + b14("p. 17") + ". Anyone with " + q(B14, 17, "meaningful near-term needs for funds should keep appropriate sums in Treasuries or insured bank deposits") + " " + b14("p. 17") + ".\n"
        "- On timing: " + q(B14, 18, "Market forecasters will fill your ear but will never fill your wallet.") + " " + b14("p. 18") + ". He advises buying Berkshire's own shares only to hold for at least five years " + b14("p. 33") + ".\n"
        "- Tier 2 for his reasoning. He gives no return on Treasuries to set beside the index, the country is the United States, and the fifty years he chooses include 1964 to 1981, when share prices went nowhere, which the letter does not mention (this page's reading; see [[investor-behaviour]]).\n\n")
    P("concepts/leverage.md").line_after("- In an undated clip inside a creator's video:",
        "- The sentence in that clip has a written and dated home in the letter for 2014: " + q(B14, 18, "Indeed, borrowed money has no place in the investor's tool kit: Anything can happen anytime in markets.") + " " + b14("p. 18") + ". Berkshire's own shares, he adds, " + q(B14, 33, "should not be purchased with borrowed money") + " " + b14("p. 33") + ", and the company takes on no large short-term debt and no contracts that could demand large collateral " + b14("p. 34") + ".")
    P("concepts/investment-industry-incentives.md").line_after("- **Fund boards.** In the letter for 2002",
        "- **Advisers,** in the letter for 2014: " + q(B14, 18, "Most advisors, however, are far better at generating high fees than they are at generating high returns.") + " " + b14("p. 18") + ". A few managers are very good, he grants, but in the short run luck and skill are hard to tell apart.")
    P("concepts/index-funds.md").line_after("- **Buffett in writing.**",
        "- **And on institutions,** in the letter for 2014: large institutions as a group " + q(B14, 18, "have long underperformed the unsophisticated index-fund investor who simply sits tight for decades") + ", with fees as a major reason " + b14("p. 18") + ". He cites no figures. This bears on the conflict with Swensen below.")
    wb = P("entities/warren-buffett.md")
    wb.sub("Eleven of Berkshire's yearly letters are read, for 1987, 1992, 1993, 1996, 2002, 2005, 2008, 2011, 2013, 2016 and 2017",
           "Twelve of Berkshire's yearly letters are read, for 1987, 1992, 1993, 1996, 2002, 2005, 2008, 2011, 2013, 2014, 2016 and 2017")
    wb.line_after("- **On exceptions.**",
        "- **On his first mistake and on what is ahead.** Of his refusal in 1964 to sell his Berkshire shares back to the company over an eighth of a point: " + q(B14, 23, "That was a monumentally stupid decision.") + " " + b14("p. 23") + ". And of Berkshire's future gains, that they " + q(B14, 35, "will not come close to those achieved in the past 50 years") + " " + b14("p. 35") + ".")
    bh = P("entities/berkshire-hathaway.md")
    bh.sub("Figures Buffett reports in the letters for 1992, 1996, 2002, 2005, 2008, 2011, 2013 and 2017",
           "Figures Buffett reports in the letters for 1992, 1996, 2002, 2005, 2008, 2011, 2013, 2014 and 2017")
    bh.line_after("| Over the same years, 1965 to 2013, the S&P 500 with dividends included returned 9.8% a year compounded |",
        "| From 1965 to 2014 book value per share grew 19.4% a year compounded and the share price 21.6%, against 9.9% for the S&P 500 with dividends included. Berkshire's figures are after tax and the index's before | End of 2014 | [[berkshire-letter-2014\\|Buffett letter 2014]], p. 1 |\n"
        "| Berkshire always holds at least $20 billion in US Treasury bills | Letter dated February 2015 | [[berkshire-letter-2014\\|Buffett letter 2014]], p. 34 |\n"
        "| Buffett expects that future gains " + q(B14, 35, "will not come close to those achieved in the past 50 years") + " | Letter dated February 2015 | [[berkshire-letter-2014\\|Buffett letter 2014]], p. 35 |")

# ============================================================ Siegel
if "siegel" in ON:
    SG = transcript("transcripts/wharton-siegel-stocks-for-the-long-run-interview-raw.md")

    def sg(loc): return f"([[wharton-siegel-stocks-for-the-long-run-interview|Siegel interview 2023]], {loc})"

    for ts, s in [("00:35", "1802"), ("00:35", "June of this year"), ("02:07", "January of 1997 at three and a half percent real"),
                  ("21:54", "Jeremy and I we've been working on 75-25"), ("04:15", "negative")]:
        qt(SG, ts, s, span=1)

    P("concepts/time-in-the-market.md").before("## Criticisms and limits\n",
        "### A long-run figure: Siegel\n\n"
        "- Jeremy Siegel, on the new edition of his book: the return on shares after inflation from 1802 to the end of 1992 " + qt(SG, "00:35", "it was 6.7 percent real") + ", and updated to June 2022 " + qt(SG, "00:35", "it's 6.7 real exactly the same") + " " + sg("00:35") + ". He calls the figure durable and shares " + qt(SG, "01:06", "volatile in the short run") + " " + sg("01:06") + ".\n"
        "- Tier 3: an academic on his own school's channel, promoting his book, in automatic captions that carry no speaker labels. He does not name the country in the interview; the book is about the United States (unsourced). No table is shown, and he gives no holding-period figure, so the twenty-year claims above gain nothing from him.\n"
        "- The wiki's tier 2 figure for comparison is on [[housing-as-an-investment]], from a study of sixteen countries.\n\n")
    P("indicators/s-and-p-500-pe-ratio.md").line_after("- **Interest rates change what counts as cheap.**",
        "- **A critic of the adjusted ratio.** Jeremy Siegel says the measure has been too bearish. His reason is that under newer accounting rules reported earnings were too low, which " + qt(SG, "15:10", "understated earnings and therefore as a result overstated the valuation of the market") + " " + sg("15:10") + ". He also puts the normal level higher than Grantham's 17: " + qt(SG, "15:40", "the right p e ratio for the market is 20 in equilibrium") + ", because an index portfolio now costs almost nothing to hold " + sg("15:40") + ". Tier 3, automatic captions, no figures shown, and the case for shares is the case of his book.")
    P("concepts/asset-allocation.md").line_after("| [[motley-fool-bogle-index-funds-interview\\|Bogle interview]], 08:51–09:56, 22:29 |",
        "| [[wharton-siegel-stocks-for-the-long-run-interview\\|Siegel interview 2023]], 21:54–22:25 | 75% shares and 25% bonds in place of 60/40. By simulations that are not shown, " + qt(SG, "22:25", "the probability of running out of money it's actually less with a 75-25 portfolio") + ". The captions do not show whether Siegel or the interviewer, who works with him on it, is speaking | The gap between expected returns on shares and bonds |")
    P("concepts/bonds.md").before("## Criticisms and limits\n",
        "- **Bonds as a hedge for shares, and its price.** Jeremy Siegel says that from the 1990s bonds moved against shares, and that this lowered what they pay: " + qt(SG, "04:15", "a negative beta asset is going to have a lower rate of return") + " " + sg("04:15") + ". In 2022 the two fell together, as he notes in the same breath. US inflation-protected Treasury bonds were first sold in January 1997 at a real yield of three and a half percent " + sg("02:07") + ". Tier 3, automatic captions, figures from memory.\n\n")

if "malkiel" in ON:
    exec(open("/tmp/claude-0/s/731405281177/scratchpad/scripts/rw9_malkiel.py").read())

# ============================================================ index, suggestions, overview, log
N = len(ON)
ix = P("index.md")
if "b14" in ON:
    ix.line_after("- [[berkshire-letter-2013]]:",
        "- [[berkshire-letter-2014]]: Buffett's letter for 2014, the fiftieth year: shares against Treasuries over fifty years, volatility is not risk, borrowing, forecasters and fees, and his and Munger's essays on Berkshire's past and future.")
lines3 = []
if "malkiel" in ON:
    lines3.append("- [[google-talk-malkiel-random-walk]]: Burton Malkiel's talk on his book, 2010: index funds against active funds, what he concedes on bubbles, and his advice on spreading, rebalancing and costs.")
if "siegel" in ON:
    lines3.append("- [[wharton-siegel-stocks-for-the-long-run-interview]]: Jeremy Siegel interviewed on the new edition of his book: the long-run real return on shares, bonds as a hedge, and his criticism of the cyclically adjusted price-earnings ratio.")
if "mauboussin" in ON:
    lines3.append("- [[google-talk-mauboussin-success-equation]]: Michael Mauboussin's talk on skill and luck: a test for skill, the paradox of skill among fund managers, and judging process over outcome.")
if "faber" in ON:
    lines3.append("- [[google-talk-meb-faber-global-asset-allocation]]: Mebane Faber's talk, 2014: the cyclically adjusted price-earnings ratio by country, bubbles, home bias and a trend rule. A fund seller's own tests, figures spoken.")
ix.line_after("- [[motley-fool-bogle-index-funds-interview]]:", "\n".join(lines3))

sp = P("analyses/source-suggestions-2026-12.md")
sp.line_after("| [[google-talk-andrew-lo-adaptive-markets]], [[motley-fool-bogle-index-funds-interview]] |",
    "| [[berkshire-letter-2014]] | Berkshire Hathaway's own site | Read in the ninth batch, tier 2 | [[time-in-the-market]], [[asset-allocation]], [[leverage]] |\n"
    "| " + ", ".join("[[" + s + "]]" for k, s in [("malkiel", "google-talk-malkiel-random-walk"), ("siegel", "wharton-siegel-stocks-for-the-long-run-interview"), ("mauboussin", "google-talk-mauboussin-success-equation"), ("faber", "google-talk-meb-faber-global-asset-allocation")] if k in ON) + " | YouTube | Read in the ninth batch, tier 3 | [[index-funds]], [[s-and-p-500-pe-ratio]], [[backtesting-pitfalls]], [[systematic-investing]], [[global-diversification]] |\n"
    "| Jeremy Siegel, \"The Shiller CAPE Ratio: A New Look\", Financial Analysts Journal, 2016 | Not looked for yet | Not read; he names it in the interview as his case against the ratio | [[s-and-p-500-pe-ratio]] |")

ov = P("overview.md")
nvid = sum(1 for k in ("malkiel", "siegel", "mauboussin", "faber") if k in ON)
ov.sub("The wiki rests on 105 sources:", f"The wiki rests on {105 + N} sources:")
ov.sub("38 YouTube videos", f"{38 + nvid} YouTube videos")
ov.sub("| 3, informed commentary | 18 |", f"| 3, informed commentary | {18 + nvid} |")
names = [n for k, n in [("malkiel", "Burton Malkiel"), ("mauboussin", "Michael Mauboussin"), ("faber", "Mebane Faber")] if k in ON]
ov.sub("and an interview with John Bogle |", "and an interview with John Bogle. Talks by " + ", ".join(names[:-1]) + " and " + names[-1] + (", and an interview with Jeremy Siegel" if "siegel" in ON else "") + " |")
if "b14" in ON:
    ov.sub("eleven of Warren Buffett's letters to Berkshire Hathaway's shareholders", "twelve of Warren Buffett's letters to Berkshire Hathaway's shareholders")
    ov.sub("| 2, rigorous secondary | 38 | A Warren Buffett lecture, for his own words only, eleven of his shareholder letters", "| 2, rigorous secondary | 39 | A Warren Buffett lecture, for his own words only, twelve of his shareholder letters")
    ov.sub("Thirty-eight tier 2 sources, most of them American.", "Thirty-nine tier 2 sources, most of them American.")

LOGPAGE = Page("log.md")
LOGPAGE.text = LOGPAGE.text.rstrip("\n") + LOG
