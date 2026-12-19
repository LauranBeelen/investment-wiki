---
type: concept
title: Mean reversion trading
aliases: ["mean reversion", "buying pullbacks", "pullback trading", "short-term reversal"]
tags: [trading, systematic, short-term]
created: 2026-12-08
updated: 2026-12-19
---

# Mean reversion trading

A short-term approach that buys a stock after a brief fall, on the expectation that the price returns to where it was heading, and sells on the bounce. On the short side it sells a stock after a sharp rise. Holding periods are days.

Most of this page comes from one interview with Cesar Alvarez, who traded little else for his first eight years and sells signals for strategies of this kind. See [[cesar-alvarez]]. He describes the family and withholds the rules. The one set of numbers comes from a blog post by a different trader, Adam Grimes, who found the effect while testing something else.

## How it works

- **The setup.** A stock that has been rising falls for two or three days in a row. The trader buys, waits for it to bounce, and sells when it does ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 55:22–56:24).
- **No confirmation.** Waiting for the price to turn up first, for instance above the previous day's high, removes "80%" or "90%" of the edge in his tests. The trader has to buy while the price is still falling, and it usually falls for another day or two ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 54:50–55:22, 56:24).
- **Entries.** His early strategies bought at the close or the open. Later ones used limit orders, which he says opened "a whole new world" ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 45:33–46:05). See [[order-types]].
- **Which signals to take.** When there are more candidates than positions, he takes the most volatile stocks ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:41:55–1:42:25).
- **Exits.** A bounce, or a time limit of about eight days ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 57:58).
- **The short version.** His "Exploding Stars" strategy sells short a stock that has gone "straight up", with a high limit order during the day, and covers within a few days. The version he sells trades only when the market is below its 200-day moving average ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 49:41–50:42, 53:18). See [[short-selling]].

## Stops

Alvarez's most distinctive claim. Larry Connors asked him to test a 5% stop-loss. Each wider stop he tried gave better results, up to 50%, and no stop at all gave the best ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 56:56–57:58).

- He still uses a 50% stop and the eight-day time limit. They make the tested results a little worse and make it easier for him to go on trading the strategy ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 57:58–59:29).
- Without a tight stop, risk is controlled by keeping each position small. His worst loss on a long position was about 75% ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 59:29). See [[position-sizing]].
- He does not generalize. His breakout and trend strategies have stops, and a client who needs one should "understand what you're giving up" ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:00:02–1:00:33).

The conflict with sources that put a stop on every position is marked on [[order-types]].

## Evidence

### A published test

Adam Grimes tested a rule with one condition: buy a stock at the close when it closes below the previous day's low, and sell short when it closes above the previous day's high. He ran it on 600 stocks over ten years and on futures and currencies ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], paras. 12–14). Excess return over each market's normal return, in basis points (hundredths of a percent), after the number of days shown ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], table 16.17):

| Days after | Stocks, buy | Stocks, sell | Futures, buy | Futures, sell | Currencies, buy | Currencies, sell |
|---|---|---|---|---|---|---|
| 1 | 9.1** | -8.9** | 1.6 | -3.3* | 1.8 | -2.8* |
| 5 | 20.7** | -23.5** | 0.7 | -2.1 | -2.7 | 0.0 |
| 10 | 17.9** | -35.1** | 0.1 | -4.4 | -5.3 | 0.9 |
| 20 | 12.4** | -48.0** | -3.6 | 3.8 | -11.8* | 3.1 |

Two stars mark significance at the 0.01 level and one star at 0.05, as printed.

- In stocks the effect is statistically significant at every horizon and small: about a fifth of one percent over five days on the buy side, before any costs.
- In futures and currencies there is almost nothing. He says these markets come closer to a random walk than stocks do ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], para. 15).
- He arrived here from a test of moving averages. Buying the first close below an average gave a similar pattern, and removing the average left it intact ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], paras. 12–13). See [[moving-averages]].
- A related observation from another post: in the days after a "death cross", which fires after falling prices, stocks closed higher 55% to 61% of the time against a normal 50.6% ([[grimes-death-and-golden-crosses|Grimes Sep 2014b]], para. 13, table).
- The sample contains no company that was delisted or went bankrupt, as he says himself ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], para. 17). That flatters a rule that buys falling stocks.

This agrees with Alvarez on stocks and on currencies, where he has not seen mean reversion work. On futures the two differ.

> [!warning] Conflict
> Alvarez says he has seen mean reversion work in futures in tests for clients ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:09:55). Grimes's one rule shows almost nothing in futures ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], para. 14).
>
> Neither is stronger. Both are tier 3. Grimes shows a table for one simple rule; Alvarez shows nothing. They are not testing the same rule, and neither shows enough to say more.

### Alvarez's account

- His account of results: from 2003 to 2008, winners of 10% to 30% were common and his account moved 5% in a day ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 38:20–38:51). No figures are shown.
- The edge has shrunk since, as more people trade it ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 55:22). See [[strategy-decay]].
- Outside the US he believes it is stronger. He has tested Canada, where the individual trades are good and there are too few stocks to fill a portfolio. For Australia he relies on what others tell him ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:07:17–1:08:52).
- He has not seen it work in currencies, and has seen it work in futures in tests for clients ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:09:55).

## Criticisms and limits

- **The numbers are thin.** One blog post, one simple rule, ten years that the post does not date, no failed companies and no costs. His Fibonacci post describes a universe of the same size as ten years from 2001 ([[grimes-testing-fibonacci-part-1|Grimes Nov 2013a]], para. 2), so the sample may be that one (this page's reading). The table is an image in the post; its figures were read from the image on 8 December 2026 and are not in the text capture. An excess of 20 basis points over five days has to pay for two trades.
- **A conflicted main source.** He sells mean reversion signals and co-wrote books promoting the approach with Connors ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 47:40–48:10).
- **Large single losses.** By his own account a long position can lose 75% and a short position can double against the trader overnight ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 39:23, 59:29).
- **Hard to follow.** He ranks it as harder to trade than trend following, because the trader buys what is falling ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 54:50–55:22).
- **Variants are not diversification.** He once traded four mean reversion strategies and concluded they were one, since they triggered together ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 40:56–41:26).
- **Costs.** A strategy that trades every few days pays commissions and spreads often. The interview does not say how his tests account for them. See [[backtesting-pitfalls]].
- **Nothing for Switzerland.** No source covers Swiss or European stocks, or how frequent trading is taxed for a Swiss resident.

## Gaps

- A published test of a short-term reversal rule that includes costs and companies that failed. The one test here has neither.
- The books Alvarez wrote with Connors, which he says contain rules that were public and later stopped working.

## Related

- [[trend-following-and-breakouts]]: the opposite kind of strategy, which he added for diversification.
- [[strategy-decay]]
- [[backtesting-pitfalls]]
- [[technical-analysis]]: the chart indicators that short-term traders use.
- [[larry-connors]]
- [[moving-averages]]: the test that turned out to be measuring mean reversion.
- [[adam-grimes]]
