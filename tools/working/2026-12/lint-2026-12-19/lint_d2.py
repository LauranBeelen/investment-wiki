import sys; sys.path.insert(0, "/tmp/claude-0/s/731405281177/scratchpad/scripts")
from lint_lib2 import *
for s, ts in [("tilbury-68k-month-stocks", "06:09"), ("tilbury-next-recession", "08:18"), ("tilbury-manage-money-like-1-percent", "07:15"), ("tilbury-changing-investing-ai", "09:51"), ("tilbury-40-years-investing-knowledge", "14:29")]:
    b = block(s, ts); check("anyway" in b and "reached out" in b, "sponsor line " + s)
TM = "tilbury-manage-money-like-1-percent"
check("do not put your emergency fund into the stock market" in block(TM, "17:40") and "no penalties" in block(TM, "18:11"), "tilbury fund")
r = rawfile(TM); check("- Uploaded: 2025-05-12" in r and "- Retrieved: 2026-12-07" in r and "Trading 212 Cash ISA: Offers 5.07% AER" in r, "t212 rate")
check("I'll make 475 dollars" in block("doac-grantham-bubble-warning", "06:42"), "475")
check("2.4 to 1" in block("trading-channel-day-trading-strategy", "31:49") and "2.3 to 1" in block("trading-channel-day-trading-strategy", "36:00"), "tc ratios")
fp = get("concepts/funded-pensions.md"); check("modigliani-nobel-lecture-1985" in fp and "nobel-2017-thaler-background" in fp, "funded pensions sources")
check("estv-circular-15" in get("concepts/withholding-tax.md"), "wt circ 15")
T23, T24, T25, TM26, TS26 = "[[tilbury-68k-month-stocks|Tilbury 2023]], 06:09", "[[tilbury-next-recession|Tilbury 2024]], 08:18", "[[tilbury-manage-money-like-1-percent|Tilbury 2025]], 07:15", "[[tilbury-changing-investing-ai|Tilbury Mar 2026]], 09:51", "[[tilbury-40-years-investing-knowledge|Tilbury Sep 2026]], 14:29"
ALL5 = "(" + "; ".join([T23, T24, T25, TM26, TS26]) + ")"

sub("entities/mark-tilbury.md", "He introduces four of the five with the same line: he was planning to talk about them anyway and asked whether they would sponsor the segment (" + "; ".join([T23, T24, TM26, TS26]) + ")",
    "He introduces all five with the same line: he was planning to talk about them anyway and asked whether they would sponsor the segment " + ALL5)
f = "entities/trading-212.md"
sub(f, "In each sponsored video, the eToro one included, Tilbury uses nearly the same sentence: he was planning to talk about the company anyway and asked whether it would sponsor that part (" + "; ".join([T23, T25, TM26, TS26]) + ")",
    "In all five videos, the ones sponsored by Public and by eToro included, Tilbury uses nearly the same sentence: he was planning to talk about the company anyway and asked whether it would sponsor that part " + ALL5)
sub(f, "A Cash ISA paying 5.07% AER headed Tilbury's list of UK savings picks in the description of that video, as of May 2025.",
    "A Cash ISA paying 5.07% AER headed Tilbury's list of UK savings picks in the description of that video as captured on 7 December 2026. The video was uploaded in May 2025 and a description can be edited afterwards, so the date of the rate is not known.")

f = "concepts/financial-order-of-operations.md"
sub(f, "- **Employer match.** If an employer matches pension contributions, contribute enough to get all of it. Shah and Tilbury both call the match free money (",
    "- **Employer match.** Shah and Tilbury say to contribute enough to get all of an employer's match to a pension, and both call the match free money (")
sub(f, "- **Keep short-term money out of shares.** Cash is for the emergency fund and for goals within five years (", "- **Short-term money out of shares.** Shah says cash is for the emergency fund and for goals within five years (")
sub(f, "15:55–16:26). Money for a house in one to two years does not belong in the stock market (", "15:55–16:26). Call to Leap says money for a house in one to two years does not belong in the stock market (")
sub(f, "09:20). Money needed \"in the next few years\" should move to lower-risk holdings ahead of time (", "09:20). Crosshill says money needed \"in the next few years\" should move to lower-risk holdings ahead of time (")
sub(f, "- **Where to keep the fund:** an instant-access, interest-paying account, not shares or long-term bonds. Details and quoted rates are on [[inflation-and-cash]].",
    "- **Where to keep the fund:** Tilbury says in a savings account that pays interest and can be drawn on without penalty, and not in shares, crypto or long-term bonds ([[tilbury-manage-money-like-1-percent|Tilbury 2025]], 17:40–18:11). Tier 4. Quoted rates are on [[inflation-and-cash]].")
sub(f, "Across the Shah, Tilbury and Call to Leap videos the order is the same: buffer, expensive debt, three to six months of costs, employer match, tax shelter, invest.",
    "Across the Shah, Tilbury and Call to Leap videos the steps that appear come in the same order: expensive debt, three to six months of costs, employer match, tax shelter, invest. No video has all of them: only Shah's interview puts a starter buffer first, Call to Leap and Tilbury's 2023 video have no employer match, and Tilbury's 2025 video has no debt step.")
sub(f, "The only points on which they differ are numbers:", "They also differ in numbers:")

f = "concepts/housing-as-an-investment.md"
sub(f, "The sources that address them are six creator videos (tier 4), two tier 3 sources, the BlackRock chairman's letter and an interview clip with Jeremy Grantham, and one working paper with yearly data for 16 countries from 1870 to 2015, Switzerland among them (tier 2).",
    "The sources that address them are eleven creator videos (tier 4); two tier 3 sources, the BlackRock chairman's letter and an interview clip with Jeremy Grantham; three tier 2 sources, a working paper with yearly data for 16 countries from 1870 to 2015, Switzerland among them, Shiller's prize lecture and Buffett's letter for 2008; and the federal tax act for the Swiss tax on a home (tier 1).")
sub(f, "It shows that both creators can be right about their own period and neither about property in general.", "It shows that Crosshill's tie fits the long record and that neither creator describes property in general.")
sub(f, "Since 1980, the period of Shah's flat, shares have been ahead in all 16 countries ([[jorda-rate-of-return-on-everything-2017|Jordà et al. 2017]], p. 24).",
    "From 1980 to 2015, where the paper's data end, shares were ahead in all 16 countries ([[jorda-rate-of-return-on-everything-2017|Jordà et al. 2017]], p. 24). That is the direction of Shah's result, but her flat was bought in 2017, after the paper's last year, so the paper holds no data for her period.")
sub(f, "Grantham's firm is known for bearish calls, and he names no data source.", "Grantham's firm is known for bearish calls (unsourced), and he names no data source.")
sub(f, "- **Deposit money.** Savings for a house within one to five years stay out of shares. See [[financial-order-of-operations]].",
    "- **Deposit money.** Shah keeps money for goals within five years in cash, and Call to Leap says money for a house in one to two years does not belong in shares ([[doac-nischa-shah-interview|Shah interview 2025]], 15:55–16:26; [[call-to-leap-starting-from-zero|Call to Leap 2025]], 09:20). Both are tier 4 and give no evidence. See [[financial-order-of-operations]].")
sub(f, "Rests on [[doac-nischa-shah-interview|Shah interview 2025]], [[crosshill-investing-2026-europe|Crosshill 2025]], [[fink-2026-chairmans-letter|Fink 2026]], [[doac-grantham-bubble-warning|",
    "Rests on [[jorda-rate-of-return-on-everything-2017|Jordà et al. 2017]], [[doac-nischa-shah-interview|Shah interview 2025]], [[crosshill-investing-2026-europe|Crosshill 2025]], [[fink-2026-chairmans-letter|Fink 2026]], [[doac-grantham-bubble-warning|")

f = "concepts/investment-industry-incentives.md"
sub(f, "- A US rule of 1980 lets a fund take up to 1.25% of assets a year for selling and marketing;", "- A US rule of 1980 let a fund take up to 1.25% of assets a year for selling and marketing when the paper was written, in 2005;")
sub(f, "- No source measures any of this.", "- Apart from the fund study above, no source measures any of this.")
sub(f, "Resting on [[doac-grantham-bubble-warning|Grantham 2026]], [[doac-cathie-wood-interview|Wood 2025]], [[fink-2026-chairmans-letter|Fink 2026]] and the conflict notes on the creator source pages.",
    "Resting on [[doac-grantham-bubble-warning|Grantham 2026]], [[doac-cathie-wood-interview|Wood 2025]], [[fink-2026-chairmans-letter|Fink 2026]], [[berkshire-letter-2005|Buffett letter 2005]], [[berkshire-letter-2016|Buffett letter 2016]], [[motley-fool-bogle-index-funds-interview|Bogle interview]], [[barber-odean-zheng-out-of-sight-fund-expenses-2005|Barber, Odean and Zheng 2005]], [[ftc-v-warrior-trading-2022|FTC complaint 2022]] and the conflict notes on the creator source pages.")
sub(f, "- Every source in the wiki that takes a view on markets gains something if it is believed.", "- Most sources in the wiki that take a view on markets gain something if they are believed.")
sub(f, "The wiki has no disinterested voice on market valuation yet.",
    "Since 17 December 2026 the wiki holds one view on valuation from an author whose source page records no product to sell, an economist writing in a Federal Reserve bank's letter; see [[s-and-p-500-pe-ratio]]. The prize lecturers who write on valuation have ties of their own, recorded on their source pages.")

f = "concepts/finance-video-red-flags.md"
sub(f, "The list is drawn from the 23 videos ingested on 2026-12-07 and is this wiki's own compilation; each item points to the place where it was seen. Since 2026-12-08 it also draws on a US regulator's complaint against one seller of day-trading courses, which quotes that seller's advertising at length. Items from the complaint are the regulator's allegations.",
    "The list was first drawn from the videos ingested on 2026-12-07 and now cites 28 videos. It is this wiki's own compilation; each item points to the place where it was seen. Since 2026-12-08 it also draws on a US regulator's complaint against one seller of day-trading courses, which quotes that seller's advertising at length, and since 2026-12-17 on the same regulator's press releases about two other sellers. Items from the complaint and the releases are the regulator's allegations.")
sub(f, "- The host of two of the interviews says he is invested in two private companies the guest's fund holds, and does not challenge her forecasts (",
    "- The host of three of the ingested interviews says in one of them that he is invested in two private companies that guest's fund holds, and does not challenge her forecasts (")
sub(f, "- $1,000 at 4.7% for ten years stated as $475 of interest ([[doac-grantham-bubble-warning|Grantham 2026]], 06:42).\n", "")
sub(f, "- The sample is the 23 videos the owner happened to supply.", "- The sample is the 28 videos cited here, which were not chosen to be representative.")
sub(f, "- The items from the FTC's complaint are allegations about one company, which settled without admitting them.",
    "- The items from the FTC's complaint and its two press releases are allegations about three companies, in cases that were agreed and never tried. The first company settled without admitting them.")
f = "entities/diary-of-a-ceo.md"
sub(f, "The host is not a finance specialist, and", "The host is not a finance specialist (unsourced), and")
sub(f, "and makes an arithmetic slip in the interest calculation ([[doac-grantham-bubble-warning|Grantham 2026]], 05:10, 06:42).", "and gives the interest on $1,000 at 4.7% over ten years as $475 ([[doac-grantham-bubble-warning|Grantham 2026]], 05:10, 06:42). The coupons alone come to $470 (this page's arithmetic).")
sub("concepts/budget-rules.md", "and taxes, compulsory pension contributions and housing costs differ by country.", "and taxes, compulsory pension contributions and housing costs differ by country (unsourced).")

f = "analyses/source-suggestions-2026-12.md"
sub(f, "Eighteen videos were shortlisted; 13 have transcripts and are queued, waiting for the owner to confirm or trim the list.", "Eighteen videos were shortlisted and 13 captured. Ten of those have since been read and three are still queued.")
sub(f, "(eleven are read: 1987, 1992, 1993, 1996, 2002, 2005, 2008, 2011, 2013, 2016, 2017)", "(twelve are read: 1987, 1992, 1993, 1996, 2002, 2005, 2008, 2011, 2013, 2014, 2016, 2017)")
sub(f, "The book behind one queued interview", "The book behind one ingested interview")
sub(f, "Journal of Finance, 2010 | Not looked for yet |", "Journal of Finance, 2010 | Not found on an allowed host; wanted in the Drive folder, as in the table above |")

# chart group, the rest
sub("concepts/technical-analysis.md", "The wiki cannot settle this until it holds a source that tests the tools on data.",
    "The wiki now holds one author's tests of two of the tools, on [[moving-averages]] and [[fibonacci-levels]], which found little in either. That does not settle the wider question.")
sub("strategies/pullback-to-broken-swing-level.md", "His examples reach 2.3 and 2.4 to 1.", "His examples reach 2.3 and 2.4 to 1 ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 31:49, 36:00).")
sub("entities/cesar-alvarez.md", "## What he sells\n\n", "## What he sells\n\nAs he described it in February 2024:\n\n")
sub("entities/adam-grimes.md", "## What he sells\n\n", "## What he sells\n\nAs described in the interview published in December 2023:\n\n")
sub("concepts/withholding-tax.md", "two circulars of the Swiss Federal Tax Administration, from 2017 and 2018, on funds;", "two circulars of the Swiss Federal Tax Administration, from 2017 and 2018, on funds, and its circular no. 15 of 2017 on bonds and derivatives;")

f = "overview.md"
sub(f, "Two more studies of private investors' trades, at a US broker and across the whole Taiwan market.", "Three more studies of private investors' trades, two at a US broker and one across the whole Taiwan market.")
sub(f, "two studies in which day traders as a group lost after costs in every year;", "two working drafts on day traders in Taiwan, one in which day traders as a group lost after costs in every year from 1992 to 2006 and one in which fewer than 1% stayed profitable from one year to the next;")
sub(f, "and the strategy families he trades, described without their rules. See [[systematic-investing]]",
    "and the strategy families he trades, described without their rules. Two fund managers describe rules their own firms tested and sell funds built on them: Faber a trend rule and buying the cheapest countries, Greenblatt a ranking of shares by value that he does not disclose. A strategist's talk on telling skill from luck is on [[backtesting-pitfalls]]. See [[systematic-investing]]")
sub(f, "[[volatility-funds]], [[cesar-alvarez]] and the strategy page", "[[volatility-funds]], [[cesar-alvarez]], [[larry-connors]] and the strategy page")
sub(f, "Six posts from his blog do show data, on moving averages and on Fibonacci ratios.", "Six posts from his blog are read and five of them show data, on moving averages and on Fibonacci ratios.")
sub(f, "A beginner course by the host of the three trader interviews teaches", "A beginner course by the host of the three trader interviews, [[rayner-teo|Rayner Teo]], teaches")
sub(f, "The setup is kept as a second untested strategy page, [[low-float-momentum-pullback]].", "The setup is kept as a third untested setup page, [[low-float-momentum-pullback]].")
sub(f, "What Interactive Brokers' own website says as of 9 December 2026:", "What Interactive Brokers' own website says as of 9 December 2026, and 10 December for its pages on tax:")
sub(f, "[[capital-market-participation]], [[funded-pensions]], [[economic-self-reliance]] and [[tokenization]] still rest on the Fink letter alone.",
    "[[capital-market-participation]], [[economic-self-reliance]] and [[tokenization]] still rest on the Fink letter alone. [[funded-pensions]] now also has Modigliani's prize lecture and the Nobel committee's text of 2017.")
sub(f, "- **Which index?** Several creators recommend the S&P 500 alone; others, and Grantham, argue for funds that reach beyond the US. See [[global-diversification]].",
    "- **Which index?** Several creators recommend the S&P 500 alone; others, and Grantham, argue for funds that reach beyond the US. Two talks call holding mostly one's own country home bias. One paper gives share returns by country, from 3.25% a year after inflation in France to 9.98% in Finland, and finds that share markets came to move together over the two decades to 2015, which weakens a world fund as a hedge. See [[global-diversification]].\n"
    "- **Do bonds cushion a fall in shares?** Creators say the two often move in opposite directions. Swensen says they usually respond alike to interest rates, a 16-country paper finds they moved together until the 1990s, and Siegel notes that both fell in 2022. See [[bonds]] and [[asset-allocation]].\n"
    "- **Do cheaper funds return more?** A study of US funds to 1999 finds that only the dearest tenth clearly did worse. Malkiel shows the cheapest quarter two points a year ahead of the dearest from 1994 to 2009, in a sort that also counts turnover. See [[index-funds]].")
sub(f, "His Fibonacci posts show no clustering of pullbacks at the ratios, in real prices or in random ones. See [[moving-averages]], [[fibonacci-levels]] and [[technical-analysis]].",
    "His Fibonacci posts show no clustering of pullbacks at the ratios, in real prices or in random ones. A fund manager who sells funds built on a trend rule says such a rule does not add to returns and does cut falls. See [[moving-averages]], [[fibonacci-levels]] and [[technical-analysis]].\n"
    "- **Does mean reversion work in futures, and are trend lines worth drawing?** The systematic trader says he has seen the first in tests he does not show, and a chart trader's one table shows almost nothing. One chart trader despises trend lines and another enters on them. Neither side shows data on the point. See [[mean-reversion-trading]] and [[technical-analysis]].")
sub(f, "no books, no study of funds sold in Europe", "no books other than a course seller's own, heard as an audiobook, no study of funds sold in Europe")
finish()
