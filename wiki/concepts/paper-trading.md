---
type: concept
title: Paper trading
aliases: ["paper account", "paper trading account", "trading simulator", "simulated trading", "demo account", "paper track record"]
tags: [trader, testing, simulators, brokers, day-trading]
created: 2026-12-09
updated: 2026-12-19
---

# Paper trading

Paper trading is placing orders in a simulated account with no money at stake. A program works out the fills and the balance, and nothing reaches an exchange. This page brings together what the wiki's sources say a simulator does and where it departs from the market. There are three kinds of source: a broker's own description of its simulator (tier 1 for what that simulator does), a regulator's complaint (tier 1, as allegation), and a course seller who also sells a simulator (tier 4). The subject matters here because this project's rules make paper trading the default for the planned trader and ask for a paper track record before live trading (`CLAUDE.md`, which is the schema and not a source).

## How it works

### One broker's simulator

[[interactive-brokers|Interactive Brokers]], the broker planned for the trader, describes its own. All of it is as of 9 December 2026.

- **What it is.** "A paper trading account is a simulated account trading in a simulated market." The broker "is simulating not only the trader's functionality and the market, but also the role of the exchange". In a live account the exchange does the execution ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3203).
- **What it copies.** [[leverage|Margin]], leverage and maintenance margin requirements ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3192). Trading permissions, market data subscriptions and base currency are the same as on the live account ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3268).
- **The starting balance** is 1,000,000 US dollars of simulated equity, which then moves "as if the trades had executed in the real market" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3267).
- **Market data.** The paper user has no subscriptions of its own. It shares the live user's, or it runs separately and gets delayed data ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 3216 and 3220).
- **By program.** Both programming interfaces work with a paper account "with minimal differences in functionality compared to live use", and paper trades run on the same simulator as the broker's own platforms ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3270). The desktop interface uses a different port for paper than for live, and the web interface a separate paper username ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 3359 and 3280).
- **The broker's advice.** "It is recommended to test all programs in a paper environment before moving to production trading" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3353).

### Where it departs from the market, on the broker's own list

The broker says its simulator has "no execution or clearing abilities" and lists the differences ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 3204–3212):

| Difference | The broker's words | Locator |
|---|---|---|
| Prices | "It is not a real market, and in some instances prices may not exactly match" | [[interactive-brokers-website-2026-12\|IBKR website 2026]], para. 3203 |
| Fills | "Fills are simulated from the top of the book; no deep book access" | [[interactive-brokers-website-2026-12\|IBKR website 2026]], para. 3207 |
| Stops | "Stops and other complex order types are always simulated in paper trading; this may result in slightly different behavior from a TWS production account" | [[interactive-brokers-website-2026-12\|IBKR website 2026]], para. 3209 |
| Market orders sent to one exchange | The simulator rejects the rest of such an order once part has filled. "This may or may not match the behavior of a real-world exchange" | [[interactive-brokers-website-2026-12\|IBKR website 2026]], para. 3211 |
| Market orders with no quote on the other side | Held "until the market data arrives" | [[interactive-brokers-website-2026-12\|IBKR website 2026]], para. 3211 |
| Order types | Some are not supported. Two pages give different lists | [[interactive-brokers-website-2026-12\|IBKR website 2026]], paras. 3206 and 3272 |
| Products | No mutual funds; limited trading of combinations; no penny fills on US options | [[interactive-brokers-website-2026-12\|IBKR website 2026]], paras. 3208, 3210 and 3212 |

The list is open-ended: the differences "include but are not limited to" these ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3205). The top of the book is the best bid and the best ask, without the orders waiting behind them. See [[order-book]].

### What one day trader says the difference is

Ross Cameron sells day-trading courses and a simulator. See [[ross-cameron]].

- **Size.** Explaining his largest loss in January 2021: "if I was paper trading, you know, trading a simulator, I could just hit the bid like that. But, with real money, there's liquidity issues" ([[cameron-biggest-red-day|Cameron Jan 2021]], 45:01). His positions then were 30,000 to 50,000 shares.
- **Emotion.** "Trading with real money is a little different", because emotions pick up ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 1:34:17, 4:25:12).

### A simulator as the gate to real money

- **Cameron in 2016.** The simulator shows whether the last 30 days would have been profitable with real money, and after two such months "you're ready to transition to real money" ([[cameron-level-2-market-data|Cameron Dec 2016]], 52:32).
- **Cameron in 2024.** One simulated trade a day until "five or six green weeks in a row", then real money ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 4:22:03–4:22:34, 4:24:42).
- **Teo in 2019.** "do it on demo paper trade first", and move to the live market once confident ([[rayner-stock-trading-course|Teo course 2019]], 1:24:45). He sets no test for being ready.
- **A tutorial on a trading agent** lists paper trading first and real money in phases among its guardrails, then runs on an account that was already live ([[herk-claude-24-7-trader|Herk 2026]], 07:42, 13:25). See [[llm-trading-agents]].
- **Firms that charge for the trial.** Peter Brandt warns about firms that offer to fund traders: the applicant pays a monthly fee to trade a paper account on trial ([[rayner-peter-brandt-interview|Brandt 2024]], 59:35–1:00:06). See [[investment-industry-incentives]].

## Evidence

One measured figure, and it is an allegation drawn from a seller's own records.

- **Customers in a seller's simulator.** From November 2020 to March 2021, "74% of the accounts lost money, and only 10% earned more than $90" ([[ftc-v-warrior-trading-2022|FTC complaint 2022]], para. 82). No money was at stake.
- **The regulator's own caution.** In the same paragraph it notes that simulator data "might not entirely represent customers' actual performance in the market" ([[ftc-v-warrior-trading-2022|FTC complaint 2022]], para. 82).
- **What the seller may no longer claim.** The agreed order bars the claim that simulator practice gives a customer enough experience to be consistently profitable ([[ftc-v-warrior-trading-2022|FTC order 2022]], order sec. II.A).

The broker's list is a description and not a measurement. No source gives a number for how far a paper fill differs from a live one.

## Criticisms and limits

- **A broker on its own product.** The list of differences is the broker's, it is open-ended, and nobody independent has checked it. It is also a support answer and a glossary entry, not a contract.
- **Two of its pages disagree.** One says a paper account "will not be opened until your account has been funded" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3191). The other says "all new clients automatically receive a paper trading account" ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3267). The lists of unsupported order types differ as well.
- **A seller of simulators on simulators.** Cameron's gate of two profitable months is the claim a US regulator later had him barred from making. His statement that a simulator "would have saved me over $30,000 in trading losses" is a claim about what would have happened ([[cameron-level-2-market-data|Cameron Dec 2016]], 50:57).
- **One broker.** Nothing here describes any other firm's simulator, and the regulator's figure comes from a different simulator again.
- **Costs.** The pages on the paper account do not say whether simulated fills carry commissions and fees. The page on the broker's free trial says its prices and account values include them ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3163). The free trial is a separate product with delayed data ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 3164).

## Synthesis

This page's reading, resting on the broker's list and on Cameron's remark of 2021. The two agree, and the broker's list is the stronger support: it is the firm's own account of its simulator, where Cameron's is a passing remark.

- **The broker's list gives a mechanism for Cameron's remark.** A simulator that fills from the best quoted price, with no access to the depth behind it, cannot show a large order moving the price. That is the difference he describes. It is the first support above tier 4 for it in the wiki.
- **A paper stop is not a live stop.** In the simulator a stop is always simulated. Live, a stop is either native to the exchange or held on the broker's books, depending on the exchange ([[interactive-brokers-website-2026-12|IBKR website 2026]], para. 2842). A paper record therefore says little about how a stop behaves when a price falls fast. See [[order-types]].
- **The data may differ too.** A paper account that does not share the live user's subscriptions trades on delayed data. A strategy tested that way was tested on a different input.
- **What a paper record can show.** That a program sends the orders it is meant to send, that limits and a kill switch act, that the interface is used within its request limits, and that a method fails. The regulator's figure is an example of the last.
- **What it cannot show.** The price a real order would get, most of all a large order or one in a thin share, and that a method will pay with real money. The regulator, the broker and the seller each say so in their own terms.

## In practice

- `CLAUDE.md` makes paper trading the default and asks for a paper track record before live trading. It does not say how long that record must be or what it must contain. No source settles it. Cameron's gate works out at 25 to 30 trades (the arithmetic is on [[backtesting-pitfalls]]), and he is tier 4.
- A paper record is a condition for going live. It is not proof that live trading will pay. See [[backtesting-pitfalls]].
- At this broker the paper account sits beside a live account and shares its settings. Whether it exists before the account is funded is one of the points on which the broker's pages disagree.

## Gaps

- **A measured comparison** of paper and live fills for the same orders. No source has one.
- **Commissions and fees** in this broker's paper account.
- **Halts, auctions and short sales** in the simulator. The pages read say nothing about them.
- **Whether the simulator triggers stops as the live system does.** The live rules for stops the broker holds are on [[order-types]]. The pages read do not say what the simulator uses.
- **How long a paper record should be,** from a source stronger than a course seller.
- **Other brokers' simulators.**

## Related

- [[interactive-brokers]]: the broker whose simulator is described here.
- [[backtesting-pitfalls]]: why a simulated or backtested result is not a record.
- [[order-types]]: stop orders, live and simulated.
- [[order-book]]: the top of the book and the depth behind it.
- [[llm-trading-agents]]: the planned trader's rules.
- [[day-trading]]: the regulator's figure in context.
- [[ross-cameron]]: the seller of the other simulator.
- [[position-sizing]]: order size, where a simulator misleads most.
- [[rayner-teo]]: the beginner course that says to trade on paper first.
- [[cameron-rules-against-practice]]: what the same seller says a simulator hid from him.
