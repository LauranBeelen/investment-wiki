---
type: concept
title: Backtesting pitfalls
aliases: ["backtest", "backtesting", "overfitting", "curve fitting", "look-ahead bias", "out-of-sample testing", "strategy verification"]
tags: [systematic, testing, trader]
created: 2026-12-08
updated: 2026-12-25
---

# Backtesting pitfalls

A backtest runs a trading rule over past prices to see what it would have earned (unsourced; no source here defines the word). This page collects the ways a backtest misleads and the checks a practitioner recommends. It matters here because this project's trader rules require a strategy to be backtested before it is paper traded.

The first sections rest on one interview with Cesar Alvarez, who has tested strategies for about twenty years and sells testing as a service. See [[cesar-alvarez]]. Later sections add a chart trader's published tests, examples from course sellers, a regulator's case, and notes from Sharpe and Mauboussin.

## How it works

Alvarez names three ways a good-looking backtest is wrong ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 30:03):

| Fault | What it means |
|---|---|
| Looking into the future | The test uses information that was not available on the day of the trade |
| A coding mistake | The program does not do what the rules say |
| Overfitting | The rules are tuned to the past data so closely that they describe its accidents |

His working assumption is that a very good result is one of these until shown otherwise. A client's ten-year test with 110% a year and a 15% drawdown is one he "can almost guarantee" is flawed. Even 50% a year with a 30% drawdown would make him look for a mistake ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 30:03–31:04).

### Two wandering series that seem related

A pitfall from the statistics of time series, which the trading sources on this page do not name. Granger and Newbold found "in a small simulation published in 1974" that a regression of one independent wandering series on another very often seems to find a relationship, "whereas in fact there was none" ([[granger-nobel-lecture-2003|Granger lecture 2003]], p. 4). The series were independent random walks, yet a zero coefficient "was rejected much more frequently than standard theory predicts" ([[nobel-2003-time-series-background|Nobel committee 2003]], p. 5).

- **The usual cure and its cost.** Stating the relation in changes instead of levels avoids the false finding and loses any long-run relation between the levels ([[nobel-2003-time-series-background|Nobel committee 2003]], pp. 5–6).
- **When a relation in levels is real.** Two series are cointegrated when each wanders but one minus a fixed multiple of the other does not. "Most pairs of integrated series will not have the property, so that cointegration should be considered as a surprise when it occurs" ([[granger-nobel-lecture-2003|Granger lecture 2003]], p. 2).
- **A gap can stay open.** Where adjusting has a cost, "an adjustment will not occur unless the deviation from the equilibrium or desired value exceeds a certain threshold value" ([[nobel-2003-time-series-background|Nobel committee 2003]], p. 10). For exchange rates against relative prices, "Typical results suggest half-lives of deviations from PPP of between 3 and 7 years" ([[nobel-2003-time-series-background|Nobel committee 2003]], p. 12).
- **Tests can fail to decide.** On the survey's own yen and dollar data neither the presence nor the absence of such a relation is rejected: "The results are sensitive to the choice of null hypothesis" ([[nobel-2003-time-series-background|Nobel committee 2003]], p. 14).

Prices of two shares, or a price and an indicator, are wandering series of this kind, so a rule tested on their levels can pass for these reasons alone. That link to trading rules is this page's reading: neither source discusses backtests, pairs of shares or costs.

## Checks he uses

- **Independent re-coding.** Someone who has not seen the code builds the strategy again from the plain-English rules. A second person is unlikely to repeat the first person's mistake. Connors hired him for exactly this in 2003 ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 24:21–24:53, 29:32–30:03).
- **Parameter sensitivity.** Change a parameter slightly and see how much the result moves ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:34:39).
- **Out-of-sample data.** Hold part of the history back and test on it afterwards ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:34:39–1:35:11).
- **Another universe.** Run the rules on a different index. A smaller edge is normal and usually comes from liquidity, volatility or the number of stocks. Making money on one index and losing on another is "a bad sign, run away" ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:35:42–1:37:15).
- **The opposite rule.** If picking the most volatile candidates helps, also test picking the least volatile. If the result is unchanged, the ranking is doing nothing ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:44:02–1:45:02).
- **Dependence on one holding.** Check that the result is not owed to one stock bought at the right moment. He names Apple, Tesla and Nvidia, and caps each position's gain so that none can dominate ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:04:42–1:06:46).
- **Gut feel.** He lists it first among his signs of overfitting ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:34:39).
- **A bank risk officer's habits, from a lecture.** Graph the data before using it ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 29:35), check a calculation by hand ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 43:17–44:19), fill gaps in the series before computing anything from them ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 54:49), and be alarmed when the answer moves with an assumption such as how past days are weighted ([[mit-18s096-value-at-risk-models|MIT value at risk lecture 2013]], 58:32). The setting is a bank's risk measure and not a trading rule.

## What a backtest cannot show

- **A regime that is not in the data.** His stock and bond rotation was tested on years in which bonds had risen since 1982. The test could not say what a bond bear market would do, and 2022 brought one ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:17:38–1:19:12).
- **The worst loss.** "The biggest drawdown is always in the future": live trading will at some point fall further than the test did ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:38:50–1:39:21).
- **Whether the edge persists.** See [[strategy-decay]].
- **Whether the trader will follow it.** Most people abandon a rule set at the first drawdown ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 48:10–48:40). He keeps two rules that make his results slightly worse because they help him keep trading ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 57:58–59:29).

Two further cautions from the same interview:

- A strategy tested on a single instrument, such as one index fund, is easier to overfit than one tested across many stocks ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:32:37–1:33:08).
- It is easy to invent a story afterwards for why a rule works in one place and not in another ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:37:47).

## Testing a belief about a chart level

A chart trader, [[adam-grimes|Adam Grimes]], adds a standard for claims that some price level matters. It comes from a different kind of trader and is about a different kind of test: not a strategy's returns, but whether anything unusual happens at the level at all.

- **Significant and invisible do not go together.** If a level is important, a test should show unusual activity around it. A claim cannot be rescued by saying the effect does not show in the data ([[rayner-adam-grimes-interview|Grimes 2023]], 2:01:29–2:02:02).
- **Compare with levels that do show something.** In his intraday tests Fibonacci levels looked like coin flips, the day's high and low clearly did not, and round numbers fell between ([[rayner-adam-grimes-interview|Grimes 2023]], 2:02:02–2:02:33). The comparison is what makes the first result informative.
- **Winning trades are not proof.** People defend a tool to him by recounting trades it gave them ([[rayner-adam-grimes-interview|Grimes 2023]], 1:58:48).
- **Test your own eye.** He sorted 800 to 1,000 of his trades by how good the setup looked and found the look made no difference ([[rayner-adam-grimes-interview|Grimes 2023]], 1:01:05).
- **One outcome says little.** A losing trade may have been a sound one and a large win may have been luck, so reviewing single trades for "mistakes" can teach the wrong lesson ([[rayner-adam-grimes-interview|Grimes 2023]], 1:12:30–1:13:00).

He shows none of these tests in the interview. See [[technical-analysis]] for the list of what he says failed.

## Lessons from a set of published tests

Grimes's blog posts on moving averages and on Fibonacci ratios show their method as they go. The points below are his, with the place each is made. The tests themselves are on [[moving-averages]] and [[fibonacci-levels]].

- **Compare with the market's normal return, not with zero.** An index that rises 10% in an average year will be up after the signal most of the time whatever the signal is ([[grimes-death-cross|Grimes Sep 2014a]], para. 6).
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

A second seller does the same with recordings. Ross Cameron's video of 2016 replays five of his own trades, all profitable, taken "at some point over the last few months" ([[cameron-level-2-market-data|Cameron Dec 2016]], 28:09). One of his rules rests on "I know statistically that we get a quick snap", with no count ([[cameron-level-2-market-data|Cameron Dec 2016]], 39:05). See [[low-float-momentum-pullback]].

A third says it of himself. Rayner Teo's beginner course shows five charts for its setup and tells the viewer: "i've purposely picked those charts right that show see you winning trades because i find that it's easier to explain the concept" ([[rayner-stock-trading-course|Teo course 2019]], 1:03:26). He points out one losing signal ([[rayner-stock-trading-course|Teo course 2019]], 1:05:29). Saying so does not turn the examples into a test. See [[trend-pullback-with-candle-trigger]].

## A backtest that assumed every order filled

Ross Cameron, a day trader who sells courses, describes automating his own method early in his career ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]]). It is his own account, at tier 4, with one figure.

- The system bought a set number of shares by his rules and sold with a 15 cent trailing stop. Tested on "the previous 30 days of real trading activity" with orders of 1,000 shares, it showed a profit of $20,000 ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 1:04:19–1:04:51).
- With real orders it failed, for two reasons he names. The test "didn't factor any slippage on entries or exits". And some buy orders were never executed "because the market jumped over my order", among them some of what would have been the best trades ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 1:05:52–1:06:53).
- He says that slippage and the loss of a few of the best trades made the whole difference between success and failure ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 1:06:53–1:07:23).

This agrees with Alvarez on the direction: a test is kinder than the market. It adds two things a test for the planned trader would have to model, the price actually paid and orders that do not fill. Thirty days is also a short sample (this page's reading). See [[order-types]].

**What price bars leave out.** In a video of 2016 he says his results depend on the order-book display and could not be had "just looking at the charts" ([[cameron-level-2-market-data|Cameron Dec 2016]], 48:56). His signals there are very large resting orders, which no record of prices holds. This page's reading: a test on price bars can check his screen and his chart entry. It cannot check the part he calls decisive, and a test that includes it would need recorded order-book data. See [[order-book]].

## Practice in a simulator is not a record

A US regulator's case against a seller of day-trading courses bears on paper trading. See [[ross-cameron]].

- The seller told prospects to trade in a simulator before using real money: in his words, "if you can't make money in a simulator, you've got no business trading with real money" ([[ftc-v-warrior-trading-2022|FTC complaint 2022]], para. 60).
- The regulator used the simulator's records against the seller, and still noted that simulator data "might not entirely represent customers' actual performance in the market" ([[ftc-v-warrior-trading-2022|FTC complaint 2022]], para. 82).
- The agreed order bars the seller from claiming that simulator practice gives a customer enough experience to be consistently profitable ([[ftc-v-warrior-trading-2022|FTC order 2022]], order sec. II.A).
- In his book of 2024 the same seller makes simulated results the gate to real money: one trade a day until "five or six green weeks in a row", then real money once a losing run has been recovered ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 4:22:03–4:22:34, 4:24:42). At one trade a day that is 25 to 30 trades (this page's arithmetic).
- He states the limit himself: "trading with real money is a little different", because emotions pick up ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 1:34:17, 4:25:12). He also says a beginner may lose so fast "even in the simulator" as to give up ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 4:04:27).
- His video of 2016 set the gate lower and stated it flatly. The simulator shows whether the last 30 days would have been profitable with real money, and after two such months "you're ready to transition to real money" ([[cameron-level-2-market-data|Cameron Dec 2016]], 52:32). The measures are accuracy and the ratio of average win to average loss ([[cameron-level-2-market-data|Cameron Dec 2016]], 52:01).
- In the same video he says a simulator "would have saved me over $30,000 in trading losses" in his first 18 months ([[cameron-level-2-market-data|Cameron Dec 2016]], 50:57). That is a claim about what would have happened, from the seller of the simulator.
- In January 2021, explaining his largest loss, he names a difference himself: "if I was paper trading, you know, trading a simulator, I could just hit the bid like that. But, with real money, there's liquidity issues" ([[cameron-biggest-red-day|Cameron Jan 2021]], 45:01). On his account a simulated order of 30,000 to 50,000 shares sells at once, and a real one does not.
- A broker's own description of its simulator gives a mechanism for that. "Fills are simulated from the top of the book; no deep book access", and stops "are always simulated in paper trading" ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 3207 and 3209). The broker is Interactive Brokers. Its full list of differences is on [[paper-trading]].

This page's reading: the three points agree that a simulated result can show a method failing and cannot show it succeeding with real money. The complaint and the order do not say why the two differ. The seller's book gives his own answers: emotions once the money is real, and, for a backtest, the price paid and orders that do not fill. His video of January 2021 adds a third: the size of the order. That is one seller's account. A broker's own list of how its simulator differs supports the point about size, and is tier 1 for that simulator. The wiki still has no measured source on the gap. See [[paper-trading]].

## Reading a Sharpe ratio from a test

From William Sharpe's article of 1994 on the ratio (tier 2; algebra and illustrative numbers, no data). The ratio itself is on [[sharpe-ratio]].

- **It is a significance test in other units.** The historic ratio times the square root of the number of returns equals the t-statistic of the average differential return ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 19). A high ratio from few returns therefore proves little (this page's reading).
- **The period changes the figure.** "The Sharpe Ratio is not independent of the time period over which it is measured" ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 20). He advises measuring over short periods such as months and then annualizing ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], paras. 25–26).
- **History is not a forecast.** Using unadjusted historic ratios as predictions "is subject to serious question" ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 100).
- **Silent on many tries.** The article says nothing about the best ratio among many strategies tested. Two talks do; see "Many tries: the best of many tests" below.

## Judging a record where luck is large

Michael Mauboussin, an investment strategist, in a talk on his book about skill and luck (tier 3; the examples are mostly from sport and business, and the slides are not in the capture).

- **A test for whether skill is involved at all.** "ask if you can lose on purpose" ([[google-talk-mauboussin-success-equation|Mauboussin Google talk]], 04:45). Where one can, there is skill; where one cannot, as in a lottery, there is none.
- **Where investing sits.** "I would put investing way over on the luck side" ([[google-talk-mauboussin-success-equation|Mauboussin Google talk]], 48:01). He adds that this is not for want of skill among professionals; see [[index-funds]].
- **What that does to a record.** "where you lie on the luck/skill continuum defines the rate of reversion to the mean" ([[google-talk-mauboussin-success-equation|Mauboussin Google talk]], 07:20). The more luck, the faster an unusual result falls back.
- **What to judge instead.** "as you have more luck, you need to focus more on process" ([[google-talk-mauboussin-success-equation|Mauboussin Google talk]], 43:17). Howard Marks says the same of single decisions ([[google-talk-howard-marks-most-important-thing|Marks Google talk]], 10:41).
- For a trading rule this means that a short run of gains, in a test or in a paper account, says little about the rule (this page's reading). The talk gives no number for how long a record must be.

## Many tries: the best of many tests

Two talks by researchers who publish on the subject. Both are tier 3: talks with automatic captions and no slides, each presenting the speaker's own remedies. The papers behind them are not yet in the wiki.

- **A lucky backtest looks like a good one.** Harvey shows a backtest with a Sharpe ratio of one that is the best of 200 random series built to have zero expected return ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 13:13–14:17). López de Prado says that among 100 backtests of a strategy with no edge the best is expected to show a Sharpe ratio near 2.5, as the captions give the figure ([[lopez-de-prado-seven-reasons-ml-funds-fail|López de Prado talk]], 52:02–54:08).
- **The usual hurdle fits one test.** With 20 independent tries the chance of at least one lucky pass of the two-sigma test is 64%, and with 50 it is 92% ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 20:49, 25:14). Failed ideas go unpublished, so the true count of tests is above the published one, while variants that move together count as one ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 29:41–30:49).
- **Harvey's remedies.** His simplest adjustment multiplies the p-value by the number of tests ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 34:44), and he advises a hurdle of three sigma in place of two ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 52:20). Of 316 published factors he finds over half insignificant under the raised hurdle ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 38:31). He calls halving a backtested Sharpe ratio crude: his own haircut is small for very high ratios and can reach 100% for lower ones ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 39:36–40:48).
- **López de Prado's remedy.** No Sharpe ratio is high enough to trust without the number of trials behind it; his deflated Sharpe ratio adjusts for the trials and the length of the sample ([[lopez-de-prado-seven-reasons-ml-funds-fail|López de Prado talk]], 54:40–55:12).
- **Held-out data is weaker than it looks.** A researcher who knows the history has in effect seen the held-out years, and re-tuning after a failure is overfitting; Harvey still wants the test, under a protocol fixed beforehand ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 42:20–43:25, 1:03:35). López de Prado adds that cross-validation leaks in finance because outcomes overlap in time; he removes the overlapping training observations and a stretch after each test set ([[lopez-de-prado-seven-reasons-ml-funds-fail|López de Prado talk]], 47:21–50:28), and weights overlapping outcomes as fewer observations ([[lopez-de-prado-seven-reasons-ml-funds-fail|López de Prado talk]], 45:15–46:19).
- **Costs.** Academic factor studies are published without transaction costs, and adding them lowers significance ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 55:12).
- **What held up.** Long-standing, very significant factors held up out of sample, while new ones have a high chance of being false ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 1:09:07–1:09:39).
- **A worked case.** An asset manager tested 196 rules for buying the S&P 500 after a fall, 1965 to September 2025. Sixteen passed the usual hurdle of a t-statistic of 1.96 and none the 3.52 the authors require for that many related tests ([[aqr-hold-the-dip|AQR Hold the Dip]], p. 7).

Both speakers qualify the practitioner's checks above. A plain significance figure misleads after many tests, and an out-of-sample check is unsafe unless it was fixed in advance. Alvarez distrusts his best results most, while Harvey's haircut is smallest for the highest ratios; the first is about one surprising result, the second about ranking results once the number of tests is known (this page's reading).

For this project (this page's reading): a strategy page with status `backtested` should state how many variants were tried, and the test log should keep every run and not only the ones that worked.

- **A published fit that broke.** One variable explained 61% of the movement of the US price-earnings ratio over 57 years; five years after publication the ratio stood at more than twice the forecast, and the authors wrote that the relation "could be spurious" ([[frbsf-boomer-retirement-equity-forecasts-2011-2018|FRBSF boomer retirement pieces]], paras. 19 and 95). A high fit on one long sample is what Harvey's argument says to distrust.
- **Two letters to practise on.** A predictor of next month's return built from sentiment and momentum is published without fit statistics, costs or a count of what else was tried ([[frbsf-lansing-tubbs-sentiment-momentum-stock-returns-2018|Lansing and Tubbs 2018]], pp. 3–4). A valuation line fitted to data until 1996 predicted a decline for the next ten years, in which the market then grew by 4% a year, and the line changed slope when refitted ([[frbsf-mertens-shultz-tubbs-valuation-ratios-2018|Mertens, Shultz and Tubbs 2018]], p. 2). Both come from careful authors; the questions on this page apply to them as to anyone.

## Evidence

For Alvarez's checks, none is shown. Grimes's posts show tables; see [[moving-averages]]. The first part of this page is one practitioner's working habits, described from memory in a conversation. He gives no example with numbers apart from the client result above, and his first paid verification job itself contained a spreadsheet mistake that the client caught ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 24:53–25:24).

- **A worked case of the checks.** A simulation of a trend rule over 1880 to 2016 shows what three of them do to a result: assumed costs take 7 of 18 points of yearly return, a fee takes almost 4 more, and trading one month late cuts the fastest signal's Sharpe ratio by two thirds ([[hurst-ooi-pedersen-century-of-trend-following-2017|Hurst, Ooi and Pedersen 2017]], pp. 4–5). The authors extend the test to decades and markets that the rule was not built on, and still say the early history could not have been traded as described ([[hurst-ooi-pedersen-century-of-trend-following-2017|Hurst, Ooi and Pedersen 2017]], p. 14).

## Criticisms and limits

- **He sells the remedy.** Alvarez is paid to verify and test strategies, so advice to have strategies independently verified is also advice to hire someone like him.
- **Gut feel is not a test.** One of his three signs cannot be written down or checked by anyone else.
- **Costs are missing.** The interview does not say how his tests treat commissions, the gap between buying and selling prices, taxes, or companies that left the market. He mentions commissions once, in another context ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:55:51).
- **Many tries.** He has tested hundreds of strategies. The interview does not discuss how testing many ideas on the same data raises the chance that one looks good by luck. Two researchers do; see "Many tries: the best of many tests" above.
- **Data quality** comes up only as trust: he says he trusts data for the US, Canada and Australia ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:08:52–1:09:23).

## In practice

`CLAUDE.md` says a strategy needs a wiki page with status `backtested` before paper trading. It does not yet say what a backtest must include to earn that status. The checks above are candidates. None has been adopted, and a stronger source than one interview should come first. `CLAUDE.md` also asks for a paper track record before live trading. The section on simulators above is a reason to treat that record as a condition for going live and not as proof that live trading will pay. What a paper record at the planned broker can and cannot show is on [[paper-trading]].

## Gaps

- Research on how backtests mislead, with numbers: work on overfitting and on testing many strategies at once. Titles are suggested in [[source-suggestions-2026-12]].
- How to model costs and delisted companies in a test. For a Swiss resident the costs include tax on gains where trading counts as a business and, where a Swiss dealer takes part, the transfer duty; see [[professional-securities-trading-switzerland]] and [[swiss-securities-transfer-duty]].
- A measured comparison of paper and live results. One broker's list of differences is on [[paper-trading]].
- Documentation for whichever testing tool the project ends up using.

## Related

- [[pullback-to-broken-swing-level]]: a setup that has examples and no test.
- [[strategy-decay]]: what happens after a sound backtest.
- [[systematic-investing]]
- [[strategy-rotation-by-recent-performance]]: his answer to not knowing when a strategy has died.
- [[technical-analysis]]: chart tools; the wiki holds one author's tests of two of them, on [[moving-averages]] and [[fibonacci-levels]].
- [[llm-trading-agents]]: a trading setup with nothing to backtest.
- [[discretionary-trading]]: a method its own user says cannot be backtested.
- [[moving-averages]]: four posts that apply these points.
- [[fibonacci-levels]]
- [[ross-cameron]]: the course seller whose simulator records a regulator cited.
- [[order-types]]: slippage, unfilled orders and halts.
- [[order-book]]: what a fill depends on, and signals that price bars do not hold.
- [[cameron-rules-against-practice]]: the same seller's rules set beside a day of his own trading.
- [[low-float-momentum-pullback]]: a second setup with examples and no test.
- [[risk-reward-ratio]]: the two figures a test would report.
- [[paper-trading]]: one broker's simulator and where it departs from the market.
