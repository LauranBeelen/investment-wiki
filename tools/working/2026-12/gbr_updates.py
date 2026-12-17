"""Topic-page updates for the ingest of sif-uk-treaty-effects-2025."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"
S = "sif-uk-treaty-effects-2025"
U = f"[[{S}|SIF UK sheet 2025]]"
UT = f"[[{S}\\|SIF UK sheet 2025]]"
SIF = "[[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]]"
SIFT = "[[sif-treaty-limits-foreign-taxes-2026\\|SIF treaty limits 2026]]"
C24 = "[[estv-circular-24-collective-investment-schemes-2017|ESTV circular 24]]"
IBW = "[[interactive-brokers-website-2026-12|IBKR website 2026]]"
CONFLICT = f"""> [!warning] Conflict
> The treaty overview of 2026 says in one note for eight states that the United Kingdom levies no tax at source: "Brasilien, Hongkong, Irland, Kuwait, Malta, Singapur, das Vereinigte Königreich und Zypern erheben keine Quellensteuer." ({SIF}, para. 108). The mark for that note stands in the dividend columns of the United Kingdom's row ({SIF}, para. 101). The sheet on the agreement, status 1 January 2025, has a British tax at source of 20 percent on the distributions of UK property companies out of their exempt profits, and of 20 percent on interest with many exceptions ({U}, paras. 24–25). Both documents are by the same office. The sheet is the stronger source on this point: it is the detailed document on this one state and names the exception, its rate and its form, where the overview has one sentence for eight states. As the owner agreed, the wiki follows the sheet. On ordinary dividends the two agree.
"""

# ---------------------------------------------------------------- withholding-tax
p = Page("concepts/withholding-tax.md")
p.sub("What they deduct under their own law it has for the United States and for Germany only.",
      "What they deduct under their own law it has for the United States, Germany and the United Kingdom only.")
p.sub("; and the federal sheet on the agreement with Germany, status 1 December 2023, with the tax administration's leaflet on relief from German tax, version of February 2024. Those are Swiss and official.",
      "; the federal sheet on the agreement with Germany, status 1 December 2023, with the tax administration's leaflet on relief from German tax, version of February 2024; and the federal sheet on the agreement with the United Kingdom, status 1 January 2025. Those are Swiss and official.")
p.after("the United Kingdom and Ireland levy no tax at source, and Luxembourg none on interest ([[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]], paras. 108 and 125).",
        " For the United Kingdom the sheet on that agreement has two exceptions; see the section on the United Kingdom below and the callout at its end.")
p.before("## By market\n", f"""### The United Kingdom: nothing on ordinary dividends, 20 percent on property companies

From the State Secretariat for International Finance's sheet on the agreement of 8 December 1977, which states the position on 1 January 2025.

- **Ordinary dividends.** Dividends of companies resident in the United Kingdom "unterliegen gemäss innerstaatlichem Recht keiner Quellensteuer" (in English: are subject to no tax at source under domestic law) ({U}, para. 23). The table has a British tax of 0 and the agreement's 15 beside it ({U}, para. 7).
- **Property companies.** Listed property companies resident in the United Kingdom, which the sheet calls REITs, are exempt from British tax on the profits from their properties, and "Ausschüttungen von Dividenden aus solchen Gewinnen unterliegen jedoch einer britischen Quellensteuer von 20 Prozent." (in English: distributions of dividends out of such profits are, however, subject to a British tax at source of 20 percent) ({U}, para. 24).
- **Under the agreement** that tax is relieved by 5 points to 15, and in full for pension institutions ({U}, paras. 10–11).
- **By refund only.** The relief on such dividends "erfolgt ausschliesslich mittels späterer Rückerstattung und nicht mittels Herabsetzung an der Quelle" (in English: takes place solely by later refund and not by reduction at source) ({U}, para. 38).
- **The route of the form.** The form for an individual is named UK-REIT DT-Individual. Completed, it goes to the cantonal tax authority, which adds its confirmation and passes it to the Federal Tax Administration, and that office sends it to the British tax authority ({U}, paras. 10 and 39).
- **Interest.** 20 percent under British law, with many exceptions: none on British government bonds held by non-residents, on corporate bonds listed on a recognised exchange or on debt that runs for less than a year, and a non-resident can ask a British bank to pay deposit interest without it ({U}, para. 25). The agreement relieves the rest in full, at source or by later refund ({U}, paras. 13 and 32).
- **Time limits and papers** are not in the sheet, which says they are on the British forms or in the British authority's notes on them ({U}, para. 30). A table for Swiss funds as at 1 January 2017 has six years for Great Britain ({C24}, para. 344).
- **In Switzerland.** The sheet has one line on the credit, a pointer to the leaflet on it ({U}, para. 46). The overview gives the credit for the United Kingdom as for every state ({SIF}, paras. 101 and 107).
- **The agreement** was concluded on 8 December 1977 and has been in force since 7 October 1978; the latest protocol to it was concluded on 30 November 2017 and has been in force since 19 July 2019 ({U}, paras. 49–52).
- **The sheet's own caution.** The same words as in the sheets on the United States and Germany: for information, without any guarantee, and the partner state's law is to be checked with its authorities ({U}, para. 47). Its table points to three numbered remarks on dividends where the text has two ({U}, paras. 6, 8, 9, 23 and 24).

{CONFLICT}
""")
p.replace_line("| United Kingdom | ",
    f"| United Kingdom | Nothing under British law on the dividends of UK-resident companies; 20 on the distributions of UK property companies out of exempt profits, and 20 on interest with many exceptions, as at 1 January 2025 ({UT}, paras. 23–25). Under the agreement dividends 15, interest 0 ({SIFT}, para. 101; {UT}, paras. 7, 10 and 13) "
    f"| Ordinary dividends: nothing is deducted. Property distributions: 5 points back by refund only, on a form that goes through the canton and the Federal Tax Administration to the British authority ({UT}, paras. 10, 38 and 39); credit in Switzerland for tax that is levied ({SIFT}, para. 107). Interest: relief in full, at source or by refund ({UT}, para. 32) "
    f"| The overview of 2026 and the sheet of 2025, which differ on whether any tax is levied; see the callout above. The agreement and British sources not read. No time limits |")
p.sub("is in a source for the United States and for Germany only.", "is in a source for the United States, Germany and the United Kingdom only.")
p.sub("The time limits for a reclaim are in no source for the other four markets.",
      "The time limits for a reclaim are in no source for France, the Netherlands and Japan, and for the United Kingdom only in a table for funds as at 1 January 2017.")
p.line_after("- **German law from a Swiss leaflet.**",
    f"- **British law from a Swiss sheet.** That nothing is deducted from ordinary British dividends, and the 20 percent on property companies and on interest, come from a four-page federal sheet with a disclaimer, status 1 January 2025 ({U}, paras. 3 and 47). It gives no time limits, its table counts a remark that the text does not have, and it differs from the treaty overview, as the callout above records.")
p.sub("which is a gap for every market but the United States and Germany.",
      "which is a gap for every market but the United States, Germany and the United Kingdom.")
p.line_after("- **The paper for the German reclaim, and its price at the broker.**",
    "- **A British dividend.** By the sheet, the dividend of a company resident in the United Kingdom arrives without a British deduction. Nothing is then reclaimed and nothing credited, and the Swiss income tax falls on the whole dividend. The exception is what a UK property company pays out of its exempt profits: 20 percent is deducted, 5 points come back only by a refund whose form passes through the canton and the Federal Tax Administration, and the 15 that stay are a matter for the Swiss credit. The sheet goes by where the company is resident and not by where a share is traded. A fund set up in Ireland whose units are traded in London is outside it.")
p.sub("A German dividend arrives net of 26.375 percent unless an exemption is in place, and the 11.375 points above the agreed rate come back only on an application in Germany. See [[backtesting-pitfalls]].",
      "A German dividend arrives net of 26.375 percent unless an exemption is in place, and the 11.375 points above the agreed rate come back only on an application in Germany. A British dividend arrives gross, except the property distributions of a UK REIT, which arrive net of 20 percent. See [[backtesting-pitfalls]].")
p.sub("- **Foreign dividends held directly:** for the United Kingdom, France, the Netherlands and Japan, what is deducted under their own law when a dividend is paid, whether the agreed rate can be had at once, and the time limits and forms for a reclaim.",
      "- **Foreign dividends held directly:** for France, the Netherlands and Japan, what is deducted under their own law when a dividend is paid, whether the agreed rate can be had at once, and the time limits and forms for a reclaim. For the United Kingdom, anything after 1 January 2025 and any British source: the time limits and papers for a reclaim, how a property company's distribution out of exempt profits is told from its other dividends, and what a broker deducts from one.")
p.line_after("- **Funds set up abroad:**",
    f"- **British stamp duty:** the broker's price page says \"UK stamp duty will be applied to all UK share purchases\" ({IBW}, para. 1227). It is not a tax on income and the federal sheet has nothing on it; its rate and its exceptions are in no source.")
p.line_after(f"- [[sif-germany-treaty-effects-2023]]:",
    f"- [[{S}]]: what the United Kingdom deducts, nothing on ordinary dividends and 20 percent on property companies, and how relief is obtained, status 1 January 2025.")
p.save()

# ---------------------------------------------------------------- interactive-brokers
p = Page("entities/interactive-brokers.md")
p.after("what arrives in an account at this broker is in no source.",
        f" For British shares a federal sheet says that British law deducts nothing from the dividends of UK-resident companies, and 20 percent from what UK property companies pay out of their exempt profits ({U}, paras. 23–24).")
p.save()

# ---------------------------------------------------------------- other source pages
p = Page("sources/sif-treaty-limits-foreign-taxes-2026.md")
p.after("The mark stands in the dividend columns of the rows of the United Kingdom and Ireland (paras. 101 and 36).",
        f" For the United Kingdom the sheet on that agreement, read afterwards, has exceptions: see the callout below and [[{S}]].")
p.line_after("- **Aw, Luxembourg's interest.**", "\n" + CONFLICT.replace(f"({SIF}, para. 108)", "(para. 108)").replace(f"({SIF}, para. 101)", "(para. 101)").rstrip("\n") + "\n")
p.after("Whether it holds for every kind of payer and recipient is not said.",
        f" For the United Kingdom it does not, by the sheet on that agreement: property companies' distributions and interest carry 20 percent ({U}, paras. 24–25).")
p.save()
p = Page("sources/estv-circular-24-collective-investment-schemes-2017.md")
p.after("has the first figure and not the second: [[sif-germany-treaty-effects-2023]].",
        f" For Great Britain the annex has a dash for dividends, 20 percent on interest with a relief of 20, and a time limit of six years (para. 344). The sheet on the agreement with the United Kingdom, of 2025, names other forms and gives no time limit: [[{S}]].")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 52 sources:", "The wiki rests on 53 sources:")
p.sub("and three federal overviews of Switzerland's tax treaties, one of the rates for all states, one of the agreement with the United States and one of the agreement with Germany, filed with the leaflet it points to. Another 5 videos and the federal sheet on the tax agreement with the United Kingdom are captured and queued.",
      "and four federal overviews of Switzerland's tax treaties, one of the rates for all states and one each of the agreements with the United States, Germany and the United Kingdom, the one on Germany filed with the leaflet it points to. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 16 |", "| 1, primary records | 17 |")
p.sub("a Swiss account of German rates and procedure, with a disclaimer and a slip in the print, and not the agreement |",
      "a Swiss account of German rates and procedure, with a disclaimer and a slip in the print, and not the agreement. And the federal sheet on the agreement with the United Kingdom, in German, status 1 January 2025: a four-page summary of British rates and forms that disclaims any guarantee and gives no time limits, and not the agreement |")
p.sub("and three federal overviews of the tax treaties, one of them with a leaflet, are the official Swiss sources.",
      "and four federal overviews of the tax treaties, one of them with a leaflet, are the official Swiss sources.")
p.sub("The broker lists a voucher for German shares at EUR 30 per line, and no source says that it is that certificate. What the United Kingdom, France, the Netherlands and Japan deduct under their own law is unread,",
      "The broker lists a voucher for German shares at EUR 30 per line, and no source says that it is that certificate. For the United Kingdom a federal sheet, status 1 January 2025, says that British law deducts nothing from the dividends of UK-resident companies. The exception is the listed property company, whose distributions out of exempt profits carry 20 percent; 5 points come back by refund only, on a form that passes through the canton and the federal tax administration. The treaty overview's one-line note that the United Kingdom levies no tax at source is recorded as a conflict with that sheet, and the sheet is followed. What France, the Netherlands and Japan deduct under their own law is unread,")
p.sub("one sheet on the agreement with the United States and one sheet with a leaflet on the agreement with Germany;",
      "one sheet on the agreement with the United States, one sheet with a leaflet on the agreement with Germany and one sheet on the agreement with the United Kingdom;")
p.sub("what states other than the United States and Germany deduct from a Swiss resident's dividends under their own law",
      "what states other than the United States, Germany and the United Kingdom deduct from a Swiss resident's dividends under their own law")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line(f"- [[{S}]]:", None)
p.line_after("- [[sif-germany-treaty-effects-2023]]:",
    f"- [[{S}]]: The State Secretariat for International Finance's sheet on the effects of the tax agreement with the United Kingdom, status 1 January 2025, in German, with the tax administration's page for the United Kingdom: no British tax at source on ordinary dividends, 20 percent on the distributions of UK property companies with relief to 15 by refund only, 20 on interest with many exceptions, and the forms. Tier 1 as a federal summary; it disclaims any guarantee, gives no time limits, differs from the treaty overview on whether any tax is levied, and is not the agreement.")
p.sub("and for Germany, from a federal sheet of 2023 and a leaflet of 2024 with the reclaim procedure. It is a gap for the other markets.",
      "for Germany, from a federal sheet of 2023 and a leaflet of 2024 with the reclaim procedure, and for the United Kingdom, from a federal sheet of 2025. It is a gap for France, the Netherlands and Japan.")
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.sub("with the leaflet on relief from German tax, of February 2024 ([[sif-germany-treaty-effects-2023]]). Next, as the owner agreed: the federal sheet on the agreement with the United Kingdom, of the same series (www.estv.admin.ch, on its pages for single states). Then: the sheets of that series for France, the Netherlands and Japan;",
      f"with the leaflet on relief from German tax, of February 2024 ([[sif-germany-treaty-effects-2023]]); and the federal sheet on the agreement with the United Kingdom, status 1 January 2025 ([[{S}]]). Next, as the owner agreed: the federal sheet on the agreement with France, of the same series (www.estv.admin.ch, on its pages for single states). Then: the sheets of that series for the Netherlands and Japan; for the United Kingdom, the British tax authority's own guidance on the tax deducted from property companies' distributions, the forms and the time limits, and a source on British stamp duty on share purchases (www.gov.uk);")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.text = p.text.rstrip("\n") + f"""

## [2026-12-10] ingest | federal sheet on the effects of the agreement with the United Kingdom (status 1 January 2025)

- Filed [[{S}]] at tier 1, as the owner confirmed, with its limits: one date, a disclaimer, a Swiss account of British law, no time limits, and a table that counts a remark the text does not have.
- [[withholding-tax]]: a new section on the United Kingdom (no British tax at source on the dividends of UK-resident companies; 20 percent on what UK property companies pay out of exempt profits, relieved to 15 by refund only, on a form that passes through the canton and the Federal Tax Administration; 20 percent on interest with many exceptions); the United Kingdom's row of the table by market rewritten; one reading under "In practice"; gaps and criticisms updated; British stamp duty listed as a gap.
- Conflict recorded, as the owner agreed: the treaty overview of 2026 says in one note that the United Kingdom levies no tax at source, and the sheet has 20 percent on property companies' distributions and on interest. The callout stands on [[withholding-tax]], on the sheet's page and on [[sif-treaty-limits-foreign-taxes-2026]], and names the sheet as the stronger source on this point.
- Pointers on [[interactive-brokers]] and on the page of circular no. 24, whose table for funds has six years for Great Britain. Overview, index and suggestions updated.
- Next, as the owner agreed: the federal sheet on the agreement with France.
"""
DONE.append(p)

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
