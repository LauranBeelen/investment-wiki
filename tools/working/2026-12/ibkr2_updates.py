"""Topic-page updates for the ingest of interactive-brokers-support-pages-2026-12."""
import re
from pathlib import Path
src = Path(__file__).with_name("ibkr_updates.py").read_text()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])

S = "[[interactive-brokers-support-pages-2026-12|IBKR support 2026]]"
ST = "[[interactive-brokers-support-pages-2026-12\\|IBKR support 2026]]"

# ---------------------------------------------------------------- interactive-brokers
p = Page("entities/interactive-brokers.md")
p.after(
    f"and as the firm's claims only for anything promotional ({C}).",
    f" A follow-up of 26 guide and support pages is read on the same terms ({S}).",
)
p.sub(
    "The full list with every locator is on [[interactive-brokers-website-2026-12]].",
    "The full lists with every locator are on [[interactive-brokers-website-2026-12]] and [[interactive-brokers-support-pages-2026-12]].",
)
p.line_after(
    "- **The broker may hold it.**",
    f"- **What triggers a stop the broker holds.** For shares, the last traded price, which must lie within the quoted bid and ask or within 0.5% outside them ({S}, paras. 165 and 174–176).\n- **In US shares a stop triggers only in regular hours,** unless the order is set to work outside them ({S}, paras. 9 and 177).\n- **During the nightly reset** orders the broker holds itself are delayed. The windows are 00:15 to 01:45 US Eastern time for North America and 06:25 to 07:45 Central European Time for Europe ({S}, paras. 522 and 526).",
)
p.before(
    "### Margin and cash\n",
    f"""### Day trading

- **The US rule reaches this account.** "Non-U.S. residents whose accounts are carried by IB LLC or IB UK are subject to the rule" ({S}, para. 307). As the broker states it, the rule limits a margin account under USD 25,000 to three day trades in five business days ({S}, para. 312).
- **The broker says the rule is being replaced.** After a FINRA rule change, "the $25,000 minimum equity requirement for pattern day traders is no longer required", and accounts move to the new standard over a transition period ({S}, paras. 389 and 309). The pages give no dates. See the conflict note on [[day-trading]].
- **A cash account** is outside the rule, but selling before a purchase has settled brings a 90-day restriction ({S}, paras. 319 and 427).

""",
)
p.line_after(
    "- **Request limit on the web interface:**",
    f"- **Signing in is manual for an individual.** It needs the username, the password and a second factor. It \"can be automated only when employing token-based authentication schemes such as OAuth\", which are for institutions ({S}, paras. 431–432 and 442).\n- **One session per username.** A second login can end the first. For a program the broker recommends \"an additional username\" ({S}, paras. 469 and 456).\n- **How long a sign-in lasts.** IB Gateway can run for up to a week on one. With automatic restart, a manual sign-in is needed once a week ({S}, paras. 506 and 492).",
)
p.replace_line(
    "- **Limits still have to sit in code.**",
    f"- **Limits still have to sit in code.** The broker's \"precautionary settings\" are warnings on a single order that can be confirmed past, and orders sent by program can be set to skip them ({S}, paras. 105, 109 and 284). Nothing in the 56 pages read is a daily loss limit, or a limit across accounts, held by the broker.",
)
p.after(
    "- **A stop is not a guaranteed exit.** It becomes a market order, and it may be held on the broker's books until triggered.",
    " A stop the broker holds does not trigger outside regular hours in US shares by default, and it is delayed during the nightly reset.",
)
p.line_after(
    "- **Sending orders to a chosen venue costs more by program**",
    "- **The trader cannot sign itself in.** An individual's sign-in is manual, with a second factor, at least once a week. See the open design question on [[llm-trading-agents]].",
)
p.after(
    "The pages do not say whether a Swiss resident whose account is with the UK company is blocked.",
    " The follow-up pages do not say either.",
)
p.replace_line(
    "- **The US rule on day trading in small accounts.**",
    "- **The rule change on day trading.** FINRA's own text and its dates. The wiki has the broker's summary only. See [[day-trading]].",
)
p.replace_line(
    "- **Limits held by the broker.**",
    "- **Limits held by the broker.** None found in the guides and support answers read, only warnings on single orders. Whether the broker offers any daily loss limit on its side would take its support or its contract to settle. One day trader describes going round a limit that another broker held on one of his two accounts. See [[position-sizing]].",
)
p.replace_line(
    "- **What triggers a stop** by default.",
    "- **Stops handled by an exchange.** The trigger rules read cover stops the broker holds. Which exchanges take a stop as their own order type, and how each triggers it, is on pages per exchange that were not captured.",
)
p.replace_line(
    "- **Credentials.**",
    "- **A second username.** How one is created for a program and what it can be limited to. The guide page on it was not captured.",
)
p.replace_line(
    "- **A daily reset.**",
    "- **What the interfaces report** when a session is lost, during a reset, or when the broker closes a position itself.",
)
p.line_after(
    "- [[interactive-brokers-website-2026-12]]: the source page",
    "- [[interactive-brokers-support-pages-2026-12]]: the follow-up on stop triggers, order precautions, the day-trading rule and sign-in.",
)
p.save()

# ---------------------------------------------------------------- order-types
p = Page("concepts/order-types.md")
p.replace_line(
    "- **What triggers it.**",
    f"- **What triggers it.** For shares the default is the last traded price: one trade at or through the stop, with that price within the quoted bid and ask or within 0.5% outside them ({S}, paras. 165 and 174–176). This holds only for stops the broker holds. The method \"may be ignored if the order is handled natively by the exchange\" ({S}, para. 156).\n- **Regular hours only, in US shares.** A stop \"will also only be triggered if the primary exchange on which the stock trades is open, is holding regular trading hours, and has a valid bid/ask quote\", unless the order is set to work outside regular hours ({S}, paras. 177 and 9).\n- **A short spike can trigger it.** \"Stop orders may be triggered by a short-lived, dramatic price change\", and the price may return to its earlier level the same day ({S}, para. 239).\n- **During the broker's nightly reset** orders it holds itself \"will be delayed until the reset is complete\" ({S}, para. 526).",
)
p.after(
    "None of this is measured: the broker says what its orders are, not how they have performed.",
    " The trigger rules add two cases in which a stop held by the broker waits: outside regular hours by default, and during the nightly reset.",
)
p.sub(
    "and the planned broker says only that a stop has no guaranteed price. Its default trigger method and the exchanges' own rules on halts have not been read.",
    "and the planned broker states its trigger rules and its warnings in a section above. The exchanges' own rules on halts have not been read.",
)
p.save()

# ---------------------------------------------------------------- day-trading
p = Page("concepts/day-trading.md")
p.replace_line(
    "- The broker planned for this project's trader carries a Swiss resident's main account at its US company",
    f"""- The broker planned for this project's trader says the rule reaches its non-US customers: "Non-U.S. residents whose accounts are carried by IB LLC or IB UK are subject to the rule" ({S}, para. 307). A Swiss resident's account is with the UK company and carried by the US one ({C}, paras. 2 and 51). A cash account is outside the rule, but selling before a purchase has settled brings a 90-day restriction ({S}, paras. 319 and 427). See [[interactive-brokers]].

> [!warning] Conflict
> The regulator's complaint of 2022 and Cameron's book of 2024 describe the $25,000 minimum as the rule in force ([[ftc-v-warrior-trading-2022|FTC complaint 2022]], para. 22; [[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 28:28–28:59). The planned broker says, as of 9 December 2026, that a FINRA rule change "removes day trading margin requirements and replaces them with intraday margin standards", and that "the $25,000 minimum equity requirement for pattern day traders is no longer required" ({S}, paras. 369 and 389).
>
> These are dated statements and both can be right. For the rule as it stood in 2022 the complaint is the stronger source: a regulator describing a rule it cites. For December 2026 the broker's pages are the only source, and they are a broker's summary and not the rule. They give no date. They say accounts "not yet been migrated" stay under the old rule for a transition period ({S}, para. 309), and other answers on the same site still state the old rule in the present tense. FINRA's own text has not been read. Until it is, the $25,000 figure on this page is the rule of 2022 to 2024, and its present status is open.""",
)
p.replace_line(
    "- Whether a rule like the US minimum of $25,000 for frequent day trading applies to a Swiss resident",
    "- FINRA's own text of the rule change that replaces the day-trading margin requirements, with its dates. The wiki has one broker's summary. Whether the planned broker has moved a Swiss resident's kind of account to the new standard is also open. See [[interactive-brokers]].",
)
p.save()

# ---------------------------------------------------------------- leverage
p = Page("concepts/leverage.md")
p.line_after(
    "- His book advises the opposite for a beginner: no margin until",
    f"- One broker says the US rules for trading on margin within a day are changing. A FINRA rule change \"removes day trading margin requirements and replaces them with intraday margin standards\", with a minimum of $2,000 \"to trade with leverage or execute short sales\" ({S}, paras. 369 and 389). A customer who makes a practice of not meeting a shortfall that arose within the day cannot add to borrowing for 90 days ({S}, para. 412). This is a broker's summary of the rule. FINRA's text has not been read. See [[day-trading]].",
)
p.replace_line(
    "- The planned broker's margin requirements by product, and its rules for day trading on margin.",
    "- The planned broker's margin requirements by product. Its practice on forced sales, its loan rates and its summary of the US day-trading rules are read; see [[interactive-brokers]].",
)
p.save()

# ---------------------------------------------------------------- llm-trading-agents
p = Page("concepts/llm-trading-agents.md")
p.replace_line(
    "- **Not shown in the pages read.** A loss limit held by the broker, and how credentials are issued and kept.",
    f"""- **Signing in is manual.** An individual "must complete a manual login with their IBKR username and password, which in turn requires 2FA", a second factor ({S}, para. 431). Access "can be automated only when employing token-based authentication schemes such as OAuth", which are for institutions ({S}, paras. 442 and 432).
- **One session per username.** "Attempting to create a new, competing brokerage session may terminate a previous session" ({S}, para. 469). For a program the broker recommends "an additional username", so that the customer's own logins do not end its session ({S}, para. 456).
- **A week at most.** The gateway program can run "for up to a week, from Sunday to Sunday, from a single user authentication" ({S}, para. 506). A sleeping machine, a system update or a token the broker revokes can end it sooner ({S}, paras. 494–496).
- **Nightly windows.** Logging in and managing orders can be interrupted during a daily reset, 00:15 to 01:45 US Eastern time for North America ({S}, paras. 522 and 526).
- **The desktop program's order checks can be switched off for a program.** Its warnings on order size and value can be bypassed for orders sent through the interface ({S}, para. 284).
- **A stop needs care.** With a trigger method that does not fit the instrument, "the order may never trigger" ({S}, para. 226).
- **Not shown in the pages read.** A loss limit held by the broker.""",
)
p.after(
    "The simulator's blind spots are on [[paper-trading]].\n",
    """
**Open design question: signing in.** Recorded as the owner approved. Nothing is decided. An individual's sign-in at this broker is manual, with a second factor, at least once a week, and it cannot be scripted. So the planned trader cannot sign itself in. Wherever it runs, the owner signs in by hand, and a session that ends in between stays down until the owner returns. A cloud session of this repo cannot do that sign-in, and under the rule that credentials never go in the repo, a setup script or chat it must not be given the means. Open: where the trader runs, which username it uses, and what it does when its session is lost while positions are open. Whether a kill switch in the trader's own code can act while its session is down is part of that question (this page's reading).
""",
)
p.replace_line(
    "- Interactive Brokers' full interface documentation: how a program signs in",
    "- Interactive Brokers' full interface documentation: what the interface reports when a session is lost or when the broker itself closes a position, and how a second username for a program is set up and limited. Its pages on signing in, sessions, order types and paper accounts are read; see [[interactive-brokers]] and [[paper-trading]].",
)
p.save()

# ---------------------------------------------------------------- position-sizing
p = Page("concepts/position-sizing.md")
p.replace_line(
    "Thirty pages of the planned broker's website were read, and none shows a daily loss limit",
    f"The planned broker's pages show checks on single orders and no daily limit. Its \"precautionary settings\" cap the size and the value of one order in the desktop program, and an order over the cap needs a confirmation: \"you can override the default size limit by clicking Yes in the warning box\" ({S}, paras. 105 and 108–109). A setting lets orders sent by program skip the check ({S}, para. 284). In the 56 pages of its website and support material read, nothing is a daily loss limit, or a limit across accounts, held by the broker. It does close positions by its own rule: on margin it \"will usually liquidate positions in your account immediately\" ({C}, para. 88). See [[interactive-brokers]].",
)
p.replace_line(
    "- Whether the planned broker can hold a daily loss limit or a position limit on an account, and across several accounts.",
    "- Whether the planned broker offers a daily loss limit held on its side at all. Its guides and support answers read so far show only warnings on single orders. See [[interactive-brokers]].",
)
p.save()

# ---------------------------------------------------------------- paper-trading
p = Page("concepts/paper-trading.md")
p.replace_line(
    "- **The stop trigger method,** live and simulated.",
    "- **Whether the simulator triggers stops as the live system does.** The live rules for stops the broker holds are on [[order-types]]. The pages read do not say what the simulator uses.",
)
p.save()

# ---------------------------------------------------------------- low-float-momentum-pullback
p = Page("strategies/low-float-momentum-pullback.md")
p.sub(
    "The pages read from its website do not mention the rule, so whether it applies to a Swiss resident's account there is still open.",
    f"It says non-US residents with such accounts are subject to the rule, and also that the rule is being replaced ({S}, paras. 307 and 389). See the conflict note on [[day-trading]].",
)
p.line_after(
    "- **A halt, in figures.**",
    f"- **Stops outside regular hours.** At the planned broker a stop in US shares that the broker holds triggers only while the primary exchange is in regular hours, unless the order is set to work outside them ({S}, paras. 9 and 177). This page's data list includes the hours before the regular session, so by default a stop would wait there (this page's reading).",
)
p.save()

# ---------------------------------------------------------------- etfs-for-european-investors
p = Page("concepts/etfs-for-european-investors.md")
p.after(
    "and the pages do not say how a Swiss resident with an account at the UK company is treated.",
    f" A follow-up set of the broker's support pages names the same two areas and does not mention Switzerland ({S}, para. 528).",
)
p.save()

# ---------------------------------------------------------------- order-book
p = Page("concepts/order-book.md")
p.line_after(
    "- **Fees count in the choice.**",
    f"- **A setting for it.** A preset in the desktop program, \"Consider cost when routing\", makes the routing \"consider the total cost of executing the order, including commissions and other fees\". The guide lists it for European shares routed by the broker ({S}, para. 95).",
)
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line(
    "| Interactive Brokers. Its website pages on accounts, fees, data, orders, routing, paper trading and the interfaces were read on 2026-12-09",
    "| Interactive Brokers. Its website pages and a follow-up set of guides and support answers were read on 2026-12-09 ([[interactive-brokers-website-2026-12]], [[interactive-brokers-support-pages-2026-12]]). Still to read: the customer agreements; the pages per exchange on which order types an exchange handles itself; how a second username for a program is set up and limited; its pages on borrowing shares and on option and futures commissions; the routing reports it files | 1 | [[interactive-brokers]], [[paper-trading]], [[llm-trading-agents]], [[order-book]] |",
)
p.line_after(
    "| SEC, \"Day Trading: Your Dollars at Risk\" (2005)",
    "| FINRA's regulatory notice and rule text on replacing the day-trading margin requirements with intraday margin standards, with the dates of the transition. Added 2026-12-09 | 1 | [[day-trading]], [[leverage]]: the rule itself in place of one broker's summary of it |",
)
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[interactive-brokers-support-pages-2026-12]]:", None)
p.line_after(
    "- [[interactive-brokers-website-2026-12]]:",
    "- [[interactive-brokers-support-pages-2026-12]]: Twenty-six pages of Interactive Brokers' guides, support answers and interface documentation, captured 9 December 2026: what triggers a stop, the per-order warnings it calls precautionary settings, the US day-trading rule and the rule change that replaces it, signing in by program, and maintenance windows. Tier 1 for the firm's own software and policies on that date; where it summarises a regulator's rule it is a summary.",
)
p.replace_line(
    "- [[interactive-brokers]]:",
    "- [[interactive-brokers]]: The broker planned for the trader, from its own website and support pages as of 9 December 2026: the UK company that serves Swiss residents, custody in the US, commissions, data prices, margin, stop triggers, the day-trading rule, paper trading, the programming interfaces and signing in. Swiss tax, a loss limit held by the broker and the contract are gaps.",
)
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub(
    "The wiki rests on 38 sources: one chairman's letter, 28 YouTube videos, six blog articles, one set of court filings, one company statement and one set of pages from a broker's website. Another 5 videos and one set of the broker's support pages are captured and queued.",
    "The wiki rests on 39 sources: one chairman's letter, 28 YouTube videos, six blog articles, one set of court filings, one company statement, and two sets of pages from a broker's website and support material. Another 5 videos are captured and queued.",
)
p.replace_line(
    "| 1, primary records | 2 |",
    "| 1, primary records | 3 | A US regulator's complaint and agreed court order against a seller of day-trading courses: the complaint is allegation, the order and the refunds are of record. And two sets of a broker's own pages, its website and its guides and support answers, for its terms, prices and software on one day; what it says in its own praise is recorded as a claim |",
)
p.line_after(
    "- **Does a margin call come first?**",
    "- **Is the US $25,000 day-trading rule still in force?** A regulator's complaint of 2022 and a course seller's book of 2024 describe it. The planned broker says in December 2026 that the regulator has replaced it, with a transition, and gives no dates. The rule text has not been read. See [[day-trading]].",
)
p.sub(
    "what its order types promise; how its practice simulator differs from the market; and the two programming interfaces.",
    "what its order types promise and what triggers a stop; how its practice simulator differs from the market; the two programming interfaces; and that an individual signs in by hand, which a program cannot do.",
)
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append(
    """
## [2026-12-09] ingest | Interactive Brokers support pages (December 2026)

- Source: [[interactive-brokers-support-pages-2026-12]], 26 pages of the broker's guides, support answers and interface documentation, captured on 9 December 2026. Tier 1 with the same split as the first broker source, as the owner confirmed after a takeaways note. Where the pages summarise a regulator's rule they are recorded as a broker's summary.
- No new pages. Extended: [[interactive-brokers]] (stop triggers, a section on day trading, signing in, and the gaps rewritten), [[order-types]] (what triggers a stop the broker holds; regular hours only in US shares; delay during the nightly reset), [[day-trading]], [[leverage]], [[llm-trading-agents]], [[position-sizing]], [[paper-trading]], [[low-float-momentum-pullback]], [[etfs-for-european-investors]], [[order-book]], [[source-suggestions-2026-12]], [[index]], [[overview]].
- Contradiction marked on [[day-trading]], as the owner approved: the complaint of 2022 and Cameron's book of 2024 describe the $25,000 minimum as in force; the broker says a FINRA rule change has removed it, with a transition and no dates. Both can be right at their dates. FINRA's own text is not read and is added to the suggested sources.
- Recorded on [[llm-trading-agents]], as the owner approved: an open design question. An individual's sign-in at this broker is manual with a second factor and cannot be scripted, so the planned trader cannot sign itself in. `CLAUDE.md` is unchanged.
- Settled from the list of gaps: the default stop trigger for shares; that the broker's "precautionary settings" are warnings on single orders and not a loss limit; that the US day-trading rule reaches accounts carried by the US or UK company; how an individual signs in.
- Still open: a daily loss limit held by the broker (none found in 56 pages); how the simulator triggers stops; which exchanges handle a stop themselves; a Swiss resident's access to US-listed funds; the contract.
- Three places where these pages disagree with each other are listed on the source page: the default trigger for shares, the start of regular hours, and whether the $25,000 rule is in force.
- Five videos remain queued.
"""
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
