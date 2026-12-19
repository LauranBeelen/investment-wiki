---
type: concept
title: Reward-to-risk ratio
aliases: ["risk-reward ratio", "profit to loss ratio", "profit loss ratio", "break-even win rate", "R multiple"]
tags: [trading, risk, systematic, trader]
created: 2026-12-08
updated: 2026-12-19
---

# Reward-to-risk ratio

What a trade is meant to make, set against what it is allowed to lose, together with the share of winning trades that the ratio then requires. Five sources in the wiki use the idea under different names: "profit to loss ratio", "two to one", "R" and the R multiple. None of them shows a record, so this page holds the arithmetic and each trader's own description of his results.

## How it works

### The arithmetic

Ross Cameron, a day trader who sells courses, sets it out in his book with one stock bought at $30 ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:41:24–2:44:02):

| Sell at a loss at | Target | At risk | To gain | Reward to risk | Winners needed to break even, as he states it |
|---|---|---|---|---|---|
| $20 | $40 | $10 | $10 | 1 to 1 | 50% |
| $10 | $40 | $20 | $10 | 1 to 2, which he calls "inverted" | 66% |
| $20 | $50 | $10 | $20 | 2 to 1 | 33% |

- **The rule behind the table.** The break-even share of winners is the amount at risk divided by the sum of risk and reward (this page's arithmetic). It gives his three figures, with 66% and 33% as two thirds and one third rounded down.
- **In units of risk.** The average result per trade is the share of winners times the ratio, minus the share of losers (this page's arithmetic). At 50% winners and 2 to 1 that is half a unit of risk per trade. [[pullback-to-broken-swing-level]] applies the same sum to another creator's claim.
- **The two numbers belong together.** "All traders should know their profit loss ratios and their success rate" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:45:04–2:45:35).
- **A high win rate is not a profit.** His example is nine winners of $100 and one loss of $1,000 ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:06:23). The reverse also holds: "You can have a success rate of 40% or lower and be green" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:08:29).
- **What the table assumes.** Every loser loses the planned amount and every winner reaches the target. He raises the objection himself: with losers of $9 and winners of $1, a trader can be behind while winning more than half the time ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:42:59).

### Planned against realised

- Cameron says he looks for a "minimum of a 2:1 profit to loss ratio" and expects to fall short of it: "I'm likely to walk away a little short" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:44:33). His floor is 1 to 1 once the trade is over ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:45:04).
- His reason is that the two sides are not alike. The loss can be set in advance. Whether the target is reached is, in his words, "an educated guess" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:44:33–2:45:04).
- His own figures five months later are below the plan. On winning days his average winner is $1,300 and his average loser $900. On losing days the average winner is about $1,000 and the average loser $2,600 ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 36:35–37:06). That is about 1.4 to 1 and about 0.4 to 1 (this page's arithmetic).
- For beginners he designs the other way round. The plan he gives to paying members aims at "a high degree of accuracy", and he says of it that "you sacrifice your profit loss ratio" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 4:19:57).
- He says most traders who fail trade with an inverted ratio. He gives no figure and no source for that ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:46:37).
- A video of 2016 shows the plan and the practice side by side. He says "I focus on a 2 to1 profit loss ratio" ([[cameron-level-2-market-data|Cameron Dec 2016]], 49:27). In a trade replayed in the same video he sells three quarters of the position early, and says "once I have profit I start to take some off the table" ([[cameron-level-2-market-data|Cameron Dec 2016]], 45:47, 46:50). Selling part before the target lowers the ratio realised on the whole position (this page's arithmetic).
- There he calls accuracy and the profit loss ratio a trader's "metrics", and uses them on simulator results to decide when a student is ready for real money ([[cameron-level-2-market-data|Cameron Dec 2016]], 52:01–52:32). See [[backtesting-pitfalls]].
- A video of January 2021 shows what the exit does to the ratio. He held a gain of $10,000 because he "needed it to go up a dollar a share", and it became a loss of $10,000. In another share he was up about $9,000 and stopped out $15,000 down ([[cameron-biggest-red-day|Cameron Jan 2021]], 06:00, 15:50–16:24). The planned ratio was the same in both. See [[cameron-rules-against-practice]].

### The same idea as a unit: R

Adam Grimes measures every trade in "R", the amount first risked, and states stops and targets as multiples of it ([[rayner-adam-grimes-interview|Grimes 2023]], 1:32:14–1:32:44). See [[position-sizing]] for how the unit is sized.

[[rayner-teo|Rayner Teo]]'s beginner course calls the same unit the R multiple and prefers it to dollars and percent, because those do "not take into consideration your risk per trade" ([[rayner-stock-trading-course|Teo course 2019]], 13:59). His example sets a trade with no stop, $100 at risk for a gain of $50, against one with a $5 stop and a gain of $10, and calls the second the better trade ([[rayner-stock-trading-course|Teo course 2019]], 14:31–17:05). The comparison holds per unit of risk. It does not say which trade was more likely to work (this page's reading).

### What each source reports

| Source | Ratio | Share of winners | Record shown |
|---|---|---|---|
| [[cameron-how-to-day-trade-audiobook\|Cameron book 2024]], 2:44:33, 11:29 | At least 2 to 1 planned, at least 1 to 1 kept | 69% overall, as he states it | None. "Audited" is asserted |
| [[cameron-why-i-make-youtube-videos\|Cameron Sep 2024]], 36:35–37:06 | About 1.4 to 1 on winning days and 0.4 to 1 on losing days (this page's arithmetic) | 69% on winning days, 50% on losing days | Read from his own screen |
| [[cameron-level-2-market-data\|Cameron Dec 2016]], 49:27 | 2 to 1 planned: "I risk 100 to make 200" | Not stated | None |
| [[cameron-biggest-red-day\|Cameron Jan 2021]], 46:37, 54:52 | Not stated. His largest winning trade of 2020 was about $120,000 and his largest loser $58,000 | Loses "30% of the time" | Read from his own screen |
| [[trading-channel-day-trading-strategy\|Trading Channel 2021]], 40:37 | A target at 2 to 1 | About half | None |
| [[rayner-stock-trading-course\|Teo course 2019]], 1:11:19–1:11:49 | 2 to 1, in an invented example | Half, in the same example | None. He gives no figure for his own trading |
| [[rayner-adam-grimes-interview\|Grimes 2023]], 1:34:19, 1:16:04 | Often out of the whole position at 1 R | "A little bit more than 50%" | None in the interview |
| [[rayner-peter-brandt-interview\|Brandt 2024]], 1:21:01, 1:41:23–1:42:27 | Not stated as a ratio. 10% to 15% of his trades give 80% to 90% of the year's profit | Wrong on 45% to 50% | None |

The sources describe two shapes. Grimes aims for many trades of similar size, so that "no one trade is going to make my year" ([[rayner-adam-grimes-interview|Grimes 2023]], 1:16:34–1:17:05), and Cameron's beginner plan aims at accuracy. Brandt lives on a few large winners, and Grimes mentions a trader who won about 11% of the time and did the same ([[rayner-adam-grimes-interview|Grimes 2023]], 1:15:33–1:16:04).

## Evidence

None. Every figure above is a trader's statement about himself. The arithmetic is exact, and it says nothing about whether any method reaches the numbers put into it.

## Criticisms and limits

- **Costs are left out.** Cameron's break-even figures ignore commissions, the gap between buying and selling prices, and slippage. Each raises the share of winners needed (this page's arithmetic). His one cost figure: fees and commissions took $90,000 of $740,000 of gross profit in December 2020, about 12% ([[cameron-biggest-red-day|Cameron Jan 2021]], 06:31; this page's arithmetic). His own automated test failed on slippage and unfilled orders. See [[backtesting-pitfalls]].
- **The target is a guess, by his own account.** A planned ratio is a hope until the trades are counted.
- **The loss side is not fixed either.** A halted share can reopen "far below your maximum acceptable loss" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:57:00). See [[order-types]].
- **The two numbers pull against each other.** Selling winners early raises accuracy and lowers the ratio, as he says ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:11:35–3:12:38).
- **No sample size.** He says the ratio and the success rate "will indicate whether a strategy is sustainable" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:45:04–2:45:35), and does not say over how many trades. His own test for a beginner is five or six winning weeks at one trade a day. See [[backtesting-pitfalls]].
- **"Statistically."** The book compares a run of losses to a salesperson's: "After a string of rejections, a sale statistically is right around the corner" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:37:15). A past run does not change the odds of the next trade (unsourced). A similar claim in his video of 2024 is on [[position-sizing]]. In a video of 2016 he says of one entry "I know statistically that we get a quick snap", and shows no count ([[cameron-level-2-market-data|Cameron Dec 2016]], 39:05).
- **Four of the five sell courses.** Cameron, Grimes, Teo and the author of the Trading Channel tutorial all teach for money. See [[finance-video-red-flags]].

## In practice

A strategy page in this wiki states an entry, a stop and a target, so its planned ratio can be read off, and a backtest can then report the realised ratio and the share of winners after costs. `CLAUDE.md` requires a strategy to be backtested before paper trading. It does not yet say which figures a backtest must report. These two are candidates, and the owner has not chosen any.

## Gaps

- A source that measures win rates and ratios for a defined method, after costs.
- The mathematics that joins this page to [[position-sizing]]: how the chance of losing an account depends on the share of winners, the ratio and the size of each bet.
- A study that reports win rates and ratios per trade for real accounts. The two Taiwan drafts on [[day-trading]] give the share of day traders who profit after costs and their returns per day, and no win rate or ratio per trade. The two US studies named in [[source-suggestions-2026-12]], Garvey and Murphy (2005) and Jordan and Diltz (2003), are not read.

## Related

- [[position-sizing]]: how much is put at risk on each trade.
- [[order-types]]: where the stop goes, which sets the risk side.
- [[day-trading]], [[discretionary-trading]]
- [[pullback-to-broken-swing-level]]: a setup with a 2 to 1 target and a claimed win rate.
- [[low-float-momentum-pullback]]: a second setup with a 2 to 1 target, and partial exits that work against it.
- [[backtesting-pitfalls]]: why a planned ratio and a tested one differ.
- [[ross-cameron]], [[adam-grimes]], [[peter-brandt]]
