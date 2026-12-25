import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
DI = L('diamond-nobel-lecture-2022', 'Diamond lecture 2022')
N22 = L('nobel-2022-financial-intermediation-background', 'Nobel committee 2022')
BE = L('bernanke-nobel-lecture-2022', 'Bernanke lecture 2022')
BMA = L('frbsf-bauer-mertens-yield-curve-recessions-2018', 'Bauer and Mertens Aug 2018')
BMM = L('frbsf-bauer-mertens-yield-curve-forecasts-2018', 'Bauer and Mertens Mar 2018')
GR = L('granger-nobel-lecture-2003', 'Granger lecture 2003')
N03 = L('nobel-2003-time-series-background', 'Nobel committee 2003')
SM = L('yale-shiller-monetary-policy-2011', 'Shiller monetary policy lecture 2011')
B18 = L('berkshire-letter-2018', 'Buffett letter 2018'); B84 = L('berkshire-letter-1984', 'Buffett letter 1984')
LEV = 'concepts/leverage.md'; MB = 'concepts/market-bubbles.md'; BO = 'concepts/bonds.md'; IC = 'concepts/inflation-and-cash.md'
BT = 'concepts/backtesting-pitfalls.md'; VO = 'concepts/volatility.md'

newpage('concepts/bank-runs-and-deposit-insurance.md', '''---
type: concept
title: Bank runs and deposit insurance
aliases: ["bank run", "bank runs", "deposit insurance", "lender of last resort", "shadow banking", "credit crunch", "financial panic"]
tags: [banking, risk, cash, macro, crises]
created: 2026-12-25
updated: 2026-12-25
---

# Bank runs and deposit insurance

A bank run is a rush by depositors or other short-term lenders to get their money out before others do. Deposit insurance is a guarantee, usually by the state, that deposits will be repaid if the bank fails. The wiki's account rests on the work behind the economics prize of 2022: the prize committee's survey and the lectures of two of the three laureates, all tier 2 and all argument and review. They are American in their evidence, and none describes the Swiss scheme.

## How it works

- **Why a bank is fragile.** It funds long, illiquid loans with deposits that can be withdrawn on demand. If all withdraw, it must sell assets for far less than they bring when held to maturity ('''+N22+''', p. 10).
- **A run can feed on itself.** In the model of Diamond and Dybvig, depositors who could wait withdraw because they expect others to ('''+N22+''', pp. 24–25). In Diamond's words: "If a run is expected, the bank will fail. If the bank is expected to fail, that will cause a run." ('''+DI+''', p. 14). Deposits are paid first come, first served, and a depositor who waits while others withdraw gets nothing ('''+DI+''', pp. 12–14).
- **It does not need a bad bank.** "Even fundamentally healthy banks may get into trouble if such bank runs become widespread." ('''+N22+''', p. 6).
- **Deposit insurance.** A government guarantee of deposits removes the reason to run ('''+N22+''', pp. 25–26). It works only if the insurer can pay, which Diamond puts as needing "a very solvent government (not all governments are)" ('''+DI+''', p. 15).
- **The lender of last resort.** A central bank can stop a run by committing to lend to the bank. "The commitment to lend is necessary, but sometimes absent in practice", as with the Federal Reserve in the 1930s ('''+DI+''', p. 15). Shiller's lecture traces the practice to the Bank of England, founded in 1694, which lent to smaller banks in trouble ('''+SM+''', 03:13, 04:53, 05:24), and says the Federal Reserve, created in 1913, lends through its discount window against securities as collateral ('''+SM+''', 12:19, 14:29, 16:09).
- **Suspending withdrawals** does not reliably deter a run, since depositors may rush out before the suspension; the same holds for gates at a fund ('''+DI+''', p. 15).

## Evidence

### The 1930s

- The number of US banks operating fell by almost one half from 1929 to the end of 1933 ('''+N22+''', p. 35), and industrial output fell 46% from January 1930 to March 1933 ('''+N22+''', p. 36).
- US banks' loans fell from 0.85 of deposits in 1929 to 0.58 in January 1933, so credit shrank more than money ('''+BE+''', p. 10). The gap between the yields of lower-rated and top-rated company bonds rose from 2.5 percentage points in 1929–30 to about 8 in mid-1932 ('''+BE+''', p. 11).
- Bernanke's study of 1983, as the committee reports it: the failures cut credit to households, farmers and small firms, while large firms with access to share and bond markets were much less constrained ('''+N22+''', p. 38).

### 2007 to 2009

- "most of the runs occurred in the shadow-banking sector" ('''+N22+''', p. 52): asset-backed commercial paper, money market funds and short-term secured lending between financial firms. Those lenders were outside deposit insurance, and so was banks' wholesale funding ('''+N22+''', p. 53).
- US asset-backed commercial paper outstanding fell 20% in August 2007 alone and 30% by the end of 2007 ('''+BE+''', p. 18). In the run on secured lending, lenders demanded more collateral until the weakest firms could not borrow even against Treasury securities ('''+BE+''', p. 19).
- Runs on money market funds in 2008 were larger and faster in funds for institutions than in funds for retail investors holding very similar assets, in a study Diamond cites ('''+DI+''', p. 16).
- The United States lost fewer than 1.2 million jobs from January to August 2008 and nearly 5.4 million from September 2008 to April 2009, after the panic ('''+BE+''', pp. 21–22). After 2008 lending volumes "did not recover until 2010" ('''+N22+''', p. 51).

### Not only banks

Diamond lists runs on money market mutual funds in 2008 and March 2020, on Lehman Brothers in 2008, on asset-backed commercial paper in 2007 and on two stablecoins in 2022 ('''+DI+''', p. 14). His general statement: "The only contract that is free of runs is one where the payoffs are identical to the asset liquidation payoffs on both dates" ('''+DI+''', p. 22). A claim that cannot be run on offers no more liquidity than the assets behind it (this page's reading).

## Criticisms and limits

- **Insurance has a cost.** "Deposit insurance does not always work as intended." ('''+N22+''', p. 60): it can tempt banks to gamble at taxpayers' expense ('''+N22+''', pp. 60–61).
- **Risk moves.** With banks insured and regulated, "run risk migrates out of the regulated and insured sector to shadow banks" ('''+DI+''', p. 15).
- **Unsettled.** How to regulate finance "is a question that is actively debated to this day" ('''+N22+''', p. 61). Diamond's own line: "One should not simply outlaw short-term debt nor leave it as an unregulated choice of financial intermediaries" ('''+DI+''', p. 24).
- **The laureates are parties.** Bernanke chaired the Federal Reserve in the crisis whose handling he grades, and the committee's verdict on 2007 to 2009 rests on his own study ('''+N22+''', pp. 52 and 55). Diamond reviews his own models.
- **What is missing.** No source names any scheme's coverage limit. Switzerland appears only as an unlabelled bar in one chart of the survey. The lectures were finished in 2023 or later and do not cover the bank failures of March 2023.

## In practice

What the sources imply for money a saver calls safe (this page's reading):

- A deposit is only as safe as the bank plus the insurance behind it, and the insurance only as good as the state behind that.
- A money market fund is not a deposit. Such funds had runs in 2008 and in March 2020 and are outside deposit insurance. Creators on [[inflation-and-cash]] name them for money needed soon.
- The wiki cannot say what applies to a Swiss resident's deposits, at a Swiss bank or at a foreign broker: no source on the Swiss scheme has been read.

## Gaps

- The Swiss deposit protection scheme: who runs it, what it covers and up to what amount, and how cash held at a broker is treated.
- The events of March 2023, in the United States and in Switzerland, from official reports.
- The studies behind the lectures, above all Bernanke's of 1983 and 2018.

## Related

- [[inflation-and-cash]]
- [[leverage]]
- [[bonds]]
- [[market-bubbles]]
- [[yield-curve-spread]]
''')

# ---- leverage
add(LEV, "A company's debt: Miller's account",
 '> [!warning] Conflict\n> Miller counts the costs of financial distress as mainly private. For banks and their borrowers the work behind the 2022 prize says otherwise. Bernanke argues that where lenders and borrowers are not equally informed, a forced transfer of assets destroys value ('+BE+', p. 13), and that borrowers\' distress deepened and prolonged the Depression ('+BE+', pp. 12 and 14). The committee\'s survey limits the proposition Miller shared his prize for to a world without such frictions ('+N22+', pp. 18–19). Miller writes about non-financial companies and Bernanke about banks, so both can hold in part. Where they overlap, on the 1930s, the later work is the stronger: it rests on published studies, and Miller\'s lecture is argument without data.')
add_sub(LEV, 'Evidence', 'The lender\'s side: short-term debt and forced sales',
 '- **Short-term debt is where crises start.** Diamond: financial crises in the private sector are "always due to the problems of short-term debt" ('+DI+', p. 14), and short-term creditors can force the liquidation of a borrower that is worth more as a going concern ('+DI+', p. 22).\n'
 '- **Collateral calls.** In the run on secured lending of 2007 and 2008, lenders demanded more collateral until the weakest firms could not borrow even against Treasury securities, and forced sales widened the yield gaps on nearly all private credit ('+BE+', p. 19). Falling collateral values and forced sales feed each other ('+N22+', pp. 48 and 57).\n'
 '- **Debt deflation.** In the Depression falling prices raised the real burden of debt on borrowers who had geared up beforehand ('+N22+', pp. 37–38).\n'
 '- These are accounts of banks, dealers and companies. They describe the same mechanism as an investor\'s margin call at a larger scale (this page\'s reading); the wiki still has no data on investors who borrow. See [[bank-runs-and-deposit-insurance]].')
add(LEV, 'What Buffett says',
 '- In his letter for 2018: "We use debt sparingly", because "At rare and unpredictable intervals, however, credit vanishes and debt becomes financially fatal." ('+B18+', p. 9).')

# ---- market bubbles
after(MB, '- **A dissent on debt and crashes.**',
 '\n> [!warning] Conflict\n> On the Depression, later work contradicts Miller. The 2022 prize survey leaves aside what started it, and says that the deposits of failed banks and the liabilities of failing businesses explain most of the fall in output, with money alone a modest part ('+N22+', p. 38). Bernanke writes that "it is difficult to defend the strict monetarist view that declines in the money stock were the only reason for the Depression" ('+BE+', p. 14). Both are tier 2 and rest on published studies; Miller\'s lecture of 1990 is argument without data and is the weaker on this point. Bernanke keeps money as a contributing cause, and he is one side of the dispute.\n')
add(MB, 'Signs that sources name',
 'The sign "a favourable economy and easy money" has a tier 2 description in the survey for the 2022 economics prize: crises tend to follow a credit boom after a long rise in asset prices ('+N22+', p. 48). Before 2007 it lists fast-rising house prices, "very high levels of household indebtedness" and short-term debt that needed constant renewal ('+N22+', p. 50). The survey tests no predictor and gives no threshold.')
add(MB, "How bubbles end, by the sources' accounts",
 '- **Through credit, on Bernanke\'s account.** The US house price index peaked in mid-2006 and the economy grew near trend for two more years; the collapse of output came with the panic among lenders in autumn 2008 ('+BE+', pp. 16 and 21–22). He argues that falling prices alone are too small a cause and that the damage runs through the credit system. He chaired the Federal Reserve at the time, so this is a participant\'s reading. See [[bank-runs-and-deposit-insurance]].')

# ---- bonds
add_sub(BO, 'How it works', 'The yield curve',
 'The yield curve is "the graph of interest rates across all available maturities", and a term spread is "the difference between a long-term and a short-term interest rate" ('+BMA+', paras. 6 and 8). The curve is inverted "when short-term interest rates are higher than long-term rates" ('+BMA+', para. 8). A long-term rate can be read as the short-term rates expected over the bond\'s life plus a term premium for holding it ('+BMM+', para. 22). What an inversion has meant for the US economy is on [[yield-curve-spread]].')
add(BO, 'Evidence',
 '- **Credit spreads in a crisis.** The gap between the yields of lower-rated (Baa) and top-rated (Aaa) US company bonds rose from 2.5 percentage points in 1929–30 to about 8 in mid-1932 ('+BE+', p. 11). After 2008, bond markets recovered sooner than bank lending ('+N22+', p. 54).\n'
 '- **A safe label can fail.** In the housing crisis of 2008–09 mortgage defaults became highly correlated and "senior mortgage-backed securities became, unexpectedly, much riskier" ('+DI+', p. 11). Shiller, in a lecture of April 2011: "some AAA securities lost almost everything" ('+SM+', 50:55).')

# ---- inflation and cash
append_line(IC, '- **Insurance.** Tilbury names US banks',
 'What such insurance is for, and its limit: it removes a depositor\'s reason to join a run, and works only if the insurer can pay, which Diamond puts as needing "a very solvent government (not all governments are)" ('+DI+', p. 15). See [[bank-runs-and-deposit-insurance]].')
append_line(IC, '- **Money needed soon:**',
 'A money market fund is not a deposit: such funds had runs in 2008 and in March 2020 ('+DI+', p. 14) and are outside deposit insurance ('+N22+', pp. 52–53).')
add(IC, 'Inflation figures and examples',
 '- **A dated forecast, kept as one.** In February 1985 Buffett wrote: "We believe substantial inflation lies ahead, although we have no idea what the average rate will turn out to be." ('+B84+', para. 115). He added that "there is not much to choose between bonds and stocks (as a class) when annual inflation is in the 5%-10% range", and that in runaway inflation shares would lose heavily and bonds already issued far more ('+B84+', para. 117).\n'
 '- **How a central bank answers inflation.** In Shiller\'s account, when inflation built up "the Fed would raise interest rates, and the higher interest rates would cool down the economy" ('+SM+', 24:10). On 1 April 2011 the federal funds rate was 0.13% with unemployment at 8.8% ('+SM+', 32:49, 33:22). The lecture states no inflation target.')

# ---- backtesting pitfalls: spurious relations
add_sub(BT, 'How it works', 'Two wandering series that seem related',
 'A pitfall from the statistics of time series, which the trading sources on this page do not name. Granger and Newbold found "in a small simulation published in 1974" that a regression of one independent wandering series on another very often seems to find a relationship, "whereas in fact there was none" ('+GR+', p. 4). The series were independent random walks, yet a zero coefficient "was rejected much more frequently than standard theory predicts" ('+N03+', p. 5).\n\n'
 '- **The usual cure and its cost.** Stating the relation in changes instead of levels avoids the false finding and loses any long-run relation between the levels ('+N03+', pp. 5–6).\n'
 '- **When a relation in levels is real.** Two series are cointegrated when each wanders but one minus a fixed multiple of the other does not. "Most pairs of integrated series will not have the property, so that cointegration should be considered as a surprise when it occurs" ('+GR+', p. 2).\n'
 '- **A gap can stay open.** Where adjusting has a cost, "an adjustment will not occur unless the deviation from the equilibrium or desired value exceeds a certain threshold value" ('+N03+', p. 10). For exchange rates against relative prices, "Typical results suggest half-lives of deviations from PPP of between 3 and 7 years" ('+N03+', p. 12).\n'
 '- **Tests can fail to decide.** On the survey\'s own yen and dollar data neither the presence nor the absence of such a relation is rejected: "The results are sensitive to the choice of null hypothesis" ('+N03+', p. 14).\n\n'
 'Prices of two shares, or a price and an indicator, are wandering series of this kind, so a rule tested on their levels can pass for these reasons alone. That link to trading rules is this page\'s reading: neither source discusses backtests, pairs of shares or costs.')

# ---- volatility
add(VO, 'Evidence',
 '- **A second fitted example.** A standard model of changing volatility (GARCH) fitted to 2,000 daily S&P 500 returns from 16 May 1995 to 29 April 2003 put weights of 0.091 on the latest squared surprise and 0.899 on the previous day\'s variance: "90% of a variance shock remains the next day, and the half-life equals six days" ('+N03+', p. 17).\n'
 '- **What that does to a risk figure.** With that model the largest one-day loss expected 99 days in 100 on $1,000,000 in the S&P 500 was $12,400 for 5 September 1995 and $61,500 for 1 August 2002, five times as much for the same holding. The survey calls its own example "artificial", because the model was fitted on data that ran to April 2003 ('+N03+', p. 23).')
add(VO, 'Criticisms and limits',
 '- **Volatility can be forecast far better than returns.** Granger: "Much less forecastable are inflation rates and returns from speculative markets, such as stocks, bonds, and exchange rates" ('+GR+', p. 5). Neither prize text reports an out-of-sample score for any volatility forecast.')
finish()
