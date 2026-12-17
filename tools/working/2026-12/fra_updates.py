"""Topic-page updates for the ingest of sif-france-treaty-effects-2022."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"
S = "sif-france-treaty-effects-2022"
F = f"[[{S}|SIF France sheet 2022]]"
FT = f"[[{S}\\|SIF France sheet 2022]]"
SIF = "[[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]]"
SIFT = "[[sif-treaty-limits-foreign-taxes-2026\\|SIF treaty limits 2026]]"
C24 = "[[estv-circular-24-collective-investment-schemes-2017|ESTV circular 24]]"
IBW = "[[interactive-brokers-website-2026-12|IBKR website 2026]]"
TAIL = "Both are federal documents. The sheet is the stronger source on this point: it is the detailed document on this one state and gives the French rate for natural persons, where the page has one general sentence for all states. It is also the older of the two, status 1 January 2022, and no French source was read. The wiki follows the sheet for France and keeps the general sentence for the other states."
CONFLICT = f"""> [!warning] Conflict
> The tax administration's page on the reclaim forms says that where both states may tax, "Der Erstattungsanspruch beschränkt sich auf jenen Teil der Quellensteuer, der höher ist als die im Doppelbesteuerungsabkommen vereinbarte maximale Quellensteuer." (in English: the claim to a refund is limited to the part of the tax at source that is higher than the maximum tax at source agreed in the double taxation agreement) ({SIF}, para. 192). For France the agreed maximum on dividends is 15 percent ({SIF}, para. 27). The sheet on the agreement with France has a refund that goes below it: of "der Differenz zwischen 12,8% und dem höheren zurückbehaltenen Betrag" (in English: the difference between 12.8% and the higher amount retained) ({F}, para. 66), with 12.8 percent as what is left for a natural person ({F}, para. 16). {TAIL}
"""

# ---------------------------------------------------------------- withholding-tax
p = Page("concepts/withholding-tax.md")
p.sub("What they deduct under their own law it has for the United States, Germany and the United Kingdom only.",
      "What they deduct under their own law it has for the United States, Germany, the United Kingdom and France only.")
p.sub("; and the federal sheet on the agreement with the United Kingdom, status 1 January 2025. Those are Swiss and official.",
      "; the federal sheet on the agreement with the United Kingdom, status 1 January 2025; and the federal sheet on the agreement with France, status 1 January 2022. Those are Swiss and official.")
p.after("see the section on the United Kingdom below and the callout at its end.",
        " For France the sheet on that agreement has 12.8 percent for a natural person, which is under the ceiling; see the section on France below.")
p.after("on forms that the tax administration lists by state ([[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]], paras. 191–193).",
        " For France the sheet on that agreement has a refund that goes below the agreed maximum; see the callout at the end of the section on France.")
p.before("## By market\n", f"""### France: 12.8 percent for a natural person, with a form handed in before the dividend

From the State Secretariat for International Finance's sheet on the agreement of 9 September 1966, which states the position on 1 January 2022.

- **The rate for a natural person.** The table has a French tax on dividends of 12.8 percent as the general rule for natural persons, a relief of 0 and 12.8 left ({F}, para. 16). That is under the 15 percent the agreement allows France ({SIF}, para. 27).
- **Legal persons.** 30 percent until 2019, 28 in 2020, 26.5 in 2021 and 25 from 1 January 2022, relieved to 15, and to nothing on holdings from 10 percent ({F}, paras. 19–27).
- **At payment, with a form in beforehand.** The footnote to the 12.8: "Um eine Dividende mit einem Rückbehalt von 12,8% zu erhalten, kann der Gläubiger das vereinfachte Verfahren anwenden" (in English: to receive a dividend with a retention of 12.8%, the creditor can use the simplified procedure) ({F}, para. 66). For that procedure "genügt es, ein bestätigtes Formular 5000 vor der Fälligkeit der Dividende einzureichen, ohne dabei das Formular 5001 beilegen zu müssen" (in English: it is enough to hand in a confirmed form 5000 before the dividend falls due, without having to enclose form 5001) ({F}, para. 42). Form 5000 is the French certificate of residence (*Wohnsitzbescheinigung*), and the procedure is applied to Swiss natural persons from 1 September 2010 ({F}, paras. 38 and 43).
- **The certificate.** The cantonal tax authority confirms it, and asks for the number of securities held and the names of the companies that pay the dividends ({F}, paras. 44 and 55). It is valid for one calendar year, and each paying agent gets it, a copy of a certified one being enough ({F}, para. 51).
- **Otherwise more is deducted.** Where the forms were not handed in before the due date, the debtor or the paying agent pays out "unter Abzug der vollen Steuer nach internem Recht Frankreichs" (in English: less the full tax under France's domestic law) ({F}, para. 50). The sheet gives no rate for a natural person in that case ({F}, paras. 50 and 66).
- **The refund.** "Wird die Dividende mit einem höheren Rückbehalt ausbezahlt, kann die Rückerstattung der Differenz zwischen 12,8% und dem höheren zurückbehaltenen Betrag in Frankreich mittels ordentlichem Verfahren beantragt werden" (in English: if the dividend is paid out with a higher retention, the refund of the difference between 12.8% and the higher amount retained can be applied for in France by the ordinary procedure) ({F}, para. 66). The ordinary procedure uses form 5001 with form 5000 ({F}, para. 46).
- **The route.** Every application goes to the cantonal tax authority, which confirms it and sends it back. The applicant passes it to the French paying agent, or sends a refund application to a French tax office whose address the sheet gives ({F}, paras. 55–58).
- **The time limit.** A refund application must reach the French authority "spätestens am 31. Dezember des zweiten Jahres zugehen, das auf das Inkasso der Erträge folgt" (in English: at the latest on 31 December of the second year that follows the collection of the income), or the claim lapses ({F}, para. 62). A table for Swiss funds as at 1 January 2017 has two years for France ({C24}, para. 344).
- **The papers.** The original of a tax certificate of the paying office that withheld the tax, with the amounts and dates of its payments to the French tax administration and a confirmation that it has not refunded the tax itself ({F}, para. 63).
- **Interest.** No French tax ({F}, para. 28).
- **In Switzerland.** The sheet has one line on the credit, a pointer to the leaflet on it ({F}, para. 64). The overview gives the credit for France as for every state ({SIF}, paras. 27 and 107).
- **The agreement** is of 9 September 1966 and has been in force since 26 July 1967. An additional agreement concluded on 27 June 2023 has been in force since 24 July 2025, which is after the sheet's status; what it changes was not read ({F}, paras. 68–72).
- **The sheet's own caution.** The same words as in the other sheets of the series: for information, without any guarantee, and the partner state's law is to be checked with its authorities ({F}, para. 65). It was almost five years old when it was read, and its contents and one of its section headings do not match its text ({F}, paras. 3, 4–11 and 32–36).

{CONFLICT}
""")
p.replace_line("| France | ",
    f"| France | 12.8 on a natural person's dividend as a rule, as at 1 January 2022, where a confirmed certificate of residence reached the paying agent before the due date; without it a higher rate that the sheet does not name ({FT}, paras. 16, 42 and 66). Legal persons 25 from 2022 ({FT}, para. 22). No French tax on interest ({FT}, para. 28). Under the agreement dividends 15, interest 0 ({SIFT}, para. 27) "
    f"| Before the due date: form 5000, confirmed by the canton, to the paying agent ({FT}, paras. 42 and 55). Afterwards: a refund of what was deducted above 12.8, with forms 5000 and 5001 and the paying office's tax certificate, to reach France by 31 December of the second year ({FT}, paras. 46, 62, 63 and 66). Credit in Switzerland for the tax that stays ({SIFT}, para. 107) "
    f"| The overview of 2026 and the sheet of 2022, which differ on how far a refund goes; see the callout above. The agreement and French sources not read |")
p.sub("is in a source for the United States, Germany and the United Kingdom only.", "is in a source for the United States, Germany, the United Kingdom and France only.")
p.sub("The time limits for a reclaim are in no source for France, the Netherlands and Japan, and for the United Kingdom only in a table for funds as at 1 January 2017.",
      "The time limits for a reclaim are in no source for the Netherlands and Japan, and for the United Kingdom only in a table for funds as at 1 January 2017.")
p.line_after("- **British law from a Swiss sheet.**",
    f"- **French law from a Swiss sheet of 2022.** The 12.8 percent, the two procedures, the time limit and the papers come from a five-page federal sheet with a disclaimer, status 1 January 2022 ({F}, paras. 3 and 65). It names no rate for a natural person who has handed in no form, an additional agreement has come into force since, and its contents do not match its headings ({F}, paras. 66, 71–72 and 4–11). It differs from the tax administration's general sentence on how far a refund goes, as the callout above records.")
p.sub("which is a gap for every market but the United States, Germany and the United Kingdom.",
      "which is a gap for every market but the United States, Germany, the United Kingdom and France.")
p.after("Second, what the agreement lets it keep, which is the rate in the table above.",
        " For a natural person's French dividend the sheet has French law's own 12.8 percent, which is under the agreement's 15.")
p.line_after("- **A British dividend.**",
    f"- **A French dividend.** By the sheet, a natural person's French dividend carries 12.8 percent where a certificate of residence on form 5000, confirmed by the canton, reached the paying agent before the due date. That is under the agreement's 15, so nothing is reclaimed, and the 12.8 is a matter for the Swiss credit. Without the form more is deducted, and the difference down to 12.8 comes back only on an application that passes through the canton and has to reach France by 31 December of the second year, with the original of the paying office's tax certificate. The sheet does not say how much more. If it were the 25 percent that the sheet gives for legal persons, the excess would be 12.2 points. The broker's EUR 125 per line for a reclaim request is 12.2 percent of a dividend of about EUR 1,025, and its EUR 50.00 for a voucher request is 12.2 percent of about EUR 410 ({IBW}, paras. 1530 and 1850). The 25 percent is an assumption and the arithmetic is this page's. Who the French paying agent is for shares held at a broker abroad, and whether the form can reach it, is in no source.")
p.sub("A British dividend arrives gross, except the property distributions of a UK REIT, which arrive net of 20 percent. See [[backtesting-pitfalls]].",
      "A British dividend arrives gross, except the property distributions of a UK REIT, which arrive net of 20 percent. A natural person's French dividend arrives net of 12.8 percent where the certificate of residence was with the paying agent in time, and net of a higher rate, which no source names, where it was not. See [[backtesting-pitfalls]].")
p.after("For a German dividend that is the 11.375 points, once the four years have run out.",
        " For a French dividend it is what was deducted above 12.8 percent, once 31 December of the second year after the payment has passed.")
p.sub("- **Foreign dividends held directly:** for France, the Netherlands and Japan, what is deducted under their own law when a dividend is paid, whether the agreed rate can be had at once, and the time limits and forms for a reclaim.",
      "- **Foreign dividends held directly:** for the Netherlands and Japan, what is deducted under their own law when a dividend is paid, whether the agreed rate can be had at once, and the time limits and forms for a reclaim. For France, anything after 1 January 2022 and any French source: what is deducted from a natural person who has handed in no form, what the additional agreement in force since 24 July 2025 changes, who the French paying agent is when the shares are held through a broker abroad, and whether the Swiss credit counts 12.8 percent or the agreement's 15.")
p.line_after("- **British stamp duty:**",
    "- **A French tax on share purchases:** the federal sheet on France is about taxes on income. Whether France taxes the purchase of shares is in no source.")
p.after("whether that is the German custodian's tax certificate which a reclaim in Germany needs is in no source.",
        f" For French shares it lists a reclaim request at EUR 125 per line and prices a voucher request at EUR 50.00 ({IBW}, paras. 1530 and 1850); what it deducts from a French dividend, and whether it passes a certificate of residence on to a French paying agent, is in no source.")
p.line_after("- [[sif-uk-treaty-effects-2025]]:",
    f"- [[{S}]]: what France deducts, 12.8 percent from a natural person whose form was in beforehand, the two procedures, the time limit and the papers, status 1 January 2022.")
p.save()

# ---------------------------------------------------------------- interactive-brokers
p = Page("entities/interactive-brokers.md")
p.after("and 20 percent from what UK property companies pay out of their exempt profits ([[sif-uk-treaty-effects-2025|SIF UK sheet 2025]], paras. 23–24).",
        f" For French shares a federal sheet, status 1 January 2022, has 12.8 percent for a natural person whose confirmed certificate of residence reached the French paying agent before the due date, and a higher deduction with a refund in France otherwise ({F}, paras. 16, 42 and 66); whether this broker passes such a certificate on is in no source.")
p.after("A reclaim request is listed for French shares at EUR 125 per line and for Spanish shares at EUR 50 ([[interactive-brokers-website-2026-12|IBKR website 2026]], paras. 1529–1531).",
        f" The French entry carries the numbers 5000 and 5001, which the federal sheet names as the French certificate of residence and the form for dividends ({F}, para. 38).")
p.save()

# ---------------------------------------------------------------- other source pages
p = Page("sources/sif-treaty-limits-foreign-taxes-2026.md")
p.line_after("- **Forms by state.**", f"""
> [!warning] Conflict
> This page's sentence on the claim to a refund, quoted above, limits it to the part of the tax at source above the agreed maximum (para. 192), and for France the agreed maximum on dividends is 15 percent (para. 27). The sheet on the agreement with France, read afterwards, has a refund that goes below it: of "der Differenz zwischen 12,8% und dem höheren zurückbehaltenen Betrag" (in English: the difference between 12.8% and the higher amount retained) ({F}, para. 66), with 12.8 percent as what is left for a natural person ({F}, para. 16). {TAIL}""")
p.save()
p = Page("sources/estv-circular-24-collective-investment-schemes-2017.md")
p.after("names other forms and gives no time limit: [[sif-uk-treaty-effects-2025]].",
        f" For France the annex has 30 percent on dividends with a relief of 15, the forms 5000/5001 and a time limit of two years (para. 344). The sheet on the agreement with France, of 2022, has the rate for legal persons at 25 percent from 2022, the same forms and the same limit, and 12.8 percent for natural persons: [[{S}]].")
p.save()
p = Page("sources/interactive-brokers-website-2026-12.md")
p.after("- **Reclaim requests.** EUR 125 per line for French shares and EUR 50 per line for Spanish shares (paras. 1529–1531).",
        f" The French entry carries the numbers 5000/5001 (para. 1530). A federal sheet names them as the French certificate of residence and the form for dividends, and gives the procedure and the time limit for a refund: [[{S}]].")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 53 sources:", "The wiki rests on 54 sources:")
p.sub("and four federal overviews of Switzerland's tax treaties, one of the rates for all states and one each of the agreements with the United States, Germany and the United Kingdom, the one on Germany filed with the leaflet it points to. Another 5 videos and the federal sheet on the tax agreement with France are captured and queued.",
      "and five federal overviews of Switzerland's tax treaties, one of the rates for all states and one each of the agreements with the United States, Germany, the United Kingdom and France, the one on Germany filed with the leaflet it points to. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 17 |", "| 1, primary records | 18 |")
p.sub("a four-page summary of British rates and forms that disclaims any guarantee and gives no time limits, and not the agreement |",
      "a four-page summary of British rates and forms that disclaims any guarantee and gives no time limits, and not the agreement. And the federal sheet on the agreement with France, in German, status 1 January 2022: a five-page summary of French rates and procedure that disclaims any guarantee, was almost five years old when read and names no rate for an individual without a form, and not the agreement |")
p.sub("and four federal overviews of the tax treaties, one of them with a leaflet, are the official Swiss sources.",
      "and five federal overviews of the tax treaties, one of them with a leaflet, are the official Swiss sources.")
p.sub("is recorded as a conflict with that sheet, and the sheet is followed. What France, the Netherlands and Japan deduct under their own law is unread,",
      "is recorded as a conflict with that sheet, and the sheet is followed. For France a federal sheet, status 1 January 2022, has 12.8 percent on a natural person's dividend, under the agreement's 15, where a certificate of residence confirmed by the canton reached the paying agent before the dividend fell due. Otherwise more is deducted, at a rate the sheet does not name, and the difference down to 12.8 comes back only on an application that has to reach France by 31 December of the second year. The tax administration's general sentence that a refund covers only what is above the agreed maximum is recorded as a conflict with that sheet for France. What the Netherlands and Japan deduct under their own law is unread,")
p.sub("one sheet with a leaflet on the agreement with Germany and one sheet on the agreement with the United Kingdom;",
      "one sheet with a leaflet on the agreement with Germany and one sheet each on the agreements with the United Kingdom and France;")
p.sub("what states other than the United States, Germany and the United Kingdom deduct from a Swiss resident's dividends under their own law",
      "what states other than the United States, Germany, the United Kingdom and France deduct from a Swiss resident's dividends under their own law")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line(f"- [[{S}]]:", None)
p.line_after("- [[sif-uk-treaty-effects-2025]]:",
    f"- [[{S}]]: The State Secretariat for International Finance's sheet on the effects of the tax agreement with France, status 1 January 2022, in German, with the tax administration's page for France: 12.8 percent of French tax on a natural person's dividend where a certificate of residence was handed in before the due date, a refund of anything deducted above it, the forms 5000 and 5001, the route through the canton, the time limit and the papers. Tier 1 as a federal summary; it disclaims any guarantee, was almost five years old when read, names no rate for an individual without a form, differs from the tax administration's general sentence on refunds, and is not the agreement.")
p.sub("and for the United Kingdom, from a federal sheet of 2025. It is a gap for France, the Netherlands and Japan.",
      "for the United Kingdom, from a federal sheet of 2025, and for France, from a federal sheet of 2022. It is a gap for the Netherlands and Japan.")
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.sub("; and the federal sheet on the agreement with the United Kingdom, status 1 January 2025 ([[sif-uk-treaty-effects-2025]]). Next, as the owner agreed: the federal sheet on the agreement with France, of the same series (www.estv.admin.ch, on its pages for single states). Then: the sheets of that series for the Netherlands and Japan;",
      f"; the federal sheet on the agreement with the United Kingdom, status 1 January 2025 ([[sif-uk-treaty-effects-2025]]); and the federal sheet on the agreement with France, status 1 January 2022 ([[{S}]]). Next, as the owner agreed: the federal sheet on the agreement with the Netherlands, of the same series (www.estv.admin.ch, on its pages for single states). Then: the sheet of that series for Japan; for France, a French source on what is deducted from a non-resident individual's dividends with and without the certificate of residence, on the forms and on the addresses (the French tax authority, www.impots.gouv.fr and bofip.impots.gouv.fr, which are not yet allowed in the environment), and the additional agreement in force since 24 July 2025 (on Fedlex);")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.text = p.text.rstrip("\n") + f"""

## [2026-12-10] ingest | federal sheet on the effects of the agreement with France (status 1 January 2022)

- Filed [[{S}]] at tier 1, as the owner confirmed, with its limits: an old date, a disclaimer, a Swiss account of French law, no rate for a natural person who has handed in no form, an additional agreement in force since 2025 that it cannot reflect, and loose editing.
- [[withholding-tax]]: a new section on France (12.8 percent of French tax on a natural person's dividend where a certificate of residence on form 5000, confirmed by the canton, was handed in before the due date; otherwise a higher deduction and a refund down to 12.8 with forms 5000 and 5001; the route through the canton; the limit of 31 December of the second year; the papers); France's row of the table by market rewritten; one reading under "In practice"; gaps and criticisms updated; a French tax on share purchases listed as a gap.
- The comparison with the broker's prices is carried as the wiki's own reading, as the owner approved: on the assumption that 25 percent is deducted, which is the sheet's rate for legal persons, the excess is 12.2 points, and the broker's EUR 125 and EUR 50.00 equal that excess on dividends of about EUR 1,025 and EUR 410.
- Conflict recorded, which the takeaways note did not name: the tax administration's page on the reclaim forms limits a refund to the part of the tax above the agreed maximum, 15 percent for France, and the sheet has a refund down to 12.8 percent. The callout stands on [[withholding-tax]], on the sheet's page and on [[sif-treaty-limits-foreign-taxes-2026]], and names the sheet as the stronger source for France.
- Pointers on [[interactive-brokers]], on the page of circular no. 24, whose table for funds has 30 percent, the same forms and two years for France, and on the page of the broker's website. Overview, index and suggestions updated.
- Next, as the owner agreed: the federal sheet on the agreement with the Netherlands.
"""
DONE.append(p)

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
