"""Topic-page updates for the ingest of the Swiss Federal Act on Stamp Duties."""
import re
from pathlib import Path
src = Path(__file__).with_name("ibkr_updates.py").read_text()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])

ACT = "[[swiss-stamp-duties-act-2024|Stamp Duties Act 2024]]"
K12 = "[[estv-circular-12-transfer-duty-2011|ESTV circular 12]]"
K36 = "[[estv-circular-36-securities-trading-2012|ESTV circular 36]]"
PST = "[[professional-securities-trading-switzerland]]"
STD = "[[swiss-securities-transfer-duty]]"
ACTP = "[[swiss-stamp-duties-act-2024]]"

# ---------------------------------------------------------------- circular 12 source page
p = Page("sources/estv-circular-12-transfer-duty-2011.md")
p.sub("- The printed list runs a), b), d), f). Letters c) and e) are absent, and the circular does not say why (para. 5).",
      f"- The printed list runs a), b), d), f). Letters c) and e) are absent, and the circular does not say why (para. 5). The act does: both are repealed provisions ({ACT}, paras. 115 and 117).")
p.replace_line("- **A private person with a broker abroad.**",
    f"- **A private person with a broker abroad.** The circular is written for dealers and never addresses a resident who buys and sells through a foreign broker with no Swiss dealer involved. By its text the duty needs a securities dealer as a party or intermediary (paras. 6 and 115), and its list of dealers holds banks, resident firms and branches of foreign companies (para. 5). Read together, no dealer would owe a duty on such a trade. That is an inference from the wording, as the owner agreed to record it. The act has since been read and supports the same reading, without a sentence that says it outright; the reasoning and what it leaves open are on [[swiss-securities-transfer-duty]].")
p.replace_line("- **Foreign members of a Swiss exchange.**",
    f"- **Foreign members of a Swiss exchange.** The introduction says the edition reflects a change of 1 July 2010 for them (para. 2). The body does not explain the change, and two letters are missing from the list of dealers (para. 5). The act explains it: until 30 June 2010 such members were securities dealers for the Swiss securities traded on that exchange, and since 1 July 2010 the list no longer names them ({ACT}, paras. 117 and 300).")
p.replace_line("- **Guidance, not law.**",
    f"- **Guidance, not law.** The act was read afterwards in its version of 1 January 2024, and a comparison is on {ACTP}. The ordinance was not read.")
p.replace_line("- **March 2011.**",
    f"- **March 2011.** Rates, thresholds and the list of dealers are as of that date. It was on the list of circulars on 9 December 2026, which shows it has not been withdrawn. The act's version of 1 January 2024 has the same two rates and the same four letters in the list of dealers. Its sentences on banks and central counterparties as dealers and on foreign counterparties have a wording of 2016, which the circular predates ({ACT}, paras. 112, 143 and 169).")
p.save()

# ---------------------------------------------------------------- etfs-for-european-investors
p = Page("concepts/etfs-for-european-investors.md")
p.replace_line("- An official circular on the securities transfer duty, as of March 2011.",
    f"- The Federal Act on Stamp Duties, in its version of 1 January 2024, and an official circular of March 2011 on the securities transfer duty. When a securities dealer on the act's list takes part in a trade, a duty of 1.5 per mille of the price is due on a security issued by a resident and 3 per mille on one issued by a non-resident, half for each party, and only the dealer owes it ({ACT}, paras. 102, 143 and 148–149; {K12}, paras. 6 and 11). A security is Swiss only when its issuer is resident, so a fund set up abroad is a foreign security wherever it is listed ({K12}, para. 18). Buying new units of a foreign fund is subject to the duty and buying new units of a Swiss fund is exempt ({K12}, paras. 65 and 67). Reinvested distributions are subject only when they go into a foreign fund ({K12}, para. 112). See {STD}.")
p.replace_line("- **Stamp duty:**",
    f"- **Stamp duty:** the Swiss securities transfer duty is on {STD}, from the statute and a circular of 2011. For a trade placed with a broker abroad that page records the wiki's reading of the statute, which no source confirms outright. Also open: what Swiss brokers charge clients for the duty.")
p.sub("Two official circulars add the federal rule on capital gains and the transfer duty, both set out in the Switzerland section.",
      "Two official circulars and the Stamp Duties Act add the federal rule on capital gains and the transfer duty, both set out in the Switzerland section.")
p.sub("Apart from those circulars and one broker's pages it rests on",
      "Apart from those official sources and one broker's pages it rests on")
p.save()

# ---------------------------------------------------------------- tax-advantaged-accounts
p = Page("concepts/tax-advantaged-accounts.md")
p.sub("That shows such foundations exist. The circular says nothing on what pillar 3a is, who may pay in, the limits or the tax treatment.",
      f"That shows such foundations exist. The circular says nothing on what pillar 3a is, who may pay in, the limits or the tax treatment. The act behind the circular speaks of institutions of occupational pension provision and of tied pension provision (*gebundene Vorsorge*) and names their carriers by pointing to other laws ({ACT}, paras. 104–105). It does not describe them either.")
p.save()

# ---------------------------------------------------------------- interactive-brokers
p = Page("entities/interactive-brokers.md")
p.replace_line("- **Swiss taxes and duties** on trades made through a foreign broker.",
    f"- **Swiss taxes and duties** on trades made through a foreign broker. The broker's pages say nothing. Two official circulars and one statute are now read. On federal income tax see {PST}. On the securities transfer duty, the act lets the duty arise only where a securities dealer on its list takes part in a trade, makes only that dealer liable, and treats a foreign bank or broker as a counterparty whose half falls away ({ACT}, paras. 102, 148 and 165). By the wiki's reading, a trade the account holder places with this broker therefore carries no Swiss transfer duty. No source says so outright, and the Banking Act's definition of a bank and the ordinance to the act were not read. See {STD}.")
p.save()

# ---------------------------------------------------------------- llm-trading-agents
p = Page("concepts/llm-trading-agents.md")
p.sub("**A Swiss tax question for the trader.** This is this page's reading of one official circular.",
      "**A Swiss tax question for the trader.** This is this page's reading of one official circular and one statute.")
p.sub("So what a strategy does is what the test looks at, and not that a program runs it. Nothing is decided here. See [[professional-securities-trading-switzerland]].",
      f"So what a strategy does is what the test looks at, and not that a program runs it. The transfer duty is a separate matter. The Stamp Duties Act counts a resident person as a securities dealer only where the activity is to trade for third parties or to arrange trades as adviser or asset manager ({ACT}, para. 104), so a program that trades only its owner's account does not make the owner one. Nothing is decided here. See {PST} and {STD}.")
p.line_after("- [[professional-securities-trading-switzerland]]: how Swiss federal tax looks at frequent, systematic trading.",
    f"- {STD}: who counts as a securities dealer for the Swiss transfer duty.")
p.save()

# ---------------------------------------------------------------- strategies
p = Page("strategies/low-float-momentum-pullback.md")
p.replace_line("- **Swiss transfer duty.**",
    f"- **Swiss transfer duty.** By the wording of the Stamp Duties Act the duty arises only where a securities dealer on the act's list takes part in a trade, and only that dealer owes it ({ACT}, paras. 102 and 148). By the wiki's reading a broker abroad is not on that list, so trades placed there would carry none; no source says so outright. See {STD}.")
p.save()

p = Page("strategies/monthly-index-fund-investing.md")
p.sub("Two official circulars add the following, each with its limits.",
      "Two official circulars and the Stamp Duties Act add the following, each with its limits.")
p.sub("Each purchase made through a Swiss securities dealer carries the securities transfer duty, which as of March 2011 was 1.5 per mille of the price for the buyer's half on a fund set up abroad ([[estv-circular-12-transfer-duty-2011|ESTV circular 12]], paras. 11 and 18). Whether the duty arises at a broker abroad is open.",
      f"Each purchase made through a Swiss securities dealer carries the securities transfer duty. On a fund set up abroad the buyer's half is 1.5 per mille of the price, by the act's version of 1 January 2024 ({ACT}, paras. 143 and 149; {K12}, paras. 11 and 18). By the act's wording the duty arises only where a dealer on its list takes part in the trade ({ACT}, para. 102). What that means at a broker abroad is a reading of the statute with open points.")
p.save()

# ---------------------------------------------------------------- professional page
p = Page("concepts/professional-securities-trading-switzerland.md")
p.replace_line("- [[swiss-securities-transfer-duty]]: the other Swiss levy the wiki has an official source for.",
    "- [[swiss-securities-transfer-duty]]: the other Swiss levy the wiki has an official source for. Its \"securities dealer\" is a separate term with its own list in the Stamp Duties Act, and has nothing to do with the test on this page.")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 41 sources: one chairman's letter, 28 YouTube videos, six blog articles, one set of court filings, one company statement, two sets of pages from a broker's website and support material, and two circulars of the Swiss Federal Tax Administration. Another 5 videos and the Swiss Federal Act on Stamp Duties are captured and queued.",
      "The wiki rests on 42 sources: one chairman's letter, 28 YouTube videos, six blog articles, one set of court filings, one company statement, two sets of pages from a broker's website and support material, two circulars of the Swiss Federal Tax Administration, and one Swiss federal act. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 5 |", "| 1, primary records | 6 |")
p.sub("the administration's own guidance, from 2012 and 2011, and not the statute |",
      "the administration's own guidance, from 2012 and 2011, and not the statute. And the Federal Act on Stamp Duties, in German, in its version of 1 January 2024: the statute behind the second circular, for its rules and not for how they are applied |")
p.sub("Two circulars of the Swiss Federal Tax Administration are the first official Swiss sources.",
      "Two circulars of the Swiss Federal Tax Administration and the Federal Act on Stamp Duties are the official Swiss sources.")
p.sub("A transfer duty, 1.5 or 3.0 per mille of the price as of 2011, is due when a Swiss securities dealer takes part in a trade.",
      "A transfer duty of 1.5 or 3.0 per mille of the price, by the act's version of 1 January 2024, is due when a securities dealer on the act's list takes part in a trade, and only that dealer owes it. Foreign members of a Swiss exchange left that list in 2010. By the wiki's reading of the act, a trade placed directly with a broker abroad has no such dealer and carries no duty; no source says so outright.")
p.sub("- **Switzerland.** Two official circulars, on one federal tax question and one duty, both more than a decade old; one sentence on ETF taxation;",
      "- **Switzerland.** Two official circulars more than a decade old, on one federal tax question and one duty, and the statute behind the duty; one sentence on ETF taxation;")
p.sub("Whether the transfer duty arises at a broker abroad is open.",
      "Whether the transfer duty arises at a broker abroad is answered only by the wiki's reading of the statute.")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[swiss-stamp-duties-act-2024]]:", None)
p.line_after("- [[estv-circular-12-transfer-duty-2011]]:",
    "- [[swiss-stamp-duties-act-2024]]: The Swiss Federal Act on Stamp Duties in its version of 1 January 2024, in German, with three provisions of the 2010 version: the statute behind the securities transfer duty. Who counts as a securities dealer, the rates, the exceptions and who is liable. The rules, not the administration's practice; no sentence on a broker abroad.")
p.replace_line("- [[swiss-securities-transfer-duty]]:",
    "- [[swiss-securities-transfer-duty]]: The Swiss stamp duty on trades in shares, bonds and fund units through a securities dealer, from the statute and a circular of 2011: who counts as a dealer, rates, who owes it, what is exempt. For a broker abroad it records the wiki's reading of the statute and what that leaves open.")
p.save()

# ---------------------------------------------------------------- source suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line("| The Federal Act on Stamp Duties as in force today,",
    "| The Federal Act on Stamp Duties. Read on 2026-12-09 in its version of 1 January 2024 ([[swiss-stamp-duties-act-2024]]). Still to read for the question on a broker abroad: the ordinance on stamp duties (SR 641.101), the Banking Act's definition of a bank, and any publication of the administration on the transfer duty later than circular no. 12 of 2011 | 1 | [[swiss-securities-transfer-duty]]: a source that says outright what the statute's wording implies |")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append(f"""
## [2026-12-09] ingest | Swiss Federal Act on Stamp Duties (version of 1 January 2024)

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is the statute and not the administration's practice; the version is that of 1 January 2024, the newest Fedlex listed on the day; the ordinance and the Banking Act were not read.
- Source page: {ACTP}. No new topic page. [[swiss-securities-transfer-duty]] was rewritten to rest on the act and the circular together.
- Updated: [[estv-circular-12-transfer-duty-2011]], [[etfs-for-european-investors]], [[tax-advantaged-accounts]], [[interactive-brokers]], [[llm-trading-agents]], [[low-float-momentum-pullback]], [[monthly-index-fund-investing]], [[professional-securities-trading-switzerland]], the overview, the index and [[source-suggestions-2026-12]].
- Settled by the act: the two rates, 1.5 and 3 per mille, unchanged since 1978; the list of securities dealers as it stands; that only the dealer is liable; and what the change of 1 July 2010 did. As the owner agreed, the three provisions repealed then are cited from the version of 1 January 2010: foreign members of a Swiss exchange were dealers for the Swiss securities traded there, and the exchange paid for them.
- As the owner agreed, the point about a broker abroad stays labelled as the wiki's reading, now resting on the statute's wording, and the wiki gives no verdict on anyone's own trades. The gap is narrowed to a source that says it outright, the Banking Act's definition of a bank, the ordinance, and practice since 2011.
- No conflict callout was needed. The act and circular no. 12 agree on rates and on the list of dealers. Differences are recorded in a table on the source page: the act's wording of 2016 on banks, central counterparties and foreign counterparties; Liechtenstein, which only the circular mentions; and options, which the circular names among the exceptions and the act does not name at all.
- Found while filing and not in the takeaways note: the circular's first letter of the list names banks and the National Bank, while the act's present wording adds bank-like finance companies; a resident adviser or asset manager who arranges trades is a dealer under the list, which limits the reading on a broker abroad to trades the account holder places directly.
- Five videos remain queued.
""")
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
