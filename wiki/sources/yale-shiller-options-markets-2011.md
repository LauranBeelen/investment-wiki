---
type: source
title: "17. Options Markets"
aliases: ["Shiller options lecture 2011"]
kind: transcript
authors: ["Robert J. Shiller"]
publisher: "YaleCourses (YouTube)"
published: 2012-04-05
url: https://www.youtube.com/watch?v=VkUEWUxI6u0
drive_id:
raw: raw/transcripts/yale-shiller-options-markets-2011-raw.md
status: ingested
tier: 3
ingested: 2026-12-17
tags: [transcript, lecture, options, derivatives, put-call-parity, black-scholes, implied-volatility, vix, volatility, behavioural-finance, housing, united-states]
created: 2026-12-17
updated: 2026-12-18
---

# 17. Options Markets

A recording, 1 hour 12 minutes long, of the seventeenth lecture in Robert J. Shiller's course *Financial Markets* (ECON 252) at Yale University. The channel YaleCourses uploaded it on 5 April 2012, and its description says the course was recorded in spring 2011. Shiller is the only speaker apart from one student's remark (26:02). He writes and draws on a board, which he erases as he goes (28:45, 42:44), and shows a newspaper clipping and two charts. The captions are manual: the channel uploaded them, and they contain corrections and clarifications in square brackets that are the captioner's and not Shiller's speech. Captions were captured on 2026-12-17 in [[yale-shiller-options-markets-2011-raw]].

**Tier 3 because:** it is an identifiable expert teaching his own university course: informed, but spoken and not reviewed as a paper is, with dates given from memory and levels read off charts that the capture does not hold. The tier covers what Shiller says. The title, the description and the chapter names are the uploader's.

**Conflicts of interest:**

- He helped create the kind of market he argues for at the end. With colleagues and the Chicago Mercantile Exchange he launched options on US home prices in 2006 (1:09:55), and he has written a paper proposing mortgages with a put option attached (1:11:00).
- He speaks of "our Chicago Mercantile Exchange meetings" (51:20). The lecture does not say what his role at the exchange is or whether it is paid.
- He cites as a classic a paper by Steven Ross, whom he calls "a friend of mine" (09:52).
- No sponsor, product or link appears in the speech or in the description. The lecture does not say whether he trades options himself. The ties he states in another document are on [[shiller-nobel-lecture-2013]].

**How to use it:** for the vocabulary of options, for put-call parity, the limits on a call's price and the no-arbitrage argument in plain words, and for what implied volatility and the VIX mean. Every date and level needs checking before it is relied on, because it is spoken from memory or read off something the capture does not hold. The lecture has no evidence on what buyers or sellers of options earn.

## Summary

Shiller defines options and then asks why they exist. His first answer is theoretical: options create prices for outcomes that no mix of shares can price, and prices are what an economy steers by. His second is behavioural: options hold people's attention, as with the options employers give their staff, and they give peace of mind, since a put works like insurance. He reads a newspaper table of option prices from April 2002 to show how a quotation works.

The middle of the lecture is about pricing. He shows what a call and a put are worth on the last day, derives put-call parity from the fact that a bought call and a written put together behave like the share less the exercise price, and gives the limits within which a call's price must lie before the last day. He then prices a call in a world with one day left and two possible share prices, by building a riskless mix of the share and the call, and stresses that the probability of the share rising never enters. The Black-Scholes formula is shown and not derived. It rests on the same no-arbitrage reasoning.

The last part turns the formula round. Given an option's market price, the formula yields the volatility the market expects, and the VIX is that figure for the S&P 500 over the next month. He shows the VIX from 1986 beside the market's actual volatility over the preceding year, points to spikes in 1987, in the Asian crisis and in the autumn of 2008, and says the chart cannot tell whether the fear was justified. A second chart of actual volatility from 1871 leads him to warn that Black-Scholes assumes normal distributions and is not always reliable, because rare extreme episodes do happen. He ends by arguing for options on home prices, a market he helped launch in 2006 and which did not take off.

## Key claims

Figures are as of the lecture (spring 2011) unless a date is given. Each is marked as read aloud from something on screen or as given from memory, here or in the table under *Evidence and method*.

### Definitions

- **Call and put.** "A call option is an option to buy something at a specified price" (00:37). That price is the exercise price or strike price, which he calls synonyms, and "a put option is the right to sell something at the specified exercise price" (01:15).
- **Exercise date.** The contract must also name an exercise date, and the right runs until then (01:15, 02:21–02:55).
- **American and European.** The words say when the right can be used: "It doesn't refer to geography" (02:55). An American option "can be exercised at any time until the exercise date" and a European one "can be exercised only on the exercise date" (03:25). The American one is at least as good for the buyer, "because you have more options" (03:25).
- **In the money and out of the money.** A call is out of the money when the share price is below the exercise price and in the money when it is above (26:34). A put is the reverse: out of the money when the share price is above the exercise price, in the money when it is below (28:45–29:16).
- **Buyer and writer.** The seller of an option is called its writer (21:44).
- **Option value.** An option gives its holder a choice, and the choice is worth something. Exercising gives it up (04:33–05:04).
- **The usual case** is an option on one share or on 100 shares, bought through a broker. His example is Microsoft. The option usually costs less than the share (05:04–05:37).
- **Old and everyday.** "Options go back thousands of years" (01:51). His example is a builder who pays a farmer now for the right to buy a corner of a field later (01:51–02:21). A home mortgage has option features: walking away when the home's price has dropped is like not exercising, and prepaying is like exercising (06:10–06:42).
- **Shares as options.** Stocks "are options in a sense, with a zero exercise price" (06:10). He says he will explain this and does not return to it in the lecture (this page's reading).

### Why options exist: the theoretical reason

- Some people see options as one more way to gamble, and "for some people that's just what it is" (07:45). He says that is not his subject: "I don't want this to come across as a lecture, on how you can gamble in the options market" (10:31–11:01).
- An economy without financial markets has no prices to steer by, which leaves the management of enterprises "kind of blind" (08:50). His example is the communist states (08:20–08:50).
- He cites Kenneth Arrow (1964) for the argument that an economy is in a sense inefficient unless there are prices for all states of nature, and Steven Ross (1976, in the *Quarterly Journal of Economics*) for showing that options "complete the state space" (09:22–10:31). In his words: "They create prices for everything that affects decision-making" (10:31). Both dates are from memory, and he leaves the technical argument out (10:31).
- **Price discovery.** A builder who asks a farmer for an option on his land learns from the answer. The option may already be sold, or other offers may have pushed the price up. "the price discovery is in there" (12:03), and in the end the options market decides where the supermarket is built (11:01–12:33).
- **A payoff nothing else gives.** On the last day an option's value is a broken straight line in the share price, while every portfolio of shares is a straight line, so "no portfolio shows you this broken straight line relation" (28:11). He gives this as Ross's reason why options price something that is priced nowhere else (28:11).

### Why options exist: the behavioural reasons

- He ties the behavioural case to "attention anomalies and salience" (13:36): people err in what they pay attention to, and salient events are the ones that are noticed and remembered (13:36–14:07). He grants that this case is the weaker one: "It's a little fuzzier about the actual benefits of options from this standpoint" (13:05).
- **Incentive options.** Employers give staff options on the company's shares. "It's not necessarily very expensive for a company to give you options to buy shares in the company" (14:38). The employee starts to watch the share price and to hope it passes the strike price, which may change motivation, morale and the sense of belonging to the company (14:07–15:11).
- **Puts as insurance.** Insuring a house is "like buying a put option on your house" (15:43). If the house burns down its price is zero, and a put would pay in the same way (15:43). Insurance gives peace of mind, and so does a put on something a person would otherwise worry about (16:17).
- **Here to stay.** "I think of them as basically inevitable" (16:17). He tells the students: "You may have people advising you not to bother with options markets. That might be right for you, in a sense" (16:49). He adds that options will always exist and so have to be understood (16:49).
- The lecture names no other behavioural motive. Regret, and any special appeal of out-of-the-money options, do not come up (this page's reading).

### Who buys, who writes and where options trade

- **Writers need not own the share.** "someone can write an option, who doesn't even own the stock" (22:15), and "that's called a naked seller of an option" (22:46).
- **A market of its own.** "Neither the buyer nor the seller ever have to trade in the stock" (22:46). A buyer can sell the option on without exercising it, and a writer can buy an option to cancel the one written (22:46). The prices of options then look like a separate market, "and this is called a derivatives market" (23:19).
- **Buyers he names:** the builder who wants land (11:31), the employee who is given options (14:07), the person who wants peace of mind (16:17), people who try to profit from gaps in put-call parity (34:35), and the home owners he hoped would buy puts (1:09:55). **Writers he names:** the farmer and "some speculator" (21:44–22:15).
- **No verdict on results.** He does not say whether buyers or writers of options have made or lost money (this page's reading).
- **Exchanges.** "The first options exchange was the Chicago Board Options Exchange, which came in in 1973" (23:19), a date from memory. Before it, options were traded through brokers and their prices were not printed in newspapers (23:55). As of 2011 options exchanges exist around the world (23:55–24:28). Futures exchanges also list options on their futures, "a derivative on a derivative" (24:28).
- **Where prices are found.** As of 2011 "newspapers don't print option prices anymore" (17:22). He says current prices could be had from an electronic trading account (17:22).

### Reading a quotation

He shows the options page of the Wall Street Journal from April 2002 and reads out the rows for AOL Time Warner (17:22–18:24). The figures are read aloud from the clipping, which is not in the capture.

| Item, April 2002 | As he reads it | Locator |
|---|---|---|
| Share price | $21.85 | 18:59 |
| Strike $20.00, expiring May 2002: call, last price | $2.55 | 19:35–20:06 |
| Same row: put, last price | $0.85 | 20:06 |
| Same row: puts traded that day | 2,000 | 20:06 |
| Strike $25.00: call | $0.45 | 21:13 |
| Strike $25.00: put | $3.60 | 21:13 |

- **Rows and columns.** Each row is one strike price and one expiry month. For calls and for puts it gives the volume and a price (18:59–20:06).
- **Volume and price.** Volume is the number of options traded on the previous day, and the price is that day's last trade (19:35–20:06). The captioner corrects his remark about morning prices to the previous day's closing prices (20:06).
- **Prices are per share.** "For $0.85, you could buy the right to sell a share of AOL Time Warner at $20.00" (20:42).
- **Expiry.** May 2002 was one month ahead (19:35). He does not say on which day of the month the options expire or how many shares one contract covers (this page's reading).
- For the $25.00 row, strike plus call minus put is 25.00 + 0.45 − 3.60 = 21.85, exactly the share price. For the $20.00 row it is 20.00 + 2.55 − 0.85 = 21.70, which is 15 cents below (this page's arithmetic; see *Put-call parity* below).

### What an option is worth on the last day

- On the exercise date American and European options are the same (25:32).
- **Call.** If the share price is below the exercise price, the call is worthless and is not exercised (25:32–26:02). Above it, the call "just equals the stock price minus the exercise price" (26:34), and so rises one for one with the share (26:02–26:34).
- **Put.** The mirror image: it is worth something when the share price is below the exercise price, and its line has a slope of minus one (28:45–29:16). He does not put the put's value into words. By the same reasoning it is the exercise price minus the share price (this page's reading).
- **Exercised whenever it pays.** A builder who no longer wants to build still buys the land if the agreed price is below the market price: "You always exercise the option, if it's in the money on the last day" (27:36).
- **One call bought and one put written.** "writing a put and shorting a put are the same thing" (29:48). The pair is worth the share price minus the exercise price at every share price. It is a straight line and can be negative (29:48–30:20).

### Put-call parity

- **On the exercise date.** "the stock price equals the call price minus put price plus exercise price" (31:26).
- **Before that date** the same holds with the exercise price replaced by its present value, plus the present value of any dividends paid before the exercise date (31:58–32:30). The dividends are added "Because the stock gets that, and the option holders don't" (32:30).
- **Why it holds.** "Because if it didn't hold, there would be an arbitrage, or profit opportunity" (33:01). He expects it to hold approximately in the newspaper table (33:01).
- **His check.** For the $25.00 row he adds strike and call and takes off the put, assuming no dividend before May: "It comes out very close to $21.85" (33:32). Here he gives the put as $3.50, against $3.60 when he first read the row (21:13, 33:32). With $3.60 the sum is exactly $21.85 and with $3.50 it is $21.95 (this page's arithmetic). He adds: "I can't do the arithmetic in my head" (34:04).
- **Why it may not hold exactly.** The prices may not have been quoted at the same moment, and there are transaction costs (34:04).
- **Its use.** A put's price follows from the call's, so the rest of the lecture prices calls only (34:35).
- He does not say that the relation is for European options. The uploader's description does, and he says later that it is enough to price European options (38:19–38:53).

### Limits on a call's price, and early exercise

- The captioner notes that this part applies to calls only and leaves dividends out (35:08).
- **Three limits before the exercise date.** "the price of a call can never be negative" (35:39). "It can never be worth less than the stock price minus the exercise price, even before the exercise date" (35:39). And "it can't be worth more than the stock price itself" (35:39).
- The price lies above the last-day line "but not too far above it" and comes closer to the line as the last day nears (36:14). The gap is option value (36:44).
- **An out-of-the-money call.** In April 2002, with the share at $21.85 and a month to go, the right to buy at $25.00 cost $0.45. It is worth something only because the share may rise above $25.00 in time, and that chance is small (36:44–37:47).
- In the same table the call with a $20.00 strike cost $2.55, which is 70 cents more than the share price less the strike (this page's arithmetic from 18:59 and 20:06).
- **Do not exercise a call early.** Exercising drops its value to the last-day line: "if you want to get your money out, sell the option. Don't exercise it early." (37:47–38:19). He calls it one of the theorems of option theory that "you usually don't want to exercise a call option early" (04:03–04:33).
- For that reason the difference between American and European options "is not as big or as important as you might think" (38:19).
- The captioner adds that the rule holds for American calls and that there are circumstances in which it is best to exercise an American put early (38:19). This is the captioner's note and not Shiller's speech.

### The model with one day and two prices

- **Set-up.** One day is left. The share, now at S, will be worth either S times u or S times d tomorrow. The call's value in each case, Cu and Cd, is known from the last-day rule (39:55–41:39).
- **The hedge.** Write one call and buy H shares, where H, the hedge ratio, is "the number of shares purchased per option sold" (42:10). H is chosen so that the position is worth the same in both cases. That makes H the difference between the two call values divided by the difference between the two share prices (43:17–44:59).
- **The price.** A position without risk must pay what a riskless investment pays: "the riskless portfolio has to earn the riskless rate" (45:30). Its cost today, grown at the interest rate, therefore equals its sure value tomorrow, and that fixes the call's price (45:30–46:35).
- **The result, as spoken.** The call is worth a weighted sum of Cu and Cd, each divided by one plus the interest rate r. The weight on Cu is (1 + r − d) / (u − d) and the weight on Cd is (u − 1 − r) / (u − d) (46:35–47:06). The two weights add up to one (this page's arithmetic). The formula was written on the board, and the capture holds only his reading of it.
- **No arbitrage.** "Arbitrage, in finance, means riskless profit opportunity" (47:36). If 6% could be earned without risk while borrowing cost 5%, people would borrow without limit to take it, so it cannot last (48:08). His image: "there are no $10 bills on the pavement" (48:40).
- **No probabilities.** "I didn't use the probability of up and the probability of down" (49:43). Intuition says an option's worth should depend on its chance of ending in the money (50:13), but "You don't need to know the probability that it's in the money to price an option" (50:45).

### The Black-Scholes formula

- He shows the formula and does not derive it, because the derivation needs stochastic calculus (39:23, 52:32–53:04).
- **Origin, from memory.** The formula was "derived in the late 70's, or maybe the early 70's" by Fisher Black (the captions' spelling), who was at MIT then as far as he recalls and later at Goldman Sachs, and by Myron Scholes (51:20). He also says: "Black and Scholes invented their equation in response to the founding of the CBOE" (58:00). He dates that founding to 1973 (23:19).
- **Inputs.** The share price, the exercise price, the time to maturity, the interest rate, and sigma, "the standard deviation of the change in the stock price" (53:39, 55:16).
- **One input cannot be read off.** Of the first four he says: "They're in the newspaper, or they're in the option contract" (55:46). Sigma is different: "There's this one hard to pin down variable" (55:46).
- **The formula as spoken.** The call price is the share price times N(d1), minus the exercise price times N(d2) discounted at the interest rate over the time to maturity, where N is the cumulative normal distribution (51:58–52:32). The expressions for d1 and d2 were on screen and were not read out, so they are not on this page.
- **What is missing from it.** The probability that the option ends in the money, as in the two-price model (51:58). He raises the objection that with sigma "probabilities are getting in through the back door" and answers that probability is still not in the formula (53:39).
- **Shape.** The formula gives the call's price as a smooth curve above the last-day line, and the curve closes onto the line as the exercise date nears (54:11–54:44).
- **Two uses.** To work out what an option should cost and so judge whether its market price is too high or too low (54:44–55:16), or, run backwards, to find sigma (55:46).
- **How well it fits.** He reports no test. His judgment is that the theory is "especially useful when things behave normally" (1:08:50), and: "Black-Scholes is not a black swan theory. It assumes normality of distributions, and so, it's not always reliable." (1:08:50). He draws this from the chart of volatility since 1871 and not from option prices.

### Implied volatility and the VIX

- **Implied volatility.** When an option's market price is known, "I can infer what the implied sigma is" (55:46). The formula cannot be solved for sigma directly, so this is done numerically (56:50).
- **Definition.** "implied volatility is the options market's opinion as to how variable the stock market will be between now and the exercise date" (56:50–57:24).
- **Reading it.** When calls are dear compared with other times, people must think sigma is high. His case is an out-of-the-money call that is valuable all the same (56:18).
- **Who computes the VIX.** The Chicago Board Options Exchange computes and publishes it, and he took the series from the exchange's website (57:24–58:00). It is calculated "based on the front month, the near options" (58:00), meaning the options closest to expiry (this page's reading).
- **What it is.** "What the VIX is, is the sigma in the Black-Scholes equation" (59:11), and "in effect, the market's expected standard deviation of stock prices" (59:11). More exactly, it is the expected standard deviation of the S&P 500 index over the next month, multiplied by the square root of 12 to put it on a yearly footing, and stated in percent a year (59:11–1:00:15).
- **Why the square root of 12.** Price changes are roughly independent from month to month, so the standard deviation of twelve months together is the square root of 12 times that of one month (59:45).
- By that rule a VIX of 20 stands for an expected standard deviation of about 5.8% over one month, and a VIX of 60 for about 17% (this page's arithmetic).
- **The description differs on one point.** The uploader's description says the VIX uses a different formula in the spirit of Black-Scholes. Shiller's speech treats the VIX as the Black-Scholes sigma and gives no other formula.

### What the VIX did in the episodes he names

The chart runs from 1986 to the time of the lecture and is not in the capture. He reads out two levels.

| Episode | What he says | Basis | Locator |
|---|---|---|---|
| 1986 | "the implied volatility in 1986 was 20%" | read from the chart | 1:00:15 |
| Crash of October 1987 | It "shot way up to 60%, unimaginably quick", perhaps the record: "I can't quite tell from here". Then: "It came right back down" | read from the chart | 1:00:15–1:00:47 |
| The crash itself | "The stock market fell over 22% in one day. Well, actually, on the S&P, it was only 20%" | memory | 1:00:15 |
| Asian financial crisis, which he places "in the mid 1990's" | A sudden spike in expected volatility in the United States. No level given | chart for the spike, memory for the date | 1:01:52–1:02:25 |
| Financial crisis | The spike "peaks in the fall of 2008", when Lehman Brothers collapsed. No level given | read from the chart | 1:02:25 |

- **1987.** Call prices rose because the market expected large moves without knowing their direction (1:00:47). "in 1987, people really panicked" (1:01:21).
- **Implied against actual.** His measure of actual volatility is the standard deviation of monthly changes over the preceding year, annualised (58:35). It looks backwards: "it's actual past volatility" (59:11). In 1987 it rose too, "but not at all as big as the options market did" (1:01:21). In the autumn of 2008 it "shot up to the highest since 1986" (1:02:58).
- **Was the options market right?** He does not say. "you can't ask easily from this chart, whether it was right or wrong" (1:02:58), and "There's no way to find out, ex post, whether they were right to be worried about that" (1:03:32). The lecture never sets implied volatility against the volatility that followed (this page's reading).
- **How far back.** He says implied volatility cannot be shown before about 1986 because the options markets were not yet developed (1:03:32–1:04:06).

### Actual volatility since 1871

- A second chart shows the same moving standard deviation for the S&P Composite index from 1871, from monthly US data. He notes that the S&P 500 proper starts in 1957 (1:04:06–1:04:40).
- Apart from the 1930s, volatility "has been remarkably stable" (1:05:11). It is about the same in the late twentieth and early twenty-first centuries as in the nineteenth (1:05:11).
- **The Great Depression.** The crash of 1929 was followed by "a full decade of tremendous stock market volatility around the world, that has never been repeated since" (1:05:41). The chart shows US data. For other countries he gives only his word (1:05:41).
- **2008.** "The recent financial crisis has the second highest volatility after the Great Depression" (1:06:11). His reading: "we had a near miss of another depression" (1:06:44).
- **1974.** The first oil crisis shows as a spike smaller than that of the financial crisis (1:06:44–1:07:16).
- **What he takes from the chart.** Markets are stable for long stretches (1:07:16). Over the students' working lives, to about 2060, volatility is "probably pretty similar" (1:07:48), with the risk that something like the 1930s happens again (1:08:18). The chart makes him think that "outliers, or fat tails, or black swan events, are the big disruptors of economic theory" (1:08:18).

### Options on homes

- "I've been trying to campaign for the expansion of our financial markets" (1:09:22–1:09:55).
- With colleagues and the Chicago Mercantile Exchange, "we launched options, in 2006, on single-family homes in the United States" (1:09:55). The hope was that people would buy puts against a fall in home prices, "but the market never took off" (1:09:55).
- He says that people's failure to protect themselves against falling home prices has since caused great suffering (1:09:55–1:10:27).
- **A government scheme.** A Home Price Protection Program proposed by President Obama sounded like a put option programme. It was in fact a plan to give mortgage originators an incentive to rework loans if home prices fell (1:10:27–1:11:00). "And nothing really happened with it" (1:11:00).
- **His proposal.** A mortgage should come with a put option on the house attached. "I've got a new paper on that" (1:11:00). He calls such ideas "kind of futuristic things at the moment" (1:11:00).
- **His closing claim.** "People don't manage risks well in the present world" (1:11:30). Wider use of options and insurance-like contracts would help them manage risks better (1:11:30).

## Evidence and method

This is a classroom lecture: definitions, one newspaper table, a diagram, a piece of algebra and two charts. It reports no study and no test.

- **The newspaper table.** One day's prices for one company in April 2002, chosen without a stated reason: "I just picked America Online" (17:54). It shows how a table is read, and one row is used to check parity (33:32).
- **The derivation.** One period, two outcomes and one riskless interest rate. Dividends are not mentioned in it. Of the assumptions behind the Black-Scholes formula he names only normal distributions (1:08:50).
- **Chart 1.** The VIX from the CBOE's website, in blue, from 1986 to the time of the lecture, against his own measure of actual volatility over the preceding year, in orange (57:24–58:35). The uploader's description gives the span as 1986 to 2010.
- **His measure of actual volatility** is described in two ways that do not quite agree: as the standard deviation "over the preceding year, of monthly changes, annualized" (58:35), and as calculated "for each day" over the preceding year (1:00:47).
- **Chart 2.** The same measure for the S&P Composite from 1871, on a monthly basis (1:04:06–1:04:40).
- **Authors he names,** without titles: Avinash Dixit (04:03), Kenneth Arrow and Steven Ross (09:22–10:31), Fisher Black and Myron Scholes (51:20) and Ito (53:04).

Where the figures come from:

| Figure | Basis | Locator |
|---|---|---|
| Arrow's paper 1964, Ross's paper 1976 | memory | 09:22–10:31 |
| The clipping's date and every AOL Time Warner price | read aloud from the clipping | 17:54–21:13 |
| AOL merged with Time Warner in 2000 and was spun off in 2010 | memory | 17:54–18:59 |
| CBOE opened in 1973 | memory | 23:19 |
| Riskless rate of 5% against a riskless 6% | invented example | 48:08 |
| Black-Scholes derived in the late or early 1970s | memory, and he is unsure | 51:20 |
| VIX at 20% in 1986 and 60% in 1987 | read aloud from the chart | 1:00:15 |
| One-day fall of 1987: over 22%, and 20% on the S&P | memory | 1:00:15 |
| Asian crisis in the mid-1990s | memory | 1:01:52 |
| VIX peak in the autumn of 2008 | read from the chart | 1:02:25 |
| S&P 500 from 1957, S&P Composite from 1871 | memory or the chart's title | 1:04:06 |
| First oil crisis, 1974 | memory or the chart's labels | 1:06:44 |
| Home price options launched in 2006 | memory, of his own project | 1:09:55 |

## Limits and open questions
- **Spoken, with slips.** Some are corrected by the captioner in brackets: put said for call (30:55, 34:35–35:08) and option price said for share price (37:16). Others stand:
  - The Black-Scholes formula is dated to the late or the early 1970s and called a response to the founding of the CBOE (51:20, 58:00). The [[options]] page holds a written source that gives a different sequence: trading on the exchange began one month before the formula was published.
  - The mathematics is first called the calculus of variations and then stochastic calculus (52:32–53:04).
  - The Asian crisis is placed in the mid-1990s with no year (1:01:52).
  - The put on the $25.00 row is $3.60 at one point and $3.50 at another (21:13, 33:32).
- **The board and the slides are not in the capture.** Missing are the payoff diagram, the parity equation as written, the two-price formula as written, the Black-Scholes formula with its terms d1 and d2, the newspaper clipping and both charts. No level of the VIX is known beyond the two he reads out, and no level of actual volatility at all.
- **The captioner's notes are not his speech.** Two of them add substance: that the limits on price apply to calls and leave out dividends (35:08), and that an American put can be worth exercising early (38:19).
- **No evidence on results.** Nothing on what buyers or writers of options have earned, and nothing on commissions, margin, contract size, the procedure for exercise, or tax.
- **Implied volatility is not tested against what followed.** The comparison is with volatility over the preceding year, and he says the chart cannot show whether the market's fear was right (1:02:58–1:03:32).
- **The VIX in outline only.** The speech equates it with the Black-Scholes sigma, and the uploader's description says it uses a different formula. The lecture does not give the exchange's calculation and does not mention futures, options or funds based on the VIX.
- **Claims with nothing behind them in the lecture:** that the volatility of the 1930s was worldwide (1:05:41), that 2008 was a near miss of another depression (1:06:44), and that volatility to 2060 will resemble the past, which is read off one chart (1:07:48–1:08:18).
- **Dividends.** Parity is stated with dividends (32:30). The limits on a call's price and the rule against early exercise are argued without them (35:08).
- **Left open.** The remark that shares are options with a zero exercise price is never explained (06:10).
- **United States throughout.** The Wall Street Journal table, the CBOE, the Chicago Mercantile Exchange, the S&P indices, mortgages a borrower can walk away from or prepay, the government scheme and the home price options are all American. Nothing bears on Switzerland.
- **Dated.** The lecture is from spring 2011 and the quotation from April 2002. What he says about where option prices are published, about the VIX and about the home options market is as of 2011.
- **Advocacy.** The last three minutes argue for contracts he helped design or proposes (1:09:22–1:11:30).
- **A note in the capture's header** speaks of automatic captions. It is the capture tool's standard note. The method line above it says these captions are manual.

## Feeds into

- Concepts: [[options]], [[volatility]]
- Analyses: [[source-suggestions-2026-12]]
- Not yet on any page: filed in the batch of 2026-12-17.
