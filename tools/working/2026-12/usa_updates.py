"""Topic-page updates for the ingest of the SIF sheet on the agreement with the United States."""
import re
from pathlib import Path
src = Path(__file__).with_name("ibkr_updates.py").read_text()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"

U = "[[sif-usa-treaty-effects-2020|SIF USA overview 2020]]"
UT = "[[sif-usa-treaty-effects-2020\\|SIF USA overview 2020]]"
S = "[[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]]"
ST = "[[sif-treaty-limits-foreign-taxes-2026\\|SIF treaty limits 2026]]"
K24T = "[[estv-circular-24-collective-investment-schemes-2017\\|ESTV circular 24]]"
IB = "[[interactive-brokers-website-2026-12|IBKR website 2026]]"

# ---------------------------------------------------------------- withholding tax
p = Page("concepts/withholding-tax.md")
p.sub("and the rules of the Swiss credit for the tax they keep, and not yet what they deduct.",
      "and the rules of the Swiss credit for the tax they keep. What they deduct under their own law it has for the United States only.")
p.sub("; and the Federal Council's ordinance on crediting foreign taxes at source in its version of 1 January 2024. All are Swiss and official.",
      "; the Federal Council's ordinance on crediting foreign taxes at source in its version of 1 January 2024; and the federal sheet on the effects of the tax agreement with the United States, status 1 January 2020. All are Swiss and official.")
p.before("## By market\n", f"""### The United States: what is deducted, and how the agreed rate is obtained

From the State Secretariat for International Finance's sheet on the agreement of 2 October 1996, which states the position on 1 January 2020.

- **Under American law.** Income from American sources that a person not resident in the United States earns "unterliegen der amerikanischen Quellensteuer von 30 %" (in English: is subject to the American tax at source of 30 percent) ({U}, para. 15).
- **Under the agreement.** The tax on dividends is cut by 15 points to 15 percent as the general rule, and interest is exempt ({U}, paras. 8 and 11). The rate of 5 percent is for a company that holds at least 10 percent of the votes ({U}, paras. 9 and 17).
- **At payment, with a form.** The table names the procedure for dividends a reduction (*Reduktion*) ({U}, para. 8). The payer is to be told of the entitlement with form W-8BEN for a natural person, and the form is to reach the payer "vor der Fälligkeit der ersten Zahlung" (in English: before the first payment falls due) ({U}, paras. 22 and 26).
- **Through a Swiss intermediary.** A Swiss intermediary with the status of a "Qualified Intermediary" hands over an additional tax retention (*zusätzlicher Steuerrückbehalt USA*) on the American dividends and interest it receives for customers resident in Switzerland: 15 or 25 percent on dividends, and 30 percent on interest that the agreement exempts ({U}, para. 24). The retention is refunded or credited against Swiss taxes in the same way as the Swiss withholding tax ({U}, para. 24). A natural person applies on form R-US 164 to the cantonal tax administration, as a rule with the tax return, before the end of the third calendar year after the due year ({U}, paras. 27 and 31).
- **Where the full tax was deducted.** If the full American taxes were deducted for any reason, for example because the income came through an intermediary in a third state, "so kann die Rückerstattung nur in den Vereinigten Staaten verlangt werden" (in English: the refund can be claimed only in the United States) ({U}, para. 25). The application is made on an American tax return, Form 1040 NR for a natural person, and a refund by the United States "ist in der Regel auf 3 Jahre befristet" (in English: is as a rule limited to 3 years) ({U}, paras. 30 and 32).
- **In Switzerland.** "Die Schweiz gewährt für die reduzierte amerikanische Quellensteuer auf Dividenden die Anrechnung ausländischer Quellensteuern" (in English: for the reduced American tax at source on dividends Switzerland grants the credit for foreign taxes at source) ({U}, para. 34).
- **American investment companies and property trusts.** Special rules apply to dividends of an American regulated investment company or real estate investment trust, and interposing one is not meant to lower the American tax ({U}, para. 19). The sheet gives no rates for them.
- **US citizens** resident in Switzerland use form W-9 and not the W-8BEN ({U}, para. 22).
- **The agreement** is of 2 October 1996 and in force since 19 December 1997. A protocol of 2009 that amends it has been in force since 20 September 2019 ({U}, paras. 37–40).
- **The sheet's own caution.** It is for information, "ohne jegliche Garantie seitens der Schweizerischen Eidgenossenschaft für deren Richtigkeit" (in English: without any guarantee by the Swiss Confederation of its correctness), and for the other state's own law it sends the reader to that state's authorities ({U}, para. 16).

""")
p.replace_line("| United States |",
    f"| United States | 30 under American law, as at 1 January 2020 ({UT}, para. 15). Under the agreement dividends 15 and interest 0 ({ST}, para. 98; {UT}, paras. 8 and 11), obtained at payment where the payer has form W-8BEN ({UT}, paras. 22 and 26). Dividends of a US real estate investment trust: 15 for an individual who holds under 10 percent of it ({ST}, para. 137). What the owner's broker deducts: gap | Credit in Switzerland for the reduced tax ({UT}, para. 34; {ST}, para. 107), none for certain profit-linked interest ({ST}, para. 138). Tax above the agreed rate is reclaimed in the United States ({ST}, paras. 192 and 209), on an American tax return and as a rule within three years ({UT}, paras. 25, 30 and 32) | The overview of 2026 and the sheet of 2020. The agreement, American sources and the broker's part not read. Swiss contractual funds and SICAVs are not entitled under the agreement ({K24T}, para. 239) |")
p.sub("What a country deducts when it pays, and so how much has to be reclaimed there, is not in any source, and neither are the time limits for a reclaim.",
      f"What a country deducts when it pays, and so how much has to be reclaimed there, is in a source for the United States only. That source is a Swiss sheet which states the position on 1 January 2020 and disclaims any guarantee ({U}, paras. 3 and 16). The time limits for a reclaim are in no source for the other markets.")
p.sub("- **Three layers for a foreign dividend.** First, what the other state deducts under its own law, which is a gap.",
      "- **Three layers for a foreign dividend.** First, what the other state deducts under its own law, which is a gap for every market but the United States.")
p.sub("- **One timetable for both.**",
      f"""- **The three layers for an American dividend.** First 30 percent under American law. Second 15 under the agreement, which is what is deducted if the payer has the W-8BEN in time. Third the Swiss credit for that 15, up to the Swiss tax on the dividend. Where the form is missing or does not reach the payer, 30 is deducted. By the sheet the 15 above the agreed rate then comes back only through an American tax return, and by the ordinance's wording it is outside the Swiss credit.
- **Through a Swiss bank the two deductions add up to 30.** The sheet gives the Swiss retention as 15 or 25 percent on dividends and 30 on exempt interest, and the American tax as 15, 5 and 0. Each pair sums to 30; the sheet does not say so. On that reading a Swiss resident who holds American shares at such a bank receives 70 percent of a dividend when it is paid. Of the 30 that are missing, 15 come back like the Swiss withholding tax, and the other 15 are the American tax for which the credit is claimed.
- **An account at Interactive Brokers.** The account of a Swiss resident is with the firm's UK company, and the shares are held by its American company ({IB}, paras. 1–2 and 51). Neither is a Swiss intermediary, so by the sheet's wording the Swiss retention does not arise. Whether such an account gets the 15 percent at payment through a W-8BEN, or has 30 deducted, is not in the sheet. See [[interactive-brokers]].
- **One timetable for both.**""")
p.sub("and the Swiss credit follows on the same timetable and can be smaller than the tax.",
      "and the Swiss credit follows on the same timetable and can be smaller than the tax. An American dividend arrives net of 15 percent where the agreed rate is applied at payment, and net of 30 where it is not.")
p.replace_line("- **Foreign dividends held directly:**",
    "- **Foreign dividends held directly:** for the markets other than the United States, what is deducted under their own law when a dividend is paid, whether the agreed rate can be had at once, and the time limits and forms for a reclaim. For the United States, anything after 1 January 2020 and any American source. The agreements themselves were not read.")
p.replace_line("- **The broker's part:**",
    f"- **The broker's part:** whether [[interactive-brokers|Interactive Brokers]] takes a W-8BEN from a Swiss resident and applies the agreed 15 percent to American dividends, what it deducts otherwise, and which papers it issues for the Swiss credit and refund. Its price page lists a tax voucher request for dividends on the shares of some states, Swiss shares among them at no charge, as captured on 9 December 2026 ({IB}, paras. 1519 and 1527). Its own pages on the form and on tax withheld are the next source.")
p.line_after("- **The broker's part:**",
    "- **American funds and the leaflets:** the rates for dividends of American regulated investment companies, and which funds have that status. The tax administration's leaflets on the credit (DA-M) and on the additional retention (S-02.142), to which the sheet and its page point, were not read.")
p.line_after("- [[swiss-foreign-tax-credit-ordinance-2024]]: how Switzerland credits the tax a treaty state keeps.",
    "- [[sif-usa-treaty-effects-2020]]: what the United States deducts and how the agreed rate is obtained, status 1 January 2020.")
p.line_after("- [[etfs-for-european-investors]]: funds for a Swiss resident, the price list and what happens without it.",
    "- [[interactive-brokers]]: the broker, and what its pages say on tax vouchers.")
p.save()

# ---------------------------------------------------------------- Interactive Brokers
p = Page("entities/interactive-brokers.md")
p.line_after("- **Swiss taxes and duties** on trades made through a foreign broker.",
    f"- **Tax withheld on dividends.** A federal sheet, status 1 January 2020, says that the United States deducts 30 percent from a non-resident's dividends under its own law and 15 under the agreement with Switzerland, and that the payer is to be told of the entitlement with form W-8BEN before the first payment falls due ({U}, paras. 15, 8, 22 and 26). The broker's pages read so far do not mention that form, and do not say which rate the firm deducts for a Swiss resident. They do list fees for a withholding tax voucher request for dividends on the shares of nine states, as captured on 9 December 2026: nothing per line for Swiss and United Kingdom shares and EUR 30 per line for German shares, with requests taken through the Client Portal only ({IB}, paras. 1519, 1524, 1527–1528 and 1536). A reclaim request is listed for French shares at EUR 125 per line and for Spanish shares at EUR 50 ({IB}, paras. 1529–1531). What a voucher contains, and whether it serves for the Swiss refund or credit, is not said. See [[withholding-tax]].")
p.line_after("- [[swiss-securities-transfer-duty]], [[professional-securities-trading-switzerland]]: the two Swiss tax questions with an official source.",
    "- [[withholding-tax]]: tax at source on dividends, Swiss and foreign, and what is open on the broker's part.")
p.save()

# ---------------------------------------------------------------- SIF 2026 source page
p = Page("sources/sif-treaty-limits-foreign-taxes-2026.md")
p.sub("is in it only where a note says a state levies nothing (paras. 108 and 125).",
      "is in it only where a note says a state levies nothing (paras. 108 and 125). For the United States a sheet of the same office, status 1 January 2020, was read afterwards: [[sif-usa-treaty-effects-2020]].")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 48 sources:", "The wiki rests on 49 sources:")
p.sub("three Swiss federal acts, one federal ordinance, and one federal overview of the tax rates in Switzerland's tax treaties. Another 5 videos and one federal overview of the effects of the tax agreement with the United States, status 1 January 2020, are captured and queued.",
      "three Swiss federal acts, one federal ordinance, and two federal overviews of Switzerland's tax treaties, one of the rates for all states and one of the agreement with the United States. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 12 |", "| 1, primary records | 13 |")
p.sub("without the Finance Department's procedure or the cantons' forms |",
      "without the Finance Department's procedure or the cantons' forms. And the federal sheet on the effects of the tax agreement with the United States, in German, status 1 January 2020: a three-page summary that disclaims any guarantee, and not the agreement |")
p.sub("one federal ordinance on crediting foreign taxes and one federal overview of treaty rates are the official Swiss sources.",
      "one federal ordinance on crediting foreign taxes and two federal overviews of the tax treaties are the official Swiss sources.")
p.sub("What each state deducts under its own law is unread.",
      "For the United States a federal sheet, status 1 January 2020, gives the layers: 30 percent under American law, 15 under the agreement where the payer has form W-8BEN before the first payment, and a refund only through an American tax return where the full 30 was deducted. What the other states deduct under their own law is unread, and so is what the owner's broker deducts.")
p.sub("one ordinance on the credit for foreign tax, and one summary table of treaty rates;",
      "one ordinance on the credit for foreign tax, one summary table of treaty rates and one sheet on the agreement with the United States;")
p.sub("what other states deduct from a Swiss resident's dividends under their own law,",
      "what states other than the United States deduct from a Swiss resident's dividends under their own law, what the broker deducts,")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[sif-usa-treaty-effects-2020]]: the federal overview of what the tax agreement", None)
p.line_after("- [[swiss-foreign-tax-credit-ordinance-2024]]: The Federal Council's ordinance",
    "- [[sif-usa-treaty-effects-2020]]: The State Secretariat for International Finance's sheet on the effects of the tax agreement with the United States, status 1 January 2020, in German, with the tax administration's page for the United States: 30 percent under American law, 15 on dividends under the agreement, the W-8BEN, the additional Swiss retention at Swiss banks, and the refund in the United States. Tier 1 as a federal summary; it disclaims any guarantee and is not the agreement.")
p.replace_line("- [[withholding-tax]]:",
    "- [[withholding-tax]]: Tax taken at source from dividends and interest. Switzerland's own, from its act: what is taxed, the rate, and how a resident gets it back. Tax withheld abroad: what the treaties permit each of the owner's markets, how the excess is reclaimed, and how Switzerland credits the rest, up to the Swiss tax on that income. What is deducted in fact is covered for the United States, as at 2020, and is a gap for the other markets and for the broker.")
p.save()

# ---------------------------------------------------------------- source suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line("| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets.",
    "| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets. Read on 2026-12-10: the Federal Act on Withholding Tax, in part ([[swiss-withholding-tax-act-2025]]); the federal overview of treaty limits on foreign taxes, status 1 January 2026 ([[sif-treaty-limits-foreign-taxes-2026]]); the Federal Council's ordinance on crediting foreign taxes at source, version of 1 January 2024 ([[swiss-foreign-tax-credit-ordinance-2024]]); and the federal sheet on the effects of the agreement with the United States, status 1 January 2020 ([[sif-usa-treaty-effects-2020]]). Next, as the owner agreed: Interactive Brokers' own pages on the W-8BEN and on tax withheld from American dividends. Then: the tax administration's leaflets on the credit (DA-M) and on the additional retention (S-02.142, on www.estv.admin.ch); the agreement with the United States itself (SR 0.672.933.61, on Fedlex) and an American source for the 30 percent and the refund; the Finance Department's ordinance on the procedure of the credit (SR 672.201.1, on Fedlex); the tax administration's pages for the other single states with the reclaim forms (www.estv.admin.ch, linked from its page on those forms); the Withholding Tax Ordinance (SR 642.211, on Fedlex); and a source on what Ireland and Luxembourg deduct and on what funds set up there lose on the dividends they receive, which would have to come from those states or from fund documents. Updated 2026-12-10 | 1 | [[withholding-tax]], [[etfs-for-european-investors]], [[monthly-index-fund-investing]] |")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.text = p.text.rstrip("\n") + """

## [2026-12-10] ingest | Federal sheet on the effects of the tax agreement with the United States (SIF), status 1 January 2020

- Filed as the owner approved: tier 1, with the limits stated on the source page. It states the position on 1 January 2020; its own footnote disclaims any guarantee and sends the reader to the American authorities for American law; it is a three-page summary and not the agreement; and the leaflet and forms in its contents list are not in the file.
- Source page: [[sif-usa-treaty-effects-2020]], with the tax administration's page for the United States as its second part.
- [[withholding-tax]]: a new section on the United States (30 percent under American law, 15 under the agreement, the W-8BEN before the first payment, the additional Swiss retention at Swiss intermediaries, the refund in the United States, the Swiss credit), a fuller row for the United States, and the three layers for an American dividend.
- [[interactive-brokers]]: a gap line on tax withheld on dividends.
- As the owner agreed, two points are recorded as the wiki's reading and not as the sheet's statement: that the Swiss retention and the American tax add up to 30 percent, and that an account at Interactive Brokers, held with its UK company and its American company, is not at a Swiss intermediary, so that the Swiss retention does not arise by the sheet's wording. Whether such an account gets 15 percent at payment or has 30 deducted stays open.
- Found while filing, in a source already ingested: the broker's price page lists fees for a withholding tax voucher request for dividends on the shares of nine states and for a reclaim request for French and Spanish shares ([[interactive-brokers-website-2026-12]]). Carried to [[interactive-brokers]] and [[withholding-tax]].
- Also noted: the page lists a separate agreement of 1951 on estate and inheritance taxes, on which nothing was read.
- Updated: [[sif-treaty-limits-foreign-taxes-2026]] (pointer), the overview, the index and [[source-suggestions-2026-12]].
- No conflict callout was needed. The sheet's rates match the overview of 2026.
- Still open: what the broker does; anything after 1 January 2020 and any American source; American funds; the two leaflets; the agreement itself.
- Next, as the owner agreed: Interactive Brokers' own pages on the W-8BEN and on tax withheld from American dividends.
- Five videos remain queued.
"""
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
