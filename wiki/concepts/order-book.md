---
type: concept
title: Order book
aliases: ["level 2", "level two", "market depth", "bid and ask", "bid-ask spread", "time and sales", "tape reading", "order routing", "dark pool", "market maker"]
tags: [trading, market-structure, orders, day-trading, costs]
created: 2026-12-09
updated: 2026-12-09
---

# Order book

The order book is the list of orders waiting to buy and to sell a share, each with a price and a size. The best of them make the quote most apps show: the bid, the highest price a buyer is offering, and the ask, the lowest price a seller will accept. The gap between the two is the spread. Everything on this page comes from one source: Ross Cameron, a day trader who sells courses, in a video of 2016 and in his book of 2024. Both are tier 4 and cite no rule, exchange document or study. The page is kept because the terms decide what an order costs and whether it fills, which the planned trader will have to model. Treat it as vocabulary and as a list of claims to check.

## How it works

### Bid, ask and spread

- The ask is "the lowest amount that one or more sellers are willing to accept for their shares". He compares the market to an auction ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:11:41).
- The spread is the difference between bid and ask: 20 cents when a share is quoted at $11.57 by $11.77. Some shares trade a cent apart and others 25 to 50 cents or more; the caption runs the two figures together as "2550" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:12:13–2:12:46).
- By his account exchanges set the smallest step: one cent for a share priced over $1, and a hundredth of a cent below $1 ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:12:46–2:13:18). He names no rule.
- A buyer has two choices. Post an order at the bid and wait for a seller, or buy at once from a seller at the ask and "pay a little bit more" ([[cameron-level-2-market-data|Cameron Dec 2016]], 05:45–06:17). A seller has the same two choices in reverse.
- A wide spread "typically reflects low participation of buyers and sellers" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:13:48–2:14:19).
- A wide spread is a cost. On a share quoted $4.70 by $4.90 he notes that 10,000 shares put $2,000 between the two prices ([[cameron-level-2-market-data|Cameron Dec 2016]], 28:39). That spread is about 4% of the price (this page's arithmetic).

### Depth: level 1 and level 2

- Level 1 data is the bid and the ask alone. Level 2, "also known sometimes as Market depth", adds the orders waiting behind them, with their sizes ([[cameron-level-2-market-data|Cameron Dec 2016]], 00:00–01:01).
- Sizes are displayed in hundreds of shares ([[cameron-level-2-market-data|Cameron Dec 2016]], 04:43).
- What depth is for, in his example: someone selling 10,000 shares can see whether a buyer of that size is waiting. If only 100 shares are bid at the best price, the rest of the order sells at lower prices ([[cameron-level-2-market-data|Cameron Dec 2016]], 04:11–05:14).
- The spacing of the price levels shows how far one order can move the price. With levels a cent apart the price moves slowly. With levels spaced out, one 10,000-share order can take a $10 share to $9.64 ([[cameron-level-2-market-data|Cameron Dec 2016]], 06:17–06:48).

### Thin and thick markets

- **Thick.** A large company with many market makers and many investors. A 200,000-share order in Bank of America, about $3 million, would not move its price a cent ([[cameron-level-2-market-data|Cameron Dec 2016]], 11:57–12:30). He calls such shares "great vehicles for long-term investment because they're lower risk", and unattractive for day trading ([[cameron-level-2-market-data|Cameron Dec 2016]], 11:26–11:57).
- **Thin.** A small company with few shares available to trade and few standing orders. A buyer of 100,000 shares could not be filled "at any realistic price", and with strong demand the price can move 50% to 100% in a day ([[cameron-level-2-market-data|Cameron Dec 2016]], 09:23–09:54).
- "The desires of an investor are almost the opposite of the desires of a day trader" ([[cameron-level-2-market-data|Cameron Dec 2016]], 11:57). The thin market he seeks is the one an investor is advised to avoid.
- Liquidity, in his book's words, is "market makers posting orders to buy and sell shares as well as individual investors placing orders". A share can have very high volume relative to its own average and still too little liquidity to trade ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:17:29).

### Market makers

- Market makers post both a bid and an ask and profit "by selling shares back and forth across the spread" ([[cameron-level-2-market-data|Cameron Dec 2016]], 08:51, 14:06). The book calls them middlemen in "a business of arbitrage" who "have an incentive to keep the spreads larger", held in check by competition among them ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:14:51–2:15:23).
- They carry the risk that news moves the price while they hold shares ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:15:23).
- US shares were quoted in fractions until 2001, when an eighth was 12.5 cents. He says thinly traded shares have had wider spreads since the change to cents, because market makers have less reason to quote them ([[cameron-level-2-market-data|Cameron Dec 2016]], 08:20–09:23).
- When a share turns volatile, he says, market-making algorithms "turn off" and spreads widen ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:15:55–2:16:58). He gives no evidence. See [[day-trading]].

### Routes and fees

- An order reaches the market through a route. The ones he lists are NYSE, NASDAQ, ARCA, BATS and EDGX ([[cameron-level-2-market-data|Cameron Dec 2016]], 16:39–17:12).
- Each route charges a fee per share, and some pay a rebate to orders that add liquidity ([[cameron-level-2-market-data|Cameron Dec 2016]], 14:38–15:08). His broker's platform lists the fee or credit for each ([[cameron-level-2-market-data|Cameron Dec 2016]], 17:12–17:43). No amount is given.
- A customer can pick the route or let the broker pick. Brokers call the second "smart" routing ([[cameron-level-2-market-data|Cameron Dec 2016]], 15:08, 17:43–18:14).
- **His claim about automatic routing.** A broker may send orders to a venue with which it has "an arranged discount rate", which "may be good for the broker but it may not be good for you". It may also try first to match the order inside the firm, so that the order never reaches the open market. He says both slow the order down ([[cameron-level-2-market-data|Cameron Dec 2016]], 18:14–18:45). See [[investment-industry-incentives]].
- An order sent to one venue is passed on when another has the best price, because market makers "have an obligation to give you the fill at the current best bid" ([[cameron-level-2-market-data|Cameron Dec 2016]], 19:18–19:49). He does not name the rule.
- He uses limit orders and not market orders ([[cameron-level-2-market-data|Cameron Dec 2016]], 16:39). See [[order-types]].

### Hidden orders: dark pools

- A dark pool is a venue whose orders are not displayed. Most routes do not check them, so a buyer may pay more than a hidden seller would have taken. He calls that a disadvantage for retail traders ([[cameron-level-2-market-data|Cameron Dec 2016]], 20:21–20:51).
- Institutions and large brokers sometimes trade among themselves, which keeps those orders out of the open market ([[cameron-level-2-market-data|Cameron Dec 2016]], 20:51–21:22).
- An order priced between the bid and the ask can find a hidden order, and then it fills. He calls this pinging the pool ([[cameron-level-2-market-data|Cameron Dec 2016]], 21:22–21:52).
- He says it matters from about 10,000 shares up and makes little difference at 500 or 1,000 ([[cameron-level-2-market-data|Cameron Dec 2016]], 21:52).

### The list of trades: time and sales

- A second window lists every completed trade with its price, size, route and time ([[cameron-level-2-market-data|Cameron Dec 2016]], 22:24).
- A trade at the bid is coloured red and read as weakness, one at the ask green, one between them white ([[cameron-level-2-market-data|Cameron Dec 2016]], 23:29–24:00). The book says the same: a trade at the bid "is bearish" and one at the ask "is bullish" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 4:16:49).
- Reading the list is called tape reading ([[cameron-level-2-market-data|Cameron Dec 2016]], 24:00).
- The book lists reading level 2 and reading time and sales as the seventh and eighth of eleven skills a beginner needs, and teaches neither ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 4:16:17–4:16:49).

### How one day trader reads it

Cameron treats very large resting orders as signals. This is his practice as he narrates it over recordings of his own trades. The rules he builds on it are on [[low-float-momentum-pullback]].

- **A large buy order below the price** is support. Seeing one of 180,000 shares he bought more at once, "because I knew that meant this stock could go to $6" ([[cameron-level-2-market-data|Cameron Dec 2016]], 33:56).
- **A large sell order above the price** is a reason to leave. A 100,000-share seller means the price cannot pass until that many shares are bought, and he sells ([[cameron-level-2-market-data|Cameron Dec 2016]], 37:32–38:32).
- **A sell order being used up** is an entry. He buys just before it is gone, because "I know statistically that we get a quick snap" once the price passes it ([[cameron-level-2-market-data|Cameron Dec 2016]], 39:05).
- **He does not know whose order it is.** A large bid may be a buyer or a short seller buying back, and "we're not really sure" which ([[cameron-level-2-market-data|Cameron Dec 2016]], 32:52).
- **Halts.** He says that trading a share that has just been halted "is all about reading the level two" ([[cameron-level-2-market-data|Cameron Dec 2016]], 44:46). What a halt is, by his account, is on [[order-types]].

## Evidence

None. The mechanics are one seller's description from memory, and the reading of large orders is shown on five trades he chose, all profitable. The claim that a price "statistically" jumps once a large sell order is used up comes with no count. No source in the wiki measures a spread, a routing outcome or the predictive value of anything in the order book.

## Criticisms and limits

- **One seller, and ten years old.** The video is from December 2016 and the book from 2024. Fees, routes and rules may have changed. Both describe US shares.
- **The tool is part of what he sells.** He says the video is the "cliffnotes version", that the detail is in his paid courses, and that he does not expect a viewer to trade profitably from it ([[cameron-level-2-market-data|Cameron Dec 2016]], 02:36–03:07). He credits the tool with a result of $4,365 in about ten minutes ([[cameron-level-2-market-data|Cameron Dec 2016]], 48:24–48:56). See [[finance-video-red-flags]].
- **Loose terms.** He uses "market maker", "ECN" and "route" for the same column of the display and calls three trading venues his "top three market makers" ([[cameron-level-2-market-data|Cameron Dec 2016]], 18:45). Exchanges, trading networks and market-making firms are different things (unsourced). His account cannot be read as a map of how the market is organised.
- **A displayed order is not a trade.** The signal he acts on is an order that has not traded. In his own recording the large bid moves from price to price ([[cameron-level-2-market-data|Cameron Dec 2016]], 34:26–34:57). He does not discuss an order being withdrawn before it trades. Placing orders in order to be seen and then cancelling them is a known abuse (unsourced), and nothing in the source says how a viewer would tell the difference.
- **It cannot be seen in price bars.** He says his results could not be had "just looking at the charts" ([[cameron-level-2-market-data|Cameron Dec 2016]], 48:56). If so, a test on price bars cannot check them either. See [[backtesting-pitfalls]].
- **How much applies to a small order.** By his own account a small order in a thick market moves nothing, and hidden orders matter only at large size. This page's reading: for a few hundred shares of a large company or a fund, the part of this page that matters is the spread. That reading rests on his statements alone.
- **Costs are named and not given.** No figure for route fees, for the data or for the platform.

## In practice

- An app that shows one price is showing the last trade or one side of the quote. The demonstrations on [[order-types]] never mention a bid, an ask or a spread.
- A test of any short-term strategy has to decide what price an order gets. Cameron's own automated system failed after a good backtest because the test assumed every order filled at the wanted price. See [[backtesting-pitfalls]]. The spread and the depth behind it are where that assumption breaks.
- For the planned trader the open questions are which data the broker supplies, what it costs, and how the broker routes an order by default. None is covered by a source. See [[interactive-brokers]].

## Gaps

- **The owner's broker.** Interactive Brokers' own documentation on market data, order routing and fees. This would be tier 1 for what the broker does.
- **The rules behind the claims.** The US rules on best prices across venues, on quoting steps, on trading halts and on what a broker must disclose about routing. He cites none.
- **Europe and Switzerland.** How orders in shares and funds listed on European exchanges are quoted and routed, and what a Swiss resident's broker does with them. No source covers it.
- **Measurement.** Research on what spreads cost investors, and on whether anything in the order book predicts the next move. A textbook on market structure is suggested in [[source-suggestions-2026-12]].
- **Payment for routing.** How a broker that charges no commission is paid. See [[investment-industry-incentives]].

## Related

- [[order-types]]: market, limit and stop orders, and what happens in a halt.
- [[low-float-momentum-pullback]]: the setup he builds on this display.
- [[day-trading]]: the shares he applies it to, and the odds.
- [[backtesting-pitfalls]]: slippage and unfilled orders in a test.
- [[short-selling]]: forced buying by short sellers, as he describes it.
- [[investment-industry-incentives]]: who is paid when an order is routed.
- [[interactive-brokers]]
- [[ross-cameron]]
