---
type: concept
title: Factor premia
aliases: ["factors", "factor investing", "style premia", "smart beta", "value factor", "momentum factor", "size factor", "quality factor"]
tags: [quant, systematic, value, momentum, evidence]
created: 2026-12-25
updated: 2026-12-25
---

# Factor premia

A factor premium is the average return of a portfolio that buys shares with some measurable trait and sells short shares with the opposite trait: cheap against dear (value), recent winners against recent losers (momentum), small against large (size), profitable and stable against the rest (quality). This page gives the sizes the wiki's sources report, almost all for US shares before costs, and what limits them. Whether a premium is pay for risk or a mistake by investors is on [[market-efficiency-and-return-predictability]].

Most of the figures come from two journal articles by principals of the asset manager AQR (tier 2 for their own calculations on a public data library; what they say about costs, taxes and other countries is second-hand and mostly their own unpublished work). The firm sells funds built on these factors, and the articles are written as replies to critics.

## How it works

- **How a factor is built.** Shares are sorted by the trait, and the factor's return is the return of the top group minus that of the bottom group. Half the weight in the standard series sits in small companies.
- **Momentum is not trend following.** Momentum ranks shares against each other over the same months; trend following looks at one market's own price change. "Momentum is sometimes confused with trend following—though related, they are not the same." ([[asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014|Asness et al. 2014]], p. 16). The trend rule is on [[trend-following-and-breakouts]].

## Evidence

### Sizes in US shares, before costs

| Factor | Period | Return a year | Source |
|---|---|---|---|
| Momentum | 1927 to 2013 | 8.3%, Sharpe ratio 0.50 | [[asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014\|Asness et al. 2014]], p. 3 |
| Value | 1927 to 2013 | 4.7% | [[asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014\|Asness et al. 2014]], p. 3 |
| Size | 1927 to 2013 | 2.9% | [[asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014\|Asness et al. 2014]], p. 3 |
| Momentum | 1991 to 2013, after the first papers on it | 6.3%, Sharpe ratio 0.36, below the market's 0.54 | [[asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014\|Asness et al. 2014]], p. 3 |
| Value, small companies, adjusted for the market | July 1926 to July 2014 | 5.5% (t 4.07) | [[asness-frazzini-israel-moskowitz-fact-fiction-value-2015\|Asness et al. 2015]], p. 13 |
| Value, large companies, adjusted for the market | July 1926 to July 2014 | 1.7% (t 1.16) | [[asness-frazzini-israel-moskowitz-fact-fiction-value-2015\|Asness et al. 2015]], p. 13 |
| Value, all | 1926 to 1962 | 1.3% (t 0.63) | [[asness-frazzini-israel-moskowitz-fact-fiction-value-2015\|Asness et al. 2015]], p. 13 |

- **Where the premium sits.** Momentum earned 6.8% a year among large US companies and 9.8% among small ones from 1927 to 2013, while value among large companies earned 0.7% a year from 1991 to 2013 ([[asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014|Asness et al. 2014]], p. 6). Large-company value was significant only from 1963 to 1981, at 6.0% a year, against 1.7% from 1982 to July 2014 ([[asness-frazzini-israel-moskowitz-fact-fiction-value-2015|Asness et al. 2015]], p. 13).
- **Long side and short side.** Adjusted for the market, the long side supplied 51.8% of the US momentum return from 1927 to 2013 ([[asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014|Asness et al. 2014]], p. 5), which matters to an investor who cannot sell short.
- **Which measure of cheapness.** From 1951 to 2014 earnings against price earned 5.3% a year in US shares, book value against price 3.6% and dividend yield 1.8% ([[asness-frazzini-israel-moskowitz-fact-fiction-value-2015|Asness et al. 2015]], p. 11).

### Crashes

Over 1927 to 2013 the worst drawdown was −77% for US momentum, −43% for value and −30% for a mix of 60% value and 40% momentum ([[asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014|Asness et al. 2014]], p. 13). The authors name spring 2009 and 1932 as momentum's worst episodes.

### Mixing factors

From 1963 to 2014 the Sharpe ratio of US value was 0.46 alone, 0.79 mixed 60/40 with momentum and 0.84 in thirds with momentum and profitability, before costs ([[asness-frazzini-israel-moskowitz-fact-fiction-value-2015|Asness et al. 2015]], p. 7). Against a five-factor model value added nothing from July 1963 to December 2013 (−0.48% a year), and added 4.87% a year only once momentum was in the model and the firm's own version of the value factor was used ([[asness-frazzini-israel-moskowitz-fact-fiction-value-2015|Asness et al. 2015]], p. 9).

### What else the wiki holds

- **A famous record described by factors.** Berkshire Hathaway's return for 1977 to 2016 loads on quality, low risk and value; see [[berkshire-hathaway]] ([[brooks-tsuji-villalon-superstar-investors-2019|Brooks, Tsuji and Villalon 2019]], p. 5).
- **Fund buyers pay for them as if they were skill.** Flows into US funds rewarded returns that came from size, value and momentum almost as much as alpha ([[barber-huang-odean-which-factors-matter-2016|Barber, Huang and Odean 2016]], p. 26); see [[index-funds]].
- **The count of published factors.** Harvey finds over half of 316 insignificant once the number of tests is allowed for ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 38:31); see [[backtesting-pitfalls]].
- **A trend rule across futures,** a different thing from momentum in shares, with assumed costs ([[hurst-ooi-pedersen-century-of-trend-following-2017|Hurst, Ooi and Pedersen 2017]], p. 4); see [[trend-following-and-breakouts]].

## Criticisms and limits

- **Before costs and taxes.** Every figure above is a paper portfolio that buys and sells short without cost. On trading costs the momentum article gives no figure, only a working paper by three of its authors that "uses trades from a large institutional investor (AQR Capital)" from 1998 to 2013 ([[asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014|Asness et al. 2014]], p. 8).
- **Long and short.** A private investor's fund that only buys captures part of this, and the sources give no long-only fund results.
- **Many tests.** The value factor's t-statistic over July 1926 to July 2014 is 2.81 ([[asness-frazzini-israel-moskowitz-fact-fiction-value-2015|Asness et al. 2015]], p. 13), which misses the hurdle of three that Harvey proposes ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 52:20); small-company value passes it. The articles make no allowance for the number of factors tried.
- **Interested authors.** The cost evidence is the firm's own trades, the rescue of value in the factor model depends on the firm's own value factor, and the critics answered are rival fund companies.
- **One country, ending in 2013 and 2014.** Other countries appear only second-hand. Nothing on Switzerland, and nothing on the decade since.
- **Weak for long stretches.** Value earned little from 1926 to 1962 and among large companies since 1982; momentum's Sharpe ratio after 1991 was below the market's.

## In practice

The wiki records no fund, no rule set and no cost for holding a factor. A strategy page built on a factor would need its after-cost, long-only form tested first; see [[backtesting-pitfalls]] and [[trading-costs]].

## Synthesis

On the sources read here: momentum and small-company value are the two premia with long records and high significance before costs, and both are weakest exactly where a private investor would most easily use them, among large companies and on the long side alone. Rests on [[asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014]] and [[asness-frazzini-israel-moskowitz-fact-fiction-value-2015]], whose authors sell these strategies, with [[harvey-risks-of-historical-backtests]] for the hurdle.

## Gaps

- After-cost and after-tax returns, and the results of long-only factor funds.
- Evidence outside the United States, for Swiss shares, and after 2014.
- Independent sources: the long-run yearbook by Dimson, Marsh and Staunton, Fama and French's own papers, and a critic's account.
- The size and quality factors, on which the wiki holds almost nothing first-hand.

## Related

- [[market-efficiency-and-return-predictability]]
- [[value-investing]]
- [[trend-following-and-breakouts]]
- [[systematic-investing]]
- [[strategy-decay]]
- [[backtesting-pitfalls]]
- [[index-funds]]
