import re
P='/home/user/investment-wiki/wiki/index.md'
s=open(P).read()
def before_heading(s, heading, text):
    i=s.index('\n'+heading+'\n'); 
    head=s[:i].rstrip('\n'); return head+'\n'+text.rstrip('\n')+'\n'+s[i:]
def after_line(s, start, text):
    lines=s.split('\n'); idx=[i for i,l in enumerate(lines) if l.startswith(start)]
    assert len(idx)==1,(start,len(idx)); lines.insert(idx[0]+1,text.rstrip('\n')); return '\n'.join(lines)
T1='''- [[swiss-pillar-3a-ordinance-bvv3-2025]]: The Federal Council's ordinance on tied pension provision, pillar 3a (BVV 3), in its version of 1 January 2025, in German, read in full: the two recognised forms, who may pay in, the yearly ceiling as a percentage of an amount set in pension law, the buy-in for missed years since 2025, and when the money can be drawn.
- [[swiss-occupational-pensions-ordinance-bvv2-2026]]: The Swiss ordinance on occupational pensions (BVV 2) in its version of 1 August 2026, in German, read in part: what a pension fund may invest in and the ceilings by category, the choice of strategies for high salary parts, and the limit amounts in francs.
- [[swiss-financial-services-act-2026]]: The Swiss Financial Services Act (FIDLEG) in its version of 1 October 2026, in German, read in full: client classes, execution-only service, the key information document, payments from third parties, the register for foreign advisers and the ombudsman. It does not settle whether a Swiss resident may buy US-listed funds.
- [[swiss-tax-harmonisation-act-2025]]: The federal act that frames the cantons' taxes (StHG) in its version of 1 January 2025, in German, read in part: the taxes every canton must levy, the exemption of private gains on movable assets, wealth tax and the tax on gains from land. No rates.
- [[berkshire-annual-report-2025]]: Berkshire Hathaway's annual report for 2025 with its audited accounts, read in part: Greg Abel chief executive from 1 January 2026 with Buffett as chairman, $369 billion in cash and Treasury bills, the share holdings, no buybacks in 2025. The PDF is not in Drive.'''
T2='''- [[berkshire-letter-1984]]: Buffett's letter for 1984: when a company should keep its earnings, pay a dividend or buy back its shares.
- [[berkshire-letter-1988]]: Buffett's letter for 1988: holding good businesses for ever, arbitrage in announced deals, and his reply to efficient market theory.
- [[berkshire-letter-2012]]: Buffett's letter for 2012: why Berkshire pays no dividend, selling shares as the alternative, and the buyback ceiling raised to 120% of book value.
- [[berkshire-letter-2018]]: Buffett's letter for 2018: book value dropped as his yardstick, a new accounting rule, buybacks, and an index fund held since 1942.
- [[berkshire-letter-2024]]: Buffett's letter for 2024, dated February 2025: mistakes, Greg Abel named as the coming chief executive, the one dividend of 1967, and the performance table to 2024.
- [[sharpe-adaptive-asset-allocation-policies-2010]]: William Sharpe's paper on allocation by fixed percentages, in a copy dated November 2009: rebalancing to fixed weights is a contrarian policy that not all investors can follow at once, and he proposes weights that move with market values.
- [[scott-sharpe-watson-4-percent-rule-2008]]: Working draft by Scott, Sharpe and Watson on the 4% retirement spending rule: fixed spending from a volatile portfolio either fails or leaves money unspent. Figures from their own model; the authors are tied to an advisory firm.
- [[sharpe-indexed-investing-prosaic-way]]: Sharpe's talk of May 2002: the arithmetic of active management in spoken form, with his estimates of what index funds and active funds cost.
- [[sharpe-parable-of-the-money-managers-1976]]: Sharpe's one-page fable of 1976 about managers who bet against each other with clients' money. It supports no fact.
- [[barber-odean-all-that-glitters-2008]]: Barber and Odean's study of which shares private investors buy: those that catch attention through news, unusual volume or an extreme move the day before.
- [[barber-odean-boys-will-be-boys-2001]]: Barber and Odean on the households of their 2000 study by gender: men traded more than women and lost more to costs. Same data, so one voice with the earlier study.
- [[hendershott-jones-menkveld-algorithmic-trading-2011]]: Study of the New York Stock Exchange, 2001 to 2005: more algorithmic trading narrowed spreads, most clearly in large companies.
- [[brogaard-hendershott-riordan-hft-price-discovery-2014]]: Study of 26 high-frequency trading firms in 120 NASDAQ stocks, 2008 and 2009: what their trades did to prices and what they earned. NASDAQ supplied the data and chose the firms.
- [[frbsf-bauer-mertens-yield-curve-forecasts-2018]]: Federal Reserve Bank of San Francisco letter of March 2018: a negative ten-year minus one-year Treasury spread came before all nine US recessions since 1955, with one false signal.
- [[frbsf-bauer-mertens-yield-curve-recessions-2018]]: Letter of August 2018 comparing term spreads as predictors of recession: ten-year minus three-month does best by a slight margin. Correlation, not cause.
- [[frbsf-krainer-wei-house-prices-fundamental-value-2004]]: Letter of October 2004 on the price-rent ratio as a gauge of house prices: 18% above its long-run average, and the authors saw no bubble. Read now with hindsight.
- [[frbsf-jurgilas-lansing-housing-bubbles-homeownership-returns-2012]]: Letter of June 2012: telling a housing bubble from a rational boom by what buyers expect; the US fall after 2006 and Norway's price-rent ratio.
- [[frbsf-williams-bubbles-tomorrow-yesterday-2013]]: John Williams's letter of 2013: high prices against dividends or rents went before low returns, while surveyed investors expected high ones.
- [[frbsf-inflation-expectations-anchored-2026]]: Letter of November 2026: US inflation expectations read from bond prices, how they respond to policy surprises, and the Federal Reserve's 2% target.
- [[thaler-nobel-lecture-2017]]: Richard Thaler's prize lecture: mental accounting, loss aversion, long-run reversals in share prices, and saving plans built on defaults. Argument and review.
- [[granger-nobel-lecture-2003]]: Clive Granger's prize lecture: why two wandering series can seem related when they are not, and what cointegration is. Argument and review.
- [[nobel-2003-time-series-background]]: The Nobel committee's survey for the 2003 prize to Engle and Granger: spurious regression, cointegration, and volatility that comes in clusters.
- [[nobel-2022-financial-intermediation-background]]: The Nobel committee's survey for the 2022 prize to Bernanke, Diamond and Dybvig: why banks are open to runs, what deposit insurance does, and how bank failures deepened the Depression.
- [[bernanke-nobel-lecture-2022]]: Ben Bernanke's prize lecture: credit conditions as a cause of deep recessions, in the 1930s and in 2007 to 2009. A former central banker on his own field.
- [[diamond-nobel-lecture-2022]]: Douglas Diamond's prize lecture: why banks exist, why short-term debt makes them fragile, and the runs outside ordinary banks in 2007 to 2009.'''
T3='''- [[hendershott-hidden-costs-of-changing-indices]]: Terrence Hendershott's note of 2013 on what index funds lose when an index changes its members. BlackRock paid for it.
- [[yale-shiller-portfolio-diversification-2011]]: Robert Shiller's Yale lecture of 2011 on diversification, the efficient frontier and the Sharpe ratio.
- [[yale-shiller-efficient-markets-2011]]: Shiller's lecture on efficient markets, a half-truth in his words: random walks, chart patterns and slow reversion.
- [[yale-shiller-corporate-stocks-2011]]: Shiller's lecture on shares: dividends, dilution and buybacks, and debt against equity.
- [[yale-shiller-real-estate-2011]]: Shiller's lecture on property finance: how the amortising mortgage came about, REITs, and mortgage securities in the crisis of 2008.
- [[yale-shiller-forwards-and-futures-2011]]: Shiller's lecture on forwards and futures: margin, daily settlement, contango and fair value.
- [[yale-shiller-monetary-policy-2011]]: Shiller's lecture on central banks: how they began, how they set rates, and reserve and capital rules.
- [[yale-shiller-exchanges-brokers-dealers-2011]]: Shiller's lecture on exchanges: brokers and dealers, order types, the order book and payment for order flow.
- [[mit-18s096-value-at-risk-models]]: A bank risk officer's MIT lecture of 2013 on value at risk: how it is computed and what the answer depends on.
- [[mit-18s096-portfolio-management]]: An MIT lecture of 2013 on portfolio management by a former trader: goals first, correlation, the 60/40 mix and risk parity.
- [[harvey-risks-of-historical-backtests]]: Campbell Harvey's talk of 2015 on false findings in backtests: many tries, a higher hurdle, and a haircut for backtested Sharpe ratios. Automatic captions.
- [[lopez-de-prado-seven-reasons-ml-funds-fail]]: Marcos López de Prado's talk on why machine-learning funds fail: leakage in testing, overlapping samples and overfitted backtests. His own remedies; garbled captions.
- [[dalio-how-the-economic-machine-works]]: Ray Dalio's animated video of 2013: the economy as short and long credit cycles. A model without data.
- [[aqr-understanding-the-volatility-risk-premium-2018]]: AQR's paper of May 2018 on selling index options: backtests of buying puts and of selling them hedged, 1996 to 2016. From a firm that offers the strategy.
- [[aqr-capital-market-assumptions-2026]]: AQR's expected returns for the main asset classes over 5 to 10 years, from prices at 31 December 2025. Estimates, not results.
- [[aqr-hold-the-dip]]: AQR's test of 196 rules for buying the S&P 500 after a fall, 1965 to 2025: on average they trailed holding the index. The note then argues for trend following, which the firm sells.'''
s=before_heading(s,'### Tier 2',T1+'\n'); s=before_heading(s,'### Tier 3',T2+'\n'); s=before_heading(s,'### Tier 4',T3+'\n')
s=after_line(s,'- [[tax-advantaged-accounts]]:','- [[swiss-pillar-3a]]: The Swiss tax-favoured retirement account from its ordinance: forms, who may pay in, the ceiling, the buy-in since 2025, withdrawals and tax. No product costs.\n- [[swiss-cantonal-taxes]]: What federal law makes every canton tax: income, wealth and gains from land, with private gains on securities exempt. No rates; the canton is not recorded.')
s=after_line(s,'- [[etfs-for-european-investors]]:','- [[swiss-financial-services-rules]]: What the Swiss Financial Services Act requires of brokers and advisers, and why it leaves the question of US-listed funds open.')
s=after_line(s,'- [[asset-allocation]]:','- [[rebalancing]]: Bringing a portfolio back to fixed weights: what it does, who is on the other side, and Sharpe\'s objection that not everyone can do it.\n- [[retirement-withdrawal-rates]]: The 4% rule and what one working draft finds wrong with it. American, model-based.')
s=after_line(s,'- [[order-types]]:','- [[trading-costs]]: Commissions, spreads and price impact as the studies measure them, and the hidden cost when an index changes.\n- [[dividends-and-buybacks]]: The two ways a company pays its owners: Buffett\'s tests for each, a lecture\'s mechanics, and the Swiss tax difference.')
s=after_line(s,'- [[options]]:','- [[futures]]: Forwards and futures from one lecture: margin, daily settlement, contango and fair value. No contract terms or results.')
s=after_line(s,'- [[order-book]]:','- [[high-frequency-trading]]: What two studies measured about algorithmic and high-frequency trading: narrower spreads, small revenue per trade, and no withdrawal on volatile days in the sample.')
s=after_line(s,'- [[funded-pensions]]:','- [[bank-runs-and-deposit-insurance]]: Why banks are fragile, what deposit insurance covers, and the runs outside ordinary banks in 2007 to 2009, from the 2022 prize papers.')
s=after_line(s,'- [[s-and-p-500-top-10-weight]]:','- [[yield-curve-spread]]: Long minus short US Treasury yields and their record before recessions, from two central bank letters of 2018. Not tracked; no reading after July 2018.')
s=s.replace('- [[warren-buffett]]: What he says in the lecture and in twelve shareholder letters','- [[warren-buffett]]: What he says in the lecture and in seventeen shareholder letters')
open(P,'w').write(s)
