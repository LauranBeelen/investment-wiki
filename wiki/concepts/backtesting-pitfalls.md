---
type: concept
title: Backtesting pitfalls
aliases: ["backtest", "backtesting", "overfitting", "curve fitting", "look-ahead bias", "out-of-sample testing", "strategy verification"]
tags: [systematic, testing, trader]
created: 2026-12-08
updated: 2026-12-08
---

# Backtesting pitfalls

A backtest runs a trading rule over past prices to see what it would have earned (unsourced; the one source here uses the word without defining it). This page collects the ways a backtest misleads and the checks a practitioner recommends. It matters here because this project's trader rules require a strategy to be backtested before it is paper traded.

The page rests on one source: an interview with Cesar Alvarez, who has tested strategies for about twenty years and sells testing as a service. See [[cesar-alvarez]].

## How it works

Alvarez names three ways a good-looking backtest is wrong ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 30:03):

| Fault | What it means |
|---|---|
| Looking into the future | The test uses information that was not available on the day of the trade |
| A coding mistake | The program does not do what the rules say |
| Overfitting | The rules are tuned to the past data so closely that they describe its accidents |

His working assumption is that a very good result is one of these until shown otherwise. A client's ten-year test with 110% a year and a 15% drawdown is one he "can almost guarantee" is flawed. Even 50% a year with a 30% drawdown would make him look for a mistake ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 30:03–31:04).

## Checks he uses

- **Independent re-coding.** Someone who has not seen the code builds the strategy again from the plain-English rules. A second person is unlikely to repeat the first person's mistake. Connors hired him for exactly this in 2003 ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 24:21–24:53, 29:32–30:03).
- **Parameter sensitivity.** Change a parameter slightly and see how much the result moves ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:34:39).
- **Out-of-sample data.** Hold part of the history back and test on it afterwards ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:34:39–1:35:11).
- **Another universe.** Run the rules on a different index. A smaller edge is normal and usually comes from liquidity, volatility or the number of stocks. Making money on one index and losing on another is "a bad sign, run away" ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:35:42–1:37:15).
- **The opposite rule.** If picking the most volatile candidates helps, also test picking the least volatile. If the result is unchanged, the ranking is doing nothing ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:44:02–1:45:02).
- **Dependence on one holding.** Check that the result is not owed to one stock bought at the right moment. He names Apple, Tesla and Nvidia, and caps each position's gain so that none can dominate ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:04:42–1:06:46).
- **Gut feel.** He lists it first among his signs of overfitting ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:34:39).

## What a backtest cannot show

- **A regime that is not in the data.** His stock and bond rotation was tested on years in which bonds had risen since 1982. The test could not say what a bond bear market would do, and 2022 brought one ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:17:38–1:19:12).
- **The worst loss.** "The biggest drawdown is always in the future": live trading will at some point fall further than the test did ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:38:50–1:39:21).
- **Whether the edge persists.** See [[strategy-decay]].
- **Whether the trader will follow it.** Most people abandon a rule set at the first drawdown ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 48:10–48:40). He keeps two rules that make his results slightly worse because they help him keep trading ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 57:58–59:29).

Two further cautions from the same interview:

- A strategy tested on a single instrument, such as one index fund, is easier to overfit than one tested across many stocks ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:32:37–1:33:08).
- It is easy to invent a story afterwards for why a rule works in one place and not in another ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:37:47).

## Evidence

None is shown. These are one practitioner's working habits, described from memory in a conversation. He gives no example with numbers apart from the client result above, and his first paid verification job itself contained a spreadsheet mistake that the client caught ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 24:53–25:24).

## Criticisms and limits

- **He sells the remedy.** Alvarez is paid to verify and test strategies, so advice to have strategies independently verified is also advice to hire someone like him.
- **Gut feel is not a test.** One of his three signs cannot be written down or checked by anyone else.
- **Costs are missing.** The interview does not say how his tests treat commissions, the gap between buying and selling prices, taxes, or companies that left the market. He mentions commissions once, in another context ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:55:51).
- **Many tries.** He has tested hundreds of strategies. The interview does not discuss how testing many ideas on the same data raises the chance that one looks good by luck.
- **Data quality** comes up only as trust: he says he trusts data for the US, Canada and Australia ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:08:52–1:09:23).

## In practice

`CLAUDE.md` says a strategy needs a wiki page with status `backtested` before paper trading. It does not yet say what a backtest must include to earn that status. The checks above are candidates. None has been adopted, and a stronger source than one interview should come first.

## Gaps

- Research on how backtests mislead, with numbers: work on overfitting and on testing many strategies at once. Titles are suggested in [[source-suggestions-2026-12]].
- How to model costs and delisted companies in a test.
- Documentation for whichever testing tool the project ends up using.

## Related

- [[strategy-decay]]: what happens after a sound backtest.
- [[systematic-investing]]
- [[strategy-rotation-by-recent-performance]]: his answer to not knowing when a strategy has died.
- [[technical-analysis]]: chart tools, none of which the wiki holds a test for.
- [[llm-trading-agents]]: a trading setup with nothing to backtest.
