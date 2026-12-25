---
type: source
title: "Time-series Econometrics: Cointegration and Autoregressive Conditional Heteroskedasticity"
aliases: ["Nobel committee 2003"]
kind: paper
authors: ["The Royal Swedish Academy of Sciences"]
publisher: "The Royal Swedish Academy of Sciences"
published: 2003-10-08
url: https://www.nobelprize.org/uploads/2018/06/advanced-economicsciences2003.pdf
drive_id: 1Nm5wwbi0EqCvZ7PXtbsZf4VxFQ0Y5ElH
raw: raw/papers/nobel-2003-time-series-background-raw.md
status: ingested
tier: 2
ingested: 2026-12-25
tags: [paper, survey, time-series, cointegration, spurious-regression, error-correction, volatility, arch-garch, value-at-risk, purchasing-power-parity, exchange-rates, backtesting, united-states, japan]
created: 2026-12-25
updated: 2026-12-25
---

# Time-series Econometrics: Cointegration and Autoregressive Conditional Heteroskedasticity

The background paper issued with the 2003 prize in economic sciences, which rewarded Clive Granger's work on series that wander and Robert Engle's on volatility that changes over time (pp. 2–4). Its title page is headed "Advanced information on the Bank of Sweden Prize in Economic Sciences in Memory of Alfred Nobel" and dated 8 October 2003 (p. 1). It names no author. The title page shows the emblem and name of the Royal Swedish Academy of Sciences, which are images and not in the capture, and gives the address of the Academy's Information Department (p. 1). The words prize committee do not appear in it. The file has 31 pages: a title page, 23 pages of text in five sections with four figures and fourteen footnotes (pp. 2–24), and a reference list of 96 entries (pp. 25–31). It bears no draft or version mark. Text captured on 2026-12-25 in [[nobel-2003-time-series-background-raw]].

**Tier 2 because:** it is a survey of published research, issued by a national academy of sciences to explain a prize. It is a review and not a test. Its two worked examples are small illustrations fitted to the same data they describe.

**Conflicts of interest:** none known. The Academy sells nothing. The paper exists to explain a prize, so it shows the two laureates' work at its strongest: it calls Engle's idea a "revolutionary notion" (p. 15). It is also willing to be cool, as when it says of the most used model that it adds no new insight (p. 16).

**How to use it:** for definitions and logic, with author and year for each step: what a spurious regression is, what cointegration and error correction are, how they are tested, and what an ARCH or GARCH model does. It cannot support any statement about how well these models forecast, about pairs of share prices, or about what a trader earns: it reports none of that. Granger's own lecture is [[granger-nobel-lecture-2003]] and Engle's is [[engle-nobel-lecture-2003]]. It bears on [[backtesting-pitfalls]], [[volatility]] and [[mean-reversion-trading]].

## Summary

The paper explains two pieces of work, each about a property of economic and financial series that older statistical practice ignored. The first property is nonstationarity: prices, national income and asset prices have no fixed level or straight trend line that they return to. When one such series is regressed on another and judged by the usual tests, the result often looks significant although the series have nothing to do with each other. Granger and Paul Newbold showed this in 1974 with independent random walks made by computer. Granger's later answer was cointegration. Some sets of wandering series are tied by a long-run relation, so that one particular combination of them does not wander. Such a set can be written in error-correction form, in which part of last period's gap is closed in each period. With Engle he supplied a test for the property and a way to estimate such systems.

The paper's illustration is purchasing power parity, the idea that exchange rates move to equalise prices across countries. Early studies rejected it with tests that are now seen as flawed, later ones found support only in data a century long, and the usual estimate is that half of a deviation is gone after 3 to 7 years. On its own example, the yen and the dollar with the two countries' consumer prices, one test does not reject cointegration and a test of the opposite hypothesis does not reject its absence. The paper calls that weak support.

The second property is that volatility changes over time: calm and turbulent stretches alternate. Engle's ARCH model makes the variance of the next return depend on recent squared surprises. The GARCH model adds the previous variance and is the version in general use. The paper fits one to 2,000 daily returns of the S&P 500 from May 1995 to April 2003 and uses it to compute a one-day value at risk for a portfolio of one million dollars: $12,400 at the calmest point of the sample and $61,500 at the most turbulent. A footnote says the example is artificial, since the model was fitted to data the investor would not yet have had. On option pricing the paper has one sentence and a reference. It gives no measure of how well any of these models forecast.

## Key claims

### Two properties of economic and financial series

- **Nonstationarity** "means that a variable has no clear tendency to return to a constant value or a linear trend" (p. 2). A stationary series returns to a fixed value or moves around a straight trend line (p. 3).
- **Which series.** Gross national product, consumption, employment and asset prices are named, besides the exchange rate and price indices of the paper's first figure. Such series "follow stochastic trends" (p. 3).
- **Why it matters.** The statistical theory used in large models well into the 1980s assumed stationary variables. For nonstationary series, statistical inference of that kind "is no longer valid" (p. 3).
- **Changing volatility.** For a daily exchange rate or stock index, "large (small) changes in returns are followed by large (small) changes" (p. 4). Until the 1980s researchers and practitioners alike used models in which volatility was constant (p. 4).
- **The paper's picture of it** is the daily change in the yen per dollar rate from 1986 to 1995 with a 20-day moving average of its squared changes below (pp. 3–4).

### Spurious regression: two unrelated series that look related

- **The old practice.** Equations between nonstationary variables were estimated by ordinary regression, and it was not well understood that the usual tests on the coefficients "might lead to completely spurious results" (p. 5).
- **The finding.** Granger and Newbold (1974) pointed out that such tests "may often suggest a statistically significant relationship between variables where none in fact exists" (p. 5).
- **The experiment.** They produced independent random walks, regressed one on another and looked at the t-statistic for the hypothesis that the true coefficient is zero. Although the series were independent, that hypothesis "was rejected much more frequently than standard theory predicts" (p. 5).
- **A random walk** is the running total of independent shocks that each have a mean of zero (p. 5, footnote 1; the formula is garbled in the capture and was read in the PDF).
- **The warning sign.** The residuals of the fitted equation, meaning what the regression leaves unexplained, "displayed extremely strong positive autocorrelation" (p. 5). Each leftover resembled the one before.
- **Shown by simulation first.** The mathematics that explains the result was worked out more than a decade later, by Phillips in 1986 (p. 5, footnote 2).
- **What it implied.** Many of the apparently significant relations between nonstationary variables in existing models "could well be spurious" (p. 5).
- **The simple cure and its cost.** Stating the relation in first differences, that is in changes, avoids the problem, since changes are usually stationary when levels are not (p. 5). But economic theory is mostly about levels, and a model in changes alone can describe short-run movement and not the long-run relation (pp. 5–6).
- **Removing a trend line from each series** has the same cost and assumes that each follows its own fixed trend, which "does not appear realistic" (p. 6).
- **No rate is given.** The paper does not say how often the false rejection occurred or how long the simulated series were (this page's reading).
- **What this means for a test of a trading rule.** The paper counts asset prices and an exchange rate among nonstationary series (pp. 3, 7). A regression of one price level on another, or on the level of an indicator, is therefore the case described here: the t-statistic can look strong when nothing is there, and leftovers that follow each other closely are the sign of it. The same test on returns is the first-difference cure (this page's reading; the paper discusses models of the economy and not trading rules).

### What cointegration is

- **Order of integration.** A variable that becomes roughly stationary after being differenced once is integrated of order one, written I(1). A stationary variable is I(0). Many macroeconomic variables can be regarded as I(1): their changes are stationary (p. 6).
- **The wandering part dominates.** An I(1) variable plus an I(0) variable is I(1) (p. 6).
- **The rule and the exception.** Take two I(1) variables. In general any combination of them, one minus a multiple of the other, is I(1) as well. If there is a multiple for which the combination is I(0), the two are cointegrated. With two variables there is only one such multiple (p. 6).
- **More than two.** If some linear combination of a set of I(1) variables is I(0), the set is cointegrated (p. 6).
- **Where the idea starts.** Granger introduced it in 1981, from the principle that an equation only makes sense if its two sides can have the same broad properties. The paper quotes him: "a simulation of the explanatory right-hand side should produce the major properties of the variable being explained" (p. 6).
- **A first step in any model.** "an econometric model cannot be specified without knowing the order of integration of the variables" (p. 7). The paper names the unit-root tests of Fuller, of Dickey and Fuller and of Phillips and Perron for this (p. 7).
- **On its own data.** For the exchange rate and the two price indices, a unit root cannot be rejected in the levels and is rejected in the changes, so the three are treated as I(1) (p. 7).

### Error correction

- **The Granger representation theorem**, first stated by Granger and Weiss in 1983. If two I(1) variables are cointegrated, the system can be rewritten so that the change in each depends on last period's gap from the long-run relation and on earlier changes in both. At least one of the two variables must respond to the gap (p. 7).
- **How to read it.** The gap measures how far the system is from its long-run relation, and the coefficients on it measure how strongly the gap is corrected. The system "is thus in disequilibrium at any given time, but has a built-in tendency to adjust itself towards the equilibrium" (p. 7).
- **Forerunners.** Combinations of nonstationary variables had appeared in equations before Granger's work. Phillips (1957) coined the term error correction, and Sargan (1964) is named beside him. A consumption equation on quarterly British data by Davidson, Hendry, Srba and Yeo (1978) spread the idea, without its statistical implications being worked out (pp. 7–8).
- **What the theorem leaves open.** It does not say which of the two variables moves to close the gap, or how fast (this page's reading of p. 7).

### How cointegration is tested and estimated

- **The test of Engle and Granger (1987).** Estimate the relation between the levels by ordinary least squares, then apply a unit-root test to the residuals. "Rejecting the null hypothesis of a unit root is evidence in favor of cointegration" (p. 8). The hypothesis under test is that there is no cointegration.
- **Tests that start from the other side.** Later tests take cointegration as the hypothesis under test and no cointegration as the alternative. The paper names Shin (1994) and others (p. 8).
- **Estimation in two steps.** First estimate the long-run relation by least squares; that estimate closes in on the true value unusually fast as observations are added. Then hold it fixed and estimate the adjustment and short-run terms, to which standard inference applies (pp. 8–9).
- **Its effect.** The results of 1987 "opened the gates for a flood of applications" (p. 9).
- **Johansen's method** of 1988 and 1991 estimates the long-run relations by maximum likelihood, without the least-squares first step, and tests how many such relations a set of variables has (p. 9).
- **Extensions.** Cointegration between seasonal series, and multicointegration for stocks and flows such as sales, production and inventories (pp. 9–10).
- **Costs can hold a gap open.** "In many cases, deviations from equilibrium are explained by transaction and information costs" (p. 10). Where the cost of adjusting comes in lumps, "an adjustment will not occur unless the deviation from the equilibrium or desired value exceeds a certain threshold value" (p. 10). Balke and Fomby (1997) gave the statistical theory and the name threshold cointegration (p. 10).

### What cointegration is used for

- **Where.** In areas "where long-run relationships affect currently observed values": consumption and expected income, long-term and short-term interest rates (p. 10).
- **In what order.** The possible long-run relation is derived from economic theory, then tested, and built into the model if the test supports it (p. 10). In every case the paper describes, theory comes before the search (this page's reading).
- **Studies it names that touch asset prices.** Campbell and Shiller (1987) on bubbles in asset prices; Campbell and Shiller (1988), Cochrane (1994) and Lettau and Ludvigson (2001), "who investigate the predictability of stock prices"; Hall, Anderson and Granger (1992) on interest rates of different maturities (p. 11). It reports no result from any of them.
- **Wealth and consumption.** Lettau and Ludvigson (2003) show that consumption, labour income and wealth must be cointegrated if households keep to a budget over time, and find that their data agree. Their error-correction model then gives two results: "a majority of perturbations in wealth are temporary and related mainly to fluctuations in the stock market", and such temporary changes have little effect on consumption (p. 11).
- **No pairs of share prices.** The paper never mentions two share prices that move together, or any trading use of cointegration (this page's reading; the applications are on pp. 10–14).

### The worked example: purchasing power parity between the yen and the dollar

- **The idea** is Cassel's of 1922: a bundle of goods should cost the same in every country once prices are put in one currency, so exchange rates should follow relative price levels (p. 11).
- **At first sight the data say no.** Exchange rates swing widely while price levels move smoothly, and in the 1970s the yen rose against the dollar although Japanese inflation was the higher (p. 11).
- **Why a gap can last.** In the short run expectations and capital flows drive the rate; some goods cannot be traded; and transaction and shipping costs mean that small price differences are not worth removing (pp. 11–12).
- **First studies.** They regressed the exchange rate on relative prices and used the standard t-test. For industrial countries after the end of the Bretton Woods system the usual result was strong rejection, with no pattern in the estimates. The paper's verdict: "These tests are flawed", because they ignore that the series may be nonstationary (p. 12).
- **Second studies.** They asked whether deviations from parity are stationary. On data from after Bretton Woods the tests could not reject a unit root, which is no support for parity even in the long run (p. 12).
- **Short samples.** The explanation offered was that the series "had not been long enough for the unit-root tests to have power". With series reaching back a century or more, the unit root is generally rejected (p. 12).
- **How fast the gap closes.** Edison (1987) fitted an error-correction equation to series of a century or more. "Typical results suggest half-lives of deviations from PPP of between 3 and 7 years" (p. 12).
- **Third studies** let the weights on the two price levels differ from one, and find cointegration more often than the simple form does. The results are "still sensitive to the observation period": data from after Bretton Woods give weights far from one, data for the whole twentieth century give weights closer to one (p. 13).
- **The paper's own regression.** On its monthly series for the yen per dollar rate and the consumer price indices of the United States and Japan, the fitted weights on the two price levels are 0.44 and −1.07 (p. 13). Simple parity would need 1 and −1. The paper does not say which country is the home country (this page's reading).
- **What the residuals look like.** They "fluctuate around zero, which suggests stationarity, but display considerable persistence, which suggests the opposite" (p. 13). In the chart they lie between about −0.4 and +0.4 and stay on one side of zero for several years at a stretch (this page's reading of Figure 2.1, p. 14).
- **Two tests, two starting points.**

| Hypothesis under test | Test | Result | Locator |
|---|---|---|---|
| The three series are cointegrated | Shin (1994), as used by Culver and Papell (1999) | Not rejected at the 5% level | pp. 13–14 |
| A unit root, which here means no cointegration | Augmented Dickey-Fuller; t-values from −2.3 to −2.5 against a critical value of −2.58 | Not rejected at the 0.1 level | p. 14 |

- The paper's own comment on the two results: "The results are sensitive to the choice of null hypothesis" (p. 14). The footnote does not say which series the second test was run on; the context is the residuals of the regression (this page's reading).
- **Its conclusion** is "weak support for a general version of PPP between Japan and the US during the period 1975-2003" (p. 14).
- **What the example shows about such tests.** Each test keeps the hypothesis it starts from unless the data speak clearly against it. Here neither is rejected, so the data cannot tell a slowly closing gap from one that never closes (this page's reading).

### Why volatility has to be modelled

- **Where it enters.** Portfolio choice works with variances and covariances of returns. Asset-pricing models reward the covariance of an asset with the market. Option formulas price an option from the volatility of the asset beneath it. Banks use value-at-risk models. "For all these purposes, modeling volatility or, in other words, the covariance structure of asset returns, is essential" (p. 14).
- **Two facts known long before.** Volatility clusters, and the distributions of many asset returns have "thicker tails than the density of the normal distribution" (p. 14).
- **Mandelbrot had described the clustering in 1963:** "large changes tend to be followed by large changes – of either sign – and small changes tend to be followed by small changes" (p. 16). He did not build it into a model (p. 16).
- **The gap Engle filled.** Even so, "returns were still modeled as independent and identically distributed over time" (p. 14).

### What ARCH and GARCH models do

- **Engle's idea of 1982.** The long-run variance of the surprises stays constant, while their variance given what has just happened changes from period to period (p. 15). The paper adds: "The literature is wholly devoid of earlier work with a similar idea" (p. 15).
- **The ARCH model.** The variance of the next surprise is a constant plus a weighted sum of a fixed number of past squared surprises (pp. 15–16). A large surprise of either sign is then likely to be followed by another large one of either sign, and a small one by a small one (p. 15).
- **It forecasts size, not direction.** With a constant mean the model describes returns that "contain no linear dependence but do display clustering of volatility" (p. 16).
- **The first use** was on inflation and other macroeconomic series; Engle soon saw that it suited finance (p. 16).
- **Why GARCH.** In daily or weekly returns the link between squared surprises fades slowly, so a plain ARCH model needs many past terms. Adding the model's own previous variance, of which one term is often enough, gives the same slow fading with few parameters. Engle's student Tim Bollerslev published this in 1986, and Taylor proposed the simplest version independently in the same year (p. 16).
- **The simplest GARCH model** has three parameters and "has since become the most popular ARCH model in practice" (p. 16).
- **The paper's judgment of it.** A useful technical step, but "it does not add any conceptually new insight" (p. 16).
- **Use.** The model can forecast volatility, which "may be crucial for investors who want to limit the riskiness of their portfolio" (p. 16).
- **Spread.** A survey of 1992 already listed "Hundreds of applications to financial time series" (p. 20). The models are called "an indispensable tool for financial analysts, bankers and fund managers throughout the world" (p. 4).

### The worked example: the S&P 500 from May 1995 to April 2003

- **Data.** Daily logarithmic returns of the S&P 500 from 16 May 1995 to 29 April 2003, 2,000 observations (pp. 16–17).
- **The fitted model**, a simplest GARCH with normally distributed shocks, read in the PDF (p. 17):

| Term in tomorrow's variance | Estimate |
|---|---|
| Constant | 2 × 10⁻⁶ |
| Weight on the latest squared surprise | 0.091 |
| Weight on the previous day's variance | 0.899 |

- **The weights nearly sum to one,** "which is typical in applications" (p. 17). Here the sum is 0.990 (this page's arithmetic). A sum below one is the condition for the modelled series to be stationary in the weak sense, and the fitted model meets it (p. 17).
- **Persistence.** With a weight of about 0.9 on the previous day's variance, "90% of a variance shock remains the next day, and the half-life equals six days" (p. 17). 0.9 multiplied by itself six times is 0.53, and seven times 0.48 (this page's arithmetic).
- **What the chart of the fitted variance shows.** After a spike the variance comes down slowly, and "during turbulent periods, conditional variance is several times higher than its basic level" (p. 17). The plotted variance is mostly below 0.0002, and its three highest peaks lie between about 0.0007 and 0.0008 (this page's reading of Figure 3.1, p. 17).
- **How well does it forecast?** The paper does not say. It points to a survey of volatility forecasts by Poon and Granger (2003) and reports nothing from it (p. 17).

### Variants of the model

- **Modelling the standard deviation** in place of the variance was proposed by Schwert (1990). The paper says the choice matters for forecasting when errors are judged by their average absolute size and not by their squares (p. 18).
- **A model that lets the data choose the power.** Ding, Granger and Engle (1993) fitted one to a long daily series of S&P 500 returns, estimated the power at 1.43 and rejected both simpler choices. The plain model "has nevertheless retained its position as the overwhelmingly most popular GARCH model in practice" (p. 18).
- **Asymmetry.** Engle and Ng (1993) compare models by how the latest surprise alone changes the variance. In the plain model a rise and a fall of equal size have the same effect. In other models they "do not have the same effect on the conditional variance" (p. 21). The paper does not say which of the two counts for more (this page's reading).
- **The exponential GARCH model** of Nelson (1991) was the first asymmetric one. It models the logarithm of the variance, so the variance cannot turn negative (p. 21).
- **Stochastic volatility,** first suggested by Taylor in 1982, gives the variance random shocks of its own. That makes it harder to estimate, and by 2003 it was drawing attention as numerical methods improved (p. 21).
- **Time between trades.** Engle applied the same kind of model to the intervals between transactions, in papers of 1998 and 2000 (pp. 21–22).

### Volatility, expected returns and several assets at once

- **Risk in the expected return.** Engle, Lilien and Robins (1987) let the expected excess return rise with the model's standard deviation. On monthly excess returns of six-month over three-month US Treasury bills they "found a significant effect" of that risk term (p. 18). The paper gives no size and no period.
- **Covariances matter more than variances** in asset-pricing theory, so the models were extended to several assets, each variance and covariance with its own equation (pp. 18–19).
- **A test on three assets.** Bollerslev, Engle and Wooldridge (1988) used quarterly data on six-month Treasury bills, twenty-year Treasury bonds and a New York Stock Exchange index with dividends. Variances and covariances are "strongly autoregressive", and constant covariances are "clearly rejected" (p. 19). The paper's reading is that the betas of the capital asset pricing model change over time (p. 19).
- **Fewer parameters.** A factor model lets a small number of common factors carry the changing volatility of many assets. Diebold and Nerlove (1989) used one for seven daily exchange rates (p. 20).
- **Changing correlations.** Engle's dynamic conditional correlation model of 2002 extends Bollerslev's model of 1990, in which correlations are constant (pp. 20–21).

### Value at risk

- **What it is.** For a portfolio and a holding period, the loss that will be exceeded only with a small chosen probability. Put the other way round, "the loss will be no greater than" that amount with the remaining probability (p. 22).
- **Who uses it.** Banks, other financial institutions and many large companies. It is also used to calculate capital requirements for market risk under what the paper calls the Basle II rules (p. 22).
- **Its appeal.** It reduces the market risk of a portfolio to one number that is easy to understand (p. 22).
- **Why a volatility model is needed.** The loss could be worked out as if the distribution of returns never changed, but in view of the evidence "this does not seem realistic" (p. 22).
- **The usual shortcut.** If returns are assumed normal given the past, mean and variance describe them fully, and GARCH models are widely used for the variance. They can be extended to distributions that are not normal (p. 22).
- **An even simpler rule in common use.** "Practitioners often use an exponentially weighted moving average" of squared returns, in which tomorrow's variance is a weighted average of today's variance and today's squared return and nothing else. It is a special case of GARCH with no constant and weights that sum to one, which the paper places under the integrated GARCH model of Engle and Bollerslev (1986) (p. 22).
- **Modelling the loss threshold directly.** Engle and Manganelli (1999) model the chosen percentile of returns itself in place of the variance (p. 23).
- **The worked example.** An investor holds one million dollars in the S&P 500 and uses the model fitted above, with normal shocks, to find the loss that the next trading day will stay within with probability 0.99 (p. 23):

| Day the forecast is for | State of the fitted variance | One-day value at risk | Share of the portfolio (this page's arithmetic) |
|---|---|---|---|
| 5 September 1995 | Lowest of the sample, reached on 1 September 1995 | $12,400 | 1.24% |
| 1 August 2002 | Highest of the sample, reached on 31 July 2002 | $61,500 | 6.15% |

- The larger figure is about five times the smaller (this page's arithmetic). The same portfolio and the same model give both, seven years apart.
- With the multiple of 2.33 standard deviations that a normal distribution gives for a 1% loss ([[engle-nobel-lecture-2003|Engle lecture 2003]], p. 17), the two figures correspond to daily standard deviations of about 0.53% and 2.64% (this page's arithmetic).
- **The paper's own caveat.** The example "is, of course, artificial" because the model was estimated on data up to 29 April 2003 (p. 23). "In practice, the investor could only use a GARCH model estimated for the observations available at the time the Value at Risk is calculated" (p. 23).

### Option pricing

- **All of it.** Option formulas give prices "in terms of volatility of the underlying asset" (p. 14). The pricing of options and other derivatives "is an obvious area of application", with a reference to Noh, Engle and Kane (1994) (p. 22).
- **What is absent.** Implied volatility, the VIX index and the pattern of option prices across strike prices are not mentioned (this page's reading).

### What the paper shows about how tests mislead

Collected from the sections above. The grouping is this page's reading; each statement is the paper's.

- **A test built for stationary data is not valid on series that wander** (p. 3), and on two independent random walks it reports a relation far too often (p. 5).
- **Leftovers that follow each other closely** went with those false results (p. 5).
- **A short sample may be unable to reject anything.** Unit-root tests on a few decades of exchange rates did not reject, and the explanation offered was lack of power. With a century of data they did reject (p. 12).
- **The period chosen changes the estimates** (p. 13).
- **The hypothesis a test starts from changes the conclusion** (p. 14).
- **A model fitted to the whole sample uses data that were not yet available** on the dates inside it. The paper says so of its own value-at-risk example (p. 23).

### Other work by the two laureates

- **Granger.** A testable definition of causality (1969), long-memory models, spectral analysis and non-linear models. On forecasting, a book of 1970 with Morgenstern on the predictability of stock market prices is called "an early classic in this area" (p. 23; the title is in the reference list, p. 28). A paper of 1969 with Bates is credited with starting the research on combining forecasts (p. 23).
- **Engle.** Work on exogeneity with Hendry and Richard, besides the joint work on cointegration (p. 23).
- **The closing judgment.** Cointegration and ARCH "have indelibly changed the way econometric modeling is carried out" (p. 24).

## Evidence and method

- **A survey.** It reports published work by author and year and adds two small examples of its own. The reference list has 96 entries, from 1922 to 2003 (pp. 25–31).
- **The exchange-rate example.** Monthly observations from January 1970 to May 2003 of the yen per dollar rate and the seasonally adjusted consumer price indices of the United States and Japan, all in logarithms, the exchange rate rescaled (p. 2). That is 401 months (this page's arithmetic). The paper gives no data source, no standard errors for the regression and no test statistic for Shin's test (pp. 13–14).
- **The share-index example.** 2,000 daily returns of the S&P 500 from 16 May 1995 to 29 April 2003, a simplest GARCH model with normal shocks (pp. 16–17). No standard errors, no data source, and no check of the model against returns outside the sample.
- **The value-at-risk figures** come from that model at its lowest and highest fitted variance (p. 23). The plotted variance is close to the bottom of the scale near the first date and about 0.0008 at the last and highest peak. The daily standard deviations worked out above, squared, are about 0.00003 and 0.0007, which fits the chart (this page's reading of Figure 3.1, p. 17, and arithmetic).
- **Four figures.** The exchange rate and the two price indices (p. 2); daily exchange-rate changes from 1986 to 1995 and their 20-day average squared change (p. 3); the residuals of the parity regression (p. 14); S&P 500 returns and the fitted variance (p. 17). None is in the capture; all were viewed in the PDF.
- **Everything else is reported, not shown.** Results of other studies are given in words. The only figures quoted from them are the half-lives of 3 to 7 years (p. 12) and the estimated power of 1.43 (p. 18).
- **Robustness.** None for either example, beyond running the parity test from both starting hypotheses (p. 14).

## Limits and open questions

- **A review, not a test.** It does not score any forecast of volatility against what happened, against a plain moving average or against option prices. For that it names Poon and Granger (2003), which the wiki does not hold (p. 17).
- **Spurious regression without numbers.** How often the false result appears, and at what sample sizes, is in the 1974 paper, which the wiki does not hold.
- **Nothing on pairs of share prices or on trading.** Cointegration is applied to the economy: consumption, interest rates, exchange rates. The only speed of adjustment given, a half-life of 3 to 7 years, is for exchange rates and price levels (p. 12). Whether two share prices can be cointegrated, and what trading the gap would earn after costs, is not addressed.
- **Both worked examples are fitted in-sample.** The paper says so for the value-at-risk example (p. 23).
- **The value-at-risk example assumes normal shocks**, while the paper itself says returns have thicker tails than the normal distribution (pp. 14, 23). Engle's lecture finds a larger multiple than the normal one on his own data ([[engle-nobel-lecture-2003|Engle lecture 2003]], p. 17).
- **The parity example is not clear-cut**, and its dates do not match: the chart of the data and the chart of the residuals start in 1970, the conclusion speaks of 1975 to 2003 (pp. 2, 14).
- **Option pricing gets one sentence**, and the direction of the asymmetry in volatility is not stated. Engle's lecture covers both ([[engle-nobel-lecture-2003|Engle lecture 2003]], pp. 4, 19–21).
- **The Basle label.** The paper speaks of Basle II rules and cites a 1996 amendment to the capital accord (pp. 22, 25). Whether the label fits that document was not checked.
- **A reference to treat with care.** One entry dated 1978, cited for early tests of parity, has a title about the 1980s (pp. 12, 27).
- **Dated.** October 2003, with data to April and May 2003. The research called recent is over twenty years old.
- **Countries.** The two worked examples use American and Japanese data. Nothing bears on Switzerland.
- **Extraction.** Most displayed formulas are scrambled in the capture, hats and primes on symbols are lost, footnotes are mixed into the text and a few hyphenated words are run together. No formula is copied on this page: each model is described in words after reading it in the PDF. Every number above was read in the PDF. Values taken from charts are approximate and marked as this page's reading.

## Feeds into

- Concepts: [[backtesting-pitfalls]], [[volatility]]
- Not yet on any page: filed in the batch of 2026-12-25.
