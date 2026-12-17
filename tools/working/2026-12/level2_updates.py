"""Topic-page updates for the ingest of cameron-level-2-market-data.

Every page is changed in memory first. Nothing is written unless every
anchor matched exactly once.
"""
import re
from pathlib import Path

ROOT = Path("/home/user/investment-wiki/wiki")
TODAY = "2026-12-09"
DONE = []

L2 = "[[cameron-level-2-market-data|Cameron Dec 2016]]"
L2T = "[[cameron-level-2-market-data\\|Cameron Dec 2016]]"
BOOK = "[[cameron-how-to-day-trade-audiobook|Cameron book 2024]]"
FTC = "[[ftc-v-warrior-trading-2022|FTC complaint 2022]]"
ORDER = "[[ftc-v-warrior-trading-2022|FTC order 2022]]"


class Page:
    def __init__(self, rel):
        self.path = ROOT / rel
        self.text = self.path.read_text(encoding="utf-8")

    def sub(self, old, new):
        n = self.text.count(old)
        assert n == 1, f"{self.path.name}: {n} matches for {old[:70]!r}"
        self.text = self.text.replace(old, new)

    def before(self, anchor, block):
        self.sub(anchor, block + anchor)

    def after(self, anchor, block):
        self.sub(anchor, anchor + block)

    def _line(self, startswith):
        lines = self.text.split("\n")
        hits = [i for i, l in enumerate(lines) if l.startswith(startswith)]
        assert len(hits) == 1, f"{self.path.name}: {len(hits)} lines start with {startswith[:70]!r}"
        return lines, hits[0]

    def line_after(self, startswith, new_line):
        lines, i = self._line(startswith)
        lines.insert(i + 1, new_line)
        self.text = "\n".join(lines)

    def replace_line(self, startswith, new_line):
        lines, i = self._line(startswith)
        if new_line is None:
            del lines[i]
        else:
            lines[i] = new_line
        self.text = "\n".join(lines)

    def append(self, block):
        self.text = self.text.rstrip("\n") + "\n" + block + "\n"

    def touch(self):
        self.text, n = re.subn(r"(?m)^updated: .*$", f"updated: {TODAY}", self.text, count=1)
        assert n == 1, f"{self.path.name}: no updated field"

    def save(self):
        self.touch()
        DONE.append(self)


# ---------------------------------------------------------------- ross-cameron
p = Page("entities/ross-cameron.md")
p.sub(
    "the company's letter about it and two of his own recordings from 2024: a video, and his book read aloud. Two more of his videos are captured and not yet read.",
    "the company's letter about it and three of his own recordings: a video of 2016 on order-book data, and from 2024 a video and his book read aloud. One more of his videos is captured and not yet read.",
)
p.before(
    "### His own account in 2024\n",
    f"""### A video of 2016, before the case

"How to use Level 2 market data for Day Trading", uploaded on 14 December 2016. It is the earliest of his recordings in the wiki and the only one from before the period the complaint covers.

- **What it is.** An explanation of the order-book display, order routing, dark pools and trading halts, followed by recordings of five of his own trades. The mechanics are on [[order-book]].
- **Held back, by his own account.** He calls it the "cliffnotes version", says the depth is kept for paying students, and does not expect a viewer to trade profitably from it ({L2}, 02:36–03:07).
- **An entry and a stop.** He buys "the first candle to make a new high" after a pullback and sets the stop "at the low of the pullback" ({L2}, 41:10). His book of 2024 gives neither. The two are combined on [[low-float-momentum-pullback]].
- **The simulator as the gate.** Two profitable months in the company's simulator and "you're ready to transition to real money" ({L2}, 52:32). See [[backtesting-pitfalls]].
- **He looks at students' practice trades.** "I can actually look at their trades" ({L2}, 50:57–51:30). The regulator later drew on those simulator records ({FTC}, para. 82).
- **Why traders fail, in 2016.** "Inevitably 90% of Traders will fail", for lack of "the strategy the framework and the support", and to trade profitably "all you have to do is focus on your metrics" ({L2}, 53:33–54:04). See [[day-trading]].
- **His screen then.** A float under 100 million shares, "ideally under 10 million" ({L2}, 13:01). The book says 50 million, preferably under 20 million ({BOOK}, 1:19:16).

""",
)
p.sub(
    "The book has no strategy page for that reason, as the owner chose.",
    "On the book alone there was no strategy page for that reason, as the owner chose. The video of 2016, read afterwards, supplies an entry and a stop, and the two are combined on [[low-float-momentum-pullback]].",
)
p.line_after(
    "| 2016 | About $225,000 | 17:43 |",
    f"| 12 months to December 2016 | About $210,000, \"trading two hours a day\" | ({L2T}, 50:27) |",
)
p.before(
    '- **"Audited".** He says the last seven years are audited',
    f"- **2016, stated twice.** In December 2016 he gave about $210,000 for the previous 12 months ({L2}, 50:27). In 2024 he gave about $225,000 for the calendar year. The two periods differ by a few weeks, and the figures are close enough to agree.\n"
    f"- **A best day larger than the best month.** The same video's captions give his best day of 2016 as \"over $110,000\" and his best month as \"a34 ,000\" ({L2}, 49:27–49:57). Both cannot be right beside $210,000 for the year. The likeliest reading is a best day of $10,000 (this page's reading).\n",
)
p.before(
    "## In the wiki\n",
    f"""> [!warning] Conflict
> His first years. In the video of 2016 he says a simulator would have saved him "over $30,000 in trading losses that I incurred during my first 18 months as a Trader" ({L2}, 50:57). In the book of 2024 he made about $30,000 in his first year and lost it in the second ({BOOK}, 29:30–31:33).
>
> Neither is stronger. Both are his own words, read from captions. The same sum appears as a loss in one and as a gain later lost in the other. On the book's account the first 18 months may have ended near zero, where the video has them ending $30,000 down. The earlier statement was made while presenting the simulator his company sells.

""",
)
p.sub(
    "Two of his recordings are read and two are queued.",
    "Three of his recordings are read and one is queued.",
)
p.sub(
    "| [[cameron-level-2-market-data]] | 2016-12-14 | Before |",
    "| [[cameron-level-2-market-data]] | 2016-12-14 | Before. Read on 2026-12-09 |",
)
p.before(
    "What the video of September 2024 shows on that point:\n",
    f"""What the video of December 2016 shows. It is from before the order, so the order does not apply to it. It shows the kind of statement the order later barred:

- Two profitable months in the simulator and a student is "ready to transition to real money" ({L2}, 52:32). The order bars the claim that simulator practice gives a customer enough experience to be consistently profitable ({ORDER}, order sec. II.A).
- Results of his own stated beside a pitch: about $210,000 in 12 months, and $4,365 in about ten minutes ({L2}, 50:27, 48:24).
- The description now carries the later disclaimer. The audio is unchanged. See [[finance-video-red-flags]].

""",
)
p.replace_line(
    "- His entries, stops and targets. The book does not give them",
    "- His method in full. The video of 2016 gives an entry and a stop in a sentence each. What he means by a pullback, a bull flag and a flat top breakout is not in any source read, and his current plan goes to paying members.",
)
p.line_after(
    "- [[day-trading]]: what the case adds on the odds.",
    "- [[order-book]]: the display he trades from, and his claims about routing.\n- [[low-float-momentum-pullback]]: his screen, entry and stop as an untested strategy page.",
)
p.save()

# ---------------------------------------------------------------- order-types
p = Page("concepts/order-types.md")
p.line_after(
    "- Short-term traders use limit orders as entries.",
    f"- A day trader who sells courses says he does not use market orders at all, only limit orders, and that with a wide gap between buying and selling prices he posts his sell order at the asking price and waits ({L2}, 16:39, 28:39–29:11). What that gap is, and where an order is sent, is on [[order-book]].",
)
p.line_after(
    "  - **In his automated system** the exit was a 15 cent trailing stop",
    f"  - **In a video of 2016** he says where it goes in one of his trades: \"you set your stop at the low of the pullback\" ({L2}, 41:10). See [[low-float-momentum-pullback]].",
)
p.line_after(
    "- **Halts.** US exchanges pause a share that moves too fast.",
    f"- **Halts, in more detail.** His video of 2016 describes the mechanism as he saw it then. A share has \"volatility bands\". Once the price is outside them it has 15 seconds to return, and if it does not, trading pauses for five minutes. He calls this the \"limit up limit down\" halt ({L2}, 42:42–43:14, 43:44). The band in his example is 10%, and thresholds are looser in the first 15 minutes of the day ({L2}, 44:15, 46:19). \"When stocks get halted there's nothing we can do\" ({L2}, 42:42). He still buys just before a halt in one recording ({L2}, 42:12–42:42). No rule is cited, and the figures are ten years old.",
)
p.replace_line(
    "- **Spreads.** The difference between buying and selling prices is never mentioned",
    "- **Spreads.** One day trader describes the difference between buying and selling prices; see [[order-book]]. No source measures it, and none mentions the charge for converting currency.",
)
p.replace_line(
    "- **Order routing.** Where an order is sent, who fills it and how a fractional share is held.",
    "- **Order routing.** One day trader's account of where an order is sent is on [[order-book]]. How the owner's broker routes an order, and how a fractional share is held, is not covered.",
)
p.line_after(
    "- [[mean-reversion-trading]], [[position-sizing]]: where a stop-loss is disputed.",
    "- [[order-book]]: the buying and selling prices an order meets, depth, routing and hidden orders.",
)
p.save()

# ---------------------------------------------------------------- day-trading
p = Page("concepts/day-trading.md")
p.sub(
    "The method itself is in a queued source. See [[ross-cameron]].",
    "His entry and stop, from a video of 2016, are on [[low-float-momentum-pullback]].",
)
p.line_after(
    "- His book of the same year puts the odds more strongly.",
    f"- In 2016, before the regulator's case, he put a number on it: \"inevitably 90% of Traders will fail\", for lack of \"the strategy the framework and the support\". He gave no source, and went on: \"all you have to do is focus on your metrics\" ({L2}, 53:33–54:04).",
)
p.sub(
    "It gives no entry, stop or target, so the screen is recorded here as a description and has no strategy page, as the owner chose.",
    "It gives no entry, stop or target, and on the book alone the owner chose to keep the screen here as a description. A video of 2016, read afterwards, supplies an entry and a stop, and the two are combined on the strategy page [[low-float-momentum-pullback]], also as the owner chose.",
)
p.line_after(
    "- **What is missing.** Indicators are",
    f"- **The screen has moved.** In December 2016 his float limit was 100 million shares, \"ideally under 10 million\" ({L2}, 13:01). The book says 50 million, preferably under 20 million. He does not say why it changed.\n"
    f"- **Why few shares matter, on his account.** A share with few standing orders moves far on one order, and he reads the spacing of those orders as \"the potential for volatility\" ({L2}, 06:17–06:48). See [[order-book]].\n"
    f"- **The opposite of what an investor wants.** He says shares of large companies make \"great vehicles for long-term investment because they're lower risk\", and that \"the desires of an investor are almost the opposite of the desires of a day trader\" ({L2}, 11:26–11:57).",
)
p.line_after(
    "- On small accounts the book says two things.",
    f"- His video of 2016 gives one month of a small account: $1,000 at the start and $765 made by the end. With so small an account he \"couldn't really make a lot of money\", so he took the best trades in his main account too ({L2}, 30:13–30:44). The captions also give the starting amount as \"$11,000\".",
)
p.replace_line(
    "- **Two queued sources are from the other side.**",
    "- **One queued source is from the other side.** It is a video by Ross Cameron, whose company the FTC's case concerns. Three of his recordings have been read. See [[ross-cameron]].",
)
p.line_after(
    "> His book of the same year does say it is hard:",
    f">\n> His earliest statement in the wiki, from December 2016, is the 2020 diagnosis with a number: 90% \"will fail\", and \"not because they're not trying hard but because they lack the strategy the framework and the support\" ({L2}, 53:33–54:04). The figure has no source. Strategy, framework and support are what his company sells.",
)
p.replace_line(
    "- Whether the screen above selects shares that go on rising.",
    "- Whether the screen above selects shares that go on rising. It could be tested with price, volume and float data. See [[low-float-momentum-pullback]] for what a test would need.",
)
p.line_after(
    "- [[technical-analysis]]: the toolkit day traders use.",
    "- [[order-book]]: what a day trader reads besides the chart.\n- [[low-float-momentum-pullback]]: one seller's screen, entry and stop as an untested strategy page.",
)
p.save()

# ---------------------------------------------------------------- backtesting-pitfalls
p = Page("concepts/backtesting-pitfalls.md")
p.line_after(
    "- **An outcome shown after an edit.**",
    f"\nA second seller does the same with recordings. Ross Cameron's video of 2016 replays five of his own trades, all profitable, taken \"at some point over the last few months\" ({L2}, 28:09). One of his rules rests on \"I know statistically that we get a quick snap\", with no count ({L2}, 39:05). See [[low-float-momentum-pullback]].",
)
p.after(
    "Thirty days is also a short sample (this page's reading). See [[order-types]].\n",
    f"\n**What price bars leave out.** In a video of 2016 he says his results depend on the order-book display and could not be had \"just looking at the charts\" ({L2}, 48:56). His signals there are very large resting orders, which no record of prices holds. This page's reading: a test on price bars can check his screen and his chart entry. It cannot check the part he calls decisive, and a test that includes it would need recorded order-book data. See [[order-book]].\n",
)
p.line_after(
    '- He states the limit himself: "trading with real money is a little different"',
    f"- His video of 2016 set the gate lower and stated it flatly. The simulator shows whether the last 30 days would have been profitable with real money, and after two such months \"you're ready to transition to real money\" ({L2}, 52:32). The measures are accuracy and the ratio of average win to average loss ({L2}, 52:01).\n"
    f"- In the same video he says a simulator \"would have saved me over $30,000 in trading losses\" in his first 18 months ({L2}, 50:57). That is a claim about what would have happened, from the seller of the simulator.",
)
p.line_after(
    "- [[order-types]]: slippage, unfilled orders and halts.",
    "- [[order-book]]: what a fill depends on, and signals that price bars do not hold.\n- [[low-float-momentum-pullback]]: a second setup with examples and no test.",
)
p.save()

# ---------------------------------------------------------------- incentives
p = Page("concepts/investment-industry-incentives.md")
p.line_after(
    "- **His view of other sellers.**",
    f"- **A free lesson that holds back.** In a video of 2016 he calls the lesson the \"cliffnotes version\", says the depth is in the company's paid courses and that teaching it free would not be \"fair\" to paying students, and does not expect viewers to trade profitably from it. He expects that they will \"want to learn more\" ({L2}, 02:36–03:07). The free video is the shop window, in his own words.",
)
p.after(
    "The wiki has no source on how brokers that charge no commission are paid.",
    f"\n\nOne source makes a claim about where a broker's interest lies when it chooses the venue for a customer's order. Ross Cameron says a broker may route to a venue with which it has \"an arranged discount rate\", or match the order inside the firm, and that this \"may be good for the broker but it may not be good for you\" ({L2}, 18:14–18:45). It is a course seller's remark of 2016 with no evidence and no broker named. It is the wiki's only statement on the subject and a pointer to check, not a finding. He names the broker whose platform he uses in the same passage ({L2}, 17:12–17:43), and the regulator later alleged that his company steered customers to brokers in a rebate programme ({FTC}, para. 84). See [[order-book]].",
)
p.save()

# ---------------------------------------------------------------- red flags
p = Page("concepts/finance-video-red-flags.md")
p.replace_line(
    '- "90% of traders lose money"',
    f'- "90% of traders lose money" ([[fintek-buffett-advice-2026|Fin Tek 2025]], 15:58). "Inevitably 90% of Traders will fail", from a seller of trading courses ({L2}, 53:33). Neither gives a source.',
)
p.line_after(
    "- A book whose list of necessary equipment matches",
    f"- A free lesson its author calls the \"cliffnotes version\", with the depth kept for \"premium classes\". He does not expect viewers to profit from it and expects them to \"want to learn more\" ({L2}, 02:36–03:07). Its last five minutes present the company's simulator ({L2}, 50:27–54:04).",
)
p.line_after(
    "- A test for choosing a teacher that the author sets and then passes.",
    f"- A result credited to the tool being taught: $4,365 \"in 10 minutes of trading\", then \"12 minutes\", with the order-book display \"a huge part of that\" ({L2}, 48:24–48:56). The five trades replayed are his own and all profitable.\n"
    f"- Other people's gains with nobody named: traders \"who were smart\" made tens or hundreds of thousands of dollars on two shares that multiplied in days ({L2}, 36:00–36:31). Nothing is said of those who bought late.",
)
p.line_after(
    "- **The small print in 2024.**",
    f"- **A newer disclaimer on an older video.** A video of 2016 now carries the later description: most traders lose money, and \"Prove profitability in a simulator before trading with real money\". The audio is unchanged. It says two profitable simulator months mean \"you're ready to transition to real money\" and that to trade profitably \"all you have to do is focus on your metrics\" ({L2}, 52:32, 54:04). The description of a video can be newer than what is said in it.",
)
p.line_after(
    "- **One strategy away.**",
    f"- **Strategy, framework and support.** In 2016: 90% of traders fail \"not because they're not trying hard but because they lack the strategy the framework and the support\" ({L2}, 53:33–54:04). Those three are what the company sells.",
)
p.save()

# ---------------------------------------------------------------- risk-reward
p = Page("concepts/risk-reward-ratio.md")
p.line_after(
    "| [[cameron-why-i-make-youtube-videos\\|Cameron Sep 2024]], 36:35–37:06 |",
    f"| {L2T}, 49:27 | 2 to 1 planned: \"I risk 100 to make 200\" | Not stated | None |",
)
p.line_after(
    "- He says most traders who fail trade with an inverted ratio.",
    f"- A video of 2016 shows the plan and the practice side by side. He says \"I focus on a 2 to1 profit loss ratio\" ({L2}, 49:27). In a trade replayed in the same video he sells three quarters of the position early, and says \"once I have profit I start to take some off the table\" ({L2}, 45:47, 46:50). Selling part before the target lowers the ratio realised on the whole position (this page's arithmetic).\n"
    f"- There he calls accuracy and the profit loss ratio a trader's \"metrics\", and uses them on simulator results to decide when a student is ready for real money ({L2}, 52:01–52:32). See [[backtesting-pitfalls]].",
)
p.sub(
    "A similar claim in his video is on [[position-sizing]].",
    f"A similar claim in his video of 2024 is on [[position-sizing]]. In a video of 2016 he says of one entry \"I know statistically that we get a quick snap\", and shows no count ({L2}, 39:05).",
)
p.line_after(
    "- [[pullback-to-broken-swing-level]]: a setup with a 2 to 1 target and a claimed win rate.",
    "- [[low-float-momentum-pullback]]: a second setup with a 2 to 1 target, and partial exits that work against it.",
)
p.save()

# ---------------------------------------------------------------- short-selling
p = Page("concepts/short-selling.md")
p.line_after(
    "- **Short sellers talk their position.**",
    f"- **A forced exit, seen from the buying side.** In a video of 2016 he describes a share that is up 100% on the day. Those who sold it short the day before are \"down big time\" and start to buy back, and \"their broker may even be covering for them because they've hit a margin call\", buying at whatever price is offered ({L2}, 31:15). That buying adds to the other buyers and can produce \"extreme moves parabolic moves\" ({L2}, 31:45). He trades on it. See [[low-float-momentum-pullback]].",
)
p.line_after(
    "- [[market-bubbles]]: the setting in which shorting is most tempting.",
    "- [[order-book]]: large buy orders that may be short sellers buying back.",
)
p.save()

# ---------------------------------------------------------------- price-action-patterns
p = Page("concepts/price-action-patterns.md")
p.after(
    "The tutorial is tier 4 and untested. See [[pullback-to-broken-swing-level]].\n",
    f"\nA second seller uses the same family on a one-minute chart. Ross Cameron calls it a bull flag, enters on \"the first candle to make a new high\" and puts the stop \"at the low of the pullback\" ({L2}, 41:10–41:41). He defines neither the flag nor the pullback. It is tier 4 and untested. See [[low-float-momentum-pullback]].\n",
)
p.sub(
    "The one pullback setup with a strategy page comes from a different source and is untested; see [[pullback-to-broken-swing-level]].",
    "The two pullback setups with strategy pages come from other sources and are untested; see [[pullback-to-broken-swing-level]] and [[low-float-momentum-pullback]].",
)
p.save()

# ---------------------------------------------------------------- technical-analysis
p = Page("concepts/technical-analysis.md")
p.sub(
    f"({BOOK}, 4:17:21–4:17:53). The book defines none of them.",
    f"({BOOK}, 4:17:21–4:17:53). The book defines none of them. A video of 2016 shows one, the bull flag, in a trade, with the entry at \"the first candle to make a new high\" ({L2}, 41:10–41:41). See [[low-float-momentum-pullback]].",
)
p.line_after(
    "- [[finance-video-red-flags]]: how trading courses are sold.",
    "- [[order-book]]: what one day trader reads besides the chart.",
)
p.save()

# ---------------------------------------------------------------- interactive-brokers
p = Page("entities/interactive-brokers.md")
p.line_after(
    "- **Order types.** Which ones it supports",
    "- **Market data and routing.** Whether it supplies order-book data and at what price, and how it routes an order by default. [[order-book]] has one day trader's description of another broker's platform in 2016, and his claim that a broker's automatic routing may serve the broker.",
)
p.line_after(
    "- [[order-types]]: the orders the sources describe.",
    "- [[order-book]]: buying and selling prices, depth and routing, from one day trader.",
)
p.save()

# ---------------------------------------------------------------- position-sizing
p = Page("concepts/position-sizing.md")
p.line_after(
    "- **The whole account in one stock.**",
    f"- **Risk raised when he can \"justify\" it.** In a video of 2016 the amount at risk per trade is not fixed. He risks $100 to make $200, and at times $1,000 or $2,000, \"because I know I can justify the risk\" ({L2}, 49:27–49:57). He also adds to a position that strengthens and sells most of it on the way up ({L2}, 45:47, 46:50). He gives no rule for when the larger amount applies.",
)
p.save()

# ---------------------------------------------------------------- audiobook source page
p = Page("sources/cameron-how-to-day-trade-audiobook.md")
p.sub(
    "The book has no strategy page, as the owner chose: its screen is kept on [[day-trading]] and its risk rules on [[position-sizing]].",
    "On the book alone there was no strategy page, as the owner chose: its screen is kept on [[day-trading]] and its risk rules on [[position-sizing]]. A video read on 2026-12-09, [[cameron-level-2-market-data]], supplied an entry and a stop, and the screen is now also on [[low-float-momentum-pullback]].",
)
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[cameron-level-2-market-data]]: Ross Cameron on order-book data, 2016.", None)
p.line_after(
    "- [[cameron-how-to-day-trade-audiobook]]: Ross Cameron's book",
    "- [[cameron-level-2-market-data]]: Ross Cameron on the order-book display, order routing, dark pools and halts, December 2016, with recordings of five of his own winning trades. States an entry and a stop. Says it is a partial lesson, and ends in a pitch for his simulator.",
)
p.line_after(
    "- [[day-trading]]: The shortest time frame.",
    "- [[order-book]]: Bid, ask and spread, depth, market makers, routing, dark pools and the list of trades, as one day trader describes them. Vocabulary and claims to check; no measurement.",
)
p.line_after(
    "- [[pullback-to-broken-swing-level]]: Enter on a double bottom",
    "- [[low-float-momentum-pullback]]: Buy the first new high after a pause in a small company's share that is up on news. Status `idea`; one course seller's screen, entry and stop from two recordings, untested and not yet precise enough to code.",
)
p.sub(
    "from a 2024 video and his book. Two videos queued.",
    "from a 2016 video, a 2024 video and his book. One video queued.",
)
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub(
    "The wiki rests on 35 sources: one chairman's letter, 26 YouTube videos, six blog articles, one set of court filings and one company statement. Another 7 videos are captured and queued.",
    "The wiki rests on 36 sources: one chairman's letter, 27 YouTube videos, six blog articles, one set of court filings and one company statement. Another 6 videos are captured and queued.",
)
p.sub("| 4, unverified or promotional | 21 |", "| 4, unverified or promotional | 22 |")
p.sub(
    "Its break-even arithmetic is on [[risk-reward-ratio]].",
    "Its break-even arithmetic is on [[risk-reward-ratio]]. An older video of his, from 2016, explains the order book, order routing and trading halts as he sees them, and states the entry and stop the book withholds. The mechanics are on [[order-book]] as vocabulary and claims to check. The setup is kept as a second untested strategy page, [[low-float-momentum-pullback]].",
)
p.line_after(
    "- **Why do day traders lose?**",
    "- **Does the order book tell a trader anything?** One course seller buys and sells on very large waiting orders and says charts alone are not enough. He shows five winning trades of his own and no count. No other source addresses it. See [[order-book]].",
)
p.sub("All three strategy pages have status `idea`.", "All four strategy pages have status `idea`.")
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line(
    "| [[cameron-level-2-market-data]] | 0:55 |",
    "| [[cameron-level-2-market-data]] | 0:55 | Order-book mechanics; relevant to how orders fill. Read on 2026-12-09: a partial lesson by his own account. The mechanics are on [[order-book]], and its entry and stop are on the idea page [[low-float-momentum-pullback]] |",
)
p.sub(
    "| Interactive Brokers: fee schedule, the entity that serves Swiss residents, API and paper-trading documentation | 1 | [[interactive-brokers]], [[llm-trading-agents]] |",
    "| Interactive Brokers: fee schedule, the entity that serves Swiss residents, API and paper-trading documentation, and its documentation on market data and order routing (the last two added 2026-12-09) | 1 | [[interactive-brokers]], [[llm-trading-agents]], [[order-book]] |",
)
p.sub(
    "| US exchange and regulator rules on trading halts. Added 2026-12-08 | 1 | [[order-types]]: why a stop does not hold through a halt |",
    "| US exchange and regulator rules on trading halts, including the \"limit up limit down\" mechanism Cameron describes. Added 2026-12-08 | 1 | [[order-types]]: why a stop does not hold through a halt |\n"
    "| US regulator material on how orders are routed and executed: investor guidance on trade execution, the rule on best prices across venues, and the routing reports brokers must publish. Added 2026-12-09 | 1 | [[order-book]], [[investment-industry-incentives]]: Cameron's claims about routing and about what a broker gains from it |\n"
    "| Larry Harris, \"Trading and Exchanges: Market Microstructure for Practitioners\" (2003). Added 2026-12-09 | 2 | [[order-book]]: spreads, market makers, routing and hidden orders from a textbook instead of a course seller |",
)
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append(
    """
## [2026-12-09] ingest | How to use Level 2 market data for Day Trading (Ross Cameron)

- Source: [[cameron-level-2-market-data]], a video of 55 minutes uploaded on 14 December 2016. Tier 4, as the owner confirmed after a takeaways note.
- New concept page, as the owner approved: [[order-book]]. It holds the bid, ask and spread, depth, market makers, routing, dark pools and the list of trades from this video and from the basics chapter of his book. One seller's description, with the broker's own documentation listed as the gap.
- New strategy page with status `idea`, as the owner chose: [[low-float-momentum-pullback]]. It joins the book's stock screen to this video's entry and stop. This reverses the decision taken for the book alone, which gave no entry or exit. The join is the wiki's own step and is marked as such.
- Extended: [[ross-cameron]], [[day-trading]], [[order-types]] (halts in more detail, limit orders, where his stop goes), [[backtesting-pitfalls]] (signals that price bars do not hold; the simulator gate of 2016), [[investment-industry-incentives]] (his routing claim; a free lesson that holds back), [[finance-video-red-flags]], [[risk-reward-ratio]], [[position-sizing]], [[short-selling]], [[price-action-patterns]], [[technical-analysis]], [[interactive-brokers]], [[source-suggestions-2026-12]], [[index]], [[overview]].
- Contradictions: on [[ross-cameron]] a new conflict note on his first years, a loss of over $30,000 in 18 months here against a gain of about $30,000 in the first year in the book. His float limit differs between 2016 and 2024, recorded on [[day-trading]] and on the strategy page. The description's later disclaimer against the unchanged audio is on [[finance-video-red-flags]].
- Added to the suggested sources: a market-structure textbook, US regulator material on order routing, and Interactive Brokers' documentation on market data and routing.
- Six videos remain queued, one of them Cameron's.
"""
)
p.text = p.text  # log has an updated field as well
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
