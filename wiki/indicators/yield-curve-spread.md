---
type: indicator
title: Yield curve spread (US Treasury, long rate minus short rate)
aliases: ["yield curve", "term spread", "yield curve inversion", "inverted yield curve", "10-year minus 3-month spread", "10-year minus 2-year spread"]
category: macro
data_source:
series_id:
frequency: monthly
tracked: false
tags: [macro, bonds, recession, united-states]
created: 2026-12-25
updated: 2026-12-25
---

# Yield curve spread (US Treasury, long rate minus short rate)

## Definition

A term spread is "the difference between a long-term and a short-term interest rate"; the yield curve is "the graph of interest rates across all available maturities", and it is inverted "when short-term interest rates are higher than long-term rates" ([[frbsf-bauer-mertens-yield-curve-recessions-2018|Bauer and Mertens Aug 2018]], paras. 6 and 8).

Several spreads are in use: the ten-year Treasury yield minus the three-month yield, the academic benchmark; ten-year minus two-year, the commentators' usual choice; and a short-horizon measure built from forward rates ([[frbsf-bauer-mertens-yield-curve-recessions-2018|Bauer and Mertens Aug 2018]], para. 8). An earlier letter by the same authors used ten-year minus one-year ([[frbsf-bauer-mertens-yield-curve-forecasts-2018|Bauer and Mertens Mar 2018]], para. 10).

## Readings quoted by sources

| Date | Spread | Reading | Source |
|---|---|---|---|
| End of February 2018 | Ten-year minus one-year | 0.8% | [[frbsf-bauer-mertens-yield-curve-forecasts-2018\|Bauer and Mertens Mar 2018]], para. 8 |
| End of July 2018 | Ten-year minus three-month | "slightly below 1%"; no spread was inverted | [[frbsf-bauer-mertens-yield-curve-recessions-2018\|Bauer and Mertens Aug 2018]], paras. 9 and 20 |

The wiki holds no reading after July 2018 and nothing on what followed.

## Why it matters

- **The record.** On the ten-year minus one-year spread from January 1955 to February 2018, a rule that predicts a recession within two years of a negative spread "has correctly signaled all nine recessions since 1955 and had only one false positive, in the mid-1960s, when an inversion was followed by an economic slowdown but not an official recession". The delay "has ranged between 6 and 24 months" ([[frbsf-bauer-mertens-yield-curve-forecasts-2018|Bauer and Mertens Mar 2018]], para. 10).
- **Which spread.** On US monthly data from January 1972 to July 2018, predicting recession 12 months ahead, four spreads score between 0.85 and 0.89 on a measure where 0.5 is a coin toss, with ten-year minus three-month ahead "by a slight margin" ([[frbsf-bauer-mertens-yield-curve-recessions-2018|Bauer and Mertens Aug 2018]], paras. 12–13). The authors conclude that "the best summary measure is the spread between the ten-year and three-month yields" ([[frbsf-bauer-mertens-yield-curve-recessions-2018|Bauer and Mertens Aug 2018]], para. 22).
- **Adjusting it does not help.** A spread with the term premium taken out "is a less accurate predictor of recessions than the observed unadjusted term spread" ([[frbsf-bauer-mertens-yield-curve-recessions-2018|Bauer and Mertens Aug 2018]], para. 17).
- **A case of the signal being discounted.** In November 2006 a yield-curve model gave "a 47% probability of recession over the next four quarters", against 24.8% from the consensus of professional forecasters and little more than 10% from another model ([[frbsf-fernald-trehan-is-a-recession-imminent-2006|Fernald and Trehan 2006]], pp. 1–2). Versions of the yield-curve model adjusted for unusually low long-term rates were "virtually indistinguishable from the base model" ([[frbsf-fernald-trehan-is-a-recession-imminent-2006|Fernald and Trehan 2006]], pp. 2–3), which agrees with the bullet above. The authors, staff of the same bank, still set the signal aside and judged that "while the probability of recession might have gone up somewhat in recent months, it is not yet at worrisome levels" ([[frbsf-fernald-trehan-is-a-recession-imminent-2006|Fernald and Trehan 2006]], p. 3). A recession began about a year later (unsourced: no ingested source dates it). The letter gives no reading of the spread itself. See [[expert-forecasts]].

## How to read it

- **The sign matters more than the level.** The best threshold is very close to zero: "a negative term spread is much more worrisome for the economic outlook than a low but positive term spread" ([[frbsf-bauer-mertens-yield-curve-forecasts-2018|Bauer and Mertens Mar 2018]], para. 15).
- **As a probability.** A statistical model gives a recession probability of 24% at a spread of zero, and gave 11% for February 2018 ([[frbsf-bauer-mertens-yield-curve-forecasts-2018|Bauer and Mertens Mar 2018]], para. 16).
- **It is slow.** A recession followed an inversion by six months to two years in the record above.
- **A textbook reading of an upward slope.** Long yields contain the short rates implied for later years, and by Hicks's account a premium on top: "the forward rates tend to be above the optimally forecasted future spot rates" ([[yale-shiller-theory-of-debt-2011|Shiller debt lecture 2011]], 1:01:27). The lecture says nothing about inverted curves or recessions.

## Caveats

- **Not a cause.** The relationship "does not tell us much about the fundamental causes of recessions or even the direction of causation" ([[frbsf-bauer-mertens-yield-curve-recessions-2018|Bauer and Mertens Aug 2018]], para. 21).
- **Nine recessions is a small sample**, and the preference for one spread over another rests on differences the authors themselves call small.
- **Nothing on markets.** Neither letter mentions shares, share prices, returns or what an investor should do. Reading a recession signal as a signal for share prices is a step no source here takes.
- **United States only.** The letters assert that the pattern holds elsewhere, citing a study of 1997, and name no country. Nothing is said on Switzerland.
- **Who writes.** The authors are staff of a Federal Reserve Bank, and the Federal Reserve sets the short rate that forms one leg of the spread.

## Gaps

- A data source and series for the two yields, which the letters do not name, and readings after July 2018.
- What happened after the inversions of 2019 and 2022 (unsourced that they occurred; no ingested source covers them).
- A study of the spread and later share returns.
- A Swiss or euro-area equivalent.

## Related

- [[bonds]]
- [[bank-runs-and-deposit-insurance]]
- [[s-and-p-500-pe-ratio]]
- [[buffett-indicator]]
- [[market-bubbles]]
