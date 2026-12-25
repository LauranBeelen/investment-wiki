---
type: source
title: "7. Value At Risk (VAR) Models"
aliases: ["MIT value at risk lecture 2013"]
kind: transcript
authors: ["Kenneth Abbott"]
publisher: "MIT OpenCourseWare (YouTube)"
published: 2015-01-06
url: https://www.youtube.com/watch?v=92WaNz9mPeY
drive_id:
raw: raw/transcripts/mit-18s096-value-at-risk-models-raw.md
status: ingested
tier: 3
ingested: 2026-12-25
tags: [transcript, lecture, value-at-risk, risk-management, volatility, covariance, correlation, monte-carlo, fat-tails, data-quality, position-limits, banking, united-states]
created: 2026-12-25
updated: 2026-12-25
---

# 7. Value At Risk (VAR) Models

A recording, 1 hour 21 minutes long, of the seventh lecture in the MIT course 18.S096 *Topics in Mathematics with Applications in Finance*. The channel MIT OpenCourseWare uploaded it on 6 January 2015. Its description dates the course to Fall 2013, names the instructor as Kenneth Abbott and calls the session an applications lecture on value at risk models and on how financial institutions manage market risk. The speaker introduces himself as Ken Abbott, "the operating officer for firm risk management at Morgan Stanley" (00:00). He is a guest from practice and not the course's own teacher: he tells the students "I don't know you guys" (06:44). He talks from slides, a spreadsheet and a blackboard, none of which is in the capture. The captions have no speaker labels and no punctuation. Students' questions are mostly missing, and a second voice, which this page reads as the course's own teacher, comes in three times (20:43, 26:27, 52:45). Text captured on 2026-12-25 in [[mit-18s096-value-at-risk-models-raw]].

**Tier 3 because:** it is a university lecture by an identifiable practitioner describing methods he uses at work: informed, but spoken, without the slides and the board his numbers come from, and compressed, by his own count "eight hours of lecture in an hour and a half" (1:05:52). The tier covers what Abbott says. The title, the description and the chapter names are the uploader's.

**Conflicts of interest:**

- **His employer is a bank.** He is operating officer for firm risk management at Morgan Stanley and also chief risk officer for what he calls the buy side there, its investment management business and its private equity holdings (00:00, 00:32). The methods he teaches are the ones his own group runs, and he reports no outside test of them.
- **His firm is supervised.** He mentions his regulators twice, once for a rule on how much data to use and once to disagree with them (53:48, 55:53).
- **He teaches this material elsewhere,** as part of a longer course at several schools (01:03–01:33), and offers the students papers and spreadsheets on request (07:46–08:17, 35:56). He sells nothing in the lecture.
- **He praises one data vendor,** Bloomberg, as the cleanest in his experience (53:18). He states no tie to it.
- **The licence.** The opening line says the content "is provided under a Creative Commons license" (00:00), and the description gives it as Creative Commons BY-NC-SA, with a link to MIT OpenCourseWare's terms. The same opening line asks for donations to MIT OpenCourseWare. Neither the speech nor the description says whether the views are his own or his employer's.

**How to use it:** for what value at risk is and what it is for, for the variance and covariance method and the Monte Carlo method in plain words, and for a practitioner's warnings about data, software, units and the weighting of past data. It is thin on historical simulation, which he skips. It cannot support anything on testing a model against later losses, on positions that are hard to sell, or on horizons longer than one day, because he does not treat them. Every number is spoken from a slide or a board that the capture does not hold.

## Summary

Abbott begins with what a risk group in a bank is for: telling management in plain words what is on the books, protecting the firm against concentrations and losses it could not bear, and avoiding surprises. How large a limit should be is, he says, a matter of intuition and experience. Value at risk is the tool for the measuring part. It is a point in the spread of a position's possible results: the loss that only the worst 1% of days, or the worst 5%, would exceed. Its purpose is to say how much of the owner's own money a position needs behind it, because losses come out of equity and a firm whose equity reaches zero is bankrupt.

He builds the measure in steps. For one asset, prices are turned into daily changes, their standard deviation is taken and multiplied by 2.33, the point that cuts off 1% of a normal distribution. His example gives 4.2%, and his own data went beyond it one and a half percent of the time, which he reads as fat tails. For bonds, a change in yield is first converted into a change in price. For many assets, the positions are written as a signed list in dollars and combined with a table of variances and covariances estimated from past data. He then turns to Monte Carlo simulation: generate thousands of possible tomorrows that share the history's covariances, sort them, and read off the hundredth worst of ten thousand. Historical simulation, the third method, he skips for lack of time. He says only that it uses the actual past changes and so carries their fat tails.

Through all of it run warnings from practice. Every figure is an estimate with error. Data are dirty and must be graphed before use, and gaps must be filled or the mathematics can fail. Software, textbook formulas and other people's code are to be checked by hand. Units and signs go wrong even after thirty years. The choice of how much history to use and how to weight it moves the measured volatility so much that he distrusts clever weighting and uses equal weights. The lecture has no test of value at risk against later losses, nothing on positions that are hard to sell, and no horizon other than one day.

## Key claims

Figures are as of the lecture (Fall 2013) unless a date is given. Words in quotation marks are the captions' own, with their spelling and their lack of punctuation.

### What risk management is for

- **A young function.** He says that 25 years earlier perhaps three firms had risk management groups, and that in 1986 he was part of the first one at the bank the captions call "Banker trust" (02:05). Market risk management came about in the late 1980s, while credit risk management had been in large institutions all along (02:36).
- **First job.** "our job is to make sure that management knows what's on the books" (02:36).
- **Second job.** To protect the firm against unacceptably large concentrations and losses (04:10–05:11).
- **Third job.** "no surprises" (05:11).
- **In plain words.** The senior people are often not quantitative, so the risk has to be put to them "in simple words and pretty pictures" (03:07), in clear prose and graphs (04:10).
- **Limits are judgment.** Knowing the risk does not say what to allow: "how big is big how much is too much how much is too concentrated" (04:41). How much of one share or bond issue to own, how much of a futures market's open interest, and how big a limit to set for a kind of risk is "where intuition and experience" come in (04:41). The lecture gives no figure for any limit (this page's reading).
- **Losing is normal.** Trading is taking calculated risks, and "if you win 51% of the time life's pretty good" (05:11). The aim of the measurement is to know "if things get bad how bad will they get" (05:11).
- **What is being protected.** Everything a firm owns was paid for with its own money, which is the equity, or with borrowed money (14:29). He calls "the ratio of this to this" leverage, pointing at a board the capture does not hold (14:29). Every loss reduces the equity, and when it reaches zero the firm is bankrupt (15:01–15:31).
- **The question behind value at risk.** "how much money do I need to hold to support that position" (13:29). The answer comes from knowing how far the position can move against its holder (15:31).

### What value at risk is

- **A point in the spread of outcomes.** "at the heart of this notion of value at risk is this idea of a statistical order statistic" (08:48). For value at risk, "I want to know the worst 1% of the outcomes" (09:21).
- **A statement about probability.** "I'm making a statement about the the probability of loss" (22:46). In his example: on any given day, 99% of the time the position loses 4.2% or less (22:46).
- **Its condition.** "I'm 99% sure if the future is like the past that my loss tomorrow is going to be 4.2% or less" (23:16).
- **Two levels.** He works with the worst 1% and the worst 5% of outcomes (10:52–11:24).
- **One day.** Every statement is about tomorrow (10:22, 23:16). He gives no longer horizon and no rule for stretching the figure over several days (this page's reading).
- **An estimate, not a fact.** "every time you estimate something you estimate it with error" (17:33). A risk figure of 10 means the truth is probably not 10,000 and probably not zero (18:05).
- **Three ways to compute it** (06:14):

| Method | How he describes it | What it needs | Locator |
|---|---|---|---|
| Variance and covariance | Standard deviation of returns times 2.33. For many assets, the positions combined with a covariance matrix | Returns that are normal, symmetric and independent. A covariance matrix estimated from past data | 10:22, 30:38, 47:29–48:00 |
| Monte Carlo simulation | Simulate many outcomes, sort them, count up from the worst | A distribution chosen by the modeller, random numbers, and the covariance matrix from past data | 1:01:08–1:02:42, 1:14:19 |
| Historical simulation | The same counting, done on the actual past changes. He calls it Monte Carlo simulation "without the mon Carlo part" (06:14) | Past data only. No assumption of symmetry or normality. Skipped in the lecture | 23:47, 1:00:05, 1:19:00–1:19:32 |

### One asset, assuming a normal distribution

- **Returns, not prices.** A price series wanders. Its mean and variance are not constant, and a count of how often each price level occurred tells him nothing (12:58–13:29, 16:02). Day-to-day changes are used instead: percentage changes, log changes or, in some markets, absolute changes. Their distribution has one peak and is more or less symmetric (16:02–16:33).
- **The recipe.** Get the data, make the return series, take the variance, take its square root, multiply by 2.33 (30:38).
- **Why 2.33.** In a normal distribution 1% of observations lie beyond 2.33 standard deviations on one side, and 5% beyond 1.645 (10:52–11:24, 21:14). These are one-sided. The 1.96 that students know leaves 5% outside on the two sides together (21:14).
- **His example.** The standard deviation of the series on his slide is 1.8%, and 2.33 times that "is about 4.2%" (22:15). 2.33 × 1.8 = 4.19 (this page's arithmetic). He restates it as expecting, 1% of the time, to lose more than 4.2 pesos on a position of 100 pesos (26:27). The captions do not name the series.
- **Percent or log changes.** For nearly all observations the choice does not matter. He uses percentage changes because it is easier, though he says the data are closer to log-normal (30:38–31:17).
- **Long and short.** The method serves for long and short positions, provided the signs are right. A short position's risk is the price moving up (24:20).
- **Where the normal assumption stands.** He likens it to Latin: "nobody really uses it anymore all right but everything we do is based upon it" (12:26). He teaches the strict case first and then relaxes the assumptions (12:26).
- **Still his rule of thumb.** Asked whether he still uses it: "I use it all the time" (24:51). He uses it when there is no time for an estimate from the data's own distribution, because a move of two standard deviations means something to him (24:51–25:21).

### Fat tails and other departures from the assumptions

- **The assumptions he names.** A return distribution that is symmetric, normal and independent (10:22), from a series whose mean and variance are constant (12:58).
- **His own data depart from them.** Over the same period as the estimate, the loss went beyond 4.2% one and a half percent of the time and not 1% (26:59). He reads that as fat tails: "the likelihood of a loss is greater than would be implied by the normal distribution" (27:29).
- **So the normal figure can understate.** Whether the tails are fat decides "whether or not my normal distribution underestimates the amount of risk I'm taking" (18:05).
- **How common.** Roughly three quarters of financial time series have fat tails, he says, without naming a source (27:29). The captions garble the fraction.
- **Not a larger standard deviation.** Asked whether fat tails mean a higher standard deviation, he says no (28:01–28:33). The difference is that "the likelihood of of a move of 2.33 standard deviations is more than 1%" (28:33).
- **Not random walks either.** Many financial series have memory, such as seasonality and mean reversion, and need other models (27:29–28:01).
- **Not always symmetric.** "in the real world it may not be symmetric" (23:47). Historical simulation uses the distribution as it was observed and looks only at the losing side (23:47).
- **Standard deviations misused.** People tell him of moves of eight standard deviations. His answer: "eight standard deviation moves don't happen" (25:21). When everything is put in terms of the normal distribution, "we really lose our grip on reality" (25:53).
- **A figure that does not fit.** He says a move of three standard deviations comes once in 10,000 observations (25:21). On a normal curve the chance of a move beyond three standard deviations on one side is about 0.13%, roughly one in 740 (this page's arithmetic, unsourced). The figure is a slip or a caption error.
- **He looks first.** He lines up his data and draws the frequency distribution to see whether it is symmetric, fat-tailed and single-peaked (25:53–26:27).

### Bonds: from a change in yield to a change in price

- **The problem.** Bonds are quoted by yield, so a change in yield has to be turned into a change in price (31:49–32:19). The relation is curved, and for small moves he uses its slope (32:19–32:50).
- **The measure.** The captions call it "pv1", with other names he treats as equal (34:23, 34:53). It is "the price sensitivity to a one basis point move" (34:23), a basis point being one hundredth of a percent of yield. The yield change times this figure gives the price change (32:50).
- **Against duration.** Duration is the weighted expected time to the cash flows. In his example a duration of 7.9 years goes with a sensitivity of about $790 per million (34:23). 7.9 × 1,000,000 × 0.0001 = 790 (this page's arithmetic). Traders think in the dollar figure, and long-term investors such as insurers in duration (33:52–34:53).
- **Two parts of a yield.** In his example a 6% yield is a Treasury rate of 4.50% and a credit spread of 150 basis points, and the spread reflects the probability of default (36:57). The sensitivity to each part is measured separately (37:29). At spreads of 1,000 to 1,500 basis points default is likely and credit models work differently (37:59).
- **No riskless rate.** US Treasuries used to be treated as risk-free, and he says a credit spread now exists for them: "there's no such thing" (36:26).
- **Negative yields.** A log-normal distribution keeps simulated yields from going below zero, yet yields have gone negative (31:17–31:49).

### Many assets: covariance, correlation and the position vector

- **Why it is needed.** Correlation across asset classes has to be known (08:48).
- **Two measures of moving together.** Correlation is scaled between −1 and +1. Covariance is not scaled and changes with the units of measurement (39:02–40:04).
- **How they relate.** Correlation is covariance divided by the product of the two standard deviations (40:36). Covariances give the correlations. Correlations give the covariances only when the variances are known as well (41:11).
- **The rule for two holdings.** The variance of A plus B is the variance of A, plus the variance of B, plus twice their covariance (41:42). For many holdings the portfolio's variance is the sum of the variances plus twice the sum of the covariances (45:55).
- **The calculation.** The positions are written as a list in dollars, one entry per asset. That list, the covariance matrix and the list again are multiplied together, and the result is the portfolio's variance (46:58–48:00). On the board it is "X transpose Sigma X" (47:29).
- **The steps.** Collect data, calculate returns, test the data, build the matrix, write the position vector, multiply (50:38). He calls it "quick and dirty" (50:38).
- **From variance to value at risk.** He does not say the last step aloud for the portfolio. By the one-asset recipe it is the square root of that variance times 2.33 (this page's reading of 30:38 and 38:30).
- **Signs.** A long position is a positive entry and a short one a negative entry (59:03–59:34). A holding that loses when its quoted series rises is entered as negative. His cases are yen held by a dollar investor when the rate is quoted in yen per dollar (49:03–49:36, 59:34), and a bond's sensitivity to yield, because the holder loses when yields rise (49:36).
- **How widely it was used.** This is how firms did it until the late 1990s (51:10). He says he heard in 1996 that 80% of European banks computed value at risk this way (51:10). Hearsay, by his own wording.

### Data: sources, errors and gaps

- **Where he gets it.** Bloomberg, public sources and the internet (52:10). For yields and exchange rates he points to the Federal Reserve, which has daily data going back 20 years, free, in two releases the captions give as "h15 and h10" (52:10).
- **Bloomberg.** It is "relatively clean" because everybody uses it and reports errors, and he still finds errors in it (53:18).
- **Graph it before using it.** "everybody's data has dirt in it" (29:35). He graphs every series whoever supplied it (29:35–30:05).
- **Test it.** His group does extensive error testing for bad and missing data (30:05).
- **Filling gaps.** Linear interpolation, carrying the previous day's value forward, a simulated path between the known points, or a regression on another series (54:49–55:21).
- **Why gaps matter with many assets.** A covariance matrix has to be positive semi-definite, in his term, or the square-root step of the simulation fails (1:08:32–1:09:02). If some series have far fewer observations than others, the matrix estimated from them can fail that test, which he describes as the theoretical possibility of a negative variance (1:09:02–1:09:33). His remedy is to fill in the missing data (1:09:33–1:10:04). He says he met the problem in the 1990s and learned it the hard way (1:09:33–1:10:04).
- **Daily data.** His firm typically uses daily data (55:53).
- **How often to refresh.** Some update their covariances daily, which he calls overkill (55:21). His firm updates weekly, which he also thinks is overkill, "but tell that to my Regulators" (55:53).

### The window and the weighting of past data

- **How much history.** His rule of thumb is at least 100 observations (53:18–53:48). His regulators require at least a year. Some firms use one year, two years is possible, and one firm he does not name uses five (53:48).
- **Weighting recent data more.** Exponential smoothing is a way "to lend more Credence to the more recent data" (53:48). Each observation's weight is a constant below one raised to its age in observations, divided by the sum of all the weights (56:27–57:29). The effect of an observation declines exponentially with its age (57:29).
- **How fast the past fades.** With a constant of 0.94, as this page reads the caption, 99% of the weight lies in the last 76 observations (57:29). 1 − 0.94^76 = 99.1% (this page's arithmetic), which fits.
- **It is common.** He says people use the method "pretty commonly" (57:29).
- **It changes the answer.** A chart sets the standard deviation from a rolling window beside the standard deviation from different weights: "my assumption about my waiting coefficient has a material impact on the size of my measured volatility" (58:01). The captions spell weighting as *waiting*.
- **His alarm.** When an assumption has so large an effect, "bells and whistles go off" (58:32). He calls this his own view, with no finance or statistics theory behind it (58:01–58:32).
- **Room for abuse.** "tell me the outcome you want and I'll tell you what statistics to use" (58:32). A weighting can be picked to show high volatility or low (58:32).
- **His choice.** Equal weights, because the simplest explanation is usually the best (54:19). He does not deny that recent data matter more. He says "I'm not smart enough to know exactly how much" (54:19).
- **Its cost, by his own account.** Treating all days alike "is just as strong an assumption" (54:49). He calls his preference "not a terribly scientific opinion" (59:03).

### Monte Carlo simulation

- **The idea.** Simulate tomorrow's result many times and treat the results as the possible outcomes under the simulation's assumptions (1:01:08). Sort them and count: of 10,000 outcomes the 1% value at risk is the 100th worst, and the 5% figure is the 500th (1:01:08, 1:02:10).
- **Why use it.** It is more flexible. The assumption of normality can be relaxed, a t distribution used, mean reversion put in (1:01:40).
- **Still assumptions.** The simulation shows what the modeller thinks will happen, subject to the modeller's assumptions (1:02:10–1:02:42). The system has to be described by probability distributions the modeller picks (1:02:42).
- **Random numbers.** The ones a computer produces come from an algorithm and are pseudo-random (1:03:13–1:03:44). He says he usually trusts the generators in Excel and Matlab without checking them, and that this breaks his own rule (1:05:20).
- **Making the draws move together.** The covariance matrix is factored into a kind of square root, which he calls a transformation matrix (1:06:56–1:08:32, 1:12:41). Rows of unrelated normal draws are multiplied by it and come out correlated like the original data (1:10:04–1:10:37, 1:14:19). He names the technique the Gaussian copula, in the captions' garbled spelling (1:07:27, 1:19:32).
- **What the simulated data keep.** They have the means, variances and covariances of the source data (1:15:23, 1:16:25).
- **His demonstration.** Ten series of percentage changes, among them a 10-year government series and a 10-year AAA series (1:12:09, 1:13:13–1:13:46). From their covariances he generates 1,000 rows of simulated changes (1:14:19, 1:15:54).
- **Close, not equal.** The correlations of the simulated data are near the originals and not on them (1:16:57). He puts the gap down to sampling error, which shrinks as more rows are drawn (1:17:29).
- **What it is for.** With 100 real observations only one lies in the worst 1%, which says little (1:17:29–1:18:00). Simulation gives as many points in the tail as wanted, to see whether it drops off quickly (1:18:00–1:18:30).
- **What that cannot add.** The simulated rows are built from the history's covariances and, in his demonstration, from normal draws (1:10:37, 1:14:19). The extra points in the tail therefore show the assumed distribution in more detail. They are not more market history (this page's reading).

### Historical simulation

- **Skipped.** "I'm going to skip the historical simulation and go right to the Monte Carlo" (1:00:05).
- **What he says of it.** It does the same counting on the actual past changes in place of simulated ones (06:14, 1:19:00). It uses the distribution as observed, so it does not need symmetry (23:47), and "fat tails are built into it" (1:19:32).
- **What is missing.** How much history it needs, and what it shows when the window holds no bad period, are not discussed (this page's reading).

### Checking the model against outcomes

- **One count.** He compares the 1% figure with how often the loss went past it in the same data, and finds one and a half percent (26:59). The count is made on the period the estimate came from, not on later days (this page's reading).
- **A check of the simulation.** He compares the correlations of the simulated data with those of the source data (1:16:25–1:17:29).
- **Checks of the arithmetic.** He tested the textbook rule for the variance of a sum on data before relying on it (41:42–42:14). He had a programmer multiply a matrix square root by itself to see whether the original came back (43:17–43:47).
- **No test on later losses.** The lecture has no comparison of a value at risk figure with the losses that followed it, and no count of such breaches over time (this page's reading).

### Warnings from practice

- **Units and signs.** "your units will screw you up every time" (21:44). After 30 years in the business he still makes units mistakes (22:15). In finance the mistake costs money, and he says he has made it (59:34–1:00:05).
- **Trust no data.** He graphs every series himself, so that if he is fired it is for his own mistake and not for someone else's bad data (29:35–30:05).
- **Trust no software.** "I've caught mistakes in software" (42:45). A programmer reported that a matrix check agreed to 16 decimal places. Abbott doubted it, dug, and found the code was passing a number of one type to another (43:17–43:47). His rule: "check it yourself" (44:19).
- **Trust no formula untested.** He checks even rules printed in a thousand textbooks (41:42–42:14).
- **An estimate carries error.** See *What value at risk is* above (17:33–18:05).
- **Beware assumptions that move the answer.** See *The window and the weighting of past data* above (58:01–58:32).
- **Prefer simple.** He thinks his field gets "too clever by half" when it tries to fit how fast the past should fade (54:19).
- **Do not stretch the normal curve.** See *Fat tails* above (25:21–25:53).
- **Understand the machinery.** The simulation technique should be "a glass box" and not a black box (1:07:58). He learned it by doing it "about a thousand times in a spreadsheet" (1:07:58).
- **Explain it simply.** See *What risk management is for* above (03:07–04:10).

## Evidence and method

This is a classroom lecture: definitions, one worked example, some matrix algebra on a board, a chart and a spreadsheet demonstration. It reports no study and no test of value at risk against later losses.

- **The one-asset example.** One time series, not named in the captions, with a standard deviation of 1.8% and a 1% figure of 4.2% (22:15). The loss went beyond that figure one and a half percent of the time over the same period (26:59). The length of the series is not given.
- **The weighting chart.** Standard deviation from a rolling window, captioned as "rolling six W window", against standard deviation from different weights (58:01). The chart is not in the capture, and no level is read out.
- **The simulation demonstration.** A spreadsheet of ten series of percentage changes with their correlation matrix (1:12:09, 1:13:13–1:13:46). He first says the history has a couple of hundred observations (1:14:50) and then about 800 (1:15:54). He generates 1,000 simulated rows (1:15:54).
- **Formulas.** He says aloud the formulas for variance (19:07), for covariance with and without weights (55:53–56:27), for the variance of a sum (41:42, 45:24) and for the portfolio's variance (47:29). The factoring of the covariance matrix is written on the board, and the captions hold only pieces of it (42:45–43:17, 1:06:56–1:08:32). It is not reproduced on this page.
- **People and sources he names.** Bloomberg and the Federal Reserve for data (52:10). No paper, book or author is cited. The code he uses for the matrix factoring came from an author whose name he never learned (1:11:08–1:11:38).

Where the figures come from:

| Figure | Basis | Locator |
|---|---|---|
| Three firms with risk groups 25 years earlier; the first group at his bank in 1986 | memory; the captions stumble over the year | 02:05 |
| 2.33, 1.645 and 1.96 standard deviations | stated as standard values | 10:52–11:24, 21:14 |
| Standard deviation 1.8%, value at risk 4.2% | read from his slide | 22:15 |
| Losses beyond 4.2% one and a half percent of the time | read from his slide | 26:59 |
| A three standard deviation move once in 10,000 observations | memory; does not fit a normal curve | 25:21 |
| About three quarters of financial series have fat tails | asserted, no source | 27:29 |
| Duration 7.9 years, about $790 per million | invented example | 34:23 |
| 6% yield as 4.50% plus 150 basis points | invented example | 36:57 |
| 80% of European banks used variance and covariance in 1996 | hearsay | 51:10 |
| Federal Reserve daily data back 20 years | memory | 52:10 |
| 100 observations; one, two and five years of history | his rule of thumb and his account of practice | 53:18–53:48 |
| A constant of 0.94 puts 99% of the weight in 76 observations | stated; agrees with this page's arithmetic | 57:29 |
| Correlations of about 0.83 and 0.84 in the source data, 0.81 and 0.82 simulated | read from his spreadsheet; the captions run the digits together | 1:12:09, 1:16:57 |

## Limits and open questions

- **The captions read like machine captions.** The capture's method line calls them manual. The text has no punctuation and many misheard words, such as "mon Carl" (06:14), "Kai Square" (19:40) and "igen" (1:07:27), which is what machine captions look like (this page's reading). Names and numbers are unverified. The header's note on automatic captions is the capture tool's standard note.
- **Garbled terms.** Value at risk appears as "Viet risk" (1:00:36). The bond measure appears in several spellings (32:50, 34:23, 34:53). Two schools where he teaches appear as "kurant" and "Baro" (01:33). The captions give the standard deviation as "the square of the variance" (20:11), where the square root is meant and is said correctly later (20:43, 30:38).
- **Slides, spreadsheet and board are not in the capture.** Missing are the price series and its return distribution, the picture of the normal curve, the weighting chart, the covariance and correlation matrices, the matrix algebra and the simulated data.
- **Compressed, by his own account.** He says he is covering eight hours of lecture in an hour and a half (1:05:52) and four weeks of material (1:18:30). Skipped or cut short: historical simulation (1:00:05), the treatment of missing data (30:05, 55:21), what to do with the result once it is computed (51:40), and quasi-random numbers (1:04:17–1:04:49).
- **No test against outcomes.** The one count is made on the same data as the estimate (26:59). Nothing is said about comparing forecasts with later losses.
- **Positions that are hard to sell are not treated.** The nearest remark is the question of how much of a futures market's open interest to hold, raised as a matter of judgment (04:41). The measure assumes the position is simply held for a day (this page's reading).
- **Correlations that change are not treated as such.** He covers how often the covariance matrix is re-estimated (55:21–55:53) and how weighting moves measured volatility (58:01). He does not say that correlations shift in a crisis.
- **One day only.** No horizon longer than tomorrow, and no rule for scaling.
- **Positions that do not move in a straight line.** He announces linearity as a topic (08:17) and covers only the curve of a bond's price against its yield (32:19–32:50). Options are not treated.
- **Nothing beyond the cut-off.** The measure says how often a loss exceeds the figure and not how large it then is. He does not raise the point, and no other measure of tail loss is named (this page's reading).
- **No criticism of the measure itself** beyond its normal assumption, and no historical episode. No crisis is named.
- **Unsupported figures.** Three quarters of series with fat tails (27:29) and 80% of European banks (51:10) have no source. The once-in-10,000 figure does not fit a normal curve (25:21). The number of observations in his demonstration is given two ways (1:14:50, 1:15:54).
- **No limit is given a size.** He says limits rest on intuition and experience (04:41) and names none. Nothing is said about a daily loss limit, a stop on trading or automated trading.
- **A bank's point of view.** Trading books, regulators, committees and a risk group reporting to management. Nothing on a private investor's account, costs or taxes.
- **Dated.** The lecture is from Fall 2013. His account of what firms used is of the late 1990s (51:10), and of data windows as of 2013 (53:48).
- **United States.** Federal Reserve data, US Treasuries and a US bank. Nothing bears on Switzerland.
- **The wiki's other source on the measure.** [[volatility]] holds a worked value at risk figure from a different source. This page does not compare the two.

## Feeds into

- Concepts: [[backtesting-pitfalls]], [[leverage]], [[position-sizing]], [[value-at-risk]]
- Not yet on any page: filed in the batch of 2026-12-25.
