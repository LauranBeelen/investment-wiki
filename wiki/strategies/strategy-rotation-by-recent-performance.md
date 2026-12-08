---
type: strategy
title: Strategy rotation by recent performance
aliases: ["strategy rotation", "trading stable", "rotating among strategies"]
status: idea
approach: systematic
instruments: [stocks, etfs]
horizon: quarterly review
tags: [systematic, allocation, strategy-decay]
created: 2026-12-08
updated: 2026-12-08
---

# Strategy rotation by recent performance

A rule for dividing an account among several trading strategies: keep a list of strategies, rank them every quarter by how they have done lately, and trade only the top few. It is Cesar Alvarez's answer to the problem that nobody can tell quickly when a strategy has stopped working. See [[strategy-decay]].

**Status: idea.** The one source describes the rule in conversation and from memory. The ranking formula and the strategies being ranked are not given, so it cannot be coded or tested. The source is tier 3 and its author sells signals for some of the strategies involved. See [[cesar-alvarez]].

## Thesis

Why it should work, as Alvarez argues it:

- A strategy that has lost its edge shows poor recent results, so it never ranks near the top and gets no money. The trader does not have to decide that it is dead ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:22:20–1:23:51).
- A dead strategy cannot otherwise be recognised for one to three years, and nobody wants to trade one for that long ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:22:50–1:23:21).

Who is on the other side: nobody in particular. This is a rule about one's own strategies, not a trade against other investors. It adds no edge. By his own account it gives up some return.

## Rules

| Element | As described | Locator in [[rayner-cesar-alvarez-interview\|Alvarez 2024]] |
|---|---|---|
| List | About ten strategies of different types | 42:28 |
| Benchmarks on the list | A 200-day moving average rule on the fund SPY, and cash as an unofficial eleventh | 1:25:55–1:26:58 |
| Ranking | Performance over two lookback periods, which he recalls as three and nine months | 1:25:55, 1:28:31 |
| Selection | The best five | 43:00 |
| Weights | Equal, 20% each | 43:00 |
| Review | Every quarter | 42:28 |
| Override | A strategy built for one kind of market is placed by hand when that market arrives | 1:30:34–1:32:06 |
| Retirement | A strategy that has not ranked for about two years is reviewed and dropped | 1:22:20–1:22:50 |

Not specified by the source:

- How the two lookback periods are combined into one ranking. He says he does not remember exactly ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:28:31).
- What the ten strategies are. Some are sold as signals and some are private ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 41:57–42:28).
- What happens to open positions when a strategy is rotated out.
- Trading costs of switching.

## Evidence

Only his description of his own tests. No figures are given.

- **The planted loser.** He built a strategy designed to lose money almost every year and added it to the list in a backtest. It was almost never selected. On the few occasions a lucky three months put it in the top five, it lost for a quarter and dropped out again. The total result fell only slightly ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:23:51–1:25:25).
- **The cost.** In backtests, trading all ten strategies together does better than trading the top five. He accepts that in exchange for not having to judge when a strategy has died ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:26:58–1:27:28).
- **One case.** A breakout-style strategy on S&P 500 stocks stopped working. It had not ranked for two years, so he had not traded it, and he then dropped it ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:21:49–1:23:51).

## Failure modes and costs

- **It misses recoveries.** A sound strategy in a normal drawdown ranks low and is skipped just when it is about to rebound ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:28:31–1:29:32).
- **It chases recent results.** The host raises the worry that last year's best strategy is due a poor spell. Alvarez answers only that a longer lookback would be slower to drop a dying strategy ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:30:02–1:30:34).
- **It needs discretion.** Strategies that trade only in bull or only in bear markets rank badly exactly when their market begins, so he overrides the ranking by hand ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:30:34–1:32:06).
- **It needs many real strategies.** He notes that most people trade one or two ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:38:50). Variants of the same idea count as one ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 40:56–41:26).
- **Costs and taxes** of moving money between strategies every quarter are not discussed.

## Data needed

A return series for every strategy on the list, which means each of them has to exist as a tested strategy first. The wiki has no such strategy yet.

## Test record

None. No backtest or paper result exists for this page.

## Related

- [[strategy-decay]]: the problem this is meant to solve.
- [[backtesting-pitfalls]]
- [[trend-following-and-breakouts]]: the same idea, following recent strength, applied to stocks.
- [[position-sizing]]: the equal weights.
- [[systematic-investing]]
