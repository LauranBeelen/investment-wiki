# ============================================================ Faber
if "faber" in ON:
    FB = transcript("transcripts/google-talk-meb-faber-global-asset-allocation-raw.md")

    def fb(loc): return f"([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], {loc})"

    for ts, s in [("15:10", "a value of 45"), ("15:10", "a value of five"), ("18:17", "16% a year, net of inflation"),
                  ("18:17", "around 11"), ("18:17", "an average of 23"), ("18:17", "114 years"), ("28:11", "CAPEs above 40"),
                  ("37:29", "78% in the US"), ("37:59", "US is half"), ("05:15", "430 million"),
                  ("48:50", "100% of my net worth"), ("15:41", "real returns")]:
        qt(FB, ts, s, span=1)

    pe = P("indicators/s-and-p-500-pe-ratio.md")
    pe.before("## Why it matters\n",
        "**A fund seller's readings of the same measure.** Mebane Faber, in a talk of July 2014 (tier 3: he runs a firm whose fund buys the countries with the lowest ratios, and every figure is spoken from slides that are not in the capture). For the United States he gives an average since 1881 of " + qt(FB, "14:39", "around 16, 17 times earnings") + " " + fb("14:39") + ", 45 in the late 1990s and 5 in the early 1980s " + fb("15:10") + ", and " + qt(FB, "15:41", "around 26") + " at the time of the talk " + fb("15:41") + ". For Japan at its peak he reads from his chart " + qt(FB, "24:32", "like 95 or maybe it's 99") + " " + fb("24:32") + ".\n\n"
        "> [!warning] Conflict\n"
        "> Japan at its peak is 65 in Grantham's recollection and about 95 on Faber's chart. The United States in 2000 is 35 for Grantham, 43 for Lansing and 45 for Faber (all cited above). Lansing is the strongest source: tier 2, in writing, with the measure defined. Faber names the same measure and comes close to him. Grantham defines none, so his figures may be for another ratio. For Japan the wiki has no tier 2 reading.\n\n")
    pe.line_after("- The same link from a central bank's letter, still second-hand:",
        "- **A seller's own count points the same way.** Faber: " + qt(FB, "15:41", "The more you pay for stocks, the lower your future returns are.") + " " + fb("15:41") + ". By his figures the ten best years to buy in 114 years began at a ratio of about 11 and returned 16% a year after inflation, and the ten worst began at about 23 and lost money " + fb("18:17") + ". His tests are not published in the talk and count no costs or taxes. Tier 3, and it supports nothing by itself.")
    pe.line_after("- **Not for timing.**",
        "- **A blunt tool, in a user's own words.** Faber shows years that began dear and still did well: " + qt(FB, "17:46", "it is what we like to call a blunt tool") + " " + fb("17:46") + ".\n"
        "- **Across countries.** He says that buying " + qt(FB, "26:09", "the cheapest 25% of countries each year") + " by this ratio did much better than buying the dearest, and gives no figures " + fb("26:09") + ". His firm sells a fund that buys the cheapest countries " + fb("48:50") + ". The wiki holds no independent test.")

    P("concepts/market-bubbles.md").line_after("- Aswath Damodaran separates pricing from valuing",
        "- Mebane Faber gives a marker: markets are " + qt(FB, "28:11", "really expensive-- over 45") + ", the cyclically adjusted price-earnings ratio at the peak in the United States. He says China and India stood above 40 in 2006 and 2007 " + fb("28:11") + ". Against those who hold that bubbles cannot be identified: " + qt(FB, "14:39", "They do exist.") + " " + fb("14:39") + ". With the United States at about 26 in July 2014 he said " + qt(FB, "32:16", "The US is not in a bubble. It's nowhere close.") + " " + fb("32:16") + ". Tier 3; he sells funds built on the measure. See [[s-and-p-500-pe-ratio]].")

    P("concepts/global-diversification.md").sub("- No source uses the term. Tilbury comes closest:",
        "- One source uses the term. Mebane Faber asks his audiences how much of their shares is American, and the average answer is 78%: " + qt(FB, "37:29", "That's called home country bias.") + " " + fb("37:29") + ". The United States was then about half of the world's market value, so an indexer would hold half " + fb("37:59") + ". He says investors in Italy, Greece and Japan do the same with their own markets. Tier 3, July 2014: a show of hands at talks and not a survey, from a seller of global funds.\n"
        "- Among the creators Tilbury comes closest:")

    P("concepts/systematic-investing.md").before("## Criticisms and limits\n",
        "### A fund manager's two rules: Faber\n\n"
        "- **Value by country.** Each year buy the quarter of countries with the lowest cyclically adjusted price-earnings ratio " + fb("26:09") + "; see [[s-and-p-500-pe-ratio]].\n"
        "- **Trend.** Buy what is above its long-term trend and sell what is below. His summary: " + qt(FB, "57:44", "Historically, that doesn't add to returns. But it vastly reduces the drawdown and volatility.") + " " + fb("57:44") + ". He names no length of average in the talk.\n"
        "- **Who is speaking.** His firm managed about $430 million in July 2014 " + fb("05:15") + ", and he says all his own money is in its funds " + fb("48:50") + ". The tests are his own, shown on slides that are not in the capture, with no costs, taxes or data sources stated. Tier 3, and a seller's results.\n"
        "- A claim that a trend rule lowers losses without adding return is the opposite of what most sellers of such rules promise (this page's reading). Grimes's tables on [[moving-averages]] are the wiki's only published test of a rule of this kind.\n\n")

# ============================================================ remaining sources
exec(open("/tmp/claude-0/s/731405281177/scratchpad/scripts/rw9_more.py").read())
