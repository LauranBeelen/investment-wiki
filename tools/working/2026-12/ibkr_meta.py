import re
from pathlib import Path
src = Path(__file__).with_name("ibkr_updates.py").read_text()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])

# order-types: drop the duplicate Related line
p = Page("concepts/order-types.md")
p.sub("\n- [[interactive-brokers]]: the broker whose definitions are quoted.", "")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub(
    "The wiki rests on 37 sources: one chairman's letter, 28 YouTube videos, six blog articles, one set of court filings and one company statement. Another 5 videos and one set of pages from a broker's website are captured and queued.",
    "The wiki rests on 38 sources: one chairman's letter, 28 YouTube videos, six blog articles, one set of court filings, one company statement and one set of pages from a broker's website. Another 5 videos are captured and queued.",
)
p.replace_line(
    "| 1, primary records | 1 |",
    "| 1, primary records | 2 | A US regulator's complaint and agreed court order against a seller of day-trading courses: the complaint is allegation, the order and the refunds are of record. And a broker's own website pages, for its terms and prices on one day; what it says in its own praise is recorded as a claim |",
)
p.replace_line(
    "**Europe and Switzerland.**",
    "**Europe and Switzerland.** One creator video addresses European investors, and one broker's pages say which of its companies serves Swiss residents. See [[etfs-for-european-investors]], [[tax-advantaged-accounts]], [[housing-as-an-investment]] and [[interactive-brokers]].\n\n**The planned broker.** What Interactive Brokers' own website says as of 9 December 2026: a Swiss resident's account is with its UK company and the assets are held by its US company; commissions, data prices and margin terms; what its order types promise; how its practice simulator differs from the market; and the two programming interfaces. See [[interactive-brokers]] and [[paper-trading]].",
)
p.line_after(
    "- **Does a loss limit hold?**",
    "- **Does a margin call come first?** A creator describes a call and a limited time to repay. The planned broker says it usually issues none and sells without notice. See [[leverage]].\n- **Whose interest does automatic order routing serve?** A course seller says it may serve the broker. The planned broker says its routing serves the customer, and its own footnotes show it can keep part of a venue's rebate. Nothing measures the result. See [[order-book]].\n- **Is the planned broker only for large portfolios?** One creator recommends it for them. Its own pages state no account minimum, and show costs that weigh more on a small account. See [[interactive-brokers]].",
)
p.sub(
    "- **Evidence.** One primary record, a court case about how trading courses were sold. No market data, no research papers, no books.",
    "- **Evidence.** Two primary records: a court case about how trading courses were sold, and one broker's own terms and price list. No market data, no research papers, no books.",
)
p.sub(
    "- **Switzerland.** One sentence on ETF taxation. Nothing on pension pillars, tax, fund domicile, brokers or the franc.",
    "- **Switzerland.** One sentence on ETF taxation, and one broker's statement of which of its companies serves Swiss residents. Nothing on pension pillars, tax, fund domicile, Swiss brokers or the franc.",
)
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[interactive-brokers-website-2026-12]]:", None)
p.line_after(
    "- [[ftc-v-warrior-trading-2022]]:",
    "- [[interactive-brokers-website-2026-12]]: Thirty pages of Interactive Brokers' own website, captured 9 December 2026: the company that serves Swiss residents, custody and protection, commissions, market data, margin, order types, routing, paper trading and the programming interfaces. Tier 1 for the firm's terms on that date; what it says in its own praise is recorded as a claim.",
)
p.line_after(
    "- [[backtesting-pitfalls]]:",
    "- [[paper-trading]]: Simulated accounts. One broker's own list of how its simulator differs from the market, a regulator's figure from a course seller's simulator, and what a paper record can and cannot show.",
)
p.replace_line(
    "- [[interactive-brokers]]:",
    "- [[interactive-brokers]]: The broker planned for the trader, from its own website as of 9 December 2026: the UK company that serves Swiss residents, custody in the US, commissions, data prices, margin, paper trading and the programming interfaces. Swiss tax, limits held by the broker and the contract are gaps.",
)
p.replace_line(
    "- [[order-types]]:",
    "- [[order-types]]: Market, limit, recurring, fractional and stop orders as the sources demonstrate them, and as one broker defines them.",
)
p.replace_line(
    "- [[order-book]]:",
    "- [[order-book]]: Bid, ask and spread, depth, market makers, routing, dark pools and the list of trades, as one day trader describes them, with one broker's own account of its routing and its data prices. No measurement.",
)
p.replace_line(
    "- [[leverage]]:",
    "- [[leverage]]: Borrowing to invest, margin calls, and one broker's statement that it sells without one.",
)
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line(
    "| Interactive Brokers: fee schedule, the entity that serves Swiss residents",
    "| Interactive Brokers. Its website pages on accounts, fees, data, orders, routing, paper trading and the interfaces were read on 2026-12-09 ([[interactive-brokers-website-2026-12]]). Still to read: the customer agreements; the knowledge base and user guides, for the stop trigger method, the account's precautionary settings and how the interfaces sign in; its pages on borrowing shares and on option and futures commissions; the routing reports it files | 1 | [[interactive-brokers]], [[paper-trading]], [[llm-trading-agents]], [[order-book]] |\n| The UK Financial Conduct Authority's register entry for Interactive Brokers (U.K.) Limited, and the US regulators' public records of Interactive Brokers LLC. Added 2026-12-09 | 1 | [[interactive-brokers]]: the firm's statements about who regulates and protects an account, checked at the regulator |\n| The European rule on key information documents for packaged products, and the Swiss rules on offering foreign funds to private clients. Added 2026-12-09 | 1 | [[etfs-for-european-investors]]: whether a Swiss resident can buy US-listed funds |",
)
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append(
    """
## [2026-12-09] ingest | Interactive Brokers website pages (December 2026)

- Source: [[interactive-brokers-website-2026-12]], thirty pages of the broker's own website captured on 9 December 2026 as 39 parts. Tier 1 with a split, as the owner confirmed after a takeaways note: the firm's terms, prices and policies on that date are a primary record; its promotional claims (awards, comparisons with rivals, its own execution figure) are recorded as the firm's claims only.
- New concept page, as the owner approved: [[paper-trading]]. It brings together the broker's own list of how its simulator differs from the market, Cameron's remarks of 2016 and 2021, and the regulator's figure from a course seller's simulator.
- Rewritten: [[interactive-brokers]], which until now held two sentences from creator videos.
- Extended: [[order-types]] (the broker's definitions; a stop has no guaranteed price and may be held on the broker's books), [[order-book]] (routing in the broker's words, data prices and limits on depth), [[leverage]] (forced sales without a margin call), [[backtesting-pitfalls]], [[llm-trading-agents]] (orders by program are blocked by default; paper and live are kept apart), [[position-sizing]], [[low-float-momentum-pullback]], [[etfs-for-european-investors]] (why US-listed funds are blocked for European retail clients), [[investment-industry-incentives]] (where a broker's income around an order comes from), [[day-trading]], [[short-selling]], [[pullback-to-broken-swing-level]], [[cameron-rules-against-practice]], [[source-suggestions-2026-12]], [[index]], [[overview]].
- Contradictions marked. On [[order-book]]: Cameron's claim of 2016 that automatic routing may serve the broker, against the broker's statement that its routing serves the customer; its own footnote shows it can keep part of a venue's rebate. On [[leverage]]: a creator's margin call with time to repay, against "We usually do not issue margin calls". On [[interactive-brokers]]: a creator's "sophisticated investors with large portfolios" against the broker's "No added spreads, account minimums, or hidden fees"; and five places where the broker's own pages disagree with each other, listed on the source page.
- A correction to the takeaways note. The note said the broker routes retail orders on total cost by default. That sentence is from the UK company's order execution policy, and the policy says it "does not cover trading in any product carried in accounts held at IBKR UK's U.S. affiliate Interactive Brokers LLC" (para. 2768). Shares and funds are held there. For them the wiki now cites only the routing page and the fee footnotes.
- A second difference from the note: one footnote on a cap of 0.5% on tiered commissions could not be tied to a market, because the capture holds the footnotes without their numbers. It is left out.
- Still open, listed as gaps and not filled in: whether a Swiss resident under the UK company is blocked from US-listed funds; Swiss taxes and duties; the US day-trading rule for small accounts; the default stop trigger; how the interfaces sign in; a loss limit held by the broker; the contract; the regulators' own records.
- Added to the suggested sources: the regulators' records of the two companies, and the rules on key information documents and on offering foreign funds in Switzerland.
- Five videos remain queued.
"""
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
