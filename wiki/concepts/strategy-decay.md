---
type: concept
title: Strategy decay
aliases: ["edge erosion", "strategy death", "when a strategy stops working", "broken strategy", "capacity"]
tags: [systematic, trading, risk]
created: 2026-12-08
updated: 2026-12-25
---

# Strategy decay

The tendency of a trading rule's advantage, its "edge", to shrink and eventually vanish as more people trade it. This page records one practitioner's account of how that happens and of how hard it is to tell, while trading, that a strategy has stopped working.

The page rests mainly on one source, an interview with Cesar Alvarez, with one worked example from a blog post by Adam Grimes and shorter accounts from Joel Greenblatt, [[peter-brandt|Peter Brandt]] and Ross Cameron. Alvarez sells trading signals and keeps their rules secret, which bears on several claims below. See [[cesar-alvarez]].

## How it works

- **More traders, smaller edge.** Mean reversion on stocks "worked really really well" from 2003 to 2008, when few people traded it. Alvarez says the edges have "definitely gotten smaller over the years" ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 38:20–38:51, 55:22). See [[mean-reversion-trading]].
- **Publication speeds it up.** In the 2000s a strategy could be published and keep its edge for years, because there were few systematic traders. He thinks a good strategy published now would lose its edge within months ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 48:40–49:10).
- **Capacity.** His arithmetic for a small signal service: 100 subscribers with $10,000 each, spread over five positions, send $200,000 into one stock. If that stock trades $1 million a day, the service is a fifth of the day's trading ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 36:15–37:19).
- **Capacity, from a day trader.** Ross Cameron describes the same limit in his own account: profits that fall as his share size rises, "because of liquidity issues in the market", and positions of 30,000 to 50,000 shares that he cannot sell at once ([[cameron-biggest-red-day|Cameron Jan 2021]], 45:01–45:33, 47:38). It is his own account, at tier 4. See [[position-sizing]].
- **Discomfort protects an edge.** He finds edges last longer where the trade is hard to make. Short selling is his example. He and the host agree that an edge is larger where the trade is more uncomfortable ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 38:51–39:23, 54:19). See [[short-selling]].
- **Illiquid stocks.** Edges are larger in less liquid stocks, because large traders cannot use them ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:08:20–1:08:52).
- **Other causes.** One of his strategies ended when the Federal Reserve stopped publishing the data it used ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:21:18–1:21:49).

He expects every strategy he trades to die, "whether it's tomorrow, a year from now, or 5 years from now", and so never stops researching new ones ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:54:19).

### An edge that lasts because it hurts: Greenblatt

Joel Greenblatt, a value fund manager (tier 3: he sells funds built on the method he defends, and the talk shows no record).

- **Why it is not traded away.** If his method worked every month and every year, "everyone would do it it would stop working". It does not work every year, and in his account that is why it survives ([[google-talk-greenblatt-little-book|Greenblatt Google talk]], 11:07).
- **The cost of waiting.** A bargain that pays at some point in the next two or three years comes with the chance that "you could lose 20% of your money while you're waiting" ([[google-talk-greenblatt-little-book|Greenblatt Google talk]], 13:42). Those who must show results sooner will not hold it.
- **Where he would not know.** Of momentum he says that after two or three bad years he could not tell a rule that is out of favour from one of which the truth is "it's a crowded trade it's degraded" ([[google-talk-greenblatt-little-book|Greenblatt Google talk]], 12:08). That is the doubt of the next section.
- **Set beside Alvarez.** Alvarez expects a published trading rule to lose its edge within months, and also says that discomfort protects an edge. Greenblatt's claim is the second of these applied to valuation over years. Neither shows a measurement (this page's reading).

## Telling that a strategy is broken

By his account it cannot be seen quickly.

- A strategy rarely starts losing heavily. It stops making money, and that takes one to three years to recognise ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:22:50–1:23:21, 1:28:00).
- A drawdown deeper than the backtest's does not prove it, since the deepest drawdown is always still to come ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:38:50–1:39:21).
- A drawdown can be normal, and the best moment to start a strategy can be during one. Nobody can know which kind it is ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:29:02).
- His test for a single strategy: name the market conditions in which it should make money, and ask whether it failed in such conditions recently ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:39:21–1:40:23).
- He wants six months to a year of results before judging, and says he has never had an answer to this question that satisfied him ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:40:23–1:41:25).

What he does instead is avoid the question. He keeps about ten strategies and trades only the five with the best recent results, so a dying one drops out without a decision. See [[strategy-rotation-by-recent-performance]].

When a strategy does stop working he does not search for new parameters, because he assumes the whole area has lost its edge ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:55:51).

## Evidence

His own experience, without figures. Strategies he says he has dropped: several mean reversion strategies that Larry Connors published while Alvarez was trading them, the one that lost its data, and a breakout-style strategy on S&P 500 stocks that was flat for two years ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:20:47–1:22:20). No results are shown for any of them.

A second practitioner agrees in one sentence. Adam Grimes says academics publish legitimate research that can be traded, and that "when it's published it usually stops working" ([[rayner-adam-grimes-interview|Grimes 2023]], 1:56:09). He gives no example. He trades by judgment and sells courses, not a signal service whose rules he must keep secret, though he says he once sold algorithmic signals to hedge funds (see [[adam-grimes]]). The remark carries less of Alvarez's conflict of interest, and it is no more than a remark.

A third describes decay in a method that was never written as rules. Peter Brandt has traded classical chart patterns in futures since 1978. He says charts in the 1970s and 80s "were magic" and patterns seldom failed, and that now "they fail all the time", with false breakouts and patterns that change shape as the norm. His response is to trade more patterns and to cut the failures quickly ([[rayner-peter-brandt-interview|Brandt 2024]], 1:55:23–1:55:56). He puts the change down to wider participation and to high-frequency and algorithmic traders ([[rayner-peter-brandt-interview|Brandt 2024]], 1:56:27–1:56:59). See [[classical-chart-patterns]].

- **Decay of published factors, from memory.** Harvey cites an unnamed study of about 80 published factors: performance fell about 30% for the 60 that replicate, and over 50% counting the 20 that do not ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 1:10:45–1:11:17). The figures are spoken from memory and the study is not in the wiki.
- **It may never have worked.** A real track record can be luck, and a skilled manager can look bad through bad luck ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 1:05:14, 1:08:00). López de Prado's main account of why quant funds fail is false discovery in backtests and not decay ([[lopez-de-prado-seven-reasons-ml-funds-fail|López de Prado talk]], 04:52–06:57).
- **Before and after publication, for two factors.** US momentum earned 8.3% a year from 1927 to 2013 and 6.3% from 1991 to 2013, after the first papers on it ([[asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014|Asness et al. 2014]], p. 3). Large-company value earned 6.0% a year from 1963 to 1981, when the first studies were written, and 1.7% from 1982 to July 2014 ([[asness-frazzini-israel-moskowitz-fact-fiction-value-2015|Asness et al. 2015]], p. 13). The picture is mixed and the authors sell both; see [[factor-premia]].
- **Lo, in a lecture of late 2008.** "strategies will wax and wane through different cycles" ([[mit-15401-lo-efficient-markets-3|Lo efficient markets lecture III]], 09:54). In his account a strategy's edge depends on who else is trading it and can return after competitors leave; he offers it as a conjecture and shows no strategy's record.

### A published rule, before and after

The wiki's one worked example. Grimes repeated a rule from an academic paper by Brock, Lakonishok and LeBaron: trade the Dow as its price crosses the 50-day moving average. He shows two equity curves, with $100,000 put on each signal ([[grimes-200-day-moving-average|Grimes Oct 2014a]], paras. 15–17, figures):

| Period | What the curve does |
|---|---|
| 1920 to 1986, roughly the period the paper studied | Rises steadily to about $750,000, through the Depression and the Second World War |
| 1987 to 2010, after it | Swings between about -$25,000 and +$40,000 and ends near where it began |

He offers no explanation, only a warning against putting weight on moving-average crosses. He also says the gap between the S&P 500's returns above and below its 200-day average has faded in recent decades, without showing it ([[grimes-200-day-moving-average|Grimes Oct 2014a]], paras. 12, 14).

What this does and does not show: a rule that worked for 66 years in the data stopped. Whether that is because it became known, because markets changed, or because the earlier result was partly luck, the post cannot say. He gives two charts and no figures, and the paper itself has not been ingested. See [[moving-averages]].

## Criticisms and limits

- **The argument suits a signal seller.** "Published rules lose their edge" is his stated reason for selling signals without rules ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 31:35–32:07). It also means subscribers cannot test what they buy. The claim may be true and is still convenient.
- **An alternative reading is not ruled out.** A strategy that stops working may never have had an edge, and its good backtest may have been overfitting. The interview does not say how he tells the two apart. See [[backtesting-pitfalls]].
- **No measurement.** How fast edges shrink, and by how much, is stated as impression.
- **It cuts against his own business.** He says the edges are shrinking and that he may one day replace his strategies with a simple moving-average rule ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:55:51–1:56:23). A seller of signals has no reason to say that unless he believes it.
- **Brandt's account has no measurement either.** He gives no failure rate for then or now, and no evidence for the cause he names. He also says chartists are only 2% to 4% of open interest ([[rayner-peter-brandt-interview|Brandt 2024]], 53:52). If so, crowding by chartists is an unlikely cause, and he does not claim it.
- **Markets or method.** Brandt describes the 1970s and early 1980s as exceptional markets, with very large swings in commodities and in interest rates ([[rayner-peter-brandt-interview|Brandt 2024]], 55:57–57:03). Patterns that worked then may have been riding those moves. The interview cannot separate the two.

## In practice

For the planned trader this suggests that a tested strategy is not finished work. The strategy page type already has a `retired` status. What the wiki lacks is any rule for when a `live` or `paper` strategy should be reviewed or retired.

## Gaps

- Research that measures how returns to published strategies change after publication.
- Any record of a strategy with dates and returns before and after it stopped working.

## Related

- [[backtesting-pitfalls]]
- [[strategy-rotation-by-recent-performance]]
- [[mean-reversion-trading]], [[trend-following-and-breakouts]]: the strategy families he describes.
- [[systematic-investing]]
- [[investment-industry-incentives]]: other sellers whose advice lines up with their product.
- [[classical-chart-patterns]]: a method traded by judgment whose user says it works less well than it did.
- [[moving-averages]]
