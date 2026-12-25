# Raw capture: Using Sentiment and Momentum to Predict Stock Returns

- Original: file `el2018-29.pdf`
- Retrieved: 2026-12-25
- File: 5 pages, 169,617 bytes, SHA-256 `5c0d5bcde7064804f25261185955668edf67adb45d068d93a1336ae79fac9eea`
- Author as the file states it: Lansing, Kevin J.
- Method: text taken from the PDF with pdftotext version 24.02.0, in reading order. Figures are not captured. Tables and formulas come out as loose text.
- Citing: each page begins with a line `[p. N]`. N is the page's position in the file, counted from 1, which is not always the number printed on the page.
- Pages with little or no text: none

Everything below this line is the extracted text, unedited.

---

[p. 1]

FRBSF Economic Letter
2018-29 | December 24, 2018 | Research from the Federal Reserve Bank of San Francisco

Using Sentiment and Momentum to Predict Stock Returns
Kevin J. Lansing and Michael Tubbs
Studies that seek to forecast stock price movements often consider measures of market
sentiment or stock return momentum as predictors. Recent research shows that a
multiplicative combination of sentiment and momentum can help predict the return on the
Standard & Poor’s 500 stock index over the next month. This predictive power derives mainly
from periods when sentiment has been declining over the past year and recent return
momentum is negative—periods that coincide with an increase in investor attention to the
stock market as measured by a Google search volume index.

The idea that market sentiment or momentum may drive stock price movements has a long history. Keynes
(1936, p. 156) likened the stock market to a “beauty contest” where participants devote their efforts not to
judging the underlying concept of beauty, but instead to “anticipating what average opinion expects the
average opinion to be.” Shiller (2005) describes a simple and intuitive feedback model of stock price
movements. If prices start to rise, the success of some investors can attract public attention that fuels
enthusiasm for the market. New investors enter the market and help bid up prices. Rising prices beget
expectations of further increases to the point where “irrational exuberance” may cause prices to exceed levels
that can be justified by fundamentals. But if prices begin to sag, pessimism can take hold, causing some
investors to exit the market. Falling prices beget expectations of further decreases, and so on, until prices
finally reach a bottom. More recently, Shiller (2017) argues that investors’ optimistic or pessimistic beliefs
about the stock market are similar to fads that can spread through the popular culture like an infectious
disease.
Motivated by these ideas, this Economic Letter summarizes recent research by Lansing, LeRoy, and Ma
(2018) that examines whether measures of sentiment and stock return momentum are helpful for predicting
future stock returns. We confirm the finding that, while sentiment and momentum individually are not
helpful for predicting near-term stock returns, a multiplicative combination of the two is a robust predictor
of the percentage change, that is, the return on the Standard & Poor’s (S&P) 500 stock index over the next
month. Interestingly, the sentiment-momentum variable is positively correlated with fluctuations in Google
searches for the term “stock market,” which tend to increase sharply when stock prices and consumer
sentiment are both declining. While neither the sentiment-momentum variable nor the Google search
volume index represent a direct measure of investors’ beliefs, both appear to serve as a useful proxy for
investors’ outlook for stocks.

Sorting out correlation versus causation
Figure 1 shows the 12-month change in the University of Michigan’s consumer sentiment index together with
the 12-month percentage change in the S&P 500 stock index. Measuring how much each series changes over

[p. 2]

FRBSF Economic Letter 2018-29
a 12-month period makes it easier to see a
pattern of co-movement between the two
data series. The correlation coefficient
that measures this co-movement is
strongly positive. But since correlation is
not the same as causation, we cannot
conclude from this evidence that
movements in sentiment drive stock
returns. The reverse could be true, that
stock returns drive movements in
sentiment.

December 24, 2018
Figure 1
Stocks and sentiment relationship and Google search index
Index
110

80
60
40
20
0
-20

S&P 500
12-month % change
(left scale)

Consumer sentiment index
12-month change
(left scale)

90
70
50
30

-40
Google SVI "Stock Market"
10
To help sort out the direction of causation
-60
(right scale)
between stock returns and sentiment, it’s
-80
-10
useful to plot the current month’s value of
2003
2005
2007
2009
2011
2013
2015
2017
2019
one variable against the next month’s
Source: University of Michigan, S&P Dow Jones Indices LLC, and Google.
value of the other variable. Figure 2
shows the 12-month change in consumer
Figure 2
sentiment for a given month versus the
Sentiment alone does not predict stock returns
subsequent return on the S&P 500 stock
S&P 500 return, month t +1
index over the next month. The return is
15
given by the 1-month percentage change
10
in the S&P 500 index computed using
5
end-of-month closing values. The sample
0
period runs from February 1979 through
November 2018. The fitted regression
-5
line showing the relationship between the
-10
two variables is nearly flat, indicating that
-15
the change in consumer sentiment does
-20
not help to predict the stock return over
the next month. We find similar results if
-25
-40
-30
-20
-10
0
10
20
30
40
we use the 1-month change in consumer
12-month change in sentiment, month t
sentiment, rather than the 12-month
change, to predict the stock return over the next month. These results are consistent with the findings of
other empirical studies (Fisher and Statman 2003, Brown and Cliff 2004).

We can also consider the reverse causation by plotting the return on the S&P 500 stock index for a given
month versus the subsequent change in consumer sentiment over the next month. Although not shown, the
fitted relationship in this case is positive and statistically significant, suggesting that causation runs from
stock returns to sentiment, not vice versa.
We can also examine whether recent stock return momentum helps predict the stock return over the next
month. Momentum is measured by the 1-month change in the monthly return on the S&P 500 stock index.

2

[p. 3]

FRBSF Economic Letter 2018-29
Figure 3 shows the return momentum for
a given month versus the subsequent
return on the S&P 500 stock index over
the next month. Similar to Figure 2, the
regression line is nearly flat, indicating
that recent return momentum does not
help predict the stock return over the next
month.

Can sentiment and momentum
theories be salvaged?

December 24, 2018
Figure 3
Momentum alone does not predit stock returns
S&P 500 return, month t +1
15
10
5
0
-5
-10
-15

Taken together, the evidence in Figures 2
-20
and 3 would appear to refute theories that
-25
ascribe a causal role to sentiment or
-0.3
-0.2
-0.1
0
0.1
0.2
0.3
momentum in driving stock returns. But
Return momentum, month t
these simple scatter plots may overlook a
more complex relationship among the variables. In a recent comprehensive study of stock return
predictability, Gu, Kelly, and Xiu (2018) find that allowing for potentially complex, nonlinear interactions
among candidate predictor variables can often improve forecasting performance. Motivated by this finding,
Lansing et al. (2018) construct a predictor variable that multiplies the 12-month change in consumer
sentiment by a metric of recent stock return momentum. They find that the sentiment-momentum variable is
a robust predictor of 1-month-ahead stock returns. Specifically, the estimated regression coefficient on the
sentiment-momentum variable remains stable and statistically significant over various sample periods.
Moreover, including the sentiment-momentum variable consistently helps predict stock returns in out-ofsample forecasting tests.
Following the methodology of Lansing et al. (2018), Figure 4 plots our version of the sentiment-momentum
variable in a given month versus the subsequent return on the S&P 500 stock index over the next month. The
fitted relationship using the full sample of
Figure 4
data (red regression line) is negative and
Sentiment x momentum can predict stock returns
statistically significant, indicating that a
S&P 500 return, month t +1
multiplicative combination of sentiment
15
and momentum can indeed help to
10
predict the stock return over the next
5
month. Lansing et al. (2018) show that
this basic finding is robust to including
0
other predictor variables, namely, the
-5
S&P 500 price-dividend ratio, measures
-10
of stock return volatility, and the 12-15
month change in the federal funds rate.
These other predictor variables are
-20
included to control for changes in
-25
fundamental risk factors that could shift
-400
-300
-200
-100
0
100
200
300
400
Sentiment-momentum variable, month t
investors’ expected return from owning
3

[p. 4]

FRBSF Economic Letter 2018-29

December 24, 2018

stocks. A shift in the expected return could, in turn, influence the subsequent actual return from owning
stocks. Indeed, including the other predictor variables helps forecast the stock return over the next month,
while the estimated regression coefficient on the sentiment-momentum variable remains statistically
significant.

When are sentiment and momentum useful predictors?
In order to identify which particular interaction drives these findings, Figure 4 shows an alternative fitted
relationship (green regression line) that only uses data for periods when sentiment has been declining over
the past 12 months and return momentum is negative (plotted as yellow dots). Relative to the full sample
results, the alternative fitted relationship is more negative and exhibits a higher degree of statistical
significance. Repeating the exercise for other possible data classifications—for example, periods when
sentiment has been rising over the past 12 months and return momentum is positive—delivers fitted
relationships that are consistently negative but not statistically significant. These results tell us that the
predictive power of the sentiment-momentum variable derives mainly from periods when sentiment has
been declining and return momentum is negative, which taken together forecast a negative contribution to
the stock return over the next month.
What type of investor behavior could account for the stronger predictive power of the sentiment-momentum
variable in this one particular classification of the data? In exploring this question, Lansing et al. (2018)
show that the sentiment-momentum variable is positively correlated with monthly changes in the volume of
Google searches for the term “stock market.” This pattern suggests that the sentiment-momentum variable
may help predict stock returns because it captures shifts in investor attention to recent stock price
movements. These movements, in turn, could influence investors’ subsequent decisions to buy or sell stocks,
which could put upward or downward pressure on stock prices.
When do investors pay more attention to the stock market? To help answer this question, Figure 1 also
depicts the monthly Google Search Volume Index (SVI) for the term “stock market,” which is available
beginning in January 2004. The SVI spikes upward when stock prices and consumer sentiment are both
declining. This pattern is particularly evident during the height of the global financial crisis in October 2008
when the SVI reached its all-time high. Another example is the recent month of October 2018 when the S&P
500 stock index declined about 7%, the 12-month change in the consumer sentiment index turned negative,
and the Google SVI for “stock market” spiked upwards to its third highest level ever. Indeed, the correlation
coefficient between the SVI for “stock market” and the SVI for “stock market crash” is 0.83. Given these
patterns, it would appear that the sentiment-momentum variable helps predict episodes of below-average
stock returns because it serves as a type of investor pessimism indicator.

Conclusion
A vast literature in economics and finance has explored whether movements in stock prices can be predicted
using observable data. Measures of sentiment and stock return momentum are often included as possible
predictors. Lansing, LeRoy, and Ma (2018) find that while consumer sentiment and return momentum are
individually not helpful for predicting stock returns, a multiplicative combination of sentiment and
momentum can help predict the S&P 500 stock return over the next month. The predictive power of the
sentiment-momentum variable derives mainly from periods when sentiment has been declining over the past
4

[p. 5]

FRBSF Economic Letter 2018-29

December 24, 2018

year and recent return momentum is negative. These are periods when investors pay increased attention to
the stock market. The resulting pessimism appears to motivate many investors to sell stocks, putting further
downward pressure on stock prices, which contributes to a below-average stock return over the next month.
Kevin J. Lansing is a research advisor in the Economic Research Department of the Federal Reserve Bank
of San Francisco.
Michael Tubbs is a research associate in the Economic Research Department of the Federal Reserve Bank
of San Francisco.

References
Brown, Gregory W., and Michael T. Cliff. 2004. “Investor Sentiment and the Near-Term Stock Market.” Journal of
Empirical Finance 11(1), pp. 1–27.
Fisher, Kenneth L., and Meir Statman. 2003. “Consumer Confidence and Stock Returns.” Journal of Portfolio
Management 30(1), pp. 115–127.
Gu, Shihao, Bryan T. Kelly, and Dacheng Xiu. 2018. “Empirical Asset Pricing via Machine Learning.” University of
Chicago-Booth Research Paper 18-04. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3159577
Keynes, John M. 1936. The General Theory of Employment, Interest and Money. London: Macmillian.
Lansing, Kevin J., Stephen F. LeRoy, and Jun Ma. 2018. “Examining the Sources of Excess Return Predictability:
Stochastic Volatility or Market Inefficiency?” FRBSF Working Paper 2018-14. https://www.frbsf.org/economicresearch/publications/working-papers/2018/14/
Shiller, Robert J. 2005. Irrational Exuberance, 2nd edition. Princeton, NJ: Princeton University Press.
Shiller, Robert J. 2017. “Narrative Economics.” American Economic Review 107(4), pp. 967–1,004.
https://www.aeaweb.org/articles?id=10.1257/aer.107.4.967

Opinions expressed in FRBSF Economic Letter do not necessarily reflect the views of the management of
the Federal Reserve Bank of San Francisco or of the Board of Governors of the Federal Reserve System.
This publication is edited by Anita Todd with the assistance of Karen Barnes. Permission to reprint portions
of articles or whole articles must be obtained in writing. Please send editorial comments and requests for
reprint permission to Research.Library.sf@sf.frb.org

Recent issues of FRBSF Economic Letter are available at
https://www.frbsf.org/economic-research/publications/economic-letter/
2018-28

Neumark /
Savych

Do Opioids Slow Return to Work after Injuries?
https://www.frbsf.org/economic-research/publications/economicletter/2018/december/december/do-opioids-slow-return-to-work-after-injuries/

2018-27

Rudebusch

A Review of the Fed’s Unconventional Monetary Policy
https://www.frbsf.org/economic-research/publications/economic-letter/2018/december/reviewof -unconventional-monetary-policy/

2018-26

Shapiro

Has Inflation Sustainably Reached Target?
https://www.frbsf.org/economic-research/publications/economic-letter/2018/november/hasinflation-sustainably-reached-target/

2018-25

Hornstein /
Kudlyak /
Schweinert

The Labor Force Participation Rate Trend and Its Projections
https://www.frbsf.org/economic-research/publications/economic-letter/2018/november/uslabor-force-participation-rate-trend-projection/
