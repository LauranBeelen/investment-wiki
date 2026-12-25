---
type: concept
title: Order book
aliases: ["level 2", "level two", "market depth", "bid and ask", "bid-ask spread", "time and sales", "tape reading", "order routing", "dark pool", "market maker"]
tags: [trading, market-structure, orders, day-trading, costs]
created: 2026-12-09
updated: 2026-12-25
---

# Order book

The order book is the list of orders waiting to buy and to sell a share, each with a price and a size. The best of them make the quote most apps show: the bid, the highest price a buyer is offering, and the ask, the lowest price a seller will accept. The gap between the two is the spread. Nearly everything on this page comes from one source: Ross Cameron, a day trader who sells courses, in a video of 2016 and in his book of 2024. Both are tier 4 and cite no rule, exchange document or study. One section adds what the planned broker says about its own routing and data, which is tier 1 for that broker's terms and nothing wider. The page is kept because the terms decide what an order costs and whether it fills, which the planned trader will have to model. Treat it as vocabulary and as a list of claims to check.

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
- One broker's definitions agree. Level 1 is "the top of the order book, showing only the best available prices for buyers and sellers", and level 2 shows "the full depth of the order book" ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 1965–1966).
- Sizes are displayed in hundreds of shares ([[cameron-level-2-market-data|Cameron Dec 2016]], 04:43).
- What depth is for, in his example: someone selling 10,000 shares can see whether a buyer of that size is waiting. If only 100 shares are bid at the best price, the rest of the order sells at lower prices ([[cameron-level-2-market-data|Cameron Dec 2016]], 04:11–05:14).
- The spacing of the price levels shows how far one order can move the price. With levels a cent apart the price moves slowly. With levels spaced out, one 10,000-share order can take a $10 share to $9.64 ([[cameron-level-2-market-data|Cameron Dec 2016]], 06:17–06:48).
- Shiller's lecture gives the same picture and adds the rule of priority: the book lists unfilled orders, bids sorted downwards and offers upwards, the earlier order first at one price ([[yale-shiller-exchanges-brokers-dealers-2011|Shiller exchanges lecture 2011]], 31:33, 33:09), and the first level shows only "the inside spread" ([[yale-shiller-exchanges-brokers-dealers-2011|Shiller exchanges lecture 2011]], 34:42).

### Thin and thick markets

- **Thick.** A large company with many market makers and many investors. A 200,000-share order in Bank of America, about $3 million, would not move its price a cent ([[cameron-level-2-market-data|Cameron Dec 2016]], 11:57–12:30). He calls such shares "great vehicles for long-term investment because they're lower risk", and unattractive for day trading ([[cameron-level-2-market-data|Cameron Dec 2016]], 11:26–11:57).
- **Thin.** A small company with few shares available to trade and few standing orders. A buyer of 100,000 shares could not be filled "at any realistic price", and with strong demand the price can move 50% to 100% in a day ([[cameron-level-2-market-data|Cameron Dec 2016]], 09:23–09:54).
- "The desires of an investor are almost the opposite of the desires of a day trader" ([[cameron-level-2-market-data|Cameron Dec 2016]], 11:57). The thin market he seeks is the one an investor is advised to avoid.
- Liquidity, in his book's words, is "market makers posting orders to buy and sell shares as well as individual investors placing orders". A share can have very high volume relative to its own average and still too little liquidity to trade ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:17:29).

### Market makers

- Market makers post both a bid and an ask and profit "by selling shares back and forth across the spread" ([[cameron-level-2-market-data|Cameron Dec 2016]], 08:51, 14:06). The book calls them middlemen in "a business of arbitrage" who "have an incentive to keep the spreads larger", held in check by competition among them ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:14:51–2:15:23).
- They carry the risk that news moves the price while they hold shares ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:15:23).
- By his account US shares were quoted in fractions until 2001, when an eighth was 12.5 cents. He says thinly traded shares have had wider spreads since the change to cents, because market makers have less reason to quote them ([[cameron-level-2-market-data|Cameron Dec 2016]], 08:20–09:23).
- When a share turns volatile, he says, market-making algorithms "turn off" and spreads widen ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:15:55–2:16:58). He gives no evidence. See [[day-trading]].

> [!warning] Conflict
> A study of 26 high-frequency firms on NASDAQ in 2008 and 2009 found that on each stock's most volatile tenth of days spreads were wider, yet "at a daily frequency HFTs do not reduce their liquidity supply in times of market stress" ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 25). That confirms the wider spreads and contradicts the withdrawal, for its sample. The study is the stronger source, tier 2 and measured, but it covers whole days in listed large and small stocks, not the minutes after news in the low-priced shares he trades. See [[high-frequency-trading]].

- **Broker and dealer, in a lecture.** A broker "acts on behalf of others as an agent to earn a commission" ([[yale-shiller-exchanges-brokers-dealers-2011|Shiller exchanges lecture 2011]], 06:20), while a dealer trades "acting as a principal, not an agent, and profits from a markup" ([[yale-shiller-exchanges-brokers-dealers-2011|Shiller exchanges lecture 2011]], 06:51). A dealer must set the spread "wide enough, that you can be picked off and still make a profit" ([[yale-shiller-exchanges-brokers-dealers-2011|Shiller exchanges lecture 2011]], 1:02:57), which is the lecture's reason a spread exists at all. Tier 3, United States, April 2011, with no measured spread.


### Routes and fees

- An order reaches the market through a route. The ones he lists are NYSE, NASDAQ, ARCA, BATS and EDGX ([[cameron-level-2-market-data|Cameron Dec 2016]], 16:39–17:12).
- Each route charges a fee per share, and some pay a rebate to orders that add liquidity ([[cameron-level-2-market-data|Cameron Dec 2016]], 14:38–15:08). His broker's platform lists the fee or credit for each ([[cameron-level-2-market-data|Cameron Dec 2016]], 17:12–17:43). No amount is given.
- A customer can pick the route or let the broker pick. Brokers call the second "smart" routing ([[cameron-level-2-market-data|Cameron Dec 2016]], 15:08, 17:43–18:14).
- **His claim about automatic routing.** A broker may send orders to a venue with which it has "an arranged discount rate", which "may be good for the broker but it may not be good for you". It may also try first to match the order inside the firm, so that the order never reaches the open market. He says both slow the order down ([[cameron-level-2-market-data|Cameron Dec 2016]], 18:14–18:45). See [[investment-industry-incentives]].
- An order sent to one venue is passed on when another has the best price, because market makers "have an obligation to give you the fill at the current best bid" ([[cameron-level-2-market-data|Cameron Dec 2016]], 19:18–19:49). He does not name the rule.
- He uses limit orders and not market orders ([[cameron-level-2-market-data|Cameron Dec 2016]], 16:39). See [[order-types]].
- **The rule the day trader left unnamed.** By Shiller's account US brokers have had to seek the best price across exchanges since the National Market System of 1975 ([[yale-shiller-exchanges-brokers-dealers-2011|Shiller exchanges lecture 2011]], 49:19, 49:52), but "it's not a complete protection for customers" ([[yale-shiller-exchanges-brokers-dealers-2011|Shiller exchanges lecture 2011]], 51:27). Under payment for order flow a dealer pays the broker for retail orders, which "may not serve the client well, because the client then might end up paying a higher price" ([[yale-shiller-exchanges-brokers-dealers-2011|Shiller exchanges lecture 2011]], 48:48). He gives dates from memory and no figures.

### Hidden orders: dark pools

- A dark pool, as he describes it, is a venue whose orders are not displayed. He says most routes do not check them, so a buyer may pay more than a hidden seller would have taken. He calls that a disadvantage for retail traders ([[cameron-level-2-market-data|Cameron Dec 2016]], 20:21–20:51).
- One broker says its own routing does check them: it "includes eight dark pools in its SmartRouting logic" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2758). That is a firm's statement about itself, ten years after his.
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

### The planned broker's routing and data, in its own words

[[interactive-brokers|Interactive Brokers]] describes its own routing and prices its own data. All of it is the firm's statement as of 9 December 2026: tier 1 for its terms, and a claim where it praises itself.

Routing:

- **The promise.** Its routing "continuously evaluates fast changing market conditions and dynamically re-routes all or parts of your order seeking to achieve optimal execution and maximize your rebate" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2755).
- **Fees count in the choice.** When several exchanges show the same best price, it "takes into account transaction costs along with the fee or rebate for taking/adding liquidity" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2759).
- **A setting for it.** A preset in the desktop program, "Consider cost when routing", makes the routing "consider the total cost of executing the order, including commissions and other fees". The guide lists it for European shares routed by the broker ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], para. 95).
- **A warning in the footnotes.** It "may route the order to an exchange with a better quoted price but with substantially higher fees", in particular for shares under USD 2.50 ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 584).
- **What the customer is charged for a venue.** On the plan that bills venue fees separately, the firm may charge more than the venue charged it, and rebates passed on "may be less than the rebates" it receives ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 585).
- **Naming the venue** costs more when orders are sent by program: only the all-in plan can be used, and cancelling or changing an order costs USD 0.01 ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 586 and 1558).
- **Its own execution figure,** a cost of 0.023% across 29.79 million orders, is a promotional claim worked out by its own method ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2752).
- **No written policy was read for shares.** The UK company's order execution policy "does not cover trading in any product carried in accounts held at IBKR UK's U.S. affiliate Interactive Brokers LLC", which is where shares and funds are held ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2768). See [[interactive-brokers]].

Data:

- **Free.** Real-time US quotes from two venues, which the firm labels "Non-consolidated". They do "not show the NBBO", the best bid and offer across all exchanges ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 1916 and 1920).
- **Depth is paid for, exchange by exchange.** Per month for a non-professional: USD 16.50 for NASDAQ's full depth, USD 11.00 and USD 25.00 for two NYSE depth feeds, CHF 9.00 for SIX Swiss Exchange level 2 ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 2099, 2113, 2116 and 2205).
- **Limits.** 100 lines of real-time data at once. Depth for one symbol per 100 lines, with a minimum of three symbols and a maximum of 60 ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 1923 and 1930).
- **In its practice simulator** fills come "from the top of the book", with no access to depth ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3207). See [[paper-trading]].

> [!warning] Conflict
> Cameron says a broker's automatic routing may send orders where the broker has "an arranged discount rate", which "may be good for the broker but it may not be good for you" ([[cameron-level-2-market-data|Cameron Dec 2016]], 18:14–18:45). Interactive Brokers says its routing seeks "optimal execution" and to "maximize your rebate" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2755).
>
> They are not about the same firm or the same year. Cameron names no broker for the claim and speaks in 2016. On what Interactive Brokers says it does, its own pages are the stronger source: tier 1 against tier 4. They are also a firm describing itself, and nothing independent measures the result. Its footnotes concede part of Cameron's general point. The firm can pay a venue less, or receive more rebate, than it passes on to the customer ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 585). So it has money at stake in where an order goes. Whether that changes the price a customer gets is shown by neither source.

## Evidence

None that is independent. The mechanics are one seller's description from memory, and the reading of large orders is shown on five trades he chose, all profitable. The claim that a price "statistically" jumps once a large sell order is used up comes with no count. No source in the wiki measures a routing outcome. One study measures the predictive value of the best quotes: on NASDAQ in 2008 and 2009 the imbalance between bid and offer size at the best quotes predicted the next second's return, and high-frequency firms traded in its direction ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], pp. 35–36). That is a horizon of one second on the exchange's own data, and says nothing about reading a screen by eye (this page's reading). One broker publishes a figure for its own execution cost, by its own method. It is recorded above as a claim.

The spread is measured for one group and period: households at a US discount broker from 1991 to 1996 paid about 1% for the spread on a round trip ([[barber-odean-trading-is-hazardous-2000|Barber and Odean 2000]], p. 8; [[barber-odean-online-investors-2002|Barber and Odean 2002]], p. 11). Nothing measures it for later years or for the thinly traded shares this page describes.

### Measured spreads, New York Stock Exchange

On 1,082 stocks from December 2002 to July 2003 the mean effective half-spread ran from 3.63 basis points in the largest fifth by market value to 14.50 in the smallest, and the quoted half-spread from 5.19 to 19.89 ([[hendershott-jones-menkveld-algorithmic-trading-2011|Hendershott, Jones and Menkveld 2011]], p. 17). From 2001 to 2005 spreads fell in every size group ([[hendershott-jones-menkveld-algorithmic-trading-2011|Hendershott, Jones and Menkveld 2011]], pp. 7 and 10). These are exchange-wide averages, not what a retail order paid, and not the thin shares the day traders here describe. The table is on [[trading-costs]].

## Criticisms and limits

- **One seller, and ten years old.** The video is from December 2016 and the book from 2024. Fees, routes and rules may have changed. Both describe US shares.
- **The tool is part of what he sells.** He says the video is the "cliffnotes version", that the detail is in his paid courses, and that he does not expect a viewer to trade profitably from it ([[cameron-level-2-market-data|Cameron Dec 2016]], 02:36–03:07). He credits the tool with a result of $4,365 in about ten minutes ([[cameron-level-2-market-data|Cameron Dec 2016]], 48:24–48:56). See [[finance-video-red-flags]].
- **Loose terms.** He uses "market maker", "ECN" and "route" for the same column of the display and calls three trading venues his "top three market makers" ([[cameron-level-2-market-data|Cameron Dec 2016]], 18:45). Exchanges, trading networks and market-making firms are different things (unsourced). His account cannot be read as a map of how the market is organised.
- **A displayed order is not a trade.** The signal he acts on is an order that has not traded. In his own recording the large bid moves from price to price ([[cameron-level-2-market-data|Cameron Dec 2016]], 34:26–34:57). He does not discuss an order being withdrawn before it trades. Placing orders in order to be seen and then cancelling them is a known abuse (unsourced), and nothing in the source says how a viewer would tell the difference.
- **It cannot be seen in price bars.** He says his results could not be had "just looking at the charts" ([[cameron-level-2-market-data|Cameron Dec 2016]], 48:56). If so, a test on price bars cannot check them either. See [[backtesting-pitfalls]].
- **How much applies to a small order.** By his own account a small order in a thick market moves nothing, and hidden orders matter only at large size. This page's reading: for a few hundred shares of a large company or a fund, the part of this page that matters is the spread. That reading rests on his statements alone.
- **Costs are named and not given.** Cameron gives no figure for route fees, for the data or for the platform. One broker's data prices are in the section above.

## In practice

- An app that shows one price is showing the last trade or one side of the quote. The demonstrations on [[order-types]] never mention a bid, an ask or a spread.
- A test of any short-term strategy has to decide what price an order gets. Cameron's own automated system failed after a good backtest because the test assumed every order filled at the wanted price. See [[backtesting-pitfalls]]. The spread and the depth behind it are where that assumption breaks.
- For the planned trader the broker's own pages now say which data it supplies, what it costs and how it says it routes. Still open: what its routing achieves in measured terms, and where past depth data for a test would come from. See [[interactive-brokers]].

## Gaps

- **The owner's broker.** Its website pages on data, routing and fees are read. Not read: its contract, the routing reports it files with regulators, and its user guide. Nothing independent measures its execution.
- **The rules behind the claims.** The US rules on best prices across venues, on quoting steps, on trading halts and on what a broker must disclose about routing. He cites none.
- **Europe and Switzerland.** How orders in shares and funds listed on European exchanges are quoted and routed, and what a Swiss resident's broker does with them. No source covers it.
- **Measurement.** Research on what spreads cost investors since 2005 and in thinly traded shares, and on whether anything in the order book predicts a move beyond the next second. Two studies of US exchanges to 2009 are on [[high-frequency-trading]] and [[trading-costs]]. A textbook on market structure is suggested in [[source-suggestions-2026-12]].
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
- [[paper-trading]]: a simulator that fills from the top of the book.
