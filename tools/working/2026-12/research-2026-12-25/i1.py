import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
IB = 'concepts/investor-behaviour.md'

# ---- Barber and Odean 2008, All That Glitters
BO08 = L('barber-odean-all-that-glitters-2008', 'Barber and Odean 2008')
add_sub(IB, 'Evidence', 'Which shares private investors buy: attention',
 'A study of three US brokers asks which shares private investors buy. Its answer is the ones that catch their attention. A buyer has thousands of shares to choose from, while a private seller chooses among the few already held, so "preferences determine choices after attention has determined the choice set" ('+BO08+', p. 1). The mean household at the large discount broker held 4.3 stocks from 1991 to 1996, and short positions were 0.29% of all positions ('+BO08+', p. 2).\n\n'
 'The measure is the buy-sell imbalance: purchases less sales, as a share of all trades in a group of stocks.\n\n'
 '- **Unusual volume.** At the large discount broker, January 1991 to November 1996, the imbalance was −18.15% for stocks in the lowest tenth by unusual trading volume and 29.50% for the highest 5%. The same rise appears at a large retail broker, 1997 to June 1999, and at a small discount broker, 1996 to June 1999 ('+BO08+', p. 13).\n'
 '- **Extreme returns, in both directions.** On the day after a stock\'s return was in the worst 5%, the large discount broker\'s customers had an imbalance of 29.38%. After the best 5% it was 23.98%, and in the eighth tenth 1.82% ('+BO08+', p. 18).\n'
 '- **News.** For stocks with a Dow Jones news story that day, the imbalance was 9.35%, against 2.70% without one ('+BO08+', p. 20).\n'
 '- **Professionals differ.** Forty-three institutional managers, January 1993 to March 1996, show no such pattern: momentum managers sold the previous day\'s losers and bought its winners, and value managers did the reverse ('+BO08+', p. 17).\n'
 '- **Not only because private investors rarely sell short.** Counting only trades in stocks the investor already owned, the imbalance still rose with volume ('+BO08+', p. 27).\n'
 '- **What it does not show.** The article measures the direction of trades and not what the purchases earned. The large discount broker\'s households are those of the 2000 study, so only the other two brokers are new samples ('+BO08+', p. 7).\n\n'
 'The second finding qualifies the common statement that people buy after rises and sell after falls. For single stocks, one day later, these customers were net buyers after large falls as well as after large rises (this page\'s reading).')
add('concepts/short-selling.md', 'Evidence',
 '- How rare it is among private investors: at a large US discount broker, 1991 to 1996, short positions were 0.29% of all positions and 0.78% by value ('+BO08+', p. 2).')

# ---- Barber and Odean 2001, Boys Will Be Boys
BO01 = L('barber-odean-boys-will-be-boys-2001', 'Barber and Odean 2001')
append_line(IB, '- **What was picked was not the problem.**',
 'A later paper on the same households qualifies the heading: the stocks they bought went on to trail the stocks they sold, by 20 basis points a month for men and 17 for women, before costs, from February 1991 to January 1997 ('+BO01+', p. 17). So the picking cost something as well, and the trading cost more.')
add_sub(IB, 'Evidence', 'The same households by gender and age',
 'A second paper splits the same broker\'s households by the gender of the person who opened the account: 29,659 men and 8,005 women ('+BO01+', p. 7). It is the same data and so the same voice as the study above, which the paper says was made "Using the same data analyzed in this paper" ('+BO01+', p. 4).\n\n'
 '- **Turnover.** From February 1991 to January 1997 the men turned over about 77% of their stock portfolio a year and the women about 53% ('+BO01+', p. 15).\n'
 '- **What it cost.** Against the portfolio each household held at the start of the year, men earned 0.221% a month less after costs and women 0.143% less ('+BO01+', p. 15). The abstract puts the shortfalls at 2.65 percentage points a year for men and 1.72 for women ('+BO01+', p. 1).\n'
 '- **Plain returns hardly differed.** Men earned 18.7% a year before costs and 16.3% after, women 18.6% and 16.9%, and none of the differences is statistically significant ('+BO01+', p. 17).\n'
 '- **Age.** Monthly turnover fell by 31 basis points for each ten years of age. Gender, marital status, age, children and income together explain 1.53% of the variation in turnover ('+BO01+', p. 20).\n'
 '- **The heaviest traders.** The most active fifth of households paid $2,849 a year for their trading, 3.9% of an average income of $74,000 ('+BO01+', pp. 27–28).\n'
 '- **What people expected.** In Gallup surveys from June 1998 to January 2000 men expected to beat the market by 2.8% and women by 2.1% ('+BO01+', p. 6).\n\n'
 'The paper reads the difference as overconfidence. It does not measure overconfidence: gender stands in for it, and who in a household placed the trades is not observed (this page\'s reading; see the limits on the source page).')

# ---- Thaler's lecture
TH = L('thaler-nobel-lecture-2017', 'Thaler lecture 2017')
add(IB, "What the committee's survey of Thaler's work adds",
 'Thaler\'s own prize lecture gives sizes the survey leaves out. It is the same line of work told by its author, so it counts as the same voice and not as a second source; it is argument and review and not a new test.\n\n'
 '- **The mug experiment of 1990.** With 44 participants and 22 mugs, about 11 trades were expected and 4, 1, 2 and 2 took place. Owners\' median asking price was $4.25 to $4.75 against buyers\' $2.25 to $2.75 ('+TH+', pp. 11–12).\n'
 '- **Winners sold first.** "Investors tend to sell winners more quickly than losers", in spite of a US tax benefit to selling losers ('+TH+', p. 7).\n'
 '- **Inertia.** In Sweden\'s Premium Pension Plan, launched in 2000, 97% of those who then chose their own funds still did so 17 years later, and under 10% of them trade in an average year ('+TH+', p. 24). This is the opposite failing from the broker\'s customers above, who traded too much (this page\'s reading).')

TAA = 'concepts/tax-advantaged-accounts.md'
add(TAA, 'How much the default decides (United States, United Kingdom, Denmark)',
 'Thaler\'s lecture of 2017 adds three figures from his own work (the same line of research as the survey, so one voice):\n\n'
 '- **Save More Tomorrow.** At one small Chicago company about 80% of the workers offered the plan joined, and after four pay rises their saving rate had gone from 3.5% to 13.6%. He gives no dates or headcount ('+TH+', p. 21).\n'
 '- **Sweden.** In the Premium Pension Plan nearly 99% of recent entrants take the default fund ('+TH+', p. 24).\n'
 '- **A default can carry risk nobody chose.** That default fund, a low-fee global index fund with over 4 million savers, took on 50% leverage in 2011. By his figure that would have meant an 82% fall in the financial crisis, and almost nobody reacted ('+TH+', pp. 24–25).')

ME = 'concepts/market-efficiency-and-return-predictability.md'
sub(ME, 'higher risk would explain it too. The paper gives no sample, period or size.',
 'higher risk would explain it too. The survey gives no sample, period or size. Thaler\'s own lecture gives the size: among New York Stock Exchange stocks ranked on five-year returns, the losers beat the market by a cumulative 46% over the next five years and the winners trailed it by 19%. It gives no sample years and no costs ('+TH+', p. 14). By the usual measure of risk the winners were the riskier group ('+TH+', pp. 14–15).')
add(ME, 'Why mispricing can last',
 '- **A named case.** On 2 March 2000 Palm closed at $95 and each share of its parent 3Com carried about 1.5 Palm shares, worth about $143, yet 3Com closed at $82, which valued the rest of 3Com at minus $23 billion. The gap lasted for months because Palm shares were hard to borrow ('+TH+', p. 16). His verdict: "Maybe given the difficulty of shorting there was no free lunch, but the market cannot possibly be called rational or efficient" ('+TH+', p. 16). See [[short-selling]].')
BHR = L('brogaard-hendershott-riordan-hft-price-discovery-2014', 'Brogaard, Hendershott and Riordan 2014')
add(ME, 'Short horizons',
 '- **Seconds.** On NASDAQ in 2008 and 2009 the order flow of 26 high-frequency firms predicted returns only briefly: the correlation was "essentially zero after two seconds" ('+BHR+', p. 9). What they earned from it was small, "approximately $0.43 per $10,000 traded" after exchange fees and before their own costs ('+BHR+', p. 24). News about the economy took seconds, not an instant, to reach prices ('+BHR+', p. 31). See [[high-frequency-trading]].')
B88 = L('berkshire-letter-1988', 'Buffett letter 1988')
add(ME, 'Behavioural findings, and one investor\'s reply',
 '- **The reply in writing, 1988.** Buffett on the academics who taught the theory: "Observing correctly that the market was frequently efficient, they went on to conclude incorrectly that it was always efficient." ('+B88+', para. 146). His evidence is his own and his teacher\'s record in arbitrage: unleveraged returns of 20% a year at Graham-Newman from 1926 to 1956 and "well over 20%" from 1956 to 1988, which he says he has not calculated exactly, against just under 10% for the general market ('+B88+', paras. 147 and 149). He concedes that "the market is reasonably efficient much of the time" ('+B88+', para. 152), and adds: "An investor cannot obtain superior profits from stocks by simply committing to a specific investment category or style." ('+B88+', para. 153). The record carries no measure of risk and is one investor\'s account of himself; the theory he attacks, always efficient, is stronger than the versions the laureates state above (this page\'s reading).')
finish()
