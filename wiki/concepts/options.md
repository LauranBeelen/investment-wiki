---
type: concept
title: Options
aliases: ["option", "call option", "put option", "derivatives", "option pricing", "Black-Scholes formula"]
tags: [options, derivatives, risk, theory, academic]
created: 2026-12-17
updated: 2026-12-17
---

# Options

An option is a right, without an obligation, to buy or sell something at a price fixed in advance. Options and other derivatives are in this wiki's scope, and until 17 December 2026 no source explained them. This page rests on one source: the Royal Swedish Academy of Sciences' background text for the 1997 prize to Robert Merton and Myron Scholes (tier 2). It is theory and history as of October 1997. It says nothing about what buyers and sellers of options have earned, what options cost to trade, or how a private investor buys one.

## How it works

### What an option is

- **Passing risk on.** Markets for options, futures and other derivatives move risk towards those willing and able to carry it ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 7).
- **A future** promises delivery of something at a set price on a later date. The text's example is a copper mine that sells its metal in advance and so passes the risk of the copper price to the buyer ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 7).
- **An option** is one-sided. Options "give the right, but not the obligation, to buy or sell something at a pre-specified price in the future" ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 7). The holder uses the right when it pays and lets it lapse when it does not.
- **A call** is the right to buy, and a **put** the right to sell, at the price fixed in the contract, the strike price. A put limits its holder's loss ([[nobel-1997-derivatives-background|Nobel committee 1997]], paras. 14 and 28).
- **European and American.** A European option can be used only on one date. An American option can be used at any time up to a date ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 14).

### What decides an option's value

For a call on a share, as the text describes the formula in words ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 18):

| Input | The call is worth more when it is | Can it be observed? |
|---|---|---|
| The share price today | higher | Yes |
| How much the share price swings, its volatility | higher | No |
| The interest rate on a riskless loan | higher | Yes |
| The time left | longer | Yes |
| The strike price | lower | Yes |

- **One input has to be estimated.** "All the parameters in the equation can be observed except" the volatility ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 18).
- **Read backwards, a price gives a volatility.** A known option price yields the market's own estimate of how much the share will swing ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 18). The index behind the funds on [[volatility-funds]] is a measure of this kind (unsourced; the text does not discuss it).
- **What is not among the inputs.** The return investors expect on the share does not appear among the five (this page's reading; the text speaks of a risk premium). Every attempt before 1973 needed a premium for risk that depends on investors' attitude to risk, which is "hard or impossible to observe in reality" ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 12). The laureates' step was to see that "it is not necessary to use any risk premium when valuing an option", because "it is already incorporated in the stock price" ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 13). Two people who disagree about where a share is going can therefore agree on what an option on it is worth (this page's reading).

### Why the formula holds: a hedge

- An option's *delta* is how much its value changes when the share price changes ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 14).
- In the text's example the delta is one half. Someone who owns shares and sells twice as many calls holds a position without risk for small moves in the price. A position without risk must earn the riskless interest rate, and that condition fixes the option's value ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 15).
- The delta changes as the price moves and time passes, so the position has to be adjusted again and again. The derivation assumes this can be done continuously and at no cost: "transaction costs were later introduced by others" ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 16).

## Evidence

The source holds no data. What it reports as history:

- The Chicago Board Options Exchange began trading options in April 1973, "one month before publication of the option-pricing formula", and by 1975 traders there were using the formula on programmed calculators ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 30).
- As of October 1997, "thousands of traders and investors use the formula every day" ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 30).
- Who uses options, as of 1997: portfolio managers who buy puts against large falls in share prices, companies that want less risk, and banks that design and value new products ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 32).
- The same reasoning values other things. A share is like an option on the whole firm, since the shareholders may repay the firm's loans but need not. Insurance against an issuer's bankruptcy is close to a put on its bond. The freedom to stop and restart a project is an option as well ([[nobel-1997-derivatives-background|Nobel committee 1997]], paras. 25, 27 and 28).

## Criticisms and limits

- **Theory and history only.** Nothing on returns to buyers or sellers, on prices, on costs or on how contracts are specified.
- **Dated October 1997, and written to honour the work.** It names no case in which the method failed or derivatives caused losses, and it cannot know anything later.
- **The assumptions.** Continuous adjustment at no cost ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 16). The text calls the original assumptions "somewhat restrictive" and lists what later work relaxed: interest rates and volatility that vary at random, jumps in prices, and transaction costs ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 24).
- **The hedge is approximate.** It holds for small price moves and has to be redone as prices change ([[nobel-1997-derivatives-background|Nobel committee 1997]], paras. 15–16).
- **The formula itself is not on this page.** It stood in two images that the capture did not take. Only the text's description in words is used.
- **One source.** Nothing else in the wiki explains options. One creator says that most options traders lose, with no figure; see [[day-trading]].

## In practice

What the wiki holds that bears on a Swiss resident using options, and no more:

- **Tax status.** For direct federal tax, one of the five conditions under which trading in one's own securities is accepted as private in every case is that derivatives, options in particular, are bought and sold only to hedge one's own securities positions ([[estv-circular-36-securities-trading-2012|ESTV circular 36]], para. 14). Using options for anything else means that condition fails and the case is judged on all its circumstances. See [[professional-securities-trading-switzerland]].
- **The planned broker.** Index options outside the United States sit in a second, linked account under UK rules ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 54, 57–58 and 107). Its commissions on options were not captured. See [[interactive-brokers]].
- **Leverage.** An option gives exposure to a share for less than the share's price, which makes it a form of borrowing power; no source in the wiki yet describes that or its risks (unsourced). See [[leverage]].

No strategy page uses options. One would need the gaps below filled first.

## Synthesis

One tier 2 source gives the wiki the vocabulary and the logic: an option is a one-sided right, its value depends on five things of which only volatility must be guessed, and the expected return on the share is not one of them. That is enough to read other sources on options and not enough to judge any way of trading them. The source is silent on outcomes, costs and risks to the user, and it was written before the events that later tested the method.

## Gaps

- What buyers and sellers of options have earned, from data: studies of private investors' option trading, and of strategies such as selling calls against shares held.
- What an option is worth at expiry for each basic position, with a worked example from a source. The background text gives the logic and no payoff tables.
- Contract terms and costs: contract size, exercise and assignment, margin for sold options, and the planned broker's commissions and rules.
- Cases in which hedging by formula failed, and the losses derivatives have caused. The text is from 1997.
- Swiss tax on options beyond the condition above: how premiums, gains and losses are treated for a private investor.
- Futures, in the same detail.

## Related

- [[leverage]]: borrowing to invest, which options also provide.
- [[volatility-funds]]: funds built on a measure of expected swings.
- [[professional-securities-trading-switzerland]]: when the tax authorities treat a private investor as a trader.
- [[short-selling]]: another way to gain from a fall.
- [[market-efficiency-and-return-predictability]]: the no-arbitrage reasoning in the wider research.
- [[interactive-brokers]]: the planned broker's accounts.
