---
type: source
title: "16. Portfolio Management"
aliases: ["MIT portfolio management lecture 2013"]
kind: transcript
authors: ["Jake Xia"]
publisher: "MIT OpenCourseWare (YouTube)"
published: 2015-01-06
url: https://www.youtube.com/watch?v=8TJQhQ2GZ0Y
drive_id:
raw: raw/transcripts/mit-18s096-portfolio-management-raw.md
status: ingested
tier: 3
ingested: 2026-12-25
tags: [transcript, lecture, portfolio-theory, diversification, efficient-frontier, sharpe-ratio, risk-parity, leverage, rebalancing, kelly-criterion, volatility, benchmarks, herding, united-states]
created: 2026-12-25
updated: 2026-12-25
---

# 16. Portfolio Management

A recording, 1 hour 28 minutes long, of the lecture numbered 16 in the MIT course 18.S096 *Topics in Mathematics with Applications in Finance*. The channel MIT OpenCourseWare uploaded it on 6 January 2015. Its description dates the course to fall 2013 and names the instructor as Jake Xia, who is never named in the speech. He lectures for about 73 minutes and then takes questions (1:13:08). Students answer and ask throughout, and a second lecturer of the course comments near the end (1:24:51, 1:25:56). The captions mark no speakers. He writes on a blackboard, shows one slide (08:24) and plays two videos (1:04:51, 1:07:42), and none of that is in the capture. The capture's header calls the captions manual. They contain many misheard words all the same (see *Limits and open questions*). The Yale lecture on the same theory is on [[yale-shiller-portfolio-diversification-2011]]. Text captured on 2026-12-25 in [[mit-18s096-portfolio-management-raw]].

**Tier 3 because:** it is a university lecture by an identifiable practitioner, a former trader and trading manager at Morgan Stanley, who speaks from experience: informed, but spoken and not reviewed as a paper is, with invented examples, market history told from memory and no data. The tier covers what the lecturer says. The title, the description and the chapter names are the uploader's.

**Conflicts of interest:**

- **A former employer.** "I was a a trader for a long time at Morgan Stanley and later on a trading manager" (17:39). When a student's sheet lists Morgan Stanley shares he says "I like that" (12:23).
- **His employer at the time, by his own words.** He introduces people who come in late as "my colleagues from Harvard Management" (02:08). The capture gives neither the firm's full name nor his post there. Managing a university endowment is one of the cases he uses (16:38–17:09).
- **His trade.** He manages portfolios, and the lecture closes on the argument that portfolio management cannot be handed to a programme (1:04:19, 1:10:59). That is the case for his own profession (this page's reading).
- **A friend at a fund company.** The comparison with a bridge came from "my friend the Fidelity Ren Chan" (1:07:08), in the captions' spelling.
- **Nothing is sold.** No sponsor, product, fund or link appears in the speech or in the description. Asked what he holds himself, he names no holding: "I'm actually very conservative" (1:19:32).
- **Licence.** The description gives the licence as Creative Commons BY-NC-SA, and the recording opens with the notice "The following content is provided under a creative commons license." (00:00). Neither states a disclaimer about investment advice.

**How to use it:** for a practitioner's plain account of what a portfolio is for, of the two-asset cases that show what diversification does and does not do, of risk parity and its use of leverage, and of the limits he sees in the theory. It has no data. Every example is invented, the market history is told from memory, and the statement that risk parity gives the best Sharpe ratio comes with no proof and no conditions.

## Summary

Xia begins with an exercise. Each student writes down a portfolio in five minutes, with no list of choices and no stated goal. The sheets come back with everything from cash and government bonds to rare coins and lottery tickets, and the first question a student raises is what the right balance is. His answer is that the goal comes before the method. A portfolio exists to close the gap between what a person, an endowment or a pension fund earns and what it has to spend, and each case is different. The same problem arose when he ran traders at Morgan Stanley: how much capital and how much risk to give each of them.

The middle of the lecture is the theory in special cases. He measures risk by the standard deviation of return, with the warning that risk is not well defined, and places the students' assets on a chart of return against standard deviation. Two assets are enough to show what diversification does: with a correlation below one, a mix has the same return and less variation, with perfect positive correlation there is no gain, and with perfect negative correlation the variation can be removed. A mix of cash and one risky asset is a straight line, and borrowing extends the line beyond the asset. From there he reaches the 60/40 portfolio of shares and bonds, which managers are still measured against, and risk parity, which weights the two by risk instead of by money, holds far more bonds and uses leverage to bring the return back up. An invented two-year example shows a rebalanced mix of two assets gaining while each asset alone gains nothing.

The last part takes the tidy picture apart. With videos of a swaying bridge and of metronomes that fall into step, he argues that a strategy that is best for one investor becomes dangerous when everyone adopts it, and says this is what happened in 2008. In the questions he says that risk parity did badly when bonds sold off, that its inputs are forecasts made from the past like every other method's, that managers stay with the crowd because being wrong alone costs them their jobs, and that volatility is in his view not the best measure of risk.

## Key claims

Figures are as of the lecture (fall 2013) unless a date is given. All numbers in the examples are invented, and all market history is told from memory. The table under *Evidence and method* says which is which.

### The exercise

- Each student gets a blank sheet and is asked to split 100% between whatever they like, with no choices offered and no goal stated, in five minutes (02:41–03:45). His instruction: "Do it totally from your intuition" (03:14).
- A portfolio in his sense can be a student's $1,000 of savings, a fund manager's billions or the first $10,000 of a new hedge fund (03:45–04:18).
- **What came back.** "some people have high conviction, 100% in one of those" (10:46). The items he reads out include small-cap shares, bonds, real estate, commodities, quantitative strategies, the S&P index, an exchange-traded fund, government bonds, hedge funds, timberland, farmland, a checking account, cash, corporate bonds, rare coins, lottery tickets, collectibles, single shares, gold and annuities (10:46–12:23).
- The first question a student raises is what the right balance is between cash, bills and bonds (12:53). He answers with another question (13:25).

### What a portfolio is for and how its aims are set

- **The subject.** "we are not talking about how to come up with a specific winning strategy in trading or investments, but we are talking about how to put them together" (13:25).
- **The goal comes first.** "What is the goal? What is the objective?" (13:25). He asks why to hold a portfolio before he asks how (13:25).
- **Spending and earnings over a life.** He draws spending against age: it rises through tuition, marriage, children, a house and a car, and tapers later (14:32–15:02). Earnings start at nothing and, as a rule of thumb, "Your earning probably typically peaks around age of 50." (15:34).
- **The gap is what a portfolio fills.** The two curves do not match, and the hope is to have an investment on the side that can "generate those cash flows to balance your earning versus your spending" (16:07).
- **So the first question is about the investor.** "What's your cash flow look like?" (16:38).
- **Aims he names.** Retiring at 50 and working out how much money that takes, or paying off a student loan in a year (16:38). For a university endowment, what the operating budget draws each year while the fund is protected for "basically a perpetual purpose" (17:09). For a pension fund, when the workers retire and start to draw (17:09).
- "every situation is very different" (17:39).
- **Aims set the risk.** Once the goals are understood, it is much clearer how much risk can be taken (18:43).
- **His own case.** Asked for his own portfolio, he says he is conservative because of where he stands on his own spending and earning curves: "I'm trying to protect principles rather than try to maximize return at this point" (1:20:03).

### The same problem inside a firm

- As a trading manager at Morgan Stanley his question was "how much money I need to allocate to each trader" (17:39), and how much risk each could take (17:39).
- Every trader said he had a winning strategy and asked for more limits. The answer was no: "you have to diversify" (18:10). Strategies also have to be compared on "liquidity, and many other parameters" (18:10).
- Four people who start a hedge fund with 30 strategies between them face the same question on the first day: which strategy gets more of the money (18:43).

### How return and risk are measured

- **Risk has no settled definition.** "risk is actually very not very well defined" (19:15). Modern portfolio theory uses "variance or standard deviation of return" (19:15), and he starts there and says he will go beyond it (19:15).
- **Return.** A portfolio's expected return is the weighted sum of the expected returns of its assets (21:18).
- **Variance.** A portfolio's variance is built from the weights and the covariance matrix of the assets (21:54). Both formulas were written on the board and are not in the capture.
- **The theory's origin, from memory.** Harry Markowitz's modern portfolio theory "won him the Nobel Prize in 1990, right, along with Sharpe and a few others" (20:47). He calls the theory "not that modern" (01:35).
- **He avoids the word.** A rational investor tries to raise return and lower standard deviation, but "I I hesitate to use the term risk" (26:13).
- **His verdict, in the questions.** "volatility is really not the best measure in my view of risk" (1:21:05). He grants that it is an elegant measure that lets the ideas be shown with simple mathematics (1:20:34–1:21:05).
- **Other measures he names:** "Value at risk or the half distribution or truncated distribution or simply maximum loss you can afford to take" (1:20:34). He explains none of them.
- **His example.** A line of cumulative return that goes up and never down is a record anyone would like, yet its "volatility is probably not low" (1:21:40). The drawing is not in the capture. As the captions have it, the point is that a record can vary a good deal without ever losing money (this page's reading).
- **What to care about** "is not just your volatility" (1:22:43).
- **The assumption underneath.** Modern portfolio theory "is based on one key assumption here is about Gaussian distribution" (1:22:43). A normal distribution is described by its mean and its standard deviation, but "in reality, you have you know, many other sets of distributions" (1:22:43).

### The students' assets on a chart of return against standard deviation

The chart was drawn on the board. The captions hold only what he says as he places each point.

| Asset | Where he puts it | Locator |
|---|---|---|
| Cash | "cash has no standard deviation", and a positive return | 22:26 |
| Lottery tickets, with everything staked | An expected loss close to 100%, with a small standard deviation | 22:57–23:29 |
| A fair coin flip, with everything staked | Expected return zero, standard deviation 100% | 23:29 |
| A US government bond, a five-year note or a ten-year bond | "returns better than cash with some volatility" | 24:06 |
| A venture capital fund | High up: a few very high returns, and all the money can be lost | 24:36 |
| Shares | Placed with no figure | 24:36 |
| Commodities such as gold and oil | Higher volatility, "sometimes higher returns" | 24:36 |
| Exchange-traded funds | "typically lower than single stock volatility" | 25:10 |
| Real estate, private equity, hedge funds | Placed with no figure | 25:10–25:40 |

- He strikes two points off the chart without naming them (26:44). By their place on it they are the lottery and the coin flip, neither of which has a positive expected return (this page's reading).

### The efficient frontier

- **Definition.** Combinations of the investments are pushed out to a boundary. On it no other combination has a higher return for the same standard deviation, and "for the same return you can no longer minimize your standard deviation by finding another combination" (27:16).
- Finding the frontier is what the prize-winning work was about, and he leaves the general case to the earlier lectures (27:55).
- **With cash added.** A riskless asset combined with the risky ones gives a straight line, the capital market line, and a higher frontier: more return for the same variation (39:07–39:41).
- **Being on the frontier does not settle the mix.** He asks whether the frontier is all there is to choosing weights, and "the answer is no" (46:59). A 60/40 portfolio is on it, and the question remains: "how do you compare different points?" (50:07).

### What diversification does and does not do: the two-asset cases

He reduces the theory to two assets, "Then we can really derive a lot of intuition from that." (27:55). The diagrams are not in the capture.

| Case | Result as he states it | Locator |
|---|---|---|
| Same expected return, one asset with no volatility | Every mix has the same return, so the choices lie on a flat line | 30:04–31:07 |
| Same return, same volatility, correlation zero | Half and half has the lowest variance, well below either asset alone | 31:38–33:48 |
| The same with correlation of plus one | No gain: "you end up just at this one point" | 34:19 |
| The same with correlation of minus one | Half and half reaches "basically zero variance" | 35:29 |
| Cash and one risky asset with a higher return | A straight line: the standard deviation is the risky asset's times its weight | 36:09–38:36 |
| Two risky assets with different returns and volatilities, correlation of minus one | A curve that touches zero standard deviation | 39:41–40:13 |
| The same with correlation zero | The variance "can no longer be minimized to zero", and he marks part of the curve as the efficient frontier | 40:44 |
| Three assets, same volatility, no correlation | The lowest standard deviation is one over the square root of three times that of one asset | 41:54 |

- **Diversification in his words.** "When you have less than perfectly correlated, positively correlated assets, you can actually achieve the same return but having a lower standard deviation." (33:48).
- **How much, in the equal case.** The captions lose the figure for two assets: "square root of that" (33:48). By the pattern of his result for three assets (41:54) it is one over the square root of two, about 71% of one asset's standard deviation, and for three assets about 58% (this page's arithmetic).
- **What it does not do.** With a correlation of plus one a mix gains nothing (34:19). With no correlation the variation falls and does not reach zero (40:44). It reaches zero only with a correlation of minus one (35:29).
- **The method.** The lowest-variance mix is found by taking the derivative of the variance with respect to the weight and minimising it (32:40). He leaves the algebra to the students: "I'm not going to do the math." (33:12).
- **A slip.** For two assets with different volatilities and a correlation of minus one he again says that half and half takes the variance to zero (40:13). With unequal volatilities the mix that does so weights each asset in inverse proportion to its volatility (this page's arithmetic).
- **A first answer on correlation.** For an asset with no volatility beside a risky one he first gives the correlation as zero (30:04). The captions then have "It's really undefined." (30:35), and he agrees.

### Beta, the Sharpe ratio and the Kelly formula

- **Beta.** He writes the relation between a portfolio's return and a benchmark's, and the capture has a gap where he writes it (42:56–44:20). What he says: the risk-free return is "essentially your cash return" (44:20), and alpha is what the manager produces in addition (44:20).
- **The Sharpe ratio.** "sometimes Sharpe ratio is also called risk weighted" (44:53) return, or "risk adjusted return" (45:24). He does not read out the formula. For a mix of cash and one risky asset he later gives it as "R two minus R one divide by sigma two" (1:02:15): the asset's return less the cash return, over the asset's standard deviation.
- **The Kelly formula** is for a gamble with a known chance of winning (45:24): "this basically tells you how much to size up, how much you want to bet on" (45:55).
- With a chance of winning of 100% the bet is the whole position (45:55). With a chance of zero it is the whole position on the other side (46:28). He asks what to bet at an even chance and the captions hold no answer (45:55). A straight line between his two cases gives no bet at all (this page's arithmetic). The formula was on the board and is not in the capture.
- He says it applies "when you have discrete outcome case" (46:28) and leaves it there.

### The 60/40 portfolio

- **A benchmark.** Many asset managers simply measure themselves against bonds and shares, and one famous mix is "60% in equity, 40 in bonds" (42:26). As of 2013: "people still ask you to compare performance with that combination" (42:26).
- **Where it sits.** Shares have a higher volatility than bonds and a higher expected return, so the mix lies on the part of the frontier with more return and more variation (48:27).
- **Its appeal.** "the easiest way or the passive way is just to allocate 60/40" (48:27). He says that is what people typically did before 2000 (48:27).
- **What changed the view, from memory.** After 2000 the share market peaked and bonds rallied (49:01). And "in 2008 when the equity market crashed, the bond market, the government bond, high-grade market had a huge rally" (49:34).
- Those years made people ask whether an allocation "simply by the market value" (50:07) is the best one, even though it lies on the frontier (49:34–50:07).
- **His account of 2000.** Greenspan cut interest rates before the year 2000, when people feared that computers would fail at the change of date. Nothing happened, and the market was left with plenty of cash (49:01–49:34). This is told from memory and is not checked.

### Risk parity

- **Origin, from memory.** The idea is older, but "the term was really coined in 2005, so quite recently by by a guy named Edward Chan" (50:07). The name is as the captions spell it.
- **The idea.** In place of 60/40 by market value, "why why shouldn't we consider allocating risk instead of targeting return, targeting asset amount?" (50:41). And: "risk parity really means equal risk weighting rather than equal a market exposure" (50:41).
- **What it does in practice** is "essentially to weight more on the lower volatility asset" (1:14:47).
- **For shares and bonds** equal risk comes to "somewhere around" (58:56) "25% of stocks, 75% of bonds" (59:29). He gives no volatility for either. Leaving correlation aside, those weights treat shares as about three times as volatile as bonds (this page's arithmetic).
- **The cost.** The equal-risk mix has a lower standard deviation and a lower return (51:17).
- **The remedy is leverage.** "if you leverage it up you actually have higher return higher expected return" (59:29) for the same standard deviation (59:59).
- **His claim for it.** "you essentially maximized the Sharpe ratio or risk adjusted return by achieving the risk parity portfolio" (1:01:08). He shows this on the board. The captions hold no proof and no conditions under which it is true (this page's reading).
- **What he leaves out.** "We haven't talked about the liquidity risk" (59:59). He calls it a different topic and does not return to it.
- **Where the low-volatility asset comes from.** "you look at historical data which is you conclude bonds have the lower volatility. So, you overweight bonds." (1:14:47).
- **A bad spell.** A questioner asks "why some of the risk parity portfolios did so poorly in May and June when rates started to rise" (1:14:13). His answer: the Fed's chairman Bernanke said he would taper quantitative easing (1:14:47), yields rose from a very low level, bonds were sold, and "this portfolio did poorly" (1:15:20). Neither gives a year or a figure. The course is dated to fall 2013, so the months are May and June 2013 (this page's reading).
- **His verdict.** Whether 2008 proved the approach better or those two months proved it worse, "it it really is inconclusive" (1:15:52).
- **The same weakness as every other method.** "you try to forecast volatility, forecast return, forecast correlation, all based on historical data" (1:15:52). His image: it is "like driving by looking at the the rearview mirror" (1:16:22).
- **His summary.** "risk parity appears to be another elegant way of proposing optimal strategy, but it has the same problems" (1:25:56).

### Leverage

- **Beyond 100%.** On the line from cash to a risky asset, a weight of minus one in cash and plus two in the asset means borrowing as much as one owns and buying the asset with all of it (57:18).
- **Return.** Twice the asset's return less the return on cash (57:53). He borrows at the cash rate and names no cost of borrowing (this page's reading).
- **Risk.** The standard deviation doubles: "you're two times more risky two times as risky as the asset two" (58:23).
- **Short positions.** "Whenever you go short you introduce leverage." (58:56). The balance sheet holds twice the asset and a liability of one, and "your net is still one" (58:56).
- **The Sharpe ratio is unchanged.** For the leveraged position it is the same as for the asset alone: "It doesn't change." (1:02:15). It is the slope of the line from cash through the asset (1:02:15).
- The position returns twice the asset's excess over cash with twice the standard deviation, so the ratio is the same (this page's arithmetic from 57:53 and 58:23).
- **Beta.** He asks what the beta of a 60/40 portfolio to the share market is, and whether it rises or falls as the portfolio becomes more volatile (1:03:16). He gives the result for "this special case" (1:03:48) as the portfolio's standard deviation over that of the second asset, and skips the derivation (1:03:48). The captions do not show which case he means. The result is exact for a mix of cash and one risky asset (this page's arithmetic).

### Rebalancing: his two-year example

The numbers are invented (52:21–55:39).

| | Start | After year one | After year two |
|---|---|---|---|
| Asset A alone | 100 | 200 | 100 |
| Asset B alone | 100 | 50 | 100 |
| Half in each, brought back to half and half after year one | 100 | 125 | about 156 (this page's arithmetic) |

- A doubles and then halves, B halves and then doubles, and each ends where it began (52:21–53:30).
- The mix is up 25% after the first year (54:01–54:35). Rebalancing then means selling A and buying B with the money (54:35–55:07).
- In the second year, "You return another 25% positively without the volatility." (55:07). He calls this the "so-called diversification benefit" (55:39).
- Left alone, the same mix ends at 100: A falls from 100 to 50 and B rises from 25 to 50. The whole gain comes from rebalancing between two assets that move exactly opposite to each other (this page's arithmetic).
- **A free lunch, with a doubt about the phrase.** Wanting a higher return and a lower risk at once raises the question "Is there a free lunch?" (51:17). His answer is a saying he expects the students to know: the closest thing in investing to a free lunch is diversification, and it is "not quite free" (51:17). He is unsure where the saying comes from: "Is that from Markowitz?" (51:48).

### When everyone does the same thing

- With the theory in hand he asks why managers are needed at all, since a programme could do the calculations (1:04:19).
- **The bridge.** London's Millennium Bridge was built to absorb the force of people walking in step, and its designers allowed it to move sideways (1:06:03–1:06:37). Once it began to sway, "the only way to keep a balance for you standing on the bridge is to walk in sync with other people" (1:07:08). The video is not in the capture.
- **His application.** "This is what happened in the financial market in 2008." (1:07:08).
- **The lesson.** "When everybody start to implement the same optimal strategy for your own as individual, the whole system is actually not optimized. It's actually in danger." (1:07:42).
- **The metronomes.** Set going at different moments on a plate that rests on drink cans, they fall into step, though they have no brains and follow no herd (1:07:42–1:09:20). His reading: "So they are interconnected." (1:09:53).
- **For a portfolio.** An investor who looks for one fixed best way to optimise should expect that "chances are everybody else is going to figure out the same thing" (1:10:26), and in the end "you actually get killed" (1:10:26).
- **What he does not say.** He never says in so many words that correlations rise in a crisis. His crisis cases are 2000 and 2008, and in both he has bonds rising while shares fall (49:01–49:34). The danger he describes is investors acting alike, and he gives no figure for it (this page's reading).

### Real managers and real constraints

- **Careers.** Most traders, portfolio managers and investors "are career investors" (1:16:56). Like a baseball coach judged against other teams, a manager "is also measured against the peers" (1:17:27).
- **Benchmarks.** "the safest way for them to do is to to benchmark to a index to to the herd" (1:17:27).
- **Why they stay with the crowd.** There is little reason to leave it, "because if they are wrong they get killed first. They lose their jobs." (1:17:27).
- **What follows.** "the optimal strategy for individual uh portfolio manager is really to do the same thing as other people are doing" (1:17:58).
- **Little that is new.** People go on using similar strategies partly because "It's very difficult to discover new asset classes." (1:16:22). New strategies with a better chance of winning are hard to invent as well (1:16:56).
- **Clients.** An endowment has to meet its university's yearly draw and keep the fund whole, and a pension fund has to pay when its workers retire (17:09).
- **Capital is rationed.** No trader gets all the limits or all the capital he asks for (18:10).
- **Liquidity** appears twice and is never discussed: as one of the things strategies are compared on (18:10), and as a risk of leverage that he sets aside (59:59).
- **Drawdowns.** The nearest he comes is the "maximum loss you can afford to take" (1:20:34) as a measure of risk. He gives no figure for any fall and no rule for one (this page's reading).
- **People and machines.** Students say managers add news and judgment (1:18:29). He grants that "computers are beating human humans in many different ways" (1:18:29). On whether a computer will beat people at investing he says first that it will not and then that it may: "So I don't know." (1:19:00).
- **Forecasting returns.** An audience member says the people who added most in the financial crisis used the same mathematics with expected returns that differed from the market's (1:23:17). Xia agrees that this is a large part of it: "If you can forecast expected return then that's yeah then you know the game." (1:23:50). He does not accept that it is the only thing, since two managers with the same expected return can still be told apart (1:23:50–1:24:21).
- "you will never be sure" (1:24:21). The captions do not show who says it.

### The lessons he states

- **How to learn.** Observe and collect data, build a model, then go back to the observations to check it and find the errors (05:25–06:33). He repeats this as the thing to remember (1:13:08). In economics, "unlike physics, the repeatable patterns are not so obvious" (05:59).
- **The problems are not solved.** The prizes do not mean the method can simply be programmed: it "is a dynamic situation" (1:10:59).
- **Diversification helps, within limits.** When a student offers that there is a free lunch, he answers "not so free, right?" (1:11:31) and "It's free to a certain extent" (1:11:31). Being diversified is still better than not (1:11:31).
- **Finance is not physics.** Quantitative finance "it's not mechanical. It's not like solving physics problems." (1:12:03).
- **The investor is part of the market.** "when you participate in the market, you are changing the market" (1:12:37).
- **Not game theory alone.** A game such as chess has two players and clear rules. A market has very many participants and rules that are not always clear (1:13:39–1:14:13).

### What the second lecturer adds

A man who says he taught the classical theory in this course comments twice (1:24:51–1:26:59). Xia credits that theory to a lecture by someone he calls Peter (19:15). The captions give no surname.

- **Returns are hard to estimate and volatility is not.** From a problem in simplified settings he reports that returns cannot be estimated well even with a longer history, while "you can estimate volatility much better with more data" (1:24:51).
- **So a good return forecast may be luck.** There is "an issue of perhaps luck in getting the return estimates right" (1:24:51), and expertise behind it is hard to prove (1:24:51–1:25:24).
- **Why that favours risk parity.** Those portfolios "are focusing not on return expectations" (1:25:24): they compare choices by risk alone and make the risks equal (1:25:24).
- **The Kelly criterion** deals with investing over many periods. The classical theory "covers just a single-period analysis, which is an oversimplification of investment" (1:26:26). The criterion says how to bet a bankroll best over repeated bets (1:26:26).
- **A book.** He recommends *Fortune's Formula*, with no author named (1:26:26–1:26:59). By his account it tells of a dispute between Shannon, a mathematician at MIT who argued for the Kelly criterion, and the economist Paul Samuelson (1:26:59). The exchange that follows also names Ed Thorp and calls Claude Shannon the father of information theory (1:27:30–1:28:00).

## Evidence and method

This is a classroom lecture: an exercise, a chart built on the board from the students' answers, special cases worked in outline, two videos and half an hour of discussion. It reports no study, no test and no return of any real portfolio.

- **The exercise** is a teaching device. The sheets are read out and not counted (10:46–12:23).
- **The special cases** are stated and not derived. He tells the students to check them afterwards (33:12, 40:13, 41:23).
- **The videos** of the bridge and the metronomes are analogies. He credits the first to a friend (1:07:08) and mentions a book on the second without naming it (1:09:20).
- **The account of risk parity** rests on a two-asset drawing and on two episodes told from memory, 2008 and the bond sell-off raised by a questioner (1:14:13–1:15:52).
- **The second lecturer's point** about estimating returns and volatility comes from a problem in simplified settings, which is not in the capture (1:24:51).
- **People he names:** Harry Markowitz and Sharpe (20:47), Greenspan (49:01), Edward Chan in the captions' spelling (50:07), Ren Chan of Fidelity in the captions' spelling (1:07:08), Bernanke (1:14:47), and in the closing exchange Shannon, Samuelson and Ed Thorp (1:26:59–1:28:00).

Where the figures come from:

| Figure | Basis | Locator |
|---|---|---|
| Markowitz's Nobel Prize in 1990 | memory | 20:47 |
| Earnings peak at about age 50 | his rule of thumb | 15:34 |
| Lottery and coin flip on the chart | illustration | 22:57–23:29 |
| One over the square root of three for three assets | stated result, not derived | 41:54 |
| 60/40 as the usual mix before 2000 | memory | 48:27 |
| Interest rates cut before the year 2000 | memory, not checked | 49:01–49:34 |
| Shares fell and government bonds rallied in 2008 | memory, no figures | 49:34 |
| The term risk parity coined in 2005 | memory | 50:07 |
| Assets A and B that double and halve | invented example | 52:21–55:07 |
| 25% shares and 75% bonds for equal risk | his round figure, with no inputs | 58:56–59:29 |
| Risk parity did poorly in May and June | a questioner's premise, with no year and no figure | 1:14:13 |
| A manager who makes 150% in three years | invented example | 1:24:21 |

## Limits and open questions

- **The board, the slide and the videos are not in the capture.** Missing are the chart of return against standard deviation, every two-asset diagram, the formulas for a portfolio's return and variance, for beta, for the Sharpe ratio and for the Kelly bet, and the drawing that goes with his example about volatility. These depend on them:
  - Where each asset sits on the chart. The captions hold words such as here and somewhere here (24:06–25:40).
  - The result for two equal assets with no correlation, of which only "square root of that" (33:48) survives.
  - The statement that risk parity gives the highest Sharpe ratio. The captions skip more than a minute at that point (59:59–1:01:08).
  - The Kelly formula (45:24–45:55).
- **The captions are rough.** The header calls them manual. They have maths as "mass" (05:59), the returns R1 and R2 as "all one" and "all two" (32:09), the correlation rho as "row" (34:19), weighting as "waiting" (58:56), "sharp ratio" (42:56), "thought to sway" (1:06:37) where started fits, and "smaller" (1:16:22) where smarter fits. One sentence on bond yields is garbled: "a very low high yield" (1:14:47).
- **No speaker labels.** Students' answers run into his sentences (12:53, 57:18). In the closing exchange several sentences cannot be assigned (1:23:17–1:24:21).
- **Names.** The lecturer's name comes from the uploader's description alone. Edward Chan (50:07) and Ren Chan (1:07:08) are the captions' spellings and are not checked. The second lecturer is not named.
- **His employer.** That he worked at Harvard Management in 2013 rests on one phrase (02:08).
- **Spoken, with slips.** He corrects some himself: a chance of winning of minus 100% (46:28), and 25% bonds said for 25% shares (59:29). Others stand:
  - Half and half for two assets with unequal volatilities (40:13).
  - Yes and no in one breath on whether computers will beat people at investing (1:19:00).
- **No evidence.** There is no return, volatility or correlation for any real asset, and no result for 60/40 or for risk parity over any period. The bad spell for risk parity has no year and no figure (1:14:13).
- **The claim that risk parity gives the best Sharpe ratio** is asserted for a two-asset drawing (1:01:08). The lecture does not say what has to hold for it to be true, how risk is shared out when the assets are correlated, or how the idea works with more than two assets.
- **Leverage without its costs.** He borrows at the cash rate (57:53). The interest above that rate, margin, forced sales and the liquidity risk he names (59:59) are not discussed.
- **Rebalancing on invented numbers.** The example uses two assets that move exactly opposite to each other and has no costs or taxes (52:21–55:39).
- **History from memory.** The account of interest rates before the year 2000 (49:01–49:34) and the dating of the term risk parity to 2005 (50:07) are not checked.
- **Correlations in a crisis** are not treated as such. What he offers is an analogy about investors acting alike (1:07:42).
- **Not in this lecture:** costs, taxes, index funds, holding shares of other countries, currencies, any figure for a drawdown, and how an investor's goal turns into a particular mix.
- **United States throughout.** The bond is a US government bond (24:06), the central bankers he names are Greenspan and the Fed's chairman Bernanke (49:01, 1:14:47), and apart from a person's own savings the investors he has in mind are institutions: an endowment, a pension fund, a trading desk and a hedge fund. Nothing bears on Switzerland.
- **Dated.** The lecture is from fall 2013. What he says about 60/40 as a benchmark and about risk parity is as of then.
- **A note in the capture's header** speaks of automatic captions. It is the capture tool's standard note. The method line above it says these captions are manual.

## Feeds into

- Concepts: [[asset-allocation]], [[leverage]], [[risk-parity]], [[sharpe-ratio]], [[volatility]]
- Not yet on any page: filed in the batch of 2026-12-25.
