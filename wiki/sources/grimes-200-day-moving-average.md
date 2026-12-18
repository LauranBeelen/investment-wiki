---
type: source
title: 'Does the 200 day moving average "work"?'
aliases: ["Grimes Oct 2014a"]
kind: article
authors: ["Adam Grimes"]
publisher: "The Blog of Adam H Grimes (adamhgrimes.com)"
published: 2014-10-15
url: https://www.adamhgrimes.com/200-day-moving-average-work/
drive_id:
raw: raw/articles/grimes-200-day-moving-average-raw.md
status: ingested
tier: 3
ingested: 2026-12-08
tags: [article, technical-analysis, moving-averages, trend-following, backtest, statistics]
created: 2026-12-08
updated: 2026-12-18
---

# Does the 200 day moving average "work"?

A blog post of about 1,200 words, written as the main US stock indexes closed below their 200-day moving averages in October 2014. Grimes compares the S&P 500's returns above and below the average and argues that the difference is too weak to rely on. He adds a moving-average rule from an academic paper that stopped working after the period the paper covered. The text is in [[grimes-200-day-moving-average-raw]], with numbered paragraphs. The follow-up is [[grimes-moving-averages-digging-deeper]].

**Tier 3 because:** a practitioner's blog post that shows its sample, period and result tables. It is not tier 2: it is self-published, nobody has reviewed or repeated the test, and neither code nor data is given. Here one table carries the argument, and two statements about recent decades come with no table.

**Conflicts of interest:** Grimes sells trading courses and price levels and teaches chart reading; see [[adam-grimes]]. A finding that a popular tool is empty costs him nothing directly and supports his own teaching, which is built on other tools.

**How to use it:** for the one table that splits index returns by the 200-day average, for his argument that the difference is not statistically significant, and for the example of a published rule that failed afterwards. His conclusion is stronger than his table; see "Limits".

The figures below were read on 2026-12-08 from the table images the post links to on `storage.ghost.io`. The images are not stored in the repo. The page was last modified in August 2025, so the text may differ from what was posted in 2014.

## Summary

From 1961 to 2014 the S&P 500 returned an annualized 11.0% on days above its 200-day average and 2.1% on days below it. Grimes says the difference could easily be chance, gives p-values of 0.39 and 0.33, and says it has all but disappeared in the last two decades. He concludes that price crossing the average has "no strong effect" and that he ignores the 50, 100 and 200-day averages altogether. The table also shows that the index was far less volatile above the average than below it, which he does not discuss.

## Key claims

### His conclusions, stated first

Based on work he says is too long to share in one post (paras. 1–8):

- No moving average is special. The 200-day is no different from the 193 or the 204.
- Price touching or crossing an average has no significance for future direction.
- Neither the slope of an average nor a crossing of two averages is a meaningful sign of trend.
- Indicators built from moving averages are not reliable indicators of trend.
- He objects to quantitative arguments that say "trust me", and says he is nevertheless giving conclusions without all the detail (para. 8).

### The S&P 500 above and below the average

S&P 500 cash index against its 200-day simple moving average, 1961 to October 2014 (table after para. 9):

| | All days | Above | Below |
|---|---|---|---|
| Days | 13,591 | 9,397 | 4,194 |
| Return, annualized | 8.2% | 11.0% | 2.1% |
| Standard deviation | 16.0% | 12.3% | 22.2% |
| Excess return | | 2.8% | -6.1% |
| p-value | | 0.3877 | 0.3261 |

- The returns are daily averages turned into annual figures (para. 11).
- He calls the effect "quite weak" and "quite likely to be due to luck of the draw". If it is not statistically significant it is harder to rely on in future (para. 11).
- For the Dow from 1925 he reports 4.1% above, with a p-value of 0.16, and -7.7% below, with a p-value printed as "13" (para. 12).
- "The last decade shows basically no difference above and below the 200 day for both indexes" (para. 12), and there is "pretty much no effect for the last two decades" (para. 14). No table is shown for either statement.
- He concedes that someone determined to believe in the average could look at the table and say there is an effect, "even if it's a small one" (para. 14).

### A common error

- Figures such as "23.5% above the moving average, and -19.5% below" come from counting the day of the crossing in the wrong group. That day is nearly always up for "above" and down for "below", which badly skews the result (para. 13).

### A published rule, before and after

- He replicated a test from Brock, Lakonishok and LeBaron's paper on technical trading signals, which he calls a landmark: price crossing a 50-period simple moving average, on the Dow (para. 15).
- From 1920 to 1986, roughly the paper's period, the rule's daily equity curve rises steadily to about $750,000, with $100,000 put on each signal (figure after para. 15).
- From 1987 to 2010 the same rule swings between about -$25,000 and +$40,000 and ends near where it began. The figure's caption calls the stretch quasi out of sample; the caption is part of the image and not of the text capture, and was read from the image on 18 December 2026 (figure after para. 16).
- The rule had worked through the Depression and the Second World War. He says the contrast "warns us not to put too much attention (if any) on moving average crosses" (paras. 16–17).
- The material comes from an unpublished part of his book with about 30 pages on moving averages (para. 15).

### What he does

- "I never look at or pay any attention to the 50, 100, or 200 period moving averages", and he stops reading when someone discusses a touch, crossing or slope of one (para. 19).
- He says the post examined only two averages on two indexes, and that "the results are not crystal clear" (para. 18).

## Limits and open questions
- **Not significant is not the same as no effect.** The table shows 11.0% against 2.1%. A p-value of 0.39 says the data cannot rule out chance; it does not show the difference is zero. He half-concedes this (para. 14).
- **Volatility is ignored.** The standard deviation is 12.3% above the average and 22.2% below. Someone who uses the average to avoid turbulent periods, not to predict returns, is making a claim this post does not test.
- **The fading is asserted.** No table for the last one or two decades.
- **No rule is tested on the 200-day.** The table sorts days; it does not simulate holding above and stepping aside below, with costs and the return on cash.
- **A printed error.** The Dow p-value "13" is presumably 0.13.
- **The paper is cited, not ingested.** The wiki has only his replication of one of its rules.
- Price returns only: dividends are not mentioned.

## Feeds into

- Concepts: [[backtesting-pitfalls]], [[moving-averages]], [[strategy-decay]], [[trend-following-and-breakouts]]
- Entities: [[adam-grimes]]
- Strategies: [[trend-pullback-with-candle-trigger]]
- Analyses: [[source-suggestions-2026-12]]
