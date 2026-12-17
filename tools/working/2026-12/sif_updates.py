"""Topic-page updates for the ingest of the SIF overview of treaty limits."""
import re
from pathlib import Path
src = Path(__file__).with_name("ibkr_updates.py").read_text()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"

S = "[[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]]"
ST = "[[sif-treaty-limits-foreign-taxes-2026\\|SIF treaty limits 2026]]"
K24T = "[[estv-circular-24-collective-investment-schemes-2017\\|ESTV circular 24]]"

# ---------------------------------------------------------------- source page fixes
p = Page("sources/sif-treaty-limits-foreign-taxes-2026.md")
p.sub("It stands in six of the eight rows.", "It stands in five of the eight rows.")
p.sub("- It lists four documents, among them this overview", "- It lists several documents, among them this overview")
p.save()

# ---------------------------------------------------------------- withholding tax
p = Page("concepts/withholding-tax.md")
p.sub("The Swiss tax is covered from its statute. For the other countries the sources so far say almost nothing.",
      "The Swiss tax is covered from its statute. For the other countries the wiki has the rates that Switzerland's tax treaties allow them, and not yet what they deduct.")
p.sub("and one article of the Federal Act on Direct Federal Tax. All are Swiss and official. The act's ordinance, the tax treaties and the rules of other countries were not read. Rates for markets abroad are gaps, listed below.",
      "one article of the Federal Act on Direct Federal Tax; and the federal overview of the rates that Switzerland's tax treaties allow other states, status 1 January 2026. All are Swiss and official. The act's ordinance, the treaties themselves, the rules on the Swiss credit for foreign tax and the laws of other countries were not read.")
p.sub("- **Not in the Withholding Tax Act.** The act is about the Swiss tax. International agreements appear in it once, in a rule on late interest ([[swiss-withholding-tax-act-2025|Withholding Tax Act 2025]], para. 116).",
      f"""- **What a treaty allows the other state.** A federal overview lists, for each state with which Switzerland has a double taxation agreement (*Doppelbesteuerungsabkommen*), the highest rate the agreement permits that state, as at 1 January 2026 ({S}, paras. 2–3). The general rate on dividends is 15 percent for the United States, Germany, the United Kingdom, France, the Netherlands, Ireland and Luxembourg, and 10 percent for Japan ({S}, paras. 98, 22, 101, 27, 64, 36, 55 and 41).
- **A ceiling, and not the deduction.** The overview gives what is permitted. It says what a state in fact levies only in a few notes: the United Kingdom and Ireland levy no tax at source, and Luxembourg none on interest ({S}, paras. 108 and 125).
- **Reclaiming the excess from the other state.** Where both states may tax, the part of the foreign tax at source that is above the agreed maximum can be reclaimed in the source state, on forms that the tax administration lists by state ({S}, paras. 191–193).
- **A credit in Switzerland for the rest.** For every state in the overview, "Die Schweiz gewährt für die im Quellenstaat erhobene Steuer eine Anrechnung" (in English: Switzerland grants a credit for the tax levied in the source state) ({S}, para. 107). How the credit is worked out is not in the overview.
- **Not in the Withholding Tax Act.** The act is about the Swiss tax. International agreements appear in it once, in a rule on late interest ([[swiss-withholding-tax-act-2025|Withholding Tax Act 2025]], para. 116).""")
p.sub("- **In the tax return.** For privately held securities, foreign tax at source that can be neither reclaimed nor credited is deductible ([[swiss-direct-federal-tax-act-2026|Direct Federal Tax Act 2026]], para. 191). When it can be reclaimed or credited is not in the act.",
      "- **In the tax return.** For privately held securities, foreign tax at source that can be neither reclaimed nor credited is deductible ([[swiss-direct-federal-tax-act-2026|Direct Federal Tax Act 2026]], para. 191).")
p.sub("What an Irish or Luxembourg fund loses to tax at source on the dividends it receives, and whether anything comes back, is in no source.\n- **On foreign shares held directly.** No source.",
      "What an Irish or Luxembourg fund loses to tax at source on the dividends it receives, and whether anything comes back, is in no source. The overview of treaty rates covers Switzerland's agreements only and has no note on funds.")
p.sub("What the wiki has, market by market. The markets are the ones the owner chose; see \"My view\".",
      "What the wiki has, market by market. The markets are the ones the owner chose; see \"My view\". Rates from the overview are the highest the agreement permits, in percent, as at 1 January 2026.")
p.replace_line("| Funds set up in Ireland or Luxembourg |",
    f"| Funds set up in Ireland or Luxembourg | No Swiss withholding tax on their income ({K24T}, para. 308). What is withheld on the dividends the fund itself receives: gap | Gap | Both countries are on the 2017 list of accepted supervision ({K24T}, para. 348). Whether a fund's distribution counts as a dividend under the agreement is not in the overview |")
p.replace_line("| United States | Gap | Gap.",
    f"| United States | Dividends 15, interest 0 ({ST}, para. 98). Dividends of a US real estate investment trust: 15 for an individual who holds under 10 percent of it ({ST}, para. 137). What is deducted at payment: gap | Credit in Switzerland ({ST}, para. 107), none for certain profit-linked interest ({ST}, para. 138). Anything above the permitted rate is reclaimed in the United States; the forms page names the state ({ST}, paras. 192 and 209) | The overview of 2026. The agreement, the rules on the credit and the broker's part not read. Swiss contractual funds and SICAVs are not entitled under the agreement ({K24T}, para. 239) |")
p.replace_line("| Germany, United Kingdom, France, Netherlands |",
    f"""| Germany | Dividends 15, interest 0; other rates for profit-participating paper ({ST}, paras. 22 and 109). What is deducted at payment: gap | Credit in Switzerland ({ST}, para. 107). The excess is reclaimed in Germany; the forms page names the state ({ST}, paras. 192 and 196) | The overview of 2026. The agreement and German law not read |
| United Kingdom | Dividends 15, interest 0; the overview says the United Kingdom levies no tax at source ({ST}, paras. 101 and 108) | Credit in Switzerland for tax that is levied ({ST}, para. 107). The forms page names the state ({ST}, para. 210) | The overview of 2026; its note is one sentence |
| France | Dividends 15, interest 0 ({ST}, para. 27). What is deducted at payment: gap | Credit in Switzerland ({ST}, para. 107). The excess is reclaimed in France; the forms page names the state ({ST}, paras. 192 and 198) | The overview of 2026. The agreement and French law not read |
| Netherlands | Dividends 15, interest 0 ({ST}, para. 64). What is deducted at payment: gap | Credit in Switzerland ({ST}, para. 107). The forms page does not name the Netherlands ({ST}, paras. 194–210) | The overview of 2026. How a reclaim in the Netherlands works is open |
| Ireland and Luxembourg, as the state of the payer | Ireland: dividends 15, interest 0, and the overview says Ireland levies no tax at source ({ST}, paras. 36 and 108). Luxembourg: dividends 15, interest 10, and it levies none on interest ({ST}, paras. 55 and 125) | Credit in Switzerland for tax that is levied ({ST}, para. 107). The forms page names both states ({ST}, paras. 200 and 203) | The overview of 2026. For funds set up there see the row above |""")
p.replace_line("| Japan | Gap | Gap | No source |",
    f"| Japan | Dividends 10; interest 0, or up to 10 where it depends on the debtor's profits or cash flows ({ST}, paras. 41 and 144). What is deducted at payment: gap | Credit in Switzerland ({ST}, para. 107). The excess is reclaimed in Japan; the forms page names the state ({ST}, paras. 192 and 201) | The overview of 2026. The agreement and Japanese law not read |")
p.sub("Circular no. 24 has rows for Denmark, Norway, Austria, Sweden and Spain in the same table, and a second table for Australia and Canada ([[estv-circular-24-collective-investment-schemes-2017|ESTV circular 24]], paras. 344 and 346). Those countries are not on the owner's list.",
      f"The overview has 90 more rows, which are on its source page and in its capture: [[sif-treaty-limits-foreign-taxes-2026]]. Circular no. 24 has a table of nine states as at 1 January 2017 for Swiss funds that claim a refund, Germany, France, Great Britain and the Netherlands among them, and a second table for Australia and Canada ([[estv-circular-24-collective-investment-schemes-2017|ESTV circular 24]], paras. 344 and 346). Its figures are for funds and are not carried over here.")
p.sub("- **Guidance, and dated.** The circulars are of 2017 and 2018, and the treaty tables are as at 1 January 2017.\n- **No treaty was read,** so nothing here says what rate a given country withholds from a Swiss resident or how much of it comes back.",
      f"- **Guidance, and dated.** The circulars are of 2017 and 2018, and their treaty tables are as at 1 January 2017.\n- **Ceilings, and no treaty read.** The rates for markets abroad are what an agreement permits, from a one-table summary. What a country deducts when it pays, and so how much has to be reclaimed there, is not in any source, and neither are the time limits for a reclaim.\n- **The Swiss credit is one sentence.** The overview says Switzerland gives a credit ({S}, para. 107). The rules are in a federal ordinance that was not read.")
p.sub("- **Foreign shares carry no Swiss withholding tax,** by the act's list of what is taxed. They carry whatever their own state withholds, which is the gap of the table above.",
      "- **Foreign shares carry no Swiss withholding tax,** by the act's list of what is taxed. They carry what their own state withholds.\n- **Three layers for a foreign dividend.** First, what the other state deducts under its own law, which is a gap. Second, what the agreement lets it keep, which is the rate in the table above. Third, what Switzerland credits. By the sources read so far, the difference between the first and the second is reclaimed from the other state on its form, the second is credited in Switzerland under rules not yet read, and only what can be neither reclaimed nor credited is left as a deduction from income.")
p.sub("- **Where the loss can be final.** Tax withheld abroad that can be neither reclaimed nor credited is only deductible from income, which gives back a fraction of it. Which taxes fall in that group, market by market, is the main gap of this page.",
      "- **Where the loss can be final.** Tax withheld abroad that can be neither reclaimed nor credited is only deductible from income, which gives back a fraction of it. The overview names cases with no credit, among them some dividends of US real estate investment trusts and some US interest. A reclaim that is not made, or a credit that the unread rules cut down, would fall in the same group.")
p.replace_line("- **Foreign dividends held directly:**",
    "- **Foreign dividends held directly:** what the United States and the other markets on the list deduct under their own law when a dividend is paid, whether the agreed rate can be had at once, and the time limits and forms for a reclaim. The agreements themselves were not read.")
p.replace_line("- **The credit for foreign tax in the Swiss tax return:**",
    "- **The credit for foreign tax in the Swiss tax return:** who can claim it, up to what amount, and on which form. The federal ordinance on crediting foreign taxes at source is the next source.")
p.line_after("- [[swiss-withholding-tax-act-2025]]: the statute of the Swiss withholding tax.",
    "- [[sif-treaty-limits-foreign-taxes-2026]]: the rates Switzerland's tax treaties allow other states, all 98 rows.")
p.save()

# ---------------------------------------------------------------- ETFs for European investors
p = Page("concepts/etfs-for-european-investors.md")
p.replace_line("- **Fund domicile and withholding tax:**",
    f"- **Fund domicile and withholding tax:** a foreign fund's income carries no Swiss withholding tax, and a Swiss fund's carries 35 percent, refunded to a resident who declares the income; see [[withholding-tax]]. The federal overview of treaty rates, status 1 January 2026, permits Ireland and Luxembourg 15 percent on dividends paid to a Swiss resident and says that Ireland levies no tax at source ({S}, paras. 36, 55 and 108); it has no note on funds, so whether that covers a fund's distributions is open. Also open: what is withheld abroad on the dividends a fund receives, how that differs between Ireland, Luxembourg and other fund domiciles, and what comes back.")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 46 sources:", "The wiki rests on 47 sources:")
p.sub("and three Swiss federal acts. Another 5 videos and one federal overview of the tax rates that tax treaties allow other states, status 1 January 2026, are captured and queued.",
      "three Swiss federal acts, and one federal overview of the tax rates in Switzerland's tax treaties. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 10 |", "| 1, primary records | 11 |")
p.sub("read in full for what is taxed, the rate and the refund, and skimmed for the rest |",
      "read in full for what is taxed, the rate and the refund, and skimmed for the rest. And the federal overview of the rates that Switzerland's tax treaties allow other states, in German, status 1 January 2026: a one-table summary of ceilings, and not the treaties |")
p.sub("and neither, by the act's list, do the dividends of foreign companies; what other states withhold from a Swiss resident is in no source yet.",
      "and neither, by the act's list, do the dividends of foreign companies. For tax withheld abroad the wiki has the federal overview of what Switzerland's tax treaties permit other states as at 1 January 2026: 15 percent on dividends for most states, the United States and Germany among them, and 10 for Japan, with a credit in Switzerland and a reclaim in the other state of anything deducted above that rate. What each state deducts under its own law, and how the Swiss credit is worked out, are unread.")
p.sub("tax withheld abroad on a Swiss resident's dividends and what a treaty gives back, the ordinance to the Withholding Tax Act,",
      "what other states deduct from a Swiss resident's dividends under their own law, the treaties themselves and the rules on the Swiss credit for foreign tax, the ordinance to the Withholding Tax Act,")
p.sub("Four official circulars, two of them more than a decade old, and three statutes, for two federal taxes and one duty; and one broker's statement",
      "Four official circulars, two of them more than a decade old, three statutes, for two federal taxes and one duty, and one summary table of treaty rates; and one broker's statement")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[sif-treaty-limits-foreign-taxes-2026]]: the federal overview of the tax rates", None)
p.line_after("- [[swiss-withholding-tax-act-2025]]: The Swiss Federal Act on Withholding Tax in its version of 1 January 2025",
    "- [[sif-treaty-limits-foreign-taxes-2026]]: The State Secretariat for International Finance's overview of the rates that Switzerland's tax treaties allow 98 other states on dividends, interest and other income, status 1 January 2026, in German, with two pages of the tax administration's website on reclaiming foreign tax. Tier 1 for the ceilings on that date; what a state deducts and how the Swiss credit works are not in it.")
p.replace_line("- [[withholding-tax]]:",
    "- [[withholding-tax]]: Tax taken at source from dividends and interest. Switzerland's own, from its act: what is taxed, the rate, and how a resident gets it back. Tax withheld abroad: what the treaties permit each of the owner's markets, how the excess is reclaimed and that Switzerland credits the rest; what is deducted in fact is still a gap.")
p.save()

# ---------------------------------------------------------------- source suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line("| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets.",
    "| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets. Read on 2026-12-10: the Federal Act on Withholding Tax, in part ([[swiss-withholding-tax-act-2025]]), and the federal overview of treaty limits on foreign taxes, status 1 January 2026 ([[sif-treaty-limits-foreign-taxes-2026]]). Next, as the owner agreed: the Federal Council's ordinance on crediting foreign taxes at source (SR 672.201, on Fedlex), for how the Swiss credit works. Then: the agreement with the United States (SR 0.672.933.61, on Fedlex) and what the broker deducts and which forms it asks for; the tax administration's pages for single states with the reclaim forms (www.estv.admin.ch, linked from its page on those forms); the Withholding Tax Ordinance (SR 642.211, on Fedlex); and a source on what Ireland and Luxembourg deduct and on what funds set up there lose on the dividends they receive, which would have to come from those states or from fund documents. Updated 2026-12-10 | 1 | [[withholding-tax]], [[etfs-for-european-investors]], [[monthly-index-fund-investing]] |")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append("""
## [2026-12-10] ingest | Federal overview of treaty limits on foreign taxes (SIF), status 1 January 2026

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is a summary of the agreements and not the agreements; it gives ceilings and not what a state deducts; its notes are short; and it states the position on one date.
- Source page: [[sif-treaty-limits-foreign-taxes-2026]]. As the owner agreed, the two pages of the tax administration's website stay part of this source.
- As the owner decided, only the eight markets on the owner's list were carried to [[withholding-tax]], for dividends and interest: the United States, Germany, the United Kingdom, France, the Netherlands, Japan, Ireland and Luxembourg. The other 90 rows are on the source page in summary and in the capture.
- [[withholding-tax]]: the section on tax withheld by other countries now starts from the overview (what a treaty permits, the reclaim of the excess in the other state, the credit in Switzerland), and each market has its own row.
- Updated: [[etfs-for-european-investors]], the overview, the index and [[source-suggestions-2026-12]].
- No conflict callout was needed. The wiki carried no rates for these markets before.
- Recorded as the overview's statement and no more: that Ireland and the United Kingdom levy no tax at source. What Irish law does is listed as a gap.
- Recorded as this wiki's reading: that the general rate is the one for a private investor, and the three layers of a foreign dividend (deducted, permitted, credited).
- Found while filing: the forms page does not name the Netherlands. The capture's header lists one mark printed with a stray space; the row of Spain has a second.
- Still open: what each state deducts under its own law; the agreements; the rules on the Swiss credit; the broker's part; funds set up in Ireland and Luxembourg.
- Next, as the owner agreed: the Federal Council's ordinance on crediting foreign taxes at source.
- Five videos remain queued.
""")
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
