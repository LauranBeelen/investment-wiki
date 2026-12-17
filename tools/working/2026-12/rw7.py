import re, pathlib

src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
RAW = pathlib.Path("/home/user/investment-wiki/raw")
WIKI = pathlib.Path("/home/user/investment-wiki/wiki")


def nrm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", "'").replace("\u201d", "'").replace('"', "'")
    return re.sub(r"\s+", " ", s)


def paras(rel):
    d = {}
    for line in (RAW / rel).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"\[(\d+)\] (.*)", line)
        if m:
            d[int(m.group(1))] = nrm(m.group(2))
    return d


def pages(rel):
    t = (RAW / rel).read_text(encoding="utf-8")
    parts = re.split(r"(?m)^\[p\. (\d+)\]\s*$", t)
    return {int(parts[i]): nrm(parts[i + 1]) for i in range(1, len(parts) - 1, 2)}


def transcript(rel):
    out = []
    for line in (RAW / rel).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"\[(\d{1,2}(?::\d{2}){1,2})\] (.*)", line)
        if m:
            out.append((m.group(1), nrm(m.group(2))))
    return out


def q(d, n, s):
    assert nrm(s) in d[n], (n, s)
    return '"' + s + '"'


def qt(tr, ts, s, span=3):
    idx = [i for i, (t, _) in enumerate(tr) if t == ts]
    assert idx, ts
    text = " ".join(x for _, x in tr[idx[0]: idx[0] + span])
    assert nrm(s) in text, (ts, s)
    return '"' + s + '"'


LA = paras("articles/frbsf-lansing-stock-market-valuation-2017-raw.md")
MO = pages("papers/modigliani-nobel-lecture-1985-raw.md")
DA = transcript("transcripts/google-talk-damodaran-valuation-four-lessons-raw.md")
MK = transcript("transcripts/google-talk-howard-marks-most-important-thing-raw.md")


def la(loc): return f"([[frbsf-lansing-stock-market-valuation-2017|Lansing 2017]], {loc})"
def mo(loc): return f"([[modigliani-nobel-lecture-1985|Modigliani lecture 1985]], {loc})"
def da(loc): return f"([[google-talk-damodaran-valuation-four-lessons|Damodaran Google talk]], {loc})"
def mk(loc): return f"([[google-talk-howard-marks-most-important-thing|Marks Google talk]], {loc})"


for d, n, s in [(LA, 11, "30"), (LA, 11, "43"), (LA, 11, "31"), (LA, 21, "70%"), (LA, 21, "8%"), (LA, 21, "40%"), (LA, 23, "26.3"), (LA, 23, "13%")]:
    assert s in d[n], (n, s)

# ------------------------------------------------------------ Drive id
f = WIKI / "sources" / "modigliani-nobel-lecture-1985.md"
t = f.read_text(encoding="utf-8")
assert t.count("\ndrive_id:\n") == 1
f.write_text(t.replace("\ndrive_id:\n", "\ndrive_id: 1yFs4L_ZQvoVW5pTiny_JWZo4goi8ZjY_\n"), encoding="utf-8")

# ------------------------------------------------------------ the price-earnings indicator
p = Page("indicators/s-and-p-500-pe-ratio.md")
p.before("## Readings quoted by sources\n",
    "**One defined version.** The cyclically adjusted price-earnings ratio, CAPE, is " + q(LA, 6, "the real, that is, inflation-adjusted, value of the S&P 500 divided by the real earnings of companies in the index averaged over the most recent 10 years") + " " + la("para. 6") + ". The definition is from an economic letter of the Federal Reserve Bank of San Francisco of November 2017 (tier 2; a short research note, not a peer-reviewed paper), which credits the measure to Campbell and Shiller.\n\n")
p.before("## Why it matters\n",
    "**Readings with a definition.** The CAPE averaged around 30 in the third quarter of 2017. Its earlier peaks were 43 in 2000 and 31 in 1929 " + la("para. 11") + ". These are the only readings on this page whose measure is stated.\n\n")
p.line_after("- A high ratio has gone with lower returns over the following five years.",
    "- The same link from a central bank's letter, still second-hand: " + q(LA, 6, "Campbell and Shiller found that higher values of the CAPE ratio predicted lower future real returns on stocks over subsequent 10-year periods.") + " " + la("para. 6") + ". The letter gives no size, sample or period for it and does not test it.")
p.line_after("- **Interest rates change what counts as cheap.**",
    "- **The economy may explain part of a high level.** Lansing fits the CAPE to four series: an estimate of the natural rate of interest, its change over five years, the growth of potential output and core inflation " + la("para. 20") + ". Together they account for 70% of the ratio's variance over five decades. In the third quarter of 2017 the ratio stood about 8% above the fitted value, against about 40% in early 2000 " + la("para. 21") + ". The fit is made after the fact, the letter shows no coefficients and no test on later data, and its chart shows wide misses before 1990 (the source page's reading of the chart).\n"
    "- **What the level implied for returns, in his reading.** Returns since March 2009 " + q(LA, 23, "have been driven in large part by the approximate doubling of the CAPE ratio") + ". His model put the ratio at 26.3 ten years on, about 13% lower, so that returns would be lower than since 2009, other things equal " + la("para. 23") + ". He forecasts no figure for returns.")
p.replace_line("- A study of how well the starting ratio has predicted returns",
    "- A study of how well the starting ratio has predicted returns over 5, 10 and 20 years. Shiller's prize lecture does not mention any price-earnings ratio, and the Federal Reserve letter of 2017 reports Campbell and Shiller's finding in one sentence with no figures. Their paper of 1998 is the one to read.")
p.save()

# ------------------------------------------------------------ market-bubbles
p = Page("concepts/market-bubbles.md")
p.before("## Criticisms and limits\n",
    "### Bubble or economy? One central bank economist in 2017\n\n"
    "- With the cyclically adjusted price-earnings ratio near 30, a level passed only at the peaks of 1929 and 2000, Lansing asks whether the economy explains it " + la("para. 11") + ". After each of the four earlier run-ups since 1881 a fall took the ratio below its long-run average " + la("para. 8") + ".\n"
    "- His verdict: against 2000, the level of 2017 " + q(LA, 21, "appears far less anomalous in light of the prevailing macroeconomic environment") + " " + la("para. 21") + ". Tier 2, a fit after the fact; see [[s-and-p-500-pe-ratio]].\n"
    "- The Federal Reserve's own committee was divided in mid-2017: a few members judged share prices high against standard measures, and a couple saw support for them in the economy " + la("para. 11") + ".\n\n"
    "### Practitioners on price against timing\n\n"
    "- Howard Marks: " + qt(MK, "16:27", "overpriced is not the same as going down tomorrow") + " " + mk("16:27") + ". His example of paying too much for good companies is the favourite growth shares of 1968 to 1973, bought at 80 and 90 times earnings " + mk("32:50–33:20") + ". The figures are from memory. Tier 3; his firm sells active management.\n"
    "- Aswath Damodaran separates pricing from valuing and says that the belief that price returns to value is " + qt(DA, "56:41", "almost an article of faith") + " " + da("56:41") + ". Tier 3. See [[intrinsic-value]].\n\n")
p.save()

# ------------------------------------------------------------ market-efficiency
p = Page("concepts/market-efficiency-and-return-predictability.md")
p.before("### Across shares: value, size and momentum\n",
    "- **A valuation ratio.** A Federal Reserve letter of 2017 reports Campbell and Shiller's finding that a high cyclically adjusted price-earnings ratio went with lower real returns over the following ten years " + la("para. 6") + ". It gives no figures and does not test it. See [[s-and-p-500-pe-ratio]].\n\n")
p.line_after("- **An investor's reply.**",
    "- **A second investor, closer to the theory.** Howard Marks: " + qt(MK, "26:29", "I believe there are inefficiencies. I just think it's hard to consistently take advantage of them.") + " " + mk("26:29") + ". Most people cannot beat the market " + qt(MK, "52:53", "Because the market's pretty efficient.") + " " + mk("52:53") + ". On forecasts: " + qt(MK, "22:16", "nobody's right consistently in making deviant forecasts") + " " + mk("22:16") + ". For the amateur he says " + qt(MK, "51:17", "index investing is a fine thing for the average amateur investor") + " " + mk("51:17") + ". Tier 3: a talk that promotes his book, by the co-founder of a firm that sells active management of debt.")
p.save()

# ------------------------------------------------------------ intrinsic-value
p = Page("concepts/intrinsic-value.md")
p.before("## Evidence\n",
    "### A teacher's account: Damodaran\n\n"
    "Aswath Damodaran, who teaches valuation at New York University, in a talk at Google (tier 3: an academic expert in an unreviewed talk; the slides are not in the capture and every figure is spoken).\n\n"
    "- **Four questions.** What cash the existing business produces, what value growth will add, how risky the cash is, and when the business will be mature " + da("12:53–13:53") + ". Buffett's three questions above have no separate place for growth or for maturity (this page's reading).\n"
    "- **Growth is not value.** " + qt(DA, "13:23", "Growth, by itself, can be worth a lot, can be worth nothing, or can destroy value") + " " + da("13:23") + ". That agrees with Buffett's letter for 1992 on [[value-investing]].\n"
    "- **A test for any story about a company.** " + qt(DA, "22:18", "If it does not affect the cash flows and it does not affect risk, it cannot affect values.") + " " + da("22:18–22:51") + ".\n"
    "- **The discount rate matters less than the cash.** Analysts, he says, spend most of their time on the rate. For Twitter he used about 11% and calls the question " + qt(DA, "41:30", "the small stuff") + " beside the estimate of revenue " + da("41:00–41:30") + ".\n"
    "- **Two worked outlines.** Twitter before it first sold shares: 6% of a market of $200 billion, a 25% margin and an 11% discount rate gave $18 a share against an offer price of $26 " + da("37:22–42:35") + ". Apple in March 2013: a spread of simulated values with the share price of $450 at about its tenth percentile " + da("31:39–33:11") + ". The steps between inputs and result were on slides and are not in the capture.\n"
    "- **Pricing is not valuing.** " + qt(DA, "46:11", "What sets prices? It's demand and supply, mood and moment.") + " Value comes from cash flows, growth and risk " + da("46:11") + ". That price comes back to value is, in his words, " + qt(DA, "56:41", "almost an article of faith") + " " + da("56:41") + ".\n\n"
    "> [!warning] Conflict\n"
    "> Buffett stays away from a company whose future cash he cannot estimate ([[buffett-lecture-investor-center|Buffett lecture]], 20:22). Damodaran says of young companies that the answer is to " + qt(DA, "35:18", "make your best estimates") + " and not to give up " + da("34:14–35:18") + ". They agree on one point: a person who cannot value a company should not invest in it " + da("34:14") + ". They differ on whether a rough estimate counts as valuing. Buffett's is the stronger source for what an investor with a long record does (tier 2, his own practice). Damodaran's is a teacher's method (tier 3). Neither shows that one rule has earned more.\n\n")
p.replace_line("- The wiki holds no worked discounted cash flow",
    "- The wiki now holds two worked outlines from one talk, for Twitter and for Apple, with one discount rate stated and no method for choosing it. It still has no evidence on how well such estimates have predicted returns.")
p.save()

# ------------------------------------------------------------ margin-of-safety
p = Page("concepts/margin-of-safety.md")
p.line_after("- **No numbers.**",
    "- **A version in odds.** Damodaran does not use the phrase. In his Apple example of March 2013 the share price stood at about the tenth percentile of his simulated values, which he reads as a 90% chance that the share was worth more: " + qt(DA, "33:11", "Investing is a game of odds.") + " " + da("33:11") + ". Tier 3, one example, and the simulation rests on his own inputs.")
p.save()

# ------------------------------------------------------------ asset-allocation
p = Page("concepts/asset-allocation.md")
p.line_after("- **Who should spread widely, in his view.**",
    "- **A second practitioner on what risk is.** Howard Marks: " + qt(MK, "13:52", "risk means more things can happen than will happen") + " " + mk("13:52") + ". An average outcome is not enough to go by when some outcomes are ones " + qt(MK, "14:53", "you absolutely can't withstand") + " " + mk("14:53") + ". In the talk he never mentions volatility or beta, so he cannot be cited as rejecting them. Tier 3.")
p.save()

# ------------------------------------------------------------ investor-behaviour
p = Page("concepts/investor-behaviour.md")
p.line_after("- A script attributed to Buffett (unverified) repeats that temperament matters more than IQ",
    "- Howard Marks adds two points about judging oneself: " + qt(MK, "10:41", "you can't tell from an outcome whether a decision was good or bad") + " " + mk("10:41") + ", and doing something different from the crowd is not enough, because " + qt(MK, "49:06", "in being different, you have to be better") + " " + mk("49:06") + ". Tier 3, assertion with no data.")
p.save()

# ------------------------------------------------------------ funded-pensions
p = Page("concepts/funded-pensions.md")
p.before("## Switzerland\n",
    "## The life-cycle account: Modigliani\n\n"
    "Franco Modigliani's prize lecture of 1985 (tier 2 for his account of his own theory; argument and review of studies to 1985, almost all American, and no new test).\n\n"
    "- **Why people save.** Spending at any age " + q(MO, 4, "will depend only on his life resources") + ", so what is saved in a year reflects the gap between that year's income and the lifetime average " + mo("p. 4") + ".\n"
    "- **The shape over a life.** A generation's wealth peaks at about ages 60 to 65 " + mo("p. 11") + ". After that " + q(MO, 12, "dissaving in old age appears to be at best modest") + ", unless claims on pensions and social security are counted as wealth " + mo("pp. 12–13") + ".\n"
    "- **Why people die with wealth.** Nobody knows the date of their death, and annuities outside group pension schemes " + q(MO, 15, "are extremely rare") + " " + mo("p. 15") + ". He puts the inherited share of all wealth at about a fifth " + mo("p. 13") + ".\n"
    "- **State pensions and private saving.** Social security pushes private saving both up and down, and " + q(MO, 18, "its systematic effect on saving has so far proven elusive") + " " + mo("p. 18") + ".\n"
    "- **Interest rates.** He finds the saving rate, provisionally, " + q(MO, 10, "largely independent of the interest rate") + " " + mo("p. 10") + ".\n"
    "- The lecture says nothing on how savings should be divided between shares and bonds at any age, and nothing on Switzerland.\n\n"
    "> [!warning] Conflict\n"
    "> Modigliani denies that households are short-sighted savers: " + q(MO, 12, "such myopia is not supported empirically") + " " + mo("p. 12") + ". The research surveyed by the Nobel committee in 2017 rests on the opposite view, that people plan to save and then do not, and reports that compulsory and automatic plans raise total saving ([[nobel-2017-thaler-background|Nobel committee 2017]], pp. 15 and 17). Both are tier 2. The later research is the stronger source on this point: it reports tests on data from after 1985, while the lecture is a review by the author of the theory under dispute.\n\n")
p.save()

p = Page("concepts/tax-advantaged-accounts.md")
p.line_after("- **Save More Tomorrow.**",
    "- **A dissent from 1985.** Modigliani's prize lecture denies that households are short-sighted about saving " + mo("p. 12") + ". The conflict with the research above is marked on [[funded-pensions]].")
p.save()

# ------------------------------------------------------------ index
p = Page("index.md")
p.line_after("- [[yale-swensen-guest-lecture-2011]]:",
    "- [[frbsf-lansing-stock-market-valuation-2017]]: An economic letter of the Federal Reserve Bank of San Francisco, 2017: the cyclically adjusted price-earnings ratio defined, its level in 2017, and how much of it the economy explains.\n"
    "- [[modigliani-nobel-lecture-1985]]: Franco Modigliani's prize lecture: the life-cycle account of saving, what the old do with their wealth, bequests and state pensions. Argument and review.")
p.line_after("- [[booth-review-fama-thaler-are-markets-efficient]]:",
    "- [[google-talk-damodaran-valuation-four-lessons]]: Aswath Damodaran's talk on valuation: four questions behind any value, pricing against valuing, and two worked outlines.\n"
    "- [[google-talk-howard-marks-most-important-thing]]: Howard Marks's talk on his book: risk as the spread of outcomes, why forecasts and being different are not enough, and index funds for the amateur.")
p.save()

# ------------------------------------------------------------ suggestions page
p = Page("analyses/source-suggestions-2026-12.md")
p.line_after("| [[booth-review-fama-thaler-are-markets-efficient]] | YouTube",
    "| [[frbsf-lansing-stock-market-valuation-2017]] | The Federal Reserve Bank of San Francisco's own site | Read in the seventh batch, tier 2 | [[s-and-p-500-pe-ratio]], [[market-bubbles]] |\n"
    "| [[modigliani-nobel-lecture-1985]] | The Nobel Prize's own site | Read in the seventh batch, tier 2 | [[funded-pensions]] |\n"
    "| [[google-talk-damodaran-valuation-four-lessons]], [[google-talk-howard-marks-most-important-thing]] | YouTube, the series' own channel | Read in the seventh batch, tier 3 | [[intrinsic-value]], [[margin-of-safety]], [[market-efficiency-and-return-predictability]], [[asset-allocation]] |\n"
    "| Robert Merton, prize lecture of 1997 | The Nobel Prize's own site | Not read: the file is a scan with no text | [[options]] |\n"
    "| John Bogle in the series \"In Pursuit of the Perfect Portfolio\" of MIT's Laboratory for Financial Engineering; Cliff Asness on factor investing at the Hoover Institution | YouTube | Not read: no captions could be downloaded | [[index-funds]], [[systematic-investing]] |\n"
    "| Campbell and Shiller, \"Valuation Ratios and the Long-Run Stock Market Outlook\", 1998 | Not looked for yet | Not read; the Federal Reserve letter reports its finding in one sentence | [[s-and-p-500-pe-ratio]] |")
p.save()

# ------------------------------------------------------------ overview
p = Page("overview.md")
p.sub("The wiki rests on 98 sources:", "The wiki rests on 102 sources:")
p.sub("seven Nobel lectures,", "eight Nobel lectures, one economic letter of a Federal Reserve bank,")
p.sub("34 YouTube videos", "36 YouTube videos")
p.sub("| 2, rigorous secondary | 35 |", "| 2, rigorous secondary | 37 |")
p.sub("A recorded guest lecture by David Swensen, for his own account of running Yale's endowment.",
      "A recorded guest lecture by David Swensen, for his own account of running Yale's endowment. Modigliani's prize lecture on saving over a lifetime, and a Federal Reserve economist's letter on the price-earnings ratio.")
p.sub("| 3, informed commentary | 14 |", "| 3, informed commentary | 16 |")
p.sub("and a filmed conversation between Fama and Thaler |", "and a filmed conversation between Fama and Thaler. Talks by Aswath Damodaran on valuation and by Howard Marks on risk |")
p.sub("Thirty-five tier 2 sources, most of them American.", "Thirty-seven tier 2 sources, most of them American.")
p.save()

# ------------------------------------------------------------ log
p = Page("log.md")
p.text = p.text.rstrip("\n") + """

## [2026-12-17] ingest | Seventh research batch (four sources)

Second research stretch, continued. Filed without the per-source note, under "Research stretches".

- Sources: [[frbsf-lansing-stock-market-valuation-2017]] and [[modigliani-nobel-lecture-1985]] (tier 2), [[google-talk-damodaran-valuation-four-lessons]] and [[google-talk-howard-marks-most-important-thing]] (tier 3). One PDF is in the Drive folder.
- Changed: [[s-and-p-500-pe-ratio]] (a defined measure and three readings), [[market-bubbles]], [[market-efficiency-and-return-predictability]], [[intrinsic-value]] (Damodaran's account), [[margin-of-safety]], [[asset-allocation]], [[investor-behaviour]], [[funded-pensions]] (the life-cycle account), [[tax-advantaged-accounts]], [[source-suggestions-2026-12]], [[overview]], [[index]].
- Judgment calls. The Federal Reserve letter is tier 2 as a research note from a central bank by a named economist; the page says it is short, not peer-reviewed, and a fit after the fact. Its statement that the ratio predicts returns is recorded as second-hand. The two talks are tier 3: Damodaran as an academic in an unreviewed talk, Marks as a professional investor whose record is not shown, promoting his book.
- New conflicts. On [[intrinsic-value]]: Buffett stays away from what he cannot estimate, Damodaran says to estimate anyway; Buffett's source rated stronger for practice, and neither shows results. On [[funded-pensions]]: Modigliani's denial that savers are short-sighted against the later research surveyed by the Nobel committee; the later research rated stronger.
- Not obtained: Robert Merton's prize lecture (a scan), and two recordings with no captions to download (John Bogle at MIT, Cliff Asness at the Hoover Institution). Listed on [[source-suggestions-2026-12]].
- Left out: Marks on yield-chasing private investors and his firm's stated returns, which the reader could not reconcile; Modigliani's macroeconomics.
"""
DONE.append(p)
for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print("pages written:", len(DONE))
