---
type: source
title: "Testing Fibonaccis (1/2)"
aliases: ["Grimes Nov 2013a"]
kind: article
authors: ["Adam Grimes"]
publisher: "The Blog of Adam H Grimes (adamhgrimes.com)"
published: 2013-11-19
url: https://www.adamhgrimes.com/testing-fibonaccis-12/
drive_id:
raw: raw/articles/grimes-testing-fibonacci-part-1-raw.md
status: ingested
tier: 3
ingested: 2026-12-08
tags: [article, technical-analysis, fibonacci, backtest, statistics]
created: 2026-12-08
updated: 2026-12-18
---

# Testing Fibonaccis (1/2)

A blog post of about 1,200 words, taken from an unpublished part of Adam Grimes's book. He measures how far pullbacks retrace the move before them, in stocks, futures, currencies and computer-generated random prices, and looks for any sign that they tend to stop at the Fibonacci ratios. He finds none. The text is in [[grimes-testing-fibonacci-part-1-raw]], with numbered paragraphs. His conclusions are in [[grimes-fibonacci-conclusions-part-2]].

**Tier 3 because:** a practitioner's blog post that shows its sample, its definitions and its result tables. It is not tier 2: it is self-published, the swings are found with his own proprietary tool, there is no statistical test, and nobody has repeated it.

**Conflicts of interest:** Grimes sells trading courses and teaches chart reading without these ratios; see [[adam-grimes]]. The post links to his book on Amazon with an affiliate tag and mentions a course he was preparing (paras. 2, 9).

**How to use it:** as the wiki's only data on Fibonacci retracements. It describes where pullbacks end. It does not test a trading rule.

The figures below were read on 2026-12-08 from the post's table and chart images. Seven are on `storage.ghost.io` and one is embedded in the page. None is stored in the repo. The page was last modified in August 2025, so the text may differ from what was posted in 2013.

## Summary

Across about 83,000 pullbacks that stayed within the move before them, the average retracement was 65% of that move, with a standard deviation of 21 percentage points. Stocks, futures, currencies and random data give nearly the same figures. The histograms show one broad hump from about 40% to 95% and no peaks at 38%, 50% or 62%. Restricting the sample, with hindsight, to pullbacks that went on to a new high changes almost nothing.

## Key claims

### Sample and definitions

- The data: 600 active stocks, 16 liquid domestic futures markets, six currencies, and several kinds of randomly generated prices (a pure random walk, GARCH models and "scrambled" price bars). Ten years of daily data beginning in 2001 (paras. 2–3).
- Swings are found by his "AlgoSwings" tool: a pivot high needs a set number of lower bars before and after it, and a swing change must exceed a volatility filter of twice the average true range by default (para. 3).
- He says the results hold across "a very wide range of parameters" and with other ways of defining swings. He does not show those (para. 3).
- Each structure has three legs: a setup leg, a retracement and an extension. The retracement and the extension are both measured as a percentage of the setup leg (para. 5).

### All swings

| | Swings | Mean | Standard deviation | Median |
|---|---|---|---|---|
| Stocks | 152,863 | 122.1% | 87.9% | 98.4% |
| Futures | 4,832 | 124.9% | 99.5% | 98.8% |
| Currencies | 1,639 | 122.6% | 87.5% | 96.6% |
| Random data | 2,420 | 123.3% | 89.1% | 99.9% |
| Total | 161,754 | 122.2% | 88.3% | 98.5% |

(Table after para. 5.)

- A "retracement" of more than 100% is not a retracement but a continuation of the earlier trend, so he removes those (para. 7).

### Retracements of up to 100%

| | Swings | Mean | Standard deviation | Median |
|---|---|---|---|---|
| Stocks | 78,455 | 65.4% | 20.7% | 66.4% |
| Futures | 2,459 | 64.4% | 21.0% | 64.9% |
| Currencies | 858 | 66.1% | 20.5% | 67.5% |
| Random data | 1,215 | 64.5% | 21.8% | 65.4% |
| Total | 82,987 | 65.3% | 20.7% | 66.3% |

(Table after para. 7.)

- "The real market data 'look a lot like' the random sample." He adds that this comparison is "not any type of valid quantitative test", only a good first step (para. 9).
- If market data cannot be told apart from random data, what is being looked at may be random, and "you cannot make money trading something that is random" (para. 9).
- The average of about 65% "is not the Golden Mean", and the high standard deviation makes the mean a poor summary in any case (para. 9).
- **The histogram** of all these retracements rises from about 15%, is roughly flat from about 50% to 95% and falls at 100%. He sees "no sign at all of the Golden Mean being important" (paras. 10–12, chart).
- **By asset class** the stock histogram is smooth. The futures, currency and random histograms are jagged, each with a few bumps (chart after para. 12). His only comment is that it "does not look good for the Fibonacci ratios" (para. 14).

### The "best trades", chosen with hindsight

- He then gives the ratios a better chance by keeping only structures that worked: the extension is at least 25% of the setup leg and makes a new high beyond it. He says plainly that this uses information not known at the time (para. 14).

| | Swings | Mean | Standard deviation | Median |
|---|---|---|---|---|
| Stocks | 49,062 | 63.3% | 20.6% | 63.6% |
| Futures | 1,566 | 61.9% | 20.9% | 62.1% |
| Currencies | 544 | 64.9% | 20.9% | 66.1% |
| Random data | 786 | 62.6% | 21.4% | 62.9% |
| Total | 51,958 | 63.3% | 20.6% | 63.6% |

(Table after para. 14.)

- The histograms for this subset look like the earlier ones (charts after paras. 15 and 16).
- He closes by calling this "an objective view of what retracement ratios really look like in the market" (para. 18).

## Limits and open questions
- **No statistical test.** The argument is that the tables and histograms show nothing. Nothing measures whether any bump is larger than chance would give.
- **Small groups are lumpy.** With 858 currency swings and 1,215 random ones, the histograms have bumps, the random one included. A reader could point to a bump near a favoured ratio; the post does not address this.
- **Dominated by stocks.** 94% of the swings are stocks.
- **A proprietary swing definition.** The result depends on how a swing is found. He says other definitions agree and shows none.
- **An average near 62% proves nothing either way.** The mean of 65% is close to the 61.8% ratio. The random data gives the same mean, which points to the measuring method, and the spread is wide.
- **Not a trading test.** Whether buying at a Fibonacci level makes money, or whether price reacts on reaching one, is not tested. The intraday tests he mentions in [[rayner-adam-grimes-interview]] are not here.
- Samples undescribed beyond their size. No failed companies are mentioned either way.

## Feeds into

- Concepts: [[backtesting-pitfalls]], [[fibonacci-levels]], [[mean-reversion-trading]], [[moving-averages]], [[technical-analysis]]
- Entities: [[adam-grimes]]
- Analyses: [[source-suggestions-2026-12]]
