---
type: strategy
title: Pullback in an uptrend with a candle trigger
aliases: ["T.A.E. framework", "trend, area of value, entry trigger", "moving-average pullback"]
status: idea
approach: trading
instruments: [stocks]
horizon: days to weeks
tags: [trading, technical-analysis, trend, pullback, moving-averages, candlesticks]
created: 2026-12-11
updated: 2026-12-19
---

# Pullback in an uptrend with a candle trigger

A setup taught in one creator's beginner course. Buy a stock that is above its 200-period moving average, after it has fallen back to support, a trend line or a shorter moving average, when a reversal candle appears there. Its author calls it a framework of trend, area of value and entry trigger.

**Status: idea.** The one source is tier 4: a course by a seller of trading education, with no test and with examples he says he picked because they worked. It is recorded for two reasons. Its trend test and its market filter are stated as exact rules, which a program could apply as they stand. And the wiki already holds published tests that bear on one of its parts. Nothing supports the claim that it makes money. Under the trader rules in `CLAUDE.md` it would need the status `backtested` before any paper trading.

Locators on this page are to [[rayner-stock-trading-course|Teo course 2019]] unless another source is named.

## Thesis

Why it should work, as the source argues it:

- A stock above its 200-period moving average is in an uptrend, and "there's a good chance that the stock would continue to trend higher" ([[rayner-stock-trading-course|Teo course 2019]], 45:24).
- An uptrend is better bought after a fall than at its high. The comparison is to oranges at full price against oranges in a sale ([[rayner-stock-trading-course|Teo course 2019]], 47:58).
- A reversal candle at that point shows that "the buyers are in control" ([[rayner-stock-trading-course|Teo course 2019]], 55:13).
- When the index is in an uptrend, most stocks are too ([[rayner-stock-trading-course|Teo course 2019]], 1:34:31–1:35:01).

Who is on the other side: the source does not say. It gives no reason why the pattern should pay, who loses when it does, or why it would keep paying once widely taught.

How the wiki's other sources bear on it:

- **The average as a place to buy.** [[adam-grimes|Adam Grimes]] tested what happens around moving averages and found "absolutely no evidence validating moving averages as important levels" ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], paras. 11, 13). The small pattern he did find in stocks was short-term mean reversion, and it appeared just as well without the average. See [[moving-averages]] and [[mean-reversion-trading]].
- **The average as a trend test.** For the [[s-and-p-500|S&P 500]] from 1961 to 2014, days above the 200-day average returned more than days below it, by a gap Grimes calls likely to be luck ([[grimes-200-day-moving-average|Grimes Oct 2014a]], para. 11). That table is about an index and does not test a rule. See [[moving-averages]].
- **The same filters in a tester's hands.** Cesar Alvarez says trend following buys a stock that is above a moving average, and he switches one of his strategies on and off with the market's 200-day average ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:03:10–1:03:41, 49:41). He gives no rules and no results. See [[trend-following-and-breakouts]].
- **The same family as another creator's setup.** [[pullback-to-broken-swing-level]] also waits for a fall back to a level inside a trend and enters on a reversal shape. The two are compared below.
- **Pullbacks by judgment.** Grimes trades pullbacks as his main trade and says exact rules for them are "impossible" to give ([[rayner-adam-grimes-interview|Grimes 2023]], 56:24–56:56, 1:04:40–1:05:44). See [[price-action-patterns]].

## Rules

| Element | As stated | How far it is a rule | Locator |
|---|---|---|---|
| Markets | Stocks. The examples are large US companies. He says the time frame does not matter | This page takes daily bars | 1:06:06 |
| Stock screen | Earnings and net income that have grown quarter on quarter and year on year | In outline. No threshold and no data source | 42:50–43:20 |
| Market filter | Buy only while the S&P 500 is above its 200-day moving average. Otherwise hold cash | Exact | 1:35:01 |
| Trend | The stock's price is above its 200-period moving average | Exact, once it is settled whether the close or any price within the bar counts | 46:56, 58:48 |
| Area of value | Support, earlier resistance, a rising trend line or a moving average: the 50 in a "healthy trend", the 10 or 20 in a strong one, the 100 or 200 in a weak one | Judgment. He says it is "always an area". A version tied to one average could be coded, with a width still to be chosen | 48:29, 51:04–51:35, 1:09:15 |
| Trigger | A hammer or a bullish engulfing pattern at the area. He also accepts candles that only resemble them | The shapes are described and not measured | 54:42–55:13, 56:45–57:16, 1:07:42–1:08:13 |
| Entry | At the open of the candle after the trigger | Exact | 1:01:53 |
| Stop | "a distance below" the low of the trigger | The distance is not given | 1:01:53 |
| Size | 1% of the account at risk. Shares are that amount divided by the distance from entry to stop | Exact | 1:15:27–1:15:59, 1:18:02 |
| Exit | Not covered. In the one worked example, at the next levels where selling may appear, in two parts | Judgment | 1:01:53–1:02:25, 1:23:43–1:24:14 |

He teaches the long side only and says short selling is for the more advanced ([[rayner-stock-trading-course|Teo course 2019]], 59:20).

Not specified by the source:

- Any exit rule: a target, a trailing stop or a time limit.
- How far below the trigger's low the stop goes.
- How wide the area of value is, and which of the four kinds applies when they disagree.
- Measurements for the two candle shapes: how long a wick, how large a body.
- How many days to wait for a trigger once the price is in the area, and what cancels a setup.
- The number of open positions and a limit on their total. With the source's own figures one position is 23.5% of the account. See "Failure modes and costs".
- Costs.

### Beside the other pullback idea

| | This page | [[pullback-to-broken-swing-level]] |
|---|---|---|
| Source | A beginner course of 2019 | A tutorial of 2021 |
| Trend | Price above the 200-period moving average | Swing highs and lows on a higher time frame, partly by eye |
| Where to buy | Support, a trend line or a moving average | The last swing level the trend broke through |
| Trigger | One or two candles | A double bottom, then a rising candle |
| Stop | Below the trigger's low, distance open | Below the double bottom, in one example a further average true range lower |
| Target | None | The previous swing high |
| Size | 1% of the account at risk | No figure |
| Result claimed | None in numbers | About half winners at two to one |

The older page has the target this one lacks, and this one has the trend test and the size rule the older page lacks. Neither source refers to the other.

## Evidence

None.

- **The claims.** The trend rule "will keep you on the right side of the markets more often than not" ([[rayner-stock-trading-course|Teo course 2019]], 47:26). The framework is "powerful" ([[rayner-stock-trading-course|Teo course 2019]], 1:03:57). No figure goes with either.
- **The examples.** Five charts and one worked trade, chosen by the author: "all the charts that i'm sharing with you right now they are cherry pick i repeat they are cherry picks" ([[rayner-stock-trading-course|Teo course 2019]], 1:03:26). He points out one losing signal ([[rayner-stock-trading-course|Teo course 2019]], 1:05:29).
- **Tests of its parts, elsewhere in the wiki.** Grimes's posts are against the moving average as a place to buy and undecided on it as a trend test. They are listed under "Thesis". No source in the wiki tests a candle shape, a support level or a trend line.
- **A later product.** The description of the video links a paid "Pullback Stock Trading System". In 2024 its author says that Cesar Alvarez coded all of his trading systems and ran his backtests ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 00:00, 03:36). Whether any of those systems is this framework, and what the tests showed, the wiki cannot say.

## Failure modes and costs

- **Judgment in two of the three steps.** An area drawn by eye and a trigger accepted when it only resembles the shape can both be fitted to the chart afterwards. A test has to fix them in advance and label each bar from the bars before it. See [[backtesting-pitfalls]].
- **No exit.** The result of any test would depend mostly on a rule the source does not give.
- **The stop is not a cap.** The source states the loss at the stop as a fixed sum ([[rayner-stock-trading-course|Teo course 2019]], 1:22:42). The planned broker says of its stop orders that one "is not guaranteed a specific execution price and may execute significantly away from its stop price" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2841). A share held overnight can open beyond the stop. See [[order-types]].
- **Large positions from a small risk.** With an entry at $47 and a stop at $45, risking 1% of $100,000 buys 500 shares, which is $23,500 or 23.5% of the account ([[rayner-stock-trading-course|Teo course 2019]], 1:21:42–1:22:12; this page's arithmetic). Five such positions would exceed the account. The source sets no limit. See [[position-sizing]].
- **One filter, many stocks.** When the index is above its average, many stocks pass the trend test together, and they tend to fall together (unsourced). The source's own reason for the market filter is that stocks move with the index ([[rayner-stock-trading-course|Teo course 2019]], 1:34:31–1:35:01).
- **Costs.** The source explains the gap between buying and selling prices as a cost and then leaves it out of its examples ([[rayner-stock-trading-course|Teo course 2019]], 23:14). What a trade costs at the planned broker is on [[interactive-brokers]].
- **Tax.** For Swiss direct federal tax, the administration's safe harbour for tax-free private capital gains requires that securities sold were held for at least six months ([[estv-circular-36-securities-trading-2012|ESTV circular 36]], para. 10). Trades held for days or weeks fall outside it, and the case is then judged as a whole ([[estv-circular-36-securities-trading-2012|ESTV circular 36]], para. 15). See [[professional-securities-trading-switzerland]].

## Data needed

- Daily bars with open, high, low and close for a set of stocks over many years, including companies that later left the market.
- The S&P 500 over the same years, for the market filter.
- Quarterly earnings, if the stock screen is kept.
- Buying and selling prices, or a cost model that stands in for them.
- Where to get this is open. The planned broker's prices for live data are on [[interactive-brokers]]; past data is not covered.

## Test record

None. No backtest or paper result exists for this page.

Before a test, the open points under "Rules" have to be settled, the exit above all. How tests mislead is on [[backtesting-pitfalls]].

## Related

- [[rayner-stock-trading-course]]: the source.
- [[rayner-teo]]: its author.
- [[pullback-to-broken-swing-level]]: another creator's pullback setup.
- [[moving-averages]]: the only tests the wiki holds on the tool this setup leans on.
- [[technical-analysis]], [[price-action-patterns]]
- [[trend-following-and-breakouts]]: a moving average on a stock and on the whole market, in a tester's account.
- [[position-sizing]], [[risk-reward-ratio]], [[order-types]]
- [[backtesting-pitfalls]]
- [[finance-video-red-flags]]: how the source is sold.
- [[low-float-momentum-pullback]]: a day trader's pullback entry in small news stocks.
