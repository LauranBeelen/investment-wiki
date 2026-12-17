"""Topic-page updates for the ingest of ESTV circular no. 25."""
import re
from pathlib import Path
src = Path(__file__).with_name("ibkr_updates.py").read_text()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"

ACT = "[[swiss-direct-federal-tax-act-2026|Direct Federal Tax Act 2026]]"
ACTP = "[[swiss-direct-federal-tax-act-2026]]"
K25 = "[[estv-circular-25-collective-investment-schemes-2018|ESTV circular 25]]"
K25P = "[[estv-circular-25-collective-investment-schemes-2018]]"
PST = "[[professional-securities-trading-switzerland]]"

# ---------------------------------------------------------------- ETFs for European investors
p = Page("concepts/etfs-for-european-investors.md")
p.replace_line("- The Federal Act on Direct Federal Tax, in its version of 2 September 2026, read in part.",
    f"- The Federal Act on Direct Federal Tax, in its version of 2 September 2026, read in part. Dividends and \"Einkünfte aus Anteilen an kollektiven Kapitalanlagen\" (in English: income from units of collective investment schemes) are taxable investment income ({ACT}, para. 113). A fund's income \"wird den Anlegern anteilsmässig zugerechnet\" (in English: is attributed to the investors in proportion) ({ACT}, para. 43). The act never uses the word accumulating; the circular in the next item does. For private securities the cost of management by third parties is deductible, and so is foreign tax withheld at source that can be neither reclaimed nor credited ({ACT}, para. 191). When foreign tax can be reclaimed or credited is not in the act. See {ACTP}.")
p.line_after("- The Federal Act on Direct Federal Tax, in its version of 2 September 2026, read in part.",
    f"- The tax administration's circular no. 25 of 23 February 2018 on funds and their investors, for direct federal tax. A fund is not a taxpayer and its income counts as the investors', and \"Diese Betrachtungsweise gilt für Ausschüttungsfonds, Thesaurierungsfonds und gemischte Fonds gleichermassen\" (in English: this view applies to distributing funds, accumulating funds and mixed funds alike) ({K25}, para. 11). A private investor is taxed on distributed and on accumulated income as far as it is investment income such as interest and dividends: a distribution when it falls due, accumulated income when the fund credits it to its account of retained income ({K25}, para. 41). Capital gains inside the fund are tax-free when the fund shows them separately in its annual accounts or pays them by a separate coupon, and the gain on selling the units is tax-free, with a loss not deductible ({K25}, paras. 41 and 43). The taxable income is published in the administration's price list, the *Kursliste HB* ({K25}, para. 41). Foreign funds are treated like Swiss ones under four rules, the first two being admission for distribution in Switzerland and supervision abroad that the administration accepts ({K25}, paras. 10 and 110–112). So Crosshill's one sentence on Switzerland is confirmed by an official source for federal tax, with the reason. The circular never names ETFs, the list of accepted countries is in an annex of circular no. 24 that was not read, and it does not say what happens when a foreign fund reports nothing. It is guidance from 2018 on one tax. See {K25P}.")
p.replace_line("- **Swiss tax treatment:**",
    "- **Swiss tax treatment:** for direct federal tax the statute and a circular of 2018 are read: capital gains on private assets are tax-free, and dividends and fund income are taxable, accumulated income included. Open: how an investor is taxed when a fund set up abroad does not report its income, the administration's price list itself, the federal withholding tax, any tax on the holding itself, and cantonal taxes. See [[professional-securities-trading-switzerland]].")
p.sub("Two official circulars and two federal acts add the federal rules on capital gains, on dividends and fund income, and on the transfer duty, set out in the Switzerland section. On this wiki's reading of the Act on Direct Federal Tax, Crosshill's negative holds for federal tax, because a fund's income counts as the investor's whether or not it is paid out; no source says so outright.",
    "Three official circulars and two federal acts add the federal rules on capital gains, on dividends and fund income, and on the transfer duty, set out in the Switzerland section. Crosshill's negative holds for federal tax: the administration's circular no. 25 says in so many words that accumulating funds are taxed like distributing ones, because the fund is looked through to its investors.")
p.line_after("- [[swiss-direct-federal-tax-act-2026]]: the federal income tax on dividends and fund income.",
    "- [[estv-circular-25-collective-investment-schemes-2018]]: how the tax administration taxes funds and their investors, accumulating funds included.")
p.save()

# ---------------------------------------------------------------- monthly index fund investing
p = Page("strategies/monthly-index-fund-investing.md")
p.replace_line("The Federal Act on Direct Federal Tax, in its version of 2 September 2026, adds the income side.",
    f"The Federal Act on Direct Federal Tax, in its version of 2 September 2026, and the tax administration's circular no. 25 of 2018 add the income side. Dividends and the income of funds are taxable investment income, and a fund's income is attributed to its investors in proportion ({ACT}, paras. 113 and 43). The circular says this holds for distributing and accumulating funds alike, and that accumulated income is taxed when the fund credits it ({K25}, paras. 11 and 41). So the choice between a distributing and an accumulating fund does not change whether the fund's income is taxed for federal tax. The gain on selling units is tax-free for a private investor, and so are capital gains inside the fund when the fund shows them separately ({K25}, paras. 41 and 43). A test of this strategy for a Swiss resident would therefore count the fund's income as taxed every year and the price gain as untaxed (this page's reading). The taxable income per unit comes from the administration's price list, which was not read. See [[etfs-for-european-investors]].")
p.replace_line("- The tax treatment for a Swiss resident.",
    "- The tax treatment for a Swiss resident. For federal tax on capital gains see [[professional-securities-trading-switzerland]]; for the duty on each purchase see [[swiss-securities-transfer-duty]]; for federal tax on dividends and fund income see [[etfs-for-european-investors]]. The administration's price list of taxable fund income, cantonal taxes and wealth tax are gaps.")
p.save()

# ---------------------------------------------------------------- professional securities trading
p = Page("concepts/professional-securities-trading-switzerland.md")
p.line_after("- Securities in this sense include shares, fund units, bonds, futures and derivatives",
    f"- **A fund's own trading is not the investor's.** The frequent transactions of a fund are not attributed to its investors as professional securities trading, provided the fund's management acts independently and the investors have \"kein Weisungsrecht\" (in English: no right to give instructions) over it ({K25}, para. 60). The investor's own buying and selling of fund units is judged like any other.")
p.replace_line("- **The rest of Swiss investment tax.**",
    "- **The rest of Swiss investment tax.** For direct federal tax, dividends and fund income are on [[etfs-for-european-investors]], from the act and a circular of 2018, and pension saving is on [[tax-advantaged-accounts]], from the act. Wealth tax, the federal withholding tax and cantonal taxes are open.")
p.save()

# ---------------------------------------------------------------- index funds
p = Page("concepts/index-funds.md")
p.line_after("- An index fund removes single-company risk and leaves market risk",
    f"- **Tax depends on the country, and a fund does not change it in Switzerland.** For Swiss direct federal tax a fund is looked through: its interest and dividends count as the investor's income every year whether the fund pays them out or keeps them, and the capital gain is tax-free for a private investor ({K25}, paras. 11, 41 and 43). The creators' remarks on tax are for the US and the UK. See [[etfs-for-european-investors]].")
p.save()

# ---------------------------------------------------------------- the act's source page
p = Page("sources/swiss-direct-federal-tax-act-2026.md")
p.sub("Three things stay open: Art. 10(2) speaks of schemes under the Swiss Collective Investment Schemes Act and does not say how a fund set up abroad is treated; the act does not say how the income kept in a fund is worked out or made known; and it does not say which part of a fund's result is income and which is capital gain.",
      "Three things the act leaves open: Art. 10(2) speaks of schemes under the Swiss Collective Investment Schemes Act and does not say how a fund set up abroad is treated; the act does not say how the income kept in a fund is worked out or made known; and it does not say which part of a fund's result is income and which is capital gain. The tax administration's circular no. 25 of 2018, read afterwards, answers them for its practice: accumulating funds are taxed like distributing ones, foreign funds are treated like Swiss ones, the taxable income is published in its price list, and capital gains a fund shows separately stay tax-free. See [[estv-circular-25-collective-investment-schemes-2018]].")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 43 sources:", "The wiki rests on 44 sources:")
p.sub("two circulars of the Swiss Federal Tax Administration, and two Swiss federal acts. Another 5 videos and one circular of the Swiss Federal Tax Administration, no. 25 on funds, are captured and queued.",
      "three circulars of the Swiss Federal Tax Administration, and two Swiss federal acts. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 7 |", "| 1, primary records | 8 |")
p.sub("And two circulars of the Swiss Federal Tax Administration, in German, on when trading one's own securities counts as a business and on the securities transfer duty: the administration's own guidance, from 2012 and 2011, and not the statute.",
      "And three circulars of the Swiss Federal Tax Administration, in German, on when trading one's own securities counts as a business, on the securities transfer duty, and on funds and their investors: the administration's own guidance, from 2012, 2011 and 2018, and not the statute.")
p.sub("Two circulars of the Swiss Federal Tax Administration and two federal acts, on stamp duties and on direct federal tax, are the official Swiss sources.",
      "Three circulars of the Swiss Federal Tax Administration and two federal acts, on stamp duties and on direct federal tax, are the official Swiss sources.")
p.sub("A fund's income is attributed to its investors, by the wiki's reading whether or not it is paid out.",
      "A fund's income is attributed to its investors whether it is paid out or kept, as the administration's circular on funds says outright, so an accumulating fund does not defer the income tax; the taxable amounts are published in the administration's price list.")
p.replace_line("- **Switzerland.** Two official circulars more than a decade old",
    "- **Switzerland.** Three official circulars, two of them more than a decade old, and two statutes, for one federal tax and one duty; and one broker's statement of which of its companies serves Swiss residents. Nothing on cantonal taxes, wealth tax, the federal withholding tax, the administration's price list of fund income, what happens when a foreign fund does not report, the amounts and rules of pension saving, fund domicile, Swiss brokers or the franc. Whether the transfer duty arises at a broker abroad is answered only by the wiki's reading of the statute.")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[estv-circular-25-collective-investment-schemes-2018]]:", None)
p.line_after("- [[estv-circular-12-transfer-duty-2011]]:",
    "- [[estv-circular-25-collective-investment-schemes-2018]]: The Swiss Federal Tax Administration's circular no. 25 of 2018, in German: how funds and their investors are taxed for direct federal tax. The fund is looked through, accumulating funds are taxed like distributing ones, capital gains stay tax-free, foreign funds are treated like Swiss ones. Guidance, not the statute; leans on circular no. 24, not read.")
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line("| Federal Tax Administration (ESTV). Read on 2026-12-09:",
    "| Federal Tax Administration (ESTV). Read on 2026-12-09: circular no. 36 on when private trading counts as a business ([[estv-circular-36-securities-trading-2012]]) and circular no. 12 on the securities transfer duty ([[estv-circular-12-transfer-duty-2011]]). Read on 2026-12-10: circular no. 25 on funds and their investors ([[estv-circular-25-collective-investment-schemes-2018]]). Still to read: circular no. 24 of 2017 on funds under the withholding tax and the stamp duties, which the owner approved as the next source and which holds the reporting rules for foreign funds; circular no. 15 on bonds and derivatives, cited by no. 12; and the administration's price list (*Kursliste HB*), in which the taxable income of funds is published | 1 | [[etfs-for-european-investors]], [[tax-advantaged-accounts]], [[professional-securities-trading-switzerland]], [[swiss-securities-transfer-duty]] |")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append(f"""
## [2026-12-10] ingest | ESTV circular no. 25 on collective investment schemes and their investors (2018)

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is the administration's guidance and not the statute; it covers direct federal tax only; it is dated February 2018; and it leans on circular no. 24 and its annexes, which were not read.
- Source page: [[estv-circular-25-collective-investment-schemes-2018]]. No new topic page.
- Updated: [[etfs-for-european-investors]], [[monthly-index-fund-investing]], [[professional-securities-trading-switzerland]], [[index-funds]], [[swiss-direct-federal-tax-act-2026]], the overview, the index and [[source-suggestions-2026-12]].
- As the owner agreed, the point on accumulating funds is no longer labelled the wiki's reading. The circular says outright that a fund's income is the investors' for distributing and accumulating funds alike, and that accumulated income is taxed when the fund credits it. It is cited as the administration's position.
- Also from the circular: capital gains inside a fund stay tax-free when shown separately; the gain on selling units is tax-free and a loss not deductible; the taxable income is published in the administration's price list; foreign funds are treated like Swiss ones under four rules; a fund's own trading is not counted as the investor's.
- No conflict callout was needed. The circular agrees with the act and confirms, for federal tax, a creator's sentence that accumulating ETFs do not shield a Swiss resident from dividend tax.
- Found while filing and not in the takeaways note: the outcome boxes of the decision tree say that buying new units of a foreign fund is subject to the transfer duty, which matches circular no. 12; an individual cannot claim the partial taxation for large stakes on fund income; and the complete redemption of a foreign fund's units counts as a winding-up for Swiss income tax.
- Still open: what happens when a foreign fund does not report its income, the price list itself, and the lists that decide which foreign funds qualify. As the owner confirmed, circular no. 24 is the next source.
- Five videos remain queued.
""")
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
