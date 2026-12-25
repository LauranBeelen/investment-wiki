import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
BHR = L('brogaard-hendershott-riordan-hft-price-discovery-2014', 'Brogaard, Hendershott and Riordan 2014')
HJM = L('hendershott-jones-menkveld-algorithmic-trading-2011', 'Hendershott, Jones and Menkveld 2011')
HIN = L('hendershott-hidden-costs-of-changing-indices', 'Hendershott index note')
BO00 = L('barber-odean-trading-is-hazardous-2000', 'Barber and Odean 2000')
BO01 = L('barber-odean-boys-will-be-boys-2001', 'Barber and Odean 2001')
CAM = L('cameron-how-to-day-trade-audiobook', 'Cameron book 2024')
OB = 'concepts/order-book.md'; OT = 'concepts/order-types.md'; DT = 'concepts/day-trading.md'; IF = 'concepts/index-funds.md'

newpage('concepts/high-frequency-trading.md', '''---
type: concept
title: High-frequency and algorithmic trading
aliases: ["HFT", "algorithmic trading", "high-frequency trading", "market-making algorithms"]
tags: [market-structure, trading, short-term, liquidity]
created: 2026-12-25
updated: 2026-12-25
---

# High-frequency and algorithmic trading

Trading in which a computer decides when and at what price to send, change and cancel orders. High-frequency firms are the fastest part of it: they hold positions for seconds and trade for their own account. The wiki holds two measured studies, both of US exchanges and both before 2010, and one day trader's remarks. Nothing here measures what a private person loses or gains by trading against such firms.

## How it works

- **Two roles.** A firm can take liquidity, by sending an order that trades at once against a resting quote, or supply it, by posting quotes that others trade against. On NASDAQ in 2008 and 2009, 26 high-frequency firms were the taking side of 42% of dollar volume in large US stocks and 25% in small ones, and the supplying side of 42% and 11% ('''+BHR+''', pp. 7–8).
- **What they trade on.** Their marketable orders traded in the direction of lasting price changes and against temporary pricing errors; everyone else, taken together, did the reverse ('''+BHR+''', p. 3). The imbalance between bid and offer size at the best quotes predicted the next second's return, and the firms' marketable orders traded in its direction ('''+BHR+''', pp. 35–36). See [[order-book]].
- **How long an edge lasts.** The firms' order flow predicted returns for seconds: the correlation was "essentially zero after two seconds", and three to four seconds for their marketable orders ('''+BHR+''', p. 9).
- **Fees and rebates.** The exchange charges the order that takes liquidity and pays the order that supplies it. The firms' resting orders lost $1,824.99 per large stock and day before rebates and earned $4,660.18 after them ('''+BHR+''', p. 23).

## Evidence

### What the firms earned

- Their trading revenue after NASDAQ fees and rebates was "approximately $0.43 per $10,000 traded", before the cost of technology, data and staff ('''+BHR+''', p. 24).
- Per large stock and day, their marketable orders earned $1,990.85 after fees, a figure the paper's own statistic (t = 1.80) marks as weakly established ('''+BHR+''', p. 23).
- Everyone else's marketable orders in large stocks earned $4,393.94 per stock and day before fees and lost $4,247.97 after them, at the lowest fee bracket ('''+BHR+''', p. 23).

### What algorithmic trading did to the cost of a trade

- On the New York Stock Exchange from 2001 to 2005, spreads on 943 stocks fell in every size group ('''+HJM+''', pp. 7 and 10). Between 75% and 90% of that narrowing came from a smaller price impact of trades ('''+HJM+''', p. 11).
- The causal test uses the exchange's staggered switch to automatic quotes in 2003. One more unit of algorithmic activity narrowed the quoted half-spread by 0.53 basis points and the effective half-spread by 0.18 in the largest fifth of stocks by market value, with nothing reliable in the three smaller fifths ('''+HJM+''', pp. 20 and 22).
- The effect held only for trades under 5,000 shares, the quantity on offer at the best quotes fell, and whole orders were not observed, so "the aggregate price impact of the entire order could increase" ('''+HJM+''', pp. 22–23).

### Do the machines leave when markets turn rough?

> [!warning] Conflict
> Ross Cameron says market-making algorithms switch off when a share turns volatile, and that day traders then trade without institutional competition ('''+CAM+''', 2:15:55–2:16:27). He gives no evidence. On NASDAQ in 2008 and 2009, on each stock's most volatile tenth of days spreads were wider, yet "at a daily frequency HFTs do not reduce their liquidity supply in times of market stress" ('''+BHR+''', p. 25). The study is the stronger source: tier 2 and measured, against a course seller's remark. It does not settle his case. It measures whole days in listed large and small stocks, not the minutes after news in the low-priced shares he trades. The authors of the other study name the same worry as open: their period was calm, and "algorithmic liquidity suppliers may simply turn off their machines when markets spike downward" ('''+HJM+''', p. 31).

## Criticisms and limits

- **Old and American.** One study covers the New York Stock Exchange from 2001 to 2005, the other NASDAQ in 2008 and 2009. Market structure has changed since, and neither says anything about European or Swiss exchanges.
- **Who supplied the data.** NASDAQ gave the 2014 study its data under a nondisclosure agreement, chose which 26 firms count as high-frequency, and earns fees on their trading ('''+BHR+''', pp. 1 and 5–6). Firms that do high-frequency trading inside a larger bank or broker are counted with everyone else.
- **Revenue is not profit.** The $0.43 is before the firms' own costs. How the profit splits between taking and supplying depends on the method ('''+BHR+''', p. 4).
- **The open question.** The authors leave undecided whether the gain in price efficiency outweighs "the direct and indirect adverse selection costs imposed on non-HFTs" ('''+BHR+''', p. 38).
- **No private investor is measured.** "Everyone else" is never split into institutions and private people. The 2011 study's spreads are exchange-wide averages without commission, and not what a retail order paid.

## In practice

What follows for someone who trades within the day, from these two studies only (this page's reading):

- In a large US stock the other side of a trade was one of these firms for about four dollars in ten traded in 2008 and 2009.
- Their information lasted two to four seconds. Nothing in either study tests an edge that lasts minutes or hours, in either direction.
- Their take per trade was small: $0.43 per $10,000 is 0.0043% (this page's arithmetic). The costs a private trader pays in spread and commission are far larger; see [[trading-costs]].

## Gaps

- A study of the years since 2010, and one of European exchanges.
- Evidence on market making in thin, low-priced shares at moments of news, which is where the day traders in this wiki operate.
- What private investors' orders pay when a wholesaler executes them off the exchange. See [[order-book]] and [[investment-industry-incentives]].

## Related

- [[order-book]]
- [[order-types]]
- [[trading-costs]]
- [[day-trading]]
- [[market-efficiency-and-return-predictability]]
- [[llm-trading-agents]]
''')

newpage('concepts/trading-costs.md', '''---
type: concept
title: Trading costs
aliases: ["transaction costs", "cost of trading", "bid-ask spread cost", "price impact", "slippage"]
tags: [costs, trading, market-structure]
created: 2026-12-25
updated: 2026-12-25
---

# Trading costs

What it costs to buy or sell a security, beyond its price. The parts are the commission, the spread, the price impact of the order itself, and taxes on the transaction. This page gathers the measured figures the wiki holds. They come from US studies of 1991 to 2013; none measures a Swiss resident's costs today.

## How it works

- **Commission.** The broker's charge for the trade. The planned broker's own schedule is on [[interactive-brokers]].
- **Spread.** The gap between the best price to buy and the best price to sell. The quoted half-spread is half that gap; the effective half-spread measures one trade against the midpoint of the quotes, so it reflects trades done inside the quoted prices ('''+HJM+''', p. 17). See [[order-book]].
- **Price impact.** A large order moves the price against itself. In one cost model for a fund's index switch, price impact was 18 of an expected 27 basis points, against 2 for the spread, 3 for commissions and 4 for taxes ('''+HIN+''', p. 4).
- **Taxes on the trade.** For a Swiss resident the federal securities transfer duty applies when a Swiss securities dealer is party or intermediary; see [[swiss-securities-transfer-duty]].

## Evidence

### Spreads by company size, New York Stock Exchange

On 1,082 stocks from December 2002 to July 2003, from the largest fifth by market value to the smallest ('''+HJM+''', p. 17):

| Fifth by market value | Effective half-spread, basis points | Quoted half-spread, basis points |
|---|---|---|
| Largest | 3.63 | 5.19 |
| Second | 4.79 | 6.82 |
| Third | 6.56 | 9.17 |
| Fourth | 8.46 | 11.68 |
| Smallest | 14.50 | 19.89 |

The largest fifth's quoted half-spread of 5.19 basis points was 2.1 cents on a $40.01 share ('''+HJM+''', p. 22). From 2001 to 2005 spreads fell in every size group ('''+HJM+''', pp. 7 and 10). These are exchange-wide averages without commission. The smallest stocks cost about four times as much to trade as the largest (this page's arithmetic).

### What trading cost households

- At one large US discount broker from 1991 to 1996, the average household earned 18.7% a year before trading costs and 16.4% after ('''+BO00+''', p. 14). The fifth that traded most earned 11.4% after costs and the fifth that traded least 18.5% ('''+BO00+''', pp. 21–22).
- In the same data the most active fifth of households paid $2,849 a year for their trading, 3.9% of an average income of $74,000 ('''+BO01+''', pp. 27–28).
- Those are commissions and spreads of the early 1990s, far above today's. What they show is the mechanism: before costs the groups earned about the same, and the cost scaled with how often they traded (this page's reading). See [[investor-behaviour]].

### What the fastest traders earned

High-frequency firms on NASDAQ in 2008 and 2009 earned "approximately $0.43 per $10,000 traded" after exchange fees ('''+BHR+''', p. 24). See [[high-frequency-trading]].

### A cost inside an index fund

When every fund that tracks an index trades its changes together, "This trading lowers the returns of the index itself", so a fund can match its benchmark while its holders lose ('''+HIN+''', p. 1). The note's case is Vanguard's $71.7 billion emerging-markets fund moving from an MSCI to a FTSE index in 2013: 20.51% of the portfolio had to be replaced, at an expected cost of 27 basis points ('''+HIN+''', p. 4). To July 2013 the note puts the realised cost at 51 to 57 basis points ('''+HIN+''', pp. 5–6). The note is tier 3: "The author gratefully acknowledges financial support for this research from BlackRock, Inc." ('''+HIN+''', p. 6), a competitor of the fund it examines, and it rests on one event with no statistical test. See [[index-funds]].

## Criticisms and limits

- Every figure is American. The household figures are from the 1990s and the spread figures from 2001 to 2005.
- Exchange averages hide the case that matters to a day trader: thin, low-priced shares at moments of news, where spreads are widest. No source measures those.
- Nothing here covers funds and shares listed in Europe or Switzerland, currency conversion, or the cost of a limit order that never fills.

## In practice

- Costs are certain and returns are not: they are the one part of a result that is known before the trade (this page's reading).
- A backtest that ignores them overstates what a rule would have earned; see [[backtesting-pitfalls]].

## Gaps

- Spreads and total costs for European and Swiss listings, from an exchange or a study.
- A recent study of what private investors' orders cost, including orders executed away from the exchange.
- The cost of currency conversion at the planned broker, from its own schedule.
- The Swiss transfer duty in a worked example for a foreign broker; see [[swiss-securities-transfer-duty]].

## Related

- [[order-book]]
- [[order-types]]
- [[high-frequency-trading]]
- [[index-funds]]
- [[investor-behaviour]]
- [[swiss-securities-transfer-duty]]
- [[interactive-brokers]]
''')

# order-book
after(OB, '- When a share turns volatile, he says, market-making algorithms "turn off" and spreads widen',
 '\n> [!warning] Conflict\n> A study of 26 high-frequency firms on NASDAQ in 2008 and 2009 found that on each stock\'s most volatile tenth of days spreads were wider, yet "at a daily frequency HFTs do not reduce their liquidity supply in times of market stress" ('+BHR+', p. 25). That confirms the wider spreads and contradicts the withdrawal, for its sample. The study is the stronger source, tier 2 and measured, but it covers whole days in listed large and small stocks, not the minutes after news in the low-priced shares he trades. See [[high-frequency-trading]].\n')
sub(OB, 'No source in the wiki measures a routing outcome or the predictive value of anything in the order book.',
 'No source in the wiki measures a routing outcome. One study measures the predictive value of the best quotes: on NASDAQ in 2008 and 2009 the imbalance between bid and offer size at the best quotes predicted the next second\'s return, and high-frequency firms traded in its direction ('+BHR+', pp. 35–36). That is a horizon of one second on the exchange\'s own data, and says nothing about reading a screen by eye (this page\'s reading).')
add_sub(OB, 'Evidence', 'Measured spreads, New York Stock Exchange',
 'On 1,082 stocks from December 2002 to July 2003 the mean effective half-spread ran from 3.63 basis points in the largest fifth by market value to 14.50 in the smallest, and the quoted half-spread from 5.19 to 19.89 ('+HJM+', p. 17). From 2001 to 2005 spreads fell in every size group ('+HJM+', pp. 7 and 10). These are exchange-wide averages, not what a retail order paid, and not the thin shares the day traders here describe. The table is on [[trading-costs]].')
sub(OB, '- **Measurement.** Research on what spreads cost investors since 1996 and in thinly traded shares, and on whether anything in the order book predicts the next move.',
 '- **Measurement.** Research on what spreads cost investors since 2005 and in thinly traded shares, and on whether anything in the order book predicts a move beyond the next second. Two studies of US exchanges to 2009 are on [[high-frequency-trading]] and [[trading-costs]].')

# order-types
add(OT, 'Evidence',
 'One study adds measured spreads and a way to see a limit order. On the New York Stock Exchange from December 2002 to July 2003 the effective half-spread, which is what a market order paid against the midpoint of the quotes, averaged 3.63 basis points in the largest fifth of stocks and 14.50 in the smallest ('+HJM+', p. 17). The same paper describes a resting limit order as an option given to the rest of the market, which is taken up when the order has gone stale ('+HJM+', pp. 3–4). It gives no figure for how often limit orders go unfilled. See [[trading-costs]].')

# day-trading
after(DT, '- **Why these shares, on his account.**',
 '\n> [!warning] Conflict\n> The one study in the wiki that measures it found the opposite for its sample: on NASDAQ in 2008 and 2009, on each stock\'s most volatile tenth of days, high-frequency firms did not reduce the liquidity they supplied ('+BHR+', p. 25). The study is the stronger source, tier 2 and measured against a seller\'s remark. It covers whole days in listed large and small stocks and not his low-priced shares in the minutes after news, so his claim is unsupported and not disproved. His other remark, that day traders compete against faster machines, fits the study. See [[high-frequency-trading]].\n')
add(DT, 'Evidence',
 '**Who is on the other side.** On NASDAQ in 2008 and 2009, 26 high-frequency firms took part in about four dollars in ten traded in large US stocks ('+BHR+', pp. 7–8). Their order flow predicted prices for two to four seconds ('+BHR+', p. 9), and they earned "approximately $0.43 per $10,000 traded" after exchange fees ('+BHR+', p. 24). The study measures no day trader, so it does not say what a private person loses to them.')

# index-funds
add(IF, 'Costs',
 '**A cost that shows in neither the fee nor the tracking.** When every fund that tracks an index trades its changes together, "This trading lowers the returns of the index itself", so a fund can match its benchmark while its holders lose ('+HIN+', p. 1). The note\'s one case is a $71.7 billion emerging-markets fund that changed index provider in 2013, at an estimated cost to holders of 51 to 57 basis points ('+HIN+', pp. 5–6). It is tier 3: a competitor of the fund\'s manager paid for the research ('+HIN+', p. 6), and one event is not a test. See [[trading-costs]].')
sub(IF, "- A fund's own documents for what it costs beyond the expense ratio and how closely it follows its index.",
 "- A fund's own documents for what it costs beyond the expense ratio and how closely it follows its index. One sponsored note on the cost of index changes is under \"Costs\"; the published studies it cites are not read.")
finish()
