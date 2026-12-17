import re, pathlib

src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
RAW = pathlib.Path("/home/user/investment-wiki/raw")
WIKI = pathlib.Path("/home/user/investment-wiki/wiki")


def nrm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", "'").replace("\u201d", "'").replace('"', "'")
    return re.sub(r"\s+", " ", s)


def paras(rel):
    d = {}
    for line in (RAW / rel).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"\[(\d+)\] (.*)", line)
        if m:
            d[int(m.group(1))] = nrm(m.group(2))
    return d


def pages(rel):
    t = (RAW / rel).read_text(encoding="utf-8")
    parts = re.split(r"(?m)^\[p\. (\d+)\]\s*$", t)
    return {int(parts[i]): nrm(parts[i + 1]) for i in range(1, len(parts) - 1, 2)}


def q(d, n, s):
    """A quotation, checked to stand in page or paragraph n of the capture."""
    assert nrm(s) in d[n], (n, s)
    return '"' + s + '"'


OD = pages("papers/odean-do-investors-trade-too-much-1999-raw.md")
TW = pages("papers/barber-lee-liu-odean-how-much-do-investors-lose-2009-raw.md")
KH = pages("papers/kahneman-nobel-lecture-2002-raw.md")
B05 = pages("letters/berkshire-letter-2005-raw.md")
SL = pages("papers/sharpe-nobel-lecture-1990-raw.md")
SR = paras("articles/sharpe-the-sharpe-ratio-1994-raw.md")


def od(loc): return f"([[odean-do-investors-trade-too-much-1999|Odean 1999]], {loc})"
def tw(loc): return f"([[barber-lee-liu-odean-how-much-do-investors-lose-2009|Barber et al. 2009]], {loc})"
def kh(loc): return f"([[kahneman-nobel-lecture-2002|Kahneman lecture 2002]], {loc})"
def b05(loc): return f"([[berkshire-letter-2005|Buffett letter 2005]], {loc})"
def sl(loc): return f"([[sharpe-nobel-lecture-1990|Sharpe lecture 1990]], {loc})"
def sr(loc): return f"([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], {loc})"


# figures used below, checked to be on the cited pages
for d, n, s in [(OD, 6, "1.36"), (OD, 6, "3.31"), (OD, 6, "3.32"), (OD, 6, "5.82"), (OD, 6, "49,948"), (OD, 8, "0.225"), (OD, 8, "(0.071)"),
                (KH, 3, "47/93"), (KH, 3, "164/293"), (TW, 19, "0.43% per month")]:
    assert s in d[n], (n, s)

# ------------------------------------------------------------ Drive ids
for slug, did in [("odean-do-investors-trade-too-much-1999", "11W1KNI9rreY0ofRs6m_YtmEggVFPW8Th"),
                  ("barber-lee-liu-odean-how-much-do-investors-lose-2009", "1dXXFng3uJwgDO1aXvDPApsqOtG_ZsB_Y"),
                  ("sharpe-nobel-lecture-1990", "171OIF7TGYUigjMOlWvUw5ETCz2FfxlO0"),
                  ("kahneman-nobel-lecture-2002", "1mll9eXilQkYbBumnI4Gab41acSHd9z93"),
                  ("berkshire-letter-2005", "1WanHQze3GJJYb1CIyE73npe38NvEYPHx")]:
    f = WIKI / "sources" / f"{slug}.md"
    t = f.read_text(encoding="utf-8")
    assert t.count("\ndrive_id:\n") == 1, slug
    f.write_text(t.replace("\ndrive_id:\n", f"\ndrive_id: {did}\n"), encoding="utf-8")

# ------------------------------------------------------------ the survey's source page
p = Page("sources/barber-odean-behavior-of-individual-investors.md")
p.sub("before costs (p-value about 0.07) |",
      "before costs. The survey says p-values of about 0.07; in the study itself 0.071 and 0.073 are the standard errors of estimates it marks as significant, so the survey understates the result ([[odean-do-investors-trade-too-much-1999\\|Odean 1999]], p. 8) |")
p.save()

# ------------------------------------------------------------ investor-behaviour
p = Page("concepts/investor-behaviour.md")
p.sub("a loss equal to 2.2% of Taiwan's GDP ([[barber-odean-behavior-of-individual-investors|Barber and Odean 2013]], p. 9).",
      "a loss equal to 2.2% of Taiwan's GDP ([[barber-odean-behavior-of-individual-investors|Barber and Odean 2013]], p. 9). Both studies have since been read first-hand; see the next section.")
p.sub("costs explain part of what private investors lose, and in some samples their choices explain part too.",
      "costs explain part of what private investors lose, and in some samples their choices explain part too. Two of those studies, read first-hand on 17 December 2026, say what the survey reports. At the US broker the shares bought trailed the shares sold by 3.31 percentage points over the following year, before costs " + od("p. 6") + ". In Taiwan 34% of what individuals lost arose before any cost and 66% was commission and tax " + tw("pp. 3 and 18") + ".")
p.before("### What the committee's survey of Thaler's work adds\n",
    "### Two of the studies behind the survey, read first-hand\n\n"
    "**Odean's study of a US discount broker** (tier 2, published in a journal in 1999).\n\n"
    "- **The data.** 10,000 accounts at one discount broker from January 1987 to December 1993, with 49,948 purchases and 47,535 sales " + od("pp. 2–3 and 6") + ". It is the data set of the study of selling winners above " + od("p. 16") + ". The households of the study of 2000 are other accounts at the same broker " + od("p. 3") + ". The three studies are therefore one broker's customers and not three independent samples.\n"
    "- **What was bought did worse than what was sold.** Over the next four months the shares bought returned 1.36 percentage points less than the shares sold, over one year 3.31 points less and over two years 3.32 points less, all before costs " + od("p. 6") + ". An average round trip cost about 5.9% " + od("p. 4") + ".\n"
    "- **Not explained by a need to trade.** Where a sale was followed within three weeks by a purchase, was made at a profit and closed the whole position, the gaps were wider: 2.51, 5.82 and 8.91 points " + od("p. 6") + ". Those are trades made by choice and not to raise cash, to take a tax loss or to rebalance.\n"
    "- **Against the market.** In the year after the trade the shares bought trailed the market by 2.68% and the shares sold beat it by 0.54% " + od("p. 9") + ".\n"
    "- **The author's reading.** Trading too much is what overconfidence predicts. Losing before costs is more: " + q(OD, 18, "This result is more extreme than is predicted by overconfidence alone.") + " " + od("p. 18") + ". He adds: " + q(OD, 17, "This does not mean these investors lose money") + ", because 1987 to 1993 were good years for shares " + od("p. 17") + ".\n\n"
    "**The study of every trade in Taiwan** (tier 2, published in 2009).\n\n"
    "- **The data.** Every trade and order on the Taiwan Stock Exchange from 1995 to 1999, with the kind of trader on each. Individuals did 89.5% of the trading by value " + tw("pp. 4 and 6") + ".\n"
    "- **The loss.** Individuals as a group lost NT$187 billion a year: 2.2% of Taiwan's GDP, and 3.8 percentage points a year off the return on what they held " + tw("pp. 3 and 18") + ". The paper measures that against their own holdings and not against an index.\n"
    "- **Where it went.** 27% was loss on the trades themselves, 32% commissions, 34% the tax of 0.3% on sales and 7% poor timing of the market " + tw("pp. 3 and 18") + ". The trading loss arose before any cost: the shares individuals sold went on to beat the shares they bought " + tw("pp. 12–13") + ".\n"
    "- **Who gained.** Institutions gained what individuals lost by trading, 1.5 percentage points a year after their own commissions and tax and before the fees they charge their clients " + tw("pp. 3 and 18") + ". Foreign investors took 46.2% of institutions' profit before costs " + tw("pp. 18–19") + ".\n"
    "- **Impatient orders.** Nearly all of the individuals' trading losses came from orders priced to trade at once. Institutions profited on both kinds of order " + tw("p. 13") + ".\n"
    "- **The cause is offered and not tested.** The authors name overconfidence and the wish to gamble: " + q(TW, 20, "We propose, though do not prove") + " " + tw("p. 20") + ".\n"
    "- **Limits.** One market over five years, with nine tenths of trading by individuals and a tax on every sale. The figures are totals for the group and say nothing about how many individuals lost. For the United States the authors put the loss at about 2 points a year, taken from what they call " + q(TW, 22, "Less comprehensive studies") + " " + tw("p. 22") + ".\n\n")
p.before("### Panic selling, as each creator describes it\n",
    "### Loss aversion in Kahneman's own account\n\n"
    "Daniel Kahneman's prize lecture of 2002 ([[kahneman-nobel-lecture-2002|Kahneman lecture 2002]]; tier 2 for his account of his own field. It is argument and review with choices made in experiments, and has no market data and nothing on trading).\n\n"
    "- **Two ways of thinking.** Intuition is fast and effortless, reasoning is slow and deliberate, and reasoning checks intuition only lightly " + kh("pp. 2–3") + ". Asked a puzzle about the price of a bat and a ball, 47 of 93 Princeton students and 164 of 293 Michigan students gave the quick wrong answer " + kh("p. 3") + ".\n"
    "- **Gains and losses, not wealth.** People judge an outcome as a change from a reference point " + kh("p. 13") + ". Most reject a bet with even odds " + q(KH, 13, "unless the possible win is at least twice the size of the possible loss") + " " + kh("p. 13") + ". In his value function the line is " + q(KH, 14, "steeper for losses than for gains by a factor of about 2–2.5") + " " + kh("p. 14") + ".\n"
    "- **Where it stops.** The pattern does not hold for losses large enough to mean ruin " + kh("p. 14") + ". And a person who thinks of total wealth and not of the single gain or loss decides more nearly as if risk did not matter: " + q(KH, 16, "Prospect theory is unlikely to provide an accurate description of decisions made in the wealth frame") + " " + kh("p. 16") + ". He adds that nearly all decisions are in fact framed as gains and losses " + kh("p. 16") + ".\n"
    "- **How a choice is described.** The same choice, put as lives saved or as lives lost, is answered differently. " + q(KH, 9, "The framing effect was no less pronounced among experienced physicians than it was among patients") + " " + kh("p. 9") + ".\n"
    "- **Training helps a little.** " + q(KH, 25, "statistical training does not eradicate intuitive heuristics") + ". It lets people avoid some errors when the conditions are favourable " + kh("p. 25") + ".\n"
    "- **One voice with the committee's paper.** The committee's survey above rests on the same line of work, some of it written by Kahneman and Thaler together, so on loss aversion the two sources count once. Their figures measure different things: the lecture's 2 to 2.5 is how much more a loss weighs than a gain, the committee's \"about twice\" is a selling price against a buying price (this page's reading).\n"
    "- What the limit at ruin means for the size of a position is on [[position-sizing]].\n\n")
p.save()

# ------------------------------------------------------------ day-trading
p = Page("concepts/day-trading.md")
p.line_after("- **No second market yet.**",
    "- **The whole market around the day traders.** A third study by the same authors covers every trade in Taiwan from 1995 to 1999, by all kinds of investor. Day trades were 23% of the value traded " + tw("p. 6") + ", and individuals as a group lost 3.8 percentage points a year on what they held, two thirds of it to commission and tax " + tw("pp. 3 and 18") + ". It does not analyse day traders separately. See [[investor-behaviour]].")
p.save()

# ------------------------------------------------------------ position-sizing
p = Page("concepts/position-sizing.md")
p.before("## Criticisms and limits\n",
    "One finding from research bears on sizing by how a loss feels. In experiments most people refuse an even bet unless the win is at least twice the loss " + kh("p. 13") + ". Kahneman reports two limits: the pattern does not hold for losses large enough to mean ruin " + kh("p. 14") + ", and people who weigh a bet against their total wealth decide more nearly as if risk did not matter " + kh("p. 16") + ". It is a description of how people choose (tier 2, a prize lecture), and not a test of any sizing rule. See [[investor-behaviour]].\n\n")
p.save()

# ------------------------------------------------------------ index-funds
p = Page("concepts/index-funds.md")
p.line_after("- **The arithmetic.**",
    "- **The same arithmetic from an investor.** Buffett's letter for 2005 tells it as a parable. One family owns all of American business and earns what the businesses earn. Then it pays brokers to trade among its members, then managers, then consultants to choose the managers, and each layer takes its fee out of the same earnings " + b05("pp. 17–18") + ". His guess is that these costs " + q(B05, 18, "may well amount to 20% of the earnings of American business") + " " + b05("p. 18") + ". He gives no source for the 20%. His summary: " + q(B05, 18, "For investors as a whole, returns decrease as motion increases.") + " " + b05("p. 18") + ". The letter does not mention index funds; the advice to buy one is in the letters for 1993 and 2013 (above).\n"
    "- **What the arithmetic leaves open.** It is about the average active dollar. One group of active investors can still gain from another. In Taiwan from 1995 to 1999 institutions gained 1.5 percentage points a year after their own costs, and individuals lost it " + tw("pp. 3 and 18") + ". The same paper reports that Taiwan's equity mutual funds earned 0.43% a month above a four-factor benchmark from 1995 to 2005, with weak statistical support (t = 1.90), although they charged 2.4% to 3.1% a year " + tw("p. 19") + ". That is one market in which nine tenths of trading was by individuals " + tw("p. 6") + ", and it sits beside the US fund studies that find no such return after fees (see [[market-efficiency-and-return-predictability]]).")
p.save()

# ------------------------------------------------------------ investment-industry-incentives
p = Page("concepts/investment-industry-incentives.md")
p.before("### Creators: sponsors, affiliate links and their own products\n",
    "### Layers of helpers, in Buffett's letter for 2005\n\n"
    "- Buffett describes the industry as layers that each take a fee from the same business earnings: brokers paid by the trade, then managers who trade through those brokers, then financial planners and consultants who help choose the managers " + b05("p. 17") + ", and last the managers of hedge funds and private equity who take a share of the gains as well as a fixed fee " + b05("p. 18") + ".\n"
    "- On the brokers: " + q(B05, 17, "Activity is their friend") + " " + b05("p. 17") + ". On the consultants he asks why a family that can pick neither shares nor managers should expect to pick the right consultant " + b05("p. 17") + ".\n"
    "- His estimate of the total, about a fifth of what American business earns, is a guess with no source " + b05("p. 18") + ". Tier 2 for his reasoning. Berkshire competes with these firms for investors' money and Buffett is known for this view, so it is one side's account.\n"
    "- For the arithmetic behind it see [[index-funds]]. For a measured case of who gained from whom, see the Taiwan study on [[investor-behaviour]].\n\n")
p.save()

# ------------------------------------------------------------ asset-allocation
p = Page("concepts/asset-allocation.md")
p.sub("Which of the two cases a private investor resembles is a question of evidence: see [[investor-behaviour]] for how private investors who pick shares have done.",
      "Which of the two cases a private investor resembles is a question of evidence: see [[investor-behaviour]] for how private investors who pick shares have done. Sharpe's prize lecture narrows the dispute further. The beta Buffett attacks is how much a share has moved against the market in the past. Sharpe defines beta " + q(SL, 8, "strictly as an ex ante value based on probabilistic beliefs about future outcomes") + " " + sl("p. 8") + ", and his measure of what an investor bears is the variance of the whole portfolio and not the beta of a share " + sl("p. 4") + ". The lecture reports no evidence either " + sl("p. 2") + ".")
p.before("### Stock and bond mix by age and by time horizon\n",
    "### What the pricing model adds: Sharpe's own account\n\n"
    "William Sharpe's prize lecture of 1990 sets out the capital asset pricing model, which he built on Markowitz's work (tier 2 for his account of his own field; theory, with no evidence reported " + sl("p. 2") + ").\n\n"
    "- **The market portfolio** holds every security in proportion to its value outstanding " + sl("p. 6") + ".\n"
    "- **Two funds.** If everyone can lend and borrow at one riskless rate, " + q(SL, 10, "all investors will hold combinations of the riskless asset and the market portfolio") + " " + sl("p. 10") + ". How much of each depends on the investor's tolerance for risk " + sl("pp. 10–11") + ". This is the theory behind a portfolio of one broad fund and cash or bonds (this page's reading).\n"
    "- **Which risk is paid.** Beta is how strongly a security moves with the market portfolio " + sl("p. 7") + ". In the model expected returns " + q(SL, 8, "will be linearly related to market risk, but not, as often believed, to total risk") + " " + sl("p. 8") + ". Risk that spreading removes earns nothing.\n"
    "- **Where it weakens, by his own account.** When investors cannot hold negative positions, that is, cannot borrow or sell short freely, the market portfolio " + q(SL, 18, "may not be efficient") + " and expected return need not rise in line with beta " + sl("p. 18") + ".\n"
    "- **Funds.** He names index funds once, among the packages of securities that cut the cost of spreading widely " + sl("p. 20") + ".\n"
    "- **A stake.** He thanks colleagues at his own advisory firm " + sl("p. 1") + ".\n"
    "- For a way to compare funds by return against variability, see [[sharpe-ratio]]. What tests of the model found is on [[market-efficiency-and-return-predictability]].\n\n")
p.save()

# ------------------------------------------------------------ market-efficiency
p = Page("concepts/market-efficiency-and-return-predictability.md")
p.line_after("- This is the empirical counterpart of the argument from arithmetic on [[index-funds]]",
    "- **What risk-adjusted means here.** A return is set against the return the risk taken should have earned. In the capital asset pricing model that risk is beta, how strongly a holding moves with the market, and expected return rises in line with it " + sl("p. 8") + ". Jensen's measure is of this kind and rests on a market index, which the Sharpe ratio does not " + sr("para. 37") + ". See [[sharpe-ratio]] and [[asset-allocation]].\n"
    "- **One market where funds did earn more.** Taiwan's equity mutual funds earned 0.43% a month above a four-factor benchmark from 1995 to 2005, after expenses, with weak statistical support (t = 1.90) " + tw("p. 19") + ". The authors tie it to the losses of individuals, who did nine tenths of the trading there " + tw("pp. 6 and 19") + ".")
p.save()

# ------------------------------------------------------------ backtesting-pitfalls
p = Page("concepts/backtesting-pitfalls.md")
p.before("## Evidence\n",
    "## Reading a Sharpe ratio from a test\n\n"
    "From William Sharpe's article of 1994 on the ratio (tier 2; algebra and illustrative numbers, no data). The ratio itself is on [[sharpe-ratio]].\n\n"
    "- **It is a significance test in other units.** The historic ratio times the square root of the number of returns equals the t-statistic of the average differential return " + sr("para. 19") + ". A high ratio from few returns therefore proves little (this page's reading).\n"
    "- **The period changes the figure.** " + q(SR, 20, "The Sharpe Ratio is not independent of the time period over which it is measured") + " " + sr("para. 20") + ". He advises measuring over short periods such as months and then annualizing " + sr("paras. 25–26") + ".\n"
    "- **History is not a forecast.** Using unadjusted historic ratios as predictions " + q(SR, 100, "is subject to serious question") + " " + sr("para. 100") + ".\n"
    "- **Silent on many tries.** The article says nothing about the best ratio among many strategies tested. A paper on that is listed on [[source-suggestions-2026-12]].\n\n")
p.save()

# ------------------------------------------------------------ new concept page: sharpe-ratio
f = WIKI / "concepts" / "sharpe-ratio.md"
assert not f.exists()
f.write_text(
    "---\ntype: concept\ntitle: Sharpe ratio\naliases: [\"Sharpe Ratio\"]\ntags: [risk, performance-measurement, funds, systematic]\ncreated: 2026-12-17\nupdated: 2026-12-17\n---\n\n"
    "# Sharpe ratio\n\n"
    "The Sharpe ratio is the average of a differential return, a fund's or a strategy's return less a benchmark's, divided by the standard deviation of that difference " + sr("paras. 10 and 58") + ". It is one way of setting a return against the risk taken to earn it. The wiki has it from one source: the article of 1994 by William Sharpe, after whom it is named. That article is algebra with illustrative numbers and has no data and no test (tier 2).\n\n"
    "## How it works\n\n"
    "- **The benchmark.** At first it was a riskless security. Later Sharpe widened it to a passive portfolio with the same style as the fund " + sr("paras. 38–39") + ".\n"
    "- **A worked figure.** An average return of 6% a year above the riskless rate, with a standard deviation of 15%, gives a ratio of 0.40. Sharpe offers that as a picture of the stock market and names no country, period or source " + sr("para. 27") + ".\n"
    "- **Size does not change it.** The ratio is the same whatever the scale of the position " + sr("para. 46") + ". The article assumes that the investor can borrow and sell short " + sr("paras. 41–42") + ".\n"
    "- **The period does.** " + q(SR, 20, "The Sharpe Ratio is not independent of the time period over which it is measured") + " " + sr("para. 20") + ". He advises measuring over short periods such as months and then annualizing " + sr("paras. 25–26") + ".\n"
    "- **Its tie to significance.** The historic ratio times the square root of the number of returns equals the t-statistic of the average differential return " + sr("para. 19") + ". See [[backtesting-pitfalls]].\n\n"
    "## Evidence\n\n"
    "None. The source shows no fund's ratio and tests nothing. On the ratio as a forecast Sharpe is cautious himself: using unadjusted historic ratios as predictions " + q(SR, 100, "is subject to serious question") + " " + sr("para. 100") + ".\n\n"
    "## Criticisms and limits\n\n"
    "- **It ignores how holdings move together.** " + q(SR, 102, "it is essential to remember that the Sharpe Ratio does not take correlations into account") + " " + sr("para. 102") + ". A fund with a lower ratio and a lower correlation with the investor's other holdings can be the better addition " + sr("para. 78") + ". When one fund of a kind is added, the one with the highest predicted ratio " + q(SR, 82, "may reasonably be chosen, if it can be assumed that all the funds in the set have similar correlations with the other holdings") + " " + sr("para. 82") + ".\n"
    "- **It needs two returns.** " + q(SR, 99, "The Sharpe Ratio does not cover cases in which only one investment return is involved") + " " + sr("para. 99") + ". A fund's own average return over its own standard deviation, one meaning of *information ratio*, " + q(SR, 31, "may in some instances lead to wrong decisions") + " " + sr("para. 31") + ". In his example fund X, with 5% expected and a standard deviation of 10%, beats fund Y, with 8% and 20%, on that measure by 0.50 to 0.40. With a riskless rate of 3% it loses on the Sharpe ratio by 0.20 to 0.25 " + sr("para. 32") + ".\n"
    "- **Risk here is variability.** Buffett rejects that meaning of risk ([[berkshire-letter-1993|Buffett letter 1993]], para. 84). The ratio uses no market index " + sr("para. 37") + ", so his objection to beta does not reach it, and his objection to volatility as the measure does (this page's reading). The dispute is on [[asset-allocation]].\n"
    "- **The author's stake.** He writes about the measure that carries his name, and the article recommends his own method of sorting funds by style " + sr("para. 40") + ".\n"
    "- **Not read.** The article's equations and its one exhibit are images and are not in the capture. The formula for several periods " + sr("paras. 21–23") + " was not read.\n\n"
    "## In practice\n\n"
    "- **Several strategies at once.** Among strategies that are uncorrelated with each other and with the rest of the portfolio, Sharpe's rule is to take risk in each in proportion to its ratio. A ratio of zero is left out and a negative one is held short " + sr("para. 97") + ".\n"
    "- **What a reported ratio should come with** (this page's reading of paras. 19, 20 and 38–39): the benchmark, the length of each return period, and the number of returns.\n\n"
    "## Gaps\n\n"
    "- Any study of how well past ratios forecast later ones, and the ratios of real funds or indices.\n"
    "- How testing many strategies inflates the best ratio found. A paper on that is listed on [[source-suggestions-2026-12]].\n"
    "- Measures that count only losses. Markowitz calls one more plausible than variance ([[markowitz-nobel-lecture-1990|Markowitz lecture 1990]], p. 8).\n\n"
    "## Related\n\n"
    "- [[asset-allocation]]\n- [[backtesting-pitfalls]]\n- [[market-efficiency-and-return-predictability]]\n- [[index-funds]]\n- [[sharpe-arithmetic-of-active-management-1991]]\n", encoding="utf-8")

# ------------------------------------------------------------ index
p = Page("index.md")
p.line_after("- [[nobel-2017-thaler-background]]:",
    "- [[odean-do-investors-trade-too-much-1999]]: Odean's study of 10,000 accounts at a US discount broker, 1987 to 1993: the shares bought went on to do worse than the shares sold, before costs.\n"
    "- [[barber-lee-liu-odean-how-much-do-investors-lose-2009]]: Every trade in Taiwan, 1995 to 1999: individuals as a group lost 3.8 points a year, two thirds of it to commission and tax, and institutions gained.\n"
    "- [[kahneman-nobel-lecture-2002]]: Daniel Kahneman's prize lecture: intuition and reasoning, loss aversion and its size, framing, and where the pattern stops.\n"
    "- [[sharpe-nobel-lecture-1990]]: William Sharpe's prize lecture: the capital asset pricing model, beta and the market portfolio in his own account. Theory, no evidence.\n"
    "- [[sharpe-the-sharpe-ratio-1994]]: Sharpe's article of 1994 on the ratio named after him: definition, what it is for and what it misses. Algebra, no data.\n"
    "- [[berkshire-letter-2005]]: Buffett's letter for 2005: the parable of the family and its helpers on what investors pay in costs, and the wind-down of General Re's derivatives.")
p.line_after("- [[market-efficiency-and-return-predictability]]:",
    "- [[sharpe-ratio]]: Return above a benchmark against the variability of that difference: definition, how to read a figure, and what the measure misses. One source, no data.")
p.save()

# ------------------------------------------------------------ suggestions page
p = Page("analyses/source-suggestions-2026-12.md")
p.line_after("| [[nobel-2017-thaler-background]] | The Nobel Prize's own site",
    "| [[odean-do-investors-trade-too-much-1999]], [[barber-lee-liu-odean-how-much-do-investors-lose-2009]] | The author's page at his university | Read in the fourth batch, tier 2 | [[investor-behaviour]], [[day-trading]], [[index-funds]] |\n"
    "| [[sharpe-the-sharpe-ratio-1994]], [[sharpe-nobel-lecture-1990]], [[kahneman-nobel-lecture-2002]] | The author's page at his university; the Nobel Prize's own site | Read in the fourth batch, tier 2 | [[sharpe-ratio]], [[asset-allocation]], [[backtesting-pitfalls]], [[investor-behaviour]], [[position-sizing]] |\n"
    "| [[berkshire-letter-2005]] | Berkshire Hathaway's own site | Read in the fourth batch, tier 2 | [[index-funds]], [[investment-industry-incentives]] |")
p.save()

# ------------------------------------------------------------ overview
p = Page("overview.md")
p.sub("The wiki rests on 82 sources: one chairman's letter, seven of Warren Buffett's letters", "The wiki rests on 88 sources: one chairman's letter, eight of Warren Buffett's letters")
p.sub("one journal article, six research papers of which three are working drafts, three background papers by the Nobel committee, three Nobel lectures,",
      "two journal articles, eight research papers of which three are working drafts, three background papers by the Nobel committee, five Nobel lectures,")
p.sub("| 2, rigorous secondary | 22 | A Warren Buffett lecture, for his own words only, seven of his shareholder letters",
      "| 2, rigorous secondary | 28 | A Warren Buffett lecture, for his own words only, eight of his shareholder letters")
p.sub("and its survey of Richard Thaler's work on how people decide. All but the lecture were read on 17 December 2026 |",
      "and its survey of Richard Thaler's work on how people decide. Two more studies of private investors' trades, at a US broker and across the whole Taiwan market. The prize lectures of Sharpe and Kahneman, and Sharpe's article on the ratio named after him. All but the Buffett lecture were read on 17 December 2026 |")
p.sub("Twenty-two tier 2 sources, most of them American.", "Twenty-eight tier 2 sources, most of them American.")
p.save()

# ------------------------------------------------------------ log
p = Page("log.md")
p.text = p.text.rstrip("\n") + """

## [2026-12-17] ingest | Fourth research batch (six sources)

Second research stretch, asked for by the owner on 17 December 2026 for 90 minutes. Filed without the per-source note, under "Research stretches".

- Sources, all tier 2: [[odean-do-investors-trade-too-much-1999]], [[barber-lee-liu-odean-how-much-do-investors-lose-2009]], [[kahneman-nobel-lecture-2002]], [[sharpe-nobel-lecture-1990]], [[sharpe-the-sharpe-ratio-1994]], [[berkshire-letter-2005]]. Five PDFs are in the Drive folder; the Sharpe article was a web page.
- New page: [[sharpe-ratio]]. Changed: [[investor-behaviour]] (two studies read first-hand, Kahneman on loss aversion), [[day-trading]], [[position-sizing]], [[index-funds]], [[investment-industry-incentives]], [[asset-allocation]] (the pricing model in Sharpe's account), [[market-efficiency-and-return-predictability]], [[backtesting-pitfalls]], [[source-suggestions-2026-12]], [[overview]], [[index]].
- Judgment calls. Tiers: the two published studies are tier 2 as journal articles; the two prize lectures are tier 2 under the rule for prize lectures, and each page says they are argument and no test; Sharpe's article is tier 2 although the capture does not show peer review; the letter is tier 2 for Buffett's reasoning, and its figure of 20% for costs is recorded as a guess.
- Independence. Odean's study of 1999 uses the data of his study of 1998, and the households of 2000 are other customers of the same broker: recorded as one broker and not three samples. Kahneman's lecture and the Nobel committee's paper of 2017 go back to the same work and count once on loss aversion.
- Conflicts. No new callout. The callout on [[investor-behaviour]] (costs or choice of shares) now cites both studies first-hand, and the one on [[asset-allocation]] (Markowitz against Buffett) now says how Sharpe's beta differs from the one Buffett attacks.
- A correction to a source page: the survey of 2013 gives Odean's result with p-values of about 0.07. In the study itself those numbers are standard errors of estimates marked as significant. The survey's page now says so.
- Against the wiki's earlier wording: Taiwan's equity funds earned more than their benchmark after expenses in 1995 to 2005, with weak support. It is recorded on [[index-funds]] and [[market-efficiency-and-return-predictability]] beside the US fund studies, as a different market and not as a conflict.
- Left out: the letter's derivatives and debt passages wait for the fifth batch, which has two more letters on the subject. No page for the capital asset pricing model of its own; it is a section of [[asset-allocation]]. The equations of Sharpe's article are images and were not read.
"""
DONE.append(p)
for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print("pages written:", len(DONE))
