hdr = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/rw7.py").read().split("LA = paras(")[0]
exec(hdr)

BO = pages("papers/barber-odean-online-investors-2002-raw.md")
LO = transcript("transcripts/google-talk-andrew-lo-adaptive-markets-raw.md")
BG = transcript("transcripts/motley-fool-bogle-index-funds-interview-raw.md")
MK = transcript("transcripts/google-talk-howard-marks-most-important-thing-raw.md")


def bo(loc): return f"([[barber-odean-online-investors-2002|Barber and Odean 2002]], {loc})"
def lo(loc): return f"([[google-talk-andrew-lo-adaptive-markets|Lo Google talk]], {loc})"
def bg(loc): return f"([[motley-fool-bogle-index-funds-interview|Bogle interview]], {loc})"
def mk(loc): return f"([[google-talk-howard-marks-most-important-thing|Marks Google talk]], {loc})"


for d, n, s in [(BO, 8, "1,607"), (BO, 8, "78,000"), (BO, 18, "35 basis points a month (4.2% annually"),
                (BO, 18, "20 basis points a month (2.4% annually, not statistically"),
                (BO, 23, "29 basis points a month (3.5% annually"), (BO, 23, "30 basis points a month (3.6% annually)"),
                (BO, 23, "12 basis points (1.4% annually)"), (BO, 23, "at the 1% level"),
                (BO, 21, "from 73.7% to 95.5%"), (BO, 21, "95.5% versus 48.2%"),
                (BO, 11, "from 3.3% to 2.5%"), (BO, 11, "from 1.1% to 0.9%"), (BO, 11, "more than $1,000")]:
    assert nrm(s) in d[n], (n, s)
for ts, s in [("05:46", "twelve basis points"), ("05:46", "about a hundred and twelve"), ("06:48", "$30 at 7%"),
              ("06:48", "$10 at 5%"), ("09:56", "approximately 50/50"), ("22:29", "probably 3 out of 4"),
              ("23:33", "1929"), ("23:33", "90%"), ("14:38", "1975"), ("14:38", "1976")]:
    qt(BG, ts, s, span=1)
for ts, s in [("05:18", "60/40 stocks and bonds"), ("20:31", "Bernie Madoff"), ("20:01", "S&P 500"), ("19:29", "1990 to 2008")]:
    qt(LO, ts, s, span=1)

# ------------------------------------------------------------ Drive id
f = WIKI / "sources" / "barber-odean-online-investors-2002.md"
t = f.read_text(encoding="utf-8")
assert t.count("\ndrive_id:\n") == 1
f.write_text(t.replace("\ndrive_id:\n", "\ndrive_id: 1vx5qg7lLDnWEh09GXo6mEAVfhypuhALY\n"), encoding="utf-8")

# ------------------------------------------------------------ investor-behaviour
p = Page("concepts/investor-behaviour.md")
p.before("### Selling winners and keeping losers\n",
    "### The same broker's households, before and after they traded by computer\n\n"
    "A later study by the same two authors (tier 2, published in a journal in 2002).\n\n"
    "- **The sample.** 1,607 households that moved from placing trades by telephone to placing them by computer, found among the 78,000 households of the study above " + bo("p. 8") + ". The authors say the earlier study used " + q(BO, 5, "the same dataset from which the sample analyzed here is drawn") + " " + bo("p. 5") + ". It is a closer look at part of one sample and not a second one.\n"
    "- **Before the move.** They beat the market by 35 basis points a month before costs, 4.2% a year, and by 20 basis points after costs, which the paper calls not statistically significant " + bo("p. 18") + ".\n"
    "- **After the move.** After costs they trailed the market by 29 basis points a month, 3.5% a year, with a p-value of 0.13. Against the portfolios they held at the start of each year, their trading cost them 3.6% a year, and households of similar size that stayed on the telephone 1.4%; both figures and the gap between them are significant at the 1% level " + bo("p. 23") + ".\n"
    "- **More trading.** Their turnover rose from 73.7% to 95.5% a year. Afterwards the households that stayed on the telephone turned over 48.2% " + bo("p. 21") + ".\n"
    "- **Cause not shown.** These households might have traded more in any case, and the authors write that they are " + q(BO, 21, "unable to dismiss this possibility") + " " + bo("p. 21") + ". That good returns made them overconfident is the authors' argument; confidence itself is not measured.\n"
    "- **Limits.** One US discount broker from 1991 to 1996, in a rising market, only households that kept shares for all six years, and trading by personal computer as it was then. The gaps against the market are not statistically significant in either period; the loss from trading against their own portfolios is.\n\n")
p.before("### Career risk and momentum\n",
    "- **Smooth returns attract.** Andrew Lo shows audiences the returns of four unnamed assets for 1990 to 2008 and asks which they would hold. The favourite, he says, is the one that was a feeder fund of Bernard Madoff's fraud, and nobody in the recorded audience picks the line that was the S&P 500 " + lo("18:59–20:31") + ". A demonstration retold in a talk and not a study. Tier 3.\n\n")
p.line_after("- Make few decisions. Buffett's 20-punch card",
    "- Know beforehand what loss can be borne. Andrew Lo asks what an investor does whose portfolio could lose " + qt(LO, "56:28", "20 or 30 percent over the course of a") + " week " + lo("56:28") + ". John Bogle makes the same point about a fall of half in an account held all in shares " + bg("22:29") + ". Both tier 3.")
p.save()

# ------------------------------------------------------------ order-types
p = Page("concepts/order-types.md")
p.replace_line("- **Spreads.**",
    "- **Spreads.** One day trader describes the difference between buying and selling prices; see [[order-book]]. One study measures it for one group: for households at a US discount broker, on trades of more than $1,000 between 1991 and 1996, the spread cost of buying and selling again fell from 1.1% to 0.9% and commissions from 3.3% to 2.5% " + bo("p. 11") + ". No source measures it for the years since. One broker states its charge for converting currency; see [[interactive-brokers]].")
p.save()

# ------------------------------------------------------------ day-trading
p = Page("concepts/day-trading.md")
p.line_after("- **One price list.**",
    "- **Easier access went with more trading and worse results in one study.** Households at a US discount broker that began to trade by computer in the early 1990s traded more afterwards and lost 3.6% a year through their trading after costs " + bo("pp. 21 and 23") + ". They were not day traders, and the study does not show that the computer was the cause. See [[investor-behaviour]].")
p.save()

# ------------------------------------------------------------ market-efficiency
p = Page("concepts/market-efficiency-and-return-predictability.md")
p.before("## Criticisms and limits\n",
    "### A third position: Lo's adaptive markets\n\n"
    "Andrew Lo, a finance academic, in a talk at Google on his book of 2017 (tier 3: unreviewed, for a general audience, with no test and no return data, and it promotes the book).\n\n"
    "- **The same definition.** Efficiency is the notion that " + qt(LO, "03:12", "financial market prices fully reflect all available information") + " " + lo("03:12") + ", which is Fama's wording above.\n"
    "- **Both schools at once.** His hypothesis is meant to reconcile them: " + qt(LO, "16:20", "markets are not either efficient or inefficient they adapt to changing market conditions") + " " + lo("16:20") + ".\n"
    "- **Incomplete, not wrong.** " + qt(LO, "49:07", "it takes a theory to beat a theory") + " " + lo("49:07") + ". In his account the efficient-markets view is not wrong but incomplete, and the behavioural findings are not yet a theory that could replace it.\n"
    "- **What he draws from it.** A fixed mix such as 60% shares and 40% bonds, held for the long run, makes sense in a stable environment. In an unstable one " + qt(LO, "05:18", "these dynamic policies are going to have to replace the static investment policies") + " " + lo("05:18") + ". He names no rule and shows no result. See [[time-in-the-market]].\n"
    "- **For those without the time** he says an index fund " + qt(LO, "57:31", "is the right answer") + " " + lo("57:31") + ".\n"
    "- The talk gives no way to tell which state a market is in, and no evidence that anyone has earned more by acting on the idea.\n\n")
p.save()

# ------------------------------------------------------------ time-in-the-market
p = Page("concepts/time-in-the-market.md")
p.line_after("- The figures are for an index.",
    "- **A dissent on fixed policies.** Andrew Lo holds that buying and holding a fixed mix suits stable times only, and that in unstable ones " + qt(LO, "05:18", "these dynamic policies are going to have to replace the static investment policies") + " " + lo("05:18") + ". He gives no data and no rule in the talk. Tier 3.\n"
    "- **A supporter with a stake.** John Bogle: " + qt(BG, "42:16", "the best way to win is to own everything and hang on to it") + " " + bg("42:16") + ". He founded the company whose index funds are held that way. Tier 3, no figures with a named source.")
p.save()

# ------------------------------------------------------------ volatility
p = Page("concepts/volatility.md")
p.line_after("- A forecast of volatility is not a forecast of direction",
    "- **Calm as a hazard.** In a talk published in September 2017 Andrew Lo says " + qt(LO, "58:02", "right now we have very low volatility") + ", and that in such periods people take more risk while believing that risk has fallen " + lo("58:02") + ". An assertion in a talk. Tier 3.")
p.line_after("- **Whether volatility is risk at all**",
    "- **Two more practitioners side with Buffett's wording.** John Bogle, asked what risk is, begins with what " + qt(BG, "22:29", "it is not volatility", span=3) + " " + bg("22:29–23:02") + ". Howard Marks defines risk without mentioning volatility at all " + mk("13:52") + ". Both tier 3. See [[asset-allocation]].")
p.save()

# ------------------------------------------------------------ asset-allocation
p = Page("concepts/asset-allocation.md")
p.line_after("- **A second practitioner on what risk is.**",
    "- **A third.** John Bogle calls volatility a short-term measure: " + qt(BG, "23:33", "in a long term the risk is you may lose one hell of a lot of money") + " " + bg("23:33") + ". His example is from memory: shares bought around 1919 lost 90% after 1929 and took about 15 years to come back. Tier 3.")
p.line_after("| [[doac-grantham-bubble-warning\\|Grantham 2026]], 03:37–04:08, 08:49 |",
    "| [[motley-fool-bogle-index-funds-interview\\|Bogle interview]], 08:51–09:56, 22:29 | A bond share equal to one's age, as " + qt(BG, "08:51", "a rule of thumb") + " and a place to begin. He would not apply it to a first investment, which he would put all in shares, and at 87 he holds about half in bonds. All in shares does better over 25 years in about three periods out of four, in his estimate | Age, with exceptions |")
p.save()

# ------------------------------------------------------------ investment-industry-incentives
p = Page("concepts/investment-industry-incentives.md")
p.before("### Fees that buyers do not see: a study of US funds\n",
    "### Who owns the fund company: Bogle\n\n"
    "- John Bogle, who founded Vanguard: " + qt(BG, "13:35", "this industry is run for the managers") + ". The people who put up the capital for a management company are the ones it serves, and they sell out to financial conglomerates " + bg("13:35") + ". Of his own company he says it puts the investor first " + bg("02:06") + ".\n"
    "- On advisers and brokers who trade for a client: " + qt(BG, "29:21", "activity is essentially the curse of Wall Street") + " " + bg("28:48–29:21") + ". This matches Buffett's " + '"Activity is their friend"' + " above.\n"
    "- He puts his company's costs at about twelve basis points a year against about a hundred and twelve for the average fund " + bg("05:46") + ". Spoken in 2016 with no source named, and the captions garble the first figure.\n"
    "- Tier 3. He is the founder praising the structure he built, and the interviewer leads a company that sells share-picking newsletters (unsourced; not in the capture).\n\n")
p.save()

# ------------------------------------------------------------ index-funds
p = Page("concepts/index-funds.md")
p.line_after("- **Bogle.** Over the decades after 1976",
    "- **Bogle himself.** In an interview of 2016 he gives the same arithmetic as Sharpe and Buffett: investors together earn what companies earn, and the question is how much goes to the financial system " + bg("01:34–02:06") + ". His worked figure: a dollar grows to about $30 at 7% and to about $10 at 5% once 2% a year is paid in costs " + bg("06:48") + ". He states no period; fifty years fits (this page's arithmetic). He prefers the traditional index fund to the exchange-traded one but calls it the " + qt(BG, "18:16", "same product more or less the same price and if you hang on to it doesn't matter what you do") + " " + bg("18:16") + ". Tier 3, and he founded Vanguard.")
p.before("### The opposing claim\n",
    "### How widely the advice is held\n\n"
    "That most private investors are best served by low-cost index funds is widely held among the sources in this wiki. Those who say it, by kind of voice:\n\n"
    "- **Researchers:** Sharpe by arithmetic, Fama, Thaler, and Barber and Odean's survey (all above), and Andrew Lo, for whom an index fund " + qt(LO, "57:31", "is the right answer") + " for those without the time " + lo("57:31") + ". Shiller, who disputes efficiency, grants the fact about fund results (above).\n"
    "- **Investors with a record:** Buffett in four letters and Swensen (above). Howard Marks: " + qt(MK, "51:17", "index investing is a fine thing for the average amateur investor") + " " + mk("51:17") + ". Marks's firm sells active management, so he says it against his own trade (this page's reading).\n"
    "- **The founder of the first index fund for the public,** John Bogle (above), who has the opposite stake.\n"
    "- **The beginner videos,** which follow one script and count as one voice.\n\n"
    "What a check against the strongest sources found:\n\n"
    "- Sharpe's arithmetic is logic and holds: the average actively managed dollar trails after costs. It does not say that every index fund is cheap or well built, or that no manager wins.\n"
    "- The fund studies are in the wiki only at second hand, through the Nobel committee's paper, Fama's lecture and the survey. None has been read here. The study by Fama and French of 2010 is the one to get.\n"
    "- One measured case, Buffett's ten-year bet, and one measured group, the households at a US broker.\n"
    "- The same voices disagree at the edges: on institutions with their own staff (the conflict above), and on whether prices are right, which Marks, Lo and Thaler doubt while giving the same advice.\n"
    "- Every source here is American. None tests the advice for a Swiss resident, for whom fund domicile, withholding tax and stamp duty change the costs; see [[fund-domicile-and-withholding-tax]].\n\n")
p.save()

# ------------------------------------------------------------ index
p = Page("index.md")
p.line_after("- [[modigliani-nobel-lecture-1985]]:",
    "- [[barber-odean-online-investors-2002]]: Barber and Odean on 1,607 households at a US broker before and after they began trading by computer: more trading, worse results. Part of the sample of their study of 2000.")
p.line_after("- [[google-talk-howard-marks-most-important-thing]]:",
    "- [[google-talk-andrew-lo-adaptive-markets]]: Andrew Lo's talk on his adaptive markets hypothesis: markets as neither efficient nor inefficient, and what he draws from it. No test.\n"
    "- [[motley-fool-bogle-index-funds-interview]]: John Bogle interviewed in 2016: the arithmetic of costs, index funds against exchange-traded funds, his rule of thumb for bonds, and who fund companies are run for.")
p.save()

# ------------------------------------------------------------ suggestions page
p = Page("analyses/source-suggestions-2026-12.md")
p.line_after("| [[google-talk-damodaran-valuation-four-lessons]], [[google-talk-howard-marks-most-important-thing]] |",
    "| [[barber-odean-online-investors-2002]] | The author's page at his university | Read in the eighth batch, tier 2 | [[investor-behaviour]] |\n"
    "| [[google-talk-andrew-lo-adaptive-markets]], [[motley-fool-bogle-index-funds-interview]] | YouTube | Read in the eighth batch, tier 3 | [[market-efficiency-and-return-predictability]], [[index-funds]], [[investment-industry-incentives]] |\n"
    "| Edward Thorp interviewed by Tim Ferriss | YouTube | Not read: no captions could be downloaded | [[position-sizing]] |\n"
    "| Fama and French, \"Luck versus Skill in the Cross-Section of Mutual Fund Returns\", 2010 | Not found on an allowed host | Wanted in the Drive folder: the fund study behind the advice on [[index-funds]] | [[index-funds]] |")
p.save()

# ------------------------------------------------------------ overview
p = Page("overview.md")
p.sub("The wiki rests on 102 sources:", "The wiki rests on 105 sources:")
p.sub("two journal articles, nine research papers", "two journal articles, ten research papers")
p.sub("36 YouTube videos", "38 YouTube videos")
p.sub("| 2, rigorous secondary | 37 |", "| 2, rigorous secondary | 38 |")
p.sub("| 3, informed commentary | 16 |", "| 3, informed commentary | 18 |")
p.sub("Talks by Aswath Damodaran on valuation and by Howard Marks on risk |", "Talks by Aswath Damodaran on valuation, by Howard Marks on risk and by Andrew Lo on adaptive markets, and an interview with John Bogle |")
p.sub("Thirty-seven tier 2 sources, most of them American.", "Thirty-eight tier 2 sources, most of them American.")
p.sub("Four circulars of the Swiss Federal Tax Administration, three federal acts", "Five circulars of the Swiss Federal Tax Administration, three federal acts")
p.sub("- **Switzerland.** Four official circulars,", "- **Switzerland.** Five official circulars,")
p.after("A second batch on the same day added what research says about how private investors behave, both sides of the academic dispute over bubbles, the reasoning behind diversification, and a first source on options.\n",
    "\nA second stretch that evening added first-hand reading of the studies behind the survey of private investors, further prize lectures, Buffett's letters on derivatives and on fees, a federal circular on the taxation of bonds and derivatives, a defined valuation measure, and talks by practitioners and academics. Two pages came out of it, [[sharpe-ratio]] and [[volatility]], and the advice to hold index funds was checked across voices on [[index-funds]].\n")
p.save()

# ------------------------------------------------------------ log
p = Page("log.md")
p.text = p.text.rstrip("\n") + """

## [2026-12-17] ingest | Eighth research batch (three sources)

Second research stretch, continued. Filed without the per-source note, under "Research stretches".

- Sources: [[barber-odean-online-investors-2002]] (tier 2), [[google-talk-andrew-lo-adaptive-markets]] and [[motley-fool-bogle-index-funds-interview]] (tier 3). One PDF is in the Drive folder.
- Changed: [[investor-behaviour]] (the online-trading study, two bullets from Lo), [[order-types]] (a measured spread), [[day-trading]], [[market-efficiency-and-return-predictability]] (Lo's position), [[time-in-the-market]], [[volatility]], [[asset-allocation]] (Bogle on risk and on bonds by age), [[investment-industry-incentives]] (who owns the fund company), [[index-funds]] (Bogle; a new section on how widely the advice is held and what the check found), [[source-suggestions-2026-12]], [[overview]], [[index]].
- Judgment calls. The online-trading study is tier 2 as a journal article, and is recorded as part of the sample of Barber and Odean 2000 and not as an independent one. Its table lost its decimal points in the capture, so only figures stated in the paper's prose are used. Lo is tier 3: an academic in an unreviewed talk that promotes his book, with no test. Bogle is tier 3: a long interview with an identifiable professional, the founder of Vanguard, with every figure spoken and unsourced; automatic captions.
- Widely held. On [[index-funds]] the advice is recorded as widely held, with the voices named by kind, creators counted once, and the result of the check: the arithmetic holds, the fund studies are still second-hand, and no source tests it for a Swiss resident.
- No new conflict. Lo's call for changing policies is recorded as a dissent without data on [[time-in-the-market]].
- Not obtained: an interview with Edward Thorp (no captions to download). Wanted: Fama and French 2010.
- Left out: Lo's retold studies and evolutionary examples; Bogle's remarks on Social Security sums, a balanced fund's bond share and a rival's fees, which the captions garble.
"""
DONE.append(p)
for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print("pages written:", len(DONE))
