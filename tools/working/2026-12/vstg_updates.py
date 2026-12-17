"""Topic-page updates for the ingest of the Withholding Tax Act."""
import re
from pathlib import Path
src = Path(__file__).with_name("ibkr_updates.py").read_text()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"

V = "[[swiss-withholding-tax-act-2025|Withholding Tax Act 2025]]"

# ---------------------------------------------------------------- circular 24 source page
p = Page("sources/estv-circular-24-collective-investment-schemes-2017.md")
p.sub("and the conditions a resident has to meet for the refund, are in the Withholding Tax Act, which was not read.",
      "and the conditions a resident has to meet for the refund, are in the Withholding Tax Act, which had not been read when this page was filed and was read afterwards, in part: [[swiss-withholding-tax-act-2025]].")
p.sub("Neither the Withholding Tax Act nor a court decision was read.",
      "No court decision was read. The Withholding Tax Act was read afterwards, in part, and nothing in the parts read contradicts the circular; the comparison is on [[swiss-withholding-tax-act-2025]].")
p.save()

# ---------------------------------------------------------------- direct federal tax act source page
p = Page("sources/swiss-direct-federal-tax-act-2026.md")
p.sub("The Collective Investment Schemes Act and the Withholding Tax Act, to which the act refers, were not read.",
      "The Collective Investment Schemes Act, to which the act refers, was not read. The Withholding Tax Act was read afterwards, in part: [[swiss-withholding-tax-act-2025]].")
p.save()

# ---------------------------------------------------------------- professional securities trading
p = Page("concepts/professional-securities-trading-switzerland.md")
p.sub("The federal withholding tax is on [[withholding-tax]], so far for funds only.",
      "The federal withholding tax is on [[withholding-tax]], from its act and a circular on funds.")
p.save()

# ---------------------------------------------------------------- ETFs for European investors
p = Page("concepts/etfs-for-european-investors.md")
p.sub("a foreign fund's income carries no Swiss withholding tax, and a Swiss fund's carries 35 percent, refunded to a resident; see [[withholding-tax]].",
      "a foreign fund's income carries no Swiss withholding tax, and a Swiss fund's carries 35 percent, refunded to a resident who declares the income; see [[withholding-tax]].")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 45 sources:", "The wiki rests on 46 sources:")
p.sub("and two Swiss federal acts. Another 5 videos and one federal act, the Withholding Tax Act in its version of 1 January 2025, are captured and queued.",
      "and three Swiss federal acts. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 9 |", "| 1, primary records | 10 |")
p.sub("the statute behind the first circular, read for the income tax of individuals and not in full |",
      "the statute behind the first circular, read for the income tax of individuals and not in full. And the Federal Act on Withholding Tax, in German, in its version of 1 January 2025: read in full for what is taxed, the rate and the refund, and skimmed for the rest |")
p.sub("Four circulars of the Swiss Federal Tax Administration and two federal acts, on stamp duties and on direct federal tax, are the official Swiss sources.",
      "Four circulars of the Swiss Federal Tax Administration and three federal acts, on stamp duties, on direct federal tax and on the withholding tax, are the official Swiss sources.")
p.sub("The income of a Swiss fund carries the federal withholding tax of 35 percent, which a resident claims back, and the income of a foreign fund carries none; [[withholding-tax]] collects this and lists, market by market, what is still unread.",
      "The federal withholding tax takes 35 percent from the dividends of Swiss shares, from interest on Swiss bonds and bank deposits and from the income of Swiss funds, by the act's version of 1 January 2025. A resident who declares the income claims it back from the canton of residence, after the year has ended at the earliest, without interest and within three years; one who does not declare it forfeits the refund. The income of a foreign fund carries no Swiss withholding tax, and neither, by the act's list, do the dividends of foreign companies; what other states withhold from a Swiss resident is in no source yet. [[withholding-tax]] collects this and lists, market by market, what is still unread.")
p.sub("and two statutes, for one federal tax, one duty and, for funds only, the withholding tax; and one broker's statement",
      "and three statutes, for two federal taxes and one duty; and one broker's statement")
p.sub("wealth tax beyond one valuation rule, the Withholding Tax Act, tax withheld abroad on a Swiss resident's dividends and what a treaty gives back,",
      "wealth tax beyond one valuation rule, tax withheld abroad on a Swiss resident's dividends and what a treaty gives back, the ordinance to the Withholding Tax Act,")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[swiss-withholding-tax-act-2025]]: the Swiss Federal Act on Withholding Tax in its version of 1 January 2025, in German: what the tax is levied on", None)
p.line_after("- [[swiss-direct-federal-tax-act-2026]]: The Swiss Federal Act on Direct Federal Tax in its version of 2 September 2026",
    "- [[swiss-withholding-tax-act-2025]]: The Swiss Federal Act on Withholding Tax in its version of 1 January 2025, in German, read in part: 35 percent off dividends and interest paid by Swiss issuers and banks and off the income of Swiss funds, deducted by the payer from everyone; the refund to a resident who declares the income, through the canton, without interest and within three years. Tier 1 for the statute's wording on that date; the ordinance and practice are not in it.")
p.replace_line("- [[withholding-tax]]:",
    "- [[withholding-tax]]: Tax taken at source from dividends and interest. Switzerland's own, from its act: what is taxed, the rate, and how a resident gets it back. Tax withheld abroad: a table of the owner's markets, still gaps.")
p.save()

# ---------------------------------------------------------------- source suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.sub("for forms and amounts; the Withholding Tax Act; the federal act that harmonises cantonal taxes,",
      "for forms and amounts; the federal act that harmonises cantonal taxes,")
p.replace_line("| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets.",
    "| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets. Read on 2026-12-10, in part: the Federal Act on Withholding Tax ([[swiss-withholding-tax-act-2025]]). Next, as the owner agreed: the overview of treaty limits on foreign taxes, \"Vertragliche Begrenzungen der ausländischen Steuern\", status 1 January 2026, seven pages, by the State Secretariat for International Finance, found on the tax administration's page \"Quellensteuer nach DBA\" (www.estv.admin.ch/de/quellensteuer-nach-dba). Then: the Federal Council's ordinance on crediting foreign tax at source (SR 672.201, on Fedlex); the Withholding Tax Ordinance (SR 642.211, on Fedlex); the treaty with the United States (SR 0.672.933.61, on Fedlex); the tax administration's country pages with the refund forms; and what the broker withholds and which forms it asks for. Updated 2026-12-10 | 1 | [[withholding-tax]], [[etfs-for-european-investors]], [[monthly-index-fund-investing]] |")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append("""
## [2026-12-10] ingest | Swiss Federal Act on Withholding Tax (VStG), version of 1 January 2025

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is the statute in one version; it was read in full for what is taxed, the rate and the refund and skimmed for the rest; its ordinance was not read; and cantonal practice is not in it.
- Source page: [[swiss-withholding-tax-act-2025]].
- [[withholding-tax]] rewritten around the act: what is taxed, the rate, the deduction by the payer, and the refund to a resident (declaration, canton, earliest date, no interest, three years). The row for Swiss shares, bonds and bank deposits in its table of markets is filled.
- The table of markets now follows the list the owner set: Switzerland, the United States, Germany, the United Kingdom, France, the Netherlands and Japan, with Ireland and Luxembourg as fund domiciles. The list is recorded on that page under the owner's heading.
- Updated: [[estv-circular-24-collective-investment-schemes-2017]], [[swiss-direct-federal-tax-act-2026]], [[professional-securities-trading-switzerland]], [[etfs-for-european-investors]], the overview, the index and [[source-suggestions-2026-12]].
- No conflict callout was needed. The act agrees with circular no. 24 on the rate, on fund income and on the refund path. The circular adds a latest date for accumulating funds that the act does not have.
- Recorded as this wiki's reading and not as a statement of the act: that the dividend of a Swiss share arrives net of 35 percent wherever the share is held, and that dividends of foreign companies carry no Swiss withholding tax.
- Still open: the ordinance; tax withheld abroad, market by market, and treaty relief; the credit for foreign tax; what the broker withholds; cantonal practice.
- Next, as the owner agreed: the federal overview of treaty limits on foreign taxes, status 1 January 2026, found on the tax administration's site.
- Five videos remain queued.
""")
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
