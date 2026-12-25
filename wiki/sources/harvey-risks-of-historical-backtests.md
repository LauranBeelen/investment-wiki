---
type: source
title: "The Risks of Historical Backtests"
aliases: ["Harvey backtests talk 2015"]
kind: transcript
authors: ["Campbell R. Harvey"]
publisher: "Campbell Harvey (YouTube)"
published: 2015-07-22
url: https://www.youtube.com/watch?v=B05Hs2pAAfE
drive_id:
raw: raw/transcripts/harvey-risks-of-historical-backtests-raw.md
status: ingested
tier: 3
ingested: 2026-12-25
tags: [transcript, talk, keynote, harvey, backtesting, overfitting, multiple-testing, data-mining, significance, sharpe-ratio, factors, out-of-sample, strategy-decay, systematic, smart-beta, united-states]
created: 2026-12-25
updated: 2026-12-25
---

# The Risks of Historical Backtests

A recording, 1 hour 13 minutes long, of a keynote address by Campbell R. Harvey. The description on his own channel, which uploaded it on 22 July 2015, gives the occasion as the 18th Annual Portfolio Management Conference in Frankfurt on 10 June 2015. He speaks for about 51 minutes (01:26–52:55) and then answers questions from the audience (52:55–1:12:22). He says the talk is "actually four papers" that he is working on (02:33). The description says three and names them: *Evaluating Trading Strategies*, *Backtesting* and *Lucky Factors*. His slides show "a picture of my co-author" (02:33), whom neither the speech nor the description names. The captions are automatic and carry no speaker labels: names, decimal points and technical terms are often garbled, and the introducer's words are close to unreadable (00:14–00:50). The slides, with every table and chart, are not in the capture. Text captured on 2026-12-25 in [[harvey-risks-of-historical-backtests-raw]].

**Tier 3 because:** an identifiable academic sets out his own research to a conference of practitioners: informed and specific, but spoken and unreviewed, heard through automatic captions and without the slides that hold his tables and charts. The papers themselves are not in the wiki. The title, the description and the chapter names are the uploader's, here the speaker's own channel.

**Conflicts of interest:**

- He presents his own papers and his own remedy: "I've actually got a method to deal with this a new method" (14:50). His program for adjusting a Sharpe ratio is offered free on his website (41:18).
- He speaks of the asset manager Man AHL as *we*: "the way that we do it at manl" (1:03:35), and on trading costs "we don't look at any Factor" without them (55:43). He credits one slide to a seminar there (12:06–12:40). The talk does not say what his role at the firm is or whether it is paid. The introducer's words about investment strategy are garbled (00:50). That he was an adviser to Man Group at the time is from memory (unsourced).
- He was editor of the Journal of Finance: "when I was editor of the Journal of Finance" (32:28). He judges a literature that he helped to select (this page's reading), and he says some of the factors he now calls insignificant are his own (38:31).
- The introducer names Duke University and the American Finance Association, with the word president (00:14–00:50). What office he held cannot be read from the captions. That he was the association's president in 2016 is from memory (unsourced).
- Eugene Fama, whose new model he criticises, was his dissertation adviser (1:10:14).
- The audience is asset managers. He tells them that a higher hurdle is "exactly aligned" with their interest (57:13–57:48) and that US managers have "embraced this immediately" (57:48). His verdict on products is hard on the industry as a whole and kind to firms with strict research rules, such as the one he speaks for (this page's reading).
- No sponsor, product for sale or link other than the three free papers appears in the description. The conference's organiser is not named in the capture.

**How to use it:** for the argument that the best of many backtests overstates what to expect, for the arithmetic of many tests, which can be checked, and for his list of remedies and of questions to put to a manager. The exact size of the Sharpe ratio haircut, the factor counts and the level of the hurdle through time need the papers, because the charts are missing and the captions garble numbers. See [[backtesting-pitfalls]], [[sharpe-ratio]], [[strategy-decay]], [[systematic-investing]] and [[market-efficiency-and-return-predictability]].

## Summary

Harvey's subject is the false finding: a strategy or factor that looks good in past data by luck. He opens with examples from outside finance of people and animals seeing patterns in noise, and then shows a profit curve with a Sharpe ratio of one that turns out to be the best of 200 random series built to have no skill. The question he puts to every backtest is how many things were tried before this one was shown.

The statistical core is short. The usual test, two standard deviations from zero or a p-value of 5%, is right for a single test. With 20 independent tries the chance that at least one passes by luck is 64%, and with 50 it is 92%. Finance has tried far more than that: he counts 316 published factors, and the unpublished failures are uncounted. His remedy is to raise the hurdle with the number of tests. The simplest version multiplies the p-value by the number of tests. Applied to the published factors it leaves more than half of them insignificant, and he advises a hurdle of three sigma in place of two. The same logic gives a haircut for a backtested Sharpe ratio. It is not the flat 50% that he says many people apply: it is small for a very high ratio and can be 100% for a modest one.

He is cautious about out-of-sample tests on historical data, because the researcher knows the history and can keep adjusting until the held-back data agrees, but he says they should be done under a fixed protocol. In questions he extends the argument to real track records, which can be lucky or unlucky, and reports a study in which published factors lost between 30% and over 50% of their performance afterwards. He agrees with a questioner that long-established, highly significant factors have held up.

## Key claims

Figures are as he speaks them in June 2015 and as the automatic captions give them. The table under *Evidence and method* marks each one as consistent with other figures in the talk or as unchecked.

### Two kinds of error

- A type 1 error is taking something for a finding when it is false, and "a type two error is that you miss the finding" (03:03). There is a trade-off between the two, which he calls especially important in asset management (03:03).
- Overfitting is fitting something that seems true when "it's just basically by chance it fits the data" (03:37).
- For a manager, adding a strategy on the strength of a backtest and getting nothing from it is a type 1 error. Turning down a strategy that would have been profitable is a type 2 error (45:37–46:09).
- He proposes to measure a person's tolerance for each error by a survey: which is the bigger mistake, investing in a strategy expected to earn 10% a year that earns zero, or passing on one that would have earned 10%, or 25%? The point at which people switch is their trade-off (46:09–47:13). He calls it a different attribute from risk aversion (47:13–47:47). It is an idea, and he reports no survey.

### Why people see patterns

- **The gazelle.** Running from a rustle in the grass that was only wind costs some energy. Not running from a predator "means death" (05:21). He suggests this as an evolutionary reason why false findings are tolerated (04:12–05:21).
- **Skinner's pigeons.** In an experiment he dates to 1947, food was dropped on a fixed schedule whatever the pigeons did, and each bird came to repeat the movement it had happened to make before the first feeding (05:21–07:00). He calls this overfitting "in the very basic sense" (07:33). The captions give the interval as every 3 hours (05:51), which was not checked.
- **A name for it.** He credits a student of schizophrenia and psychosis, whom the captions give as *clous Conrad*, with the idea of seeing a pattern and drawing a wrong inference from it (07:33–08:03). The captions write the term as *epony* and *apophony*. His examples are a shape in a picture of the Moon that people took for a sculpture, a figure of God in a cloud and Jesus on a slice of toast (08:03–09:46). He calls it a type 1 error and sets it against an epiphany, a true insight (09:46–10:19).
- **Faces.** He cites a book of 1995 by Carl Sagan for the argument that infants who recognise faces early are better cared for (10:19–11:30).
- These are illustrations. None is evidence about markets (this page's reading).

### The best of 200 random strategies

- He shows the cumulative profit of a trading strategy on a slide that he credits to a seminar at Man AHL: "15% return 15% volatility sharp ratio of one" (12:40). It has one losing year, at the start, of about minus 4%, and does well through the financial crisis (12:40–13:13). He says it looks like a backtest one would put capital on, and asks "is it Jesus in the toast" (13:13).
- It is. He generated 200 random series with no real data, each with an average return of exactly zero and a volatility of 15% (13:13–13:47). Each is "hardwired to have no skill" (13:47).
- The curve shown is the best of the 200. On average they return zero, but "just by chance one of them is going to look really good" (14:17). He adds that he could have shown the one with a Sharpe ratio of minus one as well (14:17).
- The question for any backtest: "how do you know how many things have been tried and this is just the best one that's picked off" (14:50).
- Putting money on that curve would be a type 1 error. Its expected return is zero. It might do well for a year or two out of sample by luck, but over the long term it has no skill (18:37).
- The best of the 200 is "almost three sigma from zero" (44:30).
- He does not say how many years the series cover or against what the Sharpe ratio is measured (this page's reading). The captions write Sharpe as *sharp* throughout.

### Significance when many things are tried

- **The usual rule.** A result counts as significant when it is two standard deviations from zero, the two-sigma hurdle (16:34). That goes with a p-value of 5% or less, also called 95% confidence, and the p-value is a way to control type 1 errors (18:37–19:12).
- **It is a rule for one test.** It fits the case where one variable is chosen to forecast something and is tested once (19:47–20:17). As soon as different variables are tried, it misleads (20:17–20:49). He says the financial economics literature has not allowed for this (19:47).
- **His table**, which is on a slide and is given here as he reads it:

| Things tried | Chance that at least one passes two sigma by luck | Locator |
|---|---|---|
| 20 | 64% | 20:49 |
| 26 | 74% | 24:42 |
| 50 | 92% | 25:14 |

- The three figures equal one minus 0.95 to the power of the number of tries: 64.2%, 73.6% and 92.3% (this page's arithmetic). So the captions have them right, and the table treats the tries as independent.
- **Twenty tries.** A cartoon from the series XKCD: scientists find no link between jelly beans and acne, test 20 colours one by one, find a significant link for green, and the newspaper reports it (21:59–24:06). He adds that much science works this way (24:06).
- **Twenty-six tries.** A paper that he says is circulating in the United States argues that stocks whose ticker or company name begins with the letter A outperform. With 26 letters a fluke is likely (24:06–24:42). Of any such grouping he says "going forward it's destined to fail" (25:14). He does not name the paper.
- **Data mining** looks at thousands or millions of variables in search of a pattern (21:24).
- **Other sciences set a higher bar.** In particle physics "the hurdle is five Sigma" (16:34). In genetics, with 20,000 genes and often 500,000 combinations tested, the criterion is five sigma as well (17:07–18:07). His verdict: "other areas of science have kind of figured this out but Finance has been very slow" (18:07).
- He never says t-statistic in the captions. He speaks of sigma, the number of standard deviations from zero, and of a line at two on his chart, above which a result used to count as significant (36:58). That is the quantity a t-statistic measures (this page's reading).

### How many factors and strategies have been tried

- **In journals.** He names a recent five-factor model by Fama and French, and recalls reminding Fama, at a presentation of it, of the five-factor model that Fama himself published in 1993 (25:50–26:25). The captions write Fama as *F*.
- **In a commercial risk model.** A slide lists 82 factors from a firm the captions give as *msci bar* (26:25, 27:31). One of them is the cube of company size without the square, and he says he knows no economic story for it (26:58).
- **From a data vendor.** The website of S&P Capital IQ speaks of 400 factors in one place and 450 in another, "and I think they're over 500 now" (27:31). He reads its offer of "450 quantitative stock selection signals" (28:03), which the site says span the seminal academic literature, and doubts that finance has more than about five seminal papers (28:03–28:33).
- **By construction.** Once there are as many factors as securities, outperformance in past data is guaranteed (28:03). His forecast: "people that uh invest in these types of factors are going to be disappointed" (28:33).
- **The title that started it.** More than 100 papers carry a title of the form *a factor and the cross-section of expected returns*. He says the number struck him when he edited the Journal of Finance and that none of them controlled for multiple testing (32:28–33:02).
- **The count.** A chart shows factors proposed per year and in total from the capital asset pricing model of 1964 to 2015. He calls factor mining an industry in itself (33:02–33:34). His paper looks at 316 published factors (38:31).
- **Unpublished tests.** Research that did not work never reached publication, "and that could be hundreds or could be thousands of ideas" (30:16). So "the total number of tests is way higher than the actual published number" (30:49). His paper proposes a way to infer the total from what was published, which he does not explain in the talk (31:55).
- **The same problem in drug trials.** A company that runs 20 trials and releases the one that worked leaves the reader unable to judge it. He names the campaign AllTrials, which asks for every trial to be published (30:49–31:55).
- **Correlated tests count for less.** A hundred momentum strategies are not a hundred independent strategies: "if they're perfectly correlated it's just one test" (29:41). His technique lets the researcher enter the correlation among the strategies (29:41–30:16).
- **Variants of one factor.** A questioner points out that each factor can be built in a great many ways (53:30). His answer: variants are highly correlated, so a hundred or a thousand of them are not added to the count one for one, and the hurdle does not rise in a straight line (54:38–55:12).
- **How correlated the vendor's factors are.** He expected the average correlation among the S&P Capital IQ factors to be about 0.6 and found 0.2 (54:38). The captions give these as *like 6 It was. 2*, so the decimals are this page's reading.

### The adjustment, and a hurdle of three

- His paper goes through three methods. He explains one, the easiest, which the captions give as *bon Ferron* and which is the Bonferroni adjustment (33:34).
- **The rule.** "all you do is multiply the observe P value by the number of tests and you're done" (34:44).

| Observed p-value | Tests | Adjusted p-value | His verdict | Locator |
|---|---|---|---|---|
| 0.05 | 5 | 0.25 | insignificant | 34:11–34:44 |
| 0.04, the green jelly beans | 20 | 0.8 | "hardly significant" | 35:14 |
| 0.005 needed | 10 | 0.05 | the hurdle for ten tests | 35:49 |

- The captions drop or move the decimal points in all three rows: *05*, *0.4* and then *04*, *8*, and *0 5%*. The values in the table are the ones his arithmetic requires (this page's reading).
- The more tests, the lower the p-value a finding needs, which is the stricter hurdle he wants (35:49–36:25).
- **The chart others call rewriting history.** A flat line at two is the old rule, under which anything above two is significant. His adjusted hurdles rise through time with the number of tests that have been run, and the chart extends factor production into the future (36:25–36:58). The Bonferroni line is above two from the start (36:58–37:29). He does not say in words what level it reaches by 2015.
- **Size.** The size factor of Fama and French's three-factor paper was declared significant in 1992. On his corrected statistics it would have been declared insignificant then (37:29–38:00).
- **Momentum** is among the famous factors "well above the line" (38:00).
- **The result.** Of the 316 published factors, "we conclude that over half of them are insignificant" (38:31).
- **His advice.** "move immediately from two Sigma to three" (52:20). He says US asset managers he has dealt with have changed their research rules, and "they no longer use a two Sigma hurdle so they're at three or even higher" (58:19).
- **Why the hurdle rises over time.** Fama objected to him that data mining has always gone on. His reply: in the 1970s computing power and data were limited, so researchers tested the ideas they had strong reasons to believe, while today a computer can search with almost no model (1:01:30–1:02:03).
- **His summary of the old rule:** it is dead, because it is a rule for one test and everybody knows that many are run (50:05–50:41).

### The haircut on a backtested Sharpe ratio

- The Sharpe ratio is tied directly to the two-sigma idea: a Sharpe ratio can be restated as a level of significance (39:03).
- **The common practice.** Many people cut a backtested Sharpe ratio by 50%, on the view that the data have been overfitted (39:36). His verdict: "that is a very crude adjustment almost always incorrect" (39:36).
- **His procedure,** in four steps (39:36–40:11):
  - turn the observed Sharpe ratio into a p-value;
  - work out how many tests were run to arrive at the strategy;
  - multiply the p-value by that number;
  - turn the adjusted p-value back into a Sharpe ratio.
- **His example.** A high Sharpe ratio gives a p-value of 0.01. If ten things were tried, the adjusted p-value is 0.1, and the Sharpe ratio that goes with 0.1 is the haircut one (39:36–40:11). The captions give the first figure as *01*.
- **The shape.** The haircut is not a fixed share. For a very high Sharpe ratio it is small. As the ratio falls it becomes severe, and "it could be 100% haircut so the sharp ratio goes to zero" (40:48). A chart compares the flat 50% with his three methods (40:11–40:48). It is not in the capture, so no haircut for any given ratio and number of tests can be taken from this page.
- Cutting every ratio in half is "a mistake" (41:18).
- **The program.** It is free on his website. It takes the sample size, any autocorrelation in the strategy's returns, the number of tests and the correlation among them, and returns a haircut Sharpe ratio. The number of tests has to be supplied by the user: "that's your judgment" (41:18).

### Out-of-sample tests

- He calls out-of-sample evidence great in principle (41:49) and then lists what stands in its way.
- **Waiting for new data.** An editor cannot tell authors "resubmit your paper in 10 years to see if it actually works" (41:49). A manager who waits may find that the strategy was real and that someone else has taken it up in the meantime (42:20).
- **Holding back part of the history.** The researcher already knows that history: "you know the data you know what's happened" (42:20). His example is knowing that there was a global financial crisis.
- **Where to split.** With half the data held back, the half used for fitting may be too small to find real effects. With 90% used for fitting, the remaining 10% is too little to confirm anything (42:55).
- **Trying again.** A strategy that fails out of sample, is adjusted in sample and is tested again until it passes has not passed: "that's not out of sample that's just pure overfitting in data mining" (43:25).
- **Do it all the same.** "in Sample out of sample is problematic but you should do it anyways" (1:03:35).
- **How he says it is done at Man AHL.** An idea has to be approved before anyone looks at the data. The researcher is then given a random partition of the data, not the first half. The result is discussed in a seminar, which decides whether to go out of sample. Only then is the rest of the data handed over, and the most recent performance is looked at as well (1:03:35–1:04:09).
- **Subsamples.** Asked whether a result should be checked for stability across subsamples, he agrees that it is a form of cross-validation and warns that a strategy can fail in a small sample by chance (1:02:33–1:03:35). He recommends a paper by an author the captions give as *Lopez depra* that builds a measure of backtest overfitting on this idea (1:03:35).
- **Other yardsticks than the Sharpe ratio.** Drawdown, which he calls somewhat problematic because it uses only a small part of the data, consistency within the sample, and recent against earlier performance (1:02:33–1:03:05).
- **The aim.** Each firm needs a written way of weighing these, which he calls a decision theoretic protocol (1:04:09–1:04:44), and "the key thing is repeatability" (1:04:44): what is seen in the sample should hold outside it.

### A portfolio of lucky strategies

- Tested one at a time with the Bonferroni adjustment, none of the 200 random strategies passes, which is the right answer (43:58).
- Combined, they mislead again. The best is almost three sigma from zero, and a portfolio of the best five reaches 4.5 (44:30). The 200 series are uncorrelated (43:58–44:30).
- His paper *Lucky Factors* judges a strategy by what it adds to a portfolio and allows for overfitting. He calls the method simple and does not explain it (44:30–45:03).

### Other choices that overfit, and disclosure

- Testing many strategies is one way of overfitting among several. Others are the date at which the sample starts, events left out, the choice of data, standardisation, trimming and filtering (47:47–48:54). He has seen research that left out the global financial crisis as an outlier and says it has to be included (48:23).
- He reads from a text of the American Statistical Association: "selecting one significant result from a multiplicity of parallel tests poses a grave risk of an incorrect conclusion" (48:54). It goes on to call it highly misleading not to disclose the full extent of the tests and their results (48:54–49:30).
- Finance does not work that way: "it's routine not to show all the tests" (49:30).

### Trading costs

- A questioner calls transaction costs the biggest problem of all backtests (54:03).
- He agrees that it matters: "we published these articles in academic Finance with no transactions costs" (55:12). Putting costs in lowers the significance, so the points on his chart of factors probably all need to come down (55:12–55:43).
- The Man AHL curve included costs, and he says the firm never looks at a factor without a conservative estimate of them (55:43). He rates practitioners much better than academics on this (55:43).
- His rule: "do it after transactions costs but you need to take the multiple testing into account" (56:13).
- He gives no figure for costs or for their effect on any factor (this page's reading).

### What follows for products and managers

- Much of the overfitting comes from practitioners: "there's rampant overfitting going on" (50:05). He gives the growth of smart beta products as an example and expects many buyers to be disappointed (50:05).
- His paper studies published academic work. Practitioners' research is not published. He thinks it fair to carry the conclusion over, and so states that more than half of the products sold to investors are likely false (51:14–51:46). He offers it as a fair conclusion and not as a finding (this page's reading).
- He compares his result to a paper in medicine, ten years earlier, which found half of published findings false: "my finding is identical half of the findings in finance are false" (51:46). He does not name the paper.
- He would accept a high rate of false findings in medicine so as not to miss a cure, and not in investing: "in finance I do not have a tolerance for a 50% error rate" (52:20).
- **Questions to put to a manager.** Is there "a record of every single strategy tried" (58:51)? If not, he counts it a red flag. And "what is your failure rate", which a manager should be able to answer at once (58:51). A paper on such a protocol was not yet written in June 2015 (50:41).
- **Why managers should want this.** A strategy that is sold and then underperforms costs the manager reputation and fees (57:13–57:48).

### Machine learning

- A questioner asks what happens when machines run an endless number of tests (59:24). His answer: methods that do not correct for everything they search over will overfit (59:54), and without that correction the result "doesn't mean anything" (1:00:25).
- He says the techniques he knows best have such a correction built in (1:00:25), and later that machine learning takes multiple tests into account by construction for all techniques (1:02:03). The two statements do not quite agree (this page's reading).
- Stock returns are a poor target: "they're just so noisy that you're not going to find that much there" (1:00:57). He sees better uses in building measures such as sentiment (1:00:57).

### Real track records

- The argument covers live results too: "the real track record could be by luck also" (02:00), and "the real track record can be just by chance" (1:05:14). A manager can outperform year after year by chance alone (1:05:14). A real record is still better than a backtest (1:05:49).
- **The opposite mistake.** Investors fire a manager after a couple of years of underperformance, though a skilled manager can simply have bad luck (1:05:49). In his words, "a good manager can look bad because of bad luck" (1:08:00).
- **His check.** Take the track record the investor was content with and rebuild it at random into an alternative history. Note the largest drawdown over two years. Repeat a thousand times and see where the drawdown that actually happened lies among them (1:06:26–1:07:29).
- If nothing like it occurs in any of the histories, the manager should go. Often the investor finds it is common, "like 30% of the time I see something like this" (1:07:29). The 30% is an illustration and not a result (this page's reading).

### Long-standing factors and decay after publication

- A questioner objects that most quantitative managers use five or ten factors found 20 to 40 years ago, which have stayed significant, and that an eleventh or twelfth is very hard to find (1:08:00–1:08:37).
- He agrees (1:09:07). About half of the factors on his chart would be declared true, and of the very significant ones he says "those have worked fine" out of sample (1:09:07). His warning is about the new factors produced every year: "there's a high chance that they're not true" (1:09:39).
- **Fama's new factors.** Fama's new paper splits value into two components and argues that they do better than the old value factor. Harvey says the statistics do not support that. The old factor has a long out-of-sample record (1:09:39–1:10:14), and "it's easy to find something using all of the data that does a little bit better" (1:10:14).
- **A study of factors after publication,** which he does not name. As he recalls it:

| What he reports | Figure | Locator |
|---|---|---|
| Factors the study starts with | about 80 | 1:10:45 |
| Loss of performance after publication, as the study states it | about 30% | 1:10:45 |
| Factors that figure covers | 60 | 1:11:17 |
| Factors whose in-sample result could not be reproduced, which he counts as zero | 20 | 1:11:17 |
| Loss across all 80, on his reckoning | over 50% | 1:11:17–1:11:50 |

- His first reaction was "that's actually not bad only 30% degradation" (1:11:17). After counting the 20: "if you put it all together with the 80 it's over 50%" (1:11:17).
- Sixty factors that lose 30% and twenty that lose everything give an average loss of 47.5% (this page's arithmetic), a little under his figure. The numbers are rounded and from memory.
- **The winner's curse.** He takes the term from medicine: the first to publish reports the largest effect, luck included, so later studies find a smaller effect or none (1:11:50–1:12:22).

## Evidence and method

This is a keynote that reports the results of the speaker's own papers. It shows one simulation and several charts, none of which is in the capture, and it explains one of his three methods.

- **The simulation.** 200 series from a random number generator, mean zero, volatility 15%, uncorrelated with each other (13:13–13:47, 43:58–44:30). The length of each series is not stated.
- **The table of chances** for 20, 26 and 50 tries (20:49–25:14) is arithmetic and can be reproduced.
- **The factor study.** 316 factors from published academic papers since 1964 (33:02, 38:31, 51:14). Which journals and which markets is not said. The adjustment allows for correlation among tests and for tests that were never published (38:31–39:03). How it does either is not explained.
- **The Sharpe ratio haircut** is described in four steps with one worked p-value and no worked Sharpe ratio (39:36–40:48).
- **The comparison with medicine and the study of factors after publication** are other people's work, cited from memory without authors or titles (51:46, 1:10:45–1:11:50).
- **Papers he mentions.** The three named in the description; "dot dot dot and the cross-section of expected returns", which is the paper behind the 316 factors and the hurdle chart (32:28–33:34); one on what financial economics can learn from the discovery of the Higgs boson (15:26); and one on research protocols that was not yet written (50:41).

Where the figures stand:

| Figure | Basis | Locator |
|---|---|---|
| 15% return, 15% volatility, Sharpe ratio of one | read from a slide; the three agree with each other | 12:40 |
| Losing year of about minus 4% | read from a slide; unchecked | 12:40 |
| 200 random series | repeated at 17:07 and 18:37 | 13:13 |
| 64%, 74%, 92% | read from a slide; reproduced by this page's arithmetic | 20:49–25:14 |
| Two-sigma and five-sigma hurdles | repeated at 18:07 | 16:34 |
| 20,000 genes, 500,000 combinations | memory; unchecked | 17:07–17:37 |
| 82 factors in a commercial model | read from a slide; the firm's name is garbled | 26:25, 27:31 |
| 400, 450 and over 500 factors at a vendor | his reading of a website, as of 2015 | 27:31–28:03 |
| Over 100 papers with one title | memory | 32:28 |
| p-values in the three Bonferroni examples | decimals garbled; restored from his arithmetic | 34:11–35:49 |
| 316 factors, over half insignificant | repeated at 1:09:07 | 38:31 |
| 50% haircut in common use | his description of practice; no source | 39:36 |
| p-value of 0.01 becoming 0.1 with ten tests | first decimal garbled; consistent | 39:36–40:11 |
| Almost three sigma, and 4.5 for the best five | read from a slide; unchecked | 44:30 |
| Hurdle of three | his recommendation | 52:20, 58:19 |
| Correlation expected 0.6, found 0.2 | decimals garbled; this page's reading | 54:38 |
| About 80, 60 and 20 factors; 30% and over 50% | memory of another paper; does not quite add up | 1:10:45–1:11:50 |

## Limits and open questions

- **Automatic captions.** No speaker labels. The split between the introducer, Harvey, the moderator and the questioners is this page's reading. The captions render his name as *kellway*, *harway*, *hoe* and *Jai* (00:14, 00:50, 52:55, 1:12:22).
- **Names as the captions give them,** none checked against a publication: *clous Conrad* (07:33), *msci bar* (26:25), *Lopez depra* (1:03:35), *Schmid H* for an earlier speaker (59:24), and *F* or *Jee F* for Fama (25:50, 1:01:30). The readings Klaus Conrad, MSCI Barra and López de Prado are this page's.
- **The slides are missing.** That means the table of chances beyond the three rows he reads, the list of 82 factors, the chart of factor production, the chart of hurdles through time, the chart of the haircut against the flat 50%, and the picture of the 200 series. The level of the adjusted hurdle in any year and the haircut for any given Sharpe ratio are therefore not on this page.
- **One method of three.** He explains only the Bonferroni adjustment and says the paper has two more (33:34). He does not say which of the three his figure of over half rests on, or how far they differ.
- **The number of tests is the weak point.** The haircut and the hurdle both depend on how many things were tried and how correlated they were. For published research he infers the number by a method that he leaves out (31:55). For a single backtest he leaves it to the user's judgment (41:18). An outsider shown one backtest cannot observe either input (this page's reading).
- **Three is advice, not a derivation.** The talk gives the hurdle of three as what he has advocated (52:20). It also says the hurdle rises through time (1:01:30), so three is not presented as a fixed number.
- **Products.** The statement that over half of what is sold to investors is likely false carries a result about academic papers over to products he has not studied (51:14–51:46).
- **Claims with nothing behind them in the talk:** that US asset managers have moved to a hurdle of three or more (57:48–58:19), that machine learning methods allow for multiple tests by construction (1:02:03), and the evolutionary account of why people accept false findings (03:37–05:21), which he presents as recent ideas of his own.
- **Possible slips.** The picture he places on the Moon (08:03–08:36) and the interval of 3 hours in the pigeon experiment (05:51) may be slips of speech or of the captions. Neither bears on the argument.
- **What is not covered.** Errors in code, the use of information that was not available at the time, companies that left the market, the size of trading costs, taxes, and how a private investor with one account should count his own tests.
- **Working papers in 2015.** He calls them papers "that I'm working on" (02:33). Figures may differ in the published versions, which were not read.
- **United States and academic finance.** The factors, the journals, the vendor and the managers he mentions are American, though the talk was given in Frankfurt. Nothing bears on Switzerland.
- **Dated.** Everything is as of June 2015: the factor counts, the state of smart beta products and the practice of managers.
- **The description and the speech differ** on the number of papers, three against four (02:33).

## Feeds into

- Concepts: [[backtesting-pitfalls]], [[factor-premia]], [[market-efficiency-and-return-predictability]], [[strategy-decay]], [[systematic-investing]]
- Not yet on any page: filed in the batch of 2026-12-25.
