hdr = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/rw7.py").read().split("LA = paras(")[0]
exec(hdr)

OT = paras("articles/ftc-online-trading-academy-2020-raw.md")
RB = paras("articles/ftc-raging-bull-2022-raw.md")


def ot(loc): return f"([[ftc-online-trading-academy-2020|FTC on Online Trading Academy]], {loc})"
def rb(loc): return f"([[ftc-raging-bull-2022|FTC on Raging Bull]], {loc})"


for d, n, s in [(OT, 11, "costing as much as $50,000"), (OT, 11, "more than $370 million"), (OT, 45, "monetary judgment of $362 million"),
                (OT, 45, "inability to pay"), (OT, 61, "more than $5.4 million to 31,144 consumers"), (OT, 64, "averaging $175 each"),
                (OT, 63, "over $13.3 million in debt"), (OT, 15, "reporting wrongdoing to law enforcement"), (OT, 44, "posting reviews"),
                (OT, 18, "The case will be decided by the court."), (OT, 49, "Stipulated final orders"),
                (RB, 13, "In December 2020"), (RB, 16, "hundreds or thousands of dollars"), (RB, 16, "charged quarterly or annually"),
                (RB, 17, "$2.425 million"), (RB, 38, "nearly $2.4 million"), (RB, 40, "9,862"), (RB, 56, "permanent injunction"),
                (RB, 58, "AMG Capital Management v. FTC"), (RB, 56, "more than $40 million")]:
    assert nrm(s) in d[n], (n, s)

p = Page("concepts/day-trading.md")
p.before("### Small accounts and a US rule\n",
    "### Two more cases by the same regulator\n\n"
    "The FTC's own press releases on two other sellers. They are tier 1 for what the agency alleged, what the orders require and what was paid. A release is the agency's summary and not the complaint or the order; the allegations were never tried, and both cases ended in agreed orders.\n\n"
    "- **Online Trading Academy, sued in February 2020.** It sold training programs costing as much as $50,000 and had collected more than $370 million " + ot("para. 11") + ". The agency's account of the results: " + q(OT, 13, "OTA does not track the trading results of its customers") + ", its own surveys showed customers not making the advertised income, and trading data from a platform its customers used " + q(OT, 13, "suggest that the vast majority of OTA's customers do not make any money, and many lose money on top of the money they pay OTA") + " " + ot("para. 13") + ".\n"
    "- **Who did the selling.** The people presented as instructors were " + q(OT, 12, "salespeople on commission") + " " + ot("para. 12") + ". Customers who asked for a refund had to sign contracts that barred negative comments and reports to law enforcement, the agency alleged " + ot("para. 15") + "; the order forbids such contracts " + ot("para. 44") + ".\n"
    "- **How it ended.** An agreed order with a judgment of $362 million, suspended in part because the defendants could not pay " + ot("para. 45") + ". Refunds of more than $5.4 million went to 31,144 buyers, $175 each on average, and over $13.3 million of debt was forgiven " + ot("paras. 61, 63 and 64") + ". Set against the $370 million collected, the cash refunds are about 1.5% (this page's arithmetic).\n"
    "- **RagingBull.com, sued in December 2020.** It sold stock and options trading services as subscriptions costing hundreds or thousands of dollars, renewed each quarter or year and hard to cancel " + rb("paras. 13 and 16") + ". The complaint, as the release reports it, said followers were told they could " + q(RB, 13, "double or triple") + " their accounts " + rb("para. 13") + ", that such results " + q(RB, 15, "were not typical of the results of Raging Bull's subscribers, and many lost significant amounts of money") + ", and that the company " + q(RB, 15, "did not track its customers' trading results") + " " + rb("para. 15") + ".\n"
    "- **How that ended.** The company and its owners agreed to pay $2.425 million " + rb("para. 17") + ", and 9,862 payments totalling nearly $2.4 million went to subscribers " + rb("paras. 38 and 40") + ". One presenter, charged with stock tips that cost consumers more than $40 million, is under a permanent injunction " + rb("para. 56") + ". The complaint charged that he " + q(RB, 58, "pocketed more than $13.6 million personally") + ", none of which could be sought for refunds after a ruling of the Supreme Court " + rb("para. 58") + ".\n"
    "- **What the three cases share** (this page's reading). In each the agency says the seller advertised earnings, did not track what its customers earned, and that such data as existed showed most customers making little or losing. They are three sellers chosen by one agency for its cases, so they do not show how common the pattern is, and none of the allegations was tested at a trial.\n\n")
p.save()

p = Page("concepts/investment-industry-incentives.md")
p.before("### Brokers paid per trade\n",
    "Two further cases by the same agency follow the same lines; the details are on [[day-trading]]. At Online Trading Academy the instructors were, in the agency's words, " + q(OT, 12, "salespeople on commission") + " " + ot("para. 12") + ", and the order forbids the company to call its salespeople " + q(OT, 43, "education counselors") + " " + ot("para. 43") + ". At RagingBull.com the product was a subscription that renewed by itself and was hard to cancel " + rb("para. 16") + ", and the order requires an easy way to cancel " + rb("para. 19") + ".\n\n")
p.save()

p = Page("concepts/finance-video-red-flags.md")
p.before("### A disclaimer that works as part of the pitch\n",
    "- **Three regulator cases, one pattern.** Beside the case against Warrior Trading, the same agency's releases on two other sellers describe earnings advertised by sellers who kept no record of what customers earned: " + q(OT, 13, "OTA does not track the trading results of its customers") + " " + ot("para. 13") + ", and Raging Bull " + q(RB, 15, "did not track its customers' trading results") + " " + rb("para. 15") + ". The second release also quotes customer testimonials of gains made within minutes, which the complaint called not typical " + rb("paras. 14–15") + ". Allegations in agreed cases, never tried. See [[day-trading]].\n\n")
p.save()

p = Page("index.md")
p.line_after("- [[ftc-v-warrior-trading-2022]]:",
    "- [[ftc-online-trading-academy-2020]]: The Federal Trade Commission's press releases on its case against Online Trading Academy, 2020 to 2021: what it alleged about a seller of trading courses, the agreed order and the refunds.\n"
    "- [[ftc-raging-bull-2022]]: The Federal Trade Commission's press releases on its case against RagingBull.com, 2022 to 2023: subscriptions to trading tips, the agreed orders and the refunds.")
p.save()

p = Page("analyses/source-suggestions-2026-12.md")
p.line_after("| [[google-talk-greenblatt-little-book]] | YouTube |",
    "| [[ftc-online-trading-academy-2020]], [[ftc-raging-bull-2022]] | The Federal Trade Commission's own site | Read in the eleventh batch, tier 1, from press releases. The complaints and orders themselves are linked from the releases and have not been read | [[day-trading]], [[finance-video-red-flags]] |")
p.save()

p = Page("overview.md")
p.sub("The wiki rests on 111 sources:", "The wiki rests on 113 sources:")
p.sub("one set of court filings,", "one set of court filings, two sets of a regulator's press releases,")
p.sub("| 1, primary records | 23 | A US regulator's complaint and agreed court order against a seller of day-trading courses: the complaint is allegation, the order and the refunds are of record.",
      "| 1, primary records | 25 | A US regulator's complaint and agreed court order against a seller of day-trading courses: the complaint is allegation, the order and the refunds are of record. The same regulator's press releases on its cases against two other sellers of trading courses and tips.")
p.save()

p = Page("log.md")
p.text = p.text.rstrip("\n") + """

## [2026-12-17] ingest | Eleventh research batch (two sources)

Last batch of the second research stretch.

- Sources: [[ftc-online-trading-academy-2020]] and [[ftc-raging-bull-2022]], each a set of three press releases of the US Federal Trade Commission, captured from its own site.
- Changed: [[day-trading]] (two more cases by the same regulator), [[investment-industry-incentives]], [[finance-video-red-flags]], [[source-suggestions-2026-12]], [[overview]], [[index]].
- Judgment calls. Tier 1 as the agency's own statements of what it alleged, what the orders require and what was paid, with the limits written on each page: a release is a summary and not the complaint or the order, the allegations were not tried, and the agency is a party. The three cases are recorded as one agency's choice of sellers and not as evidence of how common the pattern is.
- Left out: the staff names, the agency's remarks on its own powers, and the temporary orders, which were not captured.
- Not read: the complaints and orders that the releases link to.
"""
DONE.append(p)
for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print("pages written:", len(DONE))
