---
type: concept
title: Volatility funds
aliases: ["VIX funds", "volatility ETFs", "VIXY", "SVXY", "XIV", "inverse volatility", "short volatility"]
tags: [derivatives, etfs, risk, trading]
created: 2026-12-08
updated: 2026-12-25
---

# Volatility funds

Exchange-traded funds whose price follows the VIX, an index of expected stock market volatility that the Chicago Board Options Exchange computes from the prices of options on the S&P 500 ([[engle-nobel-lecture-2003|Engle lecture 2003]], p. 14), either upward (long volatility) or in reverse (short volatility). The one source that discusses them is a trader who uses them and warns most people off. What the index measures is on [[volatility]]. No ingested source explains how these funds are built. One source read since explains that the price of an option reveals the market's own estimate of how much a share will swing ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 18); it does not mention the VIX. See [[options]].

## What the source says

Cesar Alvarez trades a strategy that holds one of two such funds or cash, and sells its signals. See [[cesar-alvarez]].

- **The two funds, as he described them in February 2024.** VIXY is long the VIX. SVXY is short the VIX at half size ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:10:26–1:10:56).
- **When each pays.** SVXY makes money when volatility is flat or falling, which he says is most of the time: a quiet rising market, or the weeks after a scare as fear subsides. VIXY makes money when the market turns volatile, which usually means it is falling ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:10:56–1:12:27).
- **His strategy** tries to judge which regime the market is in. It sits in cash when its signals disagree ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:12:27–1:12:59).
- **Result claimed.** 50% or 51% in 2023, spread through the year. He expected a bad year to follow ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:12:59, 1:16:37). Nothing is shown.

## The warnings

- **A fund of this kind has collapsed.** XIV, which was short the VIX at full size, fell 80% or 90% in a day in 2018 by his recollection, and "almost went to zero almost instantaneously". SVXY survived and was converted to half size to avoid a repeat ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:13:30–1:14:03).
- **It can still happen at half size.** On a sudden market fall a holder of SVXY "could easily lose 50%" of the position overnight ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:14:03–1:14:33).
- **The risk is lopsided.** Volatility rarely drops from very high to very low overnight. It jumps from very low to very high overnight, "that's what kills you" ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:14:33–1:15:04).
- **Who it is for.** "Definitely not something I recommend for beginners" or for intermediate traders ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:13:30).
- **The same shape with numbers, for index options.** An asset manager's backtest of selling index puts with a daily hedge, 1996 to 2016, shows small steady returns and losses in sudden moves in either direction, such as September 2008 and March 2000 ([[aqr-understanding-the-volatility-risk-premium-2018|AQR volatility premium paper]], pp. 6–8). The paper does not mention the VIX or the funds built on it.

## Criticisms and limits

- **One source, from memory.** The 2018 figures and dates are his recollection, and the captions garble the fund names in places.
- **An unclear passage.** He says SVXY "erodes over time" while explaining why its holder gains in a flat market ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:11:57). The sentence does not make sense as spoken, and the mechanism is not explained.
- **He sells the strategy.** The one result quoted is for a product he sells, for one year.
- **Steady gains with a rare wipe-out** is the pattern he describes for the short side. A year or two of good results says little about such a strategy, as he implies himself.

## Gaps

- The funds' own prospectuses and the index provider's description of the VIX: tier 1 sources for how these products work and why they lose value.
- An account of the 2018 event from a primary source.
- Whether a Swiss resident can buy these US-listed funds. The planned broker blocks US-listed funds for retail clients in the EEA and the UK and does not say where a Swiss resident stands; see [[etfs-for-european-investors]].

## Related

- [[short-selling]]: another way of losing more, or faster, than expected.
- [[leverage]]
- [[backtesting-pitfalls]]: a test that contains no collapse says nothing about one.
- [[market-bubbles]]
