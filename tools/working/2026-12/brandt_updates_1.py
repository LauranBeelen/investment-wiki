"""Apply the Brandt interview to the concept pages. Every anchor must match exactly once."""
from pathlib import Path

ROOT = Path("/home/user/investment-wiki/wiki")
B = "[[rayner-peter-brandt-interview|Brandt 2024]]"
BT = "[[rayner-peter-brandt-interview\\|Brandt 2024]]"
G = "[[rayner-adam-grimes-interview|Grimes 2023]]"


DONE = []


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

    def save(self):
        DONE.append(self)


# ---------------------------------------------------------------- position-sizing
p = Page("concepts/position-sizing.md")
p.before(
    "\n\n## What other sources use\n",
    f"""

Peter Brandt, a futures trader, does size the unit. On a $1,000,000 account he wants to lose no more than $6,000 to $8,000 if the first stop is hit, which is 0.6% to 0.8% of capital, and he went to 1.1% on one trade in January 2024 ({B}, 1:34:01–1:34:34). The number of contracts follows from that: the amount divided by the loss per contract between the entry price and the stop ({B}, 1:33:31, 1:35:07). A wide stop therefore means a small position ({B}, 1:38:48).

- He says sizing is what ends up "flunking people out" of trading more than anything else, because they get too big too quickly ({B}, 1:32:58).
- In his first years he risked 5% to 10% of his capital on a trade, and says the idea frightens him now ({B}, 1:05:52–1:06:22).
- He states that a trader who risks 4% of capital on a trade will go broke, however good, and attributes this to probability theory ({B}, 1:06:22). See "Criticisms and limits".
- His results have the opposite shape to the one Grimes aims for. He is wrong on 45% to 50% of trades, and 10% to 15% of them produce 80% to 90% of the year's net profit ({B}, 1:21:01, 1:41:23–1:42:27).
- After entry he cuts the amount at risk as fast as he can. See [[order-types]] and [[classical-chart-patterns]].""",
)
p.before(
    "| [[herk-claude-24-7-trader\\|Herk 2026]], 17:56 |",
    f"| {BT}, 1:34:01 | 0.6% to 0.8% of capital lost if the stop is hit | Futures, his own account. The size of the position follows from the distance to the stop |\n",
)
p.after(
    "Alvarez and Herk size individual trades inside a trading account.",
    " Brandt limits what a trade can lose if its stop is hit, not how much money is in it, so his figure cannot be set beside theirs: with a stop 5% away from the entry, a loss of 0.7% of capital corresponds to a position of 14% of capital (this page's arithmetic).",
)
p.after("Shah's and Buffett's are judgments.", " Brandt describes his own practice and shows no record.")
p.before(
    "- **Limits in a prompt are not limits.**",
    f"""- **"Risk 4% and you go broke" is stated as a law.** Brandt gives no derivation ({B}, 1:06:22). Whether a run of losses ruins an account also depends on how often the trader wins and by how much, which the remark leaves out (unsourced). It is recorded as his rule of thumb. By his own account he risked more than that for years and survived, which he puts down partly to luck ({B}, 1:05:52–1:06:54).
- **A stop does not cap the loss.** Brandt's limit assumes the stop is filled near its price. He says himself that news can make a market cascade ({B}, 1:46:06). The interview does not discuss a price that jumps past a stop.
""",
)
p.sub(
    "- What share of an account one unit of risk should be. Grimes uses the unit and never sizes it.",
    "- What share of an account one unit of risk should be. Grimes uses the unit and never sizes it. Brandt gives his own figure, 0.6% to 0.8%, and no reasoning beyond experience.\n"
    "- The mathematics of ruin: how the chance of losing an account depends on the size of each bet, the share of winners and their size. It would show what Brandt's remark about 4% can and cannot mean.",
)
p.before(
    "- [[asset-allocation]]: sizing at the level of the whole portfolio.",
    "- [[classical-chart-patterns]]: the method Brandt's sizing belongs to.\n",
)
p.save()

# ---------------------------------------------------------------- order-types
p = Page("concepts/order-types.md")
p.after(
    "That is an order to buy once the price rises to a set level (unsourced; he does not define it).\n",
    f"""- Peter Brandt, a futures trader, runs his whole method through orders that rest in the market. See [[classical-chart-patterns]].
  - **Entry.** A buy stop above a chart pattern, placed before the session opens. He places and changes orders once a day, in the late afternoon, and not while his markets trade ({B}, 1:16:54, 1:19:30, 1:22:33).
  - **Good for the week.** He enters the orders on Sunday and leaves them standing ({B}, 1:15:21).
  - **A stop attached to the entry.** The protective sell stop is tied to the entry order and becomes live the moment the entry fills. An order to take profit at the target follows, usually the same day ({B}, 1:26:14–1:26:44).
  - **Where the stop goes.** Below the low of the last full day inside the pattern, then up to the low of the breakout day and the low of any retest ({B}, 1:37:44–1:38:16, 1:43:01–1:44:35). He rejects trailing stops set at a multiple of the average true range and wants a stop to sit at a bar he can see ({B}, 1:37:13).
  - **Touch, not close.** The stop acts as soon as the price reaches it. Waiting for the close could turn a loss of 30 basis points into 100 on a day of news ({B}, 1:45:36–1:46:06).
  - **Break-even fast.** His "driving ambition" is a stop at his entry price within a week, and on half of each trade within a day or two ({B}, 1:27:16, 1:35:40).
  - **A time exit.** Any trade showing a loss on Friday is closed before the weekend ({B}, 1:28:17).
""",
)
p.after(
    "He is tier 3 like Alvarez and, like him, shows no figures.\n",
    f"""
> [!warning] Conflict
> Brandt works to have his stop at break-even within a week and moves half of each trade there within a day or two ({B}, 1:27:16, 1:35:40). Grimes does not aim for a break-even stop, because his entry price is "just some number I made up" ({G}, 1:31:43), and he warns that tightening too fast produces "a constant string of very small losses which add up to a big loss" ({G}, 1:07:19).
>
> Neither source is stronger. Both are tier 3 interviews with the same host, both men trade by judgment, and neither shows what the practice did to his results. Their trades differ. Brandt enters breakouts from ranges weeks long and says the trades that pay are in profit from the first day ({B}, 1:42:27–1:43:01). Grimes enters pullbacks and often takes profit at one unit of risk. Brandt also stops tightening once he is at break-even ({B}, 1:27:47). Whether a quick move to break-even helps is a question to test for a given entry rule, like the stop itself.
""",
)
p.after(
    "This is looser than the trader rules in this repo allow.\n",
    f"- Brandt's statement that a trade at a loss on Friday usually shows a larger loss the next week is offered as experience, with no count ({B}, 1:54:53). It could be tested.\n",
)
p.after(
    "- **Interactive Brokers.** No demonstration uses the broker the owner plans to trade through. See [[interactive-brokers]].\n",
    "- **Orders attached to other orders.** Brandt's stop goes live when his entry fills. No source shows how the owner's broker handles such an order.\n",
)
p.after(
    "- [[price-action-patterns]]: the patterns Grimes places these stops around.\n",
    "- [[classical-chart-patterns]]: the patterns Brandt places his orders around.\n",
)
p.save()

# ---------------------------------------------------------------- technical-analysis
p = Page("concepts/technical-analysis.md")
p.after(
    "Two practitioners describe tests in interviews, and one of them, Adam Grimes, publishes result tables on his blog.",
    " A third, Peter Brandt, describes fifty years of practice and no test.",
)
p.before(
    "\n## Criticisms and limits\n",
    f"""
### A second chart trader: what he keeps and what he drops

Peter Brandt has traded futures from classical chart patterns since 1978, by his own account, and cites no test. See [[peter-brandt]] and [[classical-chart-patterns]].

| Tool | What he says | Locator in {BT} |
|---|---|---|
| Patterns with a horizontal boundary: head and shoulders, rectangles, right-angle triangles | The only thing he enters on | 1:11:41–1:12:14 |
| Trend lines and symmetrical triangles | "I despise" them | 1:11:41–1:12:14 |
| Indicator settings, such as the length of an RSI or of a moving average | "So much BS that it hurts my ears" | 46:04 |
| Two moving averages, of 8 and 18 days | A rough measure of trend for his exits, nothing more | 1:49:43–1:50:13 |
| Average true range | Sets how far beyond the pattern his entry order sits. He rejects it for trailing stops | 1:24:09, 1:37:13 |
| Candlestick charts | Not his method. He uses candle bodies to place a stop and draws his lines through the wicks | 1:16:23, 1:45:05, 1:56:59 |
| Relative strength | Read from which chart breaks out first, not from a computed figure | 2:07:57 |

He adds that the patterns work less well than they did: "charts don't work as well", and they "fail all the time now" ({B}, 1:55:23). See [[strategy-decay]].

Set beside Grimes: both treat indicator settings as beside the point. Grimes found no moving-average length special in his tests ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], paras. 10–11), and Brandt refuses the argument. They differ on trend lines, which Brandt rejects and Grimes uses for entries ({G}, 1:08:21). Grimes tested and published; Brandt reports practice. Neither supports the glossary's presentation of every tool as usable.
""",
)
p.sub(
    "- Queued sources that may help: an interview with a veteran chart trader (Peter Brandt) and course-style videos from three trading channels. They are listed in [[index]] and have not been read.",
    "- A published test of the classical chart patterns with exact definitions. A candidate is listed on [[source-suggestions-2026-12]].\n"
    "- Queued sources that may help: course-style videos from three trading channels. They are listed in [[index]] and have not been read.",
)
p.after(
    "- [[price-action-patterns]], [[discretionary-trading]], [[day-trading]]: one chart trader's patterns, his case for judgment, and the odds of the shortest time frame.\n",
    "- [[classical-chart-patterns]], [[peter-brandt]]: a futures trader's use of the classical shapes.\n",
)
p.save()

# ---------------------------------------------------------------- moving-averages
p = Page("concepts/moving-averages.md")
p.before(
    "\n\n## What the tests show\n",
    f"\n| A rough measure of trend, for exits | {BT}, 1:49:43–1:50:44, 2:00:03 | Brandt wants price above rising 8-day and 18-day averages while he holds a long trade, and exits half of it when either turns. He withholds the exact rule |",
)
p.before(
    "\n\n## In practice\n",
    f"\n- **A user who dismisses the settings.** Brandt calls arguments over the length or type of an average \"so much BS\", and says of his own 8 days that 6 or 10 would do ({B}, 46:04, 1:49:43). That fits Grimes's finding that no length is special ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], paras. 10–11). It comes with no test of the exit he uses them for.",
)
p.sub("- [[adam-grimes]], [[cesar-alvarez]]", "- [[adam-grimes]], [[cesar-alvarez]], [[peter-brandt]]")
p.save()

# ---------------------------------------------------------------- trend-following-and-breakouts
p = Page("concepts/trend-following-and-breakouts.md")
p.before(
    "\n## A moving average on the whole market\n",
    f"""
### Breakouts from a chart pattern, by judgment

Peter Brandt also buys breakouts, in futures and without coded rules. His level is the boundary of a chart pattern 8 to 16 weeks long, not a yearly high, and his entry is a resting stop order a fraction of the average true range beyond it ({B}, 1:12:14–1:12:44, 1:24:09–1:25:11). See [[classical-chart-patterns]].

| | Alvarez's breakout rule | Brandt's practice |
|---|---|---|
| Market | Stocks | Futures |
| Entry | A new yearly or all-time high | The break of a pattern's boundary |
| Stop | Fixed, 10% or 15% | Below the last day inside the pattern, then moved to break-even within a week |
| Target | 50% or 75% | The pattern's "measured move" |
| Holding time | About six months at most | Losing trades a few days, winning ones a week to two months |
| Decided by | Code | Judgment |

Brandt's side of the table: {B}, 1:27:16, 1:28:48, 1:37:44–1:38:16, 1:51:15.

- **Strongest first.** Among related markets he buys the one whose chart breaks out first and sells the weakest. He calls that relative strength read from the chart ({B}, 2:06:22–2:07:57). Alvarez's ranking by how much a stock has risen is the same idea, computed.
- **Stocks, as a supposition.** If he traded stocks, Brandt says, after a fall of 10% to 15% in the indexes he would look for those making new 52-week highs ({B}, 2:05:50–2:06:22). He does not trade stocks.
""",
)
p.after(
    "He gives no rules and no results. See [[price-action-patterns]].\n",
    f"- Brandt says false breakouts are now standard and that he has to trade more patterns to find the ones that work ({B}, 1:55:23–1:55:56). He is wrong on 45% to 50% of his trades and says 10% to 15% of them carry the year ({B}, 1:21:01, 1:41:23–1:42:27). No record is shown.\n",
)
p.before(
    "- [[strategy-rotation-by-recent-performance]]: the same",
    "- [[classical-chart-patterns]], [[peter-brandt]]: breakouts from chart patterns, traded by judgment.\n",
)
p.save()

# ---------------------------------------------------------------- strategy-decay
p = Page("concepts/strategy-decay.md")
p.before(
    "\n### A published rule, before and after\n",
    f"""A third describes decay in a method that was never written as rules. Peter Brandt has traded classical chart patterns in futures since 1978. He says charts in the 1970s and 80s "were magic" and patterns seldom failed, and that now "they fail all the time", with false breakouts and patterns that change shape as the norm. His response is to trade more patterns and to cut the failures quickly ({B}, 1:55:23–1:55:56). He puts the change down to wider participation and to high-frequency and algorithmic traders ({B}, 1:56:27–1:56:59). See [[classical-chart-patterns]].
""",
)
p.before(
    "\n\n## In practice\n",
    f"""
- **Brandt's account has no measurement either.** He gives no failure rate for then or now, and no evidence for the cause he names. He also says chartists are only 2% to 4% of open interest ({B}, 53:52). If so, crowding by chartists is an unlikely cause, and he does not claim it.
- **Markets or method.** Brandt describes the 1970s and early 1980s as exceptional markets, with very large swings in commodities and in interest rates ({B}, 55:57–57:03). Patterns that worked then may have been riding those moves. The interview cannot separate the two.""",
)
p.after(
    "- [[investment-industry-incentives]]: other sellers whose advice lines up with their product.\n",
    "- [[classical-chart-patterns]]: a method traded by judgment whose user says it works less well than it did.\n",
)
p.save()

# ---------------------------------------------------------------- discretionary-trading
p = Page("concepts/discretionary-trading.md")
p.sub(
    "The page rests on an interview with Adam Grimes, who sells courses that teach discretionary trading. See [[adam-grimes]].",
    "The page rests on interviews with two chart traders: Adam Grimes, who sells courses that teach discretionary trading, and Peter Brandt. See [[adam-grimes]] and [[peter-brandt]].",
)
p.before(
    "\n## Evidence\n",
    f"""
### A second discretionary trader

Peter Brandt trades futures from chart patterns by judgment. His account differs from Grimes's in where the judgment sits.

- **Finding the pattern is judgment, and fast.** He gives a weekly chart one second and holds that a pattern needing study is not one ({B}, 1:11:41, 1:14:17).
- **Most of what follows is routine.** Orders are placed once a day outside market hours. Size, first stop and the Friday exit follow fixed habits ({B}, 1:19:30, 1:28:17, 1:34:01). He calls himself "a glorified order enterer" ({B}, 1:18:26).
- **Part of it he will not state.** He declines to give the moving-average rule behind one of his exits, saying everyone has to work out his own ({B}, 1:50:13).
- **He would not start this way now.** If he were starting today he "would probably go in the direction of systematic trading", which he says "just wasn't a career path" when he began. He tells anyone who wants to trade to learn to code, and cannot code himself ({B}, 1:49:11–1:49:43).
- **Temperament decides.** Trading is "a human endeavor" more than an intellectual one, and those who last do so through their emotional make-up, not their choice of settings ({B}, 47:04–47:35, 1:47:09).

The method is on [[classical-chart-patterns]].
""",
)
p.before(
    "\n\n## Criticisms and limits\n",
    f"\n- Brandt gives his share of losing trades and says a few trades carry each year, both from memory ({B}, 1:21:01, 1:41:23). A long-term record is claimed for him outside this source and has not been verified. See [[peter-brandt]].",
)
# append a paragraph to the existing conflict callout
lines = p.text.split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("> [!warning] Conflict"))
end = start
while end + 1 < len(lines) and lines[end + 1].startswith(">"):
    end += 1
lines[end + 1:end + 1] = [
    ">",
    f"> Peter Brandt adds a third voice, on Alvarez's side of the practical question. He has traded by judgment for fifty years and says someone starting now should learn to code and trade by rules ({B}, 1:49:11–1:49:43). He does not say his judgment failed him. He says the other path did not exist when he began. He is tier 3 like the others and shows no record.",
]
p.text = "\n".join(lines)
p.sub(
    "- A record of a discretionary trader that someone else has verified.",
    "- A record of a discretionary trader that someone else has verified. Brandt's is the nearest candidate; see [[source-suggestions-2026-12]].",
)
p.after(
    "- [[price-action-patterns]]: what Grimes applies his judgment to.\n",
    "- [[classical-chart-patterns]]: what Brandt applies his to.\n- [[peter-brandt]]\n",
)
p.save()

# ---------------------------------------------------------------- day-trading
p = Page("concepts/day-trading.md")
p.after(
    "Other sources touch it only in passing:\n\n",
    f"""- Peter Brandt, a futures trader of fifty years, does not day trade. He places orders once a day outside market hours and looks at nothing shorter than a three-hour bar, and at that only to trim a stop ({B}, 1:16:54, 1:19:30, 1:39:50). He once entered 30 to 40 trades a month and now aims for one or two a week ({B}, 1:23:05–1:23:37).
- He also warns about firms that offer to fund traders: the applicant pays a monthly fee to trade a paper account on trial, and in his words is "getting ripped off" ({B}, 59:35–1:00:06). See [[investment-industry-incentives]].
""",
)
p.save()

# ---------------------------------------------------------------- investment-industry-incentives
p = Page("concepts/investment-industry-incentives.md")
p.before(
    "\n## Evidence\n",
    f"""
### Firms that charge traders to be tested

Peter Brandt separates two things that share the name "prop firm". See [[peter-brandt]].

- **Proprietary trading as he knew it.** A firm trades its own money and pays its traders. Commodities Corporation gave him money to trade in 1986 after seeing three years of his account statements and interviewing him, and paid him 5% of the sum a year plus 15% of net profits ({B}, 1:07:24–1:09:32).
- **"We fund you" firms today.** The applicant pays a monthly fee to trade a paper account on trial, in the hope of being given money to trade. Brandt says the applicant is "getting ripped off" and calls these "robber scam prop firms" ({B}, 59:35–1:00:06, 1:08:58).

He states the contrast as "prop firms would pay me" against "you have to pay him to paper trade" ({B}, 1:08:58). This page's reading of it: in the first model the firm earns only if the trader makes money, and in the second it is paid by the applicant whether or not anyone is ever funded. He names no firm and gives no figures, and the wiki holds no source on how such programmes work.

He also recalls what a trade cost a customer when he began: $50 a contract for a round trip, against a couple of dollars or nothing now ({B}, 1:01:42).
""",
)
p.after(
    "- How advice and fund distribution are paid for in Switzerland.\n",
    "- How \"funded trader\" programmes work, what they charge and what share of applicants is ever paid. Regulators' statements would be the place to look.\n",
)
p.after(
    "- [[beginner-investing-videos-compared]]: the creator videos side by side.",
    "\n- [[peter-brandt]]: the source of the remarks on firms that charge traders to be tested.",
)
p.save()

# ---------------------------------------------------------------- rayner-teo
p = Page("entities/rayner-teo.md")
p.sub(
    "| [[rayner-peter-brandt-interview]] | Peter Brandt | Queued | |",
    f"| {BT} | Peter Brandt, a futures trader of fifty years | Read | 3 for the guest |",
)
p.sub("As an interviewer, on the two episodes read so far:", "As an interviewer, on the three episodes read so far:")
p.after(
    "([[rayner-adam-grimes-interview|Grimes 2023]], 00:00, 02:08, 1:42:34–1:52:33).\n",
    f"- **He interviews an elder he admires.** He says talking to Brandt felt like talking to a grandfather he never had. Brandt ends by vouching for him against the \"questionable characters\" who teach trading, and says he would not appear on their shows ({B}, 00:30, 2:15:19–2:15:50). Brandt pitches nothing; the description still links the host's training and book.\n",
)
p.after(
    "([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:03:41, 1:30:02, 1:35:11).",
    f" In the Brandt episode his follow-ups bring out how the entry distance, the size of the position and the stop depend on each other ({B}, 1:29:19, 1:36:43, 1:45:36).",
)
p.after("- [[adam-grimes]]", "\n- [[peter-brandt]]")
p.save()

# write only when every anchor matched
for page in DONE:
    page.path.write_text(page.text, encoding="utf-8")
    print("updated", page.path.name)
