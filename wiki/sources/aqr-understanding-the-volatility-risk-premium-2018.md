---
type: source
title: "Understanding the Volatility Risk Premium"
aliases: ["AQR volatility premium paper"]
kind: paper
authors: ["Ing-Chea Ang", "Roni Israelov", "Rodney Sullivan", "Harsha Tummala"]
publisher: "AQR Capital Management, LLC (white paper)"
published: "2018-05"
url: https://www.aqr.com/-/media/AQR/Documents/White-Papers/Understanding-the-Volatility-Risk-Premium.pdf
drive_id: 1se9bstRw_9kXkk8Ej_5c00BkSr52pVkp
raw: raw/papers/aqr-understanding-the-volatility-risk-premium-2018-raw.md
status: ingested
tier: 3
ingested: 2026-12-25
tags: [paper, white-paper, asset-manager, options, put-options, option-selling, volatility-risk-premium, implied-volatility, backtest, tail-risk, s-and-p-500, united-states]
created: 2026-12-25
updated: 2026-12-25
---

# Understanding the Volatility Risk Premium

A 16-page white paper published by the asset manager AQR Capital Management, LLC, of Greenwich, Connecticut (p. 16), and dated "May 2018" (p. 1). Its four authors are staff of the firm: Ing-Chea Ang, Vice President; Roni Israelov, Principal; Rodney Sullivan, Vice President; and Harsha Tummala, Managing Director (p. 1). The argument runs from p. 3 to p. 10, the references are on p. 11 and the disclosures on pp. 12–13. Two empty pages for notes follow (pp. 14–15), and a back cover (p. 16). It is the firm's own finished publication: it names no journal, carries no version mark and does not call itself a draft. Text captured on 2026-12-25 in [[aqr-understanding-the-volatility-risk-premium-2018-raw]].

**Tier 3 because:** it is the work of named staff of an asset manager, who state the data sources, the option rule and the treatment of costs for each backtest and cite published papers; it is not peer reviewed, its results are the firm's own hypothetical backtests, and its disclosures say of it: "This material is not research and should not be treated as research." (p. 12).

**Conflicts of interest:**

- **The firm offers what the paper recommends.** All four authors are AQR staff by the cover (p. 1). The disclosures speak of "products offering this strategy" (p. 12), and the paper closes: "we find compelling evidence in support of allocating to the VRP" (p. 10). A manager that is paid to run such strategies gains if readers accept that conclusion (this page's reading). The paper names no fund and no fee.
- **Whose results.** The firm's own hypothetical backtests. They are not the record of a fund and not what any client earned: Exhibits 3, 4 and 5 are each marked "not representative of a portfolio AQR currently manages" (pp. 5–7).
- **A marketing document by one of its own notices.** The notice for readers in the Middle East calls it a marketing communication distributed on behalf of the firm (p. 13; read from the PDF, because the capture holds no text for that page).
- **Own work as support.** Three of the eight references have Israelov among their authors, one of them with Tummala. Two of the three are AQR working papers and one appeared in the Journal of Portfolio Management (p. 11). Three points rest on them and are not shown here: that protective puts protect poorly, that the premium persists when volatility is low, and the evidence on covered calls across countries, which is cited without a result (pp. 5, 8 and 9).
- **The cost estimate is the firm's.** The transaction costs taken off in the backtests come from AQR's own records, and no figure is given (p. 12).

**How to use it:** as the wiki's first measured figures on the two sides of an option trade: what one stated rule for buying, and one for selling, one-month puts on the S&P 500 would have returned from 1996 to 2016, by the backtest of a firm that offers the selling side. It can also be cited for the risks it names itself. It cannot support a statement about what real sellers of options, funds or private investors have earned, about any market other than the S&P 500, about years after 2016, or about costs beyond the firm's undisclosed estimate. Its recommendation to allocate is the view of an interested party.

## Summary

The authors treat options as insurance. A buyer of a put pays a premium to be covered against a fall in price, and the seller keeps the premium unless the fall comes. They argue that buyers pay more than the cover is worth, for two reasons: investors are averse to risk, and they think crashes far more likely than they have been. For the second reason they point to a survey run at Yale, in which about two thirds of investors have put the chance of a catastrophic crash within six months above 10%. The gap between what an option costs and what it is worth is what they call the volatility risk premium, or VRP, and the seller collects it.

The evidence is a pair of backtests on the S&P 500 from January 1996 to December 2016. An investor who held the index and each month bought a put 5% below the market cut volatility from 16.1% to 12.7% and the worst fall from 62% to 57%, and gave up most of the return: 1.8% a year over cash against 5.1% for the index alone. An investor who sold the same put each month and hedged the market exposure every day earned 1.5% a year over cash with a volatility of 2.2%, and at the worst point, which the chart puts in 2008, stood 10% below an earlier peak. These figures are hypothetical. They are after the firm's own estimate of transaction costs and before fees.

A second backtest, of a broader mix of sold options and before all costs, is used to show that the returns had little correlation with stocks, bonds, commodities and four investment styles. The authors then qualify the point themselves. The seller's worst results came when the market moved suddenly, in either direction. The two months the paper marks are September 2008, when the index fell about 10%, and March 2000, when it rose about 10%. They advise sizing a position for that risk, list four ways of holding the strategy and conclude that the case for an allocation is compelling. The paper shows no live result, no test on any other market or period, and nothing on what a private investor would face.

## Key claims

### What the premium is and why it should exist

- **In one sentence.** The premium is "the compensation investors earn for providing insurance against market losses" (p. 1).
- **Two definitions.** In the text it is the spread between an option's purchase price and its fair value, which is the seller's expected profit over time. A footnote gives the technical version: the spread between an option's implied volatility and "the underlying asset's subsequent realized volatility" (p. 4). Implied volatility is explained on [[volatility]].
- **The worked example.** A put with a strike price of $100 costs $2. If the share ends above $100 the option expires worthless and the seller has earned $2. If it ends below, the seller pays the buyer the difference between $100 and the share price (p. 4).
- **Why the premium should last.** The seller has to be paid for exposure to sharp price moves, and market participants consistently overestimate the likelihood of crashes and so possibly the value of protection (p. 4).
- **Where.** The authors say the premium exists across countries and in many asset classes (p. 3). They test one index and cite Fallon, Park and Yu (2015) for the other option markets (pp. 6 and 11).
- **When volatility is low.** Citing Israelov and Nielsen (2015), they say that even in calm markets implied volatility has tended to be above realized volatility, so that selling options then has still been profitable on average (p. 8). No figures for implied or realized volatility appear in this paper.
- **The strategy in their words.** An investor may profit by "systematically selling options to underwrite financial insurance for profit" (p. 1).

### The survey behind the behavioural argument

- **The question.** A Yale survey asks retail and institutional investors for the probability of a "catastrophic stock market crash" in the United States within the next six months, like those of 28 October 1929 or 19 October 1987 (p. 3).
- **The answers.** From April 1989 to December 2016, with a few exceptions, a majority of both groups put that probability above 10%: roughly two thirds of them on average (p. 3).
- **The comparison.** The authors set against this a historical likelihood of "only approximately 1%" (p. 3). They give no source, period or definition of a crash for that figure.
- **The source.** Goetzmann, Kim and Shiller (2016), an NBER working paper (pp. 3 and 11). A lecture on options by Robert Shiller is on [[yale-shiller-options-markets-2011]].

### The buyer's side: a protective put, 1996 to 2016

The rule: hold the S&P 500 and a front-month S&P 500 put chosen to be 5% out of the money, sized to unit leverage, held to expiry and then replaced (p. 5).

| 4 January 1996 to 31 December 2016 | S&P 500 | S&P 500 plus protective put |
|---|---|---|
| Annualized return, over cash | 5.1% | 1.8% |
| Annualized volatility | 16.1% | 12.7% |
| Sharpe ratio | 0.32 | 0.14 |
| Maximum drawdown | −62% | −57% |
| Beta to the S&P 500 | 1.00 | 0.73 |

All figures were read from the PDF (p. 5). They are hypothetical, and the exhibit's note reads: "Returns are net of estimated transaction costs and excess of cash" (p. 5). Cash is US three-month LIBOR (p. 5).

- **The authors' verdict.** The hedge did lower risk, but "continuously buying puts to hedge against market risk can be quite expensive" (p. 5).
- **The trade in numbers.** The buyer gave up 3.3 points of return a year for 3.4 points less volatility and a worst fall 5 points smaller (this page's arithmetic, from p. 5).
- **Not all of the 3.3 points is premium.** The put also lowered the portfolio's beta to 0.73. With 0.27 less market exposure, about 1.4 points of the index's 5.1% would be missing whatever the put cost (this page's arithmetic, from p. 5). The paper does not split the shortfall.
- **A further finding, cited and not shown.** Israelov (2017), listed as an AQR working paper (p. 11), is said to find that the protection of such puts is "not compelling due to path dependency" (p. 5).

### The seller's side: a hedged short put, 1996 to 2016

The rule: sell the same 5% out-of-the-money put every month, hold it to expiration, and hedge the market exposure in the option every day by selling S&P 500 futures short, which is called delta-hedging (p. 6).

| 4 January 1996 to 31 December 2016 | Short options, hedged |
|---|---|
| Annualized return, over cash | 1.5% |
| Annualized volatility | 2.2% |
| Sharpe ratio | 0.68 |
| Maximum drawdown | −10% |
| Beta to the S&P 500 | 0.04 |

All figures were read from the PDF (p. 6). They are hypothetical, and the note says returns are "net of estimated transaction costs, gross of fees, and excess of cash" (p. 6).

- **The comparison the authors draw.** A Sharpe ratio of 0.68 against 0.32 for holding the index over the same years (p. 6).
- **When it lost.** "its drawdowns coincided with equity market crashes" (p. 6). Their example is 2008. On the chart that loss is a near-vertical drop late in 2008 (this page's reading of the chart in the PDF, p. 6).
- **Why.** As with most insurance, "option contracts pay out during bad times" (p. 6).
- **The worst fall against the average year.** A drawdown of 10% is between six and seven years of the average return of 1.5%, and about four and a half times the yearly volatility of 2.2% (this page's arithmetic, from p. 6).
- **An illustration and not a product.** The put was chosen to be the other side of the buyer's trade. A portfolio built to collect the premium "would generally be constructed differently across a number of dimensions" (p. 6). The paper does not say how.
- **The seller's 1.5% and the buyer's 3.3 points are not two sides of one sum.** The seller is hedged every day and the buyer is not (this page's reading).

### A second backtest, used for correlations

- **A different strategy.** It sells equal amounts of three front-month S&P 500 positions: a 25-delta put, a 25-delta call and a 50-delta straddle. They are held to expiration and beta-hedged daily (p. 7).
- **Before all costs.** "Results are gross of transaction costs and fees" (p. 7).
- **What is reported for it.** Correlations and one scatter chart. No return, volatility, Sharpe ratio or drawdown is given for this strategy (pp. 7–8).

Correlation of its monthly returns, February 1996 to December 2016, read from the PDF (p. 7):

| With | Correlation |
|---|---|
| Stocks (S&P 500) | 0.07 |
| Bonds (Barclays US Aggregate) | 0.07 |
| Commodities (Bloomberg Commodity Index) | 0.11 |
| Value | −0.07 |
| Momentum | 0.12 |
| Carry | 0.14 |
| Defensive | −0.06 |

- **The four styles** are hypothetical long–short portfolios across several asset classes, defined in Asness and others (2015) (p. 7).
- **The authors' reading.** The premium may be a diversifying source of return for many investors (p. 7).

### The risks the paper names

- **The main risk.** For a hedged seller of options it is exposure to sudden, large market moves. Those are the events the seller has insured, and the reason the seller expects to be paid (p. 7).
- **Why the hedge does not remove it.** Such a strategy "typically has little exposure to small market moves" (p. 7). Options are nonlinear, and in a large move the strategy is exposed to the market through the option's convexity (p. 7). How a delta hedge works, and that it holds only for small moves, is on [[options]].
- **Average correlation misleads.** The low average correlation with the market "does not tell the complete story" (p. 7). What matters is how the strategy does in particular conditions (p. 8).
- **Both directions.** Exhibit 6 is headed "VRP Strategies Tend to Have Their Worst Performance during Sudden Market Changes — Either Up or Down" (p. 8). Its two marked months are March 2000 and September 2008, when the S&P 500 gained and lost approximately 10% (p. 8).
- **The size of those losses, read by eye.** The chart prints no values. On it the strategy lost about 3.5% in September 2008 and a little under 2% in March 2000. No other month of the 251 lost more than about 1.2%, and the best month gained about 1.2% (this page's reading of the chart in the PDF, p. 8; the count of months is this page's arithmetic).
- **The largest falls in the index were not the worst months.** The two months in which the index fell most, by roughly 17% and 15% on the chart, show losses for the strategy of under 1% (this page's reading of the chart in the PDF, p. 8).
- **The path matters more than the direction.** Sharp moves with high daily realized volatility can bring losses. In a gradual decline with low daily realized volatility the strategy may be flat or even gain, so a falling market need not mean a loss for the seller (p. 8).
- **Sizing.** As a holding of its own the strategy can suffer meaningful "drawdowns during sharp market swings", so an allocation should be sized "appropriately to reflect this tail risk" (p. 9).
- **A caveat in the note.** "Diversification does not eliminate the risk of experiencing investment losses." (p. 7).

### Four ways to hold it, and the conclusion

- **Alone, with a beta of zero.** A market-neutral portfolio of sold options, the main subject of the paper. The authors say it typically has steady, "positive returns in most market environments" (p. 9).
- **Inside a multi-strategy portfolio,** for investors who do not want it as a holding of its own (p. 9).
- **Buy-write, put-write or covered call, with a beta of about 0.5.** The aim is returns like those of shares with less risk. They cite Israelov, Klein and Tummala (2017) for evidence across countries and give no figures (p. 9).
- **On top of a full share portfolio, with a beta of 1.** The portfolio stays invested in shares and adds the sold options, to beat a share index at similar risk (p. 9).
- **The conclusion.** The backtest shows positive returns and "a respectable Sharpe ratio" (p. 10), and: "we find compelling evidence in support of allocating to the VRP" (p. 10).

### What the disclosures say

- **Not research and not a view of the firm.** "This material is not research and should not be treated as research." (p. 12). It also "does not represent a formal or official view of AQR" (p. 12).
- **Not advice.** It is for information only and is no offer or recommendation, "nor should the attached information serve as the basis of any investment decision" (p. 12).
- **Hypothetical results.** A paragraph in capitals says that such results are generally prepared with the benefit of hindsight, that they frequently differ sharply from the results later achieved, that hypothetical trading involves no financial risk, and that the ability to withstand losses and to keep to a trading programme through them can change actual results (p. 12).
- **The models.** The results apply "the quantitative models as currently in effect on the date first written above" (p. 12). The same paragraph adds: "Discounting factors may be applied to reduce suspected anomalies." (p. 12). And: "This backtest's return, for this period, may vary depending on the date it is run" (p. 12).
- **The assumptions.** Some were made for modelling and "are unlikely to be realized" (p. 12). The firm gives no assurance that they are reasonable or that all of them have been stated (p. 12).
- **Costs and fees.** The transaction costs come from AQR's "historical realized transaction costs and market data" (p. 12). On fees: "Actual advisory fees for products offering this strategy may vary." (p. 12).
- **The past.** "Past performance is not a guarantee of future performance." (p. 12).
- **Indices** are calculated as total returns with dividends reinvested (p. 12).
- **Circulation.** The document is said to be only for the person to whom AQR delivered it, and "it is not to be reproduced or redistributed to any other person" (p. 12). The copy captured here is the one on the firm's public website, at the address in the capture's header.
- **Regional notices.** A further page holds notices for readers in Australia, Canada, the Middle East, the European Economic Area, the United Kingdom and Asia-Pacific, and statements for China, Singapore, Korea and Japan that the document is no offer of any fund the firm manages (p. 13; read from the PDF, because the capture holds no text for that page).

## Evidence and method

Three backtests on one index, and one survey series taken from others. No live results.

- **Data.** AQR, Bloomberg and OptionMetrics for the option tests (pp. 5–8). The Yale School of Management for the survey, April 1989 to December 2016 (p. 3).
- **Market and period.** Options on the S&P 500, United States. 4 January 1996 to 31 December 2016 for the buyer and the seller (pp. 5–6). February 1996 to December 2016, in monthly returns, for the correlations (pp. 7–8). That is 21 calendar years and 251 months (this page's arithmetic).
- **The buyer's test.** The index plus front-month puts 5% out of the money, sized to unit leverage and held to expiry. Returns after estimated transaction costs and over US three-month LIBOR. The note does not mention fees (p. 5).
- **The seller's test.** The same puts sold, held to expiry and delta-hedged daily with S&P 500 futures. Returns after estimated transaction costs, before fees and over US three-month LIBOR (p. 6).
- **The correlation test.** A 25-delta put, a 25-delta call and a 50-delta straddle sold in equal amounts, held to expiration and beta-hedged daily, before transaction costs and fees (p. 7). The authors cite Hull and White (2016) for ways of adjusting the standard Black–Scholes delta to hedge market beta (p. 7). They do not say which delta the seller's test uses.
- **What is measured.** Annualized return, annualized volatility, Sharpe ratio, maximum drawdown and beta for the first two tests (pp. 5–6). Monthly correlations and a scatter of monthly returns against the index for the third (pp. 7–8).
- **The comparison series.** The S&P 500, the Barclays US Aggregate bond index and the Bloomberg Commodity Index, and four style portfolios from Asness and others (2015) (p. 7).
- **The cost estimate.** Based on the firm's own past trading costs and market data. No spread, commission or cost per trade is stated (p. 12).
- **Not reported.** Returns by year or by sub-period, the worst day or month in figures, any measure of asymmetry, any test of statistical significance, any other strike, maturity, index or country, and any result outside the sample (this page's reading of pp. 5–8).
- **The Sharpe ratios agree with the other rows.** 5.1 divided by 16.1 is 0.32, 1.8 by 12.7 is 0.14 and 1.5 by 2.2 is 0.68 (this page's arithmetic, from pp. 5–6).
- **The survey.** One chart of the share of respondents who answer above 10%, with the median for each group. The 1% set against it has no stated basis (p. 3).

## Limits and open questions

- **Hypothetical, by an interested party.** Every return figure is a backtest run by a firm that offers the strategy, with the firm's own models and cost estimate (pp. 5–6 and 12). There is no fund record and no client result. What makes a backtest unreliable is on [[backtesting-pitfalls]].
- **One index, one period, one rule.** The S&P 500, 1996 to 2016, one-month puts 5% out of the money. The claim that the premium exists in other countries and asset classes rests on a citation (pp. 3 and 6).
- **Implied against realized volatility is asserted and not shown.** The paper defines the premium by that gap (p. 4) and prints no series of either.
- **Costs.** After AQR's undisclosed estimate of transaction costs and before fees for the returns, and before all costs for the correlations (pp. 6–7). Nothing on margin or collateral for sold options, on tax, or on what a private investor would pay.
- **The shape of the returns is barely described.** The paper speaks of tail risk and convexity (pp. 7 and 9). It gives one maximum drawdown and one scatter chart, and no measure of skewness, no worst month in figures and no results by year. The Sharpe ratio on which its comparison with the index rests is built from volatility, and volatility says little about a strategy whose losses come in rare large steps (this page's reading).
- **The drawdown of 10% belongs to one set-up.** A hedge adjusted every day, at unit leverage. The paper does not say what the same options would have lost without the hedge, with a hedge adjusted less often, or at a larger size.
- **Neither crash the survey names is in the sample.** The survey question refers to 28 October 1929 and 19 October 1987 (p. 3). The option data begin in January 1996 (p. 5). The largest loss the backtest shows is that of 2008 (p. 6). What a day like either of those two would have done to the hedged seller is not tested (this page's reading).
- **Returns from one strategy, diversification from another.** The return and drawdown are those of a single sold put, after costs. The correlations and the worst months are those of a mix of three positions, before costs (pp. 6–8).
- **Terms left undefined.** Unit leverage, 25-delta, straddle and front month are used without explanation (pp. 5–7). This page reads unit leverage as options on an amount equal to the value of the portfolio (this page's reading). Delta is explained on [[options]].
- **Not about private investors.** The seller in the test adjusts a futures hedge every day. The paper does not say whether a private investor could do so or at what cost. For the unhedged versions it names, buy-write and covered calls, it gives no figures (p. 9).
- **No volatility funds.** The paper does not mention the VIX or the funds built on it, which are on [[volatility-funds]]. The collapse of 2018 recorded there lies after the end of its data.
- **The crash odds.** Two thirds of respondents saying more than 10% is compared with a frequency of about 1% that has no source (p. 3). The paper does not show that buyers of options hold the beliefs of the survey's respondents.
- **United States throughout.** A US index, US dollar cash rates and a US survey. Nothing bears on Switzerland. The regional notices name ten countries and regions, and Switzerland is not among them (p. 13; read from the PDF).
- **Dated.** The cover says May 2018 and the data end in December 2016. The file's properties give 10 May 2018 as the date of creation and 15 November 2023 as the date of last change (read from the PDF's properties, which are not in the capture). What was changed in 2023 is not known.
- **Marks of the capture.**
  - The two columns of text are interleaved line by line on five pages (pp. 3, 4, 7, 8 and 9), so sentences there cannot be read straight through in the capture. They were read in the PDF.
  - The six exhibits are charts, two of them with tables. The charts are not captured, and the tables and bar labels come out as loose numbers. Every figure on this page was read from the PDF.
  - The capture holds no text for one page of disclosures (p. 13). The PDF shows a full page of regional notices there.
  - One word hyphenated at a line end is run together, as out-of-themoney (p. 6).
- **Slips in the document.** One reference, Asness and Frazzini (2013), is not cited anywhere in the text or the footnotes (p. 11). A footnote writes Fallon et. al. (p. 6).
- **Page numbers.** The printed numbers agree with the capture's from the third page to the fifteenth. The cover, the contents page and the back cover carry no number.

## Feeds into

- Concepts: [[options]], [[volatility]], [[volatility-funds]]
- Not yet on any page: filed in the batch of 2026-12-25.
