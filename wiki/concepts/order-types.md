---
type: concept
title: Order types
aliases: ["market order", "limit order", "recurring order", "fractional shares", "stop order", "trailing stop"]
tags: [orders, brokers, execution]
created: 2026-12-07
updated: 2026-12-25
---

# Order types

An order is the instruction a customer gives a broker to buy or sell. Its type says at what price and when it may be carried out. Four beginner videos demonstrate market, limit, recurring and fractional orders in retail apps, and one automation video has an agent setting stop orders. All are tier 4, and none says what an order costs. One section gives the planned broker's own definitions, which are tier 1 for that broker's orders and nothing wider.

## How it works

### Market order

- Buys now, at the latest available price ([[crosshill-investing-2026-europe|Crosshill 2025]], 21:15). [[mark-tilbury|Tilbury]] compares it to a supermarket: "pay whatever price is on the tag right now" ([[tilbury-40-years-investing-knowledge|Tilbury Sep 2026]], 39:47).
- If the market is closed, the order goes through when it opens. Tilbury gives the hours as 9:30 a.m. to 4:00 p.m. Eastern time for US-listed stocks and 8:00 a.m. to 4:30 p.m. UK time for UK-listed ones ([[tilbury-40-years-investing-knowledge|Tilbury Sep 2026]], 40:50).
- Yang, in a Fidelity demonstration: a market order is carried out "as quickly as possible at whatever the market price is" once the market is next open. He places one for a share of Coca-Cola while it is closed ([[yang-stock-market-for-beginners|Yang Jan 2025]], 45:14–45:44).
- [[rayner-teo|Rayner Teo]]'s beginner course on trading sets four orders side by side, each with a use and a drawback: the market order, the limit order, the buy stop and the stop loss ([[rayner-stock-trading-course|Teo course 2019]], 25:51–32:32). Of the market order it says "you know for sure that you'll be in the trade okay guaranteed", at the cost of a worse price when the share moves fast ([[rayner-stock-trading-course|Teo course 2019]], 26:22). See the conflict under "When a stop or an order does not hold".

### Limit order

- Sets the highest price the buyer will pay, so that the buyer does not overpay ([[crosshill-investing-2026-europe|Crosshill 2025]], 20:44, 21:15). It buys at that price "or lower" ([[yang-investing-2026-beginners-guide|Yang 2025]], 22:04), and triggers automatically once the price is met ([[tilbury-40-years-investing-knowledge|Tilbury Sep 2026]], 40:18).
- Nothing is bought until the price gets there. With VOO at $610.18, Yang enters a limit of $600 and the app shows zero of one share purchased ([[yang-investing-2026-beginners-guide|Yang 2025]], 22:04–23:05).
- A limit order has a life. It can expire at the close of the session or stay good until a date; his app offers 15 February 2026. While it is open, the cash for it is set aside ([[yang-investing-2026-beginners-guide|Yang 2025]], 23:05, 24:10).
- Short-term traders use limit orders as entries. One practitioner's mean reversion strategies first bought at the close or the open and later with limit orders, and his short strategy sells at "a very high limit intraday" ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 45:33–46:05, 50:12). See [[mean-reversion-trading]].
- A [[day-trading|day trader]] who sells courses says he does not use market orders at all, only limit orders, and that with a wide gap between buying and selling prices he posts his sell order at the asking price and waits ([[cameron-level-2-market-data|Cameron Dec 2016]], 16:39, 28:39–29:11). What that gap is, and where an order is sent, is on [[order-book]].
- In Shiller's lecture a limit order gives "both quantity and price" ([[yale-shiller-exchanges-brokers-dealers-2011|Shiller exchanges lecture 2011]], 25:45) and may be "filled or partly filled" ([[yale-shiller-exchanges-brokers-dealers-2011|Shiller exchanges lecture 2011]], 26:51). He reports, without endorsing or testing it: "A lot of advisors say, never place a market order." ([[yale-shiller-exchanges-brokers-dealers-2011|Shiller exchanges lecture 2011]], 28:58).

### Fractional orders

- The buyer names an amount of money instead of a number of shares. $100 buys 0.16378 shares of VOO at $611 ([[yang-investing-2026-beginners-guide|Yang 2025]], 18:57, 20:00).
- One Apple share cost $190 in July 2023, and an app let the buyer put in as little as $1 ([[tilbury-68k-month-stocks|Tilbury 2023]], 05:38).
- In January 2025 Yang shows the same at Fidelity with $50 of Coca-Cola and of VOO. He finds on screen that an order sized in dollars is accepted only while the market is open, while an order in whole shares can be placed when it is closed ([[yang-stock-market-for-beginners|Yang Jan 2025]], 46:15–47:17).
- Call to Leap does not mention fractions and tells viewers to pick an ETF "within your price range" ([[call-to-leap-starting-from-zero|Call to Leap 2025]], 06:13).

### Recurring orders

- The app repeats a purchase on a schedule: every market day, week, two weeks or month. Yang sets up $200 every two weeks as an example ([[yang-investing-2026-beginners-guide|Yang 2025]], 20:30, 21:00).
- Tilbury sets a monthly amount and a day of the month, and calls the result dollar cost averaging ([[tilbury-40-years-investing-knowledge|Tilbury Sep 2026]], 41:21–42:24). See [[dollar-cost-averaging]].
- Crosshill uses no recurring order. He suggests a calendar reminder and a manual purchase each month ([[crosshill-investing-2026-europe|Crosshill 2025]], 21:45).

### Stop and trailing-stop orders

A stop order is an instruction to send a market order once the price reaches a set level. One broker defines it as "an instruction to submit a buy or sell market order if and when the user-specified stop trigger price is attained or penetrated" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2841). With a trailing stop on a sale, "as the market price rises, the stop price rises by the trail amount, but if the stock price falls, the stop loss price doesn't change" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2878). What that broker says these orders do and do not promise is in a section below.

- Yang names "trailing stop orders" and "stop limit orders" and says he will not cover them ([[yang-investing-2026-beginners-guide|Yang 2025]], 21:32).
- Herk's trading agent uses them as its exit rules. Its market-open run executes the planned trades and sets 10% trailing stops. Its midday run cuts positions that are down 7% and tightens the stops on winners ([[herk-claude-24-7-trader|Herk 2026]], 21:32, 22:04). The orders go to the broker Alpaca through its API. The video does not say what order type the entries use, and the entries themselves follow no stated rule. See [[llm-trading-agents]].
- [[cesar-alvarez|Cesar Alvarez]], who tests trading rules, uses a different stop for each kind of strategy: a fixed stop of 10% to 20% on breakouts, a trailing stop on trend following, and for mean reversion only a 50% stop plus a time limit that sells after about eight days whatever the price ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 57:58, 1:02:40–1:04:11). See [[trend-following-and-breakouts]].
- [[adam-grimes|Adam Grimes]], a chart trader who decides by judgment, puts a stop on every trade. For his pullback patterns it sits a little outside the pattern; he guesses that is 1.5 to 2 times the average true range. For his failure-test pattern it sits inside the bar that failed ([[rayner-adam-grimes-interview|Grimes 2023]], 1:28:34–1:30:40, 1:32:14). See [[price-action-patterns]].
- He then only tightens it. If the trade stalls he cuts the risk to 0.8 or 0.9 of the first amount; after a large bar in his favour the stop moves into that bar. He widens a stop in perhaps two trades in a hundred and never beyond where it started ([[rayner-adam-grimes-interview|Grimes 2023]], 1:32:44–1:33:46). He does not aim for a break-even stop, since his entry price is "just some number I made up" ([[rayner-adam-grimes-interview|Grimes 2023]], 1:31:43).
- He warns against tightening too fast, which produces "a constant string of very small losses which add up to a big loss" ([[rayner-adam-grimes-interview|Grimes 2023]], 1:07:19), and says his stop decisions cannot be reduced to rules ([[rayner-adam-grimes-interview|Grimes 2023]], 1:35:20).
- He often exits the whole position once the gain equals the amount first risked, which he says trades large wins for consistency ([[rayner-adam-grimes-interview|Grimes 2023]], 1:34:19).
- He enters pullbacks with a buy stop order ([[rayner-adam-grimes-interview|Grimes 2023]], 1:08:21). That is an order to buy once the price rises to a set level (unsourced; he does not define it).
- [[peter-brandt|Peter Brandt]], a futures trader, runs his whole method through orders that rest in the market. See [[classical-chart-patterns]].
  - **Entry.** A buy stop above a chart pattern, placed before the session opens. He places and changes orders once a day, in the late afternoon, and not while his markets trade ([[rayner-peter-brandt-interview|Brandt 2024]], 1:16:54, 1:19:30, 1:22:33).
  - **Good for the week.** He enters the orders on Sunday and leaves them standing ([[rayner-peter-brandt-interview|Brandt 2024]], 1:15:21).
  - **A stop attached to the entry.** The protective sell stop is tied to the entry order and becomes live the moment the entry fills. An order to take profit at the target follows, usually the same day ([[rayner-peter-brandt-interview|Brandt 2024]], 1:26:14–1:26:44).
  - **Where the stop goes.** Below the low of the last full day inside the pattern, then up to the low of the breakout day and the low of any retest ([[rayner-peter-brandt-interview|Brandt 2024]], 1:37:44–1:38:16, 1:43:01–1:44:35). He rejects trailing stops set at a multiple of the average true range and wants a stop to sit at a bar he can see ([[rayner-peter-brandt-interview|Brandt 2024]], 1:37:13).
  - **Touch, not close.** The stop acts as soon as the price reaches it. Waiting for the close could turn a loss of 30 basis points into 100 on a day of news ([[rayner-peter-brandt-interview|Brandt 2024]], 1:45:36–1:46:06).
  - **Break-even fast.** His "driving ambition" is a stop at his entry price within a week, and on half of each trade within a day or two ([[rayner-peter-brandt-interview|Brandt 2024]], 1:27:16, 1:35:40).
  - **A time exit.** Any trade showing a loss on Friday is closed before the weekend ([[rayner-peter-brandt-interview|Brandt 2024]], 1:28:17).
- A creator's trend-continuation setup enters at the close of a confirming candle and puts the stop below the low of a double bottom. In one example the stop sits a further average true range lower, which he describes as the average movement of the last 14 candles ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 35:27–36:00, 38:35–39:06). See [[pullback-to-broken-swing-level]].
- A second creator's setup buys at the open of the candle after a reversal candle, with the stop "a distance below" that candle's low. The distance is not given ([[rayner-stock-trading-course|Teo course 2019]], 1:01:53). His buy stop is an order that buys only once the price has risen to a set level, used to enter a breakout, with the risk that the price falls straight back ([[rayner-stock-trading-course|Teo course 2019]], 28:57–30:29). See [[trend-pullback-with-candle-trigger]].
- Ross Cameron, a day trader who sells courses, sets a maximum loss before every trade. His book says four things about stops ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]]). The amounts are on [[position-sizing]].
  - **Where it goes.** A stop "should not be arbitrary or based on a hunch". It sits at "a recent level of support or resistance" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:52:21). How to find such levels "goes beyond the scope of this book".
  - **Resting orders for those who cannot sell.** A trader who cannot bring himself to take a loss by hand can leave an automatic stop order with the broker ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:00:37–3:01:07).
  - **After a partial sale.** His next step up from one entry and one exit is to sell half at the target and "move their stop-loss to protect the profit on the remaining position" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:19:20).
  - **In his automated system** the exit was a 15 cent trailing stop ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 1:04:19). The system failed. See below.
  - **In a video of 2016** he says where it goes in one of his trades: "you set your stop at the low of the pullback" ([[cameron-level-2-market-data|Cameron Dec 2016]], 41:10). See [[low-float-momentum-pullback]].

> [!warning] Conflict
> Herk's tutorial puts a 10% trailing stop on every position and cuts at 7% down ([[herk-claude-24-7-trader|Herk 2026]], 21:32, 22:04). Alvarez says that in his tests of mean reversion strategies each tighter stop made the results worse and no stop was best, and he counts "you always have to have stops" among the things traders wrongly believe ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 56:56–57:58, 1:46:04).
>
> They are not describing the same strategy. Herk's entries are a language model's judgment. Alvarez's are tested rules of one family, and he keeps stops on his other strategies. Alvarez is the stronger source: tier 3 against tier 4, and he describes tests where Herk describes a setting. He shows no results, and he controls risk by keeping positions small instead. What the two establish together is that a stop is a rule to test for the strategy at hand, not a default. See [[mean-reversion-trading]] and [[position-sizing]].
>
> Adam Grimes is a third voice: a stop on every trade, moved only tighter ([[rayner-adam-grimes-interview|Grimes 2023]], 1:33:15–1:33:46). His trades are continuation patterns held for days, not mean reversion, so he does not contradict Alvarez's test. He is tier 3 like Alvarez and, like him, shows no figures.

> [!warning] Conflict
> Brandt works to have his stop at break-even within a week and moves half of each trade there within a day or two ([[rayner-peter-brandt-interview|Brandt 2024]], 1:27:16, 1:35:40). Grimes does not aim for a break-even stop, because his entry price is "just some number I made up" ([[rayner-adam-grimes-interview|Grimes 2023]], 1:31:43), and he warns that tightening too fast produces "a constant string of very small losses which add up to a big loss" ([[rayner-adam-grimes-interview|Grimes 2023]], 1:07:19).
>
> Neither source is stronger. Both are tier 3 interviews with the same host, both men trade by judgment, and neither shows what the practice did to his results. Their trades differ. Brandt enters breakouts from ranges weeks long and says the trades that pay are in profit from the first day ([[rayner-peter-brandt-interview|Brandt 2024]], 1:42:27–1:43:01). Grimes enters pullbacks and often takes profit at one unit of risk. Brandt also stops tightening once he is at break-even ([[rayner-peter-brandt-interview|Brandt 2024]], 1:27:47). Whether a quick move to break-even helps is a question to test for a given entry rule, like the stop itself.

### When a stop or an order does not hold

One day trader's account, at tier 4, of three ways an order fails to do what it says ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]]).

- **Halts.** US exchanges pause a share that moves too fast. By his account a move of more than 10% within five minutes brings a five-minute halt, and this kind is "very common" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:54:54–2:55:25). Halts pending news last longer, and one he calls a "T12" halt "can last for weeks or even months" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:55:25–2:55:56). Nobody can buy or sell while a share is halted, and "it could reopen far below your maximum acceptable loss" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:57:00). He gives no rule or source for the thresholds.
- **Halts, in more detail.** His video of 2016 describes the mechanism as he saw it then. A share has "volatility bands". Once the price is outside them it has 15 seconds to return, and if it does not, trading pauses for five minutes. He calls this the "limit up limit down" halt ([[cameron-level-2-market-data|Cameron Dec 2016]], 42:42–43:14, 43:44). The band in his example is 10%, and thresholds are looser in the first 15 minutes of the day ([[cameron-level-2-market-data|Cameron Dec 2016]], 44:15, 46:19). "When stocks get halted there's nothing we can do" ([[cameron-level-2-market-data|Cameron Dec 2016]], 42:42). He still buys just before a halt in one recording ([[cameron-level-2-market-data|Cameron Dec 2016]], 42:12–42:42). No rule is cited, and the figures are ten years old.
- **A halt on the way down, in his own trading.** In January 2021 he held about 10,000 shares bought at an average of $19.68 when the share was halted at $17.99. His sell order filled near $18.37 when trading resumed, for a loss of about $12,000. The price then fell to $12. "With 10,000 shares, that could have been a $70,000 loss" ([[cameron-biggest-red-day|Cameron Jan 2021]], 19:00–19:32). His daily goal at the time was $10,000 ([[cameron-biggest-red-day|Cameron Jan 2021]], 52:50).
- **Slippage.** He defines it as "the difference between the price you want or expect to pay" and "the actual price that you pay for the trade" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 1:05:52).
- **Slippage grows with the size of the order.** With 4,000 shares his orders fill at once. With 30,000 to 50,000 he cannot sell in one order without moving the price, so he sells in pieces and waits, and a gain can turn into a loss while he does ([[cameron-biggest-red-day|Cameron Jan 2021]], 45:01–45:33, 46:07, 06:00). When he does sell it is where a fall is obvious to everyone, and there "I'm getting slippage on the exit" ([[cameron-biggest-red-day|Cameron Jan 2021]], 47:08–47:38).
- **Orders that never fill.** In fast shares some of his buy orders were not executed at all "because the market jumped over my order", and those included some of what would have been the best trades ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 1:06:53).

The last two are why his automated system failed after a good backtest. See [[backtesting-pitfalls]]. Brandt says of futures that news can make a market cascade ([[rayner-peter-brandt-interview|Brandt 2024]], 1:46:06).

> [!warning] Conflict
> A beginner course tells its viewers that with the right number of shares, if the stop is hit, "you will lose a thousand dollars on the trade which is one percent of your trading account" ([[rayner-stock-trading-course|Teo course 2019]], 1:22:42). It also calls a market order a way to be in the trade "guaranteed" ([[rayner-stock-trading-course|Teo course 2019]], 26:22). The broker planned for the trader says of its own orders that a stop order "is not guaranteed a specific execution price and may execute significantly away from its stop price" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2841), and that a market order "may increase the likelihood of a fill" while it "provides no price protection" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2811).
>
> The broker is the stronger source. It describes its own orders, which makes it tier 1 for them, against a tier 4 lecture that simplifies for beginners. The course's arithmetic gives the planned loss. The actual loss can be larger when the price jumps past the stop, as with the halts above.

- **A lecture repeats the simple view.** With a share at $100 and a stop at $80, Shiller says, "at least I know I can't lose more than 20% of my investment" ([[yale-shiller-exchanges-brokers-dealers-2011|Shiller exchanges lecture 2011]], 27:56). He discusses no fill price. The broker's own definition above says a stop is not guaranteed a price, and it remains the stronger source on how a stop behaves; see the conflict note in this section.

### One broker's own definitions

[[interactive-brokers|Interactive Brokers]], the broker planned for the trader, publishes a catalogue of its order types. Nine sections of it were read. This is the firm's description of its own orders as of 9 December 2026. How its practice simulator treats the same orders is on [[paper-trading]].

- **Market.** "A Market order is an order to buy or sell at the market bid or offer price." It "provides no price protection and may fill at a price far lower/higher than the current displayed bid/ask" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2811).
- **Limit.** "An order to buy or sell at a specified price or better." It "does not guarantee a fill" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2826).
- **Stop.** Once triggered it is a market order. It "is not guaranteed a specific execution price and may execute significantly away from its stop price" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2841).
- **Stop-limit.** At the trigger it becomes a limit order. That removes the price risk "but exposes the investor to the risk that the order may never fill even if the stop price is reached" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2860).
- **Trailing stop.** When the trailing level is hit, "a market order is submitted" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2878).
- **Bracket.** "A BUY order is bracketed by a high-side sell limit order and a low-side sell stop order", each for the same quantity as the entry ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 2910–2911).
- **Where a stop waits.** "Interactive Brokers may simulate certain order types on its books and submit the order to the exchange when it becomes marketable" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2842). Which exchanges take a stop as their own order type is listed on a page per exchange, not captured.
- **What triggers it.** For shares the default is the last traded price: one trade at or through the stop, with that price within the quoted bid and ask or within 0.5% outside them ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], paras. 165 and 174–176). This holds only for stops the broker holds. The method "may be ignored if the order is handled natively by the exchange" ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], para. 156).
- **Regular hours only, in US shares.** A stop "will also only be triggered if the primary exchange on which the stock trades is open, is holding regular trading hours, and has a valid bid/ask quote", unless the order is set to work outside regular hours ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], paras. 177 and 9).
- **A short spike can trigger it.** "Stop orders may be triggered by a short-lived, dramatic price change", and the price may return to its earlier level the same day ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], para. 239).
- **During the broker's nightly reset** orders it holds itself "will be delayed until the reset is complete" ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], para. 526).
- **Outside regular hours** an order works only if the customer enables that, per order or as a default ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3021).
- **Changing an order** counts as cancelling it and placing a new one, so a minimum commission can apply a second time ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 588).
- **Fractional shares** are offered. In US shares the commission on one is the greater of 1% of the trade value or USD 0.01 ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 281 and 578).

This page's reading. The broker's definitions agree with the day trader's account above on the main point: a stop promises a trigger and not a price. They add a choice the creator sources never mention. A stop-limit caps the price and may not fill at all, which is the trade-off behind the buy orders that never filled in Cameron's automated system. The bracket is the arrangement Brandt describes, a stop and a target tied to the entry. None of this is measured: the broker says what its orders are, not how they have performed. The trigger rules add two cases in which a stop held by the broker waits: outside regular hours by default, and during the nightly reset.

## Evidence

There is none beyond demonstration and definition. Four videos show orders being placed in a retail app, and they are listed under "In practice". One broker's own definitions are in the section above. No source measures what an order type costs or saves, and no source cites a study or an exchange's rules.

One study bears on why stops are used at all: left to themselves, investors at a discount broker from 1987 to 1993 sold shares that were up far more readily than shares that were down ([[odean-reluctant-to-realize-losses-1998|Odean 1998]], pp. 9 and 12). It tests no stop order and no selling rule. See [[investor-behaviour]].

One study adds measured spreads and a way to see a limit order. On the New York Stock Exchange from December 2002 to July 2003 the effective half-spread, which is what a market order paid against the midpoint of the quotes, averaged 3.63 basis points in the largest fifth of stocks and 14.50 in the smallest ([[hendershott-jones-menkveld-algorithmic-trading-2011|Hendershott, Jones and Menkveld 2011]], p. 17). The same paper describes a resting limit order as an option given to the rest of the market, which is taken up when the order has gone stale ([[hendershott-jones-menkveld-algorithmic-trading-2011|Hendershott, Jones and Menkveld 2011]], pp. 3–4). It gives no figure for how often limit orders go unfilled. See [[trading-costs]].

## Criticisms and limits

> [!warning] Conflict
> Crosshill says he normally teaches a limit order, to avoid overpaying, and uses a market order in the video only "for simplicity" ([[crosshill-investing-2026-europe|Crosshill 2025]], 20:44, 21:15). Tilbury says that for long-term investing he "always" uses the default market order ([[tilbury-40-years-investing-knowledge|Tilbury Sep 2026]], 40:18), and Call to Leap picks a market order "to keep things simple" ([[call-to-leap-starting-from-zero|Call to Leap 2025]], 11:54). All are tier 4 and none gives a figure for what either choice costs, so neither view is the stronger.

- A demonstration shows how an app works. It shows nothing about returns or about the quality of the price obtained.
- Tilbury's walkthrough is of his sponsor's app. Crosshill notes that Trading 212's home screen, with its most-traded stocks and top winners and losers, is built for active traders and should be ignored by a long-term investor ([[crosshill-investing-2026-europe|Crosshill 2025]], 20:13).
- Herk's stops sit under entries chosen by a language model's "best judgment", in a live account, with no test of whether the 10% and 7% levels help. This is looser than the trader rules in this repo allow.
- Brandt's statement that a trade at a loss on Friday usually shows a larger loss the next week is offered as experience, with no count ([[rayner-peter-brandt-interview|Brandt 2024]], 1:54:53). It could be tested.

## In practice

The demonstrations, with the figures spoken:

| Source | App | Recorded before | What is shown |
|---|---|---|---|
| [[yang-investing-2026-beginners-guide\|Yang 2025]], 18:57–23:38 | Robinhood (US) | 28 November 2025 | A $100 fractional order (not sent), a recurring order (not sent), a limit order at $600 (placed), then one share of VOO bought at market with the price at $610.47 |
| [[crosshill-investing-2026-europe\|Crosshill 2025]], 20:13–21:15 | [[trading-212\|Trading 212]] | 9 October 2025 | €50 of the iShares Core S&P 500 ETF at market, on the euro listing of the German stock exchange, with one share at €589 |
| [[tilbury-40-years-investing-knowledge\|Tilbury Sep 2026]], 39:16–42:24 | eToro (the sponsor) | 30 September 2026 | A market order for Tesla and a monthly recurring order; the limit order is explained and not placed. No amounts are spoken |
| [[call-to-leap-starting-from-zero\|Call to Leap 2025]], 11:24–11:54 | Not named | 6 April 2025 | One share of SCHD at market, "around 20 something dollars" |

Crosshill's fill is captioned as "0.0476012 shares at 589.90 per share". Those figures multiply to about €28, not €50, so one of them is garbled ([[crosshill-investing-2026-europe|Crosshill 2025]], 21:15).

## Gaps

What the sources do not cover:

- **Costs in the demonstrations.** None of the app videos gives a commission in money terms. Their only statements are the sponsored brokers' "no commissions" and "0% commission on stocks" ([[tilbury-68k-month-stocks|Tilbury 2023]], 06:41; [[tilbury-40-years-investing-knowledge|Tilbury Sep 2026]], 11:54).
- **Costs at the planned broker.** Its published commissions and currency charges are on [[interactive-brokers]]. No source compares brokers' costs.
- **Spreads.** One day trader describes the difference between buying and selling prices; see [[order-book]]. One study measures it for one group: for households at a US discount broker, on trades of more than $1,000 between 1991 and 1996, the spread cost of buying and selling again fell from 1.1% to 0.9% and commissions from 3.3% to 2.5% ([[barber-odean-online-investors-2002|Barber and Odean 2002]], p. 11). No source measures it for the years since. One broker states its charge for converting currency; see [[interactive-brokers]].
- **Order routing.** One day trader's account of where an order is sent is on [[order-book]]. What the planned broker says about its own routing is there too. How a fractional share is held is not covered.
- **How stop orders behave** when a price falls fast, and what they cost. One day trader describes halts and slippage above, and the planned broker states its trigger rules and its warnings in a section above. The exchanges' own rules on halts have not been read.
- **Interactive Brokers.** No demonstration uses the broker the owner plans to trade through. See [[interactive-brokers]].
- **Orders attached to other orders.** Brandt's stop goes live when his entry fills. The planned broker defines a bracket order for this; see above. What happens to the attached orders when the entry fills only in part has not been read.

## Related

- [[mean-reversion-trading]], [[position-sizing]]: where a stop-loss is disputed.
- [[order-book]]: the buying and selling prices an order meets, depth, routing and hidden orders.
- [[dollar-cost-averaging]] and [[monthly-index-fund-investing]]: what recurring orders are used for.
- [[index-funds]] and [[etfs-for-european-investors]]: what is being bought, and in which listing currency.
- [[trading-212]], [[interactive-brokers]]: the brokers.
- [[llm-trading-agents]]: order handling by an automated agent, and the repo's trader rules.
- [[leverage]]: margin calls, where the broker sells without an order from the customer.
- [[technical-analysis]]: trading methods that depend on entry and stop levels.
- [[price-action-patterns]]: the patterns Grimes places these stops around.
- [[classical-chart-patterns]]: the patterns Brandt places his orders around.
- [[risk-reward-ratio]]: the stop and the target taken together.
- [[backtesting-pitfalls]]: slippage and unfilled orders in a test.
- [[paper-trading]]: how one broker's simulator treats stops and fills.
- [[cameron-rules-against-practice]]: one day trader's halt and stops on his worst day, set beside his rules.
