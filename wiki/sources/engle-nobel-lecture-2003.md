---
type: source
title: "Risk and Volatility: Econometric Models and Financial Practice"
aliases: ["Engle lecture 2003"]
kind: paper
authors: ["Robert F. Engle III"]
publisher: "The Nobel Foundation"
published: 2003-12-08
url: https://www.nobelprize.org/uploads/2018/06/engle-lecture.pdf
drive_id: 1aLwOCA9_HGGW-IHmLN56D_lg6HUoSSJl
raw: raw/papers/engle-nobel-lecture-2003-raw.md
status: ingested
tier: 2
ingested: 2026-12-17
tags: [paper, lecture, volatility, risk, arch-garch, value-at-risk, options, implied-volatility, volatility-skew, correlation, united-states]
created: 2026-12-17
updated: 2026-12-18
---

# Risk and Volatility: Econometric Models and Financial Practice

The lecture of Robert F. Engle III of New York University's Department of Finance, headed "Nobel Lecture, December 8, 2003" (p. 1). He shared the prize with Clive Granger (p. 2). The file has 24 pages: about 22 of text with thirteen figures and two tables, and a reference list (pp. 23–24). It does not call itself a draft or a final version. It is typeset, with the printed page numbers 326 to 349 and no running head, and its first footnote calls it a paper that grew out of earlier talks (p. 1). Text captured on 2026-12-17 in [[engle-nobel-lecture-2003-raw]].

**Tier 2 because:** it is a prize lecture in which the inventor of the ARCH model gives his own account of his field: argument and review, with a worked example on data that he computed for the talk. It is not a refereed study and not a new test.

**Conflicts of interest:** none known; the lecture states no tie to any firm. It names the software the example was computed in, EViews 4.1 (p. 8), and two commercial risk systems, Riskmetrics and BARRA, as examples (p. 16), and states no relationship with any of them. He is judging his own work: ARCH is his model, GARCH is his student's, and the two newer models he puts forward at the end are his own (pp. 3–4, 22).

**How to use it:** for what volatility is, why it has to be estimated, what a GARCH model does and what value at risk means, from the man who built the model, with one worked example on the S&P 500 from 1963 to November 2003. It cannot support a forecast, a claim that these models earn anything, or any statement about markets after 2003. It bears on [[options]], [[volatility-funds]], [[position-sizing]], [[asset-allocation]] and [[market-efficiency-and-return-predictability]].

## Summary

Engle starts from the trade of risk against reward. The theories that earned earlier prizes, portfolio selection, the capital asset pricing model and option pricing, all need one number for risk: the variance of returns, or its square root, the volatility. That number cannot be observed. It changes over time, and the usual estimate, the standard deviation of returns over some recent stretch, gives a different answer for every length of stretch. His ARCH model, and the GARCH model that followed, replace the fixed stretch with a weighted average of past squared returns, in which recent days count for more and the weights are estimated from the data. The result is an estimate of volatility for every day and a forecast for any horizon.

He says the models suit asset returns because of three features: the direction of returns is almost unpredictable, extreme days are far more common than a bell curve allows, and calm and turbulent days come in runs. A fourth is that falls raise volatility more than rises. He shows all four on daily S&P 500 data from 1963 to November 2003. The index's volatility averaged 15% a year. In the fitted model a fall has more than three times the effect of an equal rise on later variance, and the model's volatility was highest at the crash of October 1987 and low in November 2003.

Two uses follow. The first is value at risk, the loss that should be exceeded on only one day in a hundred. For 24 November 2003 he puts it at 1.77% of the portfolio for one day if returns are normal and 2% using the returns as they are. For ten days it is 5.6% by the industry's rule of thumb and 6.5% once the asymmetry and the fat tails are simulated. The second use is option pricing. Put prices simulated from his model show the pattern that traders call the skew, in which protection against large falls is dear. Market prices show the same pattern and a steeper one than the model gives. He ends with what is unsolved: volatility within the day, and the correlations among many assets.

## Key claims

### What volatility is, and why it has to be estimated

- Volatility is the square root of the variance of an asset's returns. Variance is the measure of risk in the portfolio theory of Markowitz and Tobin, in the capital asset pricing model and in option pricing (pp. 1–2).
- Practitioners who put those theories to work "immediately recognized that the volatilities were changing over time" (p. 2).
- Historical volatility is the standard deviation of returns over a recent period. It "was and remains widely used" (p. 2). Its weakness is the choice of period: too long and it says little about today, too short and it is "very noisy" (p. 2).
- Risk is the volatility of a period still to come, so a forecast is needed. The forecast for the next week may differ from the forecast for a year or a decade (p. 2).
- Volatility is never seen directly. His model's weights could be estimated "even though the true volatility was never observed" (p. 3).
- On the S&P 500 he compares windows of five days, one year and five years and gets three very different series. His verdict: "Without any true measure of volatility, it is difficult to pick from these candidates" (p. 12).

### What an ARCH or GARCH model does

- **ARCH.** The forecast of variance is a weighted average of past squared forecast errors, with more weight on recent ones. The weights are those that would have brought past forecasts closest to the variance of the next return (p. 3). He calls it "a simple generalization of the sample variance" (p. 3).
- He devised it in 1979 to test Milton Friedman's conjecture that uncertainty about inflation causes recessions. On British and American inflation it found uncertainty that changed over time and no link to the business cycle (pp. 2–3).
- **GARCH** is Tim Bollerslev's extension of 1986, "today the most widely used model" (p. 4). In its simplest form the forecast variance is a weighted average of three things: the long-run average variance, the forecast made the day before, and the newest information, which is the square of the latest return (pp. 4, 12).
- The three weights set how fast the forecast moves with news and how fast it drifts back to the long-run average (p. 4).
- **Asymmetric versions** let a fall count for more than a rise. He names Dan Nelson's EGARCH and uses a model called GJR-GARCH or TARCH in his example (pp. 4, 12–13).
- The simplest GARCH model is "the workhorse of financial applications" (p. 5). He says it describes the volatility of US shares, of shares in most developed and emerging markets, of share indices, exchange rates, bonds and commodities, and that a slightly better model can often be found. He shows data for one US index only (p. 5).
- Stochastic volatility models are a related family, close to GARCH and harder to estimate (p. 4).

### The stylised facts of asset returns

- He lists three: "Returns are almost unpredictable, they have surprisingly large numbers of extreme values and both the extremes and quiet periods are clustered in time" (p. 5). The usual labels are unpredictability, fat tails and volatility clustering (p. 5).
- **Clustering.** "When volatility is high, it is likely to remain high, and when it is low it is likely to remain low" (p. 5). The runs end: the forecast is sure to return in time to less extreme levels (p. 5).
- **Fat tails follow partly from clustering.** A model with changing volatility produces more extreme values than a normal distribution with constant volatility would (p. 5).
- **Asymmetry.** "Large price declines forecast greater volatility than similarly large price increases" (p. 4). In his S&P 500 charts, "Volatility tends to be higher in bear markets" (p. 9).
- The asymmetry is strong for share indices, weaker for single shares and absent for currencies (p. 21).

### Why volatility clusters

- Prices change when news changes what an asset's future payments are expected to be. "Volatility clustering is simply clustering of information arrivals" (p. 5).
- He describes three time scales. The same news moves prices more in a recession than in a boom, which gives cycles of several years or longer. Wars, economic distress, elections and central bank meetings bring spells of news that last weeks or months. After any one announcement, traders watch each other to find the new price, which takes a few days or a few minutes (pp. 5–6).
- The past squared returns in the model are aids to forecasting and are best not read as causes (p. 7).
- A study of announcements and exchange-rate volatility shows how hard it is to find much explanatory power in them. Other studies find that volatility passes from one market to another: from shares to bonds, and from markets that close earlier to those that close later (pp. 7–8).
- Within the day, volatility is higher when trades come in clusters. A large or medium-sized buyer raises the price, partly because others take the order as a sign that the buyer knows something. He calls this price impact, a central part of liquidity risk and a concern for any trader whose own orders would move the price (p. 22).

### Volatility and expected return

- In theory a rise in volatility makes investors sell, the price falls, and the expected return rises by enough to pay for the added risk: "In equilibrium, high volatility should correspond to high expected returns" (p. 6).
- The evidence "has been mixed" (p. 7). One study of his found a positive and significant link. Others found a link that varies over time and may be negative (p. 7).
- A study by French, Schwert and Stambaugh showed that an unexpected rise in volatility lowers asset prices (p. 7).
- He holds that the unstable results do not disprove the trade-off, because there is more than one risky asset and the price of risk is not constant (p. 7).

### The worked example: the S&P 500 from 1963 to November 2003

- **Data.** Daily levels of the S&P 500 from 3 January 1963 to 21 November 2003, which give 10,667 daily returns. A return is the logarithm of today's price over yesterday's. Dividends are left out (pp. 8–9, 13).
- **Prices.** The index stood at 63 at the start of 1963 and at 1,035 at the end. One dollar became $16 before dividends, or $24 if sold on 24 March 2000 (p. 9).
- **The returns**, from Table I as read in the PDF (p. 10), with his conversion to yearly volatility (p. 11):

| | Full sample, 1963 to November 2003 | Since 1990 |
|---|---|---|
| Mean daily return | .0003 | .0003 |
| Standard deviation of daily returns | .0094 | .0104 |
| The same as volatility per year | 15% | 17% |
| Skewness | −1.44 | −.10 |
| Kurtosis (3 for a normal distribution) | 41.45 | 6.78 |

- The mean is 0.03% per trading day, which he gives as about 7.8% a year (p. 10).
- **Fat tails.** A kurtosis of 6.8 since 1990 and 41 for the full sample, against 3 for a normal distribution, is "strong evidence that extremes are more substantial than would be expected from a normal random variable" (p. 11).
- **Unpredictability and clustering**, on the data since 1990. Almost none of the correlations of a day's return with earlier days' returns is statistically significant. Every one of the correlations between squared returns is significant, and all are positive. His threshold for significance is .033 (p. 11). In his Figure 6 the second set falls from about 0.2 at the shortest lag to roughly 0.05 to 0.1 at the longest shown, and the lags are not labelled (this page's reading of the figure, p. 12).
- **Three windows, three answers.** The five-year window is slow to come down after the 1987 crash and slow to show the rise in volatility of 1998 to 2000. The five-day window shows detail that may be noise (p. 12).
- **The simple GARCH model.** Its weights are .004 on the long-run variance, .941 on the previous day's forecast and .055 on the latest squared return (p. 12).
- The weight on the long-run variance looks negligible and is not. In forecasts many days ahead "the long run variance eventually dominates" (p. 12).
- **The asymmetric model.** Its weights are .002 on the long-run average, .931 on the previous forecast, .029 on news of either sign and .038 on bad news (p. 13).
- He reads the result this way: "negative returns in this model have more than 3 times the effect of positive returns on future variances" (p. 13). The coefficients in Table II are 0.028575 on any squared return and a further 0.076169 when the return was negative, a ratio of 3.7 to 1 (this page's arithmetic). The asymmetry term has a t-statistic of almost 20 (p. 13).
- **How well the model's bands hold.** A band of three model standard deviations either side of zero should miss the next day's return on 29 days out of the more than 10,000 if returns were normal. It missed on 75 (p. 14).

### What the model said at particular times

- **October 1987.** The crash "dwarfs all other returns" (p. 9). The model's volatility reaches its highest value of the whole sample there, above 1.2 on the scale of his Figure 8, against values mostly between 0.1 and 0.4 elsewhere (this page's reading of the figure, p. 14; the lecture does not state the unit, which appears to be volatility per year).
- **The middle of the 1990s** was a time of record low volatility and steadily rising prices. People asked whether a "new era of low volatility" had begun, and "History shows that we didn't" (p. 10).
- **From 1998** volatility rose while share prices were still climbing, reached very high levels, and stayed high as the market turned down (p. 10). This is a case of volatility rising in a rising market, beside his general statement that it is higher when prices fall (this page's reading).
- **Late 2003.** Volatility fell substantially only at the end of the sample, after the official end of the Iraq war (p. 10).
- **24 November 2003.** The model's forecast of the standard deviation of that day's return is .0076 (p. 16). That is about 12% a year, below the 15% of the full sample (this page's arithmetic). He calls volatility "relatively low in November" and the model forecasts a rise to .0077 over ten days (p. 17).

### Implied volatility and the VIX

- The value of a traded option depends on the volatility of the asset beneath it. A suitably built portfolio of options with different strike prices measures the option market's estimate of future volatility. The CBOE computes this for options on the S&P 500 and reports it as the VIX (p. 14).
- The VIX rests on two assumptions: that prices move without jumps, and that investors demand no premium for bearing changes in volatility (p. 14).
- The VIX looks one month ahead, so he forecasts his model one month ahead to compare. "The general pattern is quite similar, although the TARCH is a little lower than the VIX" (p. 14). The comparison is a chart for 1990 to 2003 and no figure is given for the gap. Both lines move between a little under 0.1 and about 0.45 (this page's reading of the figure, p. 16).
- He gives two reasons for the gap. First, the pricing relation behind the comparison allows for no premium on volatility risk and for no fat tails. Both raise option prices, so implied volatility comes out too high. Second, the model sees only past returns: "They do not use information on earnings, wars, elections, etc." (p. 15).
- He concludes that "the volatility forecasts by traders should be generally superior" (p. 15).

### Value at risk

- Value at risk, or VaR, is the standard daily measure of risk in banks and financial firms, reported to the chief executive and in some form to the regulator (p. 15).
- **What it means.** If the one-day 99% VaR of a trading desk is $50,000, the risk officer is saying that losses will be greater than that on one day in a hundred, which is about 2.5 days a year (p. 16).
- **What it leaves out.** "It is however, just one quantile of the predictive distribution and therefore it has limited information on the probabilities of loss" (p. 16). It says nothing about how large the loss is on the days it is exceeded (this page's reading).
- A ten-day VaR is the more common standard among regulators. It assumes the portfolio is left unchanged for ten days, "which may be counterfactual" (p. 16).
- **His figures** for a portfolio that copies the S&P 500, for 24 November 2003, when the forecast standard deviation for one day was .0076 (p. 16):

| Horizon | How the 1% loss is found | Multiple of the one-day standard deviation | VaR as a share of the portfolio | Locator |
|---|---|---|---|---|
| 1 day | A normal distribution | 2.33 | 1.77% | p. 17 |
| 1 day | The actual 1% point of returns divided by the model's volatility | 2.65 | 2% | p. 17 |
| 10 days | The one-day figure times the square root of 10, with a normal distribution | 7.36 | 5.6% | p. 17 |
| 10 days | The asymmetric model simulated 10,000 times with normal shocks | 7.89 | not stated | p. 18 |
| 10 days | The same with shocks drawn from the model's own past | 8.52 | 6.5% | p. 18 |

- The one-day figure in words: an investor could be 99% sure of not losing more than 1.77% of the portfolio on 24 November. The market rose that day (p. 17).
- "The assumption of normality is highly questionable" (p. 17). Even after each return is divided by the model's volatility for its day, the kurtosis is 6.5: far below 41 and still well above 3 (p. 17).
- The square-root rule is "the conventional solution in industry practice" (p. 17). He says it misses two things. One is whether volatility now is below or above its long-run level, which mattered little on that date. The other is the asymmetry (p. 17).
- **Why the asymmetry matters over several days.** A fall on the first day raises volatility for the days after, and a rise lowers it. So the return over several days is skewed even if each day's return is symmetric, and "the bad outcome is far worse than if the variance had been constant" (p. 17). He says the effect "has not been widely recognized" (p. 17).
- The fourth row comes to 6.0% of the portfolio, and the simulated 6.5% is about 16% above the conventional 5.6% (this page's arithmetic).

### Options: the price of protection, and the skew

- A put option is the right to sell an asset at a set price, the strike price, at a set date. Someone who holds the asset and a put is sure of at least the strike price, so a put works as insurance (pp. 19–20). What that insurance costs depends on the variance of the asset's returns (p. 2).
- The usual practice fits a pricing model to the market prices of options. He says that cannot measure the risk of an option position, find the best hedge, or tell whether an option is cheap or dear (pp. 18–19).
- **His example** prices puts on the S&P 500 with ten trading days to run from the behaviour of the index itself: 10,000 simulated ten-day paths of the asymmetric model, an index level set at 1,000, and an interest rate of zero. The fair price is the average payoff (pp. 19–20).

| Strike price, with the index at 1,000 | Model price of the ten-day put | Locator |
|---|---|---|
| 65 points below the index, the ten-day VaR | around $2 | p. 21 |
| 990 | $11 | p. 20 |
| 1,000 | $15 | p. 20 |
| 1,010 | $21 | p. 21 |

- On these figures, insuring the portfolio at its current value for ten trading days costs 1.5% of that value (this page's arithmetic).
- **The skew.** Turned back into implied volatilities, the model's prices give a higher volatility for puts with strikes below the index than for puts at the index, and lower still for strikes above it. Under the Black-Scholes model all would be equal (p. 21). In his Figure 13 the implied volatility falls from about 0.166 at the lowest strike shown, near 950, to about 0.145 at the highest, near 1,050 (this page's reading of the figure, p. 20).
- Traders know this downward slope as the "volatility skew" (p. 21). It is "very pronounced for index options, less so for individual equity options, and virtually non-existent for currencies" (p. 21). For currencies the pattern is called a smile (p. 21).
- He traces the skew to the asymmetry. It corresponds to a skewed distribution of the index, and it is a consequence of a model in which falls raise volatility (p. 21).
- **Do market prices agree with the model?** In direction, yes. The skew in market prices is "strong confirmation of asymmetric volatility models" (p. 21).
- In size, no. "The actual options skew is generally somewhat steeper than that generated by asymmetric ARCH models" (p. 21).
- His explanation: there is growing evidence that investors "are particularly worried about big losses and are willing to pay extra premiums to avoid them" (p. 21). That puts in doubt the simple adjustment for risk used in his simulation (p. 21).
- The comparison with the VIX points the same way: implied volatility stood a little above the model's forecast (pp. 14–15).

### Short-run and long-run risk

- Risk depends on the horizon. A forecast of volatility for the next week need not equal the forecast for a year or a decade, and historical volatility cannot tell them apart (p. 2).
- Over a day, almost everything comes from the latest estimate. In the example the previous day's forecast has a weight of .941, the latest return .055 and the long-run average .004 (p. 12).
- Over long horizons the order reverses. Recent news fades and the long-run average dominates the forecast (p. 12). Periods of high and of low volatility are both temporary (p. 5).
- Over several days, risk is not one-day risk times the square root of the number of days. It also depends on whether volatility starts below or above its long-run level and on the asymmetry (p. 17).
- He promises to show forecasts of risk "over a long horizon" (p. 2). The longest horizons he works through are ten trading days and the one month of the VIX comparison (this page's reading; pp. 14, 17–18).

### Correlations between assets

- The risk of a whole firm is less than the sum of the risks of its parts, because the parts are not perfectly correlated (p. 15).
- A VaR for a firm needs the volatilities and the correlations of everything it holds. In practice assets are tied to a smaller set of risk factors: one commercial system he names used about 400. A diversified portfolio of US shares has its risk set mainly by the market index (p. 16).
- The lecture models one asset. For many assets at once, "the best method to do this has not yet been discovered" (p. 22). Few published models covered more than five assets (p. 22).
- The most successful model for many assets, Bollerslev's of 1990, assumes that correlations stay constant while volatilities move (p. 22).
- His own model of 2002 lets correlations change, using few extra parameters. He reports systems of up to 100 assets modelled "with good results" (p. 23). He calls this research preliminary (p. 23).
- "Applications to risk management and asset allocation follow immediately" (p. 23). He shows no correlation data.

### The limits he states

- True volatility cannot be observed, so there is no true series to judge an estimate against (pp. 3, 12).
- Returns are not normal, even after the model has accounted for changing volatility (pp. 14, 17).
- The basic models use only past returns. He expects traders, who know more, to forecast volatility better (p. 15).
- VaR is one point of the distribution of losses, and a multi-day VaR assumes that the portfolio is left unchanged (p. 16).
- The evidence that higher volatility brings higher expected returns is mixed (p. 7).
- The adjustment for risk in his option example may not be enough, as he says himself, and real skews are steeper than the model's (pp. 20–21).
- GARCH is "a very good starting point" and not the last word: a better model can often be found (p. 5).
- Volatility within the day and the correlations among many assets were open problems in 2003 (pp. 21–22).

## Evidence and method

- **A lecture.** Argument, the history of the models and one worked example. Other studies are cited by name without their figures.
- **Data.** The S&P 500 index, daily, 3 January 1963 to 21 November 2003, 10,667 returns (p. 13). Figures 1 to 4 plot the index and its daily returns for the whole period and three parts of it (pp. 7–10). The largest daily fall, in October 1987, is below −0.2 on the scale of Figure 1 (this page's reading of the figure, p. 7).
- **Software.** "All the statistics and graphs are computed in EViews™ 4.1" (p. 8). Table II is a program printout dated 24 November 2003 (p. 13).
- **The sub-sample since 1990** is used for Table I's second column, the quantile plot, the autocorrelations and the comparison with the VIX (pp. 10–12, 16).
- **The fitted model**, from Table II as read in the PDF (p. 13). It is estimated by maximum likelihood on the whole sample.

| Term | Coefficient | z-statistic |
|---|---|---|
| Mean daily return | 0.000301 | 4.51 |
| Variance: constant | 4.55E-07 | 8.98 |
| Variance: latest squared return | 0.028575 | 8.60 |
| Variance: latest squared return if negative | 0.076169 | 19.93 |
| Variance: previous forecast | 0.930752 | 414.47 |

- **Everything is in-sample but one day.** The bands and the count of 75 misses come from a model fitted to the same data. The only forecast for a day after the sample is the one for 24 November 2003 (this page's reading; pp. 14, 16).
- **The long-run level is not stated.** The lecture does not say what volatility the model returns to in the long run. Dividing the constant in Table II by the long-run weight gives a daily variance of about 0.000176, which is a volatility of about 21% a year and well above the sample's 15%. The result moves a great deal with the third decimal of the coefficients (this page's arithmetic).
- **The VaR simulations.** Ten-day paths of the model, 10,000 of them. One run draws normal shocks. The other draws from the model's own standardised returns, so the day of the 1987 crash can appear in a path once, twice or not at all (p. 18). A footnote says the simulation was started at the unconditional variance, which is the long-run level, and with a mean of zero, to isolate the effect of adding up days (p. 18).
- **The option prices.** The same simulation with drawn shocks. The index starts at 1,000, the interest rate is zero, and each put is worth its average payoff over the 10,000 paths (p. 20). Implied volatilities are then computed from those prices (p. 21).
- **The VIX comparison** is one chart for 1990 to 2003, with the VIX adjusted to a year of 252 trading days (pp. 14, 16).
- **This page's check of his arithmetic.** With a standard deviation of .0076, the multiples 2.33, 2.65, 7.36 and 8.52 give 1.77%, 2.0%, 5.6% and 6.5%, as he reports. The yearly volatilities of 15% and 17% are consistent with .0094 and .0104 times the square root of 252 or of 260 trading days. He does not show the conversion.
- **Robustness.** None beyond the comparison of normal and drawn shocks. No margin of error is given for any VaR or put price.

## Limits and open questions
- **An illustration, not a test.** One index, one country and one fitted model. The lecture does not score the model's forecasts against later returns, against historical volatility or against the VIX. It cites a paper by Andersen and Bollerslev on measuring the performance of daily volatility models, whose title says that standard models forecast accurately, and gives none of its results (pp. 21, 23).
- **It forecasts the size of moves, not their direction.** Unpredictable returns are one of its starting facts (p. 5). Nothing in it is a way to forecast prices (this page's reading).
- **Dated.** December 2003, on data to 21 November 2003. Volatility was low then by his own account (p. 17). Every VaR and put price is for that day's level and would differ on another day.
- **The put prices cannot be checked from the lecture.** It says the option simulation runs "from the end of the sample period" and works as in the section on VaR (p. 20). The footnote there says the VaR simulation was started at the unconditional variance, while the text says it started from the values of 21 November (p. 18). Which starting volatility lies behind the put prices is therefore unclear. They are illustrations and not prices quoted in a market.
- **Before dividends, interest, costs and taxes.** The index leaves out dividends (p. 9). The option example sets the interest rate to zero (p. 20). It includes no cost of trading or hedging, which he says such models could include (p. 19).
- **The yearly mean return.** His 7.8% a year equals 0.03% times 260 trading days. The index levels he gives, 63 and 1,035, work out to about 7.1% a year compounded over the 40.9 years (this page's arithmetic). Neither includes dividends.
- **The full-sample figures include the crash of October 1987** and the figures since 1990 do not. Skewness is −1.44 for the full sample and −.10 since 1990, and kurtosis 41.45 against 6.78 (p. 10). How much of the difference comes from that one event is not shown.
- **Written for institutions.** VaR appears as the daily report of banks to their chief executives and regulators (p. 15). The lecture says nothing about private investors.
- **The United States only.** He asserts that the model fits most markets and shows none but the S&P 500 (p. 5). Nothing bears on Switzerland.
- **Small slips.** Table I heads its second column *since 1990* and the text calls it the nineties (pp. 10–11). The text cites a paper by Nelson of 1992 that is not in the reference list (pp. 4, 23–24).
- **Extraction.** The thirteen figures are not in the capture. Tables I and II come out as loose numbers, and the Greek letters in two footnotes are lost. Every number above was read in the PDF. Values read off charts are approximate and are marked as this page's reading.

## Feeds into

- Concepts: [[market-efficiency-and-return-predictability]], [[options]], [[time-in-the-market]], [[volatility]], [[volatility-funds]]
- Analyses: [[source-suggestions-2026-12]]
- Not yet on any page: filed in the batch of 2026-12-17.
