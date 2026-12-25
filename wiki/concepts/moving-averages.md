---
type: concept
title: Moving averages
aliases: ["moving average", "200-day moving average", "50-day moving average", "simple moving average", "SMA", "death cross", "golden cross", "moving average crossover"]
tags: [trading, technical-analysis, trend-following, backtest]
created: 2026-12-08
updated: 2026-12-25
---

# Moving averages

A moving average is the average of the last N closing prices, recalculated each day, so that it trails the price as a smoothed line (unsourced; no source in the wiki defines it). The 50-day and 200-day averages are the ones most often quoted (unsourced). This page gathers the ways sources use a moving average and the one set of tests the wiki holds, from four blog posts by Adam Grimes.

Those posts are the first sources in the wiki that show result tables for any trading tool. They are one author's self-published work; see [[adam-grimes]] and "Criticisms and limits".

## How it is used

| Use | Who | What is claimed |
|---|---|---|
| A level where price turns | Creator videos; see [[technical-analysis]] | Price tends to stop or bounce at the average |
| A crossover signal | Financial media, as quoted by Grimes | The 50-day average falling below the 200-day, a "death cross", is said to signal that a bear market may be coming; the reverse crossing is the "golden cross" ([[grimes-death-cross\|Grimes Sep 2014a]], paras. 1, 3–4 and 11). Grimes quotes no media claim for the golden cross |
| An entry condition for a stock | [[rayner-cesar-alvarez-interview\|Alvarez 2024]], 1:00:33–1:01:37 | Trend following buys a stock that is above its average. See [[trend-following-and-breakouts]] |
| A switch for the whole market | [[rayner-cesar-alvarez-interview\|Alvarez 2024]], 49:41, 1:25:55, 1:56:23 | A 200-day rule on an index fund as a filter, a benchmark and a fallback |
| The centre of a channel | [[rayner-adam-grimes-interview\|Grimes 2023]], 1:25:29 | Grimes gauges momentum by whether price reaches the outer band of a Keltner channel drawn around an average |
| A rough measure of trend, for exits | [[rayner-peter-brandt-interview\|Brandt 2024]], 1:49:43–1:50:44, 2:00:03 | Brandt wants price above rising 8-day and 18-day averages while he holds a long trade, and exits half of it when either turns. He withholds the exact rule |
| A pullback to buy | [[cameron-how-to-day-trade-audiobook\|Cameron book 2024]], 4:17:21–4:17:53 | "Moving average retracements" are on a day trader's list of patterns with "the highest likelihood of resolving in the right direction". Not defined and not tested. Grimes's tests of averages as levels, below, found nothing special |
| A trend test, a place to buy and a market filter, in one course | [[rayner-stock-trading-course\|Teo course 2019]], 46:25–46:56, 51:04–51:35, 1:35:01 | Buy only above the 200-period average; buy where price comes back to the 50; buy stocks only while the S&P 500 is above its 200-day average. Charts chosen by the author, no test. See [[trend-pullback-with-candle-trigger]] |

## What the tests show

All four posts are by Grimes, written in September and October 2014.

### As a level: nothing special

He tests what happens after price closes through an average, buying the first close below it and selling short the first close above, in 600 stocks over ten years and in futures and currencies ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], paras. 2–5, 14).

- In stocks there is a small, statistically significant pattern, for the 50-day and the 200-day average alike. He says every period from 10 to 200 looks the same, simple or exponential, without showing those ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], paras. 10–11).
- The futures and currency groups "do not show any predictable pattern" ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], para. 10).
- He then removes the average and fades any close outside the previous day's range. Stocks show the same pattern ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], paras. 12–13). The numbers are on [[mean-reversion-trading]].
- His conclusion: "absolutely no evidence validating moving averages as important levels". What the first test measured was short-term mean reversion in stocks ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], paras. 11, 13).

This control, running the test again without the tool, is recorded on [[backtesting-pitfalls]].

### Crossovers: one weak result, not repeated

Difference between the index's average return after a cross and its normal return over the same number of trading days ([[grimes-death-cross|Grimes Sep 2014a]], tables after paras. 8 and 11; [[grimes-death-and-golden-crosses|Grimes Sep 2014b]], tables after para. 2):

| Index and period | Events | 5 days | 20 days | 60 days | 125 days | 252 days |
|---|---|---|---|---|---|---|
| Russell 2000, 1988–2014, death cross | 19 | -2.12% | -1.32% | -1.17% | 2.10% | 1.93% |
| Russell 2000, 1988–2014, golden cross | 19 | -0.30% | -0.83% | -1.82% | -1.97% | 2.15% |
| Dow, 1925–2014, death cross | 56 | -0.05% | -0.51% | 0.37% | -0.35% | -3.66% |
| Dow, 1925–2014, golden cross | 56 | -0.09% | -0.58% | -0.78% | -1.19% | -1.62% |

- He calls the one-week fall after a death cross in the Russell 2000 statistically significant, without a test statistic, and says it may be chance ([[grimes-death-cross|Grimes Sep 2014a]], paras. 10, 13).
- On the Dow, with three times the events, he finds "no effect at all" and says none of the differences is significant ([[grimes-death-and-golden-crosses|Grimes Sep 2014b]], para. 3).
- On 100 stocks over ten years there is "no clear and strong effect" ([[grimes-death-and-golden-crosses|Grimes Sep 2014b]], para. 7).
- His conclusion is that the crosses deserve no attention ([[grimes-death-cross|Grimes Sep 2014a]], para. 16).

### Above or below the 200-day average

S&P 500, 1961 to October 2014, days sorted by whether the index was above or below its 200-day average ([[grimes-200-day-moving-average|Grimes Oct 2014a]], table after para. 9):

| | All days | Above | Below |
|---|---|---|---|
| Days | 13,591 | 9,397 | 4,194 |
| Return, annualized | 8.2% | 11.0% | 2.1% |
| Standard deviation | 16.0% | 12.3% | 22.2% |
| p-value, as printed | | 0.3877 | 0.3261 |

- He calls the difference in returns weak and "quite likely to be due to luck of the draw" ([[grimes-200-day-moving-average|Grimes Oct 2014a]], para. 11).
- He reports similar figures for the Dow since 1925 and says the difference has all but vanished in the last one or two decades, without a table ([[grimes-200-day-moving-average|Grimes Oct 2014a]], paras. 12, 14).
- He concedes that the result is "not crystal clear" and that a believer could read the table as a small effect ([[grimes-200-day-moving-average|Grimes Oct 2014a]], paras. 14, 18).
- He warns that much larger figures in circulation, such as 23.5% above and -19.5% below, come from assigning the day of the crossing to the wrong group ([[grimes-200-day-moving-average|Grimes Oct 2014a]], para. 13).

### A crossover rule over ninety years

He repeated one rule from an academic paper by Brock, Lakonishok and LeBaron: trade the Dow as price crosses its 50-day average. From 1920 to 1986, roughly the paper's period, the rule's equity curve climbs steadily. From 1987 to 2010 it goes nowhere ([[grimes-200-day-moving-average|Grimes Oct 2014a]], paras. 15–17, figures). See [[strategy-decay]].

## Synthesis

Rests on the four posts above and on the two interviews, [[rayner-adam-grimes-interview]] and [[rayner-cesar-alvarez-interview]], with [[rayner-stock-trading-course]] for what a course teaches. This is the wiki's reading, not a source's.

- **As a level and as a crossover signal, the only tests in the wiki find nothing.** The creator videos that teach these uses show no test at all. This is as settled as anything in the wiki's trading pages, which is not very: one author, no costs, no replication.
- **One course teaches both contested uses on charts its author chose.** Rayner Teo's beginner course of 2019 buys where price returns to the 50-period average and uses the 200 as the test of trend, for a stock and for the index ([[rayner-stock-trading-course|Teo course 2019]], 51:04, 46:25–46:56, 1:35:01). He says the charts are "cherry picks" ([[rayner-stock-trading-course|Teo course 2019]], 1:03:26). It is tier 4 and adds a voice, not evidence. As a level, it stands against the tests above. As a trend test, it sits on Alvarez's side of the conflict below.
- **As a switch for the whole market, the question is open.** The one table leans the switch's way, with a higher return and a much lower [[volatility|volatility]] above the average. Its author says the return gap is indistinguishable from chance. Both can be true: a p-value of 0.39 means the data cannot rule out luck, not that the gap is zero.
- **The table does not test a switch.** It sorts days. It does not simulate holding the index above the average and cash below, with trading costs, dividends and interest on the cash.
- **Volatility is the part nobody argues about.** 12.3% against 22.2% is a large difference and Grimes does not discuss it. Whether lower volatility is worth a possibly lower return is a different question from whether the average predicts returns.
- **A fund manager states the same split.** Mebane Faber says of buying above the long-term trend and selling below: "Historically, that doesn't add to returns." He says it does cut drawdown and volatility ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 57:44). He names no average length, his tests were on slides that are not in the capture, and he sells funds; tier 3. See [[systematic-investing]].
- **The interview is more sweeping than the posts.** In 2023 he says "there's just no statistical edge to a moving average" ([[rayner-adam-grimes-interview|Grimes 2023]], 1:09:57). In 2014 he writes that the results "are not crystal clear" ([[grimes-200-day-moving-average|Grimes Oct 2014a]], para. 18).

> [!warning] Conflict
> Cesar Alvarez keeps a 200-day moving average rule on an index fund as one of his strategies and as the fallback if his others stop working ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:25:55, 1:56:23). Adam Grimes writes that there is "no strong effect from price crossing the 200 day moving average" and "really appears to be no effect at all" ([[grimes-200-day-moving-average|Grimes Oct 2014a]], para. 18).
>
> Neither is clearly stronger. Both are tier 3. Grimes shows a table and Alvarez shows nothing, but Grimes's table does not test the rule Alvarez describes, and its figures lean Alvarez's way. Alvarez himself calls the rule "brain dead" and uses it as a low bar, not as an edge. What would settle it is a simulation of the rule with costs, or published research on trend rules for indexes; see "Gaps".
>
> A third voice adds no evidence. A beginner course of 2019 teaches the rule for single stocks and for the index, and says it keeps a trader on the right side of the market "more often than not" ([[rayner-stock-trading-course|Teo course 2019]], 47:26, 1:35:01). It is tier 4, shows no count, and its author says his charts are chosen.

## Criticisms and limits

- **One author, self-published.** No review, no code, no data, and nobody in the wiki has repeated any of it.
- **No costs anywhere.** Every figure is a raw price return.
- **Survivorship in the stock sample.** It contains no company that later failed, by his own statement ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], para. 17).
- **The stock sample is not dated in the post.** It is 600 stocks over "the past 10 years" ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], para. 14). His Fibonacci post describes a universe of the same size as ten years from 2001 ([[grimes-testing-fibonacci-part-1|Grimes Nov 2013a]], para. 2), so the sample may end about 2011 and not in 2014 (this page's reading). The index tests end in 2014.
- **The tables are images.** Their figures were read from the images in the posts on 8 December 2026 and are not in the text captures; the source pages say which.
- **Partly unshown.** The other periods, the exponential averages and the fading of the 200-day effect are reported in words.
- **Significance is handled unevenly.** Two posts give p-values or significance marks. Two tell the reader what is significant.
- **He has a view.** The posts open with the conclusion that popular tools are "meaningless" ([[grimes-death-cross|Grimes Sep 2014a]], para. 1). The tests support much of that, and the 200-day table less than he says.
- **A user who dismisses the settings.** Brandt calls arguments over the length or type of an average "so much BS", and says of his own 8 days that 6 or 10 would do ([[rayner-peter-brandt-interview|Brandt 2024]], 46:04, 1:49:43). That fits Grimes's finding that no length is special ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], paras. 10–11). It comes with no test of the exit he uses them for.

## In practice

A moving-average rule is one of the few ideas on the wiki's trading pages that can be written down exactly. That makes it a candidate for the first strategy page to be specified and tested once the project has a testing tool: the test would settle the open question above for the project's own purposes, and would exercise the tool on a rule simple enough to check by hand. This is a note about what can be tested, not a recommendation to trade it.

## Gaps

- Brock, Lakonishok and LeBaron's paper itself, and later research on whether its rules kept working. Listed in [[source-suggestions-2026-12]].
- Research on trend rules applied to indexes and asset classes, with costs.
- A simulated 200-day switch with costs, dividends and the return on cash.
- Anything after 2014.
- Whether the lower volatility above the average is stable across periods and countries. Nothing on Swiss or European indexes.
- A trend rule on futures with stated costs is now on [[trend-following-and-breakouts]]. It tests the sign of past returns and no moving average, so the two gaps above stand.

## Related

- [[technical-analysis]]: the wider toolkit, and the conflict over moving averages as levels.
- [[trend-following-and-breakouts]]: how Alvarez uses averages.
- [[mean-reversion-trading]]: what the level test actually found.
- [[backtesting-pitfalls]]: the method lessons in these posts.
- [[strategy-decay]]: the rule that stopped working.
- [[time-in-the-market]]: the case against stepping in and out.
- [[adam-grimes]], [[cesar-alvarez]], [[peter-brandt]]
