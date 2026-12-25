import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
FT = L('frbsf-fernald-trehan-is-a-recession-imminent-2006', 'Fernald and Trehan 2006')
J16 = L('frbsf-jorda-schularick-taylor-bubbles-credit-consequences-2016', 'Jordà, Schularick and Taylor 2016')
JA = L('frbsf-jorda-schularick-taylor-mortgaging-the-future-2015', 'Jordà, Schularick and Taylor 2015a')
JB = L('frbsf-jorda-schularick-taylor-interest-rates-house-prices-2015', 'Jordà, Schularick and Taylor 2015b')
LT = L('frbsf-lansing-tubbs-sentiment-momentum-stock-returns-2018', 'Lansing and Tubbs 2018')
MS = L('frbsf-mertens-shultz-tubbs-valuation-ratios-2018', 'Mertens, Shultz and Tubbs 2018')
L07 = L('frbsf-lansing-asset-price-bubbles-2007', 'Lansing 2007')
JL = L('frbsf-jurgilas-lansing-housing-bubbles-homeownership-returns-2012', 'Jurgilas and Lansing 2012')
YC='indicators/yield-curve-spread.md'; MB='concepts/market-bubbles.md'; LEV='concepts/leverage.md'; HO='concepts/housing-as-an-investment.md'; HR='indicators/house-price-to-rent-ratio.md'
PE='indicators/s-and-p-500-pe-ratio.md'; ME='concepts/market-efficiency-and-return-predictability.md'; BP='concepts/backtesting-pitfalls.md'

add(YC, 'Why it matters',
 '- **A case of the signal being discounted.** In November 2006 a yield-curve model gave "a 47% probability of recession over the next four quarters", against 24.8% from the consensus of professional forecasters and little more than 10% from another model ('+FT+', pp. 1–2). Versions of the yield-curve model adjusted for unusually low long-term rates were "virtually indistinguishable from the base model" ('+FT+', pp. 2–3), which agrees with the bullet above. The authors, staff of the same bank, still set the signal aside and judged that "while the probability of recession might have gone up somewhat in recent months, it is not yet at worrisome levels" ('+FT+', p. 3). A recession began about a year later (unsourced: no ingested source dates it). The letter gives no reading of the spread itself. See [[expert-forecasts]].')

add_sub(MB, 'Evidence', 'Bubbles, credit and what followed: 17 countries since 1870',
 'Four letters by Òscar Jordà, Moritz Schularick and Alan Taylor, published by the San Francisco Fed in 2015 and 2016, summarise the authors\' own studies of 17 advanced economies from 1870 (tier 2; letters without tables, one voice with the long-run returns paper on [[long-run-asset-returns]]). A fourth letter of 2007 is by Kevin Lansing, whose letters of 2012 and 2017 are cited above.\n\n'
 '- **A definition that can be counted.** A bubble is a run-up in prices followed by "a subsequent collapse in prices of 15% or more" ('+J16+', pp. 1 and 3). The collapse is part of the definition, so the letter cannot say how often a run-up ends in one.\n'
 '- **How often crises came with one.** After the Second World War, 21 of 23 financial crises and 41 of 65 recessions came with a bubble, 30 of the 41 in shares only; for housing bubbles "there are better than even odds that the bubble will burst into a financial crisis" ('+J16+', p. 3).\n'
 '- **Share bubbles cost less than housing bubbles on credit.** In recessions before 2007, output per head fell about 1% and stood about 7% higher by year five; after a share bubble it fell about 2% and stood about 4% higher, with no significant difference by credit growth ('+J16+', pp. 3–4). After a housing bubble with high credit growth, output per head "stays in negative territory even five years after the start of the recession" ('+J16+', p. 4).\n'
 '- **Mortgage booms make ordinary recessions worse too.** Across about 200 recessions, a mortgage boom after 1945 "unequivocally makes both financial and normal recessions worse", by "as much as 3 percentage points" of output per head by year five, while other credit has "virtually no effect on the shape of the recession" ('+JA+', pp. 3–4). On the reason the authors write: "At this point we can only speculate." ('+JA+', pp. 3–4).\n'
 '- **Interest rates as a tool against a housing boom.** A rise of one point in the short-term rate lowers house prices by about 4.4% after four years, in the authors\' estimate for 16 economies ('+JB+', pp. 2–3). Holding US house prices on trend "would have required about an 8 percentage point increase in the federal funds rate in 2002", and "the Fed would need a crystal ball to foretell house price booms" ('+JB+', p. 4).\n'
 '- **A third definition, and extrapolation.** Lansing in October 2007: a bubble is "an asset price that has risen above the level justified by economic fundamentals" ('+L07+', p. 1), and in bubbles expectations rise "as investors extrapolate recent price action far into the future" ('+L07+', pp. 2–3). He cites no survey for the second point; the survey evidence is on [[market-efficiency-and-return-predictability]].\n\n'
 '> [!warning] Conflict\n'
 '> One letter says that rapid credit growth with booming asset prices is "almost always followed by periods of financial stress" ('+JL+', para. 40). Another says that "many booms in credit and asset prices do not end up in a crisis or even in a garden-variety recession" ('+J16+', p. 4). Both are tier 2 letters of the same bank and neither gives a count. The second rests on a dataset of 17 countries over 140 years and the first on a general statement, so the second is the stronger; what the data support is that crises usually came with a boom, not that booms usually end in a crisis.')

add(LEV, 'The debt cycle as one investor tells it: Dalio',
 'Measured series now stand beside his account (tier 2, this page\'s reading of them). Bank lending in advanced economies rose from about 30% of output in 1945 to about 120% just before the crisis of 2008; mortgages went from about 30% of bank lending in 1900 to about 60% in 2014; and US household mortgage debt rose from about 0.15 of the value of the housing stock in 1910 to about 0.5 by March 2015 ('+JA+', pp. 1–2). The same authors find that a mortgage boom deepens ordinary recessions as well as financial ones ('+JA+', pp. 3–4), which puts weight on borrowers\' debt where the prize survey and Bernanke stress runs on lenders. The data support his point that credit matters for housing and give no cycle length and no threshold.')
add(HO, 'Criticisms and limits',
 '- **Housing bought on credit is where the damage to economies has been largest.** After a housing bubble with high credit growth, output per head "stays in negative territory even five years after the start of the recession" ('+J16+', p. 4). US home ownership rose from 40% in the 1930s to nearly 70% by 2005 as mortgage debt grew ('+JA+', p. 3). These are findings about economies and not about what an owner earns.')
add(HO, 'Price to income',
 '- **A measured reading for the United States.** In 2006 US house prices stood about 40% above the 1950 to 2002 trend of their ratio to income ('+JB+', pp. 2–3). The letter has no rent data and names no reading for Switzerland.')
add(HR, 'Caveats', '- **Another yardstick.** A letter of 2015 measures US house prices against income and not rent, and puts them about 40% above trend in 2006 ('+JB+', pp. 2–3); see [[housing-as-an-investment]].')
add(PE, 'How to read it',
 '- **A ten-year test from inside the central bank.** In January 2018 the cyclically adjusted ratio "currently stands above 30", against "an average of about 17" and a record of "almost 45" ('+MS+', p. 1); the conflict note above has 43 for that record from another letter of the same bank. On 5 December 1996, at 27.6, the fitted line predicted "roughly a 4% decline" in prices over ten years, and the market "grew by 4% annually" ('+MS+', p. 2). With data after 1996 the relation "has become weaker", and low interest rates "may warrant caution against bearish forecasts" ('+MS+', pp. 2 and 5). Prices only, without dividends.\n'
 '- **A second ratio.** In January 2018 US household net worth stood at "a record high of about 6.7, compared with its average of 5.3" times disposable income, measured since 1951 ('+MS+', p. 3).')
add(ME, 'Short horizons',
 '- **A one-month predictor, without costs.** On monthly S&P 500 data from February 1979 to November 2018, neither investor sentiment nor return momentum predicted the next month\'s price change alone; their product did, and its power "derives mainly from periods when sentiment has been declining and return momentum is negative" ('+LT+', pp. 2–4). The letter prints no fit statistic in or out of sample, counts no trading costs and makes no allowance for the variables and subsamples tried ('+LT+', pp. 3–4). Tier 2 as a central bank letter; as a trading result it is untested.')
add(ME, 'Valuation, later returns and what investors expected',
 '- **The long-horizon link, weaker since 1996.** A letter of January 2018 confirms that high valuation ratios went with low later price growth and reports that the relation "has become weaker" once data after 1996 are added: the line fitted until then predicted "roughly a 4% decline" over ten years from December 1996, and the market "grew by 4% annually" ('+MS+', p. 2). See [[expert-forecasts]].\n'
 '- **A dissent on why prices move.** Lansing\'s letter of 2007 treats large swings as departures from fundamentals and dismisses changing discount rates as the explanation ('+L07+', p. 1), against the reading in the prize committee\'s survey above. He argues from his own model.')
add(BP, 'Many tries: the best of many tests',
 '- **Two letters to practise on.** A predictor of next month\'s return built from sentiment and momentum is published without fit statistics, costs or a count of what else was tried ('+LT+', pp. 3–4). A valuation line fitted to data until 1996 missed the next ten years by about eight points a year and changed slope when refitted ('+MS+', p. 2). Both come from careful authors; the questions on this page apply to them as to anyone.')
after('index.md', '- [[frbsf-boomer-retirement-equity-forecasts-2011-2018]]:',
 '- [[frbsf-fernald-trehan-is-a-recession-imminent-2006]]: A San Francisco Fed letter of November 2006 that sets a yield-curve model\'s 47% recession probability beside lower forecasts and discounts it.\n'
 '- [[frbsf-jorda-schularick-taylor-bubbles-credit-consequences-2016]]: A letter on 17 countries since 1870: how often crises and recessions came with a bubble, and why housing bubbles on credit cost most.\n'
 '- [[frbsf-jorda-schularick-taylor-mortgaging-the-future-2015]]: A letter on the long rise of mortgage lending and on mortgage booms making recessions deeper.\n'
 '- [[frbsf-jorda-schularick-taylor-interest-rates-house-prices-2015]]: A letter estimating what interest rates do to house prices, and what it would have taken to stop the US boom.\n'
 '- [[frbsf-lansing-tubbs-sentiment-momentum-stock-returns-2018]]: A letter in which sentiment times momentum predicts next month\'s S&P 500 change, shown without statistics or costs.\n'
 '- [[frbsf-mertens-shultz-tubbs-valuation-ratios-2018]]: A letter of January 2018 on the CAPE and household net worth to income, with a ten-year test of the 1996 reading.\n'
 '- [[frbsf-lansing-asset-price-bubbles-2007]]: Kevin Lansing\'s letter of October 2007 defining a bubble and arguing that investors extrapolate.')
drive('frbsf-fernald-trehan-is-a-recession-imminent-2006', '1XxT0Sf-OnV0NCfNYFnefchJLxDRbVc2p')
drive('frbsf-jorda-schularick-taylor-bubbles-credit-consequences-2016', '1Hcs22IOlCmK5DshsST38mXVsD7s0nGzk')
drive('frbsf-jorda-schularick-taylor-interest-rates-house-prices-2015', '1lye4HTSnZMpd28HWFBfSpVza-xkkh0-E')
drive('frbsf-jorda-schularick-taylor-mortgaging-the-future-2015', '1kEMCde969lLksGakcGKExC4vy_TF333-')
drive('frbsf-lansing-tubbs-sentiment-momentum-stock-returns-2018', '1J6pA4KqgqmfxAqY572BwLBYcz51Ew-Jf')
drive('frbsf-mertens-shultz-tubbs-valuation-ratios-2018', '1j-9EGGNVWghNP6po2ZXaGCImOjYlSTP2')
drive('frbsf-lansing-asset-price-bubbles-2007', '13YEjA34CJGQ4AZhZRvE5RWNeUmWzHH6e')
finish()
