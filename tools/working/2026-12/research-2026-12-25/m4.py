import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
TE = L('google-talk-tetlock-expert-political-judgment', 'Tetlock Google talk'); TA = L('google-talk-taleb-antifragile', 'Taleb Google talk')
BR = L('frbsf-boomer-retirement-equity-forecasts-2011-2018', 'FRBSF boomer retirement pieces')
MS = L('frbsf-mertens-shultz-tubbs-valuation-ratios-2018', 'Mertens, Shultz and Tubbs 2018'); FT = L('frbsf-fernald-trehan-is-a-recession-imminent-2006', 'Fernald and Trehan 2006')
tBR = T('frbsf-boomer-retirement-equity-forecasts-2011-2018', 'FRBSF boomer retirement pieces'); tMS = T('frbsf-mertens-shultz-tubbs-valuation-ratios-2018', 'Mertens, Shultz and Tubbs 2018'); tFT = T('frbsf-fernald-trehan-is-a-recession-imminent-2006', 'Fernald and Trehan 2006')
tL3 = T('mit-15401-lo-efficient-markets-3', 'Lo efficient markets lecture III'); tG = T('doac-grantham-bubble-warning', 'Grantham 2026'); tW = T('doac-cathie-wood-interview', 'Wood 2025'); tAQ = T('aqr-capital-market-assumptions-2026', 'AQR assumptions 2026')

newpage('concepts/expert-forecasts.md', '''---
type: concept
title: Expert forecasts
aliases: ["forecast accuracy", "forecasting", "market calls", "predictions", "pundits"]
tags: [forecasting, evidence, behaviour, valuation]
created: 2026-12-25
updated: 2026-12-25
---

# Expert forecasts

A forecast is a statement about the future that can be checked later: what will happen, by when, and how likely. This page collects what the wiki's sources say about how accurate expert forecasts are and how accuracy can be scored, and it lists the dated forecasts the wiki holds, so that each can be checked when its date comes. The one source on accuracy as such is a talk by Philip Tetlock about his own twenty-year study of political and economic experts (tier 3, automatic captions). That study measured no investor and no financial variable, so it bears on market forecasts by analogy only.

## How it works

- **A forecast that can be scored** names an outcome, a time and a probability. Tetlock on most public forecasts: "they're not time framed they're not quantified" ('''+TE+''', 06:51).
- **Two scores.** Calibration: of all the things given a 20% chance, about 20% should happen ('''+TE+''', 20:59). Discrimination: giving higher probabilities to what happens than to what does not ('''+TE+''', 21:30–22:00). He adds that "there's a bit of a trade-off between calibration and discrimination" ('''+TE+''', 22:36).
- **A baseline.** A forecaster is compared with a simple rule, such as assuming that the recent trend continues, and not with zero.

## Evidence

### Tetlock's study, as he tells it

Every number below comes from automatic captions of a talk and is not checked against his book.

- **Size.** He scored probability forecasts by experts, "roughly 300 over 20 years" ('''+TE+''', 04:15), and counts "30,000 different forecasts" ('''+TE+''', 13:10).
- **Against simple rules.** Crude rules that extrapolate were hard for the experts to beat ('''+TE+''', 28:26).
- **Who did worse.** Thinkers wedded to one big theory, whom he calls hedgehogs, resembled "the worst forecasters in my sample" ('''+TE+''', 28:57). They gave probabilities of zero and one more often: "they're more extreme by a factor of about 2" ('''+TE+''', 48:19).
- **And yet remembered.** The same group "were over-represented among the grand slam home run hitters" ('''+TE+''', 29:28): bold forecasters collect the famous hits along with the misses.
- **What did not matter.** Ideology, employer, age and doctorates did not predict accuracy: "there's a long list of things that don't matter" ('''+TE+''', 37:08–37:39).
- **Fame.** The traits that draw attention to experts "tend to be inversely related to what makes them empirically accurate" ('''+TE+''', 02:40). He shows no measurement of fame.
- **What might help.** He says, without data, that responsibility and accountability "tend to make you more Fox like" ('''+TE+''', 45:12), the fox being his cautious forecaster who draws on many ideas.

### A careful forecast that failed

In 2011 and 2014 two San Francisco Fed economists forecast from demographics that the US price-earnings ratio would fall by about half by 2025. In 2018 they reported that the ratio "rose to about 20.6 by the end of 2016, more than twice the forecast value of 9.1" ('''+BR+''', para. 93). The model had explained 61% of the ratio's movement over the 57 years it was fitted to ('''+BR+''', para. 19). See [[s-and-p-500-pe-ratio]] and [[backtesting-pitfalls]].

### A valuation forecast checked after ten years

A letter of January 2018 looks back at 5 December 1996, when the cyclically adjusted price-earnings ratio stood at 27.6: the fitted line predicted "roughly a 4% decline" over ten years, and the market "grew by 4% annually" ('''+MS+''', p. 2). The authors add that with data after 1996 the relation "has become weaker" ('''+MS+''', pp. 2 and 5).

### Models and forecasters side by side

In November 2006 one yield-curve model gave "a 47% probability of recession over the next four quarters", the consensus of professional forecasters 24.8% and another model little more than 10% ('''+FT+''', pp. 1–2). The letter's authors, staff of a Federal Reserve Bank, discounted the yield curve and judged that "while the probability of recession might have gone up somewhat in recent months, it is not yet at worrisome levels" ('''+FT+''', p. 3). A recession began about a year later (unsourced: no ingested source dates it). See [[yield-curve-spread]].

## Dated forecasts held in this wiki

Not a sample: these are the forecasts that happen to stand in the sources read so far. "Open" means that the date has not come or that the wiki holds no source for the outcome.

| Made | By | Forecast | Outcome |
|---|---|---|---|
| August 2011, repeated December 2014 | Two San Francisco Fed economists | The US price-earnings ratio "should decline from about 15 in 2010 to about 8.3 in 2025 before recovering to about 9 in 2030" ('''+tBR+''', paras. 14 and 23) | Far off by the end of 2016, by the authors' own check ('''+tBR+''', para. 93). The year 2025 itself: open |
| November 2006 | A yield-curve model, as a central bank letter reports it | "a 47% probability of recession over the next four quarters" ('''+tFT+''', pp. 1–2) | Open in the wiki (unsourced: a recession began about a year later) |
| Late 2008 | Andrew Lo, in a lecture | "Hedge funds are pulling out and markets will become less efficient over the next couple of years." ('''+tL3+''', 23:54) | Open |
| 1998 to 1999 | Jeremy Grantham's firm | That the US market was in a bubble | By his own account two and a quarter years early ('''+tG+''', 15:33) |
| January 2018 | Three San Francisco Fed economists | The ratio of that month "predicts approximately zero growth in the price of equities" over ten years ('''+tMS+''', pp. 2 and 5) | Due January 2028. Open |
| 2025 | Cathie Wood | The technologies her funds hold "will go up more than tenfold in the next five to ten years" ('''+tW+''', 1:04:41–1:05:42) | Due 2030 to 2035. Open |
| January 2026 | AQR, an asset manager | Expected returns for the next five to ten years, on [[long-run-asset-returns]] | Open. The firm calls them "highly uncertain, and not intended for market timing" ('''+tAQ+''', p. 3) |

## Criticisms and limits

- **By analogy.** Tetlock's experts were academics, journalists and analysts forecasting countries. He measured no fund manager, strategist or creator. His one remark on stock pickers, "as for outperforming market averages forget it on aggregate they don't" ('''+TE+''', 03:41), is an aside with no data; the evidence on that question is on [[index-funds]].
- **A talk, not the study.** The book and its tables are not read, the slides are not captured, and group scores are known only as he speaks them.
- **The table is small and picked by chance.** Two checked forecasts that failed say nothing about how often such forecasts fail.
- **The failed forecasts here were honest about their limits.** The demographic forecast came with the warning that "theoretical ambiguities make such projections far from certain" ('''+BR+''', para. 28). The lesson the sources support is about how much weight a forecast can bear, not about the forecasters.

## In practice

How this wiki treats a forecast it meets in a source (this page's reading of the above):

- Record who made it, when, for what date, and what would count as wrong. A forecast without a date or a quantity cannot be scored and is recorded as an opinion.
- Ask what a simple rule would have said, and whether the forecaster has shown a scored record or only the hits.
- Certainty is a warning sign and not a credential; see "Guarantees and absolutes" on [[finance-video-red-flags]].
- None of this is a reason to act on the opposite of a forecast.

## Gaps

- Tetlock's book and his later forecasting tournaments, read first-hand.
- Studies of forecasts that investors meet: strategists' year-end index targets, analysts' earnings forecasts, economists' recession forecasts, and fund managers' market calls.
- Outcomes for the open rows above, each from a source.

## Related

- [[market-efficiency-and-return-predictability]]
- [[market-bubbles]]
- [[s-and-p-500-pe-ratio]]
- [[yield-curve-spread]]
- [[backtesting-pitfalls]]
- [[investment-industry-incentives]]
- [[finance-video-red-flags]]
- [[long-run-asset-returns]]
''')

add('concepts/finance-video-red-flags.md', 'Guarantees and absolutes', '- **What research on forecasters says about certainty.** In Tetlock\'s study of political and economic experts, the forecasters most given to probabilities of zero and one were the less accurate group: "they\'re more extreme by a factor of about 2" ('+TE+', 48:19). Most public forecasts cannot be scored at all: "they\'re not time framed they\'re not quantified" ('+TE+', 06:51). His experts were not finance creators, so this applies by analogy. See [[expert-forecasts]].')
add('concepts/market-bubbles.md', 'Practitioners on price against timing', '- **Bold callers are remembered for their hits.** In Tetlock\'s study the forecasters wedded to one big idea resembled "the worst forecasters in my sample" ('+TE+', 28:57) and yet "were over-represented among the grand slam home run hitters" ('+TE+', 29:28). His experts forecast politics and economies and not markets; by analogy it is a reason to ask for a caller\'s whole record and not the one famous call. See [[expert-forecasts]].')
add('concepts/investment-industry-incentives.md', 'Evidence', '- **Attention rewards the wrong trait, in one researcher\'s account.** Tetlock says of experts in the media that the traits that draw attention "tend to be inversely related to what makes them empirically accurate" ('+TE+', 02:40). He measured accuracy and not fame, and his experts were not investors. See [[expert-forecasts]].\n- **Upside for one, downside for others: an author\'s charge.** Taleb: "Bankers make the upside. The rest of society has a downside." ('+TA+', 32:21). An assertion in a book talk, with no data.')
add('concepts/value-at-risk.md', 'Criticisms and limits', '- **An objection in principle: Taleb.** In a book talk he holds that "fragility is something I can measure" but "risk, you can\'t really measure" ('+TA+', 05:17), and that "With fat-tail processes you cannot make an inference from just a small sample" ('+TA+', 36:03). His test asks how the loss grows when the shock doubles, in a made-up case: "The market\'s down 5%, I lose a million. The market is down 10%, I lose $5 million. I\'m fragile." ('+TA+', 55:06). He names no model and no crisis and tests nothing (tier 3), so the page still lacks a record of how such measures did in 2007 to 2009.')
add('concepts/volatility.md', 'In practice', '- **A second voice on calm.** Taleb says that the stabilising of the Greenspan years left "a lot of hidden risk in the system" ('+TA+', 43:31). An assertion in a book talk. Tier 3.')
add('concepts/options.md', 'Criticisms and limits', '- **The shape of the payoff as a general idea.** Taleb builds a book on it: "If you make more when you\'re right than you lose when you\'re wrong, then you are anti-fragile." ('+TA+', 20:42). His talk has no option prices and no results, and its claim that derivatives came from practice and not from theory is unsupported there.')
add('concepts/asset-allocation.md', 'Criticisms and limits', '- **The opposite of a middle mix, asserted.** Taleb, without a test: "It\'s much better to put 80% of your money risk free, if you can find something like that, and 20% speculative, rather than the whole thing medium risk." ('+TA+', 28:09). He declines to describe his own portfolio. Tier 3, one voice.')
after('index.md', '- [[factor-premia]]:', '- [[expert-forecasts]]: How accurate expert forecasts are and how to score them, from one researcher\'s talk, with a table of the dated forecasts this wiki holds and what became of them.')
after('index.md', '- [[mit-15401-lo-efficient-markets-3]]:', '- [[google-talk-tetlock-expert-political-judgment]]: Philip Tetlock on his twenty-year study of expert forecasts: scoring, simple baselines, and why the confident do worse. Political forecasts, not markets.\n- [[google-talk-taleb-antifragile]]: Nassim Taleb\'s talk on his book: fragility as accelerating loss, fat tails, one-sided payoffs. Argument without data.')
finish()
