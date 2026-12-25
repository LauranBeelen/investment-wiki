import sys; sys.path.insert(0, '/tmp/claude-0/s/731405281177/scratchpad')
from ed import *
O = 'concepts/order-types.md'
after(O, '- If the market is closed, the order goes through when it opens.',
 '- Yang, in a Fidelity demonstration: a market order is carried out "as quickly as possible at whatever the market price is" once the market is next open. He places one for a share of Coca-Cola while it is closed ('+YJ+', 45:14–45:44).')
after(O, '- One Apple share cost $190 in July 2023,',
 '- In January 2025 Yang shows the same at Fidelity with $50 of Coca-Cola and of VOO. He finds on screen that an order sized in dollars is accepted only while the market is open, while an order in whole shares can be placed when it is closed ('+YJ+', 46:15–47:17).')

K = 'concepts/stock-return-skew.md'
after(K, '| BlackBerry | Peaked at about $145 a share and later fell to $10.',
 '| BlackBerry | Its shares "hit $144" in 2008 and are around $8, while the S&P 500 rose more than five times | October 2026 | '+SOt+', 07:19 |')
after(K, '| Intel | Bought at its 2000 high of $72 a share,',
 '| Intel | Still below its high of 2000. The captions give the market\'s rise since then as "425x", most likely 4.25 times | January 2025 | '+YJt+', 20:00 |')

G = 'concepts/global-diversification.md'
after(G, '- Crosshill names S&P 500, MSCI World and emerging markets ETFs as the large choices,',
 '- In October 2026 Shah says "I do not just invest in the US or just invest in the UK", shows a single global index fund of thousands of companies in about 50 countries, and names "global diversified funds" as what she would buy each month ('+SO+', 09:59, 18:51).\n'
 '- Yang\'s video of January 2025 belongs here, unlike his later one. His three-fund portfolio is 60% US shares, 30% international shares and 10% bonds ('+YJ+', 33:51).')

X = 'concepts/index-funds.md'
after(X, '| [[yang-investing-2026-beginners-guide\\|Yang 2025]], 08:11–09:12 | Fees are "much, much lower"',
 '| '+YJt+', 18:57 | Index funds have "super low fees because they have no fund manager". No figure | January 2025 |\n'
 '| '+SOt+', 08:23–08:55 | An active manager\'s fee "can eat into your returns", and an index fund\'s fees are "much lower". No figure | October 2026 |')
append_line(X, 'The thresholds differ: 0.5% in one video, 0.2% in another.',
 'Yang\'s line that "if you just invest in index funds you will hit that market return" leaves the fund\'s costs out ('+YJ+', 17:57).')
after(X, '| Vanguard S&P 500 ETF; "Spider" S&P 500 ETF | VOO; SPY | S&P 500 | US, bought on Robinhood |',
 '| Vanguard S&P 500 index fund and its ETF form | VFIAX; VOO | S&P 500 | US | '+YJt+', 18:27 | Affiliate links, among them M1 Finance and a Vanguard brokerage sign-up |\n'
 '| Vanguard Total Stock Market ETF, with an international fund and a bond fund whose tickers the captions garble | VTI | The US market; shares outside the US; bonds | US, held in his M1 Finance account | '+YJt+', 35:24–35:54 | Same. M1 Finance is the demonstration platform |')
sub(X, 'Shah names no fund in any of her three videos;', 'Shah names no fund in any of her five videos;')

Tx = 'concepts/tax-advantaged-accounts.md'
append_line(Tx, 'Tax outside the accounts, as one creator states it in September 2026:',
 'Yang gives the US rules at more length in January 2025. Tax falls due only when a gain is realised by selling. A holding of under a year is taxed at the ordinary income rate, and a longer one at 15 or 20%, or at 0% below an income of about $47,000. A realised loss can be set against gains ('+YJ+', 47:47–50:21). He calls the Roth IRA the one thing to take from his video, with a limit of about $7,000 as of 2025 ('+YJ+', 22:05). Shah\'s order of accounts in October 2026 is the employer\'s plan up to the match, then the tax-free account, then an ordinary account ('+SO+', 05:44–06:47). None of this describes Switzerland; see the section below.')

P = 'entities/trading-212.md'
after(P, '- **The Diary Of A CEO.** A member of the host\'s team says he uses Trading 212',
 '- **Shah.** The description of her April 2025 video carries a link whose address names Trading 212, with a code of her own for "Free fractional shares worth up to £100", and says it contains affiliate links ('+SA+', description). The company is not named in the video.')

S = 'entities/s-and-p-500.md'
after(S, '| 2012 to November 2025 | From around 1,400 to "nearly 4.5x" that |',
 '| 2012 to January 2025, and to October 2026 | From around 1,400 to close to 6,000, and to around 7,700 | Creator-quoted. Index level, so price only | '+YJt+', 08:44–09:15; '+SOt+', 12:37 |\n'
 '| 1980 to October 2026 | $100 grew to about 21,500, more than 50 times after inflation | Creator-quoted. Dividends reinvested. No source | '+SOt+', 04:11–04:42 |\n'
 '| 2022, 2023 and 2024 | Down close to 18%, up about 20%, up 25% | Creator-quoted. Not stated | '+YJt+', 07:13 |')
after(S, '- Yang says the index spends about 8.3% of trading days at an all-time high,',
 '- Shah puts it at about 7% of trading days since 1950, about 17 days a year, and puts the index at around 7,700 in October 2026 ('+SO+', 11:33, 12:37). She names no source, and her frequency does not match Yang\'s.')
finish()
