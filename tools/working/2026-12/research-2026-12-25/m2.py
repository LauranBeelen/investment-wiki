import sys; sys.path.insert(0, '/home/user/investment-wiki/tools/working/2026-12/research-2026-12-25')
from rs import *
L2 = L('mit-15401-lo-efficient-markets-2', 'Lo efficient markets lecture II'); L3 = L('mit-15401-lo-efficient-markets-3', 'Lo efficient markets lecture III')
IP = L('interactive-brokers-options-futures-pricing-2026-12', 'Interactive Brokers options and futures pages')
ME='concepts/market-efficiency-and-return-predictability.md'; IB='concepts/investor-behaviour.md'; SD='concepts/strategy-decay.md'; MB='concepts/market-bubbles.md'
IBK='entities/interactive-brokers.md'; OP='concepts/options.md'; FU='concepts/futures.md'; TC='concepts/trading-costs.md'; LEV='concepts/leverage.md'

# ---- Lo's two lectures of late 2008
add(ME, "A third position: Lo's adaptive markets",
 'Two lectures from his MIT course, given in late 2008 during the financial crisis, are the same voice at greater length (tier 3; the slides and his one chart are not captured).\n\n'
 '- **How much the standard theory covers.** He told his class that the course\'s theory "describes 80 to 90% of what happens in markets" ('+L2+', 1:17:16), without giving a basis.\n'
 '- **On the rival school.** "Behavioral finance is not a theory, it\'s simply a collection of anomalies." ('+L2+', 1:10:03).\n'
 '- **Why mispricing lasts.** He cites the line attributed to Keynes, that "the market can stay irrational much much longer than you can stay solvent" ('+L2+', 42:09). See "Why mispricing can last" above.\n'
 '- **A way to tell the state of a market.** His one chart is the rolling five-year autocorrelation of monthly S&P returns from 1871 to April 2003, which "is not zero, but more importantly, it does not decline monotonically over time" ('+L3+', 15:38). The capture holds only his description of it, and no rule is tested.\n'
 '- **Premia and strategies vary.** The risk premium "is not a universal constant" ('+L3+', 06:14), and "strategies will wax and wane through different cycles" ('+L3+', 09:54).\n'
 '- **A dated forecast.** Late in 2008: "Hedge funds are pulling out and markets will become less efficient over the next couple of years." ('+L3+', 23:54). The wiki holds nothing on whether that happened.\n'
 '- **His own caution.** He calls the hypothesis "a conjecture at this point" ('+L3+', 38:50).')
add(SD, 'Evidence', '- **Lo, in a lecture of late 2008.** "strategies will wax and wane through different cycles" ('+L3+', 09:54). In his account a strategy\'s edge depends on who else is trading it and can return after competitors leave; he offers it as a conjecture and shows no strategy\'s record.')
add(IB, 'Looking in the rear-view mirror', '- **Prosperity dulls caution.** Lo on how the crisis of 2008 was allowed to build: "profits are a very potent anesthetic" ('+L3+', 35:12). An assertion in a lecture, with no measurement.')
add(MB, 'Three statements made close to the events', '- **A fourth, from a lecture hall in late 2008.** Lo on assets that nobody could value: "That\'s what\'s happening in spades today." ('+L2+', 24:32). On why risk controls had slipped: "profits are a very potent anesthetic" ('+L3+', 35:12). He defines no bubble.')

# ---- the broker's options and futures pages
add_sub(IBK, 'Key facts', 'Options and futures: commissions',
 'From five more pages of the firm\'s UK website, captured on 25 December 2026 (tier 1 for the firm\'s own prices on that day; its slogans, awards and a comparison with a rival are promotion). Only the page titles name a company, Interactive Brokers U.K. Limited; which company carries a Swiss resident\'s account is still open. Fee tables were flattened at capture, and exchange fee schedules are behind links that were not captured.\n\n'
 '- **US options.** As of 25 December 2026, USD 0.65 a contract for premiums of USD 0.10 or more and up to 10,000 contracts a month, with a minimum of USD 1.00 an order, plus exchange, clearing, regulatory and transaction fees ('+IP+', paras. 10, 18 and 21–25).\n'
 '- **Swiss index options (Eurex).** As of 25 December 2026, CHF 2.80 a contract on the fixed plan or CHF 1.40 on the tiered plan plus fees; CHF 2.58 in the firm\'s own example for an option on the Swiss market index ('+IP+', paras. 255 and 274).\n'
 '- **Futures.** As of 25 December 2026, a future listed under Switzerland cost CHF 4.00 fixed or CHF 1.40 tiered plus exchange, regulatory and overnight position fees ('+IP+', paras. 1118 and 1122–1126). A US future cost USD 0.85 on both plans, and both added exchange and regulatory fees: USD 2.24 in all for one contract on the S&P 500 in the firm\'s example ('+IP+', paras. 450 and 762).\n'
 '- **Exercise and assignment.** As of 25 December 2026, commissions were charged on the exercise and assignment of European options but not of US options ('+IP+', paras. 67 and 312).\n'
 '- **A fee on risky accounts.** As of 25 December 2026 the firm charged accounts it judged risky a daily exposure fee, whose calculation "may be subject to change without notice" ('+IP+', para. 2074).\n\n'
 'This qualifies the statement under "Costs" that the fixed plan includes exchange and regulatory fees: for US futures it does not, and for US options the pages show no fixed plan (the source page\'s reading). No margin requirement is in the capture: the page\'s selector has no entry for Switzerland and its figures load only after a choice is made.')
sub(OP, 'No source here says what buyers and sellers of options have earned, what options cost to trade, or how a private investor buys one.',
 'One asset manager\'s backtest says what two index option strategies would have earned, and the planned broker\'s own pages give its commissions; no source says what private investors have earned or what margin a sold option needs.')
sub(OP, 'Its commissions on options were not captured. See [[interactive-brokers]].',
 'Its commissions on options, captured on 25 December 2026, run from USD 0.65 a contract for US options to CHF 2.80 on the fixed plan for Swiss index options, before exchange and other fees ('+IP+', paras. 10 and 255). The firm grants options trading in four permission levels (the source page has them). See [[interactive-brokers]].')
sub(OP, '- Contract terms and costs: contract size, exercise and assignment, margin for sold options, and the planned broker\'s commissions and rules.', '- Contract terms: contract size, margin for sold options, and the planned broker\'s rules for each permission level. Its commissions are now read.')
add(FU, 'In practice', '- **What a contract costs at the planned broker.** As of 25 December 2026, USD 0.85 a contract for US futures plus exchange and regulatory fees, USD 2.24 in all in the firm\'s example, and CHF 4.00 fixed for a future listed under Switzerland ('+IP+', paras. 450, 762 and 1118). Its margin requirements were not captured.')
add(TC, 'In practice', '- **Derivatives at the planned broker.** Commissions per contract, as of 25 December 2026, are on [[interactive-brokers]]. They are small beside the spread and the leverage of the contracts, on which the wiki holds no figures.')
sub(LEV, '- The planned broker\'s margin requirements by product. Its practice on forced sales, its loan rates and its summary of the US day-trading rules are read; see [[interactive-brokers]].',
 '- The planned broker\'s margin requirements by product: its margin pages were captured on 25 December 2026 and show no figure until a country and product are chosen. Its practice on forced sales, its loan rates, its summary of the US day-trading rules and a daily exposure fee on risky accounts ('+IP+', para. 2074) are read; see [[interactive-brokers]].')
after('index.md', '- [[interactive-brokers-website-2026-12]]:', '- [[interactive-brokers-options-futures-pricing-2026-12]]: Five more pages of the broker\'s UK website, captured 25 December 2026: commissions for options and futures by market, exercise fees and an exposure fee. No margin figures.')
after('index.md', '- [[google-talk-andrew-lo-adaptive-markets]]:', '- [[mit-15401-lo-efficient-markets-2]]: Andrew Lo\'s MIT lecture of late 2008 on the limits of market efficiency: behavioural findings, limits of arbitrage, and the crisis as it happened.\n- [[mit-15401-lo-efficient-markets-3]]: The closing lecture of the same course: his adaptive markets hypothesis, a chart of autocorrelation since 1871, and a forecast about hedge funds.')
finish()
