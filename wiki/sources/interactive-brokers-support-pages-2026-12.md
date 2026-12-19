---
type: source
title: "Interactive Brokers support pages: stop triggers, order precautions, the day-trading rule, sign-in and maintenance (December 2026)"
aliases: ["IBKR support 2026"]
kind: article
authors: ["Interactive Brokers"]
publisher: "Interactive Brokers LLC"
published: 2026
url: https://www.ibkrguides.com/traderworkstation/define-order-preset-value.htm
drive_id:
raw: raw/articles/interactive-brokers-support-pages-2026-12-raw.md
status: ingested
tier: 1
ingested: 2026-12-09
tags: [broker, orders, stops, day-trading, margin, api, credentials]
created: 2026-12-09
updated: 2026-12-18
---

# Interactive Brokers support pages: stop triggers, order precautions, the day-trading rule, sign-in and maintenance (December 2026)

**Tier 1 because:** these are the broker's own guides, support answers and interface documentation, read in full as captured on 9 December 2026. The tier has the same split as for [[interactive-brokers-website-2026-12]], as the owner confirmed. What the firm says its software and its policies do on that date is the primary record of them. Anything in its own praise would be a claim only; these pages hold little of that. **Conflicts of interest:** the firm is describing its own product to its own customers. **Limits of the tier:** a support answer is not the contract, and most answers carry no date. Where the pages summarise a regulator's rule, they are a broker's summary and not the rule.

This is a follow-up. It was captured for the points the first source left open on [[interactive-brokers]]: what triggers a stop, whether the broker holds limits on an account, the US day-trading rule for an account carried in the United States, and how a program signs in. Every statement below is as of 9 December 2026.

## The pages

Twenty-six pages, written to one capture as 26 parts with paragraph numbers that run on. The capture is [[interactive-brokers-support-pages-2026-12-raw]]. The guide pages are from `www.ibkrguides.com`. The support answers and the interface documentation are from `www.interactivebrokers.com`.

| Parts | Paragraphs | What they are |
|---|---|---|
| 1 | 1–200 | The desktop program's guide page on order presets. It includes the precautionary settings and the stop trigger methods. Last updated 29 October 2026 |
| 2 | 201–228 | Interface documentation: trigger methods |
| 3–4 | 229–243 | Two support answers on stop orders, the second a risk notice |
| 5–6 | 244–306 | Interface documentation on order precautions, and the guide page on the interface settings |
| 7–10 | 307–368 | Four support answers on the US rule for frequent day traders |
| 11–16 | 369–425 | Six support answers on the rule change that replaces it |
| 17 | 426–430 | A support answer on selling in a cash account before a purchase has settled |
| 18–21 | 431–480 | Four support answers on signing in to the web interface, and on sessions |
| 22–25 | 481–527 | Maintenance of the web interface; automatic restart of the desktop program; the daily log-off; the system status page |
| 26 | 528–539 | A support answer on the error shown when a fund has no key information document |

The wiki cites this source as "para. N". Locators on this page are bare.

In parts 11 to 14, 16 and 18 to 21 the capture also holds a box of related questions with the first lines of their answers, cut off with "…". Those lines are not cited, here or anywhere in the wiki. Only the answer each page is about is used.

## Summary

For shares, a stop that the broker holds is triggered by the last traded price, checked against the quoted bid and ask. In US shares it triggers only in regular trading hours unless the order is set otherwise. During the broker's nightly reset, orders it holds itself are delayed. The "precautionary settings" are warnings on a single order that the user can confirm past, and orders sent by program can be set to skip them. Nothing in the pages is a daily loss limit held by the broker. The broker says the US day-trading rule applies to non-US residents whose accounts are carried by its US or UK company. It also says a FINRA rule change has removed the $25,000 minimum and that accounts move to the new standard over a transition period. An individual signs in to the interfaces by hand, with a second factor. The sign-in cannot be automated.

The pages do not show: any date for the rule change, how the practice simulator triggers stops, any limit across several accounts, or how a Swiss resident is treated under the European rule on fund documents.

## Key claims

### What triggers a stop

- **Only for stops the broker holds.** The trigger method "applies only to Stop orders that are simulated by us, and may be ignored if the order is handled natively by the exchange" (para. 156). The interface documentation says the same (para. 227).
- **Default for shares.** "Unless the client modifies any of these features, the default trigger method for all stocks is the Last method" (para. 165). For US options the default is two consecutive bid or ask prices (para. 166). For currencies it is the bid or the ask (para. 167). For other contracts it is the last price (para. 171).
- **What "Last" requires.** One last price at or through the trigger. The venue must also publish a bid and an ask. And the last price must lie within the bid and ask, or within 0.5% of the last price outside them (paras. 174–176). That margin "is subject to change at any time without notice" (para. 176).
- **Regular hours only, for US shares.** With the exception of some over-the-counter shares, a stop or stop-limit "will also only be triggered if the primary exchange on which the stock trades is open, is holding regular trading hours, and has a valid bid/ask quote" (para. 177).
- **Unless the order says otherwise.** A preset allows an order "to be activated, triggered or filled outside of regular trading hours". If it is unchecked, "stop orders will not trigger outside of regular trading hours" (para. 9).
- **It can be changed,** per order or as a default in a preset (para. 155). The other methods are two consecutive last prices, bid or ask, two consecutive bids or asks, last or bid or ask, and mid-point (paras. 178–197).
- **By program.** An order carries a trigger method number, with 0 for the default of the instrument (paras. 203–204). "If an incompatible triggerMethod and secType are used in your API order, the order may never trigger" (para. 226).
- **During the nightly reset.** "Existing orders (native types) will operate normally although execution reports and simulated orders will be delayed until the reset is complete" (para. 526).

### The broker's warnings on stop orders

- "The risk associated with stop orders is that they do not guarantee a price" (para. 229).
- Stop orders "may result in executions at prices very far from the trigger price" (para. 235).
- "Stop prices are not guaranteed execution prices." Once triggered, a stop is a market order and is executed "at the current market price" (para. 238).
- "Stop orders may be triggered by a short-lived, dramatic price change", after which the price may return to its earlier level the same day (para. 239).
- "Sell stop orders may exacerbate price declines during times of extreme volatility" (para. 240).
- A stop-limit gives more certainty on price, but "there is the possibility that the order will not be filled at all" (para. 241).
- The risks "may be higher during illiquid market hours or around the open and close". The broker suggests restricting the time of day in which a stop may trigger (para. 242).

### Precautionary settings: warnings, not limits

- **What they are.** "Precautionary values are used by the system as safety checks. If you submit an order that violates any of these custom settings, you will have to confirm your intent to transmit the order before TWS submits it" (para. 105). TWS is the desktop program.
- **What they check, order by order.** How far a limit price is from the market, in percent or in price steps; the total value of the order; and its size (paras. 107–110).
- **They can be confirmed past.** On the size limit: "you can override the default size limit by clicking Yes in the warning box" (para. 109). On the value limit: "you must confirm that you want to submit the order regardless" (para. 108).
- **Orders sent by program can skip them.** A setting, "Bypass Order Precautions for API Orders", allows "orders that fall outside the size or value limits to be submitted without a warning" (para. 284). The interface documentation lists the same setting (paras. 246–247).
- **Nothing here is a loss limit.** No page read describes a daily loss limit, a limit on open positions, or a limit across accounts held by the broker. That is an absence in 26 pages, not a statement by the firm.

### The interface settings

- A program on another computer is questioned unless its address is listed: "If you connect to the API through a trusted IP address, the connection is not questioned. Otherwise, you will get a verification message" (para. 277).
- One program can be made the "Master API client", which "will receive all orders, even those placed by other API clients" (para. 275).
- A routing preset, "Consider cost when routing", makes the routing "consider the total cost of executing the order, including commissions and other fees". The guide lists it for European shares routed by the broker (para. 95).

### The US rule for frequent day traders

- **It applies to this kind of account.** "Non-U.S. residents whose accounts are carried by IB LLC or IB UK are subject to the rule." Residents whose accounts are carried by the group's companies in Australia, Canada, central Europe, Hong Kong, India, Ireland, Japan and Singapore are not (para. 307).
- **The rule, as the broker states it.** A pattern day trader has a margin account and makes "4 or more 'day trades' within a 5 business day period". Such a trader "must maintain at least USD 25,000". Below that, the account is limited to three day trades in any five business days (para. 312).
- **A day trade** is a position in a US or non-US security opened and then reduced in the same session in a margin account (para. 316).
- **Which products.** Shares, funds, options and warrants, US and non-US. Not futures, options on futures or currencies (para. 329).
- **Cash accounts are outside it.** "A cash account is not subject to the Pattern Day Trader rules" (para. 319).
- **No way round it.** "There are no exceptions to Day Trading Rules, and restrictions cannot be overridden" (para. 360).

### The rule change, as the broker describes it

The pages give no date for the change and none for the end of the transition.

- **What changes.** A "FINRA rule change, which removes day trading margin requirements and replaces them with intraday margin standards" affects "most Regulation T margin accounts" (para. 369). FINRA is the US regulator of brokers.
- **The minimum goes.** "The $25,000 minimum equity requirement for pattern day traders is no longer required." The minimum to trade with borrowed money or to sell short is $2,000 (para. 389).
- **New accounts.** "New margin accounts will generally not be subject to the pattern day trading (PDT) rules", though an account "may remain subject to the PDT rules during the implementation period specified by FINRA" (para. 414).
- **Existing accounts.** Those "not yet been migrated to the intraday margin standards are still subject to the Pattern Day Trading (PDT) rules" (para. 309).
- **The new test.** An "Intraday Margin Deficit" is "the largest maintenance margin deficiency" from a trade that reduces the account's excess during a day (para. 401).
- **The new penalty.** A customer who makes a practice of not meeting such a deficit, and has not met one within five business days, cannot add to borrowing or short positions for 90 days or until it is met (para. 412).

### Cash accounts

- A purchase has to settle before the security is sold (para. 426).
- Selling before settlement is a "Free Riding violation", and it "would automatically put the account into 'Cash Up Front' restriction for the next 90 days" (para. 427). In that time new orders need fully settled cash (para. 428).
- The broker notes that it "can have rules that are more restrictive than required by regulators" (para. 427).

### Signing in and sessions

- **By hand, with a second factor.** Individuals reach the web interface through a tool the broker calls the CP Gateway. They "must complete a manual login with their IBKR username and password, which in turn requires 2FA" (para. 431).
- **It cannot be automated for an individual.** "Gaining access to the Web API can be automated only when employing token-based authentication schemes such as OAuth" (para. 442). Those are for institutional clients (para. 432).
- **One session per username.** "Only one brokerage session maybe exist for a given username at any time, across all platforms. Attempting to create a new, competing brokerage session may terminate a previous session" (para. 469).
- **A second username for a program.** "For automated or hands-free use of an IBKR API, we typically recommend that clients create an additional username for their account solely for this purpose" (para. 456).
- **The desktop program logs off daily,** by default at 11:45 PM local time (para. 504). It can be set to restart by itself (para. 505).
- **A week at most.** IB Gateway can run "continuously for up to a week, from Sunday to Sunday, from a single user authentication" (para. 506). With automatic restart, manual authentication is needed once a week, after the tokens are invalidated "each Sunday at 1:00 am ET" (para. 492).
- **What can stop the restart.** A sleeping or unpowered machine, an operating system update, or the broker revoking the token "for security reasons" (paras. 494–496).
- **The broker's security advice for a program left running:** protect the machine, its user account and the premises, and keep two-factor authentication on (paras. 498–500).

### Maintenance

- **Daily reset, Sunday to Friday.** North America 00:15 to 01:45 US Eastern time. Europe 06:25 to 07:45 Central European Time. Asia-Pacific twice a day (paras. 520–522).
- **Saturday.** 00:00 to 02:00 US Eastern time in all regions (paras. 523–525).
- **What a reset means.** "There may be an interruption in the ability to log in or manage orders." The broker adds that the system is not down for the whole window (para. 526).
- **The web interface.** Its trading functions are "briefly unavailable each evening at approximately 0100 local time by region" (para. 486).

### Funds without a key information document

- The error applies to "retail investors in the European Economic Area (EEA) and the United Kingdom (UK)" (para. 528).
- "In virtually all cases the message appears because KIDs are not available for ETFs that trade outside the Europe, most often in the US" (para. 529).
- The page does not mention Switzerland.

## Where the pages disagree with each other

- **The default trigger for shares.** The guide says the last price "for all stocks" (para. 165). A support answer says "the default for non-NASDAQ listed stock is last price" (para. 229). The interface documentation says last price, and that "the double bid/ask is used for OTC stocks" (para. 213). The guide is dated and the most detailed.
- **Regular hours.** The guide gives them as "usually between 9:20 am - 4:00 pm Eastern Time" (para. 177). It does not explain the 9:20.
- **Is the $25,000 rule in force?** Four answers state it in the present tense (paras. 307, 312, 329 and 360). Six say it has been removed and is being phased out (paras. 369–414). The broker joins the two with a note that accounts not yet migrated remain under the old rule (para. 309).

## Limits and open questions
- **Support pages, not contracts or rules.** The customer agreements and FINRA's own rule text were not read.
- **Undated.** Only the two guide pages carry a date of last update. The rule change has no date in these pages.
- **One day.** Reset times, defaults and the 0.5% margin can change.
- **The desktop program's guide.** The pages describe settings in that program. They do not say which of them act on an order sent through the web interface.
- **Not the simulator.** Nothing says whether the practice simulator uses the same trigger rules. See [[paper-trading]].
- **Twenty-six pages.** The guides run to thousands. Absence of a feature here is absence from what was read.

## Feeds into

- Concepts: [[day-trading]], [[etfs-for-european-investors]], [[leverage]], [[llm-trading-agents]], [[order-book]], [[order-types]], [[position-sizing]]
- Entities: [[interactive-brokers]]
- Strategies: [[low-float-momentum-pullback]]
- Analyses: [[cameron-rules-against-practice]], [[source-suggestions-2026-12]]
