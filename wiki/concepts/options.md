---
type: concept
title: Options
aliases: ["option", "call option", "put option", "derivatives", "option pricing", "Black-Scholes formula"]
tags: [options, derivatives, risk, theory, academic]
created: 2026-12-17
updated: 2026-12-25
---

# Options

An option is a right, without an obligation, to buy or sell something at a price fixed in advance. Options and other derivatives are in this wiki's scope, and until 17 December 2026 no source explained them. The pricing logic rests on one source: the Royal Swedish Academy of Sciences' background text for the 1997 prize to Robert Merton and Myron Scholes (tier 2), which is theory and history as of October 1997. A Yale lecture by Shiller, Buffett's letters for 2002, 2005 and 2008, Engle's prize lecture and two Swiss circulars add the value at expiry, one dealer's losses, the volatility input and the federal tax treatment. One asset manager's backtest says what two index option strategies would have earned, and the planned broker's own pages give its commissions; no source says what private investors have earned or what margin a sold option needs.

## How it works

### What an option is

- **Passing risk on.** Markets for options, futures and other derivatives move risk towards those willing and able to carry it ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 7).
- **A future** promises delivery of something at a set price on a later date. The text's example is a copper mine that sells its metal in advance and so passes the risk of the copper price to the buyer ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 7).
- **An option** is one-sided. Options "give the right, but not the obligation, to buy or sell something at a pre-specified price in the future" ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 7). The holder uses the right when it pays and lets it lapse when it does not.
- **A call** is the right to buy, and a **put** the right to sell, at the price fixed in the contract, the strike price. A put limits its holder's loss ([[nobel-1997-derivatives-background|Nobel committee 1997]], paras. 14 and 28).
- **European and American.** A European option can be used only on one date. An American option can be used at any time up to a date ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 14).
- **Worth on the last day.** A call is worth nothing if the share stands below the exercise price, and otherwise "just equals the stock price minus the exercise price" ([[yale-shiller-options-markets-2011|Shiller options lecture 2011]], 25:32–26:34). A call is in the money when the share stands above the exercise price and out of the money below it; a put is the reverse ([[yale-shiller-options-markets-2011|Shiller options lecture 2011]], 26:34, 28:45–29:16).
- **Calls, puts and the share hang together.** The share price equals the call price minus the put price, plus the present value of the exercise price and of the dividends paid before the exercise date ([[yale-shiller-options-markets-2011|Shiller options lecture 2011]], 31:26–32:30).
- **Before the last day** a call is worth at least the share price minus the exercise price, so its holder does better selling it than exercising it early ([[yale-shiller-options-markets-2011|Shiller options lecture 2011]], 35:39, 37:47–38:19).
- **Why options exist, in Shiller's view:** they put a price on outcomes that matter for decisions, they catch attention, and a put gives peace of mind as insurance does ([[yale-shiller-options-markets-2011|Shiller options lecture 2011]], 10:31, 13:36, 15:43–16:17). The last four bullets are from a Yale course lecture (tier 3).

> [!warning] Conflict
> The Nobel committee's text of 1997 presents derivatives as a way to move risk to those willing and able to carry it ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 7). Buffett, writing in February 2003, grants the point for a single firm, "on a micro level, what they say is often true", and denies it for the system: "the macro picture is dangerous and getting more so" ([[berkshire-letter-2002|Buffett letter 2002]], p. 13). His reasons are that the risk ends up with a few dealers, that contracts with no market are valued by the holder's own model, and that a fall in a firm's credit rating brings demands for collateral just when it can least meet them ([[berkshire-letter-2002|Buffett letter 2002]], pp. 12–13). Both sources are tier 2 and neither brings data. The committee's text was written to honour the pricing work, before the failures the letters describe. The letters are one participant's account: Buffett was closing a derivatives dealer at a loss and by 2008 was himself a large seller of such contracts. For how an option is valued the committee's text stands. On whether derivatives lower risk overall the letters are the stronger source, because they are later and report losses at first hand.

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
- **Read backwards, a price gives a volatility.** A known option price yields the market's own estimate of how much the share will swing ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 18). The index behind the funds on [[volatility-funds]], the VIX, is a measure of this kind: the Chicago Board Options Exchange computes it from the prices of options on the [[s-and-p-500|S&P 500]] ([[engle-nobel-lecture-2003|Engle lecture 2003]], p. 14). See [[volatility]].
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

> [!warning] Conflict
> On the date of the formula. Shiller, lecturing from memory, says it was "derived in the late 70's, or maybe the early 70's" ([[yale-shiller-options-markets-2011|Shiller options lecture 2011]], 51:20) and "in response to the founding of the CBOE" ([[yale-shiller-options-markets-2011|Shiller options lecture 2011]], 58:00). The Nobel committee's text has the exchange open in April 1973, one month before the formula was published (above). The committee's text is the stronger source: it is written, tier 2 and specific, and the lecture is spoken and tier 3.

### Losses and dangers: Buffett's letters for 2002, 2005 and 2008

Tier 2 for his reasoning and for Berkshire's own figures, which are unaudited in the letters. He writes as an owner of a derivatives dealer he could not sell and, in 2008, as a seller of options.

- **His verdict.** "derivatives are financial weapons of mass destruction, carrying dangers that, while now latent, are potentially lethal" ([[berkshire-letter-2002|Buffett letter 2002]], p. 14). Six years later: "Derivatives are dangerous." ([[berkshire-letter-2008|Buffett letter 2008]], p. 15).
- **Valued by the holder's own model.** Where a contract has no market its value comes from a model, and traders are paid on the result: "In extreme cases, mark-to-model degenerates into what I would call mark-to-myth." ([[berkshire-letter-2002|Buffett letter 2002]], p. 12).
- **Collateral on a downgrade.** Many contracts make a company whose credit rating falls put up collateral at once. "It all becomes a spiral that can lead to a corporate meltdown." ([[berkshire-letter-2002|Buffett letter 2002]], p. 13).
- **One dealer's figures.** Berkshire's dealer, General Re Securities, lost $173 million before tax in 2002 and after ten months of winding down still had 14,384 contracts ([[berkshire-letter-2002|Buffett letter 2002]], p. 12) with 672 counterparties ([[berkshire-letter-2002|Buffett letter 2002]], p. 13). At the end of 2005, 741 of the original 23,218 contracts remained, and the losses so far were $404 million ([[berkshire-letter-2005|Buffett letter 2005]], p. 9). The obligations worried him because "their potential to explode could not be measured" ([[berkshire-letter-2005|Buffett letter 2005]], p. 10).
- **He sells options himself.** At the end of 2008 Berkshire had sold puts on four share indices, the S&P 500, the FTSE 100, the Euro Stoxx 50 and the Nikkei 225. It had received $4.9 billion in premiums and stood to pay up to $37.1 billion. The contracts ran 15 or 20 years and could be exercised only at the end: "it's only the price on the final day that counts" ([[berkshire-letter-2008|Buffett letter 2008]], p. 17). By the Black–Scholes formula the liability was $10 billion, a loss on paper of $5.1 billion with nothing paid out ([[berkshire-letter-2008|Buffett letter 2008]], p. 17). His reason for selling them: "I believe each contract we own was mispriced at inception, sometimes dramatically so." ([[berkshire-letter-2008|Buffett letter 2008]], p. 17). The letter cannot say how the contracts ended.
- **His objection to the formula for long terms.** By the formula a 100-year put on $1 billion of the S&P 500, struck at 903, is worth $2.5 million. He sets his own odds against it: even at a 1% chance that the index has halved after a century, the expected loss is $5 million, which the premium would cover if invested at 0.7% a year ([[berkshire-letter-2008|Buffett letter 2008]], p. 19). He blames the use of past price swings as the volatility input, and grants that it is "a useful – but far from foolproof – concept in valuing short-term options" ([[berkshire-letter-2008|Buffett letter 2008]], p. 20). The committee's text says that two people need not agree on a share's expected return to agree on an option's value (above). For very long terms Buffett values the option from his own view of the outcome, which is a disagreement with that reading and not with the arithmetic (this page's reading).
- **Leverage without margin.** See [[leverage]].

### What two index option strategies earned in one backtest

An asset manager's paper of May 2018 (tier 3, at its lower edge: the firm offers the strategy, and the document says of itself that it is not research). The figures are hypothetical backtests on one index, 1996 to 2016.

- **Buying protection.** The S&P 500 held with a one-month put 5% out of the money, renewed monthly, returned 1.8% a year over cash against 5.1% for the index. Volatility was 12.7% against 16.1%, and the worst fall 57% against 62%, after estimated transaction costs ([[aqr-understanding-the-volatility-risk-premium-2018|AQR volatility premium paper]], p. 5).
- **Selling it, hedged.** Selling the same put monthly and hedging its exposure to the index daily returned 1.5% a year over cash, with volatility of 2.2% and a worst fall of 10%, after estimated transaction costs and before fees ([[aqr-understanding-the-volatility-risk-premium-2018|AQR volatility premium paper]], p. 6).
- **Where the seller loses.** The authors name sudden, large market moves as a hedged seller's main risk. A second backtest, before all costs, lost in months such as September 2008 and March 2000, when the index fell and rose about 10% ([[aqr-understanding-the-volatility-risk-premium-2018|AQR volatility premium paper]], pp. 7–8).
- **Their explanation.** Option buyers pay more than the cover has been worth, because they dislike risk and overrate the chance of a crash. Implied volatility has tended to exceed the volatility that followed, even in calm markets; the paper cites a study for that and shows no figures ([[aqr-understanding-the-volatility-risk-premium-2018|AQR volatility premium paper]], pp. 3 and 8).

A put did limit the holder's loss month by month, but renewed monthly it cut the worst fall of the period only from 62% to 57% (this page's reading of p. 5). The backtest covers one period and one rule, includes neither 1929 nor 1987, and says nothing about fees, margin, tax or private investors.

## Criticisms and limits

- **Theory and history only.** Nothing on returns to buyers or sellers, on prices, on costs or on how contracts are specified.
- **Dated October 1997, and written to honour the work.** It names no case in which the method failed or derivatives caused losses, and it cannot know anything later.
- **The assumptions.** Continuous adjustment at no cost ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 16). The text calls the original assumptions "somewhat restrictive" and lists what later work relaxed: interest rates and volatility that vary at random, jumps in prices, and transaction costs ([[nobel-1997-derivatives-background|Nobel committee 1997]], para. 24).
- **The hedge is approximate.** It holds for small price moves and has to be redone as prices change ([[nobel-1997-derivatives-background|Nobel committee 1997]], paras. 15–16).
- **Normal distributions.** Shiller says the formula "assumes normality of distributions, and so, it's not always reliable" ([[yale-shiller-options-markets-2011|Shiller options lecture 2011]], 1:08:50). Engle's figures on how often extreme returns occur are on [[volatility]].
- **The formula itself is not on this page.** It stood in two images that the capture did not take. Only the text's description in words is used.
- **Few sources.** The pricing logic rests on the committee's text alone. Buffett's letters add criticism and one dealer's losses, a Swiss circular adds the federal tax treatment, Engle's lecture the volatility input, and a Yale lecture by Shiller the value at expiry. One asset manager's backtest reports what two index option strategies would have earned; none reports what private investors earned. One creator says that most options traders lose, with no figure; see [[day-trading]].
- **The shape of the payoff as a general idea.** Taleb builds a book on it: "If you make more when you're right than you lose when you're wrong, then you are anti-fragile." ([[google-talk-taleb-antifragile|Taleb Google talk]], 20:42). His talk has no option prices and no results, and its claim that derivatives came from practice and not from theory is unsupported there.

## In practice

What the wiki holds that bears on a Swiss resident using options, and no more:

- **Tax status.** For direct federal tax, one of the five conditions under which trading in one's own securities is accepted as private in every case is that derivatives, options in particular, are bought and sold only to hedge one's own securities positions ([[estv-circular-36-securities-trading-2012|ESTV circular 36]], para. 14). Using options for anything else means that condition fails and the case is judged on all its circumstances. See [[professional-securities-trading-switzerland]].
- **Swiss federal tax on options held as private assets.** The tax administration's circular no. 15 of 3 October 2017: "Kapitalgewinne aus Termingeschäften (Futures und Optionen) sind im Privatvermögen steuerfrei" (in English: capital gains from forward transactions, that is futures and options, are tax-free in private assets), and "Entsprechende Verluste im Privatvermögen sind steuerlich unbeachtlich." (in English: corresponding losses in private assets are disregarded for tax) ([[estv-circular-15-bonds-and-derivatives-2017|ESTV circular 15]], p. 8). "Optionsprämien sind grundsätzlich einkommenssteuerlich nicht relevant." (in English: option premiums are in principle not relevant for income tax) ([[estv-circular-15-bonds-and-derivatives-2017|ESTV circular 15]], p. 9). Gains from dealing in forwards and options carry no withholding tax, and options and futures are not taxable securities for the stamp duties; the transfer duty is owed only where the exercise of an option or the settlement of a future delivers taxable securities ([[estv-circular-15-bonds-and-derivatives-2017|ESTV circular 15]], p. 9). Exercise with delivery counts as an ordinary purchase or sale ([[estv-circular-15-bonds-and-derivatives-2017|ESTV circular 15]], p. 5). All of this presupposes that the holdings are private assets, which the bullet above decides. It is guidance for direct federal tax, with no rates, nothing cantonal and nothing on a broker abroad.
- **The planned broker.** Index options outside the United States sit in a second, linked account under UK rules ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 54, 57–58 and 107). Its commissions on options, captured on 25 December 2026, run from USD 0.65 a contract for US options to CHF 2.80 on the fixed plan for Swiss index options, before exchange and other fees ([[interactive-brokers-options-futures-pricing-2026-12|Interactive Brokers options and futures pages]], paras. 10 and 255). The firm grants options trading in four permission levels (the source page has them). See [[interactive-brokers]].
- **Leverage.** An option gives exposure to a share for less than the share's price, which makes it a form of borrowing power (unsourced). Buffett describes leverage through another derivative, the total-return swap, which he says makes "a joke of margin requirements" ([[berkshire-letter-2002|Buffett letter 2002]], p. 14). No source in the wiki describes it for options. See [[leverage]].

No strategy page uses options. One would need the gaps below filled first.

- **Swiss tax in the cantons too.** By the tax authorities' overview with status 1 January 2023, gains on options and futures held as private assets are tax-free and losses not deductible, for the Confederation, the cantons and the communes; there is no withholding tax, and no stamp duty unless exercise delivers taxable securities ([[ssk-tax-information-bonds-derivatives-2023|SSK dossier on bonds and derivatives]], pp. 17–18). The overview is mainly based on circular no. 15, so it repeats that circular and does not confirm it independently; it names no canton.

## Synthesis

One tier 2 source gives the wiki the vocabulary and the logic: an option is a one-sided right, its value depends on five things of which only volatility must be guessed, and the expected return on the share is not one of them. That is enough to read other sources on options and not enough to judge any way of trading them. That source is silent on outcomes, costs and risks to the user, and it was written before the events that later tested the method. Buffett's letters add one dealer's losses and his warnings. No source gives outcomes for private buyers or sellers.

## Gaps

- What private investors' option trading has earned, from data, and independent studies of strategies such as selling calls against shares held. The one backtest here comes from a firm that offers the strategy.
- A worked payoff table for combinations of options. The value of a single call and put on the last day is now under "What an option is".
- Contract terms: contract size, margin for sold options, and the planned broker's rules for each permission level. Its commissions are now read.
- Cases in which hedging by formula failed. One dealer's losses and Buffett's criticism are above; no source describes a hedge that broke down.
- Swiss tax on options at cantonal level and for contracts held at a broker abroad. The federal treatment for private assets is under "In practice".
- Futures: the mechanics and pricing are now on [[futures]], from one lecture. Contract terms, costs and results are not in any source.

## Related

- [[leverage]]: borrowing to invest, which options also provide.
- [[volatility-funds]]: funds built on a measure of expected swings.
- [[professional-securities-trading-switzerland]]: when the tax authorities treat a private investor as a trader.
- [[short-selling]]: another way to gain from a fall.
- [[market-efficiency-and-return-predictability]]: the no-arbitrage reasoning in the wider research.
- [[interactive-brokers]]: the planned broker's accounts.
- [[warren-buffett]] and [[berkshire-hathaway]]: the investor whose letters report one derivatives dealer's losses, and his company.
