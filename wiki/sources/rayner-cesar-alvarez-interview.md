---
type: source
title: "Trading Strategies That Work (With Cesar Alvarez)"
aliases: ["Alvarez 2024", "Cesar Alvarez interview"]
kind: transcript
authors: ["Cesar Alvarez", "Rayner Teo"]
publisher: "Rayner Teo (YouTube)"
published: 2024-02-19
url: https://www.youtube.com/watch?v=M6HH1N0h-0M
drive_id:
raw: raw/transcripts/rayner-cesar-alvarez-interview-raw.md
status: ingested
tier: 3
ingested: 2026-12-08
tags: [transcript, interview, systematic, backtesting, mean-reversion, trend-following, trading]
created: 2026-12-08
updated: 2026-12-08
---

# Trading Strategies That Work (With Cesar Alvarez)

A two-hour conversation (1:59:44) in which the trading creator Rayner Teo interviews Cesar Alvarez, the programmer who codes and tests Teo's trading systems. Alvarez describes how he tests rule-based stock strategies, which kinds he trades, and how he decides that one has stopped working. The transcript is in [[rayner-cesar-alvarez-interview-raw]]. The captions garble names: "Caesar" is Cesar, "Rainer" and "Rener" are Rayner, "Army Broker" is the testing program AmiBroker, "Albrits Quant Trading" is Alvarez Quant Trading, and "spy" is the fund SPY.

**Tier 3 because:** Alvarez is an identifiable practitioner describing about twenty years of his own testing and trading at length. It is not tier 2: nothing is shown, no rule is stated exactly, and every figure is quoted from memory. The title, the description and the host's own remarks are tier 4.

**Conflicts of interest:**

- Alvarez sells signals for the strategies he describes, through a service he calls Tranquility Trading, and runs a paid private trading group there (31:35, 1:58:27). He also tests strategies for paying clients (33:09).
- The host is one of those clients. He says Alvarez coded all of his quantitative systems and that he credits him in a book he is writing (00:00, 03:36).
- The host sells his own material. The description links a "free training" and a trading book of his.
- Nothing Alvarez says is challenged or checked during the conversation.
- No sponsor is read out and the description carries no affiliate code.

**How to use it:** for a practitioner's account of how backtests mislead, how trading edges fade, and how he judges whether a strategy still works. Much of it runs against his commercial interest, which makes it more credible than a sales pitch, but none of it is evidence. The strategies he names cannot be tested from this source, because he declines to give their rules.

## Summary

Alvarez studied computer science, worked on Microsoft Excel in the early 1990s, and began testing trading ideas in software around 2000. He says most of what he had read in magazines and on websites failed his tests. From 2003 he worked for the trading educator Larry Connors, for ten years by his count, most of them as director of research, and since 2013 he has tested strategies for clients and traded his own.

His main points are about method. A backtest that looks very good is probably wrong. The rules should be re-coded by someone else before they are trusted. Edges shrink as more people trade them, and he expects every strategy he trades to stop working eventually. Because that cannot be seen for a year or more, he keeps about ten strategies and each quarter trades the five with the best recent results.

He also describes families of strategies (mean reversion, breakouts, trend following, a volatility fund strategy, a stock and bond rotation) in outline only. Two of his findings cut against common advice: in his tests a stop-loss made mean reversion results worse, and equal position sizes did about as well as elaborate formulas.

## Key claims

### His background, as he tells it

- He took a computer science degree, started a doctorate and left after about six months (06:43–07:45).
- He joined Microsoft's Excel team in 1990 and left in 1996. He worked on the charting engine and says he added candlestick charts to Excel in about 1991 or 1992 (07:45, 14:56–16:30, 19:06).
- He started trading individual stocks in about late 1997, "got to believe I was a brilliant trader" through 1999, and lost some money when the market fell in 2000 (21:46–22:16).
- Around then he found AmiBroker, began testing ideas, and was disappointed that a lot of what he read "really didn't test out" (22:16–22:47).
- He took an online course from Larry Connors in 2002. Connors hired him in 2003 to check a strategy independently. His first spreadsheet contained a mistake, which he owned up to, offering to go unpaid (23:18–25:24).
- Within about a year he was Connors's director of research. He says he spent ten years there and left in 2013 (25:55, 39:53).
- Since then he has tested "hundreds and hundreds" of strategies for clients and says he does not trade them himself (33:09–34:42).
- He trades stocks and exchange-traded funds only. He has tested options and does not trade them, nor futures or currencies (40:24).

### Testing and verification

- **Independent re-coding.** He gives a strategy's plain-English rules to someone who has not seen his code. That person is unlikely to make the same mistake he made (29:32–30:03).
- **Results that are too good.** A client's ten-year backtest shows 110% a year with a 15% drawdown. He "can almost guarantee" one of three things: the test looks into the future, the code has a major mistake, or the rules are heavily overfitted. Even 50% a year with a 30% drawdown would make him suspect a mistake (30:03–31:04).
- **Signs of overfitting.** He uses three: gut feel, how much results change when a parameter is nudged, and data held back for out-of-sample testing (1:34:39–1:35:11).
- **One instrument is easier to overfit.** A strategy tested on a single symbol such as SPY is easy to fit by accident. He keeps looking for a sector-fund strategy and keeps discarding what he finds as overfitted (1:32:37–1:34:39).
- **Other universes.** A rule that works on one index need not work as well on another, and the reason is usually liquidity, volatility or the number of stocks. A rule that makes money on one and loses on another is "a bad sign, run away" (1:35:42–1:37:15). He warns that it is easy to make up a story afterwards for why a difference exists (1:37:47).
- **Dependence on one stock.** Without a profit target, a backtest can owe its result to one holding such as Apple, Tesla or Nvidia bought at the right moment. He caps gains at 50% to 100% so that no position grows that large (1:04:42–1:06:46).
- **History that lacks a regime.** His stock and bond rotation was tested on a period in which bonds had risen since 1982, so the test said nothing about a bond bear market (1:17:38–1:19:12).
- **Test the opposite.** If ranking candidates by high volatility helps, he also tests ranking by low volatility. If the result does not change, the ranking is doing nothing (1:44:02–1:45:02).
- **Waiting for confirmation.** In mean reversion, waiting for the price to turn up before buying removes "80%" or "90%" of the edge (56:24).
- **Secrecy.** He considers non-disclosure agreements worthless, since a breach cannot be detected, and says some of Connors's material ended up on the internet (35:12–35:43).
- He admits he no longer remembers the exact rules of his own strategies, only the concepts (1:02:08).

### Edges shrink and strategies die

- Mean reversion "worked really really well" from 2003 to 2008. Winners of 10% to 30% were common and his account moved 5% in a day (38:20–38:51).
- The edges have "definitely gotten smaller over the years" (55:22).
- Publishing rules: in the 2000s there were few systematic traders and an edge lasted years after publication. He thinks a good published strategy would now lose its edge within months (48:40–49:10).
- He adds that most people do not follow published rules anyway, and abandon a strategy at the first drawdown (48:10–48:40).
- Capacity: 100 subscribers trading $10,000 each across five positions put $200,000 into one stock, a fifth of the day's trading in a stock that trades $1 million a day. He says this is why he keeps his service small and his rules private (36:15–37:19).
- Strategies he has dropped: several mean reversion strategies that Connors published; one that relied on Federal Reserve data that stopped being published; and a breakout-style strategy on S&P 500 stocks that stopped working for two years (1:20:47–1:22:20).
- When a strategy stops working he does not re-optimize its parameters. He assumes the whole area is broken (1:55:51).
- He believes every strategy he trades will die, "whether it's tomorrow, a year from now, or 5 years from now" (1:54:19).
- He expects a time when the remaining edge is not worth his effort and a simple rule on a 200-day moving average would serve instead (1:55:51–1:56:23).
- His aim is now smaller drawdowns, not larger returns (1:29:32, 1:56:23).

### Telling whether a strategy is broken

- It is not obvious for one to three years. Strategies usually do not start losing heavily; they stop making money (1:22:50–1:23:21, 1:28:00).
- A drawdown deeper than the backtest's is not proof, because "the biggest drawdown is always in the future" (1:38:50–1:39:21).
- With a single strategy, he asks which market conditions it should profit in and whether it failed in those conditions recently (1:39:21–1:40:23).
- He needs six months to a year of results before he will consider a strategy broken, unless it "falls off the cliff" (1:40:23–1:41:25).

### Rotating among strategies

- He has about ten strategies. Each quarter he ranks them by recent performance and trades the best five, 20% of the account each (42:28–43:32).
- The ranking uses two lookback periods, which he recalls as three and nine months (1:25:55, 1:28:31).
- The list also holds a plain rule on SPY's 200-day moving average, and cash as an unofficial eleventh (1:25:55–1:26:58).
- A dead strategy never ranks in the top five, so he stops trading it without having to decide that it is dead. The S&P 500 strategy he dropped had not ranked for two years (1:22:20–1:23:51).
- He tested the idea by adding a strategy built to lose money. It was rarely selected and reduced the total only slightly (1:23:51–1:25:25).
- Trading all ten would have given better backtested results. He accepts less return in exchange for not having to judge when a strategy has died (1:26:58–1:27:28).
- The rotation misses the rebound of a strategy that is recovering from a drawdown (1:28:31–1:29:32).
- A strategy that only trades in one kind of market needs a manual override. He would place a bear-market strategy at the top when a bear market begins (1:30:34–1:32:06).

### Mean reversion

- The idea: a stock in an uptrend falls for two or three days, and the trader buys expecting it to bounce back (55:22–56:24).
- Stops. Connors asked him to test a 5% stop. Results improved with each wider stop he tried, up to 50%, and were best with no stop at all (56:56–57:58).
- He still uses a 50% stop and a time stop of about eight days. They cost a little in the tests and make the strategy easier for him to keep trading (57:58–59:29).
- Risk is then controlled by position size. His worst loss on a long position was about 75% (59:29).
- Entries were first placed at the close or the open, and later with limit orders (45:33–46:05).
- Four mean reversion strategies are really one, because they trigger together. Diversification means different types of strategy (40:56–41:57).
- When there are more signals than positions, he takes the most volatile stocks (1:41:55–1:42:25).
- He believes mean reversion is stronger outside the US. He has tested Canada, where the trades are good and too few. Australia is hearsay. He has not seen it work in currencies (1:07:17–1:10:26).
- Less liquid stocks have larger edges, since large traders cannot use them (1:08:20–1:08:52).

### Shorting

- He finds edges on the short side "stickier" because shorting is emotionally hard and practically awkward: shares must be found and orders are partly filled (38:51–39:23).
- He has woken to a short position up 100% against him (39:23).
- After one such loss he could not decide what to do. He concluded the position was too large and cut it until he could imagine a doubling and still follow his rules (51:14–52:16).
- He does not recommend short strategies for most people (53:49).

### Breakouts and trend following

- He separates them. A breakout is a stock making a new yearly or all-time high. Trend following only requires the price to be above a moving average (1:00:33–1:01:37).
- Breakout exits, as he recalls them: a profit target of 50% or 75%, a stop of 10% or 15%, and a time limit of about six months (1:02:40–1:03:10).
- Trend following exits: a profit target of about 50% or 75% and a trailing stop (1:03:10–1:03:41).
- Stops for both sit in the 10% to 20% range (1:04:11).
- Ranking: low volatility stocks for trend following, high volatility for breakouts, and rate of change over three, six or nine months for either (1:42:25–1:43:30, 1:45:33).
- He finds trend following the easiest to stay with and mean reversion the hardest. He and the host agree that an edge is larger where the trade is more uncomfortable to take (54:19–55:22).

### Position sizing

- He has tested inverse-volatility, risk-parity and Kelly sizing. Equal sizing does "just as good 90% of the time" and is simpler: ten positions at 10% each (43:12–44:02, 1:46:36).

### The strategies he sells, in outline

- **Exploding Stars.** A short strategy that sells stocks which have gone "straight up", using a high limit order during the day, and holds for a few days. The published version trades only when the market is below its 200-day moving average, to make sudden large losses less likely. It was in cash in early 2024 (49:41–53:18).
- **Volatility Trend Trader.** Holds one of two volatility funds or cash. He says it returned 50% or 51% in 2023, and warns that it is not for beginners (1:10:26–1:15:04). See [[volatility-funds]].
- **Market Surfer.** Holds either SPY or the long-term Treasury fund TLT. A subscriber suggested moving to cash when bonds are also weak. He says the changed version lost about 5% in 2022, when both funds fell (1:17:08–1:19:12).
- On why a timing rule can beat holding the market: "market timing is hard and it is really hard, but if you can get it halfway right" it improves drawdowns or returns (1:20:16).

### Beliefs he calls false

- That a strategy must always have a stop (1:46:04).
- That complicated position sizing is the answer (1:46:36).
- That systematic trading removes emotion: "the biggest lie there is" (1:47:06).
- That trading is about the money. He says those who trade for money alone do not last (1:47:06–1:47:37).

### Other remarks

- In 1999 almost any stock rose. In 2020 the rise was in a narrower set of "meme stocks". He expects both to end the same way for most participants (26:26–27:28).
- Momentum now builds and fades faster, because information spreads faster (27:59–28:29).
- He reports, second-hand, that Connors now trades options that expire the same day. He finds them too much work (44:33–45:33).
- Trading itself "should be boring"; the research is what he enjoys (1:54:50–1:55:21).
- The host raises an idea taken from crypto markets (1:48:08–1:48:38). Crypto is outside this wiki's scope.

## Evidence and method

A recorded conversation. No chart, table, backtest or account statement is shown or read out. Alvarez describes tests he says he ran and gives their direction, not their numbers. The few figures (the 2023 return of one strategy, the 2022 loss of another, a 75% worst loss) are from memory, and he says he cannot recall the exact rules of his own strategies (1:02:08).

## Limits and open questions

- **No rules.** He declines to give the rules of any strategy he trades (31:35–32:07). Nothing here can be backtested or reproduced.
- **Unverified record.** There is no audited record of his trading or of his signal service.
- **A friendly interview.** The host is his client and asks nothing sceptical.
- **Secrecy suits the seller.** His argument that published rules lose their edge is also the reason his subscribers cannot check what they are buying.
- **Costs and data.** He mentions commissions once (1:55:51) and says he trusts data for the US, Canada and Australia only (1:08:52–1:09:23). He does not say how his tests treat trading costs, taxes or companies that were delisted.
- **Dated.** Uploaded in February 2024. His remarks on which strategies work, and "a nice quiet bull market like we are now" (1:11:27), are as of then.
- **US stocks.** Nothing on European or Swiss markets, on a Swiss resident's access to the funds he names, or on how frequent trading is taxed.
- **The title.** "Trading Strategies That Work" promises more than a conversation that withholds every rule can deliver.

## Feeds into

- Concepts: [[backtesting-pitfalls]], [[discretionary-trading]], [[finance-video-red-flags]], [[investment-industry-incentives]], [[llm-trading-agents]], [[mean-reversion-trading]], [[moving-averages]], [[order-types]], [[position-sizing]], [[short-selling]], [[strategy-decay]], [[systematic-investing]], [[technical-analysis]], [[time-in-the-market]], [[trend-following-and-breakouts]], [[volatility-funds]]
- Entities: [[cesar-alvarez]], [[larry-connors]], [[rayner-teo]]
- Strategies: [[strategy-rotation-by-recent-performance]], [[trend-pullback-with-candle-trigger]]
- Analyses: [[source-suggestions-2026-12]]
- Not yet on any page: the stock and bond rotation as a strategy of its own; options that expire the same day; his comparison of 1999 with 2020.
