---
type: concept
title: Position sizing
aliases: ["equal weighting", "position limits", "Kelly formula", "risk parity", "bet size"]
tags: [trading, systematic, risk, trader]
created: 2026-12-08
updated: 2026-12-25
---

# Position sizing

The rule for how much of an account goes into each trade. It decides how much one bad trade can cost, separately from how often the strategy wins. This project's trader rules require position limits to be enforced in code, so the page also records what limits sources actually use.

## How it works

### Equal sizes

[[cesar-alvarez|Cesar Alvarez]], who tests rule-based stock strategies, uses the simplest rule there is:

- Each strategy he trades gets 20% of the account, and a strategy with ten positions puts 10% in each ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 43:00–44:02).
- He has tested inverse-volatility sizing, risk parity and the Kelly formula. Some are "slightly better", but equal sizing does "just as good 90% of the time" and is far easier. He adds complexity only when it buys a lot ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 43:32–44:02). What risk parity means is on [[risk-parity]].
- He lists the belief that complicated sizing is the answer among the things traders wrongly hold true ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:46:36).

The interview does not explain what the other three methods are.

### Size as the risk control

- In his mean reversion strategies a tight stop-loss made results worse, so the size of each position is what limits the damage. On the long side the worst case is losing the whole position, and his worst was about 75% ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 59:29). See [[mean-reversion-trading]].
- A short position has no such ceiling. After one doubled against him he found he could not think. His fix was a thought exercise: assume the position doubles, ask whether he could still follow his rules, and shrink it until the answer is yes, then a little more. His example went from $10,000 to $7,000 a position ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 51:14–52:16). See [[short-selling]].

### Stopping a winner from taking over

A position that doubles is twice the size of every new one. He sells at a profit target of 50% to 100% for that reason and often buys the same stock back at normal size ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:05:44–1:06:46). See [[trend-following-and-breakouts]].

### Risk per trade as the unit

[[adam-grimes|Adam Grimes]] measures every trade in "R", the amount first risked. He thinks of it as a distance on the chart, from entry to stop, which multiplied by the position size gives the money at stake ([[rayner-adam-grimes-interview|Grimes 2023]], 1:32:14–1:32:44). Stops and targets are then stated in R: a stop tightened to 0.8 or 0.9 R, a profit taken at 1 R ([[rayner-adam-grimes-interview|Grimes 2023]], 1:33:15, 1:34:19). See [[order-types]].

He does not say what share of his account one R is. What he does say is about the spread of outcomes: he aims for consistency, so that "no one trade is going to make my year", while one trade could still damage it badly ([[rayner-adam-grimes-interview|Grimes 2023]], 1:16:34–1:17:05). He contrasts a trader he knew who won about 11% of the time and lived on a few large trades ([[rayner-adam-grimes-interview|Grimes 2023]], 1:15:33–1:16:04).

[[peter-brandt|Peter Brandt]], a futures trader, does size the unit. On a $1,000,000 account he wants to lose no more than $6,000 to $8,000 if the first stop is hit, which is 0.6% to 0.8% of capital, and he went to 1.1% on one trade in January 2024 ([[rayner-peter-brandt-interview|Brandt 2024]], 1:34:01–1:34:34). The number of contracts follows from that: the amount divided by the loss per contract between the entry price and the stop ([[rayner-peter-brandt-interview|Brandt 2024]], 1:33:31, 1:35:07). A wide stop therefore means a small position ([[rayner-peter-brandt-interview|Brandt 2024]], 1:38:48).

- He says sizing is what ends up "flunking people out" of trading more than anything else, because they get too big too quickly ([[rayner-peter-brandt-interview|Brandt 2024]], 1:32:58).
- In his first years he risked 5% to 10% of his capital on a trade, and says the idea frightens him now ([[rayner-peter-brandt-interview|Brandt 2024]], 1:05:52–1:06:22).
- He states that a trader who risks 4% of capital on a trade will go broke, however good, and attributes this to probability theory ([[rayner-peter-brandt-interview|Brandt 2024]], 1:06:22). See "Criticisms and limits".
- His results have the opposite shape to the one Grimes aims for. He is wrong on 45% to 50% of trades, and 10% to 15% of them produce 80% to 90% of the year's net profit ([[rayner-peter-brandt-interview|Brandt 2024]], 1:21:01, 1:41:23–1:42:27).
- After entry he cuts the amount at risk as fast as he can. See [[order-types]] and [[classical-chart-patterns]].

Rayner Teo's beginner course teaches the same calculation for shares, at tier 4. Risk 1% of the account, and divide that sum by the distance from entry to stop to get the number of shares ([[rayner-stock-trading-course|Teo course 2019]], 1:15:27–1:15:59, 1:18:02).

- With $100,000 and an entry at $100, a stop at $80 gives 50 shares, a stop at $90 gives 100 and a stop at $50 gives 20 ([[rayner-stock-trading-course|Teo course 2019]], 1:14:57–1:17:01).
- He says most traders risk 1% to 2%, and that half a percent is fine ([[rayner-stock-trading-course|Teo course 2019]], 1:18:02).
- His argument is an invented run of ten trades at 50% winners and two to one. A trader who risks half the account each time is gone after two losses, and one who risks 1% ends 5% ahead ([[rayner-stock-trading-course|Teo course 2019]], 1:11:49–1:13:54). He introduces it with "let me prove it to you" ([[rayner-stock-trading-course|Teo course 2019]], 1:11:19).
- In his worked example the rule buys 500 shares at $47 with a stop at $45. That is a position of $23,500, or 23.5% of the account ([[rayner-stock-trading-course|Teo course 2019]], 1:21:42–1:22:12; this page's arithmetic).

### Size within a day: one day trader's rule

Ross Cameron sells day-trading courses and trades shares of small companies on a one-minute chart. In a video of September 2024 he describes a rule he adopted that year. It is his own account of his own trading, at tier 4, with no record in the captions. It is kept here as one trader's untested rule and has no strategy page, as the owner chose. See [[ross-cameron]].

- **What prompted it.** His losing days usually began with a large loss, followed by a larger position to win it back, and reached his maximum loss for the day quickly ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 39:14–39:44). See [[investor-behaviour]].
- **His figures by kind of day.** On winning days 69% of his trades win, with an average winner of $1,300 and an average loser of $900. On losing days 50% win, with an average winner of about $1,000 and an average loser of $2,600 ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 36:35–37:06).
- **Start small.** Each day begins at a quarter of full size, about 5,000 shares. He does not increase it until he is ahead by 20 cents a share, which is $1,000 ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 37:41, 43:25–43:58).
- **Limits on the day.** A maximum loss of $5,000 and a goal of $5,000 ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 39:44, 41:18). A caution once 20% of the day's profit has been given back, and a hard stop at 50% ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 41:18–41:51). After three losses in a row he walks away or stays small ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 45:36–46:09).
- **What he reports.** More than 40 winning days in a row, and that he now teaches the rule to his members ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 37:41, 49:19).

His book of April 2024 gives the rules he says he already had ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]]). They are on this page and not on a strategy page, as the owner chose.

- **A loss limit per trade and per day.** The day's maximum loss equals the day's profit target, and the maximum loss on one trade is about 25% of that target. After three or four such losses in a row he stops ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:59:04–3:00:06).
- **No trade able to undo the day.** No single trade should be able to "erase more than one or two previous winners" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:06:23–3:06:54). He changes the amount at risk within a day only in small steps, from $100 to $150 or $75 in his example ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:06:54–3:07:25).
- **Raising size slowly.** His own share limit goes up by about 1,000 shares a week, from 10,000 toward 20,000 in his example, and back down in a losing run. The caption garbles the weekly figure ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:17:46–3:18:17).
- **After a losing run.** A smaller share limit, a daily loss limit cut to a half or a quarter, and one trade a day for five days. He keeps these until about half of the loss is recovered ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:26:03–3:26:34, 3:28:08).
- **For a beginner.** One trade a day until five or six winning weeks in a row, in a simulator or with a few shares, then real money, with size raised by 100 shares after two or three weeks in his example ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 4:20:29, 4:22:03–4:22:34, 4:26:14–4:26:45).
- **Limits held by the broker.** He has his broker set a maximum position size, in shares and in dollars, and a maximum daily loss on his account: "I still use both to this day" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:01:07–3:01:40). His reason is that "the judgment is in creating those rules", and that judgment is compromised once the limit has been passed ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:59:36).
- **The whole account in one stock.** A day trader "may allocate most or even all of their accounts buying power to one stock at a time" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:53:52–2:54:23).
- **Risk raised when he can "justify" it.** In a video of 2016 the amount at risk per trade is not fixed. He risks $100 to make $200, and at times $1,000 or $2,000, "because I know I can justify the risk" ([[cameron-level-2-market-data|Cameron Dec 2016]], 49:27–49:57). He also adds to a position that strengthens and sells most of it on the way up ([[cameron-level-2-market-data|Cameron Dec 2016]], 45:47, 46:50). He gives no rule for when the larger amount applies.

Where the book and the video differ:

- **The quarter-size start is not in the book.** That fits his statement that he adopted it in 2024.
- **Giving back profit.** In the book he stops after giving back "about 10 to 15% of my profit on the day" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:52:27). In the video the caution comes at 20% and the hard stop at 50% ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 41:18–41:51).
- **Old rules presented as new.** The book lists the stop after three losses and the rule against giving back half the day's profit among rules he had, and broke, in his first years ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 49:48). The video presents them as part of what he worked out in 2024.
- **The rules against his own figures.** The book caps a trade's loss at about a quarter of the daily target. With the $5,000 target that both recordings use, that is $1,250 (this page's arithmetic; the book gives $5,000 only as an example, [[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:15:11). The video reports an average loss of $2,600 on losing days ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 36:35–37:06).

A video of January 2021 shows these rules under strain. It is his own account of his largest losing day, about $65,000 ([[cameron-biggest-red-day|Cameron Jan 2021]], 02:18–02:50). The rule-by-rule comparison is on [[cameron-rules-against-practice]].

- **Size went up as the loss grew.** "Now, I'm every trade basically taking with big size cuz I'm trying to recover": positions of 25,000, 30,000 and 38,000 shares on a day he began with 1,000 ([[cameron-biggest-red-day|Cameron Jan 2021]], 11:11, 15:50, 17:58, 21:38).
- **The day's loss was six and a half times the day's goal.** His goal was $10,000 ([[cameron-biggest-red-day|Cameron Jan 2021]], 52:50). The book sets the day's maximum loss equal to the goal.
- **A broker-held limit covered one account.** "I start the day on my retirement account, I hit the max loss, and then I trade in my main account." He says he did this "quite a bit" in 2020 ([[cameron-biggest-red-day|Cameron Jan 2021]], 49:43–50:15).
- **A limit he sets, he can lift.** His own share limit for the next day is one he "could choose to override" ([[cameron-biggest-red-day|Cameron Jan 2021]], 50:46–51:17).
- **Why small size is resisted.** It rules out a quick recovery. At $650 a day the loss would take 100 days to earn back: "What's even the point of trading with small size?" ([[cameron-biggest-red-day|Cameron Jan 2021]], 32:32, 41:57–42:28).
- **The market sets a ceiling on size.** He cannot sell 30,000 to 50,000 shares at once without moving the price, and describes profits that fall as size rises "because of liquidity issues in the market" ([[cameron-biggest-red-day|Cameron Jan 2021]], 45:01–45:33, 47:38). His largest wins come from the same large size ([[cameron-biggest-red-day|Cameron Jan 2021]], 46:07–46:37).
- **The remedy of 2024 is already here.** For the next day he sets a maximum loss of $2,500 and at most 6,000 shares, and calls it "trader rehab" ([[cameron-biggest-red-day|Cameron Jan 2021]], 32:01, 55:24–56:25). This supports the point above that the 2024 video presents an old rule as new.

His unit differs from the others on this page. They size a trade against the account. He sizes it against the day's result so far, in shares and dollars, and gives no account size. So none of his numbers can be stated as a share of capital.

## What other sources use

| Source | Limit | Context |
|---|---|---|
| [[rayner-cesar-alvarez-interview\|Alvarez 2024]], 43:00 | 10% a position, 20% a strategy | Rule-based stock strategies, his own account |
| [[rayner-peter-brandt-interview\|Brandt 2024]], 1:34:01 | 0.6% to 0.8% of capital lost if the stop is hit | Futures, his own account. The size of the position follows from the distance to the stop |
| [[rayner-stock-trading-course\|Teo course 2019]], 1:18:02 | 1% of the account lost if the stop is hit; 1% to 2% called usual | A creator's beginner course on shares. The number of shares follows from the distance to the stop |
| [[trading-channel-day-trading-strategy\|Trading Channel 2021]], 41:40 | An amount small enough to lose without emotion; no figure | A creator's tutorial on a trading setup |
| [[cameron-why-i-make-youtube-videos\|Cameron Sep 2024]], 37:41, 39:44 | A quarter of full size until $1,000 ahead on the day; a maximum loss of $5,000 a day | Day trading shares of small companies, his own account. No account size given |
| [[cameron-how-to-day-trade-audiobook\|Cameron book 2024]], 2:59:04, 3:00:06 | A day's loss capped at the day's profit target; one trade's loss at about a quarter of it | Day trading, his own rules. Tied to a daily target and not to the account |
| [[cameron-biggest-red-day\|Cameron Jan 2021]], 49:43, 55:24–56:25 | After a $65,000 day: a maximum loss of $10,000 held by the broker, his own of $2,500, and at most 6,000 shares | Day trading, his plan for the following day. His usual size then was 30,000 to 50,000 shares |
| [[herk-claude-24-7-trader\|Herk 2026]], 17:56 | "Max 5% of my portfolio per position", at most three new positions a week | A suggested guardrail for a trading agent run by a language model |
| [[nischa-changing-how-i-invest\|Shah Jun 2026]], 09:52, 10:22 | About 20% of a portfolio in individual stocks; "closer to 5% if that" for a newer investor | A long-term investor's cap on all stock picks together |
| [[buffett-lecture-investor-center\|Buffett lecture]], 28:15 | Few and large: a lifetime "punch card" of 20 decisions | Long-term ownership of businesses |

These are not the same question. Alvarez and Herk size individual trades inside a trading account. Brandt and Teo limit what a trade can lose if its stop is hit, not how much money is in it, so their figures cannot be set beside the others'. For Brandt: with a stop 5% away from the entry, a loss of 0.7% of capital corresponds to a position of 14% of capital (this page's arithmetic). Cameron limits the size of a day's first trades and what the day can lose, in dollars. Shah caps the whole stock-picking part of a portfolio, which is on [[asset-allocation]]. Buffett argues for concentration, which is on [[value-investing]].

## Evidence

None is shown. Alvarez reports the direction of his tests and no figures. Herk's limits are suggestions in a tutorial, with no test. Shah's and Buffett's are judgments. Brandt describes his own practice and shows no record. Cameron reports a winning streak and figures read from his own screen. Teo's case for 1% is an invented sequence of ten trades. One measured fact on adding to losers: investors at a discount broker from 1987 to 1993 bought more of shares they held at a loss than of shares they held at a gain, 0.135 against 0.094 of the chances to do so ([[odean-reluctant-to-realize-losses-1998|Odean 1998]], p. 20). The study tests no sizing rule.

One finding from research bears on sizing by how a loss feels. In experiments most people refuse an even bet unless the win is at least twice the loss ([[kahneman-nobel-lecture-2002|Kahneman lecture 2002]], p. 13). Kahneman reports two limits: the pattern does not hold for losses large enough to mean ruin ([[kahneman-nobel-lecture-2002|Kahneman lecture 2002]], p. 14), and people who weigh a bet against their total wealth decide more nearly as if risk did not matter ([[kahneman-nobel-lecture-2002|Kahneman lecture 2002]], p. 16). It is a description of how people choose (tier 2, a prize lecture), and not a test of any sizing rule. See [[investor-behaviour]].

## Criticisms and limits

- **"90% of the time" is an impression**, not a count, and the interview says nothing about the other 10%.
- **Equal sizing ignores differences in risk.** A volatile stock and a quiet one get the same money. Alvarez accepts that, and elsewhere ranks stocks by volatility when choosing among them ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:41:55–1:42:25).
- **His sizing for shorts rests on what he can bear**, not on a calculation.
- **"Risk 4% and you go broke" is stated as a law.** Brandt gives no derivation ([[rayner-peter-brandt-interview|Brandt 2024]], 1:06:22). Whether a run of losses ruins an account also depends on how often the trader wins and by how much, which the remark leaves out (unsourced). It is recorded as his rule of thumb. By his own account he risked more than that for years and survived, which he puts down partly to luck ([[rayner-peter-brandt-interview|Brandt 2024]], 1:05:52–1:06:54).
- **A stop does not cap the loss.** Brandt's limit assumes the stop is filled near its price. He says himself that news can make a market cascade ([[rayner-peter-brandt-interview|Brandt 2024]], 1:46:06). The interview does not discuss a price that jumps past a stop.
- **The same assumption, taught as fact.** Teo tells beginners that if the stop is hit "you will lose a thousand dollars on the trade which is one percent of your trading account" ([[rayner-stock-trading-course|Teo course 2019]], 1:22:42). The planned broker says a stop order "is not guaranteed a specific execution price and may execute significantly away from its stop price" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2841). The conflict is marked on [[order-types]].
- **One percent at risk can be a large position.** Teo's own example puts 23.5% of the account into one share, and five such positions would exceed the account (this page's arithmetic). The course sets no limit on the number of open positions or on their total.
- **Halts.** Cameron gives the mechanism for shares: a halted stock cannot be sold, and "it could reopen far below your maximum acceptable loss" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:57:00). See [[order-types]].
- **A winning streak says nothing about size.** More than 40 winning days in a row is a count. What those days made, against the losing day that ends the run, is not given ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 37:41).
- **"Statistically" green.** Cameron says that if he keeps 60% to 70% accuracy after an early loss, "over the next 10 trades statistically I'll be able to finish the day green as long as I don't increase my size" ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 48:48). Whether a day ends ahead depends on the size of wins and losses as well as their number. On his own figures for losing days, half the trades win and the average loss is more than twice the average win ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 36:35–37:06). He makes the claim conditional on staying disciplined, which by his own account is what fails on those days.
- **A seller's rule.** He teaches it to paying members, and the only result offered for it is his own. See [[finance-video-red-flags]].
- **Limits in a prompt are not limits.** Herk writes his into the model's instructions. This project requires them in code. See [[llm-trading-agents]].
- **No formula for the limit itself.** A bank's risk officer says that how large a limit should be is "where intuition and experience" come in ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 04:41). His measure of how much a set of positions could lose is on [[value-at-risk]].

## In practice

`CLAUDE.md` requires position limits, a daily loss limit and a kill switch in code before the first order path is written. Since 2026-12-09 it also says that the daily loss limit covers all accounts together and cannot be lifted during a session, as the owner decided. It does not set the numbers. The table above is what sources use, not a recommendation, and the owner has not chosen any.

Cameron's account shows what a daily loss limit looks like in one trader's use: a fixed amount per day, a stop once half of the day's profit has been given back, and smaller size until the day is ahead ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 39:44, 41:18–41:51, 37:41). His book adds that his broker holds a maximum position size and a maximum daily loss on the account as a safety net, set with some room above his own limits ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:01:07–3:01:40). His reason is the one behind this project's rule that limits sit in code: "the judgment is in creating those rules" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:59:36). His own tighter limits rest on discipline, and he says that discipline is what fails when he is behind ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 36:03). A video of January 2021 shows the broker-held limit failing as well. It covered one account, and he says that in 2020 he moved to his other account after reaching it ([[cameron-biggest-red-day|Cameron Jan 2021]], 49:43–50:15). The share limit he set himself was one he could override ([[cameron-biggest-red-day|Cameron Jan 2021]], 50:46–51:17). Those two gaps are what the added sentence in `CLAUDE.md` closes.

The planned broker's pages show checks on single orders and no daily limit. Its "precautionary settings" cap the size and the value of one order in the desktop program, and an order over the cap needs a confirmation: "you can override the default size limit by clicking Yes in the warning box" ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], paras. 104–105 and 108–109). A setting lets orders sent by program skip the check ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], para. 284). In the 56 pages of its website and support material read, nothing is a daily loss limit, or a limit across accounts, held by the broker. It does close positions by its own rule: on margin it "will usually liquidate positions in your account immediately" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 88). See [[interactive-brokers]].

## Gaps

- A source that explains and tests the sizing methods Alvarez names.
- How leverage and margin change the picture. See [[leverage]].
- Whether the planned broker offers a daily loss limit held on its side at all. Its guides and support answers read so far show only warnings on single orders. See [[interactive-brokers]].
- What share of an account one unit of risk should be. Grimes uses the unit and never sizes it. Brandt gives his own figure, 0.6% to 0.8%, and no reasoning beyond experience.
- The mathematics of ruin: how the chance of losing an account depends on the size of each bet, the share of winners and their size. It would show what Brandt's remark about 4% can and cannot mean.
- A test of any rule that sizes trades by the day's result so far. Cameron's is described and not tested.

## Related

- [[classical-chart-patterns]]: the method Brandt's sizing belongs to.
- [[asset-allocation]]: sizing at the level of the whole portfolio.
- [[mean-reversion-trading]], [[short-selling]], [[trend-following-and-breakouts]]
- [[backtesting-pitfalls]]
- [[llm-trading-agents]]
- [[order-types]]: where the stop goes, which sets the risk a size is based on.
- [[risk-reward-ratio]]: what a trade is meant to make against the amount a size puts at risk.
- [[ross-cameron]], [[day-trading]]: the source of the rule for size within a day.
- [[investor-behaviour]]: chasing a loss, which that rule is meant to stop.
- [[cameron-rules-against-practice]]: one day trader's rules set beside his largest losing day.
