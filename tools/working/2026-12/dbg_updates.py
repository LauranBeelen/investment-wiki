"""Topic-page updates for the ingest of the Swiss Federal Act on Direct Federal Tax."""
import re
from pathlib import Path
src = Path(__file__).with_name("ibkr_updates.py").read_text()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"

ACT = "[[swiss-direct-federal-tax-act-2026|Direct Federal Tax Act 2026]]"
ACTP = "[[swiss-direct-federal-tax-act-2026]]"
K36 = "[[estv-circular-36-securities-trading-2012|ESTV circular 36]]"
PST = "[[professional-securities-trading-switzerland]]"
NIF = "not in force on 9 December 2026"

# ---------------------------------------------------------------- professional securities trading
p = Page("concepts/professional-securities-trading-switzerland.md")
p.replace_line("It rests on one source, the administration's circular no. 36",
    f"It rests on the administration's circular no. 36 of 27 July 2012 and, for the law behind it, on the Federal Act on Direct Federal Tax in its version of 2 September 2026. The circular is guidance and neither the statute nor a court ruling. It covers direct federal tax only, and it rests on case law up to the end of 2011 ({K36}, para. 1). The act was read in part and gives the rules, not how they are applied. Both sources are in German; the English renderings are this wiki's.")
p.line_after("- The statute does not define professional securities trading.",
    f"- The act, read in its version of 2 September 2026, has both rules in so many words, in Art. 16(3) and Art. 18(2) ({ACT}, paras. 75 and 94). Business assets are all assets that serve self-employment \"ganz oder vorwiegend\" (in English: wholly or mainly) ({ACT}, para. 94). The German words for professional securities trading do not occur in the act, as {ACTP} records.")
p.line_after("- **Losses count too.**",
    f"- **For how long a loss counts.** Losses from the seven business years before the tax period can be deducted as far as they could not be used in those years ({ACT}, para. 188). A version of the act published for 1 January 2028, {NIF}, makes it ten years and leaves losses from before tax period 2020 under the seven-year rule ({ACT}, paras. 975 and 979). The act has no carry-forward for losses on private assets.")
p.replace_line("- **Debt interest.** Private debt interest is deductible up to gross investment income plus 50,000 francs",
    f"- **Debt interest.** Private debt interest is deductible up to gross investment income plus 50,000 francs; business debt interest without limit ({K36}, para. 45). The act has the same cap in Art. 33(1)(a) and sets none for interest on business debts ({ACT}, paras. 200 and 169). A version of the act published for 1 January 2029, {NIF}, replaces the private cap with a ratio of Swiss real estate that the taxpayer does not use themselves to total assets ({ACT}, para. 989). See [[leverage]].")
p.line_after("- **Advance rulings** are given",
    f"- **Books.** A self-employed person closes accounts every tax period, encloses them with the return and keeps books and vouchers for ten years ({ACT}, paras. 274, 593 and 600).")
p.line_after("- **Its date.** July 2012.",
    f"- **A rule with an end date.** The 50,000 francs in the circular follow the act's wording of today. In the version of the act published for 1 January 2029 that wording is gone ({ACT}, para. 989). The circular predates the change, and whether it will be revised is not known.")
p.line_after("- On the business side, records of assets and liabilities, income and expenses",
    f"- With the return, on either side: \"Verzeichnisse über sämtliche Wertschriften, Forderungen und Schulden\" (in English: lists of all securities, claims and debts) ({ACT}, para. 592).")
p.replace_line("- **The rest of Swiss investment tax:**",
    "- **The rest of Swiss investment tax.** For direct federal tax, dividends and fund income are on [[etfs-for-european-investors]] and pension saving on [[tax-advantaged-accounts]], both from the act. Wealth tax, the federal withholding tax and cantonal taxes are open.")
p.line_after("- [[estv-circular-36-securities-trading-2012]]: the source.",
    "- [[swiss-direct-federal-tax-act-2026]]: the statute behind the circular, with the versions published for 2028 and 2029.")
p.save()

# ---------------------------------------------------------------- leverage
p = Page("concepts/leverage.md")
p.sub(" The circular is guidance from 2012 and covers that one tax. See [[professional-securities-trading-switzerland]].",
    f" The circular is guidance from 2012 and covers that one tax. The act has the same cap in Art. 33(1)(a), in its version of 2 September 2026, and sets no cap for interest on business debts ({ACT}, paras. 200 and 169). A version of the act published for 1 January 2029, {NIF}, drops the cap: private debt interest would be deductible only in the ratio of Swiss real estate that the taxpayer does not use themselves to total assets ({ACT}, para. 989). By this wiki's reading of that wording, a person who owns no such property could deduct no private debt interest, interest on a margin loan included. The act does not say so in those words, and how the administration will apply it is not known. See [[professional-securities-trading-switzerland]].")
p.replace_line("- How borrowing against securities or property works for a Swiss resident:",
    "- How borrowing against securities or property works for a Swiss resident: the terms, and the tax beyond direct federal tax. The federal rules on deducting debt interest, today and as published for 2029, are under \"Criticisms and limits\"; how the 2029 wording will be applied is open.")
p.line_after("- [[professional-securities-trading-switzerland]]: borrowed money as the strongest sign",
    "- [[swiss-direct-federal-tax-act-2026]]: the federal rule on deducting debt interest, and its replacement published for 2029.")
p.save()

# ---------------------------------------------------------------- ETFs for European investors
p = Page("concepts/etfs-for-european-investors.md")
p.sub(" It is guidance from 2012 on one tax and says nothing on dividends, on income kept inside an accumulating fund, or on cantonal taxes. See [[professional-securities-trading-switzerland]].",
    f" It is guidance from 2012 on one tax. The statute has the same rule in Art. 16(3) ({ACT}, para. 75). On dividends and fund income see the Switzerland section; cantonal taxes are in no source. See [[professional-securities-trading-switzerland]].")
p.line_after("- An official circular on federal income tax: a capital gain on privately held securities",
    f"- The Federal Act on Direct Federal Tax, in its version of 2 September 2026, read in part. Dividends and \"Einkünfte aus Anteilen an kollektiven Kapitalanlagen\" (in English: income from units of collective investment schemes) are taxable investment income ({ACT}, para. 113). A fund's income \"wird den Anlegern anteilsmässig zugerechnet\" (in English: is attributed to the investors in proportion) ({ACT}, para. 43). The act sets no condition that the income be paid out. By this wiki's reading, a fund that keeps its income therefore does not keep it out of the investor's taxable income, which agrees with Crosshill's one sentence on Switzerland and gives it a basis in the statute for federal tax. What stays open: the act never uses the word accumulating; it speaks of funds under the Swiss Collective Investment Schemes Act and does not say how a fund set up abroad is treated; and it does not say how the income kept in a fund is worked out or which part of a fund's result is income. For private securities the cost of management by third parties is deductible, and so is foreign tax withheld at source that can be neither reclaimed nor credited ({ACT}, para. 191). When foreign tax can be reclaimed or credited is not in the act. See {ACTP}.")
p.replace_line("- **Swiss tax treatment:**",
    "- **Swiss tax treatment:** for direct federal tax the statute is read: capital gains on private assets are tax-free, and dividends and fund income are taxable. Open: how the income kept in a fund set up abroad is determined and reported, the federal withholding tax, any tax on the holding itself, and cantonal taxes. See [[professional-securities-trading-switzerland]].")
p.sub("Two official circulars and the Stamp Duties Act add the federal rule on capital gains and the transfer duty, both set out in the Switzerland section.",
    "Two official circulars and two federal acts add the federal rules on capital gains, on dividends and fund income, and on the transfer duty, set out in the Switzerland section. On this wiki's reading of the Act on Direct Federal Tax, Crosshill's negative holds for federal tax, because a fund's income counts as the investor's whether or not it is paid out; no source says so outright.")
p.line_after("- [[swiss-securities-transfer-duty]], [[professional-securities-trading-switzerland]]: the Swiss duty on trades",
    "- [[swiss-direct-federal-tax-act-2026]]: the federal income tax on dividends and fund income.")
p.save()

# ---------------------------------------------------------------- tax-advantaged accounts
p = Page("concepts/tax-advantaged-accounts.md")
p.line_after("- An official circular on federal income tax says capital gains on private assets are tax-free",
    f"- The Federal Act on Direct Federal Tax, in its version of 2 September 2026, has the tax side of pension saving. Contributions to occupational pension schemes and to \"anerkannten Formen der gebundenen Selbstvorsorge\" (in English: recognised forms of tied self-provision) are deducted from income, and the Federal Council sets the recognised forms and the deductible amounts ({ACT}, para. 200). The act itself gives no amount. Payouts are taxable income, lump sums included ({ACT}, para. 141). A lump sum is taxed apart from other income, at one fifth of the ordinary tariff ({ACT}, paras. 256–259). The act never uses the word pillar, so it does not say whether tied self-provision is what the circular calls pillar 3a, and it does not say what such a scheme may hold. See {ACTP}.")
p.replace_line("- Whether Switzerland has a tax-advantaged account for an individual's own investments",
    "- What the recognised forms of tied self-provision are, who may pay in, the yearly amounts, what may be held in them and the withdrawal rules. The act leaves forms and amounts to the Federal Council, and that ordinance was not read. One circular names pillar 3a without describing it.")
p.replace_line("- How dividends and wealth are taxed in an ordinary Swiss brokerage account",
    "- How wealth is taxed, and how cantons tax dividends and capital gains. For direct federal tax, dividends and fund income are taxable and private capital gains are not; see [[etfs-for-european-investors]] and [[professional-securities-trading-switzerland]].")
p.sub("For the wiki's owner the page is mostly a record of what does not apply.",
    "For the wiki's owner the page is mostly a record of what does not apply. The one Swiss source with rules, the Act on Direct Federal Tax, shows a different shape for federal tax: private capital gains are tax-free whatever the account, and the relief it gives is a deduction for pension contributions with tax at payout (this page's reading).")
p.line_after("- [[professional-securities-trading-switzerland]]: the federal rule on capital gains",
    "- [[swiss-direct-federal-tax-act-2026]]: the federal rules on pension contributions, payouts and lump sums.")
p.save()

# ---------------------------------------------------------------- funded pensions
p = Page("concepts/funded-pensions.md")
p.replace_line("No source yet. The letter does not mention the Swiss pension system",
    f"The letter does not mention the Swiss pension system, and the US vehicles it discusses (Social Security, 401(k) plans, Trump Accounts) are not open to a Swiss resident. The one Swiss source is the Federal Act on Direct Federal Tax, in its version of 2 September 2026, and it has only the tax side. Contributions to the old-age, survivors' and disability insurance, to occupational pension schemes and to recognised forms of tied self-provision are deducted from income, and payouts from all three are taxable ({ACT}, paras. 200 and 141). How the three are organised and funded, and what they pay, is in no source. See [[tax-advantaged-accounts]].")
p.save()

# ---------------------------------------------------------------- housing
p = Page("concepts/housing-as-an-investment.md")
p.sub("No source says anything about Swiss house prices, rents, mortgages or the tax treatment of a home.",
    "No source says anything about Swiss house prices, rents or mortgage terms. On the tax treatment of a home one federal statute is read; see the Switzerland section.")
p.before("## Synthesis\n",
    f"""## Switzerland

One source, the Federal Act on Direct Federal Tax, and only for that tax. It was read for securities, and its articles on property only as far as cited here.

- **Today,** by the version of 2 September 2026. The rental value of a home its owner lives in (*Eigenmietwert*) counts as taxable income ({ACT}, para. 139). Against it the owner deducts upkeep, insurance and management costs ({ACT}, para. 192), and private debt interest up to taxable investment and property income plus 50,000 francs ({ACT}, para. 200). The act speaks of private debt interest in general and does not name mortgages.
- **As published for 1 January 2029,** {NIF}. The rental value is no longer income ({ACT}, paras. 981–984). The deductions for upkeep, insurance and management remain for let or leased property only ({ACT}, paras. 985–988). Private debt interest is deductible only in the ratio of Swiss real estate that the taxpayer does not use themselves to total assets ({ACT}, para. 989). A first-time buyer of a home they live in may deduct interest on it up to 10,000 francs for a married couple and 5,000 francs for others in the first tax year, and the limit falls by a tenth of that maximum every later year ({ACT}, paras. 1012–1014).
- **For rent against buy.** The taxed rental value and the interest deduction both belong in the full cost of owning that Shah's comparison asks for, and both change with the 2029 version (this page's reading). No source works the comparison out for Switzerland.
- **Not in any source:** cantonal and communal taxes on a home, the tax on wealth, tax on the gain when a home is sold, and Swiss prices, rents and mortgage terms.

""")
p.replace_line("- The Swiss case: prices, rents, mortgage rules and how an owner-occupied home is taxed.",
    "- The Swiss case: prices, rents and mortgage rules, cantonal taxes on a home, and how the change published for 2029 will be applied. The federal rules are in the Switzerland section.")
p.append("- [[swiss-direct-federal-tax-act-2026]]: the federal income tax on a home's rental value and on debt interest, today and as published for 2029.")
p.save()

# ---------------------------------------------------------------- monthly index fund investing
p = Page("strategies/monthly-index-fund-investing.md")
p.replace_line("- The tax treatment for a Swiss resident.",
    "- The tax treatment for a Swiss resident. For federal tax on capital gains see [[professional-securities-trading-switzerland]]; for the duty on each purchase see [[swiss-securities-transfer-duty]]; for federal tax on dividends and fund income see [[etfs-for-european-investors]]. How the income kept in a foreign fund is determined, cantonal taxes and wealth tax are gaps.")
p.line_after("Two official circulars and the Stamp Duties Act add the following",
    f"\nThe Federal Act on Direct Federal Tax, in its version of 2 September 2026, adds the income side. Dividends and the income of funds are taxable investment income, and a fund's income is attributed to its investors in proportion ({ACT}, paras. 113 and 43). By this wiki's reading that holds whether or not the fund pays the income out, so on that reading the choice between a distributing and an accumulating fund does not by itself change the federal income tax. The act does not use those words and does not say how the income kept in a fund set up abroad is determined. A test of this strategy for a Swiss resident would on the same reading count the fund's income as taxed each year and the price gain as untaxed. See [[etfs-for-european-investors]].")
p.save()

# ---------------------------------------------------------------- Interactive Brokers
p = Page("entities/interactive-brokers.md")
lines, i = p._line("- **Swiss taxes and duties**")
p.replace_line("- **Swiss taxes and duties**", lines[i] +
    f" On federal income tax, the Act on Direct Federal Tax makes a resident liable without limit, and the exceptions it names, business operations, permanent establishments and real estate abroad, do not include securities held at a broker abroad ({ACT}, para. 27). Dividends and fund income are taxable, and the return carries a list of all securities, claims and debts ({ACT}, paras. 113 and 592). Foreign tax withheld at source is deductible when it can be neither reclaimed nor credited; which tax that is depends on treaties and other acts that were not read ({ACT}, para. 191).")
p.save()

# ---------------------------------------------------------------- circular 36 source page
p = Page("sources/estv-circular-36-securities-trading-2012.md")
p.replace_line("- **Guidance, not law.**",
    f"- **Guidance, not law.** The circular states the administration's practice and its reading of the case law. The statute was read afterwards in its version of 2 September 2026, and a comparison is on {ACTP}: the circular gives the act's rules correctly on every point checked. The court decisions it cites were not read.")
lines, i = p._line("- **Dated.**")
p.replace_line("- **Dated.**", lines[i] +
    f" The cap on private debt interest in para. 45 follows the act's wording of today; a version of the act published for 1 January 2029, {NIF}, replaces that wording ({ACT}, para. 989).")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 42 sources:", "The wiki rests on 43 sources:")
p.sub("two circulars of the Swiss Federal Tax Administration, and one Swiss federal act. Another 5 videos and one Swiss federal act, the Act on Direct Federal Tax, are captured and queued.",
      "two circulars of the Swiss Federal Tax Administration, and two Swiss federal acts. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 6 |", "| 1, primary records | 7 |")
p.sub("the statute behind the second circular, for its rules and not for how they are applied |",
      "the statute behind the second circular, for its rules and not for how they are applied. And the Federal Act on Direct Federal Tax, in German, in its version of 2 September 2026: the statute behind the first circular, read for the income tax of individuals and not in full |")
p.sub("Two circulars of the Swiss Federal Tax Administration and the Federal Act on Stamp Duties are the official Swiss sources. For direct federal tax, capital gains on private assets are tax-free; a test of five conditions,",
      "Two circulars of the Swiss Federal Tax Administration and two federal acts, on stamp duties and on direct federal tax, are the official Swiss sources. For direct federal tax, capital gains on private assets are tax-free by statute, while dividends, interest and the income of funds are taxable. A fund's income is attributed to its investors, by the wiki's reading whether or not it is paid out. Private debt interest is deductible up to investment income plus 50,000 francs; a version of the act already published for 2029 replaces that with a ratio tied to Swiss real estate and ends the taxing of the rental value of one's own home. A test of five conditions,")
p.sub("For Swiss direct federal tax an official circular says gains on private assets are tax-free.",
      "For Swiss direct federal tax the statute and an official circular say gains on private assets are tax-free.")
p.replace_line("- **Switzerland.** Two official circulars more than a decade old",
    "- **Switzerland.** Two official circulars more than a decade old and the two statutes behind them, for one federal tax and one duty; one creator's sentence on ETF taxation; and one broker's statement of which of its companies serves Swiss residents. Nothing on cantonal taxes, wealth tax, the federal withholding tax, how the income kept in a foreign fund is determined, the amounts and rules of pension saving, fund domicile, Swiss brokers or the franc. Whether the transfer duty arises at a broker abroad, and whether an accumulating fund's income is taxed every year, are answered only by the wiki's readings of the statutes.")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[swiss-direct-federal-tax-act-2026]]:", None)
p.line_after("- [[swiss-stamp-duties-act-2024]]:",
    "- [[swiss-direct-federal-tax-act-2026]]: The Swiss Federal Act on Direct Federal Tax in its version of 2 September 2026, in German, with eight articles of the versions published for 2028 and 2029: the statute behind circular no. 36. Tax-free private capital gains, taxable dividends and fund income, deductions, the 2026 tariff, pension contributions and payouts, the return and penalties. Read in part; federal tax only.")
p.replace_line("- [[professional-securities-trading-switzerland]]:",
    "- [[professional-securities-trading-switzerland]]: When a Swiss resident's trading of their own securities counts as a business for direct federal tax, so that gains are income: the administration's five-condition test and its weighing outside it, the statute's rules on losses and debt interest, set against the styles on this wiki.")
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.line_after("| The Federal Act on Stamp Duties. Read on 2026-12-09",
    "| The Federal Act on Direct Federal Tax. Read in part on 2026-12-10 in its version of 2 September 2026 ([[swiss-direct-federal-tax-act-2026]]). Still to read: the Federal Council's ordinance on tied self-provision, for forms and amounts; the Withholding Tax Act; the federal act that harmonises cantonal taxes, for wealth tax and cantonal income tax; and what the administration publishes on the 2029 change to debt interest | 1 | [[tax-advantaged-accounts]], [[etfs-for-european-investors]], [[leverage]], [[housing-as-an-investment]] |")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append(f"""
## [2026-12-10] ingest | Swiss Federal Act on Direct Federal Tax (version of 2 September 2026)

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is the statute and not the administration's practice; it was read in part, for the income tax of individuals; it is the federal income tax only.
- Source page: [[swiss-direct-federal-tax-act-2026]]. No new topic page. [[housing-as-an-investment]] has a new Switzerland section.
- Updated: [[professional-securities-trading-switzerland]], [[leverage]], [[etfs-for-european-investors]], [[tax-advantaged-accounts]], [[funded-pensions]], [[housing-as-an-investment]], [[monthly-index-fund-investing]], [[interactive-brokers]], [[estv-circular-36-securities-trading-2012]], the overview, the index and [[source-suggestions-2026-12]].
- Settled by the act for direct federal tax: capital gains on private assets are tax-free by statute; dividends, interest and fund income are taxable; what is deductible for private securities; the cap on private debt interest; the seven-year carry-forward of business losses; pension contributions, payouts and lump sums; the tariff for 2026.
- As the owner agreed, the eight articles of the versions published for 2028 and 2029 are cited, each time marked as not in force on 9 December 2026: losses carried forward ten years from 2028; from 2029 no taxed rental value for one's own home and a new rule for private debt interest.
- As the owner agreed, two points are recorded as the wiki's readings and not as facts, with no verdict on anyone's own situation: that a fund's income is the investor's whether or not it is paid out, and that under the 2029 wording a person without let Swiss property could deduct no private debt interest, margin interest included.
- No conflict callout was needed. The act and circular no. 36 agree on every point checked; the comparison is a table on the source page. The act puts an end date on the circular's 50,000 francs.
- Found while filing and not in the takeaways note: gains on bonds that pay their interest mainly in one sum are taxable income, an exception to the exemption; the act names options only as something an employer grants to staff and has nothing on traded options, futures or short sales; it does not say whether a broker's commission or a custody fee is deductible; securities held at a broker abroad are not among the exceptions to unlimited liability; savings interest is deductible within a small capped amount; and the act never uses the word pillar.
- Five videos remain queued.
""")
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
