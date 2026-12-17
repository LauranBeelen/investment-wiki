"""Apply the Trading Channel tutorial to the wiki. Writes only if every anchor matches."""
from pathlib import Path

ROOT = Path("/home/user/investment-wiki/wiki")
TC = "[[trading-channel-day-trading-strategy|Trading Channel 2021]]"
TCT = "[[trading-channel-day-trading-strategy\\|Trading Channel 2021]]"
G = "[[rayner-adam-grimes-interview|Grimes 2023]]"
S = "[[pullback-to-broken-swing-level]]"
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

    def _line(self, startswith):
        lines = self.text.split("\n")
        hits = [i for i, l in enumerate(lines) if l.startswith(startswith)]
        assert len(hits) == 1, f"{self.path.name}: {len(hits)} lines start with {startswith[:60]!r}"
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

    def append(self, line):
        self.text = self.text.rstrip("\n") + "\n" + line + "\n"

    def save(self):
        DONE.append(self)


# ---------------------------------------------------------------- day-trading
p = Page("concepts/day-trading.md")
p.before(
    "\n## Evidence\n",
    f"""
A creator who sells day-trading education frames it differently:

- Steven Hart says the biggest reason day traders fail is that they have no strategy they can stay consistent with, or that they trade one that loses ({TC}, 00:00). His remedy is a setup he calls rules-based, though he says its trend step cannot be made fully objective ({TC}, 04:13). See {S}.
- The setup is not specific to day trading. He says he uses it on every time frame, and one of his three examples is held through a gap between sessions ({TC}, 03:07, 39:36).
- He claims that about half of its trades win at two to one, and shows no record ({TC}, 40:37).
""",
)
p.replace_line(
    "- **The queued sources are from the other side.**",
    "- **The queued sources are from the other side.** Four queued videos come from a company that teaches day trading and sells courses on it. According to a web search recorded in [[source-suggestions-2026-12]], it settled with a US regulator in 2022 over its earnings claims.",
)
p.before(
    "\n## Gaps\n",
    f"""
> [!warning] Conflict
> Hart puts day traders' failure down to the lack of a consistent strategy ({TC}, 00:00). Grimes says day trading is the hardest kind of trading in itself, that the statistics are against it, and that most people do better on daily charts ({G}, 1:38:57–1:39:28, 1:40:31).
>
> Grimes is the stronger source, tier 3 against tier 4. Both sell what their diagnosis points to: Grimes teaches trading on daily charts, and Hart's sentence opens a video that sells a strategy course. Neither cites data.
""",
)
p.append(f"- {S}: a creator's setup sold as a day-trading strategy.")
p.save()

# ---------------------------------------------------------------- price-action-patterns
p = Page("concepts/price-action-patterns.md")
p.before(
    "\n## Stops\n",
    f"""
### A creator's version with stated rules

One tutorial teaches a pullback setup of the same family and calls it rules-based: the trend from a higher time frame, a return to a level the trend broke, and a double top or bottom as the trigger ({TC}, 28:11). Its author gives an entry, a stop and a target, which Grimes does not. He also says, as Grimes does, that picking the swing points cannot be made fully objective ({TC}, 04:13, 18:13). The tutorial is tier 4 and untested. See {S}.
""",
)
p.after(
    "They are recorded so that the wiki can recognize the terms when other sources use them.",
    f" The one pullback setup with a strategy page comes from a different source and is untested; see {S}.",
)
p.append(f"- {S}")
p.save()

# ---------------------------------------------------------------- technical-analysis
p = Page("concepts/technical-analysis.md")
p.before(
    "\n## Evidence\n",
    f"""
One creator tutorial builds a full setup from three of these tools: swing structure to define the trend, a broken support or resistance level as the place to trade, and a double top or bottom as the trigger ({TC}, 28:11). It is the only source in the wiki that states an entry, a stop and a target together, and it shows no test. See {S}.
""",
)
p.before(
    "- Grimes says of day traders that",
    f"- The tutorial with the full setup shows three winning examples and claims about 50% winners at two to one, from its author's own trading and with no sample ({TC}, 31:18, 40:37). He says of chart examples on YouTube that people cherry-pick them and \"i do it too\" ({TC}, 11:58).\n",
)
p.sub(
    "- Queued sources that may help: course-style videos from three trading channels.",
    "- Queued sources that may help: course-style videos from two trading channels.",
)
p.after(
    "- [[classical-chart-patterns]], [[peter-brandt]]: a futures trader's use of the classical shapes.\n",
    f"- {S}: a creator's setup with a stated entry, stop and target, kept as an untested idea.\n",
)
p.save()

# ---------------------------------------------------------------- backtesting-pitfalls
p = Page("concepts/backtesting-pitfalls.md")
p.before(
    "\n## Evidence\n",
    f"""
## Examples in place of a test

A creator tutorial shows what a setup looks like when it is presented with examples and no test. See {S}.

- **Chosen examples.** It shows three charts, all winners. The author says of chart examples on YouTube that people cherry-pick them and "i do it too" ({TC}, 11:58).
- **Labels applied with hindsight.** His trend rule confirms a pullback low only once price has made a new high ({TC}, 05:47). On a finished chart every such low is already visible. A test has to label each bar using only the bars before it.
- **Winners counted afterwards.** On one chart he says a trader following the trend "would have won one two three four possibly five different trades" ({TC}, 15:36). The trades are read off the finished chart.
- **A win rate without a sample.** About half the trades win at two to one, "at least from my own point of view and my own trading" ({TC}, 31:18, 40:37). No count, period, market or cost is given.
- **"Proven."** The word is used for his own experience of the setup over nearly a decade ({TC}, 28:11).
- **An outcome shown after an edit.** The one trade presented as live is already open when the recording starts, and its result appears after a cut ({TC}, 02:04–02:35).
""",
)
p.after("\n## Related\n\n", f"- {S}: a setup that has examples and no test.\n")
p.save()

# ---------------------------------------------------------------- finance-video-red-flags
p = Page("concepts/finance-video-red-flags.md")
p.line_after(
    "| [[rayner-cesar-alvarez-interview\\|Alvarez 2024]] | \"Trading Strategies That Work\"",
    f"| {TCT} | \"The Only Day Trading Strategy You Will Ever Need\"; the description calls it \"rules-based and profitable\" | He says repeatedly that the trend step cannot be made objective (04:13, 08:21, 18:13, 33:22), and no result is shown |",
)
p.line_after(
    "- The guest's own funds as the answer to",
    f"- A mentorship programme with weekly trade alerts, pitched at the end of a strategy tutorial and placed first in its description, which also seeks \"500 new or struggling traders\" ({TC}, 43:12–44:14).",
)
p.line_after(
    "- An anonymous narrator with no stated background at all",
    f"- \"Honest Trading Coach\", \"top 15 Trading educator on YouTube\" and systems \"used by top traders around the world\", all from the uploader's own description ({TC}).",
)
p.line_after(
    "- Precious metals \"will always rise\"",
    f"- \"The only day trading strategy you will ever need\" as a title; a refund offer called \"kind of a no risk offer\"; a risk plan said to cut the chance of losing an account \"by 99\" percent ({TC}, 41:40, 44:14).",
)
p.line_after(
    "- The same guest says it of his own field",
    f"- A trade presented as live whose outcome appears after an edit, said to have made \"over a couple of thousand dollars\", and a win rate near 50% at two to one quoted from the author's own trading ({TC}, 02:35, 40:37).",
)
p.save()

# ---------------------------------------------------------------- investment-industry-incentives
p = Page("concepts/investment-industry-incentives.md")
p.line_after(
    "| [[data-trader-every-trading-strategy\\|Data Trader 2024]] |",
    f"| {TCT} | His own mentorship programme with trade alerts and a refund offer. A discount link, a free currency-trading course and a paid report | 43:12–44:14; description |",
)
p.save()

# ---------------------------------------------------------------- order-types
p = Page("concepts/order-types.md")
p.line_after(
    "  - **A time exit.**",
    f"- A creator's trend-continuation setup enters at the close of a confirming candle and puts the stop below the low of a double bottom. In one example the stop sits a further average true range lower, which he describes as the average movement of the last 14 candles ({TC}, 35:27–36:00, 38:35–39:06). See {S}.",
)
p.save()

# ---------------------------------------------------------------- position-sizing
p = Page("concepts/position-sizing.md")
p.line_after(
    "| [[rayner-peter-brandt-interview\\|Brandt 2024]], 1:34:01 |",
    f"| {TCT}, 41:40 | An amount small enough to lose without emotion; no figure | A creator's tutorial on a trading setup |",
)
p.save()

# ---------------------------------------------------------------- classical-chart-patterns
p = Page("concepts/classical-chart-patterns.md")
p.line_after(
    "- [[trend-following-and-breakouts]]: breakouts entered by rule.",
    f"- {S}: a creator's setup that enters on the return to a broken level and uses a double bottom as its trigger.",
)
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[trading-channel-day-trading-strategy]]:", None)
p.line_after(
    "- [[data-trader-every-trading-strategy]]:",
    "- [[trading-channel-day-trading-strategy]]: Steven Hart's tutorial on one trend-continuation setup, June 2021. Entry, stop and target are stated; the trend step is judgment by his own account. No evidence, and it ends in a pitch for his mentorship.",
)
p.line_after(
    "- [[strategy-rotation-by-recent-performance]]:",
    "- [[pullback-to-broken-swing-level]]: Enter on a double bottom where price returns to a level the trend broke. Status `idea`; from a tier 4 tutorial, untested, and the trend step is not yet a rule.",
)
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub(
    "The wiki rests on 30 sources: one chairman's letter, 23 YouTube videos and six blog articles. Another 10 videos are captured and queued.",
    "The wiki rests on 31 sources: one chairman's letter, 24 YouTube videos and six blog articles. Another 9 videos are captured and queued.",
)
p.sub("| 4, unverified or promotional | 17 | Creator videos |", "| 4, unverified or promotional | 18 | Creator videos |")
p.before(
    "Also one creator's tutorial on a trading agent driven by a language model.",
    "One creator tutorial states an entry, a stop and a target for a pullback setup. It is kept as an untested strategy page, [[pullback-to-broken-swing-level]]. ",
)
p.sub("- **Any tested strategy.** Both strategy pages have status `idea`.", "- **Any tested strategy.** All three strategy pages have status `idea`.")
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.sub(
    "| [[trading-channel-day-trading-strategy]] | 0:45 | One complete rule set, which could become a strategy page to test |",
    "| [[trading-channel-day-trading-strategy]] | 0:45 | One complete rule set, which could become a strategy page to test. Read on 2026-12-08: the rule set is not complete, and it is kept as the idea page [[pullback-to-broken-swing-level]]. Nothing further from this channel is queued |",
)
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append("""
## [2026-12-08] ingest | The Only Day Trading Strategy You Will Ever Need (The Trading Channel)

- Source: [[trading-channel-day-trading-strategy]], a 45-minute tutorial by Steven Hart, uploaded 16 June 2021. Tier 4, as confirmed by the owner after a takeaways note: creator content from a seller of trading mentorship, with three chosen examples and no test.
- It was queued as "one complete rule set" and is not one. Entry, stop and target are stated; the trend and the level they depend on are judgment, by the author's own repeated statement.
- New strategy page, as the owner chose: [[pullback-to-broken-swing-level]], status `idea`. It lists what the source specifies, what it leaves open and what a test would need. It is framed for stocks and funds. The source's currency and Litecoin examples stay on the source page.
- Extended: [[day-trading]], [[price-action-patterns]], [[technical-analysis]], [[backtesting-pitfalls]] (examples in place of a test), [[finance-video-red-flags]], [[investment-industry-incentives]], [[order-types]], [[position-sizing]], [[classical-chart-patterns]], [[overview]].
- Contradiction marked on [[day-trading]]: why day traders fail, Hart against Grimes, Grimes stronger.
- Recorded as limits: the claimed result of about 50% winners at two to one has no sample; the one "live" trade is shown after an edit; no costs; the stop differs between examples; one example is not a day trade.
- No further videos from this channel are queued, as the owner chose. Nine videos remain queued.
""".rstrip("\n"))
p.save()

for page in DONE:
    page.path.write_text(page.text, encoding="utf-8")
    print("updated", page.path.name)
