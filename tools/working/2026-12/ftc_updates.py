"""Apply FTC v. Warrior Trading and the company's letter to the wiki. Writes only if every anchor matches."""
from pathlib import Path

ROOT = Path("/home/user/investment-wiki/wiki")
FC = "[[ftc-v-warrior-trading-2022|FTC complaint 2022]]"
FO = "[[ftc-v-warrior-trading-2022|FTC order 2022]]"
WT = "[[warrior-trading-ftc-settlement-statement|Warrior Trading 2022]]"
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
p.sub(
    "It holds one practitioner's judgment and several unsupported remarks, and no measurement.",
    "It holds one practitioner's judgment, several unsupported remarks and a US regulator's case against a seller of day-trading courses. The case supplies the page's first figures, and they are allegations.",
)
p.before(
    "\n## Evidence\n",
    f"""
### A regulator's case against a course seller

In April 2022 the US Federal Trade Commission (FTC) sued Warrior Trading and its founder Ross Cameron over how they sold day-trading courses, and settled with them in an agreed order. Everything below that comes from the complaint is allegation. It was never tested in court, and the defendants neither admitted nor denied it ({FO}, order finding 3). See [[ross-cameron]].

- **The regulator's own view of day trading.** It "is neither illegal nor unethical" and "is highly risky". Day traders "typically suffer severe financial losses in their first months", and many never become profitable. No source is given ({FC}, paras. 17–18).
- **Two US bodies, as the complaint quotes them.** The Securities and Exchange Commission: most individual investors lack "the wealth, the time, or the temperament" for it. FINRA, which oversees US brokers: it "generally is not appropriate for someone of limited resources and limited investment or trading experience and low risk tolerance" ({FC}, paras. 19–20).
- **A course's customers in a simulator.** The company recorded how its customers did in the practice simulator it sold. From November 2020 to March 2021, "74% of the accounts lost money, and only 10% earned more than $90" ({FC}, para. 82). No money was at stake, and the complaint says simulator data may not match real results.
- **The same company's customers at brokers.** For customers identified by brokers the company worked with, and "certain trades" from May 2018 to May 2021, "the vast majority of customers made no money or lost money" ({FC}, paras. 84–85). No figure is given.
- **The seller did not know.** The company said it did not track its students' results and that doing so "would present a practical impossibility" ({FC}, paras. 78–80).
- **The seller's own diagnosis.** Cameron told people who had just signed up that most day traders lose money "not because trading is hard" but "because they don't have a proven strategy to trade" ({FC}, para. 54). It is the diagnosis Hart gives above.
- **Research the seller cited.** The company's disclaimer summarised three studies of day traders: fewer than 3% predictably profitable in Taiwan from 1992 to 2006, and 50% and 35% of accounts profitable in two US samples around 2000 ({FC}, para. 53). These are the company's summaries, quoted by the regulator. None of the studies has been read for the wiki.
- **What the seller may no longer claim.** The order bars it from claiming that a customer can become consistently profitable through simulator practice or without significant capital, or can make money without spending significant time trading ({FO}, order sec. II.A).
- **The company's account.** It told its customers that the settlement was about disclaimers, and that day trading "is risky, and it is not a way to 'get rich quick'" ({WT}, paras. 3 and 7).

### Small accounts and a US rule

All from the same complaint. These are US rules for stock accounts.

- FINRA's "Pattern Day Trading Rule" makes US brokers limit a customer's day trades unless the account holds at least $25,000 ({FC}, para. 22).
- The risk statement FINRA requires brokers to give says "certain evidence indicates that an investment of less than $50,000 will significantly impair the ability of a day trader to make a profit" ({FC}, para. 21). The evidence is not named.
- Day traders often trade on borrowed money, which raises both gains and losses ({FC}, para. 16). See [[leverage]].
- The FTC alleged that the company advertised starting with as little as $500, and taught customers to "get around" the rule by opening several small accounts or by using foreign brokers that do not follow it ({FC}, paras. 14 and 48–49).
""",
)
p.replace_line(
    "None. Grimes appeals to statistics",
    "Thin. Grimes appeals to statistics without naming them, and the creators give no source. The FTC's complaint adds two findings about one company's customers. The simulator figure is specific and comes from the company's own records, and it measures practice trades. The broker finding concerns real money and comes with no numbers. Both are allegations in a case that was settled without a ruling. Their limits are listed on [[ftc-v-warrior-trading-2022]].\n\nWhat the sources share is a direction: nobody in the wiki says day trading pays for most people who try it. That now includes a regulator and, in its own small print, the company that sold the courses. Agreement between unsupported statements proves nothing by itself. The measurement would be in the three studies that small print names, which are not yet read. See [[technical-analysis]] for the same gap.",
)
p.replace_line(
    "- **Nothing on Switzerland.**",
    "- **Nothing on Switzerland.** How a Swiss resident's frequent trading is taxed, and whether it can count as a business, is not covered by any source. It is listed as a gap in [[source-suggestions-2026-12]]. The $25,000 rule above is a US rule, and no source says whether anything like it applies to a Swiss resident's account.",
)
p.replace_line(
    "- **The queued sources are from the other side.**",
    "- **The queued sources are from the other side.** Four queued videos come from Ross Cameron, whose company the FTC's case concerns. See [[ross-cameron]].\n- **The regulator's figures are allegations about one seller.** They describe customers of one company, in the US, up to 2021, and were never tested in court. They say nothing about day traders who did not buy that course.",
)
p.after(
    "Neither cites data.",
    f"""
>
> Cameron gives Hart's diagnosis in nearly the same words: traders lose "not because trading is hard" but for want of "a proven strategy" ({FC}, para. 54). The FTC's allegations run against it. Customers who had bought his strategy and practised it in a simulator mostly lost there as well ({FC}, para. 82). That supports Grimes's side as far as it goes: it is one company's customers, and an allegation the company settled without admitting.""",
)
p.replace_line(
    "- Studies of retail day traders' results",
    "- Studies of retail day traders' results from brokerage or exchange records. Three are named in the disclaimer the FTC quotes: Barber, Lee, Liu and Odean (2014), Garvey and Murphy (2005), and Jordan and Diltz (2003). They would be tier 2 and are listed in [[source-suggestions-2026-12]].\n- The SEC and FINRA documents the complaint quotes, read at first hand.\n- Whether a rule like the US minimum of $25,000 for frequent day trading applies to a Swiss resident, for example at [[interactive-brokers]].",
)
p.append("- [[ross-cameron]]: a seller of day-trading courses, and the US regulator's case against his company.\n- [[leverage]]: trading on borrowed money.")
p.save()

# ------------------------------------------------------- finance-video-red-flags
p = Page("concepts/finance-video-red-flags.md")
p.after(
    "each item points to the place where it was seen.",
    " Since 2026-12-08 it also draws on a US regulator's complaint against one seller of day-trading courses, which quotes that seller's advertising at length. Items from the complaint are the regulator's allegations.",
)
p.line_after(
    "- A mentorship programme with weekly trade alerts",
    f"- Advertisements and videos that lead to a free two-hour webinar, which ends in an offer of programmes at $997 and $4,297 that renew automatically ({FC}, paras. 50, 55, 69, 72–73).",
)
p.line_after(
    '- "The only day trading strategy you will ever need" as a title',
    f"- \"I guarantee you that next week, the week after, the week after that, I'll be trading the one or two stocks each day that move up 20 to 30 percent\"; \"Learn To Trade With Certainty\"; a viewer told that \"you are one strategy away from living the life of your dreams\" ({FC}, paras. 32 and 54).",
)
p.line_after(
    "- A trade presented as live whose outcome appears after an edit",
    f"- The seller's results shown and the buyers' unknown. Advertising cited \"Verified Profits\" and the founder's broker statements, while the company's small print said \"We do not track the typical results of our current or past students\" ({FC}, paras. 32, 37 and 53). The regulator alleged that most of those students lost money ({FC}, paras. 82 and 85).",
)
p.before(
    "### The interviewer has a stake\n",
    f"""### A disclaimer that works as part of the pitch

All from the regulator's complaint against Warrior Trading, and so allegation. See [[ross-cameron]].

- **Out of sight.** The sign-up page for a free webinar carried its disclaimer at the bottom, and a visitor could register without scrolling to it ({FC}, para. 53).
- **In the same breath.** A video advertisement reports over $300,000 made in four days and then says the results "are not typical" ({FC}, para. 37). A webinar warns that most people lose money and moves straight on to "$583.15 into over 100,000 dollars in 45 days, results not typical" ({FC}, para. 60).
- **The contrast does the selling.** The FTC argues that telling viewers most day traders lose, while presenting the seller and his best students as "not typical", implies that the seller's strategy is what separates the two groups. On that reading the warning reinforces the claim ({FC}, para. 63).
- **A regulator's standard.** The order defines a "clear and conspicuous" disclosure as one that is "difficult to miss", that is "unavoidable" online, and that is not "contradicted or mitigated by" anything else in the communication ({FO}, order definition C). The order defines the term, and no section of it then requires a disclaimer.
- **The seller's account.** The company described the whole settlement to its customers as "regarding consumer disclaimers" ({WT}, para. 3). See the conflict note on [[ross-cameron]].

### Challenges, clubs and "verified" profits

From the same complaint.

- **The small-account challenge.** $583 grown "to over $1,000,000", and a later series in which $500 earned as an Uber driver became "$53k in 17 days" ({FC}, paras. 34 and 47). The regulator says the company promoted its strategies to people with limited resources ({FC}, para. 46).
- **The day's profit in the thumbnail.** The channel's library of live sessions showed a profit figure on its thumbnails ({FC}, para. 45).
- **A club of winners.** Students who sent broker statements showing $100,000 of profit received a badge. The founder said of the rest, "I'm sure there's people obviously who have lost money. We don't know the success of all of our students" ({FC}, para. 66). This page's reading: only those who volunteer are counted, and only winners have a reason to.
- **A broker tie-in.** Buyers were steered to brokers in a rebate programme, advertised as an "opportunity to earn back the money spent" on the courses ({FC}, para. 84).

""",
)
p.line_after(
    "- The sample is the 23 videos the owner happened to supply.",
    "- The items from the FTC's complaint are allegations about one company, which settled without admitting them. They show that the patterns exist and that a regulator acted on them, and no more.",
)
p.append("- [[ross-cameron]]: the seller in the FTC's case, and what the order now bars.")
p.save()

# ------------------------------------------------- investment-industry-incentives
p = Page("concepts/investment-industry-incentives.md")
p.before(
    "### Brokers paid per trade\n",
    f"""### A course seller, in a regulator's complaint

The US Federal Trade Commission's case of 2022 against Warrior Trading gives the wiki its only figures on a business that sells trading education. They are the regulator's allegations, settled without admission. See [[ross-cameron]].

- **Scale.** "Tens of millions of dollars in revenue" from January 2018 to March 2021, with more than $12.8 million spent on advertising in the same period ({FC}, paras. 25 and 28).
- **Recurring charges.** $997 for the first 30 days and then $197 a month charged automatically; $4,297 for 90 days, renewed automatically ({FC}, paras. 72–73).
- **A free event as the shop window.** Advertising leads to a free two-hour webinar that ends in the offer ({FC}, paras. 50, 55 and 69).
- **Paid whatever the customer earns.** The company said it did not track its students' results and could not ({FC}, paras. 78–80). This page's reading: its income came from enrolments and renewals, so nothing in the business depended on customers making money. Brandt describes the same structure for firms that charge traders to be tested, below.
- **Broker partners.** Customers were steered to brokers in a rebate programme. The company also negotiated lower commissions with foreign brokers for customers who wanted to avoid a US limit on day trading in small accounts ({FC}, paras. 49 and 84). The complaint does not say whether any broker paid the company.
- **After the order.** The company may make no earnings claim without written substantiation that a buyer can ask to see ({FO}, order sec. I).

""",
)
p.line_after(
    "- **The creator table** rests on",
    f"- **The course seller's figures** come from a regulator's complaint and are allegations ({FC}, paras. 25, 28 and 72–73).",
)
p.append("- [[ross-cameron]]: a course seller, and the US regulator's case against his company.")
p.save()

# ---------------------------------------------------------- backtesting-pitfalls
p = Page("concepts/backtesting-pitfalls.md")
p.before(
    "\n## Evidence\n",
    f"""
## Practice in a simulator is not a record

A US regulator's case against a seller of day-trading courses bears on paper trading. See [[ross-cameron]].

- The seller told prospects to trade in a simulator before using real money: in his words, "if you can't make money in a simulator, you've got no business trading with real money" ({FC}, para. 60).
- The regulator used the simulator's records against the seller, and still noted that simulator data "might not entirely represent customers' actual performance in the market" ({FC}, para. 82).
- The agreed order bars the seller from claiming that simulator practice gives a customer enough experience to be consistently profitable ({FO}, order sec. II.A).

This page's reading: the three points agree that a simulated result can show a method failing and cannot show it succeeding with real money. None of the documents says why the two differ. The wiki has no source yet on what separates simulated from live results, such as the prices orders are filled at, costs and the trader's own behaviour.
""",
)
p.after(
    "None has been adopted, and a stronger source than one interview should come first.",
    " `CLAUDE.md` also asks for a paper track record before live trading. The section on simulators above is a reason to treat that record as a condition for going live and not as proof that live trading will pay.",
)
p.line_after("- How to model costs and delisted companies in a test.", "- What separates paper or simulator results from live ones.")
p.append("- [[ross-cameron]]: the course seller whose simulator records a regulator cited.")
p.save()

# -------------------------------------------------------------- suggestions page
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line(
    "**A caution on Warrior Trading.**",
    "**Warrior Trading: now read.** The US Federal Trade Commission's complaint and order of 2022 against Warrior Trading and Ross Cameron were ingested on 2026-12-08 as [[ftc-v-warrior-trading-2022]], with the company's own letter about the settlement as [[warrior-trading-ftc-settlement-statement]]. See [[ross-cameron]]. Two pointers from web searches on 2026-12-08 remain unread and are not wiki facts. Other pages of the company's website name an accounting firm, SingerLewak, as having reviewed Cameron's results, and give totals that differ from page to page. The FTC also published a consumer alert and a business-guidance post about the case in April 2022.",
)
p.replace_line(
    "| FTC v. Warrior Trading: complaint and order (2022).",
    "| FTC v. Warrior Trading: complaint and order (2022). Read 2026-12-08: [[ftc-v-warrior-trading-2022]] | 1 | How trading courses are sold. See [[finance-video-red-flags]] and [[ross-cameron]] |\n"
    "| Barber, Lee, Liu and Odean, \"Do Day Traders Rationally Learn About Their Ability?\" (2014); Garvey and Murphy, \"The Profitability of Active Stock Traders\" (2005); Jordan and Diltz, \"The Profitability of Day Traders\" (2003). Added 2026-12-08 | 2 | [[day-trading]]: the three studies of day traders' results that Warrior Trading's own disclaimer cites, as quoted in the FTC's complaint |\n"
    "| SEC, \"Day Trading: Your Dollars at Risk\" (2005); FINRA's day-trading risk disclosure statement (Rule 2270) and its pattern day trading rule. Added 2026-12-08 | 1 | [[day-trading]]: the regulators' statements the FTC's complaint quotes, at first hand |",
)
p.save()

# ------------------------------------------------------------------------ index
p = Page("index.md")
p.before(
    "### Tier 2\n",
    "### Tier 1\n\n- [[ftc-v-warrior-trading-2022]]: The US Federal Trade Commission's complaint against Warrior Trading and Ross Cameron and the agreed order that settled it, 2022. The complaint is allegation. The order's terms, the $3 million payment and the refunds are of record.\n\n",
)
p.line_after(
    "- [[trading-channel-day-trading-strategy]]:",
    "- [[warrior-trading-ftc-settlement-statement]]: Warrior Trading's letter to its customers about that settlement, April 2022. It says the case was about disclaimers and does not mention the payment. Kept as the defendants' side.",
)
p.replace_line("- [[ftc-v-warrior-trading-2022]]: The US Federal Trade Commission's complaint against Warrior Trading and Ross Cameron and the order that settled it, 2022.", None)
p.line_after(
    "- [[peter-brandt]]:",
    "- [[ross-cameron]]: Day trader and founder of Warrior Trading, which sells day-trading courses. The US regulator's case of 2022 against them, what the order bars and what the company told its customers. Four videos queued.",
)
p.save()

# --------------------------------------------------------------------- overview
p = Page("overview.md")
p.sub(
    "The wiki rests on 31 sources: one chairman's letter, 24 YouTube videos and six blog articles. Another 9 videos and one court filing are captured and queued.",
    "The wiki rests on 33 sources: one chairman's letter, 24 YouTube videos, six blog articles, one set of court filings and one company statement. Another 9 videos are captured and queued.",
)
p.sub(
    "| 1, primary records | 0 | |",
    "| 1, primary records | 1 | A US regulator's complaint and agreed court order against a seller of day-trading courses. The complaint is allegation; the order and the refunds are of record |",
)
p.sub(
    "| 4, unverified or promotional | 18 | Creator videos |",
    "| 4, unverified or promotional | 19 | Creator videos, and the course seller's own letter about that case |",
)
p.sub(
    "Also one creator's tutorial on a trading agent driven by a language model.",
    "A US regulator's case of 2022 against a seller of day-trading courses is the wiki's first primary record. It alleges that most of the seller's customers lost money, in a practice simulator and at their brokers, and the agreed order bars earnings claims that lack written substantiation. See [[ross-cameron]] and [[day-trading]]. Also one creator's tutorial on a trading agent driven by a language model.",
)
p.line_after(
    "- **Rules or judgment?**",
    "- **Why do day traders lose?** Two sellers of trading courses say for want of a strategy. A chart trader says day trading is the hardest kind in itself. A regulator alleges that one of those sellers' customers mostly lost even in practice trading. See [[day-trading]].",
)
p.sub(
    "- **Evidence.** No primary data, no research papers, no books.",
    "- **Evidence.** One primary record, a court case about how trading courses were sold. No market data, no research papers, no books.",
)
p.save()

# ------------------------------------------------------------- ross-cameron fix
p = Page("entities/ross-cameron.md")
p.sub(
    "- **His students' results.** \"We don't know what the typical result is for our students because we don't have access to their brokerage accounts\"",
    "- **His students' results.** In his words, \"we don't know what the typical result is for our students because we don't have access to their brokerage accounts\"",
)
p.sub(
    "A result he states in the two later videos is an earnings claim under the order, which requires him to hold written substantiation for it. Whether a video shows any is something to record when it is read.",
    "The order defines an earnings claim widely and requires written substantiation for any made while promoting a product ([[ftc-v-warrior-trading-2022|FTC order 2022]], order definition F and sec. I). This page's reading, which is not a legal opinion: a result he states in the two later videos would fall under it. Whether a video shows any substantiation is something to record when it is read.",
)
p.save()

for page in DONE:
    page.path.write_text(page.text, encoding="utf-8")
    print("updated", page.path.name)
