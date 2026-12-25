---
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

- **Two roles.** A firm can take liquidity, by sending an order that trades at once against a resting quote, or supply it, by posting quotes that others trade against. On NASDAQ in 2008 and 2009, 26 high-frequency firms were the taking side of 42% of dollar volume in large US stocks and 25% in small ones, and the supplying side of 42% and 11% ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], pp. 7–8).
- **What they trade on.** Their marketable orders traded in the direction of lasting price changes and against temporary pricing errors; everyone else, taken together, did the reverse ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 3). The imbalance between bid and offer size at the best quotes predicted the next second's return, and the firms' marketable orders traded in its direction ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], pp. 35–36). See [[order-book]].
- **How long an edge lasts.** The firms' order flow predicted returns for seconds: the correlation was "essentially zero after two seconds", and three to four seconds for their marketable orders ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 9).
- **Fees and rebates.** The exchange charges the order that takes liquidity and pays the order that supplies it. The firms' resting orders lost $1,824.99 per large stock and day before rebates and earned $4,660.18 after them ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 23).

## Evidence

### What the firms earned

- Their trading revenue after NASDAQ fees and rebates was "approximately $0.43 per $10,000 traded", before the cost of technology, data and staff ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 24).
- Per large stock and day, their marketable orders earned $1,990.85 after fees, a figure the paper's own statistic (t = 1.80) marks as weakly established ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 23).
- Everyone else's marketable orders in large stocks earned $4,393.94 per stock and day before fees and lost $4,247.97 after them, at the lowest fee bracket ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 23).

### What algorithmic trading did to the cost of a trade

- On the New York Stock Exchange from 2001 to 2005, spreads on 943 stocks fell in every size group ([[hendershott-jones-menkveld-algorithmic-trading-2011|Hendershott, Jones and Menkveld 2011]], pp. 7 and 10). Between 75% and 90% of that narrowing came from a smaller price impact of trades ([[hendershott-jones-menkveld-algorithmic-trading-2011|Hendershott, Jones and Menkveld 2011]], p. 11).
- The causal test uses the exchange's staggered switch to automatic quotes in 2003. One more unit of algorithmic activity narrowed the quoted half-spread by 0.53 basis points and the effective half-spread by 0.18 in the largest fifth of stocks by market value, with nothing reliable in the three smaller fifths ([[hendershott-jones-menkveld-algorithmic-trading-2011|Hendershott, Jones and Menkveld 2011]], pp. 20 and 22).
- The effect held only for trades under 5,000 shares, the quantity on offer at the best quotes fell, and whole orders were not observed, so "the aggregate price impact of the entire order could increase" ([[hendershott-jones-menkveld-algorithmic-trading-2011|Hendershott, Jones and Menkveld 2011]], pp. 22–23).

### Do the machines leave when markets turn rough?

> [!warning] Conflict
> Ross Cameron says market-making algorithms switch off when a share turns volatile, and that day traders then trade without institutional competition ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:15:55–2:16:27). He gives no evidence. On NASDAQ in 2008 and 2009, on each stock's most volatile tenth of days spreads were wider, yet "at a daily frequency HFTs do not reduce their liquidity supply in times of market stress" ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 25). The study is the stronger source: tier 2 and measured, against a course seller's remark. It does not settle his case. It measures whole days in listed large and small stocks, not the minutes after news in the low-priced shares he trades. The authors of the other study name the same worry as open: their period was calm, and "algorithmic liquidity suppliers may simply turn off their machines when markets spike downward" ([[hendershott-jones-menkveld-algorithmic-trading-2011|Hendershott, Jones and Menkveld 2011]], p. 31).

## Criticisms and limits

- **Old and American.** One study covers the New York Stock Exchange from 2001 to 2005, the other NASDAQ in 2008 and 2009. Market structure has changed since, and neither says anything about European or Swiss exchanges.
- **Who supplied the data.** NASDAQ gave the 2014 study its data under a nondisclosure agreement, chose which 26 firms count as high-frequency, and earns fees on their trading ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], pp. 1 and 5–6). Firms that do high-frequency trading inside a larger bank or broker are counted with everyone else.
- **Revenue is not profit.** The $0.43 is before the firms' own costs. How the profit splits between taking and supplying depends on the method ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 4).
- **The open question.** The authors leave undecided whether the gain in price efficiency outweighs "the direct and indirect adverse selection costs imposed on non-HFTs" ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 38).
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
