---
type: source
title: "High-Frequency Trading and Price Discovery"
aliases: ["Brogaard, Hendershott and Riordan 2014"]
kind: paper
authors: ["Jonathan Brogaard", "Terrence Hendershott", "Ryan Riordan"]
publisher: "The Review of Financial Studies"
published: 2014
url: https://faculty.haas.berkeley.edu/hender/HFT-PD.pdf
drive_id: 18WHXH8BbUjugmUJ9kmn0Dq4REeOnQRDy
raw: raw/papers/brogaard-hendershott-riordan-hft-price-discovery-2014-raw.md
status: ingested
tier: 2
ingested: 2026-12-25
tags: [paper, high-frequency-trading, market-microstructure, price-discovery, adverse-selection, order-book, trading-costs, market-efficiency, day-trading, trading, united-states]
created: 2026-12-25
updated: 2026-12-25
---

# High-Frequency Trading and Price Discovery

A 40-page article by Jonathan Brogaard (University of Washington), Terrence Hendershott (University of California at Berkeley) and Ryan Riordan (University of Ontario Institute of Technology) (p. 1). It uses NASDAQ records that mark which side of each trade was a high-frequency trading firm, for 120 US stocks in 2008 and 2009, to ask whether those firms' trading moves prices toward or away from their efficient level, how far ahead their trading predicts prices, and what revenue it brings them. The text runs to 38 pages with eleven tables and six figures, followed by two pages of references. This copy is the published article and not a draft: its running head is the journal's, "The Review of Financial Studies / v 27 n 8 2014" (p. 2), its pages carry the journal's printed numbers 2267 to 2306, and its first page states "Published by Oxford University Press on behalf of The Society for Financial Studies" and "Advance Access publication May 14, 2014" (p. 1). Each page also carries a typesetting stamp dated 9/7/2014 and a margin note that the file was downloaded from the journal's site at the University of California, Berkeley on July 15, 2014 (p. 1). The file was taken from a faculty web page at berkeley.edu, the address in the capture's header. Text captured on 2026-12-25 in [[brogaard-hendershott-riordan-hft-price-discovery-2014-raw]].

**Tier 2 because:** it is a published article in an academic journal by three identifiable academics at universities, built on trade records in which the exchange itself marked the high-frequency firms; the copy is the journal's typeset version on a university faculty page.

**Conflicts of interest:**

- The data came from NASDAQ, the exchange on which the trades took place. The authors thank two people at NASDAQ OMX "for providing data", and say it is given to academics who describe their project and sign a nondisclosure agreement (p. 1).
- NASDAQ decided which firms count as high-frequency traders (pp. 5–6). The paper says "Some HFT firms were consulted by NASDAQ in the decision to make data available", and adds that no such firm had a say in which firms were identified (p. 6).
- NASDAQ charges fees on these trades and pays rebates on them (p. 21). The supplier of the data earns money from the activity the paper judges (this page's reading).
- The paper names no funding and carries no statement about the authors' outside ties. It thanks twelve named commenters without giving their employers, and participants at three conferences, one of them a "University of Notre Dame & NASDAQ OMX Conference" (p. 1).

**How to use it:** as measured evidence on who trades against whom over seconds in US shares: 26 high-frequency firms against everyone else on NASDAQ in 2008 and 2009, how long their trading predicts prices, and their trading revenue per dollar traded. It cannot say what a private day trader wins or loses, because everyone outside the 26 firms is one group, institutions included. It is one exchange and two turbulent years. See [[order-book]], [[day-trading]] and [[market-efficiency-and-return-predictability]].

## Summary

NASDAQ gave the authors every trade on its exchange in 120 US stocks for 2008 and 2009, with a mark showing whether the side that took liquidity and the side that supplied it was one of 26 high-frequency trading firms (HFTs). The authors net each group's buying against its selling second by second and set it beside price changes. A statistical model splits each price change into a lasting part, read as information, and a passing part, read as pricing error.

HFTs' marketable orders, the ones that take liquidity, go in the direction of the lasting price change and against the pricing error. Their resting limit orders do the opposite and lose to better-informed traders, as everyone else's resting orders do. Since each trade has two sides, the rest of the market taken together trades against lasting price changes and with pricing errors. The advantage is brief. HFT order flow predicts returns for about two to four seconds, and it is tied to public information: macroeconomic announcements, moves in the market as a whole and the balance of orders at the best bid and offer.

The firms' trading revenue is positive and small against what they trade: about $0.43 per $10,000 traded after NASDAQ's fees and rebates, before any of their own costs. The authors conclude that HFTs make prices more efficient and that they impose adverse selection costs on other investors. Whether the first is worth the second they leave open, because the information is so short-lived.

## Key claims

### The data and who counts as a high-frequency trader

- **The sample.** 120 randomly selected stocks listed on NASDAQ and the NYSE, in three size groups of 40, on every trading day of 2008 and 2009 (pp. 5–6). Two small stocks drop out, which leaves 118 (pp. 7–8).
- **The size groups.** Large means 40 of the largest stocks by market capitalization, such as Apple and GE. Medium is around the 1000th largest stock in the Russell 3000 and small around the 2000th (p. 6).
- **One venue.** Only trades executed on the NASDAQ exchange are in the data, against displayed or hidden orders. Trades on other markets are not (p. 5).
- **What is marked.** Each trade is time-stamped to the millisecond and says whether the liquidity demander and the liquidity supplier was a high-frequency trader (HFT) or not (nHFT) (p. 5). The demanding side is the marketable order and the supplying side the nonmarketable one (p. 2). The demander pays the bid-ask spread and the supplier earns it (p. 21).
- **Who decided.** NASDAQ classified firms from its knowledge of its customers and from their trading (p. 5), looking at things such as "how often a firm's net trading in a day crosses zero, its order duration, and its order-to-trade ratio" (p. 6).
- **26 firms.** They are "best thought of as independent proprietary trading firms" (p. 6).
- **Who is missing from the HFT side.** Large integrated firms that also act as brokers, with Goldman Sachs and Morgan Stanley given as examples, and HFTs that send their orders through such firms, cannot be identified (p. 6). Their trades therefore sit on the nHFT side (this page's reading).
- **How representative.** The authors say it is not possible to determine how representative the 26 firms are of all HFT activity (p. 6).
- **The rest is one group.** nHFT is everyone who is not one of the 26 firms. The paper does not split that group into institutions and private individuals and reports no result for retail traders (this page's reading of the whole text).
- **Speed is bought, not granted.** HFTs have no privileged access to the market (pp. 1–2). They "typically utilize colocated servers at exchanges and purchase market data directly from exchanges", services open to other investors and their brokers "although at nontrivial costs" (p. 2).

### How much of the trading they were

Averages per stock and day on NASDAQ, 2008 and 2009, from Table 1 (p. 8). Market capitalization is as of the end of 2009 (p. 7).

| | Large | Medium | Small |
|---|---|---|---|
| Market capitalization, $ billion | 52.47 | 1.82 | 0.41 |
| Share price, $ | 56.71 | 30.03 | 17.93 |
| Quoted bid-ask spread, basis points of the midquote | 4.72 | 14.61 | 38.06 |
| NASDAQ trading volume, $ million | 186.61 | 6.52 | 1.18 |
| Volume in which an HFT demanded liquidity, $ million | 79.24 | 2.37 | 0.30 |
| Volume in which an HFT supplied liquidity, $ million | 78.52 | 1.24 | 0.13 |

- **Share of volume.** HFTs were the liquidity demander in 42% of dollar volume in large stocks and 25% in small stocks, and the liquidity supplier in 42% in large stocks and 11% in small stocks (pp. 7–8). For medium stocks the table gives 36% and 19% (this page's arithmetic from p. 8).
- **Where they concentrate.** "HFT is concentrated in large liquid stocks", for reasons the authors say "are not obvious" (p. 8).
- **Spreads.** Percentage spreads in small stocks were roughly eight times those in large stocks (p. 7). The spread is quoted, and the authors note it may overstate what is paid because of orders that are not displayed (p. 7).
- **How often a stock trades.** Of the 23,400 seconds in a trading day, a large stock traded on NASDAQ in 4,690 on average, a medium stock in 1,003 and a small stock in 341 (p. 14).

A basis point is one hundredth of one percent (unsourced; the paper uses the unit without defining it).

### Who is on the other side

- **The adding-up.** Every trade has a buyer and a seller, so the net buying of HFTs as a group is the net selling of nHFTs as a group (p. 8).
- **What the rest of the market does.** Because of that, nHFTs overall "trade in the opposite direction of permanent price changes and in the direction of transitory pricing errors" (p. 3).
- **The authors' own sentence.** "We show that HFTs impose adverse selection costs on other investors" (p. 2).
- **Recent price moves.** Taken across the previous five seconds, HFTs as a group trade against the price move, though the one-second lag alone has the opposite sign. nHFTs as a group must therefore trade with it (p. 9). Among liquidity-demanding orders the authors call HFTs contrarian and nHFTs "trend followers" (p. 11).
- **One cause they offer.** The nHFT pattern can come from investors who split a large order into a series of smaller trades over time (p. 9).
- **Resting orders of both groups are picked off.** In the raw correlations, liquidity supply by both groups goes against the price moves that follow, nHFTs' more so, which the authors call "consistent with nHFTs' limit orders being stale and adversely selected" (p. 11).
- **Anticipating other people's orders.** The authors report a study on similar NASDAQ data, Hirschey (2013), as finding that HFT liquidity demand in one second predicts nHFT liquidity demand afterwards (pp. 4–5). Their own model, they say, shows that HFT liquidity demand also holds information beyond that (pp. 18–19).
- **HFT against HFT.** Trades between two HFTs are counted in all results, because an HFT cannot choose its counterparty (p. 5). For large stocks the authors say untabulated estimates on HFT-against-nHFT trades alone are of similar size (p. 21).

### How long their information lasts

- **All HFT trading.** Its correlations with later returns "are positive, die out quickly, and are essentially zero after two seconds" (p. 9).
- **HFT liquidity demand.** Its correlation with later returns "falls to zero three to four seconds in the future" (p. 9).
- **Others' liquidity demand lasts longer.** For nHFT liquidity demand the relation nears zero eight to nine seconds ahead (pp. 9–10).
- **The authors' summary.** "we find that HFTs predict price changes over horizons of less than 3 to 4 seconds" (p. 4). In the discussion: "the information HFTs use is short lived at less than 3–4 seconds" (p. 36).
- **In a regression.** One-second returns are regressed on two lags of HFT order flow, with the order-book imbalance and the lagged return as controls. For HFT liquidity demand only the first lag is statistically significant (p. 36). In large stocks the first-lag coefficient is 0.52 (t = 2.70) and the second 0.03 (t = 0.46); in medium stocks 7.84 (t = 10.34) and 0.29 (t = 0.20) (p. 35).
- **The market as a whole.** HFT order flow summed over all stocks predicts the value-weighted return for somewhat longer than in single stocks, "although still over short time horizons" (p. 33).
- **What is not measured.** The correlations run from five seconds before a trade to ten seconds after (p. 9). The paper shows nothing for minutes or hours (this page's reading).

### Lasting price changes and pricing errors

- **The model.** The log midquote is the sum of an efficient price that follows a martingale and a transitory pricing error. Each group's order flow may be related to both (pp. 12–13).
- **The overall result.** HFT order flow "is positively related to efficient price changes and negatively related to pricing errors" (p. 14).

Mean coefficients with t-statistics in brackets, in basis points per $10,000 of order flow, from the one-second estimates on the national best bid and offer for 2008 and 2009. Kappa is the relation with the lasting price change and psi the relation with the pricing error (pp. 12–13).

| Order flow | Coefficient | Large | Medium | Small | Locator |
|---|---|---|---|---|---|
| All HFT | kappa | 0.21 (28.83) | 5.16 (30.61) | 1.02 (0.31) | p. 15 |
| All HFT | psi | −0.01 (−3.83) | −2.08 (−25.30) | −2.60 (−1.45) | p. 15 |
| HFT liquidity demand | kappa | 0.55 (35.21) | 9.26 (39.03) | 43.51 (3.11) | p. 16 |
| nHFT liquidity demand | kappa | 0.34 (31.26) | 6.21 (39.83) | 41.20 (18.36) | p. 16 |
| HFT liquidity demand | psi | −0.05 (−12.30) | −3.40 (−33.25) | −76.17 (−1.18) | p. 16 |
| nHFT liquidity demand | psi | −0.03 (−9.84) | −2.11 (−34.85) | −14.04 (−28.19) | p. 16 |
| HFT liquidity supply | kappa | −0.55 (−31.03) | −10.71 (−22.16) | −100.42 (−6.97) | p. 18 |
| nHFT liquidity supply | kappa | −0.43 (−32.61) | −6.82 (−39.66) | −42.28 (−29.93) | p. 18 |
| HFT liquidity supply | psi | 0.08 (14.86) | 3.94 (33.80) | 29.18 (13.41) | p. 18 |
| nHFT liquidity supply | psi | 0.03 (10.27) | 2.33 (34.15) | 13.32 (24.92) | p. 18 |

- **How to read a coefficient.** $10,000 of unexpected net buying by HFTs in a large stock goes with a rise of 0.21 basis points in the efficient price (p. 15).
- **Per dollar, HFT takers are the better informed.** The larger kappa on HFT liquidity demand suggests HFTs are more informed per dollar traded than nHFTs (pp. 15–16). The difference is significant at the 1% level for large and medium stocks in the one-second sample, and for all three size groups in the trade-by-trade subsample (p. 16).
- **Takers of both kinds correct errors.** Liquidity demand by HFTs and by nHFTs is negatively related to pricing errors, HFTs' more strongly (p. 17).
- **Resting orders of both kinds are picked off.** "HFT and nHFT passive trading occurs in the direction opposite to permanent price movements" (p. 17).
- **The model's ordering for resting orders.** Per $10,000, HFT liquidity supply has a more negative kappa and a more positive psi than nHFT liquidity supply. The authors say this is consistent with market making being a larger part of what HFTs do, and also with HFTs "being worse than nHFTs at protecting themselves from adverse selection when supplying liquidity"; they find risk management the more plausible reading (p. 19). In revenue the order is the other way round: before rebates nHFT liquidity supply loses more than HFT liquidity supply in every size group (p. 23).
- **Manipulation.** The authors find no evidence that HFT liquidity demand or HFT trading overall is associated with pricing errors on average, and add: "This does not establish that HFTs never follow any sort of manipulative strategies" (p. 19). HFT liquidity supply is positively associated with pricing errors, which they say could be due to risk management, order anticipation or manipulation (p. 37).
- **Pricing errors fade fast.** Their second-to-second persistence coefficient is between 0.46 and 0.50 (p. 15).

### What the high-frequency firms earn

- **What is measured.** Trading revenue on NASDAQ per stock and day: the day's cash flows from buying and selling, plus the closing inventory valued at the closing midquote, on the assumption that each group starts and ends the day with no inventory (pp. 21–22).
- **Fees.** For 2008 and 2009 the authors use NASDAQ's top volume bracket: $0.0025 to $0.00295 per share charged to liquidity-demanding trades and $0.0025 to $0.0028 per share paid to passive trades (p. 21).
- **The same fees are given to everyone else.** Most nHFTs trade less, pay more and receive less, so the nHFT figures are an upper bound (p. 21).
- **Revenue, not profit.** Technology, data and colocation fees, salaries and clearing fees are not observed (p. 21).

Trading revenue per stock and day on NASDAQ, 2008 and 2009, from Table 5 (p. 23):

| | Large | Medium | Small |
|---|---|---|---|
| HFT, all trades, before fees | $5,642.27 | $272.80 | $55.23 |
| HFT, all trades, after fees and rebates | $6,651.03 | $173.77 | $29.86 |
| nHFT, all trades, after fees and rebates | −$7,624.71 | −$234.45 | −$44.96 |
| HFT liquidity demand, before fees | $7,467.26 | $377.37 | $64.43 |
| HFT liquidity demand, after fees | $1,990.85 | $75.05 | $15.63 |
| nHFT liquidity demand, before fees | $4,393.94 | $379.56 | $230.26 |
| nHFT liquidity demand, after fees | −$4,247.97 | −$198.02 | $60.21 |
| HFT liquidity supply, before rebates | −$1,824.99 | −$104.57 | −$9.21 |
| HFT liquidity supply, after rebates | $4,660.18 | $98.72 | $14.23 |
| nHFT liquidity supply, before rebates | −$10,036.21 | −$652.35 | −$285.49 |
| nHFT liquidity supply, after rebates | −$3,376.74 | −$36.43 | −$105.17 |

- **Zero sum before fees.** Without fees, what HFTs gain nHFTs lose (p. 22).
- **Taking liquidity pays HFTs after costs of trading.** The informational advantage of their liquidity-demanding trades "is sufficient to overcome the bid-ask spread and fees" (p. 22).
- **Supplying liquidity pays them only with the rebate.** Before rebates both groups lose on liquidity supply. After rebates HFT revenue from it is significantly positive in large stocks and nHFT revenue stays negative (p. 23).
- **How firm the numbers are.** After fees the t-statistic on all HFT revenue is 4.68 in large stocks, 1.96 in medium and 1.18 in small. On HFT liquidity demand alone it is 1.80, 0.91 and 0.78 (p. 23). The revenue estimates are noisy, and "the differences between HFTs' and nHFTs' revenues are generally statistically insignificant" (p. 22).
- **Almost all of it is in large stocks.** HFTs earn over 200 times more in large stocks than in small ones (p. 22).
- **Per dollar traded.** Net revenue across the sample comes to roughly $275,000 per trading day, or "approximately $0.43 per $10,000 traded" (p. 24). That is 0.0043% of the amount traded, against a quoted spread of 4.72 basis points, or 0.0472%, in large stocks (this page's arithmetic from pp. 8 and 24).
- **Per share and per trade.** At the large stocks' average price of $56.71, $0.43 per $10,000 is about a quarter of a cent a share, which is the size of one NASDAQ fee or rebate (this page's arithmetic from pp. 8, 21 and 24). An average large-stock trade in the sample's trade-by-trade subsample was about $6,900, so the revenue on one side of one such trade would be about 30 cents if HFT trades were of average size (this page's arithmetic from pp. 8, 14 and 24).
- **The split in large stocks, per $10,000 traded.** HFT liquidity demand earned about $0.94 before fees and $0.25 after. HFT liquidity supply lost about $0.23 before rebates and earned $0.59 after. nHFT liquidity demand earned about $0.41 before fees and lost $0.40 after (this page's arithmetic from pp. 8 and 23).
- **Scaled up, on the authors' assumptions.** $6.875 million a day on NASDAQ for all stocks, about $20 million a day across all US venues if revenue per dollar is the same elsewhere, $5 billion a year, and almost $200 million per firm if the 26 were of equal size (p. 24).
- **A check against one audited firm.** Getco, "a large market-making HFT", had revenues of close to one billion dollars a year across all US asset classes in 2008 and 2009, with equities about 20% of its trading volume. Its costs were roughly two-thirds of its revenues (p. 24).
- **The authors' reading.** "HFTs have positive revenues, but these are small compared with their trading volume", which they take to suggest "reasonable competition between HFTs" (p. 24).
- **Another study splits the revenue differently.** Carrion (2013), on similar NASDAQ data, finds a similar overall level but negative revenue on HFT liquidity demand once HFT-against-HFT trades are left out (p. 4). With a different benchmark price he finds HFT liquidity supply profitable before rebates (p. 23). The authors say the benchmark does not matter for the total and does matter for the split (p. 22).

### The most volatile days and macroeconomic news

- **Which days.** For each stock, the tenth of days with the highest permanent volatility, compared with the other days of 2008 and 2009 (p. 25).
- **Spreads widen.** In large stocks the quoted spread averaged 7.29 basis points on those days against 4.44 on other days; in small stocks 62.31 against 35.38 (p. 25).
- **HFTs stay.** HFT liquidity demand and supply both slightly raise their share of volume on those days, which shows "that at a daily frequency HFTs do not reduce their liquidity supply in times of market stress" (p. 25). In the table the HFT supply share is 44% against 42% in large stocks, 18% against 19% in medium and 11% on both kinds of day in small (this page's arithmetic from p. 25).
- **The same roles, more strongly.** The model's coefficients keep their signs and are generally larger on those days (p. 27). For all HFT order flow in large stocks kappa is 0.57 against 0.17 and psi is −0.11 against 0.00 (p. 26).
- **News releases.** Around eight kinds of macroeconomic announcement taken from Bloomberg (p. 30), HFT liquidity demand buys on positive news and sells on negative news, HFT liquidity supply does the reverse and is the larger, so HFTs overall trade against the news (p. 31). The authors conclude that at such times HFTs overall "are not imposing net adverse selection on others around macroeconomic news" (p. 36).
- **Prices take seconds to adjust.** Returns "continue to drift for a number of seconds after the announcement" (p. 31).
- **Their taking predicts the drift.** HFT liquidity demand in the three seconds around an announcement is positively related to the return from two to ten seconds after it: coefficients of 0.08 (t = 2.03) in large stocks, 1.06 (t = 2.26) in medium and 1.35 (t = 1.99) in small (p. 32).
- **What they react to is not known.** The authors cannot tell whether HFTs trade on the news itself or on price moves in related securities such as index futures (p. 31).
- **Market-wide moves.** Against lagged market-wide returns HFT liquidity demand follows momentum, "consistent with index returns leading the underlying stock returns" (p. 34).

### The order book as public information

- **The measure.** The limit order book imbalance compares the dollar size on offer with the dollar size bid at the best quotes across markets (p. 34).
- **HFTs take in the direction of the imbalance.** HFT liquidity demand is negatively related to the lagged imbalance: −108.44 (t = −11.52) in large stocks, −434.89 (t = −17.52) in medium and −512.15 (t = −4.32) in small. HFT liquidity supply has the opposite sign: 31.81, 192.02 and 462.06 (p. 35).
- **The authors' reading.** "HFTs' liquidity demand appears to use the easily interpretable public information in limit order books to trade" (p. 35).
- **The imbalance predicts the next return.** It does so here as in the earlier study by Cao, Hansch and Wang (2009), and HFT trading predicts returns beyond it, for a short time (p. 36).
- **A possibility they raise.** People who post limit orders may know this and accept being picked off as the price of not paying the spread (p. 35).

### What the authors conclude and what they leave open

- **Efficiency.** "Overall HFTs increase the efficiency of prices" (p. 37).
- **No counterfactual.** The data show a market with HFTs in it. How others would trade without them "is not known" (p. 3).
- **Welfare.** If the information would have become public anyway, "the potential welfare gains may be small or negative" when HFTs impose significant adverse selection on longer-term investors (p. 36).
- **The open question, in their words.** The short life of the information "raises questions about whether the informational efficiency gains outweigh the direct and indirect adverse selection costs imposed on non-HFTs" (p. 38).
- **A cost for others.** Marginally faster reaction by HFTs "can lead other investors to make significant technology investments" (p. 38).
- **Stability.** They find "no direct evidence that HFTs contribute directly to market instability in prices", and note that the adverse selection HFTs impose could lead other liquidity suppliers to withdraw (p. 38).
- **Second-hand, on retail costs.** The authors report another paper, Malinova, Park and Riordan (2012), as finding that when a fee change made HFTs cut their activity, spreads rose and so did "the trading costs of retail and other traders" (p. 5). That paper is not in the wiki.

## Evidence and method

- **Data.** NASDAQ's HFT data set under a nondisclosure agreement: trades in 120 stocks on the NASDAQ exchange, United States, all trading days of 2008 and 2009, with the HFT or nHFT mark on each side (p. 5). Seven fields per trade, including a buy-sell indicator and the type of the two parties (p. 6).
- **Quotes.** The national best bid and offer from TAQ for the whole period, and NASDAQ's own best bid and offer for the first week of each quarter. The trade data and the national quotes do not have synchronized time stamps; the trade data and NASDAQ's quotes do (p. 7).
- **Hours.** Continuous trading from 9:30 to 16:00, without the opening and closing auctions (p. 7).
- **Correlations.** Stock-day correlations between each group's net order flow and returns from five seconds before to ten seconds after, averaged with equal weights; shown in Figures 1 to 3 (pp. 9–11). The figures are not in the capture, and this page gives only what the text says about them.
- **State space model.** Estimated for each stock and day over 23,400 one-second intervals, by maximum likelihood with the Kalman filter (pp. 13–14). The unexpected part of order flow is the residual of an autoregression with ten one-second lags (p. 13).
- **Coverage.** 118 stocks on 510 trading days, of which 503 have enough data. The model converged on 19,932 of 20,120 large-stock days, on 98.7% of medium-stock days and on 97.4% of small-stock days; failures are mostly days of very low volume (p. 14).
- **Inference.** On averages of the stock-day estimates, with standard errors clustered by stock and by day (p. 14).
- **Revenue.** As set out above, from Sofianos (1995) and Menkveld (2011) (pp. 21–22). The authors identify six fee and rebate changes in the two years and say any they missed would matter by about 0.5 to 1 cent per 100 shares (p. 21).
- **Volatile days.** Each stock-day coefficient is regressed on a constant and a marker for days above the stock's 90th percentile of permanent volatility (p. 26).
- **Announcements.** The time is the stamp of the first Bloomberg report and not the scheduled time (p. 30). The regression pools 209 announcements for all stocks and clusters on announcement days (p. 32).
- **Order book.** Regressions for each stock and day, with the averages tested as for the model (p. 34).
- **Robustness.** A second estimate trade by trade on NASDAQ's own quotes for 45 trading days (p. 14) gives the same signs for liquidity demand and supply (pp. 16 and 18); for all HFT order flow the small-stock coefficients change sign there and are not significant (p. 15). Lag lengths of 20 and 50 seconds are in an Internet Appendix (p. 13). Closing inventory was also valued at three other prices with similar results, which are not reported (p. 22). The Internet Appendix is not in the capture.

## Limits and open questions

- **One country, one exchange, two years.** US stocks on NASDAQ in 2008 and 2009, which the authors call "a period of relative market turbulence" (p. 38). Trades elsewhere are not seen, and the revenue figures hold only for NASDAQ trading (p. 22). The fees, the firms and the speeds are those of that time. The market rules are those of the United States throughout. Nothing bears on Switzerland; the one European reference is to another paper on NASDAQ-OMX Stockholm (p. 5).
- **Not about private traders.** nHFT lumps together everyone outside the 26 firms: institutions, the large integrated firms whose high-frequency trading is not marked (p. 6), and private individuals. The paper measures no retail trader, no day trader and no account. What it shows about the other side is a group average (this page's reading).
- **A subset of HFTs, chosen by the exchange.** 26 independent firms. The authors name the missing firms and say the results "may not be fully generalizable" if those firms trade differently (p. 6).
- **Aggregates only.** The 26 firms are one series. The firms' positions across markets are not observed, and the aggregated inventories do not look stationary in the authors' test, which is why they use order flow (p. 9).
- **Revenue is not profit, and the split is fragile.** Costs other than exchange fees are missing (p. 21). End-of-day inventories are roughly five to seven percent of volume in large stocks and closer to 30% in smaller ones, so the valuation of inventory matters, and Carrion's different method moves revenue between demand and supply (p. 22).
- **Weak results in small stocks.** For all HFT order flow the small-stock coefficients are not statistically significant (p. 15), and small-stock revenue is not distinguishable from zero after fees (p. 23).
- **Ten seconds at most.** No test of prediction looks further ahead than ten seconds (pp. 9 and 32). The paper does not say whether anything in the data predicts prices over minutes (this page's reading).
- **Predicts is not the same as can be traded.** The paper shows that HFT order flow and the order-book imbalance predict the next seconds. It does not test whether anyone else could act on either in time (this page's reading).
- **No counterfactual.** Whether prices would be less efficient, or others' costs lower, without HFTs is not shown (p. 3).
- **Slips in the document.** The trade-by-trade subsample is 45 trading days in the text (p. 14) and a "50-day subsample" in the table notes (p. 15). The text says that after fees only HFTs have positive revenue from liquidity demand (p. 22), while the table shows $60.21 for nHFTs in small stocks (p. 23). The title and the caption of Figure 4 contradict each other on whether it shows positive or negative news, and so do those of Figure 5 (pp. 30–31). The note to Table 4 calls its liquidity-supplying flows liquidity demanding (p. 18).
- **Extraction.** The capture scrambles every table and drops the figures. Each table number on this page was read from the PDF page itself. Superscripts and Greek letters are garbled in the capture.

## Feeds into

- Concepts: [[day-trading]], [[high-frequency-trading]], [[market-efficiency-and-return-predictability]], [[order-book]], [[trading-costs]]
- Not yet on any page: filed in the batch of 2026-12-25.
