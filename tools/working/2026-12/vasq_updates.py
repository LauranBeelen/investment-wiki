"""Topic-page updates for the ingest of the ordinance on crediting foreign taxes at source."""
import re
from pathlib import Path
src = Path(__file__).with_name("ibkr_updates.py").read_text()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"

V = "[[swiss-foreign-tax-credit-ordinance-2024|Foreign Tax Credit Ordinance 2024]]"
S = "[[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]]"
D = "[[swiss-direct-federal-tax-act-2026|Direct Federal Tax Act 2026]]"

# ---------------------------------------------------------------- the ordinance's own page
p = Page("sources/swiss-foreign-tax-credit-ordinance-2024.md")
p.sub("The two differ in one word. The act counts by the calendar year, and the ordinance by the tax period.",
      f"The two differ in one word. The act counts by the calendar year, and the ordinance by the tax period. For the direct federal tax the tax period is the calendar year ({D}, para. 269).")
p.save()

# ---------------------------------------------------------------- withholding tax
p = Page("concepts/withholding-tax.md")
p.sub("For the other countries the wiki has the rates that Switzerland's tax treaties allow them, and not yet what they deduct.",
      "For the other countries the wiki has the rates that Switzerland's tax treaties allow them and the rules of the Swiss credit for the tax they keep, and not yet what they deduct.")
p.sub("one article of the Federal Act on Direct Federal Tax; and the federal overview of the rates that Switzerland's tax treaties allow other states, status 1 January 2026. All are Swiss and official. The act's ordinance, the treaties themselves, the rules on the Swiss credit for foreign tax and the laws of other countries were not read.",
      "one article of the Federal Act on Direct Federal Tax; the federal overview of the rates that Switzerland's tax treaties allow other states, status 1 January 2026; and the Federal Council's ordinance on crediting foreign taxes at source in its version of 1 January 2024. All are Swiss and official. The Withholding Tax Act's ordinance, the treaties themselves, the Finance Department's rules of procedure for the credit and the laws of other countries were not read.")
p.sub("How the credit is worked out is not in the overview.", "The rules of the credit are in the next section.")
p.before("## By market\n", f"""### The Swiss credit for tax kept abroad

From the Federal Council's ordinance on crediting foreign taxes at source (*Verordnung über die Anrechnung ausländischer Quellensteuern*), in its version of 1 January 2024.

- **Who and for what.** A person resident in Switzerland can apply for a credit for the limited tax that a treaty state levies, in line with the agreement, on income from that state ({V}, para. 15). The income covered is dividends, interest, royalties, service income and pensions ({V}, para. 11).
- **Taxed in Switzerland and declared gross.** The credit is only for income that is subject to Swiss income tax, and that income is to be declared without deducting the foreign tax ({V}, paras. 22–23).
- **The amount.** The sum of the taxes at source that cannot be reclaimed and that were levied in line with the agreements on the income that fell due in one year, "höchstens aber der Summe der auf diese Erträge entfallenden schweizerischen Steuern (Maximalbetrag)" (in English: but at most the sum of the Swiss taxes that fall on this income (maximum amount)) ({V}, para. 43). It is worked out separately for dividends and for interest ({V}, para. 44).
- **The maximum for an individual.** It is calculated at the tax rates applied to the person's income taxes for that year, separately for the Confederation and for canton and commune, and church tax is left out ({V}, para. 50). It may not be higher than the person's Swiss income taxes for the year ({V}, para. 54).
- **Debt interest and deductions come off first.** For the maximum, the income is reduced by debt interest, other expenses and deductions, and debt interest is spread "proportional zu den Aktiven" (in English: in proportion to the assets) ({V}, paras. 63–64).
- **A cantonal tariff.** A canton may use its own tariff for the calculation. An applicant who shows that the general rule would have given more is paid the difference, on a written claim within 30 days ({V}, paras. 52–53).
- **Small amounts.** No credit unless the taxes of the treaty states that cannot be reclaimed "insgesamt den Gegenwert von 100 Franken übersteigen" (in English: together exceed the equivalent of 100 francs) ({V}, para. 38).
- **A deduction instead.** Whoever does not apply for the credit, or has no claim to it, can have the tax levied in line with the agreement deducted from the gross income ({V}, para. 17).
- **Where and when.** Only on application, by the requirements of the tax authority of the canton where the person was resident at the end of the tax period in which the income fell due ({V}, paras. 71–72). At the earliest after that tax period has ended, and the claim lapses after three years ({V}, paras. 78–79). For the direct federal tax the tax period is the calendar year ({D}, para. 269).
- **How it is paid.** The amount is paid out or set off against taxes, and "Er wird nicht verzinst." (in English: it bears no interest) ({V}, paras. 95 and 45).
- **No credit** for a person who does not meet the agreement's conditions or claims the agreement abusively ({V}, para. 35). Persons taxed by expenditure have a rule of their own ({V}, paras. 26–27).
- **Left to the Federal Department of Finance:** the rules of procedure, and the list of the treaty rates for which the credit can be claimed ({V}, paras. 108–109). The department's own ordinance was not read.

""")
p.sub("Rates from the overview are the highest the agreement permits, in percent, as at 1 January 2026.",
      "Rates from the overview are the highest the agreement permits, in percent, as at 1 January 2026. The credit in the third column follows the rules of the section above: at most the Swiss tax on the income, only above 100 francs of such tax in total, and on application.")
p.sub("The overview of 2026. The agreement, the rules on the credit and the broker's part not read.",
      "The overview of 2026. The agreement and the broker's part not read.")
p.sub("- **The Swiss credit is one sentence.** The overview says Switzerland gives a credit ([[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]], para. 107). The rules are in a federal ordinance that was not read.",
      f"- **The credit from the ordinance alone.** The rules of the credit are the Federal Council's, in the version of 1 January 2024. The ordinance leaves the procedure to the Federal Department of Finance and lets a canton use its own tariff ({V}, paras. 108 and 52). That procedure, the cantons' forms and any worked example were not read.")
p.sub("the difference between the first and the second is reclaimed from the other state on its form, the second is credited in Switzerland under rules not yet read, and only what can be neither reclaimed nor credited is left as a deduction from income.",
      """the difference between the first and the second is reclaimed from the other state on its form, the second is credited in Switzerland up to the Swiss tax that falls on the same income, and what is neither reclaimed nor credited is at most a deduction from income.
- **The credit can fall short of the foreign tax.** The credit is capped at the Swiss taxes on the foreign income, at the person's own rates, without church tax, and after a share of debt interest and other deductions has come off that income. So it is smaller than the foreign tax when the Swiss tax on the income is low: at a low tax rate, or when debt interest such as a mortgage is set against the income. An illustration with invented figures: a state keeps 15 francs of a dividend of 100. If the Swiss taxes that fall on that dividend come to 20 francs, the credit is 15. If they come to 9, the credit is 9, and the ordinance does not say what becomes of the other 6.
- **The 100 francs.** There is no credit unless the foreign taxes that cannot be reclaimed come to more than 100 francs, all treaty states together. Read with the rule on the amount, that is per year. At a rate of 15 percent it corresponds to about 667 francs of dividends. Below it the taxes can be deducted from the gross income, which gives back only the Swiss tax on that amount.
- **One timetable for both.** The credit has the timetable of the Swiss refund: an application to the canton of residence, at the earliest after the tax period has ended, nothing bears interest, and the claim is gone after three years. The tax a treaty state keeps is therefore missing from the payment date until the following year at the earliest, like the 35 percent on a Swiss dividend.""")
p.sub("A test that books Swiss dividends gross on the payment date overstates the return by the cost of that wait.",
      "A test that books Swiss dividends gross on the payment date overstates the return by the cost of that wait. A foreign dividend arrives net of what its state deducts, and the Swiss credit follows on the same timetable and can be smaller than the tax.")
p.sub("A reclaim that is not made, or a credit that the unread rules cut down, would fall in the same group.",
      "Tax above the agreed rate that is not reclaimed abroad is outside the credit, which counts only tax that cannot be reclaimed. The part of the foreign tax above the maximum amount is not credited, and a credit that is not applied for within three years is lost.")
p.replace_line("- **The credit for foreign tax in the Swiss tax return:**",
    "- **The credit in practice:** the Federal Department of Finance's ordinance on its procedure (SR 672.201.1), the canton's form and tariff, how the share of debt interest is worked out in a real case, and what becomes of foreign tax above the maximum amount.")
p.line_after("- [[sif-treaty-limits-foreign-taxes-2026]]: the rates Switzerland's tax treaties allow other states, all 98 rows.",
    "- [[swiss-foreign-tax-credit-ordinance-2024]]: how Switzerland credits the tax a treaty state keeps.")
p.save()

# ---------------------------------------------------------------- SIF source page
p = Page("sources/sif-treaty-limits-foreign-taxes-2026.md")
p.sub("not who can claim it, on which form, up to what amount, or what happens to small amounts.",
      "not who can claim it, on which form, up to what amount, or what happens to small amounts. The Federal Council's ordinance on the credit was read afterwards: [[swiss-foreign-tax-credit-ordinance-2024]].")
p.sub("- **The Swiss side in one sentence.** The rules on the credit are in a federal ordinance that was not read.",
      "- **The Swiss side in one sentence.** The rules on the credit are in a federal ordinance, read afterwards: [[swiss-foreign-tax-credit-ordinance-2024]].")
p.save()

# ---------------------------------------------------------------- Direct Federal Tax Act source page
p = Page("sources/swiss-direct-federal-tax-act-2026.md")
p.sub("When tax can be reclaimed or credited is a matter of treaties and other acts that were not read.",
      "When tax can be reclaimed or credited is a matter of treaties and other acts that were not read. The ordinance on the credit was read afterwards: [[swiss-foreign-tax-credit-ordinance-2024]].")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 47 sources:", "The wiki rests on 48 sources:")
p.sub("three Swiss federal acts, and one federal overview of the tax rates in Switzerland's tax treaties. Another 5 videos and one federal ordinance, on crediting foreign taxes at source, are captured and queued.",
      "three Swiss federal acts, one federal ordinance, and one federal overview of the tax rates in Switzerland's tax treaties. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 11 |", "| 1, primary records | 12 |")
p.sub("a one-table summary of ceilings, and not the treaties |",
      "a one-table summary of ceilings, and not the treaties. And the Federal Council's ordinance on crediting foreign taxes at source, in German, in its version of 1 January 2024: the federal rules of the Swiss credit for tax a treaty state keeps, without the Finance Department's procedure or the cantons' forms |")
p.sub("Four circulars of the Swiss Federal Tax Administration and three federal acts, on stamp duties, on direct federal tax and on the withholding tax, are the official Swiss sources.",
      "Four circulars of the Swiss Federal Tax Administration, three federal acts, on stamp duties, on direct federal tax and on the withholding tax, one federal ordinance on crediting foreign taxes and one federal overview of treaty rates are the official Swiss sources.")
p.sub("What each state deducts under its own law, and how the Swiss credit is worked out, are unread.",
      "The Swiss credit, by the ordinance's version of 1 January 2024, is the foreign tax that cannot be reclaimed, and at most the Swiss tax that falls on the same income, at the person's own rates and after a share of debt interest has come off. It is given only on application to the canton, only above 100 francs of such tax in total, without interest and within three years; by the wiki's reading it can fall short of the foreign tax where the Swiss tax on the income is low. What each state deducts under its own law is unread.")
p.sub("three statutes, for two federal taxes and one duty, and one summary table of treaty rates;",
      "three statutes, for two federal taxes and one duty, one ordinance on the credit for foreign tax, and one summary table of treaty rates;")
p.sub("the treaties themselves and the rules on the Swiss credit for foreign tax,",
      "the treaties themselves, the procedure and the cantons' forms for the Swiss credit for foreign tax,")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[swiss-foreign-tax-credit-ordinance-2024]]: the Federal Council's ordinance", None)
p.line_after("- [[sif-treaty-limits-foreign-taxes-2026]]: The State Secretariat",
    "- [[swiss-foreign-tax-credit-ordinance-2024]]: The Federal Council's ordinance on crediting foreign taxes at source in its version of 1 January 2024, in German, read in full: who can claim the Swiss credit for tax a treaty state keeps, its ceiling, the 100-franc threshold, the deduction instead, and where and by when to apply. Tier 1 for the federal rules; the Finance Department's procedure and the cantons' forms are not in it.")
p.replace_line("- [[withholding-tax]]:",
    "- [[withholding-tax]]: Tax taken at source from dividends and interest. Switzerland's own, from its act: what is taxed, the rate, and how a resident gets it back. Tax withheld abroad: what the treaties permit each of the owner's markets, how the excess is reclaimed, and how Switzerland credits the rest, up to the Swiss tax on that income; what is deducted in fact is still a gap.")
p.save()

# ---------------------------------------------------------------- source suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line("| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets.",
    "| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets. Read on 2026-12-10: the Federal Act on Withholding Tax, in part ([[swiss-withholding-tax-act-2025]]); the federal overview of treaty limits on foreign taxes, status 1 January 2026 ([[sif-treaty-limits-foreign-taxes-2026]]); and the Federal Council's ordinance on crediting foreign taxes at source, version of 1 January 2024 ([[swiss-foreign-tax-credit-ordinance-2024]]). Next, as the owner agreed: the tax administration's overview of the effects of the agreement with the United States, dated 19 September 2022 (www.estv.admin.ch, on its page for the United States). Then: what the broker deducts from US dividends and which form it asks for (Interactive Brokers' own pages); the agreement with the United States itself (SR 0.672.933.61, on Fedlex); the Finance Department's ordinance on the procedure of the credit (SR 672.201.1, on Fedlex); the tax administration's pages for the other single states with the reclaim forms (www.estv.admin.ch, linked from its page on those forms); the Withholding Tax Ordinance (SR 642.211, on Fedlex); and a source on what Ireland and Luxembourg deduct and on what funds set up there lose on the dividends they receive, which would have to come from those states or from fund documents. Updated 2026-12-10 | 1 | [[withholding-tax]], [[etfs-for-european-investors]], [[monthly-index-fund-investing]] |")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append("""
## [2026-12-10] ingest | Ordinance on crediting foreign taxes at source (SR 672.201), version of 1 January 2024

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is the version of 1 January 2024, the newest that Fedlex listed; the Federal Department of Finance's own ordinance on the procedure was not read; and the cantons' forms and tariffs are not in it.
- Source page: [[swiss-foreign-tax-credit-ordinance-2024]]. Read in full.
- [[withholding-tax]]: a new section on the Swiss credit for tax kept abroad (who can claim, the amount and its maximum, debt interest, the 100 francs, the deduction instead, where and by when to apply), and the gap on the credit is narrowed to its practice.
- As the owner agreed, one point is recorded as the wiki's reading and not as the ordinance's statement: the credit can fall short of the foreign tax when the Swiss tax on that income is low, at a low tax rate or when debt interest such as a mortgage is set against the income.
- Also recorded as the wiki's reading: that the 100 francs are per year, that tax above the agreed rate is outside the credit, and an illustration with invented figures.
- Updated: [[sif-treaty-limits-foreign-taxes-2026]] and [[swiss-direct-federal-tax-act-2026]] (pointers), the overview, the index and [[source-suggestions-2026-12]].
- No conflict callout was needed. One difference of wording is noted on the source page: the Federal Act on Direct Federal Tax gives its deduction for tax that can be neither reclaimed nor credited, and the ordinance gives a deduction to a person who does not apply for the credit as well.
- Found while filing: Art. 24(2) of the ordinance points to Art. 9(2) for the cantonal tariffs, which are in Art. 9(3) in this version.
- Still open: the department's ordinance on the procedure, the canton's form and tariff, how the share of debt interest is worked out, what becomes of foreign tax above the maximum amount; and, as before, what each state deducts, the agreements, the broker's part and funds set up abroad.
- Next, as the owner agreed: the tax administration's overview of the effects of the agreement with the United States.
- Five videos remain queued.
""")
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
