---
type: concept
title: Sharpe ratio
aliases: ["Sharpe Ratio"]
tags: [risk, performance-measurement, funds, systematic]
created: 2026-12-17
updated: 2026-12-25
---

# Sharpe ratio

The Sharpe ratio is the average of a differential return, a fund's or a strategy's return less a benchmark's, divided by the standard deviation of that difference ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], paras. 10 and 58). It is one way of setting a return against the risk taken to earn it. The wiki has it from one source: the article of 1994 by William Sharpe, after whom it is named. That article is algebra with illustrative numbers and has no data and no test (tier 2).

## How it works

- **The benchmark.** At first it was a riskless security. Later Sharpe widened it to a passive portfolio with the same style as the fund ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], paras. 38–39).
- **A worked figure.** An average return of 6% a year above the riskless rate, with a standard deviation of 15%, gives a ratio of 0.40. Sharpe offers that as a picture of the stock market and names no country, period or source ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 27).
- **Size does not change it.** The ratio is the same whatever the scale of the position ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 46). The article assumes that the investor can borrow and sell short ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], paras. 41–42).
- **The period does.** "The Sharpe Ratio is not independent of the time period over which it is measured" ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 20). He advises measuring over short periods such as months and then annualizing ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], paras. 25–26).
- **Its tie to significance.** The historic ratio times the square root of the number of returns equals the t-statistic of the average differential return ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 19). See [[backtesting-pitfalls]].
- **In a lecture.** Shiller defines it as "the average return on the portfolio minus the risk-free rate, divided by the standard deviation of the portfolio" ([[yale-shiller-portfolio-diversification-2011|Shiller diversification lecture 2011]], 1:15:32), and gives its use: to check a manager who advertises high returns that were earned by borrowing ([[yale-shiller-portfolio-diversification-2011|Shiller diversification lecture 2011]], 1:16:06).

## Evidence

None. The source shows no fund's ratio and tests nothing. On the ratio as a forecast Sharpe is cautious himself: using unadjusted historic ratios as predictions "is subject to serious question" ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 100).

## Criticisms and limits

- **It ignores how holdings move together.** "it is essential to remember that the Sharpe Ratio does not take correlations into account" ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 102). A fund with a lower ratio and a lower correlation with the investor's other holdings can be the better addition ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 78). When one fund of a kind is added, the one with the highest predicted ratio "may reasonably be chosen, if it can be assumed that all the funds in the set have similar correlations with the other holdings" ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 82).
- **It needs two returns.** "The Sharpe Ratio does not cover cases in which only one investment return is involved" ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 99). A fund's own average return over its own standard deviation, one meaning of *information ratio*, "may in some instances lead to wrong decisions" ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 31). In his example fund X, with 5% expected and a standard deviation of 10%, beats fund Y, with 8% and 20%, on that measure by 0.50 to 0.40. With a riskless rate of 3% it loses on the Sharpe ratio by 0.20 to 0.25 ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 32).
- **Risk here is variability.** Buffett rejects that meaning of risk ([[berkshire-letter-1993|Buffett letter 1993]], para. 84). The ratio uses no market index ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 37), so his objection to beta does not reach it, and his objection to volatility as the measure does (this page's reading). The dispute is on [[asset-allocation]].
- **The author's stake.** He writes about the measure that carries his name, and the article recommends his own method of sorting funds by style ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 40).
- **Not read.** The article's equations and its one exhibit are images and are not in the capture. The formula for several periods ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], paras. 21–23) was not read.
- **It can be raised without skill.** A manager judged by the ratio can lift it by selling both tails of the return distribution, through options sold far from the current price; Shiller credits a paper by Goetzmann and co-authors ([[yale-shiller-efficient-markets-2011|Shiller efficient markets lecture 2011]], 07:56, 08:27). His example, told from memory: an art museum lost almost all of $43 million in 2001 in a hedge fund that worked this way ([[yale-shiller-efficient-markets-2011|Shiller efficient markets lecture 2011]], 09:00, 09:39). The paper itself is not in the wiki.
- **The best of many is inflated.** A ratio picked as the best of many backtests overstates what to expect; two researchers propose adjustments that need the number of tests. See [[backtesting-pitfalls]].
- **It rewards hidden tail risk.** López de Prado says that judging managers by the ratio rewards negative skewness and positive excess kurtosis, that is, small steady gains with rare large losses ([[lopez-de-prado-seven-reasons-ml-funds-fail|López de Prado talk]], 55:44–56:14). It is the same weakness Shiller describes above.
- **Borrowing leaves it unchanged.** In an MIT lecture, borrowing to hold twice as much of an asset doubles the standard deviation and leaves the ratio where it was ([[mit-18s096-portfolio-management|MIT portfolio management lecture 2013]], 58:23, 1:02:15).

## In practice

- **Several strategies at once.** Among strategies that are uncorrelated with each other and with the rest of the portfolio, Sharpe's rule is to take risk in each in proportion to its ratio. A ratio of zero is left out and a negative one is held short ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 97).
- **What a reported ratio should come with** (this page's reading of paras. 19, 20 and 38–39): the benchmark, the length of each return period, and the number of returns.

## Gaps

- Any study of how well past ratios forecast later ones, and the ratios of real funds or indices.
- The papers behind the two talks on how testing many strategies inflates the best ratio found (Harvey's haircut and López de Prado's deflated ratio). The talks are on [[backtesting-pitfalls]].
- Measures that count only losses. Markowitz calls one more plausible than variance ([[markowitz-nobel-lecture-1990|Markowitz lecture 1990]], p. 8).

## Related

- [[asset-allocation]]
- [[backtesting-pitfalls]]
- [[market-efficiency-and-return-predictability]]
- [[index-funds]]
- [[sharpe-arithmetic-of-active-management-1991]]
