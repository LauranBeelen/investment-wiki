# ============================================================ Malkiel
ML = transcript("transcripts/google-talk-malkiel-random-walk-raw.md")


def ml(loc): return f"([[google-talk-malkiel-random-walk|Malkiel Google talk]], {loc})"


for ts, s in [("22:07", "8.66%"), ("22:07", "6.66"), ("22:07", "1994"), ("28:27", "358 mutual funds"), ("28:27", "119"),
              ("01:05", "28 years as a Director"), ("06:10", "'94 to 2008"), ("06:10", "7% return"),
              ("06:42", "missed the best 10 days"), ("06:42", "practically nothing"), ("06:42", "best 30 days"),
              ("09:29", "11.6%"), ("08:53", "DALBAR"), ("08:53", "1988"), ("09:29", "2007"),
              ("13:25", "January 1996"), ("14:30", "8¾%"), ("14:00", "60% stocks"), ("18:16", "2000 to 2010")]:
    qt(ML, ts, s, span=1)

ixf = P("concepts/index-funds.md")
ixf.line_after("- **Bogle himself.**",
    "- **Malkiel,** whose book put the case to general readers, in a talk of 2010. The argument from costs: " + qt(ML, "24:22", "investing has to be a zero-sum game", span=2) + " before costs, so that after them most investors must trail the market " + ml("24:22–25:34") + ". Two figures from his slides: of all US mutual funds from 1994 to 2009 the cheapest quarter returned 8.66% a year and the dearest 6.66% " + ml("21:33–22:07") + ", and of the 358 funds that existed in 1970 only 119 were left in 2009, so that " + qt(ML, "28:57", "these data have what we call survivorship bias in them") + " " + ml("28:27–28:57") + ". His advice: " + qt(ML, "32:23", "at least the core of your portfolio oughta be in low cost index funds") + " " + ml("32:23") + ". Tier 3. The figures are spoken and their sources unnamed. The host says he was a director of Vanguard for 28 years " + ml("01:05") + ", and he works with a company whose China funds he recommends later in the talk " + ml("40:12") + ".")
ixf.line_after("- **The founder of the first index fund for the public,**",
    "- **An academic with ties to fund companies:** Burton Malkiel (above).")
ixf.sub("This is the only figure on this page attributed to a named publication, and the wiki has not ingested the report.",
        "The wiki has not ingested the report.")

P("concepts/market-efficiency-and-return-predictability.md").line_after("- **A second investor, closer to the theory.**",
    "- **The populariser's own wording.** Burton Malkiel, whose book carried the random walk to general readers, claims less than the textbook version: " + qt(ML, "23:14", "markets are reasonably efficient") + " " + ml("23:14") + ". Of the hundred-dollar bill on the pavement he tells students to pick it up, " + qt(ML, "24:22", "because it isn't gonna be there for long") + " " + ml("24:22") + ". He adds that the case for index funds does not need efficiency at all, only the arithmetic of costs; see [[index-funds]]. Tier 3.")

tm = P("concepts/time-in-the-market.md")
tm.line_after("| [[call-to-leap-starting-from-zero\\|Call to Leap 2025]], 15:31–16:03 |",
    "| [[google-talk-malkiel-random-walk\\|Malkiel Google talk]], 06:10–06:42 | 1994 to 2008 | 7% a year | 10 best days: \"practically nothing\". 30 best days: a negative return | None given |")
tm.sub("All four versions are for the S&P 500", "All five versions are for the S&P 500")
tm.sub("and missing the worst days raises returns (unsourced). The letter does not address this. Neither do the three creator versions.",
       "and missing the worst days raises returns. One source concedes it. Burton Malkiel, who shows the best-days figure himself, answers a listener who objects: " + qt(ML, "48:42", "It's also true that your return wouldn't have been nearly as bad if you had missed the 10 worst days.") + " " + ml("48:42") + ". His reply is that nobody can do either. Fink's letter does not address the point, and neither do the three creator versions.")

P("concepts/investor-behaviour.md").before("### What trading cost households at one broker\n",
    "- A second named study, also second-hand. Malkiel cites the firm DALBAR: from 1988 to 2007 the market returned 11.6% a year and " + qt(ML, "09:29", "the average investor got only 4½%") + " " + ml("08:53–09:29") + ". He notes that the period ends at a market top. The study has not been read here, and how it computes the investor's return is not explained in the talk. Tier 3.\n\n")

aa = P("concepts/asset-allocation.md")
aa.before("## Synthesis\n",
    "- **A first figure for rebalancing.** Malkiel: a mix of 60% in a total US stock index fund and 40% in a broad bond index, from January 1996 to December 2009, returned 8¾% a year when left alone, and rebalanced once a year " + qt(ML, "15:01", "well over 1% point higher") + " " + ml("13:25–15:01") + ". His own work, shown on a slide: one period, which holds two market crashes, with no costs or taxes stated. Tier 3.\n\n")
aa.line_after("| [[motley-fool-bogle-index-funds-interview\\|Bogle interview]], 08:51–09:56, 22:29 |",
    "| [[google-talk-malkiel-random-walk\\|Malkiel Google talk]], 1:06:37 | For someone who is fifty, " + qt(ML, "1:06:37", "at least half in stocks, maybe more") + ". He tells of a client too nervous for that who agreed on a third | Age, nerves |")

gd = P("concepts/global-diversification.md")
gd.sub("- One source uses the term. Mebane Faber asks",
       "- Two talks use the term. Burton Malkiel: " + qt(ML, "34:34", "people have a home country bias, they have much too much of their money in their home country") + " " + ml("34:34") + ". Tier 3, 2010.\n- Mebane Faber asks")
gd.sub("Thin. No source gives the returns of US and non-US shares over a stated period.",
       "Thin. One talk gives a figure for a stated period: over the decade from 2000 to 2010, when world shares ended about where they began, " + qt(ML, "18:51", "emerging markets gave you a 10% annual rate of return") + " " + ml("18:16–18:51") + ". It is spoken from a slide with no source named, by a speaker who works with a seller of China funds. No other source gives the returns of US and non-US shares over a stated period.")
