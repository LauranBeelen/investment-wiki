import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
KW = L('frbsf-krainer-wei-house-prices-fundamental-value-2004', 'Krainer and Wei 2004')
JL = L('frbsf-jurgilas-lansing-housing-bubbles-homeownership-returns-2012', 'Jurgilas and Lansing 2012')
WI = L('frbsf-williams-bubbles-tomorrow-yesterday-2013', 'Williams 2013')
IE = L('frbsf-inflation-expectations-anchored-2026', 'FRBSF inflation expectations letter 2026')
RE = L('yale-shiller-real-estate-2011', 'Shiller real estate lecture 2011')
DA = L('dalio-how-the-economic-machine-works', 'Dalio economic machine 2013')
CM = L('aqr-capital-market-assumptions-2026', 'AQR assumptions 2026')
ST = L('sharpe-indexed-investing-prosaic-way', 'Sharpe indexed investing talk')
SPb = L('sharpe-parable-of-the-money-managers-1976', 'Sharpe parable 1976')
HV = L('harvey-risks-of-historical-backtests', 'Harvey backtests talk 2015')
NC = L('nobel-2022-financial-intermediation-background', 'Nobel committee 2022')
BK = L('bernanke-nobel-lecture-2022', 'Bernanke lecture 2022')
HO='concepts/housing-as-an-investment.md'; MB='concepts/market-bubbles.md'; IB='concepts/investor-behaviour.md'; ME='concepts/market-efficiency-and-return-predictability.md'
IC='concepts/inflation-and-cash.md'; BO='concepts/bonds.md'; LR='concepts/long-run-asset-returns.md'; PE='indicators/s-and-p-500-pe-ratio.md'
GD='concepts/global-diversification.md'; IF='concepts/index-funds.md'; III='concepts/investment-industry-incentives.md'; LEV='concepts/leverage.md'

# ---- housing
add(HO, 'How it works',
 '- **How the long mortgage works, from a lecture.** A level payment is set so that the present value of the payments equals the loan: on a 10-year loan at 5% it is $10.61 a month per $1,000, with $407.61 still owed after six and a half years ('+RE+', 39:20–39:59, 42:40). Early payments are mostly interest, which is the mechanism behind the forced saving that sources credit to owning. Shiller says the long fixed-rate mortgage is the main kind only in the United States and Denmark ('+RE+', 43:46, 45:49, 46:24), which bears on any rule of thumb built on an American 30-year loan.\n'
 '- **The loan\'s term matters as well as its size.** Before the Depression a US home loan ran two to five years for about half the price and ended in one large payment. In the 1930s, with home prices down by more than half in many cases, banks refused renewal and owners lost the house and the down payment ('+RE+', 29:42–31:46). See [[leverage]].\n'
 '- **Property through a fund.** By Shiller\'s account most US commercial property is owned by partnerships open only to wealthy investors, and Congress created the real estate investment trust (REIT) in 1960 to give small investors the same access. He gives its tests from memory as 75% of assets and of income in real estate and 95% of income paid out ('+RE+', 14:35–15:37, 22:11, 24:23–24:56). American law as told in 2011; the thresholds are not checked against the law.')
add_sub(HO, 'Evidence', 'Price to rent',
 'Two letters by Federal Reserve Bank of San Francisco staff and one by its president (tier 2, review and argument; figures are American).\n\n'
 '- **The idea.** A house\'s fundamental value is the present value of the housing services it gives, approximated by its rent, as a share\'s is that of its dividends ('+KW+', para. 15). The ratio of price to rent can rise only if rents are expected to grow faster, if buyers accept lower future returns, or both ('+KW+', para. 17).\n'
 '- **What moved with it.** In US quarterly data from the end of 1982 to early 2003, most of the movement in the ratio went with returns over the following 15 quarters and not with rent growth ('+KW+', paras. 21–23). For US houses the ratio is uncorrelated with later rent growth ('+WI+', para. 16).\n'
 '- **Readings.** In a letter of 1 October 2004 the US ratio stood 18% above its long-run average ('+KW+', para. 16). It peaked in early 2006 and fell back to its level before the boom, with real house prices down nearly 40% from 2006 by June 2012 ('+JL+', paras. 33–34).\n'
 '- **What buyers expected.** Buyers who rationally accepted lower returns would expect low returns after a run-up; buyers in a bubble expect high ones, because they extrapolate ('+JL+', para. 18). In surveys the letter reports, homebuyers in four US metropolitan areas in 2002 and 2003 expected prices to rise 12 to 16% a year for ten years ('+JL+', paras. 20–21).\n\n'
 'The letter of 2004 judged that bubbles "do not appear to be empirically important" for the national ratio and expected any return to the average to come "through slower house price appreciation" ('+KW+', paras. 24 and 28). The reading of 18% came more than a year before the peak. The conflict note is on [[market-bubbles]]; the series is on [[house-price-to-rent-ratio]].')
sub(HO, '- **Not in any source:** the rates of any canton or commune, and present Swiss prices, rents and mortgage terms.', '- **Not in any source:** the rates of any canton or commune, a Swiss price-to-rent series, and present Swiss prices, rents and mortgage terms.')

newpage('indicators/house-price-to-rent-ratio.md', '''---
type: indicator
title: House price-to-rent ratio
aliases: ["price-to-rent ratio", "price-rent ratio", "price to rent"]
category: valuation
data_source:
series_id:
frequency: quarterly
tracked: false
tags: [housing, valuation, united-states]
created: 2026-12-25
updated: 2026-12-25
---

# House price-to-rent ratio

## Definition

An index of house prices divided by an index of rents: the housing counterpart of the price-dividend ratio of shares. In the letter that sets it out, the US ratio is OFHEO's repeat-sales house price index against the owner's equivalent rent index of the Bureau of Labor Statistics ('''+KW+''', para. 16). A later letter's chart credits Norges Bank and the Lincoln Institute for its data ('''+JL+''', para. 34).

## Readings quoted by sources

| As of | Country | Reading | Source |
|---|---|---|---|
| Letter of 1 October 2004 (data date not given) | United States | 18% above its long-run average | '''+T('frbsf-krainer-wei-house-prices-fundamental-value-2004', 'Krainer and Wei 2004')+''', para. 16 |
| Early 2006 | United States | The peak; up about 50% in the five years to 2006 | '''+T('frbsf-jurgilas-lansing-housing-bubbles-homeownership-returns-2012', 'Jurgilas and Lansing 2012')+''', para. 34; '''+T('frbsf-williams-bubbles-tomorrow-yesterday-2013', 'Williams 2013')+''', para. 14 |
| June 2012 | United States | Back at its level before the boom | '''+T('frbsf-jurgilas-lansing-housing-bubbles-homeownership-returns-2012', 'Jurgilas and Lansing 2012')+''', para. 34 |
| June 2012 | Norway | About 50% above its previous major peak | '''+T('frbsf-jurgilas-lansing-housing-bubbles-homeownership-returns-2012', 'Jurgilas and Lansing 2012')+''', para. 34 |

The wiki holds no reading after 2012 and none for Switzerland.

## Why it matters

A high ratio means buyers are paying more for each unit of rent. In US data from 1982 to 2003, most of the ratio's movement went with returns over the next 15 quarters and not with rent growth ('''+KW+''', paras. 21–23).

## How to read it

- **Three explanations for a rise.** Faster expected rent growth, lower returns accepted by buyers, or both ('''+KW+''', para. 17).
- **Asking buyers.** A later letter proposes telling a bubble from a rational boom by what buyers expect: high expected price rises after a run-up point to extrapolation ('''+JL+''', para. 18). In Norway the share of households expecting prices to keep rising went from 10% in 2008 to around 70% in 2011, with household debt around 210% of disposable income ('''+JL+''', paras. 34–36).

## Caveats

- **It did not time the peak.** The reading of 18% above average came more than a year before the US peak, and the authors who reported it saw no bubble ('''+KW+''', paras. 24 and 28).
- **Indices, not levels.** The series are indices, so the ratio has no natural level and is read against its own history. Home improvements raise the price index without raising the rent index (the source page's caveat).
- **Charts not captured.** The levels, Norway's peak year and the yearly survey figures are in charts that the captures do not hold.
- **Nothing on what followed in Norway,** and no Swiss or European series.

## Gaps

- A data source for a Swiss ratio and for the countries the owner might buy in.
- What happened to Norwegian prices after 2012.
- A study of the ratio and later returns across countries; the long-run housing data on [[long-run-asset-returns]] could supply one.

## Related

- [[housing-as-an-investment]]
- [[market-bubbles]]
- [[s-and-p-500-pe-ratio]]
- [[long-run-asset-returns]]
''')

# ---- market bubbles
add(MB, 'How it works', '- **A definition by borrowing.** Dalio defines a bubble by credit and not by price: when many people buy assets with borrowed money, "we call it a bubble" ('+DA+', 14:55). He dates long-term debt peaks to 1929 in the United States, 1989 in Japan and 2008, and gives all three one cause ('+DA+', 16:30). Tier 3, a model without data.')
add(MB, 'Historical episodes',
 '- **US housing, 2000s.** The price-rent ratio rose about 50% in the five years to 2006 ('+WI+', para. 14). Real house prices peaked in 2006 and had dropped nearly 40% by June 2012 ('+JL+', para. 33). Shiller, lecturing in 2011, says many mortgage securities rated AAA "ended up defaulting and losing money for their investors" ('+RE+', 1:02:50), and blames in part the government\'s instruction to the two mortgage agencies to lend more in low-income areas; he gives no figures ('+RE+', 1:00:10–1:00:41).\n'
 '- **Norway, 2012: expensive and not yet fallen.** As of June 2012 the price-rent ratio stood about 50% above its previous major peak, household debt was around 210% of disposable income, and the share of households expecting prices to keep rising had gone from 10% in 2008 to around 70% in 2011 ('+JL+', paras. 34–36). The letter makes no forecast and the wiki holds nothing on what followed.\n\n'
 '> [!warning] Conflict\n> Two letters from the same central bank read the same boom differently. In October 2004 the price-rent ratio was 18% above its long-run average, and the authors judged that bubbles "do not appear to be empirically important" for it ('+KW+', paras. 16 and 24). In 2012 their colleagues described the same years as a bubble that ended in a fall of nearly 40%. The later letter is the stronger source on what happened, because it has the outcome; the earlier one shows what the measure and careful staff said at the time. Together they are evidence for the claim on this page that a bubble is far easier to name afterwards.')
add(MB, 'Signs that sources name', 'On credit, a second central bank letter states it as a regularity: sustained rapid credit expansion together with booming asset prices is "almost always followed by periods of financial stress" ('+JL+', para. 40).')
add(MB, 'What the two laureates say',
 'A third voice from the same year takes Shiller\'s side. The president of the Federal Reserve Bank of San Francisco argues that standard models have failed to detect bubbles and that models in which investors extrapolate hold more promise. His evidence is that high prices against dividends have gone before low returns, while surveyed investors expected high ones at those times ('+WI+', paras. 23 and 38). He concedes that "Researchers have yet to coalesce around one preferred model." ('+WI+', para. 39). The letter defines no bubble and runs no test of its own.')
sub(MB, 'Everything here concerns the US market, with Japan as the one foreign case.', 'Everything here concerns the US market, with Japan and, for housing in 2012, Norway as the foreign cases.')

# ---- investor behaviour and market efficiency
add(IB, 'Looking in the rear-view mirror',
 '- **Surveys, at second hand.** Two central bank letters report surveys that fit the picture. Gallup\'s index of investor optimism, 1996 to 2013, was highest in early 2000 and lowest in early 2009: "People tend to extrapolate future stock price movements from recent stock price performance." ('+WI+', paras. 29–30). Investors "tend to expect high future returns when the price-to-dividend ratio is high" ('+WI+', para. 23). Homebuyers in four US areas in 2002 and 2003 expected prices to rise 12 to 16% a year for ten years ('+JL+', paras. 20–21). These are stated expectations and not trades, and the letters report the surveys without the wiki having read them.')
add_sub(ME, 'Evidence', 'Valuation, later returns and what investors expected',
 '- **The ratio does not forecast the payout.** For US shares "the price-to-dividend ratio is uncorrelated with future real dividend growth" ('+WI+', para. 16).\n'
 '- **It goes before low returns.** "a high price-to-dividend ratio today predicts relatively low average future stock returns", stated without a size or a horizon ('+WI+', para. 38).\n'
 '- **Investors expected the opposite.** Surveyed investors expected high returns when the ratio was high ('+WI+', para. 23). That fits poorly with the reading that a high price reflects a low return knowingly accepted, and well with extrapolation; the letter is one side of the dispute and both readings remain open.\n'
 '- **A third reading: luck.** Harvey adds that many published patterns are neither risk nor mispricing but chance findings among many tests; on his raised hurdle the long-standing, very significant factors hold up and newer ones mostly do not ('+HV+', 1:09:07–1:09:39). See [[backtesting-pitfalls]].\n'
 '- **Indexing needs the others.** Sharpe, arguing for index funds, grants that not everyone can index: active managers\' research keeps prices near value and lets indexed investors "catch a free ride without paying the costs" ('+ST+', para. 50).')

# ---- inflation and cash
sub(IC, 'The Federal Reserve\'s own stated goal is 2% (unsourced), so the range as quoted looks wrong. Check it against the Federal Reserve\'s statement before any page repeats it',
 'A letter by Federal Reserve Bank staff gives the target as 2% for inflation in the price index of personal consumption expenditures, and says that inflation in the consumer price index runs on average 0.3 percentage point a year higher ('+IE+', paras. 12 and 14). So the range as quoted is wrong for the target. The flag was raised on his page')
sub(IC, 'All three are creators, and neither central bank\'s own statement has been read.', 'The Bank of England\'s own statement has not been read.')
add(IC, 'How it works',
 '- **What markets expect.** Breakeven inflation is expected inflation "derived from the difference in interest rates between regular Treasury bonds and Treasury Inflation-Protected Securities (TIPS)" ('+IE+', para. 12). Expectations count as well anchored when the long-run figure does not respond to surprises in monetary policy; on data from 1999 to June 2026 the authors conclude that "recent U.S. market-based inflation expectations are likely to be well anchored" ('+IE+', paras. 8, 16 and 29). They are staff of the central bank whose credibility is being measured, and the letter gives no level of expected inflation.\n'
 '- **Money and credit.** Dalio\'s model has prices follow total spending, which is money plus credit ('+DA+', 12:10), and asserts that printing money will not raise inflation "if it offsets falling credit" ('+DA+', 26:56). No tier 2 source in the wiki tests that claim. It qualifies the creators\' line that printing money causes inflation.')
add(IC, 'What cash was said to earn', '- **A manager\'s estimate.** As of 31 December 2025 an asset manager expects cash to earn, after inflation over 5 to 10 years, 1.3% a year in dollars, 0.5% in euros and −0.4% in yen ('+CM+', pp. 10 and 15). It gives no figure for francs.')

# ---- bonds
add(BO, 'Yields quoted', 'An asset manager\'s estimate as of 31 December 2025: ten-year US Treasuries yield 4.2%, to which it adds 0.6% for the gain as a bond moves down a sloping curve and from which it takes 2.4% of forecast inflation, giving 2.4% a year after inflation; US investment-grade and high-yield bonds come out at 2.8% and 2.7% ('+CM+', pp. 14–15). Estimates, not results.')
add(BO, 'Evidence',
 '- **A government promise that was only implied.** Fannie Mae and Freddie Mac sold guaranteed mortgage securities; the government said it did not back them and took both into conservatorship in 2008 ('+RE+', 48:05–56:42). Told from memory in a lecture of 2011.\n'
 '- **A market that stopped working.** The market for inflation-protected Treasuries was dysfunctional from July 2008 to June 2009, and the authors leave those months out of their estimate ('+IE+', para. 16).\n'
 '- **The central bank as buyer.** In Dalio\'s account a central bank that prints money buys government bonds, in effect lending to the government ('+DA+', 25:15). Mechanism only; no yields.')

# ---- long-run returns, valuation indicator, global diversification
add_sub(LR, 'Evidence', "Expected returns from today's prices: one manager's estimates for 2026",
 'An asset manager\'s yearly note (tier 3: estimates built from yields, with no scorecard of earlier editions; its section on its own strategies is promotion and is left out here). All figures are per year, after inflation, compound, in each market\'s own currency, over 5 to 10 years, from prices at 31 December 2025.\n\n'
 '| Asset | Estimate | Source |\n|---|---|---|\n'
 '| US large-company shares | 3.9% | '+T('aqr-capital-market-assumptions-2026','AQR assumptions 2026')+', p. 14 |\n'
 '| Developed markets outside the US | 4.9% | '+T('aqr-capital-market-assumptions-2026','AQR assumptions 2026')+', p. 14 |\n'
 '| Emerging markets | 5.1% | '+T('aqr-capital-market-assumptions-2026','AQR assumptions 2026')+', p. 14 |\n'
 '| Ten-year US Treasuries | 2.4% | '+T('aqr-capital-market-assumptions-2026','AQR assumptions 2026')+', p. 14 |\n'
 '| A global mix of 60% shares and 40% bonds | 3.4%, against 3.5% a year earlier | '+T('aqr-capital-market-assumptions-2026','AQR assumptions 2026')+', p. 1 |\n'
 '| Commodities | 4.3% | '+T('aqr-capital-market-assumptions-2026','AQR assumptions 2026')+', p. 15 |\n\n'
 '- **How a share estimate is built.** It averages the dividend yield plus assumed growth in earnings with a figure from the cyclically adjusted earnings yield, and assumes that valuations stay where they are ('+CM+', pp. 4 and 14). A fall in valuations is therefore not in the central case.\n'
 '- **How sure.** The firm calls its estimates "highly uncertain, and not intended for market timing" and puts at 50% the chance that shares miss the estimate by more than 3 points a year over 10 years ('+CM+', p. 3).\n'
 '- **Against measured history.** The estimate for shares is below the long-run measured returns on this page and the estimate for bonds above them (this page\'s reading); the note itself sets its 60/40 figure against a "long-term U.S. average of nearly 5% since 1900" ('+CM+', p. 1).')
add(PE, 'Readings quoted by sources', '**A dated reading with a method, from an asset manager.** At the start of 2026 the cyclically adjusted price-earnings ratio of US shares stood at "nearly 40", the 96th percentile since 1980; other developed markets were near their median and the MSCI Emerging Markets index stood at 23 ('+CM+', p. 4). The reading sits inside Grantham\'s range above and below the peak of 43 that Lansing gives for 2000. From it the firm derives a low expected return without assuming that the ratio falls; see [[long-run-asset-returns]].')
append_line(GD, '- **No source says how much of a global fund is still American.**', 'One note gives a way to estimate it: a euro investor\'s global 60/40 portfolio with unhedged shares is 39% in dollars as of early 2026 ('+CM+', pp. 11–12), which would put about 65% of the share part in dollars if none of the bonds are (this page\'s arithmetic on that assumption).')
append_line(GD, '- **No source discusses currency risk for an investor who does not spend dollars.**', 'One asset manager\'s note now touches it: hedging dollar exposure has seemed expensive "especially for EUR- and CHF-domiciled investors" ('+CM+', pp. 11–12). It gives no cost.')
add(GD, 'Evidence', '- **Expected returns by region, one manager\'s estimate.** As of 31 December 2025: 3.9% a year after inflation for US large-company shares, the lowest of its markets, 4.9% for developed markets outside the US and 5.1% for emerging markets, over 5 to 10 years in local currency ('+CM+', p. 14). The gap rests on valuations and is an estimate, not a result.')

# ---- index funds and the industry
add(IF, 'Costs',
 '- **Sharpe\'s figures, May 2002.** He put the cost of managing an index fund at 0.15% to 0.50% a year, depending on the market ('+ST+', para. 20), and active managers\' costs at "at least 1.0% (100 basis points) higher" in the same market, with trading costs and tax on realised gains on top ('+ST+', paras. 21–23). With the gain from shares over a bank deposit then "currently estimated by many to be 5 to 6%", one point of extra cost gives up 16 to 20% of it ('+ST+', para. 25). His figures are estimates given in a talk, without a source. He adds a caution in both directions: "There are many far-too-expensive index funds and there are some relatively frugal actively managed funds." ('+ST+', para. 25).')
sub(IF, 'The article gives no figure for the gap.', 'The article gives no figure for the gap; his talk of 2002 does, under "Costs" above.')
add(IF, 'The opposing claim',
 '- **Sharpe himself grants a limit.** "Should everyone index everything? The answer is resoundingly no." Active managers\' research lets indexed investors "catch a free ride without paying the costs" ('+ST+', para. 50). He also grants that "a substantial minority will beat the market and the index funds after costs", while finding the evidence "not very supportive" of picking them by past results ('+ST+', para. 26). This supports no particular active manager or stock.')
add(III, 'Layers of helpers, in Buffett\'s letter for 2005',
 'Sharpe told a fable of the same kind 29 years earlier. Money managers with nothing left to do bet with one another, with their clients\' money, and "the losses always exceeded the gains, for a certain amount was deducted from each bet"; in the end "everyone but the casino owner lived happily ever after" ('+SPb+', para. 1). It is a fable and supports no fact; it shows how old the argument is.')

# ---- leverage: the debt cycle
add_sub(LEV, 'Evidence', "The debt cycle as one investor tells it: Dalio",
 'An animated video of 2013 narrated by the founder of a large hedge fund (tier 3 for the narration: a model, with no data, sources or tests; the description promotes his books and site).\n\n'
 '- **Credit is created by agreement.** "Any two people can agree to create credit out of thin air!" ('+DA+', 04:11). One person\'s spending is another\'s income, so borrowing raises incomes, which supports more borrowing.\n'
 '- **Two cycles.** "Productivity matters most in the long run, but credit matters most in the short run." ('+DA+', 06:21). A short-term debt cycle lasts 5 to 8 years and "is controlled primarily by the central bank" ('+DA+', 13:52). Debt divided by income is his debt burden ('+DA+', 14:55).\n'
 '- **When rates cannot fall.** A deleveraging differs from a recession because "interest rates can\'t be lowered to save the day" ('+DA+', 18:06). Debt burdens then fall in four ways: spending cuts, defaults and restructurings, redistribution, and money printed by the central bank ('+DA+', 19:12).\n'
 '- **His rules of thumb.** Debt should not grow faster than income, income should not grow faster than productivity, and productivity should be raised ('+DA+', 29:42–30:16).\n\n'
 'Set beside the tier 2 sources above (this page\'s reading): the 2022 prize survey agrees that falling collateral values and credit booms feed on themselves ('+NC+', pp. 47–48), but it and Bernanke place the damage of 2007 to 2009 in runs on lenders more than in borrowers\' debt ('+NC+', p. 52; '+BK+', p. 22), and deposit insurance and lending of last resort are absent from the video. No tier 2 source here supports a long cycle of a fixed length or a debt threshold.')
add(LEV, 'How it works', '- **A household case of short-term debt.** In the 1930s US home loans of two to five years could not be renewed after prices fell, and owners who had paid half the price in cash still lost the house ('+RE+', 29:42–31:46). The term of a loan, and not only its size, decided who was forced out.')
finish()
