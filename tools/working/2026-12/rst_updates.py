"""Topic-page updates for the ingest of rayner-stock-trading-course."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-11"

C = "[[rayner-stock-trading-course|Teo course 2019]]"
CT = "[[rayner-stock-trading-course\\|Teo course 2019]]"
IBW = "[[interactive-brokers-website-2026-12|IBKR website 2026]]"
S = "[[trend-pullback-with-candle-trigger]]"

# ------------------------------------------------------------ rayner-teo
p = Page("entities/rayner-teo.md")
p.sub(
    "He matters to the wiki as the host of those interviews. His own statements are creator content and tier 4.",
    "He matters to the wiki as the host of those interviews. His own statements are creator content and tier 4. One of his own videos has been read, a beginner course of 2019; what it teaches is under \"What sources say\".",
)
p.line_after(
    "- What he sells, from the description of the same video:",
    f"- What he sold in 2019, from his beginner course and its description: three paid programmes, Pro Traders Edge, Pullback Stock Trading System and Price Action Trading Secrets, and two free guides sent to the viewer's email address ({C}, 1:36:02–1:36:34, description).",
)
p.replace_line(
    "| [[rayner-stock-trading-course]] | None; his own course | Queued | |",
    f"| {CT} | None; his own beginner course | Read | 4 |",
)
p.before(
    "## Related\n",
    f"""As a teacher, in his beginner course of 2019:

- **A framework of three steps.** Buy a stock that is above its 200-period moving average, at support, a trend line or a moving average, when a reversal candle appears ({C}, 58:48–1:00:22). It is kept as the untested idea page {S}.
- **A size rule.** Risk 1% of the account on a trade, and let the distance to the stop set the number of shares ({C}, 1:15:27–1:15:59, 1:18:02). See [[position-sizing]].
- **He says his examples are chosen.** "all the charts that i'm sharing with you right now they are cherry pick i repeat they are cherry picks" ({C}, 1:03:26). He shows no test and no record.
- **Income figures without a record.** Traders who make "two percent four percent five percent a month", and day traders who are profitable in most months ({C}, 05:43, 1:26:18).
- **Against a guest he credits.** The course teaches the 50-period average as a place to buy, where price tends to "bounce off the 50" ({C}, 51:04). Adam Grimes had published tests in 2014 that found no evidence for moving averages as levels ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], paras. 11, 13). In 2023 Teo tells Grimes that he was "instrumental" to his development as a trader ([[rayner-adam-grimes-interview|Grimes 2023]], 00:00). The conflict is marked on [[technical-analysis]].
- **Before his systems were coded.** In 2024 he says Cesar Alvarez coded all of his quantitative systems and ran his backtests ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 00:00, 03:36). The course of 2019 shows no test of what it teaches.

""",
)
p.line_after("- [[cesar-alvarez]]", f"- {S}: the setup from his beginner course, kept as an untested idea.")
p.save()

# ------------------------------------------------------------ moving-averages
p = Page("concepts/moving-averages.md")
p.line_after(
    "| A pullback to buy |",
    f"| A trend test, a place to buy and a market filter, in one course | {CT}, 46:25–46:56, 51:04–51:35, 1:35:01 | Buy only above the 200-period average; buy where price comes back to the 50; buy stocks only while the S&P 500 is above its 200-day average. Charts chosen by the author, no test. See {S} |",
)
p.sub(
    "Rests on the four posts above and on the two interviews, [[rayner-adam-grimes-interview]] and [[rayner-cesar-alvarez-interview]]. This is the wiki's reading, not a source's.",
    "Rests on the four posts above and on the two interviews, [[rayner-adam-grimes-interview]] and [[rayner-cesar-alvarez-interview]], with [[rayner-stock-trading-course]] for what a course teaches. This is the wiki's reading, not a source's.",
)
p.line_after(
    "- **As a level and as a crossover signal, the only tests in the wiki find nothing.**",
    f"- **One course teaches both contested uses on charts its author chose.** Rayner Teo's beginner course of 2019 buys where price returns to the 50-period average and uses the 200 as the test of trend, for a stock and for the index ({C}, 51:04, 46:25–46:56, 1:35:01). He says the charts are \"cherry picks\" ({C}, 1:03:26). It is tier 4 and adds a voice, not evidence. As a level, it stands against the tests above. As a trend test, it sits on Alvarez's side of the conflict below.",
)
p.line_after(
    "> Neither is clearly stronger. Both are tier 3.",
    f">\n> A third voice adds no evidence. A beginner course of 2019 teaches the rule for single stocks and for the index, and says it keeps a trader on the right side of the market \"more often than not\" ({C}, 47:26, 1:35:01). It is tier 4, shows no count, and its author says his charts are chosen.",
)
p.save()

# ------------------------------------------------------------ technical-analysis
p = Page("concepts/technical-analysis.md")
p.line_after(
    "One creator tutorial builds a full setup from three of these tools:",
    f"\nA second creator's beginner course builds another from three: the 200-period moving average as the test of trend, support, a trend line or a moving average as the \"area of value\", and a reversal candle as the trigger ({C}, 58:48–1:00:22). It states an entry and a size rule and no exit, and its author says the charts are chosen. See {S}.",
)
p.line_after(
    "The last statement is the reverse of Grimes's standard below",
    f"\nA second creator teaches four of the same shapes as entry triggers: the hammer and the bullish engulfing pattern to buy, the shooting star and the bearish engulfing pattern to sell ({C}, 54:42–57:47). He buys at the open of the next candle, where Cameron waits for the next candle to break the hammer's high ({C}, 1:01:53). He warns: \"you don't just want to blindly trade them\" ({C}, 58:18). He shows no count for any shape, and no source in the wiki tests one.",
)
p.line_after(
    "- The tutorial with the full setup shows three winning examples",
    f"- The beginner course shows five charts and says outright that they were picked: \"all the charts that i'm sharing with you right now they are cherry pick i repeat they are cherry picks\" ({C}, 1:03:26). It gives no win rate at all.",
)
p.before(
    "> Two things this conflict does not cover.",
    f"> A beginner course of 2019 is a fourth voice on the videos' side. Its author likes \"to use the 50ma\" as a place to buy and shows a chart where price tends to \"bounce off the 50\" ({C}, 51:04). He says his charts are chosen ({C}, 1:03:26). It is tier 4 and changes nothing in the weighing. In 2023 the same man tells Grimes that Grimes was \"instrumental\" to his development as a trader ([[rayner-adam-grimes-interview|Grimes 2023]], 00:00).\n>\n",
)
p.replace_line(
    "- Queued sources that may help: course-style videos from two trading channels.",
    "- A test of candle shapes as entry signals. No source in the wiki has one. A candidate is listed on [[source-suggestions-2026-12]].",
)
p.line_after(
    "- [[pullback-to-broken-swing-level]]: a creator's setup with a stated entry, stop and target",
    f"- {S}: a second creator's setup, with a trend test and a size rule and no exit, kept as an untested idea.",
)
p.save()

# ------------------------------------------------------------ position-sizing
p = Page("concepts/position-sizing.md")
p.line_after(
    "- After entry he cuts the amount at risk as fast as he can. See [[order-types]] and [[classical-chart-patterns]].",
    f"""
Rayner Teo's beginner course teaches the same calculation for shares, at tier 4. Risk 1% of the account, and divide that sum by the distance from entry to stop to get the number of shares ({C}, 1:15:27–1:15:59, 1:18:02).

- With $100,000 and an entry at $100, a stop at $80 gives 50 shares, a stop at $90 gives 100 and a stop at $50 gives 20 ({C}, 1:14:57–1:17:01).
- He says most traders risk 1% to 2%, and that half a percent is fine ({C}, 1:18:02).
- His argument is an invented run of ten trades at 50% winners and two to one. A trader who risks half the account each time is gone after two losses, and one who risks 1% ends 5% ahead ({C}, 1:11:49–1:13:54). He introduces it with "let me prove it to you" ({C}, 1:11:19).
- In his worked example the rule buys 500 shares at $47 with a stop at $45. That is a position of $23,500, or 23.5% of the account ({C}, 1:21:42–1:22:12; this page's arithmetic).""",
)
p.line_after(
    "| [[rayner-peter-brandt-interview\\|Brandt 2024]], 1:34:01 |",
    f"| {CT}, 1:18:02 | 1% of the account lost if the stop is hit; 1% to 2% called usual | A creator's beginner course on shares. The number of shares follows from the distance to the stop |",
)
p.sub(
    "Brandt limits what a trade can lose if its stop is hit, not how much money is in it, so his figure cannot be set beside theirs:",
    "Brandt and Teo limit what a trade can lose if its stop is hit, not how much money is in it, so their figures cannot be set beside the others'. For Brandt:",
)
p.sub(
    "Cameron reports a winning streak and figures read from his own screen.",
    "Cameron reports a winning streak and figures read from his own screen. Teo's case for 1% is an invented sequence of ten trades.",
)
p.line_after(
    "- **A stop does not cap the loss.**",
    f"- **The same assumption, taught as fact.** Teo tells beginners that if the stop is hit \"you will lose a thousand dollars on the trade which is one percent of your trading account\" ({C}, 1:22:42). The planned broker says a stop order \"is not guaranteed a specific execution price and may execute significantly away from its stop price\" ({IBW}, para. 2841). The conflict is marked on [[order-types]].\n- **One percent at risk can be a large position.** Teo's own example puts 23.5% of the account into one share, and five such positions would exceed the account (this page's arithmetic). The course sets no limit on the number of open positions or on their total.",
)
p.save()

# ------------------------------------------------------------ risk-reward-ratio
p = Page("concepts/risk-reward-ratio.md")
p.sub(
    "Four sources in the wiki use the idea under different names: \"profit to loss ratio\", \"two to one\" and \"R\".",
    "Five sources in the wiki use the idea under different names: \"profit to loss ratio\", \"two to one\", \"R\" and the R multiple.",
)
p.line_after(
    "Adam Grimes measures every trade in \"R\", the amount first risked, and states stops and targets as multiples of it",
    f"\nRayner Teo's beginner course calls the same unit the R multiple and prefers it to dollars and percent, because those do \"not take into consideration your risk per trade\" ({C}, 13:59). His example sets a trade with no stop, $100 at risk for a gain of $50, against one with a $5 stop and a gain of $10, and calls the second the better trade ({C}, 14:31–17:05). The comparison holds per unit of risk. It does not say which trade was more likely to work (this page's reading).",
)
p.line_after(
    "| [[trading-channel-day-trading-strategy\\|Trading Channel 2021]], 40:37 |",
    f"| {CT}, 1:11:19–1:11:49 | 2 to 1, in an invented example | Half, in the same example | None. He gives no figure for his own trading |",
)
p.replace_line(
    "- **Three of the four sell courses.**",
    "- **Four of the five sell courses.** Cameron, Grimes, Teo and the author of the Trading Channel tutorial all teach for money. See [[finance-video-red-flags]].",
)
p.save()

# ------------------------------------------------------------ order-types
p = Page("concepts/order-types.md")
p.line_after(
    "- If the market is closed, the order goes through when it opens.",
    f"- A creator's beginner course on trading sets four orders side by side, each with a use and a drawback: the market order, the limit order, the buy stop and the stop loss ({C}, 25:51–32:32). Of the market order it says \"you know for sure that you'll be in the trade okay guaranteed\", at the cost of a worse price when the share moves fast ({C}, 26:22). See the conflict under \"When a stop or an order does not hold\".",
)
p.line_after(
    "- A creator's trend-continuation setup enters at the close of a confirming candle",
    f"- A second creator's setup buys at the open of the candle after a reversal candle, with the stop \"a distance below\" that candle's low. The distance is not given ({C}, 1:01:53). His buy stop is an order that buys only once the price has risen to a set level, used to enter a breakout, with the risk that the price falls straight back ({C}, 28:57–30:29). See {S}.",
)
p.line_after(
    "The last two are why his automated system failed after a good backtest.",
    f"""
> [!warning] Conflict
> A beginner course tells its viewers that with the right number of shares, if the stop is hit, "you will lose a thousand dollars on the trade which is one percent of your trading account" ({C}, 1:22:42). It also calls a market order a way to be in the trade "guaranteed" ({C}, 26:22). The broker planned for the trader says of its own orders that a stop order "is not guaranteed a specific execution price and may execute significantly away from its stop price" ({IBW}, para. 2841), and that a market order "may increase the likelihood of a fill" while it "provides no price protection" ({IBW}, para. 2811).
>
> The broker is the stronger source. It describes its own orders, which makes it tier 1 for them, against a tier 4 lecture that simplifies for beginners. The course's arithmetic gives the planned loss. The actual loss can be larger when the price jumps past the stop, as with the halts above.""",
)
p.save()

# ------------------------------------------------------------ short-selling
p = Page("concepts/short-selling.md")
p.sub(
    "No ingested source explains the mechanics of borrowing and selling shares. What the wiki holds is one practitioner's account of what trading short is like, and one creator's passing remark.",
    "The only explanation of the mechanics in the wiki is a creator's, in a beginner course, and it is an outline. Beyond that the wiki holds one practitioner's account of what trading short is like, and what two creators say in passing.",
)
p.before(
    "Alvarez's answer to the open-ended loss is a smaller position.",
    f"""Rayner Teo's beginner course is the one source that says how a short sale is done. It is tier 4.

- **The steps.** The trader borrows shares from the broker and sells them. Later he buys the same number in the market and returns them. If the price fell in between, the difference is his profit; if it rose, it is his loss ({C}, 18:37–20:40).
- **The broker does the handling.** The trader does not see the borrowing and the proceeds as separate steps ({C}, 20:10).
- **The loss** is "technically unlimited" and can exceed the deposit ({C}, 20:40). That agrees with Alvarez and Cameron above.
- **Not for his beginners.** His own setup is taught for buying only, since short selling "is more advanced" ({C}, 59:20).

He says nothing about what borrowing costs, about margin or about a broker closing the position.

""",
)
p.replace_line(
    "- **Costs are missing.**",
    "- **Costs are missing.** No source mentions what it costs to borrow shares or to hold a short position.",
)
p.sub(
    "- How short selling works at a broker: borrowing, fees, margin and forced buy-ins.",
    "- How short selling works at a broker: borrowing, fees, margin and forced buy-ins. The one outline of the steps, above, is a creator's and covers none of these.",
)
p.save()

# ------------------------------------------------------------ day-trading
p = Page("concepts/day-trading.md")
p.line_after(
    "- In January 2021, on the day of his largest loss:",
    f"- Rayner Teo, who sells trading courses, sets day trading beside two slower styles in a beginner course. For it: \"you can actually you know be profitable on most months right if you're good at it\", and a living can be made. Against it: stress, hours at the screen, and a year of salary given up if it fails ({C}, 1:26:18–1:26:49). Earlier in the course he says short-term traders make \"two percent four percent five percent a month\" and that this \"is possible\" ({C}, 05:43–06:15). He shows no record for either statement.\n- In the same course a swing trader holds for days to weeks on charts of one hour to one day, and a position trader for weeks to years on daily and weekly charts ({C}, 1:26:49–1:29:54).",
)
p.save()

# ------------------------------------------------------------ finance-video-red-flags
p = Page("concepts/finance-video-red-flags.md")
p.line_after(
    "| [[trading-channel-day-trading-strategy\\|Trading Channel 2021]] | \"The Only Day Trading Strategy You Will Ever Need\"",
    f"| {CT} | \"The Ultimate Stock Trading Course\"; the description promises \"A stock trading formula that works\" and \"high probability trading opportunities\" | A framework shown on charts its author calls cherry-picked (1:03:26), with no count of trades, no result and no rule for selling (1:01:53–1:02:25) |",
)
p.line_after(
    "- A mentorship programme with weekly trade alerts, pitched at the end of a strategy tutorial",
    f"- Two free guides sent to the viewer's email address, offered in the last minute of a beginner course whose description lists three paid programmes ({C}, 1:36:02–1:36:34, description).",
)
p.line_after(
    "- A trade presented as live whose outcome appears after an edit",
    f"- Income from trading given as a range with nobody named: \"two percent four percent five percent a month\", and day traders who are profitable in most months ({C}, 05:43, 1:26:18).",
)
p.line_after(
    "- $1,000 at 4.7% for ten years stated as $475 of interest",
    f"- $7.93 billion of a company worth $793 billion said to make its buyer a 10% owner, as the captions have it. The division gives 1% ({C}, 03:08).",
)
p.line_after(
    "- A red flag lowers trust in a claim; it does not make the claim false.",
    f"- Candour is not evidence either. One course says outright that its charts are picked and that losing trades are certain ({C}, 1:03:26). That is more than most of these videos say, and its method is still untested.",
)
p.save()

# ------------------------------------------------------------ pullback-to-broken-swing-level
p = Page("strategies/pullback-to-broken-swing-level.md")
p.line_after(
    "- Peter Brandt takes the opposite entry",
    f"- A second creator teaches a setup of the same family: a fall back to support, a trend line or a moving average in a stock that is above its 200-period average, entered on a reversal candle ({C}, 58:48–1:00:22). The two are set side by side on {S}.",
)
p.line_after(
    "- [[trading-channel-day-trading-strategy]]: the source.",
    f"- {S}: a second creator's pullback setup, compared there.",
)
p.save()

# ------------------------------------------------------------ trend-following-and-breakouts
p = Page("concepts/trend-following-and-breakouts.md")
p.line_after(
    "His blog gives the one table the wiki has on the switch itself.",
    f"\nA creator's beginner course states the rule outright, for someone picking stocks: \"if the s p 500 is above the 200 day moving average then you look to be a buyer\", and below it hold cash ({C}, 1:35:01). It is tier 4 and comes with no test. The same course describes buying a breakout as buying high to sell higher, without rules ({C}, 10:21–10:53). Its own setup is on {S}.",
)
p.save()

# ------------------------------------------------------------ backtesting-pitfalls
p = Page("concepts/backtesting-pitfalls.md")
p.line_after(
    "A second seller does the same with recordings.",
    f"\nA third says it of himself. Rayner Teo's beginner course shows five charts for its setup and tells the viewer: \"i've purposely picked those charts right that show see you winning trades because i find that it's easier to explain the concept\" ({C}, 1:03:26). He points out one losing signal ({C}, 1:05:29). Saying so does not turn the examples into a test. See {S}.",
)
p.save()

# ------------------------------------------------------------ paper-trading
p = Page("concepts/paper-trading.md")
p.line_after(
    "- **Cameron in 2024.**",
    f"- **Teo in 2019.** \"do it on demo paper trade first\", and move to the live market once confident ({C}, 1:24:45). He sets no test for being ready.",
)
p.save()

# ------------------------------------------------------------ value-investing
p = Page("concepts/value-investing.md")
p.replace_line(
    "- Returns: Berkshire's audited record, and studies of value strategies against an index.",
    f"- Returns: Berkshire's audited record, and studies of value strategies against an index. A beginner trading course asserts that stocks with a low price-to-book ratio are \"proven\" to outperform the market and names no study ({C}, 39:12). The claim is unsupported here until such a study is read; a candidate is on [[source-suggestions-2026-12]].",
)
p.save()

# ------------------------------------------------------------ source suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line(
    "| [[rayner-stock-trading-course]] | 1:37 |",
    f"| [[rayner-stock-trading-course]] | 1:37 | The channel's full beginner course, as a statement of what is taught. Read on 2026-12-11: a framework of trend, pullback and candle trigger with 1% at risk per trade and no exit, on charts the author says he picked. Kept as the idea page {S} |",
)
p.line_after(
    "| Barber and Odean, \"Trading Is Hazardous to Your Wealth\" (2000)",
    "| Fama and French, \"The Cross-Section of Expected Stock Returns\" (1992), and later work on whether the effect has lasted. Added 2026-12-11, as the owner agreed | 2 | [[value-investing]]: the claim in [[rayner-stock-trading-course]] that stocks with a low price-to-book ratio are proven to outperform. No ingested source supports or tests it |\n| A published test of candlestick patterns with exact definitions. One candidate, title from memory and to be checked: Marshall, Young and Rose, \"Candlestick Technical Trading Strategies: Can They Create Value for Investors?\" (2006). Added 2026-12-11 | 2 | [[technical-analysis]] and [[trend-pullback-with-candle-trigger]]: the candle shapes two creators teach as entry triggers, which nothing in the wiki tests |",
)
p.save()

# ------------------------------------------------------------ overview
p = Page("overview.md")
p.sub("The wiki rests on 58 sources: one chairman's letter, 28 YouTube videos,", "The wiki rests on 59 sources: one chairman's letter, 29 YouTube videos,")
p.sub("Another 5 videos are captured and queued.", "Another 4 videos are captured and queued.")
p.sub("| 4, unverified or promotional | 23 |", "| 4, unverified or promotional | 24 |")
p.sub(
    "It is kept as an untested strategy page, [[pullback-to-broken-swing-level]].",
    "It is kept as an untested strategy page, [[pullback-to-broken-swing-level]]. A beginner course by the host of the three trader interviews teaches a setup of the same family: a stock above its 200-period moving average, bought at support or at a shorter average when a reversal candle appears, with 1% of the account at risk. Its author says the charts are picked, and it has no rule for selling. It is kept as [[trend-pullback-with-candle-trigger]]. It teaches the moving average as a place to buy, which the one set of published tests does not support.",
)
p.sub("All four strategy pages have status `idea`.", "All five strategy pages have status `idea`.")
p.save()

# ------------------------------------------------------------ index
p = Page("index.md")
p.replace_line("- [[rayner-stock-trading-course]]: Rayner Teo's beginner stock trading course, 2019.", None)
p.line_after(
    "- [[cameron-biggest-red-day]]:",
    "- [[rayner-stock-trading-course]]: Rayner Teo's beginner stock trading course, April 2019. Terms and orders, a framework of trend, pullback and candle trigger, and 1% of the account at risk per trade. Charts picked by the author, no rule for selling, no test.",
)
p.replace_line(
    "- [[rayner-teo]]:",
    "- [[rayner-teo]]: Trading creator and interview host; three interviews and his own beginner course read.",
)
p.line_after(
    "- [[low-float-momentum-pullback]]:",
    "- [[trend-pullback-with-candle-trigger]]: Buy a stock above its 200-period moving average when a reversal candle appears at support or at a shorter average, with 1% of the account at risk. Status `idea`; from a tier 4 course, untested, and with no rule for selling.",
)
p.replace_line(
    "- [[short-selling]]:",
    "- [[short-selling]]: What trading short is like, from one practitioner, and the steps as one creator outlines them. Costs and the broker's side are a gap.",
)
p.save()

# ------------------------------------------------------------ log
p = Page("log.md")
p.text = p.text.rstrip("\n") + f"""

## [2026-12-11] ingest | Rayner Teo, "The Ultimate Stock Trading Course (for Beginners)" (April 2019)

- Filed as tier 4, as the owner approved: creator content from a seller of trading courses, with no test and no record. 97 minutes of automatic captions; slides and charts are not in the capture.
- [[rayner-stock-trading-course]] written from the queued stub: terms and four orders, fundamentals in outline, a framework of trend (200-period moving average), area of value (support, trend line or moving average) and entry trigger (reversal candle), a size rule of 1% of the account at risk, a worked example and three styles of trading. The author says his charts are picked; there is no rule for selling.
- New strategy page [[trend-pullback-with-candle-trigger]], status `idea`, as the owner approved. Its trend test, market filter, entry and size rule are exact; the area, the trigger shapes, the stop distance and the exit are open. Compared there with [[pullback-to-broken-swing-level]].
- Conflicts marked. On [[order-types]]: the course states the loss at a stop as a fixed sum and calls a market order guaranteed; the planned broker's own definitions say neither is. The broker is the stronger source. On [[technical-analysis]] and [[moving-averages]]: the course teaches the 50-period average as a place to buy and the 200 as a trend test; it is added to the existing callouts as a tier 4 voice that changes nothing in the weighing.
- Also updated: [[rayner-teo]] (what he teaches, what he sold in 2019, the contrast with a guest he credits), [[position-sizing]], [[risk-reward-ratio]], [[short-selling]] (the first outline of the steps in the wiki, tier 4), [[day-trading]], [[trend-following-and-breakouts]], [[backtesting-pitfalls]], [[paper-trading]], [[finance-video-red-flags]], [[value-investing]].
- The course's claim that stocks with a low price-to-book ratio are proven to outperform is recorded as unsupported and put on [[source-suggestions-2026-12]] as a gap, as the owner agreed, with a candidate source for candle shapes beside it.
- Overview, index and suggestions updated: 59 sources, 4 videos queued, five strategy pages, all with status `idea`.
"""
DONE.append(p)

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
