"""Topic-page updates for the ingest of the tax administration's leaflet DA-M."""
import re
from pathlib import Path
src = Path(__file__).with_name("ibkr_updates.py").read_text()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"

L = "[[estv-leaflet-da-m-foreign-tax-credit-2020|ESTV leaflet DA-M]]"
LT = "[[estv-leaflet-da-m-foreign-tax-credit-2020\\|ESTV leaflet DA-M]]"
O = "[[swiss-foreign-tax-credit-ordinance-2024|Foreign Tax Credit Ordinance 2024]]"

# ---------------------------------------------------------------- the new source page
p = Page("sources/estv-leaflet-da-m-foreign-tax-credit-2020.md")
p.sub("([[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]], para. 67)", "([[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]], para. 64)")
p.save()

# ---------------------------------------------------------------- withholding tax
p = Page("concepts/withholding-tax.md")
p.sub("; and the federal sheet on the effects of the tax agreement with the United States, status 1 January 2020. Those are Swiss and official.",
      "; the tax administration's leaflet on that credit, version of October 2020; and the federal sheet on the effects of the tax agreement with the United States, status 1 January 2020. Those are Swiss and official.")
p.sub("From the Federal Council's ordinance on crediting foreign taxes at source (*Verordnung über die Anrechnung ausländischer Quellensteuern*), in its version of 1 January 2024.",
      "From the Federal Council's ordinance on crediting foreign taxes at source (*Verordnung über die Anrechnung ausländischer Quellensteuern*), in its version of 1 January 2024, and from the Federal Tax Administration's leaflet on it (*Merkblatt DA-M*), version of October 2020. The leaflet is guidance and the older of the two.")
p.line_after("- **Debt interest and deductions come off first.**",
    f"""- **How they are shared out, in the administration's example.** Debt interest by the tax value of the holding at 31 December over the person's total assets, and asset management costs by the holding's income over the income of all the person's securities ({L}, paras. 62–63).
- **The administration's example.** A person holds Dutch shares with a tax value of CHF 79,300 and receives a gross dividend of CHF 2,410, of which the Netherlands keep 15 percent, CHF 361.50 ({L}, paras. 54–55). The person pays CHF 15,000 of debt interest on total assets of CHF 860,000, and CHF 1,600 of asset management costs. Of these, CHF 1,383.15 and CHF 248.75 come off the dividend and leave CHF 778.10 ({L}, paras. 54 and 57–59). The Swiss tax on that, at 18 percent for Confederation, canton and commune together, is CHF 140.10, and "beträgt der Anrechnungsbetrag CHF 140.10" (in English: the amount of the credit is CHF 140.10) ({L}, paras. 60 and 67).""")
p.line_after("- **Where and when.** Only on application, by the requirements of the tax authority of the canton",
    f"""- **The form.** An individual applies for dividends and interest with form DA-1, a supplementary sheet to the securities list (*Wertschriftenverzeichnis*) of the tax return, one application for each year ({L}, paras. 37 and 39). The income is ordered by source state, with the gross income and the foreign tax that cannot be reclaimed ({L}, para. 42). Income for which no credit can be claimed is listed "nicht im Ergänzungsblatt, sondern im ordentlichen Wertschriftenverzeichnis" (in English: not in the supplementary sheet but in the ordinary securities list) ({L}, para. 42).""")
p.sub("(in English: it bears no interest) ([[swiss-foreign-tax-credit-ordinance-2024|Foreign Tax Credit Ordinance 2024]], paras. 95 and 45).",
      f"(in English: it bears no interest) ([[swiss-foreign-tax-credit-ordinance-2024|Foreign Tax Credit Ordinance 2024]], paras. 95 and 45). Which of the two depends on the canton ({L}, para. 46).")
p.sub("Persons taxed by expenditure have a rule of their own ([[swiss-foreign-tax-credit-ordinance-2024|Foreign Tax Credit Ordinance 2024]], paras. 26–27).",
      f"Persons taxed by expenditure have a rule of their own ([[swiss-foreign-tax-credit-ordinance-2024|Foreign Tax Credit Ordinance 2024]], paras. 26–27). The leaflet adds two cases: income whose foreign tax can be reclaimed in full, and a person who in fact pays no Swiss income tax because their income is below the taxable minimum ({L}, paras. 13 and 16).")
p.sub("([[swiss-foreign-tax-credit-ordinance-2024|Foreign Tax Credit Ordinance 2024]], paras. 108–109). The department's own ordinance was not read.",
      f"([[swiss-foreign-tax-credit-ordinance-2024|Foreign Tax Credit Ordinance 2024]], paras. 108–109). The leaflet names the department's ordinance: Ordinance 1 of 4 December 2019, SR 672.201.1, with an annex that lists the treaty states ({L}, paras. 5, 23 and 51). It was not read.\n\n> [!warning] Conflict\n> The leaflet says that other expenses on dividends and interest are assumed to be 5 percent of the gross receipts, and does not say for whom ({L}, para. 36). The ordinance sets that flat rate only for companies, cooperatives, permanent establishments and the business assets of individuals, and for private assets has expenses set against the income they belong to or spread in proportion to income ({O}, paras. 66 and 64). The ordinance is the stronger source: it is the legal text and the newer version, and the leaflet's own example for a private person applies no 5 percent ({L}, para. 63). As the owner agreed, the wiki follows the ordinance.")
p.replace_line("- **The credit from the ordinance alone.**",
    f"- **The credit from the ordinance and one leaflet.** The rules of the credit are the Federal Council's, in the version of 1 January 2024. The leaflet that explains them is of October 2020 and is guidance; its example uses invented figures and gives the person's tax rates without deriving them ({L}, para. 54). The ordinance leaves the procedure to the Federal Department of Finance and lets a canton use its own tariff ({O}, paras. 108 and 52). That procedure and the cantons' forms and tariffs were not read.")
p.replace_line("- **The credit can fall short of the foreign tax.**",
    f"- **The credit can fall short of the foreign tax.** The credit is capped at the Swiss taxes on the foreign income, at the person's own rates, without church tax, and after a share of debt interest and other deductions has come off that income. The administration's example shows how far that can go: of CHF 361.50 of Dutch tax, CHF 140.10 is credited, about 39 percent ({L}, paras. 55 and 67). The debt interest does it. Without the interest and the costs, the Swiss tax on the dividend at the example's 18 percent would be CHF 433.80, more than the Dutch tax, and the credit would be in full. The person's debt interest is 1.74 percent of total assets and the dividend is 3.04 percent of the shares' tax value, so the interest takes 57 percent of the dividend. The leaflet speaks of debt interest and total assets and names no kind of debt; on its wording the interest on a mortgage is spread over all assets like any other. It does not say what becomes of the CHF 221.40 that is not credited.")
p.sub("Read with the rule on the amount, that is per year.",
      "Read with the rule on the amount, that is per year; the leaflet has the amount as the sum of the taxes of a calendar year and asks for one application per year, and gives the threshold no period of its own.")
p.replace_line("- **The credit in practice:**",
    "- **The credit in practice:** the Federal Department of Finance's ordinance (SR 672.201.1) with its list of states and rates; the canton's form DA-1 and its tariff, if it has one; how the tax rates for the maximum are taken from a real assessment; which papers prove the foreign tax; and what becomes of foreign tax above the maximum amount.")
p.sub("The tax administration's leaflets on the credit (DA-M) and on the additional retention (S-02.142), to which the sheet and its page point, were not read.",
      "The tax administration's leaflet on the additional retention (S-02.142), to which the sheet's page points, was not read.")
p.line_after("- [[swiss-foreign-tax-credit-ordinance-2024]]: how Switzerland credits the tax a treaty state keeps.",
    "- [[estv-leaflet-da-m-foreign-tax-credit-2020]]: the tax administration's leaflet on the credit, with the form and a worked example.")
p.save()

# ---------------------------------------------------------------- the ordinance's source page
p = Page("sources/swiss-foreign-tax-credit-ordinance-2024.md")
p.sub("it speaks of debt interest spread in proportion to the assets (para. 64). As the owner agreed, this is recorded as the wiki's reading.",
      f"it speaks of debt interest spread in proportion to the assets (para. 64). As the owner agreed, this was recorded as the wiki's reading. The tax administration's leaflet, read afterwards, has an example in which debt interest cuts the credit to about 39 percent of the foreign tax ({L}, paras. 55 and 67).")
p.sub("- **Which assets and which values** count when debt interest is spread in proportion to the assets (para. 64).",
      f"- **Which assets and which values** count when debt interest is spread in proportion to the assets (para. 64). The leaflet's example uses the tax value of the holding at 31 December over the person's total assets ({L}, para. 62).")
p.sub("The ordinance names no form and does not say whether the application is part of the tax return.",
      f"The ordinance names no form and does not say whether the application is part of the tax return. The leaflet names form DA-1 for individuals, a supplementary sheet to the securities list ({L}, para. 39).")
p.sub("neither document says that the overview is the list meant here.",
      f"neither document says that the overview is the list meant here. The leaflet points for the states and rates to the department's Ordinance 1, SR 672.201.1, and its annex ({L}, paras. 5, 7 and 51).")
p.sub("Nothing in the ordinance contradicts the wiki's other sources. The comparison is this page's.",
      "Nothing in the ordinance contradicted the wiki's other sources when it was filed. The tax administration's leaflet, read afterwards, differs on one point, which is marked below the table. The comparison is this page's.")
p.sub("For the direct federal tax the tax period is the calendar year ([[swiss-direct-federal-tax-act-2026|Direct Federal Tax Act 2026]], para. 269).\n",
      f"For the direct federal tax the tax period is the calendar year ([[swiss-direct-federal-tax-act-2026|Direct Federal Tax Act 2026]], para. 269).\n\n> [!warning] Conflict\n> The tax administration's leaflet of October 2020 says that other expenses on dividends and interest are assumed to be 5 percent of the gross receipts, and does not say for whom ({L}, para. 36). The ordinance sets that flat rate only for dividends and interest that flowed to companies, cooperatives, permanent establishments and the business assets of natural persons (Art. 11(4), para. 66). The ordinance is the stronger source: it is the legal text and the newer version, and the leaflet's own example for a private person applies no 5 percent ({L}, para. 63). As the owner agreed, the wiki follows the ordinance.\n")
p.sub("How the share of debt interest is worked out in a real case is not known from this source.",
      "How the share of debt interest is worked out in a real case is not known from this source; the leaflet on [[estv-leaflet-da-m-foreign-tax-credit-2020]] has an example.")
p.save()

# ---------------------------------------------------------------- the US sheet's source page
p = Page("sources/sif-usa-treaty-effects-2020.md")
p.sub("with a pointer to a leaflet named DA-M (para. 34).",
      "with a pointer to a leaflet named DA-M (para. 34). That leaflet is on [[estv-leaflet-da-m-foreign-tax-credit-2020]]; the address the sheet gives for it no longer exists.")
p.sub("neither were its protocol, the mutual agreements, the ordinance or the two leaflets the sheet and the page point to.",
      "neither were its protocol, the mutual agreements, the ordinance or the leaflet on the additional retention that the page lists. The leaflet on the credit was read afterwards.")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 50 sources:", "The wiki rests on 51 sources:")
p.sub("four circulars of the Swiss Federal Tax Administration, three Swiss federal acts,", "four circulars and one leaflet of the Swiss Federal Tax Administration, three Swiss federal acts,")
p.sub("Another 5 videos and the tax administration's leaflet on the credit for foreign taxes at source are captured and queued.", "Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 14 |", "| 1, primary records | 15 |")
p.sub("without the Finance Department's procedure or the cantons' forms. And the federal sheet",
      "without the Finance Department's procedure or the cantons' forms. And the tax administration's leaflet on that credit, in German, version of October 2020: guidance with the form and a worked example, older than the ordinance's version and not the law. And the federal sheet")
p.sub("Four circulars of the Swiss Federal Tax Administration, three federal acts, on stamp duties, on direct federal tax and on the withholding tax, one federal ordinance on crediting foreign taxes and two federal overviews of the tax treaties are the official Swiss sources.",
      "Four circulars of the Swiss Federal Tax Administration, three federal acts, on stamp duties, on direct federal tax and on the withholding tax, one federal ordinance on crediting foreign taxes with the administration's leaflet on it, and two federal overviews of the tax treaties are the official Swiss sources.")
p.sub("without interest and within three years; by the wiki's reading it can fall short of the foreign tax where the Swiss tax on the income is low.",
      "without interest and within three years. An individual applies with form DA-1, a supplementary sheet to the securities list of the tax return. The credit can fall well short of the foreign tax: in the tax administration's own example, of October 2020, CHF 140.10 is credited of CHF 361.50 of Dutch tax, because a share of the person's debt interest is set against the dividend first, and the leaflet does not say what becomes of the rest.")
p.sub("one ordinance on the credit for foreign tax, one summary table of treaty rates", "one ordinance on the credit for foreign tax and one leaflet on it, one summary table of treaty rates")
p.sub("the procedure and the cantons' forms for the Swiss credit for foreign tax,", "the Finance Department's ordinance and the cantons' forms and tariffs for the Swiss credit for foreign tax,")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[estv-leaflet-da-m-foreign-tax-credit-2020]]: the tax administration's leaflet", None)
p.line_after("- [[swiss-foreign-tax-credit-ordinance-2024]]:",
    "- [[estv-leaflet-da-m-foreign-tax-credit-2020]]: The Federal Tax Administration's leaflet on the credit for foreign taxes at source (DA-M), version of October 2020, in German, read in full: when there is no credit, the maximum amount, form DA-1, and a worked example in which CHF 140.10 is credited of CHF 361.50 of Dutch tax. Tier 1 as the administration's guidance; older than the ordinance's version, not the law, and it differs from the ordinance on a 5 percent flat rate.")
p.replace_line("- [[withholding-tax]]:",
    "- [[withholding-tax]]: Tax taken at source from dividends and interest. Switzerland's own, from its act: what is taxed, the rate, and how a resident gets it back. Tax withheld abroad: what the treaties permit each of the owner's markets, how the excess is reclaimed, and how Switzerland credits the rest, up to the Swiss tax on that income, with the form and the tax administration's worked example. What is deducted in fact is covered for the United States, from a federal sheet of 2020 and the broker's own pages, and is a gap for the other markets.")
p.save()

# ---------------------------------------------------------------- source suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line("| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets.",
    "| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets. Read on 2026-12-10: the Federal Act on Withholding Tax, in part ([[swiss-withholding-tax-act-2025]]); the federal overview of treaty limits on foreign taxes, status 1 January 2026 ([[sif-treaty-limits-foreign-taxes-2026]]); the Federal Council's ordinance on crediting foreign taxes at source, version of 1 January 2024 ([[swiss-foreign-tax-credit-ordinance-2024]]); the federal sheet on the effects of the agreement with the United States, status 1 January 2020 ([[sif-usa-treaty-effects-2020]]); Interactive Brokers' pages on tax for customers outside the United States ([[interactive-brokers-tax-pages-2026-12]]); and the tax administration's leaflet on the credit, version of October 2020 ([[estv-leaflet-da-m-foreign-tax-credit-2020]]). Next, as the owner agreed: the federal sheet on the agreement with Germany, of the same series as the one on the United States (www.estv.admin.ch, on its pages for single states). Then: the sheets of that series for the United Kingdom, France, the Netherlands and Japan; the Finance Department's Ordinance 1 on the credit with its list of states and rates (SR 672.201.1, on Fedlex); the canton's form DA-1 and its guidance, once the owner names the canton; the leaflet on the additional retention (S-02.142); the agreement with the United States itself (SR 0.672.933.61, on Fedlex) and an American source for the 30 percent, the form and the refund; the Withholding Tax Ordinance (SR 642.211, on Fedlex); and a source on what Ireland and Luxembourg deduct and on what funds set up there lose on the dividends they receive, which would have to come from those states or from fund documents. Updated 2026-12-10 | 1 | [[withholding-tax]], [[etfs-for-european-investors]], [[monthly-index-fund-investing]] |")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.text = p.text.rstrip("\n") + """

## [2026-12-10] ingest | Leaflet DA-M of the Federal Tax Administration on the credit for foreign taxes at source (October 2020)

- Filed as the owner approved: tier 1 as the administration's own guidance, with limits. It is not law, its version mark is October 2020 and so it is older than the version of the ordinance the wiki read, its example uses invented figures, and it says nothing on any canton's form or tariff.
- Source page: [[estv-leaflet-da-m-foreign-tax-credit-2020]]. Read in full.
- [[withholding-tax]]: the section on the Swiss credit now has the form DA-1, how debt interest and costs are shared out, and the administration's example, in which CHF 140.10 is credited of CHF 361.50 of Dutch tax.
- As the owner agreed, the wiki's own reading that the credit can fall short where debt interest is set against the income is replaced by the leaflet's example. The illustration with invented figures is gone from [[withholding-tax]]. What the example means for a mortgage stays labelled as the page's reading: the leaflet speaks of debt interest and total assets and names no kind of debt.
- As the owner agreed, one difference is marked as a conflict on [[withholding-tax]], on the leaflet's page and on [[swiss-foreign-tax-credit-ordinance-2024]]: the leaflet states a flat 5 percent for other expenses on dividends and interest without saying for whom, and the ordinance limits it to companies and business assets. The ordinance is named as the stronger source.
- The source page checks the example's arithmetic and records that its figures are rounded in ways the leaflet does not explain, by a few rappen.
- Updated: [[swiss-foreign-tax-credit-ordinance-2024]] (four pointers and the conflict note), [[sif-usa-treaty-effects-2020]] (pointer), the overview, the index and [[source-suggestions-2026-12]].
- Still open: what becomes of foreign tax above the maximum amount; how the tax rates are taken from a real assessment; which papers prove the foreign tax; the Finance Department's ordinance; the canton's form and tariff.
- Next, as the owner agreed: the federal sheet on the agreement with Germany.
- Five videos remain queued.
"""
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
