---
type: concept
title: Futures and forwards
aliases: ["futures", "futures contract", "forward contract", "forwards", "contango", "backwardation", "futures margin", "index futures"]
tags: [derivatives, leverage, commodities, market-structure]
created: 2026-12-25
updated: 2026-12-25
---

# Futures and forwards

A forward is an agreement between two parties to trade something at a set price on a later date. A future is the same promise turned into a standardised contract traded on an exchange. The wiki's account rests on one university lecture of March 2011 (tier 3), whose blackboard and charts are not in the capture. It gives mechanics and pricing and no data on results, contract terms or fees.

## How it works

- **What a futures market is.** Futures markets "are organized markets, like the stock market, that trade standardized contracts, representing things that will happen at future dates" ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 01:38).
- **Why an exchange.** "in forward markets, which are markets between a pair of counterparties, there's always counterparty risk" ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 31:55). "Futures markets get rid of counterparty risk, or essentially get rid of it." ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 32:25). Buyer and seller both post margin, and "you're both making a contract with the exchange" ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 37:08).
- **Margin.** A small deposit controls a large position; in the lecture's invented example $5,000 stands behind $100,000 of rice ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 34:01), which is 20 times the stake (this page's arithmetic).
- **Daily settlement.** "if I've sold futures and the price goes up, they take it out of my margin account. If the price goes down, they put it into my margin account." ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 36:04). When the account runs short the broker asks for more, and "if you don't put up more margin, the broker closes you out and says, here's your money" ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 36:36).
- **At expiry.** "the futures price equals the spot price on the expiration date" ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 46:22). S&P 500 index futures settle in cash and not by delivery ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 1:08:31).

## The futures curve

- **Two shapes.** "when you have an upward slope in futures curve like that, we call that contango", and "The opposite is called backwardation, if futures prices are declining through time." ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 27:43).
- **Fair value for a stored commodity.** As spoken, the futures price "is equal to 1 plus r, plus s, times the spot price" ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 40:57), where r is the interest to maturity and s the cost of storage. So "This contango is a compensation for the cost of storage." ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 39:55).
- **When that fails.** The formula "only holds when there's commodity in storage" ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 53:12). When the curve slopes down, only users who want a buffer stock hold the commodity.
- **For a share index.** "the futures price is equal to 1 plus r minus y, times the spot price", with y the dividend yield ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 1:09:37). The index curve therefore forecasts nothing: "all it reflects is fair value" ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 1:11:45).

## Evidence

One simulation measures a strategy that uses them: a trend rule across up to 67 futures and forward markets from 1880 to 2016, on [[trend-following-and-breakouts]]. Its appendix says that returns built from spot prices, without the cost of holding and rolling the contract, are "not implementable", and its cost estimate leaves the roll out ([[hurst-ooi-pedersen-century-of-trend-following-2017|Hurst, Ooi and Pedersen 2017]], p. 14). The lecture's prices for rice, wheat and oil were read aloud from charts that are not captured. The wiki has no source on what private investors who trade futures have earned; the studies of day traders on [[day-trading]] cover shares.

## Criticisms and limits

- **One source with a stake.** The lecturer created house price futures with an exchange in 2006 and says of the instruments that "there's nothing evil about derivatives" ([[yale-shiller-forwards-and-futures-2011|Shiller futures lecture 2011]], 06:58). Buffett's opposite view of derivatives is on [[options]].
- **A tension inside the lecture.** He reads the rice and oil curves as forecasts and says the share index curve is none.
- **Missing.** The lecture never uses the terms clearing house or hedge, and has nothing on contract sizes, fees, taxes, or the cost of moving from an expiring contract to the next one, which is what erodes funds that hold futures; see [[volatility-funds]].
- **United States, 2011.** Nothing on European or Swiss contracts, or on what the planned broker requires as margin.

## In practice

A futures position can lose more than the deposit behind it, and the broker closes it when margin runs short; that makes futures a form of [[leverage]] before anything else (this page's reading). Under the trader rules of this repository, any strategy using them would need position limits and a loss limit in code first.

- **What a contract costs at the planned broker.** As of 25 December 2026, USD 0.85 a contract for US futures plus exchange and regulatory fees, USD 2.24 in all in the firm's example, and CHF 4.00 fixed for a future listed under Switzerland ([[interactive-brokers-options-futures-pricing-2026-12|Interactive Brokers options and futures pages]], paras. 450, 762 and 1118). Its margin requirements were not captured.
- **Swiss tax.** By the tax authorities' overview with status 1 January 2023, gains on futures held as private assets are tax-free and losses not deductible at all three levels of government ([[ssk-tax-information-bonds-derivatives-2023|SSK dossier on bonds and derivatives]], pp. 17–18). See [[options]].

## Gaps

- An exchange's own contract specifications and margin rules, and the planned broker's margin requirements for futures.
- Evidence on the results of private investors who trade futures.
- The roll cost of holding futures over time, from a study or a fund's documents.
- A canton's own practice on futures; the general Swiss treatment is now read from the tax authorities' overview.

## Related

- [[options]]
- [[leverage]]
- [[volatility-funds]]
- [[trend-following-and-breakouts]]
- [[order-types]]
