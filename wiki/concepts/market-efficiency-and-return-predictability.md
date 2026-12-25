---
type: concept
title: Market efficiency and return predictability
aliases: ["efficient markets", "efficient market hypothesis", "return predictability", "random walk", "value premium", "size premium", "momentum effect", "limits to arbitrage"]
tags: [markets, academic, valuation, factors, behaviour]
created: 2026-12-17
updated: 2026-12-25
---

# Market efficiency and return predictability

Whether prices already hold what is known, and so whether anything known today tells an investor what returns will be. The question sits under most of this wiki: under chart trading, under picking cheap shares, under holding an index fund, and under warnings about bubbles. This page starts from what one academic survey says the research has found, and adds two of the laureates' own lectures, a second committee text and practitioners' replies. The survey is the scientific background that the committee for the 2013 economics prize published for the award to Eugene Fama, Lars Peter Hansen and Robert Shiller. It is tier 2 and second-hand: it reports other people's studies, mostly on US data up to 2013, and gives few magnitudes.

## How it works

The survey sorts the evidence by horizon and by what is being compared.

- **Days and weeks.** Returns are close to unpredictable. What predictability there is, is too small to trade on after costs.
- **Years.** Returns are partly predictable from valuation: when prices are high against dividends or earnings, returns over the following years have tended to be lower.
- **Across shares.** Some groups of shares have earned more than others for long periods: cheap against book value, small, and recent winners.
- **Why it is not traded away.** Either the extra return is pay for risk, or it is mispricing that those who could correct it cannot afford to bet against for long.

## Evidence

> [!warning] Conflict
> Two statements above are contradicted by figures in later articles. The survey says the size premium has largely disappeared in more recent data; an article of 2014 computes 3.3% a year for US shares from 1991 to 2013, with a Sharpe ratio of 0.29 ([[asness-frazzini-israel-moskowitz-fact-fiction-momentum-2014|Asness et al. 2014]], p. 3). Fama says the value pattern was found in data back to 1927 with similar results; an article of 2015 computes 1.3% a year for the US value factor from 1926 to 1962, with a t-statistic of 0.63 ([[asness-frazzini-israel-moskowitz-fact-fiction-value-2015|Asness et al. 2015]], p. 13). On the numbers the articles are the stronger sources, since they print them and the survey and the lecture do not. Their authors are principals of a firm that sells factor funds, though the weak early value result cuts against their interest. The statements may also differ in what they measure: a premium can be positive and still too uncertain to tell from zero.

### Short horizons

- Short-horizon stock returns are slightly predictable, but "hardly any unexploited trading profits remain, once transaction costs are taken into account" ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], p. 16).
- An early test of trading rules, by Fama and Blume in 1966, found departures from a random walk too small for a rule built on them to survive trading costs ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], p. 13).
- Most event studies find that news is in the price at once. The main exception the survey names is the drift in prices after earnings announcements, found by Ball and Brown in 1968 ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], p. 15).
- Single shares tend to reverse over a day, while over three to twelve months winners go on winning; the two findings stand side by side ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], pp. 16, 43).

- **Size, not direction.** Engle's prize lecture agrees that returns over days are almost unpredictable and adds that the size of the moves is not: quiet and violent periods cluster ([[engle-nobel-lecture-2003|Engle lecture 2003]], p. 5). See [[volatility]].
- **Seconds.** On NASDAQ in 2008 and 2009 the order flow of 26 high-frequency firms predicted returns only briefly: the correlation was "essentially zero after two seconds" ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 9). What they earned from it was small, "approximately $0.43 per $10,000 traded" after exchange fees and before their own costs ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 24). News about the economy took seconds, not an instant, to reach prices ([[brogaard-hendershott-riordan-hft-price-discovery-2014|Brogaard, Hendershott and Riordan 2014]], p. 31). See [[high-frequency-trading]].
- **A one-month predictor, without costs.** On monthly S&P 500 data from February 1979 to November 2018, neither investor sentiment nor return momentum predicted the next month's price change alone; their product did, and its power "derives mainly from periods when sentiment has been declining and return momentum is negative" ([[frbsf-lansing-tubbs-sentiment-momentum-stock-returns-2018|Lansing and Tubbs 2018]], pp. 2–4). The letter prints no fit statistic in or out of sample, counts no trading costs and makes no allowance for the variables and subsamples tried ([[frbsf-lansing-tubbs-sentiment-momentum-stock-returns-2018|Lansing and Tubbs 2018]], pp. 3–4). Tier 2 as a central bank letter; as a trading result it is untested.

### Professional managers

- Studies of mutual funds since Jensen in 1968 generally find no positive risk-adjusted return after fees. In a study by Fama and French of 2010 the active funds taken together are close to the market portfolio, so that as a group they give their investors less than the market after costs ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], p. 45).
- This is the empirical counterpart of the argument from arithmetic on [[index-funds]] ([[sharpe-arithmetic-of-active-management-1991|Sharpe 1991]], paras. 4–6).
- **What risk-adjusted means here.** A return is set against the return the risk taken should have earned. In the capital asset pricing model that risk is beta, how strongly a holding moves with the market, and expected return rises in line with it ([[sharpe-nobel-lecture-1990|Sharpe lecture 1990]], p. 8). Jensen's measure is of this kind and rests on a market index, which the Sharpe ratio does not ([[sharpe-the-sharpe-ratio-1994|Sharpe 1994]], para. 37). See [[sharpe-ratio]] and [[asset-allocation]].
- **One market where funds did earn more.** Taiwan's equity mutual funds earned 0.43% a month above a four-factor benchmark from 1995 to 2005, after expenses, with weak statistical support (t = 1.90) ([[barber-lee-liu-odean-how-much-do-investors-lose-2009|Barber et al. 2009]], p. 19). The authors tie it to the losses of individuals, who did nine tenths of the trading there ([[barber-lee-liu-odean-how-much-do-investors-lose-2009|Barber et al. 2009]], pp. 6 and 19).
- **Where managers differ most.** Swensen offers a practitioner's yardstick for how efficient a market is: the yearly gap between managers in the top and the bottom quarter over ten years. By his figures it was 0.5 points in bonds, 2 in large US shares, 4 in foreign shares, 7.1 in absolute return, 9.3 in real estate, 13.7 in buyouts and 43.2 in venture capital ([[yale-swensen-guest-lecture-2011|Swensen 2011]], 44:08–45:10). The table has no named source, and it shows how far results spread and not that the better managers can be picked in advance.

### Long horizons

- Shiller's result of 1981: the real level of the S&P Composite index from 1871 to 1979 varied far more than the dividends later paid can justify if the rate for discounting them is constant ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], pp. 18–19).
- In a table the survey takes from a textbook of 2001, the ratio of dividends to price explains 15% of the variation in excess returns over one year and 60% over five. The survey does not state the market or the period, and flags that such figures are biased upward in small samples ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], p. 20).
- There are two readings. Either the return investors require changes over time, or prices swing with fads and are at times simply wrong. The survey says no agreed model explains it ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], p. 31).

- **A valuation ratio.** A Federal Reserve letter of 2017 reports Campbell and Shiller's finding that a high cyclically adjusted price-earnings ratio went with lower real returns over the following ten years ([[frbsf-lansing-stock-market-valuation-2017|Lansing 2017]], para. 6). It gives no figures and does not test it. See [[s-and-p-500-pe-ratio]].

### Across shares: value, size and momentum

| Pattern | What the survey reports | Papers it names | Locator |
|---|---|---|---|
| Value | Shares with a high ratio of book value to market value, that is, a low price-to-book ratio, have had higher average returns | Rosenberg, Reid and Lanstein 1985; Fama and French 1992 and 1993 | pp. 40–41 |
| Size | Small companies have had higher average returns. The premium has largely disappeared in more recent data | Banz 1981 | pp. 40–41, 43 |
| Momentum | Winners of the past 3 to 12 months outperform over the following year. The three-factor model does not capture it, and the survey says risk "seems unlikely" to explain it | Jegadeesh and Titman 1993 | p. 43 |

All rows: [[nobel-2013-understanding-asset-prices|Nobel committee 2013]]. The survey gives no size for any of the three premia.

- **Risk or mispricing.** The value premium is read by Fama and French (1995) as pay for the risk of distress, and by Lakonishok, Shleifer and Vishny (1994) as mispricing. The committee's own summary is that the higher returns "come with higher risk" ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], pp. 42, 44). Fama himself is less sure in his lecture; see the section on the laureates in their own words, below.

### Why mispricing can last

- Those who trade against a mispricing lose capital when it widens, and may be forced out before it closes. Some ride it instead: hedge funds held technology shares in the late 1990s ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], pp. 34–37).
- Shares added to an index rise on inclusion, a study of 1986 by Shleifer found, which bears on what index buying does to prices ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], p. 36).
- **A named case.** On 2 March 2000 Palm closed at $95 and each share of its parent 3Com carried about 1.5 Palm shares, worth about $143, yet 3Com closed at $82, which valued the rest of 3Com at minus $23 billion. The gap lasted for months because Palm shares were hard to borrow ([[thaler-nobel-lecture-2017|Thaler lecture 2017]], p. 16). His verdict: "Maybe given the difficulty of shorting there was no free lunch, but the market cannot possibly be called rational or efficient" ([[thaler-nobel-lecture-2017|Thaler lecture 2017]], p. 16). See [[short-selling]].

### Behavioural findings, and one investor's reply

- **Losers then winners.** Shares that had recently fallen went on to outperform shares that had recently risen, in studies of 1985 and 1987 by De Bondt and Thaler. Later work confirms the pattern, but "their interpretation has been disputed" ([[nobel-2017-thaler-background|Nobel committee 2017]], p. 25): higher risk would explain it too. The survey gives no sample, period or size. Thaler's own lecture gives the size: among New York Stock Exchange stocks ranked on five-year returns, the losers beat the market by a cumulative 46% over the next five years and the winners trailed it by 19%. It gives no sample years and no costs ([[thaler-nobel-lecture-2017|Thaler lecture 2017]], p. 14). By the usual measure of risk the winners were the riskier group ([[thaler-nobel-lecture-2017|Thaler lecture 2017]], pp. 14–15).
- **Prices that arbitrage did not correct.** Shares of closed-end funds typically trade at a value different from the assets they hold. And in six cases studied, a parent company was worth unambiguously less than its stake in a subsidiary it had partly listed, which the authors put down to the difficulty of selling the subsidiary's shares short ([[nobel-2017-thaler-background|Nobel committee 2017]], pp. 25–26). The reading of the fund discounts as investor mood has been answered with a model of rational investors ([[nobel-2017-thaler-background|Nobel committee 2017]], p. 26).
- **The committee's own verdict** on what explains return premia: "there is no general consensus among financial economists" ([[nobel-2017-thaler-background|Nobel committee 2017]], p. 25).
- **An investor's reply.** Buffett dismisses the apparatus. Talk of efficient markets, dynamic hedging and betas has value "to the purveyor of investment advice" ([[berkshire-letter-1987|Buffett letter 1987]], para. 91), and success comes from business judgement and from standing apart from the market's emotions ([[berkshire-letter-1987|Buffett letter 1987]], para. 92). This is assertion backed by his own record, not a test. The measured record of professional managers as a group is above.
- **A second investor, closer to the theory.** Howard Marks: "I believe there are inefficiencies. I just think it's hard to consistently take advantage of them." ([[google-talk-howard-marks-most-important-thing|Marks Google talk]], 26:29). Most people cannot beat the market "Because the market's pretty efficient." ([[google-talk-howard-marks-most-important-thing|Marks Google talk]], 52:53). On forecasts: "nobody's right consistently in making deviant forecasts" ([[google-talk-howard-marks-most-important-thing|Marks Google talk]], 22:16). For the amateur he says "index investing is a fine thing for the average amateur investor" ([[google-talk-howard-marks-most-important-thing|Marks Google talk]], 51:17). Tier 3: a talk that promotes his book, by the co-founder of a firm that sells active management of debt.
- **The populariser's own wording.** Burton Malkiel, whose book carried the random walk to general readers, claims less than the textbook version: "markets are reasonably efficient" ([[google-talk-malkiel-random-walk|Malkiel Google talk]], 23:14). Of the hundred-dollar bill on the pavement he tells students to pick it up, "because it isn't gonna be there for long" ([[google-talk-malkiel-random-walk|Malkiel Google talk]], 24:22). He adds that the case for index funds does not need efficiency at all, only the arithmetic of costs; see [[index-funds]]. Tier 3.
- **When a crowd prices well and when it does not.** Michael Mauboussin names three conditions, which he credits to James Surowiecki's book: differing views among those taking part, a working way of bringing them together, and rewards for being right ([[google-talk-mauboussin-success-equation|Mauboussin Google talk]], 53:44–54:15). When all believe the same thing the first is lost and prices can go far wrong, but "this doesn't happen all that much" ([[google-talk-mauboussin-success-equation|Mauboussin Google talk]], 54:45). Tier 3, an answer to a question from the audience.
- **The reply in writing, 1988.** Buffett on the academics who taught the theory: "Observing correctly that the market was frequently efficient, they went on to conclude incorrectly that it was always efficient." ([[berkshire-letter-1988|Buffett letter 1988]], para. 146). His evidence is his own and his teacher's record in arbitrage: unleveraged returns of 20% a year at Graham-Newman from 1926 to 1956 and "well over 20%" from 1956 to 1988, which he says he has not calculated exactly, against just under 10% for the general market ([[berkshire-letter-1988|Buffett letter 1988]], paras. 147 and 149). He concedes that "the market is reasonably efficient much of the time" ([[berkshire-letter-1988|Buffett letter 1988]], para. 152), and adds: "An investor cannot obtain superior profits from stocks by simply committing to a specific investment category or style." ([[berkshire-letter-1988|Buffett letter 1988]], para. 153). The record carries no measure of risk and is one investor's account of himself; the theory he attacks, always efficient, is stronger than the versions the laureates state above (this page's reading).

### Two of the laureates in their own words

The prize lectures of Fama and Shiller, read after the survey. Each is one side's account, and neither gives sizes for the patterns.

- **Fama's definition.** The question is "whether asset prices reflect all available information" ([[fama-nobel-lecture-2013|Fama lecture 2013]], p. 1).
- **Why the question cannot be settled by one test.** Any test needs a model of what returns ought to be. When a test fails, "we don't know whether the problem is an inefficient market or a bad model of market equilibrium" ([[fama-nobel-lecture-2013|Fama lecture 2013]], p. 2).
- **On the patterns across shares.** The size and value patterns were found in US data after 1962 and then, he says, in data back to 1927 and in other countries, with similar results; he gives no figures ([[fama-nobel-lecture-2013|Fama lecture 2013]], p. 17). The survey's remark that the size premium has largely disappeared is not taken up in the lecture. Asked whether the value premium is pay for risk or a mistake by investors, he answers "We don't know" ([[fama-nobel-lecture-2013|Fama lecture 2013]], p. 19). His three-factor model does not explain momentum, "which in my view is the biggest challenge to market efficiency" ([[fama-nobel-lecture-2013|Fama lecture 2013]], p. 18).
- **On long horizons.** The dividend yield explains more of returns over four years than over a month, but the errors of the forecast grow as well, so he does not count long-horizon returns as more predictable in the sense that matters to an investor ([[fama-nobel-lecture-2013|Fama lecture 2013]], p. 9).
- **Shiller's view.** He rejects the simplest model, in which "there is never a good time or bad time to enter the market" ([[shiller-nobel-lecture-2013|Shiller lecture 2013]], p. 5), and calls market efficiency "a half-truth" ([[shiller-nobel-lecture-2013|Shiller lecture 2013]], p. 34). He agrees that short-run returns are hard to predict and argues that this cannot tell an efficient market from one moved by fads ([[shiller-nobel-lecture-2013|Shiller lecture 2013]], pp. 6–7).
- **The split he draws.** For single companies the model is "a useful approximation of reality for individual firms"; it is for the market as a whole that he finds prices moving too much ([[shiller-nobel-lecture-2013|Shiller lecture 2013]], p. 20).
- **On funds, the two agree.** Fama calls active management "a bad deal for investors" ([[fama-nobel-lecture-2013|Fama lecture 2013]], p. 18). Shiller lists "The dominance of mutual funds that charge fees but consistently underperform the market" among the facts to be explained ([[shiller-nobel-lecture-2013|Shiller lecture 2013]], p. 24). See [[index-funds]].

Their dispute over bubbles is set out, with a conflict note, on [[market-bubbles]].

### Fama and Thaler in conversation, 2016

A filmed conversation published by their business school's magazine (tier 3: spoken and unreviewed, with figures from memory. The captions carry no speaker labels, and the source page says how each line was attributed).

- **Two questions in one.** Thaler splits the hypothesis into whether an investor can beat the market and whether prices are right. On the first he says he and Fama are in "virtually complete agreement" ([[booth-review-fama-thaler-are-markets-efficient|Fama and Thaler 2016]], 01:32, 03:04).
- **Fama's wording.** The hypothesis is "a very simple statement that prices reflect all available information" ([[booth-review-fama-thaler-are-markets-efficient|Fama and Thaler 2016]], 01:00). He does not claim it holds exactly: "the question is how inefficient are they" ([[booth-review-fama-thaler-are-markets-efficient|Fama and Thaler 2016]], 21:23).
- **What troubles Fama.** Prices respond to earnings news "very quick but not complete", and momentum "gives me the biggest problems" ([[booth-review-fama-thaler-are-markets-efficient|Fama and Thaler 2016]], 20:53–21:23). His lecture of 2013 describes the response to news as quick and complete ([[fama-nobel-lecture-2013|Fama lecture 2013]], p. 4); the spoken version is the weaker source and the later one.
- **Cheap shares.** Fama holds that they are riskier and calls the cause an open question; Thaler says such companies look frightening and agrees that the bet is risky ([[booth-review-fama-thaler-are-markets-efficient|Fama and Thaler 2016]], 21:56–25:33).
- **A stake.** Thaler: "we're both affiliated with Asset Management firms and both of our firms invest at least partially in small value stocks" ([[booth-review-fama-thaler-are-markets-efficient|Fama and Thaler 2016]], 27:10).
- Their exchange on bubbles is on [[market-bubbles]], and what both advise on funds is on [[index-funds]].

### A third position: Lo's adaptive markets

Andrew Lo, a finance academic, in a talk at Google on his book of 2017 (tier 3: unreviewed, for a general audience, with no test and no return data, and it promotes the book).

- **The same definition.** Efficiency is the notion that "financial market prices fully reflect all available information" ([[google-talk-andrew-lo-adaptive-markets|Lo Google talk]], 03:12), which is Fama's wording above.
- **Both schools at once.** His hypothesis is meant to reconcile them: "markets are not either efficient or inefficient they adapt to changing market conditions" ([[google-talk-andrew-lo-adaptive-markets|Lo Google talk]], 16:20).
- **Incomplete, not wrong.** "it takes a theory to beat a theory" ([[google-talk-andrew-lo-adaptive-markets|Lo Google talk]], 49:07). In his account the efficient-markets view is not wrong but incomplete, and the behavioural findings are not yet a theory that could replace it.
- **What he draws from it.** A fixed mix such as 60% shares and 40% bonds, held for the long run, makes sense in a stable environment. In an unstable one "these dynamic policies are going to have to replace the static investment policies" ([[google-talk-andrew-lo-adaptive-markets|Lo Google talk]], 05:18). He names no rule and shows no result. See [[time-in-the-market]].
- **For those without the time** he says an index fund "is the right answer" ([[google-talk-andrew-lo-adaptive-markets|Lo Google talk]], 57:31).
- The talk gives no way to tell which state a market is in, and no evidence that anyone has earned more by acting on the idea.

Two lectures from his MIT course, given in late 2008 during the financial crisis, are the same voice at greater length (tier 3; the slides and his one chart are not captured).

- **How much the standard theory covers.** He told his class that the course's theory "describes 80 to 90% of what happens in markets" ([[mit-15401-lo-efficient-markets-2|Lo efficient markets lecture II]], 1:17:16), without giving a basis.
- **On the rival school.** "Behavioral finance is not a theory, it's simply a collection of anomalies." ([[mit-15401-lo-efficient-markets-2|Lo efficient markets lecture II]], 1:10:03).
- **Why mispricing lasts.** He cites the line attributed to Keynes, that "the market can stay irrational much much longer than you can stay solvent" ([[mit-15401-lo-efficient-markets-2|Lo efficient markets lecture II]], 42:09). See "Why mispricing can last" above.
- **A way to tell the state of a market.** His one chart is the rolling five-year autocorrelation of monthly S&P returns from 1871 to April 2003, which "is not zero, but more importantly, it does not decline monotonically over time" ([[mit-15401-lo-efficient-markets-3|Lo efficient markets lecture III]], 15:38). The capture holds only his description of it, and no rule is tested.
- **Premia and strategies vary.** The risk premium "is not a universal constant" ([[mit-15401-lo-efficient-markets-3|Lo efficient markets lecture III]], 06:14), and "strategies will wax and wane through different cycles" ([[mit-15401-lo-efficient-markets-3|Lo efficient markets lecture III]], 09:54).
- **A dated forecast.** Late in 2008: "Hedge funds are pulling out and markets will become less efficient over the next couple of years." ([[mit-15401-lo-efficient-markets-3|Lo efficient markets lecture III]], 23:54). The wiki holds nothing on whether that happened.
- **His own caution.** He calls the hypothesis "a conjecture at this point" ([[mit-15401-lo-efficient-markets-3|Lo efficient markets lecture III]], 38:50).

### A lecturer's verdict: Shiller in 2011

Shiller teaches the hypothesis as "you cannot beat the market, because the market has all the information in it" ([[yale-shiller-efficient-markets-2011|Shiller efficient markets lecture 2011]], 00:31), and calls it "a theory that is a half-truth" ([[yale-shiller-efficient-markets-2011|Shiller efficient markets lecture 2011]], 00:01). Tier 3: a lecture by a party to the dispute, with simulations judged by eye and no test of his own.

- **Where he accepts it.** "You can't expect to routinely profit from information that's already out there." ([[yale-shiller-efficient-markets-2011|Shiller efficient markets lecture 2011]], 25:22). His summary of Fama's review of the early tests: "it's not uniform, there are some negative results, but the evidence is that markets are remarkably efficient" ([[yale-shiller-efficient-markets-2011|Shiller efficient markets lecture 2011]], 31:49).
- **Where he does not.** His own guess is that prices are not a pure random walk but revert slowly, so that "there are profit opportunities, but they take a long time to come" ([[yale-shiller-efficient-markets-2011|Shiller efficient markets lecture 2011]], 1:06:01).
- **His close.** "You can beat the market, but simple trading rules like Edwards and McGee are not powerful, short-run profit opportunities." ([[yale-shiller-efficient-markets-2011|Shiller efficient markets lecture 2011]], 1:07:08). The video's description says he concludes that the slowly reverting model fits better; in the speech he says maybe.

### Valuation, later returns and what investors expected

- **The ratio does not forecast the payout.** For US shares "the price-to-dividend ratio is uncorrelated with future real dividend growth" ([[frbsf-williams-bubbles-tomorrow-yesterday-2013|Williams 2013]], para. 16).
- **It goes before low returns.** "a high price-to-dividend ratio today predicts relatively low average future stock returns", stated without a size or a horizon ([[frbsf-williams-bubbles-tomorrow-yesterday-2013|Williams 2013]], para. 38).
- **Investors expected the opposite.** Surveyed investors expected high returns when the ratio was high ([[frbsf-williams-bubbles-tomorrow-yesterday-2013|Williams 2013]], para. 23). That fits poorly with the reading that a high price reflects a low return knowingly accepted, and well with extrapolation; the letter is one side of the dispute and both readings remain open.
- **A third reading: luck.** Harvey adds that many published patterns are neither risk nor mispricing but chance findings among many tests; on his raised hurdle the long-standing, very significant factors hold up and newer ones mostly do not ([[harvey-risks-of-historical-backtests|Harvey backtests talk 2015]], 1:09:07–1:09:39). See [[backtesting-pitfalls]].
- **Indexing needs the others.** Sharpe, arguing for index funds, grants that not everyone can index: active managers' research keeps prices near value and lets indexed investors "catch a free ride without paying the costs" ([[sharpe-indexed-investing-prosaic-way|Sharpe indexed investing talk]], para. 50).
- **Which risks fund buyers act on.** Buyers of US funds, 1996 to 2011, adjusted past returns for market risk and for little else ([[barber-huang-odean-which-factors-matter-2016|Barber, Huang and Odean 2016]], p. 40). The authors say this shows what investors attend to and not which risks are priced ([[barber-huang-odean-which-factors-matter-2016|Barber, Huang and Odean 2016]], pp. 7–8).
- **A fit that failed after it was published.** A model that explained 61% of the movement in the US price-earnings ratio over 1954 to 2010 from demographics alone forecast a fall by half; by the end of 2016 the ratio stood at more than twice the forecast, and the authors granted that the relation could be spurious ([[frbsf-boomer-retirement-equity-forecasts-2011-2018|FRBSF boomer retirement pieces]], paras. 19, 93 and 95). It forecast a valuation ratio and never tested valuation against returns, so it bears on how far a good in-sample fit can be trusted and not on the findings above.
- **The long-horizon link, weaker since 1996.** A letter of January 2018 confirms that high valuation ratios went with low later price growth and reports that the relation "has become weaker" once data after 1996 are added: the line fitted until then predicted "roughly a 4% decline" over ten years from December 1996, and the market "grew by 4% annually" ([[frbsf-mertens-shultz-tubbs-valuation-ratios-2018|Mertens, Shultz and Tubbs 2018]], p. 2). See [[expert-forecasts]].
- **A dissent on why prices move.** Lansing's letter of 2007 treats large swings as departures from fundamentals and dismisses changing discount rates as the explanation ([[frbsf-lansing-asset-price-bubbles-2007|Lansing 2007]], p. 1), against the reading in the prize committee's survey above. He argues from his own model.

### Four famous records set against factors

A practitioner article by three AQR employees (tier 3) regresses four well-known records on factor portfolios.

- **Berkshire Hathaway, 1977 to May 2016:** market, quality, low-risk and value exposure account for all but 3.6 points of 17.6 a year above cash, and the rest has a t-statistic of 1.03 ([[brooks-tsuji-villalon-superstar-investors-2019|Brooks, Tsuji and Villalon 2019]], p. 5).
- **Magellan under Peter Lynch, May 1977 to May 1990:** 20.8% a year above cash before fees, of which seven factors left 8.3 points unexplained, with a t-statistic of 4.53 ([[brooks-tsuji-villalon-superstar-investors-2019|Brooks, Tsuji and Villalon 2019]], p. 9).
- **The Quantum Fund, March 1985 to May 2004:** 20.2% a year above cash after fees; the regression assigns 10.6 points to a trend factor across asset classes and leaves −2.5 points ([[brooks-tsuji-villalon-superstar-investors-2019|Brooks, Tsuji and Villalon 2019]], p. 7).
- **PIMCO's Total Return Fund, January 1994 to September 2014:** before fees, four bond factors account for all but 0.3 points of 4.3% a year above cash ([[brooks-tsuji-villalon-superstar-investors-2019|Brooks, Tsuji and Villalon 2019]], p. 6).

The article reads this as support for factor investing, which its authors' firm sells. Its own caveat is that it "picks four managers, out of thousands, who happened to do very, very well" ([[brooks-tsuji-villalon-superstar-investors-2019|Brooks, Tsuji and Villalon 2019]], p. 4). One of the four keeps a large unexplained return, before fees. The factors are measured before costs and several were defined decades after the records began, so the exercise cannot show that the managers had no skill; see [[berkshire-hathaway]].

## Criticisms and limits

- **One survey, second-hand.** None of the papers it names has been read. It was written to explain a prize, and it reports almost no magnitudes: no size for the value, size or momentum premium, for the shortfall of funds or for costs.
- **Two lectures by interested parties.** Each laureate argues his own side. Fama states that he is a consultant to, a board member of and a shareholder in a fund company ([[fama-nobel-lecture-2013|Fama lecture 2013]], p. 20). Shiller co-founded firms that built products on his house price indices ([[shiller-nobel-lecture-2013|Shiller lecture 2013]], pp. 21, 23 and 33).
- **Mostly the United States, to 2013.** It says the value pattern was also found outside the United States and in earlier US data ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], pp. 41, 51). Nothing concerns Switzerland, and tax is not discussed.
- **A pattern in past averages is not a strategy.** The survey does not say what the patterns earned after costs, how long they failed for, or what happened after they were published. See [[strategy-decay]] and [[backtesting-pitfalls]].
- **It tests no chart tool.** Moving averages, chart patterns and candle shapes are not in it. See [[technical-analysis]].
- **Its own slips.** The source page lists three places where the document mislabels something.

## In practice

What it changes on other pages:

- **[[technical-analysis]].** Past prices are not worthless: they carry information over 3 to 12 months. Over days, what they carry does not survive costs.
- **[[value-investing]].** A trading course's claim that shares with a low price-to-book ratio are proven to outperform has a basis in the direction of the finding. The size of the effect, whether it is pay for risk, and whether it persists are not settled by this source.
- **[[index-funds]].** The finding that active funds as a group trail after fees is supported at tier 2, without any of the percentages creators quote.
- **[[time-in-the-market]] and [[market-bubbles]].** High valuations have gone with lower returns over the following years, and they say little about when. That active investors cannot easily correct a mispricing is the survey's reason bubbles can last.
- **[[trend-following-and-breakouts]].** The momentum finding is the academic relative of trend rules. The survey tests no breakout rule and no 200-day rule.

## Synthesis

The survey draws a line the creator videos do not. Over days and weeks, prices are close enough to unpredictable that costs eat what is left, which fits what the wiki's one set of published chart tests found ([[moving-averages]]) and what the studies of day traders found ([[day-trading]]). Over years, valuation tells something about returns, and across shares cheapness and recent strength have paid, which gives the value investor and the trend follower each a foothold. Sizes for both are now on [[factor-premia]] and [[trend-following-and-breakouts]], before costs and from authors who sell the strategies; both readings of it, risk and mispricing, remain open. Rests on [[nobel-2013-understanding-asset-prices|Nobel committee 2013]] for the research, with the Fama and Shiller lectures and [[nobel-2017-thaler-background|Nobel committee 2017]] beside it, all of them survey or argument, and on [[sharpe-arithmetic-of-active-management-1991|Sharpe 1991]] for the arithmetic.

## Gaps

- The papers themselves, for the sizes: Fama and French 1992 and 1993 on value and size, Jegadeesh and Titman 1993 on momentum, Fama and French 2010 on mutual funds. None is in the wiki.
- What happened to these patterns after publication and after costs. A candidate is listed on [[source-suggestions-2026-12]].
- Evidence for markets outside the United States, and for Switzerland.
- More replies to the efficient-markets view from practitioners with long records. Buffett's, Marks's, Malkiel's and Swensen's are above.

## Related

- [[index-funds]]: active against passive.
- [[technical-analysis]], [[moving-averages]], [[trend-following-and-breakouts]]: price history as a signal.
- [[value-investing]], [[intrinsic-value]]: buying below value.
- [[market-bubbles]], [[time-in-the-market]]: valuation and later returns.
- [[investor-behaviour]]: the behavioural reading.
- [[strategy-decay]], [[backtesting-pitfalls]]: why a past pattern may not pay.
