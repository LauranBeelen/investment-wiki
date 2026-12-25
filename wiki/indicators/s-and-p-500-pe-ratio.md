---
type: indicator
title: S&P 500 price-to-earnings ratio
aliases: ["S&P 500 P/E", "market P/E", "price-earnings ratio", "PE ratio", "earnings multiple", "CAPE", "cyclically adjusted price-earnings ratio"]
category: valuation
data_source:
series_id:
frequency:
tracked: false
tags: [valuation, us-equities]
created: 2026-12-07
updated: 2026-12-25
---

# S&P 500 price-to-earnings ratio

## Definition

The price of the index divided by the earnings of its companies: how many dollars of market value stand behind each dollar of yearly profit.

- Jeremy Grantham puts it as "for every dollar of earnings, you have $65 of market value" when the ratio is 65 ([[doac-grantham-bubble-warning|Grantham 2026]], 01:33).
- For a single stock, a ratio of 20 means paying about $20 for each $1 of annual earnings ([[tilbury-40-years-investing-knowledge|Tilbury Sep 2026]], 33:38).
- Grantham and Fin Tek do not say which earnings they mean: the last twelve months, a forecast or an average of several years. The one defined version is below. Grantham says the US figure is 35 or 40 "depending on how you do it" ([[doac-grantham-bubble-warning|Grantham 2026]], 01:33).
- Grantham speaks of "the US market" and does not name the S&P 500. Fin Tek's host names the S&P 500 and describes the ratio loosely as the average stock's price against the average profits of US companies ([[fintek-buffett-advice-2026|Fin Tek 2025]], 07:41).
- No source names a data series, so `data_source` is empty.

**One defined version.** The cyclically adjusted price-earnings ratio, CAPE, is "the real, that is, inflation-adjusted, value of the S&P 500 divided by the real earnings of companies in the index averaged over the most recent 10 years" ([[frbsf-lansing-stock-market-valuation-2017|Lansing 2017]], para. 6). The definition is from an economic letter of the Federal Reserve Bank of San Francisco of November 2017 (tier 2; a short research note, not a peer-reviewed paper), which credits the measure to Campbell and Shiller.

## Readings quoted by sources

| As of | Market | Reading | Source |
|---|---|---|---|
| 1989 | Japan | 65 | [[doac-grantham-bubble-warning\|Grantham 2026]], 01:33 |
| 1998–99 | US market | 31, against "a more normal 17" (he also says 15 to 17) | [[doac-grantham-bubble-warning\|Grantham 2026]], 13:28–14:01 |
| 2000, the technology bubble | US market | 35 | [[doac-grantham-bubble-warning\|Grantham 2026]], 01:33 |
| "Today", in a clip uploaded 2026-06-25 with no recording date | US market | 35 or 40, "depending on how you do it" | [[doac-grantham-bubble-warning\|Grantham 2026]], 01:33 |
| 2025-10-23 | S&P 500 | "Over 30" | [[fintek-buffett-advice-2026\|Fin Tek 2025]], 07:41 |
| "Historically" | S&P 500 | "Between 16 and 20" | [[fintek-buffett-advice-2026\|Fin Tek 2025]], 08:13 |

Fin Tek's host adds that the ratio was last this high before the 2021 correction, and before that in 2008 ([[fintek-buffett-advice-2026|Fin Tek 2025]], 07:41).

> [!warning] Conflict
> The two sources do not line up. Grantham compares today with 2000 and says the present market is priced higher. Fin Tek's host says the last comparable readings were in 2021 and 2008, and gives "over 30" eight months before Grantham's "35 or 40". Neither defines the earnings measure, so the gap may come from different definitions as much as from different dates. Grantham is the stronger source: tier 3, a professional recalling figures he has worked with, though from memory. Fin Tek is tier 4 and reads from a chart it does not name. A defined series from a primary source is needed before any of these readings is used.

**Readings with a definition.** The CAPE averaged around 30 in the third quarter of 2017. Its earlier peaks were 43 in 2000 and 31 in 1929 ([[frbsf-lansing-stock-market-valuation-2017|Lansing 2017]], para. 11). These and Faber's, below, are the only readings on this page whose measure is stated.

**A fund seller's readings of the same measure.** Mebane Faber, in a talk of July 2014 (tier 3: he runs a firm whose fund buys the countries with the lowest ratios, and every figure is spoken from slides that are not in the capture). For the United States he gives an average since 1881 of "around 16, 17 times earnings" ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 14:39), 45 in the late 1990s and 5 in the early 1980s ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 15:10), and "around 26" at the time of the talk ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 15:41). For Japan at its peak he reads from his chart "like 95 or maybe it's 99" ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 24:32).

> [!warning] Conflict
> Japan at its peak is 65 in Grantham's recollection and about 95 on Faber's chart. The United States in 2000 is 35 for Grantham, 43 for Lansing and 45 for Faber (all cited above). Lansing is the strongest source: tier 2, in writing, with the measure defined. Faber names the same measure and comes close to him. Grantham defines none, so his figures may be for another ratio. For Japan the wiki has no tier 2 reading.

**A dated reading with a method, from an asset manager.** At the start of 2026 the cyclically adjusted price-earnings ratio of US shares stood at "nearly 40", the 96th percentile since 1980; other developed markets were near their median and the MSCI Emerging Markets index stood at 23 ([[aqr-capital-market-assumptions-2026|AQR assumptions 2026]], p. 4). The reading sits inside Grantham's range above and below the peak of 43 that Lansing gives for 2000. From it the firm derives a low expected return without assuming that the ratio falls; see [[long-run-asset-returns]].

## Why it matters

- It is Grantham's main evidence that the US market is in a bubble, "arguably" the biggest wave of valuation it has seen ([[doac-grantham-bubble-warning|Grantham 2026]], 01:33, 10:21, 15:02). See [[market-bubbles]].
- A high ratio has gone with lower returns over the following five years. Humphrey Yang reports this from a chart by the writer Nick Maggiulli ([[yang-investing-2026-beginners-guide|Yang 2025]], 11:47–12:19). Yang is a tier 4 source retelling an article the wiki has not ingested, and the data behind the chart is not described.
- The same link from a central bank's letter, still second-hand: "Campbell and Shiller found that higher values of the CAPE ratio predicted lower future real returns on stocks over subsequent 10-year periods." ([[frbsf-lansing-stock-market-valuation-2017|Lansing 2017]], para. 6). The letter gives no size, sample or period for it and does not test it.
- **A seller's own count points the same way.** Faber: "The more you pay for stocks, the lower your future returns are." ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 15:41). By his figures the ten best years to buy in 114 years began at a ratio of about 11 and returned 16% a year after [[inflation-and-cash|inflation]], and the ten worst began at about 23 and lost money ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 18:17). His tests are not published in the talk and count no costs or taxes. Tier 3, and it supports nothing by itself.
- Grantham offers one worked case. In 2000 his firm's ten-year forecast for US equities was minus 2% a year, and the result was minus 3 ([[doac-grantham-bubble-warning|Grantham 2026]], 09:50–10:21). This is his own account of his firm's record.
- Fin Tek's host uses the ratio as one of four signs that the market was expensive in October 2025 ([[fintek-buffett-advice-2026|Fin Tek 2025]], 07:41–08:13).

## How to read it

- **Against its own history.** Grantham and Fin Tek compare their readings with a "normal" level, 17 and 16 to 20, and Faber with a long-run average of 16 to 17. The reading assumes the ratio returns to that level.
- **A level that moves.** Lansing's letter assumes no fixed level: the ratio near 30 in 2017 stood about 8% above what his four economic series explained ([[frbsf-lansing-stock-market-valuation-2017|Lansing 2017]], para. 21), which puts his fitted level near 28 (this page's arithmetic). On that reading what counts as normal moves with interest rates, growth and inflation.
- **What a return to normal implies.** In Grantham's show of hands in 1998–99, 400 market professionals agreed that a fall from 31 to 17 within ten years would guarantee a major bear market ([[doac-grantham-bubble-warning|Grantham 2026]], 13:28–14:32). Fin Tek's host says a return to the historical range "would take a 50% drop" ([[fintek-buffett-advice-2026|Fin Tek 2025]], 08:13). See "Caveats" on that figure.
- **Over which horizon.** By Maggiulli's chart, as Yang reports it, the link with returns is visible over five years and fades with time: over any 20-year period US stocks had no negative return after inflation with dividends included, and over 30 years returns "generally converged" ([[yang-investing-2026-beginners-guide|Yang 2025]], 12:19–12:50). Yang concludes that one should keep buying whatever the ratio. See [[time-in-the-market]] and [[dollar-cost-averaging]].
- **Not for timing.** Grantham gives no date and says his firm was two and a quarter years early in 1998–99 ([[doac-grantham-bubble-warning|Grantham 2026]], 15:33). Yang notes that the market was widely called 50% overpriced in 2012 and stood at nearly 4.5 times that level by November 2025 ([[yang-investing-2026-beginners-guide|Yang 2025]], 12:50–13:20).
- **A blunt tool, in a user's own words.** Faber shows years that began dear and still did well: "it is what we like to call a blunt tool" ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 17:46).
- **Across countries.** He says that buying "the cheapest 25% of countries each year" by this ratio did much better than buying the dearest, and gives no figures ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 26:09). His firm sells a fund that buys the cheapest countries ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 48:50). The wiki holds no independent test.
- **For a single company the ratio needs context.** Tilbury says a company growing its earnings 30% a year can reasonably trade on a higher multiple ([[tilbury-40-years-investing-knowledge|Tilbury Sep 2026]], 33:38–35:10). Cathie Wood sold Nvidia when its price relative to earnings reached "very heady levels" ([[doac-cathie-wood-interview|Wood 2025]], 06:16–06:47).
- **Interest rates change what counts as cheap.** Warren Buffett says that at interest rates of 15% a buyer must get two dollars back within five years for each dollar paid, while at 3% two dollars in 20 years still makes sense. Around 1950 he found sound businesses at two times earnings when rates were 2.5% ([[buffett-lecture-investor-center|Buffett lecture]], 21:26–21:57, 50:14). He is speaking of single businesses, not of the index. See [[intrinsic-value]].
- **A critic of the adjusted ratio.** Jeremy Siegel says the measure has been too bearish. His reason is that under newer accounting rules reported earnings were too low, which "understated earnings and therefore as a result overstated the valuation of the market" ([[wharton-siegel-stocks-for-the-long-run-interview|Siegel interview 2023]], 15:10). He also puts the normal level higher than Grantham's 17: "the right p e ratio for the market is 20 in equilibrium", because an index portfolio now costs almost nothing to hold ([[wharton-siegel-stocks-for-the-long-run-interview|Siegel interview 2023]], 15:40). Tier 3, automatic captions, no figures shown, and the case for shares is the case of his book.
- **The economy may explain part of a high level.** Lansing fits the CAPE to four series: an estimate of the natural rate of interest, its change over five years, the growth of potential output and core inflation ([[frbsf-lansing-stock-market-valuation-2017|Lansing 2017]], para. 20). Together they account for 70% of the ratio's variance over five decades. In the third quarter of 2017 the ratio stood about 8% above the fitted value, against about 40% in early 2000 ([[frbsf-lansing-stock-market-valuation-2017|Lansing 2017]], para. 21). The fit is made after the fact, the letter shows no coefficients and no test on later data, and its chart shows wide misses before 1990 (the source page's reading of the chart).
- **What the level implied for returns, in his reading.** Returns since March 2009 "have been driven in large part by the approximate doubling of the CAPE ratio". His model put the ratio at 26.3 ten years on, about 13% lower, so that returns would be lower than since 2009, other things equal ([[frbsf-lansing-stock-market-valuation-2017|Lansing 2017]], para. 23). He forecasts no figure for returns.
- **A dated forecast of the ratio, and its check.** In August 2011 two San Francisco Fed economists forecast that the S&P 500 price-earnings ratio, measured as the year-end index over the past 12 months' earnings, "should decline from about 15 in 2010 to about 8.3 in 2025 before recovering to about 9 in 2030" ([[frbsf-boomer-retirement-equity-forecasts-2011-2018|FRBSF boomer retirement pieces]], paras. 14 and 23). Their model tied the ratio to the number of Americans aged 40 to 49 against those aged 60 to 69, and over 1954 to 2010 that one variable "explains about 61% of the movements in the P/E ratio during the sample period" ([[frbsf-boomer-retirement-equity-forecasts-2011-2018|FRBSF boomer retirement pieces]], paras. 14 and 19). They warned: "Still, theoretical ambiguities make such projections far from certain." ([[frbsf-boomer-retirement-equity-forecasts-2011-2018|FRBSF boomer retirement pieces]], para. 28). In December 2014 they repeated the forecast from a higher level, about 17 in 2013 to 8.23 in 2025, and noted that the relation was not found in the other G-7 countries ([[frbsf-boomer-retirement-equity-forecasts-2011-2018|FRBSF boomer retirement pieces]], paras. 49 and 63).
- **What happened.** In March 2018 the authors reported that the ratio "rose to about 20.6 by the end of 2016, more than twice the forecast value of 9.1", and that the relation "could be spurious", since predictable demographics should already be in prices ([[frbsf-boomer-retirement-equity-forecasts-2011-2018|FRBSF boomer retirement pieces]], paras. 93 and 95). The check stops at the end of 2016 and the target year of 2025 lies outside the capture. This is a different measure from the cyclically adjusted ratio above: one year of earnings and not ten.
- **A ten-year test from inside the central bank.** In January 2018 the cyclically adjusted ratio "currently stands above 30", against "an average of about 17" and a record of "almost 45" ([[frbsf-mertens-shultz-tubbs-valuation-ratios-2018|Mertens, Shultz and Tubbs 2018]], p. 1); the conflict note above has 43 for that record from another letter of the same bank. On 5 December 1996, at 27.6, the fitted line predicted "roughly a 4% decline" in prices over ten years, and the market "grew by 4% annually" ([[frbsf-mertens-shultz-tubbs-valuation-ratios-2018|Mertens, Shultz and Tubbs 2018]], p. 2). With data after 1996 the relation "has become weaker", and low interest rates "may warrant caution against bearish forecasts" ([[frbsf-mertens-shultz-tubbs-valuation-ratios-2018|Mertens, Shultz and Tubbs 2018]], pp. 2 and 5). Prices only, without dividends.
- **A second ratio.** In January 2018 US household net worth stood at "a record high of about 6.7, compared with its average of 5.3" times disposable income, measured since 1951 ([[frbsf-mertens-shultz-tubbs-valuation-ratios-2018|Mertens, Shultz and Tubbs 2018]], p. 3).

## Caveats

- **One definition and no series.** Only the cyclically adjusted readings (Lansing, Faber) state their measure. Grantham's and Fin Tek's cannot be compared with them or with each other, and Grantham's figure for Japan may not use the same measure as his US figures.
- **From memory.** Grantham's figures are recalled in conversation. Fin Tek's are read from an unnamed chart.
- **Fin Tek's "50% drop" is wrong on its own numbers.** A fall from 30 to the stated range of 16 to 20 is a fall of one third to just under one half, and only if earnings stay the same.
- **The ratio can fall without prices falling**, if earnings rise faster. In Lansing's words a fall in the ratio "would imply that stock prices must grow slower than earnings" ([[frbsf-lansing-stock-market-valuation-2017|Lansing 2017]], para. 23). Slower is not lower.
- **Second-hand.** The link between the ratio and later returns reaches the wiki through one sentence in a Federal Reserve letter, a fund seller's own count and a creator's summary of someone else's chart. The study itself is not read.
- **Dates.** Every reading moves. Grantham's "today" has no date beyond the upload.
- **US only.** Grantham says stocks outside the US are "much cheaper" and gives no figure ([[doac-grantham-bubble-warning|Grantham 2026]], 08:49–09:19). No source gives a ratio for a world index or for the Swiss market.

## Gaps

- A named, defined series with its history: which earnings, which index, how often published.
- Maggiulli's article and its data, read directly.
- A study of how well the starting ratio has predicted returns over 5, 10 and 20 years. Shiller's prize lecture does not mention any price-earnings ratio, and the Federal Reserve letter of 2017 reports Campbell and Shiller's finding in one sentence with no figures. Their paper of 1998 is the one to read.
- Readings for markets outside the US.

## Related

- [[buffett-indicator]] and [[s-and-p-500-top-10-weight]]: the other two measures in the same debate.
- [[market-bubbles]]: the episodes the readings come from.
- [[s-and-p-500]]: the index.
- [[jeremy-grantham]]: the source of most readings.
- [[grantham-versus-wood-on-valuation]]: how the ratio is used in that dispute.
- [[intrinsic-value]] and [[margin-of-safety]]: judging a price from cash flows instead of a multiple.
- [[value-investing]]
