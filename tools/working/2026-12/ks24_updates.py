"""Topic-page updates for the ingest of ESTV circular no. 24."""
import re
from pathlib import Path
src = Path(__file__).with_name("ibkr_updates.py").read_text()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"

K24 = "[[estv-circular-24-collective-investment-schemes-2017|ESTV circular 24]]"
K24P = "[[estv-circular-24-collective-investment-schemes-2017]]"
K25 = "[[estv-circular-25-collective-investment-schemes-2018|ESTV circular 25]]"

# ---------------------------------------------------------------- ETFs for European investors
p = Page("concepts/etfs-for-european-investors.md")
p.sub("> [!note] Tier 4 only\n> Every claim on this page comes from creator videos.",
      "> [!note] Tier 4 outside the Switzerland section\n> Outside the Switzerland section, every claim on this page comes from creator videos.")
p.sub("None is a tax source. Nothing here can be relied on until a primary source confirms it.",
      "None is a tax source, and nothing from them can be relied on until a primary source confirms it. The Switzerland section adds a broker's own pages and official Swiss sources, each named where it is used.")
p.sub("No source says what a synthetic fund is.",
      f"No creator says what a synthetic fund is. The Swiss tax administration's circular no. 24 speaks of funds that replicate their exposure synthetically and names swap-based ETFs; for Swiss income tax their taxable income is the net dividend yield of the index they track ({K24}, para. 326). See the Switzerland section.")
p.sub("The circular never names ETFs, the list of accepted countries is in an annex of circular no. 24 that was not read, and it does not say what happens when a foreign fund reports nothing. It is guidance from 2018 on one tax.",
      "The circular never names ETFs. The list of accepted countries, and what happens when a foreign fund reports nothing, are in circular no. 24, in the next item. It is guidance from 2018 on one tax.")
p.line_after("- The tax administration's circular no. 25 of 23 February 2018 on funds and their investors, for direct federal tax.",
    f"- The tax administration's circular no. 24 of 20 November 2017 on funds under the withholding tax and the stamp duties, read in part. Its annex V lists the countries whose supervision of funds the administration accepts. The list printed in November 2017 has 56 names, Ireland (*Irland*) and Luxembourg (*Luxemburg*) among them, and \"Sie ist nicht abschliessend und wird laufend ergänzt\" (in English: it is not exhaustive and is added to as time goes on) ({K24}, paras. 281 and 348). As the owner agreed, this is recorded with its date and says nothing about any particular fund. The income of a foreign fund carries no Swiss withholding tax, while that of a Swiss fund carries it whether paid out or accumulated ({K24}, paras. 308 and 63); see [[withholding-tax]]. A foreign fund's taxable income per unit is worked out from its audited accounts, income less expenses, with expenses counted only up to 1.5 percent of net asset value, and for an accumulating fund that net income per unit is the taxable income ({K24}, paras. 312, 317, 319 and 321). The value for the tax on wealth is the net asset value on 31 December ({K24}, para. 323). Where the figures cannot be established for want of reliable documents, \"so erfolgt die Veranlagung der Erträge nach pflichtgemässem Ermessen\" (in English: the income is assessed at dutiful discretion), on the return of the index for the asset classes the fund invests in, applied to net asset value ({K24}, para. 325). The cantonal tax offices keep the same right where a fund's filing does not qualify for the price list ({K24}, para. 330). A foreign fund that the supervisor FINMA has not admitted for distribution in Switzerland gets into the price list only in exceptional cases ({K24}, para. 331). For a swap-based ETF on a share index, the taxable income is the index's net dividend yield ({K24}, para. 326). It is guidance from 2017, written mainly for fund managers. See {K24P}.")
p.replace_line("- **Fund domicile and withholding tax:**",
    "- **Fund domicile and withholding tax:** a foreign fund's income carries no Swiss withholding tax, and a Swiss fund's carries 35 percent, refunded to a resident; see [[withholding-tax]]. Open: what is withheld abroad on the dividends a fund receives, how that differs between Ireland, Luxembourg and other fund domiciles, and what comes back.")
p.replace_line("- **Swiss tax treatment:**",
    "- **Swiss tax treatment:** for direct federal tax the statute and two circulars, of 2017 and 2018, are read: capital gains on private assets are tax-free, and dividends and fund income are taxable, accumulated income included; a foreign fund without usable figures is assessed on an estimated market return. Open: the administration's price list itself and which funds are in it, whether the 2017 rules on admitting foreign funds for distribution still stand, the tax on wealth beyond the valuation rule, and cantonal taxes. See [[professional-securities-trading-switzerland]].")
p.replace_line("- **Physical against synthetic** replication, and which is which among the funds named.",
    "- **Physical against synthetic** replication: what each means, which is which among the funds named, and what it changes beyond the Swiss income-tax rule for swap-based funds noted above.")
p.sub("Three official circulars and two federal acts add the federal rules on capital gains, on dividends and fund income, and on the transfer duty, set out in the Switzerland section.",
      "Four official circulars and two federal acts add the federal rules on capital gains, on dividends and fund income, on the withholding tax for funds, and on the transfer duty, set out in the Switzerland section.")
p.sub("because the fund is looked through to its investors.",
      "because the fund is looked through to its investors. Circular no. 24 adds that the same holds for swap-based funds, whose taxable income is the net dividend yield of their index, and that a fund without usable figures is taxed on an estimate; so by the administration's guidance neither the share class nor the way a fund replicates its index takes the fund's income out of a Swiss resident's income tax.")
p.line_after("- [[estv-circular-25-collective-investment-schemes-2018]]: how the tax administration taxes funds and their investors, accumulating funds included.",
    "- [[estv-circular-24-collective-investment-schemes-2017]]: the list of accepted countries, how a foreign fund's taxable income is worked out, and what happens when it cannot be.\n- [[withholding-tax]]: the Swiss withholding tax on fund income and tax withheld abroad.")
p.save()

# ---------------------------------------------------------------- transfer duty
p = Page("concepts/swiss-securities-transfer-duty.md")
p.line_after("- The funds themselves, Swiss and foreign, are exempt investors for their own half",
    f"- **A later circular says the same from the fund's side.** Units of a Swiss fund: issue exempt, trading subject, redemption exempt ({K24}, paras. 57 and 59–60). Units of a foreign fund: issue subject, with the fund exempt and \"die halbe Abgabe für die andere Gegenpartei, den Anleger, grundsätzlich geschuldet\" (in English: the half duty for the other party, the investor, in principle owed); trading subject; redemption exempt ({K24}, paras. 294 and 298–299). A switch between classes inside one sub-fund of a foreign fund is subject only on any extra amount invested ({K24}, para. 306). The circular is of November 2017 and, like the one of 2011, is written for those who owe the duty, the dealers and the funds.")
p.line_after("- [[estv-circular-12-transfer-duty-2011]]: the administration's guidance for dealers.",
    "- [[estv-circular-24-collective-investment-schemes-2017]]: the administration's guidance on funds under the stamp duties.\n- [[withholding-tax]]: the other federal levy that touches a fund holding.")
p.save()

# ---------------------------------------------------------------- monthly index fund investing
p = Page("strategies/monthly-index-fund-investing.md")
p.sub("The taxable income per unit comes from the administration's price list, which was not read. See [[etfs-for-european-investors]].",
      f"The taxable income per unit comes from the administration's price list, which was not read. Where a foreign fund's figures cannot be established, the tax office assesses the income at its discretion on the return of the matching index ({K24}, para. 325). A Swiss fund's income also carries the withholding tax of 35 percent, paid out or accumulated, which a resident claims back; a foreign fund's income carries no Swiss withholding tax ({K24}, paras. 63, 79, 130 and 308). See [[etfs-for-european-investors]] and [[withholding-tax]].")
p.replace_line("- The tax treatment for a Swiss resident.",
    "- The tax treatment for a Swiss resident. For federal tax on capital gains see [[professional-securities-trading-switzerland]]; for the duty on each purchase see [[swiss-securities-transfer-duty]]; for federal tax on dividends and fund income see [[etfs-for-european-investors]]; for tax at source see [[withholding-tax]]. The administration's price list of taxable fund income, tax withheld abroad inside a fund, cantonal taxes and wealth tax are gaps.")
p.save()

# ---------------------------------------------------------------- professional securities trading
p = Page("concepts/professional-securities-trading-switzerland.md")
p.replace_line("- **The rest of Swiss investment tax.**",
    "- **The rest of Swiss investment tax.** For direct federal tax, dividends and fund income are on [[etfs-for-european-investors]], from the act and two circulars, and pension saving is on [[tax-advantaged-accounts]], from the act. The federal withholding tax is on [[withholding-tax]], so far for funds only. Wealth tax and cantonal taxes are open.")
p.save()

# ---------------------------------------------------------------- circular 25 source page
p = Page("sources/estv-circular-25-collective-investment-schemes-2018.md")
p.sub("And it leans on its companion, circular no. 24 on funds under the withholding tax and the stamp duties, and on that circular's annexes, none of which were read.",
      "And it leans on its companion, circular no. 24 on funds under the withholding tax and the stamp duties, which had not been read when this page was filed and was read afterwards: [[estv-circular-24-collective-investment-schemes-2017]].")
p.sub("Whether a particular fund is looked through follows from the four rules and from two lists that were not read: FINMA's list of foreign funds approved for distribution and the list of accepted countries in an annex of circular no. 24.",
      "Whether a particular fund is looked through follows from the four rules and from two lists: FINMA's list of foreign funds approved for distribution, which was not read, and the list of accepted countries in annex V of circular no. 24, read afterwards ([[estv-circular-24-collective-investment-schemes-2017|ESTV circular 24]], para. 348).")
p.sub("It does not say how an investor is taxed when a foreign fund reports nothing. It refers to circular no. 24 for the reporting rules (para. 13).",
      "It does not say how an investor is taxed when a foreign fund reports nothing. It refers to circular no. 24 for the reporting rules (para. 13), and that circular answers: assessment at discretion on a market return ([[estv-circular-24-collective-investment-schemes-2017|ESTV circular 24]], para. 325).")
p.sub("- **Its companion.** How the withholding tax and the stamp duties treat funds is the subject of circular no. 24.",
      "- **Its companion.** How the withholding tax and the stamp duties treat funds is the subject of circular no. 24; see [[estv-circular-24-collective-investment-schemes-2017]] and [[withholding-tax]].")
p.sub("the list of countries and the templates (paras. 13, 39, 123 and 148–155). None of that was read.",
      "the list of countries and the templates (paras. 13, 39, 123 and 148–155). None of that had been read when this page was filed. Circular no. 24 was read afterwards, in part; its page is [[estv-circular-24-collective-investment-schemes-2017]].")
p.sub("and the legend of annex V points to annex V (paras. 123 and 140).",
      "and the legend of annex V points to annex V (paras. 123 and 140). Circular no. 24 itself has the list as its annex V, so the first reference is the slip ([[estv-circular-24-collective-investment-schemes-2017|ESTV circular 24]], para. 281).")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 44 sources:", "The wiki rests on 45 sources:")
p.sub("three circulars of the Swiss Federal Tax Administration, and two Swiss federal acts. Another 5 videos and one circular of the Swiss Federal Tax Administration, no. 24 on funds under the withholding tax and the stamp duties, are captured and queued.",
      "four circulars of the Swiss Federal Tax Administration, and two Swiss federal acts. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 8 |", "| 1, primary records | 9 |")
p.sub("And three circulars of the Swiss Federal Tax Administration, in German, on when trading one's own securities counts as a business, on the securities transfer duty, and on funds and their investors: the administration's own guidance, from 2012, 2011 and 2018, and not the statute.",
      "And four circulars of the Swiss Federal Tax Administration, in German, on when trading one's own securities counts as a business, on the securities transfer duty, on funds and their investors, and on funds under the withholding tax and the stamp duties: the administration's own guidance, from 2012, 2011, 2018 and 2017, and not the statute.")
p.sub("Three circulars of the Swiss Federal Tax Administration and two federal acts, on stamp duties and on direct federal tax, are the official Swiss sources.",
      "Four circulars of the Swiss Federal Tax Administration and two federal acts, on stamp duties and on direct federal tax, are the official Swiss sources.")
p.sub("so an accumulating fund does not defer the income tax; the taxable amounts are published in the administration's price list.",
      "so an accumulating fund does not defer the income tax; the taxable amounts are published in the administration's price list. A fund set up abroad is treated like a Swiss one when it meets one of four rules, and Ireland and Luxembourg were on the administration's list of accepted supervision in November 2017. Where such a fund's figures cannot be established, the tax office estimates its income from the return of the matching index. The income of a Swiss fund carries the federal withholding tax of 35 percent, which a resident claims back, and the income of a foreign fund carries none; [[withholding-tax]] collects this and lists, market by market, what is still unread.")
p.replace_line("- **Switzerland.** Three official circulars, two of them more than a decade old",
    "- **Switzerland.** Four official circulars, two of them more than a decade old, and two statutes, for one federal tax, one duty and, for funds only, the withholding tax; and one broker's statement of which of its companies serves Swiss residents. Nothing on cantonal taxes, wealth tax beyond one valuation rule, the Withholding Tax Act, tax withheld abroad on a Swiss resident's dividends and what a treaty gives back, the administration's price list of fund income, the amounts and rules of pension saving, Swiss brokers or the franc. Whether the transfer duty arises at a broker abroad is answered only by the wiki's reading of the statute.")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line("- [[estv-circular-24-collective-investment-schemes-2017]]:", None)
p.line_after("- [[estv-circular-25-collective-investment-schemes-2018]]:",
    "- [[estv-circular-24-collective-investment-schemes-2017]]: The Swiss Federal Tax Administration's circular no. 24 of 2017, in German, read in part: funds under the withholding tax and the stamp duties. Swiss funds' income carries 35 percent whether paid out or kept, foreign funds' none; the list of countries whose supervision is accepted; how a foreign fund's taxable income is worked out and estimated when it cannot be. Guidance, written mainly for fund managers.")
p.line_after("- [[volatility-funds]]:",
    "- [[withholding-tax]]: Tax taken at source from dividends and interest. Switzerland's own, so far for funds only, and tax withheld abroad; a table of markets, most of them still gaps.")
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.sub("Still to read: circular no. 24 of 2017 on funds under the withholding tax and the stamp duties, which the owner approved as the next source and which holds the reporting rules for foreign funds; circular no. 15 on bonds and derivatives, cited by no. 12; and the administration's price list (*Kursliste HB*), in which the taxable income of funds is published",
      "Also read on 2026-12-10, in part: circular no. 24 of 2017 on funds under the withholding tax and the stamp duties ([[estv-circular-24-collective-investment-schemes-2017]]). Still to read: circular no. 15 on bonds and derivatives, cited by nos. 12 and 24; and the administration's price list (*Kursliste HB*), in which the taxable income of funds is published")
p.line_after("| The Federal Act on Direct Federal Tax. Read in part on 2026-12-10",
    "| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets. In order: the Federal Act on Withholding Tax, for the Swiss tax on dividends and interest and the refund; what the Confederation publishes on foreign taxes at source and treaty relief for Swiss residents, country by country; the federal rules on crediting foreign tax at source; then the treaty with the United States and what the broker withholds and which forms it asks for. Titles and addresses to be confirmed on the publishers' sites. Added 2026-12-10 | 1 | [[withholding-tax]], [[etfs-for-european-investors]], [[monthly-index-fund-investing]] |")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.append(f"""
## [2026-12-10] ingest | ESTV circular no. 24 on collective investment schemes under the withholding tax and the stamp duties (2017)

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is the administration's guidance and not the statute; it is dated November 2017 and its lists are as at 2017; it is written mainly for fund managers; and it was read in part.
- Source page: [[estv-circular-24-collective-investment-schemes-2017]].
- New topic page: [[withholding-tax]]. The takeaways note recommended waiting with it until the Withholding Tax Act is read. The owner replied that withholding tax is an important topic to look into for the most common markets, so the page was made now. It collects what the sources say, so far for funds only, has a table of markets in which most cells are gaps, and records the owner's remark under My view.
- Updated: [[etfs-for-european-investors]], [[swiss-securities-transfer-duty]], [[monthly-index-fund-investing]], [[professional-securities-trading-switzerland]], [[estv-circular-25-collective-investment-schemes-2018]], the overview, the index and [[source-suggestions-2026-12]].
- As the owner agreed, the wiki records that Ireland and Luxembourg were on the administration's list of accepted fund supervision as printed in November 2017, with the date and with no statement about any particular fund.
- Closed by this source: what happens when a foreign fund's figures cannot be established (assessment at discretion on a market return); which annex holds the list of countries (annex V; the reference to annex VI in circular no. 25 is a slip); the withholding tax on fund income.
- No conflict callout was needed.
- Found while filing and not in the takeaways note: the callout at the top of [[etfs-for-european-investors]] still said that every claim on the page came from creator videos, which stopped being true when the Switzerland section gained official sources; it now says so only for the rest of the page. Also added from the circular: the value of a foreign fund's unit for the tax on wealth is its net asset value on 31 December, and Luxembourg's subscription tax counts as a fee within the 1.5 percent cap.
- Still open: the Withholding Tax Act; tax withheld abroad on a Swiss resident's dividends, market by market, and treaty relief; the price list itself; whether the 2017 rules on admitting foreign funds for distribution still stand. A row for these sources was added to [[source-suggestions-2026-12]].
- Five videos remain queued.
""")
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
