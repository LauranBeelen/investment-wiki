---
type: source
title: "A Century of Evidence on Trend-Following Investing"
aliases: ["Hurst, Ooi and Pedersen 2017"]
kind: paper
authors: ["Brian Hurst", "Yao Hua Ooi", "Lasse Heje Pedersen"]
publisher: "The Journal of Portfolio Management"
published: 2017
url: https://www.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/AQR-JPM-Fall-2017.pdf
drive_id: 1_xpCZEzN0T4XsavvSk07Lm4O7xiERpD2
raw: raw/papers/hurst-ooi-pedersen-century-of-trend-following-2017-raw.md
status: ingested
tier: 2
ingested: 2026-12-25
tags: [paper, journal-article, asset-manager-research, trend-following, time-series-momentum, managed-futures, futures, commodities, bonds, currencies, backtest, transaction-costs, fees, drawdown, sharpe-ratio, correlation, long-history]
created: 2026-12-25
updated: 2026-12-25
---

# A Century of Evidence on Trend-Following Investing

A 16-page file holding an article by Brian Hurst, Yao Hua Ooi and Lasse Heje Pedersen from The Journal of Portfolio Management. The cover reads "VOLUME 44, NUMBER 1" and "FALL 2017" (p. 1). The byline gives all three as principals at AQR Capital Management in Greenwich, Connecticut, and Pedersen also as a professor at Copenhagen Business School and New York University (p. 2). The article simulates one simple trend-following rule, long the markets that have risen and short those that have fallen, in 67 futures and forward markets from January 1880 to December 2016 (pp. 2–3). Page 1 is the journal's cover. The text and eleven exhibits run from p. 2 to p. 12, two appendices on markets, data and costs from p. 12 to p. 14, the endnotes over pp. 14–15 and the references over pp. 15–16. This copy is the article as the journal printed it and not a draft: its pages carry the journal's name and the issue at the foot (p. 2). It is served from AQR's website, and its last page closes with a line that begins "AQR Capital Management is a global investment management firm" (p. 16). The document does not say whether or how the journal had the article reviewed. Its pages carry no printed page numbers, so every page number here is the page's position in the file. Text captured on 2026-12-25 in [[hurst-ooi-pedersen-century-of-trend-following-2017-raw]].

**Tier 2 because:** it is an article printed in a journal, with the rule, the 67 markets, the data sources and the assumed costs and fees set out (pp. 3 and 12–14), and one author is also a professor at two universities (p. 2). The tier is for the method and the simulated figures. The journal is known as one written and read largely by practitioners (unsourced), the document names no review, and the case it makes for holding the strategy comes from principals of an asset manager.

**Conflicts of interest:**

- **The authors work for an asset manager.** All three are principals at AQR Capital Management (p. 2). They thank Cliff Asness and John Liew for discussions and five named people for research assistance (p. 14). The document does not give those people's employer.
- **What the paper itself discloses.** Two things only. The byline names the firm (p. 2). A closing line says the firm "may or may not apply similar investment techniques" (p. 16) and adds: "The views expressed here are those of the authors" (p. 16). The paper does not say that AQR manages trend-following funds, names no fund and states no fee of the firm's own.
- **What it leaves unsaid.** That AQR manages trend-following funds, often called managed futures funds, is general knowledge (unsourced). A later article by the firm, held in this wiki, cites a Hurst et al. paper of 2017 beside the sentence "We believe in trend following" ([[aqr-hold-the-dip|AQR Hold the Dip]], p. 1). Its reference list shows that paper to be this article ([[aqr-hold-the-dip|AQR Hold the Dip]], p. 18), and its disclosures speak of funds that AQR manages ([[aqr-hold-the-dip|AQR Hold the Dip]], p. 21).
- **The rule is the authors' own.** The method follows two earlier studies, one of 2012 by Moskowitz, Ooi and Pedersen and one of 2013 by the same three authors as here (pp. 15–16). The article says it can "be viewed as an out-of-sample test of those papers" (p. 3). The people who test the rule on older data are largely the people who proposed it (this page's reading).
- **Inputs that a reader cannot check.** The trading costs are "proprietary estimates, made in 2012" (p. 14). The commodity prices from 1877 to 1951 are a data set the authors had transcribed for this study (p. 12).
- **The fee is assumed, not the firm's.** The net figures take off a hypothetical fee of 2% a year and 20% of gains (p. 14). The authors add that some managers charged more in earlier periods and that some charge less today (p. 15, endnote 8).

**How to use it:** as a long simulation of an exactly stated trend rule across asset classes, with the assumed costs and fees shown. It supports statements about what that rule would have returned on these data, under these assumptions, between 1880 and 2016. It cannot support a statement about what any fund or investor earned. It tests no single stocks, no breakout rule, no moving-average rule, no stops and no long-only version.

## Summary

The article asks whether the good results of trend following since the 1980s are an accident of a few decades or something older and broader. To answer, the authors rebuild the simplest trend rule, which they call time-series momentum, as far back as they can find prices, to 1880. Each month, for each market, the rule looks at the market's own return over the past one, three and twelve months. Where that return was positive the rule holds the market long, and where it was negative it holds the market short. Positions are sized so that every market carries the same expected volatility and the whole portfolio aims at 10% a year. The 67 markets are commodities, share indices, government bonds and currency pairs, of which about ten have data at the start. For the early years the authors use futures prices where futures existed, mainly Chicago grain and meat contracts copied by hand from annual reports, and elsewhere the return of an index less a short-term interest rate.

Over the 137 years the simulated rule earned 18.0% a year above cash before costs. After the trading costs the authors assume it earned 11.0%, and after a hypothetical hedge-fund fee of 2% plus 20% of gains it earned 7.3%, with a volatility close to 10%. Every decade was positive on all three measures. Over the whole period the returns had almost no correlation with US shares or US bonds, and they were positive in eight of the ten deepest falls of a US portfolio of 60% shares and 40% bonds. The rule's own ten worst falls ran from 14% to 25% before fees, and most took more than two years from peak to recovery. It did best when markets moved independently of each other and worst when they moved together. The authors put trends down to investors who react slowly or follow each other, and to participants such as central banks that do not trade for profit. They cite other papers for that and do not test it.

It is a simulation and not anyone's record, and the authors say so: the rule could not have been run as described in the 1880s, when neither futures on share indices and bonds nor modern financing markets existed. The costs for 1880 to 1992 are a recent in-house estimate multiplied by six, the cost of rolling futures is left out, and the fee is an assumption. The look-back periods come from two earlier studies, largely by the same authors, the first of which used data from 1985. So the years before 1985 test a rule fixed beforehand and the years since do not. Two things in the tables temper the headline. The return before costs was lower in 2000 to 2009, and lowest of all in 2010 to 2016. And trading one month late cuts the result of the one-month signal by about two thirds. All three authors are principals of an asset manager, which the paper states in the byline without saying what the firm sells.

## Key claims

### The rule tested

- **The name.** The authors call the most basic trend-following strategy time-series momentum: "going long markets with recent positive returns and shorting those with recent negative returns" (p. 2).
- **Markets.** 67 markets in four asset classes: 29 commodities, 11 equity indices, 15 bond markets and 12 currency pairs (pp. 2–3).
- **Not all at once.** Data do not exist for every market in every month. The rule trades "the set of assets for which return data exist at each point in time" (p. 3).
- **Signal.** For each market, the market's own excess return over the past 1 month, 3 months and 12 months. A positive past return counts as an up trend and gives a long position. A negative one gives a short position (p. 3).
- **Always in.** "each strategy always holds either a long or short position in every market" (p. 3). There is no stop, no profit target and no neutral position (this page's reading).
- **Three signals, one portfolio.** The 1-month, 3-month and 12-month strategies are combined with equal weight (p. 3).
- **Position size.** "Each position is sized to target the same amount of volatility" (p. 3). The summed positions are then scaled so that the whole portfolio aims at a volatility of 10% a year (p. 3). The scaling uses a covariance matrix estimated from the previous three years of monthly returns (p. 15, endnote 7).
- **Rebalancing.** "The strategy is rebalanced each month" (p. 3), on end-of-month prices (p. 3).
- **Period.** Simulated returns run from January 1880 to December 2016. The data start in 1877, and the first three years are used to estimate volatilities (p. 3).
- **Returns are above cash.** Every return in the tables is an excess return, in excess of the risk-free interest rate (p. 4).
- **Futures where they exist.** Futures returns are used when available. For shares, bonds and currencies before that, the authors use "cash index returns financed at local short-term interest rates" (p. 3).
- **The roll.** A futures position is kept going by selling the contract held and buying the next one at the same moment, at the recorded prices of both (p. 3). In the hand-collected data the simulation holds "the nearest of the contracts whose delivery month is at least two months away" (p. 14).
- **Simple by intent.** The authors describe the rule as "without many of the often arbitrary choices of more complex models" (p. 3).

### Costs and fees assumed

Assumed cost of one trade, as a percentage of the notional amount traded (p. 14):

| Asset class | 1880–1992 | 1993–2002 | 2003–2016 |
|---|---|---|---|
| Equities | 0.34% | 0.11% | 0.06% |
| Bonds | 0.06% | 0.02% | 0.01% |
| Commodities | 0.58% | 0.19% | 0.10% |
| Currencies | 0.18% | 0.06% | 0.03% |

- **Where the base figures come from.** They are the firm's "proprietary estimates, made in 2012" (p. 14) of average costs in each asset class, with market impact and commissions included (p. 14).
- **Earlier years by multiplication.** Costs are assumed to be "twice as high from 1993 to 2002 and six times as high from 1880 to 1992" (p. 14), based on Jones (2002). The reference list gives that as a working paper titled A Century of Stock Market Liquidity and Trading Costs (p. 15). A multiple taken from a paper on the stock market is applied to bonds, commodities and currencies as well (this page's reading).
- **What is left out.** The cost of rolling futures contracts is not in the simulation (pp. 3 and 14).
- **The authors' own caution.** The costs "are estimated with a significant amount of uncertainty" (p. 14).
- **Fees.** A management fee of 2% a year and a performance fee of 20%. The performance fee is accrued monthly and charged for a year only if the fund's value at the end of that year is above every earlier year-end value (p. 14). The exhibit calls these "hypothetical 2-and-20 fees" (p. 4).

### Returns, 1880 to 2016, and by decade

Annualized returns above cash, in three versions, with the volatility, the Sharpe ratio after costs and fees, and the correlation with the US equity market and with US 10-year bond returns (p. 4):

| Period | Before costs and fees | After costs | After costs and fees | Volatility | Sharpe ratio | Correlation, US shares | Correlation, US bonds |
|---|---|---|---|---|---|---|---|
| Jan 1880–Dec 2016 | 18.0% | 11.0% | 7.3% | 9.7% | 0.76 | −0.01 | −0.03 |
| Jan 1880–Dec 1889 | 12.1% | 5.2% | 2.6% | 9.5% | 0.27 | −0.11 | −0.04 |
| Jan 1890–Dec 1899 | 17.4% | 10.0% | 6.5% | 8.9% | 0.73 | −0.02 | −0.15 |
| Jan 1900–Dec 1909 | 15.3% | 6.0% | 3.3% | 9.5% | 0.34 | 0.02 | −0.35 |
| Jan 1910–Dec 1919 | 12.5% | 4.1% | 1.6% | 12.6% | 0.13 | 0.12 | −0.01 |
| Jan 1920–Dec 1929 | 20.8% | 13.3% | 9.2% | 8.5% | 1.09 | 0.15 | 0.06 |
| Jan 1930–Dec 1939 | 15.4% | 9.8% | 6.3% | 8.6% | 0.74 | −0.11 | 0.20 |
| Jan 1940–Dec 1949 | 23.8% | 14.8% | 10.4% | 10.6% | 0.99 | 0.33 | 0.31 |
| Jan 1950–Dec 1959 | 26.7% | 17.6% | 13.1% | 9.1% | 1.45 | 0.23 | −0.19 |
| Jan 1960–Dec 1969 | 21.0% | 9.5% | 6.0% | 10.9% | 0.56 | −0.09 | −0.37 |
| Jan 1970–Dec 1979 | 27.4% | 20.5% | 15.1% | 8.9% | 1.70 | −0.24 | −0.25 |
| Jan 1980–Dec 1989 | 20.1% | 13.3% | 9.1% | 9.4% | 0.96 | 0.18 | −0.16 |
| Jan 1990–Dec 1999 | 16.8% | 12.3% | 8.3% | 8.4% | 0.98 | 0.01 | 0.21 |
| Jan 2000–Dec 2009 | 11.6% | 9.9% | 6.3% | 10.3% | 0.61 | −0.34 | 0.27 |
| Jan 2010–Dec 2016 | 7.6% | 6.2% | 3.3% | 8.1% | 0.41 | −0.15 | 0.28 |

- **What costs and fees take.** Over 1880 to 2016 the assumed trading costs remove 7.0 points a year and the assumed fee a further 3.7, so the investor in such a fund keeps 7.3 of 18.0 points, or 41% (p. 4; this page's arithmetic).
- **Every decade positive.** On all three measures, in all 14 periods of the table (p. 4). The authors' summary: "We find that time-series momentum has been consistently profitable throughout the past 137 years." (p. 2).
- **The weakest decades after costs and fees.** 1.6% a year in 1910 to 1919, 2.6% in 1880 to 1889, and 3.3% both in 1900 to 1909 and in 2010 to 2016. The strongest is 15.1% in 1970 to 1979. The Sharpe ratio after costs and fees runs from 0.13 in 1910 to 1919 to 1.70 in 1970 to 1979 (p. 4).
- **Lower at the end, before costs.** The two lowest returns before costs and fees are the last two: 11.6% in 2000 to 2009 and 7.6% in 2010 to 2016, against 18.0% for the whole period (p. 4; this page's reading). The text does not comment on this.
- **Why the last periods look better after costs.** The assumed costs fall over time. The gap between the first two columns is 11.5 points in 1960 to 1969 and 1.4 points in 2010 to 2016 (p. 4; this page's arithmetic).
- **Volatility near the target.** 9.7% a year realised over 1880 to 2016 against the 10% aimed at (pp. 3–4).

### The three signals, and trading one month late

Sharpe ratio of each signal traded alone, before costs and fees. Lagged means the signal is traded one month after it is computed (p. 5):

| Period | 1-month | 1-month, lagged | 3-month | 3-month, lagged | 12-month | 12-month, lagged |
|---|---|---|---|---|---|---|
| Jan 1880–Dec 2016 | 1.38 | 0.45 | 1.19 | 0.64 | 1.32 | 1.04 |
| Jan 1880–Dec 1889 | 1.02 | −0.34 | 0.78 | −0.23 | 1.03 | 0.89 |
| Jan 2000–Dec 2009 | 0.70 | 0.38 | 0.67 | 0.66 | 1.10 | 0.86 |
| Jan 2010–Dec 2016 | 0.06 | 0.13 | 0.30 | 0.33 | 0.73 | 0.70 |

- **The lag.** A signal computed on the last trading day of January is traded only at the end of February (p. 4).
- **What it costs.** Over 1880 to 2016 the delay cuts the 1-month signal's ratio from 1.38 to 0.45 and the 3-month signal's from 1.19 to 0.64. The 12-month signal loses least, 1.32 to 1.04 (p. 5). In the authors' words "the performance naturally deteriorates with the lagging, especially for the shorter-term signals" (p. 4).
- **What the main version assumes.** Without the lag, the rule trades at the month-end price that set the signal (pp. 3–4; this page's reading).
- **Each signal positive in every decade** without the lag. With it, the 1-month and 3-month signals lose in 1880 to 1889 (p. 5).
- **The short signal fades most.** In 2010 to 2016 the 1-month signal's ratio is 0.06, the lowest in its column, and the 12-month signal's is 0.73 (p. 5).

### By market

- **All 67 positive.** Over 1880 to 2016, before costs and fees, the rule earned a positive average return in every market, "with an average Sharpe ratio of approximately 0.4" (p. 5). The figure for each market is shown only as a bar (p. 6).
- **Before 1985.** For 1880 to 1984, the years before the data of the 2012 study begin, the chart shows 44 markets with at least ten years of data. All 44 bars are positive (p. 7; this page's count).
- **Highest and lowest, by eye.** On the full-sample chart the tallest bar is the German 5-year note at about 1.0. The shortest are the AUD NZD pair, cocoa, coffee and the Australian 3-year note, at about 0.1. The S&P 500 stands at about 0.4 (p. 6; read from the bars by eye).
- **One market against many.** A single market averages about 0.4 before costs, and each signal run across all markets has a ratio of 1.19 to 1.38 (p. 5). The gap is the effect of spreading across markets (this page's reading).
- **Swiss franc.** The franc is one of the ten currencies (p. 12), traded as the pair EUR CHF (p. 13). That pair's Sharpe ratio before costs is about 0.3 on the full-sample chart and about 0.6 on the chart for the years before 1985 (pp. 6–7; read from the bars by eye). No Swiss share index or bond market is among the 67 (p. 12).

### In the worst periods for a US stock and bond portfolio

The comparison portfolio holds 60% in the US equity market and 40% in US 10-year government bonds. It is rebalanced monthly, and "no fees or transaction costs are subtracted from the portfolio returns" (p. 15, endnote 10). Its ten largest drawdowns between 1880 and 2016, with the simulated strategy's return over the same months, before fees and after assumed costs. The exhibit is a bar chart without numbers, so the two columns of figures are read from the bars by eye and rounded to the nearest five points (p. 8):

| Months | Label on the chart | 60/40, about | Trend strategy, about |
|---|---|---|---|
| Feb 1893–Aug 1893 | Panic of 1893 | −15% | +10% |
| Oct 1906–Dec 1907 | Panic of 1907 | −15% | +30% |
| Dec 1916–Dec 1917 | WW1 | −15% | +35% |
| Sept 1929–Jun 1932 | Great Depression | −60% | +55% |
| Mar 1937–Mar 1938 | 1937 Recession | −30% | −5% |
| Dec 1968–Jun 1970 | Stagflation | −20% | +75% |
| Jan 1973–Sept 1974 | Oil Crisis | −30% | +130% |
| Sept 1987–Nov 1987 | 1987 Crash | −15% | just below zero |
| Sept 2000–Sept 2002 | End of Dot-Com Bubble | −20% | +40% |
| Nov 2007–Feb 2009 | Financial Crisis | −30% | +30% |

- **Eight of ten.** The strategy "experienced positive returns in 8 out of 10 of these stress periods" (p. 5). The two losses on the chart are March 1937 to March 1938 and September to November 1987 (p. 8).
- **Before the fee.** The chart's returns are after assumed costs and before the 2-and-20 fee (p. 8).
- **Why it tends to gain.** In the authors' account "most bear markets have historically occurred gradually over several months" (p. 6), which gives the rule time to turn short. The ten drawdowns lasted about 15 months on average from peak to trough (p. 6).
- **The exception they name.** "the strategy may not perform well in bear markets that occur very rapidly, such as the 1987 stock market crash" (p. 6).
- **The smile.** A chart plots the strategy's return in each year from 1880 to 2016 against the US equity market's, with a fitted curve that bends up at both ends: the strategy did particularly well in years that were extreme for shares in either direction (pp. 5 and 7). On the chart most years lie above zero and the worst year is a loss of a little over 20% (p. 7; read from the chart by eye).
- **Bear and bull markets, as a test.** Bear markets are defined as periods in which the US equity market's drawdown from peak to trough is greater than 20% (p. 9). In those months, 15% of all months from 1880 to 2016, the strategy returned 15.5% a year above cash, against 10.2% in the other months. The difference of 5.3 points has a t-statistic of 1.9 (p. 10). The authors call it "only marginally significant" (p. 9).
- **Bonds are not tested apart.** The paper has no table of the periods in which bonds fell. Bonds enter through the 60/40 portfolio and through the correlation column (pp. 4 and 8; this page's reading).

### Correlation with shares and bonds

- **Whole period.** −0.01 with the US equity market and −0.03 with US 10-year bond returns, 1880 to 2016 (p. 4).
- **By decade it moves.** With shares, from −0.34 in 2000 to 2009 to 0.33 in 1940 to 1949. With bonds, from −0.37 in 1960 to 1969 to 0.31 in 1940 to 1949 (p. 4).
- **The authors call that low** for the full period "as well as in each decade" (p. 5). A figure near zero over 137 years is an average of decades that ran to about 0.3 on either side (this page's reading).

### Added to a 60/40 portfolio

January 1880 to December 2016 (p. 8):

| | Return above cash, a year | Volatility | Worst drawdown | Sharpe ratio |
|---|---|---|---|---|
| 60/40 portfolio | 4.1% | 10.7% | −62.3% | 0.39 |
| 80% in the 60/40 portfolio, 20% in the strategy | 4.8% | 8.7% | −50.2% | 0.55 |

- **Unequal footing, stated.** The 60/40 part is before all fees and costs. The strategy part is after assumed costs and the 2-and-20 fee (p. 8).
- **The authors' reading.** The allocation "reduced the maximum portfolio drawdown, lowered portfolio volatility, and increased portfolio returns" (p. 6).
- **Still a deep fall.** The mixed portfolio's worst drawdown is 50.2% (p. 8).

### The strategy's own worst drawdowns

The ten largest, 1880 to 2016, measured from the highest cumulative return reached so far, before fees and after assumed costs (pp. 7 and 9):

| Rank | Peak | Trough | Recovery | Drawdown | Excess return during the fall | Months, peak to trough | Months, trough to recovery |
|---|---|---|---|---|---|---|---|
| 1 | Aug 1947 | Dec 1948 | Feb 1951 | −24.7% | −26.1% | 16 | 26 |
| 2 | Apr 1912 | Jan 1913 | Aug 1914 | −22.8% | −26.3% | 9 | 19 |
| 3 | Feb 1937 | Jun 1940 | Aug 1941 | −21.2% | −21.6% | 40 | 14 |
| 4 | Mar 1918 | Feb 1919 | Feb 1920 | −20.4% | −25.6% | 11 | 12 |
| 5 | Aug 1966 | Dec 1966 | Mar 1968 | −17.7% | −19.4% | 4 | 15 |
| 6 | Jun 1964 | Aug 1965 | Dec 1965 | −17.2% | −21.6% | 14 | 4 |
| 7 | Mar 2015 | May 2016 | none by the end of the data | −16.1% | −16.2% | 14 | not given |
| 8 | Aug 1896 | Jun 1897 | Dec 1898 | −15.0% | −17.7% | 10 | 18 |
| 9 | Apr 1885 | Jun 1885 | Jul 1887 | −14.4% | −14.6% | 2 | 25 |
| 10 | Feb 1904 | Jul 1904 | Jun 1906 | −14.1% | −15.1% | 5 | 23 |

- **The authors' sentence.** "Naturally, the strategy has experienced significant drawdowns, losing up to 25%, over extended time periods." (p. 7).
- **Length.** From peak to recovery the longest took 54 months, February 1937 to August 1941, and the largest took 42. Six of the nine that ended lasted more than two years (p. 9; this page's arithmetic).
- **One was still open.** The seventh began in March 2015, reached its low in May 2016 and had not been made good when the data end in December 2016 (p. 9).
- **Before the fee.** With a 2% yearly fee taken off, the falls would be deeper and the recoveries longer. The paper gives no drawdown after fees (p. 9; this page's reading).
- **Two measures of each fall.** The paper does not explain why the two columns differ. The excess return is the lower in every row, which fits a drawdown column that counts the interest earned on cash (p. 9; this page's reading).
- **Overlap with a bad time for shares.** The one long 60/40 drawdown in which the strategy lost, March 1937 to March 1938, lies inside the strategy's own third-largest drawdown (pp. 8–9; this page's reading).

### Economic environments

Strategy returns above cash, before fees and after assumed costs, 1880 to 2016, by the state of the same month (p. 10):

| Split | First state | Second state | Difference | t-statistic of the difference |
|---|---|---|---|---|
| Recession (26% of months) against boom | 10.4% | 11.2% | 0.8 | 0.4 |
| Low inflation (51%) against high | 10.5% | 11.5% | 1.0 | 0.5 |
| War (24%) against peace | 13.5% | 10.2% | −3.3 | −1.5 |
| Bull market (85%) against bear | 10.2% | 15.5% | 5.3 | 1.9 |

- **Definitions.** Recessions are those dated by the NBER. Inflation is measured by the US consumer price index from 1913 and by an older price index before. War means the two world wars, the Korean War and the Vietnam War (pp. 8 and 10). The inflation split is made with hindsight, and recession dates are not known as they happen (p. 9).
- **No reliable difference.** None of the four differences reaches a t-statistic of 2 (p. 10). The same splits by the state of the previous month give much the same picture (p. 10).
- **No help for timing.** The authors conclude that the lagged table shows "the apparent difficulty of improving the strategy via timing decisions" (p. 9).

Sorted into five groups by the average absolute correlation between the markets traded, with group 1 the least correlated (p. 11):

| | Group 1 | Group 2 | Group 3 | Group 4 | Group 5 |
|---|---|---|---|---|---|
| Return above cash, same month | 17.1% | 15.0% | 8.6% | 6.3% | 8.0% |
| Sharpe ratio, same month | 1.54 | 1.42 | 0.83 | 0.66 | 0.67 |
| Return above cash, following month | 18.8% | 14.1% | 8.7% | 7.3% | 6.2% |
| Sharpe ratio, following month | 1.61 | 1.29 | 0.93 | 0.69 | 0.57 |

- **Correlation is the one thing that sorts the results.** Among the four indicators tried, it is "the only indicator with a monotonic relation" (p. 10) to the strategy's return. The table does not label which end is low. The text implies that group 1 is (pp. 10–11; this page's reading).
- **Their explanation.** With a fixed volatility target, high correlation forces every position to be smaller. In their words "when correlations are high, there are fewer truly different trends to bet on" (p. 10).
- **When correlations were high.** The average was fairly stable over the 137 years and rose markedly from late 2008 to the middle of 2014 (p. 11). On the chart it runs near 0.2 for most of the period and peaks above 0.35 in those years (p. 12; read from the chart by eye). The authors do not connect this to the weak returns of 2010 to 2016 in their first table (this page's reading).
- **Not simply a bet on volatility.** The months of 1880 to 2016 are sorted into five groups by the change over three months in the estimated volatility of the S&P index. The strategy returned 13.1% a year in the first group and between 10.1% and 10.7% in the other four. Sorted by the Treasury bill yield, the five groups run from 7.5% to 13.2% in no order (p. 11). The authors set this against the description of trend following as being long volatility (p. 10).
- **Level of share volatility.** The strategy did best in the second and third of five groups, 15.8% and 15.9% a year, against 6.9% in the calmest group and 8.0% in the most volatile. The authors say this may be chance (pp. 9 and 11).

### Why it might work, and when it does badly

- **It needs trends.** "Time-series momentum strategies perform well only if prices trend more often than not." (p. 4).
- **Why prices might trend.** Long-standing biases of investors, of which the authors name anchoring and herding, and the trading of participants that do not seek profit, such as central banks and companies that hedge (p. 4). A central bank that damps moves in currencies and interest rates may slow the rate at which news reaches prices (p. 4).
- **Cited, not tested.** The behavioural explanations are referred to five earlier papers (p. 15, endnote 9). The article contains no test of why trends exist (this page's reading).
- **Their inference from the long sample.** "Trends thus appear to be a pervasive characteristic of speculative financial markets over the long term." (p. 4).
- **When it does badly, in the authors' words.** In fast falls such as the stock market crash of 1987 (p. 6). In "periods of sharp reversals across multiple markets" (p. 6). In "prolonged periods in which many markets exhibit a lack of clear trends" (p. 7). And when markets move together (p. 10).

### What makes it a simulation and not a record

- **The authors' own statement.** "we are not claiming that this strategy as described would have been implementable back in the 1880s" (p. 14, endnote 6).
- **Markets that did not exist.** "Modern day financing markets didn't exist then, nor did equity index and bond futures markets simulated in this study." (p. 14, endnote 6).
- **The stated aim is narrower than a track record.** "The main point of the study is to show that markets have exhibited statistically significant trends for well over a century." (p. 14, endnote 6).
- **Which parts are closest to real trading.** The commodity data are traded futures prices throughout, and "by the 1980s, most of the returns are based on futures prices" (p. 14, endnote 6).
- **Shares and bonds before futures.** Index returns less a local short-term interest rate (p. 3). Bond returns from two of the data vendors are rescaled to a constant duration of 4 years, using an assumed duration for each bond (p. 12).
- **Currencies.** Forward rates go back to 1989, and to 1992 and 1996 for the Canadian and New Zealand dollars. Before that the returns are built from spot exchange rates and LIBOR interest rates (p. 12). The euro series is the "German mark spliced with the euro" (p. 12). On the chart of data sources no currency bar begins before the stretch between the axis labels 1960 and 1980 (p. 13; read from the chart).
- **Early commodity prices.** Copied by hand from the annual reports of the Chicago Board of Trade for 1877 to 1951, by two vendors whose transcriptions were checked against each other (p. 12). The early reports give no closing prices, so "we use the average of high and low prices before closing prices are available" (p. 12). That average need not be a price at which anyone could have traded (this page's reading).
- **A thin start.** Ten of the 67 markets have bars that begin at the left edge of the data chart, 1877: the government bonds of the United States, the United Kingdom, Italy and France, US shares, and wheat, corn, oats, pork and lard (p. 13; read from the chart).
- **Costs and fees are assumptions.** See the section above. The cost of the roll is left out (p. 14).
- **Parameters chosen on later data.** The look-back periods and the construction are taken from the two earlier studies of 2012 and 2013 (p. 3), and the 2012 study "used data starting in 1985" (p. 5). So 1880 to 1984 is out of sample for those choices and 1985 to 2016 is not (this page's reading). The authors put it as "the first 10 decades of data is out-of-sample evidence relative to the literature" (p. 4).
- **Their conclusion on data mining.** The long sample makes it, they write, "unlikely that the existence of price trends in markets is a product of statistical randomness or data mining" (p. 4).
- **Why futures and not spot prices.** The authors note that "returns computed based on spot prices are not implementable" (p. 14, endnote 5): if futures prices already expect a trend in the spot price, following that trend with futures earns nothing (p. 14, endnote 5).

### Other studies it reports

Second-hand; none of these is tested here.

- **Since 1985.** Time-series momentum has been profitable on average in nearly all equity index futures, bond futures, commodity futures and currency forwards, and it accounts for the returns of managed futures funds from the late 1980s (p. 2). The works cited include the authors' own (p. 14, endnotes 2 and 3).
- **Moving averages.** Levine and Pedersen (2016) are reported to show that time-series momentum in its general form can capture moving-average crossover signals and other linear trend filters (p. 14, endnote 4).
- **A long test on spot prices.** Greyserman and Kaminski (2014) are named for a very long trend-following test based on spot prices (p. 14, endnote 5).
- **Momentum between shares.** A working paper by Chabot, Ghysels and Jagannathan (2009) is cited for positive returns to cross-sectional momentum in individual equities back to 1866, and Asness, Moskowitz and Pedersen (2013) for the same across asset classes (p. 14, endnote 5).
- **The smile in recent decades.** Fung and Hsieh (1997) and Moskowitz et al. (2012) (p. 5).
- **Two sayings.** The article opens with Ricardo's advice to cut losses and let profits run and with a remark on the market's trend that an endnote calls "the quote attributed to Livermore" (p. 14, endnote 1).

## Evidence and method

- **Data.** Monthly returns for 67 markets (p. 2). Share-index futures from Datastream and Bloomberg, and before them country indices from MSCI, Ibbotson, Global Financial Data and the Yale School of Management. Bond futures from Morgan Markets and Bloomberg, and before them cash bond returns from Datastream, Ibbotson and Global Financial Data. Currencies from Citigroup, Datastream and Bloomberg. Commodity futures from Bloomberg, Commodity Systems Inc. and the Chicago Board of Trade's reports (p. 12). A chart shows which source covers which market in which years (p. 13).
- **The markets.** Share indices of Australia, Canada, France, Germany, Italy, Japan, the Netherlands, Spain, the United Kingdom and the United States, the last with two. Fifteen government bond markets in Australia, Germany, Canada, Japan, the United Kingdom, Italy, France and the United States. Ten currencies forming twelve pairs. Twenty-nine commodities (pp. 2–3 and 12).
- **Sample.** January 1880 to December 2016, 137 years of monthly returns (p. 3).
- **Measures.** Annualized return above the risk-free rate, volatility and Sharpe ratio (p. 4). The tables by economic state add a t-statistic for each state's return (pp. 10–11). The main table prints no t-statistic for the full period (p. 4).
- **Exhibits.** Returns, risk and correlations by decade (Exhibit 1, p. 4). Sharpe ratio by signal, with and without a lag (Exhibit 2, p. 5). Sharpe ratio by market, full sample and before 1985 (Exhibits 3 and 4, pp. 6–7). Yearly returns against US shares (Exhibit 5, p. 7). Returns in the ten worst 60/40 drawdowns (Exhibit 6, p. 8). A 20% allocation (Exhibit 7, p. 8). The strategy's ten largest drawdowns (Exhibit 8, p. 9). Returns by economic state (Exhibits 9 and 10, pp. 10–11). Average correlation between markets over time (Exhibit 11, p. 12). Data sources (Exhibit A1, p. 13). Assumed costs (Exhibit B1, p. 14).
- **Different bases in different exhibits.** Exhibit 1 gives all three versions (p. 4). Exhibits 2 to 4 are before costs and fees (pp. 5–7). Exhibits 5, 6, 8, 9 and 10 are after assumed costs and before fees (pp. 7–11). In Exhibit 7 the strategy is after both (p. 8).
- **Checks in the article.** Each signal alone, and each traded a month late (p. 5). Each market alone (p. 6). Each market before 1985 (p. 7). Each economic split by the same month and by the month before (pp. 10–11).
- **Not reported.** Returns by asset class, the split between long and short positions, turnover, the size of the positions or the leverage needed to reach 10% volatility, any other look-back period or volatility target, and anything about tax (this page's reading).

## Limits and open questions

- **A simulation by the rule's proposers, at a firm in the business.** See the conflicts of interest above. The authors themselves say the rule could not have been run as described in the 1880s (p. 14, endnote 6).
- **The net figures rest on assumed costs.** Costs take 7.0 of the 18.0 points a year over 1880 to 2016 (p. 4; this page's arithmetic). For 1880 to 1992 they are the firm's 2012 estimate times six, a multiple taken from one working paper on the stock market (pp. 14–15). Had the true costs been higher, the early decades, already the weakest after costs, would look worse (this page's reading).
- **The fee is a choice.** The 7.3% assumes a fund charging 2 and 20. The 11.0% is the figure before any fee. The paper gives nothing for an investor who cannot trade 67 futures and forward markets directly (this page's reading).
- **Crisis and drawdown figures are before fees** (pp. 8–9).
- **The end of the sample is the weakest part before costs.** 7.6% a year in 2010 to 2016 against 18.0% overall, a 1-month signal with a Sharpe ratio of 0.06, and a drawdown still open in December 2016 (pp. 4, 5 and 9). The paper does not discuss whether the edge has shrunk (this page's reading).
- **Month-end execution.** The main results trade at the price that set the signal, and a month's delay removes about two thirds of the 1-month signal's Sharpe ratio (p. 5; this page's arithmetic).
- **Which markets.** The share and bond markets are those of ten countries that count as developed today, chosen with hindsight. The paper does not discuss markets that closed or defaulted, or how months without trading are handled (pp. 12–13; this page's reading).
- **Few markets early on.** About ten at the start (p. 13; read from the chart). The return series does not show it, because the scaling targets the same risk "regardless of the number of markets traded at each point in time" (p. 3).
- **What is not tested.** Single stocks, a long-only version, breakout or moving-average rules as such, stops, and any look-back other than 1, 3 and 12 months (this page's reading).
- **Not stated.** Which interest rate is the risk-free rate, the currency in which returns are measured, and the leverage used (this page's reading).
- **United States as the yardstick.** The 60/40 portfolio, the equity and bond correlations, the recession dates, the inflation series and the bear markets are all American (pp. 4, 8 and 10). Apart from the franc as one of ten currencies, recorded above, nothing bears on Switzerland: no Swiss share or bond market, and nothing on a Swiss investor's costs, taxes or access to these markets.
- **Dated.** The data end in December 2016.
- **One comparison with real funds.** The wiki holds a later AQR article with an index of ten large trend-following funds after fees. It shows 51.4% for 2 September 2000 to 9 October 2002 and 31.7% for 10 October 2007 to 9 March 2009 ([[aqr-hold-the-dip|AQR Hold the Dip]], p. 12). The simulated bars here stand at about 40% and about 30% for nearly the same months, before fees (p. 8; read from the bars by eye). Two episodes from the same firm, with windows that differ slightly, do not validate 137 years (this page's reading).
- **Slips in the document.** The text refers to the bull and bear rows as Panel B of Exhibit 9, though both panels hold them (pp. 9–10). The note to Exhibit 9 speaks of "each recession month of war" (p. 10). The long US bond is a 20-year bond in Exhibits 3 and 4 and a 30-year bond in Exhibit A1 (pp. 6, 7 and 13). Exhibit A1 prints EUR NOD for the pair that Exhibit 3 calls EUR NOK, and its axis labels are unevenly spaced, so start dates cannot be read from it with confidence (pp. 6 and 13). The note to Exhibit B1 says the table shows the costs for 2003 to 2016, and the table holds all three periods (p. 14). The last column of Exhibit 7 is headed as a net-of-fee Sharpe ratio although no fee is taken from the 60/40 portfolio (pp. 8 and 15).
- **Extraction.** Every exhibit is an image in the PDF. The capture holds the titles and notes of the exhibits and none of their figures. Every table figure on this page was read from the PDF pages. Figures from the charts (Exhibits 3 to 6, 11 and A1) are by eye and marked so. Words broken at line ends came out joined or split in the capture, for example *timeseries*, *trendfollowing* and *inf lation* (p. 2). On the last page the line about AQR is interleaved with the journal's running foot (p. 16).

## Feeds into

- Concepts: [[asset-allocation]], [[backtesting-pitfalls]], [[factor-premia]], [[futures]], [[trend-following-and-breakouts]]
- Not yet on any page: filed in the batch of 2026-12-25.
