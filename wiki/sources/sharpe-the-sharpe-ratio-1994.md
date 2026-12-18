---
type: source
title: "The Sharpe Ratio"
aliases: ["Sharpe 1994"]
kind: paper
authors: ["William F. Sharpe"]
publisher: "The Journal of Portfolio Management, Fall 1994; reprinted on the author's page at Stanford University"
published: 1994
url: https://web.stanford.edu/~wfsharpe/art/sr/sr.htm
drive_id:
raw: raw/articles/sharpe-the-sharpe-ratio-1994-raw.md
status: ingested
tier: 2
ingested: 2026-12-17
tags: [paper, sharpe-ratio, performance-measurement, risk, mean-variance, benchmarks, information-ratio]
created: 2026-12-17
updated: 2026-12-18
---

# The Sharpe Ratio

An article by William F. Sharpe of Stanford University in which he restates and widens the performance measure that carries his name. It is the published article, in the copy on the author's own page: the page is headed as reprinted from The Journal of Portfolio Management, Fall 1994, and opens with the notice that it "has been reprinted with permission from The Journal of Portfolio Management" (para. 1). About 6,000 words in 128 numbered paragraphs: the notice, 102 paragraphs of text (paras. 2–103), ten endnotes (paras. 104–113) and 15 references (paras. 114–128). Text captured on 2026-12-17 in [[sharpe-the-sharpe-ratio-1994-raw]]. The page's 38 images are not in the capture, and 36 of them are the article's equations; see Limits.

**Tier 2 because:** a journal article by the measure's own author, a recognized academic, reprinted by him. Its argument is algebra that a reader can check. It contains no data.

**Conflicts of interest:** he writes about the measure that bears his name, and the benchmark method he puts forward for judging funds, style analysis, is his own (para. 40). The article states no commercial tie. What the author did commercially is not in the capture.

**How to use it:** for the author's own definition of the ratio, the uses he intends for it and the limits he sets, so that a Sharpe ratio quoted elsewhere can be read against them. It tests nothing and does not say whether a past ratio predicts a future one. The mean and variance reasoning it builds on is on [[asset-allocation]].

## Summary

Sharpe restates the measure he introduced in 1966 and makes it more general. The ratio is built on a differential return, which is the return on a fund less the return on a benchmark. It divides the mean of that difference by its standard deviation. In the original version the benchmark is a riskless asset, so the difference is the fund's excess return. In later versions the benchmark is a passive portfolio with the same style as the fund. He defines a forward-looking version built from expected values and a historic one built from past returns, and says the article is about the first, because a decision needs a prediction. Whether past ratios predict future ones is left to other work (paras. 2, 4–6, 9–16, 38–39).

The centre of the argument is that a differential return is the result of a strategy that needs no money: hold the fund, and borrow or sell the benchmark short to pay for it. The size of such a strategy is arbitrary and the ratio does not change with it. So an investor can first decide how much risk to take with the strategy and then scale it to that risk. The expected return on the investor's assets is then tied directly to that risk times the ratio (paras. 41–46, 54–61). Three uses follow: choosing the one risky fund to hold beside a riskless asset, choosing one fund of a kind to add to existing holdings, and spreading risk across several strategies that are uncorrelated with one another and with the rest (paras. 63–98).

He is as plain about the limits. The ratio holds nothing about how a fund moves with the investor's other holdings, so the fund with the highest ratio is the right choice only when the candidates' correlations with those holdings are alike. Its value depends on the length of the period over which returns are measured. It does not apply to one investment's return taken alone, and unadjusted past ratios are a doubtful stand-in for forecasts (paras. 20, 28, 78, 99–102).

## Key claims

### What the ratio is

- Sharpe "introduced a measure for the performance of mutual funds" in a paper of 1966 and proposed the name reward-to-variability ratio. The measure caught on and the name did not. Other authors called it the Sharpe Index, the Sharpe Measure or the Sharpe Ratio (para. 2). The article uses the last name for the original measure and for more general versions (para. 3).
- It starts from a *differential return*: the return on a fund less the return on a benchmark portfolio or security in the same period (paras. 9, 17 and 39). The defining equation is an image and is not in the capture.
- The ratio is the mean of the differential return divided by its standard deviation (paras. 10 and 58).
- In the forward-looking version, "the ratio indicates the expected differential return per unit of risk associated with the differential return" (para. 11).
- **The original benchmark is a riskless security.** The differential return is then the fund's excess return over the riskless rate for one period (para. 38).
- **Later benchmarks have the fund's style.** The benchmark is a passive portfolio with factor loadings or an investment style like the fund's, and the difference is called an active return or a selection return (para. 39). In his own method, style analysis, the benchmark is a mix of asset class index funds: "The Sharpe Ratio of the selection return can then serve as a measure of the fund's performance over and above that due to its investment style." (para. 40).
- The ratio "takes into account both risk and return without reference to a market index". Measures built on a market index, such as Jensen's alpha and Treynor's ratio of average excess return to beta, are left to his earlier papers (para. 37).

### The forward-looking and the historic version

- He defines both, the *ex ante* and the *ex post* (para. 6). The first uses the expected value and the predicted standard deviation of the differential return in the coming period (paras. 9–10). The second uses the average and the standard deviation of the differential returns over a past run of periods (paras. 12–15).
- Of the historic version: "the ratio indicates the historic average differential return per unit of historic variability of the differential return" (para. 16).
- Performance measures are mostly computed from past data and justified by predicted relationships, on the assumption that "historic results have at least some predictive ability" (para. 4).
- That assumption comes in two strengths. Some uses need only the ranking to carry over: a fund with a higher past ratio will have a higher future one. Others need the future measure to be a constant, "typically less than 1.0", times the past one (para. 5).
- The article is about decisions and so about the forward-looking version. How historic ratios relate to unbiased forecasts, "if any", is "left for other expositions" (para. 6).
- His verdict in the summary: "the use of unadjusted historic (ex post) Sharpe Ratios as surrogates for unbiased predictions of ex ante ratios is subject to serious question" (para. 100).
- The historic ratio can be worked out in a spreadsheet: one column for the fund's returns, one for the benchmark's, a third for the differences, then the average of the third column divided by its standard deviation (paras. 17–18).
- He computes the standard deviation by treating the observations as a sample. Where the number of observations is the same for every fund, the version that divides by T rather than T-1 can be used instead, because the relative sizes of the ratios stay the same (para. 104).

### The link to the t-statistic

- The historic ratio is closely related to the t-statistic that measures the statistical significance of the mean differential return: "The t-statistic will equal the Sharpe Ratio times the square root of T (the number of returns used for the calculation)." (para. 19).
- For funds measured over the same number of observations, the ratios are therefore proportional to the t-statistics of the means (para. 19).
- With the 60 returns of his spreadsheet example, the t-statistic is about 7.7 times the ratio per period (this page's arithmetic, from paras. 17 and 19).

### It depends on the period and not on the scale

- "The Sharpe Ratio is not independent of the time period over which it is measured." That holds for both versions (para. 20).
- He works the simplest case, in which the return over several periods is the sum of one-period returns that are not serially correlated (para. 21). The equations that relate the one-period ratio to the ratio for several periods are images and are not in the capture (paras. 21–23).
- Practice is less simple. Returns over several periods are usually compounded, and differential returns may be serially correlated: "Even if the underlying process does not involve serial correlation, a specific ex post sample may." (para. 24).
- It is common to put figures for other periods on a yearly footing before computing the ratio. That gives "at least reasonably meaningful comparisons among strategies" (para. 25).
- His advice is to measure risk and return over "fairly short (e.g. monthly) periods" and then to annualize the results (para. 26).
- **Scale.** The percentage return of a zero-investment strategy depends on the notional value it is divided by, which is a more or less arbitrary choice (paras. 44–45). Changing it changes the mean and the standard deviation to the same degree, "leaving the Sharpe Ratio unaffected". He calls the ratio scale independent (para. 46).
- The ratio can even be computed with no notional value, from the mean and standard deviation of the final payoff (para. 111).

### The numbers in his examples

All are illustrations chosen by the author. None is a measured result.

| Example | Figures given | Result | Locator |
|---|---|---|---|
| A broad stock market index bought with borrowed money | Mean excess return 6% a year, standard deviation 15% | A ratio of 0.40 in annual terms | para. 27 |
| Fund X against fund Y, with a riskless rate of 3% | X: expected return 5%, standard deviation 10%. Y: 8% and 20% | Expected return over standard deviation: X 0.50, Y 0.40. Sharpe Ratio on excess return: X 0.20, Y 0.25 | para. 32 |
| The same two funds for an investor who wants a standard deviation of 10% | All in X, or half in Y and half in the riskless asset | Expected return 5.0% with X and 5.5% with Y | para. 33 |
| Fund XX against fund YY for an investor with $100 who wants a risk of 15% | XX: risk 10%, ratio 0.20. YY: risk 20%, ratio 0.25 | YY at a relative position of 0.75: $75 in the fund and $25 in the riskless asset | paras. 73–74 |
| One fund added to existing holdings | $100, of which $80 is already in bond and stock funds | $20 to split between cash and one risky fund; no result is computed | para. 76 |
| A spreadsheet | 60 differential returns in one column | Their average divided by their standard deviation | paras. 17–18 |
| A fund Y that borrows to hold fund X at 2 to 1 | Half the position, twice the standard deviation | The same risk position as holding X | para. 112 |

- He calls the stock market inputs "Typical estimates" for "a developed country" and names no country, period or source (para. 27).
- The figures agree with one another: 6 over 15 is 0.40, 2 over 10 is 0.20, 5 over 20 is 0.25, half of 8% plus half of 3% is 5.5%, and 0.75 times 20% is 15% (this page's arithmetic).

### The information ratio and other relatives

- The ratio has to be computed from a differential return, or more broadly from the return on a zero-investment strategy: "Otherwise it loses its raison d'etre." It is a special case of the general ratio of any mean to its standard deviation (para. 30).
- **Information ratio.** Authors associated with BARRA, a supplier of analytic tools and databases, use this term for the general ratio. Where it is defined on differential returns only, it "is thus equivalent to the measure that we call the Sharpe Ratio". Where it also covers the mean over the standard deviation of the return on a single fund or benchmark, that version "may in some instances lead to wrong decisions" (para. 31).
- **His proof by example.** By expected return over standard deviation, fund X beats fund Y. By the Sharpe Ratio on excess return, Y beats X (para. 32). An investor who wants the risk of X gets a higher expected return from Y mixed with the riskless asset (para. 33). So "the Sharpe Ratio provides the correct answer" (para. 34). The figures are in the table above.
- **The squared version.** Treynor and Black in 1973 gave the name Sharpe Ratio to the square of his measure (para. 35). That version has "the curious property that all values are positive", including those where the mean differential return is negative, so it obscures information about performance. He calls it the Sharpe Ratio squared (para. 36).
- Treynor and Black showed that with an optimal allocation the squared ratio of a portfolio equals the sum of the squared ratios of its components (para. 105).

### What it is for

- **A strategy that needs no money.** "Central to the usefulness of the Sharpe Ratio is the fact that a differential return represents the result of a zero-investment strategy." Such a strategy costs nothing now and pays a positive, negative or zero amount later. Holding the fund and selling the benchmark short to pay for it is one (para. 41).
- With a riskless benchmark, the strategy is a holding in the fund paid for by borrowing (para. 42). A swap, a forward contract and, approximately, a stock index future give a payoff of the same kind (para. 43).
- **Size it by risk.** The *risk position* is the strategy's notional value as a share of the investor's assets, multiplied by the strategy's standard deviation (paras. 48 and 54). He treats it as the decision: settle how much risk to take with the strategy, and the amounts of money follow (para. 55).
- He concludes that "the expected return on assets is related directly to the product of the risk position times the Sharpe Ratio of the strategy" (para. 61). The investor's total risk depends on the risk position and also on how the strategy correlates with the rest of the portfolio (para. 62).
- **Use 1: one risky fund beside a riskless asset.** Choose the level of risk, then reach it with the fund that has the highest Sharpe Ratio on excess return. "Correlation does not play a role since the remaining holdings are riskless." (para. 70). This is the case his papers of 1966 and 1975 analysed (para. 64). The investor then splits wealth between that fund and borrowing or lending (para. 75).
- **Use 2: one fund of a kind added to risky holdings.** The fund with the largest predicted ratio "may reasonably be chosen, if it can be assumed that all the funds in the set have similar correlations with the other holdings". If they do not, the differences in correlation have to be taken into account (para. 82). The summary says the same of choosing one fund to represent a market sector (para. 101).
- **Use 3: several uncorrelated strategies.** Where each strategy is uncorrelated with the existing investments and with the other strategies, "the risk levels of the strategies should be proportional to their Sharpe Ratios". A strategy with a predicted ratio of zero is ignored, one with a negative ratio is held short, and the overall scale is proportional to the investor's risk tolerance (paras. 83 and 97).
- That lack of correlation is an assumption, usually made for the part of a return that a factor model does not explain. He lists three such residuals: non-market returns, active returns and the selection returns of his style analysis (paras. 83–85). He credits the underlying result to Treynor and Black (para. 113).
- **Funds and the passive mix.** Where long and short positions can be taken in the asset classes, for example with financial futures, funds are in principle chosen on their selection returns alone and each is given selection risk in proportion to its ratio. The asset class exposures that result are then compared with the passive asset mix the investor wants (para. 98).
- His closing claim is modest: the ratio is "a convenient summary of two important aspects of any strategy involving the difference between the return of a fund and that of a relevant benchmark" (para. 103).

### The limits he states, and what it must not be used for

- **Mean and variance only.** The article rests on Markowitz's approach, in which the mean and standard deviation of one-period return are "sufficient statistics" for judging a portfolio. A comparison on those two leaves out other features of the distribution of returns that investors may care about (para. 7). Where those matter, other measures are needed, and he sets such cases aside (para. 8).
- **No correlations.** "Neither incorporates information about the correlation of a fund or strategy with other assets, liabilities, or previous realizations of its own return." The word *neither* refers to the two versions (para. 28).
- **So it cannot by itself pick the best addition to a risky portfolio.** In general the ratio "will not by itself provide sufficient information" to find the best combination of risk and return (para. 62). A fund with a smaller ratio and a low enough correlation with the investor's other assets can give a higher expected return for any level of overall risk; he calls this "entirely possible" (para. 78).
- He repeats it in the summary: "it is essential to remember that the Sharpe Ratio does not take correlations into account" (para. 102).
- **Not for one investment's return taken alone.** "The Sharpe Ratio does not cover cases in which only one investment return is involved." (para. 99).
- **Not raw history as a forecast.** See the verdict of para. 100 above.
- **A single number needs many assumptions.** Summarizing a prediction of performance in one number needs assumptions that are "at best, likely to hold only approximately" (para. 100).
- **Positions that cannot be taken.** If the positions his rules imply are infeasible or cost too much to trade, "the decision rules must be modified" (para. 101). He does not say how.
- **What he still claims for it.** "there is much to recommend a measure that at least takes into account both risk and expected return over any alternative that focuses only on the latter" (para. 100). And: "Properly used, it can improve the process of managing investments." (para. 103).

## Evidence and method

An analytical article. It derives its results by algebra from a model of the investor and shows no data, no sample, no period and no country.

- **Framework.** Markowitz's mean and variance approach, for returns over one period (para. 7).
- **Derivation.** It writes the investor's return, expected return and risk after a zero-investment strategy is added, in terms of the strategy's size relative to the investor's assets and its correlation with the existing investment (paras. 48–62). For several uncorrelated strategies it maximizes what he calls a standard risk-adjusted expected return, in which the investor's risk tolerance sets the trade between variance and expected return (paras. 92–96). The equations themselves are images.
- **One exhibit**, also an image. The text describes it: two strategies X and Y that cannot both be chosen are drawn as points, each scaled to the wanted risk position, and X gives the higher mean return. He adds that the slope of the line in the exhibit is the Sharpe Ratio; the line itself is only in the image (paras. 71–72).
- **Why a differential return can be had in practice.** A forward contract's return stays close to the excess return on the underlying asset because of arbitrage, within the bounds of transactions costs (paras. 43 and 108). Futures differ from forwards in dividends, daily settlement and margin (para. 109).
- **Numbers.** Every figure is an illustration; see the table under Key claims.
- **Sources.** Fifteen references, among them his papers of 1966, 1975 and 1992 (paras. 124–126) and Treynor and Black's of 1973 (para. 128). He notes that choosing the highest ratio beside a riskless asset is the counterpart of Tobin's separation theorem of 1958 (para. 107).

## Limits and open questions
- **No test.** The article does not show that funds with high past ratios go on to have high ratios, or that choosing by the ratio has paid. It leaves that question out in so many words (para. 6).
- **Equations and exhibit missing from the capture.** All 36 numbered equations and the one exhibit are images. What this page says about the definitions comes from the running text. Three things could not be read and are not reconstructed here: how the ratio for one period relates to the ratio for several (paras. 21–23), how total risk depends on the risk position and the correlation (paras. 52–57), and the formula for the best risk position in each uncorrelated strategy (para. 96). The capture gives the address of each image.
- **Other marks of the capture.** Symbols with bars and subscripts are flattened into plain text. A link in para. 85 is broken and leaves stray markup around the mark for endnote 10. The copyright sign in para. 1 is unreadable. The capture's header finds no author and no date in the page data; both come from the page's own headings, which the capture does not number.
- **Borrowing and short selling are taken as available.** The uses rest on positions paid for by borrowing at the riskless rate or by selling the benchmark short (paras. 41–42 and 74). He allows that such positions may be infeasible or too costly and goes no further (para. 101). Taxes are not mentioned.
- **Illustrative inputs.** The 6% and 15% for the stock market have no source, country or period (para. 27). The article is from 1994, and the Morningstar and BARRA publications it cites are of 1992 and 1993 (paras. 114 and 120).
- **Country.** The argument assumes no country. The examples are in dollars. Nothing in the article bears on Switzerland.
- **Risk means variability here.** Risk is the standard deviation of the differential return throughout (paras. 10–11). Cases in which mean and variance do not suffice are outside the article (para. 8).

## Feeds into

- Concepts: [[backtesting-pitfalls]], [[market-efficiency-and-return-predictability]], [[sharpe-ratio]]
- Analyses: [[source-suggestions-2026-12]]
- Not yet on any page: filed in the batch of 2026-12-17.
