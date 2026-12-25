---
type: source
title: 'Marcos Lopez de Prado: "The 7 Reasons Most Machine Learning Funds Fail"'
aliases: ["López de Prado talk"]
kind: transcript
authors: ["Marcos López de Prado"]
publisher: "Cornell Financial Engineering Manhattan CFEM (YouTube)"
published: 2019-05-13
url: https://www.youtube.com/watch?v=npA8sI-k328
drive_id:
raw: raw/transcripts/lopez-de-prado-seven-reasons-ml-funds-fail-raw.md
status: ingested
tier: 3
ingested: 2026-12-25
tags: [transcript, talk, lopez-de-prado, machine-learning, systematic-investing, backtesting, overfitting, cross-validation, sharpe-ratio, hedge-funds, research-process, futures, united-states]
created: 2026-12-25
updated: 2026-12-25
---

# Marcos Lopez de Prado: "The 7 Reasons Most Machine Learning Funds Fail"

A recording, 1 hour 15 minutes long, of a seminar talk by Marcos López de Prado, uploaded by the channel Cornell Financial Engineering Manhattan CFEM on 13 May 2019. The description gives the seminar date as 5 September 2017. A host who is not named opens and closes, and promises to "keep you informed about our next talks" (01:35), so the talk belongs to the channel's own series (00:00–01:35, 1:14:47). López de Prado's talk is under way by the third minute and runs to the fifty-eighth, and questions follow (02:07–57:20, 57:59–1:14:17). A questioner repeats the title back to him, so the title is the talk's own (1:11:35). The captions are automatic. They carry no speaker labels, they garble most names, numbers and technical terms, and long stretches of the questions are missing or marked as music (57:59–1:02:16, 1:05:28–1:07:28). He talks to slides with charts and tables, and none of them is in the capture. Text captured on 2026-12-25 in [[lopez-de-prado-seven-reasons-ml-funds-fail-raw]].

**Tier 3 because:** it is a genuine recording of an identifiable researcher and fund practitioner setting out his own methods at a university seminar, but it is spoken and not reviewed, it shows no data that the capture holds, and the automatic captions leave every figure uncertain. The tier covers what he says. The description and the chapter names are the uploader's.

**Conflicts of interest:**

- The uploader's description calls him "CFEM Practitioner and Head of Machine Learning at AQR". It was written for the upload in May 2019, twenty months after the seminar. The captions hold no statement of where he worked on the day of the talk. AQR is an asset manager (unsourced).
- The description links to his own website, quantresearch.org.
- Every remedy in the talk is his own. He introduces three of them with the words "I call" (27:41, 49:26, 54:40), presents the labelling method as the alternative he recommends (33:02) and seems to point the audience to his own writing on backtest overfitting, in a sentence the captions garble (50:58).
- The talk's conclusion suits the speaker: a fund needs a large team of specialists and methods he designed, and people who did machine learning elsewhere cannot simply do it (this page's reading).
- The capture names no book, no patent and no firm that he founded. From memory and not from the capture: his book *Advances in Financial Machine Learning* (2018) sets out the same methods, and he later founded a firm of his own, True Positive Technologies (unsourced). Whether he holds patents on any of the methods was not checked.
- No sponsor, product or fund is offered in the speech or in the description.

**How to use it:** as a checklist of faults in training a model on market data and in testing a trading rule, with the name and a plain description of the remedy he proposes for each, and for the argument that a backtest result means little without the number of backtests behind it. It supports no figure: each one comes from garbled captions with the slide unseen, and his papers are the place to take figures from. It holds no evidence that funds fail for these reasons or that the remedies raise returns. See [[backtesting-pitfalls]], [[sharpe-ratio]], [[systematic-investing]], [[strategy-decay]] and [[llm-trading-agents]].

## Summary

López de Prado lists seven faults that he says fit most cases of funds that tried to trade by machine learning and closed. The first is about organisation. Firms set quantitative researchers to work alone, as they do discretionary managers. Each researcher then either backtests until something false looks true or falls back on a published factor strategy that earns too little for the board. In its place he proposes research run like a factory: specialists for data, computing, features, simulation and testing, each of whom knows the whole plan.

The next five are about how market data is prepared for a learning algorithm. Turning prices into returns makes the series stationary and wipes out its memory, so he differences by a fraction, only as far as a test for stationarity requires. Bars cut by the clock take as many observations from a dull day as from a crash, so he cuts them by the value traded. Labels that look a fixed number of bars ahead ignore the path, so he labels by which comes first, a profit target, a stop or a time limit, and adds a second model that decides whether to act on the first. Labels that overlap in time are not independent observations, so he weights each by how much of it is its own. Cross-validation then leaks between training and test data, so he removes the overlapping observations and a further stretch after each test set.

The seventh is backtest overfitting. Run enough backtests on a strategy with no edge and one of them will look excellent, however carefully each is done. His answer is to go on backtesting, to count the trials and to raise the bar with the count, using a statistic of his own, the deflated Sharpe ratio. He adds that judging every manager by the Sharpe ratio has bred hedge funds whose returns have negative skewness and positive excess kurtosis. In questions he says the list is what he has found over twenty years, that it is not a recipe for success, and that skill in machine learning elsewhere does not carry over to finance.

## Key claims

Figures are as the automatic captions give them, as of September 2017. Each is listed with its caption problems in the table under *Evidence and method*. Quotations keep the captions' spelling. He numbers four of the seven aloud: the first (02:38), the second (14:24), the fourth (31:27) and the seventh (50:58). The other three are placed by their order (this page's reading).

### What the list is and where it comes from

- He presents the seven as the points that, over the years, he has found to fit most cases of funds that go out of business or hand the money back. The sentence is badly garbled (02:07).
- **The basis, given in questions.** When he hears that a fund has blown up, these are the kinds of reasons he finds behind it (1:11:35–1:12:08). He names two sources: reports in the press, and what job candidates from such funds tell him in interviews (1:12:08–1:12:40). "after 20 years this is what I found" (1:12:40).
- **Not a recipe.** Asked whether a fund that avoids the seven will succeed, he does not say so (this page's reading). The reply is garbled and ends "but maybe I was lucky" (1:12:40).
- **Which are most common.** A failure is usually a combination and not all seven at once (1:13:14, garbled). The two he calls very common are backtesting "without controlling for the number of trials" and researchers who are "forced to work in silos" (1:13:45).

### 1. Researchers set to work alone

- **Where the habit comes from.** A discretionary manager bets on ideas that cannot be stated objectively. If they could be, the manager would work at a systematic fund (02:38–03:11). Investment committees exchange anecdotes, with no theory that could be tested (03:42–04:13). Such funds keep their managers apart so that one does not influence another. Otherwise the fund pays fifty of them for the work of one (04:13–04:52).
- **The fault.** Boards then run quantitative researchers the way that worked for discretionary managers. He says this is one of the reasons he often sees quant funds fail (04:52–05:24).
- **Why it does not transfer.** "you cannot hire 50 PhDs" (05:24) and have each work in a silo: fifty people then collect, clean and chart the same data (05:24–05:57).
- **Two ways it ends.** In the first, the researcher searches frantically, backtests and arrives at a false discovery. The investment committee approves it, the strategy was overfitted and does not perform, and the person is fired (05:57–06:27). The captions write the word for overfitted as "overheated" (06:27). In the second, the researcher settles for a factor strategy from the academic journals. He grants that the papers are evidence of some profit, and gives such strategies a ratio of 0.5 before transaction costs, which is less than the board expected, so the project is shut down (06:27–07:28). The captions garble the name of the ratio, most likely the Sharpe ratio, and the board's figure (06:57, 07:28).
- **Discretionary firms that try.** Funds that were very successful with discretionary management often fail when they try to go quant. They go through one version after another and one new head after another and still cannot launch a fund (07:28–08:01).
- **The image.** A quant working alone is Sisyphus rolling a rock up the mountain (08:01). He quotes the author of *The Myth of Sisyphus*, whose name the captions garble: "there is no more dreadful punishment than futile hopeless labor" (08:34).
- **One person alone.** In his view competition has reached the point where a single individual, with no help, cannot find, build and run a strategy alone. If it is possible at all, it is "like winning the lottery" (09:06). It "requires a team effort" (09:06).
- **What he proposes: a strategy for producing strategies.** He calls it the meta-strategy paradigm (14:24; the captions first write "many strategies", 09:36). Strategies should not depend on inspiration or a sudden insight. A firm needs an industrial process that produces them (09:36–10:09). The comparison he makes at that point, apparently with a car plant, is garbled (10:09).
- **The tasks.** High-performance computing, software development, feature analysis, execution simulators and backtesting. They are divided, and each person specialises in one (10:09–10:42). His examples of specialists: someone for unstructured data, someone for computing clusters, someone for deep neural networks (10:42–11:13).
- **The factory.** Nobody is asked to build a whole car alone, a welder one day and an expert in another part the next (11:45–12:19).
- **Specialists who know the plan.** "every individual is a specialist" (12:19), and "everyone needs to be aware of each other but at the same time they need to be specialists" (13:22). His example: the person who handles the raw message data has to know what an analyst building a strategy on the rate of order cancellations in the e-mini S&P future will ask of it, which fields of a message to store, and how to handle revisions and corrections (12:50–13:22).
- **Wider than research.** He applies the same idea to hiring, to overseeing strategies and to deciding when to stop one. All of it "is all about how to make decisions under uncertainty" (14:24), with a stopping point to be chosen (13:53–14:24). He gives no rule for when a strategy should be stopped (this page's reading).

### 2. Returns that erase the memory of prices

He names the fault in words the captions garble; they read as integer differentiation (14:24).

- **The usual practice.** A price series is not stationary, and inference needs a distribution that is stable over time. So most papers difference the data, which for prices means computing returns (14:58–15:31).
- **Its cost.** Stationarity is bought by giving up information, and typically the most valuable part: "we are erasing signal" (15:31). Without the signal there is no hope of predicting anything (15:31–16:02).
- **The dilemma.** The series has to be stationary, and it has to keep some memory of earlier observations, enough to tell where the price now stands (16:02).
- **What he proposes: fractional differentiation.** Difference the series by a fraction and not by a whole step (16:35–17:05). His chart is of the e-mini S&P future. Over a short stretch the new series looks like returns, and over the whole history like the price level (17:05–17:36). He calls it "a mix of returns and levels" (17:05). The fraction used for the chart is garbled (16:35).
- **Stationary and with memory.** He says the new series is stationary, so classical analysis can be run on it, and that it keeps memory. After the fall at the end of 2008 it takes a year or more to recover, which a return series would not show (17:36–18:08).
- **How far to go.** Only until a unit-root test accepts the series as stationary. At that point his e-mini series is still almost perfectly correlated with the original prices, while returns are almost uncorrelated with them (19:41–20:46). The figures are in the table below.
- **Not one contract only.** A table by contract shows the same test for liquid futures across asset classes: commodities, currencies, fixed income and equities (21:18–21:51, 23:18–23:49). As the captions have it, a fraction of 0.2 is more than the median contract needs, in no case is more than 0.5 needed, and in most cases 0.2 suffices (21:51–22:24). His conclusion is that most studies which difference to reach stationarity over-difference by a lot (22:24).
- "I've not found a single case where you would be justified to use returns" (23:49).
- **Not published then.** He says he has not seen this result in any paper and is showing it for the first time (23:18).
- **Daily data.** His series are intraday bars, about 50 a day. He says the point holds even more strongly for daily data (24:21–24:55).
- **Nothing special about a whole difference.** No theorem says that differencing once is the right amount, and he tells the audience to try it themselves (26:03–26:39).
- **In questions.** The aim is not the most stationary series but one stationary enough for statistical methods, with "as much memory as possible" (1:04:57). He appears to grant that the memory kept leaves observations that are not independent, and that this makes cross-validation and fitting harder (1:04:26–1:04:57; this page's reading of garbled captions).

| E-mini S&P future, his chart | Unit-root test statistic (ADF) | Correlation with the price series | Locator |
|---|---|---|---|
| Prices as they are | "0.33 87", after the word *minus* at the end of the block before. A unit root cannot be rejected | not given | 18:39–19:11 |
| Fractional difference at the point where the statistic reaches the critical level, which the captions give as minus 2.8 with a garbled word after it | at the critical level | "point 995" | 19:41–20:14 |
| Returns | minus 46, then "minus forty six point nine" | almost zero | 19:11, 20:46 |

### 3. Bars cut by the clock

- **The usual practice.** Most studies sample at fixed times: daily, or every minute (26:39–27:10). That takes as many observations from a day of the flash crash as from 31 December, which he calls one of the dullest sessions of the year (27:10–27:41).
- **What he proposes.** Sample by the amount of information that reaches the market: "when there is a lot of information arriving at the market you want to sample more frequently" (27:41).
- **Dollar bars.** Close a bar each time a set value has changed hands, the amount traded multiplied by the price. The threshold can be chosen arbitrarily (27:41–28:14). The captions write "lower bars" (27:41) and later "dollar bars" (31:27).
- **Why the price belongs in it.** After the crash of 2008 it was cheaper to buy and sell. Someone who wanted to put the same $1 million at risk traded more units after the crash than before it (28:46–29:18).
- **Three kinds compared.** Bars by number of trades, by volume and by dollar value (29:50). On his chart of the number of bars per day over the years, the first kind swings most, with a large number per day around 2013, volume bars are steadier, and dollar bars are much the smoothest, rising in a way he puts down to the growth of the market (30:22–31:27). The captions do not give the name of the first kind in clear. Tick bars are meant (this page's reading).
- **His reason.** Dollar bars are steadier because they sample closer to the mechanism that brings information to the market (31:27).
- **A question left open.** Someone asks about relating several series to one another when each is cut into such bars (1:10:02). The answer is not in the captions.

### 4. Labels that ignore the path

- **The usual practice.** Most machine learning papers in finance label an observation by where the price stands a fixed number of observations later. Up is 1 and down is minus 1, sometimes with a band in between (31:58–32:30).
- **The fault.** He calls this arbitrary. It says nothing of how the price got to the outcome, and nothing justifies the number of observations chosen (32:30–33:02).
- **What he proposes: the triple barrier method.** The name is garbled where he introduces it (33:35) and clear later (45:15). Three barriers are set from the starting point. The upper one is a profit-taking level, the lower one a stop-loss level, and the vertical one a time limit, after which the position would not be held. The label is the barrier touched first (33:35–34:05). Then "it doesn't matter what happens after 10 bars" (34:05).
- **Why.** Real positions are closed early: by a risk manager, by an investor who wants the money back, or by a margin call. So "it doesn't make sense to develop a strategy that does not take into account these situations" (34:37). A realistic strategy counts stop-outs, stop losses and margin calls (34:37–35:09).
- **Meta-labelling.** A second model sits on top of a first. It "does not try to predict what the price is going to do" (35:09). It predicts whether the first model's prediction is good, and so whether to act on it or ignore it (35:09–36:14).
- **Two decisions, two models.** The first model sets the side of the trade. The second sets its size, and a size of zero means passing (36:14–36:48).
- **Precision and recall.** Precision is "the percentage of your predicted positives that actually are positives" (37:20). Recall is "the percentage of the actual positives that your classifier is identifying" (37:20). His example is a test for drunkenness that is right 90% of the time when it says someone is drunk and yet may find only one drunk in a thousand (37:52–38:23). The score he uses is the harmonic mean of the two, because one is traded off against the other (38:23–39:25). The captions garble its name. The F1 score is meant (this page's reading).
- **How the two models share the work.** The first aims at high recall and accepts low precision. The second filters out false positives and raises precision without giving up much recall (39:25–40:32). His reason is that low precision can be dealt with afterwards by filtering, so long as recall is high (39:58).
- **People as the first model.** He says this would be particularly useful to funds that combine quantitative and fundamental investing. Discretionary traders supply the calls, with high recall and low precision, and an algorithm on top filters their false positives (40:32–41:03).

### 5. Observations treated as independent

The statistical term is IID, which the captions write in several ways (42:38, 47:21).

- **The image.** A laboratory has one blood sample per patient. In finance it is as if someone had mixed the tubes: tube 10 holds blood from patient 10 and unknown amounts from patients 1 to 9 (42:05–42:38). "that's what non iid samples mean it's a mess" (42:38). An observation carries information about its own day and, by an unknown amount, about earlier ones, and that calls for specific techniques (43:10).
- **Finance against other machine learning.** "finance is harder than recognizing faces" (41:35). He gives this as one reason why few people from Google start hedge funds (41:35). That an algorithm recognises faces is no reason to plug financial data into it (43:40–44:14).
- **Markets change.** Financial data is dirty, and a new regulation or law can change things completely. His example seems to be an exchange changing the rule by which futures orders are matched. The captions garble it (44:14–44:45).
- **What he proposes: weights by uniqueness.** For every observation, work out how much of its label rests on information shared with other labels (45:15–45:46). His example has one label formed over observations 1 to 10 and another over observations 2 to 15. They share 2 to 10 (45:46). The first is almost wholly overlap and so nearly useless. The second holds information that no other label has (46:19). The weight the classifier gives each observation is then set from its uniqueness (46:19).
- In his example nine of the first label's ten observations are shared, and nine of the second's fourteen (this page's arithmetic).
- **How much history to use, in questions.** Not a window of arbitrary length: "let's use all the data" (1:10:32), with weights that decay exponentially, so that recent observations count for more (1:10:32–1:11:04). A questioner objects that old data can be invalidated by a large change in the economy. He agrees, and the rest of the reply is garbled. It seems to describe fitting on old data and checking against the present (1:11:04–1:11:35).

### 6. Cross-validation that leaks

- **The fault.** Many people think cross-validation always tells the truth about whether a classifier is accurate (46:49). His answer: "not in finance anyway" (47:21). The standard method "assumes that the observations are IID" (47:21).
- **How it leaks.** With ten folds the series is split in ten, and each tenth serves once as the test set (47:52–48:24). Because labels overlap, some observations in the training set share information with the test set (48:24–48:54).
- **Purging.** Take out of the training set every observation whose label was formed from information that overlaps the test set's (48:54–49:58). The captions write "purge" where he begins (48:54) and "poured in" where he names it (49:26).
- **Embargo.** Purging is sometimes not enough. A further stretch of training data is removed, the one that comes right after the test set and not the one before it (49:58–50:28). What happens before the test set "is fair game" (50:28).
- **In sum.** Removing the training observations that hold information used in the test set takes these two operations (50:28–50:58).
- He gives no length for the purge or for the embargo in the captions (this page's reading).

### 7. Backtest overfitting, and what a backtest can tell

- **The fault.** Even where a strategy's true Sharpe ratio is zero, repeating the backtest is enough (50:58–51:31). In his words, "eventually you're going to find an amazing strategy on the paper" (51:31).
- **His figure.** For a random process with no edge, the highest Sharpe ratio to expect among 100 backtests is about 2.5 (51:31–52:02). The chart is not in the capture, the description of the process is garbled, and he does not say whether the ratio is annualised.
- **Care does not help.** "it's very hard not to identify false positives" (52:02). He describes a backtest done by the book, with clean data, corporate actions used only once they were known, and transaction costs taken from a paper. It is still useless, because it was repeated 100 times (52:33–53:05).
- **The paradox.** "the better you get back testing the less useful it is" (53:05). For someone as practised as he is, finding a strategy that looks good in a backtest "is kind of trivial" (53:05).
- **What he proposes.** Not to stop backtesting. A backtest has to be read against the number of trials behind the discovery, and the more trials there were, the higher the threshold it must pass (53:37–54:08). The thresholds he gives for 100 trials and for more are garbled (54:08).
- **No safe level.** There is "no horizontal asymptote" (54:40): no Sharpe ratio is high enough to be believed without the count. Of a ratio of 10 found in 10,000 trials he says "probably is useless" (54:40).
- **The deflated Sharpe ratio.** This is his own statistic. The captions write "deflated strawberry show" (54:40). It allows for the number of trials and for the length of the sample (54:40–55:12). His example adds skewness to the inputs, in a list that is otherwise garbled (56:47).
- **Worked example.** A strategy shows a Sharpe ratio of 2.5 after a number of independent trials that the captions do not give clearly (56:14). Once the sample length and the number of trials are taken into account, the probability that its true Sharpe ratio is above zero is 90%, and he puts at 10% the probability that it is negative. His answer to whether to invest is no (56:47–57:20).
- **What a backtest is for.** The captions hold no sentence that says it. The nearest are these: a search by repeated backtest ends in false discovery (05:57–06:27), a good-looking backtest is easy to produce (53:05), and a backtest has to be done and then judged by the number of trials (53:37–54:08).

### The Sharpe ratio and the shape of returns

- He says most strategies and most hedge funds have returns with negative skewness and positive excess kurtosis (55:12–55:44).
- **His explanation.** No manager aims for that. But "everybody is trying to maximize the Sharpe ratio" (55:44), and a Sharpe ratio can be inflated "by achieving negative skewness and positive excess kurtosis" (56:14).
- **In questions.** He compares it to breeding dogs: a trait spreads because judges prefer it. Funds were picked by their Sharpe ratio and ended up with this combination, though nobody targeted it (1:08:22–1:08:52). He calls it "an explosive combination" (1:08:52) and says of such funds "they are ticking bombs" (1:10:02).
- Returns of that shape mean many small gains and an occasional large loss (this page's reading). He shows no data on hedge funds.

### Machine learning skill from outside finance

- Asked about funds' hiring, in a question the captions garble (1:13:45), he says he respects what people in Silicon Valley do with machine learning, speech recognition for one, but that "finance is different" (1:14:17).
- His comparison: someone from finance has very little chance of developing a self-driving car, and the same holds the other way round for a financial algorithm (1:14:17). The sentence is cut off, and its second half is this page's reading. The host ends the session there (1:14:47).

## Evidence and method

This is a talk: argument, analogies, a few charts and one table, all on slides the capture does not hold. It reports no study of funds.

- **Basis of the list.** His own experience, which he puts at 20 years, press reports and interviews with job candidates (1:12:08–1:12:40). No fund is named. He gives no count of funds and no rate of failure, so the word *most* in the title rests on his impression (this page's reading).
- **Fractional differentiation.** One chart of the e-mini S&P future, rolled forward, covering at least 2007 and 2008 (16:35, 17:36). The series is in bars that average 50 a day, with as few as 10 and as many as 70, sized on the year 2016 (24:21–24:55). The captions write the kind of bar as "warning bars" (24:21). Volume bars are probably meant (this page's reading). The test is named only by the letters ADF (19:11). The table by contract uses Bloomberg codes (21:18). The number of contracts is unreadable (23:18). He calls the result unpublished at the time (23:18).
- **Bars.** One chart of bars per day for three kinds of bar. The instrument and the period are not said in the captions (30:22–31:27).
- **Backtest overfitting.** The figure for 100 trials is a calculation on random series and not a study of real strategies (51:31–52:02). The worked example is illustrative (56:14–57:20).
- **Hedge fund returns.** Their skewness and kurtosis are asserted without data (55:12–55:44).
- **Remedies.** For none of the seven does the talk show that the remedy improves results on data the model had not seen (this page's reading).

Figures and their caption problems:

| Figure | As the captions give it | Problem | Locator |
|---|---|---|---|
| Managers or PhDs in a firm | 50 | Illustrative. The managers are written "peers" | 04:52, 05:24 |
| Ratio of published factor strategies before costs | 0.5 | Name of the ratio garbled, and the words "of two" stand before it | 06:57 |
| What the board expected | unreadable | Possibly a ratio of 2 | 07:28 |
| Test statistic of e-mini prices | "0.33 87" | The sign is in the block before. May be minus 0.3387 | 18:39–19:11 |
| Test statistic of returns | minus 46, later "minus forty six point nine" | Two versions | 19:11, 20:46 |
| Critical level of the test | minus 2.8 | A garbled word follows. A second decimal may be lost | 19:41 |
| Correlation at the critical level | "point 995" | None seen | 20:14 |
| Fraction that suffices across futures | 0.2 for the median, never above 0.5 | Sentence garbled. Both uncertain | 21:51–22:24 |
| Number of futures in the table | unreadable | Written "a-team Oh" | 23:18 |
| Bars per day in his series | 50 on average, 10 to 70 | None seen | 24:21 |
| Size of a tick bar in his chart | 10,000 | Unit garbled | 30:22 |
| Precision in his example | 90% | Illustrative | 37:20–37:52 |
| Highest expected Sharpe ratio in 100 trials | "around two point five" | The slide would settle it | 52:02 |
| Thresholds to demand after 100 trials and after more | garbled | The captions give 2, "1/3" and 5 | 54:08 |
| Ratio that is still useless | 10 after 10,000 trials | None seen | 54:40 |
| Worked example | Sharpe ratio 2.5, 90% and 10% | Number of trials garbled | 56:14–57:20 |
| His years of backtesting | "thirty years", later 20 years | One is a caption error or a slip | 53:05, 1:12:40 |

## Limits and open questions

- **Automatic captions, badly garbled.** No formula could be read, and this page gives none. The names of several methods are wrong where he introduces them: "many strategies" (09:36), "lower bars" (27:41), "people very method" (33:35), "methylamine" (35:09), "poured in" (49:26), "Vipers over media news" (50:58) and "deflated strawberry show" (54:40). Five of them come clear elsewhere: meta strategy (14:24), dollar bars (31:27), meta labeling (35:09), triple barrier method (45:15) and purge (48:54). The readings *integer differentiation*, *tick bars*, *F1 score*, *k-fold*, *backtest overfitting* and *deflated Sharpe ratio* are this page's, from context. They agree with the terms of his published work as recalled (unsourced).
- **Abbreviations.** The talk never spells out IID or ADF. They stand for independent and identically distributed, and for the augmented Dickey-Fuller test (unsourced).
- **The slides are not in the capture.** Missing are the chart of the fractionally differenced series, the table of futures, the chart of bars per day, the diagram of the three barriers, the diagram of purging and embargo, the chart of the highest expected Sharpe ratio, and the worked example of the deflated Sharpe ratio.
- **Questions largely lost.** From 57:59 to 1:02:47 and from 1:05:28 to 1:08:22 the captions hold music or fragments. Questioners are not labelled, and who speaks is assigned by sense. The uploader's chapter names are machine-made and as garbled as the captions.
- **No evidence on funds.** No fund is named, and there is no count and no failure rate. The description's summary, that he "discusses the drawbacks of machine learning funds", does not fit: the talk is about mistakes in how such funds are organised and how their research is done.
- **His own methods, by his own account.** No independent test of any remedy is cited. The finding on futures was unpublished when he spoke (23:18). Whether it was published later is not in the capture.
- **What a backtest is for** is not said in so many words; see the last bullet under reason 7. Nor does the talk say how trials that are not independent of one another are to be counted. His example speaks of independent trials (56:14).
- **Scale.** He speaks of firms with dozens of researchers, intraday futures data and learning algorithms. Reasons 4 to 6 concern models trained on labelled examples. The talk does not say what they mean for a simple written rule tested on daily prices (this page's reading). On one person working alone he gives a view and no evidence (09:06).
- **Costs and execution.** Transaction costs are mentioned twice in passing (06:57, 52:33). Fills, slippage, capacity and tax are not discussed.
- **Garbled passages.** The opening (00:32–02:07), the example of a change at an exchange (44:14–44:45), the thresholds (54:08), the answer on stationarity and memory (1:03:53–1:04:57) and the answer on old data (1:11:04–1:11:35).
- **Dated.** The seminar was held in September 2017. The description's account of his post is as of May 2019.
- **Country.** The examples are a US index future and futures worldwide. No country's rules, costs or taxes come up. Nothing bears on Switzerland.
- **Quotations.** The quotation tool does not cover transcripts. Every quotation on this page was compared with the caption block it is cited to.

## Feeds into

- Concepts: [[backtesting-pitfalls]], [[sharpe-ratio]], [[strategy-decay]], [[systematic-investing]]
- Not yet on any page: filed in the batch of 2026-12-25.
