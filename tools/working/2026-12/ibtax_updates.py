"""Topic-page updates for the ingest of Interactive Brokers' pages on tax for non-US persons."""
import re
from pathlib import Path
src = Path(__file__).with_name("ibkr_updates.py").read_text()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"

B = "[[interactive-brokers-tax-pages-2026-12|IBKR tax pages 2026]]"
BT = "[[interactive-brokers-tax-pages-2026-12\\|IBKR tax pages 2026]]"
U = "[[sif-usa-treaty-effects-2020|SIF USA overview 2020]]"
UT = "[[sif-usa-treaty-effects-2020\\|SIF USA overview 2020]]"
ST = "[[sif-treaty-limits-foreign-taxes-2026\\|SIF treaty limits 2026]]"
K24T = "[[estv-circular-24-collective-investment-schemes-2017\\|ESTV circular 24]]"
IB = "[[interactive-brokers-website-2026-12|IBKR website 2026]]"

# ---------------------------------------------------------------- the new source page
p = Page("sources/interactive-brokers-tax-pages-2026-12.md")
p.sub("The page does not say so.\n- **Whether 15 percent is still what the broker applies.** The table is headed 2012 (para. 93).",
      "The page does not say so.\n- **The table's date.** It is written 6-1-2012 (para. 93). Read the American way that is 1 June 2012.\n- **Whether 15 percent is still what the broker applies.** The table is headed 2012 (para. 93).")
p.save()

# ---------------------------------------------------------------- withholding tax
p = Page("concepts/withholding-tax.md")
p.sub("status 1 January 2020. All are Swiss and official. The Withholding Tax Act's ordinance,",
      "status 1 January 2020. Those are Swiss and official. For the broker's part there are Interactive Brokers' own pages on tax for customers outside the United States, as captured on 10 December 2026. The Withholding Tax Act's ordinance,")
p.sub("- **Through a Swiss intermediary.** A Swiss intermediary with the status of a \"Qualified Intermediary\"",
      f"""- **At the owner's broker, by its own pages.** Every customer outside the United States completes an American Form W-8 when the account is opened ({B}, para. 1). The broker withholds 30 percent on American dividends, and a reduced rate where a treaty is in effect "and we are able to associate the payment with a valid Form W-8" ({B}, paras. 7 and 89). Its table of rates, headed as effective 1 June 2012, gives 15.00% for Switzerland ({B}, paras. 93 and 144).
- **The form runs out.** It is valid for the year in which it is signed and the next three calendar years, and the broker sends an email when it has to be renewed ({B}, paras. 5 and 11). Once it is no longer valid the broker withholds 30 percent on dividends, on interest and on the gross proceeds of sales, and "Treaty rates, if applicable, will no longer apply." ({B}, para. 13). Another of its pages says 28 percent ({B}, para. 244).
- **The broker's papers.** A yearly Form 1042-S gives the American income, the rate and the tax withheld, and a dividend report shows all dividends and the tax withheld on them ({B}, paras. 53, 56 and 67).
- **Depository receipts.** For a depository receipt the broker withholds at the highest rate where a lower one would need the owner to be disclosed, and gives no reduced rate ({B}, paras. 246–247).
- **Through a Swiss intermediary.** A Swiss intermediary with the status of a "Qualified Intermediary\"""")
p.replace_line("| United States |",
    f"| United States | 30 under American law, as at 1 January 2020 ({UT}, para. 15). Under the agreement dividends 15 and interest 0 ({ST}, para. 98; {UT}, paras. 8 and 11), obtained at payment where the payer has form W-8BEN ({UT}, paras. 22 and 26). The owner's broker says it deducts the treaty rate where a valid W-8 is on file, and its table of 2012 has 15 for Switzerland ({BT}, paras. 89 and 144). Dividends of a US real estate investment trust: 15 for an individual who holds under 10 percent of it ({ST}, para. 137) | Credit in Switzerland for the reduced tax ({UT}, para. 34; {ST}, para. 107), none for certain profit-linked interest ({ST}, para. 138). Tax above the agreed rate is reclaimed in the United States ({ST}, paras. 192 and 209), on an American tax return and as a rule within three years ({UT}, paras. 25, 30 and 32) | The overview of 2026, the sheet of 2020 and the broker's pages. The agreement and American sources not read. Swiss contractual funds and SICAVs are not entitled under the agreement ({K24T}, para. 239) |")
p.sub("- **The credit from the ordinance alone.**",
      f"- **The broker's pages are undated** and disagree with each other on the rate without a valid form, 30 or 28 percent ({B}, paras. 13 and 244). Their table of rates is headed 2012, and their statements on American law are a broker's summary.\n- **The credit from the ordinance alone.**")
p.sub("Neither is a Swiss intermediary, so by the sheet's wording the Swiss retention does not arise. Whether such an account gets the 15 percent at payment through a W-8BEN, or has 30 deducted, is not in the sheet. See [[interactive-brokers]].",
      "Neither is a Swiss intermediary, so by the sheet's wording the Swiss retention does not arise. The broker's pages on tax speak of customers outside the United States in general, and four of them are on the UK company's site. Read together, such an account gives a W-8BEN at opening and has 15 percent deducted from American dividends while the form is valid. The pages name Switzerland only in a table. See [[interactive-brokers]].\n- **When the form lapses.** The form's validity ends on 31 December of the third year after the year of signing. From then the broker deducts 30 percent, or 28 by its other page. By the federal sheet the part above 15 comes back only through an American tax return, and by the ordinance's wording it is outside the Swiss credit. The broker says only that customers should ask a tax advisor how to seek relief.")
p.replace_line("- **The broker's part:**",
    f"- **The broker's part:** what [[interactive-brokers|Interactive Brokers]] deducts from the dividends of shares outside the United States and Canada, and whether it applies Switzerland's agreements with those states. Which of its papers, the Form 1042-S or the dividend report, a Swiss tax office accepts for the credit. Its price page lists a tax voucher request for dividends on the shares of some states, Swiss shares among them at no charge, as captured on 9 December 2026 ({IB}, paras. 1519 and 1527); what a voucher contains is not said.")
p.line_after("- [[sif-usa-treaty-effects-2020]]: what the United States deducts and how the agreed rate is obtained, status 1 January 2020.",
    "- [[interactive-brokers-tax-pages-2026-12]]: the broker's pages on the W-8BEN, tax withheld and its tax papers.")
p.save()

# ---------------------------------------------------------------- Interactive Brokers
p = Page("entities/interactive-brokers.md")
p.line_after("- **Moving to another of the group's companies** means a new account",
    f"""- **An American tax form at opening.** Every customer outside the United States completes an American Form W-8, for an individual the W-8BEN, which certifies the country of tax residence and lets the customer claim a treaty rate ({B}, paras. 1 and 18–20). It is valid for the year of signing and the next three calendar years, and the broker sends an email when it has to be renewed ({B}, paras. 5 and 11).
- **Tax withheld on American dividends.** 30 percent, or the treaty rate where the broker can match the payment to a valid form ({B}, paras. 7 and 89). Its table of rates, headed as effective 1 June 2012, gives 15.00% for Switzerland ({B}, paras. 93 and 144). The pages are undated and name Switzerland nowhere else. That they apply to an account with the UK company is this wiki's reading; see [[withholding-tax]].
- **Without a valid form** the broker withholds 30 percent on dividends, interest and the gross proceeds of sales, and treaty rates stop ({B}, paras. 10 and 13). Another of its pages says 28 percent ({B}, para. 244).
- **Tax papers.** A yearly Form 1042-S with the American income and the tax withheld, which also goes to the American tax authority, and a dividend report in the account's base currency ({B}, paras. 53–54 and 67).
- **Nothing withheld on sales** of securities, unless a tax authority directs it ({B}, para. 242).""")
p.replace_line("- **Tax withheld on dividends.** A federal sheet, status 1 January 2020, says",
    f"- **Tax withheld on dividends of other countries' shares.** For American dividends see \"For a Swiss resident\" above. The broker's table of rates covers payers in the United States and Canada only ({B}, paras. 96–151 and 153–240). What it deducts from the dividends of German, French, Dutch, British, Japanese or Swiss shares, and whether it applies Switzerland's agreements with those states, is not said. For a depository receipt it withholds at the highest rate where a lower one would need the owner to be disclosed ({B}, paras. 246–247). Its price page lists fees for a withholding tax voucher request for dividends on the shares of nine states, as captured on 9 December 2026: nothing per line for Swiss and United Kingdom shares and EUR 30 per line for German shares, with requests taken through the Client Portal only ({IB}, paras. 1519, 1524, 1527–1528 and 1536). A reclaim request is listed for French shares at EUR 125 per line and for Spanish shares at EUR 50 ({IB}, paras. 1529–1531). What a voucher contains, and whether it or the Form 1042-S serves for the Swiss refund or credit, is not said. See [[withholding-tax]].")
p.line_after("- [[interactive-brokers-support-pages-2026-12]]: the follow-up on stop triggers",
    "- [[interactive-brokers-tax-pages-2026-12]]: the follow-up on the W-8BEN, tax withheld on American dividends and the tax papers.")
p.save()

# ---------------------------------------------------------------- SIF USA source page
p = Page("sources/sif-usa-treaty-effects-2020.md")
p.sub("As the owner agreed, this is recorded as the wiki's reading, and the question stays open.",
      "As the owner agreed, this is recorded as the wiki's reading. The broker's own pages were read afterwards and say that it takes the form at opening and deducts the treaty rate while the form is valid: [[interactive-brokers-tax-pages-2026-12]].")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 49 sources:", "The wiki rests on 50 sources:")
p.sub("two sets of pages from a broker's website and support material", "three sets of pages from a broker's website and support material")
p.sub("Another 5 videos and one set of the broker's pages on tax for customers outside the United States are captured and queued.", "Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 13 |", "| 1, primary records | 14 |")
p.sub("And two sets of a broker's own pages, its website and its guides and support answers, for its terms, prices and software on one day; what it says in its own praise is recorded as a claim.",
      "And three sets of a broker's own pages, its website, its guides and support answers and its pages on tax for customers outside the United States, for its terms, prices, software and tax handling on the days of capture; what it says in its own praise is recorded as a claim, and what it says about American tax law as a broker's summary.")
p.sub("What the other states deduct under their own law is unread, and so is what the owner's broker deducts.",
      "The owner's broker says on its own undated pages that it takes a W-8BEN from every customer outside the United States and deducts the treaty rate while the form is valid, 15 percent for Switzerland by a table headed 2012; the form runs for the year of signing and three more. What the other states deduct under their own law is unread, and so is what the broker deducts from the dividends of other countries' shares.")
p.sub("what the broker deducts,", "what the broker deducts on shares outside the United States,")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[interactive-brokers-tax-pages-2026-12]]: nine pages of Interactive Brokers' own sites", None)
p.line_after("- [[interactive-brokers-support-pages-2026-12]]:",
    "- [[interactive-brokers-tax-pages-2026-12]]: Nine pages of Interactive Brokers' own sites on tax for customers outside the United States, captured 10 December 2026: the W-8BEN at opening and how long it is valid, 30 percent or the treaty rate on American dividends, its table of rates with 15 percent for Switzerland, and Form 1042-S and the dividend report. Tier 1 for what the firm says it does; undated, a broker's summary of American law, and the pages disagree on the rate without a valid form.")
p.replace_line("- [[withholding-tax]]:",
    "- [[withholding-tax]]: Tax taken at source from dividends and interest. Switzerland's own, from its act: what is taxed, the rate, and how a resident gets it back. Tax withheld abroad: what the treaties permit each of the owner's markets, how the excess is reclaimed, and how Switzerland credits the rest, up to the Swiss tax on that income. What is deducted in fact is covered for the United States, from a federal sheet of 2020 and the broker's own pages, and is a gap for the other markets.")
p.save()

# ---------------------------------------------------------------- source suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line("| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets.",
    "| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets. Read on 2026-12-10: the Federal Act on Withholding Tax, in part ([[swiss-withholding-tax-act-2025]]); the federal overview of treaty limits on foreign taxes, status 1 January 2026 ([[sif-treaty-limits-foreign-taxes-2026]]); the Federal Council's ordinance on crediting foreign taxes at source, version of 1 January 2024 ([[swiss-foreign-tax-credit-ordinance-2024]]); the federal sheet on the effects of the agreement with the United States, status 1 January 2020 ([[sif-usa-treaty-effects-2020]]); and Interactive Brokers' pages on tax for customers outside the United States ([[interactive-brokers-tax-pages-2026-12]]). Next, as the owner agreed: the tax administration's leaflet on the credit for foreign taxes at source (DA-M, on www.estv.admin.ch). Then: the federal sheets of the same series for Germany, the United Kingdom, France, the Netherlands and Japan (www.estv.admin.ch, on its pages for single states); the leaflet on the additional retention (S-02.142); the agreement with the United States itself (SR 0.672.933.61, on Fedlex) and an American source for the 30 percent, the form and the refund; the Finance Department's ordinance on the procedure of the credit (SR 672.201.1, on Fedlex); the Withholding Tax Ordinance (SR 642.211, on Fedlex); and a source on what Ireland and Luxembourg deduct and on what funds set up there lose on the dividends they receive, which would have to come from those states or from fund documents. Updated 2026-12-10 | 1 | [[withholding-tax]], [[etfs-for-european-investors]], [[monthly-index-fund-investing]] |")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.text = p.text.rstrip("\n") + """

## [2026-12-10] ingest | Interactive Brokers pages on tax for non-US persons (December 2026)

- Filed as the owner approved: tier 1 with the same split as the two earlier sources from the broker. What the firm says it asks of customers, withholds and reports is the record of its statement on 10 December 2026; what it says about American tax law is a broker's summary. Limits on the source page: the pages are undated, their examples are from 2018 and their table of rates is headed 2012; each says it is not tax advice; Switzerland appears as one table row; and they are not the contract.
- Source page: [[interactive-brokers-tax-pages-2026-12]]. Read in full.
- [[withholding-tax]]: the section on the United States now has the broker's part (the W-8 at opening, 30 percent or the treaty rate, 15 percent for Switzerland in its table, the form's validity, what happens without a valid form, Form 1042-S and the dividend report, depository receipts), and the row for the United States is filled in.
- [[interactive-brokers]]: five lines under "For a Swiss resident", and the gap narrowed to the dividends of other countries' shares.
- As the owner agreed, two points are recorded as the wiki's reading: that these pages, which speak of customers outside the United States in general, apply to a Swiss resident's account with the UK company; and that after a lapsed form the extra tax comes back only through an American tax return and is outside the Swiss credit, which combines this source with the federal sheet and the ordinance.
- As the owner agreed, the disagreement inside the pages is recorded without a choice: without a valid form one page says 30 percent as a non-US person, another 28 percent as a US person. It is on the source page under "Where the pages disagree with each other". No conflict callout between sources was needed; the rates match the two federal sources.
- Updated: [[sif-usa-treaty-effects-2020]] (pointer), the overview, the index and [[source-suggestions-2026-12]].
- Not captured: two lessons on the broker's education site, which refused the request.
- Still open: what the broker deducts from the dividends of shares outside the United States and Canada; which of its papers a Swiss tax office accepts; any American source.
- Next, as the owner agreed: the tax administration's leaflet on the credit for foreign taxes at source.
- Five videos remain queued.
"""
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
