"""Topic-page updates for the ingest of interactive-brokers-website-2026-12.

Every page is changed in memory first. Nothing is written unless every
anchor matched exactly once.
"""
import re
from pathlib import Path

ROOT = Path("/home/user/investment-wiki/wiki")
TODAY = "2026-12-09"
DONE = []

C = "[[interactive-brokers-website-2026-12|IBKR website 2026]]"
CT = "[[interactive-brokers-website-2026-12\\|IBKR website 2026]]"
L2 = "[[cameron-level-2-market-data|Cameron Dec 2016]]"
IB = "[[interactive-brokers|Interactive Brokers]]"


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


# ---------------------------------------------------------------- order-types
p = Page("concepts/order-types.md")
p.sub(
    "All are tier 4, and none says what an order costs.",
    "All are tier 4, and none says what an order costs. One section gives the planned broker's own definitions, which are tier 1 for that broker's orders and nothing wider.",
)
p.replace_line(
    "A stop order is an instruction to sell if the price falls to a set level, and a trailing stop moves",
    f"A stop order is an instruction to send a market order once the price reaches a set level. One broker defines it as \"an instruction to submit a buy or sell market order if and when the user-specified stop trigger price is attained or penetrated\" ({C}, para. 2841). With a trailing stop on a sale, \"as the market price rises, the stop price rises by the trail amount, but if the stock price falls, the stop loss price doesn't change\" ({C}, para. 2878). What that broker says these orders do and do not promise is in a section below.",
)
p.before(
    "## Evidence\n\nThere is none beyond demonstration.",
    f"""### One broker's own definitions

{IB}, the broker planned for the trader, publishes a catalogue of its order types. Nine sections of it were read. This is the firm's description of its own orders as of 9 December 2026. How its practice simulator treats the same orders is on [[paper-trading]].

- **Market.** "A Market order is an order to buy or sell at the market bid or offer price." It "provides no price protection and may fill at a price far lower/higher than the current displayed bid/ask" ({C}, para. 2811).
- **Limit.** "An order to buy or sell at a specified price or better." It "does not guarantee a fill" ({C}, para. 2826).
- **Stop.** Once triggered it is a market order. It "is not guaranteed a specific execution price and may execute significantly away from its stop price" ({C}, para. 2841).
- **Stop-limit.** At the trigger it becomes a limit order. That removes the price risk "but exposes the investor to the risk that the order may never fill even if the stop price is reached" ({C}, para. 2860).
- **Trailing stop.** When the trailing level is hit, "a market order is submitted" ({C}, para. 2878).
- **Bracket.** "A BUY order is bracketed by a high-side sell limit order and a low-side sell stop order", each for the same quantity as the entry ({C}, paras. 2910–2911).
- **Where a stop waits.** "Interactive Brokers may simulate certain order types on its books and submit the order to the exchange when it becomes marketable" ({C}, para. 2842). Which exchanges take a stop as their own order type is listed on a page per exchange, not captured.
- **What triggers it.** For stops the broker simulates, the default trigger method "can differ depending on the type of product" ({C}, para. 2843). The method is in a user guide that was not captured.
- **Outside regular hours** an order works only if the customer enables that, per order or as a default ({C}, para. 3021).
- **Changing an order** counts as cancelling it and placing a new one, so a minimum commission can apply a second time ({C}, para. 588).
- **Fractional shares** are offered. In US shares the commission on one is the greater of 1% of the trade value or USD 0.01 ({C}, paras. 281 and 578).

This page's reading. The broker's definitions agree with the day trader's account above on the main point: a stop promises a trigger and not a price. They add a choice the creator sources never mention. A stop-limit caps the price and may not fill at all, which is the trade-off behind the buy orders that never filled in Cameron's automated system. The bracket is the arrangement Brandt describes, a stop and a target tied to the entry. None of this is measured: the broker says what its orders are, not how they have performed.

""",
)
p.replace_line(
    "There is none beyond demonstration.",
    "There is none beyond demonstration and definition. Four videos show orders being placed in a retail app, and they are listed under \"In practice\". One broker's own definitions are in the section above. No source measures what an order type costs or saves, and no source cites a study or an exchange's rules.",
)
p.line_after(
    "- **Costs.** No commission in money terms.",
    "- **Costs at the planned broker.** Its published commissions and currency charges are on [[interactive-brokers]]. No source compares brokers' costs.",
)
p.sub(
    "No source measures it, and none mentions the charge for converting currency.",
    "No source measures it. One broker states its charge for converting currency; see [[interactive-brokers]].",
)
p.sub(
    "How the owner's broker routes an order, and how a fractional share is held, is not covered.",
    "What the planned broker says about its own routing is there too. How a fractional share is held is not covered.",
)
p.sub(
    "One day trader describes halts and slippage above. The exchanges' own rules on halts have not been read.",
    "One day trader describes halts and slippage above, and the planned broker says only that a stop has no guaranteed price. Its default trigger method and the exchanges' own rules on halts have not been read.",
)
p.sub(
    "Brandt's stop goes live when his entry fills. No source shows how the owner's broker handles such an order.",
    "Brandt's stop goes live when his entry fills. The planned broker defines a bracket order for this; see above. What happens to the attached orders when the entry fills only in part has not been read.",
)
p.append("- [[paper-trading]]: how one broker's simulator treats stops and fills.\n- [[interactive-brokers]]: the broker whose definitions are quoted.")
p.save()

# ---------------------------------------------------------------- order-book
p = Page("concepts/order-book.md")
p.sub(
    "Everything on this page comes from one source: Ross Cameron, a day trader who sells courses, in a video of 2016 and in his book of 2024. Both are tier 4 and cite no rule, exchange document or study.",
    "Nearly everything on this page comes from one source: Ross Cameron, a day trader who sells courses, in a video of 2016 and in his book of 2024. Both are tier 4 and cite no rule, exchange document or study. One section adds what the planned broker says about its own routing and data, which is tier 1 for that broker's terms and nothing wider.",
)
p.line_after(
    "- Level 1 data is the bid and the ask alone.",
    f"- One broker's definitions agree. Level 1 is \"the top of the order book, showing only the best available prices for buyers and sellers\", and level 2 shows \"the full depth of the order book\" ({C}, paras. 1965–1966).",
)
p.line_after(
    "- A dark pool is a venue whose orders are not displayed.",
    f"- One broker says its own routing does check them: it \"includes eight dark pools in its SmartRouting logic\" ({C}, para. 2758). That is a firm's statement about itself, ten years after his.",
)
p.before(
    "## Evidence\n\nNone. The mechanics are one seller's description from memory",
    f"""### The planned broker's routing and data, in its own words

{IB} describes its own routing and prices its own data. All of it is the firm's statement as of 9 December 2026: tier 1 for its terms, and a claim where it praises itself.

Routing:

- **The promise.** Its routing "continuously evaluates fast changing market conditions and dynamically re-routes all or parts of your order seeking to achieve optimal execution and maximize your rebate" ({C}, para. 2755).
- **Fees count in the choice.** When several exchanges show the same best price, it "takes into account transaction costs along with the fee or rebate for taking/adding liquidity" ({C}, para. 2759).
- **A warning in the footnotes.** It "may route the order to an exchange with a better quoted price but with substantially higher fees", in particular for shares under USD 2.50 ({C}, para. 584).
- **What the customer is charged for a venue.** On the plan that bills venue fees separately, the firm may charge more than the venue charged it, and rebates passed on "may be less than the rebates" it receives ({C}, para. 585).
- **Naming the venue** costs more when orders are sent by program: only the all-in plan can be used, and cancelling or changing an order costs USD 0.01 ({C}, paras. 586 and 1558).
- **Its own execution figure,** a cost of 0.023% across 29.79 million orders, is a promotional claim worked out by its own method ({C}, para. 2752).
- **No written policy was read for shares.** The UK company's order execution policy "does not cover trading in any product carried in accounts held at IBKR UK's U.S. affiliate Interactive Brokers LLC", which is where shares and funds are held ({C}, para. 2768). See [[interactive-brokers]].

Data:

- **Free.** Real-time US quotes from two venues, which the firm labels "Non-consolidated". They do "not show the NBBO", the best bid and offer across all exchanges ({C}, paras. 1916 and 1920).
- **Depth is paid for, exchange by exchange.** Per month for a non-professional: USD 16.50 for NASDAQ's full depth, USD 11.00 and USD 25.00 for two NYSE depth feeds, CHF 9.00 for SIX Swiss Exchange level 2 ({C}, paras. 2099, 2113, 2116 and 2205).
- **Limits.** 100 lines of real-time data at once. Depth for one symbol per 100 lines, with a minimum of three symbols and a maximum of 60 ({C}, paras. 1923 and 1930).
- **In its practice simulator** fills come "from the top of the book", with no access to depth ({C}, para. 3207). See [[paper-trading]].

> [!warning] Conflict
> Cameron says a broker's automatic routing may send orders where the broker has "an arranged discount rate", which "may be good for the broker but it may not be good for you" ({L2}, 18:14–18:45). Interactive Brokers says its routing seeks "optimal execution" and to "maximize your rebate" ({C}, para. 2755).
>
> They are not about the same firm or the same year. Cameron names no broker for the claim and speaks in 2016. On what Interactive Brokers says it does, its own pages are the stronger source: tier 1 against tier 4. They are also a firm describing itself, and nothing independent measures the result. Its footnotes concede part of Cameron's general point. The firm can pay a venue less, or receive more rebate, than it passes on to the customer ({C}, para. 585). So it has money at stake in where an order goes. Whether that changes the price a customer gets is shown by neither source.

""",
)
p.sub(
    "## Evidence\n\nNone. The mechanics are one seller's description from memory",
    "## Evidence\n\nNone that is independent. The mechanics are one seller's description from memory",
)
p.after(
    "No source in the wiki measures a spread, a routing outcome or the predictive value of anything in the order book.",
    " One broker publishes a figure for its own execution cost, by its own method. It is recorded above as a claim.",
)
p.replace_line(
    "- **Costs are named and not given.**",
    "- **Costs are named and not given.** Cameron gives no figure for route fees, for the data or for the platform. One broker's data prices are in the section above.",
)
p.replace_line(
    "- For the planned trader the open questions are which data the broker supplies",
    "- For the planned trader the broker's own pages now say which data it supplies, what it costs and how it says it routes. Still open: what its routing achieves in measured terms, and where past depth data for a test would come from. See [[interactive-brokers]].",
)
p.replace_line(
    "- **The owner's broker.**",
    "- **The owner's broker.** Its website pages on data, routing and fees are read. Not read: its contract, the routing reports it files with regulators, and its user guide. Nothing independent measures its execution.",
)
p.append("- [[paper-trading]]: a simulator that fills from the top of the book.")
p.save()

# ---------------------------------------------------------------- leverage
p = Page("concepts/leverage.md")
p.line_after(
    "| US margin for day trading |",
    f"| Margin at one broker, in its own terms | \"We usually do not issue margin calls.\" \"We generally sell assets without prior notice\", and the customer has no say in \"what gets sold, when, or in what order\". Loans on the first band cost the benchmark plus 1.5%: USD 5.390%, CHF 1.500% | The firm's own statement, as of 9 December 2026 | {CT}, paras. 86, 88, 2375 and 2394 |",
)
p.before(
    "## Evidence\n",
    f"""> [!warning] Conflict
> Tilbury describes a margin call as a limited time to repay, after which the broker may sell ([[tilbury-next-recession|Tilbury 2024]], 04:40–05:42). Interactive Brokers says of itself: "We usually do not issue margin calls", and "We generally sell assets without prior notice" ({C}, paras. 86 and 88).
>
> For an account at this broker its own statement is the stronger source: tier 1 for its own practice, against a tier 4 description of platforms in general. Tilbury names no broker, so he is not shown wrong about others. Both agree on the outcome he warns of, a sale forced at a bad moment. At this broker it can come with no warning. See [[interactive-brokers]].

""",
)
p.sub(
    "one sentence from a regulator's complaint (tier 1, as allegation), every statement",
    "one sentence from a regulator's complaint (tier 1, as allegation) and one broker's own margin terms (tier 1 for those terms), every statement",
)
p.sub(
    "and Cameron book 2024 as comparison.",
    "and Cameron book 2024 as comparison, and IBKR website 2026 for one broker's terms.",
)
p.line_after(
    "- The investors who speak of borrowing to buy shares say they do not do it",
    "- At the broker planned for the trader, by its own statement, a fall can force a sale with no call and no notice. That is the reason the clip and Tilbury give for not borrowing, in its strictest form.",
)
p.replace_line(
    "- Margin terms at the broker the trader part of this repo is planned around.",
    "- The planned broker's margin requirements by product, and its rules for day trading on margin. Its practice on forced sales and its loan rates are read; see [[interactive-brokers]].",
)
p.save()

# ---------------------------------------------------------------- backtesting-pitfalls
p = Page("concepts/backtesting-pitfalls.md")
p.line_after(
    "- In January 2021, explaining his largest loss, he names a difference himself:",
    f"- A broker's own description of its simulator gives a mechanism for that. \"Fills are simulated from the top of the book; no deep book access\", and stops \"are always simulated in paper trading\" ({C}, paras. 3207 and 3209). The broker is Interactive Brokers. Its full list of differences is on [[paper-trading]].",
)
p.sub(
    "That is one seller's account. The wiki has no measured source on the gap.",
    "That is one seller's account. A broker's own list of how its simulator differs supports the point about size, and is tier 1 for that simulator. The wiki still has no measured source on the gap. See [[paper-trading]].",
)
p.sub(
    "a condition for going live and not as proof that live trading will pay.",
    "a condition for going live and not as proof that live trading will pay. What a paper record at the planned broker can and cannot show is on [[paper-trading]].",
)
p.replace_line(
    "- What separates paper or simulator results from live ones.",
    "- A measured comparison of paper and live results. One broker's list of differences is on [[paper-trading]].",
)
p.append("- [[paper-trading]]: one broker's simulator and where it departs from the market.")
p.save()

# ---------------------------------------------------------------- llm-trading-agents
p = Page("concepts/llm-trading-agents.md")
p.before(
    "What he reports going wrong during setup is useful as a checklist",
    f"""What the planned broker's own pages say about trading by program, as of 9 December 2026. They are the firm's statements. The full list is on [[interactive-brokers]].

- **Orders are off by default.** On the desktop interface, "the setting 'Read-Only' is enabled by default and will block all API orders" ({C}, para. 3358).
- **Paper and live are kept apart.** Different default ports on the desktop interface, and a separate paper username on the web interface ({C}, paras. 3359 and 3280). The broker recommends testing "all programs in a paper environment before moving to production trading" ({C}, para. 3353).
- **A program of the broker's has to be installed** for the desktop interface: Trader Workstation or IB Gateway ({C}, para. 3344).
- **Request limits.** Ten a second per username on the web interface. An address that goes over "may be put in a penalty box for 10 minutes" ({C}, paras. 3291 and 3294).
- **The broker acts on the account too.** On margin it sells positions "without prior notice" ({C}, para. 88).
- **Not shown in the pages read.** A loss limit held by the broker, and how credentials are issued and kept.

This page's reading: the first two fit this project's rule that paper is the default, since code can refuse the live port and the live username. The fifth means a trading program cannot assume it is the only thing that changes the positions. The simulator's blind spots are on [[paper-trading]].

""",
)
p.replace_line(
    "- Interactive Brokers' API, paper-trading accounts and order types, from its own documentation.",
    "- Interactive Brokers' full interface documentation: how a program signs in, how credentials are kept, and what the interface reports when the broker itself closes a position. Its website pages on the interfaces, paper accounts and order types are read; see [[interactive-brokers]] and [[paper-trading]].",
)
p.append("- [[paper-trading]]: what a paper record can and cannot show.")
p.save()

# ---------------------------------------------------------------- position-sizing
p = Page("concepts/position-sizing.md")
p.line_after(
    "Cameron's account shows what a daily loss limit looks like in one trader's use",
    f"\nThirty pages of the planned broker's website were read, and none shows a daily loss limit or a position limit that the broker would hold on an account. See [[interactive-brokers]]. What they do show is the broker closing positions by its own rule: on margin it \"will usually liquidate positions in your account immediately\" ({C}, para. 88). Whether it offers limits of the kind Cameron describes is open.",
)
p.line_after(
    "- How leverage and margin change the picture.",
    "- Whether the planned broker can hold a daily loss limit or a position limit on an account, and across several accounts. See [[interactive-brokers]].",
)
p.save()

# ---------------------------------------------------------------- low-float-momentum-pullback
p = Page("strategies/low-float-momentum-pullback.md")
p.line_after(
    "- **The spread.**",
    f"- **Commission and venue fees, at the planned broker.** On its all-in plan US shares cost USD 0.005 a share, with a minimum of USD 1.00 an order and a maximum of 1% of the trade value ({C}, paras. 480 and 485–486). Its own example: 1,000 shares at USD 0.25 cost USD 2.50 ({C}, para. 508). It warns that for shares under USD 2.50 its routing may pick \"an exchange with a better quoted price but with substantially higher fees\" ({C}, para. 584). Buying and selling 1,000 shares at USD 5 comes to USD 10 on that plan, one cent a share, against the book's aim of 10 to 15 cents (this page's arithmetic).",
)
p.sub(
    "Whether anything like it applies to a Swiss resident's account is not covered by any source.",
    f"The planned broker's main account is carried by its US company ({C}, para. 51). The pages read from its website do not mention the rule, so whether it applies to a Swiss resident's account there is still open.",
)
p.replace_line(
    "- Where to get this, and at what cost, is open.",
    f"- **Live data at the planned broker, by its price list of 9 December 2026.** Full depth for NASDAQ-listed shares is USD 16.50 a month for a non-professional, and two NYSE depth feeds are USD 11.00 and USD 25.00 ({C}, paras. 2099, 2113 and 2116). At the default allowance, depth can be shown for three symbols at once ({C}, para. 1930). The free US quotes come from two venues and do not show the best bid and offer across all exchanges ({C}, paras. 1916 and 1920).\n- **History is still open.** Where to get past one-minute bars that include delisted companies, past depth, the float by date and the record of halts, and at what cost, is not covered. See [[interactive-brokers]].",
)
p.after(
    "None. No backtest or paper result exists for this page.\n",
    f"\nA paper test at the planned broker would fill orders from the best quoted price, with no access to the depth behind it ({C}, para. 3207). Depth and order size are what several of the failure modes above turn on, so a paper record would say least where this strategy is most exposed (this page's reading). See [[paper-trading]].\n",
)
p.save()

# ---------------------------------------------------------------- etfs-for-european-investors
p = Page("concepts/etfs-for-european-investors.md")
p.before(
    "### Accumulating and distributing share classes\n",
    f"""### Why US-listed funds are closed to European retail investors

One broker explains it for its own customers, as of 9 December 2026. This is the firm's account of a rule and not the rule itself.

- A packaged investment product needs a key information document before it can be offered to "retail investors domiciled in the EEA and the UK". Without one the product "will be restricted from trading for EEA and UK retail clients" ({C}, para. 2687).
- Issuers of US-listed funds usually produce none, so the broker "is required to block direct trading of US ETFs for retail clients in the EEA and UK" ({C}, paras. 2692 and 2749).
- The alternatives it names: the European versions that many US fund firms issue, contracts for difference on the US funds, or reclassification as a professional client ({C}, paras. 2694–2696).
- The broker's pages do not use the term UCITS. That the European versions are the funds with "UCITS" in their names is this page's reading, not a statement in any source.

""",
)
p.line_after(
    "| [[interactive-brokers\\|Interactive Brokers]] | For \"sophisticated investors with large portfolios\".",
    f"| [[interactive-brokers\\|Interactive Brokers]], in its own pages | No Swiss company; Swiss residents open with its UK company. \"No added spreads, account minimums, or hidden fees\". Shares and funds on the Swiss exchange: 0.05% of the trade value, with a minimum of CHF 1.50 or CHF 5.00 depending on the plan | {CT}, paras. 1–2, 400, 1031 and 1036 | The firm on itself |",
)
p.sub(
    "No source gives a fee, a list of countries served or a comparison.",
    "No creator source gives a fee, a list of countries served or a comparison. One broker's own price list is on [[interactive-brokers]], and nothing compares brokers.",
)
p.line_after(
    "- The only other mention of Switzerland in any source is about the franc.",
    f"- One broker's own pages, as of 9 December 2026: {IB} has no company in Switzerland, and \"clients residing in Switzerland open their accounts with\" its UK company ({C}, paras. 1–2).\n- The same pages block US-listed funds for retail clients \"in the EEA and UK\" ({C}, para. 2749). Switzerland is in neither (unsourced), and the pages do not say how a Swiss resident with an account at the UK company is treated.",
)
p.replace_line(
    "- **Brokers:** which of the brokers named accept Swiss residents",
    "- **Brokers:** Interactive Brokers says it takes Swiss residents through its UK company; see [[interactive-brokers]]. Whether the other brokers named do, and which Swiss brokers exist, is open. No Swiss broker is named anywhere.",
)
p.replace_line(
    "- **US-listed ETFs:** whether a Swiss resident can buy them.",
    "- **US-listed ETFs:** whether a Swiss resident can buy them. One broker blocks them for retail clients in the EEA and the UK and does not say where a Swiss resident stands.",
)
p.replace_line(
    "- **Costs:** fund fees for the funds named, broker fees, spreads and currency conversion charges.",
    "- **Costs:** fund fees for the funds named, spreads, and broker fees beyond one broker's own price list ([[interactive-brokers]]).",
)
p.save()

# ---------------------------------------------------------------- investment-industry-incentives
p = Page("concepts/investment-industry-incentives.md")
p.line_after(
    "One source makes a claim about where a broker's interest lies",
    f"\nOne broker's own pages show where its income around an order comes from, as of 9 December 2026. See [[interactive-brokers]]. It charges a commission per share or per order ({C}, para. 480). On the plan that bills venue fees separately it may charge the customer more than the venue charged it, and rebates passed on \"may be less than the rebates\" it receives ({C}, para. 585). It \"retains 5% - 10% of market data fees\" ({C}, para. 1921). Its automatic currency conversion moves the exchange rate by 0.03% ({C}, para. 1501). It lends dollars on margin at its benchmark plus 1.5% and pays the benchmark minus 0.5% on dollar cash above a threshold ({C}, paras. 2375 and 2522). These are the firm's own disclosures, so they are tier 1 for what it charges. They do not show that any of it works against a customer. They do bear on Cameron's remark: by the firm's own footnote, a broker can have money at stake in where an order is sent. See the conflict note on [[order-book]].",
)
p.save()

# ---------------------------------------------------------------- day-trading
p = Page("concepts/day-trading.md")
p.line_after(
    "- US brokers, he says, offer four times leverage within the day and two times overnight",
    f"- The broker planned for this project's trader carries a Swiss resident's main account at its US company ({C}, para. 51). The pages read from its website do not mention the day-trading rule, so whether it applies there is open. See [[interactive-brokers]].",
)
p.line_after(
    "- **One cost figure, and no taxes.**",
    f"- **One price list.** The planned broker charges USD 0.005 a share for US shares on its all-in plan, with a minimum of USD 1.00 an order ({C}, paras. 480 and 485). That is a price list and not a measure of what a day trader ends up paying: the spread, market data and, on the other plan, venue fees come on top. See [[interactive-brokers]].",
)
p.replace_line(
    "- Whether a rule like the US minimum of $25,000 for frequent day trading applies to a Swiss resident",
    "- Whether a rule like the US minimum of $25,000 for frequent day trading applies to a Swiss resident at [[interactive-brokers]], whose main account is carried by a US broker. Its website pages do not say.",
)
p.save()

# ---------------------------------------------------------------- smaller pointers
p = Page("concepts/short-selling.md")
p.replace_line(
    "- How short selling works at a broker: borrowing, fees, margin and forced buy-ins.",
    "- How short selling works at a broker: borrowing, fees, margin and forced buy-ins. The pages read from Interactive Brokers' website on 9 December 2026 did not include its pages on borrowing shares. See [[interactive-brokers]].",
)
p.save()

p = Page("strategies/pullback-to-broken-swing-level.md")
p.replace_line(
    "- Where to get this is open.",
    "- Where to get this is open. The planned broker's prices for live data are on [[interactive-brokers]]; past data is not covered.",
)
p.save()

p = Page("analyses/cameron-rules-against-practice.md")
p.replace_line(
    "- What limits Interactive Brokers can hold on an account",
    "- What limits Interactive Brokers can hold on an account, whether across several accounts, and who can lift them. Thirty pages of its website, read on 9 December 2026, show none. See [[interactive-brokers]].",
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
