---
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
- **Spread.** The gap between the best price to buy and the best price to sell. The quoted half-spread is half that gap; the effective half-spread measures one trade against the midpoint of the quotes, so it reflects trades done inside the quoted prices ([[hendershott-jones-menkveld-algorithmic-trading-2011|Hendershott, Jones and Menkveld 2011]], p. 17). See [[order-book]].
- **Price impact.** A large order moves the price against itself. In one cost model for a fund's index switch, price impact was 18 of an expected 27 basis points, against 2 for the spread, 3 for commissions and 4 for taxes ([[hendershott-hidden-costs-of-changing-indices|Hendershott index note]], p. 4).
- **Taxes on the trade.** For a Swiss resident the federal securities transfer duty applies when a Swiss securities dealer is party or intermediary; see [[swiss-securities-transfer-duty]].

## Evidence

### Spreads by company size, New York Stock Exchange

On 1,082 stocks from December 2002 to July 2003, from the largest fifth by market value to the smallest ([[hendershott-jones-menkveld-algorithmic-trading-2011|Hendershott, Jones and Menkveld 2011]], p. 17):

| Fifth by market value | Effective half-spread, basis points | Quoted half-spread, basis points |
|---|---|---|
| Largest | 3.63 | 5.19 |
| Second | 4.79 | 6.82 |
| Third | 6.56 | 9.17 |
| Fourth | 8.46 | 11.68 |
| Smallest | 14.50 | 19.89 |

The largest fifth's quoted half-spread of 5.19 basis points was 2.1 cents on a $40.01 share ([[hendershott-jones-menkveld-algorithmic-trading-2011|Hendershott, Jones and Menkveld 2011]], p. 22). From 2001 to 2005 spreads fell in every size group ([[hendershott-jones-menkveld-algorithmic-trading-2011|Hendershott, Jones and Menkveld 2011]], pp. 7 and 10). These are exchange-wide averages without commission. The smallest stocks cost about four times as much to trade as the largest (this page's arithmetic).

### What trading cost households

- At one large US discount broker from 1991 to 1996, the average household earned 18.7% a year before trading costs and 16.4% after ([[barber-odean-trading-is-hazardous-2000|Barber and Odean 2000]], p. 14). The fifth that traded most earned 11.4% after costs and the fifth that traded least 18.5% ([[barber-odean-trading-is-hazardous-2000|Barber and Odean 2000]], pp. 21–22).
- In the same data the most active fifth of households paid $2,849 a year for their trading, 3.9% of an average income of $74,000 ([[barber-odean-boys-will-be-boys-2001|Barber and Odean 2001]], pp. 27–28).
- Those are commissions and spreads of the early 1990s, far above today's. What they show is the mechanism: before costs the groups earned about the same, and the cost scaled with how often they traded (this page's reading). See [[investor-behaviour]].

### What the fastest traders earned

High-frequency firms on NASDAQ in 2008 and 2009 earned "approximately $0.43 per $10,000 traded" after exchange fees ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 24). See [[high-frequency-trading]].

### A cost inside an index fund

When every fund that tracks an index trades its changes together, "This trading lowers the returns of the index itself", so a fund can match its benchmark while its holders lose ([[hendershott-hidden-costs-of-changing-indices|Hendershott index note]], p. 1). The note's case is Vanguard's $71.7 billion emerging-markets fund moving from an MSCI to a FTSE index in 2013: 20.51% of the portfolio had to be replaced, at an expected cost of 27 basis points ([[hendershott-hidden-costs-of-changing-indices|Hendershott index note]], p. 4). To July 2013 the note puts the realised cost at 51 to 57 basis points ([[hendershott-hidden-costs-of-changing-indices|Hendershott index note]], pp. 5–6). The note is tier 3: "The author gratefully acknowledges financial support for this research from BlackRock, Inc." ([[hendershott-hidden-costs-of-changing-indices|Hendershott index note]], p. 6), a competitor of the fund it examines, and it rests on one event with no statistical test. See [[index-funds]].

## Criticisms and limits

- Every figure is American. The household figures are from the 1990s and the spread figures from 2001 to 2005.
- Exchange averages hide the case that matters to a day trader: thin, low-priced shares at moments of news, where spreads are widest. No source measures those.
- Nothing here covers funds and shares listed in Europe or Switzerland, currency conversion, or the cost of a limit order that never fills.

## In practice

- Costs are certain and returns are not: they are the one part of a result that is known before the trade (this page's reading).
- A backtest that ignores them overstates what a rule would have earned; see [[backtesting-pitfalls]].
- **Derivatives at the planned broker.** Commissions per contract, as of 25 December 2026, are on [[interactive-brokers]]. They are small beside the spread and the leverage of the contracts, on which the wiki holds no figures.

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
