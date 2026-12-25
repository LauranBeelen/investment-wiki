---
type: concept
title: Value at risk
aliases: ["VaR", "value-at-risk", "risk limits", "Monte Carlo simulation", "historical simulation"]
tags: [risk, volatility, quant, trading]
created: 2026-12-25
updated: 2026-12-25
---

# Value at risk

Value at risk turns a set of positions into one number: the loss that should be exceeded only with a stated small probability over a stated time, if the future resembles the data used. The wiki's account rests on one MIT lecture of 2013 by a bank's risk officer (tier 3: an identifiable professional teaching his own group's methods, with no slides captured and no test shown). A Nobel committee survey gives one worked example. What it leaves out is listed under the limits.

## How it works

- **The definition.** It is a point in the spread of a position's possible outcomes: "I want to know the worst 1% of the outcomes" ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 09:21).
- **What it is for.** It answers how much money must be held to support a position ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 13:29). The lecturer's group uses it to tell management what is on the books and to guard against concentrations and surprises.
- **One asset.** The standard deviation of the return series times 2.33 gives the 1% figure, if returns follow the normal curve ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 30:38).
- **Many assets.** A list of positions in dollars, long and short, is multiplied with a matrix of covariances built from return data ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 47:29, 50:38).
- **By simulation.** Monte Carlo simulation generates outcomes, sorts them and counts: of 10,000 outcomes the 1% figure is the 100th worst ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 1:01:08).
- **From history.** Of historical simulation, which replays past changes on today's positions, he says only that "fat tails are built into it" ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 1:19:32).

## Evidence

- **Breached more often than stated.** In the lecturer's example the 1% figure was 4.2%, and losses passed it 1.5% of the time, which he reads as fat tails ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 26:59). It is one series, tested on the data it was estimated from.
- **A worked example from a survey.** The Nobel committee's text for the 2003 prize works a value-at-risk figure from a forecast of volatility; see [[volatility]].

No source in the wiki tests the measure against later losses.

## Criticisms and limits

- **It depends on choices.** How past days are weighted changes the measured volatility materially, and with it the answer ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 58:01). His regulators require at least a year of data ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 53:48).
- **Data.** Gaps must be filled, or a covariance matrix from uneven histories can imply a negative variance ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 1:09:33).
- **The size of a limit is judgment.** The measure says how much could be lost at a probability; how much loss is acceptable is, in his words, "where intuition and experience" come in ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 04:41).
- **Not treated in the lecture:** testing against later losses, positions that are hard to sell, correlations that change in a crisis, horizons beyond one day, and how large the losses beyond the cut-off are. The page needs a second source for these.
- **A bank's view,** United States, 2013. Nothing on private accounts.
- **An objection in principle: Taleb.** In a book talk he holds that "fragility is something I can measure" but "risk, you can't really measure" ([[google-talk-taleb-antifragile|Taleb Google talk]], 05:17), and that "With fat-tail processes you cannot make an inference from just a small sample" ([[google-talk-taleb-antifragile|Taleb Google talk]], 36:03). His test asks how the loss grows when the shock doubles, in a made-up case: "The market's down 5%, I lose a million. The market is down 10%, I lose $5 million. I'm fragile." ([[google-talk-taleb-antifragile|Taleb Google talk]], 55:06). He names no model and no crisis and tests nothing (tier 3), so the page still lacks a record of how such measures did in 2007 to 2009.

## In practice

For the trader this project plans (this page's reading): the method gives a way to state a one-day loss at a probability for a set of signed positions. The lecture's own example was breached half again as often as stated, and the answer moves with the weighting, so such a figure can inform a position limit and cannot stand in for the daily loss limit and the kill switch the trader rules require. The lecture says nothing on those.

## Gaps

- A critical source on the measure: its record in 2007 to 2009, and the alternatives regulators moved to.
- A test of a value-at-risk limit on a private-sized portfolio.

## Related

- [[volatility]]
- [[position-sizing]]
- [[leverage]]
- [[risk-parity]]
- [[backtesting-pitfalls]]
