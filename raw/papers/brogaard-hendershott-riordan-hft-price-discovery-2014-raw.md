# Raw capture: brogaard-hendershott-riordan-hft-price-discovery-2014

- Original: https://faculty.haas.berkeley.edu/hender/HFT-PD.pdf
- Retrieved: 2026-12-25
- File: 40 pages, 664,811 bytes, SHA-256 `e898559ef8d05592d232bee1cf15be52a4782eae0d59bcb12281c066d398cbfc`
- Method: text taken from the PDF with pdftotext version 24.02.0, in reading order. Figures are not captured. Tables and formulas come out as loose text.
- Citing: each page begins with a line `[p. N]`. N is the page's position in the file, counted from 1, which is not always the number printed on the page.
- Pages with little or no text: none

Everything below this line is the extracted text, unedited.

---

[p. 1]

High-Frequency Trading and Price Discovery
Jonathan Brogaard
University of Washington
Terrence Hendershott
University of California at Berkeley

We examine the role of high-frequency traders (HFTs) in price discovery and price
efficiency. Overall HFTs facilitate price efficiency by trading in the direction of permanent
price changes and in the opposite direction of transitory pricing errors, both on average
and on the highest volatility days. This is done through their liquidity demanding orders.
In contrast, HFTs’ liquidity supplying orders are adversely selected. The direction of HFTs’
trading predicts price changes over short horizons measured in seconds. The direction of
HFTs’ trading is correlated with public information, such as macro news announcements,
market-wide price movements, and limit order book imbalances. (JEL G12, G14)

Financial markets have two important functions for asset pricing: liquidity
and price discovery for incorporating information in prices (O’Hara 2003).
Historically, financial markets have relied on intermediaries to facilitate these
goals by providing immediacy to outside investors. Fully automated stock
exchanges (Jain 2005) have increased markets’ trading capacity and enabled
intermediaries to expand their use of technology. Increased automation has
reduced the role for traditional human market makers and led to the rise of
a new class of intermediary, typically referred to as high-frequency traders
(HFTs). Using transaction level data from NASDAQ that identifies the buying
and selling activity of a large group of HFTs, this paper examines the role of
HFTs in the price discovery process.
Like traditional intermediaries HFTs have short holding periods and trade
frequently. Unlike traditional intermediaries, however, HFTs are not granted
We thank Frank Hatheway and Jeff Smith at NASDAQ OMX for providing data. NASDAQ makes the data
freely available to academics who provide a project description and sign a nondisclosure agreement. For helpful
comments, we thank participants at the Fifth Erasmus Liquidity Conference, University of Notre Dame &
NASDAQ OMX Conference on Current Topics in Financial Regulation, and Workshop on High-Frequency
Trading: Financial and Regulatory Implications, as well as Álvaro Cartea, Frank de Jong, Richard Gorelick,
Charles Jones, Andrei Kirilenko, Charles Lehalle, Albert Menkveld, Adam Nunes, Roberto Pascual, Gideon Saar,
Stephen Sapp, and Cameron Smith. All errors are our own. Supplementary data can be found on The Review of
Financial Studies web site. Send correspondence to Jonathan Brogaard, Foster School of Business, University
of Washington, Box 353226, Seattle, WA 98195, USA; telephone: (206) 685-7822. E-mail: brogaard@uw.edu.
© The Author 2014. Published by Oxford University Press on behalf of The Society for Financial Studies.
All rights reserved. For Permissions, please e-mail: journals.permissions@oup.com.
doi:10.1093/rfs/hhu032
Advance Access publication May 14, 2014

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2267

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

Ryan Riordan
University of Ontario Institute of Technology

[p. 2]

The Review of Financial Studies / v 27 n 8 2014

1 Traditional intermediaries were often given special status and located on the trading floor of exchanges. The

“optional value” inherent in providing firm quotes and limit orders allows faster traders to profit from picking
off stale quotes and orders (Foucault, Roell, and Sandas 2003). This makes it difficult for liquidity suppliers to
not be located closest to the trading mechanism. HFT firms typically utilize colocated servers at exchanges and
purchase market data directly from exchanges. These services are available to other investors and their brokers,
although at nontrivial costs.
2 For examples of the media coverage, see Duhigg (2009) and the October 10, 2010 report on CBS News’ 60

Minutes. See Easley, Lopez de Prado, and O’Hara (2011, 2012) and Kirilenko et al. (2011) for analysis of order
flow and price dynamics on May 6, 2010.
3 This contrasts with traditional intermediaries. See Hasbrouck and Sofianos (1993) and Hendershott and Menkveld

(Forthcoming) for evidence on NYSE specialists being adversely selected.

2268

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2268

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

privileged access to the market unavailable to others.1 Without such privileges,
there is no clear basis for imposing the traditional obligations of market makers
(e.g., see Panayides 2007) on HFTs. These obligations are both positive and
negative. Typically, the positive obligations require intermediaries to always
stand ready to supply liquidity and the negative obligations limit intermediaries’
ability to demand liquidity. Restricting traders closest to the market from
demanding liquidity mitigates the adverse selection costs they impose by
possibly having better information about the trading process and reacting faster
to public news. The absence of these obligations allows HFTs to follow a variety
of strategies beyond traditional market making.
The substantial, largely negative media coverage of HFTs and the “flash
crash” on May 6, 2010, raised significant interest and concerns about the
fairness of markets and the role of HFTs in the stability and price efficiency
of markets.2 We show that HFTs impose adverse selection costs on other
investors.3 Informed HFTs play a beneficial role in price efficiency by
trading in the opposite direction to transitory pricing errors and in the same
direction as future efficient price moves. In addition, HFTs supply liquidity in
stressful times such as the most volatile days and around macroeconomic news
announcements.
We use a data set NASDAQ makes available to academics that identifies
a subset of HFTs. The data set includes information on whether the liquidity
demanding (marketable) order and liquidity supplying (nonmarketable) side
of each trade is from a HFT. The data set includes trading data on a stratified
sample of stocks in 2008 and 2009. Following Hendershott and Menkveld’s
(Forthcoming) approach, we use a state space model to decompose price
movements into permanent and temporary components and to relate changes in
both to HFTs and non-HFTs. The permanent component is normally interpreted
as information, and the transitory component is interpreted as pricing errors,
also referred to as transitory volatility or noise. The state space model
incorporates the interrelated concepts of price discovery (how information is
impounded into prices) and price efficiency (the informativeness of prices).
HFTs’ trade (buy or sell) in the direction of permanent price changes and in
the opposite direction of transitory pricing errors. This is done through their
liquidity demanding (marketable) orders and is true on average and on the most

[p. 3]

High-Frequency Trading and Price Discovery

2269

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2269

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

volatile days. In contrast, HFTs’ liquidity supplying (non-marketable) limit
orders are adversely selected. The informational advantage of HFTs’ liquidity
demanding orders is sufficient to overcome the bid-ask spread and trading fees
to generate positive trading revenues. For liquidity supplying limit orders the
costs associated with adverse selection are smaller than revenues from the
bid-ask spread and liquidity rebates.
In its concept release on equity market structure one of the Securities and
Exchange Commission’s SEC (2010) primary concerns was HFTs. On pages 36
and 37, the SEC expresses concern regarding short-term volatility, particularly
“excessive” short-term volatility. Such volatility could result from long-term
institutional investors’ breaking large orders into a sequence of small individual
trades that result in a substantial cumulative temporary price impact (Keim and
Madhavan 1995, 1997). Although each trade pays a narrow bid-ask spread, the
overall order faces substantial transaction costs. The temporary price impact
of large trades causes noise in prices because of price pressure arising from
liquidity demand by long-term investors. If HFTs trade against this transitory
pricing error, they can be viewed as reducing long-term investors’ trading
costs. If HFTs trade in the direction of the pricing error, they can be viewed as
increasing the costs to those investors.
HFTs trading in the direction of pricing errors could arise from risk
management, predatory trading, or attempts to manipulate prices, whereas
HFTs following various arbitrage strategies could lead to HFTs trading in the
opposite direction of pricing errors. We find that overall HFTs benefit price
efficiency suggesting that the efficiency-enhancing activities of HFTs play a
greater role. Our data represent an equilibrium outcome in the presence of
HFTs, so the counterfactual of how other market participants would behave in
the absence of HFTs is not known.
We compare the roles of HFTs and non-HFTs role in the price discovery
process. Because of the adding up constraint in market clearing, overall nonHFTs’ order flow plays the opposite role in price discovery relative to HFTs:
non-HFTs’ trade in the opposite direction of permanent price changes and
in the direction of transitory pricing errors. Non-HFTs’ liquidity demanding
and liquidity supplying trading play the same corresponding role in price
discovery as HFT’s liquidity demand and liquidity supply. HFTs’overall trading
is negatively correlated with past returns, commonly referred to as following
contrarian strategies.
The beneficial role of HFTs in price discovery is consistent with theoretical
models of informed trading, for example, Kyle (1985). In these models
informed traders trade against transitory pricing errors and trade in the direction
of permanent price changes. The adverse selection costs to other traders
are balanced against the positive externalities from greater price efficiency.
Regulation FD and insider trading laws attempt to limit certain types of
informed trading because of the knowledge of soon-to-be public information
and “unfairly” obtained information. Given that HFTs are thought to trade

[p. 4]

The Review of Financial Studies / v 27 n 8 2014

4 Biais, Foucault, and Moinas (2011) and Pagnotta and Philippon (2011) provide models in which investors and

markets compete on speed. Hasbrouck and Saar (2013) study low-latency trading—substantial activity in the
limit order book over very short horizons—on NASDAQ in 2007 and 2008 and find that increased low-latency
trading is associated with improved market quality.
5 Jovanovic and Menkveld (2011) show that one HFT is more active when market-wide news increases and this

HFT allows for a reduction in the related adverse selection costs.
6 Menkveld (2011) studies how one HFT firm improved liquidity and enabled a new market to gain market share.

Hendershott and Riordan (2013) focus on the monitoring capabilities of AT and study the relationship between
AT and liquidity supply and demand dynamics. They find that AT demand liquidity when it is cheap and supply
liquidity when it is expensive smoothing liquidity over time.
7 A number of papers use CME Group data from the Commodity Futures Trading Commission that identify trading

by different market participants. Access by non-CFTC employees was suspended over concerns about the handling of such confidential trading data: www.bloomberg.com/news/2013-03-06/academic-use-of-cftc-s-privatederivatives-data-investigated-1-.html. We omit reference to papers that are currently not publically available.

2270

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2270

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

based on market data, regulators try to ensure that all market participants have
equal opportunity in obtaining up-to-date market data. Such an objective is
consistent with the NYSE Euronext’s $5 million settlement over claimed Reg
NMS violations from market data being sent over proprietary feeds before the
information went to the public consolidated feed (SEC File No. 3-15023).
HFTs differ from other traders because of their use of technology for
processing information and trading quickly.4 Foucault, Hombert, and Rosu
(2013) use HFTs to motivate their informational structure. They model HFTs
receiving information slightly ahead of the rest of the market. Consistent with
these modeling assumptions we find that HFTs predict price changes over
horizons of less than 3 to 4 seconds. In addition, HFTs trading is related to two
sources of public information: macroeconomic news announcements (Andersen
et al. 2003) and imbalances in the limit order book (Cao, Hansch, and Wang
2009).5
HFTs are a subset of algorithmic traders (ATs). Biais and Woolley (2011)
survey research on ATs and HFTs. ATs have been shown to increase liquidity
(Hendershott, Jones, and Menkveld 2011; Boehmer, Fong, and Wu 2012) and
price efficiency through arbitrage strategies (Chaboud et al. forthcoming).6
Our results are consistent with HFTs playing a role in ATs improving price
efficiency.
One of the difficulties in empirically studying HFTs is the availability of
data identifying HFTs. Markets and regulators are the only sources of these
and HFTs and other traders often oppose releasing identifying data.7 Carrion
(2013) and Hirschey (2013) use data, similar to ours, from NASDAQ. Carrion
(2013) and Hirschey (2013) also find that HFTs can forecast short horizon
price movements. Carrion (2013) finds that HFTs are more likely to trade when
liquidity is dear and when market efficiency is higher. Carrion (2013) finds
revenue results that are similar to our overall level of revenues. However,
he finds that HFT liquidity demanding revenues are negative if one excludes
HFT-to-HFT trades and positive if one includes HFT-to-HFT trades. Excluding
HFT-to-HFT trades focuses revenue calculations on transfers between HFTs

[p. 5]

High-Frequency Trading and Price Discovery

1. Data, Institutional Details, and Descriptive Statistics
NASDAQ provides the HFT data used in this study to academics under a
nondisclosure agreement. The data are for a stratified sample of 120 randomly
selected stocks listed on NASDAQ and the NYSE. The sample contains
trading data for all dates in 2008 and 2009. The data include trades executed
against either displayed or hidden liquidity on the NASDAQ exchange, but
not trades that were executed on other markets, including those that report on
NASDAQ’s trade reporting facility. Trades are time stamped to the millisecond
and identify the liquidity demander and supplier as a high-frequency trader or
non-high-frequency trader (nHFT). Firms are categorized as HFT based on
NASDAQ’s knowledge of their customers and analysis of firms’ trading, such

2271

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2271

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

and non-HFTs. Because our goal is to examine the overall economics of HFTs
and HFTs cannot choose their counterparty, we include HFT-to-HFT trades.
Hirschey (2013) explores in detail a possible information source for liquidity
demanding HFTs: the ability to forecast non-HFTs’ liquidity demand. He
finds that liquidity demand by HFTs in one second predicts subsequent
liquidity demand by non-HFTs. Given that liquidity demand by non-HFTs
has information about subsequent returns, then such predictability provides
an explanation for how HFTs’ liquidity demand helps incorporate information
into prices. We also provide evidence on different sources of HFTs’ information
such as information in the limit order book and macroeconomic news
announcements.
Several papers use data on HFTs and specific events to draw causal
inferences. Hagströmer and Norden (2013) use data from NASDAQ-OMX
Stockholm. They find that HFTs tend to specialize in either liquidity demanding
or liquidity supplying. Using events in which share price declines result in tick
size changes, they conclude that HFTs mitigate intraday price volatility. This
finding is consistent with our result on HFTs trading against transitory volatility.
Malinova, Park, and Riordan (2012) examine a change in exchange message
fees that leads HFTs to significantly reduce their market activity. The reduction
of HFTs’ message traffic causes an increase in spreads and an increase in the
trading costs of retail and other traders.
The paper is structured as follows. Section 1 describes the data, institutional
details, and descriptive statistics. Section 2 examines the lead-lag correlation
between HFTs’ trading and returns and uses a state space model to decompose
prices into their permanent/efficient component and transitory/noise component
and examines the role of HFTs’ and non-HFTs’ trading in each component.
It also relates HFTs’ role in price discovery to HFTs’ profitability. Section 3
focuses on HFTs’ trading during high permanent volatility day. Section 4
analyzes the different sources of information used by HFTs. Section 5 discusses
the implications of our findings in general and with respect to social welfare.
Section 6 concludes.

[p. 6]

The Review of Financial Studies / v 27 n 8 2014

1. symbol,
2. date,
3. time in milliseconds,
4. shares,
5. price,
6. buy-sell indicator, and
7. type (HH, HN, NH, NN).
Symbol is the NASDAQ trading symbol for a stock. The Buy-Sell indicator
captures whether the trade was buyer or seller initiated. The type flag captures
the liquidity demanding and liquidity supplying participants in a transaction.
The type variable can take one of four values: HH, HN, NH, or NN. HH
indicates that a HFT demands liquidity and another HFT supplies liquidity in
8 Some HFT firms were consulted by NASDAQ in the decision to make data available. No HFT firm played any

role in which firms were identified as HFT and no firms that NASDAQ considers HFT are excluded. Although
these 26 firms represent a significant amount of trading activity and, according to NASDAQ, fit the characteristics
of HFT, determining the representativeness of these firms regarding total HFT activity is not possible. Hirschey
(2013) has access to more detailed data and uses the same classification approach.
9 See the Internet Appendix for a complete list of sample stocks and size categories.

2272

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2272

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

as how often a firm’s net trading in a day crosses zero, its order duration, and
its order-to-trade ratio.
One limitation of the data is that NASDAQ cannot identify all HFT. Possible
excluded HFT firms are those that also act as brokers for customers and engage
in proprietary lower-frequency trading strategies, for example, Goldman Sachs,
Morgan Stanley, and other large and integrated firms. HFTs who route their
orders through these large integrated firms cannot be clearly identified, so they
are also excluded. The 26 HFT firms in the NASDAQ data are best thought of as
independent proprietary trading firms.8 If these independent HFT firms follow
different strategies than the large integrated firms, then our results may not be
fully generalizable. Although we are unaware of any evidence of independent
HFT firms being different, the definition of HFTs themselves is subject to
debate.
The sample categorizes stocks into three market capitalization groups: large,
medium, and small. Each size group contains forty stocks. Half of the firms
in each size category are listed on NASDAQ, and the other half are listed
on NYSE. The top forty stocks are composed of 40 of the largest market
capitalization stocks, such as Apple and GE. The medium-size category consists
of stocks around the 1000th largest stock in the Russell 3000, for example, Foot
Locker, and the small-size category contains stocks around the 2000th largest
stock in the Russell 3000.9
The HFT data set is provided by NASDAQ and contains the following data
fields:

[p. 7]

High-Frequency Trading and Price Discovery

2273

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2273

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

a trade; NN is similar with both parties in the trade being nHFTs. HN trades
indicate that a HFT demands and a nHFT supplies liquidity; the reverse is true
for NH trades. The remainder of the paper denotes HFT-demanding trades as
HFT D (HH plus HN) and HFT-supplying trades as HFT S (NH plus HH). Total
HFT trading activity (HFT D +HFT S ) is labeled as HFT All . The nHFT trading
variables are defined analogously. We use this notation for HFT trading volume
(buy volume plus sell volume) and HFT order flow (net trading: buy volume
minus sell volume).
The NASDAQ HFT data set is supplemented with the National Best Bid and
Offer (NBBO) from TAQ and the NASDAQ Best Bid and Best Offer (NASDAQ
BBO) from NASDAQ. The NBBO measures the best prices prevailing across
all markets to focus on market-wide price discovery and is available for all of
2008 and 2009. The NASDAQ BBO is available for a subsample for the first
week in every quarter of 2008 and 2009 and measures the best available price
on NASDAQ. When combining the NASDAQ HFT and NBBO data sets, two
small-cap firms do not appear in TAQ at the beginning of the sample period:
Boise Inc. (BZ) and MAKO Surgical Corp. (MAKO). To maintain a balanced
panel, we drop these stocks. Although the HFT trading data and the NBBO do
not have synchronized time stamps, the HFT trading data and NASDAQ BBO
are synchronized. Market capitalization data are year end 2009 data retrieved
from Compustat. We focus on continuous trading during normal trading hours
by removing trading before 9:30 or after 16:00 and the opening and closing
crosses, which aggregate orders into an auction.
Table 1 reports the descriptive statistics overall and by market capitalization
size category. The average market capitalization of sample firms is $18.23
billion. The range across size categories is high with an average of $52.47
billion in large and $410 million in small. We report average closing prices and
daily volatility of returns. As is typical, prices are highest and return volatility
is lowest in large stocks with the reverse holding for small stocks.
We report time-weighted bid-ask spreads in dollars and as a percentage of
the prevailing quoted midpoint using the TAQ NBBO and NASDAQ BBO
data sampled at one-second frequencies. Spreads increase in both dollar and
percentage terms from large to small stocks. Percentage spreads in small stocks
are roughly eight times higher, compared with large stocks. Spreads likely
play an important role in decisions to demand or supply liquidity. However,
spreads calculated based on displayed liquidity may overestimate the effective
spreads actually paid or received due to non-displayed orders. On NASDAQ,
nondisplayed orders are not visible until executed. NASDAQ matches orders
based on price, time, and display priority rules, meaning that hidden orders lose
time priority to displayed orders at the same price.
Trading volume is highest in large stocks at $186.61 million traded per stock
day and lowest in small stocks with roughly $1.18 million traded per stock day.
Trading volume is similar in the NASDAQ BBO subsample with $205.2 million
traded in large and $1.42 million traded in small stocks. HFT D makes up 42% of

[p. 8]

The Review of Financial Studies / v 27 n 8 2014

Table 1
Descriptive statistics

Summary statistics

Units

Source

Calendar time (TAQ NBBO)

Event time (NASDAQ BBO)

Large

Large

Medium

Small

Small

1.82
30.03
9.93

0.41
17.93
24.09

52.47
57.24
2.26

1.82
30.22
9.35

0.41
17.31
24.41

0.04
14.61

0.07
38.06

0.05
9.96

0.1
34.4

0.23
85.75

6.52

1.18

205.33

7.02

1.42

3.61

0.43

172.40

4.23

0.52

2.37

0.30

85.10

2.84

0.36

1.24

0.13

87.30

1.39

0.16

9.44

1.92

238.25

9.80

2.32

4.15

0.88

120.15

4.90

1.06

5.29

1.04

118.10

4.90

1.26

This table reports descriptive statistics that are equal-weighted averages across stock days for 118 stocks traded
on NASDAQ for 2008 and 2009. Each stock is in one of three market capitalization categories: large, medium,
or small. The closing midquote price is the average bid and ask price at the close. Trading volume is the average
dollar trading volume and is also reported for HFTs and nHFTs. Columns 4–6 report values for the calendar time
(one-second) data, and Columns 7–9 report value for the event time (trade-by-trade) subsample.

trading volume in large stocks and 25% of trading volume in small stocks. HFT S
makes up 42% of trading volume in large stocks and only 11% of trading volume
in small stocks. HFT All is the average of HFT D and HFT S and demonstrates
that HFTs are responsible for roughly 42% of trading volume in large stocks
and 18% in small stocks. These numbers show that HFT is concentrated in large
liquid stocks and less so in small less liquid stocks. The reasons for this are
not obvious. One conjecture is that for risk management reasons HFTs value
the ability to exit positions quickly in calendar time, making more frequently
traded stocks more attractive. Other possibilities include trading frequency
increasing the value of faster reaction times, narrower bid-ask spreads in large
stock facilitating liquidity demanding statistical arbitrage strategies, and higher
execution risk for liquidity supplying orders in smaller stocks.
nHFTs’ total trading volume is simply the difference between twice total
trading volume and HFT trading volume. In Table 1 the overall HFT variable
measures total trading volume by summing HFT buying and selling. For the
remainder of the paper, the HFT trading variables are order flow (net trading):
buy volume minus sell volume. For market clearing, every transaction must
have both a buyer and a seller, implying for order flow that HFT All = −nHFT All .
Therefore, we do not analyze both HFT All and nHFT All . The HH and NN trades
add to zero in HFT All and nHFT All , so HFT All equals the HN order flow plus

2274

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2274

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

Market capitalization $ billion Compustat 52.47
Price
$
TAQ
56.71
Daily midquote
bps
TAQ
3.58
return volatility
0.03
Bid-ask spread
$
NASDAQ
Relative bid-ask
bps
TAQ
4.72
spread
NASDAQ trading
$ million NASDAQ 186.61
volume
HFT All trading
$ million NASDAQ 157.76
volume
HFT D trading
$ million NASDAQ 79.24
volume
HFT S trading
$ million NASDAQ 78.52
volume
All
nHFT trading
$ million NASDAQ 215.46
volume
D
nHFT trading
$ million NASDAQ 107.37
volume
nHFT S trading
$ million NASDAQ 108.09
volume

Medium

[p. 9]

High-Frequency Trading and Price Discovery

2. Trading and Returns
Correlations between HFTs’ and nHFTs’ trading and returns relate trading to
price changes at different horizons. Figures 1–3 plot the correlation between
returns and HFT and nHFT trading with returns over the prior five seconds,
contemporaneous returns, and returns over the next ten seconds.
Figure 1 shows that the correlations between HFT All and subsequent returns
are positive, die out quickly, and are essentially zero after two seconds. This is
consistent with HFT’s overall information being short lived. One-second lagged
returns are statistically significantly positively correlated with HFT All , whereas
-5- to -2-second returns are statistically significantly negatively correlated with
HFT All . Looking across all five lags, HFT All is negatively correlated with past
returns, implying HFTs overall follow contrarian strategies with respect to
past price changes. Aggregate nHFTs must therefore trade in the direction
of past price changes. This can arise from nHFTs, including investors with
large orders that are split into a series of smaller transactions over time. Such
positively autocorrelated order flow having a price impact can result in past
returns predicting future order flow for nHFTs. HFTs’ ability to anticipate
trading from order splitting is Hirschey’s focus (2013).
Figure 1 illustrates the relation between HFT All and returns, whereas
Figure 2 shows these relations for HFT D and nHFT D . HFT D is positively
correlated with contemporaneous and subsequent returns and falls to zero
three to four seconds in the future. nHFT D is more positively correlated with
10 See Menkveld (2011) for evidence on cross-market inventory management by one HFT firm and how its trading

position mean reverts quickly across markets but does so slowly in each individual market.

2275

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2275

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

NH order flow. Because of the HH and NN trades, HFT liquidity demand and
liquidity supply do not have such a simple correspondence to nHFT liquidity
demand and supply. Hence, we analyze HFT D , HFT S , nHFT D , and nHFT S ,
although we cannot study all four variables simultaneously because they are
collinear as they always sum to zero.
The SEC (2010) concept release lists a number of characteristics of HFTs.
One important characteristic is the mean reversion of their trading positions.
NASDAQ reports that their internal analysis finds evidence of mean reversion
in individual HFTs’ positions. However, the aggregation of all 26 HFT firms
on one of many market centers may not clearly exhibit mean reversion.10 See
the Internet Appendix for the results of augmented Dickey-Fuller (ADF) test
for each stock day. If HFTs’ inventory positions are close to zero overnight,
then their inventories can be measured by accumulating their buying and selling
activity in each stock from opening to each point in time. The results of the ADF
test do not suggest that the inventories aggregated across HFTs are stationary
in our data. Therefore, we use order flow rather than inventory levels in the
statistical analysis of HFT trading behavior.

[p. 10]

The Review of Financial Studies / v 27 n 8 2014

HFTtAll - Ret t - 5, t + 10
0.30
HFT All

0.20
0.15
0.10
0.05
0.00
-5

-4

-3

-2

-1

0

1

-0.05

2

3

4

5

6

7

8

9

10

Time in seconds

Figure 1
Overall correlation of HFT and returns
This figure plots an equal-weighted average of the stock-day correlations between HFT All and returns five
seconds prior to the future, contemporaneously, and up to ten seconds into the future in one-second increments.

HFTtD and nHFTtD - Ret t - 5, t + 10

0.30
HFT Demand

nHFT Demand

Correlation coefficients

0.25
0.20
0.15
0.10
0.05
0.00
-5 -4 -3 -2 -1
-0.05

0

1

2

3

4

5

6

7

8

9

10

Time in seconds

Figure 2
Correlation of returns with HFT and nHFT liquidity demand
This figure plots an equal-weighted average of the stock-day correlations between HFT D , nHFT D and returns 5
seconds prior to the future, contemporaneously, and up to ten seconds into the future in one-second increments.

contemporaneous and subsequent returns with the relation approaching 0 eight
to nine seconds in the future. These results suggest that although the direction of
liquidity demand by both HFTs and nHFTs predicts future returns, information
in HFT D is more short lived than in nHFT D .

2276

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2276

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

Correlation coefficients

0.25

[p. 11]

High-Frequency Trading and Price Discovery

HFTtS and nHFTtS - Ret t - 5, t + 10

0.05
0.00
-4

-3

-2

-1

0

1

2

3

4

5

6

7

8

9

10

-0.10
-0.15
-0.20
HFT Supply
-0.25
nHFT Supply
-0.30

Time in Seconds

Figure 3
Correlation of returns with HFT and nHFT liquidity supply
This figure plots an equal-weighted average of the correlation between HFT S , nHFT S and returns five seconds
prior to the future, contemporaneously, and up to ten seconds into the future in one-second increments.

The relation between lagged returns and HFT D is negative and significant
for lags five through two. The opposite is the case for nHFT D , where all lags are
positively and significantly correlated. Consistent with the HFT All correlations,
this suggests that on average liquidity demanding HFTs follow contrarian
strategies, whereas liquidity demanding nHFTs are trend followers. If price
changes have both a permanent and temporary component, the HFT correlations
with returns are consistent with liquidity demanding HFTs trading to correct
transitory price movements (prices overshooting). The nHFT correlations are
consistent with liquidity demanding nHFTs trading on lagged price adjustment
to information (prices undershooting).
Figure 3 graphs the correlations between returns and HFT S and nHFT S .
The correlations are similar in that they die out quickly, but they are of the
opposite sign as those for HFT D . The negative HFT S correlations with returns
are consistent with HFTs’liquidity supply being adversely selected. nHFT S also
negatively correlates with contemporaneous and subsequent returns, although
more so. HFTs’ and nHFTs’ liquidity supply correlate with lagged returns in
the opposite way, with nHFT S being negatively correlated and HFT S being
positively correlated. The nHFTs’negative correlation is consistent with nHFTs’
limit orders being stale and adversely selected due to both the contemporaneous
and lagged price impact of liquidity demand. Positive correlation between
lagged returns and HFT S suggests HFTs avoid this lagged price adjustment
to trading and possibly benefit from it. The HFT All correlations with returns
have the same sign as HFT D , suggesting that HFTs’ liquidity demanding trades
dominate HFTs’ trading relations to returns.

2277

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2277

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

Correlation Coefficients

-5
-0.05

[p. 12]

The Review of Financial Studies / v 27 n 8 2014

2.1 State space model of HFT and prices
The results of the correlation analysis suggest that liquidity demanding
and liquidity supplying trades have distinct relations with prices. To better
understand the relation between the trading variables, permanent price changes,
and transitory price changes, we estimate a state space model.11 The state
space model assumes that the price of a stock can be decomposed into a
permanent component and a transitory component (Menkveld, Koopman, and
Lucas 2007):
pi,t = mi,t +si,t ,
where pi,t is the (log) midquote at time interval t for stock i and is composed
of a permanent component mi,t and a transitory component si,t . The permanent
(efficient) component is modeled as a martingale:
mi,t = mi,t−1 +wi,t.
The permanent process characterizes information arrivals, where wi,t
represents the permanent price increments. To capture the overall impact of
HFTs and the individual impacts of HFT D , nHFT D , HFT S and nHFT S , we
formulate and estimate three models. One model incorporates HFT All ; a second
includes HFT D and nHFT D ; and a third includes HFT S and nHFT S . Following
Hendershott and Menkveld’s (Forthcoming) and Menkveld (2011), we specify
wi,t for the aggregate model as
 i,t +μi,t ,
wi,t = κiAll HFT
All

 i,t is the surprise innovation in HFT All , which is the residual of an
where HFT
autoregressive model to remove autocorrelation. For the disaggregated model
All

11 Hendershott and Menkveld (Forthcoming) provide several reasons why the state space methodology is preferable

to other approaches such as autoregressive models. First, maximum likelihood estimation is asymptotically
unbiased and efficient. Second, the model implies that the differenced series is an invertible moving average
time-series model which implies an infinite lag autoregressive model. When estimating in a vector autoregression
Hasbrouck (1991) and the following work must truncate the lag structure. Third, after estimation, the Kalman
smoother (essentially a backward recursion after a forward recursion with the Kalman filter) facilitates a series
decomposition where at any point in time the efficient price and the transitory deviation are estimated using all
observations, that is, past prices, the current price, and future prices.

2278

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2278

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

The HFT and nHFT trading variables have the same correlations with
respect to contemporaneous and subsequent returns. However, they have the
opposite correlation with lagged returns. HFTs follow contrarian strategies
with respect to past prices changes with their liquidity demanding trading.
nHFTs’s trading overall positive correlation with past returns is driven by their
liquidity demanding traded. The simple correlations provide useful information.
However, strategies positively and negative related to past returns can be
associated with permanent and transitory price movements. Therefore, a more
complex model is required to disentangle the relation between HFT and nHFT
and price discovery and efficiency.

[p. 13]

High-Frequency Trading and Price Discovery

wi,t is formulated as
D
D
D
D
wi,t = κi,HFT
HFT
i,t +κi,nHFT nHFT i,t +μi,t ,
D

si,t = φsi,t−1 +ψiAll HFT All
i,t +υi,t
and the disaggregate model as
D
D
si,t = φsi,t−1 +ψi,HFT
H F Ti,tD +ψi,nHFT
nHFT D
i,t +υi,t .

HFT All
i,t enables measurement of the aggregate role HFTs play in transitory
S
D
S
price movements. The inclusion of HFT D
i,t , HFT i,t , nHFT i,t , and nHFT i,t allow
for analysis of the role of liquidity supplying and demanding trading by both
HFTs and nHFTs, as well as relative comparisons between the two types of
traders. As is standard, the identification assumption is that conditional on the
trading variables the innovations in the permanent and transitory components
are uncorrelated: Cov(μt ,υt ) = 0. The intuition behind the identification is
that liquidity demand can lead to correlation between the innovations in the
two components of price. The inclusion of the trading variables eliminates
the correlation, allowing for decomposition of the permanent and transitory
components of price. See Chapters 8 and 9 of Hasbrouck (2006) for a detailed
discussion.
2.2 State space model estimation
To estimate the state space model for each of the 23,400 one-second time
intervals in a trading day for each stock, we use the NBBO midquote price
or the NASDAQ BBO, the HFT/nHFT liquidity demanding order flow (dollar
buying volume minus selling volume), the HFT/nHFT liquidity supplying order
flow, and overall HFT order flow (sum of liquidity demand and liquidity supply

12 The optimal lag length is chosen that minimizes the Akaike information criterion (AIC). In the Internet Appendix,

we present the results of a model estimated with lag lengths of 20 and 50 seconds.

2279

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2279

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

D

where HFT
i,t and nHFT i,t are the surprise innovations in the corresponding
variables. The surprise innovations are the residuals of a vector autoregression
of HFT and nHFT on lagged HFT and nHFT. A lag length of ten (ten seconds)
is used as determined by standard techniques.12 The same disaggregate model
is estimated for HFT and nHFT liquidity supply, resulting in three models. The
trading variables are designed to allow for measurement of informed trading
and its role in the permanent component of prices. The changes in wi,t unrelated
to trading are captured by μi,t .
The state space model assumes that the transitory component of prices
(pricing error) is stationary. To identify the transitory component of prices,
we include an autoregressive component and the raw trading variables in the
equation. We formulate si,t for the aggregate model as

[p. 14]

The Review of Financial Studies / v 27 n 8 2014

13 Out of the possible 23,400 seconds during the trading day the calendar time sample has the following daily

average of the number seconds with trading: 4,690 for large stocks, 1,003 for medium stocks, and 341 for small
stocks. The event time sample has the following daily average of the number of trades: 29,804 in large stocks,
2,587 in medium stocks, and 671 in small stocks.

2280

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2280

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

order flows). The state space model is estimated on a stock-day-by-stock-day
basis using maximum likelihood via the Kalman filter.
The NBBO sample contains 118 stocks on 510 trading days, and the
NASDAQ BBO sample contains 45 trading days. The NASDAQ BBO is market
specific, as opposed to the market-wide NBBO, and is available for less than
one-tenth of the sample period. The advantage of the NASDAQ BBO is that
it does not suffer from potential time-stamp discrepancies between the trading
data and quoted prices.
The estimation of the state space model for the NBBO is calculated in
calendar time (1-second), and the NASDAQ BBO is calculated in event time
(trade-by-trade). The NBBO estimation uses the sum of the signed order flow
recorded in a particular second, whereas the NASDAQ BBO estimation uses
each trade to estimate the model. For the NBBO sample, we require at least ten
seconds with price changes and trading. For the NASDAQ BBO, we require at
least ten trading events, for each trading variable, that result in price changes.
For example, for the aggregate (HFT All ) NASDAQ BBO model, we require
at least ten HFT All trades associated with at least ten prices changes. This
results in 503 days, for which we have adequate data, for at least one stock,
for the NBBO (calendar time), and all 45 days for the NASDAQ BBO (event
time).13 We estimate the state space model by stock and by day. The Kalman
filter, and the subsequent numerical optimization, converges fairly reliably. For
large stocks, the model converges over 99% of the time (19,932 of the 20,120
potential stock days). For medium and small stocks, the convergence rate is
98.7% and 97.4%, respectively. In most cases, the state space model fails to
converge on days when trading volume is extremely low.
The starting values for Kappa and Psi are diffuse, meaning the covariance
matrix is set arbitrarily large. We allow σ (υ) to range from zero to a maximum
of 90% of the unconditional variance for that stock on that day. We use these
stock days for the analysis in the remainder of the paper. Statistical inference
is conducted on the average stock-day estimates by calculating standard errors
controlling for contemporaneous correlation across stocks and time-series
correlation within stocks using the clustering techniques of Petersen (2009)
and Thompson (2011).
Table 2 reports the results of the HFT All state space model estimation for each
size category for the calendar-time (NBBO) and event-time (NASDAQ BBO)
samples. Overall, we see that HFT All is positively related to efficient price
changes and negatively related to pricing errors. It seems that HFTs are able to
predict both permanent price changes and transitory price changes, suggesting
a positive role in incorporating information into prices for HFTs.

[p. 15]

High-Frequency Trading and Price Discovery

Table 2
State space model of HFTAll and prices
Panel A: Permanent price component

κ All

(t-stat.)
All

σ 2 (H
FT )

All 2
))

Units

Large

Medium

Small

Large

Medium

Small

bps/$10,000

0.21
(28.83)

5.16
(30.61)

1.02
(0.31)

0.21
(4.37)

6.89
(7.16)

−16.62
(−0.62)

$10,000

3.07

0.54

0.19

0.77

0.26

0.12

bps 2

0.54
(7.76)
14.97

13.81
(8.52)
115.63

75.42
(18.77)
665.23

0.16
(1.59)
5.44

11.35
(2.13)
81.49

83.43
(3.86)
609.57

bps 2

Panel B: Transitory price component

Calendar time

Units
φ
ψ All
(t-stat.)
σ 2 (H F T All )
(ψ All ∗ σ (H F T All ))2
(t-stat.)
σ 2 (si,t )

Event time

bps/$10,000
$10000
bps 2
bps 2

Large

Event time

Medium

Small

Large

Medium

Small

0.49
0.50
−0.01
−2.08
(−3.83) (−25.30)
3.08
0.55
0.09
3.69
(4.68)
(6.53)
0.77
8.36

0.46
−2.60
(−1.45)
0.20
27.11
(8.58)
78.04

0.43
−0.04
(−0.87)
0.80
0.13
(2.10)
1.27

0.39
−5.72
(−6.13)
0.27
6.54
(4.28)
21.98

0.38
10.16
(−0.67)
0.13
40.41
(4.55)
208.75

The model is estimated for each stock each day using HFT trading variables to decompose the observable price
(log midquote) pi,t for stock i at time t into two components: the unobservable efficient price mi,t and the
transitory component si,t :
pi,t = mi,t +si,t ,
mi,t = mi,t−1 +wi,t ,
 i,t +μi,t ,
wi,t = κiAll HFT
All

All +υ .
si,t = φsi,t−1 +ψiAll H F Ti,t
i,t


HFT All
i,t is HFTs; overall order flow; HFT i,t is the surprise component of the order flow. Each stock is in one of
three market capitalization categories: large, medium, or small. Columns 3–5 report coefficients for the entire
sample at one-second frequencies using the NBBO. Columns 6–8 report coefficients for a 50-day subsample in
event time using the NASDAQ BBO. t -statistics are calculated using standard errors double clustered on stock
and day.
All

The κ and ψ coefficients are in basis points per $10,000 traded. The 0.21
large stock κ coefficient implies that $10,000 of positive surprise HFT order
flow (buy volume minus sell volume) is associated with a 0.21 basis point
increase in the efficient price. The negative ψ coefficients show that HFTs
are generally trading in the opposite direction of the pricing error. The pricing
errors are persistent with an AR(1) coefficient between 0.46 and 0.50.
Table 3 reports the results of the disaggregated model of HFTs’ and nHFTs’
liquidity demanding trades. We include both the HFT D and nHFT D trading
variables to better understand their different impacts and to provide insight
into the trading strategies employed. Consistent with the correlation results
for the liquidity demanding trading variables and subsequent returns, panel A
shows that HFT D and nHFT D are both positively correlated with the permanent
price movements. A positive κ is associated with informed trading. The more
positive κ on HFT D suggests that on a per dollar basis HFT is more informed

2281

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2281

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014


(κ All ∗ σ (H
FT
(t-stat.)
σ 2 (wi,t )

Calendar time

[p. 16]

The Review of Financial Studies / v 27 n 8 2014

Table 3
State space model of liquidity demand, HFTD and nHFTD , and prices
Panel A: Permanent price component
Units
D
κH
FT

Large

Medium

0.55∗

9.26∗

(35.21)
0.34
(31.26)
3.02

(39.03)
6.21
(39.83)
0.52

$10,000
bps 2

3.95
1.80
(23.06)

bps 2

1.83
(3.24)
16.61

bps/$10,000
bps/$10,000
$10,000
D

D
2

(κH
F T ∗ σ (HFT ))
(t-stat.)
D
D 2
(κnH
F T ∗ σ (nHFT ))
(t-stat.)
σ 2 (wi,t )

bps 2

Panel B: Transitory price component
Units
φ
D
ψH
FT
(t-stat.)
D
ψnH F T
(t-stat.)
σ 2 (H F T D )
σ 2 (nH F T D )
D
D 2
(κH
F T ∗ σ (HFT ))
(t-stat.)
D
D 2
(κnH
F T ∗ σ (nH F T ))
(t-stat.)
σ 2 (si,t )

bps/$10,000
bps/$10,000
$10,000
$10,000
bps 2
bps 2
bps 2

Event time
Small

Large

Medium

Small

43.51
(3.11)
41.20
(18.36)
0.17

0.22∗

11.91∗

(7.07)
0.11
(6.02)
0.68

(11.24)
6.69
(13.86)
0.23

69.59∗
(10.77)
40.78
(13.66)
0.11

0.72
13.15
(23.39)

0.33
57.65
(18.49)

0.98
0.15
(2.48)

0.36
8.14
(5.82)

0.22
50.41
(8.24)

15.40
(10.42)
122.28

113.00
(18.33)
701.03

0.15
(1.75)
5.61

13.03
(2.25)
92.14

77.23
(5.41)
563.64

Calendar time
Large
0.59
−0.05∗
(−12.30)
−0.03
(−9.84)
3.05
4.03
0.20
(7.93)
0.22
(4.81)
1.03

Medium

Event time
Small

0.54
0.45
−3.40∗ −76.17
(−33.25) (−1.18)
−2.11 −14.04
(−34.85) (−28.19)
0.54
0.18
0.75
0.36
2.80
16.95
(16.09) (19.22)
4.42
31.55
(4.15) (15.79)
10.01
94.14

Large

Medium

0.36
−0.62∗
(−9.59)
−0.41
(−12.07)
0.73
1.02
0.31
(4.61)
0.26
(4.12)
1.62

0.37
0.36
−15.30∗ −77.53∗
(−13.27) (−12.70)
−9.51 −54.81
(−17.47) (−15.37)
0.25
0.12
0.39
0.24
11.53
50.29
(7.28)
(9.76)
15.58
108.47
(3.73) (10.98)
32.19
237.19

Small

The model is estimated for each stock and each day using HFT trading variables to decompose the observable
price (log midquote) pi,t for stock i at time t (in 1 second increments) into two components: the unobservable
efficient price mi,t and the transitory componentsi,t :
pi,t = mi,t +si,t ,
mi,t = mi,t−1 +wi,t ,
D

D

D
D


wi,t = κi,H
F T HFT i,t +κi,nH F T nHFT i,t +μi,t ,
D
D
D
D
si,t = φsi,t−1 +ψi,H
F T H F Ti,t +ψi,nH F T nH F Ti,t +υi,t .
D

D
D

HFT D
i,t and nH F Ti,t are HFTs’ and nHFTs’ liquidity demanding order flow; H F T i,t and nHFT i,t are the surprise
components of those order flows. Each stock is in one of three market capitalization categories: large, medium,
or small. Columns 3–5 report coefficients for the entire sample at one-second frequencies using the NBBO.
Columns 6–8 report coefficients for a 50-day subsample in event time using the NASDAQ BBO. t -statistics are
calculated using standard errors double clustered on stock and day. * denotes significance at the 1% level on the
D
D
D
D
difference between κH
F T −κnH F T and ψH F T −ψnH F T .

when they trade. When both HFT and nHFT variables are included, we use an
asterisk to denote where the coefficients are statistically significantly different
from each other at the 1% level. In Table 3 this is true for large and medium
stocks in the NBBO sample and for all market capitalization groups in the
NASDAQ BBO sample.

2282

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2282

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

(t-stat.)
D
κnH
FT
(t-stat.)
2
 D)
σ (HFT
 D)
σ 2 (nHFT

Calendar time

[p. 17]

High-Frequency Trading and Price Discovery

2283

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2283

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

Panel B of Table 3 reports results for the transitory price component and finds
that HFT D and nHFT D are both negatively correlated with transitory price
movements. This negative correlation arises from liquidity demanders trading
to reduce transitory pricing errors. The transitory component captures noise in
the observed midquote price process and in longer-lived private information,
which is not yet incorporated into the price. Whereas the corresponding
coefficients for HFTs and nHFTs have the same sign, the HFT coefficients are
larger in magnitude, consistent with HFTs’ liquidity demand playing a larger
role in improving price efficiency and imposing adverse selection.
The natural way to separate which effect dominates is to examine how trading
is related to past price changes. Lagged adjustment to informed trading is
associated with momentum trading while trading against overshooting in prices
is associated with contrarian trading. Therefore, HFTs’ liquidity demanding
trades are characterized as informed about future prices due to predicting
both the elimination of transitory pricing errors and the incorporation of new
information. This type of trading is typically associated with both getting more
information into prices and reducing the noise in the price process. nHFTs’
liquidity demanding trades are characterized as informed about future prices
due to the incorporation of information both immediately and with a lag.
Table 4 reports the results of the state space model estimation on HFTs’
and nHFTs’ liquidity supplying trades. Panel A shows that HFTs’ and nHFTs’
liquidity supplying trades are adversely selected as they are negatively
correlated with changes in the permanent price component. This finding follows
from κ HFT and κ nHFT being negative in each size category. The negative
coefficients show that HFT and nHFT passive trading occurs in the direction
opposite to permanent price movements. This relation exists in models of
uninformed liquidity supply in which suppliers earn the spread but lose to
informed traders.
Panel B of Table 4 show that both HFT and nHFT liquidity supplying trades
are positively associated with transitory price movements. This follows from
the positive coefficient on ψ HFT and ψ nHFT . HFT S is more positively associated
with transitory price movements than is nHFT S . The opposite ordering holds
for HFT D and nHFT D . The overall state space model shows that HFT All is
negatively related to transitory price movements.
Table 2–4 characterize the role of HFTs and nHFTs in the permanent and
transitory components of the price process. It is important to interpret these
relations in the context of economic models and in the context of the HFT
strategies outlined by the SEC (2010). Kyle-style (1985) models of informed
trading have informed traders trading to move prices in the direction of the
fundamental value. In the state space model, this results in a positive κ and
a negative ψ. These match the estimates for liquidity demand by both HFTs
and nHFTs. In this way, HFTs’ liquidity demanding strategies are consistent
with the SEC’s (2010) arbitrage and directional strategies, which are types of
informed trading.

[p. 18]

The Review of Financial Studies / v 27 n 8 2014

Table 4
State space model of liquidity supply, HFTS and nHFTS , and prices
Panel A: Permanent price component

S
κH
FT

Units

Large

Medium

Small

Large

Medium

Small

bps/$10,000

−0.55∗

−10.71∗ −100.42∗

−0.06∗

−11.09∗

(−31.03)
−0.43
(−32.61)
2.31

(−22.16) (−6.97)
−6.82
−42.28
(−39.66) (−29.93)
0.26
0.08

(−1.10)
−0.18
(−4.12)
0.53

(−6.84)
−7.30
(−7.64)
0.14

−55.42∗
(−1.10)
−49.08
(−5.50)
0.07

bps/$10,000
$10,000
S

S
2

(κH
F T ∗ σ (HFT ))
(t-stat.)
S
S 2
(κnH
F T ∗ σ (nHFT ))
(t-stat.)
σ 2 (wi,t )

$10,000
bps 2

4.04
0.96
(23.93)

0.86
6.94
(9.62)

0.37
47.24
(22.85)

1.07
0.23
(1.44)

0.41
5.11
(3.75)

0.23
48.99
(3.19)

bps 2

3.73
(2.78)
17.78

21.61
(13.30)
121.49

111.80
(22.45)
693.95

0.15
(3.29)
5.59

14.51
(3.13)
86.87

101.06
(5.12)
613.56

bps 2

Panel B: Transitory price component
Units
φ
S
ψH
FT
(t-stat.)
S
ψnH F T
(t-stat.)
σ 2 (H F T S )
σ 2 (nH F T S )
S
S 2
(κH
F T ∗ σ (HFT ))
(t-stat.)
S
S 2
(κnH
F T ∗ σ (nH F T ))
(t-stat.)
σ 2 (si,t )

Event time

bps/$10,000
bps/$10,000
$10,000
$10,000
bps 2
bps 2
bps 2

Calendar time

Event time

Large

Medium

Small

Large

Medium

Small

0.56
0.08∗
(14.86)
0.03
(10.27)
2.32
4.14
0.14
(10.42)
0.31
(9.08)
0.96

0.54
3.94∗
(33.80)
2.33
(34.15)
0.26
0.89
2.01
(6.01)
4.76
(8.76)
9.69

0.45
29.18∗
(13.41)
13.32
(24.92)
0.09
0.40
19.71
(12.45)
32.49
(15.45)
90.07

0.38
0.92∗
(5.98)
0.37
(5.28)
0.56
1.13
0.34
(3.09)
0.30
(3.10)
1.55

0.39
18.27∗
(7.58)
9.70
(8.24)
0.14
0.44
5.69
(4.36)
19.03
(4.63)
32.90

0.36
140.51∗
(3.89)
63.86
(6.78)
0.07
0.25
45.21
(4.17)
134.12
(6.13)
262.08

The model is estimated for each stock each day using HFT trading variables to decompose the observable price
(log midquote) pi,t for stock i at time t (in one-second increments) into two components: the unobservable
efficient price mi,t and the transitory component si,t :
pi,t = mi,t +si,t ,
mi,t = mi,t−1 +wi,t ,
S

S

S
S


wi,t = κi,H
F T HFT i,t +κi,nH F T nHFT i,t +μi,t ,
S
S
S
S
si,t = φsi,t−1 +ψi,H
F T H F Ti,t +ψi nH F Ti,t +υi,t .
S

S are HFTs’ and nHFTs’ liquidity demanding order flow; HFT
 Si,t and nHFT
 i,t are the surprise
HFT Si,t and nH F Ti,t
components of those order flows. Each stock is in one of three market capitalization categories: large, medium,
or small. Columns 3–5 report coefficients for the entire sample at one-second frequencies using the NBBO.
Columns 6–8 report coefficients for a 50-day subsample in event time using the NASDAQ BBO. t -statistics are
calculated using standard errors double clustered on stock and day. * denotes significance at the 1% level on the
S
S
S
S
difference between κH
F T −κnH F T and ψH F T −ψnH F T .

Hirschey (2013) provides evidence consistent with part of HFTs’ ability to
predict future returns stemming from HFTs’ ability to anticipate future nHFT
 D variable used in the state space model’s efficient
liquidity demand. The HFT
price estimate is the unexpected HFT liquidity demand based on past HFTs’ and
nHFTs’ liquidity demand. This implies that HFTs’ liquidity demand contains

2284

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2284

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

(t-stat.)
S
κnH
FT
(t-stat.)
2
 S)
σ (HFT
S)
σ 2 (nHFT

Calendar time

[p. 19]

High-Frequency Trading and Price Discovery

14 See Madhavan and Sofianos (1998) for an analysis of trading and risk management strategies by designated

market makers on the New York Stock Exchange (specialists).

2285

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2285

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

information about the efficient price above and beyond anticipating future
nHFTs’ liquidity demand.
Although not based on an economic model, the SEC’s (2010) momentum
ignition strategies would presumably stem from liquidity demanding trading
causing transitory price effects. The liquidity traders in informed trading models
are also positively correlated with transitory price effects. We find no evidence
that on average HFTs’ liquidity demand or HFTs’ overall trading is associated
with such pricing errors. This does not establish that HFTs never follow any
sort of manipulative strategies, but the model’s estimates are inconsistent with
this being their predominant role in price discovery.
In informed trading models, liquidity is typically supplied by risk-neutral
market makers. These are adversely selected by the informed trades and
consequently should have a negative κ and a positive ψ. These match the
estimates for liquidity supply by both HFT and nHFT. This is consistent
with HFTs’ liquidity supplying trades containing market-making strategies
discussed by the SEC (2010).
The SEC concept release provides little discussion of risk management that
is essential to short-horizon trading strategies. Risk management typically
involves paying transaction costs to reduce unwanted positions. The costs
are directly observable for liquidity demanding trades in terms of the bid-ask
spread and any transitory price impact. For liquidity supplying limit orders, risk
management involves adjusting quotes upward or downward to increase the
arrival rate of buyers or sellers, for example, lowering the price on a limit order
to sell when a firm has a long position (seeAmihud and Mendelson 1980; Ho and
Stoll 1981).14 HFTs applying price pressure, either by demanding or supplying
liquidity, to reduce risk would result in HFTs’ order flow being positively
associated with transitory pricing errors. Therefore, the positive ψ for HFTs’
liquidity supply is consistent with risk management. The fact that coefficients
on HFTs’ liquidity supplying trades have more negative κ and more positive
ψ than the corresponding coefficients for nHFTs’ liquidity supplying trades
is consistent with market-making-type strategies being a larger component
of HFTs’ order flow than for nHFTs. The ordering of these HFT and nHFT
coefficients is also consistent with HFTs being worse than nHFTs at protecting
themselves from adverse selection when supplying liquidity (inconsistent
with Jovanovic and Menkveld’s 2011 model). We view the risk management
explanation as more plausible, but data on individual HFTs’ inventory position
are needed to be certain.
Hirshleifer, Subrahmanyam, and Titman (1994) provide a two-trading period
model in which some risk-averse traders receive information before others. In
the first period, the early-informed trades buy or sell based on their information.
In the second period, the early-informed traders consciously allow themselves

[p. 20]

The Review of Financial Studies / v 27 n 8 2014

2286

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2286

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

to be adversely selected by the later-informed traders because the benefits of risk
reduction exceed the adverse selection costs. Hirshleifer, Subrahmanyam, and
Titman (1994) refer to this as profit taking. The model integrates an interesting
informational structural together with risk management. Our findings are
consistent with a component of HFTs’ liquidity demand and liquidity supply
being part of an integrated strategy by which the HFTs demand liquidity when
initially informed and subsequently supply liquidity when profit taking. The
profit-taking behavior is similar to risk management in the above models of
market making in which the market maker is risk averse.
Foucault, Hombert, and Rosu (2013) also model some agents, which they
refer to as news traders, receiving information before the news is revealed to the
market as a whole. In their model, the news traders are risk neutral, so there is no
risk management or profit taking. Foucault, Hombert, and Rosu (2013) derive
the role of news trading in the permanent and temporary price components. As
is standard in informed trading models, news traders’ order flow is positively
correlated with innovations in the efficient price and negatively correlated with
the transitory pricing error. However, the negative relation of news trading with
pricing errors is solely due to lagged price adjustment to information.
Models of informed trading, including those by Hirshleifer, Subrahmanyam,
and Titman (1994) and Foucault, Hombert, and Rosu (2013), typically show
zero correlation between past trading and returns. With risk-neutral competitive
market makers, prices follow a martingale, and all information revealed in
trading is immediately impounded into prices. The correlations between past
returns and order flow in Figures 1–3 are inconsistent with this prediction.
In dynamic risk-averse market-making models (e.g., Nagel 2012), the
midquote price process contains a transitory component in which prices
overshoot because of the market maker’s risk management. For example, when
the market maker has a long position, prices are too low to induce other investors
to be more likely to buy than to sell. This leads to prices mean reverting
as the market maker’s inventory position mean reverts. The pricing error is
often referred to as price pressure. Amihud and Mendelson (1980) obtain a
similar result due to position limits instead of risk aversion. Price pressures
also arise conditional on liquidity traders’ actions in models with risk-neutral
market makers (see Colliard 2013 for an example with discussion of HFTs).
Our findings for HFTs overall and HFTs’ liquidity demand show a contrarian
strategy that is negatively correlated with pricing errors. A natural interpretation
is that there are times when prices deviate from their fundamental value due
to price pressure and some HFTs demand liquidity to help push prices back to
their efficient levels. This reduces the distance between quoted prices and the
efficient/permanent price of a stock.
Overall and liquidity demanding HFTs are associated with more information
being incorporated into prices and smaller pricing errors. It is unclear whether or
not the liquidity demanding HFTs know which role any individual trade plays.
HFTs’ strategies typically focus on identifying predictability, something we

[p. 21]

High-Frequency Trading and Price Discovery

focus on in later sections. Whether that predictability arises from the permanent
or transitory component of prices is less important to HFTs.15

π̄

∗HFT,D

=

N

n

D
−(HFT D
n )+INV _HFT N ∗PT ,

15 In untabulated results we repeat the analysis in Tables 3, 4, 8, and 9 with only HN and NH trades for the large

stocks. The coefficients are of similar magnitude across types of counterparty.
16 It is difficult to ensure that every fee and rebate change was identified in the archive. However, discrepancies are

likely small and on the order of 0.5 to 1 cent per 100 shares traded.

2287

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2287

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

2.3 HFT revenues
The state space model characterizes the role of HFTs in the price process.
HFT D gain by trading in the direction of permanent price changes and against
transitory pricing errors. HFT S lose due to adverse selection and trading in
the direction of pricing errors. Because the state space model is estimated
using midquote prices, these possible gains and losses are before taking into
account trading fees and the bid-ask spread. Liquidity suppliers earn the spread
that liquidity demanders pay. In addition, NASDAQ pays liquidity rebates to
liquidity suppliers and charges fees to liquidity demanding trades.
Using the stock-day panel from the state space model, we analyze revenues
of overall, liquidity demanding, and liquidity supplying HFTs. Given that HFTs
engage in short-term speculation, it must be profitable or it should not exist. We
observe neither all of HFTs’trading nor all their costs, for example, investments
in technology, data and collocation fees, salaries, or clearing fees. Hence, we
focus on HFT trading revenues incorporating NASDAQ trading maker/taker
fees and rebates.
We assume that HFTs are in the highest volume categories for liquidity
demand and supply. NASDAQ fees and rebates are taken from the NASDAQ
Equity Trader Archive on NasdaqTrader.com. For 2008 and 2009, we identify
six fee and rebate changes affecting the top volume bracket.16 Fees for liquidity
demanding trades range from $0.0025 to $0.00295 per share and rebates for
passive trades from $0.0025 to $0.0028 per share. For comparability, we use
the same fee schedule for nHFTs. Given that most nHFTs have lower trading
volume, they pay higher fees and earn lower rebates, making our estimates for
nHFTs’ revenues an upper bound.
We estimate HFT revenues following Sofianos (1995) and Menkveld (2011).
Both analyze primarily liquidity supply trading. We decompose total trading
revenue into two components: revenue attributable to HFT D and nHFT D
trading activity and revenue associated with HFT S and nHFT S trading activity.
We assume that for each stock and each day in our sample, HFTs and nHFTs start
and end the day without inventories. HFT D trading revenue for an individual
stock for one day is calculated as (each of the N transactions within each stock
day is subscripted by n)

[p. 22]

The Review of Financial Studies / v 27 n 8 2014

where INV _HFT D
N is the daily closing inventory in shares, and PT is the closing
quote midpoint. The first term captures cash flows throughout the day, and the
second term values the terminal inventory at the closing midquote.17 nHFT D
revenues are calculated in the same manner. π̄ ∗S,HFT is calculated analogously,
π̄

∗HFT ,S

=

N

n

−(HFT Sn )+INV _HFT SN ∗PT .

Trading revenues without fees are zero sum in the aggregate, so in that case
π̄ ∗nHFT ,All = −π̄ ∗HFT ,All .
Table 5 presents the stock-day average revenue results overall and for
liquidity demanding and supplying trading with and without NASDAQ fees.
Panel A provides the average revenue per stock day across size categories for
overall HFTs and nHFTs.
HFT All is profitable overall and more profitable after NASDAQ fees, and
rebates are taken into account. nHFT All is unprofitable overall. HFTs are net
receivers of NASDAQ fees in large stocks and net payers in small stocks. The
reverse is true for nHFTs. In most size categories, HFT and nHFT total trading
revenues differ substantially. HFTs earn over 200 times more in large stocks
than in small stocks. For one HFT firm, Menkveld (2011) also finds significantly
higher revenues in larger stocks.
Panel B shows that both HFT D and nHFT D have positive revenues in each
size category before NASDAQ fees and rebates. After NASDAQ fees and
rebates, only HFTs continue to have positive trading revenues. HFTs’ liquidity
demanding trading’s informational advantage is sufficient to overcome the
bid-ask spread and fees. Because the revenue estimates are fairly noisy, the
differences between HFTs’ and nHFTs’ revenues are generally statistically
insignificant. Panel C reports trading revenues for HFTs’ and nHFTs’ liquidity

17 Because we do not observe HFTs’ trading across all markets and HFTs likely use both liquidity demanding

and liquidity supplying orders in the same strategy, the end-of-day inventory could be an important factor in
revenues. For large stocks the end-of-day inventories are roughly five to seven percent of trading volume. For
smaller stocks the end-of-day inventories are closer to 30% of volume. For robustness we calculate but do not
report, profitability using a number of alternative prices for valuing closing inventory: the volume-weighted
average price, time-weighted average price, and average of open and close prices. All of these prices yielded
similar results. If HFTs’ revenues are different on NASDAQ versus other trading venues then our calculations
are only valid for their NASDAQ trading. Carrion (2013) uses a benchmark price for the imbalance based on
HFTs’ trades. This primarily impacts the breakdown of revenues between supplying and demanding trades. Our
methodology of using a posttrade benchmark is consistent with standard trading cost measures, such as realized
spread. This ex post benchmark incorporates the price dynamics associated with a trade. Carrion’s approach of
using transaction prices of HFTs both before and after the relevant transaction is appropriate when the missing
trades are randomly selected. The benchmark price is not important for overall revenue calculations but does
impact the revenue decomposition between liquidity demand and liquidity supply.

2288

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2288

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

nHFT liquidity supplying revenues are calculated in the same manner, with
nHFT variables replacing the HFT variables. Total HFTs’ revenue, π̄ ∗HFT ,All ,
is
π̄ ∗HFT ,All = π̄ ∗HFT ,D + π̄ ∗HFT ,S .

[p. 23]

High-Frequency Trading and Price Discovery

Table 5
HFT revenues
Panel A: All

HFT All
(t-stat.)
nHFT All
(t-stat.)
HFT All −nHFT All
(t-stat.)

Trading revenues
Large

Medium

Small

Large

Medium

Small

$5,642.27
(3.99)
−$5,642.27
(3.99)
$11,284.53
(3.99)

$272.80
(3.07)
−$272.80
(3.07)
$545.60
(3.07)

$55.23
(2.18)
−$55.23
(2.18)
$110.46
(2.18)

$6,651.03
(4.68)
−$7,624.71
(−5.35)
$14,275.74
(5.02)

$173.77
(1.96)
−$234.45
(−2.64)
$408.22
(2.30)

$29.86
(1.18)
−$44.96
(−1.78)
$74.82
(1.48)

Trading revenues
Large

Medium

Small

Large

Medium

Small

$7,467.26
(6.71)
$4,393.94
(1.16)
$3,073.32
(0.88)

$377.37
(4.54)
$379.56
(1.75)
−$2.19
(−0.01)

$64.43
(3.23)
$230.26
(2.66)
−$165.83
(−2.07)

$1,990.85
(1.80)
−$4,247.97
(−1.12)
$6,238.82
(1.79)

$75.05
(0.91)
−$198.02
(−0.91)
$273.07
(1.39)

$15.63
(0.78)
$60.21
(0.70)
−$44.58
(−0.56)

Panel C: Supply

HFT S

(t-stat.)
nHFT S
(t-stat.)
HFT S −nH F T S
(t-stat.)

Trading revenues net of fees

Trading revenues

Trading revenues net of fees

Large

Medium

Small

Large

Medium

Small

−$1,824.99
(−1.99)
−$10,036.21
(−2.26)
$8,211.21
(1.75)

−$104.57
(−1.78)
−$652.35
(−2.75)
$547.79
(2.45)

−$9.21
(−0.52)
−$285.49
(−3.11)
$276.28
(3.08)

$4,660.18
(5.01)
−$3,376.74
(−0.76)
$8,036.92
(1.71)

$98.72
(1.68)
−$36.43
(−0.15)
$135.15
(0.60)

$14.23
(0.82)
−$105.17
(−1.15)
$119.40
(1.34)

This table presents results on HFTs’ trading revenue with and without NASDAQ trading fees and rebates.
Revenues are calculated for all, liquidity demand, and liquidity supplying HFT and nHFT: HFT All ,
HFT D ,H F T S , nHFT All , nHFT D , and nHFT S . Each stock is in one of three market capitalization categories:
large, medium, or small. Columns 2–4 for all panels report results per stock day, and Columns 5–7 report per
stock and day net of fees. t -statistics are calculated using standard errors double clustered on stock and day.

supplying trades. Before NASDAQ rebates, both are negative consistent with
liquidity suppliers being adversely selected. After the inclusion of NASDAQ
rebates, HFTs’ liquidity supply revenues become statistically significantly
positive in large stocks, and nHFTs’ revenues remain negative.18
Another concern highlighted by the SEC (2010) is HFTs supply liquidity
to earn fee rebates. Our revenue results are consistent with this. However, if
liquidity supply is competitive, then liquidity rebates should be incorporated
in the endogenously determined spread (Colliard and Foucault 2012). Our
revenue results also show that HFTs’ liquidity supplying revenues are negative
without fee rebates, consistent with some of the rebates being passed on to
liquidity demanders in the form of tighter spreads. If some of HFTs’ liquidity
supply is Hirshleifer, Subrahmanyam, and Titman-style profit taking as part

18 Using a different benchmark price for HFTs’ end of day order flow imbalance Carrion (2013) finds that HFTs’

liquidity supplying trades have positive revenues before the inclusion of NASDAQ’s liquidity rebates.

2289

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2289

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

Panel B: Demand

HFT D
(t-stat.)
nHFT D
(t-stat.)
HFT D −nH F T D
(t-stat.)

Trading revenues net of fees

[p. 24]

The Review of Financial Studies / v 27 n 8 2014

3. State Space Model on High Permanent Volatility Days
The SEC (2010, 48) and others express concern about market performance
during times of stress. To better understand HFTs’ and nHFTs’ relative roles
19 The financial information for Knight Trading and Getco can be found at http://services.corporate-ir.net/SEC/

Document.Service?id=P3VybD1hSFIwY0RvdkwyRndhUzUwWlc1cmQybDZZWEprTG1OdmJTOWtiM2R1
Ykc5aFpDNXdhSEEvWVdOMGFXOXVQVkJFUmlacGNHRm5aVDA0TnpFMk56QTVKbk4xWW5OcFpE
MDFOdz09JnR5cGU9MiZmbj04NzE2NzA5LnBkZg==.

2290

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2290

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

of an integrated liquidity supplying and demanding strategy, then overall, the
informational disadvantage is overcome by revenues from the bid-ask spread
and fees.
Multiplying the HFTs’ revenues net of fees from panel A of Table 5 times
the forty stocks in each size category yields roughly $275,000 per trading day.
Dividing this by the corresponding HFTs’ average trading volume in Table 1
suggests that HFTs’ have revenues of approximately $0.43 per $10,000 traded.
Given HFTs’ revenues in small stocks are minimal and approximately 4% of
stocks in the Russell 3000 are in our sample, we can multiply $275,000 by 25
to obtain an estimate of HFTS’ daily NASDAQ revenues of $6.875 million.
If HFTs’ revenues per dollar traded are similar for off NASDAQ trading,
then adjusting for NASDAQ’s market share implies HFTs’ daily revenues are
approximate $20 million. Multiplying this by 250 trading days yields $5 billion
per year. Dividing across the 26 HFT firms in our sample would imply revenues
of almost $200 million per firm if the firms are of equal size.
HFTs’ revenues are typically only estimated. Getco’s recent merger
announcement with Knight Trading provides one of the few audited HFT’s
financial data. In our 2008 and 2009 sample, Getco, a large market-making
HFT, had revenues across all U.S. asset classes of close to one billion dollar per
year and Getco’s equity trading represented about 20% of its trading volume.19
This suggests that our estimate of HFTs’ equity revenues appear to be of the
right order of magnitude. Revenues for HFTs not in our sample, for example,
large and integrated firms, could differ if these HFTs follow different strategies
and/or if these HFTs have access to information from other parts of the firm,
for example, the order flow of other strategies.
Determining the profitability of HFTs is difficult. Without knowledge of
the capital employed and technology costs, the revenue figures provide only
a rough estimate of industry profitability. The Getco S-4 filing shows that for
2008 and 2009 costs were roughly two-thirds of revenues.
The revenue analysis suggests that HFTs have positive revenues, but these
are small compared with their trading volume. This suggests reasonable
competition between HFTs for attractive trading opportunities. Getco’s decline
in revenues after our sample period could indicate HFTs becoming increasingly
competitive, although the revenue decline could also be due to declining market
volatility or be Getco specific.

[p. 25]

High-Frequency Trading and Price Discovery

Table 6
Descriptive statistics on high permanent volatility days
High permanent volatility
Summary statistics

Large

Medium

Small

Large

Medium

Small

$
bps

Units

TAQ
TAQ

Source

45.22
6.39

24.77
19.05

12.24
46.63

58.23
3.27

30.44
8.93

16.88
21.61

$
bps

NASDAQ
TAQ

0.04
7.29

0.06
25.20

0.08
62.31

0.03
4.44

0.04
13.45

0.07
35.38

$ million

NASDAQ

231.58

6.24

0.71

181.6

6.64

1.15

$ million

NASDAQ

207.15

3.63

0.26

152.25

3.66

0.42

$ million

NASDAQ

106.24

2.50

0.18

76.23

2.39

0.29

$ million

NASDAQ

100.91

1.13

0.08

76.02

1.27

0.13

$ million

NASDAQ

256.01

8.85

1.16

210.95

9.62

1.88

$ million

NASDAQ

125.34

3.74

0.53

105.37

4.25

0.86

$ million

NASDAQ

130.67

5.11

0.63

105.58

5.37

1.02

This table reports descriptive statistics for high permanent volatility (σ (wi,t )) and other days that are equalweighted averages across stock days for 118 stocks traded on NASDAQ for 2008 and 2009. High permanent
volatility days are categorized for each stock when σ (wi,t ) is in the 90th percentile for that stock. Each stock
is in one of three market capitalization categories: large, medium, or small. The closing midquote price is the
average bid-and-ask price at the close. Trading volume is the average dollar trading volume and is also reported
for HFTs and nHFTs.

in price discovery during such times, we analyze the subsample of the highest
permanent volatility days. The underlying assumption is that high permanent
volatility is associated with market stress. To identify high permanent volatility
days, we place stocks based on the level of σ 2 (wi,t ) into percentiles and examine
the stock days above the 90th percentile. We then compare those days to the
remaining 90% of days.
Table 6 reports descriptive statistics for high permanent volatility days.
Statistical inference is conducted on the difference between high permanent
volatility days and other days. The volatility of returns is considerably higher,
which is expected as total volatility is simply the sum of permanent and
transitory volatility. Both dollar and relative spreads are higher on high
permanent volatility days, consistent with inventory and adverse selection costs
being higher for liquidity suppliers on high permanent volatility days.
Trading volume is higher, both in total and for HFTs and nHFTs on high
information days. Overall total trading volume increases by $47.41 million
and by $54.89 for HFTs and $39.94 for nHFTs. As a percentage of total trading
volume HFT D and HFT S slightly increase their participation. The fact that
HFT S increases their participation on high permanent volatility days shows
that at a daily frequency HFTs do not reduce their liquidity supply in times of
market stress.

2291

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2291

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

Price
Daily midquote
return volatility
Bid-ask spread
Relative bid-ask
spread
NASDAQ trading
volume
HFT A trading
volume
HFT D trading
volume
HFT S trading
volume
nHFT A trading
volume
nHFT D trading
volume
nHFT S trading
volume

Other days

[p. 26]

The Review of Financial Studies / v 27 n 8 2014

Table 7
State space model of HFTAll and prices on high-permanent volatility days
Panel A: Permanent price component
Units

Large

Medium

Small

Large

Medium

Small

bps/$10,000

0.57
(11.14)
2.45
2.80
(3.87)
46.40

12.57
(8.54)
0.46
72.15
(4.15)
431.85

−11.18
(−0.56)
0.14
373.78
(9.36)
2662.65

0.17
(43.03)
3.13
0.29
(35.40)
11.46

4.35
(42.35)
0.55
7.43
(52.19)
81.04

2.37
(1.02)
0.20
42.50
(43.34)
444.85

$10,000
bps 2
bps 2

Panel B: Transitory price component
Units
φ
ψ All
(t-stat.)
σ 2 (H F T All )
(ψ All ∗ σ (H F T All ))2
(t-stat.)
σ 2 (si,t )

Other

bps/$10,000
$10,000
bps 2
bps 2

High permanent volatility

Other

Large

Medium

Small

Large

Medium

Small

0.50
−0.11
(−9.38)
2.47
0.58
(2.77)
1.69

0.45
−5.53
(−7.43)
0.47
20.06
(3.68)
30.05

0.40
−12.29
(−0.73)
0.14
154.32
(4.66)
248.98

0.49
0.00
(−2.69)
3.15
0.04
(13.79)
0.67

0.51
−1.70
(−35.73)
0.56
1.68
(43.65)
5.33

0.46
−1.53
(−1.41)
0.20
13.08
(34.07)
59.19

This table reports the estimates for the state space model for high permanent volatility (σ 2 (wi,t )) days. High
permanent volatility days are categorized for each stock when σ 2 (wi,t ) is in the 90th percentile for that stock. The
model is estimated for each stock each day using HFT trading variables to decompose the observable price (log
midquote) pi,t for stock i at time t (in one-second increments) into two components: the unobservable efficient
price mi,t and the transitory component si,t :
pi,t = mi,t +si,t ,
mi,t = mi,t−1 +wi,t ,
 i,t +μi,t ,
wi,t = κiAll HFT
All

All +υ .
si,t = φsi,t−1 +ψiAll H F Ti,t
i,t

 All
HFT All
i,t is HFTs’ overall order flow; HFT i,t is the surprise component of the order flow. Each stock is in one of
three market capitalization categories: large, medium, or small. Columns 3–5 report the mean of the coefficient
when the permanent volatility for that day is above the 90% percentile for that stock. Columns 6–8 report the
mean of the coefficients on other days. t -statistics are calculated using standard errors double clustered on stock
and day. t -statistics in Columns 3–5 are from a regression of the coefficient on a dummy that takes the value one
on high permanent volatility days and zero otherwise. t -statistics for Columns 6–8 are from the constant in the
previous regression.

Table 7 reports the state space model estimates on high permanent volatility
days for the aggregate model. As in Table 2, panel A reports results for the
permanent price component and panel B for the transitory price component. In
Columns 3–5 of Table 7, we report the mean coefficients on high permanent
volatility days, and in Columns 6–8, we report the means on other days.
Statistical inference is conducted on the difference between high permanent
volatility days and other days. The t-statistics are calculated by regressing each
set of the stock-day coefficient estimates on a constant and a dummy variable
that is one on high permanent volatility days and zero otherwise. t-statistics are
calculated using standard errors double clustered on stock and day.

2292

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2292

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

κ All
(t-stat.)
 All )
σ 2 (HFT
 All ))2
(κ All ∗ σ (HFT
(t-stat.)
σ 2 (wi,t )

High permanent volatility

[p. 27]

High-Frequency Trading and Price Discovery

4. Sources of Public Information
The preceding sections suggest that HFTs are informed about subsequent shortterm price movements and more so on high information (permanent volatility)
days than on other days. However, these analyses provide little insight into
what sources of information drive HFTs’ trading. In this section we look closer
at publicly available information that HFTs may use to predict subsequent price
movements.
Information comes from many sources and in many forms. It can be market
wide or firm specific, long-term or short-term, soft or hard, or distinguished
among numerous other dimensions.21 We focus on three types of information

20 Revenue analysis as in Table 5 for high permanent volatility days is available in the Internet Appendix.
21 See Jovanovic and Menkveld (2011) for a discussion of the differences in types of information employed by

HFT and non-HFT investors.

2293

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2293

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

Comparing Tables 2 and 7 shows that the coefficients in the state space model
on high permanent volatility days all have the same signs and are generally of
larger magnitudes than on other days. The differences between high permanent
volatility days and other days are statically significant for most coefficients.
Table 8 presents the results of the disaggregate liquidity demand model’s
estimates structured as in Table 3. Similar to the aggregate model results, we
find that the coefficients have the same signs and are larger in magnitude on
high permanent volatility days. The coefficients on HFT D and nHFT D for the
permanent component of prices are both higher on permanent volatility days
than on other days, with the exception of small stocks for HFTs. Table 8 also
shows that HFTs contribute more to price discovery overall and impose more
adverse selection on high permanent volatility days. The results also show that
HFT is more negatively related to pricing errors overall and more so on high
permanent volatility days. These show that the role of HFTs in price discovery
is qualitatively similar on high permanent volatility days, which are generally
associated with heightened market stress.20 If one believes that HFTs can create
information and permanent volatility, then Table 7 suggests that HFTs play a
role in creating higher permanent volatility days. We think it more likely that
HFTs simply incorporate existing higher volatility into prices on these days.
Table 9 reports results for HFT S and nHFT S in the same format as Table 8.
We find that the coefficients on κ and ψ how similar patterns as those for
liquidity demand. That is the coefficients are of the same sign on high permanent
volatility and other days and the differences between the HFT and nHFT
coefficients become more pronounced on high permanent volatility days. The
differences between HFTs’ and nHFTs’ coefficients are generally statistically
significant.

[p. 28]

The Review of Financial Studies / v 27 n 8 2014

Table 8
State space model of liquidity demand, HFTD and nHFTD , and prices on high-permanent volatility days
Panel A: Permanent price component

High permanent volatility

Units
D
κH
FT
(t-stat.)
D
κnH
FT
(t-stat.)
2
 D)
σ (HFT

D

Large

Medium

Small

0.46∗
(47.79)
0.28
(43.38)
3.08

7.77∗
(52.97)
5.11
(55.73)
0.53

51.66∗
(14.67)
32.51
(15.31)
0.17

$10,000
bps 2

3.11
7.01
(9.30)

0.58
48.41
(9.08)

0.24
253.42
(8.44)

4.04
1.22
(47.25)

0.74
9.26
(59.01)

0.34
35.65
(41.47)

bps 2

12.03
(1.98)
58.27

73.11
(4.55)
450.10

511.18
(8.00)
2784.39

0.70
(41.90)
11.99

9.02
(59.22)
86.06

68.25
(48.78)
466.89

bps/$10,000
$10,000

bps 2

Panel B: Transitory price component
Units
φ
D
ψH
FT
(t-stat.)
D
ψnH
FT
(t-stat.)
σ 2 (H F T D )
σ 2 (nH F T D )
D
D 2
(κH
F T ∗ σ (HFT ))
(t-stat.)
D
D 2
(κnH
F T ∗ σ (nH F T ))
(t-stat.)
σ 2 (si,t )

Medium

High permanent volatility
Large

Medium

Small

0.63
0.47
0.38
bps/$10,000
−0.29∗,† −9.26∗,†
1.69
(−14.19) (−13.05)
(0.86)
bps/$10000
−0.19
−6.33
−39.94
(−11.89) (−14.14) (−10.17)
$10,000
2.54
0.46
0.13
$10,000
3.19
0.61
0.27
bps 2
1.15
12.35
71.68
(4.15)
(7.27)
(8.65)
bps 2
1.29
27.87
144.08
(2.53)
(2.45)
(7.00)
bps 2
3.37
39.59
315.00

Other
Large

Medium

Small

0.58
0.54
0.46
−0.03∗
−2.76∗ −84.92
(−12.13) (−46.64)
(−1.18)
−0.01
−1.64
−11.13
(−7.84) (−51.45) (−34.59)
3.10
0.54
0.19
4.12
0.77
0.37
0.10
1.75
10.79
(21.16)
(43.59)
(31.37)
0.10
1.83
18.90
(27.43)
(37.62)
(37.33)
0.78
6.74
69.32

This table reports the estimates for the state space model for high permanent volatility (σ 2 (wi,t )) days. High
permanent volatility days are categorized for each stock when σ 2 (wi,t ) is in the 90th percentile for that stock. The
model is estimated for each stock each day using HFT trading variables to decompose the observable price (log
midquote) pi,t for stock i at time t (in one-second increments) into two components: the unobservable efficient
price mi,t and the transitory component si,t :
pi,t = mi,t +si,t ,
mi,t = mi,t−1 +wi,t ,
D

D

D
D


wi,t = κi,H
F T HFT i,t +κi,nH F T nHFT i,t +μi,t ,
D
D
D
D
si,t = φsi,t−1 +ψi,H
F T H F Ti,t +ψi nH F Ti,t +υi,t .
D

D

D


HFT D
i,t and nH F Ti,t are HFTs’ and nHFTs’ liquidity demanding order flow; HFT i,t and nHFT i,t are the surprise
components of those order flows. Each stock is in one of three market capitalization categories: large, medium, or
small. Columns 3–5 report the mean of the coefficient when the permanent volatility for that day is above the 90%
percentile for that stock. Columns 6–8 report the mean of the coefficient on other days. t -statistics are calculated
using standard errors double clustered on stock and day. t -statistics in Columns 3–5 are from a regression of
the coefficient on a dummy that takes the value one on high permanent volatility days and zero otherwise.
t -statistics for Columns 6–8 are from the constant in the previous regression. * denotes significance at the 1%
S
S
S
S
level on the difference between κH
F T −κnH F T and ψH F T −ψnH F T . † denotes significance at the 1% level
D
D
D
D
on the difference between κ/ψH
F T −κ/ψnH F T on high permanent volatility days and κ/ψH F T −κ/ψnH F T
on other days.

2294

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2294

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

 )
σ 2 (nHFT
D
D 2
(κH
F T ∗ σ (HFT ))
(t-stat.)
D
D 2
(κnH
F T ∗ σ (nHFT ))
(t-stat.)
σ 2 (wi,t )

Small

1.37∗,† 22.77∗,† −28.95
(17.57)
(14.20)
(−0.60)
0.89
16.12
118.53
(12.72)
(14.76)
(11.42)
2.52
0.45
0.11

bps/$10,000

Large

Other

[p. 29]

High-Frequency Trading and Price Discovery

Table 9
State space model of liquidity supply, HFTS and nHFTS , and prices on high-permanent volatility days
Panel A: Permanent price component

S
κH
FT

S
S 2
(κH
F T ∗ σ (HFT ))
(t-stat.)
S
S 2
(κnH
F T ∗ σ (nHFT ))
(t-stat.)
σ 2 (wi,t )

Units

Large

Medium

bps/$10,000

−1.42∗

−27.66∗

(−13.32)
−1.16
(−11.75)
1.81

$10,000
bps 2
bps 2

bps/$10,000
$10,000

bps 2

Small

Large

Medium
−8.85∗

(−4.45)
−17.49
(−15.86)
0.20

−205.64
(−2.92)
−114.54
(−10.36)
0.07

−0.46∗
(−42.90)
−0.35
(−45.53)
2.36

3.36
3.77
(10.06)

0.72
30.94
(3.75)

0.26
208.70
(10.74)

4.11
0.65
(41.45)

0.87
4.30
(51.24)

0.38
29.46
(39.06)

26.33
(1.85)
69.37

94.24
(5.46)
448.49

458.27
(9.23)
2726.17

1.22
(47.92)
12.06

13.63
(61.04)
85.57

73.64
(49.25)
470.15

Panel B: Transitory price component
Units
φ
S
ψH
FT
(t-stat.)
S
ψnH F T
(t-stat.)
σ 2 (H F T S )
σ 2 (nH F T S )
S
S 2
(κH
F T ∗ σ (HFT ))
(t-stat.)
S
S 2
(κnH
F T ∗ σ (nH F T ))
(t-stat.)
σ 2 (si,t )

bps/$10,000
bps/$10000
$10,000
$10,000
bps 2
bps 2
bps 2

Other

High permanent volatility

Small

−88.83∗
(−44.99) (−6.27)
−5.65 −34.33
(−55.73) (−39.48)
0.26
0.09

Other

Large

Medium

Small

Large

Medium

Small

0.61
0.34∗,†
(11.40)
0.23
(15.20)
1.82
3.45
0.62
(4.06)
1.59
(4.18)
3.11

0.47
9.29∗
(10.20)
6.97
(15.27)
0.21
0.74
10.75
(2.90)
25.65
(4.51)
36.91

0.38
57.03
(1.96)
37.74
(8.31)
0.08
0.29
92.71
(5.70)
156.81
(7.34)
286.39

0.56
0.05∗
(16.55)
0.01
(7.03)
2.38
4.21
0.09
(29.12)
0.17
(23.84)
0.72

0.54
3.35∗
(38.57)
1.82
(50.70)
0.27
0.91
1.05
(37.37)
2.46
(47.80)
6.70

0.46
26.11∗
(15.95)
10.63
(32.64)
0.10
0.41
11.67
(25.73)
18.79
(40.50)
68.45

This table reports the estimates for the state space model for high permanent volatility (σ 2 (wi,t )) days. High
permanent volatility days are categorized for each stock when σ 2 (wi,t ) is in the 90th percentile for that stock. The
model is estimated for each stock each day using HFT trading variables to decompose the observable price (log
midquote) pi,t for stock i at time t (in one-second increments) into two components: the unobservable efficient
price mi,t and the transitory component si,t :
pi,t = mi,t +si,t ,
mi,t = mi,t−1 +wi,t ,
S

S

S
S


wi,t = κi,H
F T HFT i,t +κi,nH F T nHFT i,t +μi,t ,
S
S
S
S
si,t = φsi,t−1 +ψi,H
F T H F Ti,t +ψi nH F Ti,t +υi,t .
S

S are HFTs’ and nHFTs’ liquidity supplying order flow; HFT
 Si,t and nHFT
 i,t are the surprise
HFT Si,t and nH F Ti,t
components of those order flows. Each stock is in one of three market capitalization categories: large, medium, or
small. Columns 3–5 report the mean of the coefficient when the permanent volatility for that day is above the 90%
percentile for that stock. Columns 6–8 report the mean of the coefficient on other days. t -statistics are calculated
using standard errors double clustered on stock and day. t -statistics in Columns 3–5 are from a regression of
the coefficient on a dummy that takes the value one on high permanent volatility days and zero otherwise. t statistics for Columns 6–8 are from the constant in the previous regression. * denotes significance at the 1%
S
S
S
S
level on the difference between κH
F T −κnH F T and ψH F T −ψnH F T . † denotes significance at the 1% level

D
D
D
D
on the difference between κ/ψH
F T −κ/ψnH F T on high permanent volatility days and κ/ψH F T −κ/ψnH F T
on other days.

2295

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2295

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

(t-stat.)
S
κnH
FT
(t-stat.)
2
 S)
σ (HFT
S)
σ 2 (nHFT

High permanent volatility

[p. 30]

The Review of Financial Studies / v 27 n 8 2014

0.20%

600.00

0.15%

400.00

0.10%

200.00

0.05%

0.00

0.00%

-200.00

-0.05%

-400.00

-0.10%

-600.00

-0.15%

HFT Demand

HFT Supply

HFT All

-0.20%
8

9 10

VW Return

Figure 4
HFT trading and portfolio returns for positive macro announcements
This figure plots the value-weighted sample portfolio return and HFT D , HFT S , and HFT All around negative
macroeconomic news announcements. Time is in seconds, and at time t = 0 news is made publicly available.
Positive announcements are those below the average analyst forecast. Five percent and 95% confidence intervals
are denoted with dotted lines.

identified in prior literature: macroeconomic news announcements, marketwide returns, and imbalances in the limit order book.22
4.1 Macro news announcements
Macroeconomic news receives significant attention as a source of market-wide
information, for example, Andersen et al. (2003). To examine this, we analyze
eight key macro announcements from Bloomberg that occur during trading
hours: Construction Spending, Consumer Confidence, Existing Home Sales,
Factory Orders, ISM Manufacturing Index, ISM Services, Leading Indicators,
and Wholesale Inventories.
Although the expected date and time of a report are announced in advance,
the announcements occasionally occur slightly before or after the designated
time. For instance, many announcements are reported to be made at 10:00:00
a.m. EST. However, the actual announcement may be made at 10:00:10 a.m.
EST. Therefore, instead of using the anticipated report time, we use the time
stamp of the first news announcement from Bloomberg. Although this usually
matches the anticipated report time, there are several occasions for which it
differs.
Figures 4 and 5 plot the HFT order flow summed across stocks and the
return on a value-weighted portfolio of the stocks in our sample around positive
and negative macroeconomic news, respectively. A macro announcement is
considered a positive announcement if the announced value is greater than

22 We also obtained the Thompson Reuters News Analytics database to examine HFT and idiosyncratic news.

However, the accuracy of the time stamps does not correspond to when news reaches the market and is
incorporated into prices (Groß-Klußmann, and Hautsch 2010).

2296

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2296

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

-800.00
-10 -9 -8 -7 -6 -5 -4 -3 -2 -1 0 1 2 3 4 5 6 7
Seconds Around Macro News Anno uncements

Returns

HFT Order Flow ( $10,000)

Negative Macro News
800.00

[p. 31]

High-Frequency Trading and Price Discovery

0.20%
0.15%
0.10%
0.05%
0.00%
-0.05%
-0.10%
-0.15%
-0.20%
-10 -9 -8 -7 -6 -5 -4 -3 -2 -1 0 1 2 3 4 5 6 7
Seconds around macro news announcements
HFT Supply

HFT All

9 10
VW Return

Figure 5
HFT trading and portfolio returns for negative macro announcements
This figure plots the value-weighted sample portfolio return and HFT D , HFT S , and HFT All around positive
macroeconomic news announcements. Time is in seconds, and at time t = 0 news is made publicly available.
Negative announcements are those below the average analyst forecast. Five percent and 95% confidence intervals
denoted with dotted lines.

the average analyst’s forecast as reported by Bloomberg and is considered a
negative announcement if it is below the forecasted average.
Both figures show that at time t = 0, prices begin to move in the direction
of the macroeconomic announcement. As expected, when the announcement
is negative, prices fall, and when the announcement is positive, prices rise.
The figures also show that HFT D buy on positive and sell on negative
macroeconomic news; the reverse is true for HFT S . Overall, HFT S trading in
the opposite direction of macroeconomic news is larger, resulting in overall
HFTs’ (HFT All ) trading in the opposite direction of macroeconomic news.
We cannot determine whether HFTs trade on the news directly or trade
on the price movements in other related securities, for example, the index
futures.
The figures show that macroeconomic announcements contain information
and that HFTs’ trading relates to this information. HFTs’ liquidity demanding
trades impose adverse selection. As with trading around public news
announcements, the social value of such trading depends on how much of the
trading is simply being able to react faster to news that all investors interpret
in the same way versus trading related to better interpretation of the public
news. HFTs’ liquidity supplying trades are adversely selected. The fact that the
HFTs’ liquidity supply is greater than their liquidity demand shows HFTs are
actively supplying liquidity under the stressful market conditions surrounding
macroeconomic announcements.
Figures 4 and 5 show that information is not fully incorporated into prices
immediately as returns continue to drift for a number of seconds after the
announcement. HFT demand follows a similar drift, but, given the graphs are
aggregates across all the stocks and announcements in the sample, this does not
directly establish that HFTs’ trading improves price discovery. For example, it

2297

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2297

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

HFT Demand

8

Returns

HFT order flow ($10,000)

Positive Macro News
800.00
600.00
400.00
200.00
0.00
-200.00
-400.00
-600.00
-800.00

[p. 32]

The Review of Financial Studies / v 27 n 8 2014

Table 10
HFT and returns around macroeconomic news announcements

HFT ,D
t−1,t+1

(t-stat.)
HFT ,S
t−1,t+1
(t-stat.)
HFT ,All
t−1,t+1
(t-stat.)

Large

Medium

Small

0.08
(2.03)
−0.14
(−4.30)
0.04
(1.27)

1.06
(2.26)
0.23
(0.24)
1.00
(2.27)

1.35
(1.99)
−4.30
(−1.36)
1.15
(1.85)

,D,S,All
Reti,t+2, t+10 = α +βH F Ti,t−1,t+1
+εi,t .

Each stock is in one of three market capitalization categories: large, medium, or small. The first row reports the
HFT D results; the second row reports the HFT S results; and the third row reports the HFT All results. t -statistics
are calculated using standard errors clustered by announcement day.

could be the case that higher HFT is associated with prices overshooting in the
cross-section of stocks.
For HFTs to push prices beyond their efficient level following announcements HFT’s liquidity demand would need to have a transitory price impact.
If this is the case, past HFTs’ order flow should negatively predict subsequent
returns. To test this possibility, we estimate the following regression for HFT
liquidity demanding and supplying order flow, as well as overall HFT order
flow:
Ret i,t+2, t+10 = α +βHFT D,S,All
i,t−1,t+1 +εi,t ,
where HFT ,D,S,All
i,t−1,t+1 is the cumulative HFT order flow imbalance from one
second before to one second after a macroeconomic announcement becomes
publicly available; Reti,t+2, t+10 is the cumulative return in basis points from
two seconds after the macroeconomic announcement through ten seconds
afterward. The regression pools all 209 announcements for all stocks. Statistical
significance is calculated by controlling for contemporaneous correlation across
stocks and clustering on announcement days.
The coefficients in Table 10 capture whether HFTs are associated with the
incorporation of information into prices or transitory price movements. Positive
coefficients imply HFTs improve the price discovery process while negative
coefficients suggest HFTs exacerbate inefficient price movements. Results are
reported for HFT D , HFT S , and HFT All .
Consistent with the state space model HFTs’ demand liquidity in the same
direction as subsequent price movements, suggesting that they are trading
on information in the announcement and that HFTs’ profit from lagged price

2298

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2298

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

This table presents results on HFTs’ trading and future returns around macroeconomic announcements. We
report the coefficients from a regression of cumulative returns from time t +2 to time t +10 on HFTs’ liquidity
demand, liquidity supply, and overall order flow: HFT D , HFT S and HFT All from time t −1 to time t +1 after
a macroeconomic announcement becomes publicly available. Time t is the second in which a macro economic
news announcement is publicly available. HFT ,D,S,All
i,t−1,t+1 is scaled by 10,000 and Ret i,t+2,t+10 is the cumulative
return in basis points from two seconds after the macroeconomic announcement to ten seconds afterward.

[p. 33]

Correlation Coefficients

High-Frequency Trading and Price Discovery

HFT and Ret t - 5, t + 10
HFT All
HFT Demand
HFT Supply

-5 -4 -3 -2 -1

0

1

2

3

4

5

6

7

8

9

10

Time in seconds

Figure 6
Correlation of market-wide returns with HFT
This figure plots the correlation between HFT All,D,S aggregated across all stocks and value-weighted portfolio
returns five seconds prior to the future, contemporaneously, and up to ten seconds into the future in one-second
increments.

adjustment. This is consistent with the view that at least some component of
HFTs’liquidity demand relates to soon-to-be-public information as for the news
traders in Foucault, Hombert, and Rosu (2013) model.
HFTs supply liquidity in the opposite direction to subsequent price changes,
suggesting they are adversely selected on lagged price adjustment. The negative
coefficient on HFT liquidity supply is consistent with a positive association with
pricing errors, as in the state space model. The coefficient on HFT All is positive,
although the statistical significance is weak.
4.2 Market-wide returns
The prior section shows that macroeconomic news announcements impact
HFTs’ trading. Jovanovic and Menkveld (2011) find that one HFT trades more
when there is higher market-wide volatility. To examine this market-wide
interaction between the trading of our larger set of HFTs and returns, Figure 6
extends the stock-specific cross autocorrelations between HFTs’ order flows
and returns in Figures 1–3 to market-wide order flows and returns. The marketwide HFT variables are the sum of the corresponding HFT order flows across
all stocks. The market-wide return variables are calculated with value-weighted
returns.
As in the individual stock correlations in Figures 2 and 3, there is a
large positive contemporaneous correlation between HFT D and returns and a
negative correlation between HFT S and returns. Also like the individual stock
results, the liquidity demand effect is greater than the liquidity supply effect so
HFT All is positively correlated with contemporaneous returns. An interesting
difference in the market-wide results is that the correlations with subsequent
returns die out less quickly than for the individual stocks. This suggests that
HFTs play a somewhat more important and longer-lasting role in market-wide
price discovery, although still over short time horizons. This is also consistent

2299

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2299

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

0.6
0.5
0.4
0.3
0.2
0.1
0
-0.1
-0.2
-0.3
-0.4

[p. 34]

The Review of Financial Studies / v 27 n 8 2014

with Jovanovic and Menkveld (2011) finding that one HFT is more active when
there is more market-wide volatility.
Figure 6 also graphs the correlations of market-wide HFTs’ order flow and
lagged returns. Here the market-wide correlations have the opposite signs as the
individual stock correlations in Figures 1–3: HFTs’ liquidity demand follows
a momentum strategy and HFTs’ liquidity supply follows a contrarian strategy
with the demand effect dominant for overall HFTs’order flow. This is consistent
with index returns leading the underlying stock returns and HFTs’ liquidity
demand capitalizing on this predictability.

Offer

Offer

Bid
LOBI i,t = (Sizei,t −SizeBid
i,t )/(Sizei,t +Sizei,t ),

where Size is the dollar volume of orders available at the NBBO. LOBI is
scaled by 10,000. To test if HFTs are trading in the direction of limit order book
imbalances, we estimate the following regressions:
D,S,All
= α +β1 LOBI i,t−1 +β2 Ret i,t +εi,t ,
HFT i,t
D,S,All
is the HFTs’order flow in period t for HFT’s liquidity demand,
where HFT i,t
liquidity supply, and overall order flow, respectively, for stock i. We include the
contemporaneous return for stock i, Ret i,t , to control for the correlation between
HFT and returns. Panel A of Table 11 reports the mean stock-day coefficient
estimates for large, medium, and small stocks. The results show that HFTs’
order flow is correlated with information imbedded in the limit order book.
Negative coefficients represent HFTs’ trading in the direction of the imbalance,
for example, buying when there are fewer shares offered to buy than there are
shares offered to sell. Positive coefficients indicate HFTs supplying liquidity
on the thin side of the book or HFTs demanding liquidity on the thicker side
of the book. As with the state space model, the regressions are estimated for
each stock day, and statistical significance is based on the averages of these
stock-day estimates clustering on day and by stock.
The negative coefficients in the HFT D and HFT All regressions in panel A
suggest that HFTs use information in the limit order book to demand liquidity.
The positive coefficient in the HFT S regression suggests that HFTs often
supply liquidity on the thin side of the limit order book. This involves possibly

2300

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2300

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

4.3 Limit order book
Macroeconomic news announcements and market returns are examples of
publicly available information that HFTs may use to predict short-term price
movements. Another source of information is the state of the limit order book.
Cao, Hansch, and Wang (2009) find that imbalances between the amount of
liquidity available for buying and selling predict short-run price movements.
To test the hypothesis that HFTs use order book information to predict shortterm subsequent price movements, we calculate limit order book imbalances
(LOBI) using the NBBO TAQ best bid and best offer size:

[p. 35]

High-Frequency Trading and Price Discovery

Table 11
Limit order book imbalance and subsequent HFT
Panel A: HFT regressed on lagged Limit Order Book Imbalance

HFT All
HFT Demand
HFT Supply

LOBI t−1
(t-stat.)
LOBI t−1
(t-stat.)
LOBI t−1
(t-stat.)

Large

Medium

Small

−54.20
(−7.30)
−108.44
(−11.52)
31.81
(4.93)

−284.07
(−14.08)
−434.89
(−17.52)
192.02
(8.57)

−104.24
(−1.06)
−512.15
(−4.32)
462.06
(4.96)

Large

Medium

Small

HFT All

HFT All
t−1
(t-stat.)
HFT All
t−2
(t-stat.)
LOBI t−1
(t-stat.)

0.20
(1.65)
−0.01
(−0.26)
−0.01
(−16.55)

4.33
(9.32)
0.56
(2.84)
−0.01
(−18.61)

−32.98
(−0.59)
15.65
(0.91)
−0.02
(−17.20)

HFT Demand

HFT D
t−1
(t-stat.)
HFT D
t−2
(t-stat.)
LOBI t−1
(t-stat.)

0.52
(2.70)
0.03
(0.46)
−0.01
(−16.45)

7.84
(10.34)
0.29
(0.20)
−0.01
(−18.51)

2.88
(0.15)
−65.96
(−1.15)
−0.02
(−16.51)

HFT Supply

HFT St−1
(t-stat.)
HFT St−2
(t-stat.)
LOBI t−1
(t-stat.)

−1.43
(−4.56)
−0.58
(−4.93)
−0.01
(−16.59)

−11.96
(−8.17)
−2.98
(−8.57)
−0.01
(−18.99)

−50.57
(−1.40)
5.45
(−4.96)
−0.02
(−17.70)

This table presents results on HFTs’ trading, limit order book imbalances (LOBI), and returns. LOBI is defined
Offer
Offer
Bid
as: LOBI i,t = (Sizei,t −SizeBid
i,t )/(Sizei,t +Sizei,t ) where Size is the dollar volume of orders available at
the NBBO scaled by 10,000. Panel A regresses HFTs’ order flows in period t on Ret t−1 and LOBI t−1 :
D,S,All
HFT D,S,All
= α +β1 LOBI i,t−1 +β2 Ret i,t +εi,t , where HFT i,t+1
is HFTs’ dollar volume order flow scaled by
i,t
D,S,All
10,000. Panel B reports returns regressed on prior HFTs’ order flows and LOBI: Ret i,t = α +β1 HFT i,t−1
+

D,S,All
β2 HFT i,t−2
+β3 LOBI i,t−1 +β4 Ret i,t−1 +εi,t . We report the mean coefficient from regressions conducted for
each stock on each trading day. t -statistics are calculated using standard errors double clustered on stock and
day. Each stock is in one of three market capitalization categories: large, medium, or small.

incurring adverse selection costs by supplying liquidity in the direction where
less liquidity is available. Such liquidity supply is generally interpreted as
beneficial if it reduces transitory volatility.
Overall LOBI predicts liquidity demand more than liquidity supply, so HFTs
trade on the thinner side of the book. HFTs’ liquidity demand appears to use the
easily interpretable public information in limit order books to trade. It is possible
that limit order submitters are aware of this, but prefer placing aggressive limit
orders rather than paying the spread. In this case, the adverse selection is limit
order submitters’ conscious payment to liquidity demanders to avoid paying
the spread.

2301

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2301

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

Panel B: Returns regressed on lagged HFT and LOBI

[p. 36]

The Review of Financial Studies / v 27 n 8 2014

The state space model and the correlation coefficients in Figures 1–4 show
that HFTs’ order flow predicts future price movements. Next, we confirm that
LOBI predicts future returns and test whether HFTs’ trading exhibits return
predictability beyond the predictability in LOBI. We estimate the following
regression with the dependent variable being the next period stock return:
D,S,All
D,S,All
Ret i,t = α +β1 HFT i,t−1
+β2 HFT i,t−2
+β3 LOBI i,t−1 +β4 Ret i,t−1 +εi,t .

5. Discussion
Overall HFTs have a beneficial role in the price discovery process in terms
of information being impounded into prices and smaller pricing errors.
Traditionally, this has been viewed positively as more informative stock
prices can lead to better resource allocation in the economy. However, the
information HFTs use is short lived at less than 3–4 seconds. If this information
would become public without HFTs, then the potential welfare gains may be
small or negative if HFTs impose significant adverse selection on longer-term
investors.23 Our evidence on HFTs’ liquidity demand immediately following
macroeconomic announcements may fall into this category. However, HFTs’
liquidity supply at this time is greater than HFT liquidity demand, so overall
HFTs are not imposing net adverse selection on others around macroeconomic
news.
The fact that HFTs predict price movements for mere seconds does not
demonstrate that the information would inevitably become public. It could be
the case that HFTs compete with each other to get information not obviously
public into prices. If HFTs were absent, it is unclear how such information
would get into prices unless some other market participant played a similar
role. This is a general issue in how to define which information is public and
how it gets into prices, for example, the incentives to invest in information

23 Jovanovic and Menkveld (2011) show how HFT trading on soon-to-be public information can either enhance

welfare by increasing gains from trade or lower welfare by imposing adverse selection costs on other investors.
They largely focus on HFT liquidity supply.

2302

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2302

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

We include two lags of HFTs’ order flows along with the LOBI variable
and lagged returns. The analysis is performed for each type of order flow:
HFT D , HFT s , and HFT All . Panel B of Table 11 reports the mean coefficient
estimates for large, medium, and small stocks. As in Cao, Hansch, and Wang
(2009), LOBI predicts subsequent returns. HFTs’ trading has information for
subsequent returns beyond LOBI. However, it is short lived. Only the first
lag coefficient is statistically significant for HFT D and the coefficient on the
second lag of HFT S is much smaller than the first lag coefficient. As with the
correlations and state-space model, HFT D positively predicts future returns
and HFT S negatively predicts future returns. The HFT All analysis shows that
the HFT D results dominate.

[p. 37]

High-Frequency Trading and Price Discovery

6. Conclusion
We examine the role of HFTs in price discovery. Overall HFTs increase the
efficiency of prices by trading in the direction of permanent price changes and
in the opposite direction of transitory pricing errors. This is done through their
marketable orders. In contrast, HFTs’ liquidity supplying nonmarketable orders
are adversely selected. HFTs’ marketable orders’ informational advantage is
sufficient to overcome the bid-ask spread and trading fees to generate positive
trading revenues. For non-marketable limit orders the costs associated with

24 This is the basic behavior that the Financial Industry Regulatory Authority (FINRA) fined Trillium Brokerage

Services for in 2010 (www.finra.org/Newsroom/NewsReleases/2010/P121951). Trillium is not one of the 26
firms identified as HFT in this paper.

2303

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2303

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

acquisition in Grossman and Stiglitz (1980). As Hasbrouck (1991, 190) writes
“the distinction between public and private information is more clearly visible
in formal models than in practice.”
Reducing pricing errors improves the efficiency of prices. Just as with the
short-term nature of HFTs’ informational advantage, it is unclear whether or
not intraday reductions in pricing errors facilitate better financing decisions
and resource allocations by firms and investors. One important positive role
of smaller pricing errors would be if these corresponded to lower implicit
transaction costs by long-term investors. Examining nonpublic data from longterm investors’ trading intentions would help answer this.
The negative association of overall HFT order flow with pricing errors
shows that HFTs are generally not associated with price manipulation
behavior. However, liquidity supplying HFTs are positively associated with
pricing errors. This could be due to risk management, order anticipation, or
manipulation. The SEC (2010, 53) suggests one manipulation strategy based
on liquidity supply: “A proprietary firm could enter a small limit order in one
part of the market to set up a new NBBO, after which the same proprietary firm
triggers guaranteed match trades in the opposite direction.”24 If the limit order
is executed before being cancelled, it could result in HFTs’ liquidity supply
being positively associated with pricing errors.
As is often the case, one can argue whether the underlying problem in possible
manipulation would lie with the manipulator or the market participant who is
manipulated. In the SEC example if there is no price matching the liquidity
supply manipulation could not succeed. While we think risk management is a
more plausible explanation for the positive relation between HFT’s liquidity
supply and pricing errors, further investigation is warranted. Cartea and Penalva
(2012) present a scenario in which HFTs’intermediation leads to increased price
volatility. The risk management and manipulation stories are testable with more
detailed data identifying each market participant’s orders, trading, and positions
in all markets.

[p. 38]

The Review of Financial Studies / v 27 n 8 2014

25 HFT adverse selection due to marginally faster reaction can lead other investors to make significant technology

investments. The significant flow of market data generated is another related cost for exchanges, investors, and
brokers of HFT activity.
26 See, for example, the speech “Race to Zero” by Andrew Haldane, Executive Director, Financial Stability, of the

Bank of England, at the International Economic Association Sixteenth World Congress, Beijing, China, on July
8, 2011.

2304

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2304

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

adverse selection are less than the bid-ask spread and liquidity rebates. HFTs
predict price changes occurring a few seconds in the future. The short-lived
nature of HFTs’ information raises questions about whether the informational
efficiency gains outweigh the direct and indirect adverse selection costs
imposed on non-HFTs.25
One important concern about HFTs is their role in market stability.26 Our
results provide no direct evidence that HFTs contribute directly to market
instability in prices. To the contrary, HFTs overall trade in the direction of
reducing transitory pricing errors both on average days and on the most volatile
days during a period of relative market turbulence (2008–2009). The fact that
HFTs impose adverse selection costs on liquidity suppliers, overall and at times
of market stress, could lead non-HFT liquidity suppliers to withdraw from
the market, as discussed by Biais, Foucault, and Moinas (2011). This could
indirectly result in HFTs reducing market stability despite the fact that HFT
liquidity suppliers remain active during these stressful periods.
Our results are one step toward better understanding how HFTs trade
and affect market structure and performance. We identify different types of
public information related to HFTs: macroeconomic announcements and limit
order book imbalances (see Hirschey 2013 for evidence on HFTs predicting
the behavior of non-HFTs). Studies examining HFTs around individual firm
news announcements, firm’s earnings, and other events could provide further
identification and understanding. Our analysis is for a single market for a subset
of HFTs. Better data for both HFTs and long-term investors may enable more
general conclusions. The cross-stock, cross-market, and cross-asset behaviors
of HFTs are also important areas of subsequent research.
HFTs are a type of intermediary different from traditional market makers.
When thinking about the role HFTs play in markets it is natural to compare the
new market structure to the prior market structure. Some primary differences
are that there is free entry into becoming an HFT, HFTs do not have a designated
role with special privileges, and HFTs do not have special obligations. When
considering the optimal industrial organization of the intermediation sector,
HFTs more resembles a highly competitive environment than traditional
market structures. A central question is whether there were possible benefits
from the old, more highly regulated intermediation sector, for example,
requiring continuous liquidity supply and limiting liquidity demand, that
outweigh lower innovation and higher entry costs typically associated with
regulation.

[p. 39]

High-Frequency Trading and Price Discovery

References
Amihud, Y., and H. Mendelson. 1980. Dealership market: Market-making with inventory. Journal of Financial
Economics 8:31–53.
Andersen, T., T. Bollerslev, F. Diebold, and C. Vega. 2003. Micro effects of macro announcements: Real-time
price discovery in foreign exchange. American Economic Review 93:38–62.
Biais, B., T. Foucault, and S. Moinas. 2011. Equilibrium high frequency trading. Working Paper.
Biais, B., and P. Woolley. 2011. High frequency trading. Working Paper.
Boehmer, E., K. Fong, and J. Wu. 2012. International evidence on algorithmic trading. Working Paper.

Carrion, A. 2013. Very fast money: ‘High-frequency trading on the NASDAQ.’ Journal of Financial Markets
16:680–711.
Cartea, A., and J. Penalva. 2012. Where is the value in high frequency trading? Quarterly Journal of Finance 2.
Chaboud, A., B. Chiquoine, E. Hjalmarsson, and C. Vega. (Forthcoming) Rise of the machines: Algorithmic
trading in the foreign exchange market. Journal of Finance.
Colliard, J.-E. 2013. Catching falling knives: Speculating on market overreaction. Working Paper.
Colliard, J.-E., and T. Foucault. 2012. Trading fees and efficiency in limit order markets. Review of Financial
Studies 25:3389–421.
Duhigg, C. “Stock traders find speed pays, in milliseconds.” New York Times, July 25, 2009.
Easley, D., M. M. Lopez de Prado, and M. O’Hara. 2011. The microstructure of the ‘flash crash’:
Flow toxicity, liquidity crashes, and the probability of informed trading. Journal of Portfolio Management
37:118–28.
———. 2012. Flow toxicity and liquidity in a high frequency world. Review of Financial Studies 25:1457–93.
Foucault, T., J. Hombert, and I. Rosu. 2013. News trading and speed. Working Paper.
Foucault, T., A. Roell, and P. Sandas. 2003. Market making with costly monitoring: An analysis of the SOES
controversy. Review of Financial Studies 16:345–84.
Groß-Klußmann, A., and N. Hautsch. 2010. When machines read the news: Using automated text analytics to
quantify high frequency news-implied market reactions. Journal of Empirical Finance 18:321–40.
Grossman, S., and J. Stiglitz. 1980. On the impossibility of informationally efficient markets. American Economic
Review 70:393–408.
Hagströmer, B., and L. Norden. 2013. The diversity of high frequency traders. Journal of Financial Markets
16:741–70.
Hasbrouck, J. 1991. The information content of stock trades. Journal of Finance 46:179–207.
———. Empirical market microstructure: The institutions, economics, and econometrics of securities trading.
Oxford University Press, 2006.
Hasbrouck, J., and G. Saar. 2013. Low latency trading. Journal of Financial Markets 16:646–79.
Hasbrouck, J., and G. Sofianos. 1993. The trades of market makers: An empirical analysis of NYSE specialists.
Journal of Finance 48:1565–93.
Hendershott, T., C. Jones, andA. Menkveld. 2011. Does algorithmic trading increase liquidity? Journal of Finance
66:1–33.
Hendershott, T., and A. Menkveld. Forthcoming. Price pressures. Journal of Financial Economics.

2305

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2305

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

Cao, C., O. Hansch, and X. Wang. 2009. The information content of an open limit-order book. Journal of Futures
Markets 29:16–41.

[p. 40]

The Review of Financial Studies / v 27 n 8 2014

Hendershott, T., and R. Riordan. 2013. Algorithmic trading and the market for liquidity. Journal of Financial
and Quantitative Analysis 48:1001–24.
Hirschey, N. 2013. Do high-frequency traders anticipate buying and selling pressure? Working Paper.
Hirshleifer, D., A. Subrahmanyam, and S. Titman. 1994. Security analysis and trading patterns when some
investors receive information before others. Journal of Finance 49:1665–98.
Ho, T., and H. Stoll. 1981. Optimal dealer pricing under transaction cost and return uncertainty. Journal of
Financial Economics 9:47–73.
Jain, P. 2005. Financial market design and the equity premium: Electronic vs. floor trading. Journal of Finance
60:2955–85.

Keim, D., and A. Madhavan. 1995. Anatomy of the trading process empirical evidence on the behavior of
institutional traders. Journal of Financial Economics 37:371–98.
———. 1997. Transactions costs and investment style: An inter-exchange analysis of institutional equity trades.
Journal of Financial Economics 46:265–92.
Kirilenko, A., A. Kyle, M. Samadi, and T. Tuzun. 2011. The flash crash: The impact of high frequency trading
on an electronic market. Working Paper.
Kyle, A. 1985. Continuous auctions and insider trading. Econometrica 53:1315–35.
Madhavan, A., and G. Sofianos. 1998. An empirical analysis of NYSE specialist trading. Journal of Financial
Economics 48:189–210.
Malinova, K., A. Park, and R. Riordan. 2012. Do Retail Traders Suffer from High Frequency Traders? Working
Paper.
Menkveld, A. 2011. High frequency trading and the new-market makers. Working Paper.
Menkveld, A., S. J. Koopman, and A. Lucas. 2007. Modeling around-the-clock price discovery for cross-listed
stocks using state space models. Journal of Business & Economic Statistics 25:213–25.
Nagel, S. 2012. Evaporating liquidity. Review of Financial Studies 25:2005–39.
O’Hara, M. 2003. Liquidity and price discovery. Journal of Finance 58:1335–54.
Pagnotta, E., and T. Philippon. 2011. Competing on speed. Working Paper.
Panayides, M. 2007. Affirmative obligations and market making with inventory. Journal of Financial Economics
8:513–42.
Petersen, M. 2009. Estimating standard errors in finance panel data sets: Comparing approaches. Review of
Financial Studies 22:435–80.
Securities and Exchange Commission. 2010. Concept release on equity market structure, Release No. 34-61358.
File No. S7-02-10.
Sofianos, G. 1995. Specialist gross trading revenues at the New York Stock Exchange. Working Paper.
Thompson, S. 2011. Simple formulas for standard errors that cluster by both firm and time. Journal of Financial
Economics 99:1–10.

2306

[10:32 9/7/2014 RFS-hhu032.tex]

Page: 2306

2267–2306

Downloaded from http://rfs.oxfordjournals.org/ at University of California, Berkeley on July 15, 2014

Jovanovic, B., and A. Menkveld. 2011. Middlemen in limit-order markets. Working Paper.
