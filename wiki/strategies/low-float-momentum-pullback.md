---
type: strategy
title: Momentum pullback in low-float news stocks
aliases: ["bull flag entry", "first candle to make a new high", "small-cap momentum day trade", "Cameron's momentum setup"]
status: idea
approach: trading
instruments: [stocks]
horizon: intraday, minutes
tags: [trading, day-trading, momentum, pullback, small-caps, order-book]
created: 2026-12-09
updated: 2026-12-19
---

# Momentum pullback in low-float news stocks

A day-trading setup pieced together from two recordings by one course seller, Ross Cameron. Pick a small company's share that is up sharply on news with unusual volume and few shares available to trade. Wait for the rise to pause. Buy the first one-minute candle that makes a new high, with a stop at the low of the pause, and sell part of the position as it rises.

**Status: idea.** Both sources are tier 4. The screen comes from his book of 2024, which gives no entry or exit. The entry and stop come from a video of 2016, in one sentence each, with the patterns named and not defined. The page exists, as the owner chose, because the two together are the second setup in the wiki that states an entry, a stop and a target, and the first with a screen for what to trade. That makes it a candidate for a first test. Nothing supports the claim that it makes money, and the only data in the wiki on people who were taught by this seller runs against it. It is not precise enough to code. Under the trader rules in `CLAUDE.md` it would need the status `backtested` before any paper trading.

Combining a screen of 2024 with an entry of 2016 is this page's own step. He does not present them together in either source, and his screen changed between the two.

## Thesis

Why it should work, as the seller argues it:

- **A thin order book.** A share with few shares available to trade and few standing orders moves far on little buying: 50% to 100% in a day when demand is strong ([[cameron-level-2-market-data|Cameron Dec 2016]], 09:23–09:54). See [[order-book]].
- **News brings the buyers.** Breaking news is what brings "thousands and thousands" of traders into one share on one day ([[cameron-level-2-market-data|Cameron Dec 2016]], 07:20).
- **Short sellers are forced to buy.** In a share that is up 100%, those who sold it short are deep in loss and buy back, some through a broker closing their position after a margin call. That adds to the buying ([[cameron-level-2-market-data|Cameron Dec 2016]], 31:15–31:45). See [[short-selling]].
- **The machines step aside.** Market-making algorithms "turn off" when volatility rises, he says, so that day traders trade "without competing against institutional traders" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:15:55–2:16:27).

Who is on the other side, on his own description: other traders in the same share. He calls these stocks "a breeding ground for irrational trading" and aims to "capitalize on FOMO", the fear of missing out ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:51:25–3:51:56). The buyer of the first new high needs later buyers at higher prices. The source gives no reason why the one who follows this rule is the earlier buyer and not the later one.

How the wiki's practitioners bear on it:

- Adam Grimes trades pullbacks in a trend as his main trade, on daily charts and by judgment, and says exact rules for them are "impossible" to give ([[rayner-adam-grimes-interview|Grimes 2023]], 56:24–56:56, 1:04:40–1:05:44). He calls day trading "the hardest trading to do" ([[rayner-adam-grimes-interview|Grimes 2023]], 1:38:57–1:39:28). See [[price-action-patterns]] and [[day-trading]].
- A second tutorial enters a pullback on a double bottom at a broken level. See [[pullback-to-broken-swing-level]].

## Rules

| Element | As stated | How far it is a rule | Where |
|---|---|---|---|
| Move on the day | Up over 10% on the previous close; elsewhere "already up 15 to 20% or more" | Two figures | [[cameron-how-to-day-trade-audiobook\|Cameron book 2024]], 1:18:44, 3:46:45 |
| Volume | At least twice the share's average daily volume | Exact, once the averaging period is chosen | [[cameron-how-to-day-trade-audiobook\|Cameron book 2024]], 1:18:44, 3:59:49 |
| Price | $2 to $10, not over $20 | Exact | [[cameron-how-to-day-trade-audiobook\|Cameron book 2024]], 1:18:44 |
| News | News or another catalyst that day | Judgment. Which news counts is not said | [[cameron-how-to-day-trade-audiobook\|Cameron book 2024]], 1:18:44–1:19:16 |
| Float, 2024 | Under 50 million shares, preferably under 20 million | Exact | [[cameron-how-to-day-trade-audiobook\|Cameron book 2024]], 1:19:16 |
| Float, 2016 | Under 100 million, "ideally under 10 million" | Exact, and different | [[cameron-level-2-market-data\|Cameron Dec 2016]], 13:01 |
| Time of day | About 7:30 to 11:30 a.m. US Eastern | Exact | [[cameron-how-to-day-trade-audiobook\|Cameron book 2024]], 1:42:04, 3:44:42 |
| Chart | One-minute candles, with a five-minute chart beside | Exact | [[cameron-level-2-market-data\|Cameron Dec 2016]], 41:10–41:41 |
| Pattern | A "bull flag" or a "flat top breakout" | Named only | [[cameron-level-2-market-data\|Cameron Dec 2016]], 41:41, 49:57–50:27 |
| Entry | "The first candle to make a new high" after a pullback | Close to a rule. What the high is measured against is not said | [[cameron-level-2-market-data\|Cameron Dec 2016]], 41:10, 47:22–47:53 |
| Order | A limit order, placed with one click and no confirmation step | Exact in kind. The limit price is not said | [[cameron-level-2-market-data\|Cameron Dec 2016]], 16:39, 40:08 |
| Stop | "The low of the pullback" | Exact once the pullback is defined | [[cameron-level-2-market-data\|Cameron Dec 2016]], 41:10 |
| Target | Twice the amount risked. Half and whole dollars serve as price targets | Two versions | [[cameron-level-2-market-data\|Cameron Dec 2016]], 49:27, 37:32 |
| Partial exit | Sell part once in profit, "into strength". Three quarters in one example | Judgment | [[cameron-level-2-market-data\|Cameron Dec 2016]], 45:47, 46:50–47:22 |
| Adding | Buy more when the share strengthens | Judgment | [[cameron-level-2-market-data\|Cameron Dec 2016]], 34:26, 45:47 |
| Order-book signals | Buy more on a very large bid; sell on a very large offer; buy as a large offer is used up | By eye. No size threshold is given | [[cameron-level-2-market-data\|Cameron Dec 2016]], 33:56, 35:29–36:00, 39:05 |
| Loss limits | A maximum loss per trade and per day, held by the broker as well | Exact in form. See [[position-sizing]] | [[cameron-how-to-day-trade-audiobook\|Cameron book 2024]], 2:59:04, 3:01:07–3:01:40 |
| Direction | Long only. He advises beginners against selling short | Exact | [[cameron-how-to-day-trade-audiobook\|Cameron book 2024]], 2:24:14 |

Not specified by either source:

- What a pullback is: how many candles, how deep, and when it is over. The same goes for the bull flag and the flat top.
- What "a new high" is measured against: the candle before, or the high of the whole move.
- The limit price of the entry order, and what happens if it does not fill.
- Which target governs. Selling part "into strength" and holding for twice the risk cannot both be the exit for the same shares.
- Whether buying ahead of a whole or half dollar is a second setup or part of this one ([[cameron-level-2-market-data|Cameron Dec 2016]], 28:09, 44:46–45:17).
- How large an order must be to count as a signal, and how it is weighed against the chart.
- Which float limit applies.
- What makes a market "hot" or "cold", which he uses afterwards to explain why the same trades won or lost.
- How long to hold, and what cancels a setup.
- What is done in and around a halt. He buys just before one in a recording ([[cameron-level-2-market-data|Cameron Dec 2016]], 42:12–42:42).
- Position size as a share of the account.
- Costs.

He says he keeps the detail back. The video is the "cliffnotes version" with the depth kept for paying students, and the book's trading plan goes to members ([[cameron-level-2-market-data|Cameron Dec 2016]], 02:36–03:07; [[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 4:19:26).

## Evidence

None for the setup. What the wiki holds around it:

- **His own results, as he states them.** About $210,000 in the 12 months to December 2016, "trading two hours a day" ([[cameron-level-2-market-data|Cameron Dec 2016]], 50:27). Later figures are on [[ross-cameron]]. They are his own, read from captions and unverified, and a seller's results say nothing about what a buyer achieves.
- **Five recorded trades, all winners,** chosen by him ([[cameron-level-2-market-data|Cameron Dec 2016]], 28:09–48:56).
- **A statistic asserted.** "I know statistically that we get a quick snap" when the price passes a large sell order ([[cameron-level-2-market-data|Cameron Dec 2016]], 39:05). No count is shown.
- **His customers, as a regulator alleges.** The company's simulator records for November 2020 to March 2021 showed 74% of accounts losing money and 10% earning more than $90 ([[ftc-v-warrior-trading-2022|FTC complaint 2022]], para. 82). The complaint does not say which setups those customers traded, the period is four years after the video, and it is an allegation in a case settled without a ruling. It is still the only data in the wiki on people taught by this seller.
- **His own automation failed.** A coded version of his rules made $20,000 in a 30-day backtest and failed with real orders, on slippage and on orders that never filled ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 1:04:19–1:07:23). See [[backtesting-pitfalls]].
- **His own largest losing day.** On 12 January 2021 he lost about $65,000 trading shares of this kind, and says the strategy was sound and his execution at fault ([[cameron-biggest-red-day|Cameron Jan 2021]], 02:18–02:50, 48:40). One of the losses came from buying before the entry signal: he bought "to anticipate the first 1-minute make a new high", and the candle made no new high ([[cameron-biggest-red-day|Cameron Jan 2021]], 12:14). See [[cameron-rules-against-practice]].

## Failure modes and costs

- **Fills.** His own account of the failed automation is the first warning: in fast shares the price paid is worse than the price wanted, and some orders do not fill at all, among them the best trades ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 1:05:52–1:06:53).
- **The spread.** One of his recordings shows a 20 cent spread on a share near $5 ([[cameron-level-2-market-data|Cameron Dec 2016]], 28:39). The book's aim is 10 to 15 cents a share a day ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 3:54:32–3:55:05). A spread of that size is larger than the aim (this page's arithmetic).
- **Commission and venue fees, at the planned broker.** On its all-in plan US shares cost USD 0.005 a share, with a minimum of USD 1.00 an order and a maximum of 1% of the trade value ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 480 and 485–486). Its own example: 1,000 shares at USD 0.25 cost USD 2.50 ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 508). It warns that for shares under USD 2.50 its routing may pick "an exchange with a better quoted price but with substantially higher fees" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 584). Buying and selling 1,000 shares at USD 5 comes to USD 10 on that plan, one cent a share, against the book's aim of 10 to 15 cents (this page's arithmetic).
- **Halts.** A halted share cannot be sold, and "it could reopen far below your maximum acceptable loss" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:57:00). These are the shares that halt most. See [[order-types]].
- **A halt, in figures.** In one share that day he was halted on the way down and sold when trading resumed for a loss of about $12,000. Had the order not filled, he says, 10,000 shares "could have been a $70,000 loss" ([[cameron-biggest-red-day|Cameron Jan 2021]], 19:00–19:32).
- **Stops outside regular hours.** At the planned broker a stop in US shares that the broker holds triggers only while the primary exchange is in regular hours, unless the order is set to work outside them ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], paras. 9 and 177). This page's data list includes the hours before the regular session, so by default a stop would wait there (this page's reading).
- **It works in some markets and not in others, by his account.** The same trades would have paid a month earlier, he says, and that day "the breakout momentum strategy is not working really well" ([[cameron-biggest-red-day|Cameron Jan 2021]], 28:22, 39:16). Nothing in the sources defines a hot or a cold market in advance, so a test has to cover both and report them apart.
- **Waiting for the pullback means missing the move, he says.** "If you don't jump and chase it, well, it you you miss the trade" ([[cameron-biggest-red-day|Cameron Jan 2021]], 13:48). On that account the rule as stated leaves out the moves that never pause, and the pressure is to enter early.
- **The stop is as wide as the pullback.** Nothing limits how deep the pullback may be, so the amount at risk per share is not known until the pattern is defined.
- **Signals a test cannot see.** He says his results could not be had "just looking at the charts" ([[cameron-level-2-market-data|Cameron Dec 2016]], 48:56). This page's reading: if that is true, a test on price bars leaves out the part he calls decisive. If it is not true, the order-book reading is a selling point for his courses. Either way a bar test checks only the chart half.
- **Hindsight in the pattern.** On a finished chart every pullback low is visible. A test has to mark each one using only the candles before it. See [[backtesting-pitfalls]].
- **Size.** He says that above about 50,000 shares he cannot get in and out quickly ([[cameron-why-i-make-youtube-videos|Cameron Sep 2024]], 26:04–27:38). In a thin share any order is a larger part of the trading than in a large company's. In January 2021 he describes profits that fall as size rises, "because of liquidity issues in the market" ([[cameron-biggest-red-day|Cameron Jan 2021]], 47:38).
- **The odds of the time frame.** See [[day-trading]].
- **US account rules.** A US broker limits day trades in an account under $25,000 ([[ftc-v-warrior-trading-2022|FTC complaint 2022]], para. 22). The planned broker's main account is carried by its US company ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 51). It says non-US residents with such accounts are subject to the rule, and also that the rule is being replaced ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], paras. 307 and 389). See the conflict note on [[day-trading]].
- **Tax.** For Swiss direct federal tax, capital gains are tax-free only on private assets. The administration's safe harbour requires, among five conditions, a holding period of at least six months and a year's turnover within five times the opening balance ([[estv-circular-36-securities-trading-2012|ESTV circular 36]], paras. 10–11). A strategy that holds for minutes meets neither (this page's reading), so the question would be decided on the whole picture, in which frequent trades and short holding periods are in the foreground ([[estv-circular-36-securities-trading-2012|ESTV circular 36]], paras. 15 and 24–26). On the business side gains are income and recorded losses are deductible ([[estv-circular-36-securities-trading-2012|ESTV circular 36]], paras. 4 and 41). A test of this strategy states results before any of that. See [[professional-securities-trading-switzerland]].
- **Swiss transfer duty.** By the wording of the Stamp Duties Act the duty arises only where a securities dealer on the act's list takes part in a trade, and only that dealer owes it ([[swiss-stamp-duties-act-2024|Stamp Duties Act 2024]], paras. 102 and 148). By the wiki's reading a broker abroad is not on that list, so trades placed there would carry none; no source says so outright. See [[swiss-securities-transfer-duty]].

## Data needed

None of this is in the project.

- One-minute price and volume bars for small US shares, including the hours before the regular session and including companies that later left the market.
- The number of shares available to trade for each company, as it stood on each date.
- News with timestamps, to apply the catalyst criterion.
- Bid and ask prices, or order-book depth and the list of trades, to model what an order would have been filled at.
- A record of trading halts.
- **Live data at the planned broker, by its price list of 9 December 2026.** Full depth for NASDAQ-listed shares is USD 16.50 a month for a non-professional, and two NYSE depth feeds are USD 11.00 and USD 25.00 ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 2099, 2113 and 2116). At the default allowance, depth can be shown for three symbols at once ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 1930). The free US quotes come from two venues and do not show the best bid and offer across all exchanges ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 1916 and 1920).
- **History is still open.** Where to get past one-minute bars that include delisted companies, past depth, the float by date and the record of halts, and at what cost, is not covered. See [[interactive-brokers]].

## Test record

None. No backtest or paper result exists for this page.

A paper test at the planned broker would fill orders from the best quoted price, with no access to the depth behind it ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3207). Depth and order size are what several of the failure modes above turn on, so a paper record would say least where this strategy is most exposed (this page's reading). See [[paper-trading]].

Before a test, the open points under "Rules" have to be settled, and a choice made between the two float limits. A first test could check the screen alone: whether shares that pass it go on rising after the first pullback, before any order-book signal is considered. How tests mislead is on [[backtesting-pitfalls]].

## Related

- [[cameron-level-2-market-data]] and [[cameron-how-to-day-trade-audiobook]]: the sources.
- [[ross-cameron]]: the seller, the regulator's case and his stated results.
- [[cameron-rules-against-practice]]: his rules set beside his largest losing day.
- [[order-book]]: the display the signals come from.
- [[day-trading]]: the screen, and the odds.
- [[professional-securities-trading-switzerland]]: how Swiss federal tax looks at frequent trading.
- [[pullback-to-broken-swing-level]] and [[trend-pullback-with-candle-trigger]]: the other two pullback setups with a page.
- [[price-action-patterns]]: pullbacks as a discretionary trader describes them.
- [[risk-reward-ratio]], [[position-sizing]], [[order-types]], [[short-selling]]
- [[backtesting-pitfalls]]
- [[finance-video-red-flags]]: how the sources are sold.
