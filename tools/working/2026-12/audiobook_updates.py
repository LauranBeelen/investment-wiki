"""Topic-page updates for the ingest of cameron-how-to-day-trade-audiobook.
All pages are written only after every anchor has matched."""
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

    def _line(self, startswith):
        lines = [l for l in self.text.split("\n") if l.startswith(startswith)]
        assert len(lines) == 1, f"{self.path.name}: {len(lines)} lines start with {startswith[:60]!r}"
        return lines[0]

    def line_after(self, startswith, new_line):
        line = self._line(startswith)
        self.sub(line + "\n", line + "\n" + new_line + "\n")

    def replace_line(self, startswith, new_line):
        line = self._line(startswith)
        self.sub(line + "\n", "" if new_line is None else new_line + "\n")

    def append(self, block):
        self.text = self.text.rstrip("\n") + "\n" + block + "\n"

    def touch(self):
        import re
        self.text = re.sub(r"^updated: .*$", "updated: 2026-12-08", self.text, count=1, flags=re.M)

    def save(self):
        self.touch()
        DONE.append(self)


CB = "[[cameron-how-to-day-trade-audiobook|Cameron book 2024]]"
CBT = "[[cameron-how-to-day-trade-audiobook\\|Cameron book 2024]]"
CS = "[[cameron-why-i-make-youtube-videos|Cameron Sep 2024]]"
FC = "[[ftc-v-warrior-trading-2022|FTC complaint 2022]]"
FO = "[[ftc-v-warrior-trading-2022|FTC order 2022]]"
GR = "[[rayner-adam-grimes-interview|Grimes 2023]]"
BR = "[[rayner-peter-brandt-interview|Brandt 2024]]"

# ---------------------------------------------------------------- ross-cameron
p = Page("entities/ross-cameron.md")
p.sub(
    "the company's letter about it and one of his own videos, from September 2024. Three more of his videos are captured and not yet read.",
    "the company's letter about it and two of his own recordings from 2024: a video, and his book read aloud. Two more of his videos are captured and not yet read.",
)
p.sub(
    "and in one video of September 2024, after it. The video is [[cameron-why-i-make-youtube-videos]]. It is tier 4, and every result in it is his own.",
    "and in two recordings of 2024, after it. They are a video of September, [[cameron-why-i-make-youtube-videos]], and his book read aloud in April, [[cameron-how-to-day-trade-audiobook]]. Both are tier 4, and every result in them is his own.",
)
p.before(
    "### His results, as he states them\n",
    f"""### His book of 2024

"How to Day Trade: The Plain Truth", read by him and uploaded on 25 April 2024. He says it replaces an earlier version of 2015 that went with his first course ({CB}, 1:12:33).

- **What it gives.** A stock screen and twenty rules he calls guardrails, most of them about risk. The screen is on [[day-trading]] and the rules are on [[position-sizing]] and [[risk-reward-ratio]].
- **What it withholds.** No entry, stop or target. Indicators are "beyond the scope of this book" ({CB}, 3:41:36–3:42:07), and his trading plan goes to "members at Warrior Trading" ({CB}, 4:19:26). The book has no strategy page for that reason, as the owner chose.
- **Pitch.** Chapter 1 says the book "is not a thinly disguised sales pitch" ({CB}, 01:04). The recording opens with an offer of bonus downloads and closes by asking the listener to join his community and to leave contact details on the company's site ({CB}, 00:00, 4:29:50–4:30:21).
- **His first years.** He received $100,000 from his father's estate in 2009 ({CB}, 22:47). He made about $30,000 in his first year of trading, lost it in the second, and in the third was behind, with nearly $30,000 of credit card debt and $25,000 left in the account ({CB}, 29:30–31:33).
- **A failed automation.** A coded version of his rules made $20,000 in a 30-day backtest and failed with real orders. See [[backtesting-pitfalls]].
- **Hard, now.** The book promises to describe "how very hard it is to become a good day trader" and says a reader's chances are "severely stacked against you" ({CB}, 01:36, 2:26:50). In 2020 he said traders lose "not because trading is hard". See [[day-trading]].
- **Advice against his own challenge.** In hindsight he would not trade on borrowed money before 6 to 12 months of consistent profit in cash ({CB}, 2:22:11–2:22:42). His small-account challenge began with six times leverage ({CS}, 19:48). See [[leverage]].
- **Limits held by his broker.** He has his broker set a maximum position size and a maximum daily loss on his account ({CB}, 3:01:07–3:01:40). See [[position-sizing]].

""",
)
p.sub(
    "All from the one video, read from captions and unverified.",
    "From the video unless marked, read from captions and unverified.",
)
p.line_after(
    "- **\"Less than 45 days.\"**",
    f"""- **The book's milestones.** $100,000 in 45 days, $1 million in 2019 and $10 million in 2022 ({CB}, 1:15:38). The video's yearly figures add up to about $11 million by the end of 2021 (this page's arithmetic), a year earlier. The figures are rounded, so this is a possible mismatch and no more.
- **Accuracy.** The book gives 69% as his accuracy overall ({CB}, 11:29). The video gives 69% for winning days and 50% for losing days ({CS}, 36:35–37:06), which would put the overall figure below 69% (this page's arithmetic).""",
)
p.sub(
    "The captions name no auditor. The company's letter says the same and names none",
    f"The captions name no auditor. The book says it five times and names none ({CB}, 10:59, 12:00). The company's letter says the same and names none",
)
p.sub(
    "The earlier and shorter figure was said while selling a course.\n",
    f"""The earlier and shorter figure was said while selling a course.
>
> The book of April 2024 also says 2019 ({CB}, 1:15:38). Two of his three statements now agree, and "almost two years" stands alone.
""",
)
p.sub(
    "One of his videos is read and three are queued.",
    "Two of his recordings are read and two are queued.",
)
p.sub(
    "| [[cameron-how-to-day-trade-audiobook]] | 2024-04-25 | After |",
    "| [[cameron-how-to-day-trade-audiobook]] | 2024-04-25 | After. Read on 2026-12-08 |",
)
p.before(
    "## Gaps\n",
    f"""What the book shows on the same point. The order bars four claims: that a customer can succeed whatever their background, through simulator practice, without significant capital, or without significant time ({FO}, order sec. II.A).

- **Background.** One chapter says the market "doesn't care if you graduate from Harvard or never went to high school" and speaks to people "put down or disadvantaged" ({CB}, 1:46:47, 1:48:20). It adds that success, if it comes, will be "on your own merits".
- **Simulator.** Winning weeks in a simulator are the book's gate to real money, with the caveat that real money "is a little different" ({CB}, 4:22:03–4:22:34, 4:25:12). See [[backtesting-pitfalls]].
- **Capital.** A $500 account is "like driving your first car", where "the damage is minimal" ({CB}, 1:39:26). He also says day trading is "the very hardest and the slowest when your account is tiny" ({CB}, 4:11:39).
- **Time.** Here the book says the reverse of the old advertising: the cost in time is "far more expensive" than the cost in money ({CB}, 1:32:44).
- **The case** is not mentioned in the book.

This page's reading, which is not a legal opinion: the book stops short of each barred claim, and comes closest on background and on capital.

""",
)
p.replace_line(
    "- His method in full. The queued audiobook holds it.",
    "- His entries, stops and targets. The book does not give them, and his plan goes to paying members.\n- The 2015 edition of the book, which would show what changed after the order.",
)
p.line_after(
    "- [[position-sizing]]: his sizing rule of 2024.",
    "- [[risk-reward-ratio]]: his break-even arithmetic.",
)
p.save()

# ---------------------------------------------------------------- day-trading
p = Page("concepts/day-trading.md")
p.sub(
    "Buying and selling within the same day, on charts of minutes, so that no position is held overnight (unsourced; no source in the wiki defines it).",
    f"Buying and selling within the same day, so that no position is held overnight. The one definition in the wiki is a course seller's: \"you buy and sell on the same day. You do not carry any positions over to the next day\" ({CB}, 08:25). It is usually done on charts of minutes (unsourced).",
)
p.line_after(
    "- His own trading, as he describes it: shares of small companies with breaking news",
    f"- His book of the same year puts the odds more strongly. It sets out to describe \"how very hard it is to become a good day trader\" and says a reader's chances of long-term success are \"severely stacked against you\" ({CB}, 01:36, 2:26:50). Its reasons why most people fail are wrong impressions, unwillingness to put in the time, and lack of aptitude ({CB}, 1:28:04). It gives no figure and no source.",
)
p.before(
    "### A regulator's case against a course seller\n",
    f"""### One seller's stock screen

Cameron's book says which shares he day trades and when. It gives no entry, stop or target, so the screen is recorded here as a description and has no strategy page, as the owner chose. It is tier 4. He says these are the features of the stocks he has had most success with, and shows no test ({CB}, 1:18:44).

| Criterion | What he says | Where |
|---|---|---|
| Move on the day | Up over 10% on the previous close. In a later chapter: "already up 15 to 20% or more" | 1:18:44, 3:46:45 |
| Volume | Relative volume of at least two, meaning twice the stock's average daily volume | 1:18:44, 3:59:49 |
| Price | $2 to $10, and not more than $20 | 1:18:44 |
| News | News or another catalyst announced that day | 1:18:44–1:19:16 |
| Float | Under 50 million shares available to trade, preferably under 20 million | 1:19:16 |
| Which stock | The day's strongest, and the "obvious" one | 4:01:52 |
| Time of day | About 7:30 to 11:30 a.m. US Eastern | 1:42:04, 3:44:42 |
| Aim | 10 to 15 cents a share each day, "as a minimum" | 3:54:32–3:55:05 |

- **Why these shares, on his account.** Market-making algorithms "turn off" when volatility rises, and day traders then trade "without competing against institutional traders" ({CB}, 2:15:55–2:16:27). He gives no evidence. In another chapter he says "we're competing against machines that can execute orders a thousand times faster than we can" ({CB}, 1:41:00).
- **Who is on the other side.** He calls these stocks "a breeding ground for irrational trading" and aims to "capitalize on FOMO", the fear of missing out ({CB}, 3:51:25–3:51:56). This page's reading: on his own description the profit comes from other traders' mistakes in the same shares.
- **Halts.** Shares that move this fast can be halted, and a halted share can reopen "far below your maximum acceptable loss" ({CB}, 2:57:00). See [[order-types]].
- **What is missing.** Indicators are "beyond the scope of this book", and his trading plan goes to paying members ({CB}, 3:41:36–3:42:07, 4:19:26).

""",
)
p.line_after(
    "- Cameron's own account matches the last point for himself.",
    f"""- His book explains the rule from the customer's side. With $5,000 he could make three day trades in any five days, and above $25,000 the limit no longer applied. He attributes the rule to the Securities and Exchange Commission ({CB}, 28:28–28:59). The complaint calls it FINRA's rule and is the stronger source.
- The book says other countries have different rules, and that "it's possible to open a foreign account with as little as $500 and day trade in the US" ({CB}, 1:14:37–1:15:08). It names no country and no broker.
- On small accounts the book says two things. A $500 account is "like driving your first car", where "the damage is minimal" ({CB}, 1:39:26). And with $500 a losing run of eight or ten trades means adding money, and day trading is "the very hardest and the slowest when your account is tiny" ({CB}, 1:37:52, 4:11:39).
- US brokers, he says, offer four times leverage within the day and two times overnight ({CB}, 2:21:38). See [[leverage]].""",
)
p.sub(
    "The seller's video of 2024 adds his own results as he states them, and nobody else's.\n",
    f"The seller's video of 2024 adds his own results as he states them, and nobody else's. His book adds his first three years, which by his account began with $100,000 and ended behind and in debt ({CB}, 22:47, 29:30–31:33).\n",
)
p.replace_line(
    "- **Three queued sources are from the other side.**",
    "- **Two queued sources are from the other side.** They are videos by Ross Cameron, whose company the FTC's case concerns. Two more of his recordings have been read. See [[ross-cameron]].",
)
p.sub(
    "- **No costs or taxes.** No source measures what frequent trading costs in commissions, in the gap between buying and selling prices, or in tax.",
    "- **No costs or taxes.** No source measures what frequent trading costs in commissions, in the gap between buying and selling prices, or in tax. Cameron's chapter on equipment gives no price for anything, and his break-even arithmetic leaves costs out. See [[risk-reward-ratio]].",
)
p.sub(
    "The video gives no results but his own.\n",
    f"""The video gives no results but his own.
>
> His book of the same year does say it is hard: "how very hard it is to become a good day trader", with the chances "severely stacked against you" ({CB}, 01:36, 2:26:50). It adds lack of aptitude as a reason people fail ({CB}, 1:28:04). That reverses his line of 2020 and moves him toward Grimes on this one point. He gives no figure for it, and his remedy is still a strategy, discipline and a community.
""",
)
p.line_after(
    "- Studies of retail day traders' results from brokerage or exchange records.",
    "- Whether the screen above selects shares that go on rising. It could be tested with price, volume and float data.",
)
p.line_after(
    "- [[position-sizing]]: one day trader's rule for size within a day.",
    "- [[risk-reward-ratio]]: the win rate a target and a stop require.",
)
p.save()

# ---------------------------------------------------------------- position-sizing
p = Page("concepts/position-sizing.md")
p.before(
    "His unit differs from the others on this page.",
    f"""His book of April 2024 gives the rules he says he already had ({CB}). They are on this page and not on a strategy page, as the owner chose.

- **A loss limit per trade and per day.** The day's maximum loss equals the day's profit target, and the maximum loss on one trade is about 25% of that target. After three or four such losses in a row he stops ({CB}, 2:59:04–3:00:06).
- **No trade able to undo the day.** No single trade should be able to "erase more than one or two previous winners" ({CB}, 3:06:23–3:06:54). He changes the amount at risk within a day only in small steps, from $100 to $150 or $75 in his example ({CB}, 3:06:54–3:07:25).
- **Raising size slowly.** His own share limit goes up by about 1,000 shares a week, from 10,000 toward 20,000 in his example, and back down in a losing run. The caption garbles the weekly figure ({CB}, 3:17:46–3:18:17).
- **After a losing run.** A smaller share limit, a daily loss limit cut to a half or a quarter, and one trade a day for five days. He keeps these until about half of the loss is recovered ({CB}, 3:26:03–3:26:34, 3:28:08).
- **For a beginner.** One trade a day until five or six winning weeks in a row, in a simulator or with a few shares, then real money, with size raised by 100 shares after two or three weeks in his example ({CB}, 4:20:29, 4:22:03–4:22:34, 4:26:14–4:26:45).
- **Limits held by the broker.** He has his broker set a maximum position size, in shares and in dollars, and a maximum daily loss on his account: "I still use both to this day" ({CB}, 3:01:07–3:01:40). His reason is that "the judgment is in creating those rules", and that judgment is compromised once the limit has been passed ({CB}, 2:59:36).
- **The whole account in one stock.** A day trader "may allocate most or even all of their accounts buying power to one stock at a time" ({CB}, 2:53:52–2:54:23).

Where the book and the video differ:

- **The quarter-size start is not in the book.** That fits his statement that he adopted it in 2024.
- **Giving back profit.** In the book he stops after giving back "about 10 to 15% of my profit on the day" ({CB}, 3:52:27). In the video the caution comes at 20% and the hard stop at 50% ({CS}, 41:18–41:51).
- **Old rules presented as new.** The book lists the stop after three losses and the rule against giving back half the day's profit among rules he had, and broke, in his first years ({CB}, 49:48). The video presents them as part of what he worked out in 2024.
- **The rules against his own figures.** The book caps a trade's loss at about a quarter of the daily target. With the $5,000 target that both recordings use, that is $1,250 (this page's arithmetic; the book gives $5,000 only as an example, {CB}, 3:15:11). The video reports an average loss of $2,600 on losing days ({CS}, 36:35–37:06).

""",
)
p.line_after(
    "| [[cameron-why-i-make-youtube-videos\\|Cameron Sep 2024]], 37:41, 39:44 |",
    f"| {CBT}, 2:59:04, 3:00:06 | A day's loss capped at the day's profit target; one trade's loss at about a quarter of it | Day trading, his own rules. Tied to a daily target and not to the account |",
)
p.line_after(
    "- **A stop does not cap the loss.**",
    f"- **Halts.** Cameron gives the mechanism for shares: a halted stock cannot be sold, and \"it could reopen far below your maximum acceptable loss\" ({CB}, 2:57:00). See [[order-types]].",
)
p.sub(
    f"He applies them himself, by discipline, and says that discipline is what fails when he is behind ({CS}, 36:03). This project's rule is that such limits sit in code.",
    f"His book adds that his broker holds a maximum position size and a maximum daily loss on the account as a safety net, set with some room above his own limits ({CB}, 3:01:07–3:01:40). His reason is the one behind this project's rule that limits sit in code: \"the judgment is in creating those rules\" ({CB}, 2:59:36). His own tighter limits rest on discipline, and he says that discipline is what fails when he is behind ({CS}, 36:03).",
)
p.line_after(
    "- [[order-types]]: where the stop goes",
    "- [[risk-reward-ratio]]: what a trade is meant to make against the amount a size puts at risk.",
)
p.save()

# ---------------------------------------------------------------- order-types
p = Page("concepts/order-types.md")
p.line_after(
    "- A creator's trend-continuation setup enters at the close of a confirming candle",
    f"""- Ross Cameron, a day trader who sells courses, sets a maximum loss before every trade. His book says four things about stops ({CB}). The amounts are on [[position-sizing]].
  - **Where it goes.** A stop "should not be arbitrary or based on a hunch". It sits at "a recent level of support or resistance" ({CB}, 2:52:21). How to find such levels "goes beyond the scope of this book".
  - **Resting orders for those who cannot sell.** A trader who cannot bring himself to take a loss by hand can leave an automatic stop order with the broker ({CB}, 3:00:37–3:01:07).
  - **After a partial sale.** His next step up from one entry and one exit is to sell half at the target and "move their stop-loss to protect the profit on the remaining position" ({CB}, 3:19:20).
  - **In his automated system** the exit was a 15 cent trailing stop ({CB}, 1:04:19). The system failed. See below.""",
)
p.before(
    "## Evidence\n",
    f"""### When a stop or an order does not hold

One day trader's account, at tier 4, of three ways an order fails to do what it says ({CB}).

- **Halts.** US exchanges pause a share that moves too fast. By his account a move of more than 10% within five minutes brings a five-minute halt, and this kind is "very common" ({CB}, 2:54:54–2:55:25). Halts pending news last longer, and one he calls a "T12" halt "can last for weeks or even months" ({CB}, 2:55:25–2:55:56). Nobody can buy or sell while a share is halted, and "it could reopen far below your maximum acceptable loss" ({CB}, 2:57:00). He gives no rule or source for the thresholds.
- **Slippage.** He defines it as "the difference between the price you want or expect to pay" and "the actual price that you pay for the trade" ({CB}, 1:05:52).
- **Orders that never fill.** In fast shares some of his buy orders were not executed at all "because the market jumped over my order", and those included some of what would have been the best trades ({CB}, 1:06:53).

The last two are why his automated system failed after a good backtest. See [[backtesting-pitfalls]]. Brandt says of futures that news can make a market cascade ({BR}, 1:46:06).

""",
)
p.sub(
    "- **How stop orders behave** when a price falls fast, and what they cost.",
    "- **How stop orders behave** when a price falls fast, and what they cost. One day trader describes halts and slippage above. The exchanges' own rules on halts have not been read.",
)
p.append(
    "- [[risk-reward-ratio]]: the stop and the target taken together.\n- [[backtesting-pitfalls]]: slippage and unfilled orders in a test."
)
p.save()

# ---------------------------------------------------------------- backtesting-pitfalls
p = Page("concepts/backtesting-pitfalls.md")
p.before(
    "## Practice in a simulator is not a record\n",
    f"""## A backtest that assumed every order filled

Ross Cameron, a day trader who sells courses, describes automating his own method early in his career ({CB}). It is his own account, at tier 4, with one figure.

- The system bought a set number of shares by his rules and sold with a 15 cent trailing stop. Tested on "the previous 30 days of real trading activity" with orders of 1,000 shares, it showed a profit of $20,000 ({CB}, 1:04:19–1:04:51).
- With real orders it failed, for two reasons he names. The test "didn't factor any slippage on entries or exits". And some buy orders were never executed "because the market jumped over my order", among them some of what would have been the best trades ({CB}, 1:05:52–1:06:53).
- He says that slippage and the loss of a few of the best trades made the whole difference between success and failure ({CB}, 1:06:53–1:07:23).

This agrees with Alvarez on the direction: a test is kinder than the market. It adds two things a test for the planned trader would have to model, the price actually paid and orders that do not fill. Thirty days is also a short sample (this page's reading). See [[order-types]].

""",
)
p.line_after(
    "- The agreed order bars the seller from claiming that simulator practice",
    f"""- In his book of 2024 the same seller makes simulated results the gate to real money: one trade a day until "five or six green weeks in a row", then real money once a losing run has been recovered ({CB}, 4:22:03–4:22:34, 4:24:42). At one trade a day that is 25 to 30 trades (this page's arithmetic).
- He states the limit himself: "trading with real money is a little different", because emotions pick up ({CB}, 1:34:17, 4:25:12). He also says a beginner may lose so fast "even in the simulator" as to give up ({CB}, 4:04:27).""",
)
p.sub(
    "None of the documents says why the two differ. The wiki has no source yet on what separates simulated from live results, such as the prices orders are filled at, costs and the trader's own behaviour.",
    "The complaint and the order do not say why the two differ. The seller's book gives his own answers: emotions once the money is real, and, for a backtest, the price paid and orders that do not fill. That is one seller's account. The wiki has no measured source on the gap.",
)
p.append("- [[order-types]]: slippage, unfilled orders and halts.\n- [[risk-reward-ratio]]: the two figures a test would report.")
p.save()

# ---------------------------------------------------------------- investor-behaviour
p = Page("concepts/investor-behaviour.md")
p.sub(
    "The figures are read from his own screen and cannot be checked, and he sells courses on the trading he describes. See [[ross-cameron]].\n",
    f"""The figures are read from his own screen and cannot be checked, and he sells courses on the trading he describes. See [[ross-cameron]].

His book of the same year names the pattern ({CB}):

- **"Emotional hijack."** A fight-or-flight state, almost always after a big loss, in which a trader goes on trading to avoid accepting it ({CB}, 3:03:14–3:04:49).
- **"Revenge trading."** Larger and larger risks after a loss ({CB}, 3:08:29).
- **Holding a loser.** The thought behind it, he says, is that "a trade is not a loss until you press that sell button" ({CB}, 3:10:02). He presents this as the error. Long-term creators offer the same sentence as comfort. See "The overclaims" below.
- **Impulse.** His own biggest losses, he says, were on trades he jumped into ({CB}, 3:24:59).
- **A study, at third hand.** He retells from Annie Duke's book "Quit" a study of New York taxi drivers who stopped early on busy days, once they reached a daily earnings goal, and worked long hours on slow days ({CB}, 3:13:09–3:14:09). He uses it against stopping at a daily target on a good day. The study is not named and has not been read. It is listed in [[source-suggestions-2026-12]].
""",
)
p.save()

# ---------------------------------------------------------------- leverage
p = Page("concepts/leverage.md")
p.line_after(
    "| A small day-trading account |",
    f"| US margin for day trading | Brokers in the US \"offer four times intraday leverage and two times overnight leverage\". On a $25,000 account used in full, a 10% move in the shares is a 40% gain or a 40% loss. \"Margin has the potential to wipe you out\" | His own example. No source for the terms | {CBT}, 2:21:38–2:22:11 |",
)
p.line_after(
    "- Cameron presents the six times leverage as what made his small-account challenge possible",
    f"- His book advises the opposite for a beginner: no margin until 6 to 12 months of consistent profit in cash ({CB}, 2:22:11–2:22:42). It also says what leverage does in a halt: if a halted stock reopens 20% lower, the loss \"could be somewhere between massive and catastrophic\" ({CB}, 2:56:28–2:57:00).",
)
p.sub(
    "Hormozi 2026, Wealth Rebuilds 2023 and Cameron Sep 2024 as comparison.",
    "Hormozi 2026, Wealth Rebuilds 2023, Cameron Sep 2024 and Cameron book 2024 as comparison.",
)
p.sub(
    "- The one source that describes using borrowed money on shares is a day trader who sells courses. He reports the gain and no losing case.",
    "- The one source that describes using borrowed money on shares is a day trader who sells courses. He reports the gain from his own use and no losing case, and his book tells beginners to stay off margin for their first 6 to 12 months of profit.",
)
p.save()

# ---------------------------------------------------------------- short-selling
p = Page("concepts/short-selling.md")
p.before(
    "## Evidence\n",
    f"""Ross Cameron, a day trader who sells courses, treats shorting as something to put off ({CB}):

- **The same asymmetry, with an example.** A long position of $5,000 can lose $5,000. A short "could lose multiples" of that, within minutes. He says he has seen a stock go from $20 to over $2,500 in under a week ({CB}, 2:24:45).
- **His rule, in hindsight.** No shorting with real money before a profitable record of three to six months in a simulator ({CB}, 2:24:14).
- **Short sellers talk their position.** They "will trash a stock" in interviews, on social media and in chat rooms, because they gain if it falls ({CB}, 2:24:14).

Alvarez's answer to the open-ended loss is a smaller position. Cameron's is to stay out at first. Neither gives figures.

""",
)
p.sub(
    "None beyond Alvarez's own account, which carries no figures.",
    "None beyond Alvarez's own account, which carries no figures, and Cameron's one example, which names no stock.",
)
p.append("- [[ross-cameron]]: a day trader's rule against shorting early.")
p.save()

# ---------------------------------------------------------------- technical-analysis
p = Page("concepts/technical-analysis.md")
p.before(
    "## Evidence\n",
    f"""### Candlestick charts, in a day trader's book

Ross Cameron's book of 2024 has a chapter on candlesticks, the chart he says day traders use most ({CB}, 3:31:11). It is a glossary of shapes and what each is said to mean. It is tier 4, and no evidence is offered for any shape.

- **The one stated trigger.** A hammer after a long fall, confirmed "when the next candle breaks the high of the hammer" ({CB}, 3:37:58–3:38:29). The mirror image after a long rise is the inverted hammer, or shooting star ({CB}, 3:38:29).
- **Indicators.** He names moving averages, the volume-weighted average price, MACD and the relative strength index, says the details are "beyond the scope of this book", and calls most indicators "lagging" ({CB}, 3:41:36–3:42:07). Later he calls most of them "overrated and unnecessary" and lists the ones he uses ({CB}, 4:15:17).
- **Ten patterns, named only.** In his opinion they "have the highest likelihood of resolving in the right direction": the first and second pullback on a strong stock, flat top breakouts, flat bottom breakdowns, bull and bear flags, moving average retracements, a higher high after a pullback, parabolic moves, head and shoulders, and the "ABCD" pattern ({CB}, 4:17:21–4:17:53). The book defines none of them.
- **If the reader cannot see it.** "I assure you, the signals are there. If you don't see them yet, it's just because your eye is not yet trained" ({CB}, 3:42:07–3:42:39).

The last statement is the reverse of Grimes's standard below, that a level "can't be both really important and invisible" in data. Grimes is the stronger source, tier 3 with published tests against an untested list.

""",
)
p.append("- [[ross-cameron]]: a day trader's candlestick glossary and list of patterns.")
p.save()

# ---------------------------------------------------------------- price-action-patterns
p = Page("concepts/price-action-patterns.md")
p.line_after(
    "- **The names are his.**",
    f"- **A list is not a definition.** A day trader's book puts \"the first and second pullback on a strong stock\" at the head of ten patterns it calls the most useful, and defines none of them ({CB}, 4:17:21). See [[technical-analysis]].",
)
p.save()

# ---------------------------------------------------------------- moving-averages
p = Page("concepts/moving-averages.md")
p.line_after(
    "| A rough measure of trend, for exits |",
    f"| A pullback to buy | {CBT}, 4:17:21–4:17:53 | \"Moving average retracements\" are on a day trader's list of patterns with \"the highest likelihood of resolving in the right direction\". Not defined and not tested. Grimes's tests of averages as levels, below, found nothing special |",
)
p.save()

# ---------------------------------------------------------------- discretionary-trading
p = Page("concepts/discretionary-trading.md")
p.before(
    "A trading agent run by a language model is closer to discretionary trading",
    f"""A day trader who sells courses states the case for limits that overrule the trader: "the judgment is in creating those rules" ({CB}, 2:59:36). He is not consistent about it. He says he will "go in my gut at times", and that trading plans "still leave room for judgment" ({CB}, 2:40:54, 4:19:26). Tier 4. See [[position-sizing]].

""",
)
p.save()

# ---------------------------------------------------------------- finance-video-red-flags
p = Page("concepts/finance-video-red-flags.md")
p.line_after(
    "| [[cameron-why-i-make-youtube-videos\\|Cameron Sep 2024]] | \"If I'm REALLY",
    f"| {CBT} | \"How to Day Trade: The Plain Truth\"; chapter 1 says it \"is not a thinly disguised sales pitch\" (01:04) | A stock screen and risk rules, with no entry, stop or target. Indicators are \"beyond the scope of this book\" (3:41:36–3:42:07), the plan goes to members (4:19:26), and the close asks for membership (4:29:50) |",
)
p.line_after(
    "- A two-week trial of the seller's broadcast",
    f"- A book whose list of necessary equipment matches what the author's company sells: a simulator, scanners, a chat room and a broker guide on the company's site ({CB}, 1:50:56–1:55:05). It opens with an offer of bonus downloads and closes by asking for membership and contact details ({CB}, 00:00, 4:29:50–4:30:21).",
)
p.line_after(
    "- A winning streak offered as the result of a rule",
    f"""- "Audited" said five times in one book, with no auditor named ({CB}, 01:36, 10:59, 12:00, 1:02:16, 1:15:08).
- A test for choosing a teacher that the author sets and then passes. His six criteria are all about the teacher's own record, such as "audited brokerage statements". None is about what students achieve ({CB}, 09:58–10:59).""",
)
p.sub(
    "\n\n### Authority is asserted\n",
    f"\n- A creator's name used by others. Cameron says scammers pose as him and ask his followers for money, in one example \"$1,000 in Bitcoin\" ({CB}, 1:01:44).\n\n### Authority is asserted\n",
)
p.before(
    "### The interviewer has a stake\n",
    f"""### Failure is put on the learner

All from one seller. See [[ross-cameron]].

- **The signals are there.** "If you don't see them yet, it's just because your eye is not yet trained" ({CB}, 3:42:07–3:42:39).
- **One strategy away.** In 2020 he told new customers that most day traders lose for want of "a proven strategy" and that a viewer is "one strategy away" ({FC}, para. 54).
- **Other teachers are to blame.** Traders come to him "after taking courses from other educators" with poor habits and losses ({CB}, 2:47:39–2:48:10).
- **Keep the doubters away.** "I suggest you tell as few people as possible. Keep your circle small" ({CB}, 2:29:27).

This page's reading: a method described this way cannot be shown wrong by a student's losses, because each loss is explained by the student's eye, discipline or earlier teachers.

""",
)
p.line_after(
    "- \"$583 into 100 Grand\" in \"less than 45 days\"",
    f"- \"After a string of rejections, a sale statistically is right around the corner\", offered as a way to think about a run of losing trades ({CB}, 2:37:15). A past run does not change the odds of the next trade (unsourced). See [[risk-reward-ratio]].",
)
p.save()

# ---------------------------------------------------------------- incentives
p = Page("concepts/investment-industry-incentives.md")
p.line_after(
    "| [[cameron-why-i-make-youtube-videos\\|Cameron Sep 2024]] |",
    f"| {CBT} | The audiobook itself ($9.95 in the description, free on YouTube), bonus downloads in exchange for contact details, and his company's courses, scanners, chat room and broker guide | 00:00, 1:51:56, 4:19:26, 4:29:50–4:30:21; description |",
)
p.line_after(
    "- **What he leaves out.**",
    f"""- **What his book adds.** His first income from the site was affiliate commissions on tools he used, and the chat room became a paid subscription in 2014 "in order to upgrade the chat room features" ({CB}, 1:10:58–1:11:29, 1:12:01).
- **His view of other sellers.** Alert services "wouldn't teach you to develop your own strategy because it would be bad for their business model", and some course sellers "only make money on the courses" without trading profitably ({CB}, 28:28, 09:27–09:58). His own book gives a screen and risk rules and keeps the trading plan for members ({CB}, 4:19:26).""",
)
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.sub(
    "| [[cameron-how-to-day-trade-audiobook]] | 4:31 | His whole method in one place, as a book reading |",
    "| [[cameron-how-to-day-trade-audiobook]] | 4:31 | His whole method in one place, as a book reading. Read on 2026-12-08: a stock screen and risk rules with no entry, stop or target. The trading plan is kept for members |",
)
p.line_after(
    "| Barber, Lee, Liu and Odean, \"Do Day Traders Rationally Learn About Their Ability?\"",
    "| The study of New York taxi drivers' daily earnings goals that Cameron's book retells from Annie Duke's \"Quit\". The book does not name it, so it has to be identified first. Added 2026-12-08 | 2 | [[investor-behaviour]]: daily targets and when people stop |\n| US exchange and regulator rules on trading halts. Added 2026-12-08 | 1 | [[order-types]]: why a stop does not hold through a halt |",
)
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[cameron-how-to-day-trade-audiobook]]: Ross Cameron's book, read in full, 2024.", None)
p.line_after(
    "- [[cameron-why-i-make-youtube-videos]]:",
    "- [[cameron-how-to-day-trade-audiobook]]: Ross Cameron's book \"How to Day Trade: The Plain Truth\", read aloud, April 2024. A stock screen, twenty risk rules and his own history. No entry, stop or target, and it closes with a membership pitch.",
)
p.line_after(
    "- [[position-sizing]]:",
    "- [[risk-reward-ratio]]: What a trade is meant to make against what it may lose, and the win rate that requires. One seller's arithmetic and four traders' own figures, none with a record.",
)
p.sub(
    "His own account of the business and his results, from a 2024 video. Three videos queued.",
    "His own account of the business, his results and his rules, from a 2024 video and his book. Two videos queued.",
)
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub(
    "The wiki rests on 34 sources: one chairman's letter, 25 YouTube videos,",
    "The wiki rests on 35 sources: one chairman's letter, 26 YouTube videos,",
)
p.sub("Another 8 videos are captured and queued.", "Another 7 videos are captured and queued.")
p.sub("| 4, unverified or promotional | 20 |", "| 4, unverified or promotional | 21 |")
p.sub(
    "which is kept on [[position-sizing]] as untested. Also one creator's tutorial",
    "which is kept on [[position-sizing]] as untested. His book of the same year gives a stock screen and risk rules with no entry, stop or target, says day trading is very hard, and describes limits held by his broker. Its break-even arithmetic is on [[risk-reward-ratio]]. Also one creator's tutorial",
)
p.sub(
    "Two sellers of trading courses say for want of a strategy, and one of them adds want of discipline.",
    "Two sellers of trading courses say for want of a strategy. One of them later adds want of discipline, and in his book says day trading is very hard.",
)
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append(
    """
## [2026-12-08] ingest | How to Day Trade: The Plain Truth by Ross Cameron (Full Audiobook)

- Source: [[cameron-how-to-day-trade-audiobook]], a recording of 4:31 uploaded on 25 April 2024. Tier 4, as the owner confirmed after a takeaways note. Read as four chapter groups in parallel, with the quotations checked against the captions.
- New concept page, as the owner approved: [[risk-reward-ratio]].
- No strategy page, as the owner chose. The book gives a stock screen and risk rules and no entry, stop or target. The screen is on [[day-trading]] and the risk rules are on [[position-sizing]].
- Extended: [[ross-cameron]], [[day-trading]], [[position-sizing]], [[order-types]] (halts, slippage, unfilled orders), [[backtesting-pitfalls]] (his failed automation; simulated weeks as the gate to real money), [[investor-behaviour]], [[leverage]], [[short-selling]], [[technical-analysis]] (candlesticks), [[price-action-patterns]], [[moving-averages]], [[discretionary-trading]], [[finance-video-red-flags]], [[investment-industry-incentives]], [[source-suggestions-2026-12]], [[index]], [[overview]].
- Corrected on [[position-sizing]]: the page said he applies his limits himself, by discipline. The book says his broker also holds a maximum position size and a maximum daily loss on the account.
- Contradictions: on [[ross-cameron]] the book's date for the first million, 2019, joins the video against the "almost two years" of the 2020 webinar. On [[day-trading]] the conflict over why day traders lose gained the book's statement that day trading is very hard. Differences between the book and the video on giving back profit and on his accuracy are on [[position-sizing]] and [[ross-cameron]].
- Added to the suggested sources: the taxi-driver study he retells at third hand, and the US rules on trading halts.
- Seven videos remain queued, two of them Cameron's.""",
)
p.save()

for page in DONE:
    page.path.write_text(page.text, encoding="utf-8")
print("written:", ", ".join(pg.path.name for pg in DONE))
