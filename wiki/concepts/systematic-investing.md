---
type: concept
title: Systematic investing
aliases: ["quantitative investing", "quant investing", "systematic strategies", "systematic trading", "rule-based trading"]
tags: [systematic, approach]
created: 2026-12-07
updated: 2026-12-25
---

# Systematic investing

An approach that uses large datasets, research-driven models and disciplined processes to evaluate thousands of securities consistently and at scale, instead of relying only on individual judgment ([[fink-2026-chairmans-letter|Fink 2026]], p. 5).

This is one of the wiki's four approaches, and the one an automated trader would build on. The wiki holds four pictures of it: an asset manager describing a product line, one individual who writes and tests trading rules for a living, and two fund managers describing their own tests.

## What sources say

### At the scale of an asset manager

- It grew out of advances in data science and computing that were changing how investors analyze markets, manage risk and allocate capital long before generative AI ([[fink-2026-chairmans-letter|Fink 2026]], p. 5).
- Larry Fink expects "the combination of systematic insight and human oversight" to define the next era of investing ([[fink-2026-chairmans-letter|Fink 2026]], p. 6).
- [[blackrock|BlackRock]] says it has built these capabilities for four decades. Its systematic active equity platform raised more than $50 billion in 2025 ([[fink-2026-chairmans-letter|Fink 2026]], pp. 5, 13).

### At the scale of one trader

Cesar Alvarez has traded his own account by tested rules for about twenty years and tests strategies for clients. See [[cesar-alvarez]]. In his account:

- **What it is.** Every trade follows rules that were written down and tested on past prices. He places the next day's orders each evening and says the trading itself "should be boring"; the research is the work ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:54:50–1:55:21).
- **Families of rules.** He trades several kinds on stocks and funds: [[mean-reversion-trading]], [[trend-following-and-breakouts]], a strategy on [[volatility-funds]], and a switch between a stock fund, a bond fund and cash ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 40:24–40:56).
- **Diversify across kinds.** Several variants of one idea trade together and count as one. A smoother result comes from combining kinds that are not highly correlated ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 40:56–41:57).
- **Testing can mislead.** See [[backtesting-pitfalls]].
- **Edges fade.** He expects each of his strategies to stop working eventually. See [[strategy-decay]] and his way of living with it, [[strategy-rotation-by-recent-performance]].
- **Sizing is simple.** Equal positions. See [[position-sizing]].
- **Rules do not remove emotion.** He calls that belief "the biggest lie there is". The hardest part is to keep following the rules during losses, and the moment a trader stops is usually the worst moment to stop ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 52:16–52:47, 1:47:06).

A discretionary trader's view of the same ground. [[adam-grimes|Adam Grimes]] trades by judgment and has built systems for others:

- His own discretionary trading did "pretty consistently better" than his systems, he says, and older systematic traders told him that is normal for a good discretionary trader, of whom there are few ([[rayner-adam-grimes-interview|Grimes 2023]], 39:42–40:13).
- He says he sold algorithmic signals to hedge funds, and that their research teams put the best holding period at about two days to two weeks, as he did ([[rayner-adam-grimes-interview|Grimes 2023]], 1:39:28–1:39:59).
- He describes a "gray box": a system gives the entry and a person manages the trade, or the reverse ([[rayner-adam-grimes-interview|Grimes 2023]], 1:48:53–1:49:57).
- In late 2023 he planned to move toward systematic trading himself, for reasons of time, not of results ([[rayner-adam-grimes-interview|Grimes 2023]], 37:06, 42:52–43:54).

See [[discretionary-trading]], where the disagreement with Alvarez is marked.

### A fund manager's two rules: Faber

- **Value by country.** Each year buy the quarter of countries with the lowest cyclically adjusted price-earnings ratio ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 26:09); see [[s-and-p-500-pe-ratio]].
- **Trend.** Buy what is above its long-term trend and sell what is below. His summary: "Historically, that doesn't add to returns. But it vastly reduces the drawdown and volatility." ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 57:44). He names no length of average in the talk.
- **Who is speaking.** His firm managed about $430 million in July 2014 ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 05:15), and he says all his own money is in its funds ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 48:50). The tests are his own, shown on slides that are not in the capture, with no costs, taxes or data sources stated. Tier 3, and a seller's results.
- A claim that a trend rule lowers losses without adding return is the opposite of what most sellers of such rules promise (this page's reading). The wiki holds no test of a rule of this kind. Grimes's table on [[moving-averages]] sorts S&P 500 days by whether the index was above its 200-day average and does not simulate the rule; on volatility it points the way Faber describes.

### A value manager's ranking, without the ranking: Greenblatt

- **What he says he tested.** His firm valued the 2,000 largest US companies each day from 1992 to 2012 and ranked them by their discount to its estimate of value. The cheapest hundredth returned 38% on average over the following year, and the return fell step by step as the price rose ([[google-talk-greenblatt-little-book|Greenblatt Google talk]], 08:58–10:01). The chart is not in the capture, and no costs or taxes are stated.
- **The one rule he states.** Customers of an earlier service of his had to choose at least 20 shares from a ranked list of 30 or 50 and update every quarter ([[google-talk-greenblatt-little-book|Greenblatt Google talk]], 22:01). Over two years, which he does not date, those who chose for themselves gained 59%, the accounts that bought the list automatically 84%, and the S&P 500 62% ([[google-talk-greenblatt-little-book|Greenblatt Google talk]], 22:33–23:05). His reading is that the customers' own choices cost them more than the whole advantage of the list.
- **The ranking is not given.** Asked for an open version of his measures, he answers "I think I'm a nice guy but not that nice" ([[google-talk-greenblatt-little-book|Greenblatt Google talk]], 54:16).
- Tier 3 and a seller's own results: his firm sells funds that hold the cheap shares and sell the dear ones short. Nothing here can be reproduced.

### Two researchers on how quant research goes wrong

Both tier 3, talks of 2015 and 2017 with automatic captions; each presents his own published methods.

- **Alone against a team.** López de Prado says quant funds often fail because researchers work alone, and each either backtests into a false discovery or settles for a weak published factor ([[lopez-de-prado-seven-reasons-ml-funds-fail|López de Prado talk]], 04:52–06:57). He gives one person alone a lottery winner's chance of finding and running a strategy and proposes research as an industrial process of specialists ([[lopez-de-prado-seven-reasons-ml-funds-fail|López de Prado talk]], 09:06–09:36). That is the opposite of the one-trader picture above; neither side shows evidence.
- **How outcomes are scored.** He labels each observation by what is touched first, a profit target, a stop-loss or a time limit, since real positions get stopped out ([[lopez-de-prado-seven-reasons-ml-funds-fail|López de Prado talk]], 33:35–34:37). In what he calls meta-labelling a second model decides whether, and with what size, to act on a first model's call ([[lopez-de-prado-seven-reasons-ml-funds-fail|López de Prado talk]], 35:09–36:14).
- **How many factors.** Harvey counts 316 published factors and finds over half insignificant once the number of tests is allowed for ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 38:31). See [[backtesting-pitfalls]].

## Criticisms and limits

- **Every source sells what it describes.** BlackRock gives money raised and no performance. Alvarez sells signals, gives a few figures from memory, and withholds every rule. Faber and Greenblatt sell funds built on the rules they describe.
- **Little here can be reproduced.** No source on this page states a strategy exactly together with its results; the factor and trend papers on [[factor-premia]] and [[trend-following-and-breakouts]] do, on public data in the first case. The only result tables in the wiki are Grimes's tests of chart tools, on [[moving-averages]] and [[fibonacci-levels]].
- **The two pictures barely overlap.** The letter is about models that weigh thousands of securities for institutions. Alvarez describes a handful of price-based rules on US stocks in a personal account. Neither says anything about the other.
- **Research is thin.** One survey covers momentum, on [[market-efficiency-and-return-predictability]], and one study gives trading costs for US retail accounts from 1991 to 1996, on [[day-trading]]. Since 25 December 2026 the wiki holds measured returns for factors and for one trend rule, on [[factor-premia]] and [[trend-following-and-breakouts]]: all before or with assumed costs, and all from one asset manager's researchers.
- **Little on Switzerland**: which markets and products a Swiss resident can trade this way is open. How frequent trading is looked at for federal tax is on [[professional-securities-trading-switzerland]]: a systematic approach is a lesser sign there, and turnover, holding period and borrowing weigh most ([[estv-circular-36-securities-trading-2012|ESTV circular 36]], paras. 24–28 and 38).

## Gaps

- The research literature on factors, momentum and trend following, and on how backtests mislead. Titles are suggested in [[source-suggestions-2026-12]].
- A practitioner book that publishes its rules and tests.
- Why a trader would choose rules, from someone who did not. Peter Brandt has traded by judgment for fifty years and says he would trade systematically and learn to code if he started today ([[rayner-peter-brandt-interview|Brandt 2024]], 1:49:11–1:49:43). He gives no rules and no comparison. See [[discretionary-trading]].

## Related

- [[backtesting-pitfalls]], [[strategy-decay]]
- [[mean-reversion-trading]], [[trend-following-and-breakouts]], [[short-selling]], [[volatility-funds]]
- [[position-sizing]]
- [[technical-analysis]]: the chart tools that many trading rules are built from.
- [[llm-trading-agents]]: trading by a language model's judgment, the opposite of written rules.
- [[ai-infrastructure-buildout]]: the other side of AI in the same letter.
- [[discretionary-trading]]: trading by judgment, and the mixed forms between the two.
