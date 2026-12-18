---
type: source
title: "Death cross: omen or not?"
aliases: ["Grimes Sep 2014a"]
kind: article
authors: ["Adam Grimes"]
publisher: "The Blog of Adam H Grimes (adamhgrimes.com)"
published: 2014-09-19
url: https://www.adamhgrimes.com/death-cross-omen-noise/
drive_id:
raw: raw/articles/grimes-death-cross-raw.md
status: ingested
tier: 3
ingested: 2026-12-08
tags: [article, technical-analysis, moving-averages, backtest, statistics]
created: 2026-12-08
updated: 2026-12-18
---

# Death cross: omen or not?

A blog post of about 1,300 words in which Adam Grimes tests the "death cross" on the Russell 2000 index, prompted by a news report that one was approaching. He finds a one-week drop after the signal and nothing beyond it, and concludes the event deserves no attention. The text is in [[grimes-death-cross-raw]], with numbered paragraphs. The follow-up, on more data, is [[grimes-death-and-golden-crosses]].

**Tier 3 because:** a practitioner's blog post that shows its sample, period and result tables. It is not tier 2: it is self-published, nobody has reviewed or repeated the test, and neither code nor data is given. Here the sample is 19 events and the one result he calls significant comes with no test statistic.

**Conflicts of interest:** Grimes sells trading courses and price levels and teaches chart reading; see [[adam-grimes]]. A finding that a popular tool is empty costs him nothing directly and supports his own teaching, which is built on other tools.

**How to use it:** as a small worked example of how to test a chart signal, and of how little 19 events can show. Its positive finding is overturned by his own follow-up.

The figures below were read on 2026-12-08 from the table images the post links to on `storage.ghost.io`. The images are not stored in the repo. The page was last modified in August 2025, so the text may differ from what was posted in 2014.

## Summary

The death cross is the 50-day moving average falling below the 200-day average (para. 4). The golden cross is the same test flipped (para. 11). Grimes takes every death cross in the Russell 2000 since 1988 and compares the index's return afterwards with its normal return over the same number of days. One week after a death cross the index was on average 2.12% below normal, which he calls statistically significant. The gap shrinks and turns positive within half a year. The golden cross shows nothing. He warns that a signal can pass by chance and that the test should be repeated on other data.

## Key claims

### The claim he is testing

- Most technical tools that most people use show no edge. He names four that the media repeat: a market "finding support" at a moving average, the "Hindenburg Omen", the death cross and the golden cross. He calls them "meaningless", with "at best, questionable statistical significance" (para. 1).
- A news report described the Russell 2000's approaching death cross as "a key technical level" that "signals a bear market may be on the horizon" (para. 3). He notes it is more accurate to describe the 50-day average breaking below the 200-day (para. 4).

### Method

- Data: the Russell 2000 cash index from 24 June 1988, 6,613 trading days, with 19 death crosses (para. 5). The tables count 6,552 days.
- He measures the return 5, 20, 60, 125 and 252 trading days after each event. The text says 90 days where the tables say 125 (para. 5, tables).
- A result must be compared with what the market normally does over the same window, not with zero, because the index's normal return is not zero (para. 6).
- Looking at several windows avoids the common fault of reporting only the one that looks good (para. 5).
- He says it is "not an exhaustive test" and "good enough for a first look" (para. 5).

### Results

Average return of the Russell 2000 after the number of trading days shown (tables after paras. 6, 8 and 11):

| | 5 days | 20 days | 60 days | 125 days | 252 days |
|---|---|---|---|---|---|
| All days (6,552) | 0.20% | 0.78% | 2.40% | 5.04% | 10.06% |
| After a death cross (19) | -1.92% | -0.54% | 1.23% | 7.15% | 11.99% |
| Difference | -2.12% | -1.32% | -1.17% | 2.10% | 1.93% |
| After a golden cross (19) | -0.10% | -0.05% | 0.58% | 3.08% | 12.21% |
| Difference | -0.30% | -0.83% | -1.82% | -1.97% | 2.15% |

- He calls the one-week shortfall of 2.12% "a statistically significant effect" and gives no test statistic or p-value (para. 10).
- The effect decays. A year out the difference is a small positive 1.93% against a standard deviation above 15% (para. 10).
- The golden cross shows no significant effect at any window (para. 13).
- The standard deviations in the tables are large beside the averages: 4.08% at five days after a death cross, 15.88% at a year (table after para. 8).

### His reading

- A valid-looking signal can appear by chance, so the test should be repeated on other assets and time frames (para. 13).
- Looking closely at each event risks fitting the story to the data (para. 13).
- People attend to weak signals partly through memory: one of the largest one-week falls after a death cross was in 2008, and those who saw it remember it (para. 14).
- A few hand-picked charts can "show" that the crosses work. Traditional technical analysis is visual, not quantitative, which makes it prone to this (para. 16).
- Conclusion: "there does not appear to be any reason to focus on this event", and it has "no long-term significance" (para. 16).

## Limits and open questions
- **Nineteen events.** One large fall, such as 2008, can move a 19-event average. He does not show the events.
- **"Significant" is asserted.** No test statistic is given for the one positive finding.
- **Small inconsistencies.** 6,613 days in the text against 6,552 in the tables, and 90 days against 125.
- **One index, one definition** of the cross, price returns only, no costs.
- **Superseded.** The follow-up on the Dow finds no effect; see [[grimes-death-and-golden-crosses]].

## Feeds into

- Concepts: [[backtesting-pitfalls]], [[moving-averages]], [[technical-analysis]]
- Analyses: [[source-suggestions-2026-12]]
