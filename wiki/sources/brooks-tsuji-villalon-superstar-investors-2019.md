---
type: source
title: "Superstar Investors"
aliases: ["Brooks, Tsuji and Villalon 2019"]
kind: paper
authors: ["Jordan Brooks", "Severin Tsuji", "Daniel Villalon"]
publisher: "The Journal of Investing"
published: "2019-02"
url: https://www.aqr.com/-/media/AQR/Documents/Journal-Articles/JOI_Feb19_SuperstarInvestors---Brooks_Tsuji_Villalon.pdf
drive_id: 1G0NVajvGPjSajJgOjWx8MrgbpTKwSFe9
raw: raw/papers/brooks-tsuji-villalon-superstar-investors-2019-raw.md
status: ingested
tier: 3
ingested: 2026-12-25
tags: [paper, practitioner-journal, asset-manager, factors, performance-attribution, alpha, warren-buffett, berkshire-hathaway, value, quality, low-risk, leverage, momentum, trend-following, bond-funds, hedge-funds, mutual-funds, market-timing, hindsight, united-states]
created: 2026-12-25
updated: 2026-12-25
---

# Superstar Investors

A 12-page article by Jordan Brooks, Severin Tsuji and Daniel Villalon, whom its first page places "at AQR Capital in Greenwich, CT." (p. 3). It takes four famous records, Berkshire Hathaway, PIMCO's Total Return Fund under Bill Gross, George Soros's Quantum Fund and Fidelity's Magellan Fund under Peter Lynch, and asks how much of each can be accounted for by a handful of rule-based *styles*, or factors (p. 3). The file has 14 pages: the journal's cover, a page that is empty but for AQR's logo, and the article (pp. 1–2; the logos are images, seen in the PDF and not in the capture). The cover gives the issue as "FEBRUARY 2019 Volume 28 Number 1" (p. 1), and the article's pages carry the running foot "The Journal of Investing" and the page numbers 1 to 12 (pp. 3–14). This is the article in the journal's own layout. It does not call itself a draft or a reprint, and its last line says how to order reprints (p. 14). Every page of the article carries the publisher's notice against copying or posting it without permission (pp. 3–14); the copy read is served from the site of AQR, the authors' employer. Text captured on 2026-12-25 in [[brooks-tsuji-villalon-superstar-investors-2019-raw]].

**Tier 3 because:** it is an article in a journal for practitioners, by three employees of the firm whose factor data it uses; the regressions are stated plainly and rest on named factors, but the factors were chosen with hindsight, as the authors say, there is no robustness test, and several findings come without a table (pp. 3, 4 and 9).

**Conflicts of interest:**

- **What the document discloses.** The authors' posts: Brooks and Villalon are each a managing director and Tsuji an associate "at AQR Capital in Greenwich, CT." (p. 3). AQR is named as a source under all four summary tables (pp. 4, 5, 7 and 8). Three of the factors come from AQR's data library: betting against beta, quality minus junk and time series momentum (pp. 5 and 7).
- **The disclaimer.** The views are the authors' own, and the article "does not represent a formal or official view of AQR" (p. 14).
- **What it does not disclose.** The document does not say what AQR sells. Its closing sentence tells readers that "investors now have access to a suite of other style premiums" (p. 11). That AQR manages funds built on such premiums is not stated here (unsourced). Another AQR paper in the wiki speaks of "products offering this strategy" ([[aqr-understanding-the-volatility-risk-premium-2018|AQR volatility premium paper]], p. 12). The strategy there is selling options on a share index, and the short-volatility factor used here for the PIMCO fund is the same kind of trade on Treasury futures (this page's reading). A firm that offers style premiums gains if readers accept that the great records were style premiums (this page's reading).
- **Own work as support.** Of the 26 works in the reference list, four are labelled AQR working papers or white papers, and two have Brooks or Villalon among their authors (pp. 13–14; this page's count).
- **No stated tie to the four managers.** The document mentions no link between the authors or AQR and Berkshire, PIMCO, Soros's funds or Fidelity.

**How to use it:** as an outside measurement, by an interested party, of four records against the US market and against stated factors: average returns over cash, volatility, loadings and what is left over. It cannot show that an investor could have earned the factor returns at the time, because the factors are measured before all costs and several were defined decades after the records began. It cannot separate skill from luck, as the authors say themselves (p. 4, fn 6), and it gives no figure for what investors in the funds kept after fees.

## Summary

The authors start from what four well-known investors have said about how they invest. For each they pick factors that match those statements. A factor here is a rule-based portfolio, usually long one group of securities and short another: cheap shares against expensive ones, recent winners against recent losers. They then regress the record's returns above cash on the market and on those factors. The regression gives a loading on each factor and an alpha, the part of the average return that the market and the factors leave unexplained.

Berkshire Hathaway's share returned 17.6% a year above cash from January 1977 to May 2016, against 6.9% for the US stock market. The regression assigns 6.8 points of that to the market and 7.2 to three factors, value, low-risk and quality. It leaves 3.6 points, which cannot be told apart from zero statistically. For the PIMCO fund (1994 to 2014) and the Quantum Fund (1985 to 2004) the leftover is small or negative and also insignificant. Magellan under Lynch (1977 to 1990) is the exception: seven factors leave 8.3 points a year unexplained, with strong statistical support. A shorter section reports, mostly without tables, that market timing added little for Berkshire and Magellan and for PIMCO's interest-rate calls, and seems to have added something for Quantum and for PIMCO's credit exposure.

The authors conclude that for many great investors success was the reward for long exposure to styles that have paid in the past, and that investors today can get those styles directly. They also list what the exercise cannot settle: the factors were chosen with hindsight, they are measured before any costs, four winners were picked out of thousands of managers, and the analysis cannot tell skill from luck. The page's own reading, set out under Limits, is that the regressions explain the records after the fact. They do not show that the factor portfolios could have been held from 1977 or 1985, with the short positions and borrowing they need, at a cost that left the returns standing.

## Key claims

### The question and the method

- **The aim.** To see whether the stated philosophies of famous investors, applied broadly and by rule, still produce alpha (p. 3).
- **Factor investing, in the paper's words,** "typically follows well-known, time-tested principles in a rules-based manner" (p. 3).
- **The four records** are Berkshire Hathaway, PIMCO's Total Return Fund in the Gross era, George Soros's Quantum Fund and Fidelity's Magellan Fund under Peter Lynch (p. 3).
- **How the factors are chosen.** From each manager's own writings and holdings. The stated reason is to limit overfitting: trying many inputs and keeping the ones that fit best in the sample (p. 4).
- **The example given.** Buffett calls himself a value investor, so the value factor is tested. And "Buffett does not talk about momentum in his investment philosophy" (p. 4), so momentum is left out for him.
- **The regression,** in the authors' words: "regressing the returns associated with each 'superstar' manager against the styles each manager uses to describe his investment philosophy" (p. 4).
- **Units.** All returns are in excess of cash, with one-month Treasury bills as cash. Factor returns are before fees and transaction costs (p. 4, fn 8).
- **Attribution.** A factor's share of the average return is its loading multiplied by the factor's own average return over the period (p. 5, fn 14).
- **Significance.** The authors treat an estimate as statistically significant when its t-statistic is above 2 (p. 5).
- **The headline.** "idiosyncratic skill is not the only way to achieve long-run investment success" (p. 4).

### The four records against their benchmarks

Average yearly figures, all returns above cash (pp. 4, 5, 7 and 8):

| Record | Period | Return data | Average return | Volatility | Sharpe ratio | Benchmark: return, volatility, Sharpe ratio | Yearly outperformance | Information ratio |
|---|---|---|---|---|---|---|---|---|
| Berkshire Hathaway share | Jan 1977–May 2016 | The share's return, from CRSP | 17.6% | 23.6% | 0.74 | US equities: 6.9%, 15.5%, 0.45 | 10.6% | 0.49 |
| PIMCO Total Return Fund | Jan 1994–Sep 2014 | Fund returns before fees | 4.3% | 4.1% | 1.05 | Barclays US Aggregate: 2.9%, 3.6%, 0.80 | 1.4% | 0.83 |
| Quantum Fund | Mar 1985–May 2004 | Fund returns after fees, from HFR | 20.2% | 23.1% | 0.88 | US stock market: 7.8%, 15.8%, 0.49 | not given | not given |
| Magellan Fund | May 1977–May 1990 | Fund returns before fees | 20.8% | 21.2% | 0.98 | US equities: 7.1%, 16.4%, 0.43 | 13.7% | 1.78 |

- **Before or after fees** is stated in the notes to Exhibits 2, 3 and 4 (pp. 6, 7 and 9).
- **US equities** are the CRSP capitalisation-weighted market factor from Kenneth French's website throughout (p. 4, fn 9).
- **Quantum.** The table gives no outperformance figure. The two average returns differ by 12.4 points a year (p. 7; this page's arithmetic).
- **Berkshire's Sharpe ratio** of 0.74 "is higher than that of any other stock or mutual fund with a history of more than 30 years" (p. 4, fn 10). See [[sharpe-ratio]].
- **More return and more risk.** Berkshire's higher return "came with meaningfully higher volatility" (p. 4): 23.6% a year against 15.5% for the market.

### Berkshire Hathaway, January 1977 to May 2016

- **What is measured.** The return on Berkshire Hathaway's own share, taken from CRSP (pp. 4–5). It is not the return on the shares Berkshire holds, and not the growth of its book value (this page's reading).
- **Whose method.** The analysis follows Frazzini, Kabiller and Pedersen (2012), to which the authors point for a fuller treatment that includes Berkshire's private holdings (p. 4, fn 7).
- **Against traditional factors** the authors say Berkshire "has also produced significant alpha" (p. 4). They give no figure for it.
- **The factors.** The US equity market; value, the HML factor; low-risk, the betting-against-beta factor; quality, the quality-minus-junk factor (pp. 4–5).

Regression of the share's return above cash, January 1977 to May 2016 (p. 5):

| | Alpha, % a year | Market | Value | Low-risk | Quality | R² |
|---|---|---|---|---|---|---|
| Loading | 3.6 | 0.98 | 0.43 | 0.23 | 0.63 | 28% |
| t-statistic | 1.03 | 12.41 | 3.60 | 2.64 | 4.64 | |
| Share of the 17.6% average return, in points | 3.6 | 6.8 | 1.2 | 2.6 | 3.4 | |

- **The leftover.** With these factors the alpha "becomes statistically insignificant" (p. 4). It is 3.6% a year with a t-statistic of 1.03 (p. 5).
- **How the excess splits.** The market's share is 6.8 points. Of the other 10.8, the three style factors take 7.2 and the alpha 3.6, which is a third (p. 5; this page's arithmetic).
- **Value is the smallest of the three.** Value contributes 1.2 points, low-risk 2.6 and quality 3.4 (p. 5). The authors report a finding of Frazzini, Kabiller and Pedersen: borrowing to hold low-risk, high-quality shares "has been a more important driver of Berkshire's success than the better-known value tilt" (p. 4, fn 7).
- **Leverage.** The authors put the size of the return partly down to "access to cheap leverage via its insurance business" (p. 5). For each dollar in the share, an investor got about one dollar of market exposure and about 1.3 dollars of exposure to the three other factors, which is the sum of their loadings (p. 5). See [[leverage]].
- **No leverage figure of its own.** For how much Berkshire borrowed and what it cost, the paper refers to Frazzini, Kabiller and Pedersen, who estimated both from balance sheets, annual reports and holdings filings (p. 5, fn 15).
- **Berkshire says something similar of itself.** Its owner's manual names deferred taxes and insurance float as "two low-cost, non-perilous sources of leverage" ([[berkshire-owners-manual|Berkshire owner's manual]], p. 3).
- **A loose fit.** The regression explains 28% of the variation in the share's returns. The authors put that partly down to volatility that is specific to the share, which reflects wholly owned private companies as well as listed holdings (p. 5).
- **Market exposure.** The market loading of 0.98 is not statistically different from 1 (p. 5). It has fallen over 40 years (p. 9).
- **Whose record.** The paper cannot say how much of the result is Warren Buffett's and how much Charlie Munger's (p. 3, fn 3).
- **A quotation checked.** The paper heads this section with a sentence from Buffett's letter for 2008 (p. 4). It stands in the wiki's capture of that letter: "Whether we're talking about socks or stocks, I like buying quality merchandise when it is marked down." ([[berkshire-letter-2008|Buffett letter 2008]], p. 4). The article's opening quotation is from the 1994 annual report (p. 3), which the wiki does not hold.

### PIMCO Total Return Fund, January 1994 to September 2014

- **The fund.** Gross ran it from its start in 1987 until he left PIMCO in 2014, and was not its only manager (p. 6). It peaked at $292.9 billion in April 2013 and was overtaken as the largest bond fund by Vanguard's Total Bond Market Index Fund in April 2015 (p. 6, fn 18).
- **A late start.** The regression begins about seven years after the fund did: "Our analysis starts in 1994 due to availability of factor data." (p. 5, fn 17).
- **The factors.** The bond market, as the Barclays US Aggregate index. Credit, as the 5-year US High Yield CDX. A short-maturity factor, long shorter-dated and short longer-dated US bond futures and scaled to be duration-neutral; the table calls it *Low-Risk*. Short volatility, the return from selling a one-month put and call (a 30-delta strangle) on 10-year Treasury futures, delta-hedged (pp. 6 and 12).

Regression of the fund's return above cash, before fees, January 1994 to September 2014 (p. 6):

| | Alpha, % a year | Market | Credit | Low-risk (short maturity) | Short volatility | R² |
|---|---|---|---|---|---|---|
| Loading | 0.3 | 1.06 | 0.06 | 0.07 | 0.04 | 88% |
| t-statistic | 0.94 | 41.01 | 6.02 | 7.98 | 4.53 | |
| Share of the 4.3% average return, in points | 0.3 | 3.1 | 0.2 | 0.3 | 0.4 | |

- **The authors' reading.** The factors "can help explain much of the average returns" (p. 6).
- **More market risk than the index.** The market loading is above 1.0, with a t-statistic of 2.32 against that value. The authors read it as more interest-rate risk on average (p. 6).
- **How the 1.4 points split.** 0.2 from the market loading above one, 0.9 from the three other factors and 0.3 left over (pp. 5–6; this page's arithmetic).
- **The fund held more than the factors cover:** mortgages, *linkers* and emerging-market debt (p. 6).
- **A known recipe.** The authors sum up the carry trades as owning short-dated, lower-rated bonds, "a well-known strategy for decades" (p. 6).

### The Quantum Fund, March 1985 to May 2004

- **The data.** Fund returns after fees, from HFR, which "only cover a portion of the full track record" (p. 7). The authors call it 20 years (p. 7, fn 27). March 1985 to May 2004 is 19 years and 3 months (this page's arithmetic).
- **The factors.** The US equity market. Trend within stocks, the UMD momentum factor for US shares only, although Soros also traded Japanese and European shares (p. 7, fn 29). Trend across asset classes, AQR's time series momentum factor (p. 7). Currency momentum, which buys the currencies of the countries whose share markets did best over the past year, and currency value, which ranks currencies by purchasing power parity, both across ten countries (pp. 7, 8 and 13).

Regression of the fund's return above cash, after fees, March 1985 to May 2004 (p. 7):

| | Alpha, % a year | Market | Trend within stocks | Trend across asset classes | Currency momentum | Currency value | R² |
|---|---|---|---|---|---|---|---|
| Loading | −2.5 | 0.60 | 0.32 | 0.59 | 0.56 | 0.29 | 38% |
| t-statistic | −0.53 | 7.50 | 3.69 | 5.29 | 4.49 | 2.31 | |
| Share of the 20.2% average return, in points | −2.5 | 4.7 | 3.5 | 10.6 | 2.8 | 1.2 | |

- **The authors' reading.** Trend and momentum factors "go a long way in explaining the average returns over the period" (p. 8).
- **One factor carries more than half.** 10.6 of the 20.2 points are assigned to the time series momentum factor (p. 7; the comparison is this page's).
- **Unequal footing.** The fund is measured after fees and the factors before fees and costs, "which drives the alpha in the regression lower" (p. 7).
- **Rounding.** The pieces add to 20.3 and not 20.2 (p. 7; this page's arithmetic).
- **Whose record.** The paper cannot separate Soros from Stanley Druckenmiller (p. 3, fn 3). The sale of the pound in 1992, which it says made around $1 billion, is credited to both (p. 7).
- **What the data miss.** They end in 2004, before Soros came back to run the fund through the financial crisis (p. 11, fn 50).

### Magellan under Peter Lynch, May 1977 to May 1990

- **The fund.** Lynch ran it from May 1977 to May 1990. It grew from about $20 million to $14 billion, through returns and new money together (p. 8).
- **No route from philosophy to factors.** Lynch used different checklists for different kinds of company, so the authors fall back on "the most-used factors from academia" (p. 8). They call the factor reading of this record "more difficult (and maybe less relevant)" (p. 8), and add: "We are fully cognizant of the risk of data-mining" (p. 8, fn 36).
- **The factors.** The US equity market, the US bond market, size (SMB), value (HML), momentum (UMD), quality and low-risk (p. 8). Bonds are in because the fund could hold them: they were 15% of its assets on 30 September 1982 (p. 8, fn 38).

Regression of the fund's return above cash, before fees, May 1977 to May 1990 (p. 9):

| | Alpha, % a year | Market, shares | Market, bonds | Size | Value | Momentum | Quality | Low-risk | R² |
|---|---|---|---|---|---|---|---|---|---|
| Loading | 8.3 | 1.16 | 0.14 | 0.64 | 0.17 | 0.26 | 0.15 | −0.13 | 95% |
| t-statistic | 4.53 | 28.18 | 2.39 | 10.00 | 2.18 | 5.17 | 1.48 | −2.56 | |
| Share of the 20.8% average return, in points | 8.3 | 8.2 | 0.2 | 1.8 | 0.6 | 2.7 | 0.9 | −1.8 | |

- **The exception.** "Magellan still posted more than 8% 'alpha' on average each year for 13 years" (p. 8).
- **More risk than the market.** The equity loading of 1.16 is above 1.0 with a t-statistic of 3.91 (p. 8, fn 39).
- **Small companies and momentum** are the largest style contributions, and quality is not significant (p. 9). Lynch did well "in spite of negative exposure to the low-risk premium" (p. 8), where Buffett had a positive one.
- **How the 13.7 points split.** 1.1 from the equity loading above one, 0.2 from bonds, 4.2 net from the five style factors and 8.3 left over, which is about three fifths. The pieces add to 13.8 by rounding (pp. 8–9; this page's arithmetic).
- **After Lynch.** In the 13 years after he left, Magellan's alpha against the equity market was "indistinguishable from zero" (p. 8). The footnote to that sentence gives the period as May 1990 to December 2012, which is more than 22 years (p. 8, fn 40; the count is this page's).

### Market timing

The findings in this part are given in words. The one exhibit is for Quantum (p. 9, fn 41).

- **The test.** *Tactical beta* is the market loading over the past 36 months minus the loading over the whole period. The authors look at how it moved with the market's return over the same months. A 24-month window gave the same general results (p. 9, fn 43).
- **Berkshire.** No meaningful correlation. Timing "has not been a source of 'alpha' for BRK" (p. 9).
- **PIMCO, interest rates.** No correlation between the fund's shifts in exposure to the bond index and the index's results (p. 10).
- **PIMCO, credit.** Here "credit timing may have added value" (p. 10). The correlation between changes in the fund's credit loading and the credit factor's return over the same window was 0.5 with 36-month windows and 0.3 with 24-month windows (p. 10, fn 46). The fund raised its credit exposure after the financial crisis (p. 10).
- **Quantum.** The average market loading was 0.6 (p. 10). Over some three-year stretches it was above 1 and over others below zero (pp. 10–11). Cutting exposure in the early 1990s looks costly and raising it in the late 1990s helpful. Over the whole sample the correlation is positive, "suggesting that Soros was able to add alpha via market timing" (p. 11). No figure is given.
- **Magellan.** The authors find "little (if any) timing benefit" (p. 11) and credit the choice of securities.
- **Not tested.** Timing of the styles themselves is left for another article (p. 9, fn 42).

### What the authors conclude

- **Styles, held for long.** "for many great investors success is not luck or chance" (p. 11). It is the reward for long exposure to styles that have paid in the past.
- **For choosing a manager.** The styles have worked in settings from bond funds to macro hedge funds. An investor should find out which styles are in a manager's process and whether to expect a return from them (p. 11).
- **Not enough alone.** "styles alone aren't sufficient for success" (p. 11). Patience, ability and a long horizon are needed as well.
- **Lynch.** The factors do not explain all of his record, even with hindsight: "a meaningful portion of those excess returns was, and probably still is, 'alpha.'" (p. 11).
- **The other three.** They had alpha too, "relative to what we knew about markets back when they were actually investing" (p. 11).
- **The advice.** To "identify structural edges" such as these styles and hold them through periods of underperformance (p. 4).
- **The closing pitch.** Expected returns on the traditional asset classes are low, and "investors now have access to a suite of other style premiums" (p. 11).
- **A favourable era, in Gross's words.** The conclusion opens with a passage from Bill Gross of April 2013. He writes that he, Buffett, Soros and others learned their trade in perhaps "a most advantageous period of time" (p. 11), the years since the early 1970s.

### What the authors say the analysis cannot show

- **Hindsight.** "we have the clear benefit of hindsight" (p. 3, fn 2). Choosing the factors afterwards over-explains the records and so understates alpha (p. 4).
- **Selection.** The article "picks four managers, out of thousands, who happened to do very, very well" (p. 4). That overstates alpha, since some of the four may have been lucky.
- **Skill or luck.** Whether the managers harvested these styles with skill or by luck "cannot be answered by this analysis" (p. 4, fn 6).
- **Costs.** The factors are before fees, trading costs and other frictions, which understates the records' alphas. For the cost of trading such factors the authors point to another paper (p. 3, fn 4).
- **Specification.** The results of any such regression depend on how the factors are built and which are included (p. 3, fn 4).
- **Who did it.** How much of each record belongs to the named manager and how much to colleagues (p. 3, fn 3).
- **Partial records.** PIMCO from 1994 only, Quantum for 1985 to 2004 only (pp. 5, 7 and 11).

## Evidence and method

- **Return data.** Berkshire's share from CRSP. For the PIMCO fund the sources named are AQR and CRSP, for Quantum AQR and HFR, for Magellan AQR, CRSP and Morningstar (pp. 4, 5, 7 and 8). The frequency is not stated; the 36-month rolling loadings point to monthly returns (p. 9; this page's reading). The paper does not say whether its average returns are arithmetic or compounded.
- **Factors from Kenneth French's data library.** The market is the value-weighted return of US firms listed on the NYSE, AMEX or NASDAQ, minus the one-month Treasury bill rate. HML is the average of two value portfolios minus the average of two growth portfolios (p. 12). SMB is three small-company portfolios minus three large ones. UMD sorts shares each month by size and by their return over months 2 to 12 before, with cuts at the 30th and 70th percentiles (pp. 12–13).
- **Betting against beta, from AQR's data library.** Long low-beta shares and short high-beta shares, rebalanced monthly. Each side is rescaled to a beta of one when formed, so the low-beta side is held with borrowed money, and the portfolio finances itself (p. 12; the remark on borrowing is this page's reading).
- **Quality minus junk, from AQR's data library.** Shares are scored on profitability, growth, safety and payout. The factor is the high-quality portfolios minus the low-quality ones, value-weighted and rebalanced monthly (p. 12). Safety includes low beta and low leverage, so this factor overlaps with the low-risk factor (p. 12; the remark on overlap is this page's reading).
- **Time series momentum, from AQR's data library.** Long or short positions in the most liquid futures of each market, each sized to a volatility of 40% a year (p. 13).
- **Factors with no outside source named.** The credit, short-maturity and short-volatility factors for PIMCO (p. 12) and the two currency factors for Quantum (p. 13). The short-maturity factor and both currency factors are described in the first person, as the authors' own constructions. The currency value factor is called a backtest and is scaled to a volatility of 10% measured after the fact (p. 8, fn 32).
- **The regression.** One per record over its whole period, with fixed loadings. The exhibits give each loading, its t-statistic, the alpha per year and R² (pp. 5, 6, 7 and 9). For the PIMCO fund the authors say outright that exposures were not allowed to vary (p. 10).
- **How precise the alphas are (this page's arithmetic).** Dividing each alpha by its t-statistic gives a standard error of about 3.5 points a year for Berkshire, 0.3 for PIMCO, 4.7 for Quantum and 1.8 for Magellan. Two standard errors either side give ranges of about −3.4 to 10.6% a year for Berkshire, −0.3 to 0.9% for PIMCO, −11.9 to 6.9% for Quantum and 4.6 to 12.0% for Magellan (pp. 5, 6, 7 and 9).
- **What the attributions assume the factors earned (this page's arithmetic).** A factor's share divided by its loading gives the factor's own average return, before costs. The paper prints none of these. Done for the market, the division returns the tables' 6.9%, 7.1% and 7.8%, which checks the method. The inputs are rounded, so the results are approximate (pp. 5, 7 and 9):

| Factor | Period | Implied average return, % a year before costs |
|---|---|---|
| Betting against beta | Jan 1977–May 2016 | about 11 |
| Betting against beta | May 1977–May 1990 | about 14 |
| Time series momentum | Mar 1985–May 2004 | about 18 |
| Momentum in US shares (UMD) | May 1977–May 1990 | about 10 |
| Momentum in US shares (UMD) | Mar 1985–May 2004 | about 11 |
| Quality minus junk | Jan 1977–May 2016 | about 5.4 |
| Value (HML) | Jan 1977–May 2016 | about 3 |
| Size (SMB) | May 1977–May 1990 | about 3 |

- **Timing.** The correlation of *tactical beta* with the market's return over the same window, for 36 and 24 months (p. 9, fn 43). Exhibit 5 plots Quantum's 36-month loading against the market's 36-month return for 1988 to 2003 (p. 10). The chart is not in the capture. In the PDF the loading runs, by eye, from about −0.8 in 1994 to about 1.2 in 1997.
- **Robustness.** None is reported for the regressions: no sub-periods, no other sets of factors, no test on data outside the sample (this page's reading).

## Limits and open questions

- **Explained afterwards is not the same as available at the time (this page's reading).** The Berkshire regression shows that the share's returns moved with, and on average came close to, a mix of the market and three factor portfolios. It does not show that an investor could have held that mix from 1977. Three things are missing.
- **First, when the factors were defined.** The paper's own references date betting against beta and quality minus junk to papers of 2014, and its appendix dates time series momentum to a paper of 2012 (pp. 12–14). The records begin in 1977 and 1985. The authors concede the hindsight (p. 3, fn 2) and answer it by granting the managers alpha measured against what was known then (p. 11).
- **Second, cost.** Every factor is before fees and trading costs (p. 3, fn 4). The factors are long-short portfolios rebalanced every month (p. 12). The paper gives no after-cost return for any of them, and the attributions rest on factor returns of about 11% to 18% a year before costs for betting against beta and time series momentum (this page's arithmetic, under Evidence and method).
- **Third, leverage and short selling.** The factor portfolios hold short positions, and betting against beta scales both sides to a beta of one (p. 12). Berkshire's loadings on the three factors come to about 1.3 dollars per dollar invested, on top of the market (p. 5). The paper says Berkshire got that through cheap insurance funding (p. 5). It does not measure the funding, and does not say how another investor could have matched it.
- **Insignificant is not zero.** Berkshire's leftover of 3.6% a year is a third of what the market does not cover. With a t-statistic of 1.03 and an R² of 28%, the estimate is imprecise and not small: the data are consistent with no alpha and with one of several points a year (p. 5; this page's reading). The same holds for Quantum's −2.5% (p. 7).
- **Conclusion and caveat pull apart.** The conclusion says success "is not luck or chance" (p. 11). A footnote says the question of skill or luck "cannot be answered by this analysis" (p. 4, fn 6). Both are in the paper (this page's reading).
- **Winners only.** Four records were chosen because they were outstanding (p. 4). No manager who held the same styles and failed is looked at, so the paper cannot show that holding these styles is what makes a manager succeed (this page's reading).
- **The low-risk factor and Buffett's own words.** The paper says its Berkshire factors are styles Buffett describes in his writings (p. 4), and quotes him on quality at a marked-down price (p. 4). It quotes nothing for low beta. In a letter the wiki holds, Buffett calls the academics' definition of risk by beta "far off the mark" ([[berkshire-letter-1993|Buffett letter 1993]], para. 86). That his shares turned out to have low betas is a finding about the record and not a style he describes (this page's reading).
- **Buffett against the thesis.** In the letter for 1988 he writes: "An investor cannot obtain superior profits from stocks by simply committing to a specific investment category or style." ([[berkshire-letter-1988|Buffett letter 1988]], para. 153). The paper's first conclusion points the other way, with the rider that styles alone are not enough (p. 11; the comparison is this page's reading).
- **Fees and tax.** Quantum is measured after fees, the PIMCO fund and Magellan before, and the factors before all costs (pp. 6, 7 and 9). No fee is stated for any fund, so what a holder of Magellan or the Total Return Fund kept is not shown. Tax is not mentioned (this page's reading).
- **Partial and uneven periods.** The PIMCO regression leaves out the fund's first years (p. 5, fn 17). Quantum's covers part of its life (p. 7). Berkshire's starts in January 1977 with no reason given (p. 4; this page's reading).
- **Not comparable with the letters' figures.** The paper's Berkshire numbers are average returns of the share above Treasury bills, against the CRSP market, from 1977. The figures in the wiki from Buffett's letters are compound rates from 1965, for book value or the share, against the S&P 500 with dividends. The two sets cannot be put side by side (this page's reading). See [[berkshire-hathaway]].
- **The timing section is thin.** Two correlations for PIMCO's credit exposure are the only numbers. The windows overlap, and no test of significance is given (pp. 9–11; this page's reading).
- **United States.** All four records are set against US indices, and the share factors are US factors. The authors give Soros's and Magellan's focus on US shares as the reason (p. 7, fn 29; p. 8, fn 36). The currency factors cover ten countries listed by code, among them SW and SD, which the paper does not spell out (p. 13). No Swiss figure is given, and nothing bears on what a Swiss resident can buy or on Swiss tax.
- **Dated.** The data end in May 2016 for Berkshire and earlier for the others, and the article is of February 2019. It says nothing on how the factors have done since.
- **Slips in the document.** The third PIMCO factor is *Low-Risk* in the body and the table and *Short Maturity* in the exhibit note and the appendix; the body has it short 10- and 30-year futures, and the note and the appendix use 2-, 5-, 10- and 20-year futures (pp. 6 and 12). The reference list gives the time series momentum paper to Hurst, Ooi and Pedersen in 2014; the appendix gives it to Moskowitz, Ooi and Pedersen in 2012, with the same journal, volume and pages (pp. 13–14). The text speaks of the 13 years after Lynch and its footnote of May 1990 to December 2012 (p. 8). Berkshire's outperformance is printed as 10.6% where the two averages differ by 10.7 points, which is rounding (p. 4).
- **Extraction.** The four summary tables and the tables of Exhibits 1 to 4 came out as unreadable characters. Every table figure on this page was read from the PDF. The bar charts and Exhibit 5 are not captured. The capture runs footnotes into the body text and splits some words.

## Feeds into

- Concepts: [[factor-premia]], [[leverage]], [[market-efficiency-and-return-predictability]], [[value-investing]]
- Entities: [[berkshire-hathaway]]
- Not yet on any page: filed in the batch of 2026-12-25.
