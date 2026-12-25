---
type: source
title: "Using Sentiment and Momentum to Predict Stock Returns"
aliases: ["Lansing and Tubbs 2018"]
kind: paper
authors: ["Kevin J. Lansing", "Michael Tubbs"]
publisher: "Federal Reserve Bank of San Francisco, FRBSF Economic Letter 2018-29"
published: 2018-12-24
url: https://www.frbsf.org/wp-content/uploads/el2018-29.pdf
drive_id: 1J6pA4KqgqmfxAqY572BwLBYcz51Ew-Jf
raw: raw/papers/frbsf-lansing-tubbs-sentiment-momentum-stock-returns-2018-raw.md
status: ingested
tier: 2
ingested: 2026-12-25
tags: [paper, return-predictability, sentiment, momentum, consumer-sentiment, market-timing, behaviour, s-and-p-500, federal-reserve, united-states]
created: 2026-12-25
updated: 2026-12-25
---

# Using Sentiment and Momentum to Predict Stock Returns

Number 2018-29 of the *FRBSF Economic Letter*, dated 24 December 2018 (p. 1), by Kevin J. Lansing, a research advisor, and Michael Tubbs, a research associate, both in the Economic Research Department of the Federal Reserve Bank of San Francisco (p. 5). It is the published letter: a file of five pages, of which four carry the text and four figures (pp. 1–4) and the fifth the end of the conclusion, seven references, the notice on opinions and a list of recent issues (p. 5). The letter sums up a working paper of the same bank by Lansing, LeRoy and Ma (2018) and adds the authors' own version of its main chart (pp. 1, 3 and 5). That working paper is not in the wiki. Text captured on 2026-12-25 in [[frbsf-lansing-tubbs-sentiment-momentum-stock-returns-2018-raw]]. The capture's header names the file `el2018-29.pdf` and no web address; the address in `url` is the one given with the batch. The four figures are not captured; see Limits. Lansing also wrote [[frbsf-lansing-stock-market-valuation-2017]] and [[frbsf-lansing-asset-price-bubbles-2007]], and co-wrote [[frbsf-jurgilas-lansing-housing-bubbles-homeownership-returns-2012]]: these are one voice. The opening paragraph on Keynes and Shiller (p. 1) repeats the letter of 2007 almost word for word (this page's reading). Tubbs is also a co-author of [[frbsf-mertens-shultz-tubbs-valuation-ratios-2018]].

**Tier 2 because:** a research letter from a central bank's research department by two named staff economists, summing up a working paper of the same bank. It is short and prints no statistic for its main result: no coefficient, no measure of fit and no significance level. The working paper behind it is cited as a working paper, not as a journal article (p. 5).

**Conflicts of interest:** Lansing is a co-author of the working paper that the letter sums up and says it confirms (pp. 1 and 5), so the confirmation is not independent. Both authors are staff of the bank that publishes the letter. A notice says the opinions "do not necessarily reflect the views of the management of the Federal Reserve Bank of San Francisco or of the Board of Governors of the Federal Reserve System" (p. 5). No commercial tie is stated, and the letter sells nothing and proposes no trading rule.

**How to use it:** as a dated statement by Federal Reserve economists that one product of consumer sentiment and return momentum had a statistically significant link with the next month's change in the S&P 500 on monthly data from 1979 to 2018, mainly in months of falling sentiment and negative momentum. It cannot support a size for the effect, a share of the variation in returns explained, or a claim that the pattern can be traded: the letter gives none of these, counts no costs, and does not say how many variables or subsamples were tried. See [[market-efficiency-and-return-predictability]] and [[backtesting-pitfalls]].

## Summary

The letter asks whether sentiment or momentum helps forecast the US stock market one month ahead. Its data are monthly, from February 1979 to November 2018: the University of Michigan's consumer sentiment index, the S&P 500 index and, from 2004, Google's index of searches for the term *stock market*. Taken singly, neither the 12-month change in sentiment nor the month-to-month change in the index's return says anything about the next month's return. The link between the two runs the other way: a good month for shares is followed by a rise in sentiment.

The letter then reports the working paper's finding. The 12-month change in sentiment multiplied by a measure of return momentum does predict the next month's return, with a negative sign. By the authors' account the result holds over various sample periods, in out-of-sample forecasting tests and when other predictors are added, and their own chart with data to November 2018 shows it again. Not one number is given for any of this. The predictive power comes mainly from one corner of the data: months in which sentiment has fallen over the past year and momentum is negative. Those months go before a below-average month.

The authors' explanation is attention. The variable moves with Google searches for *stock market*, and those searches jump when prices and sentiment fall together, as in October 2008 and October 2018. They read the variable as a gauge of investor pessimism: pessimistic investors sell, and prices fall further in the following month. The explanation is offered as a suggestion and is not tested. The letter says nothing about how much of the variation in returns is explained, about costs, or about how the variable was arrived at beyond one sentence on its motive.

## Key claims

### The question, the data and the variables

- **An old idea.** That sentiment or momentum drives share prices has a long history. The letter cites Keynes's beauty contest and Shiller's feedback model, in which rising prices draw in new buyers and falling prices drive them out (p. 1).
- **What is forecast.** The return on the S&P 500 over the next month, measured as the one-month percentage change in the index from end-of-month closing values (p. 2). It is a change in price: dividends are not in it, and it is not a return above cash (this page's reading).
- **Sample.** For the first scatter chart the sample "period runs from February 1979 through November 2018" (p. 2). That is 478 months if both ends are counted (this page's arithmetic). The letter does not restate the sample for the later charts.
- **Sentiment.** The 12-month change in the University of Michigan's consumer sentiment index (pp. 1–2).
- **Momentum.** It "is measured by the 1-month change in the monthly return on the S&P 500 stock index" (p. 2). This is how much the monthly return changed from one month to the next. It is not the return over the past several months, which is what momentum usually means on this wiki (this page's reading).
- **The combined variable.** The working paper's variable "multiplies the 12-month change in consumer sentiment by a metric of recent stock return momentum" (p. 3). The letter plots "our version of the sentiment-momentum variable" (p. 3) and gives no formula for it.

### Each predictor on its own

- **Sentiment and prices move together.** Over 12-month periods the change in sentiment and the percentage change in the index show a correlation that is "strongly positive" (p. 2). No coefficient is given.
- **That is not causation.** The authors warn that "correlation is not the same as causation": share returns may drive sentiment and not the reverse (p. 2).
- **Sentiment alone fails.** Plotted against the next month's return, the 12-month change in sentiment gives a fitted line that is "nearly flat" (p. 2). The one-month change in sentiment does no better (p. 2). The letter says this agrees with Fisher and Statman (2003) and Brown and Cliff (2004) (p. 2).
- **Returns lead sentiment.** This month's return set against next month's change in sentiment gives a positive and statistically significant fit, "suggesting that causation runs from stock returns to sentiment, not vice versa" (p. 2). The chart is not shown, by the letter's own words (p. 2).
- **Momentum alone fails.** The fitted line of next month's return on this month's momentum is again nearly flat (p. 3).
- **The interim verdict.** Together the two charts "would appear to refute theories that" give sentiment or momentum a causal role in share returns (p. 3).

### The product of the two

- **Why try a product.** The letter cites Gu, Kelly and Xiu (2018), a study using machine learning, for the finding that allowing nonlinear interactions among candidate predictors can often improve forecasts (pp. 3 and 5).
- **The working paper's result, as reported.** The variable is "a robust predictor of 1-month-ahead stock returns" (p. 3). Its estimated coefficient "remains stable and statistically significant over various sample periods" (p. 3).
- **Out of sample.** Including the variable "consistently helps predict stock returns in" out-of-sample forecasting tests (p. 3). This one sentence is all the letter says about them: no figure, no period and no benchmark.
- **The authors' own chart.** With their version of the variable and the full sample, the fitted relationship is negative and statistically significant (p. 3). The introduction puts the claim as "a multiplicative combination of the two is a robust predictor" (p. 1).
- **Other predictors.** By the letter, the working paper shows that the finding holds when the S&P 500 price-dividend ratio, measures of the volatility of returns and the 12-month change in the federal funds rate are added (p. 3). These stand for changes in risk that could shift the return investors expect. With them the forecast improves, and the coefficient on the product stays statistically significant (p. 4).

### Where the predictive power comes from

- **One corner of the data.** Using only months in which sentiment has fallen over the past 12 months and momentum is negative, the fitted relationship is "more negative and exhibits a higher degree of statistical significance" (p. 4).
- **The other corners.** Other groupings of the months, for example rising sentiment with positive momentum, give fits that are "consistently negative but not statistically significant" (p. 4).
- **The authors' reading.** The predictive power "derives mainly from periods when sentiment has been declining and return momentum is negative" (p. 4). Such months forecast "a negative contribution to the stock return over the next month" (p. 4). In plain terms: a month in which the return dropped from the month before, in a year of falling sentiment, tends to be followed by a below-average month (p. 5). Negative momentum here means a lower return than the month before, which need not be a fall in price (this page's reading of the definition on p. 2).

### Attention and pessimism

- **Searches.** By the letter, the working paper shows that the variable is positively correlated with monthly changes in the volume of Google searches for the term *stock market* (p. 4). Google's Search Volume Index for the term is "available beginning in January 2004" (p. 4).
- **When people search.** The index jumps when share prices and consumer sentiment fall together. It reached its all-time high in October 2008 (p. 4).
- **October 2018.** In that month the S&P 500 "declined about 7%", the 12-month change in consumer sentiment turned negative, and the search index rose to "its third highest level ever" (p. 4).
- **The one statistic in the letter.** The correlation between the search index for *stock market* and the search index for *stock market crash* is 0.83 (p. 4). No period is stated for it.
- **Interpretation.** The variable "serves as a type of investor pessimism indicator" (p. 4). In the conclusion: "The resulting pessimism appears to motivate many investors to sell stocks" (p. 5), which pushes prices down further and contributes to a below-average return in the next month (p. 5).

### The authors' caveats

- **A proxy, not a measure.** "While neither the sentiment-momentum variable nor the Google search volume index represent a direct measure of investors' beliefs, both appear to serve as a useful proxy for investors' outlook for stocks." (p. 1)
- **Correlation and causation.** Stated for the link between sentiment and prices (p. 2); see above.
- **Hedged mechanism.** The account of why the variable works is put as what the pattern suggests and what it would appear to show (pp. 4–5). Nothing in the letter measures who sold or why (this page's reading).
- **What is not among the caveats.** The letter carries no warning about data mining, about dependence on the sample, about costs or about using the result to trade (this page's reading).

## Evidence and method

- **Kind of work.** A summary of a working paper that one of the two authors co-wrote, with four charts made for the letter: one of the three series over time and three scatter charts with fitted lines (pp. 2–3). Each scatter chart sets one variable in a month against the index's change in the next month.
- **Data.** United States only, monthly. The source line under Figure 1 names the University of Michigan, S&P Dow Jones Indices LLC and Google (p. 2).
- **What the letter reports and what it leaves out.**

| Asked of the result | What the letter gives | Locator |
|---|---|---|
| Share of the variation in next month's return explained, in sample | Nothing. No R-squared, coefficient, t-statistic or p-value; only the words "statistically significant" | pp. 3–4 |
| The same out of sample | One sentence taken from the working paper, with no figure, period or benchmark | p. 3 |
| Other sample periods | The coefficient is stable and significant over various sample periods, which are not named | p. 3 |
| Other predictors | The result holds with the price-dividend ratio, volatility and the change in the federal funds rate added | pp. 3–4 |
| Number of months in the group that carries the result | Not given | p. 4 |
| Size of the effect on the return | Not given | pp. 3–4 |
| A trading rule, costs or taxes | None | pp. 1–5 |

- **The main chart, read from the PDF.** In Figure 4 the full-sample line falls from about +5 at the left end of the data (about −290 on the horizontal axis) to about −3 at the right end (about +280), while next-month returns scatter between about −22 and +13. The yellow dots for the months of falling sentiment and negative momentum lie at or to the right of zero. The scatter around both lines is wide (this page's reading of the chart in the PDF, opened on 2026-12-25; approximate, and no substitute for a measure of fit).
- **Units.** The horizontal axis of Figure 4 runs from −400 to 400, that of Figure 3 from −0.3 to 0.3 and that of Figure 2 from −40 to 40 (axis labels in the capture, pp. 2–3). Forty times 0.3 is 12, so the momentum in the product is on another scale than in Figure 3 (this page's arithmetic). The letter does not say which.
- **References.** Seven (p. 5). The working paper is Lansing, LeRoy and Ma (2018), FRBSF Working Paper 2018-14, whose title asks whether predictability comes from stochastic volatility or market inefficiency (p. 5). None was read for this page.

## Limits and open questions

- **No magnitudes.** The letter never says how much of the variation in monthly returns the variable explains, in or out of sample, or how large the predicted shortfall is. Statistical significance is asserted several times and quantified nowhere (pp. 3–4). Anyone who needs the numbers needs the working paper.
- **What it does about data mining.** It reports three checks, all from the working paper and all without figures: a coefficient that is stable over various sample periods, out-of-sample forecasting tests, and added control variables (pp. 3–4). It also redraws the main chart with data to November 2018 (p. 3). The redrawing is by a co-author of the working paper, and the letter does not say what sample the working paper used, so it cannot be told how much of the chart is new data.
- **What it does not do.** It does not say how many predictors, interactions, measures of momentum or groupings of months were tried. In the letter's telling the product comes in after each variable has failed alone, under the heading "Can sentiment and momentum theories be salvaged?" (p. 3). The group that carries the result was found by going through the possible groupings (p. 4). The letter reports no adjustment of the significance level for either search, and states no significance level at all. It tests one index in one country at one frequency.
- **No costs and no rule.** The letter claims predictability, not profit. It names no rule for acting on the forecast and counts no trading costs or taxes. A rule that acts on a one-month forecast would trade often (this page's reading).
- **Price change only.** The forecast variable is the index's percentage change without dividends (p. 2), though the working paper's title speaks of excess returns (p. 5).
- **Consumers, not investors.** The sentiment series is a survey of consumers, and the authors grant that it is no direct measure of investors' beliefs (p. 1).
- **One-sided.** The result is about bad times. Rising sentiment with positive momentum predicts nothing reliable (p. 4).
- **The Google evidence is short and thin.** The search index starts in January 2004 (p. 4), so it covers about 15 of the sample's 40 years (this page's arithmetic). The letter offers two episodes and one correlation between two search terms. That correlation shows that searches for the market go with searches for a crash; it does not show that searches predict returns (this page's reading).
- **Not checked afterwards.** The sample ends in November 2018. Nothing here says whether the pattern held in later data.
- **Wording and extraction.** The title of Figure 3 reads "Momentum alone does not predit stock returns" (p. 3). On pp. 2 and 3 the capture mixes the charts' axis labels into the text, and at one line end on p. 3 it has run two parts of a hyphenated word together. The numbers on this page were read against the PDF.
- **Country.** United States throughout. Nothing bears on Switzerland.

## Feeds into

- Concepts: [[backtesting-pitfalls]], [[market-efficiency-and-return-predictability]]
- Not yet on any page: filed in the batch of 2026-12-25.
