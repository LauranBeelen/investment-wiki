---
type: concept
title: Trend following and breakouts
aliases: ["trend following", "breakout trading", "momentum trading"]
tags: [trading, systematic, momentum]
created: 2026-12-08
updated: 2026-12-08
---

# Trend following and breakouts

Two related approaches that buy what is already rising. A breakout strategy buys a stock as it makes a new high. A trend following strategy buys a stock that is above a moving average of its own past prices. Both hold for weeks or months, far longer than [[mean-reversion-trading]].

The definitions and rules on this page come from one interview with Cesar Alvarez, who added these strategies after 2013 to diversify away from mean reversion ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 39:53–40:24). He gives approximate figures from memory and no exact rules. See [[cesar-alvarez]].

## How it works

Alvarez separates the two ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:00:33–1:01:37):

| | Breakout | Trend following |
|---|---|---|
| Entry condition | The stock makes a new yearly or all-time high | The stock is above a moving average |
| Profit target | 50% or 75% | About 50% or 75% |
| Stop | Fixed, 10% or 15% | A trailing stop |
| Time limit | About six months | Not stated |
| Which candidates | The most volatile | The least volatile |
| Locator | 1:02:40–1:03:10, 1:43:30 | 1:03:10–1:03:41, 1:42:25 |

The locators refer to [[rayner-cesar-alvarez-interview|Alvarez 2024]]. He stresses that he no longer remembers the exact numbers ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:02:08).

- **Stops** for both sit between 10% and 20%, because a stock bought for its strength should not fall back straight away ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:04:11).
- **Profit targets** are there for a reason other than taking profit. Without one, a single holding such as Apple, Tesla or Nvidia can grow until the whole result depends on it. Selling at the target and often buying back soon after resets the position to normal size ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:04:42–1:06:46). See [[position-sizing]].
- **Ranking** by how much a stock has risen over three, six or nine months is common for both. For trend following he finds that choosing low volatility stocks gives good returns and much smaller drawdowns ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:42:25–1:43:30).

## A moving average on the whole market

A 200-day moving average of an index appears three times in the interview, as a simple switch:

- As a benchmark. One of the strategies he rotates among is "a brain dead strategy", a 200-day moving average rule on the fund SPY. If his other strategies cannot beat it, it gets the money ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:25:55–1:26:27).
- As a filter. His short strategy trades only when the market is below its 200-day average ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 49:41).
- As a fallback. If edges keep shrinking he may one day just follow such a rule ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:56:23).

He does not state the rule. The usual reading, hold the fund while its price is above the average and step aside when it is below, is general knowledge (unsourced).

A second practitioner bears on this. Adam Grimes says there is "no statistical edge to a moving average" and that he has not entered a trade at one in 15 years ([[rayner-adam-grimes-interview|Grimes 2023]], 1:09:57–1:10:28). He is speaking of a moving average as a level to buy at on a single chart. Alvarez uses one as a switch for the whole market, which is a different claim, and the Grimes interview does not address it. The conflict over moving averages as levels is on [[technical-analysis]].

His blog gives the one table the wiki has on the switch itself. From 1961 to 2014 the S&P 500 returned an annualized 11.0% on days above its 200-day average and 2.1% on days below, with standard deviations of 12.3% and 22.2%. He calls the gap in returns statistically insignificant and says it has faded in recent decades, which he does not show ([[grimes-200-day-moving-average|Grimes Oct 2014a]], paras. 11–14, table). The table sorts days; it does not simulate the rule Alvarez describes. The two men's statements are set against each other on [[moving-averages]].

## Evidence

None is shown.

- He says trend following is the easiest of his strategies to stay with, since a rising position is comfortable to hold. Breakouts are harder to enter, because the price has just risen ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 54:19–55:22).
- A breakout-style strategy of his on S&P 500 stocks stopped working for two years and he dropped it. In early 2024 he was researching a replacement ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:21:49–1:22:20, 1:53:48–1:54:19).
- He observes that momentum now builds and fades faster than in 1999, which he puts down to faster information ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 27:59–28:29).
- Grimes trades continuation by judgment instead of by rule: a strong move, a reluctant pause, an entry as the move resumes. He gives no rules and no results. See [[price-action-patterns]].

## Criticisms and limits

- **Recalled, not specified.** Every number in the table is "I think" or "somewhere around". None of this is precise enough to code.
- **One conflicted source.** He sells signals for strategies of this kind.
- **A strategy of this family failed on him**, by his own account, with no explanation beyond the edge disappearing. See [[strategy-decay]].
- **Chart tools without tests.** New highs and moving averages are among the tools on [[technical-analysis]], where the wiki holds no test of any of them. Alvarez says he tests everything and shows nothing.
- **Momentum at market scale.** Jeremy Grantham describes buying what is rising as what feeds bubbles ([[doac-grantham-bubble-warning|Grantham 2026]], 18:06). See [[market-bubbles]].

> [!warning] Conflict
> Grimes writes that short-term mean reversion in single stocks "is also why quantitative trend following systems have trouble with individual stocks" ([[grimes-death-and-golden-crosses|Grimes Sep 2014b]], para. 13). Alvarez trades trend following and breakout strategies on single stocks and describes them as part of his mix ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:00:33–1:01:37).
>
> They may not be describing the same horizon. Grimes's tests measure the days after a sharp close. Alvarez's rules aim at gains of 50% or more and give a breakout about six months, and he reports that one breakout strategy of his did fail. Neither shows a test of a trend rule on stocks, so neither is stronger. The research on momentum listed in [[source-suggestions-2026-12]] is where this would be settled.

## Gaps

- Published tests of momentum and trend following, which exist in the research literature. Titles are suggested in [[source-suggestions-2026-12]].
- A tested, exactly stated moving-average rule, with costs and taxes.
- A simulation of the 200-day switch with costs, dividends and the return on cash. See [[moving-averages]].

## Related

- [[mean-reversion-trading]]
- [[technical-analysis]]
- [[strategy-rotation-by-recent-performance]]: the same "follow recent strength" idea applied to strategies instead of stocks.
- [[time-in-the-market]]: the case against stepping in and out of the market.
- [[backtesting-pitfalls]]
- [[price-action-patterns]]: joining a move by judgment.
- [[moving-averages]]: uses and tests of the tool itself.
