---
type: entity
entity_kind: company
title: Interactive Brokers
aliases: ["IBKR"]
ticker:
isin:
tags: [broker, trader]
created: 2026-12-07
updated: 2026-12-09
---

# Interactive Brokers

## What it is

A broker. This repo's plan names it as the broker for the automated trader (`CLAUDE.md`, which is the schema and not a source). The wiki knows almost nothing else about it. Two creator videos name it in one sentence each, and neither describes the company, shows it on screen or quotes a fee. Both are tier 4, so nothing below is established.

## Key facts

- None with a figure or a date. No ingested source states a fee, a minimum deposit, an account type, a country served or a regulator for Interactive Brokers.

## What sources say

- **For large or sophisticated portfolios (Europe).** Crosshill says the choice of broker depends on where the investor lives, their experience and the amount invested. "For sophisticated investors with large portfolios, I often recommend major companies like Interactive Brokers or Saxo." For beginners he likes Trading 212, Trade Republic or Lightyear, and he uses [[trading-212]] for the demonstration ([[crosshill-investing-2026-europe|Crosshill 2025]], 19:09–19:41). The video is from October 2025. He gives no reason for the split, no fees, no list of countries and no comparison.
- **Why the choice matters, in his words.** A brokerage also holds the investments after the purchase, so it has to be one the investor can trust ([[crosshill-investing-2026-europe|Crosshill 2025]], 19:09). He says nothing on how to judge that.
- **An option outside the US.** Call to Leap lists Fidelity, Schwab and Vanguard for the American accounts it describes, then adds: "if you're out of the US, you can even look into interactive brokers" ([[call-to-leap-starting-from-zero|Call to Leap 2025]], 10:21). The video is from April 2025. That is all it says for viewers outside the US.
- **Conflicts of interest.** Neither video reads out a sponsor. Crosshill's description carries no broker link, and says he "will never recommend you use a specific investment platform", which the sentence quoted above contradicts. Call to Leap's description says the channel may earn affiliate commissions from its links. Both points are recorded on the source pages.

### What the sources do not show

- **No demonstration.** Every purchase shown on screen in the wiki's sources uses another broker: Robinhood, Trading 212, eToro, or an app that is not named. See [[order-types]].
- **No trading agent on it.** The one tutorial on an automated trading agent uses Alpaca's API as its broker and does not mention Interactive Brokers ([[herk-claude-24-7-trader|Herk 2026]], 02:04). Nothing in it can be assumed to carry over. See [[llm-trading-agents]].
- **No criticism and no comparison.** No source says anything against the company or sets it beside another broker on cost or safety.

## Gaps

Everything the trader needs to know is missing. For a primary source (the company's fee schedule, account documents and API documentation, and the regulator's register) to settle:

- **Swiss access.** Whether a Swiss resident can open an account, which legal entity of the company would hold it, and under which regulator and investor protection scheme. No source mentions Switzerland and Interactive Brokers together.
- **Fees.** Commissions, currency conversion, market data, inactivity or minimum charges, each with its date.
- **Account types.** Cash and margin accounts and their terms. [[leverage]] lists margin terms as an open question.
- **API.** What the programming interface allows, its limits, and how credentials are handled.
- **Paper trading.** Whether a paper account exists and how closely it matches live trading. The trader rules in `CLAUDE.md` make paper trading the default.
- **Order types.** Which ones it supports and how stop orders behave in a gap. [[order-types]] has creator descriptions only.
- **Market data and routing.** Whether it supplies order-book data and at what price, and how it routes an order by default. [[order-book]] has one day trader's description of another broker's platform in 2016, and his claim that a broker's automatic routing may serve the broker.
- **Limits held by the broker.** Whether it can hold a daily loss limit or a position limit on an account, whether such a limit can cover several accounts, and who can lift it. One day trader describes going round a limit that another broker held on one of his two accounts. See [[position-sizing]].
- **Products.** Whether a Swiss resident can buy the funds in [[etfs-for-european-investors]] there, and US-listed funds.
- **Account currencies** and the cost of holding francs, euros and dollars.

A queued video, not yet read, also names the company in a list of American brokerage accounts ([[yang-stock-market-for-beginners|Yang Jan 2025, queued]], 21:01). A check of the captions for the name found no detail there either.

## Related

- [[llm-trading-agents]]: what the wiki holds on agents that trade, and the broker used in the one tutorial.
- [[order-types]]: the orders the sources describe.
- [[order-book]]: buying and selling prices, depth and routing, from one day trader.
- [[etfs-for-european-investors]]: the only source on brokers for European investors.
- [[trading-212]]: the broker the creator videos show most often.
- [[leverage]]: margin, which depends on the broker's terms.
- [[systematic-investing]]: rule-based investing, the approach the trader would follow.
