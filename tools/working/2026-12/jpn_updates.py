"""Topic-page updates for the ingest of sif-japan-treaty-effects-2023."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"
S = "sif-japan-treaty-effects-2023"
J = f"[[{S}|SIF Japan sheet 2023]]"
JT = f"[[{S}\\|SIF Japan sheet 2023]]"
SIF = "[[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]]"
SIFT = "[[sif-treaty-limits-foreign-taxes-2026\\|SIF treaty limits 2026]]"
ORD = "[[swiss-foreign-tax-credit-ordinance-2024|Foreign Tax Credit Ordinance 2024]]"
IBW = "[[interactive-brokers-website-2026-12|IBKR website 2026]]"

# ---------------------------------------------------------------- withholding-tax
p = Page("concepts/withholding-tax.md")
p.sub("What they deduct under their own law it has for the United States, Germany, the United Kingdom, France and the Netherlands only.",
      "What they deduct under their own law it has for the United States, Germany, the United Kingdom, France, the Netherlands and Japan only.")
p.sub("; and the federal sheet on the agreement with the Netherlands, status 1 January 2022. Those are Swiss and official.",
      "; the federal sheet on the agreement with the Netherlands, status 1 January 2022; and the federal sheet on the agreement with Japan, status 1 June 2023. Those are Swiss and official.")
p.after("which equals the ceiling; see the section on the Netherlands below.",
        " For Japan the sheet on that agreement has 15.315 percent on certain dividends of listed companies, which is above the ceiling of 10; see the section on Japan below.")
p.before("## By market\n", f"""### Japan: 15.315 percent on listed shares, 10 with an application handed in beforehand

From the State Secretariat for International Finance's sheet on the agreement of 19 January 1971, which states the position on 1 June 2023.

- **The rate under Japanese law.** The table has a Japanese tax on dividends of 20 percent ({J}, para. 15). A remark adds that under Japanese domestic law "gewisse Dividenden börsenkotierter Gesellschaften" (in English: certain dividends of listed companies) carry 15 percent from 1 January 2014, which is 15.315 percent with a surcharge of 2.1 percent ({J}, para. 25). It does not say which dividends those are.
- **What the agreement leaves.** Nothing for companies with at least 10 percent of the votes and for pension institutions, and 10 percent in all other cases ({J}, paras. 16–18). The overview has the same 10 ({SIF}, para. 41).
- **Relief at source as a rule.** "In der Regel erfolgt die Entlastung von der japanischen Steuer an der Quelle." (in English: as a rule the relief from the Japanese tax is given at source) ({J}, para. 32).
- **An application before the due date, for each company.** "Vor Fälligkeit der Einkünfte ist für jeden Schuldner ein Entlastungsantrag zu stellen" (in English: before the income falls due an application for relief is to be made for each debtor), on the Japanese form 1 for dividends, and "Die Anträge sind im Doppel direkt dem japanischen Schuldner oder seiner Zahlstelle einzureichen." (in English: the applications are to be handed in in duplicate directly to the Japanese debtor or its paying agent) ({J}, para. 34).
- **No confirmation by the canton for the 10 percent.** The cantonal tax authorities confirm residence only where a complete exemption from the Japanese tax is applied for ({J}, para. 35). A further form, number 17, is enclosed only where the relief is complete ({J}, para. 37).
- **How often.** For registered securities a new application is due only when the details have changed. For bearer securities one is due for each due date ({J}, para. 36).
- **The refund.** It "ist nur vorgesehen für Fälle, in denen mangels eines Entlastungsantrags die volle japanische Steuer abgezogen worden ist" (in English: is provided only for cases in which, for lack of an application for relief, the full Japanese tax has been deducted) ({J}, para. 32). It is claimed with the Japanese form 11, with an application for relief for future due dates enclosed ({J}, para. 39). The sheet gives no time limit and does not say where form 11 is sent.
- **The excess, as this page reads it.** Where 15.315 percent was deducted from a listed company's dividend, 5.315 points are above the 10 the agreement leaves Japan, and those are what a refund can bring back. On a dividend of JPY 100,000 that is JPY 5,315. The sheet has both figures and not the sum ({J}, paras. 18 and 25).
- **Interest.** From 1 January 2023 the agreement frees interest from Japanese tax, with some exceptions at 10 percent ({J}, paras. 22 and 30). Japanese law has 15.315 percent on bank and bond interest paid to non-residents and 20.42 percent on loan interest, surcharge included ({J}, para. 28).
- **In Switzerland.** The sheet has one line on the credit, a pointer to the leaflet on it ({J}, para. 40). The overview gives the credit for Japan as for every state ({SIF}, paras. 41 and 107).
- **The forms.** The tax administration's page for Japan lists the Japanese forms 1, 2, 3, 9, 11 and 17 for persons resident in Switzerland ({J}, paras. 67–72).
- **The agreement** is of 19 January 1971 and has been in force since 26 December 1971. A protocol of 16 July 2021 that amends it has been in force since 30 November 2022 ({J}, paras. 43–46).
- **The sheet's own caution.** The same words as in the other sheets of the series: for information, without any guarantee, and the partner state's law is to be checked with its authorities ({J}, para. 41). It was three and a half years old when it was read, and its contents name pages with translations of the forms that the file does not contain ({J}, paras. 3 and 7–10).

""")
p.replace_line("| Japan | ",
    f"| Japan | Under Japanese law, as at 1 June 2023: 20 in the sheet's table, and 15.315 on certain dividends of listed companies. Under the agreement 10, at source where an application was handed in before the due date. Interest free from 2023, with exceptions at 10 ({JT}, paras. 15, 18, 22, 25 and 32; {SIFT}, para. 41) "
    f"| The excess, 5.315 points on a listed share as this page reads it, by refund in Japan with form 11; no time limit given ({JT}, paras. 32 and 39). Credit in Switzerland ({SIFT}, para. 107) "
    f"| The overview of 2026 and the sheet of 2023, which agree. The agreement and Japanese sources not read |")
p.sub("is in a source for the United States, Germany, the United Kingdom, France and the Netherlands only.",
      "is in a source for the United States, Germany, the United Kingdom, France, the Netherlands and Japan only.")
p.sub("The time limits for a reclaim are in no source for Japan, and for the United Kingdom only in a table for funds as at 1 January 2017.",
      "The time limit for a reclaim in Japan is in no source, since the sheet on that agreement gives none. For the United Kingdom the time limits are only in a table for funds as at 1 January 2017.")
p.line_after("- **Dutch law from a Swiss sheet of 2022.**",
    f"- **Japanese law from a Swiss sheet of 2023.** The 15.315 percent, the application before the due date and the refund come from a three-page federal sheet with a disclaimer, status 1 June 2023 ({J}, paras. 3 and 41). It says that certain dividends of listed companies carry the 15.315 percent and not which, gives no time limit for a refund, and names in its contents pages that the file does not contain ({J}, paras. 25, 39 and 7–10). The 5.315 points are this page's subtraction.")
p.sub("First, what the other state deducts under its own law, which is a gap for every market but the United States, Germany, the United Kingdom, France and the Netherlands.",
      "First, what the other state deducts under its own law, which the wiki has from Swiss federal sheets for the United States, Germany, the United Kingdom, France, the Netherlands and Japan, and for no other state.")
p.line_after("- **A Dutch dividend.**",
    f"- **A Japanese dividend.** By the sheet, 10 percent is what the agreement leaves Japan, and it is had at source where an application on form 1 reached the Japanese company or its paying agent before the dividend fell due. Without one the full Japanese tax is deducted, which the sheet gives as 15.315 percent for certain dividends of listed companies, and the excess comes back only on form 11 ({J}, paras. 18, 25, 32, 34 and 39). The ordinance credits tax that cannot be reclaimed and was levied in line with the agreement ({ORD}, para. 43). As this page reads the two together, the Swiss credit counts 10 percent, and the 5.315 points depend on the refund in Japan. How an application for each company reaches a Japanese paying agent from an account at a broker abroad is said neither by the sheet nor by the broker.")
p.sub("A Dutch dividend arrives net of 15 percent. See [[backtesting-pitfalls]].",
      "A Dutch dividend arrives net of 15 percent. A listed Japanese company's dividend arrives net of 10 percent where an application for relief reached the payer before the due date, and net of 15.315 percent where it did not, if it is one of the dividends the sheet's remark means. See [[backtesting-pitfalls]].")
p.after("once 31 December of the second year after the payment has passed.",
        " For a Japanese dividend it is the 5.315 points where no refund is obtained; the time limit for one is in no source.")
p.sub("- **Foreign dividends held directly:** for Japan, what is deducted under its own law when a dividend is paid, whether the agreed rate can be had at once, and the time limits and forms for a reclaim.",
      "- **Foreign dividends held directly:** for Japan, anything after 1 June 2023 and any Japanese source: which dividends of listed companies carry 15.315 percent and until when the surcharge runs, the time limit for a refund and where form 11 is sent, and how an application for relief reaches a Japanese company or its paying agent when the shares are held through a broker abroad.")
p.after(f"Its lists of voucher and reclaim requests do not name Dutch shares ({IBW}, paras. 1519–1531).",
        f" They do not name Japanese shares either, and stand under a heading for Europe, the Middle East and Africa ({IBW}, paras. 1518–1531); whether the broker hands an application for relief to a Japanese paying agent is in no source.")
p.line_after("- [[sif-netherlands-treaty-effects-2022]]:",
    f"- [[{S}]]: what Japan deducts, 15.315 percent on certain dividends of listed companies and 10 under the agreement, the application handed in before the due date and the refund with form 11, status 1 June 2023.")
p.save()

# ---------------------------------------------------------------- interactive-brokers
p = Page("entities/interactive-brokers.md")
p.after(f"the broker's lists of voucher and reclaim requests do not name Dutch shares ({IBW}, paras. 1519–1531).",
        f" For Japanese shares a federal sheet, status 1 June 2023, has 15.315 percent on certain dividends of listed companies under Japanese law and 10 percent under the agreement, given at source where an application for relief was handed to the Japanese company or its paying agent before the due date ({J}, paras. 18, 25 and 34); whether this broker hands such an application on is in no source, and its lists of voucher and reclaim requests do not name Japanese shares ({IBW}, paras. 1518–1531).")
p.save()

# ---------------------------------------------------------------- other source pages
p = Page("sources/sif-treaty-limits-foreign-taxes-2026.md")
p.after("and the sheet on that agreement names a Dutch form: [[sif-netherlands-treaty-effects-2022]].",
        f" For Japan the sheet on that agreement names the Japanese forms and says that relief is as a rule given at source, on an application handed in before the due date: [[{S}]].")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 55 sources:", "The wiki rests on 56 sources:")
p.sub("and six federal overviews of Switzerland's tax treaties, one of the rates for all states and one each of the agreements with the United States, Germany, the United Kingdom, France and the Netherlands, the one on Germany filed with the leaflet it points to. Another 5 videos and the federal sheet on the tax agreement with Japan are captured and queued.",
      "and seven federal overviews of Switzerland's tax treaties, one of the rates for all states and one each of the agreements with the United States, Germany, the United Kingdom, France, the Netherlands and Japan, the one on Germany filed with the leaflet it points to. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 19 |", "| 1, primary records | 20 |")
p.sub("a two-page summary of the Dutch tax and the procedure that disclaims any guarantee, and not the agreement |",
      "a two-page summary of the Dutch tax and the procedure that disclaims any guarantee, and not the agreement. And the federal sheet on the agreement with Japan, in German, status 1 June 2023: a three-page summary of the Japanese tax and the procedure that disclaims any guarantee and gives no time limit for a refund, and not the agreement |")
p.sub("and six federal overviews of the tax treaties, one of them with a leaflet, are the official Swiss sources.",
      "and seven federal overviews of the tax treaties, one of them with a leaflet, are the official Swiss sources.")
p.sub("What Japan deducts under its own law is unread, and so is what the broker deducts from the dividends of shares outside the United States.",
      "For Japan a federal sheet, status 1 June 2023, has 15.315 percent on certain dividends of listed companies under Japanese law and 10 percent under the agreement, which is given at source where an application was handed to the Japanese company or its paying agent before the dividend fell due; otherwise the excess is claimed back in Japan, and the sheet gives no time limit for that. What the broker deducts from the dividends of shares outside the United States is unread.")
p.sub("one sheet each on the agreements with the United Kingdom, France and the Netherlands;",
      "one sheet each on the agreements with the United Kingdom, France, the Netherlands and Japan;")
p.sub("what states other than the United States, Germany, the United Kingdom, France and the Netherlands deduct from a Swiss resident's dividends under their own law",
      "what states other than the United States, Germany, the United Kingdom, France, the Netherlands and Japan deduct from a Swiss resident's dividends under their own law")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line(f"- [[{S}]]:", None)
p.line_after("- [[sif-netherlands-treaty-effects-2022]]:",
    f"- [[{S}]]: The State Secretariat for International Finance's sheet on the effects of the tax agreement with Japan, status 1 June 2023, in German, with the tax administration's page for Japan: a Japanese tax on dividends of 20 percent, 15.315 on certain dividends of listed companies, relieved to 10 for an ordinary shareholder, as a rule at source on an application handed to the Japanese company or its paying agent before the due date, with a refund on form 11 otherwise. Tier 1 as a federal summary; it disclaims any guarantee, was three and a half years old when read, gives no time limit for a refund, and is not the agreement.")
p.sub("and for France and the Netherlands, from federal sheets of 2022. It is a gap for Japan.",
      "for France and the Netherlands, from federal sheets of 2022, and for Japan, from a federal sheet of 2023.")
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.sub("; and the federal sheet on the agreement with the Netherlands, status 1 January 2022 ([[sif-netherlands-treaty-effects-2022]]). Next, as the owner agreed: the federal sheet on the agreement with Japan, of the same series (www.estv.admin.ch, on its pages for single states). Then: the sheets of that series for Ireland and Luxembourg, which cover what those states deduct from a Swiss holder and not what a fund there loses on the dividends it receives; for the Netherlands,",
      f"; the federal sheet on the agreement with the Netherlands, status 1 January 2022 ([[sif-netherlands-treaty-effects-2022]]); and the federal sheet on the agreement with Japan, status 1 June 2023 ([[{S}]]). Next, as the owner agreed: the federal sheet on the agreement with Ireland, of the same series (www.estv.admin.ch, on its pages for single states). Then: the sheet of that series for Luxembourg; both cover what those states deduct from a Swiss holder and not what a fund there loses on the dividends it receives; for Japan, a Japanese source on which dividends of listed companies carry 15.315 percent, on the surcharge and on the time limit for a refund (the Japanese tax authority, www.nta.go.jp, which is not yet allowed in the environment); for the Netherlands,")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.text = p.text.rstrip("\n") + f"""

## [2026-12-10] ingest | federal sheet on the effects of the agreement with Japan (status 1 June 2023)

- Filed [[{S}]] at tier 1, as the owner confirmed, with its limits: a date of 2023, a disclaimer, a Swiss account of Japanese law, a rate for listed shares that is only half-stated, no time limit for a refund and loose editing.
- [[withholding-tax]]: a new section on Japan (a Japanese tax of 20 percent in the table and 15.315 percent on certain dividends of listed companies; 10 percent left by the agreement for an ordinary shareholder; relief as a rule at source, on an application on form 1 handed to the Japanese company or its paying agent before the due date; a refund on form 11 otherwise); Japan's row of the table by market rewritten; one reading under "In practice"; gaps and criticisms updated. With this the page has, for each of the seven markets the owner chose, what is deducted there.
- Carried as the wiki's own reading, as the owner approved: on a listed share from which 15.315 percent was deducted, 5.315 points are above what the agreement leaves Japan. The sheet has both figures and not the sum.
- No conflict: the sheet agrees with the treaty overview of 2026 on dividends, holdings, pension institutions, interest and royalties, and with the reclaim-forms page on what is refunded.
- Pointers on [[interactive-brokers]], whose lists of voucher and reclaim requests do not name Japanese shares, and on the treaty overview's page. Overview, index and suggestions updated.
- Next, as the owner agreed: the federal sheet on the agreement with Ireland.
"""
DONE.append(p)

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
