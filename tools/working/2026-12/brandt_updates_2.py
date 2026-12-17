"""Index, overview, suggestions and log for the Brandt interview. Writes only if every anchor matches."""
from pathlib import Path

ROOT = Path("/home/user/investment-wiki/wiki")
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

    def line_after(self, startswith, new_line):
        """Insert new_line after the one line that starts with `startswith`."""
        lines = self.text.split("\n")
        hits = [i for i, l in enumerate(lines) if l.startswith(startswith)]
        assert len(hits) == 1, f"{self.path.name}: {len(hits)} lines start with {startswith!r}"
        lines.insert(hits[0] + 1, new_line)
        self.text = "\n".join(lines)

    def replace_line(self, startswith, new_line):
        lines = self.text.split("\n")
        hits = [i for i, l in enumerate(lines) if l.startswith(startswith)]
        assert len(hits) == 1, f"{self.path.name}: {len(hits)} lines start with {startswith!r}"
        if new_line is None:
            del lines[hits[0]]
        else:
            lines[hits[0]] = new_line
        self.text = "\n".join(lines)

    def save(self):
        DONE.append(self)


# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[rayner-peter-brandt-interview]]: Rayner Teo with Peter Brandt, 2024.", None)
p.line_after(
    "- [[grimes-fibonacci-conclusions-part-2]]:",
    "- [[rayner-peter-brandt-interview]]: Peter Brandt, futures trader of fifty years, interviewed by an admirer, early 2024. Classical chart patterns, under 1% of capital at risk per trade, break-even stops, and his statement that patterns fail more than they did. No record shown.",
)
p.line_after(
    "- [[price-action-patterns]]:",
    "- [[classical-chart-patterns]]: Head and shoulders, rectangles and triangles as one futures trader uses them, with what he specifies set apart from what he withholds. Not testable as stated.",
)
p.replace_line(
    "- [[technical-analysis]]:",
    "- [[technical-analysis]]: Chart levels, patterns and indicators. A glossary, several dismissals, one chart trader's list of tools that failed his tests, two of them with published tables, and a second chart trader's list of what he keeps.",
)
p.replace_line(
    "- [[discretionary-trading]]:",
    "- [[discretionary-trading]]: Trading by judgment against trading by rules, and the mixed forms between. Two traders' accounts; the conflict with the rule-based view is marked.",
)
p.replace_line(
    "- [[trend-following-and-breakouts]]:",
    "- [[trend-following-and-breakouts]]: Buying new highs or stocks above a moving average, with exits and ranking as one practitioner recalls them, and breakouts from chart patterns as a futures trader describes them.",
)
p.replace_line(
    "- [[position-sizing]]:",
    "- [[position-sizing]]: How much per trade. Equal sizes, size as the risk control, risk per trade as a share of capital, and the limits different sources use.",
)
p.replace_line(
    "- [[strategy-decay]]:",
    "- [[strategy-decay]]: Why trading edges shrink, how hard it is to tell that a strategy is broken, one published rule before and after, and a chart trader who says his patterns fail more than they did.",
)
p.line_after(
    "- [[adam-grimes]]:",
    "- [[peter-brandt]]: Futures trader who uses classical chart patterns; what he says about sizing, stops and decay, and why his record is still a claim.",
)
p.replace_line(
    "- [[rayner-teo]]:",
    "- [[rayner-teo]]: Trading creator and interview host; three interviews read, one video queued.",
)
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub(
    "The wiki rests on 29 sources: one chairman's letter, 22 YouTube videos and six blog articles. Another 11 videos are captured and queued.",
    "The wiki rests on 30 sources: one chairman's letter, 23 YouTube videos and six blog articles. Another 10 videos are captured and queued.",
)
p.sub(
    "| 3, informed commentary | 11 | The Fink letter, the Grantham and Wood interviews, interviews with a tester of trading rules and with a discretionary chart trader, and six of that trader's blog posts, five of them with result tables |",
    "| 3, informed commentary | 12 | The Fink letter, the Grantham and Wood interviews, interviews with a tester of trading rules and with two chart traders, and six blog posts by one of those traders, five of them with result tables |",
)
p.before(
    "Also one creator's tutorial on a trading agent driven by a language model.",
    "A second chart trader, with fifty years in futures, describes classical chart patterns, under 1% of capital at risk per trade and stops moved quickly to break-even, and says the patterns fail more often than they did. He shows no record and withholds two of his rules. See [[classical-chart-patterns]] and [[peter-brandt]]. ",
)
p.after(
    "A chart trader uses one on every trade and only ever tightens it. See [[order-types]].\n",
    "- **Should a stop move to break-even quickly?** One chart trader wants it there within a week. Another refuses, saying his entry price means nothing and that fast tightening bleeds an account. Neither shows results. See [[order-types]].\n"
    "- **Is an obvious pattern a better one?** One chart trader takes only patterns visible at a glance. The other sorted his own trades by how good the setup looked and found no difference. See [[classical-chart-patterns]].\n",
)
p.sub(
    "Another says his judgment beat his own systems and cannot be written down. Neither shows a record. See [[discretionary-trading]].",
    "Another says his judgment beat his own systems and cannot be written down. A third has traded by judgment for fifty years and says he would learn to code and trade by rules if he started now. None shows a record. See [[discretionary-trading]].",
)
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.sub(
    "| [[rayner-peter-brandt-interview]] | 2:16 | A veteran chart trader on risk and on how often he is wrong |",
    "| [[rayner-peter-brandt-interview]] | 2:16 | A veteran chart trader on risk and on how often he is wrong. Read on 2026-12-08 |",
)
p.before(
    "### Suggested sources (unsourced)\n",
    """**A note on Peter Brandt's record.** A web search on 2026-12-08 found the following. His website, which the interview's description links, sells a yearly "Factor" membership; an undated checkout page listed it at $247 a year. The same site gives an annual compounded return of 41.6% for his trading. A press piece repeats 41% "at last audit" and names no auditor. Jack Schwager's book "Unknown Market Wizards" is reported to give 58% a year over 27 years, with very high volatility. These are pointers, not wiki facts: none of them has been read, the figures disagree, and no audit has been seen. Until one of the sources listed under "Sixth" below is read, the record on [[peter-brandt]] stays a claim and [[rayner-peter-brandt-interview]] stays tier 3.

""",
)
p.sub(
    "| Lo, Mamaysky and Wang, \"Foundations of Technical Analysis\" (2000); Park and Irwin's survey of technical-analysis studies (2007) | 2 | [[technical-analysis]] |",
    "| Lo, Mamaysky and Wang, \"Foundations of Technical Analysis\" (2000); Park and Irwin's survey of technical-analysis studies (2007) | 2 | [[technical-analysis]]; the first is the candidate test of the shapes on [[classical-chart-patterns]] |",
)
p.line_after(
    "| Adam Grimes, \"The Art and Science of Technical Analysis\" |",
    "| Jack Schwager, \"Unknown Market Wizards\", the chapter on Peter Brandt. Added 2026-12-08 | 2 | [[peter-brandt]]'s record as reported by an author who is not a trading creator. It would decide whether his interview can move to tier 2 |\n"
    "| Peter Brandt, \"Diary of a Professional Commodity Trader\". Added 2026-12-08 | 2–3 | His own account of his trades over a period, and the rules he withholds in the interview. See [[classical-chart-patterns]] |\n"
    "| Edwards and Magee, \"Technical Analysis of Stock Trends\"; Richard Schabacker, \"Technical Analysis and Stock Market Profits\". Added 2026-12-08 | 2 | The books the classical chart patterns come from |",
)
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.text = p.text.rstrip("\n") + """

## [2026-12-08] ingest | Trading For A Living (With Peter Brandt)

- Source: [[rayner-peter-brandt-interview]], a 2:16 interview by Rayner Teo, uploaded 14 March 2024. Tier 3, as confirmed by the owner after a takeaways note: an identifiable professional on his own trading, with no record shown.
- New pages: [[peter-brandt]] and [[classical-chart-patterns]]. The second is a concept page that sets what he specifies beside what he withholds. There is no strategy page, as the owner chose: finding the pattern is his judgment and two rules are not given.
- Extended: [[position-sizing]] (0.6% to 0.8% of capital at risk per trade), [[order-types]] (resting and attached orders, break-even stops, the Friday exit), [[technical-analysis]], [[moving-averages]], [[trend-following-and-breakouts]], [[strategy-decay]], [[discretionary-trading]], [[day-trading]], [[investment-industry-incentives]] (firms that charge traders to be tested, as a section, as the owner chose), [[rayner-teo]], [[overview]].
- Contradictions marked: on [[order-types]], Brandt's quick move to break-even against Grimes's refusal of break-even stops, neither stronger; on [[classical-chart-patterns]], Brandt's preference for obvious patterns against Grimes's sort of his own trades, Grimes slightly stronger. On [[discretionary-trading]] Brandt is added as a third voice: he would trade by rules if he started now.
- Recorded as limits: no record is shown; his statement that risking 4% a trade means ruin has no derivation; he rejects probability for patterns and then makes a probability claim about Friday losers; he trades futures only.
- His remarks on Bitcoin stay on the source page, since crypto is out of scope.
- A web search found a paid membership on his website and several differing figures for his long-term return. They are recorded on [[source-suggestions-2026-12]] as pointers, not as wiki facts. Added to the suggested sources: Schwager's "Unknown Market Wizards", Brandt's own book, and the two books the patterns come from.
- All three Rayner Teo interviews are now read. Ten videos remain queued.
"""
p.save()

for page in DONE:
    page.path.write_text(page.text, encoding="utf-8")
    print("updated", page.path.name)
