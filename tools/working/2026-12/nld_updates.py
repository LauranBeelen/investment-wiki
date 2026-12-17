"""Topic-page updates for the ingest of sif-netherlands-treaty-effects-2022."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"
S = "sif-netherlands-treaty-effects-2022"
N = f"[[{S}|SIF Netherlands sheet 2022]]"
NT = f"[[{S}\\|SIF Netherlands sheet 2022]]"
SIF = "[[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]]"
SIFT = "[[sif-treaty-limits-foreign-taxes-2026\\|SIF treaty limits 2026]]"
DAM = "[[estv-leaflet-da-m-foreign-tax-credit-2020|ESTV leaflet DA-M]]"
DAMT = "[[estv-leaflet-da-m-foreign-tax-credit-2020\\|ESTV leaflet DA-M]]"
IBW = "[[interactive-brokers-website-2026-12|IBKR website 2026]]"

# ---------------------------------------------------------------- withholding-tax
p = Page("concepts/withholding-tax.md")
p.sub("What they deduct under their own law it has for the United States, Germany, the United Kingdom and France only.",
      "What they deduct under their own law it has for the United States, Germany, the United Kingdom, France and the Netherlands only.")
p.sub("; and the federal sheet on the agreement with France, status 1 January 2022. Those are Swiss and official.",
      "; the federal sheet on the agreement with France, status 1 January 2022; and the federal sheet on the agreement with the Netherlands, status 1 January 2022. Those are Swiss and official.")
p.after("which is under the ceiling; see the section on France below.",
        " For the Netherlands the sheet on that agreement has a Dutch tax of 15 percent, which equals the ceiling; see the section on the Netherlands below.")
p.before("## By market\n", f"""### The Netherlands: 15 percent, which is what the agreement allows

From the State Secretariat for International Finance's sheet on the agreement of 26 February 2010, which states the position on 1 January 2022.

- **The rate.** The Dutch dividend tax, which the sheet names by its Dutch word *Dividendbelasting*, is 15 percent ({N}, paras. 12–14).
- **No relief for an individual.** The table has three rows for dividends. For a company with a holding from 10 percent and for pension institutions and social insurance the 15 is relieved in full. For all others (*Übrige*) the relief is a hyphen and 15 is left ({N}, paras. 12–14).
- **Nothing to reclaim, as this page reads it.** The Dutch tax on an individual's dividend equals what the agreement leaves the Netherlands, 15 percent ({SIF}, para. 64). The credit leaflet's worked example has a natural person with Dutch shares and says "Die nicht rückforderbare niederländische Quellensteuer beträgt 15 %" (in English: the Dutch tax at source that cannot be reclaimed is 15 %) ({DAM}, para. 55). The sheet has no sentence that says so.
- **Relief and refund, for those who are entitled.** Relief at source can be applied for down to what the agreement leaves, and tax already levied can be refunded afterwards. "Die Frist für die Beantragung der Rückerstattung beträgt fünf Jahre." (in English: the time limit for applying for the refund is five years) ({N}, paras. 22 and 25). For holdings under 10 percent the sheet names the Dutch form IB 92 Universeel, from the Dutch tax authority's website, and says that a form from the former agreement, R-NL 1 (810), is also in use ({N}, paras. 23 and 26).
- **Interest.** "Zinsen unterliegen in den Niederlanden keiner Quellensteuer." (in English: interest is subject to no tax at source in the Netherlands) ({N}, para. 20). Interest from certain hybrid loans is treated as dividends, and profit-sharing bonds carry the 15 percent ({N}, paras. 16 and 20).
- **In Switzerland.** The sheet has one line on the credit, a pointer to the leaflet on it ({N}, para. 28). The overview gives the credit for the Netherlands as for every state ({SIF}, paras. 64 and 107).
- **No Swiss form.** The tax administration's page for the Netherlands lists one form, for a person resident abroad who reclaims the Swiss withholding tax ({N}, para. 60), and its list of reclaim forms by state does not name the Netherlands ({SIF}, paras. 194–210).
- **The agreement** is of 26 February 2010 and has been in force since 9 November 2011. A protocol that amends it has been in force since 30 November 2020 ({N}, paras. 31–34).
- **The sheet's own caution.** The same words as in the other sheets of the series: for information, without any guarantee, and the partner state's law is to be checked with its authorities ({N}, para. 29). It was almost five years old when it was read, and its contents name two forms that the file does not contain ({N}, paras. 3 and 7–8).

""")
p.replace_line("| Netherlands | ",
    f"| Netherlands | 15 under Dutch law, as at 1 January 2022, which is what the agreement allows; no Dutch tax at source on interest ({NT}, paras. 14 and 20; {SIFT}, para. 64) "
    f"| Nothing to reclaim for an individual, as this page reads the sheet's row and the credit leaflet's example ({NT}, para. 14; {DAMT}, para. 55). Credit in Switzerland ({SIFT}, para. 107). For those entitled to relief: the Dutch form IB 92 Universeel, and five years for a refund ({NT}, paras. 23 and 25) "
    f"| The overview of 2026, the sheet of 2022 and the leaflet's example of 2020, which agree. The agreement and Dutch sources not read |")
p.sub("is in a source for the United States, Germany, the United Kingdom and France only.", "is in a source for the United States, Germany, the United Kingdom, France and the Netherlands only.")
p.sub("The time limits for a reclaim are in no source for the Netherlands and Japan, and for the United Kingdom only in a table for funds as at 1 January 2017.",
      "The time limits for a reclaim are in no source for Japan, and for the United Kingdom only in a table for funds as at 1 January 2017.")
p.line_after("- **French law from a Swiss sheet of 2022.**",
    f"- **Dutch law from a Swiss sheet of 2022.** The 15 percent and the five years come from a two-page federal sheet with a disclaimer, status 1 January 2022 ({N}, paras. 3 and 29). That an individual has nothing to reclaim is this page's reading of one table row, supported by the credit leaflet's example, and not a sentence of the sheet. The sheet names a form for holdings under 10 percent without saying who in that group can claim, and its contents name two forms that the file does not contain ({N}, paras. 23 and 7–8).")
p.sub("which is a gap for every market but the United States, Germany, the United Kingdom and France.",
      "which is a gap for every market but the United States, Germany, the United Kingdom, France and the Netherlands.")
p.line_after("- **A French dividend.**",
    f"- **A Dutch dividend.** By the sheet, 15 percent is deducted, and that is what the agreement leaves the Netherlands. As this page reads it, nothing is reclaimed in the Netherlands and no form is needed there, and the whole 15 is a matter for the Swiss credit. It is the case of the tax administration's own example, in which CHF 140.10 of CHF 361.50 of Dutch tax is credited because a share of the person's debt interest is set against the dividend first ({DAM}, paras. 55 and 67). The sheet speaks of the Dutch tax and of Dutch companies. Shares that are traded in Amsterdam of a company resident in another state are not a case in it.")
p.sub("and net of a higher rate, which no source names, where it was not. See [[backtesting-pitfalls]].",
      "and net of a higher rate, which no source names, where it was not. A Dutch dividend arrives net of 15 percent. See [[backtesting-pitfalls]].")
p.sub("- **Foreign dividends held directly:** for the Netherlands and Japan, what is deducted under their own law when a dividend is paid, whether the agreed rate can be had at once, and the time limits and forms for a reclaim.",
      "- **Foreign dividends held directly:** for Japan, what is deducted under its own law when a dividend is paid, whether the agreed rate can be had at once, and the time limits and forms for a reclaim. For the Netherlands, anything after 1 January 2022 and any Dutch source: whether 15 percent is what is deducted from every dividend of a Dutch company, and which paper proves the Dutch tax for the Swiss credit.")
p.after("and whether it passes a certificate of residence on to a French paying agent, is in no source.",
        f" Its lists of voucher and reclaim requests do not name Dutch shares ({IBW}, paras. 1519–1531).")
p.line_after("- [[sif-france-treaty-effects-2022]]:",
    f"- [[{S}]]: what the Netherlands deduct, 15 percent with no relief for an individual, the form and the five years for those entitled to relief, status 1 January 2022.")
p.save()

# ---------------------------------------------------------------- interactive-brokers
p = Page("entities/interactive-brokers.md")
p.after("whether this broker passes such a certificate on is in no source.",
        f" For Dutch shares a federal sheet, status 1 January 2022, has a Dutch tax of 15 percent, which is what the agreement allows, with no relief for an individual ({N}, para. 14); the broker's lists of voucher and reclaim requests do not name Dutch shares ({IBW}, paras. 1519–1531).")
p.save()

# ---------------------------------------------------------------- other source pages
p = Page("sources/estv-leaflet-da-m-foreign-tax-credit-2020.md")
p.sub("What the Netherlands deduct under their own law is in no source the wiki has read.",
      f"The federal sheet on the agreement with the Netherlands, read afterwards, has a Dutch tax of 15 percent and no relief for recipients other than companies with holdings, pension institutions and social insurance: [[{S}]].")
p.save()
p = Page("sources/estv-circular-24-collective-investment-schemes-2017.md")
p.after("and 12.8 percent for natural persons: [[sif-france-treaty-effects-2022]].",
        f" For the Netherlands the annex has 15 percent on dividends, a relief of 0 and no form or time limit (para. 344). The sheet on the agreement with the Netherlands, of 2022, has the same 15 percent, with relief only for companies with holdings, pension institutions and social insurance: [[{S}]].")
p.save()
p = Page("sources/sif-treaty-limits-foreign-taxes-2026.md")
p.after("The Netherlands is not on the list (paras. 194–210).",
        f" The administration's page for the Netherlands lists no form for a Swiss resident either, and the sheet on that agreement names a Dutch form: [[{S}]].")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 54 sources:", "The wiki rests on 55 sources:")
p.sub("and five federal overviews of Switzerland's tax treaties, one of the rates for all states and one each of the agreements with the United States, Germany, the United Kingdom and France, the one on Germany filed with the leaflet it points to. Another 5 videos and the federal sheet on the tax agreement with the Netherlands are captured and queued.",
      "and six federal overviews of Switzerland's tax treaties, one of the rates for all states and one each of the agreements with the United States, Germany, the United Kingdom, France and the Netherlands, the one on Germany filed with the leaflet it points to. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 18 |", "| 1, primary records | 19 |")
p.sub("was almost five years old when read and names no rate for an individual without a form, and not the agreement |",
      "was almost five years old when read and names no rate for an individual without a form, and not the agreement. And the federal sheet on the agreement with the Netherlands, in German, status 1 January 2022: a two-page summary of the Dutch tax and the procedure that disclaims any guarantee, and not the agreement |")
p.sub("and five federal overviews of the tax treaties, one of them with a leaflet, are the official Swiss sources.",
      "and six federal overviews of the tax treaties, one of them with a leaflet, are the official Swiss sources.")
p.sub("is recorded as a conflict with that sheet for France. What the Netherlands and Japan deduct under their own law is unread,",
      "is recorded as a conflict with that sheet for France. For the Netherlands a federal sheet, status 1 January 2022, has a Dutch tax of 15 percent, which is what the agreement allows. The wiki reads that as nothing to reclaim for an individual, in line with the tax administration's own example of a person with Dutch shares. What Japan deducts under its own law is unread,")
p.sub("one sheet each on the agreements with the United Kingdom and France;",
      "one sheet each on the agreements with the United Kingdom, France and the Netherlands;")
p.sub("what states other than the United States, Germany, the United Kingdom and France deduct from a Swiss resident's dividends under their own law",
      "what states other than the United States, Germany, the United Kingdom, France and the Netherlands deduct from a Swiss resident's dividends under their own law")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line(f"- [[{S}]]:", None)
p.line_after("- [[sif-france-treaty-effects-2022]]:",
    f"- [[{S}]]: The State Secretariat for International Finance's sheet on the effects of the tax agreement with the Netherlands, status 1 January 2022, in German, with the tax administration's page for the Netherlands: a Dutch dividend tax of 15 percent, relieved in full for companies with holdings and for pension institutions and not at all for others, no tax at source on interest, a Dutch form and five years for a refund. Tier 1 as a federal summary; it disclaims any guarantee, was almost five years old when read, has no sentence on private shareholders, and is not the agreement.")
p.sub("for the United Kingdom, from a federal sheet of 2025, and for France, from a federal sheet of 2022. It is a gap for the Netherlands and Japan.",
      "for the United Kingdom, from a federal sheet of 2025, and for France and the Netherlands, from federal sheets of 2022. It is a gap for Japan.")
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.sub("; and the federal sheet on the agreement with France, status 1 January 2022 ([[sif-france-treaty-effects-2022]]). Next, as the owner agreed: the federal sheet on the agreement with the Netherlands, of the same series (www.estv.admin.ch, on its pages for single states). Then: the sheet of that series for Japan; for France,",
      f"; the federal sheet on the agreement with France, status 1 January 2022 ([[sif-france-treaty-effects-2022]]); and the federal sheet on the agreement with the Netherlands, status 1 January 2022 ([[{S}]]). Next, as the owner agreed: the federal sheet on the agreement with Japan, of the same series (www.estv.admin.ch, on its pages for single states). Then: the sheets of that series for Ireland and Luxembourg, which cover what those states deduct from a Swiss holder and not what a fund there loses on the dividends it receives; for the Netherlands, a Dutch source on the dividend tax and the form IB 92 Universeel (the Dutch tax authority, www.belastingdienst.nl, which is not yet allowed in the environment); for France,")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.text = p.text.rstrip("\n") + f"""

## [2026-12-10] ingest | federal sheet on the effects of the agreement with the Netherlands (status 1 January 2022)

- Filed [[{S}]] at tier 1, as the owner confirmed, with its limits: an old date, a disclaimer, a Swiss account of Dutch law, no sentence on private shareholders and loose editing.
- [[withholding-tax]]: a new section on the Netherlands (a Dutch dividend tax of 15 percent; relief in full for companies with holdings from 10 percent and for pension institutions and social insurance, none for others; no tax at source on interest; the Dutch form IB 92 Universeel and five years for a refund); the Netherlands' row of the table by market rewritten; one reading under "In practice"; gaps and criticisms updated.
- Carried as the wiki's own reading, as the owner approved: an individual has nothing to reclaim in the Netherlands, because the Dutch tax equals what the agreement allows. It rests on the sheet's row for other recipients and on the credit leaflet's example, which has 15 percent of Dutch tax that cannot be reclaimed.
- No conflict: the sheet agrees with the treaty overview, with the credit leaflet's example and with the table for funds in circular no. 24.
- Pointers on [[interactive-brokers]], whose fee lists for vouchers and reclaims do not name Dutch shares, and on the pages of the credit leaflet, of circular no. 24 and of the treaty overview. Overview, index and suggestions updated.
- Next, as the owner agreed: the federal sheet on the agreement with Japan.
"""
DONE.append(p)

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
