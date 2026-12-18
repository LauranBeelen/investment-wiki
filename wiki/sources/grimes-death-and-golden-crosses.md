---
type: source
title: "Death and golden crosses: a deeper look"
aliases: ["Grimes Sep 2014b"]
kind: article
authors: ["Adam Grimes"]
publisher: "The Blog of Adam H Grimes (adamhgrimes.com)"
published: 2014-09-22
url: https://www.adamhgrimes.com/death-golden-crosses-deeper-look/
drive_id:
raw: raw/articles/grimes-death-and-golden-crosses-raw.md
status: ingested
tier: 3
ingested: 2026-12-08
tags: [article, technical-analysis, moving-averages, mean-reversion, backtest, statistics]
created: 2026-12-08
updated: 2026-12-18
---

# Death and golden crosses: a deeper look

A blog post of about 1,400 words that repeats the test of [[grimes-death-cross]] on the Dow Jones Industrial Average since 1925 and on a basket of 100 stocks. The effect found on the Russell 2000 does not appear. He adds a short explanation of statistical significance and an observation about mean reversion in single stocks. The text is in [[grimes-death-and-golden-crosses-raw]], with numbered paragraphs.

**Tier 3 because:** a practitioner's blog post that shows its sample, period and result tables. It is not tier 2: it is self-published, nobody has reviewed or repeated the test, and neither code nor data is given. Here the Dow tables carry no significance figures, and the stock sample is described in one sentence.

**Conflicts of interest:** Grimes sells trading courses and price levels and teaches chart reading; see [[adam-grimes]]. A finding that a popular tool is empty costs him nothing directly and supports his own teaching, which is built on other tools.

**How to use it:** as his evidence that the two crosses carry no information, as a list of cautions about sample size, and for one remark on why trend rules struggle with single stocks.

The figures below were read on 2026-12-08 from the table images the post links to on `storage.ghost.io`. The images are not stored in the repo. The page was last modified in August 2025, so the text may differ from what was posted in 2014.

## Summary

With 56 events of each kind over almost ninety years of the Dow, neither cross is followed by returns that differ meaningfully from normal. On 100 stocks over ten years there is again no clear effect on returns. What does show is that stocks close higher more often than usual in the days after a death cross, which he attributes to short-term mean reversion: the signal fires after a fall, and stocks tend to bounce after falls.

## Key claims

### The Dow, 1925 to 2014

Average return of the Dow after the number of trading days shown, 8 July 1925 to 19 September 2014 (tables after para. 2):

| | 5 days | 20 days | 60 days | 125 days | 252 days |
|---|---|---|---|---|---|
| All days (22,345) | 0.14% | 0.57% | 1.72% | 3.59% | 7.59% |
| After a death cross (56) | 0.09% | 0.06% | 2.09% | 3.24% | 3.93% |
| Difference | -0.05% | -0.51% | 0.37% | -0.35% | -3.66% |
| After a golden cross (56) | 0.05% | -0.01% | 0.94% | 2.40% | 5.97% |
| Difference | -0.09% | -0.58% | -0.78% | -1.19% | -1.62% |

- He reads this as "no effect at all". None of the differences is statistically significant, which he says cannot be seen from the tables (para. 3).
- The differences are mostly negative after both crosses (para. 3). He later calls this more or less an artifact: a crossing of averages tends to happen in the middle of a price range, and the large returns in stocks come at the extremes (para. 7).
- **A caution on long histories.** Going further back adds data that may not resemble present conditions (para. 5).

### One hundred stocks, ten years

- The sample is 100 stocks over the previous ten years: 125,849 daily bars, with 371 signals of one kind and 377 of the other (para. 6, table). He does not say which stocks.
- The table shows the excess return over the baseline and a p-value for each of 20 days after the signal (para. 7, table).
- After the signals the table labels "buy", excess returns run from -0.08% on day 1 to -0.66% on day 20, with p-values between 0.05 and 0.41. After those it labels "sell", they run from +0.33% on day 1, with a p-value printed as 0.00, to -0.75% on day 20 (table after para. 6).
- His verdict: "there is no clear and strong effect here" (para. 7).
- **A caution on stock samples.** Stocks move together, so many of these events happened on or near the same dates. A sample of 125,000 bars is less powerful than it looks (para. 9).

### What did show up

- The share of stocks closing higher was 55% to 61% in the days after a "sell" signal, against a normal 50.6% (para. 13, table). From his explanation, the sell signal is the death cross.
- His explanation is mean reversion. A death cross needs falling prices, and the day it fires nearly always closes lower than the day before. Buying any stock after a lower close produces "a small win due to the power of mean reversion in stocks" (para. 13).
- "This is also why quantitative trend following systems have trouble with individual stocks" (para. 13).
- He asks readers to recall how often their breakout entries in stocks snapped back (para. 14).

### On statistical significance

- Tests of chart patterns rarely report significance. Asking a technical analyst for the t-value of a pattern meets "blank stares" (para. 10).
- Market data is noisy. The question for any result is how sure one can be that it is not luck (para. 11).
- A p-value is the probability of seeing a result at least as extreme by chance alone. Without one, "X was up Y% of the time after the event" means little (para. 12).

## Limits and open questions
- **No significance figures for the Dow.** The reader is told the differences are not significant.
- **The stock sample is undescribed.** Which 100 stocks, how they were chosen and whether companies that later failed are included is not stated.
- **The table's labels are ambiguous.** "Buy" and "sell" are not tied to the two crosses in the table itself.
- **The mean reversion remark is an explanation, not a test.** The test of it is in [[grimes-moving-averages-digging-deeper]].
- Price returns only, no costs.

## Feeds into

- Concepts: [[backtesting-pitfalls]], [[classical-chart-patterns]], [[mean-reversion-trading]], [[moving-averages]], [[technical-analysis]], [[trend-following-and-breakouts]]
- Analyses: [[source-suggestions-2026-12]]
