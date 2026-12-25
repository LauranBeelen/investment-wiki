import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
SH = L('sharpe-adaptive-asset-allocation-policies-2010', 'Sharpe 2010')
SSW = L('scott-sharpe-watson-4-percent-rule-2008', 'Scott, Sharpe and Watson 2008')
SD = L('yale-shiller-portfolio-diversification-2011', 'Shiller diversification lecture 2011')
BV2 = L('swiss-occupational-pensions-ordinance-bvv2-2026', 'BVV 2')
B12 = L('berkshire-letter-2012', 'Buffett letter 2012'); B18 = L('berkshire-letter-2018', 'Buffett letter 2018')
TIL = L('tilbury-40-years-investing-knowledge', 'Tilbury Sep 2026')
MAL = L('google-talk-malkiel-random-walk', 'Malkiel Google talk')
SWE = L('yale-swensen-guest-lecture-2011', 'Swensen 2011')
SIE = L('wharton-siegel-stocks-for-the-long-run-interview', 'Siegel interview 2023')
AA = 'concepts/asset-allocation.md'; TM = 'concepts/time-in-the-market.md'

# the index note: tier 3, as its reader advised
HN = 'sources/hendershott-hidden-costs-of-changing-indices.md'
sub(HN, 'tier: 2', 'tier: 3')
sub(HN, '**Tier 2 because:** it is a note by a named finance professor that shows where its data come from, its cost model and its arithmetic, and the wiki files a draft by an identifiable academic as tier 2. It sits at the bottom of that tier: undated, not published or reviewed anywhere the document names, paid for by a fund company other than the one it examines, and without a statistical test.',
 '**Tier 3 because:** it is a note by a named finance professor that shows where its data come from, its cost model and its arithmetic, but it is undated, not published or reviewed anywhere the document names, paid for by a fund company other than the one it examines, and without a statistical test. A draft by an identifiable academic is normally tier 2; the sponsor\'s stake in the conclusion puts this one a tier lower.')

# ---- asset allocation
add(AA, 'Why spread at all: the founding argument',
 '- **The same argument in a lecture hall.** Shiller: "The more different kinds of assets you can put in, the lower you can get the standard deviation of your return, for any given expected return." ('+SD+', 54:53). Risks that are independent of each other average out in a large portfolio, and the risk that moves with the whole market stays ('+SD+', 1:13:58). Because borrowing or lending can then move the mix to any level of risk, "there is no best investment. There\'s only a trade-off between risk and return." ('+SD+', 38:49). Tier 3, a lecture that shows no test; his charts are not in the capture.')
add_sub(AA, 'How it works', 'Limits the law sets for Swiss pension funds',
 'The only Swiss rules on a mix of assets in the wiki bind pension institutions and not private investors. As of the version of 1 August 2026 of the ordinance on occupational pensions (*BVV 2*):\n\n'
 '- **Ceilings by category (Art. 55).** At most 50 percent of total assets in shares, 30 percent in property (at most a third of it abroad), 15 percent in alternative investments, 30 percent in foreign currencies without hedging, 10 percent in infrastructure and 5 percent in unlisted debt and equity of Swiss companies. The list has no line for bonds or cash ('+BV2+', para. 559).\n'
 '- **Single holdings (Art. 54 to 54b).** At most 10 percent per debtor, 5 percent per company and 5 percent per property ('+BV2+', paras. 544, 549 and 552).\n'
 '- **Spreading (Art. 50).** The fund must spread its money "auf verschiedene Anlagekategorien, Regionen und Wirtschaftszweige" (in English: over different categories of investment, regions and sectors) ('+BV2+', para. 502). It may go beyond most of the limits if its regulations allow it and it shows in its annual accounts that safety and risk spreading are kept ('+BV2+', para. 503).\n'
 '- **No leverage through derivatives (Art. 56a).** Derivatives are allowed only on permitted investments, every obligation from them must be covered, and they may not lever the total assets ('+BV2+', paras. 575–578).\n\n'
 'Tier 1 for what the rules say. They are limits for institutions with pensions to pay, and the ordinance does not offer them as a guide for a private portfolio (this page\'s reading). About a third of the ordinance was read.')
sub(AA, 'No source discusses what that means for an investor who spends another currency, and none mentions Swiss francs.',
 'No source discusses what that means for a private investor who spends another currency, and none of the creators mentions Swiss francs. The Swiss pension ordinance caps unhedged foreign currency at 30 percent, for institutions; see "Limits the law sets for Swiss pension funds" above.')
add(AA, 'Stock and bond mix by age and by time horizon',
 '> [!warning] Conflict\n> The Siegel interview says, from simulations it does not show, that a retiree is less likely to run out of money with 75% in shares than with 60% ('+SIE+', 21:54–22:25). A model by Scott, Sharpe and Watson gives the opposite: 4% a year drawn from a portfolio with 60% in equity fails in 5.7% of scenarios, and by its table the mix with 75% fails more often at every rate tested ('+SSW+', p. 10; the comparison across the table is this page\'s reading). The same paper reports a historical study in which the success rate rose from 95% to 98% as the share in stocks went from 50% to 75%, which supports Siegel ('+SSW+', p. 4). The paper is the stronger source, tier 2 with its method stated, but it is a draft by authors tied to one advice firm and its result rests on one set of assumed returns. Not settled. See [[retirement-withdrawal-rates]].')
add(AA, 'Rebalancing',
 '- **Who can rebalance, by arithmetic.** Sharpe: rebalancing to a mix set earlier means "selling relative winners and buying relative losers" ('+SH+', p. 10). Every sale needs a buyer, so "It is impossible for all investors to follow traditional asset allocation policies" ('+SH+', p. 13). With no superior knowledge, only an investor "less concerned than the average investor about inferior returns in very bad or very good markets" should rebalance to a fixed mix ('+SH+', p. 15). That argues against Swensen\'s discipline as advice for everyone (this page\'s reading).\n'
 '- **Why one period proves little.** A fixed mix beats buy-and-hold when markets reverse and loses when they trend, so "the outcomes of empirical tests with past data can be highly period-dependent" ('+SH+', p. 16). Malkiel\'s 1996 to 2009 held two reversals. See [[rebalancing]].')
add(AA, 'Synthesis',
 'A fourth logic comes from Sharpe and uses no forecast: hold the asset classes in proportions that move with their total market values, shifted once for one\'s own tolerance of risk. In his example a mix of 80/20 set in February 1984 becomes 71.43/28.57 in October 1990 ('+SH+', p. 23). Unlike a fixed mix, it is a policy every investor could follow at once ('+SH+', p. 24). Rests on [[sharpe-adaptive-asset-allocation-policies-2010]], whose author co-founded an advice firm with a similar approach.')
sub(AA, "- Evidence on whether and how often to rebalance, beyond Malkiel's one period (1996 to 2009, no costs or taxes stated). Swensen describes the practice and shows no test.",
 "- Evidence on whether and how often to rebalance, beyond Malkiel's one period (1996 to 2009, no costs or taxes stated). Swensen describes the practice and shows no test; Sharpe gives the logic and no return comparison. See [[rebalancing]].")

# ---- new page: rebalancing
newpage('concepts/rebalancing.md', '''---
type: concept
title: Rebalancing
aliases: ["rebalance", "portfolio rebalancing", "constant-mix strategy", "fixed-mix policy", "adaptive asset allocation"]
tags: [asset-allocation, portfolio, passive]
created: 2026-12-25
updated: 2026-12-25
---

# Rebalancing

Bringing a portfolio back to chosen weights after prices have moved it away from them. Sharpe's wording for the usual policy: "rebalancing a portfolio frequently to conform with a pre-specified set of asset proportional values" ('''+SH+''', p. 9). The wiki holds one tier 2 argument about who can and should do it, one practitioner's account, one figure for one period, and creators' advice. It holds no study that compares rebalancing rules over long histories.

## How it works

- **Drift.** A mix moves as prices move. One creator's illustration: 80% stocks and 20% bonds is "at 90% stocks" after "a brilliant year" ('''+TIL+''', 59:35). His figures are loose; see [[asset-allocation]].
- **What restoring the mix means.** It means "selling relative winners and buying relative losers" ('''+SH+''', p. 10).
- **Two ways to do it.** Sell some of what has grown and buy what lags, or send new contributions to the laggards; the creator prefers the second because it avoids selling and a possible tax bill ('''+TIL+''', 1:00:06–1:00:38).
- **Who does it.** By Sharpe's account multi-asset mutual funds rebalance, and most institutions let their mix drift ('''+SH+''', pp. 5 and 13). In March 2009 the large US pension fund CalPERS held 53.5% in equity against a target of 66% ('''+SH+''', p. 4).

## Evidence

- **One period.** Malkiel: 60% in a total US stock index fund and 40% in a broad bond index, from January 1996 to December 2009, returned 8¾% a year left alone, and rebalanced once a year "well over 1% point higher" ('''+MAL+''', 13:25–15:01). No costs or taxes are stated. Tier 3.
- **Why one period proves little.** A fixed mix beats buy-and-hold when markets reverse and loses when they trend, so "the outcomes of empirical tests with past data can be highly period-dependent" ('''+SH+''', p. 16).
- **How far the market's own mix moves.** From January 1976 to June 2009 US stocks averaged 60.7% of the value of US stocks plus bonds, ranging from 43.18% in February 2009 to 75.06% in March 2000 ('''+SH+''', pp. 18–19).
- **What institutions did after a crash.** Swensen, from memory: after October 1987 institutions sold shares for bonds and took six years to bring their share holdings back ('''+SWE+''', 36:05, 36:38). He names no study.

## Criticisms and limits

- **Not everyone can do it.** Every sale needs a buyer, so "It is impossible for all investors to follow traditional asset allocation policies" ('''+SH+''', p. 13). Sharpe's answer to how many can: "The answer might well be relatively few." ('''+SH+''', p. 13).
- **Who should.** With no superior knowledge, only an investor "less concerned than the average investor about inferior returns in very bad or very good markets" ('''+SH+''', p. 15). Someone who believes markets overshoot and reverse has a second reason ('''+SH+''', p. 17).
- **An alternative that needs no forecast.** Sharpe scales each weight by the change in its asset class's total market value: 80/20 set in February 1984 becomes 71.43/28.57 in October 1990 ('''+SH+''', p. 23). Of such policies he says "it is possible for all investors to follow such strategies" ('''+SH+''', p. 24), and of his own: "No claim is made that it is the best possible approach." ('''+SH+''', p. 22).
- **The author's stake.** Sharpe discloses that he co-founded an investment advice firm with a similar philosophy ('''+SH+''', p. 21). The paper gives no returns, costs or taxes and covers the United States and two asset classes only.
- **In retirement.** Lowering risk a little each year gave higher failure rates than a constant mix in one model of withdrawals, because it "tends to lock-in these poor returns" ('''+SSW+''', p. 17). See [[retirement-withdrawal-rates]].
- **Tax.** The creators' tax argument against selling winners is British and American. For Swiss federal income tax, gains on private assets are tax-free unless the trading counts as a business; see [[professional-securities-trading-switzerland]]. Selling still costs spread, commission and possibly transfer duty; see [[trading-costs]].

## In practice

The sources agree on steering new money to what lags, which needs no sale. They disagree on whether the original mix should be restored by selling: Swensen and Malkiel say yes, Sharpe says only for investors who differ from the average in how they bear extreme markets, and a script falsely attributed to Buffett says no. See [[asset-allocation]] for that script and why it settles nothing.

## Gaps

- A study that compares rebalancing rules (by calendar, by threshold, none) over long histories and several countries, after costs.
- The published version of Sharpe's paper and any reply to it.
- What rebalancing costs a Swiss resident in a worked example.

## Related

- [[asset-allocation]]
- [[retirement-withdrawal-rates]]
- [[index-funds]]
- [[trading-costs]]
- [[investor-behaviour]]
''')

# ---- new page: retirement withdrawal rates
newpage('concepts/retirement-withdrawal-rates.md', '''---
type: concept
title: Retirement withdrawal rates
aliases: ["4% rule", "four percent rule", "safe withdrawal rate", "decumulation", "sequence of returns risk", "drawing down savings"]
tags: [retirement, asset-allocation, planning]
created: 2026-12-25
updated: 2026-12-25
---

# Retirement withdrawal rates

How much a retiree can spend each year from invested savings without running out. The best-known answer is the 4% rule: spend a fixed real 4% of initial wealth each year for 30 years from a rebalanced mix of 60% shares and 40% bonds ('''+SSW+''', p. 2). The wiki holds one tier 2 critique of that rule and one sentence from an interview. Both are American; neither covers Swiss pensions.

## How it works

- **Where the rule comes from.** Bengen in 1994 kept spending constant after inflation and the mix rebalanced once a year, ran the plan through past returns, and looked for the highest withdrawal rate that survived every historical period ('''+SSW+''', p. 3).
- **The historical success rates.** A study of 1998 reported that a 4% withdrawal over 30 years had succeeded in 95% of past periods with half in stocks and half in bonds, and in 98% with 75% in stocks ('''+SSW+''', p. 4). The wiki has these figures at second hand.
- **Who repeats it.** AARP, the president of the American Association of Individual Investors and columnists in the financial press recommend 4% or a little less ('''+SSW+''', p. 6).

## Evidence

One model, by Scott, Sharpe and Watson. Its inputs: a riskless real return of 2% and a market portfolio with a real return of 6% and a standard deviation of 12% ('''+SSW+''', p. 8).

- **The riskless benchmark.** Riskless bonds alone support 4.46% a year for 30 years with no failure ('''+SSW+''', p. 8).
- **What the rule risks.** Drawing 4% from a portfolio with 60% in equity fails in 5.7% of scenarios ('''+SSW+''', p. 10).
- **What the rule wastes.** Of each $100 of savings, $18.80 pays for surpluses that are never spent and $2.50 is overpaid for the spending actually received ('''+SSW+''', p. 16). The authors' objection is to the design: fixed spending from a volatile portfolio.
- **The order of returns matters.** One simulated retiree got nothing in year 30 although the market gained 6.92% a year over the thirty years ('''+SSW+''', p. 12). Poor returns early, while withdrawals continue, are not made up later.
- **Lowering risk with age.** It gives higher failure rates than a constant mix, because it "tends to lock-in these poor returns" ('''+SSW+''', p. 17).

> [!warning] Conflict
> An interview with Jeremy Siegel says, from simulations it does not show, that running out of money is less likely with 75% in shares than with 60% ('''+SIE+''', 21:54–22:25). In the model above the mix with 75% fails more often at every withdrawal rate in its table ('''+SSW+''', p. 10; this page's reading of the table), while the historical study the paper cites found the opposite ('''+SSW+''', p. 4). The paper is the stronger source, tier 2 with its method stated. Its result depends on its assumed returns, and its 75% case is the market portfolio bought partly with borrowed money. Not settled.

## Criticisms and limits

- **A model, not history.** One set of assumed returns, no fees, no tax, no mortality, and no rule for replacing the 4% rule. Money left at the end is counted as pure waste, which ignores a longer life, care costs and heirs (this page's reading).
- **The authors' stake.** Two of the authors worked at an investment advice firm that the third founded, and the paper faults the advice of large competitors ('''+SSW+''', p. 1). It is a draft.
- **Country.** United States throughout. Nothing bears on Switzerland, where part of retirement income comes as pensions from the first and second pillar; see [[funded-pensions]].
- **The other side of time in the market.** The argument that a fall is not a loss until it is sold does not cover a retiree who sells every year (this page's reading). See [[time-in-the-market]].

## In practice

The wiki records the rule and its critique. It does not hold what the owner would need to apply either: Swiss pension payouts, tax on withdrawals, and returns in francs.

## Gaps

- Bengen's study and the 1998 study, read first-hand, and a test on data outside the United States.
- The published version of the Scott, Sharpe and Watson paper.
- How Swiss second-pillar and pillar 3a payouts change the question. See [[swiss-pillar-3a]].
- What the authors would do instead; the paper points to spending that varies with the portfolio and does not specify it.

## Related

- [[asset-allocation]]
- [[rebalancing]]
- [[time-in-the-market]]
- [[funded-pensions]]
- [[long-run-asset-returns]]
''')

# ---- time in the market
add(TM, "The long run in writing: Buffett's letter for 2014",
 '- **Two more letters.** For 2012 he calls it "a terrible mistake to try to dance in and out" of shares on forecasts: "The risks of being out of the game are huge compared to the risks of being in it." ('+B12+', p. 5). For 2018 he gives one long example: $114.75 put into a no-fee S&P 500 index fund on 11 March 1942, with dividends reinvested, would have been $606,811 before tax on 31 January 2019, which he gives as 11.8% a year ('+B18+', p. 12). It is one start date he chose, in US dollars, with no tax and no adjustment for inflation. In the same letter he says he has "no idea as to how stocks will behave next week or next year" ('+B18+', p. 5).')
add(TM, 'Criticisms and limits',
 '- **Drawing money out changes the argument.** A fall is not a loss until it is sold, the creators say; a retiree who sells every year does sell in the fall. In one model of a retiree spending a fixed 4%, one simulated path ended with nothing in year 30 although the market gained 6.92% a year over the thirty years ('+SSW+', p. 12). See [[retirement-withdrawal-rates]].\n'
 '- **Only holding can be done by everyone.** Sharpe points out that strategies of selling what rose and buying what fell need someone to take the other side; only buy-and-hold strategies could be followed by all investors at once ('+SH+', p. 14).', stop_at_sub=False)

# ---- index funds: a number on fees
add('concepts/index-funds.md', 'Costs',
 '**What 1% a year did over 77 years.** Buffett\'s example in his letter for 2018: a tax-free institution paying 1% of assets a year to managers and consultants would have had its gain from 1942 to 2019 "cut in half", $2.65 billion against $5.3 billion for each $1 million invested in the index ('+B18+', pp. 12–13). The letter uses the index fund as a yardstick and does not tell anyone to buy one.')

# ---- long-run returns and the Sharpe ratio: what the lecture adds
add('concepts/long-run-asset-returns.md', 'Other return figures in this wiki',
 'A lecture adds two second-hand figures. Citing Siegel, Shiller gives US shares 6.8% a year after inflation from 1871 to 2006 and short-term government debt 2.8%, and says "the difference is 4% a year" ('+SD+', 18:44, 19:14). Citing Dimson, Marsh and Staunton, he says that over much of the twentieth century "all of the countries had an equity premium", from 3% in Belgium to 6% in Sweden ('+SD+', 20:19, 20:54). Neither book is in the wiki; he states the 6.8% once as 6.5%, and his slides are not captured. He treats shares as the asset that beat all others and never mentions housing, which the sixteen-country study above ranks level with or above shares; that study is the stronger source.')
add('concepts/sharpe-ratio.md', 'How it works',
 '- **In a lecture.** Shiller defines it as "the average return on the portfolio minus the risk-free rate, divided by the standard deviation of the portfolio" ('+SD+', 1:15:32), and gives its use: to check a manager who advertises high returns that were earned by borrowing ('+SD+', 1:16:06).')
finish()
