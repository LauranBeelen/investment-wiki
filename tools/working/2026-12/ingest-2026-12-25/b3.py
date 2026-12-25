import sys; sys.path.insert(0, '/tmp/claude-0/s/731405281177/scratchpad')
from ed import *
N = 'concepts/investment-industry-incentives.md'
after(N, '- Tom Crosshill says a local bank asked to invest a customer\'s money',
 '- Humphrey Yang owns shares in a broker he recommends. He says he bought Robinhood shares from February to August 2024 ('+YJ+', 30:17), and names Robinhood among the three brokers he uses and recommends to beginners ('+YJ+', 21:01–21:33). Ten months later he ran a whole demonstration in its app ([[yang-investing-2026-beginners-guide|Yang 2025]], 17:56). Whether he still held the shares then is not said.')
after(N, '| [[nischa-what-id-buy-2026\\|Shah Jul 2026]] | The same workshop. Affiliate links',
 '| '+SAt+' | Her own paid toolkit, on screen throughout and pitched four times, with a discount code for "the first 500 people". Links to a savings platform and to Trading 212, in a description that says it contains affiliate links | 02:04, 08:45, 25:46–26:47, 53:24–54:25; description |\n'
 '| '+SOt+' | The same workshop, pitched three times. "Recommended platforms" linked from her channel page and not named | 00:32, 09:28–09:59, 18:51; 05:13 |')
after(N, '| [[yang-investing-2026-beginners-guide\\|Yang 2025]] | Affiliate links for savings accounts',
 '| '+YJt+' | Affiliate links for savings accounts, a Vanguard account and M1 Finance. A nine-minute demonstration in M1 Finance. A paid community of his own, marked discontinued in the description. Shares he owns in Robinhood, one of three brokers he recommends | description; 34:53–43:40; 30:17, 51:22; 21:01–21:33 |')

V = 'concepts/intrinsic-value.md'
after(V, '| Price to sales, price to free cash flow, enterprise value to EBITDA | Named as other measures',
 '| Price to earnings (P/E) | At a ratio of 20, "investors are currently paying $20 for every $1 of that company\'s earnings". A high ratio suggests that growth is expected. The ratio is for comparing companies within one sector. Apple about 38 and Nvidia about 53 as of January 2025 | '+YJt+', 25:10–26:42 |\n'
 '| Price to sales | For a company with no profit yet, set against a profitable company in the same industry | '+YJt+', 26:42–27:13 |\n'
 '| Free cash flow | The cash left each year after all obligations. A rising trend is read as a good sign. It fits banks poorly | '+YJt+', 27:43–28:15 |\n'
 '| "Soft" factors | His own purchase of Robinhood shares in 2024: users still posting from the app, new features, the founder still in charge, a low ratio against peers. One purchase, reported as more than doubled and not shown | '+YJt+', 28:45–30:17 |')
after(V, '| P/E and later returns | A higher P/E has gone with lower returns over the next five years',
 '| P/E and later returns | The same retelling in his earlier video | '+YJt+', 07:43–08:13 |')

R = 'concepts/finance-video-red-flags.md'
after(R, '| [[nischa-changing-how-i-invest\\|Shah Jun 2026]] | "Before it\'s too late"',
 '| '+SAt+' | "Master Financial Literacy in 54 Minutes"; the opening promises "the exact strategies the top 1% use" (00:00) | A checklist for budgeting, debt and saving. Nothing is said about what wealthy households do, and the spreadsheets on screen are her paid product (02:04) |\n'
 '| '+YJt+' | "The Ultimate Investing Guide" for "2026/2027" | He gives the date as 17 January, in 2025 (36:26). The paid community it pitches is marked discontinued in the description |')
after(R, '- A video uploaded on 2024-08-22 says "Do this in 2026"',
 '- A video uploaded on 2025-01-31 is titled "Stock Market for Beginners 2026/2027" ('+YJ+').\n'
 '- A video uploaded on 2026-10-18 is titled "How to Invest for Beginners in 2027" ('+SO+').')
after(R, "- Humphrey Yang's description carries a paid sign-up link for Vanguard",
 '- Yang names Robinhood among the three brokers he recommends, and says in the same video that he owns its shares ('+YJ+', 21:01–21:33, 30:17).\n'
 '- Shah tells viewers to look at "online banks and investment platforms" for their cash. The description of that video links two such platforms and says it contains affiliate links ('+SA+', 28:54).')
after(R, '- A free workshop with a "doors close" deadline',
 '- The same workshop pitched three times in a video of 19 minutes, with the choice of fund again left to it ('+SO+', 00:32, 09:28, 18:51).\n'
 '- A 54-minute lesson taught on the creator\'s paid spreadsheets and pitched four times. What is shown is "about 5% of what is included in the toolkit", and a discount goes to "the first 500 people" ('+SA+', 25:46, 26:47).\n'
 '- A paid community where the creator posts his trades, pitched twice in a video whose description now marks it discontinued ('+YJ+', 30:17, 51:22).')
after(R, '- Indexing "guarantees" holding the winners',
 '- A 54-minute video introduced as "the only video you need to start building wealth regardless of your starting point" ('+SA+', 00:32).')
sub(R, 'The "missed best days" statistic appears in four sources with different figures and periods.',
 'The "missed best days" statistic appears in six sources with different figures and periods.')
after(R, '- Two videos by different creators, fifteen months apart, follow the same outline step by step',
 '- The 2012 example of a market called overpriced, and the picture of a ticker as an airport code with London Heathrow as the case, appear in Yang\'s video of January 2025 and again in Shah\'s of October 2026 ('+YJ+', 08:44–09:15, 18:27; '+SO+', 10:31, 12:37). Yang credits the first to Nick Maggiulli. Shah names no origin.')
after(R, '- Workshop statistics that cannot be checked',
 '- One winning share purchase, "up over double", offered as the example of how to research a company. No statement is shown and no losing purchase is mentioned ('+YJ+', 30:17).')
after(R, '- A $60 dividend growing 6% a year said to reach "$17" in ten years',
 '- 100,000 at "a 4.4% return" for 20 years given as 219,000. That is what 4.0% gives, and 4.4% gives about 236,600. It may be a slip or a caption error for 4% ('+SA+', 15:54; the source page\'s arithmetic).\n'
 '- $1 million at 0.1% said to earn "$100 in one year", as captioned. 0.1% of $1 million is $1,000 ('+YJ+', 03:06).')
finish()
