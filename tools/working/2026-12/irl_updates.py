"""Topic-page updates for the ingest of sif-ireland-treaty-effects-2022."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"
S = "sif-ireland-treaty-effects-2022"
I = f"[[{S}|SIF Ireland sheet 2022]]"
IT = f"[[{S}\\|SIF Ireland sheet 2022]]"
SIF = "[[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]]"
SIFT = "[[sif-treaty-limits-foreign-taxes-2026\\|SIF treaty limits 2026]]"
ORD = "[[swiss-foreign-tax-credit-ordinance-2024|Foreign Tax Credit Ordinance 2024]]"
IBW = "[[interactive-brokers-website-2026-12|IBKR website 2026]]"
IBT = "[[interactive-brokers-tax-pages-2026-12|IBKR tax pages 2026]]"
NOTE = '"Brasilien, Hongkong, Irland, Kuwait, Malta, Singapur, das Vereinigte Königreich und Zypern erheben keine Quellensteuer."'

# ---------------------------------------------------------------- withholding-tax
p = Page("concepts/withholding-tax.md")
p.sub("What they deduct under their own law it has for the United States, Germany, the United Kingdom, France, the Netherlands and Japan only.",
      "What they deduct under their own law it has for the United States, Germany, the United Kingdom, France, the Netherlands, Japan and Ireland only.")
p.sub("; and the federal sheet on the agreement with Japan, status 1 June 2023. Those are Swiss and official.",
      "; the federal sheet on the agreement with Japan, status 1 June 2023; and the federal sheet on the agreement with Ireland, status 1 January 2022. Those are Swiss and official.")
p.after("which is above the ceiling of 10; see the section on Japan below.",
        " For Ireland the sheet on that agreement has a tax of 25 percent that Irish law does not levy on residents of treaty states; see the section on Ireland below and the callout at its end.")
p.before("## By market\n", f"""### Ireland: a tax of 25 percent that a Swiss resident is as a rule not charged

From the State Secretariat for International Finance's sheet on the agreement of 8 November 1966, which states the position on 1 January 2022. The sheet is about the dividends of Irish companies. It has nothing on funds set up in Ireland.

- **The Irish tax.** Dividends are subject in Ireland to a tax at source of 25 percent, and of 20 percent before 1 January 2020 ({I}, para. 14). The table names it DWT ({I}, para. 6).
- **Not levied on residents of treaty states.** "Sofern der Empfänger jedoch in einem Staat ansässig ist, mit dem Irland ein Doppelbesteuerungsabkommen abgeschlossen hat, wird gemäss innerstaatlichem Recht keine Quellensteuer erhoben." (in English: where the recipient is, however, resident in a state with which Ireland has concluded a double taxation agreement, no tax at source is levied under domestic law) ({I}, para. 14).
- **As a rule free for a Swiss resident, and then no Swiss credit.** The dividend payments of an Irish company to a person resident in Switzerland are "in der Regel frei von irischer Quellensteuer und begründen daher keinen Anspruch auf Anrechnung ausländischer Quellensteuern in der Schweiz" (in English: as a rule free of Irish tax at source and so give no claim to a credit for foreign taxes at source in Switzerland) ({I}, para. 14). The sheet names no exception to the rule.
- **The table.** The Irish rate is printed as 0/25. For the general case the relief is 0/10 and what is left 0/15, by refund or exemption. Companies with holdings from 10 percent and pension institutions are relieved in full ({I}, paras. 6–9). The 15 is the rate the overview has for Ireland ({SIF}, para. 36).
- **Where 25 was deducted, as this page reads it.** The sheet does not explain its pairs of figures. Read with the remark, the second figure of each pair is the case in which the tax was levied: 10 points are relieved, by a refund in Ireland, and 15 are left. The ordinance credits tax that cannot be reclaimed and was levied in line with the agreement ({ORD}, para. 43), so the 15 would be a matter for the Swiss credit.
- **The procedure.** The forms are Irish. The sheet names two documents on the Irish tax authority's website, one with the forms for exempting dividends at source and one with the other claim forms ({I}, para. 17). It does not say whether a form has to be lodged for the exemption, and it gives no time limit for a refund ({I}, paras. 17–19).
- **Interest.** An Irish tax at source of 20 percent with very many exceptions under Irish law, relieved in full by the agreement ({I}, paras. 10 and 15).
- **The agreement** is of 8 November 1966 and has been in force since 16 February 1968. Three protocols amend it, the latest in force since 21 October 2020 ({I}, paras. 23–31).
- **The sheet's own caution.** The same words as in the other sheets of the series: for information, without any guarantee, and the partner state's law is to be checked with its authorities ({I}, para. 21). It was almost five years old when it was read, and the sentence that gives the rate is garbled in the print ({I}, paras. 3 and 14).

> [!warning] Conflict
> The treaty overview of 2026 says in one note for eight states that Ireland levies no tax at source: {NOTE} ({SIF}, para. 108). The mark for that note stands in the dividend columns of Ireland's row ({SIF}, para. 36). The sheet on the agreement, status 1 January 2022, has an Irish tax at source on dividends of 25 percent, which Irish domestic law does not levy where the recipient is resident in a treaty state, and a table with the rate as 0/25 and a relief by refund or exemption ({I}, paras. 6–7 and 14). It also has an Irish tax at source of 20 percent on interest and royalties, with very many exceptions ({I}, paras. 10–11 and 15). Both documents are by the same office. The sheet is the stronger source on this point: it is the document on this one state and gives the rate and the condition, where the overview has one sentence for eight states. The overview is the newer of the two, by four years. As the owner agreed, the wiki follows the sheet. For the ordinary dividend of an Irish company to a Swiss resident the two agree: nothing is deducted.

""")
p.replace_line("| Ireland and Luxembourg, as the state of the payer | ",
    f"| Ireland, as the state of the payer | Under Irish law, as at 1 January 2022: 25, and nothing where the recipient is resident in a treaty state, so as a rule nothing from a Swiss resident. Under the agreement 15 where the tax is levied. Interest 20 in Irish law with very many exceptions, and 0 under the agreement ({IT}, paras. 6–7, 10 and 14–15; {SIFT}, para. 36) "
    f"| As a rule nothing to reclaim and nothing to credit ({IT}, para. 14). Where 25 was deducted: refund or exemption on Irish forms, with no time limit given ({IT}, paras. 7 and 17) "
    f"| The overview of 2026 and the sheet of 2022, which differ on whether Ireland has a tax at source; see the callout in the section on Ireland. The agreement and Irish sources not read. For funds set up there see the row below |\n"
    f"| Luxembourg, as the state of the payer | Dividends 15, interest 10, and it levies none on interest ({SIFT}, paras. 55 and 125) "
    f"| Credit in Switzerland for tax that is levied ({SIFT}, para. 107). The forms page names the state ({SIFT}, para. 203) "
    f"| The overview of 2026. For funds set up there see the row below |")
p.sub("is in a source for the United States, Germany, the United Kingdom, France, the Netherlands and Japan only.",
      "is in a source for the United States, Germany, the United Kingdom, France, the Netherlands, Japan and Ireland only.")
p.line_after("- **Japanese law from a Swiss sheet of 2023.**",
    f"- **Irish law from a Swiss sheet of 2022.** The 25 percent and the exemption for residents of treaty states come from a two-page federal sheet with a disclaimer, status 1 January 2022 ({I}, paras. 3 and 21). It says that a Swiss resident's dividend is free as a rule and names no exception, no condition and no time limit ({I}, paras. 14 and 17–19). Its table has pairs of figures that it does not explain, and what this page says about the case in which 25 percent was deducted is a reading of them. It has nothing on funds.")
p.sub("for the United States, Germany, the United Kingdom, France, the Netherlands and Japan, and for no other state.",
      "for the United States, Germany, the United Kingdom, France, the Netherlands, Japan and Ireland, and for no other state.")
p.line_after("- **A Japanese dividend.**",
    f"- **An Irish dividend.** By the sheet, the dividend of an Irish company to a Swiss resident is as a rule free of Irish tax, because Irish law does not levy its 25 percent on residents of treaty states. Nothing is then reclaimed and nothing credited, and the Swiss income tax falls on the whole dividend ({I}, para. 14). The sheet does not say what the recipient has to lodge for that, or with whom. Where the 25 percent was deducted all the same, this page reads the table as 10 points for a refund in Ireland and 15 for the Swiss credit ({I}, para. 7). The sheet is about companies. A fund set up in Ireland is outside it.")
p.sub("if it is one of the dividends the sheet's remark means. See [[backtesting-pitfalls]].",
      "if it is one of the dividends the sheet's remark means. An Irish company's dividend arrives gross as a rule, and net of 25 percent where the Irish exemption was not applied. See [[backtesting-pitfalls]].")
p.after("reaches a Japanese company or its paying agent when the shares are held through a broker abroad.",
        " For Ireland, anything after 1 January 2022 and any Irish source: what a Swiss resident has to lodge, and with whom, for the Irish exemption to apply, in which cases it does not apply, and the time limit for a refund.")
p.after("the rate is missing.",
        f" The sheet on the agreement with Ireland has nothing on funds: not whether the distribution of a fund set up in Ireland counts as the dividend of an Irish company, and not what the fund itself loses ({I}, paras. 5–14).")
p.after("whether the broker hands an application for relief to a Japanese paying agent is in no source.",
        f" Whether it applies the Irish exemption to the dividends of Irish companies is in no source either: its table of rates covers payers in the United States and Canada only ({IBT}, paras. 96–151 and 153–240).")
p.line_after("- [[sif-japan-treaty-effects-2023]]:",
    f"- [[{S}]]: what Ireland deducts from the dividends of Irish companies, 25 percent and as a rule nothing from a Swiss resident, the Irish forms, and the conflict with the treaty overview's note, status 1 January 2022.")
p.save()

# ---------------------------------------------------------------- interactive-brokers
p = Page("entities/interactive-brokers.md")
p.after(f"do not name Japanese shares ({IBW}, paras. 1518–1531).",
        f" For the shares of Irish companies a federal sheet, status 1 January 2022, has an Irish tax of 25 percent that Irish law does not levy where the recipient is resident in a treaty state ({I}, para. 14); whether this broker applies that exemption is in no source.")
p.save()

# ---------------------------------------------------------------- the treaty overview's source page
p = Page("sources/sif-treaty-limits-foreign-taxes-2026.md")
p.after("has exceptions: see the callout below and [[sif-uk-treaty-effects-2025]].",
        f" For Ireland the sheet on that agreement, read afterwards, has a tax on dividends of 25 percent that is not levied on residents of treaty states: see the second callout below and [[{S}]].")
p.before("- **Forms by state.**", f"""> [!warning] Conflict
> This overview says in its note Ae, quoted above, that Ireland levies no tax at source, in one sentence for eight states (para. 108). The mark for that note stands in the dividend columns of Ireland's row (para. 36). The sheet on the agreement, status 1 January 2022, has an Irish tax at source on dividends of 25 percent, which Irish domestic law does not levy where the recipient is resident in a treaty state, and an Irish tax at source of 20 percent on interest and royalties with very many exceptions ({I}, paras. 14, 10–11 and 15). Both documents are by the same office. The sheet is the stronger source on this point: it is the document on this one state and gives the rate and the condition, where this overview has one sentence for eight states. This overview is the newer of the two, by four years. As the owner agreed, the wiki follows the sheet. For the ordinary dividend of an Irish company to a Swiss resident the two agree: nothing is deducted.

""")
p.after("property companies' distributions and interest carry 20 percent ([[sif-uk-treaty-effects-2025|SIF UK sheet 2025]], paras. 24–25).",
        f" For Ireland the sheet on that agreement has a tax on dividends of 25 percent which Irish law does not levy where the recipient is resident in a treaty state ({I}, para. 14).")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 56 sources:", "The wiki rests on 57 sources:")
p.sub("and seven federal overviews of Switzerland's tax treaties, one of the rates for all states and one each of the agreements with the United States, Germany, the United Kingdom, France, the Netherlands and Japan, the one on Germany filed with the leaflet it points to. Another 5 videos and the federal sheet on the tax agreement with Ireland are captured and queued.",
      "and eight federal overviews of Switzerland's tax treaties, one of the rates for all states and one each of the agreements with the United States, Germany, the United Kingdom, France, the Netherlands, Japan and Ireland, the one on Germany filed with the leaflet it points to. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 20 |", "| 1, primary records | 21 |")
p.sub("that disclaims any guarantee and gives no time limit for a refund, and not the agreement |",
      "that disclaims any guarantee and gives no time limit for a refund, and not the agreement. And the federal sheet on the agreement with Ireland, in German, status 1 January 2022: a two-page summary of the Irish taxes at source that disclaims any guarantee and has nothing on funds, and not the agreement |")
p.sub("and seven federal overviews of the tax treaties, one of them with a leaflet, are the official Swiss sources.",
      "and eight federal overviews of the tax treaties, one of them with a leaflet, are the official Swiss sources.")
p.sub("otherwise the excess is claimed back in Japan, and the sheet gives no time limit for that. What the broker deducts",
      "otherwise the excess is claimed back in Japan, and the sheet gives no time limit for that. For Ireland a federal sheet, status 1 January 2022, has a tax of 25 percent on dividends which Irish law does not levy where the recipient lives in a treaty state, so that a Swiss resident's dividend from an Irish company is as a rule free of it; the treaty overview's note that Ireland levies no tax at source is recorded as a conflict with that sheet. The sheet has nothing on funds set up in Ireland. What the broker deducts")
p.sub("one sheet each on the agreements with the United Kingdom, France, the Netherlands and Japan;",
      "one sheet each on the agreements with the United Kingdom, France, the Netherlands, Japan and Ireland;")
p.sub("what states other than the United States, Germany, the United Kingdom, France, the Netherlands and Japan deduct from a Swiss resident's dividends under their own law",
      "what states other than the United States, Germany, the United Kingdom, France, the Netherlands, Japan and Ireland deduct from a Swiss resident's dividends under their own law, what a fund set up in Ireland or Luxembourg loses on the dividends it receives")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line(f"- [[{S}]]:", None)
p.line_after("- [[sif-japan-treaty-effects-2023]]:",
    f"- [[{S}]]: The State Secretariat for International Finance's sheet on the effects of the tax agreement with Ireland, status 1 January 2022, in German, with the tax administration's page for Ireland: an Irish tax on dividends of 25 percent that Irish law does not levy on residents of treaty states, so that a Swiss resident's dividend from an Irish company is as a rule free of it; 15 under the agreement where it is levied; Irish forms. Tier 1 as a federal summary; it disclaims any guarantee, was almost five years old when read, names no exception to its rule, has nothing on funds, and is not the agreement.")
p.sub("for France and the Netherlands, from federal sheets of 2022, and for Japan, from a federal sheet of 2023.",
      "for France, the Netherlands and Ireland, from federal sheets of 2022, and for Japan, from a federal sheet of 2023. What a fund set up in Ireland or Luxembourg loses on the dividends it receives is a gap.")
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.sub("; and the federal sheet on the agreement with Japan, status 1 June 2023 ([[sif-japan-treaty-effects-2023]]). Next, as the owner agreed: the federal sheet on the agreement with Ireland, of the same series (www.estv.admin.ch, on its pages for single states). Then: the sheet of that series for Luxembourg; both cover what those states deduct from a Swiss holder and not what a fund there loses on the dividends it receives; for Japan,",
      f"; the federal sheet on the agreement with Japan, status 1 June 2023 ([[sif-japan-treaty-effects-2023]]); and the federal sheet on the agreement with Ireland, status 1 January 2022 ([[{S}]]). Next, as the owner agreed: the federal sheet on the agreement with Luxembourg, of the same series (www.estv.admin.ch, on its pages for single states). Then: a source on the fund question itself, which the sheet on Ireland does not cover: what a fund set up in Ireland or Luxembourg loses to tax at source on the dividends it receives, and whether its own distributions carry a tax there; for Ireland, an Irish source on the dividend withholding tax, on what a non-resident lodges for the exemption and on the time limit for a refund (the Irish tax authority, www.revenue.ie, which is not yet allowed in the environment); for Japan,")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.text = p.text.rstrip("\n") + f"""

## [2026-12-10] ingest | federal sheet on the effects of the agreement with Ireland (status 1 January 2022)

- Filed [[{S}]] at tier 1, as the owner confirmed, with its limits: an old date, a disclaimer, a Swiss account of Irish law, a main point that is hedged with no exception named, nothing on funds and loose editing.
- [[withholding-tax]]: a new section on Ireland (an Irish tax on dividends of 25 percent that Irish law does not levy where the recipient is resident in a treaty state; as a rule nothing from a Swiss resident and then no Swiss credit; 15 under the agreement where the tax is levied; Irish forms, no time limit given); the row for Ireland and Luxembourg split in two and Ireland's rewritten; one reading under "In practice"; gaps and criticisms updated.
- Conflict recorded, as the owner agreed, on [[withholding-tax]], on the sheet's page and on the treaty overview's page: the overview's note for eight states says Ireland levies no tax at source, and the sheet has a tax of 25 percent that is not levied on residents of treaty states. The sheet is named the stronger source on the detail; the overview is the newer. For the ordinary dividend to a Swiss resident the two agree.
- Carried as the wiki's own reading: what the table's pairs of figures mean, and that where 25 percent was deducted 10 points are for a refund in Ireland and 15 for the Swiss credit.
- The fund question stays a gap: the sheet has nothing on funds set up in Ireland.
- Pointer on [[interactive-brokers]]. Overview, index and suggestions updated.
- Next, as the owner agreed: the federal sheet on the agreement with Luxembourg.
"""
DONE.append(p)

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
