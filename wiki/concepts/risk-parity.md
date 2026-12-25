---
type: concept
title: Risk parity
aliases: ["equal risk weighting", "risk-parity portfolio", "risk parity portfolio"]
tags: [allocation, leverage, quant]
created: 2026-12-25
updated: 2026-12-25
---

# Risk parity

A way of setting a portfolio's weights so that each asset class contributes the same amount of risk, instead of the same amount of money. The wiki has one account of it, in an MIT lecture of 2013 by a former trading manager (tier 3: a professional's lecture with invented examples, no data and no blackboard captured), and one practitioner's remark. Nothing here measures results.

## How it works

- **The idea.** "risk parity really means equal risk weighting rather than equal a market exposure" ([[mit-18s096-portfolio-management|MIT portfolio management lecture 2013]], 50:41). It starts from the observation that mixing assets that do not move together gives the same return with a lower standard deviation ([[mit-18s096-portfolio-management|MIT portfolio management lecture 2013]], 33:48).
- **For shares and bonds.** Because bonds have moved less than shares, the lecturer puts equal risk at about "25% of stocks, 75% of bonds", and the mix is then borrowed against to bring the return back up ([[mit-18s096-portfolio-management|MIT portfolio management lecture 2013]], 59:29).
- **Why borrowing does not hurt the ratio.** Borrowing to hold twice as much of an asset doubles the standard deviation and leaves the [[sharpe-ratio|Sharpe ratio]] unchanged ([[mit-18s096-portfolio-management|MIT portfolio management lecture 2013]], 58:23, 1:02:15).
- **What it is measured against.** The mix of 60% shares and 40% bonds, which in that mix carries most of the risk in the shares, and which managers are still judged by.

## Evidence

None. The lecture's cases are invented, and its history is told from memory. Alvarez says he tested risk parity among other sizing methods and found equal sizing about as good; see [[position-sizing]]. He shows no figures either.

## Criticisms and limits

- **It leans on the past.** It overweights the asset that history shows as less volatile, did poorly when bonds sold off, and by the lecturer's verdict "has the same problems" as other methods ([[mit-18s096-portfolio-management|MIT portfolio management lecture 2013]], 1:25:56).
- **Crowding.** "When everybody start to implement the same optimal strategy for your own as individual, the whole system is actually not optimized. It's actually in danger." ([[mit-18s096-portfolio-management|MIT portfolio management lecture 2013]], 1:07:42).
- **Leverage.** The method needs borrowing against bonds. The lecture gives no cost of borrowing, margin terms or forced sale; see [[leverage]].
- **Volatility as the yardstick.** The lecturer himself doubts it: "volatility is really not the best measure in my view of risk" ([[mit-18s096-portfolio-management|MIT portfolio management lecture 2013]], 1:21:05).
- **Institutional and American.** Nothing on how a private investor would do it, on costs, or on Switzerland.

## In practice

The wiki records the idea so that the term can be read where sources use it. It holds no rule set that could be tested and no fund's record.

## Gaps

- A study with data: returns, drawdowns and the cost of the borrowing, over periods when bond yields rose.
- The founding papers, and a critical one.

## Related

- [[asset-allocation]]
- [[position-sizing]]
- [[leverage]]
- [[sharpe-ratio]]
- [[value-at-risk]]
- [[rebalancing]]
