import sys; sys.path.insert(0, "/tmp/claude-0/s/731405281177/scratchpad/scripts")
from lint_lib import *
assert "1.5 % des NAV" in para("estv-circular-24-collective-investment-schemes-2017", 217)
assert "steuerlich unbeachtlich" in pages("estv-circular-15-bonds-and-derivatives-2017")[8]
assert "Kreisschreiben Nr. 24 der ESTV vom 1. Januar 2009" in whole("estv-circular-12-transfer-duty-2011")
assert "The version of 1 January 2027 is not captured" in whole("swiss-direct-federal-tax-act-2026")
assert "Retrieved: 2026-12-10" in rawfile("interactive-brokers-tax-pages-2026-12") and "9 pages downloaded" in rawfile("interactive-brokers-tax-pages-2026-12")
C15 = "[[estv-circular-15-bonds-and-derivatives-2017|ESTV circular 15]]"
f = "concepts/funded-pensions.md"
sub(f, "The letter does not mention the Swiss pension system, and the US vehicles it discusses (Social Security, 401(k) plans, Trump Accounts) are not open to a Swiss resident.",
    "The letter does not mention the Swiss pension system. Whether a Swiss resident can use the US vehicles it discusses (Social Security, 401(k) plans, Trump Accounts) is in no source; see the gaps on [[tax-advantaged-accounts]].")
sub(f, "- The only source so far argues for funded pensions and comes from a firm", "- The only source on pension reform, the Fink letter, argues for funded pensions and comes from a firm")
f = "concepts/swiss-securities-transfer-duty.md"
sub(f, "This page rests on two official sources. The first is", "This page rests on four official sources: the act and three circulars of the tax administration. Two carry most of it. The first is")
sub(f, "Both are in German; the English renderings are this wiki's.", "Circulars no. 15 and no. 24, both of 2017, are used for derivatives and for funds. All four are in German; the English renderings are this wiki's.")
sub(f, "The two sources are the statute and the administration's own explanation of it. They are the strongest kind of source the wiki has for what a Swiss dealer has to declare. Neither holds data:",
    "The sources are the statute and the administration's own explanations of it. They are the strongest kind of source the wiki has for what a Swiss dealer has to declare. None holds data:")
sub(f, "and the second was not read ([[estv-circular-12-transfer-duty-2011|ESTV circular 12]], paras. 35 and 88).",
    "and the second in its edition of 20 November 2017, where circular no. 12 refers to the edition of 1 January 2009 ([[estv-circular-24-collective-investment-schemes-2017|ESTV circular 24]], paras. 57 and 294; [[estv-circular-12-transfer-duty-2011|ESTV circular 12]], paras. 35 and 88).")
sub(f, "- **Practice since 2011:** any publication of the administration on the duty later than circular no. 12.",
    "- **Practice since 2017:** any publication of the administration on the duty later than circulars no. 15 and no. 24 of 2017.")
sub(f, "the other Swiss tax question with an official source.", "the federal line between investing and trading as a business.")
f = "concepts/etfs-for-european-investors.md"
sub(f, "- No source cites a law, a tax authority or a fund document for anything on this page.", "- Outside the Switzerland section, no source cites a law, a tax authority or a fund document for anything on this page.")
sub(f, "- The only other mention of Switzerland in any source is about the franc.", "- The only other mention of Switzerland in a creator source is about the franc.")
sub(f, "No other source mentions the country. Tilbury tells", "Further official Swiss sources, on the withholding tax and on tax withheld abroad, are on [[withholding-tax]]. Tilbury tells")
sub(f, "paras. 312, 317, 319 and 321)", "paras. 217, 312, 317, 319 and 321)")
sub(f, "([[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]], paras. 36, 55 and 108); it has no note on funds",
    "([[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]], paras. 36, 55 and 108). The sheet on the Irish agreement has an Irish tax at source of 25 percent on dividends; the two are set against each other in the conflict note on [[withholding-tax]]. The overview has no note on funds")
f = "concepts/tax-advantaged-accounts.md"
sub(f, "## How it works\n\n- **Ordinary account.** Tax is due when investments are sold at a gain (",
    "## How it works\n\nAs creators in the United States and the United Kingdom describe it. Every citation in this section is tier 4, and the rules are those of their countries; the Swiss case is under \"Switzerland\" below.\n\n- **Ordinary account.** Yang and Tilbury say tax is due when investments are sold at a gain (")
sub(f, "- **Opening is not investing.** Many people open these accounts, pay in every month and never buy anything (", "- **Opening is not investing.** Tilbury says many people open these accounts, pay in every month and never buy anything (")
sub(f, "- **Tax should not drive the decision.** Paying tax on a profit can be better than keeping a bad investment (", "- **Tax should not drive the decision.** Tilbury's point is that paying tax on a profit can be better than keeping a bad investment (")
sub(f, "- An official circular on the securities transfer duty lists,", "- An official circular of March 2011 on the securities transfer duty lists,")
sub(f, "- An official circular on federal income tax says", "- An official circular of July 2012 on federal income tax says")
sub(f, "- No other source mentions Swiss accounts, pensions or investment taxes.",
    "- No other source describes a Swiss account or pension scheme. Swiss investment taxes are on [[withholding-tax]], [[etfs-for-european-investors]] and [[swiss-securities-transfer-duty]].")
f = "concepts/professional-securities-trading-switzerland.md"
sub(f, "The act has no carry-forward for losses on private assets.",
    f"The parts of the act read have no carry-forward for losses on private assets (this page's reading). For futures and options the administration says such losses on private assets are disregarded for tax ({C15}, p. 8).")
sub(f, "The circular predates the change, and whether it will be revised is not known.",
    "The circular predates the change, and whether it will be revised is not known. A version of the act for 1 January 2027 changes franc amounts in Art. 14, 24, 33 and 36 and was not captured; whether the 50,000 francs is among them was not checked.")
sub(f, "the other Swiss levy the wiki has an official source for.", "the federal duty on trades.")
sub("concepts/withholding-tax.md", "- **Derivatives.** Gains from dealing in forwards and options are not subject to the withholding tax (",
    "- **Derivatives.** By the administration's circular no. 15 of 2017, gains from dealing in forwards and options are not subject to the withholding tax (")
f = "entities/interactive-brokers.md"
sub(f, "is read on the same terms ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]]).",
    "is read on the same terms ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]]). A second follow-up of nine pages on tax for customers outside the United States was captured on 10 December 2026 ([[interactive-brokers-tax-pages-2026-12|IBKR tax pages 2026]]).")
sub(f, "All as of 9 December 2026, and all the firm's own statements.", "As of 9 December 2026, and 10 December for the pages on tax. These are the firm's own statements unless a federal sheet is named.")
sub(f, "Nothing in the 56 pages read is a daily loss limit", "Nothing in the 56 pages of its website and support material read is a daily loss limit")
sub(f, "For direct federal tax the administration looks first at", "For direct federal tax the administration, by its circular of July 2012, looks first at")
sub(f, "For German shares a federal leaflet gives what German law deducts,", "For German shares a federal leaflet of February 2024 gives what German law deducts,")
sub(f, "the two Swiss tax questions with an official source.", "the Swiss duty on trades, and the federal line between investing and trading as a business.")
finish()
