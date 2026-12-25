# Raw capture: Hold the Dip

- Original: https://www.aqr.com/-/media/AQR/Documents/Alternative-Thinking/AQR-Alternative-Thinking---Hold-the-Dip.pdf?sc_lang=en
- Retrieved: 2026-12-25
- File: 22 pages, 427,711 bytes, SHA-256 `d010620da8e7f8bb183c671ce3d0dad58f50da89b05176af45ed8f664d9f54ed`
- Author as the file states it: Portfolio Solutions Group
- Method: text taken from the PDF with pdftotext version 24.02.0, in reading order. Figures are not captured. Tables and formulas come out as loose text.
- Citing: each page begins with a line `[p. N]`. N is the page's position in the file, counted from 1, which is not always the number printed on the page.
- Pages with little or no text: none

Everything below this line is the extracted text, unedited.

---

[p. 1]

AQR Alternative Thinking 2025 Issue 4

Hold the Dip
Portfolio Solutions Group

Executive Summary
“Buy the Dip” has become a popular investment mantra over the past five years. In this article, we look at
the longer term and ask a simple question: does it beat "buy and hold"? The short answer is no. One
reason is that buy the dip tends to face a headwind—it’s usually positioned opposite momentum. If
investors want to add value through timing market entry and exit points, history shows it’s better to align
with momentum than to buy the dip, by following the trend.1

Though a huge disclaimer is necessary: We believe in trend following (see for example Moskowitz et al [2012], Asness et al [2013], Hurst et
al [2017], and Asness et al [2017]) but would take very little risk on any single position, preferring to diversify across many—and even then, no
directional (or otherwise!) strategy is anywhere near perfect.
1

[p. 2]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

2

Contents
Introduction

3

Part 1: Testing the Longer-Term Performance of BTD

4

Part 2: Dip Buying Versus Trend Following

10

Part 3: Combining the Alpha with Some Beta

13

Concluding Thoughts

14

Appendix: Buy the Dip and the “Magnificent Seven”

16

References and Further Reading

17

About the Portfolio Solutions Group
The Portfolio Solutions Group (PSG) provides thought leadership to the broader investment community
and custom analyses to help AQR clients achieve better portfolio outcomes.
Authors Jeff Cao, Nathan Chong, and Dan Villalon thank Cliff Asness, Jordan Brooks, Will Dempsey,
Roberto Giuffrida, Antti Ilmanen, Thom Maloney, and Mehul Sachdev for helpful comments.

[p. 3]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

3

Introduction
Contrarian investing has been around for centuries, but a particular expression of it, “Buy the Dip” (BTD),
entered the mainstream around 2020. This simple strategy of buying an asset after a fall in its price has
captured widespread attention across social and traditional media, drawing interest from retail traders
and institutional investors alike.2
BTD is not foolproof. By design, it performs well when market declines are brief, but poorly when declines
mark the beginning of a prolonged drawdown. It’s thus not surprising that searches for “Buy the Dip”
surged following the short-lived COVID-19 drawdown in 2020 and fell dramatically when 2022’s dip
stretched into an extended drawdown (Exhibit 1). Interest in BTD has spiked once again in 2025, likely
sparked by the brief “Liberation Day” sell-off in April and the strong rebound in asset prices that
followed.3

Exhibit 1: Interest in BTD Tends to Spike After Short-Lived Drawdowns
Google search activity for "Buy the Dip," October 2015 - October 2025
"Liberation Day"

100

Start of 2022
80

Start of Covid

60

Drawdown

40
20
0
2016

2017

2018

2019

2020

2021

2022

2023

2024

2025

Source: AQR, Google Trends. Google Trends data displays relative search interest from a sampled subset of Google searches, normalized by
total searches for the selected region and time, and indexed 0-100 (i.e. 100 = peak popularity).

See for example “Retail Investors Reap Big Gains from ‘Buying the Dip’ in US Stocks.” (Financial Times), “A New Generation of ‘Buy the Dip’
Investors Is Propping Up the Market.” (Wall Street Journal), “Wall Street Is Buying the Tech Dip.” (Barron’s).
2

See for example “Individual Investors Buy the Dip — Again.” (Wall Street Journal), and “The ‘Buy the Dip’ Trade Has Kept Its Allure. Will That
Last?” (Wall Street Journal).
3

[p. 4]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

4

Part 1: Testing the Longer-Term Performance of BTD
Evaluating the efficacy of BTD has a few challenges. The first is conceptual: Buying a positive long-term
expected return asset, like the stock market, is by definition a good long-term strategy. You cannot just
show that “buying the dip” eventually works out for a particular dip. You cannot just say “if prices will one
day be higher, then I should buy the dip,” as the belief that prices will eventually go up was also true
before, during, and after the dip. This type of misconception seems to drive a fair amount of discussion of
this strategy.
For “buying the dip” to even be a meaningful strategy to look at, it must be a relatively better time than
normal to own stocks for a relatively modest length period going forward. If it doesn’t have “tactical” but
only “strategic” value, all that BTD proponents are saying is “stocks go up over time”—which is not
enough of a hurdle to establish if BTD works.
The second challenge is empirical: There are myriad ways to implement a BTD strategy.4 For example,
which asset or security do you apply the strategy to? How deep is a dip? How long is a dip? And after
buying the dip, how long do you hold the asset?
In this article, we define and test hypothetical BTD strategies on the S&P 500 (in the appendix we show
directionally-similar results for BTD applied to the “Magnificent 7” stocks). We build 196 different
combinations of dip depths, dip lengths, and holding periods (4 depths x 7 lengths x 7 holds) as shown in
Exhibit 2, and assess their performance over the period from January 1, 1965 to September 30, 2025.5
Each time the BTD strategy has a buy signal (i.e., a drawdown over a specific trailing period), we buy the
S&P 500 and hold it for the duration of the holding period. Otherwise, the strategy is in cash.6,7,8,9

4

We are not the first to test and evaluate these strategies – see for example Bonini et al (2023) and Ning (2018).

Of course, there are many other permutations for systematic BTD strategies. We focus here on frequencies that we think are relevant to
most asset owners (for example, we do not report high-frequency strategies here, as those tend to be more “statistical arbitrage” oriented, and
subject to meaningful transactions costs). Due to data availability, the 1965-2025 data series reflects price returns of the S&P 500. Data
that uses total returns (i.e., including dividends) goes back only to 1989. Results for BTD are even worse over that shorter period.
5

Throughout this piece, we proxy cash returns (i.e., the risk-free rate) with the ICE BofA 3M T-Bill Index. “Excess-of-cash” refers to the return
in excess of this cash return.
6

For simplicity, we do not model fees or transaction costs for these strategies. The reader may reasonably assume that such frictions would
reduce the performance of these strategies.
7

We do not explicitly test a strategy that “doubles down” – e.g., by buying the asset after a 5% drop, and then buying even more if the asset
falls another 5%. However, results of such strategies would be generally in line with a combination of the 5% dip and 10% dip strategies
shown in this article.
8

Some BTD implementations have very few buy signals (e.g., ones that define a dip as a 20% fall in price). Excluding these does not affect our
overall results.
9

[p. 5]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

5

Exhibit 2: Building 196 BTD Strategies
Variable

Definition

What We Test

Depth

By how much did the price fall?

-5%, -10%, -15%, -20%

Length

Over how long did the dip occur?

1 week, 2 weeks, 3 weeks, 1 month, 3
months, 6 months, 1 year

After buying the dip, how long do you

1 month, 2 months, 3 months, 6

hold the asset?

months, 1 year, 3 years, 5 years

Hold

Source: AQR. The above selected depths, lengths, and holding periods were chosen to represent a wide range of drawdowns (at round
numbers) which have appeared in the history of US equity (S&P 500) returns. For robustness, we also tested Depths based on long-term S&P
500 volatility over each Length (specifically, -1.0, -1.5, -2.0, -2.5 and -3.0 standard deviation moves over each of the seven Lengths), and
found similar results to those shown throughout this article. See Footnote 5 for more details. Hypothetical data has certain inherent
limitations, some of which are disclosed in the Appendix. For illustrative purposes only.

BTD versus Buy-and-Hold
Buy the Dip strategies will almost certainly lag buy-and-hold over the long term due to the simple fact
that the latter is always invested (i.e., always earning the equity risk premium).10 To test the efficacy of
BTD we need to account for this difference, so we start by comparing risk-adjusted returns to these two
approaches.
Our first test compares Sharpe ratios of each of the 196 BTD strategies to simply holding the S&P 500
passively. Exhibit 3 shows the results – each bar below the green line means the BTD strategy produced
worse risk-adjusted returns than passive equities. Across all BTD strategies, the average Sharpe ratio
was -0.04 less than equities (about a 16% degradation to holding equities passively), with over 60% of
BTD implementations underperforming by this metric.11
These results are even worse for BTD using more recent data. From October 1989 through September
2025 (the full daily return history for the S&P 500 that includes dividends), the SR of these strategies
was -0.27 worse than holding equities passively (a -47% degradation).
Visually, Exhibit 3 might suggest that versions of BTD with longer holding periods (i.e., the right side of
each “cluster” of bars) tend to fare better than those with shorter holding periods. Appearances can be
deceiving: The average Sharpe ratio of those seemingly-best holding period strategies still shows almost
no improvement over passive. There’s a practical challenge as well in that it is doubtful many investors
would find holding on to such a strategy easy to stick with.12 Strategies that look (relatively) good only
after long holding periods may represent an investment “siren song.”

If we were to compare total returns, passive equities would show a +1.1% annual return advantage over the average BTD strategy (and
+0.6% versus the 75th percentile BTD strategy, and +1.7% advantage over the 25th percentile BTD strategy).
10

Adding to this, our analysis does not subtract transaction costs, which would further detract from BTD’s performance, particularly for
higher-turnover (smaller dip and shorter holding period) implementations.
11

For instance, using the 1989-2025 data, the average strategy in every single holding period had worse risk-adjusted returns than the 5year holding period.
12

[p. 6]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

6

Exhibit 3: BTD Earns Lower Risk-Adjusted Returns than Passive
Sharpe Ratio, January 1, 1965 – September 30, 2025
0.5

Sharpe Ratio

0.4

Passive S&P 500

0.3
0.2
0.1
0.0

Length:

1 week

Hold:

1 month

2 weeks
2 months

3 months

6 months

1 month
1 year

3 years

6 months

-20%

-15%

-5%

-10%

-20%

-15%

-5%

3 months

-10%

-20%

-15%

-5%

-10%

-20%

-15%

-5%

3 weeks

-10%

-20%

-15%

-5%

-10%

-20%

-15%

-5%

-10%

-20%

-15%

-10%

Depth:

-5%

-0.1

1 year

5 years

Source: AQR, Bloomberg. Equities are proxied by the price return of the S&P 500 Index. Cash is proxied by the ICE BofA 3M T-Bill Index. Time
period based on availability of data. How to read this chart: The inner set of horizontal labels (-5%, -10%, -15% and -20%) refers to the depth
of the dip; the outer set of horizontal labels (1 week, 2 weeks, etc.) refers to the length of the dip (i.e., how long does the dip last before buying
the position). The colors (1 month, 2 months, etc.) refers to how long the position is held for. So, for example, the first bar is a strategy that
buys the S&P whenever its price has fallen by 5% over a week, holds the position for 1 month and sells it. The last bar is a strategy that buys
the S&P whenever its price has fallen by 20% over a year, holds the position for 5 years and sells it. Results shown are gross of all fees and
costs. Hypothetical data has certain inherent limitations, some of which are disclosed in the Appendix. Past performance is not a reliable
indicator of future performance. For illustrative purposes only.

BTD Does Not Add Significant “Alpha” to an Equity Allocation
Although a standalone BTD strategy typically underperforms a passive buy-and-hold approach (both in
risk-adjusted and total returns), it’s worth examining whether BTD can complement an existing equity
allocation. For example, if BTD is viewed as a form of market timing, there is a possibility that it could
help investors tactically increase or decrease exposure at opportune times. In other words, even if BTD
is less efficient on its own than buy-and-hold, it may still provide diversification or downside-mitigation
benefits when combined with it. 13
To test this possibility, we regress the excess-of-cash returns of each of our 196 BTD strategies against
the excess-of-cash returns of buy-and-hold to find BTD’s return adjusted for its average market position,
and report results in Exhibit 4; the top panel reports the alpha, and the bottom the test statistics.

A related topic is whether investors who plan to allocate to equities over time (e.g., dollar-cost averaging) should deviate from a fixed
schedule to wait for dips. The short answer here is also no. A full analysis will be the topic of follow-on research, but for now we note that
dollar-cost averaging can be expected to have roughly the same SR as buy-and-hold, since dollar-cost averaging is a market-entry strategy
that by definition is not based on any investment signal. (More precisely, the time-varying allocation of dollar-cost averaging may raise
expected volatility and thus slightly degrade SR.) Our analysis in this article implies investors should not expect BTD strategies (in general) to
offer an advantage to passive investing, and thus not to dollar-cost averaging either. In other words, investors are generally better off
investing when they can to harvest more of the equity risk premium for longer, rather than timing market entries via BTD.
13

[p. 7]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

7

Exhibit 4a shows a 0.5% average alpha across all BTD implementations (dashed line), with plenty of
variability around it.14 Readers may be tempted to focus on specific implementations that appear
especially promising and ignore the others, but we note datamining is a bias that’s particularly easy
when testing nearly 200 strategies. Looking at averages across subsets may be the more conservative
way to assess BTD alpha, even among preferred implementations. For example, the average alpha
across “dip lengths” that appear most promising (2 weeks and 3 weeks) is 0.7%, not much different than
the average of 0.5% across all implementations.
Exhibit 4b reports the statistical significance of the alphas and shows the typical 95th percentile
confidence range of +/-1.96 (admittedly too low a bar when testing 196 strategies, as just by chance
you should expect some to look statistically significant15). Out of all these BTD implementations, only 16
(i.e., only 8%!) cross the conventional threshold of statistical significance, suggesting that BTD as a
general approach has no reliable “alpha” relative to owning equities passively.16

Exhibit 4: Debatable Alpha from BTD Strategies
A. Alpha (annualized), January 1, 1965 – September 30, 2025
3%

Alpha (ann.)

2%
1%

Average

0%

-1%

Length:

1 week

Hold:

1 month

2 weeks
2 months

3 weeks
3 months

6 months

1 month
1 year

3 months
3 years

6 months

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-5%

-10%

-20%

-15%

-5%

-10%

-20%

-15%

-5%

Depth:

-10%

-2%

1 year

5 years

Source: AQR, Bloomberg. Equities are proxied by the price return of the S&P 500 Index. Cash is proxied by the ICE BofA 3M T-Bill Index. Time
period based on availability of data. Results shown are gross of all fees and costs. Hypothetical data has certain inherent limitations, some of
which are disclosed in the Appendix. Past performance is not a reliable indicator of future performance. For illustrative purposes only.

The distribution of alphas is quite close to normally distributed, with a skew of -0.12 and excess kurtosis of -0.54, suggesting that BTD
implementations that look relatively better or worse could simply be due to chance.
14

For technical readers, these aren’t independent strategies, so a simple Bonferroni adjustment does not apply. Instead, given an average
pairwise correlation of 0.41 across these strategies, we should adjust the level for statistical significance to be approximately 3.52, which
none of these implementations exceeds.
15

It’s worth noting that the t-statistics in Exhibit 4 are close to normally distributed with a skew of -0.26 and excess kurtosis of -0.56. These
values are both so small (in addition to the average t-stat being insignificant) that we can’t reject that the results in Exhibit 4 are the result of
random noise. Even if we were to diversify across all BTD implementations equally, knowing the average alpha won’t change, the resulting tstat becomes a paltry 1.1.
16

[p. 8]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

8

B. Alpha t-statistic, January 1, 1965 – September 30, 2025
3.0

T-statistic

2.0

Average

1.0
0.0
-1.0
-2.0

Length:

1 week

2 weeks

Hold:

1 month

2 months

3 weeks
3 months

1 month
6 months

3 months
1 year

3 years

6 months

-20%

-15%

-10%

-5%

-20%

-15%

-5%

-10%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-5%

Depth:

-10%

-3.0

1 year

5 years

Source: AQR, Bloomberg. Equities are proxied by the price return of the S&P 500 Index. Cash is proxied by the ICE BofA 3M T-Bill Index. Time
period based on availability of data. Results shown are gross of all fees and costs. Hypothetical data has certain inherent limitations, some of
which are disclosed in the Appendix. Past performance is not a reliable indicator of future performance. For illustrative purposes only.

Why the Disappointing Results? BTD is ”Value Investing at a Momentum Horizon”
It’s likely that BTD makes the right trade, but at the wrong horizon.
Two of the most-studied phenomena in markets are value and momentum: the tendency for cheap
assets to beat expensive ones, and for recent winners to continue to outperform recent losers. While
much research has focused on these as cross-sectional, or relative value, ideas, some studies have
extended the value and momentum framework into the time-series, or as directional strategies.17
Viewed directionally, momentum is the continuation of a trend, while value usually implies reversal.
Empirically, trends in financial markets have tended to play out over periods of weeks and months,
whereas deviations from estimates of fair value have tended to take years to reverse, often following the
business cycle (or even longer frequencies). These tendencies may explain much of the disappointing
performance of the BTD strategies shown in Exhibit 3, particularly for those with holding periods shorter
than a few years.18 As long as markets exhibit momentum, BTD is effectively positioned against the
prevailing trend. In other words, BTD investors, especially for holding periods of less than a few years,
tend to bet on reversals when they should (in general) be betting on continuation. They are, in a sense,
value investors at a momentum horizon.

For seminal research on the cross-sectional framework, see Fama and French (1992) and De Bondt and Thaler (1985). See Moskowitz et al
(2012), Asness et al (2013), Hurst et al (2017), and Asness et al (2017) for examples of the time-series application.
17

For instance, examining BTD strategies that use a 5-year dip length (i.e., to be a “value investor at a value horizon”), yields a higher average
Sharpe ratio of 0.21 and stronger average alpha of 0.8% though only at a 1.0 significance. (Though it’s unlikely many investors would
consider a 5-year drawdown to be a “dip”!)
18

[p. 9]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

9

We can see this empirically in Exhibit 5, which shows the correlation of each BTD strategy (betaadjusted19) to the SG Trend Index, an equal-weighted return of the 10 largest trend-following hedge
funds.20, 21 Consistent with the academic research, SG Trend has delivered over time—producing an
annualized 4.0% excess-of-cash return since 2000 and a 4.7% alpha to equities, with a (nearsignificant) t-statistic of 1.8.22 Given this long-run performance, any strategy with a negative correlation
to trend faces a long-term headwind.
Not surprisingly, a negative relationship is exactly what we find in the data; the average correlation of all
BTD strategies to trend-following is -0.14, which while not large, is remarkably consistent across
implementations.23

Exhibit 5: BTD Is Generally “Anti Trend-Following”
Correlation of SG Trend vs. 18924 beta-adjusted BTD strategies, January 1, 2000 – September 30, 2025

Correlation w. SG Trend

0.1
0.0
-0.1
-0.2
-0.3

Average

Length:

1 week

Hold:

1 month

2 weeks
2 months

3 weeks

3 months

6 months

1 month
1 year

3 months
3 years

6 months

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-5%

-10%

-20%

-15%

-5%

-10%

-20%

-15%

-5%

Depth:

-10%

-0.4

1 year

5 years

Source: AQR, Bloomberg. Above shows the correlation of the beta-adjusted returns of every BTD strategy to the SG Trend Index. Equities are
proxied by the S&P 500 Total Return Index. Time period is based on availability of data (SG Trend data begins in January 2000). We betaadjust the BTD strategy to isolate the “pure” timing component of BTD by subtracting the full-sample beta. We only show strategies with at

Trend-following strategies are designed to have no persistent market exposure, so their returns primarily reflect alpha, not beta. By
contrast, a BTD strategy can be thought of as seeking two sources of returns: 1) “alpha” from its market timing component, and 2) “beta” from
its average long bias (the 189 BTD strategies we tested had an average market beta of 0.41 over this period). To make a fair comparison, we
remove this full-sample beta from BTD returns to isolate their timing component, while trend-following requires no such adjustment.
19

20

SG Trend Index is an equally-weighted, annually rebalanced net-of-fee index of the top 10 largest trend-following CTAs (by AUM).

For robustness, we also tested a simple 12-month trend-following strategy on the S&P 500 index and found similar results for all relevant
exhibits.
21

The alpha is larger than the average return because the SG Trend Index has realized a slight negative correlation to the S&P 500 since
inception.
22

Nor should the correlation be a large negative value, as the BTD strategies hold the S&P 500 only, whereas trend-following strategies
typically allocate globally across multiple stock markets, bond markets, commodities and currencies. Our high-confidence guess is if we had
SG Trend returns on only their US stock market positions, these correlations would be far more negative.
23

Selecting BTD strategies with at least one buy signal drops 7 of the 196 implementations over this period, as this millennium has not yet
produced a 20% dip in the S&P 500 over a 1-week period.
24

[p. 10]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

10

least 1 buy signal over this period (189 of 196). Results shown are gross of all fees and costs. Hypothetical data has certain inherent
limitations, some of which are disclosed in the Appendix. Past performance is not a reliable indicator of future performance. For illustrative
purposes only.

Curiously, BTD strategies make precisely the opposite mistake described in Asness (2014) of “being a
momentum investor at a value horizon,” i.e. 3–5-year performance chasing:
When we rely on three- to five-year periods to make decisions…we aren’t just using data
meaninglessly; rather, we are using data backwards. Essentially, with a disciplined approach,
value and momentum are both good long-term strategies, but you don’t want to be a momentum
investor at a value time horizon.

Part 2: Dip Buying Versus Trend Following
Economic theory and empirical evidence suggest that following the trend, rather than buying the dip, is
the better (though far from perfect) approach to tactical timing.25 We test this using the SG Trend Index
as our proxy for trend-following, and the BTD strategies from Part 1. We compare these strategies over
the full history of the SG Trend Index (January 1, 2000 – September 30, 2025), and during the worst
drawdowns for the S&P 500.26

Trend-Following Is Overwhelmingly More Efficient Than Dip Buying
On a risk-adjusted basis, we find that trend-following was the more efficient strategy, displaying an
average difference in Sharpe ratio of +0.20—striking given the SG Trend index produced “only” a 0.30
Sharpe ratio over this period.27,28
In Exhibit 6, we compare the annualized alphas and t-statistics of BTD to that of SG Trend. Panel A
shows that trend-following’s alpha is much higher than the BTD average (4.7% versus 0.3%), and higher
even than the best of the 189 BTD implementations over this nearly-26-year period. In Panel B we
compare statistical significance, with trend-following producing a near (but-not-quite) significant test
statistic of 1.8 (compared to BTD’s average of 0.3).

25

See for example Moskowitz et al (2012), Hurst et al (2017), Babu et al (2020), AQR (2022), and Brooks et al (2023).

26

We use the S&P 500 Total Return Index as our proxy for equities over the common period to reflect reinvestment of dividends.

This difference may be somewhat conservative, as the SG Trend Index is net of transactions costs and fees, whereas BTD is gross of all
costs.
27

Over much of this period, trend-following strategies realized returns that may have been lower than their “true” ex ante mean, due to fewer
large moves in markets than what history tends to produce – see Babu et al (2020).
28

[p. 11]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

11

Exhibit 6: Trend Adds Value to Equities Where BTD Cannot
A. Alpha (annualized), January 1, 2000 – September 30, 2025
6%

SG Trend

Alpha (ann.)

4%

BTD Average

2%
0%
-2%

Length:

1 week

2 weeks

Hold:

1 month

2 months

3 weeks
3 months

1 month
6 months

3 months

1 year

6 months

3 years

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-5%

-10%

-20%

-15%

-5%

-10%

-20%

-15%

-5%

Depth:

-10%

-4%

1 year

5 years

Source: AQR, Bloomberg. Equities are proxied by the S&P 500 Total Return Index. Time period is based on availability of data. We only show
strategies with at least 1 buy signal over this period (189 of 196). Results shown are gross of all fees and costs. Hypothetical data has
certain inherent limitations, some of which are disclosed in the Appendix. Past performance is not a reliable indicator of future performance.
For illustrative purposes only.

B. Alpha t-statistic, January 1, 2000 – September 30, 2025
3.0

SG Trend

T-statistic

2.0
1.0

BTD Average

0.0
-1.0
-2.0

Length:

1 week

2 weeks

Hold:

1 month

2 months

3 weeks
3 months

1 month
6 months

3 months
1 year

3 years

6 months

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

Depth:

-5%

-3.0

1 year

5 years

Source: AQR, Bloomberg. Equities are proxied by the S&P 500 Total Return Index Time period is based on availability of data. We only show
strategies with at least 1 buy signal over this period (189 of 196). Results shown are gross of all fees and costs. Hypothetical data has
certain inherent limitations, some of which are disclosed in the Appendix. Past performance is not a reliable indicator of future performance.
For illustrative purposes only.

[p. 12]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

12

Trend Has Also Outperformed When Most-Needed
While trend-following may in general be the better approach than BTD, its behavior during market
downturns is worth highlighting. Exhibit 7 focuses on downside risk, examining periods in which the S&P
500 declined by more than 20%. The exhibit reports the performance of the S&P 500; the average, 75 th
percentile and 25th percentile BTD strategies; and the SG Trend Index.29 Consistent with its convex
payoff profile, trend-following delivers strong outperformance during major drawdowns. In contrast,
most implementations of BTD tend to maintain a long positioning during extended declines, leading to
underperformance precisely when investors are least able to bear it.30
It is worth noting the single exception for SG Trend in Exhibit 7: February–March 2020. Compared to the
other drawdowns, it was by far the shortest—and this goes a long way to explaining Trend’s tepid
performance. Trend-following strategies tend to outperform during prolonged market declines, when
trends have time to develop, but they are less effective in sharp, short-lived selloffs.31
From an investor’s perspective, the difference between a long or short drawdown can matter. For two
drawdowns of equal magnitude, it is the prolonged ones, not the short drops, that pose the greater
threat to most investors’ ability to meet their longer-term return objectives.32

Exhibit 7: Trend Has Performed When Most-Needed
Cumulative return during worst drawdowns for the S&P 500, January 1, 2000 – September 30, 2025
BTD

BTD (75th

BTD (25th

(Average)

Percentile)

Percentile)

-55.3%

-34.0%

-28.5%

-22.6%

31.7%

Sep 02, 2000 - Oct 09, 2002

-47.4%

-14.7%

7.8%

7.8%

51.4%

Feb 20, 2020 - Mar 23, 2020

-33.8%

-17.3%

-9.5%

-9.5%

-2.4%

Jan 04, 2022 - Oct 12, 2022

-24.5%

-7.7%

0.7%

0.7%

33.9%

Average

-40.2%

-18.4%

-7.4%

-5.9%

28.6%

Period

S&P 500

Oct 10, 2007 - Mar 09, 2009

SG Trend

Source: AQR, Bloomberg. Equities are proxied by the S&P 500 Total Return Index. Time period is based on availability of data. Above shows
cumulative returns during the worst drawdowns (deeper than -20%) for the S&P 500 over the full period. BTD (Average) is the simple average
of returns across all189 configurations of the strategy with at least 1 buy signal over this period. BTD (75th Percentile) and BTD (25th
Percentile) are based on full-sample risk-adjusted returns (i.e., even though the 25th percentile BTD strategy fared better than the average
BTD strategy during drawdowns, it delivered worse risk-adjusted returns over the full 25 years), across only the 189 strategies with at least 1
buy signal. SG Trend Index is shown net of costs and fees, S&P 500 and BTD strategies are shown gross of all costs. Hypothetical data has
certain inherent limitations, some of which are disclosed in the Appendix. Past performance is not a reliable indicator of future performance.
For illustrative purposes only.

29

BTD percentiles based on full-sample risk-adjusted returns.

As with conventional tail risk-hedging strategies (e.g., options-based insurance) trend tends to be long volatility, whereas BTD is biased to
short volatility. However, unlike most forms of long-volatility strategies, trend has historically experienced positive long-term returns.
30

31

A more recent example is March-April 2025’s “Liberation Day” equity market sell-off and underperformance of SG Trend Index.

See for example McQuinn et al (2020). Unlike options-based hedging strategies, which are also generally long volatility, trend-following has
tended to deliver long-term positive returns.
32

[p. 13]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

13

Part 3: Combining the Alpha with Some Beta
Exhibit 4 showed that BTD strategies tend to have little (if any) alpha, and thus most of their long-term
returns can be attributed to “beta,” or market exposure. In contrast, the trend-following index, with a -0.1
correlation to equities, has no long-term beta, and thus (from an equity market perspective) is all “alpha.”
Alpha is by definition a good thing, but some investors might not be willing to give up market exposure in
exchange for it.33 For example, in a bull market a BTD strategy might outperform trend-following simply
due to tailwinds from having full equity beta.
Managers and investors are increasingly addressing this trade-off head-on, by offering both “alpha-only”
implementations of strategies, and ones with passive market exposure added on—i.e., by building
strategies that strategically combine alpha with beta.34 From a portfolio perspective, this allows
investors to add a source of expected alpha without having to reduce their beta to fund it.
To show the impact of combining alpha with some beta in a portfolio context, Exhibit 8 reports standard
performance statistics for five portfolios: a Global 60/40 stock/bond portfolio, and four others that take
20% from the 60/40 portfolio pro rata, and allocate to:

•

The average BTD strategy

•

The SG Trend Index

•

A “Total Return” Trend Strategy (0.65 × SG Trend Index + 0.50 × equity markets)

•

A “Portable Alpha” Trend Strategy (0.65 × SG Trend Index + 1.00 × equity markets)

Exhibit 8: Should Your Alpha Include Some Beta?
January 1, 2000 – September 30, 2025
+20% to

+20% to

SG Trend

Total Return
Trend

Portable
Alpha Trend

4.0%

4.1%

4.4%

5.0%

9.3%

8.8%

7.8%

9.0%

10.4%

Sharpe Ratio

0.45

0.46

0.53

0.49

0.50

Equity Beta

0.61

0.57

0.48

0.58

0.68

-33.6%

-32.8%

-24.6%

-31.1%

-35.9%

Global

+20% to

+20% to

60/40

BTD

Average Excess Return

4.2%

Volatility

Worst Drawdown

Source: AQR, Bloomberg. Global equities are proxied by the MSCI World Index and global bonds by the Bloomberg Global Aggregate Index.
Cash is proxied by the ICE BofA 3M T-Bill Index. Time period is based on availability of data. Allocations to BTD and the three SG Trend

Ilmanen and Maloney (2025) examine how and why investors struggle to stay invested in diversifiers because of the “rearview mirror”
problem following equity bull markets, performance chasing, and other behavioral biases.
33

34

See for example Asness (2025) and Cao and Hecht (2025).

[p. 14]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

14

implementations are funded pro-rata from the global 60/40 stock/bond portfolio. The BTD allocation is the average result of a 20% allocation
to each of the 189 BTD strategies with at least 1 buy signal over this period. “Total Return Trend” and “Portable Alpha Trend” deduct 0.25%
and 0.50% per year respectively as a proxy for average financing costs for the equity market exposure. The gross performance shown does
not reflect the deduction of investment advisory fees and other expenses, which would reduce an investor’s actual return. Hypothetical data
has certain inherent limitations, some of which are disclosed in the Appendix. Past performance is not a reliable indicator of future
performance. For illustrative purposes only.

The different portfolio impacts of employing each trend-based strategy can be summarized as:

•

+20% to Trend: Compared to Global 60/40 and the BTD portfolio, this implementation reduced risk
(lower volatility, lower equity market sensitivity, and less-severe worst drawdown) while maintaining
returns. From a Sharpe ratio perspective, this allocation can be thought of as improving the overall
portfolio primarily by reducing the denominator.

•

+20% to Trend Total Return: This implementation delivered higher returns than Global 60/40 and
the BTD portfolio, but with similar risk statistics (volatility, equity exposure and drawdowns). From a
Sharpe ratio perspective, this can be thought of as improving the overall portfolio primarily by
increasing the numerator.

•

+20% to Portable Alpha Trend: This implementation achieved higher returns (more than 20% per
annum on average compared to the starting portfolio) with modestly higher volatility and equity
exposure (+10% compared to starting portfolio), and a slightly deeper worst drawdown (owing to the
higher equity exposure). This implementation is about increasing the numerator more than the
denominator and may be appropriate for investors with a greater risk tolerance.35

Each of these implementations of trend-following offers a different set of potential improvements to
portfolios with stock and bond exposure, and over portfolios where investors may be considering adding
some exposure to BTD.
Finally, it’s worth reiterating that just as the BTD strategy shown above is an average of many
implementations, so too is the SG Trend Index an average of trend-following managers (albeit only 10).
Just as we’ve shown in this article dispersion across different BTD implementations, there is also
dispersion across different trend-following managers. We believe our findings in this article can serve as
a useful baseline for the expected returns of these types of strategies, but we encourage investors to
adjust return expectations based on their manager conviction.

Concluding Thoughts
“Buy the Dip” has captured the imagination of many investors, offering an intuitive way to purchase
assets at a discount. Unfortunately, it doesn’t hold up in the data – one reason is that BTD tends to be on
the opposite side of momentum. This helps explain why BTD strategies have tended to do particularly

Practically, investors considering a portable alpha approach may be more likely to fund it from equities, as opposed to pro-rata (which we
report here for consistency with the rest of the exhibit). This would act to maintain, rather than raise, long-term portfolio equity exposure.
35

[p. 15]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

15

poorly over shorter time frames. Even longer-term (relative) successful BTD strategies may have more to
do with the average long-term return of equities than with the decision of which dip to buy and when.36
Another issue is that BTD strategies tend to underperform during extended market downturns—
precisely when most investors are least able to bear additional risk. We show that investors are likely to
find greater success with trend-following, particularly during periods when it matters most. While
historically trend-following may have lagged in bull markets, new implementations such as “portable
alpha” are designed to help investors seek alpha, while not having to give up on beta.

Along these lines, if BTD simply means “equities always recover and always eventually go up,” then perhaps a more efficient strategy is
simply to own more equities in a strategic allocation, but this has nothing to do with dips. (This is similar to our critique of Buffered Funds
(Asness et al 2025) where they underperformed proper comparisons to stocks plus cash).
36

[p. 16]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

16

Appendix: Buy the Dip and the “Magnificent Seven”
Much of the recent interest in BTD strategies has stemmed from a handful of successful stocks. In
Exhibit A1, we repeat our BTD analysis, but applied to Magnificent 7 stocks.37 Specifically, we run every
single BTD strategy from earlier in this paper, but seven times each: once for each stock. As with the
main section of this article, we include every BTD implementation since all buy the dipped asset at least
once. We then take an average of them as the returns of a “Magnificent 7 BTD” strategy.
In this universe, BTD is an inferior strategy to buy-and-hold when applied to these seven stocks.38

Exhibit A1: BTD Underperforms in Smaller “Magnificent 7” Universe
Sharpe Ratio, May 1, 2012 – September 30, 2025
1.6

Passive Mag7

1.4

Sharpe Ratio

1.2
1.0
0.8
0.6
0.4
0.2

Length:

1 week

Hold:

1 month

2 weeks
2 months

3 months

6 months

1 month
1 year

3 years

6 months

-20%

-15%

-5%

-10%

-20%

-15%

-5%

3 months

-10%

-20%

-15%

-5%

-10%

-20%

-15%

-5%

3 weeks

-10%

-20%

-15%

-5%

-10%

-20%

-15%

-10%

-5%

-20%

-15%

-10%

Depth:

-5%

0.0

1 year

5 years

Source: AQR, Bloomberg. Equities are proxied by Google, Amazon, Apple, Meta, Microsoft, Nvidia and Tesla stock; results are a simple
average over the seven stocks. Cash is proxied by the ICE BofA 3M T-Bill Index. Time period is based on the stocks’ common period. The gross
performance shown does not reflect the deduction of investment advisory fees and other expenses, which would reduce an investor’s actual
return. Hypothetical data has certain inherent limitations, some of which are disclosed in the Appendix. Past performance is not a reliable
indicator of future performance. For illustrative purposes only.

37

Which, at the time of this writing, are: Google, Amazon, Apple, Meta, Microsoft, Nvidia and Tesla.

38

Not shown for brevity: alphas of BTD here against buy-and-hold are also indistinguishable from zero.

[p. 17]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

17

References and Further Reading
Asness, C., A. Ilmanen, and T. Maloney. “Market Timing: Sin A Little – Resolving the Valuation
Timing Puzzle.” The Journal of Investment Management 15, no. 3 (2017).
Asness, C., T. Moskowitz, and L. Pedersen. “Value and Momentum Everywhere,” The Journal of
Finance, Volume 68, Issue 3 (2013).
Asness, Cliff. “Should Hedge Funds Hedge?: Why Some Alts Should Have a Beta of 1.0.” AQR
whitepaper, March 28, 2025. Available at:
https://www.aqr.com/Insights/Perspectives/Should-Hedge-Funds-Hedge-Why-Some-AltsShould-Have-a-Beta-of-1-0.
Asness, Cliff, Jeffrey Cao, Antti Ilmanen, et al. “Rebuffed: An Empirical Review of Buffer
Funds.” Journal of Portfolio Management 51, no. 10 (2025).
Asness, Clifford S. “My Top 10 Peeves.” Financial Analysts Journal 70, no. 1 (2014).
AQR. “Trend-Following: Why Now? A Macro Perspective.” AQR whitepaper, November 16,
2022. Available at: https://www.aqr.com/Insights/Research/White-Papers/Trend-FollowingWhy-Now-A-Macro-Perspective.
Babu, Abilash, Brendan Hoffman, Ari Levine, et al. “You Can’t Always Trend When You Want.”
The Journal of Portfolio Management 46, no. 4 (2020).
Banerji, Gunjan. “The ‘Buy the Dip’ Trade Has Kept Its Allure. Will That Last?” The Wall Street
Journal, April 3, 2025. https://www.wsj.com/livecoverage/trump-tariffs-trade-war-stockmarket-04-03-2025/card/the-buy-the-dip-trade-has-kept-its-allure-will-that-last-LQwlZdLs94NgPVyWhX2n.
Banerji, Gunjan. “A New Generation of ‘Buy the Dip’ Investors Is Propping Up the Market.” The
Wall Street Journal, August 11, 2025. https://www.wsj.com/finance/stocks/a-new-generationof-buy-the-dip-investors-is-propping-up-the-market1641b2ac?msockid=3ef3337fd0736b5d2cad25dfd1f86afc.
Bonini, Stefano, Thomas Shohfi and Majeed Simaan. “Buy the Dip?” (October 12, 2023).
Forthcoming: European Financial Management.
https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3835376
or https://dx.doi.org/10.2139/ssrn.3835376.
Brooks, Jordan, Yao Hua Ooi, Noah Feilbogen, et al. “Economic Trend.” AQR whitepaper, May
12, 2023. Available at https://www.aqr.com/Insights/Research/White-Papers/EconomicTrend.
Cao, Jeffrey and Peter Hecht. “Portable Alpha: Why Now?” AQR whitepaper, February 20, 2025.
Available at: https://www.aqr.com/Insights/Research/White-Papers/Portable-Alpha-WhyNow.
De Bondt, Werner F. M. and Richard Thaler. “Does the Stock Market Overreact?” The Journal of
Finance 40, no. 3 (1985): 793–805. https://doi.org/10.2307/2327804.

[p. 18]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

18

Fama, E. F. and K. French. “The Cross-Section of Expected Stock Returns.” The Journal of
Finance 47, Issue 2 (1992).
Hurst, Brian, Yao Hua Ooi, Lasse Heje Pedersen. “A Century of Evidence on Trend-Following
Investing.” The Journal of Portfolio Management 44, no. 1 (2017).
Ilmanen, Antti and Thomas Maloney. “Diversifying Alternatives and the Rearview Mirror.”
AQR whitepaper, November 3, 2025. Available at:
https://www.aqr.com/Insights/Research/White-Papers/Diversifying-Alternatives-and-theRearview-Mirror.
Lang, Hannah Erin. “Individual Investors Buy the Dip – Again.” The Wall Street Journal,
February 4, 2025. https://www.wsj.com/livecoverage/trump-tariffs-us-trade-stock-market-0204-2025/card/individual-investors-buy-the-dip-again-TpDwPP5CQOnOghU9f2vM.
McQuinn, Nicholas, Ashwin Thapar and Daniel Villalon. “Portfolio Protection? It’s a Long
(Term) Story…” The Journal of Portfolio Management 46, no. 3 (2021).
Moskowitz, Tobias J., Yao Hua Ooi, Lasse Heje Pedersen. “Time series momentum.” Journal of
Financial Economics 104, Issue 2 (2012): 228-50.
Ning, Vivian. “Buying the Dip.” S&P Global Quantamental Research, May 2018. Available at:
https://www.spglobal.com/content/dam/spglobal/mi/en/documents/general/MI-ResearchQR-Buying-the-Dip-180522.pdf.
Smith, Connor. “Wall Street Is Buying the Tech Dip.” Barron’s, March 12, 2025.
https://www.barrons.com/livecoverage/stock-market-today-031225/card/wall-street-isbuying-the-tech-dip-U7aYmwEYT09Dqa9S6dz4.
Steer, George. “Retail investors reap big gains from ‘buying the dip’ in US stocks.” Financial
Times, July 6, 2025. https://www.ft.com/content/d73a6ddc-d0a7-4aa7-bfbd-809c120cf19d.

[p. 19]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

19

Disclosures
This document has been provided to you solely for information purposes and does not constitute an offer or solicitation of an
offer or any advice or recommendation to purchase any securities or other financial instruments and may not be construed
as such. The factual information set forth herein has been obtained or derived from sources believed by the author and AQR
Capital Management, LLC (“AQR”), to be reliable, but it is not necessarily all-inclusive and is not guaranteed as to its
accuracy and is not to be regarded as a representation or warranty, express or implied, as to the information’s accuracy or
completeness, nor should the attached information serve as the basis of any investment decision. This document is not to be
reproduced or redistributed without the written consent of AQR. The information set forth herein has been provided to you
as secondary information and should not be the primary source for any investment or allocation decision. Past performance
is not a reliable indicator of future performance.
This document is not intended to, and does not relate specifically to any investment strategy or product that AQR offers. It is
being provided merely to provide a framework to assist in the implementation of an investor’s own analysis and an investor’s
own view on the topic discussed herein. This presentation is not research and should not be treated as research. This
presentation does not represent valuation judgments with respect to any financial instrument, issuer, security, or sector that
may be described or referenced herein and does not represent a formal or official view of AQR.
The views expressed reflect the current views as of the date hereof, and neither the author nor AQR undertakes to advise
you of any changes in the views expressed herein. It should not be assumed that the author or AQR will make investment
recommendations in the future that are consistent with the views expressed herein, or use any or all of the techniques or
methods of analysis described herein in managing client accounts. AQR and its affiliates may have positions (long or short)
or engage in securities transactions that are not consistent with the information and views expressed in this article.
The information contained herein is only as current as of the date indicated and may be superseded by subsequent market
events or for other reasons. Charts and graphs provided herein are for illustrative purposes only. The information in this
presentation has been developed internally and/or obtained from sources believed to be reliable; however, neither AQR nor
the author guarantees the accuracy, adequacy, or completeness of such information. Nothing contained herein constitutes
investment, legal, tax, or other advice, nor is it to be relied on in making an investment or other decision.
There can be no assurance that an investment strategy will be successful. Historic market trends are not reliable indicators
of actual future market behavior or future performance of any particular investment, which may differ materially, and should
not be relied upon as such. This presentation should not be viewed as a current or past recommendation or a solicitation of
an offer to buy or sell any securities or to adopt any investment strategy.
The information in this presentation might contain projections or other forward-looking statements regarding future events,
targets, forecasts, or expectations regarding the strategies described herein and is only current as of the date indicated.
There is no assurance that such events or targets will be achieved and might be significantly different from that shown here.
The information in this presentation, including statements concerning financial market trends, is based on current market
conditions, which will fluctuate and may be superseded by subsequent market events or for other reasons. Performance of
all cited indices is calculated on a total return basis with dividends reinvested.
The investment strategy and themes discussed herein may be unsuitable for investors depending on their specific
investment objectives and financial situation. Please note that changes in the rate of exchange of a currency might affect
the value, price, or income of an investment adversely. Neither AQR nor the author assumes any duty to, nor undertakes to
update forward-looking statements. No representation or warranty, express or implied, is made or given by or on behalf of
AQR, the author, or any other person as to the accuracy and completeness or fairness of the information contained in this
document, and no responsibility or liability is accepted for any such information. By accepting this presentation in its
entirety, the recipient acknowledges its understanding and acceptance of the foregoing statement. Diversification does not
eliminate the risk of experiencing investment losses.
Gross performance results do not reflect the deduction of investment advisory fees and other expenses, which would reduce
an investor’s actual return.
Broad-based securities indices are unmanaged and are not subject to fees and expenses typically associated with managed
accounts or investment funds. Investments cannot be made directly in an index.
Index Definitions:
The S&P 500 Index, or Standard & Poor's 500 Index, is a market-capitalization-weighted index of 500 leading publicly
traded companies in the U.S.
The S&P 500 Total Return Index reflects both price changes of the S&P 500 Index and the reinvestment of cash dividends
on the ex-dividend date.
The MSCI World Index is a free float-adjusted market capitalization weighted index that is designed to measure the equity
market performance of developed markets.

[p. 20]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

20

The Bloomberg Global Aggregate Index is a market-weighted index of global government, government-related agencies,
corporate and securitized fixed-income investments.
The SG Trend Index is designed to track the largest 10 (by AUM) CTAs and be representative of the managed futures trendfollowing space.
HYPOTHETICAL PERFORMANCE RESULTS HAVE MANY INHERENT LIMITATIONS, SOME OF WHICH ARE DESCRIBED
BELOW. NO REPRESENTATION IS BEING MADE THAT ANY ACCOUNT WILL OR IS LIKELY TO ACHIEVE PROFITS OR
LOSSES SIMILAR TO THOSE SHOWN. IN FACT, THERE ARE FREQUENTLY SHARP DIFFERENCES BETWEEN
HYPOTHETICAL PERFORMANCE RESULTS AND THE ACTUAL RESULTS SUBSEQUENTLY ACHIEVED BY ANY
PARTICULAR TRADING PROGRAM. ONE OF THE LIMITATIONS OF HYPOTHETICAL PERFORMANCE RESULTS IS THAT
THEY ARE GENERALLY PREPARED WITH THE BENEFIT OF HINDSIGHT. IN ADDITION, HYPOTHETICAL TRADING DOES
NOT INVOLVE FINANCIAL RISK, AND NO HYPOTHETICAL TRADING RECORD CAN COMPLETELY ACCOUNT FOR THE
IMPACT OF FINANCIAL RISK IN ACTUAL TRADING. FOR EXAMPLE, THE ABILITY TO WITHSTAND LOSSES OR TO
ADHERE TO A PARTICULAR TRADING PROGRAM IN SPITE OF TRADING LOSSES ARE MATERIAL POINTS WHICH CAN
ALSO ADVERSELY AFFECT ACTUAL TRADING RESULTS. THERE ARE NUMEROUS OTHER FACTORS RELATED TO
THE MARKETS IN GENERAL OR TO THE IMPLEMENTATION OF ANY SPECIFIC TRADING PROGRAM WHICH CANNOT BE
FULLY ACCOUNTED FOR IN THE PREPARATION OF HYPOTHETICAL PERFORMANCE RESULTS AND ALL OF WHICH
CAN ADVERSELY AFFECT ACTUAL TRADING RESULTS.
The hypothetical performance results contained herein represent the application of the quantitative models as currently in
effect on the date first written above, and there can be no assurance that the models will remain the same in the future or
that an application of the current models in the future will produce similar results because the relevant market and economic
conditions that prevailed during the hypothetical performance period will not necessarily recur. Discounting factors may be
applied to reduce suspected anomalies. This backtest’s return, for this period, may vary depending on the date it is run.
Hypothetical performance results are presented for illustrative purposes only. In addition, our transaction cost assumptions
utilized in backtests, where noted, are based on AQR Capital Management LLC’s, (“AQR’s”) historical realized transaction
costs and market data. Certain of the assumptions have been made for modeling purposes and are unlikely to be realized.
No representation or warranty is made as to the reasonableness of the assumptions made or that all assumptions used in
achieving the returns have been stated or fully considered.
There is a risk of substantial loss associated with trading commodities, futures, options, derivatives, and other financial
instruments. Before trading, investors should carefully consider their financial position and risk tolerance to determine
whether the proposed trading style is appropriate. Investors should realize that when trading futures, commodities, options,
derivatives, and other financial instruments, one could lose the full balance of their account. It is also possible to lose more
than the initial deposit when trading derivatives or using leverage. All funds committed to such a trading strategy should be
purely risk capital.

[p. 21]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

21

Regional Disclosures
Hong Kong: This presentation may not be copied, reproduced, republished, posted, transmitted, disclosed, distributed or
disseminated, in whole or in part, in any way without the prior written consent of AQR Capital Management (Asia) Limited
(together with its affiliates, “AQR”) or as required by applicable law. This presentation and the information contained herein
are for educational and informational purposes only and do not constitute and should not be construed as an offering of
advisory services or as an invitation, inducement or offer to sell or solicitation of an offer to buy any securities, related
financial instruments or financial products in any jurisdiction. Investments described herein will involve significant risk
factors which will be set out in the offering documents for such investments and are not described in this presentation. The
information in this presentation is general only and you should refer to the final private information memorandum for
complete information. To the extent of any conflict between this presentation and the private information memorandum, the
private information memorandum shall prevail. The contents of this presentation have not been reviewed by any regulatory
authority in Hong Kong. You are advised to exercise caution and if you are in any doubt about any of the contents of this
presentation, you should obtain independent professional advice.
AQR Capital Management (Asia) Limited is licensed by the Securities and Futures Commission ("SFC") in the Hong Kong
Special Administrative Region of the People's Republic of China ("Hong Kong") pursuant to the Securities and Futures
Ordinance (Cap 571) (CE no: BHD676).
AQR Capital Management (Asia) Limited Unit 2023, 20/F, One IFC, 1 Harbour View Street, Central Hong Kong, Hong Kong.
Licensed and regulated by the Securities and Futures Commission of Hong Kong (CE no: BHD676).
China: This document does not constitute a public offer of any fund which AQR Capital Management, LLC (“AQR”) manages,
whether by sale or subscription, in the People's Republic of China (the "PRC"). Any fund that this document may relate to is
not being offered or sold directly or indirectly in the PRC to or for the benefit of, legal or natural persons of the PRC.
Further, no legal or natural persons of the PRC may directly or indirectly purchase any shares/units of any AQR managed
fund without obtaining all prior PRC’s governmental approvals that are required, whether statutorily or otherwise. Persons
who come into possession of this document are required by the issuer and its representatives to observe these restrictions.
Singapore: This document does not constitute an offer of any fund which AQR Capital Management, LLC (“AQR”) manages.
Any fund that this document may relate to and any fund related prospectus that this document may relate to has not been
registered as a prospectus with the Monetary Authority of Singapore. Accordingly, this document and any other document
or material in connection with the offer or sale, or invitation for subscription or purchase, of shares may not be circulated or
distributed, nor may the shares be offered or sold, or be made the subject of an invitation for subscription or purchase,
whether directly or indirectly, to persons in Singapore other than (i) to an institutional investor pursuant to Section 304 of
the Securities and Futures Act, Chapter 289 of Singapore (the “SFA”)) or (ii) otherwise pursuant to, and in accordance with
the conditions of, any other applicable provision of the SFA.
Korea: Neither AQR Capital Management (Asia) Limited or AQR Capital Management, LLC (collectively “AQR”) is making any
representation with respect to the eligibility of any recipients of this document to acquire any interest in a related AQR fund
under the laws of Korea, including but without limitation the Foreign Exchange Transaction Act and Regulations thereunder.
Any related AQR fund has not been registered under the Financial Investment Services and Capital Markets Act of Korea,
and any related fund may not be offered, sold or delivered, or offered or sold to any person for re-offering or resale, directly
or indirectly, in Korea or to any resident of Korea except pursuant to applicable laws and regulations of Korea.
Japan: This document does not constitute an offer of any fund which AQR Capital Management, LLC (“AQR”) manages. Any
fund that this document may relate to has not been and will not be registered pursuant to Article 4, Paragraph 1 of the
Financial Instruments and Exchange Law of Japan (Law no. 25 of 1948, as amended) and, accordingly, none of the fund
shares nor any interest therein may be offered or sold, directly or indirectly, in Japan or to, or for the benefit, of any Japanese
person or to others for re-offering or resale, directly or indirectly, in Japan or to any Japanese person except under
circumstances which will result in compliance with all applicable laws, regulations and guidelines promulgated by the
relevant Japanese governmental and regulatory authorities and in effect at the relevant time. For this purpose, a “Japanese
person” means any person resident in Japan, including any corporation or other entity organised under the laws of Japan.
Australia: AQR Capital Management, LLC, is exempt from the requirement to hold an Australian Financial Services License
under the Corporations Act 2001, pursuant to ASIC Class Order 03/1100 as continued by ASIC Legislative Instrument
2016/396 (as extended by amendment). AQR is regulated by the Securities and Exchange Commission ("SEC") under United
States of America laws and those laws may differ from Australian laws.
Canada: This material is being provided to you by AQR Capital Management, LLC, which provides investment advisory and
management services in reliance on exemptions from adviser registration requirements to Canadian residents who qualify
as “permitted clients” under applicable Canadian securities laws. No securities commission or similar authority in Canada
has reviewed this presentation or has in any way passed upon the merits of any securities referenced in this presentation
and any representation to the contrary is an offence.

[p. 22]

AQR Alternative Thinking 2025 Issue 4: Hold the Dip

22

Information for clients in the Middle East: AQR Capital Management (Europe) LLP (DIFC Representative Office) is regulated
by the Dubai Financial Services Authority of the Dubai International Financial Centre as a Representative Office (firm
reference number: F007651). Its principal place of business is Gate Village 10, Level 3, Unit 4, DIFC, Dubai, UAE. This
marketing communication is distributed on behalf of AQR Capital Management, LLC.
Information for clients in the United Kingdom: This product is based overseas and is not subject to UK sustainable
investment labelling and disclosure requirements. The information set forth herein has been prepared and issued by AQR
Capital Management (Europe) LLP, a UK limited liability partnership with its office at 15 Bedford Street, Covent Garden,
London, WC2E 9HE, which is authorised and regulated by the UK Financial Conduct Authority (“FCA”).
Information for clients in the EEA: AQR in the European Economic Area is AQR Capital Management (Germany) GmbH, a
German limited liability company (Gesellschaft mit beschränkter Haftung; “GmbH”), with registered offices at
Maximilianstrasse 13, 80539 Munich, authorized and regulated by the German Federal Financial Supervisory Authority
(Bundesanstalt für Finanzdienstleistungsaufsicht, „BaFin“), with offices at Marie-Curie-Str. 24-28, 60439, Frankfurt am
Main und Graurheindorfer Str. 108, 53117 Bonn, to provide the services of investment advice (Anlageberatung) and
investment broking (Anlagevermittlung) pursuant to the German Securities Institutions Act (Wertpapierinstitutsgesetz;
“WpIG”). The Complaint Handling Procedure for clients and prospective clients of AQR in the European Economic Area can
be found here: https://ucits.aqr.com/Legal-and-Regulatory
This is a marketing communication in the European Economic Area (“EEA”) and approved as a Financial Promotion in the
United Kingdom (“UK”). It is only intended for Professional Clients.
Request ID: 399800

aqr.com

AQR Capital Management, LLC One Greenwich Plaza, Greenwich, CT 06830 P +1.203.742.3600 F +1.203.742.3100
