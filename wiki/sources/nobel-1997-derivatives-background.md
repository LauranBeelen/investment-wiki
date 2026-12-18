---
type: source
title: "Additional background material on the Bank of Sweden Prize in Economic Sciences in Memory of Alfred Nobel 1997"
aliases: ["Nobel committee 1997"]
kind: article
authors: ["The Royal Swedish Academy of Sciences"]
publisher: "The Royal Swedish Academy of Sciences, on NobelPrize.org"
published: 1997-10-14
url: https://www.nobelprize.org/prizes/economic-sciences/1997/advanced-information/
drive_id:
raw: raw/articles/nobel-1997-derivatives-background-raw.md
status: ingested
tier: 2
ingested: 2026-12-17
tags: [article, options, derivatives, option-pricing, black-scholes, volatility, hedging, risk-management, history]
created: 2026-12-17
updated: 2026-12-18
---

# Additional background material on the Bank of Sweden Prize in Economic Sciences in Memory of Alfred Nobel 1997

The background text issued with the 1997 prize in economic sciences, which the Royal Swedish Academy of Sciences gave to Robert C. Merton and Myron S. Scholes "for a new method to determine the value of derivatives" (paras. 4–6). It is dated 14 October 1997 (para. 3), names no individual author and does not call itself a draft or a final version. About 3,100 words: 31 paragraphs of text (paras. 7–37) and 14 references (paras. 38–51). Text captured on 2026-12-17 in [[nobel-1997-derivatives-background-raw]]; three images were not captured, two of which hold the formula.

**Tier 2 because:** it is a prize committee's account of published research, written for a general scientific readership; it reports other people's work and contains no data.

**Conflicts of interest:** none known. The text exists to explain a prize, so it sets out the laureates' work at its strongest (this page's reading). It says nothing about what the laureates did commercially.

**How to use it:** for plain definitions of options and for the logic of the pricing method: what an option's value depends on, and which input cannot be observed. It cannot support any statement about what buyers or sellers of options earned, about costs, or about anything after October 1997.

## Summary

The text starts from risk. Financial markets let firms and households pass risks to others who are willing and able to carry them, and options and futures are tools for that. A future fixes a price for later delivery. An option gives a right without an obligation, so it protects against a loss on one side only. Such tools have to be priced correctly to be of use (para. 7).

Pricing was the hard part. Attempts from 1900 onward needed a risk premium that depends on investors' attitude to risk and cannot be observed (paras. 10–12). Fischer Black, Scholes and Merton showed in 1973 that none is needed. A holder of shares can sell options against them in a ratio that cancels the risk, a riskless holding must earn the riskless interest rate, and that condition fixes the option's value (paras. 13–16). The formula needs five inputs, and only the share's volatility has to be estimated (para. 18).

The rest describes what followed: traders on an options exchange took up the formula within two years, and the same reasoning came to value other derivatives, company debt and shares, investment projects and insurance (paras. 23–30).

## Key claims

### What options and futures are

- Markets for options, futures and other derivative securities move risk towards those willing and able to take it (para. 7). The text gives no formal definition of a derivative. It calls corporate liabilities derivative instruments because their value depends on the value of the firm (para. 25).
- A future promises delivery of an item at a set price at a later date. A copper mine that sells its metal in advance passes the price risk to the buyer of the contract (para. 7).
- Options "give the right, but not the obligation, to buy or sell something at a pre-specified price in the future". A British importer who must pay in dollars can buy call options on dollars against a fall in sterling (para. 7).
- A call is the right to buy. The worked example is a call on a share at a strike price of $100 in three months (para. 14). A put is the right to sell at the strike price, which limits the holder's loss (para. 28).
- A European option can be exercised only on a certain date, an American option at any time up to a certain date (para. 14).

### Why earlier attempts failed

- Louis Bachelier valued stock options in a thesis of 1900, with a zero interest rate and share prices that could turn negative (para. 10). A formula by Boness in 1964 came close to the later one but needed an unknown interest rate that included pay for the share's risk (para. 11).
- Every attempt before 1973 needed a risk premium. It reflects investors' attitude to risk, which is "hard or impossible to observe in reality" (para. 12).

### The method

- The laureates saw that "it is not necessary to use any risk premium when valuing an option". The premium does not vanish: "it is already incorporated in the stock price" (para. 13).
- An option's *delta* is how much its value changes when the share price changes (para. 14).
- In the example the delta is one half. An investor who sells twice as many options as the shares he owns holds a riskless position for small price moves. It must earn the return of a three-month treasury bill, or arbitrage would remove the difference (para. 15).
- Delta changes as the share price moves and time passes, so the holding has to be adjusted. The derivation assumes this is done continuously and at no cost: "transaction costs were later introduced by others" (para. 16).
- Merton showed that the result needs no market equilibrium, only the absence of arbitrage (para. 21).

### What the formula says

For a call, as the text describes it in words (para. 18):

| Input, with the text's symbol | The call is worth more when it is | Observable |
|---|---|---|
| Current share price, S | higher | yes |
| Volatility of the share price (its standard deviation), sigma | higher | no |
| Risk-free interest rate, r | higher | yes |
| Time to maturity, t | longer | yes |
| Strike price, L | lower | yes |

- "All the parameters in the equation can be observed except sigma, which has to be estimated from market data" (para. 18).
- Run the other way, a known option price gives the market's own estimate of the volatility (para. 18). The text does not use the term implied volatility.
- No expected return on the share and no risk premium is among the inputs (this page's reading of paras. 13 and 18).

### Extensions and other uses

- The same method values currency options, interest rate options and options on futures (para. 23).
- Later work relaxed the original assumptions, which the text calls "somewhat restrictive": it allows interest rates and volatility that vary at random, price jumps and transaction costs (para. 24).
- A share can be seen as an option on the whole firm: when loans fall due, the shareholders may repay them but need not. The method therefore values shares and other corporate liabilities (para. 25).
- Flexibility in an investment project, such as stopping and restarting production, can be valued as an option (paras. 9 and 27).
- Insurance against a bond issuer's bankruptcy is close to a put option on the bond. So "an insurance company not only competes with other insurance companies, but also with the option market" (para. 28).

### Practice and growth

- The Chicago Board Options Exchange began trading options in April 1973, "one month before publication of the option-pricing formula". By 1975 traders there used the formula, on programmed calculators, to price and protect their positions (para. 30).
- As of October 1997, "thousands of traders and investors use the formula every day" (para. 30).
- The method "contributed substantially" to the rapid growth of derivatives markets "in the last two decades" (para. 8). No market size is given.
- Portfolio managers use put options to reduce the risk of large falls in share prices. Companies use derivatives to reduce risk. Banks use the method to design and value new products and to reduce their own risks (para. 32).
- Fischer Black died in August 1995. The text credits the work to him as well (paras. 8 and 37).

## Evidence and method

- A descriptive account of published theory. No data, no sample, no returns.
- One worked example with invented numbers: a $100 strike, three months, a delta of one half (paras. 14–15).
- 14 references dated 1969 to 1989 (paras. 38–51). None has been read for this wiki.
- The formula stood in two images that were not captured. This page relies on the description in words (para. 18).

## Limits and open questions
- **Theory and history only.** Nothing on what buyers or sellers of options earned, on option prices, on trading costs or on how a private investor buys an option.
- **Dated October 1997.** It cannot know how the markets, the method or its users fared afterwards. Its two decades of growth are roughly 1977 to 1997 (this page's reading of para. 8).
- **Written to honour the work.** It does not ask how well the formula fits market prices, and it describes no case in which the method failed or derivatives caused losses.
- **The hedge is approximate.** The riskless position holds for "reasonably small" price moves (para. 15) and assumes continuous trading at no cost (para. 16).
- **Country.** The examples use dollars, a Chicago exchange and a British importer. Nothing bears on Switzerland, and taxes are not mentioned.
- **Capture.** Apostrophes are garbled in places (*Bachelierís*), the parameter that measures a share's risk appears as *b* where the cited title says betas (paras. 36 and 51), and the reference list gives the same page range, 637-654, for two different articles of 1973 (paras. 39 and 45), so one is probably wrong (this page's reading).

## Feeds into

- Concepts: [[options]], [[volatility-funds]]
- Analyses: [[source-suggestions-2026-12]]
- Not yet on any page: filed in the batch of 2026-12-17.
