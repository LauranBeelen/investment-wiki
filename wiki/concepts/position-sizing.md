---
type: concept
title: Position sizing
aliases: ["equal weighting", "position limits", "Kelly formula", "risk parity", "bet size"]
tags: [trading, systematic, risk, trader]
created: 2026-12-08
updated: 2026-12-08
---

# Position sizing

The rule for how much of an account goes into each trade. It decides how much one bad trade can cost, separately from how often the strategy wins. This project's trader rules require position limits to be enforced in code, so the page also records what limits sources actually use.

## How it works

### Equal sizes

Cesar Alvarez, who tests rule-based stock strategies, uses the simplest rule there is:

- Each strategy he trades gets 20% of the account, and a strategy with ten positions puts 10% in each ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 43:00–44:02).
- He has tested inverse-volatility sizing, risk parity and the Kelly formula. Some are "slightly better", but equal sizing does "just as good 90% of the time" and is far easier. He adds complexity only when it buys a lot ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 43:32–44:02).
- He lists the belief that complicated sizing is the answer among the things traders wrongly hold true ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:46:36).

The interview does not explain what the other three methods are.

### Size as the risk control

- In his mean reversion strategies a tight stop-loss made results worse, so the size of each position is what limits the damage. On the long side the worst case is losing the whole position, and his worst was about 75% ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 59:29). See [[mean-reversion-trading]].
- A short position has no such ceiling. After one doubled against him he found he could not think. His fix was a thought exercise: assume the position doubles, ask whether he could still follow his rules, and shrink it until the answer is yes, then a little more. His example went from $10,000 to $7,000 a position ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 51:14–52:16). See [[short-selling]].

### Stopping a winner from taking over

A position that doubles is twice the size of every new one. He sells at a profit target of 50% to 100% for that reason and often buys the same stock back at normal size ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:05:44–1:06:46). See [[trend-following-and-breakouts]].

### Risk per trade as the unit

Adam Grimes measures every trade in "R", the amount first risked. He thinks of it as a distance on the chart, from entry to stop, which multiplied by the position size gives the money at stake ([[rayner-adam-grimes-interview|Grimes 2023]], 1:32:14–1:32:44). Stops and targets are then stated in R: a stop tightened to 0.8 or 0.9 R, a profit taken at 1 R ([[rayner-adam-grimes-interview|Grimes 2023]], 1:33:15, 1:34:19). See [[order-types]].

He does not say what share of his account one R is. What he does say is about the spread of outcomes: he aims for consistency, so that "no one trade is going to make my year", while one trade could still damage it badly ([[rayner-adam-grimes-interview|Grimes 2023]], 1:16:34–1:17:05). He contrasts a trader he knew who won about 11% of the time and lived on a few large trades ([[rayner-adam-grimes-interview|Grimes 2023]], 1:15:33–1:16:04).

Peter Brandt, a futures trader, does size the unit. On a $1,000,000 account he wants to lose no more than $6,000 to $8,000 if the first stop is hit, which is 0.6% to 0.8% of capital, and he went to 1.1% on one trade in January 2024 ([[rayner-peter-brandt-interview|Brandt 2024]], 1:34:01–1:34:34). The number of contracts follows from that: the amount divided by the loss per contract between the entry price and the stop ([[rayner-peter-brandt-interview|Brandt 2024]], 1:33:31, 1:35:07). A wide stop therefore means a small position ([[rayner-peter-brandt-interview|Brandt 2024]], 1:38:48).

- He says sizing is what ends up "flunking people out" of trading more than anything else, because they get too big too quickly ([[rayner-peter-brandt-interview|Brandt 2024]], 1:32:58).
- In his first years he risked 5% to 10% of his capital on a trade, and says the idea frightens him now ([[rayner-peter-brandt-interview|Brandt 2024]], 1:05:52–1:06:22).
- He states that a trader who risks 4% of capital on a trade will go broke, however good, and attributes this to probability theory ([[rayner-peter-brandt-interview|Brandt 2024]], 1:06:22). See "Criticisms and limits".
- His results have the opposite shape to the one Grimes aims for. He is wrong on 45% to 50% of trades, and 10% to 15% of them produce 80% to 90% of the year's net profit ([[rayner-peter-brandt-interview|Brandt 2024]], 1:21:01, 1:41:23–1:42:27).
- After entry he cuts the amount at risk as fast as he can. See [[order-types]] and [[classical-chart-patterns]].

## What other sources use

| Source | Limit | Context |
|---|---|---|
| [[rayner-cesar-alvarez-interview\|Alvarez 2024]], 43:00 | 10% a position, 20% a strategy | Rule-based stock strategies, his own account |
| [[rayner-peter-brandt-interview\|Brandt 2024]], 1:34:01 | 0.6% to 0.8% of capital lost if the stop is hit | Futures, his own account. The size of the position follows from the distance to the stop |
| [[trading-channel-day-trading-strategy\|Trading Channel 2021]], 41:40 | An amount small enough to lose without emotion; no figure | A creator's tutorial on a trading setup |
| [[herk-claude-24-7-trader\|Herk 2026]], 17:56 | "Max 5% of my portfolio per position", at most three new positions a week | A suggested guardrail for a trading agent run by a language model |
| [[nischa-changing-how-i-invest\|Shah Jun 2026]], 09:52, 10:22 | About 20% of a portfolio in individual stocks; "closer to 5% if that" for a newer investor | A long-term investor's cap on all stock picks together |
| [[buffett-lecture-investor-center\|Buffett lecture]], 28:15 | Few and large: a lifetime "punch card" of 20 decisions | Long-term ownership of businesses |

These are not the same question. Alvarez and Herk size individual trades inside a trading account. Brandt limits what a trade can lose if its stop is hit, not how much money is in it, so his figure cannot be set beside theirs: with a stop 5% away from the entry, a loss of 0.7% of capital corresponds to a position of 14% of capital (this page's arithmetic). Shah caps the whole stock-picking part of a portfolio, which is on [[asset-allocation]]. Buffett argues for concentration, which is on [[value-investing]].

## Evidence

None is shown. Alvarez reports the direction of his tests and no figures. Herk's limits are suggestions in a tutorial, with no test. Shah's and Buffett's are judgments. Brandt describes his own practice and shows no record.

## Criticisms and limits

- **"90% of the time" is an impression**, not a count, and the interview says nothing about the other 10%.
- **Equal sizing ignores differences in risk.** A volatile stock and a quiet one get the same money. Alvarez accepts that, and elsewhere ranks stocks by volatility when choosing among them ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:41:55–1:42:25).
- **His sizing for shorts rests on what he can bear**, not on a calculation.
- **"Risk 4% and you go broke" is stated as a law.** Brandt gives no derivation ([[rayner-peter-brandt-interview|Brandt 2024]], 1:06:22). Whether a run of losses ruins an account also depends on how often the trader wins and by how much, which the remark leaves out (unsourced). It is recorded as his rule of thumb. By his own account he risked more than that for years and survived, which he puts down partly to luck ([[rayner-peter-brandt-interview|Brandt 2024]], 1:05:52–1:06:54).
- **A stop does not cap the loss.** Brandt's limit assumes the stop is filled near its price. He says himself that news can make a market cascade ([[rayner-peter-brandt-interview|Brandt 2024]], 1:46:06). The interview does not discuss a price that jumps past a stop.
- **Limits in a prompt are not limits.** Herk writes his into the model's instructions. This project requires them in code. See [[llm-trading-agents]].

## In practice

`CLAUDE.md` requires position limits, a daily loss limit and a kill switch in code before the first order path is written. It does not set the numbers. The table above is what sources use, not a recommendation, and the owner has not chosen any.

## Gaps

- A source that explains and tests the sizing methods Alvarez names.
- How leverage and margin change the picture. See [[leverage]].
- What share of an account one unit of risk should be. Grimes uses the unit and never sizes it. Brandt gives his own figure, 0.6% to 0.8%, and no reasoning beyond experience.
- The mathematics of ruin: how the chance of losing an account depends on the size of each bet, the share of winners and their size. It would show what Brandt's remark about 4% can and cannot mean.

## Related

- [[classical-chart-patterns]]: the method Brandt's sizing belongs to.
- [[asset-allocation]]: sizing at the level of the whole portfolio.
- [[mean-reversion-trading]], [[short-selling]], [[trend-following-and-breakouts]]
- [[backtesting-pitfalls]]
- [[llm-trading-agents]]
- [[order-types]]: where the stop goes, which sets the risk a size is based on.
