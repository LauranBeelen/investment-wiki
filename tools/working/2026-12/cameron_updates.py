"""Topic-page updates for the ingest of cameron-why-i-make-youtube-videos.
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

    def save(self):
        DONE.append(self)


CS = "[[cameron-why-i-make-youtube-videos|Cameron Sep 2024]]"
CST = "[[cameron-why-i-make-youtube-videos\\|Cameron Sep 2024]]"
FC = "[[ftc-v-warrior-trading-2022|FTC complaint 2022]]"
FO = "[[ftc-v-warrior-trading-2022|FTC order 2022]]"
WT = "[[warrior-trading-ftc-settlement-statement|Warrior Trading 2022]]"

# ---------------------------------------------------------------- ross-cameron
p = Page("entities/ross-cameron.md")
p.sub(
    "The wiki knows them so far through a US regulator's case of 2022 and the company's letter about it. Four of his videos are captured and not yet read.",
    "The wiki knows them through a US regulator's case of 2022, the company's letter about it and one of his own videos, from September 2024. Three more of his videos are captured and not yet read.",
)
p.line_after(
    "- **His role.**",
    f"- **The name, on his account.** The site began as \"Day Trade Warrior\" and he renamed it \"in 2015 maybe or 16\" ({CS}, 10:58). The complaint's \"since at least 2014\" is the stronger source for the date. He is recalling it loosely, ten years on.",
)
p.sub(
    "His own statements reach the wiki only as the regulator quotes them:\n",
    f"""His own statements reach the wiki in two ways: as the regulator quotes them, from before the order, and in one video of September 2024, after it. The video is [[cameron-why-i-make-youtube-videos]]. It is tier 4, and every result in it is his own.

### Before the order, as the regulator quotes him
""",
)
p.before(
    "## In the wiki\n",
    f"""### His own account in 2024

- **How the business began.** A blog of notes on his own trades in 2013, with YouTube as the place its videos were hosted ({CS}, 00:00–00:32, 01:33–02:06). A free chat room in 2014, which he put behind a paywall to pay for better software. He calls that step "the beginning of a business" ({CS}, 10:58–12:30). A course in the summer of 2014 and the first version of his book in 2015 ({CS}, 15:39–16:41, 17:12).
- **What pays.** Asked whether he makes a lot of money on YouTube, he says no, because his subject is too narrow for advertising. Affiliate links did not cover his costs either, so he "had to create" a membership platform ({CS}, 14:35–15:39). Membership fees then paid for a development team and the company's own software ({CS}, 21:23–21:53). He gives no figure for what the company earns. See [[investment-industry-incentives]].
- **Why he still uploads.** A recap of each day holds him to his rules, and he likes teaching ({CS}, 50:51, 52:25–53:58). Had he made $750,000 a year from the start, he "probably wouldn't have created a YouTube channel" ({CS}, 51:22).
- **Why traders lose, in 2024.** Most traders "will lose money", for one of two reasons: they never learn a strategy, or they have one and "lack the discipline to follow" it ({CS}, 55:33, 57:04). In 2020 he gave the first reason alone. The remedy on offer is the same, to learn "from someone who's proven profitable" ({CS}, 56:03). See [[day-trading]].
- **The small account.** He funded the 2017 challenge at an offshore broker "that was not enforcing the PDT rules", with six times leverage ({CS}, 19:48). PDT is the US pattern day trading rule. The complaint alleges that the company told customers about foreign brokers for the same purpose ({FC}, para. 49). See [[leverage]].
- **A sizing rule.** After finding that his losing days began with a large early loss, he started each day at a quarter of full size ({CS}, 37:41). See [[position-sizing]].

### His results, as he states them

All from the one video, read from captions and unverified. He says three times that they are not typical ({CS}, 17:43, 24:31, 59:38). The full table is on the source page.

| Period | What he says | Where |
|---|---|---|
| 2016 | About $225,000 | 17:43 |
| January to March 2017 | $583 grown to $100,000 "in less than 45 days" | 23:59–24:31 |
| 2019 | Passed $1 million of profit | 25:03 |
| 2020 | $5 million | 31:50 |
| 2021 | Nearly $5 million | 32:53–33:26 |
| 2022 | About $1 million gross | 33:56 |
| 2017 to the time of the video | "Over 10 million" | 25:33 |

- **"Audited".** He says the last seven years are audited: "it is real it is audited" ({CS}, 23:59–24:31). The captions name no auditor. The company's letter says the same and names none ({WT}, para. 3). Nothing has been verified here.
- **"Less than 45 days."** The monthly figures he gives beside it are $16,000 for January, $60,000 for February and $28,000 for March. They pass $100,000 only in March, so the claim fits only if he means trading days (this page's arithmetic).

> [!warning] Conflict
> How long the first million took. In a webinar of December 2020 he said of the $583 account: "It took me almost two years to do it" ({FC}, para. 58). In the video of 2024 he says he passed $1 million in 2019, "a little over 3 years" after starting in January 2017 ({CS}, 25:03–25:33).
>
> Neither is stronger. Both are his own words, the first quoted in a court filing and the second in machine captions, and they differ by about a year. His broker statements would settle it, and they have not been read. The earlier and shorter figure was said while selling a course.

""",
)
p.sub(
    "Four of his videos are queued. All are creator content from a seller of courses, and so tier 4 whatever they contain.",
    "One of his videos is read and three are queued. All are creator content from a seller of courses, and so tier 4 whatever they contain.",
)
p.sub(
    "| [[cameron-why-i-make-youtube-videos]] | 2024-09-11 | After |",
    "| [[cameron-why-i-make-youtube-videos]] | 2024-09-11 | After. Read on 2026-12-08 |",
)
p.sub(
    "Whether a video shows any substantiation is something to record when it is read.\n",
    f"""Whether a video shows any substantiation is something to record when it is read.

What the video of September 2024 shows on that point:

- He states his results year by year and offers a paid trial twice. He says the results are audited and reads figures from statements on screen, and the description links a page of "verified" earnings ({CS}, 23:59–24:31, 30:49–31:20). Captions cannot show whether that amounts to the written substantiation the order requires.
- The video does not mention the case. He describes 2022 only as the year interest rates rose ({CS}, 33:26–33:56).
- The description now says of customers: "we have no reason to believe our customers perform better or worse than traders as a whole" ({CS}, description). The same description says most traders lose money. This page's reading: together the two sentences say that most customers probably lose too. The advertising described in the complaint implied the opposite, that his strategy set buyers apart ({FC}, para. 63).
""",
)
p.line_after(
    "- Anything on how the company has marketed since 2022",
    "- What the company earns from courses and memberships. He gives no figure, and the regulator's is an allegation for 2018 to early 2021.\n- His method in full. The queued audiobook holds it.",
)
p.line_after(
    "- [[investment-industry-incentives]]: how a course seller is paid.",
    "- [[position-sizing]]: his sizing rule of 2024.\n- [[leverage]]: the borrowed money behind his small-account challenge.",
)
p.save()

# ---------------------------------------------------------------- day-trading
p = Page("concepts/day-trading.md")
p.sub(
    "It holds one practitioner's judgment, several unsupported remarks and a US regulator's case against a seller of day-trading courses.",
    "It holds one practitioner's judgment, several unsupported remarks, a US regulator's case against a seller of day-trading courses and that seller's own later account.",
)
p.line_after(
    "- He claims that about half of its trades win at two to one, and shows no record",
    f"""- Ross Cameron, who also sells day-trading courses, says in 2024 that most traders "will lose money", for one of two reasons: they never learn a strategy, or they have one and "lack the discipline to follow" it ({CS}, 55:33, 57:04). His answer to the first is to learn "from someone who's proven profitable", and to the second a staged path: a simulator, then 100 shares ({CS}, 56:03, 57:36–58:07).
- His own trading, as he describes it: shares of small companies with breaking news, on a one-minute chart, with an average holding time of five minutes in his 2017 challenge ({CS}, 26:04, 48:48, 58:37). He says size is limited: above about 50,000 shares he cannot get in and out quickly ({CS}, 26:04–27:38). The method itself is in a queued source. See [[ross-cameron]].""",
)
p.sub(
    "All from the same complaint. These are US rules for stock accounts.",
    "From the same complaint unless marked. These are US rules for stock accounts.",
)
p.line_after(
    "- The FTC alleged that the company advertised starting with as little as $500",
    f"- Cameron's own account matches the last point for himself. He funded his small-account challenge of 2017 at an offshore broker \"that was not enforcing the PDT rules\" and that offered six times leverage, so that under $600 gave about $3,500 of buying power ({CS}, 19:48). He does not say what a customer gives up by using such a broker.",
)
p.sub(
    "Their limits are listed on [[ftc-v-warrior-trading-2022]].\n",
    "Their limits are listed on [[ftc-v-warrior-trading-2022]]. The seller's video of 2024 adds his own results as he states them, and nobody else's.\n",
)
p.replace_line(
    "- **The queued sources are from the other side.**",
    "- **Three queued sources are from the other side.** They are videos by Ross Cameron, whose company the FTC's case concerns. A fourth has been read. See [[ross-cameron]].",
)
p.sub(
    "That supports Grimes's side as far as it goes: it is one company's customers, and an allegation the company settled without admitting.\n",
    f"""That supports Grimes's side as far as it goes: it is one company's customers, and an allegation the company settled without admitting.
>
> In 2024 Cameron gives two reasons: no strategy, or a strategy and no discipline to follow it ({CS}, 55:33, 57:04). This page's reading: both put the cause in the trader, and in that passage neither is that day trading is hard in itself, which is Grimes's point. The video gives no results but his own.
""",
)
p.line_after(
    "- [[investor-behaviour]]",
    "- [[position-sizing]]: one day trader's rule for size within a day.",
)
p.save()

# ---------------------------------------------------------------- position-sizing
p = Page("concepts/position-sizing.md")
p.before(
    "## What other sources use\n",
    f"""### Size within a day: one day trader's rule

Ross Cameron sells day-trading courses and trades shares of small companies on a one-minute chart. In a video of September 2024 he describes a rule he adopted that year. It is his own account of his own trading, at tier 4, with no record in the captions. It is kept here as one trader's untested rule and has no strategy page, as the owner chose. See [[ross-cameron]].

- **What prompted it.** His losing days usually began with a large loss, followed by a larger position to win it back, and reached his maximum loss for the day quickly ({CS}, 39:14–39:44). See [[investor-behaviour]].
- **His figures by kind of day.** On winning days 69% of his trades win, with an average winner of $1,300 and an average loser of $900. On losing days 50% win, with an average winner of about $1,000 and an average loser of $2,600 ({CS}, 36:35–37:06).
- **Start small.** Each day begins at a quarter of full size, about 5,000 shares. He does not increase it until he is ahead by 20 cents a share, which is $1,000 ({CS}, 37:41, 43:25–43:58).
- **Limits on the day.** A maximum loss of $5,000 and a goal of $5,000 ({CS}, 39:44, 41:18). A caution once 20% of the day's profit has been given back, and a hard stop at 50% ({CS}, 41:18–41:51). After three losses in a row he walks away or stays small ({CS}, 45:36–46:09).
- **What he reports.** More than 40 winning days in a row, and that he now teaches the rule to his members ({CS}, 37:41, 49:19).

His unit differs from the others on this page. They size a trade against the account. He sizes it against the day's result so far, in shares and dollars, and gives no account size. So none of his numbers can be stated as a share of capital.

""",
)
p.line_after(
    "| [[trading-channel-day-trading-strategy\\|Trading Channel 2021]], 41:40 |",
    f"| {CST}, 37:41, 39:44 | A quarter of full size until $1,000 ahead on the day; a maximum loss of $5,000 a day | Day trading shares of small companies, his own account. No account size given |",
)
p.sub(
    "Shah caps the whole stock-picking part of a portfolio",
    "Cameron limits the size of a day's first trades and what the day can lose, in dollars. Shah caps the whole stock-picking part of a portfolio",
)
p.sub(
    "Brandt describes his own practice and shows no record.\n",
    "Brandt describes his own practice and shows no record. Cameron reports a winning streak and figures read from his own screen.\n",
)
p.line_after(
    "- **A stop does not cap the loss.**",
    f"""- **A winning streak says nothing about size.** More than 40 winning days in a row is a count. What those days made, against the losing day that ends the run, is not given ({CS}, 37:41).
- **"Statistically" green.** Cameron says that if he keeps 60% to 70% accuracy after an early loss, "over the next 10 trades statistically I'll be able to finish the day green as long as I don't increase my size" ({CS}, 48:48). Whether a day ends ahead depends on the size of wins and losses as well as their number. On his own figures for losing days, half the trades win and the average loss is more than twice the average win ({CS}, 36:35–37:06). He makes the claim conditional on staying disciplined, which by his own account is what fails on those days.
- **A seller's rule.** He teaches it to paying members, and the only result offered for it is his own. See [[finance-video-red-flags]].""",
)
p.sub(
    "The table above is what sources use, not a recommendation, and the owner has not chosen any.\n",
    f"""The table above is what sources use, not a recommendation, and the owner has not chosen any.

Cameron's account shows what a daily loss limit looks like in one trader's use: a fixed amount per day, a stop once half of the day's profit has been given back, and smaller size until the day is ahead ({CS}, 39:44, 41:18–41:51, 37:41). He applies them himself, by discipline, and says that discipline is what fails when he is behind ({CS}, 36:03). This project's rule is that such limits sit in code.
""",
)
p.line_after(
    "- The mathematics of ruin:",
    "- A test of any rule that sizes trades by the day's result so far. Cameron's is described and not tested.",
)
p.line_after(
    "- [[order-types]]: where the stop goes",
    "- [[ross-cameron]], [[day-trading]]: the source of the rule for size within a day.\n- [[investor-behaviour]]: chasing a loss, which that rule is meant to stop.",
)
p.save()

# ---------------------------------------------------------------- incentives
p = Page("concepts/investment-industry-incentives.md")
p.line_after(
    "| [[trading-channel-day-trading-strategy\\|Trading Channel 2021]] |",
    f"| {CST} | His own company's courses, software and membership. A two-week trial, offered twice and priced at $19 in the description | 22:55, 59:07; description |",
)
p.line_after(
    "- **After the order.**",
    f"""
The founder's own account of the business comes from a video of September 2024. It is tier 4 and gives no revenue figure.

- **How it began.** A free chat room that he put behind a paywall in 2014, which he calls "the beginning of a business" ({CS}, 10:58–12:30).
- **Advertising against memberships.** He says YouTube advertising pays him little, because his subject is too narrow, and that affiliate links did not cover his costs. So he "had to create" a membership platform ({CS}, 14:35–15:39).
- **Where the fees went.** Into a development team and the company's own software, he says ({CS}, 21:23–21:53).
- **What he leaves out.** What members pay in total, what the company earns, and the case of 2022.

**Revenue beside trading profit.** This is the page's own reading, set side by side as the owner chose. The regulator alleged "tens of millions of dollars in revenue" for the company from January 2018 to March 2021 ({FC}, para. 25). Cameron says his own trading profit passed $1 million in 2019, a little over three years after he opened the account in January 2017 ({CS}, 25:03–25:33). Taken together, the two statements say that selling courses brought in far more than his trading made up to 2019. Three caveats:

- Revenue is not profit. The same complaint has more than $12.8 million going to advertising alone ({FC}, para. 28).
- The revenue figure is an allegation, and the profit figure is his own and unverified.
- The periods overlap only in part. He states $5 million of trading profit for 2020 and nearly $5 million for 2021 ({CS}, 31:50, 32:53–33:26). All of 2020 and the first quarter of 2021 lie inside the revenue period. The comparison says nothing about which earned more from 2020 on.""",
)
p.sub(
    "- **The course seller's figures** come from a regulator's complaint and are allegations ([[ftc-v-warrior-trading-2022|FTC complaint 2022]], paras. 25, 28 and 72–73).",
    f"- **The course seller's figures** come from a regulator's complaint and are allegations ([[ftc-v-warrior-trading-2022|FTC complaint 2022]], paras. 25, 28 and 72–73). The founder's own account of the business is tier 4 and puts no figure on it ({CS}, 14:35–15:39).",
)
p.save()

# ---------------------------------------------------------------- red flags
p = Page("concepts/finance-video-red-flags.md")
p.line_after(
    "| [[trading-channel-day-trading-strategy\\|Trading Channel 2021]] | \"The Only Day Trading Strategy",
    f"| {CST} | \"If I'm REALLY a Profitable Day Trader...Why do I Make YouTube Videos?\" | He says why he uploads, and that advertising pays him little (14:35). What the courses and memberships earn, which the question implies, is not said |",
)
p.line_after(
    "- Advertisements and videos that lead to a free two-hour webinar",
    f"- A two-week trial of the seller's broadcast, software and course chapters, offered in the middle and at the end of a video about why he makes videos, and placed first in its description at $19 ({CS}, 22:55, 59:07).",
)
p.line_after(
    "- The seller's results shown and the buyers' unknown.",
    f"""- Seven years of a seller's own profits recited year by year and called "audited". The captions name no auditor, and the statements are shown only on screen ({CS}, 23:59–24:31, 30:49–31:20). Nothing is said about buyers' results.
- A winning streak offered as the result of a rule: more than 40 winning days in a row, with no figure for what the days made ({CS}, 37:41).""",
)
p.sub(
    "All from the regulator's complaint against Warrior Trading, and so allegation. See [[ross-cameron]].",
    "From the regulator's complaint against Warrior Trading, and so allegation, unless marked. See [[ross-cameron]].",
)
p.line_after(
    "- **In the same breath.**",
    f"- **Still in the same breath in 2024.** Two years after the order, the founder's own video has \"in less than 45 days I turned $583 into 100 Grand my results are not typical\", and then \"it is real it is audited\" ({CS}, 24:31). This is from the recording, not from the complaint.",
)
p.line_after(
    "- **The seller's account.**",
    f"- **The small print in 2024.** The video's description says the company does not track customers' results and has \"no reason to believe our customers perform better or worse than traders as a whole\". It also says most traders lose money ({CS}, description).",
)
p.sub(
    "From the same complaint.\n",
    "From the same complaint, unless marked.\n",
)
p.line_after(
    "- **The small-account challenge.**",
    f"- **The challenge, in the seller's telling.** He says he ran it to answer viewers who said his method would not work with $2,000, and that he funded it at an offshore broker with six times leverage ({CS}, 18:14–18:46, 19:48).",
)
p.line_after(
    "- A $60 dividend growing 6% a year",
    f"""- "Over the next 10 trades statistically I'll be able to finish the day green", argued from an accuracy of 60% to 70% alone. A day's result also depends on the size of wins and losses, and on his own figures his losing days have losses more than twice the wins ({CS}, 36:35–37:06, 48:48). See [[position-sizing]].
- "$583 into 100 Grand" in "less than 45 days", beside monthly figures of $16,000, $60,000 and $28,000 that pass $100,000 only in the third month. It fits only as trading days ({CS}, 23:59–24:31).""",
)
p.save()

# ---------------------------------------------------------------- investor-behaviour
p = Page("concepts/investor-behaviour.md")
p.before(
    "## Criticisms and limits\n",
    f"""### Chasing a loss within a day

One day trader's account of himself, at tier 4. Ross Cameron says that when he is behind on the day "I start to get desperate", looks for anything that will bring him back to even, and ties his sense of his own worth to whether the day ends up or down ({CS}, 36:03). On his figures the damage is in the size of the losses: on losing days his average loss is $2,600, against $900 on winning days ({CS}, 36:35–37:06). His remedy is a rule about size, on [[position-sizing]].

The figures are read from his own screen and cannot be checked, and he sells courses on the trading he describes. See [[ross-cameron]].

""",
)
p.line_after(
    "- [[leverage]]: borrowing after prices have risen, and forced sales.",
    "- [[position-sizing]]: a rule one day trader adopted against chasing losses.",
)
p.save()

# ---------------------------------------------------------------- leverage
p = Page("concepts/leverage.md")
p.line_after(
    "| A private equity fund |",
    f"| A small day-trading account | An offshore broker \"that was not enforcing the PDT rules\" offered six times leverage, so that under $600 gave about $3,500 of buying power | His own result, as he states it. No losing case | {CST}, 19:48 |",
)
p.line_after(
    "- Tilbury says he never uses margin",
    f"- Cameron presents the six times leverage as what made his small-account challenge possible, and does not say what a fall would have done to it. With the whole buying power in use, a fall of about one sixth in the shares held uses up the account (the wiki's arithmetic). A US regulator's complaint says day traders often trade on borrowed money, which raises both gains and losses ({FC}, para. 16). See [[day-trading]] and [[ross-cameron]].",
)
p.sub(
    "- **Tier.** Apart from the Buffett lecture (tier 2) and one remark by Grantham (tier 3), every statement is from a tier 4 source.",
    "- **Tier.** Apart from the Buffett lecture (tier 2), one remark by Grantham (tier 3) and one sentence from a regulator's complaint (tier 1, as allegation), every statement is from a tier 4 source.",
)
p.sub(
    "Hormozi 2026 and Wealth Rebuilds 2023 as comparison.",
    "Hormozi 2026, Wealth Rebuilds 2023 and Cameron Sep 2024 as comparison.",
)
p.sub(
    "- The sources that speak of borrowing to buy shares say they do not do it:",
    "- The investors who speak of borrowing to buy shares say they do not do it:",
)
p.sub(
    "- The sources that present leverage favourably are talking about property or private equity. Of these, only Crosshill puts the loss beside the gain.",
    "- The sources that present leverage favourably are talking about property, private equity or, in one case, day trading. Of these, only Crosshill puts the loss beside the gain.\n- The one source that describes using borrowed money on shares is a day trader who sells courses. He reports the gain and no losing case.",
)
p.sub(
    "- [[warren-buffett]], [[mark-tilbury]].",
    "- [[day-trading]]: borrowed money in small accounts, and a US rule on them.\n- [[warren-buffett]], [[mark-tilbury]], [[ross-cameron]].",
)
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.sub(
    "| [[cameron-why-i-make-youtube-videos]] | 1:00 | His own account of the conflict of interest |",
    "| [[cameron-why-i-make-youtube-videos]] | 1:00 | His own account of the conflict of interest. Read on 2026-12-08: he says advertising pays little and memberships fund the company, and gives no figure for what they earn |",
)
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[cameron-why-i-make-youtube-videos]]: Ross Cameron on why he makes videos, 2024.", None)
p.line_after(
    "- [[warrior-trading-ftc-settlement-statement]]:",
    "- [[cameron-why-i-make-youtube-videos]]: Ross Cameron on how a trading journal became a company that sells memberships, his own profits year by year as he states them, and a sizing rule of 2024. September 2024. No record in the captions, and it ends in a pitch for a paid trial.",
)
p.sub(
    "what the order bars and what the company told its customers. Four videos queued.",
    "what the order bars and what the company told its customers. His own account of the business and his results, from a 2024 video. Three videos queued.",
)
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub(
    "The wiki rests on 33 sources: one chairman's letter, 24 YouTube videos,",
    "The wiki rests on 34 sources: one chairman's letter, 25 YouTube videos,",
)
p.sub("Another 9 videos are captured and queued.", "Another 8 videos are captured and queued.")
p.sub("| 4, unverified or promotional | 19 |", "| 4, unverified or promotional | 20 |")
p.sub(
    "See [[ross-cameron]] and [[day-trading]]. Also one creator's tutorial",
    "See [[ross-cameron]] and [[day-trading]]. The seller's own video of 2024 tells how a trading journal became a business that sells memberships, gives his profits year by year as he states them, and describes a rule for starting each day at small size, which is kept on [[position-sizing]] as untested. Also one creator's tutorial",
)
p.sub(
    "Two sellers of trading courses say for want of a strategy.",
    "Two sellers of trading courses say for want of a strategy, and one of them adds want of discipline.",
)
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append(
    """
## [2026-12-08] ingest | If I'm REALLY a Profitable Day Trader...Why do I Make YouTube Videos? (Ross Cameron)

- Source: [[cameron-why-i-make-youtube-videos]], a 60-minute video of 11 September 2024. Tier 4, as the owner confirmed after a takeaways note. Every result in it is the seller's own.
- Extended: [[ross-cameron]] (his account of how the business began and what pays, his results as he states them, what the video shows against the order of 2022), [[day-trading]], [[position-sizing]], [[investment-industry-incentives]], [[finance-video-red-flags]], [[investor-behaviour]], [[leverage]], [[source-suggestions-2026-12]], [[index]], [[overview]].
- His sizing rule of 2024 is on [[position-sizing]] as one trader's untested rule, with no strategy page, as the owner chose.
- On [[investment-industry-incentives]] the regulator's alleged course revenue stands beside his stated trading profit, as the owner chose. It is labelled as the page's own reading, with three caveats: revenue is not profit, both figures are unverified, and the periods overlap only in part.
- Contradiction marked on [[ross-cameron]]: the first million took "almost two years" in a webinar of December 2020 and "a little over 3 years" in this video. Both are his own statements and neither is stronger. On [[day-trading]] the conflict over why day traders lose gained his second reason, lack of discipline.
- Found on filing and not in the note: the description's sentence that customers perform no "better or worse than traders as a whole", read beside its statement that most traders lose; the synthesis on [[leverage]] had to change, because he is the first source there who describes borrowing to buy shares.
- Eight videos remain queued, three of them Cameron's.""",
)
p.save()

for page in DONE:
    page.path.write_text(page.text, encoding="utf-8")
print("written:", ", ".join(pg.path.name for pg in DONE))
