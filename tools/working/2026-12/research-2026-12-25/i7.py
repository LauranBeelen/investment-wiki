import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
SE = L('yale-shiller-efficient-markets-2011', 'Shiller efficient markets lecture 2011')
SS = L('yale-shiller-corporate-stocks-2011', 'Shiller stocks lecture 2011')
SX = L('yale-shiller-exchanges-brokers-dealers-2011', 'Shiller exchanges lecture 2011')
SF = L('yale-shiller-forwards-and-futures-2011', 'Shiller futures lecture 2011')
ME = 'concepts/market-efficiency-and-return-predictability.md'; OB = 'concepts/order-book.md'; OT = 'concepts/order-types.md'
LEV = 'concepts/leverage.md'; III = 'concepts/investment-industry-incentives.md'

add_sub(ME, 'Evidence', "A lecturer's verdict: Shiller in 2011",
 'Shiller teaches the hypothesis as "you cannot beat the market, because the market has all the information in it" ('+SE+', 00:31), and calls it "a theory that is a half-truth" ('+SE+', 00:01). Tier 3: a lecture by a party to the dispute, with simulations judged by eye and no test of his own.\n\n'
 '- **Where he accepts it.** "You can\'t expect to routinely profit from information that\'s already out there." ('+SE+', 25:22). His summary of Fama\'s review of the early tests: "it\'s not uniform, there are some negative results, but the evidence is that markets are remarkably efficient" ('+SE+', 31:49).\n'
 '- **Where he does not.** His own guess is that prices are not a pure random walk but revert slowly, so that "there are profit opportunities, but they take a long time to come" ('+SE+', 1:06:01).\n'
 '- **His close.** "You can beat the market, but simple trading rules like Edwards and McGee are not powerful, short-run profit opportunities." ('+SE+', 1:07:08). The video\'s description says he concludes that the slowly reverting model fits better; in the speech he says maybe.')
add('concepts/technical-analysis.md', 'Evidence',
 '- **An academic\'s aside, without a study.** Shiller on the classic chart-pattern textbook: "Later, there were people who did look at some of Edwards and McGee\'s points, and they found some element of truth to them." ('+SE+', 46:10). He names no study, and adds: "But it\'s not going to make you rich, either." ('+SE+', 46:45). He says he asked Malkiel for the studies behind his book\'s dismissal of technical analysis: "I couldn\'t find them, where are they?" ('+SE+', 45:39). The gap for a published test of chart patterns stays open; see [[classical-chart-patterns]].')
add('concepts/sharpe-ratio.md', 'Criticisms and limits',
 '- **It can be raised without skill.** A manager judged by the ratio can lift it by selling both tails of the return distribution, through options sold far from the current price; Shiller credits a paper by Goetzmann and co-authors ('+SE+', 07:56, 08:27). His example, told from memory: an art museum lost almost all of $43 million in 2001 in a hedge fund that worked this way ('+SE+', 09:00, 09:39). The paper itself is not in the wiki.')

# order book, order types, incentives
add(OB, 'Market makers',
 '- **Broker and dealer, in a lecture.** A broker "acts on behalf of others as an agent to earn a commission" ('+SX+', 06:20), while a dealer trades "acting as a principal, not an agent, and profits from a markup" ('+SX+', 06:51). A dealer must set the spread "wide enough, that you can be picked off and still make a profit" ('+SX+', 1:02:57), which is the lecture\'s reason a spread exists at all. Tier 3, United States, April 2011, with no measured spread.')
add(OB, 'Depth: level 1 and level 2',
 '- Shiller\'s lecture gives the same picture and adds the rule of priority: the book lists unfilled orders, bids sorted downwards and offers upwards, the earlier order first at one price ('+SX+', 31:33, 33:09), and the first level shows only "the inside spread" ('+SX+', 34:42).')
add(OB, 'Routes and fees',
 '- **The rule the day trader left unnamed.** By Shiller\'s account US brokers have had to seek the best price across exchanges since the National Market System of 1975 ('+SX+', 49:19, 49:52), but "it\'s not a complete protection for customers" ('+SX+', 51:27). Under payment for order flow a dealer pays the broker for retail orders, which "may not serve the client well, because the client then might end up paying a higher price" ('+SX+', 48:48). He gives dates from memory and no figures.')
add(OT, 'Limit order',
 '- In Shiller\'s lecture a limit order gives "both quantity and price" ('+SX+', 25:45) and may be "filled or partly filled" ('+SX+', 26:51). He reports, without endorsing or testing it: "A lot of advisors say, never place a market order." ('+SX+', 28:58).')
add(OT, 'When a stop or an order does not hold',
 '- **A lecture repeats the simple view.** With a share at $100 and a stop at $80, Shiller says, "at least I know I can\'t lose more than 20% of my investment" ('+SX+', 27:56). He discusses no fill price. The broker\'s own definition above says a stop is not guaranteed a price, and it remains the stronger source on how a stop behaves; see the conflict note in this section.')
append_line(III, "One source makes a claim about where a broker's interest lies",
 'A university lecture adds the practice by name: under payment for order flow a dealer pays the broker for retail orders, which "may not serve the client well, because the client then might end up paying a higher price" ('+SX+', 48:48). The lecturer gives no figures and does not tie it to brokers that charge no commission.')

# leverage: a company's debt and futures margin
add(LEV, "A company's debt: Miller's account",
 '- **The same point in a lecture.** Shiller: "the debt leverages up the risk of the company, because you as a shareholder now are paid only after the debtors are paid" ('+SS+', 37:28).', )
add(LEV, 'How it works',
 '- **Futures margin.** A futures contract is leverage by design. In Shiller\'s invented example: "You\'re only putting up $5,000, I\'ll let you buy and sell $100,000 worth of rice." ('+SF+', 34:01). Gains and losses are settled into the margin account every day, and when it runs short, "if you don\'t put up more margin, the broker closes you out and says, here\'s your money" ('+SF+', 36:36). See [[futures]].')

newpage('concepts/futures.md', '''---
type: concept
title: Futures and forwards
aliases: ["futures", "futures contract", "forward contract", "forwards", "contango", "backwardation", "futures margin", "index futures"]
tags: [derivatives, leverage, commodities, market-structure]
created: 2026-12-25
updated: 2026-12-25
---

# Futures and forwards

A forward is an agreement between two parties to trade something at a set price on a later date. A future is the same promise turned into a standardised contract traded on an exchange. The wiki's account rests on one university lecture of March 2011 (tier 3), whose blackboard and charts are not in the capture. It gives mechanics and pricing and no data on results, contract terms or fees.

## How it works

- **What a futures market is.** Futures markets "are organized markets, like the stock market, that trade standardized contracts, representing things that will happen at future dates" ('''+SF+''', 01:38).
- **Why an exchange.** "in forward markets, which are markets between a pair of counterparties, there's always counterparty risk" ('''+SF+''', 31:55). "Futures markets get rid of counterparty risk, or essentially get rid of it." ('''+SF+''', 32:25). Buyer and seller both post margin, and "you're both making a contract with the exchange" ('''+SF+''', 37:08).
- **Margin.** A small deposit controls a large position; in the lecture's invented example $5,000 stands behind $100,000 of rice ('''+SF+''', 34:01), which is 20 times the stake (this page's arithmetic).
- **Daily settlement.** "if I've sold futures and the price goes up, they take it out of my margin account. If the price goes down, they put it into my margin account." ('''+SF+''', 36:04). When the account runs short the broker asks for more, and "if you don't put up more margin, the broker closes you out and says, here's your money" ('''+SF+''', 36:36).
- **At expiry.** "the futures price equals the spot price on the expiration date" ('''+SF+''', 46:22). S&P 500 index futures settle in cash and not by delivery ('''+SF+''', 1:08:31).

## The futures curve

- **Two shapes.** "when you have an upward slope in futures curve like that, we call that contango", and "The opposite is called backwardation, if futures prices are declining through time." ('''+SF+''', 27:43).
- **Fair value for a stored commodity.** As spoken, the futures price "is equal to 1 plus r, plus s, times the spot price" ('''+SF+''', 40:57), where r is the interest to maturity and s the cost of storage. So "This contango is a compensation for the cost of storage." ('''+SF+''', 39:55).
- **When that fails.** The formula "only holds when there's commodity in storage" ('''+SF+''', 53:12). When the curve slopes down, only users who want a buffer stock hold the commodity.
- **For a share index.** "the futures price is equal to 1 plus r minus y, times the spot price", with y the dividend yield ('''+SF+''', 1:09:37). The index curve therefore forecasts nothing: "all it reflects is fair value" ('''+SF+''', 1:11:45).

## Evidence

None measured. The lecture's prices for rice, wheat and oil were read aloud from charts that are not captured. The wiki has no source on what private investors who trade futures have earned; the studies of day traders on [[day-trading]] cover shares.

## Criticisms and limits

- **One source with a stake.** The lecturer created house price futures with an exchange in 2006 and says of the instruments that "there's nothing evil about derivatives" ('''+SF+''', 06:58). Buffett's opposite view of derivatives is on [[options]].
- **A tension inside the lecture.** He reads the rice and oil curves as forecasts and says the share index curve is none.
- **Missing.** The lecture never uses the terms clearing house or hedge, and has nothing on contract sizes, fees, taxes, or the cost of moving from an expiring contract to the next one, which is what erodes funds that hold futures; see [[volatility-funds]].
- **United States, 2011.** Nothing on European or Swiss contracts, or on what the planned broker requires as margin.

## In practice

A futures position can lose more than the deposit behind it, and the broker closes it when margin runs short; that makes futures a form of [[leverage]] before anything else (this page's reading). Under the trader rules of this repository, any strategy using them would need position limits and a loss limit in code first.

## Gaps

- An exchange's own contract specifications and margin rules, and the planned broker's margin requirements for futures.
- Evidence on the results of private investors who trade futures.
- The roll cost of holding futures over time, from a study or a fund's documents.
- The Swiss tax treatment of gains and losses on futures.

## Related

- [[options]]
- [[leverage]]
- [[volatility-funds]]
- [[trend-following-and-breakouts]]
- [[order-types]]
''')
sub('concepts/options.md', '- Futures, in the same detail.', '- Futures: the mechanics and pricing are now on [[futures]], from one lecture. Contract terms, costs and results are not in any source.')
finish()
