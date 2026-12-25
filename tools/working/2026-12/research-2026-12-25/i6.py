import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
BMA = L('frbsf-bauer-mertens-yield-curve-recessions-2018', 'Bauer and Mertens Aug 2018')
BMM = L('frbsf-bauer-mertens-yield-curve-forecasts-2018', 'Bauer and Mertens Mar 2018')
B84 = L('berkshire-letter-1984', 'Buffett letter 1984'); B88 = L('berkshire-letter-1988', 'Buffett letter 1988')
B11 = L('berkshire-letter-2011', 'Buffett letter 2011'); B12 = L('berkshire-letter-2012', 'Buffett letter 2012')
B18 = L('berkshire-letter-2018', 'Buffett letter 2018'); B24 = L('berkshire-letter-2024', 'Buffett letter 2024')
SS = L('yale-shiller-corporate-stocks-2011', 'Shiller stocks lecture 2011')
DBG = L('swiss-direct-federal-tax-act-2026', 'Direct Federal Tax Act 2026')
STHG = L('swiss-tax-harmonisation-act-2025', 'StHG')
BH = 'entities/berkshire-hathaway.md'; WB = 'entities/warren-buffett.md'; SP = 'entities/s-and-p-500.md'
BR = 'concepts/bank-runs-and-deposit-insurance.md'; MB = 'concepts/market-bubbles.md'

# two wordings from the last script, made exact
sub(BR, 'The lectures were finished in 2023 or later and do not cover the bank failures of March 2023.',
 'The survey is dated October 2022, and Diamond\'s lecture, finished in 2023 or later, names no run after 2022: the bank failures of March 2023 are not covered.')
sub(MB, 'the collapse of output came with the panic among lenders in autumn 2008',
 'most of the job losses came from September 2008 on, after the panic among lenders')

# ---- indicator: the yield curve spread
newpage('indicators/yield-curve-spread.md', '''---
type: indicator
title: Yield curve spread (US Treasury, long rate minus short rate)
aliases: ["yield curve", "term spread", "yield curve inversion", "inverted yield curve", "10-year minus 3-month spread", "10-year minus 2-year spread"]
category: macro
data_source:
series_id:
frequency: monthly
tracked: false
tags: [macro, bonds, recession, united-states]
created: 2026-12-25
updated: 2026-12-25
---

# Yield curve spread (US Treasury, long rate minus short rate)

## Definition

A term spread is "the difference between a long-term and a short-term interest rate"; the yield curve is "the graph of interest rates across all available maturities", and it is inverted "when short-term interest rates are higher than long-term rates" ('''+BMA+''', paras. 6 and 8).

Several spreads are in use: the ten-year Treasury yield minus the three-month yield, the academic benchmark; ten-year minus two-year, the commentators' usual choice; and a short-horizon measure built from forward rates ('''+BMA+''', para. 8). An earlier letter by the same authors used ten-year minus one-year ('''+BMM+''', para. 10).

## Readings quoted by sources

| Date | Spread | Reading | Source |
|---|---|---|---|
| End of February 2018 | Ten-year minus one-year | 0.8% | '''+T('frbsf-bauer-mertens-yield-curve-forecasts-2018', 'Bauer and Mertens Mar 2018')+''', para. 8 |
| End of July 2018 | Ten-year minus three-month | "slightly below 1%"; no spread was inverted | '''+T('frbsf-bauer-mertens-yield-curve-recessions-2018', 'Bauer and Mertens Aug 2018')+''', paras. 9 and 20 |

The wiki holds no reading after July 2018 and nothing on what followed.

## Why it matters

- **The record.** On the ten-year minus one-year spread from January 1955 to February 2018, a rule that predicts a recession within two years of a negative spread "has correctly signaled all nine recessions since 1955 and had only one false positive, in the mid-1960s, when an inversion was followed by an economic slowdown but not an official recession". The delay "has ranged between 6 and 24 months" ('''+BMM+''', para. 10).
- **Which spread.** On US monthly data from January 1972 to July 2018, predicting recession 12 months ahead, four spreads score between 0.85 and 0.89 on a measure where 0.5 is a coin toss, with ten-year minus three-month ahead "by a slight margin" ('''+BMA+''', paras. 12–13). The authors conclude that "the best summary measure is the spread between the ten-year and three-month yields" ('''+BMA+''', para. 22).
- **Adjusting it does not help.** A spread with the term premium taken out "is a less accurate predictor of recessions than the observed unadjusted term spread" ('''+BMA+''', para. 17).

## How to read it

- **The sign matters more than the level.** The best threshold is very close to zero: "a negative term spread is much more worrisome for the economic outlook than a low but positive term spread" ('''+BMM+''', para. 15).
- **As a probability.** A statistical model gives a recession probability of 24% at a spread of zero, and gave 11% for February 2018 ('''+BMM+''', para. 16).
- **It is slow.** A recession followed an inversion by six months to two years in the record above.

## Caveats

- **Not a cause.** The relationship "does not tell us much about the fundamental causes of recessions or even the direction of causation" ('''+BMA+''', para. 21).
- **Nine recessions is a small sample**, and the preference for one spread over another rests on differences the authors themselves call small.
- **Nothing on markets.** Neither letter mentions shares, share prices, returns or what an investor should do. Reading a recession signal as a signal for share prices is a step no source here takes.
- **United States only.** The letters assert that the pattern holds elsewhere, citing a study of 1997, and name no country. Nothing is said on Switzerland.
- **Who writes.** The authors are staff of a Federal Reserve Bank, and the Federal Reserve sets the short rate that forms one leg of the spread.

## Gaps

- A data source and series for the two yields, which the letters do not name, and readings after July 2018.
- What happened after the inversions of 2019 and 2022 (unsourced that they occurred; no ingested source covers them).
- A study of the spread and later share returns.
- A Swiss or euro-area equivalent.

## Related

- [[bonds]]
- [[bank-runs-and-deposit-insurance]]
- [[s-and-p-500-pe-ratio]]
- [[buffett-indicator]]
- [[market-bubbles]]
''')

# ---- new page: dividends and buybacks
newpage('concepts/dividends-and-buybacks.md', '''---
type: concept
title: Dividends and buybacks
aliases: ["dividend", "dividends", "share buyback", "share repurchase", "buybacks", "payout policy", "retained earnings", "dilution"]
tags: [fundamental, companies, income, tax]
created: 2026-12-25
updated: 2026-12-25
---

# Dividends and buybacks

The two ways a company hands money to its shareholders: a dividend is cash paid on every share, and a buyback is the company buying its own shares, which leaves fewer shares to own the same business. The wiki holds one investor's framework, written across four of his shareholder letters, and one university lecture. It holds no data on what either has earned investors, and the tax statements in both are American.

## How it works

- **A dividend is a decision.** "A dividend is paid to shareholders when the board of directors decides to do it." ('''+SS+''', 30:08). No law requires one ('''+SS+''', 31:13).
- **What the price does.** When a dividend is paid the price "should fall by the amount they paid out divided by the number of shares" ('''+SS+''', 33:18). "Except maybe for some second-order effects, it doesn't matter whether you buy before or after a dividend." ('''+SS+''', 34:49).
- **A buyback is the mirror of issuing shares.** "Dilution refers to what happens when a company issues more shares." ('''+SS+''', 46:43). "The opposite of dilution occurs when the company buys back its shares." ('''+SS+''', 48:15). For the shareholder, "It's the same as getting a dividend." ('''+SS+''', 50:22).
- **How boards behave.** In Shiller's retelling of a classic study, boards "have a target payout ratio of earnings" and say "one thing we don't ever want to do is cut our dividends" ('''+SS+''', 56:21, 55:50). Buffett says the same from the other side: "Shareholders of public corporations understandably prefer that dividends be consistent and predictable." ('''+B84+''', para. 132).

## Evidence

No source in the wiki measures returns. What follows is Buffett's reasoning about when a company should keep its earnings, pay them out or buy back shares (tier 2 for his own reasoning; he is the chairman defending his company's policy of paying no dividend).

### When to keep the money

- **The test.** "Unrestricted earnings should be retained only when there is a reasonable prospect - backed preferably by historical evidence or, when appropriate, by a thoughtful analysis of the future - that for every dollar retained by the corporation, at least one dollar of market value will be created for owners." ('''+B84+''', para. 123).
- **Where it fails.** Where a strong core business hides poor use of the rest, earnings should be kept only for that business, "with the balance paid in dividends or used to repurchase stock" ('''+B84+''', para. 131).
- **Berkshire's own case.** It keeps all earnings while a retained dollar is expected to create a dollar of market value, judged on a five-year rolling average, and would otherwise pay out ('''+B84+''', para. 135).
- **His order of uses**, in the letter for 2012: the company's own businesses first, then acquisitions, then buybacks, then dividends ('''+B12+''', pp. 18–19).

### When a buyback helps

- "When companies with outstanding businesses and comfortable financial positions find their shares selling far below intrinsic value in the marketplace, no alternative action can benefit shareholders as surely as repurchases." ('''+B84+''', para. 19). The endorsement "is limited to those dictated by price/value relationships" ('''+B84+''', para. 20).
- Two conditions in the letter for 2011: the company has ample funds for its needs, and the stock sells at a material discount to a conservative estimate of [[intrinsic-value|intrinsic value]] ('''+B11+''', p. 5).
- The other side of the test: "Value is destroyed when purchases are made above intrinsic value." ('''+B12+''', p. 19).
- Berkshire's own ceiling was 110% of book value from September 2011 ('''+B11+''', p. 5) and 120% from December 2012, a year in which it spent $1.3 billion on its shares ('''+B12+''', pp. 2 and 18). By the letter for 2018 it expected to be "a significant repurchaser of its shares", at prices above book value and below his estimate of intrinsic value ('''+B18+''', pp. 2 and 6).

### Selling shares instead of receiving a dividend

In an example in the letter for 2012, a company earns 12% on its net worth and its shares sell at 125% of it. An owner who sells 3.2% of his shares each year ends, after ten years, with about 4% more cash and more capital than under a policy of paying out a third of earnings ('''+B12+''', p. 19). His tax point: "Under the dividend program, all of the cash received by shareholders each year is taxed whereas the sell-off program results in tax on only the gain portion of the cash receipts." ('''+B12+''', p. 20). The example assumes 12% for ever and a premium that never changes, and it is before tax and selling costs. At a price equal to net worth the advantage disappears (the source page's arithmetic).

## Criticisms and limits

- **One interested voice.** Every argument above for keeping earnings comes from a chairman whose company keeps them. He states no case for paying a dividend beyond the failure of his test.
- **The test depends on a number nobody can check.** A buyback is good below intrinsic value and bad above it, and intrinsic value is an estimate he calls subjective.
- **Neither good nor bad in itself.** Shiller: "Dilution and repurchase are neither good nor bad. It depends on circumstances." ('''+SS+''', 50:22).
- **Tax differs by country.** Shiller says that dividends were once taxed above capital gains, "so there was an advantage to share repurchases", but "now the tax rate on dividends and the tax rate on capital gains is the same" ('''+SS+''', 49:17–49:47). That describes the United States in 2011.
- **Thin on figures.** The lecture's one payout figure is that companies "used to be typically 60% to 70%" around 1900, with no source or country ('''+SS+''', 58:32). The wiki has no dividend yield series and no measure of how large buybacks are.

## Switzerland

- For direct federal tax, gains on the sale of private assets are tax-free ('''+DBG+''', para. 75), while dividends are taxable income; see [[etfs-for-european-investors]] and [[withholding-tax]]. The act that frames cantonal taxes likewise exempts gains on movable private assets ('''+STHG+''', para. 52).
- So the gap between a dividend and a sale of shares is wider for a Swiss private investor than the American one Buffett describes: here the sale is untaxed, not taxed on the gain only (this page's reading). The exemption ends where trading counts as a business; see [[professional-securities-trading-switzerland]].
- Not in any source: how a Swiss resident is taxed when a company buys back its own shares, and how foreign tax withheld on dividends compares with the cost of holding a fund that reinvests them.

## In practice

The wiki records the reasoning and does not rank shares that pay dividends against shares that do not. Creators' claims about living off dividends are on [[stock-return-skew]] and [[index-funds]] where sources make them.

## Gaps

- Evidence: long-run returns of high-dividend shares, of companies that buy back, and the share of total return that came from dividends.
- The dividend-irrelevance argument of Modigliani and Miller in a source; the lecture does not name it.
- A dividend yield series for an index, as a possible indicator page.
- The Swiss tax treatment of buybacks and of fund distributions in detail.

## Related

- [[intrinsic-value]]
- [[value-investing]]
- [[berkshire-hathaway]]
- [[withholding-tax]]
- [[etfs-for-european-investors]]
- [[compounding]]
''')

# ---- Berkshire Hathaway
sub(BH, 'ran in every source read here, the latest of them his letter for 2017.', 'ran in every source read here, the latest of them his letter for 2024, dated February 2025.')
sub(BH, 'It holds twelve of his letters to shareholders, nine of which supply figures below,', 'It holds seventeen of his letters to shareholders, twelve of which supply figures below,')
add(BH, 'As Buffett states them in the lecture',
 '> [!warning] Conflict\n> In the lecture Buffett says Berkshire has never distributed anything to its shareholders. His letter for 2024 records one cash dividend, paid on 3 January 1967 ('+B24+', p. 6). The letter is the stronger source: his own dated writing against a remark in a talk. The remark holds if it is read as no dividend since then.')
sub(BH, 'This had changed by 2024: see below.', 'This had changed by the end of 2018, when Berkshire held 5.4% of Apple at a cost of $36,044 million ('+B18+', p. 11): see below.')
sub(BH, "The creator's totals and his end date still have no source.", "The creator's totals are those of the performance table in the letter for 2024: 5,502,284% for Berkshire's share against 39,054% for the S&P 500 with dividends, from 1964 to 2024, which is 19.9% against 10.4% a year ("+B24+", p. 15).")
sub(BH, '- Dividend and buyback policy today.', '- Dividend and buyback policy after 2018. The letters for 1984, 2011, 2012 and 2018 give it to then; see [[dividends-and-buybacks]].')
sub(BH, '- The return of the share against the S&P 500 after 2014.', '- The return of the share against the S&P 500 year by year after 2014. The letter for 2024 gives 19.9% a year for 1965 to 2024, against 10.4% for the index.')
sub(BH, '- Who runs the company now.', '- Who runs the company after February 2025, when Buffett wrote that Greg Abel would soon replace him as chief executive.')
add(BH, "From the shareholder letters and the owner's manual",
 'Later letters, read on 25 December 2026, add:\n\n'
 '- **Results to 2012, 2018 and 2024.** In 2012 book value per share rose 14.4% against 16.0% for the S&P 500 with dividends, and from 1965 to 2012 it compounded at 19.7% a year against 9.4% ('+B12+', p. 1). In 2018 book value per share rose 0.4% and the share 2.8% while the index lost 4.4%; from 1965 to 2018 the rates are 18.7%, 20.5% and 9.7% a year, and he drops book value as his yardstick ('+B18+', pp. 1–2). In 2024 the share rose 25.5% against 25.0% for the index ('+B24+', p. 15).\n'
 '- **Reported earnings and a new rule.** Earnings for 2018 were $4.0 billion against operating earnings of $24.8 billion, after a $20.6 billion fall in unrealised gains that a new accounting rule put into earnings; he says the rule makes the bottom line useless for analysis ('+B18+', p. 2).\n'
 '- **Buybacks.** The ceiling went from 110% to 120% of book value in December 2012 ('+B12+', pp. 2 and 18). See [[dividends-and-buybacks]].\n'
 '- **Succession.** "At 94, it won\'t be long before Greg Abel replaces me as CEO and will be writing the annual letters." ('+B24+', p. 2). No date is given.\n'
 '- **Shares and cash at the end of 2024.** Listed holdings fell from $354 billion to $272 billion in 2024, yet "the great majority of your money remains in equities" ('+B24+', p. 7). The letter gives no figure for cash; the letter for 2018 gives $112 billion at the end of that year ('+B18+', p. 5).\n'
 '- **Japan.** The five Japanese trading companies, bought from July 2019, had cost $13.8 billion and were worth $23.5 billion at the end of 2024, with yen borrowing set against them ('+B24+', pp. 10–11).\n'
 '- **Tax and size.** Berkshire paid the US tax authority $26.8 billion in 2024, by his account about 5% of all US corporate income tax ('+B24+', pp. 5–6), and it has 189 subsidiaries ('+B24+', p. 6).\n'
 '- **Not flattering by decade.** By the source pages\' arithmetic from the letters\' own tables, the share trailed the index over 2009 to 2018 and over 2015 to 2024.')

# ---- Warren Buffett
sub(WB, 'headed [[berkshire-hathaway|Berkshire Hathaway]] in every source read here, the latest of them his letter for 2017.', 'headed [[berkshire-hathaway|Berkshire Hathaway]] in every source read here, the latest of them his letter for 2024, dated 22 February 2025.')
sub(WB, "twelve letters to Berkshire's shareholders and the owner's manual", "seventeen letters to Berkshire's shareholders and the owner's manual")
sub(WB, "Twelve of Berkshire's yearly letters are read, for 1987, 1992, 1993, 1996, 2002, 2005, 2008, 2011, 2013, 2014, 2016 and 2017,", "Seventeen of Berkshire's yearly letters are read, for 1984, 1987, 1988, 1992, 1993, 1996, 2002, 2005, 2008, 2011, 2012, 2013, 2014, 2016, 2017, 2018 and 2024,")
sub(WB, '- His present role at Berkshire. No ingested source states it.', '- His role at Berkshire after February 2025. On 22 February 2025 he was chief executive and chairman and wrote that Greg Abel would soon replace him as chief executive, without a date ('+B24+', p. 2).')
add(WB, 'In his shareholder letters',
 '- **Holding period.** "when we own portions of outstanding businesses with outstanding managements, our favorite holding period is forever" ('+B88+', para. 100).\n'
 '- **Arbitrage and efficient markets, 1988.** He describes Berkshire\'s arbitrage in announced deals, about $78 million before tax in 1988 on about $147 million of average funds ('+B88+', paras. 113 and 134–136), and uses that record against the theory that markets are always efficient. See [[market-efficiency-and-return-predictability]].\n'
 '- **Keeping or paying out earnings.** The test of one dollar of market value for each dollar retained is set out in the letter for 1984. See [[dividends-and-buybacks]].\n'
 '- **Mistakes.** "The cardinal sin is delaying the correction of mistakes"; of buying Berkshire itself he writes that it "was a mistake – my mistake" ('+B24+', pp. 1 and 5).\n'
 '- **Not timing.** "The risks of being out of the game are huge compared to the risks of being in it." ('+B12+', p. 5). See [[time-in-the-market]].')

# ---- S&P 500
after(SP, '| 1965 to an unstated date |',
 '| 1965 to 2018 | 9.7% a year, with dividends | Performance table in Buffett\'s letter for 2018 | '+T('berkshire-letter-2018', 'Buffett letter 2018')+', pp. 1–2 |\n'
 '| 1965 to 2024 | 10.4% a year and 39,054% in total, with dividends. The creator\'s total in the row above is this figure rounded | Performance table in Buffett\'s letter for 2024 | '+T('berkshire-letter-2024', 'Buffett letter 2024')+', p. 15 |\n'
 '| 11 March 1942 to 31 January 2019 | 11.8% a year with dividends reinvested, before tax | One start date Buffett chose; no fees | '+T('berkshire-letter-2018', 'Buffett letter 2018')+', p. 12 |\n'
 '| 2023 and 2024 | Up 26.3% and 25.0%, with dividends | Performance table in Buffett\'s letter for 2024 | '+T('berkshire-letter-2024', 'Buffett letter 2024')+', p. 15 |')

# ---- value investing and intrinsic value
add('concepts/value-investing.md', 'When he sells and when he does not',
 '- **In the letter for 1988:** "when we own portions of outstanding businesses with outstanding managements, our favorite holding period is forever" ('+B88+', para. 100). The same letter reports large gains from short-term arbitrage in announced deals, so the sentence is about one kind of holding and not all of Berkshire\'s activity (this page\'s reading).')
add('concepts/intrinsic-value.md', 'The definition',
 '- **In dividend form, from a lecture.** "The price ought to be -- and we\'ll question this later -- the present value of expected future dividends." ('+SS+', 32:15). His reservation is the gap between what a share should be worth and how prices are set, which this page takes up under Grantham\'s objection.\n'
 '- **Its use as a test.** Buffett makes it the test for a buyback: sensible below a conservative estimate of intrinsic value, and "Value is destroyed when purchases are made above intrinsic value." ('+B12+', p. 19). See [[dividends-and-buybacks]].')
finish()
