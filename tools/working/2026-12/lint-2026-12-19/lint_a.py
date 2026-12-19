import sys; sys.path.insert(0, "/tmp/claude-0/s/731405281177/scratchpad/scripts")
from lint_lib2 import *
J = pages("jorda-rate-of-return-on-everything-2017")
check("8.39" in J[24] and "4.64" in J[26] and "0.89" in J[19], "jorda figures")
check("are clustered in time" in pages("engle-nobel-lecture-2003")[5], "engle")
check("came to Yale in 1985" in block("yale-swensen-guest-lecture-2011", "00:35"), "swensen")
T = block("tilbury-40-years-investing-knowledge", "59:35")
check("at 90% stocks" in T and "a brilliant year" in T, "tilbury drift")
M = "google-talk-malkiel-random-walk"
check("if the market is continuously rising you wanna put all your money in at the beginning" in block(M, "11:10"), "malkiel dca")
check("reduce your risk this way and the regret" in block(M, "11:48"), "malkiel regret")
check("lowest turnover" in block(M, "21:33"), "malkiel turnover")
B13, B14, B17 = pages("berkshire-letter-2013"), pages("berkshire-letter-2014"), pages("berkshire-letter-2017")
check("9.8%" in B13[1] and "21.6%" in B14[1] and "9.9%" in B14[1], "letters p1")
check("During the 1964-2014 period, the S&P 500 rose from 84 to 2,059" in B14[17], "2014 p17")
check("125.8%" in B17[11] and "8.5%" in B17[11], "2017 p11")
JL = "[[jorda-rate-of-return-on-everything-2017|Jordà et al. 2017]]"
MK = "[[google-talk-malkiel-random-walk|Malkiel Google talk]]"

f = "concepts/bonds.md"
sub(f, "The fullest explanation is a few minutes of a tier 3 interview clip in which Jeremy Grantham corrects the host; the rest is tier 4. Every channel and yield mentioned is American.",
    "The fullest explanation of the mechanics is a few minutes of a tier 3 interview clip in which Jeremy Grantham corrects the host, with tier 4 videos beside it. Measured returns come from one tier 2 paper on 16 countries, Buffett's letters and Miller's prize lecture add argument at tier 2, and one federal circular gives the Swiss tax rules (tier 1). Every buying channel and quoted yield is American.")
sub(f, "No source shows a return series, a default rate or a price fall for any bond or bond fund. The statements that support holding bonds are assertions:",
    "The creators show no return series, default rate or price fall for any bond or bond fund. Their statements in support of holding bonds are assertions; measured long-run returns follow the list.")
sub(f, "What the wiki lacks is any measure of the thing bonds are bought for.",
    "Period averages and standard deviations of bond returns are now on the page, from one paper. What is still missing is the record of bond funds by maturity and their worst falls.")
sub(f, "The practical content is American throughout: Grantham's host, Tilbury and Wealth Rebuilds all point to US Treasuries.",
    "The buying channels are American throughout: Grantham's host, Tilbury and Wealth Rebuilds all point to US Treasuries. The tax section is Swiss.")
after(f, "**Long-run returns.** Across 16 countries from 1870 to 2015",
    "\n> [!warning] Conflict\n> Do bonds cushion a fall in shares? Tilbury says the two \"often move in opposite directions\" ([[tilbury-40-years-investing-knowledge|Tilbury Sep 2026]], 25:55).\n> Swensen says they usually respond in the same way to interest rates ([[yale-swensen-guest-lecture-2011|Swensen 2011]], 08:34, 09:10).\n> The 16-country paper finds that the returns on safe and risky assets rose and fell together through most of 1870 to 2015 and moved in opposite directions only from the 1990s (" + JL + ", p. 46).\n> Siegel dates the same change to the 1990s and notes that both fell in 2022 ([[wharton-siegel-stocks-for-the-long-run-interview|Siegel interview 2023]], 04:15).\n>\n> The paper is the strongest source: tier 2, with data. Swensen is tier 2 for his own account and shows no data, Siegel is tier 3 and Tilbury tier 4. On the paper's evidence the cushion belongs to one period and is not a rule (this page's reading).\n")

f = "concepts/asset-allocation.md"
sub(f, "The sources that give percentages are all tier 4 creator videos. The one tier 3 voice, Jeremy Grantham, argues from valuation instead of age and reaches a different answer for 2026.",
    "Most of the percentages come from tier 4 creator videos; three tier 3 voices (Bogle, Malkiel and Siegel) give rules of thumb. Jeremy Grantham (tier 3) argues from valuation instead of age and reaches a different answer for 2026, and David Swensen (tier 2 for his own account) works from fixed targets.")
sub(f, "David Swensen ran Yale's endowment from 1985.", "David Swensen ran Yale's endowment from 1985 ([[yale-swensen-guest-lecture-2011|Swensen 2011]], 00:35).")
sub(f, "No source shows the return or the worst fall of any mix it proposes.", "No source shows the worst fall of any mix it proposes, and only one shows a return: Malkiel's figure for a 60/40 mix from 1996 to 2009, under Rebalancing below.")
sub(f, "- A portfolio drifts. An 80% stock, 20% bond mix becomes 90% stocks after a strong year, which is more risk than the investor chose ([[tilbury-40-years-investing-knowledge|Tilbury Sep 2026]], 59:35).",
    "- A portfolio drifts. Tilbury's illustration: a mix of 80% stocks and 20% bonds is \"at 90% stocks\" after \"a brilliant year\", which is more risk than the investor chose ([[tilbury-40-years-investing-knowledge|Tilbury Sep 2026]], 59:35). With the bonds unchanged the shares would have to rise by 125% to get there, so his figures are loose (this page's arithmetic).")
sub(f, "Two logics are in play. The creator videos set the mix by age and by when the money is needed (Tilbury, Crosshill, Yang, Call to Leap, Shah). Grantham sets it by how expensive the market is.",
    "Three logics are in play. The creator videos set the mix by age and by when the money is needed (Tilbury, Crosshill, Yang, Call to Leap, Shah). Grantham sets it by how expensive the market is. Swensen sets fixed targets and rebalances to them.")
sub(f, "is one person's illustration with no data behind it.", "is one person's illustration with no data behind it, apart from Malkiel's one figure on rebalancing.")
sub(f, "- Evidence on whether and how often to rebalance. Swensen describes the practice and shows no test.",
    "- Evidence on whether and how often to rebalance, beyond Malkiel's one period (1996 to 2009, no costs or taxes stated). Swensen describes the practice and shows no test.")

f = "concepts/time-in-the-market.md"
sub(f, "- The S&P 500 spends about 8.3% of trading days at an all-time high, roughly 21 days a year, and new highs are usually followed by more (",
    "- Yang says the S&P 500 spends about 8.3% of trading days at an all-time high, roughly 21 days a year, and that new highs are usually followed by more (")
sub(f, "- **Averages.** Since 1932 bear markets (falls of more than 20%) have come on average every 4 years and 8 months and lasted about 289 days; bull markets usually last about 965 days (",
    "- **Averages.** Tilbury says that since 1932 bear markets (falls of more than 20%) have come on average every 4 years and 8 months and lasted about 289 days, and that bull markets usually last about 965 days (")
sub(f, "- **Size of falls.** The whole market fell by 50%", "- **Size of falls.** Crosshill says the whole market fell by 50%")
sub(f, "- The wiki's tier 2 figure for comparison is on [[housing-as-an-investment]], from a study of sixteen countries.",
    "- The wiki's tier 2 figures for comparison are on [[long-run-asset-returns]], from a study of sixteen countries. Shares returned 8.39% a year after inflation in the United States over the paper's sample to 2015, as a simple average, and 4.64% a year as a compound rate for the sixteen countries together (" + JL + ", pp. 24 and 26).")
sub(f, "since the two tend to fall close together, and missing the worst days raises returns.",
    "since the two tend to fall close together, and missing the worst days raises returns. On the first point, a prize lecture on volatility says extreme returns and quiet periods alike \"are clustered in time\" ([[engle-nobel-lecture-2003|Engle lecture 2003]], p. 5).")
sub(f, "The missed-best-days statistic reaches the wiki four times (Fink, Tilbury, Yang, Call to Leap) with four different periods and sets of numbers. Only Fink's has a stated data origin, and all four show one side.",
    "The missed-best-days statistic reaches the wiki five times (Fink, Tilbury, Yang, Call to Leap, Malkiel) with five different periods and sets of numbers. Only Fink's has a stated data origin. Four show one side; Malkiel, when challenged, concedes that missing the worst days would have helped.")
sub(f, "What would decide the matter is a total-return series after inflation for the US and for other markets, which the wiki does not hold.",
    "What would decide the matter is rolling 20-year returns after inflation for the US and for other markets. The wiki holds only period averages from one dataset, on [[long-run-asset-returns]].")

f = "strategies/monthly-index-fund-investing.md"
sub(f, "Every source for it is tier 4 except Fink's letter (tier 3, from an asset manager that sells index funds).",
    "The creator sources are tier 4. Above them, Buffett's letters (tier 2) advise an index fund and, in the letter for 1993, spacing out purchases, and show no test. Fink's letter, Bogle and Malkiel (tier 3) each speak from a firm that sells index funds. See [[index-funds]] and [[dollar-cost-averaging]].")
sub(f, "The one sourced figure is 9% a year for the S&P 500 from 1999 to the end of 2025 ([[fink-2026-chairmans-letter|Fink 2026]], p. 16).",
    "Sourced figures for the S&P 500, both before inflation: 9% a year from 1999 to the end of 2025 ([[fink-2026-chairmans-letter|Fink 2026]], p. 16) and 9.8% a year with dividends from 1965 to 2013 ([[berkshire-letter-2013|Buffett letter 2013]], p. 1).")

f = "concepts/compounding.md"
sub(f, "- The one sourced figure in the wiki is narrower: 9% a year total return for the S&P 500 from 1999 to 31 December 2025 ([[fink-2026-chairmans-letter|Fink 2026]], p. 16, citing S&P Global). It covers one period and one country.",
    "- Sourced figures for the S&P 500 are narrower: 9% a year total return from 1999 to 31 December 2025 ([[fink-2026-chairmans-letter|Fink 2026]], p. 16, citing S&P Global) and 9.8% a year with dividends from 1965 to 2013 ([[berkshire-letter-2013|Buffett letter 2013]], p. 1), both before inflation. Each covers one period and one country.")
sub(f, "Fink's figure is the only one stated after inflation.", "Of the figures the creators and Fink give, only Fink's is stated after inflation.")
sub(f, "Against that the wiki holds one sourced, inflation-adjusted figure (Fink's, for 1989 to 2025, from a firm that gains when people invest) and several accounts",
    "Against that the wiki holds Fink's inflation-adjusted figure (for 1989 to 2025, from a firm that gains when people invest), one paper's returns after inflation for 16 countries (on [[long-run-asset-returns]]) and several accounts")
sub(f, "- A primary or tier 2 source for long-run share returns: which index, which period, before and after inflation, with and without dividends.",
    "- A second long-run dataset beside the one paper on [[long-run-asset-returns]], and US compound rates by decade, before and after inflation.")

f = "concepts/global-diversification.md"
sub(f, "All the sources are tier 4 except Grantham (tier 3), who argues for something different from any of them.",
    "The positions come from tier 4 videos and from Grantham (tier 3), who argues for something different from any of them. Two tier 3 talks add the term home bias, and one tier 2 paper gives returns by country.")
sub(f, "No other source gives the returns of US and non-US shares over a stated period.", "No creator gives the returns of US and non-US shares over a stated period; the one paper that does follows below.")
sub(f, "Grantham is the only tier 3 source and the only one who argues from price", "Grantham is the only source above tier 4 in this dispute and the only one who argues from price")

f = "concepts/inflation-and-cash.md"
sub(f, "- What cash has earned after inflation over long periods. No source gives it.",
    "- What cash has earned after inflation since 2015, and year by year in francs. Period averages for bills to 2015, Swiss ones among them, are on [[long-run-asset-returns]].")
sub(f, "For someone who earns and spends francs that passage describes the home currency, as the source page notes.",
    "For someone who earns and spends francs that passage describes the home currency, as the source page notes. One figure has arrived since: Swiss bills returned 0.89% a year after inflation from 1900 to 2015 (" + JL + ", p. 19); see [[long-run-asset-returns]].")

f = "concepts/dollar-cost-averaging.md"
sub(f, "None of them offers evidence that it produces a better result than investing at once.", "None of them offers evidence that it produces a better result than investing at once, beyond one example on a slide.")
sub(f, "No source compares the two methods with data.",
    "One talk gives an example. Burton Malkiel shows a slide on which regular purchases made more in a volatile, flat market than in a rising one, and adds at once: \"if the market is continuously rising you wanna put all your money in at the beginning\" (" + MK + ", 11:10). What averaging does, he says, is lower the risk and the regret of having put everything in at a market top (" + MK + ", 11:48). Tier 3; one example on a slide that the capture does not show, not a study.\n\nNo source compares the two methods with data beyond that slide.")
sub(f, "is raised only by Yang and answered only as a matter of comfort. His own argument for investing",
    "is raised by Yang, who answers it as a matter of comfort, and by Malkiel, who concedes that a lump sum does better in a rising market and shows one example. Yang's own argument for investing")

f = "concepts/volatility.md"
sub(f, "- **Two more practitioners side with Buffett's wording.**", "- **Two more practitioners define risk without volatility.**")
sub(f, "Howard Marks defines risk without mentioning volatility at all ([[google-talk-howard-marks-most-important-thing|Marks Google talk]], 13:52).",
    "Howard Marks defines risk without mentioning volatility at all, so he cannot be cited as rejecting it ([[google-talk-howard-marks-most-important-thing|Marks Google talk]], 13:52).")
sub(f, "- Volatility of markets other than the United States, the Swiss market among them.",
    "- Daily or monthly volatility of markets other than the United States, the Swiss market among them. Standard deviations of yearly returns after inflation for 16 countries together are on [[long-run-asset-returns]].")
add_related(f, "- [[long-run-asset-returns]]")
add_related("concepts/long-run-asset-returns.md", "- [[volatility]]: how far returns swing and how that is measured.")
after("concepts/long-run-asset-returns.md", "| 7.19% a year, S&P 500, after inflation, \"over the past 30 years\"",
    "| 6.7% a year after inflation, from 1802, and the same when updated to June 2022 | Shares, as the author of a book on their long-run return recalls his own figure | [[wharton-siegel-stocks-for-the-long-run-interview\\|Siegel interview 2023]], 00:35. Tier 3, spoken from memory; see [[time-in-the-market]] |\n")

f = "concepts/index-funds.md"
sub(f, "and it is the form of index fund on offer in most of Europe (", "and Crosshill said in October 2025 that it is the form of index fund on offer in most of Europe (")
after(f, "- **A caution on cost and return.** In the paper's own sorts only the dearest tenth of funds clearly did worse",
    "\n> [!warning] Conflict\n> Do cheaper funds return more? Barber, Odean and Zheng find that only the dearest tenth of US funds clearly did worse and that for most funds there was \"no discernible relationship between performance and expenses\" ([[barber-odean-zheng-out-of-sight-fund-expenses-2005|Barber, Odean and Zheng 2005]], pp. 8–9).\n> Malkiel says the cheapest quarter of US funds returned two points a year more than the dearest from 1994 to 2009 (" + MK + ", 21:33–22:07; see below).\n>\n> The paper is stronger: tier 2, with its method shown. Malkiel's figures are tier 3 and spoken from a slide. The two do not measure the same thing: the periods differ, and Malkiel's cheap quarter is also the one with the lowest turnover. Neither has been set on the other's basis.\n\n")
sub(f, "- In an equal-weighted S&P 500 fund the ten largest stocks are about 2% of the fund instead of 40% (", "- Tilbury says that in an equal-weighted S&P 500 fund the ten largest stocks are about 2% of the fund instead of 40% (")
sub(f, "the advice to buy one is in the letters for 1993 and 2013 (above).", "the advice to buy one is in the letters for 1993 and 1996 (above) and for 2013 and 2016 (below).")
sub(f, "- **What the arithmetic leaves open.** It is about the average active dollar. One group", "- **A market where one group won.** The arithmetic is about the average active dollar. One group")
sub(f, "leaves market risk: the whole market fell by 50% in the financial crisis (", "leaves market risk: Crosshill's example is that the whole market fell by 50% in the financial crisis (")

f = "entities/s-and-p-500.md"
after(f, "| 1999 to 31 December 2025 | 9% a year | Total return, starting at BlackRock's IPO |",
    "| 1965 to 2013 | 9.8% a year | With dividends, before inflation | [[berkshire-letter-2013\\|Buffett letter 2013]], p. 1 |\n"
    "| 1965 to 2014 | 9.9% a year, against 21.6% a year for Berkshire Hathaway's share | With dividends, before inflation | [[berkshire-letter-2014\\|Buffett letter 2014]], p. 1 |\n"
    "| 1964 to 2014 | The index rose from 84 to 2,059 | Index level, so price only | [[berkshire-letter-2014\\|Buffett letter 2014]], p. 17 |\n"
    "| 2008 to 2017 | An S&P 500 index fund gained 125.8%, which is 8.5% a year | One fund, after its costs, before inflation | [[berkshire-letter-2017\\|Buffett letter 2017]], p. 11 |\n")
sub(f, "- The index spends about 8.3% of trading days at an all-time high, roughly 21 days a year, and new highs are usually followed by more (", "- Yang says the index spends about 8.3% of trading days at an all-time high, roughly 21 days a year, and that new highs are usually followed by more (")
sub(f, "No source is given. Yang uses it to argue", "No source is given. He uses it to argue")
sub(f, "15:58]], 00:00). No source is given. See [[berkshire-hathaway]].", "XX") if False else None
sub(f, "([[fintek-buffett-advice-2026|Fin Tek 2025]], 00:00). No source is given. See [[berkshire-hathaway]].",
    "([[fintek-buffett-advice-2026|Fin Tek 2025]], 00:00). The video gives no source. Buffett's letter for 2014 gives 21.6% a year for the share from 1965 to 2014, against 9.9% for the S&P 500 with dividends ([[berkshire-letter-2014|Buffett letter 2014]], p. 1). See [[berkshire-hathaway]].")
add_related(f, "- [[long-run-asset-returns]]: measured returns of shares, bonds, bills and housing in 16 countries.\n- [[volatility]]: how far its returns swing.")
sub("indicators/s-and-p-500-top-10-weight.md", "For comparison, the ten largest stocks make up about 2% of an equal-weighted S&P 500 fund ([[tilbury-changing-investing-ai|Tilbury Mar 2026]], 04:06).",
    "For comparison, Tilbury puts the ten largest stocks at about 2% of an equal-weighted S&P 500 fund ([[tilbury-changing-investing-ai|Tilbury Mar 2026]], 04:06), which is what ten of 500 equal holdings come to (this page's arithmetic).")
finish()
