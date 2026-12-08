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

## Testing a belief about a chart level

A chart trader, Adam Grimes, adds a standard for claims that some price level matters. It comes from a different kind of trader and is about a different kind of test: not a strategy's returns, but whether anything unusual happens at the level at all.

- **Significant and invisible do not go together.** If a level is important, a test should show unusual activity around it. A claim cannot be rescued by saying the effect does not show in the data ([[rayner-adam-grimes-interview|Grimes 2023]], 2:01:29–2:02:02).
- **Compare with levels that do show something.** In his intraday tests Fibonacci levels looked like coin flips, the day's high and low clearly did not, and round numbers fell between ([[rayner-adam-grimes-interview|Grimes 2023]], 2:02:02–2:02:33). The comparison is what makes the first result informative.
- **Winning trades are not proof.** People defend a tool to him by recounting trades it gave them ([[rayner-adam-grimes-interview|Grimes 2023]], 1:58:48).
- **Test your own eye.** He sorted 800 to 1,000 of his trades by how good the setup looked and found the look made no difference ([[rayner-adam-grimes-interview|Grimes 2023]], 1:01:05).
- **One outcome says little.** A losing trade may have been a sound one and a large win may have been luck, so reviewing single trades for "mistakes" can teach the wrong lesson ([[rayner-adam-grimes-interview|Grimes 2023]], 1:12:30–1:13:00).

He shows none of these tests in the interview. See [[technical-analysis]] for the list of what he says failed.

## Lessons from a set of published tests

Grimes's blog posts on moving averages and on Fibonacci ratios show their method as they go. The points below are his, with the place each is made. The tests themselves are on [[moving-averages]] and [[fibonacci-levels]].

- **Compare with the market's normal return, not with zero.** An index that rises 10% in an average year will be "up after the signal" most of the time whatever the signal is ([[grimes-death-cross|Grimes Sep 2014a]], para. 6).
- **Report several horizons.** Quoting only the window that looks good is a common fault ([[grimes-death-cross|Grimes Sep 2014a]], para. 5).
- **Report significance.** Without a p-value or a t-value, "up Y% of the time after the event" says little, since market data is mostly noise ([[grimes-death-and-golden-crosses|Grimes Sep 2014b]], paras. 10–12).
- **Distrust small samples.** A one-week effect found in 19 events on one index was absent in 56 events on another ([[grimes-death-cross|Grimes Sep 2014a]], para. 10; [[grimes-death-and-golden-crosses|Grimes Sep 2014b]], para. 3).
- **Large stock samples are smaller than they look.** Stocks move together, so thousands of signals may reflect a handful of market days ([[grimes-death-and-golden-crosses|Grimes Sep 2014b]], para. 9).
- **Long histories may not resemble the present** ([[grimes-death-and-golden-crosses|Grimes Sep 2014b]], para. 5).
- **Check how the event day is classified.** Counting the day of a crossing in the wrong group produced widely quoted figures that were far too large ([[grimes-200-day-moving-average|Grimes Oct 2014a]], para. 13).
- **Run the test without the tool.** His moving-average result survived the removal of the moving average, which showed that the average was not the cause ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], paras. 12–13).
- **Do not pick examples.** A few chosen charts can "show" that anything works ([[grimes-death-cross|Grimes Sep 2014a]], para. 16).
- **Looking at each event invites curve fitting** ([[grimes-death-cross|Grimes Sep 2014a]], para. 13).
- **Say what the sample leaves out.** His stock sample has no failed companies, and he says so ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], para. 17).
- **Compare with random data.** If computer-generated random prices give the same picture as real ones, the pattern may come from the way of measuring. His pullbacks retraced 65% on average in stocks and in random data alike ([[grimes-testing-fibonacci-part-1|Grimes Nov 2013a]], para. 9).
- **A test checks the idea and its definition together.** A negative result may mean the idea is wrong or that it was specified badly, and it holds only for its sample ([[grimes-fibonacci-conclusions-part-2|Grimes Nov 2013b]], para. 2).
- **Hindsight can be used openly, in the idea's favour.** He lets one test see the future to give the tool its best chance, and says so ([[grimes-testing-fibonacci-part-1|Grimes Nov 2013a]], para. 14).
- **"Trust me" is not an argument**, which he says while withholding most of his own detail ([[grimes-200-day-moving-average|Grimes Oct 2014a]], para. 8).

These posts also show the limits of such tests. A result that is "not statistically significant" has not been shown to be zero; see the synthesis on [[moving-averages]].

## Examples in place of a test

A creator tutorial shows what a setup looks like when it is presented with examples and no test. See [[pullback-to-broken-swing-level]].

- **Chosen examples.** It shows three charts, all winners. The author says of chart examples on YouTube that people cherry-pick them and "i do it too" ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 11:58).
- **Labels applied with hindsight.** His trend rule confirms a pullback low only once price has made a new high ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 05:47). On a finished chart every such low is already visible. A test has to label each bar using only the bars before it.
- **Winners counted afterwards.** On one chart he says a trader following the trend "would have won one two three four possibly five different trades" ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 15:36). The trades are read off the finished chart.
- **A win rate without a sample.** About half the trades win at two to one, "at least from my own point of view and my own trading" ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 31:18, 40:37). No count, period, market or cost is given.
- **"Proven."** The word is used for his own experience of the setup over nearly a decade ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 28:11).
- **An outcome shown after an edit.** The one trade presented as live is already open when the recording starts, and its result appears after a cut ([[trading-channel-day-trading-strategy|Trading Channel 2021]], 02:04–02:35).

## Practice in a simulator is not a record

A US regulator's case against a seller of day-trading courses bears on paper trading. See [[ross-cameron]].

- The seller told prospects to trade in a simulator before using real money: in his words, "if you can't make money in a simulator, you've got no business trading with real money" ([[ftc-v-warrior-trading-2022|FTC complaint 2022]], para. 60).
- The regulator used the simulator's records against the seller, and still noted that simulator data "might not entirely represent customers' actual performance in the market" ([[ftc-v-warrior-trading-2022|FTC complaint 2022]], para. 82).
- The agreed order bars the seller from claiming that simulator practice gives a customer enough experience to be consistently profitable ([[ftc-v-warrior-trading-2022|FTC order 2022]], order sec. II.A).

This page's reading: the three points agree that a simulated result can show a method failing and cannot show it succeeding with real money. None of the documents says why the two differ. The wiki has no source yet on what separates simulated from live results, such as the prices orders are filled at, costs and the trader's own behaviour.

## Evidence

For Alvarez's checks, none is shown. Grimes's posts show tables; see [[moving-averages]]. The first part of this page is one practitioner's working habits, described from memory in a conversation. He gives no example with numbers apart from the client result above, and his first paid verification job itself contained a spreadsheet mistake that the client caught ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 24:53–25:24).

## Criticisms and limits

- **He sells the remedy.** Alvarez is paid to verify and test strategies, so advice to have strategies independently verified is also advice to hire someone like him.
- **Gut feel is not a test.** One of his three signs cannot be written down or checked by anyone else.
- **Costs are missing.** The interview does not say how his tests treat commissions, the gap between buying and selling prices, taxes, or companies that left the market. He mentions commissions once, in another context ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:55:51).
- **Many tries.** He has tested hundreds of strategies. The interview does not discuss how testing many ideas on the same data raises the chance that one looks good by luck.
- **Data quality** comes up only as trust: he says he trusts data for the US, Canada and Australia ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:08:52–1:09:23).

## In practice

`CLAUDE.md` says a strategy needs a wiki page with status `backtested` before paper trading. It does not yet say what a backtest must include to earn that status. The checks above are candidates. None has been adopted, and a stronger source than one interview should come first. `CLAUDE.md` also asks for a paper track record before live trading. The section on simulators above is a reason to treat that record as a condition for going live and not as proof that live trading will pay.

## Gaps

- Research on how backtests mislead, with numbers: work on overfitting and on testing many strategies at once. Titles are suggested in [[source-suggestions-2026-12]].
- How to model costs and delisted companies in a test.
- What separates paper or simulator results from live ones.
- Documentation for whichever testing tool the project ends up using.

## Related

- [[pullback-to-broken-swing-level]]: a setup that has examples and no test.
- [[strategy-decay]]: what happens after a sound backtest.
- [[systematic-investing]]
- [[strategy-rotation-by-recent-performance]]: his answer to not knowing when a strategy has died.
- [[technical-analysis]]: chart tools, none of which the wiki holds a test for.
- [[llm-trading-agents]]: a trading setup with nothing to backtest.
- [[discretionary-trading]]: a method its own user says cannot be backtested.
- [[moving-averages]]: four posts that apply these points.
- [[fibonacci-levels]]
- [[ross-cameron]]: the course seller whose simulator records a regulator cited.
