import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
BV = L('swiss-occupational-pensions-act-bvg-2025', 'BVG')
BV2 = L('swiss-occupational-pensions-ordinance-bvv2-2026', 'BVV 2')
EN = L('estv-pillar-3a-maximum-deductions-2026-2027', 'ESTV pillar 3a notices')
SOB = L('strahilevitz-odean-barber-once-burned-twice-shy-2011', 'Strahilevitz, Odean and Barber 2011')
CL = L('barber-odean-too-many-cooks-2000', 'Barber and Odean 2000 (clubs)')
M14 = L('asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014', 'Asness et al. 2014')
V15 = L('asness-frazzini-israel-moskowitz-fact-fiction-value-2015', 'Asness et al. 2015')
M14T = T('asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014', 'Asness et al. 2014')
V15T = T('asness-frazzini-israel-moskowitz-fact-fiction-value-2015', 'Asness et al. 2015')
BTV = L('brooks-tsuji-villalon-superstar-investors-2019', 'Brooks, Tsuji and Villalon 2019')
BHO = L('barber-huang-odean-which-factors-matter-2016', 'Barber, Huang and Odean 2016')
HV = L('harvey-risks-of-historical-backtests', 'Harvey backtests talk 2015')
HOP = L('hurst-ooi-pedersen-century-of-trend-following-2017', 'Hurst, Ooi and Pedersen 2017')
P3='concepts/swiss-pillar-3a.md'; FP='concepts/funded-pensions.md'; TA='concepts/tax-advantaged-accounts.md'; HO='concepts/housing-as-an-investment.md'
IB='concepts/investor-behaviour.md'; ME='concepts/market-efficiency-and-return-predictability.md'; VI='concepts/value-investing.md'; TF='concepts/trend-following-and-breakouts.md'
SI='concepts/systematic-investing.md'; SD='concepts/strategy-decay.md'

# ---------------- pillar 3a ceiling, settled
sub(P3, 'without labelling which is the upper limit amount. If it is 90,720 francs, the ceilings are 7,257.60 francs for a person with a pension fund and 36,288 francs for a person without one (this page\'s arithmetic on this page\'s reading). The tax administration publishes the amounts each year; that publication is not yet captured, so the figures stay a reading until it is.',
 'without labelling which is the upper limit amount. The act settles it: the coordinated salary runs from 26,460 up to and including 90,720 francs, in force since 1 January 2025, and other articles call the top of that range the upper limit amount ('+BV+', paras. 39, 42 and 750). Eight and forty per cent of 90,720 francs are 7,257.60 and 36,288 francs (this page\'s arithmetic).\n\n'
 'The tax administration\'s own notices confirm the result. Its notice of 17 November 2025 says the deduction stays unchanged for tax year 2026 and that the maximum deductions are also the limits for paying in ('+EN+', para. 10). Its notice of 5 October 2026 gives the amounts: "Der maximal erlaubte Steuerabzug im Rahmen der gebundenen Selbstvorsorge (Säule 3a) beträgt neu 7373 Franken (heute 7258 Franken)" (in English: the maximum permitted tax deduction within tied self-provision (pillar 3a) is now 7,373 francs (today 7,258 francs)) for people who have a second pillar, and 36,864 francs, today 36,288, for people without one, from 1 January 2027 ('+EN+', para. 21).\n\n'
 '| Tax year | With a pension fund | Without one | Source |\n|---|---|---|---|\n'
 '| 2026 | 7,258 francs | 36,288 francs | '+T('estv-pillar-3a-maximum-deductions-2026-2027','ESTV pillar 3a notices')+', paras. 10 and 21 |\n'
 '| 2027 | 7,373 francs | 36,864 francs | '+T('estv-pillar-3a-maximum-deductions-2026-2027','ESTV pillar 3a notices')+', para. 21 |\n\n'
 'For a person without a pension fund the amount is a cap on the percentage rule above and not an allowance.')
sub(P3, '- **What sits in other laws.** The upper limit amount, the reference age in years and the cash-payment cases are in the occupational pensions act and the vested benefits act, neither of which is read.',
 '- **What sits in other laws.** The occupational pensions act is now read in part: it gives the upper limit amount, names 65 as the reference age where it sets the conversion rate, and leaves the deduction for tied self-provision to the Federal Council with the cantons ('+BV+', paras. 42, 92 and 764). The cash-payment cases are in the vested benefits act, which is not read.')

# ---------------- funded pensions: the second pillar from the act
add(FP, 'Switzerland',
 '**The occupational pensions act (*BVG*), read in part on 25 December 2026, in its version of 1 January 2025** (tier 1; a version dated 1 January 2027 is listed and unread). It sets minimums, and a pension fund may go beyond most of them.\n\n'
 '- **Who is insured.** Employees past their 17th year who earn more than 22,680 francs a year from one employer ('+BV+', para. 15).\n'
 '- **On what salary.** The coordinated salary is the part of the yearly salary from 26,460 up to and including 90,720 francs ('+BV+', paras. 39 and 42). The insurable salary overall is limited to ten times the upper amount ('+BV+', para. 750).\n'
 '- **Who pays.** The employer contributes at least as much as all its employees together ('+BV+', para. 652).\n'
 '- **From savings to pension.** The minimum conversion rate is 6.8 per cent at the reference age of 65 ('+BV+', para. 92): each 100,000 francs of minimum old-age assets gives a pension of 6,800 francs a year (this page\'s arithmetic). Benefits can be drawn from the completed 63rd year and deferred until the 70th ('+BV+', para. 79).\n'
 '- **Pension or capital.** There is a right to a quarter of the old-age assets as a lump sum, and a fund\'s rules may allow a lump sum in place of the whole pension ('+BV+', paras. 271 and 273).\n'
 '- **If the fund fails.** The Security Fund covers benefits above the statutory ones only up to a salary of one and a half times the upper limit amount ('+BV+', para. 503).\n\n'
 'Left to the Federal Council and not in the act: the minimum interest rate and the pillar 3a deduction. Not read: the vested benefits act, which governs what happens to the money when a job ends.')
add(TA, 'Gaps', '- Two of the items above are now filled from the occupational pensions act, read in part: the reference age is 65 where the act sets the conversion rate ('+BV+', para. 92), and the employer pays at least as much as all its employees together ('+BV+', para. 652). The pillar 3a ceilings in francs for 2026 and 2027 are on [[swiss-pillar-3a]], from the tax administration\'s notices.')
sub(HO, '- **Pension money for a home.** Pillar 3a savings may be drawn early, every five years, for a home for own use or to repay mortgage loans',
 '- **Second-pillar money for a home.** The occupational pensions act allows a withdrawal for a home up to the vested benefit until the age of 50, and afterwards at most the vested benefit at 50 or half the current one ('+BV+', para. 199). The withdrawal is taxed as a lump-sum benefit from pension provision ('+BV+', para. 769). The act sets minimums; a fund\'s own rules and the Code of Obligations, which is not read, may govern the part above them.\n- **Pension money for a home.** Pillar 3a savings may be drawn early, every five years, for a home for own use or to repay mortgage loans')

# ---------------- two more studies of the same households
add_sub(IB, 'Evidence', 'Buying back, averaging down and investment clubs',
 'Two more papers from the group behind the household studies above (tier 2). Both use the same discount-broker records, the first with a second broker\'s, so they deepen that voice and do not add an independent one.\n\n'
 '- **Buying back what was sold at a gain.** In taxable accounts, shares sold at a gain were bought back at 2.28 times the rate of shares sold at a loss at a US discount broker from 1992 to 1996, and 1.36 times at a US retail broker from 1998 to June 1999 ('+SOB+', pp. 6–8). Shares that had risen since the sale were bought back at about half the rate of shares that had fallen ('+SOB+', pp. 8–9).\n'
 '- **Averaging down.** On days when they bought, investors at the discount broker added to 8.28% of the shares they held at a loss against 5.55% of those held at a gain, 1991 to 1996 ('+SOB+', p. 15).\n'
 '- **New shares are chased.** For shares not owned in the past year the same investors bought after rises: "In general, investors chase performance rather than bet on mean reversion." ('+SOB+', p. 16).\n'
 '- **Did it cost them?** The paper tests returns for one case only, shares sold at a gain and bought back cheaper, and finds a shortfall of about seven points a year on one model and none that can be told from zero on another, before costs ('+SOB+', p. 14). The authors propose regret and pride as the cause and do not show it.\n'
 '- **Clubs did no better than individuals.** From February 1991 to January 1997 the average of 166 US investment clubs earned 17.0% a year before costs and 14.1% after, against 17.8% for an index fund of large US companies and 16.4% after costs for the same broker\'s average individual ('+CL+', p. 5). After costs 39.8% of the clubs beat the index, against the 60% that a survey by the clubs\' association had claimed ('+CL+', p. 7). The average club turned over more than 65% of its portfolio a year, and a round trip cost about 7% in commission and 1% in spread ('+CL+', pp. 2–3).\n\n'
 'Adding to one falling share is not the regular investing described on [[dollar-cost-averaging]]. The clubs\' commissions are those of a 1990s US broker and far above today\'s; the 166 accounts are a small sample, and the article does not say it was refereed.')

# ---------------- factor premia: new page
newpage('concepts/factor-premia.md', '''---
type: concept
title: Factor premia
aliases: ["factors", "factor investing", "style premia", "smart beta", "value factor", "momentum factor", "size factor", "quality factor"]
tags: [quant, systematic, value, momentum, evidence]
created: 2026-12-25
updated: 2026-12-25
---

# Factor premia

A factor premium is the average return of a portfolio that buys shares with some measurable trait and sells short shares with the opposite trait: cheap against dear (value), recent winners against recent losers (momentum), small against large (size), profitable and stable against the rest (quality). This page gives the sizes the wiki's sources report, almost all for US shares before costs, and what limits them. Whether a premium is pay for risk or a mistake by investors is on [[market-efficiency-and-return-predictability]].

Most of the figures come from two journal articles by principals of the asset manager AQR (tier 2 for their own calculations on a public data library; what they say about costs, taxes and other countries is second-hand and mostly their own unpublished work). The firm sells funds built on these factors, and the articles are written as replies to critics.

## How it works

- **How a factor is built.** Shares are sorted by the trait, and the factor's return is the return of the top group minus that of the bottom group. Half the weight in the standard series sits in small companies.
- **Momentum is not trend following.** Momentum ranks shares against each other over the same months; trend following looks at one market's own price change. "Momentum is sometimes confused with trend following—though related, they are not the same." ('''+M14+''', p. 16). The trend rule is on [[trend-following-and-breakouts]].

## Evidence

### Sizes in US shares, before costs

| Factor | Period | Return a year | Source |
|---|---|---|---|
| Momentum | 1927 to 2013 | 8.3%, Sharpe ratio 0.50 | '''+M14T+''', p. 3 |
| Value | 1927 to 2013 | 4.7% | '''+M14T+''', p. 3 |
| Size | 1927 to 2013 | 2.9% | '''+M14T+''', p. 3 |
| Momentum | 1991 to 2013, after the first papers on it | 6.3%, Sharpe ratio 0.36, below the market's 0.54 | '''+M14T+''', p. 3 |
| Value, small companies, adjusted for the market | July 1926 to July 2014 | 5.5% (t 4.07) | '''+V15T+''', p. 13 |
| Value, large companies, adjusted for the market | July 1926 to July 2014 | 1.7% (t 1.16) | '''+V15T+''', p. 13 |
| Value, all | 1926 to 1962 | 1.3% (t 0.63) | '''+V15T+''', p. 13 |

- **Where the premium sits.** Momentum earned 6.8% a year among large US companies and 9.8% among small ones from 1927 to 2013, while value among large companies earned 0.7% a year from 1991 to 2013 ('''+M14+''', p. 6). Large-company value was significant only from 1963 to 1981, at 6.0% a year, against 1.7% from 1982 to July 2014 ('''+V15+''', p. 13).
- **Long side and short side.** Adjusted for the market, the long side supplied 51.8% of the US momentum return from 1927 to 2013 ('''+M14+''', p. 5), which matters to an investor who cannot sell short.
- **Which measure of cheapness.** From 1951 to 2014 earnings against price earned 5.3% a year in US shares, book value against price 3.6% and dividend yield 1.8% ('''+V15+''', p. 11).

### Crashes

Over 1927 to 2013 the worst drawdown was −77% for US momentum, −43% for value and −30% for a mix of 60% value and 40% momentum ('''+M14+''', p. 13). The authors name spring 2009 and 1932 as momentum's worst episodes.

### Mixing factors

From 1963 to 2014 the Sharpe ratio of US value was 0.46 alone, 0.79 mixed 60/40 with momentum and 0.84 in thirds with momentum and profitability, before costs ('''+V15+''', p. 7). Against a five-factor model value added nothing from July 1963 to December 2013 (−0.48% a year), and added 4.87% a year only once momentum was in the model and the firm's own version of the value factor was used ('''+V15+''', p. 9).

### What else the wiki holds

- **A famous record described by factors.** Berkshire Hathaway's return for 1977 to 2016 loads on quality, low risk and value; see [[berkshire-hathaway]] ('''+BTV+''', p. 5).
- **Fund buyers pay for them as if they were skill.** Flows into US funds rewarded returns that came from size, value and momentum almost as much as alpha ('''+BHO+''', p. 26); see [[index-funds]].
- **The count of published factors.** Harvey finds over half of 316 insignificant once the number of tests is allowed for ('''+HV+''', 38:31); see [[backtesting-pitfalls]].
- **A trend rule across futures,** a different thing from momentum in shares, with assumed costs ('''+HOP+''', p. 4); see [[trend-following-and-breakouts]].

## Criticisms and limits

- **Before costs and taxes.** Every figure above is a paper portfolio that buys and sells short without cost. On trading costs the momentum article gives no figure, only a working paper by three of its authors that "uses trades from a large institutional investor (AQR Capital)" from 1998 to 2013 ('''+M14+''', p. 8).
- **Long and short.** A private investor's fund that only buys captures part of this, and the sources give no long-only fund results.
- **Many tests.** The value factor's t-statistic over the whole period, 2.81 by the reader's note on the source page, misses the hurdle of three that Harvey proposes; small-company value passes it. The articles make no allowance for the number of factors tried.
- **Interested authors.** The cost evidence is the firm's own trades, the rescue of value in the factor model depends on the firm's own value factor, and the critics answered are rival fund companies.
- **One country, ending in 2013 and 2014.** Other countries appear only second-hand. Nothing on Switzerland, and nothing on the decade since.
- **Weak for long stretches.** Value earned little from 1926 to 1962 and among large companies since 1982; momentum's Sharpe ratio after 1991 was below the market's.

## In practice

The wiki records no fund, no rule set and no cost for holding a factor. A strategy page built on a factor would need its after-cost, long-only form tested first; see [[backtesting-pitfalls]] and [[trading-costs]].

## Synthesis

On the sources read here: momentum and small-company value are the two premia with long records and high significance before costs, and both are weakest exactly where a private investor would most easily use them, among large companies and on the long side alone. Rests on [[asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014]] and [[asness-frazzini-israel-moskowitz-fact-fiction-value-2015]], whose authors sell these strategies, with [[harvey-risks-of-historical-backtests]] for the hurdle.

## Gaps

- After-cost and after-tax returns, and the results of long-only factor funds.
- Evidence outside the United States, for Swiss shares, and after 2014.
- Independent sources: the long-run yearbook by Dimson, Marsh and Staunton, Fama and French's own papers, and a critic's account.
- The size and quality factors, on which the wiki holds almost nothing first-hand.

## Related

- [[market-efficiency-and-return-predictability]]
- [[value-investing]]
- [[trend-following-and-breakouts]]
- [[systematic-investing]]
- [[strategy-decay]]
- [[backtesting-pitfalls]]
- [[index-funds]]
''')

# ---------------- efficiency page: sizes and two conflicts
sub(ME, 'Neither foothold comes with a number here, and both readings of it, risk and mispricing, remain open.',
 'Sizes for both are now on [[factor-premia]] and [[trend-following-and-breakouts]], before costs and from authors who sell the strategies; both readings of it, risk and mispricing, remain open.')
add(ME, 'Evidence',
 '> [!warning] Conflict\n> Two statements above are contradicted by figures in later articles. The survey says the size premium has largely disappeared in more recent data; an article of 2014 computes 3.3% a year for US shares from 1991 to 2013, with a Sharpe ratio of 0.29 ('+M14+', p. 3). Fama says the value pattern was found in data back to 1927 with similar results; an article of 2015 computes 1.3% a year for the US value factor from 1926 to 1962, with a t-statistic of 0.63 ('+V15+', p. 13). On the numbers the articles are the stronger sources, since they print them and the survey and the lecture do not. Their authors are principals of a firm that sells factor funds, though the weak early value result cuts against their interest. The statements may also differ in what they measure: a premium can be positive and still too uncertain to tell from zero.',
 stop_at_sub=True)
add(VI, 'Criticisms and limits', '- **Cheapness alone has been weak among large companies.** For large US companies the value premium adjusted for the market was 1.7% a year from July 1926 to July 2014 and cannot be told from zero, against 5.5% among small ones ('+V15+', p. 13). This concerns a mechanical sort on price ratios and not the judgment of a business that Buffett describes. See [[factor-premia]].')
sub(TF, 'aliases: ["trend following", "breakout trading", "momentum trading"]', 'aliases: ["trend following", "breakout trading", "momentum trading", "time-series momentum"]')
add(TF, 'How it works', '- **Not the same as momentum in the academic sense.** Momentum ranks shares against each other; trend following looks at a market\'s own price change ('+M14+', p. 16). The sizes of the momentum premium are on [[factor-premia]].', stop_at_sub=True)
sub(SI, 'Nothing has been ingested on factors or on measured returns to a trend or value rule.', 'Since 25 December 2026 the wiki holds measured returns for factors and for one trend rule, on [[factor-premia]] and [[trend-following-and-breakouts]]: all before or with assumed costs, and all from one asset manager\'s researchers.')
sub(SI, '- **Nothing here can be reproduced.** No source on this page states a strategy exactly together with its results.', '- **Little here can be reproduced.** No source on this page states a strategy exactly together with its results; the factor and trend papers on [[factor-premia]] and [[trend-following-and-breakouts]] do, on public data in the first case.')
add(SD, 'Evidence', '- **Before and after publication, for two factors.** US momentum earned 8.3% a year from 1927 to 2013 and 6.3% from 1991 to 2013, after the first papers on it ('+M14+', p. 3). Large-company value earned 6.0% a year from 1963 to 1981, when the first studies were written, and 1.7% from 1982 to July 2014 ('+V15+', p. 13). The picture is mixed and the authors sell both; see [[factor-premia]].')
after('index.md', '- [[market-efficiency-and-return-predictability]]:', '- [[factor-premia]]: Sizes of the value, momentum and size premia in US shares before costs, where they sit, their crashes, and why the figures come from interested authors.')
finish()
