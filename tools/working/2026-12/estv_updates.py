"""Topic-page updates for the ingest of the two ESTV circulars."""
import re
from pathlib import Path
src = Path(__file__).with_name("ibkr_updates.py").read_text()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])

K36 = "[[estv-circular-36-securities-trading-2012|ESTV circular 36]]"
K12 = "[[estv-circular-12-transfer-duty-2011|ESTV circular 12]]"
PST = "[[professional-securities-trading-switzerland]]"
STD = "[[swiss-securities-transfer-duty]]"

# ---------------------------------------------------------------- professional page: short selling is not borrowing money
p = Page("concepts/professional-securities-trading-switzerland.md")
p.sub("| [[short-selling]] and [[leverage]] | Borrowing to invest is what condition 4 asks about and what the circular calls the strongest sign |",
      "| [[leverage]]: buying on margin or with a loan | Borrowing to invest is what condition 4 asks about and what the circular calls the strongest sign. The circular does not mention short sales |")
p.save()

# ---------------------------------------------------------------- day-trading
p = Page("concepts/day-trading.md")
p.replace_line("- **Nothing on Switzerland.**",
    f"- **Switzerland, for one federal tax.** One official source covers how a Swiss resident's frequent trading is looked at for direct federal tax. Capital gains on private assets are tax-free; gains from trading that counts as self-employment are income ({K36}, paras. 3–4). The administration's safe harbour asks, among five conditions, that securities sold were held for at least six months and that the year's purchases plus sales stay within five times the opening balance ({K36}, paras. 10–11). Day trading meets neither (this page's reading). Outside the safe harbour the case is judged as a whole, with frequent trades, short holding periods and borrowed money in the foreground ({K36}, paras. 15 and 24–28). The circular is guidance from 2012 and covers that one tax. See {PST}. Cameron day trades in a US retirement account he calls \"tax-free\" ([[cameron-biggest-red-day|Cameron Jan 2021]], 12:46); that is a US arrangement and says nothing about Switzerland. The $25,000 rule above is a US rule; what the planned broker says about its reach is recorded above.")
p.replace_line("- The Swiss tax treatment of frequent trading.",
    f"- The Swiss tax treatment of frequent trading beyond direct federal tax: cantonal taxes, what else follows from being classed as self-employed, and case law since 2011. The federal administration's test is on {PST}.")
p.line_after("- [[low-float-momentum-pullback]]: one seller's screen",
    f"- {PST}: when a Swiss resident's trading counts as a business for federal tax.")
p.save()

# ---------------------------------------------------------------- leverage
p = Page("concepts/leverage.md")
p.replace_line("- **Country.**",
    "- **Country.** Margin terms and mortgage terms differ by broker and by country. Crosshill speaks of Europe in general and gives no terms. Tilbury's offers and examples are for the US and the UK. No source gives terms for Switzerland.")
p.line_after("- **Country.**",
    f"- **Borrowing changes the tax picture in Switzerland.** For direct federal tax, the administration calls the use of borrowed money the strongest sign that a person trades securities as a business, in which case capital gains are income and not tax-free ({K36}, paras. 4 and 6). Its safe harbour requires that the investments are not financed with debt, or that the taxable income from the securities exceeds the debt interest that falls on them ({K36}, para. 13). Private debt interest is deductible only up to gross investment income plus 50,000 francs ({K36}, para. 45). The circular is guidance from 2012 and covers that one tax. See {PST}.")
p.replace_line("- How borrowing against securities or property works for a Swiss resident.",
    f"- How borrowing against securities or property works for a Swiss resident: the terms, and the tax beyond the federal test on {PST}.")
p.line_after("- [[day-trading]]: borrowed money in small accounts",
    f"- {PST}: borrowed money as the strongest sign of trading as a business, for Swiss federal tax.")
p.save()

# ---------------------------------------------------------------- interactive-brokers
p = Page("entities/interactive-brokers.md")
p.line_after("- **The data a strategy needs is priced separately**",
    f"- **How the trader trades bears on Swiss tax.** For direct federal tax the administration looks first at how often securities are traded, how briefly they are held and whether money is borrowed. A systematic approach counts for less and does not suffice alone ({K36}, paras. 24–28 and 38). The account's statements are the record from which its five conditions would be worked out. See {PST}.")
p.replace_line("- **Swiss taxes and duties** on trades made through a foreign broker.",
    f"- **Swiss taxes and duties** on trades made through a foreign broker. The broker's pages say nothing. Two official circulars are now read. On federal income tax see {PST}. On the securities transfer duty, the circular describes a duty owed by a Swiss securities dealer that takes part in a trade and has no sentence on a broker abroad ({K12}, paras. 6 and 115). Whether any duty arises on a trade placed with this broker is open. See {STD}.")
p.line_after("- [[etfs-for-european-investors]]: brokers and funds for European investors.",
    f"- {STD}, {PST}: the two Swiss tax questions with an official source.")
p.save()

# ---------------------------------------------------------------- etfs-for-european-investors
p = Page("concepts/etfs-for-european-investors.md")
p.after("Tilbury's UK figures (the ISA, the capital gains allowance) and the US accounts are on [[tax-advantaged-accounts]].",
    f"\n\n**Switzerland, from an official source.** Crosshill says capital gains tax is \"usually\" due when an ETF is sold at a profit, and gives that for most countries ([[crosshill-investing-2026-europe|Crosshill 2025]], 23:19). That does not describe the Swiss federal case. For direct federal tax, capital gains from the sale of private assets are tax-free, and they become income only when the trading counts as self-employment ({K36}, paras. 3–4). Buying a fund and holding it sits inside the administration's safe harbour on holding period, borrowing and derivatives ({K36}, paras. 10, 13 and 14). The two statements do not conflict, since Crosshill hedges; the official one is the stronger and the only one about Switzerland. It is guidance from 2012 on one tax and says nothing on dividends, on income kept inside an accumulating fund, or on cantonal taxes. See {PST}.")
p.line_after("- The same pages block US-listed funds for retail clients",
    f"- An official circular on federal income tax: a capital gain on privately held securities, fund units included, is tax-free for direct federal tax unless the trading counts as a business ({K36}, paras. 3 and 17). See {PST}.")
p.line_after("- An official circular on federal income tax:",
    f"- An official circular on the securities transfer duty, as of March 2011. When a Swiss securities dealer takes part in a trade, a duty of 1.5 per mille of the price is due on a Swiss security and 3.0 per mille on a foreign one, half for each party ({K12}, paras. 6 and 11). A security is Swiss only when its issuer is resident, so a fund set up abroad is a foreign security wherever it is listed ({K12}, para. 18). Buying new units of a foreign fund is subject to the duty and buying new units of a Swiss fund is exempt ({K12}, paras. 65 and 67). Reinvested distributions are subject only when they go into a foreign fund ({K12}, para. 112). See {STD}.")
p.replace_line("None of the following is answered by any source.",
    "The following are answered by no source, or only in part where a line says so. They are listed as questions and deliberately left open.")
p.replace_line("- **Swiss tax treatment:**",
    f"- **Swiss tax treatment:** how dividends and income kept inside an accumulating fund are taxed, any tax on the holding itself, and cantonal taxes. For direct federal tax, capital gains on private assets are tax-free; see {PST}.")
p.replace_line("- **Stamp duty:**",
    f"- **Stamp duty:** the Swiss securities transfer duty is on {STD}, from a circular of 2011. Open: today's rates, whether it arises on a trade through a broker abroad, and what Swiss brokers charge clients for it.")
p.sub("For Switzerland the single stated fact is negative: by Crosshill's own account, the tax argument he gives for accumulating funds does not hold there, and he does not say what does. The page is therefore mostly a list of questions. It rests on Crosshill 2025 and the five Tilbury videos, all tier 4.",
    "For Switzerland the creator sources state one fact, and it is negative: by Crosshill's own account, the tax argument he gives for accumulating funds does not hold there, and he does not say what does. Two official circulars add the federal rule on capital gains and the transfer duty, both set out in the Switzerland section. The page is still mostly a list of questions. Apart from those circulars and one broker's pages it rests on Crosshill 2025 and the five Tilbury videos, all tier 4.")
p.line_after("- [[tax-advantaged-accounts]]: account types by country.",
    f"- {STD}, {PST}: the Swiss duty on trades, and the federal line between investing and trading as a business.")
p.save()

# ---------------------------------------------------------------- tax-advantaged-accounts
p = Page("concepts/tax-advantaged-accounts.md")
p.replace_line("- No other source mentions Swiss accounts, pensions or investment taxes.",
    f"- An official circular on the securities transfer duty lists, among Swiss pension institutions, \"Bankstiftungen, die im Rahmen der Säule 3a Gelder zur Altersvorsorge entgegennehmen\" (in English: bank foundations that take in money for old-age provision under pillar 3a) ({K12}, para. 5). That shows such foundations exist. The circular says nothing on what pillar 3a is, who may pay in, the limits or the tax treatment.")
p.line_after("- An official circular on the securities transfer duty lists,",
    f"- An official circular on federal income tax says capital gains on private assets are tax-free for direct federal tax unless the trading counts as a business ({K36}, para. 3). The exemption it describes attaches to private assets and not to a type of account (this page's reading). See {PST}.")
p.line_after("- An official circular on federal income tax says capital gains",
    "- No other source mentions Swiss accounts, pensions or investment taxes.")
p.replace_line("- Whether Switzerland has a tax-advantaged account for an individual's own investments",
    "- Whether Switzerland has a tax-advantaged account for an individual's own investments, what may be held in it, its limits and its withdrawal rules. One official source names pillar 3a without describing it.")
p.replace_line("- How dividends, capital gains and wealth are taxed in an ordinary Swiss brokerage account.",
    f"- How dividends and wealth are taxed in an ordinary Swiss brokerage account, and how cantons treat capital gains. The federal rule on capital gains is on {PST}.")
p.line_after("- [[etfs-for-european-investors]]: tax on funds by country",
    f"- {PST}: the federal rule on capital gains, and when trading counts as a business.")
p.save()

# ---------------------------------------------------------------- llm-trading-agents
p = Page("concepts/llm-trading-agents.md")
p.line_after("**Open design question: signing in.**",
    f"\n**A Swiss tax question for the trader.** This is this page's reading of one official circular. For direct federal tax, capital gains on private assets are tax-free and gains from trading that counts as self-employment are income ({K36}, paras. 3–4). The administration puts frequent trades, short holding periods, borrowed money and derivatives beyond hedging in the foreground. A systematic or planned approach is a lesser sign that does not suffice alone ({K36}, paras. 24–31 and 38). Trades placed by an authorised third party count as the taxpayer's own; the circular names a bank and a trustee and does not discuss software ({K36}, para. 39). So what a strategy does is what the test looks at, and not that a program runs it. Nothing is decided here. See {PST}.")
p.replace_line("- Rules that apply to a Swiss resident running automated orders.",
    f"- Rules that apply to a Swiss resident running automated orders, beyond the federal tax test on {PST}.")
p.line_after("- [[paper-trading]]: what a paper record can and cannot show.",
    f"- {PST}: how Swiss federal tax looks at frequent, systematic trading.")
p.save()

# ---------------------------------------------------------------- low-float-momentum-pullback
p = Page("strategies/low-float-momentum-pullback.md")
p.replace_line("- **Tax.** How frequent trading is taxed for a Swiss resident",
    f"- **Tax.** For Swiss direct federal tax, capital gains are tax-free only on private assets. The administration's safe harbour requires, among five conditions, a holding period of at least six months and a year's turnover within five times the opening balance ({K36}, paras. 10–11). A strategy that holds for minutes meets neither (this page's reading), so the question would be decided on the whole picture, in which frequent trades and short holding periods are in the foreground ({K36}, paras. 15 and 24–26). On the business side gains are income and recorded losses are deductible ({K36}, paras. 4 and 41). A test of this strategy states results before any of that. See {PST}.")
p.line_after("- **Tax.** For Swiss direct federal tax,",
    f"- **Swiss transfer duty.** Whether any arises on trades placed with a broker abroad is open. See {STD}.")
p.line_after("- [[day-trading]]: the screen, and the odds.",
    f"- {PST}: how Swiss federal tax looks at frequent trading.")
p.save()

# ---------------------------------------------------------------- pullback-to-broken-swing-level
p = Page("strategies/pullback-to-broken-swing-level.md")
p.replace_line("- **Tax.** How frequent trading is taxed for a Swiss resident",
    f"- **Tax.** For Swiss direct federal tax, the administration's safe harbour for tax-free private capital gains requires that securities sold were held for at least six months ({K36}, para. 10). Trades held for hours or days fall outside it, and the case is then judged as a whole ({K36}, para. 15). See {PST}.")
p.save()

# ---------------------------------------------------------------- monthly-index-fund-investing
p = Page("strategies/monthly-index-fund-investing.md")
p.replace_line("- The tax treatment for a Swiss resident, which is a gap",
    f"- The tax treatment for a Swiss resident. For federal tax on capital gains see {PST}; for the duty on each purchase see {STD}. Tax on dividends and on income kept inside a fund is a gap (see [[etfs-for-european-investors]]).")
p.after("Which funds, account and broker a Swiss resident would use is a gap. See [[etfs-for-european-investors]] and [[interactive-brokers]].",
    f"\n\nTwo official circulars add the following, each with its limits. For direct federal tax, capital gains on private assets are tax-free, and buying every month and holding for years sits inside the administration's safe harbour on holding period, borrowing and derivatives ({K36}, paras. 3, 10, 13 and 14). Each purchase made through a Swiss securities dealer carries the securities transfer duty, which as of March 2011 was 1.5 per mille of the price for the buyer's half on a fund set up abroad ({K12}, paras. 11 and 18). Whether the duty arises at a broker abroad is open. See {PST} and {STD}.")
p.save()

# ---------------------------------------------------------------- backtesting-pitfalls, short-selling, systematic-investing
p = Page("concepts/backtesting-pitfalls.md")
p.replace_line("- How to model costs and delisted companies in a test.",
    f"- How to model costs and delisted companies in a test. For a Swiss resident the costs include tax on gains where trading counts as a business and, where a Swiss dealer takes part, the transfer duty; see {PST} and {STD}.")
p.save()

p = Page("concepts/short-selling.md")
p.replace_line("- Whether and how a Swiss resident can short US stocks, and how the results are taxed.",
    f"- Whether and how a Swiss resident can short US stocks, and how the results are taxed. The federal circular on trading as a business does not mention short sales; see {PST}.")
p.save()

p = Page("concepts/systematic-investing.md")
p.replace_line("- **Nothing on Switzerland**:",
    f"- **Little on Switzerland**: which markets and products a Swiss resident can trade this way is open. How frequent trading is looked at for federal tax is on {PST}: a systematic approach is a lesser sign there, and turnover, holding period and borrowing weigh most ({K36}, paras. 24–28 and 38).")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 39 sources: one chairman's letter, 28 YouTube videos, six blog articles, one set of court filings, one company statement, and two sets of pages from a broker's website and support material. Another 5 videos and two circulars of the Swiss Federal Tax Administration are captured and queued.",
      "The wiki rests on 41 sources: one chairman's letter, 28 YouTube videos, six blog articles, one set of court filings, one company statement, two sets of pages from a broker's website and support material, and two circulars of the Swiss Federal Tax Administration. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 3 | ", "| 1, primary records | 5 | ")
p.sub("what it says in its own praise is recorded as a claim |",
      "what it says in its own praise is recorded as a claim. And two circulars of the Swiss Federal Tax Administration, in German, on when trading one's own securities counts as a business and on the securities transfer duty: the administration's own guidance, from 2012 and 2011, and not the statute |")
p.replace_line("**Europe and Switzerland.**",
    "**Europe and Switzerland.** One creator video addresses European investors, and one broker's pages say which of its companies serves Swiss residents. Two circulars of the Swiss Federal Tax Administration are the first official Swiss sources. For direct federal tax, capital gains on private assets are tax-free; a test of five conditions, and beyond it a weighing of turnover, borrowed money and derivatives, says when trading one's own securities becomes a business. A transfer duty, 1.5 or 3.0 per mille of the price as of 2011, is due when a Swiss securities dealer takes part in a trade. See [[professional-securities-trading-switzerland]], [[swiss-securities-transfer-duty]], [[etfs-for-european-investors]], [[tax-advantaged-accounts]], [[housing-as-an-investment]] and [[interactive-brokers]].")
p.sub("\n\n## What is missing",
      "\n- **Is capital gains tax due when a fund is sold?** A creator says usually, for most countries. For Swiss direct federal tax an official circular says gains on private assets are tax-free. The creator hedges, so the two do not collide, but his line does not describe the Swiss case. See [[etfs-for-european-investors]].\n\n## What is missing")
p.replace_line("- **Switzerland.** One sentence on ETF taxation",
    "- **Switzerland.** Two official circulars, on one federal tax question and one duty, both more than a decade old; one sentence on ETF taxation; and one broker's statement of which of its companies serves Swiss residents. Nothing on cantonal taxes, tax on dividends and fund income, wealth tax, pension pillars, fund domicile, Swiss brokers or the franc. Whether the transfer duty arises at a broker abroad is open.")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.line_after("- [[interactive-brokers-support-pages-2026-12]]:",
    "- [[estv-circular-36-securities-trading-2012]]: The Swiss Federal Tax Administration's circular no. 36 of 2012, in German: when trading one's own securities counts as a business for direct federal tax. Five conditions under which it never does, and how a case outside them is weighed. Guidance, not the statute; case law up to 2011.")
p.line_after("- [[estv-circular-36-securities-trading-2012]]: The Swiss Federal Tax Administration's circular no. 36 of 2012, in German: when",
    "- [[estv-circular-12-transfer-duty-2011]]: The Swiss Federal Tax Administration's circular no. 12 of 2011, in German, with its schema on derivatives: the securities transfer duty owed when a Swiss securities dealer takes part in a trade, its rates, exemptions and procedure. Guidance, not the statute; nothing on a broker abroad.")
p.replace_line("- [[estv-circular-36-securities-trading-2012]]: The Swiss Federal Tax Administration's circular no. 36 of 2012 on when", None)
p.replace_line("- [[estv-circular-12-transfer-duty-2011]]: The Swiss Federal Tax Administration's circular no. 12 of 2011 on the", None)
p.replace_line("- [[tax-advantaged-accounts]]:",
    "- [[tax-advantaged-accounts]]: Account types by country as the sources name them. Switzerland is mostly a gap.")
p.line_after("- [[etfs-for-european-investors]]:",
    "- [[swiss-securities-transfer-duty]]: The Swiss stamp duty on trades in shares, bonds and fund units through a Swiss securities dealer, from a circular of 2011: rates, who owes it, what is exempt. Whether it arises at a broker abroad is open.")
p.line_after("- [[day-trading]]:",
    "- [[professional-securities-trading-switzerland]]: When a Swiss resident's trading of their own securities counts as a business for direct federal tax, so that gains are income: the administration's five-condition test and its weighing outside it, set against the styles on this wiki.")
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line("| Federal Tax Administration (ESTV): circulars on the taxation",
    "| Federal Tax Administration (ESTV). Read on 2026-12-09: circular no. 36 on when private trading counts as a business ([[estv-circular-36-securities-trading-2012]]) and circular no. 12 on the securities transfer duty ([[estv-circular-12-transfer-duty-2011]]). Still to read: circular no. 24 on collective investment schemes and circular no. 15 on bonds and derivatives, both cited by no. 12; the administration's material on how the income of funds is taxed; the official price list of taxable values | 1 | [[etfs-for-european-investors]], [[tax-advantaged-accounts]], [[professional-securities-trading-switzerland]], [[swiss-securities-transfer-duty]] |")
p.replace_line("| Federal act and guidance on stamp duty on securities transactions",
    "| The Federal Act on Stamp Duties as in force today, and any publication of the administration on the transfer duty later than circular no. 12 of 2011, in particular on foreign members of a Swiss exchange and on trades through a broker abroad. Updated 2026-12-09 | 1 | [[swiss-securities-transfer-duty]]: today's rates, and the open question on a broker abroad |")
p.line_after("| The Federal Act on Stamp Duties as in force today,",
    "| Federal Supreme Court decisions on professional securities trading since 2011, starting from those the circular cites (2C_868/2008, 2C_766/2010, 2C_385/2011). Added 2026-12-09 | 1 | [[professional-securities-trading-switzerland]]: whether practice has moved since 2012 |")
p.line_after("| Federal Supreme Court decisions on professional securities trading since 2011,",
    "| The tax administration of the owner's canton: its guidance on professional securities trading and on tax on investment income and wealth. Added 2026-12-09 | 1 | [[professional-securities-trading-switzerland]], [[tax-advantaged-accounts]]: cantonal taxes, which the federal circular does not cover |")
p.line_after("| The tax administration of the owner's canton:",
    "| A Swiss broker's price list and tax information, for how the transfer duty reaches a client's statement. Added 2026-12-09 | 1 for its own terms | [[swiss-securities-transfer-duty]] |")
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(f"{len(DONE)} pages written")
