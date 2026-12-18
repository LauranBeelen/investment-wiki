---
type: source
title: "Foundations of Portfolio Theory"
aliases: ["Markowitz lecture 1990"]
kind: paper
authors: ["Harry M. Markowitz"]
publisher: "The Nobel Foundation"
published: 1990-12-07
url: https://www.nobelprize.org/uploads/2018/06/markowitz-lecture.pdf
drive_id: 1B2hJBURM50pDV8_5NsogI9QJwVhrpcyc
raw: raw/papers/markowitz-nobel-lecture-1990-raw.md
status: ingested
tier: 2
ingested: 2026-12-17
tags: [paper, portfolio-theory, diversification, risk, mean-variance, expected-utility]
created: 2026-12-17
updated: 2026-12-18
---

# Foundations of Portfolio Theory

The lecture of Harry M. Markowitz, then at Baruch College, The City University of New York, headed "Nobel Lecture, December 7, 1990" (p. 1). The file has nine pages: about seven of text, one that is mostly a table, and a reference list. It does not call itself a draft or a final version; pages 2 to 9 of the file carry the running head *Economic Sciences 1990* and the printed page numbers 280 to 287. Text captured on 2026-12-17 in [[markowitz-nobel-lecture-1990-raw]].

**Tier 2 because:** the founder of portfolio theory sets out his own published work, and the one table of figures comes from a paper he co-wrote in the American Economic Review in 1979 (p. 9). The lecture itself is not refereed.

**Conflicts of interest:** none known. He is judging his own theory, and the main evidence he reports is from a study he co-wrote (pp. 3–4).

**How to use it:** for what mean-variance portfolio theory claims, in its founder's words, and for where he says it is only an approximation. It cannot support any allocation, any expected return or any statement about a market.

## Summary

Markowitz starts from uncertainty. An investor who knew what every security would return, or who cared only about the return to be expected on average, would put everything into the single best security. People diversify instead, and he calls that reasonable, because they also care about risk. He measures risk as the variance of the whole portfolio's return. That variance depends on how the securities move together, so they cannot be judged one at a time. The investor then chooses among the portfolios with the best trade-off of expected return against variance, the efficient frontier.

Most of the lecture asks whether expected return and variance are enough. The standard is expected utility, the economist's account of what a rational investor wants. In a study with H. Levy, a guess built from mean and variance alone tracked expected utility closely for diversified portfolios and most of the utility functions tried, and badly for one extreme kind of investor. He presents mean-variance as an approximation chosen because it can be computed, lists what is still unknown, and separates his theory from the later Capital Asset Pricing Model of Sharpe and Lintner.

## Key claims

### Why one security is not enough

- An investor who knew future returns for certain would hold only the security with the highest return and would never prefer a diversified portfolio (p. 1).
- Diversification is "a common and reasonable investment practice", and its purpose is to reduce uncertainty (pp. 1–2).
- An investor who looked only at expected return would also hold one security, the one with the highest expected return. So acting on expected return alone "must be rejected as descriptive of actual or rational investment behavior" (p. 2).

### Risk, and why securities are judged together

- Investors care about risk and return, and both "should be measured for the portfolio as a whole" (p. 2).
- His measure of risk is the variance of the portfolio's return or, equivalently, its standard deviation (p. 2).
- The variance of a portfolio is the variance of a weighted sum, so it contains every covariance between its securities. He says this "added to the plausibility of the approach" (p. 2).
- Covariance measures how far two returns move together (unsourced). Since the portfolio's risk has a term for every pair of securities, what one security adds depends on how it moves with the others and not only on how much it moves alone (this page's reading). The lecture gives this one sentence and no example.

### The efficient frontier

- With two criteria, the investor picks a point from the set of Pareto optimal combinations of expected return and variance, "now known as the efficient frontier" (p. 2).
- A portfolio is on the frontier when no other offers more expected return for the same variance, or less variance for the same expected return (this page's reading of Pareto optimal; the lecture does not spell it out).
- His critical line algorithm of 1956 traces the frontier from estimates of expected returns, variances and covariances, for any number of securities (p. 2).
- If mean-variance approximates an investor's utility closely, that investor need not know the utility function and need only "pick carefully" from the one curve (pp. 7–8).

### How it differs from Sharpe and Lintner

- Portfolio theory says how one optimising investor would behave. The Capital Asset Pricing Model of Sharpe and Lintner describes the market equilibrium "assuming all investors optimize in the particular manner I proposed" (p. 1).
- Sharpe, Blume, Rosenberg and others, from the 1960s, "greatly clarified the problem of estimating covariances" (p. 2).
- The theory is meant to direct practice, "at least by large (usually institutional) investors" with enough computing and data (p. 1).
- Arrow sought a precise, general solution. Markowitz sought "as good an approximation as could be implemented" (p. 3).

### Do mean and variance stand in for what the investor wants?

- The test: could an investor who acted on mean and variance alone reach "almost maximum expected utility" (p. 3)?
- Levy and Markowitz computed, for several utility functions, the correlation between expected utility and a guess made from mean and variance only (pp. 3–4). Selected rows of their table, read from the PDF (p. 5):

| Utility function | 149 mutual funds, annual returns 1958–1967 | 97 US stocks, annual | 97 US stocks, monthly | Random portfolios of 5 or 6 stocks, annual |
|---|---|---|---|---|
| Logarithmic | 0.997 | 0.880 | 0.995 | 0.998 |
| Power, a = 0.1 | 0.998 | 0.895 | 0.996 | 0.998 |
| Exponential, b = 1.0 | 0.997 | 0.850 | 0.997 | 0.998 |
| Exponential, b = 5.0 | 0.855 | 0.863 | 0.961 | 0.919 |
| Exponential, b = 10.0 | 0.449 | 0.659 | 0.899 | 0.768 |

- For the funds the correlation was in most cases "usually exceeding .99" (p. 4).
- It was lower for single stocks held for a year, higher for single stocks held for a month, and high again for portfolios of only 5 or 6 stocks (p. 4).
- The exception is the exponential function with b = 10. Such an investor would prefer a certain 10 percent to an even chance of breaking even or gaining 100,000 percent, and he believes few if any investors are like that (p. 5).
- The reason to use mean and variance instead of expected utility is "convenience, cost or feasibility": the exact method costs more, needs more data and requires knowing the investor's utility function (p. 7).
- Ederington found that where mean-variance falters, a third moment adds little and a fourth improves the fit considerably (p. 7).

### Semi-variance and what is left open

- Semi-variance counts only deviations below a chosen level. It "seems more plausible than variance as a measure of risk, since it is concerned only with adverse deviations" (p. 8).
- But "to date no one has determined" whether it succeeds for a substantial class of investors where variance fails (p. 8).
- The research gives "a rather spotty account" of where mean-variance serves well and where it falters (p. 7).
- Utility may depend on more than portfolio return. To his knowledge nobody had studied the approximation for such cases (p. 8).
- The probabilities are beliefs: "none of us know probability distributions of security returns" (p. 2).
- Analysts' estimates of expected return do not remove uncertainty; on average, securities with higher estimates outperform those with lower ones (pp. 2–3).

## Evidence and method

- A lecture: argument, recollection and results from other papers. No new data.
- Table 1 is from Levy and Markowitz (1979). Each historical return series is treated as the investor's belief, and its average utility is compared with a figure computed from its mean and variance alone (pp. 3–4, 9). He says history is used as an example, not as a recommended way to form beliefs (p. 4).
- Samples: all 149 mutual funds with returns in Wiesenberger for the whole of 1958 to 1967; 97 US stocks drawn at random from those on the CRSP tape with returns for the whole of 1948 to 1968; portfolios of 5 or 6 drawn from the 97 (pp. 3, 5).
- Repeating the random draw changed the figures negligibly, except for the exponential function with b = 10, where a median is reported (p. 5).
- Table 2 compares two utility functions with their quadratic approximations for returns from −30% to +60%. The gap never exceeds .024 for the logarithmic function and reaches .695 for the extreme exponential. The 64 funds with mean returns of 8% to 12% all had annual returns inside that range (p. 6).
- Simaan and Ederington are cited as unpublished, without figures (p. 7).

## Limits and open questions
- **Theory only.** No returns, asset classes or countries, and no portfolio is proposed. The only data are American. Nothing bears on Switzerland in particular.
- **The core idea is stated, not shown.** Covariance gets one sentence (p. 2). Correlation between securities, a risk-free asset, costs and taxes are not discussed (this page's reading).
- **Errors in the inputs.** The frontier is built from estimates (p. 2). The lecture does not say what happens when they are wrong (this page's reading).
- **Survivorship.** Funds and stocks had to report for the whole period. The authors name survival bias for the stocks and judge it harmless for their purpose (p. 5).
- **Dated.** 1990, on samples that end in 1967 and 1968 (p. 5). He says of this research that "more is needed" (p. 3).
- **Extraction.** Page 5 has spaced-out letters, formulas are missing or scrambled, and the body of Table 2 is not in the capture. Table 1 was checked in the PDF. Page 2 prints a name as Ring where the reference list has King (p. 9); it is left out above.

## Feeds into

- Concepts: [[asset-allocation]], [[sharpe-ratio]], [[volatility]]
- Analyses: [[source-suggestions-2026-12]]
- Not yet on any page: filed in the batch of 2026-12-17.
