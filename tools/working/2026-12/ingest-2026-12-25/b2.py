import sys; sys.path.insert(0, '/tmp/claude-0/s/731405281177/scratchpad')
from ed import *
D = 'concepts/dollar-cost-averaging.md'
after(D, '| [[doac-nischa-shah-interview\\|Shah interview 2025]], [[nischa-what-id-buy-2026\\|Shah Jul 2026]] | Automated monthly investing',
 '| '+SOt+' | Either: "Stick to the one that you are most likely able to handle emotionally" (13:39) | She names a Vanguard finding that investing at once "won about 2/3 of the time", with no title or date (13:08) |')
sub(D, 'No source compares the two methods with data beyond that slide.',
 'No source compares the two methods with data beyond that slide. One creator points to such a comparison: "Vanguard found that investing everything at once actually won about 2/3 of the time because the markets rise more often than they fall" ('+SO+', 13:08). The study has not been read, so this is a lead and not a finding.')
sub(D, 'and by Malkiel, who concedes that a lump sum does better in a rising market and shows one example.',
 'and by Malkiel, who concedes that a lump sum does better in a rising market and shows one example. Shah, in October 2026, reports a Vanguard result in favour of the lump sum and still leaves the choice to temperament ('+SO+', 13:08–13:39).')
sub(D, "Maggiulli's own article, which Yang quotes, is the nearest lead and has not been ingested.",
 "Maggiulli's own article, which Yang quotes, is one lead and has not been ingested. The Vanguard study that Shah names is another ("+SO+", 13:08). Both are on the wanted list in [[source-suggestions-2026-12]].")

A = 'concepts/asset-allocation.md'
after(A, '| [[doac-nischa-shah-interview\\|Shah interview 2025]], 15:55, 1:42:29 |',
 '| '+SAt+', 37:14–37:45 | Round the age up to the nearest five and subtract 10: that percentage in bonds and the rest in shares. At 58, half in bonds. "It\'s not perfect, but it\'s a very helpful baseline" | Age, then comfort with risk |\n'
 '| '+SOt+', 16:46–17:48 | The same rule: 20% in bonds at 30 and 50% at 58. Money needed within five years stays in cash | Age, horizon |\n'
 '| '+YJt+', 33:51 | His own split: 60% US shares, 30% international shares, 10% bonds. No age is attached | His choice |')
append_line(A, '[[mark-tilbury|Tilbury]] names three inputs:',
 "Shah's rule by age gives 6 to 10 points less in bonds than Bogle's rule of a bond share equal to age (this page's arithmetic). Neither comes with a test.")
after(A, '- "Domestic" need not be where the investor lives.',
 '- Yang describes the same three funds and gives the premise: professional managers struggle to beat the market, so an ordinary investor does better in index funds. He says the mix "can weather almost any Market condition", with no figures ('+YJ+', 32:19–33:21).')
sub(A, 'Only Shah covers them. A target date fund carries a year in its name.',
 'Shah covers them, and Yang in one passage. A target date fund carries a year in its name.')
append_line(A, 'Shah covers them, and Yang in one passage.',
 'Yang gives the same description with 2060 as the example year and says the funds are most common in US 401(k) plans ('+YJ+', 18:57–19:29).')
after(A, '- She calls the stock share "fun money":',
 '- In October 2026 she puts index funds at 80% of her portfolio and tells viewers to keep single shares to "a very, very small slice" ('+SO+', 07:51).\n'
 '- Yang offers beginners two versions: all index funds, or most of the money in index funds and a few single shares "for additional upside and growth potential" ('+YJ+', 19:29).\n'
 '- Shah warns of one concentration that builds up unnoticed: shares or options in one\'s employer, received as pay ('+SA+', 38:16–38:48).')

H = 'concepts/housing-as-an-investment.md'
append_line(H, '- **Costs of owning.**',
 'Shah lists the costs of buying that are never recovered, a purchase tax, legal fees and a valuation fee, and assumes 1% of the home\'s value a year for maintenance ('+SA+', 47:13–48:45).')
append_line(H, '- **What the numbers leave out.**',
 'In April 2025 she sets the owner\'s stability against the renter\'s flexibility ('+SA+', 51:51–52:22).')
before(H, '### Price to income',
 '### A deposit in shares against a home\'s price: Shah\'s example\n\n'
 'Shah works one case, with no currency ('+SA+', 49:15–51:19):\n\n'
 '- A 400,000 home with 80,000 down and 320,000 borrowed at 5% over 20 years: about 2,100 a month, 506,000 repaid in all, 186,000 of it interest.\n'
 '- A home rising 3% a year is worth about 537,000 after 10 years, a gain of about 137,000.\n'
 '- The 80,000 put into shares at 7% a year is 157,000 after 10 years, a profit of 77,000.\n\n'
 'The sums hold, as the source page works out. The comparison settles nothing, on this page\'s reading. The home\'s gain is counted on the whole price and the shares\' on the deposit alone. The 7% is after inflation in her words and the 3% is not said to be. The mortgage payments, the rent a renter pays, and the buying costs and maintenance she lists just before are left out. She draws no verdict from it and asks instead what would leave more wealth after two, five or ten years ('+SA+', 51:19–51:51). The two rules above are attempts to bring those missing parts in.\n')

C = 'concepts/compounding.md'
after(C, '| [[nischa-what-id-buy-2026\\|Shah Jul 2026]], 02:04–03:07 |',
 '| '+SOt+', 02:36 | 1,000, once, no currency | 8% a year | 1, 2 and 20 | 1,080, 1,166 and 4,660 |\n'
 '| '+SOt+', 10:31–11:02 | 500 a month | 8% a year | 35 | 1.15 million, of which 210,000 paid in |\n'
 '| '+SAt+', 33:04 | 300 a month | "a conservative 7% return" | 10 | About 50,000, of which 36,000 paid in |\n'
 '| '+SAt+', 15:54 | 100,000, once | "a 4.4% return", 8% and 10% | 20 | 219,000, 460,000 and 670,000. The first is what 4.0% gives, not 4.4% (the source page\'s arithmetic) |')
after(C, '| [[yang-investing-2026-beginners-guide\\|Yang 2025]], 10:14 |',
 '| '+YJt+', 03:36 | $1,000, once | 10% a year | 1, 2 and 20 | $1,100, $1,210 and $6,727 |\n'
 '| '+YJt+', 05:40–06:12 | $5,000 plus $1,000 a month | 8% a year | 30 | Over $1.5 million, of which $365,000 paid in |\n'
 '| '+YJt+', 06:42 | $5,000 plus $2,000 a month | 8% a year | 30 | About $3 million |')
append_line(C, 'Historical figures, as opposed to hypothetical ones, are few.',
 'In October 2026 Shah gives $100 from 1980 as about 21,500 with dividends reinvested, more than 50 times after inflation, with no source ('+SO+', 04:11–04:42).')
after(C, '- 8 to 10% a year for the stock market or the S&P 500 ([[tilbury-68k-month-stocks|Tilbury 2023]], 01:32, 10:50;',
 '- 8 to 10% again in two more videos ('+SO+', 02:05; '+YJ+', 01:02–01:33). Shah adds a figure after inflation, "roughly 7% after inflation" ('+SO+', 02:05), and uses 7% as the S&P 500\'s average after inflation in April 2025 ('+SA+', 50:48).')
sub(C, '- None names an index provider, a study or exact dates, and none says whether the figure is before or after inflation, costs or tax.',
 '- None names an index provider, a study or exact dates. Apart from Shah\'s two figures after inflation, none says whether the figure is before or after inflation, costs or tax.')

I = 'concepts/inflation-and-cash.md'
after(I, '- **The distinction most creators make**',
 '- **Why a bank pays little.** Shah: a bank lends deposits out at a higher rate than it pays, and the gap, the net interest margin, is its profit. Her example is 1% paid to the saver and 6% charged to a borrower ('+SA+', 27:20–27:51).')
after(I, '| [[nischa-what-id-buy-2026\\|Shah Jul 2026]], 00:30–01:03 | A coffee went from 2.50',
 '| '+SOt+', 01:02 | Central banks "aim for inflation around 2% a year". 50,000 left in a bank account since 2019 buys what 38,500 used to | None given | October 2026 | No source; interest earned on the account is left out |\n'
 '| '+SOt+', 01:33 | A Tesco meal deal went from £3 to £4.25 | Pounds | October 2026 | Personal example |\n'
 '| '+YJt+', 04:08 | The Federal Reserve targets "a 2% inflation rate per year" | United States | January 2025 | His later video says 2 to 3% |\n'
 '| '+YJt+', 04:38 | A US postage stamp went from 8 cents in 1971 to 73 cents | US dollars | January 2025 | No source |')
append_line(I, '**Flag: the Federal Reserve target.**',
 'His own earlier video gives 2% ('+YJ+', 04:08), and Shah gives about 2% for the Bank of England and the Federal Reserve ('+SO+', 01:02). All three are creators, and neither central bank\'s own statement has been read.')
after(I, '| [[tilbury-40-years-investing-knowledge\\|Tilbury Sep 2026]], 02:02 | A high-yield savings account, in an illustration',
 '| '+SAt+', 28:54–29:26 | Cash accounts at "online banks and investment platforms", set against a high-street bank; no product or country named | 3 to 4% against 1% | April 2025 |\n'
 '| '+YJt+', 02:34 | A savings account at a big US bank | 0.1% to 0.15% | January 2025 |')
append_line(I, 'These are advertised or remembered rates from sponsored videos, in pounds and dollars.',
 'The description of Shah\'s April 2025 video links one platform for "UK ISA and savings accounts" and another, Trading 212, for free fractional shares, and says it contains affiliate links ('+SA+', description).')

L = 'concepts/long-run-asset-returns.md'
after(L, '| 5.2% a year for shares and 1.3% for real estate, worldwide, 1900 to 2017, after inflation |',
 '| "Number one is stocks with 5.2%", real estate tenth at 3%, in a ranking of ten assets over 100 years | Not said to be after inflation. The figure for shares equals the yearbook figure in the row above | '+YJt+', 02:04. Tier 4, read off another creator\'s street-quiz clip |')
after(L, '> The yearbook figure that Felix reports puts real estate at 1.3% a year',
 '>\n> A second creator shows a ranking that puts real estate last of ten assets at 3% a year over 100 years ('+YJ+', 02:04). It names no source and does not say what is measured, so it is weaker than either figure above.')
finish()
