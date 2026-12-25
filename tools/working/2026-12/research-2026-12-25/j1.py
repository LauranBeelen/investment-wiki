import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
HV = L('harvey-risks-of-historical-backtests', 'Harvey backtests talk 2015')
LP = L('lopez-de-prado-seven-reasons-ml-funds-fail', 'López de Prado talk')
HD = L('aqr-hold-the-dip', 'AQR Hold the Dip')
VP = L('aqr-understanding-the-volatility-risk-premium-2018', 'AQR volatility premium paper')
VR = L('mit-18s096-value-at-risk-models', 'MIT value at risk lecture 2013')
PM = L('mit-18s096-portfolio-management', 'MIT portfolio management lecture 2013')
CM = L('aqr-capital-market-assumptions-2026', 'AQR assumptions 2026')
BP='concepts/backtesting-pitfalls.md'; SR='concepts/sharpe-ratio.md'; SD='concepts/strategy-decay.md'; SI='concepts/systematic-investing.md'
OP='concepts/options.md'; VO='concepts/volatility.md'; VF='concepts/volatility-funds.md'; TIM='concepts/time-in-the-market.md'
DCA='concepts/dollar-cost-averaging.md'; TF='concepts/trend-following-and-breakouts.md'; PS='concepts/position-sizing.md'; AA='concepts/asset-allocation.md'; LEV='concepts/leverage.md'

# ---- backtesting pitfalls
sub(BP, 'The article says nothing about the best ratio among many strategies tested. A paper on that is listed on [[source-suggestions-2026-12]].',
 'The article says nothing about the best ratio among many strategies tested. Two talks do; see "Many tries: the best of many tests" below.')
sub(BP, 'The interview does not discuss how testing many ideas on the same data raises the chance that one looks good by luck.',
 'The interview does not discuss how testing many ideas on the same data raises the chance that one looks good by luck. Two researchers do; see "Many tries: the best of many tests" above.')
add_section_before(BP, 'Evidence', 'Many tries: the best of many tests',
 'Two talks by researchers who publish on the subject. Both are tier 3: talks with automatic captions and no slides, each presenting the speaker\'s own remedies. The papers behind them are not yet in the wiki.\n\n'
 '- **A lucky backtest looks like a good one.** Harvey shows a backtest with a Sharpe ratio of one that is the best of 200 random series built to have zero expected return ('+HV+', 13:13–14:17). López de Prado says that among 100 backtests of a strategy with no edge the best is expected to show a Sharpe ratio near 2.5, as the captions give the figure ('+LP+', 52:02–54:08).\n'
 '- **The usual hurdle fits one test.** With 20 independent tries the chance of at least one lucky pass of the two-sigma test is 64%, and with 50 it is 92% ('+HV+', 20:49, 25:14). Failed ideas go unpublished, so the true count of tests is above the published one, while variants that move together count as one ('+HV+', 29:41–30:49).\n'
 '- **Harvey\'s remedies.** His simplest adjustment multiplies the p-value by the number of tests ('+HV+', 34:44), and he advises a hurdle of three sigma in place of two ('+HV+', 52:20). Of 316 published factors he finds over half insignificant under the raised hurdle ('+HV+', 38:31). He calls halving a backtested Sharpe ratio crude: his own haircut is small for very high ratios and can reach 100% for lower ones ('+HV+', 39:36–40:48).\n'
 '- **López de Prado\'s remedy.** No Sharpe ratio is high enough to trust without the number of trials behind it; his deflated Sharpe ratio adjusts for the trials and the length of the sample ('+LP+', 54:40–55:12).\n'
 '- **Held-out data is weaker than it looks.** A researcher who knows the history has in effect seen the held-out years, and re-tuning after a failure is overfitting; Harvey still wants the test, under a protocol fixed beforehand ('+HV+', 42:20–43:25, 1:03:35). López de Prado adds that cross-validation leaks in finance because outcomes overlap in time; he removes the overlapping training observations and a stretch after each test set ('+LP+', 47:21–50:28), and weights overlapping outcomes as fewer observations ('+LP+', 45:15–46:19).\n'
 '- **Costs.** Academic factor studies are published without transaction costs, and adding them lowers significance ('+HV+', 55:12).\n'
 '- **What held up.** Long-standing, very significant factors held up out of sample, while new ones have a high chance of being false ('+HV+', 1:09:07–1:09:39).\n'
 '- **A worked case.** An asset manager tested 196 rules for buying the S&P 500 after a fall, 1965 to September 2025. Sixteen passed the usual hurdle of a t-statistic of 1.96 and none the 3.52 the authors require for that many related tests ('+HD+', p. 7).\n\n'
 'Both speakers qualify the practitioner\'s checks above. A plain significance figure misleads after many tests, and an out-of-sample check is unsafe unless it was fixed in advance. Alvarez distrusts his best results most, while Harvey\'s haircut is smallest for the highest ratios; the first is about one surprising result, the second about ranking results once the number of tests is known (this page\'s reading).\n\n'
 'For this project (this page\'s reading): a strategy page with status `backtested` should state how many variants were tried, and the test log should keep every run and not only the ones that worked.')
add(BP, 'Checks he uses',
 '- **A bank risk officer\'s habits, from a lecture.** Graph the data before using it ('+VR+', 29:35), check a calculation by hand ('+VR+', 43:17–44:19), fill gaps in the series before computing anything from them ('+VR+', 54:49), and be alarmed when the answer moves with an assumption such as how past days are weighted ('+VR+', 58:32). The setting is a bank\'s risk measure and not a trading rule.')

# ---- sharpe ratio
sub(SR, '- How testing many strategies inflates the best ratio found. A paper on that is listed on [[source-suggestions-2026-12]].',
 '- The papers behind the two talks on how testing many strategies inflates the best ratio found (Harvey\'s haircut and López de Prado\'s deflated ratio). The talks are on [[backtesting-pitfalls]].')
add(SR, 'Criticisms and limits',
 '- **The best of many is inflated.** A ratio picked as the best of many backtests overstates what to expect; two researchers propose adjustments that need the number of tests. See [[backtesting-pitfalls]].\n'
 '- **It rewards hidden tail risk.** López de Prado says that judging managers by the ratio rewards negative skewness and positive excess kurtosis, that is, small steady gains with rare large losses ('+LP+', 55:44–56:14). It is the same weakness Shiller describes above.\n'
 '- **Borrowing leaves it unchanged.** In an MIT lecture, borrowing to hold twice as much of an asset doubles the standard deviation and leaves the ratio where it was ('+PM+', 58:23, 1:02:15).')

# ---- strategy decay
add(SD, 'Evidence',
 '- **Decay of published factors, from memory.** Harvey cites an unnamed study of about 80 published factors: performance fell about 30% for the 60 that replicate, and over 50% counting the 20 that do not ('+HV+', 1:10:45–1:11:17). The figures are spoken from memory and the study is not in the wiki.\n'
 '- **It may never have worked.** A real track record can be luck, and a skilled manager can look bad through bad luck ('+HV+', 1:05:14, 1:08:00). López de Prado\'s main account of why quant funds fail is false discovery in backtests and not decay ('+LP+', 04:52–06:57).')

# ---- systematic investing
add_sub(SI, 'What sources say', 'Two researchers on how quant research goes wrong',
 'Both tier 3, talks of 2015 and 2017 with automatic captions; each presents his own published methods.\n\n'
 '- **Alone against a team.** López de Prado says quant funds often fail because researchers work alone, and each either backtests into a false discovery or settles for a weak published factor ('+LP+', 04:52–06:57). He gives one person alone a lottery winner\'s chance of finding and running a strategy and proposes research as an industrial process of specialists ('+LP+', 09:06–09:36). That is the opposite of the one-trader picture above; neither side shows evidence.\n'
 '- **How outcomes are scored.** He labels each observation by what is touched first, a profit target, a stop-loss or a time limit, since real positions get stopped out ('+LP+', 33:35–34:37). In what he calls meta-labelling a second model decides whether, and with what size, to act on a first model\'s call ('+LP+', 35:09–36:14).\n'
 '- **How many factors.** Harvey counts 316 published factors and finds over half insignificant once the number of tests is allowed for ('+HV+', 38:31). See [[backtesting-pitfalls]].')

# ---- options
add_sub(OP, 'Evidence', 'What two index option strategies earned in one backtest',
 'An asset manager\'s paper of May 2018 (tier 3, at its lower edge: the firm offers the strategy, and the document says of itself that it is not research). The figures are hypothetical backtests on one index, 1996 to 2016.\n\n'
 '- **Buying protection.** The S&P 500 held with a one-month put 5% out of the money, renewed monthly, returned 1.8% a year over cash against 5.1% for the index. Volatility was 12.7% against 16.1%, and the worst fall 57% against 62%, after estimated transaction costs ('+VP+', p. 5).\n'
 '- **Selling it, hedged.** Selling the same put monthly and hedging its exposure to the index daily returned 1.5% a year over cash, with volatility of 2.2% and a worst fall of 10%, after estimated transaction costs and before fees ('+VP+', p. 6).\n'
 '- **Where the seller loses.** The authors name sudden, large market moves as a hedged seller\'s main risk. A second backtest, before all costs, lost in months such as September 2008 and March 2000, when the index fell and rose about 10% ('+VP+', pp. 7–8).\n'
 '- **Their explanation.** Option buyers pay more than the cover has been worth, because they dislike risk and overrate the chance of a crash. Implied volatility has tended to exceed the volatility that followed, even in calm markets; the paper cites a study for that and shows no figures ('+VP+', pp. 3 and 8).\n\n'
 'A put did limit the holder\'s loss month by month, but renewed monthly it cut the worst fall of the period only from 62% to 57% (this page\'s reading of p. 5). The backtest covers one period and one rule, includes neither 1929 nor 1987, and says nothing about fees, margin, tax or private investors.')
sub(OP, 'None reports what buyers or sellers of listed options have earned.', 'One asset manager\'s backtest reports what two index option strategies would have earned; none reports what private investors earned.')
sub(OP, '- What buyers and sellers of options have earned, from data: studies of private investors\' option trading, and of strategies such as selling calls against shares held.',
 '- What private investors\' option trading has earned, from data, and independent studies of strategies such as selling calls against shares held. The one backtest here comes from a firm that offers the strategy.')

# ---- volatility and volatility funds
add(VO, 'Evidence',
 '- **Implied against realised.** An asset manager\'s paper says that the volatility implied by index option prices has tended to exceed the volatility that followed, and calls the difference the volatility risk premium; it cites a study and shows no figures ('+VP+', p. 8). On that account implied volatility is the market\'s opinion with a mark-up for insurance. See [[options]].\n'
 '- **Volatility can be estimated; returns cannot.** That is how a second lecturer in an MIT class puts the case for building portfolios on risk estimates ('+PM+', 1:24:51). The first lecturer\'s own verdict: "volatility is really not the best measure in my view of risk" ('+PM+', 1:21:05).\n'
 '- **Turning it into a loss figure.** See [[value-at-risk]].')
add(VF, 'The warnings',
 '- **The same shape with numbers, for index options.** An asset manager\'s backtest of selling index puts with a daily hedge, 1996 to 2016, shows small steady returns and losses in sudden moves in either direction, such as September 2008 and March 2000 ('+VP+', pp. 6–8). The paper does not mention the VIX or the funds built on it.')

# ---- value at risk (new)
newpage('concepts/value-at-risk.md', '''---
type: concept
title: Value at risk
aliases: ["VaR", "value-at-risk", "risk limits", "Monte Carlo simulation", "historical simulation"]
tags: [risk, volatility, quant, trading]
created: 2026-12-25
updated: 2026-12-25
---

# Value at risk

Value at risk turns a set of positions into one number: the loss that should be exceeded only with a stated small probability over a stated time, if the future resembles the data used. The wiki's account rests on one MIT lecture of 2013 by a bank's risk officer (tier 3: an identifiable professional teaching his own group's methods, with no slides captured and no test shown). A Nobel committee survey gives one worked example. What it leaves out is listed under the limits.

## How it works

- **The definition.** It is a point in the spread of a position's possible outcomes: "I want to know the worst 1% of the outcomes" ('''+VR+''', 09:21).
- **What it is for.** It answers how much money must be held to support a position ('''+VR+''', 13:29). The lecturer's group uses it to tell management what is on the books and to guard against concentrations and surprises.
- **One asset.** The standard deviation of the return series times 2.33 gives the 1% figure, if returns follow the normal curve ('''+VR+''', 30:38).
- **Many assets.** A list of positions in dollars, long and short, is multiplied with a matrix of covariances built from return data ('''+VR+''', 47:29, 50:38).
- **By simulation.** Monte Carlo simulation generates outcomes, sorts them and counts: of 10,000 outcomes the 1% figure is the 100th worst ('''+VR+''', 1:01:08).
- **From history.** Of historical simulation, which replays past changes on today's positions, he says only that "fat tails are built into it" ('''+VR+''', 1:19:32).

## Evidence

- **Breached more often than stated.** In the lecturer's example the 1% figure was 4.2%, and losses passed it 1.5% of the time, which he reads as fat tails ('''+VR+''', 26:59). It is one series, tested on the data it was estimated from.
- **A worked example from a survey.** The Nobel committee's text for the 2003 prize works a value-at-risk figure from a forecast of volatility; see [[volatility]].

No source in the wiki tests the measure against later losses.

## Criticisms and limits

- **It depends on choices.** How past days are weighted changes the measured volatility materially, and with it the answer ('''+VR+''', 58:01). His regulators require at least a year of data ('''+VR+''', 53:48).
- **Data.** Gaps must be filled, or a covariance matrix from uneven histories can imply a negative variance ('''+VR+''', 1:09:33).
- **The size of a limit is judgment.** The measure says how much could be lost at a probability; how much loss is acceptable is, in his words, "where intuition and experience" come in ('''+VR+''', 04:41).
- **Not treated in the lecture:** testing against later losses, positions that are hard to sell, correlations that change in a crisis, horizons beyond one day, and how large the losses beyond the cut-off are. The page needs a second source for these.
- **A bank's view,** United States, 2013. Nothing on private accounts.

## In practice

For the trader this project plans (this page's reading): the method gives a way to state a one-day loss at a probability for a set of signed positions. The lecture's own example was breached half again as often as stated, and the answer moves with the weighting, so such a figure can inform a position limit and cannot stand in for the daily loss limit and the kill switch the trader rules require. The lecture says nothing on those.

## Gaps

- A critical source on the measure: its record in 2007 to 2009, and the alternatives regulators moved to.
- A test of a value-at-risk limit on a private-sized portfolio.

## Related

- [[volatility]]
- [[position-sizing]]
- [[leverage]]
- [[risk-parity]]
- [[backtesting-pitfalls]]
''')

# ---- risk parity (new)
newpage('concepts/risk-parity.md', '''---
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

- **The idea.** "risk parity really means equal risk weighting rather than equal a market exposure" ('''+PM+''', 50:41). It starts from the observation that mixing assets that do not move together gives the same return with a lower standard deviation ('''+PM+''', 33:48).
- **For shares and bonds.** Because bonds have moved less than shares, the lecturer puts equal risk at about "25% of stocks, 75% of bonds", and the mix is then borrowed against to bring the return back up ('''+PM+''', 59:29).
- **Why borrowing does not hurt the ratio.** Borrowing to hold twice as much of an asset doubles the standard deviation and leaves the [[sharpe-ratio|Sharpe ratio]] unchanged ('''+PM+''', 58:23, 1:02:15).
- **What it is measured against.** The mix of 60% shares and 40% bonds, which in that mix carries most of the risk in the shares, and which managers are still judged by.

## Evidence

None. The lecture's cases are invented, and its history is told from memory. Alvarez says he tested risk parity among other sizing methods and found equal sizing about as good; see [[position-sizing]]. He shows no figures either.

## Criticisms and limits

- **It leans on the past.** It overweights the asset that history shows as less volatile, did poorly when bonds sold off, and by the lecturer's verdict "has the same problems" as other methods ('''+PM+''', 1:25:56).
- **Crowding.** "When everybody start to implement the same optimal strategy for your own as individual, the whole system is actually not optimized. It's actually in danger." ('''+PM+''', 1:07:42).
- **Leverage.** The method needs borrowing against bonds. The lecture gives no cost of borrowing, margin terms or forced sale; see [[leverage]].
- **Volatility as the yardstick.** The lecturer himself doubts it: "volatility is really not the best measure in my view of risk" ('''+PM+''', 1:21:05).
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
''')
append_line(PS, '- He has tested inverse-volatility sizing, risk parity and the Kelly formula.', 'What risk parity means is on [[risk-parity]].')
add(PS, 'Criticisms and limits', '- **No formula for the limit itself.** A bank\'s risk officer says that how large a limit should be is "where intuition and experience" come in ('+VR+', 04:41). His measure of how much a set of positions could lose is on [[value-at-risk]].')
add_section_before(AA, 'Synthesis', 'Goals first, and weighting by risk: an MIT lecture',
 'A former trading manager lecturing at MIT in 2013 (tier 3; invented examples, no data).\n\n'
 '- **The goal comes before the mix.** A portfolio\'s job is to "generate those cash flows to balance your earning versus your spending" ('+PM+', 16:07).\n'
 '- **What mixing buys.** "When you have less than perfectly correlated, positively correlated assets, you can actually achieve the same return but having a lower standard deviation." ('+PM+', 33:48). With perfect positive correlation a mix gains nothing, and three uncorrelated assets of equal volatility cut the standard deviation only to one over the square root of three ('+PM+', 34:19, 41:54).\n'
 '- **Why managers stay near the benchmark.** "if they are wrong they get killed first. They lose their jobs." ('+PM+', 1:17:27). See [[investment-industry-incentives]].\n'
 '- **Weighting by risk.** See [[risk-parity]].')
sub(AA, 'No source discusses what that means for a private investor who spends another currency, and none of the creators mentions Swiss francs.',
 'One asset manager\'s note puts a figure on it for the euro: a euro investor\'s global 60/40 portfolio with unhedged shares is 39% in dollars, and hedging has seemed expensive "especially for EUR- and CHF-domiciled investors" ('+CM+', pp. 11–12). None of the creators mentions Swiss francs.')

# ---- timing: buying after a fall, tested
sub(TIM, 'The wiki holds no tested timing rule and no independent study.', 'The wiki now holds one tested family of timing rules, buying after a fall, which trailed holding on average; see "Waiting for a fall, tested" above. It still holds no independent study.')
add_sub(TIM, 'Evidence', 'Waiting for a fall, tested',
 'An asset manager\'s note of 2025 (tier 3: stated rules and figures, hypothetical and before costs and taxes, from a firm that goes on to argue for trend following, which it believes in).\n\n'
 '- **The rules.** 196 rules sit in cash, buy the S&P 500 after a fall of 5% to 20% within one week to one year, and hold for one month to five years, from 1965 to September 2025, before costs and without dividends ('+HD+', pp. 4–5).\n'
 '- **The result.** Over 1965 to 2025 the rules\' average Sharpe ratio was 0.04 below the index\'s, and over 60% of them trailed it; holding earned 1.1 percentage points a year more than the average rule ('+HD+', p. 5). From October 1989 to September 2025, with dividends, the rules\' average Sharpe ratio was 0.27 below the index\'s ('+HD+', p. 5).\n'
 '- **Significance.** The average rule\'s alpha was 0.5% a year; 16 of 196 passed the usual test and none the stricter one the authors require for 196 related tests ('+HD+', p. 7).\n'
 '- **Why, by the authors.** Dip buyers who hold for less than a few years bet on reversal where markets have tended to continue ('+HD+', p. 8). That one dip eventually paid proves nothing, since prices were expected to rise before, during and after it ('+HD+', p. 4).\n'
 '- **In a footnote, without a test,** the authors say investors on a schedule should not wait for dips either ('+HD+', p. 6).\n\n'
 'Leaving out dividends from 1965 flatters the rule that sits in cash less than it flatters the index it is compared with, so the 1965 comparison if anything understates the gap (this page\'s reading). The test covers one index and does not measure adding to regular purchases while staying invested.')
add(DCA, 'Buying in a drawdown',
 '> [!warning] Conflict\n> Tilbury presents buying after a fall, and holding cash to be able to, as a route to large gains, without saying what doing it correctly means. An asset manager\'s test of 196 rules that wait in cash and buy the S&P 500 after a fall, 1965 to September 2025, found that the average rule trailed simply holding the index, and that none passed the authors\' significance hurdle ('+HD+', pp. 5 and 7). The test is the stronger source on waiting in cash as a rule: stated rules and figures against an assertion. It is still a hypothetical backtest by a firm arguing for its own alternative. It does not measure what Tilbury, Call to Leap and Shah also describe, adding more during a fall while staying invested. See [[time-in-the-market]].')
sub(TF, 'None is shown.',
 'The practitioners below show none. One asset manager\'s note gives figures for a fund index, not for a rule: from 2000 to September 2025 the SG Trend Index, an index of trend-following funds, had a Sharpe ratio of 0.30 and an alpha of 4.7% a year with a t-statistic of 1.8 ('+HD+', p. 10). In the four falls of the S&P 500 of more than 20% since 2000 it gained 28.6% on average while the index lost 40.2%, though it lost 2.4% in February and March 2020 ('+HD+', p. 12). The firm declares its belief in trend following, the period is 26 years, and a t-statistic of 1.8 is below the usual hurdle.')
add(LEV, 'How it works', '- **Short positions.** In an MIT lecture: "Whenever you go short you introduce leverage" ('+PM+', 58:56). A bank\'s risk officer describes equity as the buffer that a risk measure is there to protect ('+VR+', 14:29–15:31); see [[value-at-risk]].')
finish()
