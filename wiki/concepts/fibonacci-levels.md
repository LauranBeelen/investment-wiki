---
type: concept
title: Fibonacci levels
aliases: ["Fibonacci retracement", "Fibonacci ratios", "Fibonacci", "golden ratio", "Golden Mean", "retracement levels"]
tags: [trading, technical-analysis, backtest]
created: 2026-12-08
updated: 2026-12-19
---

# Fibonacci levels

Chart levels placed at fixed fractions of an earlier price move, most often 38.2%, 50% and 61.8%, where a pullback is said to stop and reverse. The fractions come from the Fibonacci number sequence, and 61.8% is the "golden ratio" (unsourced; no source in the wiki explains the derivation). This short page holds the claim, the one set of data on it, and what that data does not cover.

## What is claimed

- A creator's glossary of chart tools presents Fibonacci retracement as a level where price is expected to turn and calls one level "the most common level where price tends to reverse", with no test ([[data-trader-every-trading-strategy|Data Trader 2024]], 00:00). See [[technical-analysis]].
- The usual way to trade it, as Adam Grimes describes it in order to question it: enter at the 38% retracement with a stop beyond the 62% ([[grimes-fibonacci-conclusions-part-2|Grimes Nov 2013b]], para. 4).

## What the data shows

Grimes measured how far pullbacks retraced the move before them, on ten years of daily prices from 2001 for 600 stocks, 16 futures markets and six currencies, and on computer-generated random prices ([[grimes-testing-fibonacci-part-1|Grimes Nov 2013a]], paras. 2–5). For pullbacks that stayed within the earlier move ([[grimes-testing-fibonacci-part-1|Grimes Nov 2013a]], table after para. 7):

| | Pullbacks | Mean retracement | Standard deviation | Median |
|---|---|---|---|---|
| Stocks | 78,455 | 65.4% | 20.7% | 66.4% |
| Futures | 2,459 | 64.4% | 21.0% | 64.9% |
| Currencies | 858 | 66.1% | 20.5% | 67.5% |
| Random data | 1,215 | 64.5% | 21.8% | 65.4% |

- **No clustering.** The histogram is one broad hump, roughly flat from 50% to 95%, with no peaks at the ratios ([[grimes-testing-fibonacci-part-1|Grimes Nov 2013a]], paras. 10–12, chart).
- **Real prices look like random ones.** He calls that comparison a first step and not a valid test ([[grimes-testing-fibonacci-part-1|Grimes Nov 2013a]], para. 9).
- **Hindsight does not rescue it.** Keeping only pullbacks that led on to a new high gives a mean of 63.3% and the same shape ([[grimes-testing-fibonacci-part-1|Grimes Nov 2013a]], para. 14, table).
- **His conclusion:** no evidence, in this sample and with this definition, that the ratios matter, which he treats as condemning their use ([[grimes-fibonacci-conclusions-part-2|Grimes Nov 2013b]], paras. 1–2). He says he stopped using them himself ([[grimes-fibonacci-conclusions-part-2|Grimes Nov 2013b]], para. 7).
- In a later interview he says intraday tests of the levels "look like coin flips", while the day's high and low do show an effect ([[rayner-adam-grimes-interview|Grimes 2023]], 2:02:02–2:02:33). Those tests are not in the posts.

> [!warning] Conflict
> The glossary video says one Fibonacci level is where price most commonly reverses ([[data-trader-every-trading-strategy|Data Trader 2024]], 00:00). Grimes's histograms show no most common level ([[grimes-testing-fibonacci-part-1|Grimes Nov 2013a]], paras. 10–12).
>
> Grimes is the stronger source: tier 3 against tier 4, and he shows a sample of about 82,000 market pullbacks where the video shows one chart. His data has limits, listed below, and it is one author's work.

## Criticisms and limits

- **The tables are images.** Their figures were read from the images in the post on 8 December 2026 and are not in the text capture; the source page says which.
- **Where pullbacks end is one question.** Whether a rule that buys at a level makes money, and whether price reacts when it reaches a level, are two others. The posts test only the first.
- **No statistical test**, only tables and histograms.
- **The mean is close to 61.8%.** That impresses nobody who sees the spread of 21 points and the same mean in random data, but it is the kind of number a believer would quote.
- **Small groups are lumpy.** The currency, futures and random histograms each have bumps. Nothing measures whether any exceeds chance.
- **His own swing definition**, from a proprietary tool. He says other definitions and time frames agree and does not show them ([[grimes-fibonacci-conclusions-part-2|Grimes Nov 2013b]], para. 2).
- **He teaches chart reading without the ratios** and sells courses. See [[adam-grimes]].
- **His explanation of why people believe in the ratios** (memory of hits, the appeal of mystery, lines that always look meaningful) is labelled by him as speculation ([[grimes-fibonacci-conclusions-part-2|Grimes Nov 2013b]], paras. 3–4).

## Gaps

- A test of a trading rule built on the levels, with costs.
- A test of how price behaves on reaching a level, including the intraday tests Grimes mentions.
- Any independent or academic study.

## Related

- [[technical-analysis]]: the wider toolkit.
- [[moving-averages]]: the other popular tool with published tests in the wiki.
- [[backtesting-pitfalls]]: comparing against random data, and what a negative result means.
- [[price-action-patterns]]: what Grimes trades instead.
- [[adam-grimes]]
