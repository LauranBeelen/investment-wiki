"""Topic-page updates for the ingest of sif-germany-treaty-effects-2023."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-10"
S = "sif-germany-treaty-effects-2023"
G = f"[[{S}|Germany sheet and leaflet]]"
GT = f"[[{S}\\|Germany sheet and leaflet]]"
SIF = "[[sif-treaty-limits-foreign-taxes-2026|SIF treaty limits 2026]]"
SIFT = "[[sif-treaty-limits-foreign-taxes-2026\\|SIF treaty limits 2026]]"
C24 = "[[estv-circular-24-collective-investment-schemes-2017|ESTV circular 24]]"
DAM = "[[estv-leaflet-da-m-foreign-tax-credit-2020|ESTV leaflet DA-M]]"
IBW = "[[interactive-brokers-website-2026-12|IBKR website 2026]]"

# ---------------------------------------------------------------- withholding-tax
p = Page("concepts/withholding-tax.md")
p.sub("What they deduct under their own law it has for the United States only.",
      "What they deduct under their own law it has for the United States and for Germany only.")
p.sub("; and the federal sheet on the effects of the tax agreement with the United States, status 1 January 2020. Those are Swiss and official.",
      "; the federal sheet on the effects of the tax agreement with the United States, status 1 January 2020; and the federal sheet on the agreement with Germany, status 1 December 2023, with the tax administration's leaflet on relief from German tax, version of February 2024. Those are Swiss and official.")
p.after("a person who in fact pays no Swiss income tax because their income is below the taxable minimum ([[estv-leaflet-da-m-foreign-tax-credit-2020|ESTV leaflet DA-M]], paras. 13 and 16).",
        f" The agreement with Germany has an exception, which the credit leaflet names without describing it: a person who gets no relief from the German tax because of a home or a stay in Germany, or as a newcomer from Germany, still receives the credit ({G}, paras. 22, 23 and 66; {DAM}, para. 19).")
p.before("## By market\n", f"""### Germany: what is deducted, and how the excess is reclaimed

From the Federal Tax Administration's leaflet on relief from German tax, version of February 2024. The State Secretariat for International Finance's sheet on the agreement, status 1 December 2023, has one sentence on dividends, and it points to that leaflet ({G}, para. 5).

- **Under German law.** A capital income tax (*Kapitalertragsteuer*) of 25 percent, raised by a solidarity surcharge (*Solidaritätszuschlag*) of 5.5 percent of that rate: "Demnach beträgt die Kapitalertragsteuer 26.375%." (in English: the capital income tax therefore comes to 26.375 percent) ({G}, paras. 33 and 44).
- **Under the agreement.** The leaflet's table sets a relief of 10 against the 25 and leaves Germany 15 on dividends as the general rule ({G}, paras. 33–34). 5 remain on the dividends of border power plants, and nothing on those of a subsidiary held at least 10 percent for a year ({G}, paras. 35–36). Interest carries no German tax, except on profit-participating paper, where 25 remain ({G}, paras. 39–40).
- **The part to reclaim.** The table leaves out the surcharge, and the leaflet says only that the amount of the relief would have to be adjusted if the rate changed ({G}, para. 44). An older circular of the same administration gives the figure, for Swiss funds as at 1 January 2017: with a tax of 26.375 percent "die Steuerentlastung erhöht sich entsprechend auf 11.375 %" (in English: the relief rises accordingly to 11.375 percent) ({C24}, para. 344). Applying that to an individual's dividend, 26.375 less 15, is this wiki's reading, as the owner agreed.
- **From the tax office, on application.** The relief "erfolgt für Dividenden, Zinsen und Lizenzgebühren im Wege der Rückerstattung oder vorgelagert im Wege der Freistellung" (in English: takes place for dividends, interest and royalties by way of refund or, beforehand, by way of exemption), and on the German side only the Federal Central Tax Office (*Bundeszentralamt für Steuern*) in Bonn is in charge ({G}, para. 46). The leaflet has nothing like the American form that is handed to the payer.
- **How to apply.** On online forms through that office's portal, after a one-time registration, and "Alle Anträge sind über das BOP elektronisch zu übermitteln." (in English: all applications are to be sent electronically through the BOP) ({G}, paras. 48, 55 and 59).
- **By when.** Four years after the end of the calendar year in which the dividend was received; the limit does not end before a year has passed since the tax was paid over ({G}, para. 60).
- **The papers.** A certificate of residence, issued by the cantonal or communal tax office of the place of residence, and the tax certificate (*Steuerbescheinigung*) "der inländischen (deutschen) Depot-/Zahlstelle" (in English: of the domestic, that is German, custodian or paying agent) ({G}, paras. 61–62). The leaflet adds that from 1 January 2025 the certificate is to be arranged by electronic transmission ({G}, para. 62).
- **The decision.** The office transfers the refund to the address given in the application. An exemption is granted as a rule for three years ({G}, para. 63).
- **In Switzerland.** For the holdings of natural persons "wird die deutsche Steuer auf Dividenden von 15% unter bestimmten Voraussetzungen angerechnet" (in English: the German tax on dividends of 15 percent is credited under certain conditions), and for the conditions the leaflet points to the leaflet on the credit ({G}, para. 65).
- **Who gets no relief from the German tax.** A person taxed on expenditure; a person with a permanent home in Germany or a habitual stay there of at least six months in the calendar year; and a person who was fully liable to tax in Germany for at least 5 years, for income due in the year in which that liability ended and in the 5 calendar years after it ({G}, paras. 21–23). The last rule does not apply to Swiss citizens, nor to others who moved to Switzerland to take up genuine employment ({G}, para. 25). The second and the third group still receive the Swiss credit for dividends ({G}, paras. 22–23).
- **German investment funds.** Distributions paid to a person resident abroad "unterliegen keiner Kapitalertragsteuer in Deutschland" (in English: are subject to no capital income tax in Germany). Germany instead levies corporation tax on domestic and foreign investment funds for their German dividends, and there is no Swiss credit for that tax ({G}, para. 43).
- **The agreement** is of 11 August 1971, and the latest protocol to it that the administration's page lists was concluded on 27 October 2010 ({G}, paras. 78 and 93–94).
- **The sheet's own caution.** It is for information, "ohne jegliche Garantie seitens der Schweizerischen Eidgenossenschaft für deren Richtigkeit" (in English: without any guarantee by the Swiss Confederation of its correctness), and for the other state's law it tells taxpayers to check with that state's authorities ({G}, para. 11). The leaflet carries no such note; one of its items, on companies with a seat in Germany, has the text of another ({G}, paras. 27–28).

""")
p.replace_line("| Germany | ",
    f"| Germany | 26.375 under German law, a capital income tax of 25 plus the solidarity surcharge, by a leaflet of February 2024 ({GT}, para. 44). Under the agreement dividends 15, interest 0; other rates for profit-participating paper ({SIFT}, paras. 22 and 109; {GT}, paras. 34 and 37–40). Relief is by refund, or beforehand by exemption, from the German tax office ({GT}, para. 46) "
    f"| Credit in Switzerland for the 15 ({GT}, para. 65; {SIFT}, para. 107). The excess, 11.375 points on this page's reading, is reclaimed from the German Federal Central Tax Office: online, within four years after the end of the calendar year of receipt, with a certificate of residence and the German custodian's tax certificate ({GT}, paras. 46 and 59–62) "
    f"| The overview of 2026, and the federal sheet of 2023 with the leaflet of 2024. The agreement and German sources not read. Nothing on shares held through a custodian outside Germany |")
p.sub("What is withheld on the dividends the fund itself receives: gap |",
      f"What is withheld on the dividends the fund itself receives: gap. For German dividends one leaflet says that Germany levies corporation tax on foreign investment funds too, without giving the rate, and that there is no Swiss credit for it ({GT}, para. 43) |")
p.sub("What a country deducts when it pays, and so how much has to be reclaimed there, is in a source for the United States only. That source is a Swiss sheet which states the position on 1 January 2020 and disclaims any guarantee ([[sif-usa-treaty-effects-2020|SIF USA overview 2020]], paras. 3 and 16). The time limits for a reclaim are in no source for the other markets.",
      f"What a country deducts when it pays, and so how much has to be reclaimed there, is in a source for the United States and for Germany only. The American source is a Swiss sheet which states the position on 1 January 2020 and disclaims any guarantee ([[sif-usa-treaty-effects-2020|SIF USA overview 2020]], paras. 3 and 16). The time limits for a reclaim are in no source for the other four markets.\n"
      f"- **German law from a Swiss leaflet.** The German rate, the portal, the papers and the four years come from a leaflet of the Swiss tax administration of February 2024, under a sheet that disclaims any guarantee ({G}, para. 11). The leaflet announces a change for 1 January 2025 that no later source confirms, one of its items carries the wrong text, and it has no word on shares held through a custodian outside Germany ({G}, paras. 62 and 27–28). The figure of 11.375 percent is from a circular on Swiss funds as at 1 January 2017 ({C24}, para. 344).")
p.sub("First, what the other state deducts under its own law, which is a gap for every market but the United States.",
      "First, what the other state deducts under its own law, which is a gap for every market but the United States and Germany.")
p.line_after("- **When the form lapses.**",
    "- **The three layers for a German dividend.** First 26.375 percent under German law. Second 15 under the agreement. Third the Swiss credit for that 15, up to the Swiss tax on the dividend. The difference from the American case lies in the second step. Nothing in the leaflet lets the payer leave out the 11.375 points on the strength of a form: they come back from the German tax office on an online application, within four years, or are spared by an exemption obtained beforehand, and the leaflet does not say whether a private shareholder can have one. On that reading a German dividend arrives net of 26.375 percent, and getting to 15 takes an application in Germany on top of the one to the canton for the credit.\n"
    f"- **The paper for the German reclaim, and its price at the broker.** The leaflet asks for the tax certificate of the German custodian or paying agent ({G}, para. 62). The owner's broker is not a German custodian, and the leaflet has no word on that case. The broker's price page lists a voucher request for dividends on German shares, named \"Einzelsteuerbescheinigung\" there, at EUR 30 per line, as captured on 9 December 2026 ({IBW}, para. 1524). Neither source says that the voucher is the certificate. If it is, the sum is this: EUR 30 is 11.375 percent of about EUR 264, so for one line the fee equals the reclaimable part of a gross dividend of that size.")
p.sub("An American dividend arrives net of 15 percent where the agreed rate is applied at payment, and net of 30 where it is not. See [[backtesting-pitfalls]].",
      "An American dividend arrives net of 15 percent where the agreed rate is applied at payment, and net of 30 where it is not. A German dividend arrives net of 26.375 percent unless an exemption is in place, and the 11.375 points above the agreed rate come back only on an application in Germany. See [[backtesting-pitfalls]].")
p.sub("Tax above the agreed rate that is not reclaimed abroad is outside the credit, which counts only tax that cannot be reclaimed.",
      "Tax above the agreed rate that is not reclaimed abroad is outside the credit, which counts only tax that cannot be reclaimed. For a German dividend that is the 11.375 points, once the four years have run out.")
p.sub("- **Foreign dividends held directly:** for the markets other than the United States, what is deducted under their own law when a dividend is paid, whether the agreed rate can be had at once, and the time limits and forms for a reclaim. For the United States, anything after 1 January 2020 and any American source. The agreements themselves were not read.",
      "- **Foreign dividends held directly:** for the United Kingdom, France, the Netherlands and Japan, what is deducted under their own law when a dividend is paid, whether the agreed rate can be had at once, and the time limits and forms for a reclaim. For the United States, anything after 1 January 2020 and any American source. For Germany, anything after February 2024 and any German source: whether the change announced for 1 January 2025 took place, whether a private shareholder can obtain an exemption beforehand, and who issues the tax certificate when the shares are held through a custodian outside Germany. The agreements themselves were not read.")
p.sub("- **Funds set up abroad:** what is withheld on the dividends an Irish or Luxembourg fund receives, and whether fund domicile changes it.",
      f"- **Funds set up abroad:** what is withheld on the dividends an Irish or Luxembourg fund receives, and whether fund domicile changes it. For German dividends there is one statement, that Germany taxes foreign funds too and Switzerland gives no credit for it ({G}, para. 43); the rate is missing.")
p.sub("paras. 1519 and 1527); what a voucher contains is not said.",
      f"paras. 1519 and 1527); what a voucher contains is not said. For German shares it lists one at EUR 30 per line ({IBW}, para. 1524); whether that is the German custodian's tax certificate which a reclaim in Germany needs is in no source.")
p.line_after("- [[sif-usa-treaty-effects-2020]]:",
    f"- [[{S}]]: what Germany deducts, what the agreement leaves it, and how the excess is reclaimed, from a sheet of 2023 and a leaflet of 2024.")
p.save()

# ---------------------------------------------------------------- interactive-brokers
p = Page("entities/interactive-brokers.md")
p.sub("What it deducts from the dividends of German, French, Dutch, British, Japanese or Swiss shares, and whether it applies Switzerland's agreements with those states, is not said.",
      f"What it deducts from the dividends of German, French, Dutch, British, Japanese or Swiss shares, and whether it applies Switzerland's agreements with those states, is not said. For German shares a federal leaflet gives what German law deducts, 26.375 percent, and says that relief comes from the German tax office on application ({G}, paras. 44 and 46); what arrives in an account at this broker is in no source.")
p.sub("What a voucher contains, and whether it or the Form 1042-S serves for the Swiss refund or credit, is not said. See [[withholding-tax]].",
      f"What a voucher contains, and whether it or the Form 1042-S serves for the Swiss refund or credit, is not said. For a reclaim of German tax the federal leaflet asks for the tax certificate of the German custodian or paying agent ({G}, para. 62). The price page names its voucher for German shares \"Einzelsteuerbescheinigung\" ({IBW}, para. 1524), and neither source says that the one is the other. See [[withholding-tax]].")
p.save()

# ---------------------------------------------------------------- other source pages
p = Page("sources/estv-leaflet-da-m-foreign-tax-credit-2020.md")
p.after("There is an exception under the agreement with Germany (paras. 19 and 24).",
        f" The leaflet on relief from German tax says what it is: a person with a home or a stay in Germany, and a newcomer from Germany, get no relief from the German tax and still receive the credit ({G}, paras. 22, 23 and 66).")
p.save()
p = Page("sources/sif-treaty-limits-foreign-taxes-2026.md")
p.after("profit-participating loans and dividend-right certificates (para. 109).",
        f" The leaflet on relief from German tax has the same cases, with what remains to Germany in each: [[{S}]].")
p.save()
p = Page("sources/interactive-brokers-website-2026-12.md")
p.after("anything on American shares, and anything on the American form W-8BEN. See [[withholding-tax]].",
        f" A federal leaflet asks for the German custodian's tax certificate with a reclaim of German tax; whether the voucher for German shares is that paper is in neither source: [[{S}]].")
p.save()
p = Page("sources/estv-circular-24-collective-investment-schemes-2017.md")
p.after("the Netherlands, Norway, Austria, Sweden and Spain (para. 344).",
        f" For Germany a footnote of that annex gives the tax with the solidarity surcharge as 26.375 percent and the relief as 11.375 percent (para. 344). The leaflet on relief from German tax, of 2024, has the first figure and not the second: [[{S}]].")
p.save()

# ---------------------------------------------------------------- overview
p = Page("overview.md")
p.sub("The wiki rests on 51 sources:", "The wiki rests on 52 sources:")
p.sub("and two federal overviews of Switzerland's tax treaties, one of the rates for all states and one of the agreement with the United States. Another 5 videos and the federal sheet on the tax agreement with Germany, with the leaflet it points to, are captured and queued.",
      "and three federal overviews of Switzerland's tax treaties, one of the rates for all states, one of the agreement with the United States and one of the agreement with Germany, filed with the leaflet it points to. Another 5 videos are captured and queued.")
p.sub("| 1, primary records | 15 |", "| 1, primary records | 16 |")
p.sub("status 1 January 2020: a three-page summary that disclaims any guarantee, and not the agreement |",
      "status 1 January 2020: a three-page summary that disclaims any guarantee, and not the agreement. And the federal sheet on the agreement with Germany, in German, status 1 December 2023, with the tax administration's leaflet on relief from German tax, of February 2024: a Swiss account of German rates and procedure, with a disclaimer and a slip in the print, and not the agreement |")
p.sub("and two federal overviews of the tax treaties are the official Swiss sources.",
      "and three federal overviews of the tax treaties, one of them with a leaflet, are the official Swiss sources.")
p.sub("the form runs for the year of signing and three more. What the other states deduct under their own law is unread, and so is what the broker deducts from the dividends of other countries' shares.",
      "the form runs for the year of signing and three more. For Germany a federal sheet of 1 December 2023 points to a leaflet of February 2024: Germany deducts 26.375 percent, the agreement leaves it 15, and the difference comes back only on an online application to the German tax office within four years, with a certificate of residence and the German custodian's tax certificate. That difference is 11.375 points by an older circular's figure for funds, which the wiki applies to individuals as its own reading. The broker lists a voucher for German shares at EUR 30 per line, and no source says that it is that certificate. What the United Kingdom, France, the Netherlands and Japan deduct under their own law is unread, and so is what the broker deducts from the dividends of shares outside the United States.")
p.sub("one summary table of treaty rates and one sheet on the agreement with the United States;",
      "one summary table of treaty rates, one sheet on the agreement with the United States and one sheet with a leaflet on the agreement with Germany;")
p.sub("what states other than the United States deduct from a Swiss resident's dividends under their own law",
      "what states other than the United States and Germany deduct from a Swiss resident's dividends under their own law")
p.save()

# ---------------------------------------------------------------- index
p = Page("index.md")
p.replace_line(f"- [[{S}]]:", None)
p.line_after("- [[sif-usa-treaty-effects-2020]]:",
    f"- [[{S}]]: The State Secretariat for International Finance's sheet on the tax agreement with Germany, status 1 December 2023, filed with the leaflet it points to, the Federal Tax Administration's leaflet on relief from German tax (R-D-M, February 2024), and the administration's page for Germany, in German: 26.375 percent deducted under German law, 15 left to Germany on dividends, the rest reclaimed online from the German Federal Central Tax Office within four years, and who gets no relief. Tier 1 as federal guidance; a Swiss account of German law, with a disclaimer and a slip in the print, and not the agreement.")
p.sub("What is deducted in fact is covered for the United States, from a federal sheet of 2020 and the broker's own pages, and is a gap for the other markets.",
      "What is deducted in fact is covered for the United States, from a federal sheet of 2020 and the broker's own pages, and for Germany, from a federal sheet of 2023 and a leaflet of 2024 with the reclaim procedure. It is a gap for the other markets.")
p.save()

# ---------------------------------------------------------------- suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.sub("; and the tax administration's leaflet on the credit, version of October 2020 ([[estv-leaflet-da-m-foreign-tax-credit-2020]]). Next, as the owner agreed: the federal sheet on the agreement with Germany, of the same series as the one on the United States (www.estv.admin.ch, on its pages for single states). Then: the sheets of that series for the United Kingdom, France, the Netherlands and Japan;",
      f"; the tax administration's leaflet on the credit, version of October 2020 ([[estv-leaflet-da-m-foreign-tax-credit-2020]]); and the federal sheet on the agreement with Germany, status 1 December 2023, with the leaflet on relief from German tax, of February 2024 ([[{S}]]). Next, as the owner agreed: the federal sheet on the agreement with the United Kingdom, of the same series (www.estv.admin.ch, on its pages for single states). Then: the sheets of that series for France, the Netherlands and Japan; for Germany, a German source on the capital income tax, the reclaim and whether the change announced for 2025 took place (the Federal Central Tax Office, www.bzst.de), and the consultation agreement of 19 December 2022 on the relief procedure, which the administration's page for Germany lists;")
p.save()

# ---------------------------------------------------------------- log
p = Page("log.md")
p.text = p.text.rstrip("\n") + f"""

## [2026-12-10] ingest | federal sheet on the agreement with Germany, with the leaflet on relief from German tax (R-D-M)

- Filed [[{S}]] at tier 1, as the owner confirmed: the sheet of 1 December 2023, the leaflet of February 2024 and the tax administration's page for Germany as one source, with its limits (two dates and neither recent, a disclaimer, a Swiss account of German law, a slip in the print).
- [[withholding-tax]]: a new section on Germany (26.375 percent deducted, 15 left to Germany, relief by refund or exemption from the German Federal Central Tax Office, online, within four years, with a certificate of residence and the German custodian's tax certificate; who gets no relief; German funds); the Germany row of the table by market filled in; the exception for Germany added to the rules of the credit; three readings under "In practice"; gaps and criticisms rewritten.
- The 11.375 points: the takeaways note called this the wiki's own reading. While filing, the figure turned up in a source already held, a footnote in circular no. 24's annex for Swiss funds as at 1 January 2017. It is now cited from there, and only its application to an individual's dividend is labelled as the wiki's reading.
- [[interactive-brokers]]: the broker's voucher for German shares put beside the tax certificate that the leaflet asks for, with the statement that neither source says the one is the other, as the owner agreed.
- Pointers on the source pages of the credit leaflet, the treaty overview, the broker's website and circular no. 24. Overview, index and suggestions updated.
- Nothing in the source contradicts the wiki. Next, as the owner agreed: the federal sheet on the agreement with the United Kingdom.
"""
DONE.append(p)

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
