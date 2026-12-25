---
type: source
title: "Time Series Analysis, Cointegration, and Applications"
aliases: ["Granger lecture 2003"]
kind: paper
authors: ["Clive W.J. Granger"]
publisher: "The Nobel Foundation"
published: 2003-12-08
url: https://www.nobelprize.org/uploads/2018/06/granger-lecture.pdf
drive_id: 1MPAk-MLSY8o9PqIo82sjL4B77CXMGQlG
raw: raw/papers/granger-nobel-lecture-2003-raw.md
status: ingested
tier: 2
ingested: 2026-12-25
tags: [paper, lecture, time-series, cointegration, spurious-regression, error-correction, forecasting, causality, econometrics]
created: 2026-12-25
updated: 2026-12-25
---

# Time Series Analysis, Cointegration, and Applications

The lecture of Clive W.J. Granger of the Department of Economics at the University of California, San Diego, headed "Nobel Lecture, December 8, 2003" (p. 1). He shared that year's prize in economics with Rob Engle, as he calls him (p. 1); Engle's lecture is [[engle-nobel-lecture-2003]]. The file has 7 pages: six and a half of text and a list of four references (p. 7). It has no figures, tables or formulas. It does not call itself a draft or a final version. It is typeset and carries the printed page numbers 360 to 366. Text captured on 2026-12-25 in [[granger-nobel-lecture-2003-raw]].

**Tier 2 because:** it is a prize lecture in which the man who named cointegration gives his own account of his field: argument and review for a general audience, with no data. It is not a refereed study and not a new test.

**Conflicts of interest:** none known; the lecture states no tie to any firm. He is judging his own work: the name cointegration is his (p. 3), the simulation that showed spurious regressions was his and Paul Newbold's (p. 4), and the definition of causality he describes carries his name (p. 7).

**How to use it:** for plain statements of what an integrated series, a spurious regression, cointegration and an error-correction model are, from the man who named cointegration, and for his own doubts about how his causality test was used. It gives no figure, no test procedure and no application to share prices or to trading. It cannot support a claim that two prices move together or that a trade built on such a pair pays. The fuller and more technical account is [[nobel-2003-time-series-background]]. It bears on [[backtesting-pitfalls]] and [[mean-reversion-trading]].

## Summary

Granger explains to a general audience what a time-series econometrician does. A time series is one measure recorded at successive dates. Many economic and financial series are smooth in his sense: each value lies close to the one before, and the series wanders with local trends and long, irregular swings. He calls such series integrated. Standard statistical methods assume a property called stationarity, which these series lack. Their changes, or rates of return, come closer to having it.

Two things follow when two such series are studied together. If they are unrelated, a standard regression of one on the other will very often report a relationship all the same. He and Paul Newbold showed this in a small simulation published in 1974 and it became known as spurious regression. Some pairs, though, really are tied. Each wanders, but the gap between them, after scaling, is stationary. He named this property cointegration and stresses that it is the exception. A cointegrated pair can be written as an error-correction model, in which the next change of each series depends in part on the gap of the period before. He says that putting an analysis into that form removes many of the difficulties of spurious regression.

The uses he reports are in models of the whole economy, for forecasting and for trying out policies. He says the growth rates of the large economic aggregates can be forecast to some extent and the returns of speculative markets much less. The rest is personal: how the idea arose from an attempt to prove a colleague wrong, his small formal training in economics, his definition of causality and his doubt about much of the work that applied it. He names no use in trading.

## Key claims

### Time series, and why standard statistics do not fit them

- **A time series** is a string of values of one measure over time, such as the unemployment rate announced each month (p. 1).
- **His picture of one.** A loosely strung string of pearls thrown onto a table. Because the pearls are linked, where one lies affects where the next one lies, so the line they trace is smooth (p. 1). He gives the picture in place of a chart: "Rather than show a diagram" (p. 1).
- **How often values arrive differs.** Prices of heavily traded shares and exchange rates can be had within seconds and are the material of Engle's work. National income, consumption and investment come quarterly or yearly (p. 2).
- **Smooth series do not suit standard methods.** Many series move with local trends or long swings that are not regular. That relative smoothness makes them unfit for standard statistical procedures, which assume stationarity (p. 2). The lecture does not define stationarity.
- **Integrated series.** Many series in economics, and he names finance and macroeconomics in particular, lack stationarity. He calls them integrated, and says that non-stationary is a label sometimes used for them incorrectly (p. 2).
- **Changes behave better than levels.** Expressed as changes or rates of return, such series "appear closer to being stationary" (p. 2).

### Spurious regression: two unrelated series that look related

- **The finding.** He and Paul Newbold observed, "in a small simulation published in 1974", that when two independent integrated series are put into a regression, one as the variable to be explained and the other as the explanation, a standard regression program very often seems to find a relationship, "whereas in fact there was none" (p. 4).
- **The fault is in the method.** The series were independent by construction. It was the standard statistical method that reported the link (p. 4).
- **What it did to published work.** It led to "a great deal of reevaluation of empirical work, particularly in macroeconomics" (p. 4). In his words, "Many editors had to look again at their list of accepted papers" (p. 4).
- **The remedy he names.** "Putting the analysis in the form of an error-correction model resolves many of the difficulties found with spurious regression" (p. 4). He says many, not all, and does not say which remain.
- **No figure.** The lecture does not say how often the false result appeared, how long the series were, or what a careful reader should look for in the output of a regression (this page's reading).
- **What this means for a test of a trading rule.** He puts financial series among the integrated ones and returns among the series closer to stationary (p. 2). A price level regressed on, or correlated with, another price level or the level of an indicator is therefore the case he describes, and a strong-looking result there may be empty. The same test on returns or changes is on firmer ground (this page's reading; the lecture does not discuss trading rules or backtests).

### Cointegration: two series that wander together

- **The definition.** The "difference between a pair of integrated series can be stationary" (p. 2). More exactly, some linear combination of the two, meaning one series minus a fixed multiple of the other, must be stationary (p. 2).
- **In plain words.** Two smooth series, properly scaled, move and turn slowly "in similar but not identical fashions", while the distance between them is stationary (p. 2).
- **His picture.** Throw two chains of pearls on the table separately and they take unrelated shapes. The distance between them is itself a smooth, wandering series. Set the pearls in small strong magnets and the chains attract each other. Their shapes become similar and the distance between them becomes a stationary series (p. 2).
- **It is the exception.** "Most pairs of integrated series will not have the property, so that cointegration should be considered as a surprise when it occurs" (p. 2).
- **Where it is found.** Many pairs of macroeconomic series seem to have it, as economic theory suggests they should (p. 2). He gives no example pair and no pair of prices.
- **A shared driver.** The two series of a cointegrated pair "must both be cointegrated with the same hidden common factor" (p. 2).
- **The name** is his: "a name that was my own invention, incidentally" (p. 3).
- **How it arose.** A colleague, David Hendry, said that the difference between two integrated series could be stationary. Granger replied that "it could be proved that he was wrong", tried, and proved him right (p. 4).
- **More than two series.** The ideas extend fairly easily to many variables (p. 3).
- **A link to causality.** If a pair is cointegrated, "at least one of them must cause the other", in the sense of his own definition of causality (p. 7).

### Error correction

- **What the model says.** A cointegrated pair can be regarded as produced by an error-correction model. The change in one series is explained by the gap between the two series in the period before, possibly after scaling, and by earlier changes in each series. The other series has an equation of the same kind (p. 2).
- **It works both ways.** Data produced by such a model are "sure to be cointegrated" (p. 3).
- **Why it matters.** The model "has been particularly important in making the idea of cointegration practically useful" (p. 3).
- **Whose it is.** He credits the model to the econometrician Dennis Sargan (p. 3).
- **A property of its forecasts.** Carried some way ahead, the forecasts of the two series settle into a constant ratio (p. 3). Whether that resting point is what economic theorists mean by equilibrium "is unclear" (p. 3).
- **What it does not say.** The lecture gives no speed at which a gap closes and does not say which of the two series does the adjusting (this page's reading).

### What cointegration has been used for, by his account

- **Models of the whole economy.** Error-correction models "have been a popular form of macro model in recent years" (p. 3). They have been applied to investment, taxes, consumption, employment, interest rates and government spending, and central banks and other model builders use them to simulate policies (p. 3).
- **The main use, restated.** To build statistical models linking major economic variables "that both fit the available data better and agree with the preconceptions of the model constructors" (p. 5).
- **A caution about every model.** "All models simply assume that the model is correct and extrapolate from there" (p. 3).
- **Testing.** He says that Søren Johansen and Katerina Juselius in Copenhagen "developed and applied sophisticated testing procedures" (p. 3). The lecture describes no test.
- **No trading use is named.** He mentions having analysed data from stock markets, commodity prices, gold and silver in particular, and interest rates, and reports no result from any of it (p. 6).

### What can be forecast

- **Growth rates, somewhat.** A major use of the models is short- and medium-term forecasts of consumption, income, investment and unemployment, all integrated series. Their growth rates "are found to be somewhat forecastable" (p. 5).
- **Market returns, much less.** "Much less forecastable are inflation rates and returns from speculative markets, such as stocks, bonds, and exchange rates" (p. 5).
- **A forecast has stages.** First the central forecast, then bounds of uncertainty around it, then the collecting and judging of past forecasts, to see whether the errors show tendencies, trends or swings from which to learn (p. 5).
- **Combining forecasts** from different series, and judging forecasts, were research under way at his university in 2003 (p. 5).

### Causality

- **His definition has two parts.** The cause comes before the effect. And the cause holds information about the effect that is in no other variable (p. 6).
- **Forecasting is a consequence, not the definition.** A causal variable helps to forecast the effect once other data have been used. "Unfortunately, many users concentrated on this forecasting implication rather than on the original definition" (p. 6).
- **How others took it.** People with fixed ideas about causation agreed that his was not the true kind, and would not give him a definition of the true kind when he asked (p. 7).
- **Easy to apply, and misapplied.** Any researcher with two or more time series could use it, and "many ridiculous papers appeared" (p. 7).
- **His own verdict.** "I am not sure if the empirical studies on causation have proved to be so useful" (p. 7). He adds that the idea does help in setting up dynamic models (p. 7).
- **Linear so far.** Almost everything in the lecture is about linear models. Extending it to non-linear ones was unfinished work in 2003 (p. 7).

### Remarks about economics

- **Economics as a decision science.** He takes from an author he cannot recall the view that the "purpose of economics is to help decision makers make better decisions" (p. 5), and proposes to judge any piece of analysis by asking how a decision maker would find it useful (p. 5).
- **Little formal training.** He had one third of a first undergraduate year in economics and learned the rest from about forty years among economists (p. 4). He wonders whether economics has less core material than mathematics, physics or chemistry (p. 5).
- **Aggregation.** The United States had about one hundred million households in 2003, so total consumption is a sum over that many. He thinks the statistical properties of such sums deserve more study (p. 6).

## Evidence and method

- **A lecture for a general audience.** There are no data, tables, figures or formulas. The arguments are made with pictures in words (pp. 1–2).
- **The one piece of evidence for spurious regression** is the simulation of 1974, described in a single sentence and without figures (p. 4).
- **The reference list has four entries** and none is one of his own papers on cointegration or spurious regression: a book on deforestation in the Amazon that he co-wrote, a biography of Karl Popper, a book by Popper, and Box and Jenkins on time series (p. 7).
- **The few numbers in the lecture are not about markets.** Eight econometricians had won the economics prize by 2003, which he puts at 15% of the winners (p. 7). He had met twenty-one laureates (p. 7). Cleared Amazon forest land often falls out of use within five years (p. 6).
- **Where it was written.** At the University of Canterbury in New Zealand (p. 4).

## Limits and open questions

- **Not a test.** It reports no result that can be checked. For the experiment behind spurious regression, the definitions and the tests, the wiki has only the survey on [[nobel-2003-time-series-background]]. The papers themselves are not held.
- **Nothing on pairs of share prices or on trading.** His examples are large economic aggregates. Whether two share prices are ever cointegrated, how one would find out, and whether trading on the gap pays after costs are questions the lecture does not raise. He calls cointegration a surprise when it occurs and says market returns are much less forecastable than growth rates (pp. 2, 5).
- **Everyday words stand for technical ones.** Smooth stands for integrated, and stationarity is never defined. A daily share price does not look smooth, yet he counts financial series as integrated (p. 2). The technical definitions are on the survey's page.
- **The remedy is stated loosely.** Error-correction form resolves many of the difficulties of spurious regression (p. 4). How to tell a spurious regression from a real one is not explained.
- **Linear models only**, as he says (p. 7).
- **Dated.** December 2003. The research he calls unfinished has moved on since.
- **Countries.** The examples come from the United States, Norway, the Scandinavian countries and Brazil. Nothing bears on Switzerland.
- **Small slips in the text.** The physics prize of Dennis Gabor is dated 1971 on one page and 1970 on another (pp. 6–7). The first author of the Amazon book is Anderson in the text and Andersen in the reference list (pp. 6–7).
- **Extraction.** Clean. The lecture has no figures, tables or formulas to lose. The printed page numbers 360 to 366 are not the locators used here.

## Feeds into

- Concepts: [[backtesting-pitfalls]], [[volatility]]
- Not yet on any page: filed in the batch of 2026-12-25.
