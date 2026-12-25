import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
AR = L('berkshire-annual-report-2025', 'Berkshire annual report 2025')
ART = T('berkshire-annual-report-2025', 'Berkshire annual report 2025')
BH='entities/berkshire-hathaway.md'; WB='entities/warren-buffett.md'; LEV='concepts/leverage.md'; VI='concepts/value-investing.md'; IC='concepts/inflation-and-cash.md'; DB='concepts/dividends-and-buybacks.md'

sub(BH, 'The company [[warren-buffett|Warren Buffett]] ran in every source read here, the latest of them his letter for 2024, dated February 2025.',
 'The company [[warren-buffett|Warren Buffett]] ran as chief executive until the end of 2025. The board appointed Greg Abel in May 2025 and he became chief executive on 1 January 2026; Buffett, aged 95, remains chairman ('+AR+', pp. 51 and 58).')
sub(BH, 'The wiki holds no filing or annual report for it. It holds seventeen', 'The wiki holds one annual report with audited accounts, for 2025, read in part. It also holds seventeen')
add_sub(BH, 'Key facts', 'From the annual report for 2025',
 'The report holds the accounts audited by Deloitte and, for the first time, a letter by Greg Abel instead of Buffett (tier 1 for the accounts; the letter and the management discussion are the company\'s own account). 96 of its 154 pages were read. All figures are as of 31 December 2025 or for the year 2025.\n\n'
 '| Fact | Figure | Source |\n|---|---|---|\n'
 '| Chief executive | Greg Abel from 1 January 2026; Buffett chairman | '+ART+', pp. 51 and 58 |\n'
 '| Cash, cash equivalents and US Treasury bills, net of unsettled purchases | $369.0 billion | '+ART+', p. 81 |\n'
 '| Listed shares | Worth $297.8 billion, at a cost of $85.4 billion | '+ART+', p. 105 |\n'
 '| Five largest holdings | American Express, Apple, Bank of America, Coca-Cola and Chevron: 65% of that value | '+ART+', p. 106 |\n'
 '| Japanese trading houses | Cost $15.4 billion, worth $35.4 billion | '+ART+', p. 20 |\n'
 '| Shares bought and sold in 2025 | $16.9 billion bought, $30.7 billion sold | '+ART+', p. 81 |\n'
 '| Buybacks | "There were no share repurchases in 2025." | '+ART+', p. 81 |\n'
 '| Dividend | "Berkshire has not declared a cash dividend since 1967." | '+ART+', p. 58 |\n'
 '| Insurance float | About $176 billion, at negative cost in each of 2023 to 2025 | '+ART+', p. 67 |\n'
 '| Debt | The parent owed $22.7 billion; the railroad\'s $24.1 billion and the utilities\' $59.3 billion are not guaranteed by it | '+ART+', p. 81 |\n'
 '| Net earnings | $67.0 billion in 2025 against $89.0 billion in 2024, after $8.3 billion of write-downs on Kraft Heinz and Occidental | '+ART+', p. 60 |\n'
 '| The share against the index | Up 10.9% in 2025 against 17.9% for the S&P 500 with dividends; 19.7% against 10.5% a year over 1965 to 2025 | '+ART+', p. 24 |\n\n'
 '- **Abel on cash.** "We will always aim for ownership of productive businesses over U.S. Treasuries." ('+AR+', p. 9).\n'
 '- **On Buffett.** Abel writes that he is "in the office five days a week" ('+AR+', p. 5).\n'
 '- **What the report settles about the tier 4 figures below.** The cash figure a creator quoted for early 2025, $347.7 billion, lies between the year-end figures for 2024 and 2025 and is plausible but not confirmed for its quarter. A script\'s figure of over $150 billion is far below both. Its statement that the parent has no meaningful debt is contradicted by $22.7 billion of parent debt, set against far larger cash. The lecture\'s remark that stocks are rarely sold sits badly with $30.7 billion of sales in 2025.')
sub(BH, '- Dividend and buyback policy after 2018. The letters for 1984, 2011, 2012 and 2018 give it to then; see [[dividends-and-buybacks]].',
 '- Whether the buyback policy changed under the new chief executive. The letters for 1984, 2011, 2012 and 2018 give the policy and the report for 2025 the fact that nothing was bought back that year; see [[dividends-and-buybacks]].')
sub(BH, '- Who runs the company after February 2025, when Buffett wrote that Greg Abel would soon replace him as chief executive.',
 '- The 58 pages of the report for 2025 that were not read: the notes on segments, tax and contingencies, and the discussion by business. Not in the report at all: the share price at year-end and book value per share.')
sub(WB, 'An investor who headed [[berkshire-hathaway|Berkshire Hathaway]] in every source read here, the latest of them his letter for 2024, dated 22 February 2025.',
 'An investor who headed [[berkshire-hathaway|Berkshire Hathaway]] as chief executive until the end of 2025 and, aged 95, remains its chairman; Greg Abel became chief executive on 1 January 2026 ('+AR+', pp. 51 and 58). His last letter as chief executive is the one for 2024, dated 22 February 2025.')
before(WB, '- His role at Berkshire after February 2025.', '- His own words after he stepped down. The report for 2025 carries Abel\'s letter and none by Buffett; it says that his shares go to philanthropy over about ten years after his death ('+AR+', p. 5).')
sub(WB, '- His role at Berkshire after February 2025. On 22 February 2025 he was chief executive and chairman and wrote that Greg Abel would soon replace him as chief executive, without a date',
 '- What he still decides as chairman. On 22 February 2025 he was chief executive and chairman and wrote that Greg Abel would soon replace him as chief executive, without a date')
add(LEV, 'What Buffett says', '- **The accounts, end of 2025.** The parent company owed $22.7 billion, while the railroad\'s $24.1 billion and the utilities\' $59.3 billion of debt are not guaranteed by it ('+AR+', p. 81). Against that stood $369.0 billion of cash and Treasury bills. The sparing use of debt he describes shows in the audited figures, and so does the fact that the group as a whole borrows.')
add(VI, 'When he sells and when he does not', '- **His successor restates it.** Abel\'s first letter repeats the concentration in a few holdings and the wish to hold them for a very long time ('+AR+', p. 11), and calls the investment in Kraft Heinz disappointing ('+AR+', p. 20). In the same year Berkshire sold $30.7 billion of shares and bought $16.9 billion ('+AR+', p. 81).')
add(IC, 'What cash was said to earn', '- **Cash as a holding of last resort, in audited figures.** At the end of 2025 Berkshire held $369.0 billion in cash and Treasury bills while its new chief executive wrote: "We will always aim for ownership of productive businesses over U.S. Treasuries." ('+AR+', pp. 9 and 81). The report states no return on the bills.')
add(DB, 'When a buyback helps', '- **The latest fact.** "There were no share repurchases in 2025." ('+AR+', p. 81), a year in which the share trailed the index. The report for 2025 also confirms the single dividend: "Berkshire has not declared a cash dividend since 1967." ('+AR+', p. 58).')
finish()
