---
type: strategy
title: Pullback to a broken swing level
aliases: ["trend continuation trade", "pullback to a broken level"]
status: idea
approach: trading
instruments: [stocks, etfs]
horizon: intraday to days
tags: [trading, technical-analysis, trend, pullback, day-trading]
created: 2026-12-08
updated: 2026-12-19
---

# Pullback to a broken swing level

A trend-continuation setup taught in one creator tutorial. Read the trend on a higher time frame, wait for price to come back to the last swing level that the trend broke through, and enter there on a double bottom in an uptrend or a double top in a downtrend.

**Status: idea.** The one source is tier 4: a tutorial by a seller of trading mentorship, with no test and three examples he chose himself. It is recorded because it is the first setup in the wiki that states an entry, a stop and a target together, which makes it a candidate for a first test. Nothing supports the claim that it makes money. By the author's own account the step that defines the trend cannot be made fully objective, so it is not yet precise enough to code. Under the trader rules in `CLAUDE.md` it would need the status `backtested` before any paper trading.

The page is framed for stocks and funds, which is what the wiki covers. Two of the source's three examples are a currency pair and a cryptocurrency; they stay on [[trading-channel-day-trading-strategy]].

## Thesis

Why it should work, as the source argues it:

- Trading in the direction of the higher time frame's trend puts the trader "on the right side of the market" ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 26:06).
- A level that the trend has broken through is "one of the most likely places for a market to continue in trend" ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 30:47).
- A second test of a low that fails to close below it, followed by a rising candle, shows buyers taking control there ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 30:47, 35:27).

Who is on the other side: the source does not say. It gives no reason why the pattern should pay, who loses when it does, or why it would keep paying once widely taught.

How the wiki's practitioners bear on it:

- Adam Grimes trades pullbacks within a trend as his main trade, by judgment, and says exact rules for them are "impossible" to give ([[rayner-adam-grimes-interview|Grimes 2023]], 56:24–56:56, 1:04:40–1:05:44). See [[price-action-patterns]].
- Peter Brandt takes the opposite entry, buying the breakout itself with a resting order and not the return to it ([[rayner-peter-brandt-interview|Brandt 2024]], 1:22:33). See [[classical-chart-patterns]].
- A second creator teaches a setup of the same family: a fall back to support, a trend line or a moving average in a stock that is above its 200-period average, entered on a reversal candle ([[rayner-stock-trading-course|Teo course 2019]], 58:48–1:00:22). The two are set side by side on [[trend-pullback-with-candle-trigger]].

## Rules

| Element | As stated | How far it is a rule | Locator |
|---|---|---|---|
| Markets | "All different markets" and all time frames, by his claim | This page limits it to stocks and funds | 03:07, 32:20 |
| Time frames | The chart traded and the next one up: 5 and 15 minutes, 15 minutes and one hour, one hour and four hours, four hours and daily | Exact | 24:33–25:04 |
| Trend | On the higher chart. An uptrend holds while price has not closed below the low of the last confirmed pullback. A pullback low is confirmed once price closes above the previous high | Close to exact, apart from what counts as a pullback: "more than two candles" and "a decent pullback" | 04:44–05:47, 13:02, 18:13–18:46 |
| Level | The last major swing high that the uptrend broke through, drawn as a zone. Two nearby levels are merged | Judgment. The width of the zone is not defined | 26:06–26:37, 34:24 |
| Trigger | On the lower chart, inside the zone: a low, a bounce, then a return into the area between the lowest candle bodies and the lowest wick of that low, with no close below it, then a green candle | Close to exact | 29:45–30:47, 35:27 |
| Entry | At the close of the green candle | Exact | 35:27 |
| Stop | Below the lowest low of the double bottom. In one example, a further average true range of 14 candles below that | Two versions | 35:27–36:00, 38:35–39:06 |
| Target | The previous major swing high; the lower one where two are close | Exact once the levels are fixed | 36:00, 39:06 |
| When not to trade | After the last pullback level has broken and no new trend has formed, until one side breaks | In outline | 21:57–23:31 |
| Size | An amount small enough to lose without emotion | No figure | 41:40–42:10 |

Locators are to [[trading-channel-day-trading-strategy|Trading Channel 2021]]. He states the trigger for the short side and says the long side mirrors it. Short trades reverse every element; selling stocks short has its own mechanics, which are on [[short-selling]].

Not specified by the source:

- A definition of an "impulsive move" and of the smallest pullback that a program could apply. He says there is no way to make this "completely objective" ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 04:13, 33:22).
- How wide the zone is.
- How long to wait for the trigger, and what cancels a setup.
- Which of the two stops applies.
- What happens at the end of the trading day. One example is held through a gap between sessions ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 39:36).
- The smallest ratio of target to stop worth taking. His examples reach 2.3 and 2.4 to 1 ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 31:49, 36:00).
- Position size, the number of open positions, and any limit on losses in a day.
- Costs.

## Evidence

None.

- **The claim.** He says the setup wins a little under half the time at two to one ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 40:37). Taken at face value that is a gain of 0.5 units of risk per trade at 50% winners and 0.35 at 45%, before costs (this page's arithmetic). That would be a large edge. The only support offered is "my own point of view and my own trading" ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 31:18).
- **Three examples, all winners,** chosen by the author, and one trade whose outcome is shown after an edit ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 02:04–02:35). He says of chart examples on YouTube that people cherry-pick them and "i do it too" ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 11:58).
- **No test elsewhere in the wiki.** No source tests a pullback rule or a double bottom. Grimes's sort of 800 to 1,000 of his own trades found that how good a setup looked made "no difference whatsoever" to the result ([[rayner-adam-grimes-interview|Grimes 2023]], 1:01:05), which is a caution against trusting the look of the three examples.

## Failure modes and costs

- **Hindsight in the trend step.** A pullback low is known only after the next new high ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 05:47). That is workable in real time, but on a finished chart every such low is already visible, and the source's trends are all drawn that way. A test has to label each bar using only the bars before it. See [[backtesting-pitfalls]].
- **Losses cluster where the rule cannot see.** He says all the losses come in consolidation, which by his own rule is recognised only once a level has broken ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 22:28–22:59).
- **Judgment returns through the zone.** A zone drawn by eye can be widened after the fact to include the entry. He remarks on one chart that he had widened it ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 26:37).
- **Costs on short time frames.** The source mentions none. On a five-minute chart the stop is small, so the gap between buying and selling prices and the commission take a large share of each unit of risk (unsourced).
- **Gaps between sessions.** One of the source's examples opens lower after a break between sessions without reaching the stop ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 39:36). What a stop order does when the price opens beyond it is listed as a gap on [[order-types]].
- **The odds of the time frame.** A practitioner says the statistics are against day traders. See [[day-trading]].
- **Tax.** For Swiss direct federal tax, the administration's safe harbour for tax-free private capital gains requires that securities sold were held for at least six months ([[estv-circular-36-securities-trading-2012|ESTV circular 36]], para. 10). Trades held for hours or days fall outside it, and the case is then judged as a whole ([[estv-circular-36-securities-trading-2012|ESTV circular 36]], para. 15). See [[professional-securities-trading-switzerland]].

## Data needed

- Intraday price bars, from five minutes to one hour, and daily bars, for a set of liquid stocks and funds over several years, including companies that later left the market.
- Buying and selling prices, or a cost model that stands in for them.
- Where to get this is open. The planned broker's prices for live data are on [[interactive-brokers]]; past data is not covered.

## Test record

None. No backtest or paper result exists for this page.

Before a test, the open points under "Rules" have to be settled. How tests mislead is on [[backtesting-pitfalls]].

## Related

- [[trading-channel-day-trading-strategy]]: the source.
- [[trend-pullback-with-candle-trigger]]: a second creator's pullback setup, compared there.
- [[price-action-patterns]]: pullbacks as a discretionary trader describes them.
- [[classical-chart-patterns]]: the breakout entry, and the classical shapes the double bottom belongs to.
- [[technical-analysis]]
- [[day-trading]]
- [[backtesting-pitfalls]]
- [[order-types]], [[position-sizing]], [[short-selling]]
- [[finance-video-red-flags]]: how the source is sold.
