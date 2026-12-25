---
type: source
title: "Does Algorithmic Trading Improve Liquidity?"
aliases: ["Hendershott, Jones and Menkveld 2011"]
kind: paper
authors: ["Terrence Hendershott", "Charles M. Jones", "Albert J. Menkveld"]
publisher: "The Journal of Finance"
published: 2011
url: https://faculty.haas.berkeley.edu/hender/Algo.pdf
drive_id: 1rvDkH4jrsaFqAGHIw2rryqJVacrNrEtk
raw: raw/papers/hendershott-jones-menkveld-algorithmic-trading-2011-raw.md
status: ingested
tier: 2
ingested: 2026-12-25
tags: [paper, market-structure, algorithmic-trading, liquidity, bid-ask-spread, trading-costs, order-book, nyse, united-states]
created: 2026-12-25
updated: 2026-12-25
---

# Does Algorithmic Trading Improve Liquidity?

A 33-page article by Terrence Hendershott of the Haas School of Business at the University of California, Berkeley, Charles M. Jones of Columbia Business School and Albert J. Menkveld of VU University Amsterdam (p. 1). It asks whether trading by computer program made shares on the New York Stock Exchange (NYSE) cheaper to trade, and it uses a change in how the exchange published its quotes in 2003 to separate cause from coincidence. The version is the journal's typeset article: the first page carries the line "THE JOURNAL OF FINANCE • VOL. LXVI, NO. 1 • FEBRUARY 2011" (p. 1), the pages carry the journal's name and the article's title as running heads, and they are numbered 1 to 34, the last one blank (pp. 2, 3 and 34). Nothing in the document calls it a draft, a working paper or an author's version. The file was taken from the first author's faculty page at berkeley.edu, the address in the capture's header. Two facts about the file that are not statements of its text: the capture's header records the file's author field as *vikas k kumarTechbooks*, which is none of the three authors, and the PDF's metadata, read from the PDF on 2026-12-25, give a creation date of 14 December 2010, two months before the issue date. That fits a typesetter's file; the document does not say whether anything changed before printing (this page's reading). An Internet Appendix that the article cites for several of its checks is not in the file (p. 7). Text captured on 2026-12-25 in [[hendershott-jones-menkveld-algorithmic-trading-2011-raw]].

**Tier 2 because:** it is a research article in The Journal of Finance with its data, its instrument, its regressions and their t-values set out. The article does not mention referees; that the journal is peer-reviewed is general knowledge (unsourced).

**Conflicts of interest:** none known of a financial kind. The exchange whose rule change is studied supplied the order data, people there described how the rollout was decided, and the paper was presented there (pp. 1 and 14). The authors thank the NASDAQ Economic Advisory Board among those who commented (p. 1). Hendershott acknowledges support from the National Science Foundation, the Net Institute, the Ewing Marion Kauffman Foundation and a centre at his own school, and Menkveld a grant from his university (p. 1). No trading firm is named as a funder.

**How to use it:** as measured spreads on NYSE shares by size of company for December 2002 to July 2003, with their fall from 2001 to 2005, and as a causal estimate that more algorithmic trading narrowed spreads in the largest NYSE shares in 2003. It cannot support a claim about small companies, about falling or turbulent markets, about the whole cost of a large order, about what a private investor paid with commission included, or about any market after 2005.

## Summary

Algorithmic trading means that a computer program decides when and how to send, change and cancel orders. From 2001 to 2005 it grew fast on the NYSE, and over the same years spreads fell in companies of every size. The two trends prove nothing by themselves, because traders choose when to use programs and may choose liquid markets. The authors therefore use an event. In 2003 the NYSE began to send out its best bid and offer automatically whenever its order book changed, where specialists' clerks had typed the quotes by hand. The change, called autoquote, reached different shares on different dates. The few seconds it saved mattered to programs and hardly to people. Comparing shares already switched with shares not yet switched isolates the effect of more algorithmic activity.

For the largest two fifths of NYSE companies the result is clear: more algorithmic trading narrowed both the quoted spread and the spread actually paid. The whole of the narrowing came from adverse selection, the part of the spread that pays liquidity suppliers for trading against better-informed counterparties. Prices moved less after a trade, and more of the news reached prices through changed quotes. What suppliers kept for themselves went up, which the authors did not expect and read as a passing advantage of the algorithms that already existed. The amount on offer at the best price fell, by less than the spread narrowed. For the smaller three fifths of companies nothing reliable was found.

Two things make the paper useful here beyond its main question. It tabulates what a trade on the NYSE cost, measured from the midpoint of the quote, by size of company: 3.63 basis points for the largest fifth and 14.50 for the smallest, December 2002 to July 2003. And it states its own limits plainly. The period was calm and prices were rising. The authors do not know whether algorithmic liquidity holds up in a falling market, and they did not measure what a large order costs as a whole.

## Key claims

### What algorithmic trading is, and why its effect is not obvious

- **Definition.** Algorithmic trading is "the use of computer algorithms to automatically make certain trading decisions, submit orders, and manage those orders after submission" (p. 1).
- **How much of it.** From near zero in the mid-1990s it is "thought to be responsible for as much as 73 percent of trading volume in the United States in 2009" (p. 1). The footnote gives a Financial Times article of 29 July 2009 as the source and says the figure is an estimate for high-frequency trading, which is one part of algorithmic trading (p. 1).
- **Who uses it.** Hedge funds and broker-dealers that supply liquidity, order routers that choose a trading venue, statistical arbitrage funds, and institutions that trade a large quantity bit by bit (pp. 1–2).
- **What it replaced.** A pension fund buying 30,000 shares of IBM once hired a broker-dealer to find a counterparty for the whole block, or a floor broker to work the order by hand through the day. A program now cuts the order into pieces (p. 2).
- **Both sides of the market.** Algorithms use limit orders and marketable orders, so at times they supply liquidity and at times they take it (p. 2).
- **Why it could help.** If programs supply liquidity more cheaply, competition among suppliers grows and it costs less to trade without waiting (p. 3).
- **Why it could hurt.** A limit order that rests in the book is an option given to other traders. If programs get better at picking off such orders, suppliers must quote wider to be paid for it. The authors name the risk of "an unproductive arms race" between the two sides (p. 3).
- **Standing orders as free options.** The related research they review starts from the same idea: "These standing orders provide free trading options to other traders." (p. 4).
- **Short-lived orders.** One study they cite found that by 2004 a large number of limit orders on one electronic trading platform were cancelled within two seconds (p. 5).
- **First test.** They call the paper "the first empirical analysis of this question" (p. 3).

### How it is measured

- **No direct record.** The data do not show whether a program sent a given order (p. 6).
- **The proxy.** Electronic message traffic: order submissions, cancellations and trade reports in the NYSE's SuperDOT system. Specialists' own quotes and orders handled by hand on the floor are left out (p. 6).
- **Scaled by volume.** The measure used in the tests is the negative of dollar volume, in hundreds of dollars, per electronic message. It rises when the same volume comes with more messages (pp. 8 and 18).
- **Mostly liquidity supply.** Because of the scaling the measure moves mainly with limit orders sent and cancelled, so it picks up algorithmic supply of liquidity above all (p. 3).
- **Growth.** In the largest fifth of NYSE stocks by market value, the average stock saw about 35 messages a minute at the start of 2001 and about 250 by the end of 2005. Volume per message fell from about $7,000 to about $1,100 over the same years (p. 7).
- **An industry voice.** A NASDAQ executive, quoted from a trade paper of March 2007, says orders per execution had risen from one to "20- to 30- to 50-to-one" (p. 6).

### What a trade cost: spreads on NYSE shares by size of company

- **Half-spreads.** Every spread in the paper is a half-spread: the cost of one trade measured from the midpoint between bid and ask, in basis points of that midpoint, averaged with each trade weighted by its number of shares (p. 7). A purchase and a later sale together cost two half-spreads (this page's arithmetic).
- **Effective.** The effective half-spread is the distance between the price of the trade and the midpoint of the quote at that moment (pp. 7 and 10). The paper does not define the quoted half-spread; half the gap between the best bid and the best ask is the usual meaning (unsourced).
- **Why effective is the better measure here.** On the NYSE "specialists and floor brokers are sometimes willing to trade at prices within the quoted bid and ask prices" (p. 10).
- **Two parts.** The effective half-spread is the sum of the realized half-spread and the adverse selection part. The first is what a liquidity supplier keeps if the position can be closed at the midpoint five minutes later. The second is how far the midpoint has moved in the direction of the trade after five minutes, also called the price impact (p. 11).

Means by fifth of market value, 1,082 NYSE stocks, daily data from December 2002 to July 2003 (p. 17):

| | Q1, largest | Q2 | Q3 | Q4 | Q5, smallest |
|---|---|---|---|---|---|
| Market value, $ billion | 28.99 | 4.09 | 1.71 | 0.90 | 0.41 |
| Share price, $ | 40.01 | 32.05 | 25.86 | 23.93 | 16.41 |
| Quoted half-spread, basis points | 5.19 | 6.82 | 9.17 | 11.68 | 19.89 |
| Effective half-spread, basis points | 3.63 | 4.79 | 6.56 | 8.46 | 14.50 |
| Realized half-spread, 5 minutes, basis points | 1.21 | 1.44 | 1.88 | 1.97 | 4.34 |
| Adverse selection, 5 minutes, basis points | 2.42 | 3.35 | 4.69 | 6.50 | 10.16 |
| Quoted depth, $1,000 | 71.22 | 41.85 | 31.43 | 24.12 | 15.76 |
| Average trade, $1,000 | 37.56 | 19.41 | 13.06 | 9.73 | 6.61 |
| Daily volume, $ million | 94.71 | 24.09 | 10.12 | 5.32 | 2.17 |
| Electronic messages a minute | 119.30 | 53.90 | 29.81 | 19.33 | 10.44 |
| Specialist participation rate, % | 13.07 | 12.97 | 13.08 | 13.73 | 15.84 |

- **By size.** The effective half-spread of the smallest fifth was 4.0 times that of the largest, and the quoted half-spread 3.8 times (this page's arithmetic).
- **What smallest means here.** The smallest fifth are still NYSE companies worth $0.41 billion on average, each traded at least 21 times on every day of the eight months (pp. 16–17).
- **In cents.** For the largest fifth the paper converts the quoted half-spread of 5.19 basis points, at the average share price of $40.01, into 2.1 cents (p. 22).
- **Buying and selling again.** Two effective half-spreads come to 7.26 basis points, or 0.07%, in the largest fifth and 29.0 basis points, or 0.29%, in the smallest, December 2002 to July 2003 (this page's arithmetic). Commission is not in these figures, nor is any move in the price that a large order causes while it is worked (this page's reading).
- **Inside the quote.** In both the largest and the smallest fifth the average trade paid about seven tenths of the quoted half-spread (this page's arithmetic).
- **Mostly adverse selection.** Adverse selection made up two thirds of the effective half-spread in the largest fifth and 70% in the smallest (this page's arithmetic).

### Spreads over time, 2001 to 2005

- **The sample.** 943 NYSE common stocks that were present throughout, monthly from February 2001 to December 2005, all after US prices moved to one-cent steps (pp. 5–6).
- **Direction.** "Figure 2 shows quite clearly that our measures of liquidity are generally improving over the sample period" (p. 10).
- **Not smoothly.** Spreads jumped in 2001 and in 2002, at times of sharp falls in share prices and of higher volatility (p. 10).
- **Flattening at the end.** Proportional spreads "have declined sharply but appear to asymptote near the end of the sample period", as more and more stocks are quoted at the smallest possible spread of one cent (p. 7).
- **Where the narrowing came from.** Both parts of the spread fell from 2001 to 2005. Depending on the size group, 75% to 90% of the narrowing came from a smaller price impact, that is from less adverse selection (p. 11).
- **Depth.** After the smallest price step fell to one cent in early 2001, the amount on offer at the best quote "shrank dramatically" (p. 13).

The paper prints these series only as graphs. The values below were read by eye from the two graphs of Figure 2 in the PDF. The figure is not in the capture, and each value is good to about half a basis point (this page's reading; pp. 9–10):

| Half-spread, basis points | Q1, largest | Q2 | Q3 | Q4 | Q5, smallest |
|---|---|---|---|---|---|
| Quoted, start of 2001 | about 10 | about 15 | about 20 | about 28 | about 41 |
| Quoted, end of 2005 | about 3 | about 4 | about 5 | about 6 | about 12 |
| Effective, start of 2001 | about 7 | about 11 | about 15 | about 21 | about 30 |
| Effective, end of 2005 | about 2 | about 2.5 | about 3 | about 4 | about 8 |

- On these readings both spreads fell by roughly 70% to 80% in every size group over the five years, and the smallest fifth stayed about four times as dear as the largest (this page's arithmetic).

### The natural experiment: autoquote

- **Before.** Specialists were responsible for sending out the best bid and offer by hand, and their clerks could barely keep up. Software sent an updated quote without them only after 30 seconds (p. 13).
- **The change.** Under autoquote a new quote went out automatically whenever the limit order book changed in a way that mattered (p. 13).
- **Why the exchange did it.** To free specialists and clerks for a new quote for large size, at least 15,000 shares as a rule. That quote was almost never used and was dropped in July 2005 (pp. 13–14).
- **Why it singles out programs.** A speed-up of a few seconds gave algorithms new information and "would be unlikely to directly affect the trading behavior of slower-reacting humans" (p. 13).
- **How an order reached the new quote.** With a market order, a limit order priced to trade at once, or the NYSE's automatic execution facility, which took limit orders of 1,099 shares or less (pp. 13–14).
- **Staggered.** It began on 29 January 2003 with six active large-company stocks. Over 200 more followed in the next two months, and all the rest on 27 May 2003. The order had been fixed in late 2002 (p. 14).
- **Not random.** Early stocks tended to be active and large, and by the account of people at the NYSE were chosen "mainly because the specialist assigned to that stock was receptive to new technology" (p. 14).
- **Other things unchanged.** Specialists kept their other advantages, and the NYSE's share of trading stayed at about 80% (p. 13).
- **It did raise message traffic.** Autoquote added 2.135 messages a minute per stock on average, 6% of the 36 a minute of December 2002, and 6.286 in the largest fifth (p. 18).
- **By size group.** It raised the scaled measure reliably in the first, second, third and fifth size groups and not in the fourth (p. 18). The text says "in all but the smallest quintiles" (p. 18).
- **Strength of the instrument.** The F statistics range from 5.88 to 7.32, which the authors judge clear of a weak-instrument problem (p. 18).

### The causal estimates: spreads and depth

Effect of one more unit of the measure, that is $100 less volume per electronic message, estimated with autoquote as the instrument. 1,082 NYSE stocks, 2 December 2002 to 31 July 2003, t-values in brackets (p. 20):

| Effect on | Q1, largest | Q2 | Q3 | Q4 | Q5, smallest |
|---|---|---|---|---|---|
| Quoted half-spread, basis points | −0.53 (−3.23) | −0.42 (−2.21) | −0.43 (−1.44) | −0.21 (−0.06) | 9.92 (1.22) |
| Effective half-spread, basis points | −0.18 (−2.67) | −0.32 (−2.23) | −0.35 (−1.56) | −1.67 (−0.42) | 4.65 (1.16) |
| Quoted depth, $1,000 | −3.49 (−2.51) | −1.43 (−1.16) | −1.99 (−1.07) | 15.60 (0.39) | 0.61 (0.19) |

- **How large.** In the largest fifth an ordinary swing in the measure, one standard deviation within a stock or $454 of volume per message, goes with a quoted half-spread narrower by 2.41 basis points. The authors call that "nearly a 50% decline" from the mean of 5.19 (pp. 19 and 22).
- **For the spread actually paid.** The same swing times the coefficient of 0.18 is 0.82 basis points, a little under a quarter of the mean effective half-spread of 3.63 in the largest fifth (this page's arithmetic).
- **A plain before-and-after check.** With the autoquote switch itself in the regression, quoted half-spreads in the largest fifth were 0.50 basis points narrower after the switch (t = −9.18) and effective half-spreads 0.17 narrower (t = −4.33). Effective half-spreads narrowed by 0.21 and 0.23 in the second and third fifths. These results are described and not tabulated (p. 22).
- **Smaller companies.** From the third fifth down the estimate cannot be told from zero. The authors offer two reasons: most small stocks switched on the last date, which leaves little to compare, or programs were little used in them (p. 22).
- **Their own summary.** "There are no significant effects for smaller-cap stocks, but our instrument is weaker there, so the problem may be a lack of statistical power." (p. 3).
- **Depth fell too.** In the largest fifth one more unit cut the quoted spread by 10% and the quoted depth by about 5%. A small trader "is unaffected by the depth reduction and is unambiguously better off with the narrower spread", and one who trades the whole average depth of $71,220 is "probably better off as well" (p. 22).
- **By size of trade.** In the largest fifth the effect on the effective half-spread was −0.12 for trades of 100 to 499 shares (t = −3.06), −0.22 for 500 to 1,999 (t = −3.25), −0.25 for 2,000 to 4,999 (t = −2.76), −0.11 for 5,000 to 9,999 (t = −1.31) and −0.04 for larger trades (t = −0.45) (p. 21).
- **So only smaller trades.** The narrowing is reliable for trades below 5,000 shares and not for larger ones (p. 22).
- **Large orders are not measured.** The data are single trades and not whole orders. If programs split large orders further, then even with a narrower spread on each trade "the aggregate price impact of the entire order could increase" (pp. 22–23).

### Who gained: suppliers' revenue and adverse selection

Effect of one more unit of the measure on the two parts of the effective half-spread, five minutes after the trade, in basis points. Same sample and period, t-values in brackets (p. 21):

| Effect on | Q1, largest | Q2 | Q3 |
|---|---|---|---|
| Realized half-spread | 0.35 (3.52) | 0.76 (3.97) | 1.03 (2.06) |
| Adverse selection | −0.53 (−3.56) | −1.07 (−4.08) | −1.39 (−2.06) |

- **Suppliers lost less and kept more.** Adverse selection fell by more than the spread narrowed, and the realized spread rose. Nothing is significant in the two smallest fifths (pp. 21 and 23).
- **The same after 30 minutes.** For the largest fifth the two effects are 0.33 (t = 2.82) and −0.51 (t = −3.43) (p. 21).
- **Not what they expected.** "The results are somewhat surprising." They had expected programs to compete suppliers' revenue down. Instead suppliers as a group "were able to capture some of the surplus created by autoquote" (p. 23).
- **It did not last.** Suppliers' revenue rose while autoquote came in during the first half of 2003 and fell in the second half (p. 23).
- **Their explanation.** Existing algorithms had a head start, since new ones take time and money to build. Of that market-power reading they say "we do not have any additional evidence to support it" (p. 30).
- **Not the specialists.** With more algorithmic trading the specialist's share of trading in the largest fifth fell, by 0.59 points per unit (t = −2.22), so other suppliers took the gain (pp. 23–24).
- **Smaller trades.** One more unit cut the average trade by $2,040 in the largest fifth (t = −4.64) and by $800 in the second (t = −3.23). The authors read this as support for the common view that algorithmic trading is one cause of smaller trades (p. 24).

### How prices take in news

- **The method.** A statistical model of quotes and trades assigns every price move to one of two kinds: tied to a recent trade, or not (p. 25).
- **A trade moved the price less.** One more unit of the measure cut the lasting price move after a trade by 0.54 basis points in the largest fifth (t = −3.50), 1.21 in the second (t = −4.05) and 1.44 in the third (t = −2.08), December 2002 to July 2003 (p. 29).
- **News arrived through quotes.** In the two largest fifths the part of daily price variation tied to trades fell, by 0.22 (t = −2.62) and 0.26 (t = −3.08), and the part not tied to trades rose, by 0.12 (t = 2.48) and 0.13 (t = 2.36) (p. 29).
- **Scale.** An ordinary swing in the measure cut the daily standard deviation of trade-related returns in the largest stocks by 1.00 percentage point, which is of the same order as its level (p. 28).
- **Their reading.** A program watches public information at almost no extra cost and moves its limit orders before they go stale. More news then reaches the price through a changed quote and less through a trade against an out-of-date order (pp. 28 and 30).
- **Their example.** When the S&P futures price jumps, a program quoting IBM cancels its sell order and posts a higher one before an index arbitrageur can take it (p. 28).

### The authors' conclusions and caveats

- **Conclusion.** "Our results suggest that AT lowers the costs of trading and increases the informativeness of quotes." (p. 31).
- **A calm period.** Share prices were generally rising over the whole sample, and markets were "fairly quiescent" while autoquote came in (p. 31).
- **Falling markets are untested.** "it remains an open question whether AT and algorithmic liquidity supply are equally beneficial in more turbulent or declining markets" (p. 31).
- **Machines can be switched off.** Like NASDAQ market makers who did not answer their telephones in the crash of 1987, "algorithmic liquidity suppliers may simply turn off their machines when markets spike downward". They name 2007 and 2008 as the years on which to test it (p. 31).
- **Large institutions.** Some complain that thinner depth makes large trades costly, and the authors grant that algorithmic trading has "contributed to the decline in depth". They hope that venues where large orders look for a counterparty without showing themselves, which they call dark pools, will make up for part of it (p. 31).
- **For exchanges and regulators.** The benefit rests on lively competition among algorithmic suppliers. Exchanges can attract them with cheap data, with room for their servers in the exchange's data centre and with order types such as pegged orders (p. 31).
- **The assumption nobody can test.** The causal reading rests on the "intuitively appealing but ultimately untestable assumption" that autoquote changed liquidity only through algorithmic trading (p. 16).
- **No direct view of the algorithms.** "Unfortunately, no U.S. stock exchange has yet been able and willing to identify AT." A study of the German exchange, where such orders can be identified, finds that algorithms supply more liquidity when spreads are wide (p. 30).

## Evidence and method

- **Two samples.** For the trends: a monthly panel of 943 NYSE common stocks from February 2001 to December 2005 (pp. 5–6). For the tests: a daily panel of 1,082 NYSE stocks from 2 December 2002 to 31 July 2003, which is 167 trading days (pp. 16–17).
- **Filters.** Stocks with an average price under $5 or over $1,000 are dropped. The second sample keeps only stocks with at least 21 trades on every day. Every variable is capped at its 0.05% and 99.95% points (pp. 6 and 16).
- **Sources.** Trades and quotes from the TAQ database, prices and shares outstanding from CRSP, and message counts from the NYSE's System Order Data, which the exchange supplied (pp. 1 and 17).
- **How a trade's side is decided.** By the method of Lee and Ready, with the quote in force at the time of the trade (p. 10).
- **How spreads are averaged.** For each stock and day across all NYSE trades, weighted by shares, then a simple average of the days in a month (p. 10).
- **The test.** A regression of each liquidity measure on the algorithmic trading measure, with a fixed effect for each stock, a dummy for each day, and turnover, volatility, the inverse of the share price and the logarithm of market value as controls. The autoquote dummy stands in for the algorithmic trading measure as the instrument. Each size group is estimated separately (p. 19).
- **Why this identifies the effect.** With stock and day effects the comparison is between stocks already on autoquote and stocks not yet on it, so market-wide changes drop out (pp. 14 and 16).
- **Table I** gives the means by size group (p. 17). **Table II** shows what autoquote did to message traffic and to the control variables (p. 18). **Table III** gives the effects on spreads and depth, by trade size and by part of the spread (pp. 20–21). **Table IV** covers turnover, the number and size of trades and the specialist's share (p. 24). **Table V** covers the price move after a trade and the two kinds of price variation (p. 29).
- **Checks the authors report.** The results are nearly the same without the controls (p. 19), with messages scaled by the number of trades, unscaled, or with cancellations alone (p. 7), without turnover as a control (p. 24), and with a second method of splitting the spread (p. 25).
- **Nothing else moved with autoquote.** Table II shows no consistent relation between the switch and turnover, volatility or the share price (pp. 18–19).
- **Checks on the instrument.** Day-to-day shocks to a stock's spread die out fast, with an average persistence of 0.18, and stocks did not show unusual spreads just before they switched (p. 15). The authors also judge it unlikely that autoquote merely made recorded quotes less stale (pp. 15–16). Most of these checks are in the Internet Appendix and cannot be read here.
- **Figures.** Message traffic and the measure (p. 8), spreads and depth (pp. 9–10), the two parts of the spread (p. 12), the rollout (p. 14) and the price-discovery series (pp. 27–28). None is in the capture.

## Limits and open questions

- **One exchange, one country.** NYSE-listed shares, traded on an exchange that still had specialists and a floor and held about 80% of the trading in its shares (p. 13). Nothing bears on Switzerland.
- **Dated.** The trends end in 2005 and the test covers eight months of 2002 and 2003. The authors stop in 2005 because the NYSE's structure changed soon after (p. 5). The paper is more than twenty years behind the market as it stands (this page's reading).
- **Reliable only for large companies.** Spreads narrow significantly in the two largest fifths. For the rest the paper shows no effect and cannot say whether there is none (p. 22).
- **A proxy.** Message traffic is not algorithmic trading, and the scaled measure follows liquidity supply more than liquidity taking (pp. 3 and 6).
- **The causal step is an assumption.** See above (p. 16).
- **Not a private investor's cost.** The spreads are averages over all NYSE trades weighted by shares, in a market where the average trade in the largest fifth was $37,560 (p. 17). They leave out commission and say nothing about trades sent to other venues (this page's reading).
- **Large orders.** The effect on trades of 5,000 shares or more is not reliable, and the whole cost of an order worked in pieces is not observed (pp. 22–23).
- **Calm, rising markets.** The authors' own caveat (p. 31).
- **Survivorship in the trends.** Keeping only stocks present for all five years could overstate the improvement if stocks that disappeared were less liquid. The authors say the same pattern shows without the requirement and cite another paper for it (p. 6).
- **The rise in suppliers' revenue is unexplained.** Market power is offered and not shown (p. 30).
- **The 73% figure** is a press estimate for high-frequency trading in 2009 and not a finding (p. 1).
- **Slip: the definition of the measure.** One passage defines it as the number of electronic messages per $100 of trading volume (p. 7). The caption of Figure 1, Table I and the later text all use the reverse, the negative of dollar volume in hundreds per message (pp. 8, 17 and 18). The tables are in the second form, and this page follows them.
- **Slip: which size group.** The text says autoquote raised algorithmic trading in all but the smallest groups. In Table II the one coefficient that is not significant is the fourth group's, 0.029, and the smallest group's, 0.219, is (p. 18; this page's reading).
- **Slip: the stars.** The table notes say one and two stars mark the 95% and 99% levels. Coefficients with t-values of 1.66 to 1.94 carry one star and those from 1.98 up carry two (pp. 20, 21, 24 and 29). Those are the usual thresholds for 90% and 95% (unsourced). The t-values are given in the tables above so that the reader can judge.
- **Slip: trade sizes in the second fifth.** The text says the effective spread narrows significantly for all trade sizes below 5,000 shares in the larger groups (p. 22). In the second fifth the coefficient for trades of 2,000 to 4,999 shares has a t-value of −1.42 (p. 21).
- **Slip: depth in Figure 2.** For the largest fifth the graph of quoted depth reads about 650 to 800 in the first half of 2003 on an axis labelled in thousands of dollars. Table I and the text give $71,220 for the same months (pp. 9, 17 and 22). The two differ by a factor of ten, which the different samples cannot explain, so no depth level is taken from the graph (this page's reading).
- **Extraction.** The five figures are not captured. Tables I, III and V are printed sideways and come out as loose numbers in a scrambled order, the equations are garbled, and variable names lose their underscores. Every table figure above was read from the PDF page.

## Feeds into

- Concepts: [[high-frequency-trading]], [[order-book]], [[order-types]], [[trading-costs]]
- Not yet on any page: filed in the batch of 2026-12-25.
