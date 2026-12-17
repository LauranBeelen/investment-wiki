"""Topic-page updates for the ingest of sif-luxembourg-treaty-effects-2022."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"
S = "sif-luxembourg-treaty-effects-2022"
X = f"[[{S}|SIF Luxembourg sheet 2022]]"
XT = f"[[{S}\\|SIF Luxembourg sheet 2022]]"
SIF = "[[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]]"
SIFT = "[[sif-treaty-limits-foreign-taxes-2026\\|SIF treaty limits 2026]]"
ORD = "[[swiss-foreign-tax-credit-ordinance-2024|Foreign Tax Credit Ordinance 2024]]"
ORDT = "[[swiss-foreign-tax-credit-ordinance-2024\\|Foreign Tax Credit Ordinance 2024]]"
I = "[[sif-ireland-treaty-effects-2022|SIF Ireland sheet 2022]]"

# ---------------------------------------------------------------- withholding-tax
p = Page("concepts/withholding-tax.md")
p.sub("What they deduct under their own law it has for the United States, Germany, the United Kingdom, France, the Netherlands, Japan and Ireland only.",
      "What they deduct under their own law it has for the United States, Germany, the United Kingdom, France, the Netherlands, Japan, Ireland and Luxembourg only.")
p.sub("; and the federal sheet on the agreement with Ireland, status 1 January 2022. Those are Swiss and official.",
      "; the federal sheet on the agreement with Ireland, status 1 January 2022; and the federal sheet on the agreement with Luxembourg, status 1 January 2022. Those are Swiss and official.")
p.after("see the section on Ireland below and the callout at its end.",
        " For Luxembourg the sheet on that agreement has a tax of 15 percent, which equals the ceiling; see the section on Luxembourg below.")
p.before("## By market\n", f"""### Luxembourg: 15 percent, which is what the agreement allows

From the State Secretariat for International Finance's sheet on the agreement of 21 January 1993, which states the position on 1 January 2022. The sheet has nothing on funds set up in Luxembourg.

- **The rate.** The Luxembourg tax at source on dividends is 15 percent ({X}, paras. 11–13).
- **No relief for an individual.** The table has three rows for dividends. For a company with a holding of 10 percent and for a pension institution the 15 is relieved in full. For all others (*übrige*) the relief is a hyphen and 15 is left ({X}, paras. 11–13).
- **Companies with holdings.** The full refund is for Swiss companies that have held at least 10 percent of the paying company's share capital for two years without a break. "Bei einer Haltedauer unter 2 Jahren ist eine Reduktion auf 5 % anwendbar." (in English: where it was held for less than 2 years, a reduction to 5 % applies) ({X}, para. 19).
- **Nothing to reclaim, as this page reads it.** The Luxembourg tax on an individual's dividend equals what the agreement leaves Luxembourg, 15 percent ({SIF}, para. 55). The ordinance credits tax that cannot be reclaimed and was levied in line with the agreement ({ORD}, para. 43). So nothing is reclaimed in Luxembourg and the 15 is a matter for the Swiss credit. The sheet has no sentence that says so.
- **Relief and refund, for those who are entitled.** Applications are made with the Luxembourg form 901bis, from the Luxembourg tax authority's website ({X}, para. 23). "Anträge auf Entlastung müssen dem Schuldner vor der ersten Ausschüttung der Dividenden des betreffenden Jahres zugehen" (in English: applications for relief must reach the debtor before the first distribution of dividends of the year concerned), and applications for a refund "spätestens am 31. Dezember des Jahres, das auf die Ausschüttung der Dividenden folgt" (in English: at the latest on 31 December of the year that follows the distribution of the dividends) ({X}, para. 24).
- **Interest.** The table names no Luxembourg tax on interest from bonds and bank deposits ({X}, para. 15), and the overview says that Luxembourg levies none on interest ({SIF}, para. 125). Interest that depends on the debtor's profit is treated as a dividend ({X}, para. 20).
- **In Switzerland.** The sheet has one line on the credit, a pointer to the leaflet on it ({X}, para. 25). The overview gives the credit for Luxembourg as for every state ({SIF}, paras. 55 and 107).
- **The agreement** is of 21 January 1993 and has been in force since 19 February 1994. Two additional agreements amend it, the second in force since 11 July 2013 ({X}, paras. 28–33).
- **The sheet's own caution.** The same words as in the other sheets of the series: for information, without any guarantee, and the partner state's law is to be checked with its authorities ({X}, para. 26). It was almost five years old when it was read, and its contents name a form that the file does not contain ({X}, paras. 3 and 7).

""")
p.replace_line("| Luxembourg, as the state of the payer | ",
    f"| Luxembourg, as the state of the payer | 15 under Luxembourg law, as at 1 January 2022, which is what the agreement allows; no Luxembourg tax named on interest from bonds and bank deposits ({XT}, paras. 13 and 15; {SIFT}, paras. 55 and 125) "
    f"| Nothing to reclaim for an individual, as this page reads the sheet's row and the rules of the credit ({XT}, para. 13; {ORDT}, para. 43). Credit in Switzerland ({SIFT}, para. 107). For those entitled to relief: the Luxembourg form 901bis, and for a refund 31 December of the year after the distribution ({XT}, paras. 23–24) "
    f"| The overview of 2026 and the sheet of 2022, which agree. The agreement and Luxembourg sources not read. For funds set up there see the row below |")
p.sub("is in a source for the United States, Germany, the United Kingdom, France, the Netherlands, Japan and Ireland only.",
      "is in a source for the United States, Germany, the United Kingdom, France, the Netherlands, Japan, Ireland and Luxembourg only.")
p.line_after("- **Irish law from a Swiss sheet of 2022.**",
    f"- **Luxembourg law from a Swiss sheet of 2022.** The 15 percent, the form and the two time limits come from a two-page federal sheet with a disclaimer, status 1 January 2022 ({X}, paras. 3 and 26). That an individual has nothing to reclaim is this page's reading of one table row and of the rules of the credit, and not a sentence of the sheet. The sheet still refers to the agreement on the taxation of savings, its contents name a form that the file does not contain, and it has nothing on funds ({X}, paras. 19 and 7).")
p.sub("for the United States, Germany, the United Kingdom, France, the Netherlands, Japan and Ireland, and for no other state.",
      "for the United States, Germany, the United Kingdom, France, the Netherlands, Japan, Ireland and Luxembourg, and for no other state.")
p.line_after("- **An Irish dividend.**",
    f"- **A Luxembourg dividend.** By the sheet, 15 percent is deducted from the dividend of a Luxembourg company, and that is what the agreement leaves Luxembourg ({X}, para. 13). As this page reads it, nothing is reclaimed in Luxembourg and no form is needed there, and the whole 15 is a matter for the Swiss credit, as for a Dutch dividend. The sheet is about the Luxembourg tax on dividends and names no kind of payer. A fund set up in Luxembourg is not a case in it.")
p.sub("and net of 25 percent where the Irish exemption was not applied. See [[backtesting-pitfalls]].",
      "and net of 25 percent where the Irish exemption was not applied. A Luxembourg company's dividend arrives net of 15 percent. See [[backtesting-pitfalls]].")
p.after("in which cases it does not apply, and the time limit for a refund.",
        " For Luxembourg, anything after 1 January 2022 and any Luxembourg source: whether 15 percent is what is deducted from every dividend of a Luxembourg company, and which paper proves the Luxembourg tax for the Swiss credit.")
p.after(f"and not what the fund itself loses ({I}, paras. 5–14).",
        f" The sheet on the agreement with Luxembourg has nothing on funds either: its row for other recipients of dividends names no kind of payer ({X}, para. 13).")
p.line_after("- [[sif-ireland-treaty-effects-2022]]:",
    f"- [[{S}]]: what Luxembourg deducts, 15 percent with no relief for an individual, the form and the time limits for those entitled to relief, status 1 January 2022.")
p.save()

# ---------------------------------------------------------------- interactive-brokers
p = Page("entities/interactive-brokers.md")
p.after("whether this broker applies that exemption is in no source.",
        f" For the shares of Luxembourg companies a federal sheet, status 1 January 2022, has a Luxembourg tax of 15 percent, which is what the agreement allows, with no relief for an individual ({X}, para. 13).")
p.save()

# ---------------------------------------------------------------- the treaty overview's source page
p = Page("sources/sif-treaty-limits-foreign-taxes-2026.md")
p.after("(in English: Luxembourg and Sweden levy no tax at source on interest) (para. 125).",
        f" The sheet on the agreement with Luxembourg, read afterwards, names no Luxembourg tax on interest from bonds and bank deposits and has a tax of 15 percent on dividends, with no relief for recipients other than companies with holdings and pension institutions: [[{S}]].")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 57 sources:", "The wiki rests on 58 sources:")
p.sub("and eight federal overviews of Switzerland's tax treaties, one of the rates for all states and one each of the agreements with the United States, Germany, the United Kingdom, France, the Netherlands, Japan and Ireland, the one on Germany filed with the leaflet it points to. Another 5 videos and the federal sheet on the tax agreement with Luxembourg are captured and queued.",
      "and nine federal overviews of Switzerland's tax treaties, one of the rates for all states and one each of the agreements with the United States, Germany, the United Kingdom, France, the Netherlands, Japan, Ireland and Luxembourg, the one on Germany filed with the leaflet it points to. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 21 |", "| 1, primary records | 22 |")
p.sub("that disclaims any guarantee and has nothing on funds, and not the agreement |",
      "that disclaims any guarantee and has nothing on funds, and not the agreement. And the federal sheet on the agreement with Luxembourg, in German, status 1 January 2022: a two-page summary of the Luxembourg tax and the procedure that disclaims any guarantee and has nothing on funds, and not the agreement |")
p.sub("and eight federal overviews of the tax treaties, one of them with a leaflet, are the official Swiss sources.",
      "and nine federal overviews of the tax treaties, one of them with a leaflet, are the official Swiss sources.")
p.sub("The sheet has nothing on funds set up in Ireland. What the broker deducts",
      "The sheet has nothing on funds set up in Ireland. For Luxembourg a federal sheet, status 1 January 2022, has a tax of 15 percent on dividends, which is what the agreement allows; the wiki reads that as nothing to reclaim for an individual, as for the Netherlands. That sheet has nothing on funds either. What the broker deducts")
p.sub("one sheet each on the agreements with the United Kingdom, France, the Netherlands, Japan and Ireland;",
      "one sheet each on the agreements with the United Kingdom, France, the Netherlands, Japan, Ireland and Luxembourg;")
p.sub("what states other than the United States, Germany, the United Kingdom, France, the Netherlands, Japan and Ireland deduct from a Swiss resident's dividends under their own law",
      "what states other than the United States, Germany, the United Kingdom, France, the Netherlands, Japan, Ireland and Luxembourg deduct from a Swiss resident's dividends under their own law")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line(f"- [[{S}]]:", None)
p.line_after("- [[sif-ireland-treaty-effects-2022]]:",
    f"- [[{S}]]: The State Secretariat for International Finance's sheet on the effects of the tax agreement with Luxembourg, status 1 January 2022, in German, with the tax administration's page for Luxembourg: a Luxembourg tax on dividends of 15 percent, relieved in full for companies with holdings and for pension institutions and not at all for others, no tax named on interest from bonds and bank deposits, a Luxembourg form, and a refund deadline at the end of the year after the distribution. Tier 1 as a federal summary; it disclaims any guarantee, was almost five years old when read, has no sentence on private shareholders and nothing on funds, and is not the agreement.")
p.sub("for France, the Netherlands and Ireland, from federal sheets of 2022, and for Japan, from a federal sheet of 2023.",
      "for France, the Netherlands, Ireland and Luxembourg, from federal sheets of 2022, and for Japan, from a federal sheet of 2023.")
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.sub("; and the federal sheet on the agreement with Ireland, status 1 January 2022 ([[sif-ireland-treaty-effects-2022]]). Next, as the owner agreed: the federal sheet on the agreement with Luxembourg, of the same series (www.estv.admin.ch, on its pages for single states). Then: a source on the fund question itself, which the sheet on Ireland does not cover: what a fund set up in Ireland or Luxembourg loses to tax at source on the dividends it receives, and whether its own distributions carry a tax there; for Ireland,",
      f"; the federal sheet on the agreement with Ireland, status 1 January 2022 ([[sif-ireland-treaty-effects-2022]]); and the federal sheet on the agreement with Luxembourg, status 1 January 2022 ([[{S}]]). With these the owner's list of markets is read for shares held directly. Open, and put to the owner on 2026-12-10 without a fund being named: a source on the fund question itself, which the sheets on Ireland and Luxembourg do not cover: what a fund set up in Ireland or Luxembourg loses to tax at source on the dividends it receives, and whether its own distributions carry a tax there. The audited annual report of one fund set up in Ireland would show the tax withheld on its dividends as a figure; it needs the fund's name and its provider's website allowed in the environment, or the report in the Drive folder. Also open: for Luxembourg, a Luxembourg source on the tax on dividends and the form 901bis (the Luxembourg tax authority, impotsdirects.public.lu, which is not yet allowed in the environment); for Ireland,")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.text = p.text.rstrip("\n") + f"""

## [2026-12-10] ingest | federal sheet on the effects of the agreement with Luxembourg (status 1 January 2022)

- Filed [[{S}]] at tier 1 with its limits: an old date, a disclaimer, a Swiss account of Luxembourg law, no sentence on private shareholders, nothing on funds and loose editing. The tier, the limits and the reading below were put to the owner in the takeaways note; the owner's reply was to move on.
- [[withholding-tax]]: a new section on Luxembourg (a Luxembourg tax on dividends of 15 percent; relief in full for companies with a holding of 10 percent held for two years and for pension institutions, none for others; no Luxembourg tax named on interest from bonds and bank deposits; the Luxembourg form 901bis; a relief application before the year's first distribution and a refund application by 31 December of the following year); Luxembourg's row of the table by market rewritten; one reading under "In practice"; gaps and criticisms updated.
- Carried as the wiki's own reading: an individual has nothing to reclaim in Luxembourg, because the Luxembourg tax equals what the agreement allows. It rests on the sheet's row for other recipients and on the ordinance's rule for the credit. The same position as for the Netherlands.
- No conflict: the sheet agrees with the treaty overview on dividends, holdings, pension institutions and interest.
- The fund question stays a gap: the sheet has nothing on funds set up in Luxembourg.
- Pointers on [[interactive-brokers]] and on the treaty overview's page. Overview, index and suggestions updated.
- With this, each state on the owner's list is read for shares held directly. A source on funds was proposed to the owner and is open; no fund was named.
"""
DONE.append(p)

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
