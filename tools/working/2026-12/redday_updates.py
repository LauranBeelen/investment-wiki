"""Topic-page updates for the ingest of cameron-biggest-red-day.

Every page is changed in memory first. Nothing is written unless every
anchor matched exactly once.
"""
import re
from pathlib import Path

ROOT = Path("/home/user/investment-wiki/wiki")
TODAY = "2026-12-09"
DONE = []

RD = "[[cameron-biggest-red-day|Cameron Jan 2021]]"
RDT = "[[cameron-biggest-red-day\\|Cameron Jan 2021]]"
L2 = "[[cameron-level-2-market-data|Cameron Dec 2016]]"
BOOK = "[[cameron-how-to-day-trade-audiobook|Cameron book 2024]]"
V24 = "[[cameron-why-i-make-youtube-videos|Cameron Sep 2024]]"
FTC = "[[ftc-v-warrior-trading-2022|FTC complaint 2022]]"
ANA = "[[cameron-rules-against-practice]]"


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
    "three of his own recordings: a video of 2016 on order-book data, and from 2024 a video and his book read aloud. One more of his videos is captured and not yet read.",
    "four of his own recordings: a video of 2016 on order-book data, a video of January 2021 on his largest losing day, and from 2024 a video and his book read aloud.",
)
p.before(
    "### His own account in 2024\n",
    f"""### His largest losing day, January 2021

"Biggest Red Day of My Career (to date) -$65k", uploaded on 13 January 2021. He talks through the day with a member of his chat room. How the day compares with the rules he teaches is on {ANA}.

- **The loss.** About $65,000 across two accounts, against a daily goal of $10,000, with the month already about $100,000 down ({RD}, 02:18–02:50, 52:50, 06:31–07:02).
- **How, on his account.** He chased, bought before his entry signal, and raised his size as the loss grew: "every trade basically taking with big size cuz I'm trying to recover" ({RD}, 12:14, 17:58, 22:40–23:10). See [[investor-behaviour]].
- **A limit he had gone round.** In 2020, when he reached the maximum loss in his retirement account, he carried on in his main account ({RD}, 49:43–50:15). After this loss he had his broker set a new limit. See [[position-sizing]].
- **Too large to leave.** He could not sell 30,000 to 50,000 shares at once without moving the price, and says a simulator would have let him ({RD}, 45:01–45:33). See [[order-types]] and [[backtesting-pitfalls]].
- **His diagnosis.** His emotions and a "cold market". "My strategy is sound" ({RD}, 28:22, 48:40).
- **"Trading is not easy."** "Trading even for someone who's been doing it for a long time can be very difficult" ({RD}, 01:47). Four months earlier, in a welcome video for people who had signed up for his free webinar, he said most day traders lose "not because trading is hard" ({FTC}, para. 54). See [[day-trading]].
- **The guest.** Introduced as a "member of the 100K club" ({RD}, 04:25). The complaint describes the club as a badge for students who sent in winning statements ({FTC}, para. 66).
- **His broker.** Lightspeed ({RD}, 49:43), one of the two brokers the complaint names in the company's rebate programme ({FTC}, para. 84).

""",
)
p.line_after(
    "| 2020 | $5 million | 31:50 |",
    f"| December 2020 | $740,000 gross, $650,000 after fees and commissions | ({RDT}, 06:31) |\n"
    f"| 12 January 2021 | A loss of about $65,000, his largest in one day | ({RDT}, 02:18–02:50) |",
)
p.before(
    '- **"Audited".** He says the last seven years are audited',
    f"- **2020, stated twice.** In January 2021 he gave \"a little over 5 million gross profit\" for 2020 ({RD}, 10:10). In 2024 he gave $5 million. The two agree.\n"
    f"- **What trading cost him.** The December 2020 figures put fees and commissions at $90,000 for the month, about 12% of the gross profit (this page's arithmetic). It is the only cost figure he gives in the four recordings.\n",
)
p.sub(
    "which would put the overall figure below 69% (this page's arithmetic).",
    f"which would put the overall figure below 69% (this page's arithmetic). In January 2021 he says \"I lose 30% of the time statistically\" ({RD}, 54:52).",
)
p.sub(
    "Three of his recordings are read and one is queued.",
    "All four of his captured recordings are read.",
)
p.sub(
    "| [[cameron-biggest-red-day]] | 2021-01-13 | Before, and inside the period the complaint covers |",
    "| [[cameron-biggest-red-day]] | 2021-01-13 | Before, and inside the period the complaint covers. Read on 2026-12-09 |",
)
p.before(
    "What the video of September 2024 shows on that point:\n",
    f"""What the video of January 2021 shows. It is also from before the order, and inside the period the complaint covers:

- It makes no pitch for a course. It does state his results at length: over $5 million for 2020, $650,000 for December, a single trade of $120,000 and "$200,000 in one day" ({RD}, 10:10, 06:31, 46:37, 59:30).
- Its guest is presented by his membership of the "100K club" ({RD}, 04:25), which the complaint treats as part of the advertising ({FTC}, paras. 63 and 66).
- On the simulator he says what the complaint also says, that it does not match the market: with real money and large positions he could not sell as a simulator would let him ({RD}, 45:01; {FTC}, para. 82).

""",
)
p.line_after(
    "- His method in full.",
    "- How often his limits were passed. The video of January 2021 describes one day and mentions others in 2020, with no count.",
)
p.line_after(
    "- [[day-trading]]: what the case adds on the odds.",
    f"- {ANA}: his stated rules set beside his largest losing day.\n- [[investor-behaviour]]: chasing a loss within a day, in his own words.",
)
p.save()

# ---------------------------------------------------------------- position-sizing
p = Page("concepts/position-sizing.md")
p.line_after(
    "- **The rules against his own figures.**",
    f"""
A video of January 2021 shows these rules under strain. It is his own account of his largest losing day, about $65,000 ({RD}, 02:18–02:50). The rule-by-rule comparison is on {ANA}.

- **Size went up as the loss grew.** "Now, I'm every trade basically taking with big size cuz I'm trying to recover": positions of 25,000, 30,000 and 38,000 shares on a day he began with 1,000 ({RD}, 11:11, 15:50, 17:58, 21:38).
- **The day's loss was six and a half times the day's goal.** His goal was $10,000 ({RD}, 52:50). The book sets the day's maximum loss equal to the goal.
- **A broker-held limit covered one account.** "I start the day on my retirement account, I hit the max loss, and then I trade in my main account." He says he did this "quite a bit" in 2020 ({RD}, 49:43–50:15).
- **A limit he sets, he can lift.** His own share limit for the next day is one he "could choose to override" ({RD}, 50:46–51:17).
- **Why small size is resisted.** It rules out a quick recovery. At $650 a day the loss would take 100 days to earn back: "what's even the point?" ({RD}, 32:32, 41:57–42:28).
- **The market sets a ceiling on size.** He cannot sell 30,000 to 50,000 shares at once without moving the price, and describes profits that fall as size rises "because of liquidity issues in the market" ({RD}, 45:01–45:33, 47:38). His largest wins come from the same large size ({RD}, 46:07–46:37).
- **The remedy of 2024 is already here.** For the next day he sets a maximum loss of $2,500 and at most 6,000 shares, and calls it "trader rehab" ({RD}, 32:01, 55:24–56:25). This supports the point above that the 2024 video presents an old rule as new.""",
)
p.line_after(
    "| [[cameron-how-to-day-trade-audiobook\\|Cameron book 2024]], 2:59:04, 3:00:06 |",
    f"| {RDT}, 49:43, 55:24–56:25 | After a $65,000 day: a maximum loss of $10,000 held by the broker, his own of $2,500, and at most 6,000 shares | Day trading, his plan for the following day. His usual size then was 30,000 to 50,000 shares |",
)
p.sub(
    f"His own tighter limits rest on discipline, and he says that discipline is what fails when he is behind ({V24}, 36:03).",
    f"His own tighter limits rest on discipline, and he says that discipline is what fails when he is behind ({V24}, 36:03). A video of January 2021 shows the broker-held limit failing as well. It covered one account, and he says that in 2020 he moved to his other account after reaching it ({RD}, 49:43–50:15). The share limit he set himself was one he could override ({RD}, 50:46–51:17). Those two gaps are what the added sentence in `CLAUDE.md` closes.",
)
p.append(f"- {ANA}: one day trader's rules set beside his largest losing day.")
p.save()

# ---------------------------------------------------------------- investor-behaviour
p = Page("concepts/investor-behaviour.md")
p.line_after(
    "- **A study, at third hand.**",
    f"""
A video of January 2021, three years before the book, shows the pattern on one day. He lost about $65,000 and describes it the same evening ({RD}). The comparison with his rules is on {ANA}.

- **Larger after each loss.** "Now, I'm every trade basically taking with big size cuz I'm trying to recover" ({RD}, 17:58). The plan in his head was a couple of quick trades to get back to even ({RD}, 24:45–25:16).
- **Stopping did not hold.** He recorded a recap at $40,000 down and then traded again. Each break ended with a return to "cut the losses in half" and a further loss ({RD}, 03:53–04:25, 38:45–39:16).
- **It had paid before.** On several days in December he was down $25,000 to $40,000, kept trading and ended ahead. He calls those days dangerous, "because they can teach you that revenge trading in a hot market can get back those losses" ({RD}, 27:52–28:22).
- **Small size feels pointless.** Trading small after a large loss means accepting a slow recovery and giving up "one trade quick recovery back into the green" ({RD}, 32:32, 41:57–42:28).
- **Expecting the turn.** "Out of every cold streak opens up the next hot streak." His days had alternated, so "I've got a good chance of being green tomorrow". He can "pretty much guarantee" a $100,000 winning day ahead ({RD}, 00:45, 51:17–51:48, 35:09–35:41). A past run does not change the odds of the next day (unsourced), and he does not act on the second of these.
- **Persistence as a virtue.** Successful traders "refuse to give up" and "keep coming back day after day" after big losses ({RD}, 09:07).

This page's reading: the book of 2024 describes these patterns as errors to be trained out. The video shows its author in all of them in the month after his best year, which he puts at over $5 million ({RD}, 10:10). On his own account, knowing the pattern and having rules against it did not stop it. What he turned to afterwards was a limit held by someone else.""",
)
p.line_after(
    "- [[position-sizing]]: a rule one day trader adopted against chasing losses.",
    f"- {ANA}: a day trader's rules set beside the day he broke them.",
)
p.save()

# ---------------------------------------------------------------- order-types
p = Page("concepts/order-types.md")
p.line_after(
    "- **Halts, in more detail.**",
    f"- **A halt on the way down, in his own trading.** In January 2021 he held about 10,000 shares bought at an average of $19.68 when the share was halted at $17.99. His sell order filled near $18.37 when trading resumed, for a loss of about $12,000. The price then fell to $12. \"With 10,000 shares, that could have been a $70,000 loss\" ({RD}, 19:00–19:32). His daily goal at the time was $10,000 ({RD}, 52:50).",
)
p.line_after(
    "- **Slippage.** He defines it as",
    f"- **Slippage grows with the size of the order.** With 4,000 shares his orders fill at once. With 30,000 to 50,000 he cannot sell in one order without moving the price, so he sells in pieces and waits, and a gain can turn into a loss while he does ({RD}, 45:01–45:33, 46:07, 06:00). When he does sell it is where a fall is obvious to everyone, and there \"I'm getting slippage on the exit\" ({RD}, 47:08–47:38).",
)
p.save()

# ---------------------------------------------------------------- backtesting-pitfalls
p = Page("concepts/backtesting-pitfalls.md")
p.line_after(
    '- In the same video he says a simulator "would have saved me over $30,000',
    f"- In January 2021, explaining his largest loss, he names a difference himself: \"if I was paper trading, you know, trading a simulator, I could just hit the bid like that. But, with real money, there's liquidity issues\" ({RD}, 45:01). On his account a simulated order of 30,000 to 50,000 shares sells at once, and a real one does not.",
)
p.sub(
    "That is one seller's account. The wiki has no measured source on the gap.",
    "His video of January 2021 adds a third: the size of the order. That is one seller's account. The wiki has no measured source on the gap.",
)
p.line_after(
    "- [[order-book]]: what a fill depends on, and signals that price bars do not hold.",
    f"- {ANA}: the same seller's rules set beside a day of his own trading.",
)
p.save()

# ---------------------------------------------------------------- day-trading
p = Page("concepts/day-trading.md")
p.line_after(
    "- In 2016, before the regulator's case, he put a number on it:",
    f"- In January 2021, on the day of his largest loss: \"Trading is not easy. Trading even for someone who's been doing it for a long time can be very difficult\" ({RD}, 01:47). He lost about $65,000 that day against a goal of $10,000 ({RD}, 02:18–02:50, 52:50). See {ANA}.",
)
p.line_after(
    "- **The opposite of what an investor wants.**",
    f"- **It depends on the market's mood, by his account.** After his largest loss he says the same trades \"probably would have produced very different results\" a month earlier, in what he calls a hot market ({RD}, 28:22). He does not say how to tell a hot market from a cold one in advance.",
)
p.sub(
    "- **No costs or taxes.** No source measures what frequent trading costs in commissions, in the gap between buying and selling prices, or in tax.",
    f"- **One cost figure, and no taxes.** The one figure is a seller's own: in December 2020 his fees and commissions took $90,000 of $740,000 of gross profit, about 12% ({RD}, 06:31; this page's arithmetic). That is one very active trader in his best month. No source measures what frequent trading costs in commissions, in the gap between buying and selling prices, or in tax.",
)
p.sub(
    "- **Nothing on Switzerland.** How a Swiss resident's frequent trading is taxed, and whether it can count as a business, is not covered by any source.",
    f"- **Nothing on Switzerland.** How a Swiss resident's frequent trading is taxed, and whether it can count as a business, is not covered by any source. Cameron day trades in a US retirement account he calls \"tax-free\" ({RD}, 12:46); that is a US arrangement and says nothing about Switzerland.",
)
p.replace_line(
    "- **One queued source is from the other side.**",
    f"- **The other side has been read.** Four recordings by Ross Cameron, whose company the FTC's case concerns, are in the wiki. See [[ross-cameron]] and {ANA}.",
)
p.line_after(
    "> His earliest statement in the wiki, from December 2016,",
    f">\n> In January 2021, on the day of his largest loss, he says the reverse of his line of September 2020: \"Trading is not easy\", even for someone who has done it for a long time ({RD}, 01:47). The two statements are four months apart. The first was made to people who had signed up for a sales webinar, the second to viewers after a loss. In the same video he still puts the loss down to his own emotions and a cold market and calls the strategy sound ({RD}, 48:40).",
)
p.sub(
    f"which by his account began with $100,000 and ended behind and in debt ({BOOK}, 22:47, 29:30–31:33).",
    f"which by his account began with $100,000 and ended behind and in debt ({BOOK}, 22:47, 29:30–31:33). His video of January 2021 adds one day on which he lost about $65,000 ({RD}, 02:18–02:50).",
)
p.line_after(
    "- [[order-book]]: what a day trader reads besides the chart.",
    f"- {ANA}: one seller's rules set beside his largest losing day.",
)
p.save()

# ---------------------------------------------------------------- strategy page
p = Page("strategies/low-float-momentum-pullback.md")
p.line_after(
    "- **His own automation failed.**",
    f"- **His own largest losing day.** On 12 January 2021 he lost about $65,000 trading shares of this kind, and says the strategy was sound and his execution at fault ({RD}, 02:18–02:50, 48:40). One of the losses came from buying before the entry signal: he bought \"to anticipate the first 1-minute make a new high\", and the candle made no new high ({RD}, 12:14). See {ANA}.",
)
p.line_after(
    "- **Halts.** A halted share cannot be sold",
    f"- **A halt, in figures.** In one share that day he was halted on the way down and sold when trading resumed for a loss of about $12,000. Had the order not filled, he says, 10,000 shares \"could have been a $70,000 loss\" ({RD}, 19:00–19:32).\n"
    f"- **It works in some markets and not in others, by his account.** The same trades would have paid a month earlier, he says, and that day \"the breakout momentum strategy is not working really well\" ({RD}, 28:22, 39:16). Nothing in the sources defines a hot or a cold market in advance, so a test has to cover both and report them apart.\n"
    f"- **Waiting for the pullback means missing the move, he says.** \"If you don't jump and chase it, well, it you you miss the trade\" ({RD}, 13:48). On that account the rule as stated leaves out the moves that never pause, and the pressure is to enter early.",
)
p.sub(
    "In a thin share any order is a larger part of the trading than in a large company's.",
    f"In a thin share any order is a larger part of the trading than in a large company's. In January 2021 he describes profits that fall as size rises, \"because of liquidity issues in the market\" ({RD}, 47:38).",
)
p.line_after(
    "- Which float limit applies.",
    "- What makes a market \"hot\" or \"cold\", which he uses afterwards to explain why the same trades won or lost.",
)
p.line_after(
    "- [[ross-cameron]]: the seller, the regulator's case and his stated results.",
    f"- {ANA}: his rules set beside his largest losing day.",
)
p.save()

# ---------------------------------------------------------------- risk-reward
p = Page("concepts/risk-reward-ratio.md")
p.line_after(
    "| [[cameron-level-2-market-data\\|Cameron Dec 2016]], 49:27 |",
    f"| {RDT}, 46:37, 54:52 | Not stated. His largest winning trade of 2020 was about $120,000 and his largest loser $58,000 | Loses \"30% of the time\" | Read from his own screen |",
)
p.line_after(
    "- There he calls accuracy and the profit loss ratio",
    f"- A video of January 2021 shows what the exit does to the ratio. He held a gain of $10,000 because he \"needed it to go up a dollar a share\", and it became a loss of $10,000. In another share he was up about $9,000 and stopped out $15,000 down ({RD}, 06:00, 15:50–16:24). The planned ratio was the same in both. See {ANA}.",
)
p.sub(
    "Each raises the share of winners needed (this page's arithmetic).",
    f"Each raises the share of winners needed (this page's arithmetic). His one cost figure: fees and commissions took $90,000 of $740,000 of gross profit in December 2020, about 12% ({RD}, 06:31; this page's arithmetic).",
)
p.save()

# ---------------------------------------------------------------- red flags
p = Page("concepts/finance-video-red-flags.md")
p.line_after(
    "- Other people's gains with nobody named:",
    f"- A recap of a $65,000 loss that states far larger gains beside it: over $5 million for 2020, $650,000 for one month, $120,000 in one trade, and \"a lot of people would love to make $200,000 in one day\" ({RD}, 10:10, 06:31, 46:37, 59:30). He says this \"isn't bragging\" but perspective ({RD}, 06:31).",
)
p.line_after(
    '- "I guarantee you that next week, the week after, the week after that',
    f"- \"I can pretty much guarantee you that there is a $100,000 green day in my future not too far away\", said on the day of a $65,000 loss ({RD}, 35:09–35:41).",
)
p.line_after(
    "- **A club of winners.**",
    f"- **The club as a credential.** A video of January 2021 introduces its guest as a \"member of the 100K club\" who \"has made over $100,000 in profits trading\" ({RD}, 04:25). No record is shown, and nothing is said of any other member.",
)
p.line_after(
    "- **Keep the doubters away.**",
    f"- **The same reasoning applied to himself.** After his own largest loss the cause is his emotions and a \"cold market\", and \"my strategy is sound\" ({RD}, 28:22, 48:40).\n"
    f"- **Persistence as the mark of a trader.** Successful traders \"refuse to give up\" and \"keep coming back day after day\" after big losses, and \"if you can't handle the losers, you're not going to be allowed to have the winners\" ({RD}, 09:07, 59:30). On this framing a loss is a reason to continue.",
)
p.sub(
    "because each loss is explained by the student's eye, discipline or earlier teachers.",
    "because each loss is explained by the student's eye, discipline or earlier teachers. Nor can it be shown wrong by the teacher's own losses, which are explained by his emotions and the state of the market.",
)
p.save()

# ---------------------------------------------------------------- incentives
p = Page("concepts/investment-industry-incentives.md")
p.sub(
    "The complaint does not say whether any broker paid the company.",
    f"The complaint does not say whether any broker paid the company. One of the two brokers it names, Lightspeed, is the one he says holds his own account in January 2021 ({RD}, 49:43).",
)
p.save()

# ---------------------------------------------------------------- strategy-decay
p = Page("concepts/strategy-decay.md")
p.line_after(
    "- **Capacity.** His arithmetic for a small signal service",
    f"- **Capacity, from a day trader.** Ross Cameron describes the same limit in his own account: profits that fall as his share size rises, \"because of liquidity issues in the market\", and positions of 30,000 to 50,000 shares that he cannot sell at once ({RD}, 45:01–45:33, 47:38). It is his own account, at tier 4. See [[position-sizing]].",
)
p.save()

# ---------------------------------------------------------------- interactive-brokers
p = Page("entities/interactive-brokers.md")
p.line_after(
    "- **Market data and routing.**",
    "- **Limits held by the broker.** Whether it can hold a daily loss limit or a position limit on an account, whether such a limit can cover several accounts, and who can lift it. One day trader describes going round a limit that another broker held on one of his two accounts. See [[position-sizing]].",
)
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[cameron-biggest-red-day]]: Ross Cameron on his largest losing day, 2021.", None)
p.line_after(
    "- [[cameron-level-2-market-data]]: Ross Cameron on the order-book display",
    "- [[cameron-biggest-red-day]]: Ross Cameron on his largest losing day, about $65,000, January 2021. Size raised to recover, a broker-held loss limit he had gone round, positions too large to sell at once. He calls his strategy sound. Unverified and from memory.",
)
p.line_after(
    "- [[buffett-videos-compared]]:",
    "- [[cameron-rules-against-practice]]: One course seller's stated rules set beside what he says he did on his largest losing day, and what that means for limits in this project.",
)
p.sub(
    "from a 2016 video, a 2024 video and his book. One video queued.",
    "from four of his own recordings, 2016 to 2024, including his account of his largest losing day.",
)
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub(
    "The wiki rests on 36 sources: one chairman's letter, 27 YouTube videos, six blog articles, one set of court filings and one company statement. Another 6 videos are captured and queued.",
    "The wiki rests on 37 sources: one chairman's letter, 28 YouTube videos, six blog articles, one set of court filings and one company statement. Another 5 videos are captured and queued.",
)
p.sub("| 4, unverified or promotional | 22 |", "| 4, unverified or promotional | 23 |")
p.sub(
    "The setup is kept as a second untested strategy page, [[low-float-momentum-pullback]].",
    "The setup is kept as a second untested strategy page, [[low-float-momentum-pullback]]. A fourth recording, from January 2021, is his account of his largest losing day: about $65,000, with his size raised to win it back and a broker-held loss limit he had gone round by changing accounts. His rules are set beside that day on [[cameron-rules-against-practice]].",
)
p.line_after(
    "- **Does the order book tell a trader anything?**",
    "- **Does a loss limit hold?** One course seller's book presents limits held by his broker as the safeguard against trading on after a loss. His own video of 2021 describes reaching such a limit in one account and carrying on in another. See [[position-sizing]] and [[cameron-rules-against-practice]].",
)
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line(
    "| [[cameron-biggest-red-day]] | 1:02 |",
    "| [[cameron-biggest-red-day]] | 1:02 | A loss, described by the trader; rare in this genre. Read on 2026-12-09: about $65,000 in a day, with his own rules set aside. Compared with those rules on [[cameron-rules-against-practice]] |",
)
p.line_after(
    "| The study of New York taxi drivers' daily earnings goals",
    "| Research on what traders do after a loss: Odean, \"Are Investors Reluctant to Realize Their Losses?\" (1998); Coval and Shumway, \"Do Behavioral Biases Affect Prices?\" (2005), on professional traders' risk-taking after a losing morning. Added 2026-12-09 | 2 | [[investor-behaviour]]: chasing a loss within a day, measured instead of told |",
)
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append(
    """
## [2026-12-09] ingest | Biggest Red Day of My Career (to date) -$65k (Ross Cameron)

- Source: [[cameron-biggest-red-day]], a video of 61 minutes uploaded on 13 January 2021. Tier 4, as the owner confirmed after a takeaways note.
- New analysis page, as the owner approved: [[cameron-rules-against-practice]]. It sets the rules from his book and his videos of 2016 and 2024 beside what he says he did on 12 January 2021.
- Extended: [[ross-cameron]], [[position-sizing]], [[investor-behaviour]], [[order-types]] (a halt on the way down; slippage that grows with size), [[backtesting-pitfalls]] (his own statement of how a simulator differs), [[day-trading]] (the wiki's first cost figure), [[low-float-momentum-pullback]], [[risk-reward-ratio]], [[finance-video-red-flags]], [[investment-industry-incentives]], [[strategy-decay]], [[interactive-brokers]], [[source-suggestions-2026-12]], [[index]], [[overview]].
- Contradictions: the book of 2024 presents limits held by his broker as a working safeguard, and this video describes going round one in 2020 by changing accounts. The dates do not conflict; the book leaves the failure out. On [[day-trading]] the conflict note gained "Trading is not easy", said four months after "not because trading is hard".
- A correction to the takeaways note: it dated "not because trading is hard" to December 2020. The complaint dates that welcome video to 15 September 2020.
- Added to the suggested sources: two papers on what traders do after a loss.
- All four of Cameron's captured recordings are now read. Five videos remain queued.
"""
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
