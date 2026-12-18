---
type: source
title: "Moving averages: digging deeper"
aliases: ["Grimes Oct 2014b"]
kind: article
authors: ["Adam Grimes"]
publisher: "The Blog of Adam H Grimes (adamhgrimes.com)"
published: 2014-10-21
url: https://www.adamhgrimes.com/moving-averages-digging-deeper/
drive_id:
raw: raw/articles/grimes-moving-averages-digging-deeper-raw.md
status: ingested
tier: 3
ingested: 2026-12-08
tags: [article, technical-analysis, moving-averages, mean-reversion, backtest, statistics]
created: 2026-12-08
updated: 2026-12-18
---

# Moving averages: digging deeper

A blog post of about 1,800 words, mostly taken from an unpublished part of Adam Grimes's book. It tests what happens after price closes through a moving average, in stocks, futures and currencies, and then repeats the test with the average removed. The results are nearly the same, from which he concludes that the average adds nothing and that the effect in stocks is short-term mean reversion. The text is in [[grimes-moving-averages-digging-deeper-raw]], with numbered paragraphs. It follows [[grimes-200-day-moving-average]].

**Tier 3 because:** a practitioner's blog post that shows its sample, period and result tables. It is not tier 2: it is self-published, nobody has reviewed or repeated the test, and neither code nor data is given. This is the most detailed of his four posts on averages, with three full tables and significance marks.

**Conflicts of interest:** Grimes sells trading courses and price levels and teaches chart reading; see [[adam-grimes]]. A finding that a popular tool is empty costs him nothing directly and supports his own teaching, which is built on other tools. This post links to his book on Amazon with an affiliate tag (para. 7).

**How to use it:** as the wiki's first set of numbers for any trading rule, and as a clean example of a control test: remove the tool and see whether the result survives.

The figures below were read on 2026-12-08 from the table images the post links to on `storage.ghost.io`. The images are not stored in the repo. The page was last modified in August 2025, so the text may differ from what was posted in 2014.

## Summary

The test buys a stock on the first close below a moving average and sells short on the first close above it. In stocks this "fade" shows a small, statistically significant pattern for both the 50-day and the 200-day average, and he says for every other period he tried. In futures and currencies there is almost nothing. He then drops the average and simply fades any close outside the previous day's range. Stocks show the same pattern, slightly cleaner. His conclusion is that moving averages are not levels the market respects, and that what the first test measured was the tendency of stocks to reverse after a sharp close.

## Key claims

### The test

- Buy when yesterday's low was above the average and today's close is below it, at today's close. The sell rule is the mirror image (paras. 2–5, 9).
- The reasoning: if averages mattered as support and resistance, and large traders acted on them, a break should leave a trace in the returns (para. 8).
- Results are in basis points of excess return over each asset class's own baseline, for 1 to 20 days after the signal. Two stars mark significance at the 0.01 level (notes to tables 16.15 to 16.17).
- The stock sample is 600 stocks over ten years (para. 14). The futures and currency samples are not described.

### Stocks: fading a close through an average

Excess return in stocks, in basis points, after the number of days shown (tables 16.15 and 16.16, after para. 9). Brackets in the original are shown as minus signs. Two stars: significant at 0.01; one star: at 0.05.

| Days after | Buy, 50-day | Sell, 50-day | Buy, 200-day | Sell, 200-day |
|---|---|---|---|---|
| 1 | 2.8 | -12.6** | 9.4** | -16.2** |
| 5 | -1.9 | -22.6** | 1.4 | -35.5** |
| 10 | -15.2** | -32.7** | -25.1** | -55.5** |
| 20 | -35.6** | -40.2** | -57.2** | -91.7** |

- After a first close above an average, stocks lag the baseline at every horizon. He calls this a consistent and significant edge for the short side (para. 10).
- After a first close below, a small gain turns into a significant shortfall between 5 and 10 days (para. 10).
- The pattern appears in large, mid and small companies alike, so it is not one stock's doing (para. 10).
- Futures and currencies "do not show any predictable pattern" (para. 10).

### No average is special

- Results look "very similar" for any period from 10 to 200 and for simple or exponential averages. He does not reproduce them (para. 11).
- "We see absolutely no evidence validating moving averages as important levels." The 20, 45, 50, 65, 150, 185, 200 and 233-period averages "basically all look the same" (para. 11).

### The same test without the average

- A close below an average that was under yesterday's low is almost always also a close below yesterday's low. So he tests that alone: fade any close outside the previous day's range (para. 12).

Excess return in basis points (table 16.17, after para. 12):

| Days after | Stocks, buy | Stocks, sell | Futures, buy | Futures, sell | Currencies, buy | Currencies, sell |
|---|---|---|---|---|---|---|
| 1 | 9.1** | -8.9** | 1.6 | -3.3* | 1.8 | -2.8* |
| 5 | 20.7** | -23.5** | 0.7 | -2.1 | -2.7 | 0.0 |
| 10 | 17.9** | -35.1** | 0.1 | -4.4 | -5.3 | 0.9 |
| 20 | 12.4** | -48.0** | -3.6 | 3.8 | -11.8* | 3.1 |

- In stocks the share of up closes on the day after a buy signal is 51.9%, against a baseline of 50.07% (table 16.17).
- He reads the similarity as strong, though "not conclusive", evidence that the edge around the average "is simply a function of stocks' tendency to reverse after a close outside of the previous day's range" (para. 13).
- He says the result is enough to reject the random walk hypothesis for stocks. The same test on simulated random walks deviated from the baseline by less than 2 basis points (para. 14).
- In futures and currencies the share of up closes on the first day shifts by two or three percentage points, which is significant and too small to trade by itself. These markets "more closely approximate random walks than equities" (para. 15).

### His own doubts

- He could not at first explain why the buy signal decays into a shortfall. His later guess: stocks return more after closes near the top or bottom of their range, and events at a moving average cluster near the middle (para. 17).
- The stock sample contains no company that was delisted or went bankrupt. He says adjusting for the baseline compensates in part, and that the baseline may still be too favourable (para. 17).
- He marks this as speculation and says more testing is needed (para. 17).

### Lessons he draws

- No special moving averages in stocks, futures or currencies (para. 19).
- Price touching or crossing one "does not appear to be a tradable event" (para. 20).
- The small effect in stocks is explained by mean reversion (para. 21).
- Asset classes do not all trade alike, which undercuts the claim that any chart tool works on any market (paras. 10, 22).
- Whether price had moved a certain distance from the average does matter, he says in passing, without showing it (para. 16).

## Limits and open questions
- **Survivorship.** No failed companies in the sample, by his own statement. Buying falling stocks looks safer in such a sample than it was.
- **No costs.** The largest figure in the mean reversion table is about a fifth of one percent over five days, before commissions and the gap between buying and selling prices.
- **Period not dated.** "The past 10 years" at the time of writing the book, which places it roughly in the 2000s. The exact years are not given.
- **Samples undescribed.** Which 600 stocks, which futures, which currencies.
- **Unshown results.** Other periods, exponential averages, the split by company size and the random-walk control are reported in words only.
- **The sell side is not a strategy.** The shortfall after an up close says nothing about the cost or risk of selling short. See [[short-selling]].
- **The random-walk claim** is a large conclusion to hang on one simple test of a biased sample.
- **An excerpt.** The tables are numbered as in a book chapter that was never published or reviewed.

## Feeds into

- Concepts: [[backtesting-pitfalls]], [[mean-reversion-trading]], [[moving-averages]], [[technical-analysis]]
- Entities: [[adam-grimes]], [[rayner-teo]]
- Strategies: [[trend-pullback-with-candle-trigger]]
- Analyses: [[source-suggestions-2026-12]]
