import sys; sys.path.insert(0, '/tmp/claude-0/s/731405281177/scratchpad')
from ed import *
F = 'concepts/financial-order-of-operations.md'
sub(F, 'She calls it a psychological step, "not the mathematically optimal thing to do" ([[doac-nischa-shah-interview|Shah interview 2025]], 08:43–09:14).',
 'She calls it a psychological step, "not the mathematically optimal thing to do" ([[doac-nischa-shah-interview|Shah interview 2025]], 08:43–09:14). Her video of April 2025 has the same first step ('+SA+', 29:58). In October 2026 she lists the debt first and one month of costs as the first stage of the fund ('+SO+', 14:12–14:42).')
sub(F, 'should move to lower-risk holdings ahead of time ([[crosshill-investing-2026-europe|Crosshill 2025]], 16:03–16:34).',
 'should move to lower-risk holdings ahead of time ([[crosshill-investing-2026-europe|Crosshill 2025]], 16:03–16:34). In April 2025 Shah sorts goals into three: within five years in cash, 5 to 15 years in investment accounts, and beyond 15 years invested ('+SA+', 17:27–19:02).')
after(F, '| [[nischa-what-id-buy-2026\\|Shah Jul 2026]] |',
 '| '+SAt+' | One month of living expenses (29:58) | Everything above 8% (30:30) | 3 to 6 months, built while starting to invest; her example sends 70% of the surplus to the fund and 30% to investments (31:01–31:32) | — | Left to the viewer: "look up the tax rules for the country that you live in" (35:40) | UK terms, some US |\n'
 '| '+SOt+' | — | "Anything above 8%": credit cards, store cards, overdrafts (14:12) | One month of essential costs, then three, then six (14:42) | Yes, enough to get all of the match (05:44) | ISA, Roth IRA, TFSA; elsewhere "check whether your country has its own version" (06:15) | UK, US, Canada |')
after(F, '| [[yang-investing-2026-beginners-guide\\|Yang 2025]] |',
 '| '+YJt+' | — | — | — | — | A Roth IRA above all, limit about $7,000 as of 2025 (22:05) | US |')
after(F, 'Two further Tilbury videos add cash on top of the emergency fund',
 '\n### Which debt first\n\n'
 'One source sets out an order among the debts themselves. Shah describes two methods:\n\n'
 '- **Avalanche.** Rank the debts by interest rate and put all spare money on the highest, with minimum payments on the rest. "The avalanche method is the most mathematically efficient way out" ('+SA+', 10:48).\n'
 '- **Snowball.** Repay the smallest balance first whatever its rate, then roll that payment into the next debt. She calls it the more emotional approach, which works by building confidence ('+SA+', 10:48–11:18).\n\n'
 'She prefers the avalanche and offers the snowball to someone who would otherwise not act ('+SA+', 11:18–11:48). In her interview the order is highest rate first ([[doac-nischa-shah-interview|Shah interview 2025]], 11:18). For card debt she adds a balance transfer card, which charges 0% for a limited period, with a warning about the transfer fee and the end date ('+SA+', 11:48). No source tests either method.')
sub(F, '- **The debt thresholds are unexplained.** Shah gives no reason for 8%. Call to Leap',
 '- **The debt thresholds rest on an unsourced return.** In her interview Shah gives no reason for 8%. An earlier video of hers does: "mathematically it\'s very difficult for your investments to consistently outperform this rate after also taking into account inflation" ('+SA+', 30:30). Call to Leap')
sub(F, "Shah's is three to six months in 2025 and three, six or nine in 2026. Neither mentions the change.",
 "Shah's is three to six months in 2025, three, six or nine in July 2026, and one, three and then six in October 2026 ("+SO+", 14:42). Her debt line is 8% in 2025, missing in July 2026 and 8% again in October 2026 ("+SO+", 14:12). Neither mentions the change.")

B = 'concepts/budget-rules.md'
sub(B, 'aliases: ["budget splits", "65/20/15",', 'aliases: ["budget splits", "50/30/20", "65/20/15",')
sub(B, 'in four tier 4 videos.', 'in six tier 4 videos.')
before(B, '| [[doac-nischa-shah-interview\\|Shah interview 2025]], 59:11–1:00:13 |',
 '| '+SAt+', 23:43–24:14 | 28 April 2025 | 50/30/20, "503020" in the captions | 50% fundamental needs, 30% fun, 20% "the future you" (savings, investments, extra debt repayments) | 20% |')
after(B, '| [[doac-nischa-shah-interview\\|Shah interview 2025]], 1:08:00 |',
 '| '+SOt+', 14:42 | 18 October 2026 | No name | "Aim for around 10 to 20% of your take-home pay" for saving and investing. No split of the rest | 10 to 20% |')
sub(B, 'someone early in a career may need 70% or 75% for essentials ([[doac-nischa-shah-interview|Shah interview 2025]], 1:00:44, 1:39:18).',
 'someone early in a career may need 70% or 75% for essentials ([[doac-nischa-shah-interview|Shah interview 2025]], 1:00:44, 1:39:18). She says the same of 50/30/20: "It\'s just a benchmark" ('+SA+', 24:14).')
after(B, '- She says the first purchase of a thing brings the most happiness',
 '- In October 2026 she tells it of herself. Starting in banking on £35,000, she spent each pay rise and saved a smaller share of her pay each time, until she set a fixed percentage to go to investments on payday ('+SO+', 14:42–15:44).')
after(B, "- Tilbury's rules against impulse buying:",
 '\n### Rules for buying a car\n\n'
 'Shah gives two rules of thumb for how much car a salary supports, and a third route:\n\n'
 '- **25% to 35% of salary.** The price of the car should be 25% to 35% of annual salary before tax, the low end for someone who cares little about cars ('+SA+', 39:52–40:55).\n'
 '- **20/4/10.** A deposit of 20%, a loan of no more than four years, and all car costs, insurance and maintenance included, within 10% of monthly income ('+SA+', 40:55–42:31).\n'
 '- **Used, for cash.** Buy a used car outright with what would have been the deposit and save the monthly payment towards the next car. She says this is the route she is taking ('+SA+', 44:37–45:41).\n\n'
 'Her example is a 25,000 car. Financed in full at just under 8% over five years it costs over 30,000. With 20% down and four years it costs just under 28,500 ('+SA+', 42:31–44:06). The sums hold, as the source page works out. In the same example the loan payment takes 488 of the 500 a month that the 10% limit allows on a salary of 60,000, which leaves 12 for insurance and maintenance (the source page\'s arithmetic). Neither rule has a source.')
before(B, '- **Shah gives two saving targets**',
 '> [!warning] Conflict\n'
 '> Shah\'s rule changed as well, within three months. On 28 April 2025 she gives 50/30/20 ('+SA+', 23:43–24:14). On 21 July 2025 she gives 65/20/15 ([[doac-nischa-shah-interview|Shah interview 2025]], 59:11–1:00:13). She mentions no change. Neither is stronger: both are her own benchmarks with no source, and she says each can be adjusted. In October 2026 she gives no split at all, only 10 to 20% of take-home pay for saving and investing ('+SO+', 14:42).\n')

T = 'concepts/time-in-the-market.md'
sub(T, 'All five versions are for the S&P 500', 'All six versions are for the S&P 500')
after(T, '| [[yang-investing-2026-beginners-guide\\|Yang 2025]], 11:17 | "The past 30 years"',
 '| '+SOt+', 12:06–12:37 | 1996 to 2025 | Not given | 10 best days out of "roughly 7,800": returns "more than cut in half". 30 best days: 84% lower | "An article", no title |')
sub(T, 'The figures differ because the periods differ. They agree in direction.',
 'The figures differ because the periods differ. They agree in direction. Shah\'s figures of October 2026 are close to Yang\'s of November 2025 for nearly the same 30 years, so the two may go back to one chart and are best counted once (this page\'s reading).')
after(T, '| [[nischa-what-id-buy-2026\\|Shah Jul 2026]], 10:47–11:19 | Investors who held',
 '| '+SAt+', 14:52–15:54 | Over 100 years nobody who held the S&P 500 for at least 20 years lost money: "In every 20 years stretch, the market delivered a positive return". The weakest period returned over 4%, "except for one unusual case", 1928 to 1948, at 2.86%. Returns were 8% or more in 79% of the periods | None. Dividends and inflation are not mentioned |\n'
 '| '+SAt+', 16:25–16:56 | Most 10-year periods gave strong positive returns. Bought in 1998 and sold in 2008: "a small loss around 1.4%" | None |\n'
 '| '+YJt+', 08:44, quoting Nick Maggiulli | "over any 20-year period US Stocks have had no real negative returns when including dividends". The same passage as in his video of November 2025 | As above |')
sub(T, 'The 20-year claim comes in three strengths: "never" (Tilbury, the script), "almost never" (Shah), and',
 'The 20-year claim comes in three strengths: "never" (Tilbury, the script, and Shah in April 2025), "almost never" (Shah in July 2026), and')
sub(T, 'Only the last states what is being measured.',
 'Only the last states what is being measured. Shah\'s version of April 2025 undoes itself: the weakest period is said to be over 4%, and the next sentence names one at 2.86%.')
after(T, "- His example of a wrong warning: in 2012 many articles called the market overpriced by 50%.",
 '- Shah gives a different frequency: since 1950 the S&P 500 has closed at a record high on about 7% of trading days, about 17 days a year ('+SO+', 11:33). No source is named, and the figure does not match Yang\'s 8.3%.\n'
 '- She attributes a comparison to J.P. Morgan. For the S&P 500 since 1988, investing on any random day gave an average return a year later of just under 12%, and investing only on days of a record high gave nearly 15% ('+SO+', 11:33–12:06). No publication or date is given. This is a lead to a source worth reading and not a finding the wiki holds.\n'
 '- Yang\'s video of January 2025 carries the same Maggiulli material as his later one: the article, the five-year relation with the price to earnings ratio, the 20-year quotation and the 2012 example, with the index then close to 6,000 ('+YJ+', 07:43–09:15). Shah uses the 2012 example in October 2026 without naming an origin, with the index around 7,700 ('+SO+', 12:37). These are one voice.')
finish()
