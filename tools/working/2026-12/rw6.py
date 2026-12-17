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


def qt(tr, ts, s, span=4):
    """A quotation from a transcript, checked to stand within a few blocks of the timestamp."""
    idx = [i for i, (t, _) in enumerate(tr) if t == ts]
    assert idx, ts
    text = " ".join(x for _, x in tr[idx[0]: idx[0] + span])
    assert nrm(s) in text, (ts, s)
    return '"' + s + '"'


SW = transcript("transcripts/yale-swensen-guest-lecture-2011-raw.md")
SH = transcript("transcripts/yale-shiller-options-markets-2011-raw.md")
FT = transcript("transcripts/booth-review-fama-thaler-are-markets-efficient-raw.md")
L96 = paras("articles/berkshire-letter-1996-raw.md")
BZ = pages("papers/barber-odean-zheng-out-of-sight-fund-expenses-2005-raw.md")
B02 = pages("letters/berkshire-letter-2002-raw.md")
B05 = pages("letters/berkshire-letter-2005-raw.md")
B08 = pages("letters/berkshire-letter-2008-raw.md")


def sw(loc): return f"([[yale-swensen-guest-lecture-2011|Swensen 2011]], {loc})"
def sh(loc): return f"([[yale-shiller-options-markets-2011|Shiller options lecture 2011]], {loc})"
def ft(loc): return f"([[booth-review-fama-thaler-are-markets-efficient|Fama and Thaler 2016]], {loc})"
def c96(loc): return f"([[berkshire-letter-1996|Buffett letter 1996]], {loc})"
def bz(loc): return f"([[barber-odean-zheng-out-of-sight-fund-expenses-2005|Barber, Odean and Zheng 2005]], {loc})"


for d, n, s in [(BZ, 1, "91"), (BZ, 1, "35"), (BZ, 1, "54 basis points"), (BZ, 1, "90 basis points"), (BZ, 22, "8.25"), (BZ, 22, ".55"), (BZ, 9, "18 basis points"),
                (B02, 1, "10.0"), (B02, 1, "22.1"), (B05, 1, "6.4"), (B05, 1, "4.9"), (B05, 1, "21.5"), (B05, 1, "10.3"), (B08, 1, "9.6"), (B08, 1, "37.0"), (B08, 1, "20.3"), (B08, 1, "8.9"),
                (L96, 4, "19,011"), (L96, 4, "23.8%"), (L96, 98, "little change")]:
    assert s in d[n], (n, s)

# ------------------------------------------------------------ Drive id
f = WIKI / "sources" / "barber-odean-zheng-out-of-sight-fund-expenses-2005.md"
t = f.read_text(encoding="utf-8")
assert t.count("\ndrive_id:\n") == 1
f.write_text(t.replace("\ndrive_id:\n", "\ndrive_id: 1HSPqHzxMDZe0ssre2ZaR0Dh96If6PwjA\n"), encoding="utf-8")

# ------------------------------------------------------------ index-funds
p = Page("concepts/index-funds.md")
assert "Both large and small investors should stick with low-cost index funds" in p.text
p.line_after("- The phrase Crosshill uses is in Buffett's letter for 1993",
    "- Three years later the advice is wider and names cost. " + q(L96, 113, "Most investors, both institutional and individual, will find that the best way to own common stocks is through an index fund that charges minimal fees.") + " Those who do " + q(L96, 113, "are sure to beat the net results (after fees and expenses) delivered by the great majority of investment professionals") + " " + c96("para. 113") + ". He names no index and no fund, and gives no data. In the same letter he puts the expenses of equity mutual funds at about 100 basis points a year, " + q(L96, 17, "a levy likely to cut the returns their investors earn by 10% or more over time") + " " + c96("para. 17") + ".")
p.before("### Market-cap weighting, concentration and equal weight\n",
    "### What fund buyers respond to: a study of US fund fees\n\n"
    "Barber, Odean and Zheng studied US equity mutual funds from 1970 to 1999 and the fund purchases of households at one US discount broker from 1991 to 1996 (tier 2, published in a journal in 2005; US fee types, no exchange-traded funds).\n\n"
    "- **Fees moved out of sight.** The share of fund assets in funds with a sales charge at purchase fell from 91% in 1962 to 35% in 1999. Over the same years yearly operating expenses, weighted by assets, rose from 0.54% to 0.90% " + bz("p. 1") + ". As one point of comparison the paper gives Vanguard's 500 Index fund at 0.18% with no sales charge in May 2002 " + bz("p. 9") + ".\n"
    "- **Buyers avoided the fee they could see.** Funds with a higher sales charge drew less new money. Higher operating expenses showed no such effect, and among the 50 largest funds they went with more new money " + bz("p. 12") + ". From 1993 to 1999 funds that spent more on marketing drew more, and funds with higher other expenses drew less " + bz("p. 15") + ".\n"
    "- **The authors' explanation.** A sales charge is seen once and plainly; operating expenses are " + q(BZ, 3, "easily masked by the volatility of equity returns") + " " + bz("p. 3") + ". Their closing line: " + q(BZ, 24, "Expenses that remain out of sight are likely to remain out of mind.") + " " + bz("p. 24") + ".\n"
    "- **A caution on cost and return.** In the paper's own sorts only the dearest tenth of funds clearly did worse; for most funds it found " + q(BZ, 9, "no discernible relationship between performance and expenses") + " " + bz("pp. 8–9") + ". That is weaker than the creators' claim that every fraction of a percent shows in the result, and it is one study of US funds to 1999.\n\n")
p.before("### The opposing claim\n",
    "- **An endowment manager's version.** David Swensen, who ran Yale's endowment, tells students that picking securities and timing the market are games that lose after costs for investors as a whole " + sw("20:30") + ". He cites a study by Rob Arnott: over 20 years a mutual fund had about a 14% chance of beating the market after fees and taxes. And in one database 11,232 of 30,361 funds no longer existed " + sw("37:41, 39:15") + ". The figures are his retelling in a lecture, with no document shown.\n"
    "- **Two laureates on opposite sides agree here.** In a filmed conversation of 2016 Richard Thaler says that funds on average do not beat their benchmarks after fees and that " + qt(FT, "03:35", "just investing based on fees is not a dumb thing to do") + " " + ft("03:35–04:08") + ". Eugene Fama calls passive investing " + qt(FT, "37:02", "the rational thing to do") + " " + ft("37:02") + ". Tier 3: spoken, from memory, no figures. Both say their firms invest partly in small and cheap shares " + ft("27:10") + ".\n\n"
    "> [!warning] Conflict\n"
    "> Buffett's advice in the letter for 2016 is for large and small investors alike (above). Swensen advises index funds for individuals and for institutions without the staff, and active management for the few that have it. His summary is " + qt(SW, "55:10", "in the middle you lose", 8) + "; Yale pays no tax and has about 20 investment professionals " + sw("55:10–58:20") + ". His evidence is Yale's own record: 8.9% a year over ten years and 13.1% over twenty to 30 June 2010, against about 4.0% and 8.8% for the average endowment, by his figures " + sw("50:31–51:37") + ". Both are tier 2 for the speaker's own words. Buffett's side has a documented test, the ten-year bet. Swensen's has one institution's record as told by its manager, with no document. For a private investor the two agree. On large institutions the wiki holds no study, and neither is rated stronger.\n\n")
p.save()

# ------------------------------------------------------------ asset-allocation
p = Page("concepts/asset-allocation.md")
p.sub("Buffett attacks beta and never names Markowitz.",
      "Buffett attacks beta and never names Markowitz, though in the letter for 1996 he lists modern portfolio theory among the things an investor need not understand " + c96("para. 115") + ".")
assert "modern portfolio theory" in L96[115]
p.before("### Stock and bond mix by age and by time horizon\n",
    "### An endowment manager's account: Swensen\n\n"
    "David Swensen ran Yale's endowment from 1985. In a guest lecture recorded in spring 2011 he sets out how he thinks about a portfolio (tier 2 for his own account; the studies he quotes are second-hand and he shows no document).\n\n"
    "- **Three sources of return:** the choice of asset classes, the timing of the market and the choice of securities. He calls the first " + qt(SW, "15:39", "far and away the most important tool") + " " + sw("11:55, 15:39") + ".\n"
    "- **Why.** He credits Roger Ibbotson with the finding that over 90% of the variation in institutions' returns comes from the mix of asset classes, and argues that the mix explains more than all of the return, because timing and selection lose money after costs for investors as a whole " + sw("19:58, 20:30") + ".\n"
    "- **Why shares, and why not only shares.** Citing Ibbotson's data: a sum invested in the United States at the end of 1925 had by 2009 multiplied 21 times in Treasury bills, 86 times in bonds, 2,592 times in large shares and 12,226 times in small shares, against 12 times for prices " + sw("23:20–25:30") + ". But from the peak of 1929 to June 1932 small shares fell to 10 cents on the dollar, which is his reason to spread " + sw("27:37, 28:08") + ". The multiples are spoken from memory and not checked against the data.\n"
    "- **Shares and bonds are not opposites.** They usually respond in the same way to interest rates " + sw("08:34, 09:10") + ". That qualifies the creators' statement, below, that the two often move in opposite directions.\n"
    "- **A crisis.** He concedes that in a panic " + qt(SW, "46:47", "in that narrow window of time, diversification does fail") + ", and holds that keeping 25% to 35% in government bonds against that case costs too much " + sw("46:47, 47:18") + ".\n"
    "- **Fixed targets.** He sets target weights and rebalances to them, and declines to shift them by how expensive a market looks " + sw("1:00:34, 1:01:41") + ". This is a third logic beside the creators' rule by age and Grantham's by valuation (this page's reading).\n"
    "- **For individuals** he recommends a sensible mix held in index funds " + sw("55:10–58:20") + ". See [[index-funds]].\n\n")
p.line_after("- A script attributed to Buffett (unverified) says the opposite",
    "- Swensen rebalances to fixed targets as a discipline. His warning is what institutions did after the crash of October 1987: they sold shares for bonds and took six years to bring their share holdings back " + sw("36:05, 36:38") + ". He reports this from memory and names no study.")
p.replace_line("- Evidence on whether and how often to rebalance.",
    "- Evidence on whether and how often to rebalance. Swensen describes the practice and shows no test.")
p.save()

# ------------------------------------------------------------ investment-industry-incentives
p = Page("concepts/investment-industry-incentives.md")
p.before("### Creators: sponsors, affiliate links and their own products\n",
    "### Fees that buyers do not see: a study of US funds\n\n"
    "- From 1993 to 1999 US equity funds that charged more for marketing and distribution drew more new money, while funds with higher other expenses drew less " + bz("p. 15") + ". The authors conclude that the money follows advertising and selling effort " + bz("p. 5") + ".\n"
    "- A US rule of 1980 lets a fund take up to 1.25% of assets a year for selling and marketing; the average such fee, weighted by assets, was 0.202% in 1999 " + bz("pp. 13 and 16") + ".\n"
    "- The authors suggest that fund managers " + q(BZ, 24, "have figured out that investors are sensitive to load fees but less so to operating expenses") + " " + bz("p. 24") + ".\n"
    "- In the fund supermarkets of the 1990s, where a broker sold other firms' funds without a commission, the fund companies paid the broker " + bz("p. 16") + ". That is about funds and not about shares.\n"
    "- Tier 2, US funds to 1999. The marketing fee stands in for advertising, which the study did not measure directly. See [[index-funds]].\n\n")
p.save()

# ------------------------------------------------------------ market-efficiency
p = Page("concepts/market-efficiency-and-return-predictability.md")
p.line_after("- **One market where funds did earn more.**",
    "- **Where managers differ most.** Swensen offers a practitioner's yardstick for how efficient a market is: the yearly gap between managers in the top and the bottom quarter over ten years. By his figures it was 0.5 points in bonds, 2 in large US shares, 4 in foreign shares, 7.1 in absolute return, 9.3 in real estate, 13.7 in buyouts and 43.2 in venture capital " + sw("44:08–45:10") + ". The table has no named source, and it shows how far results spread and not that the better managers can be picked in advance.")
p.before("## Criticisms and limits\n",
    "### Fama and Thaler in conversation, 2016\n\n"
    "A filmed conversation published by their business school's magazine (tier 3: spoken and unreviewed, with figures from memory. The captions carry no speaker labels, and the source page says how each line was attributed).\n\n"
    "- **Two questions in one.** Thaler splits the hypothesis into whether an investor can beat the market and whether prices are right. On the first he says he and Fama are in " + qt(FT, "03:04", "virtually complete agreement") + " " + ft("01:32, 03:04") + ".\n"
    "- **Fama's wording.** The hypothesis is " + qt(FT, "01:00", "a very simple statement that prices reflect all available information") + " " + ft("01:00") + ". He does not claim it holds exactly: " + qt(FT, "21:23", "the question is how inefficient are they") + " " + ft("21:23") + ".\n"
    "- **What troubles Fama.** Prices respond to earnings news " + qt(FT, "20:53", "very quick but not complete") + ", and momentum " + qt(FT, "20:53", "gives me the biggest problems") + " " + ft("20:53–21:23") + ". His lecture of 2013 describes the response to news as quick and complete ([[fama-nobel-lecture-2013|Fama lecture 2013]], p. 4); the spoken version is the weaker source and the later one.\n"
    "- **Cheap shares.** Fama holds that they are riskier and calls the cause an open question; Thaler says such companies look frightening and agrees that the bet is risky " + ft("21:56–25:33") + ".\n"
    "- **A stake.** Thaler: " + qt(FT, "27:10", "we're both affiliated with Asset Management firms and both of our firms invest at least partially in small value stocks") + " " + ft("27:10") + ".\n"
    "- Their exchange on bubbles is on [[market-bubbles]], and what both advise on funds is on [[index-funds]].\n\n")
p.replace_line("- The reply to the efficient-markets view from practitioners with long records.",
    "- More replies to the efficient-markets view from practitioners with long records. Buffett's is above and Swensen's is on [[asset-allocation]].")
p.save()

# ------------------------------------------------------------ market-bubbles
p = Page("concepts/market-bubbles.md")
p.line_after("- **Where they meet.**",
    "- **Thaler's side, in conversation with Fama in 2016.** Of the crash of 1987 he says " + qt(FT, "05:41", "I don't think anyone thinks that the value of the world economy fell 25% that day") + " " + ft("05:41") + ". Fama answers that willingness to bear risk changes a great deal over time " + ft("07:43, 08:15") + ". Thaler's cleanest case is a fund, traded under the ticker CUBA and holding nothing Cuban, that went from a discount to the value of its holdings to " + qt(FT, "13:01", "a 70% premium") + " when a thaw with Cuba was announced " + ft("13:01–13:32") + ". Fama asks for " + qt(FT, "15:39", "a systematic way of identifying them") + " that also says when a bubble ends " + ft("15:39–16:10") + ". Tier 3: spoken, no speaker labels in the captions, figures from memory.")
p.save()

# ------------------------------------------------------------ options
p = Page("concepts/options.md")
p.line_after("- **European and American.**",
    "- **Worth on the last day.** A call is worth nothing if the share stands below the exercise price, and otherwise " + qt(SH, "25:32", "just equals the stock price minus the exercise price") + " " + sh("25:32–26:34") + ". A call is in the money when the share stands above the exercise price and out of the money below it; a put is the reverse " + sh("26:34, 28:45–29:16") + ".\n"
    "- **Calls, puts and the share hang together.** The share price equals the call price minus the put price, plus the present value of the exercise price and of the dividends paid before the exercise date " + sh("31:26–32:30") + ".\n"
    "- **Before the last day** a call is worth at least the share price minus the exercise price, so its holder does better selling it than exercising it early " + sh("35:39, 37:47–38:19") + ".\n"
    "- **Why options exist, in Shiller's view:** they put a price on outcomes that matter for decisions, they catch attention, and a put gives peace of mind as insurance does " + sh("10:31, 13:36, 15:43–16:17") + ". The last four bullets are from a Yale course lecture (tier 3).")
p.before("### Losses and dangers: Buffett's letters for 2002, 2005 and 2008\n",
    "> [!warning] Conflict\n"
    "> On the date of the formula. Shiller, lecturing from memory, says it was " + qt(SH, "51:20", "derived in the late 70's, or maybe the early 70's") + " " + sh("51:20") + " and " + qt(SH, "58:00", "in response to the founding of the CBOE") + " " + sh("58:00") + ". The Nobel committee's text has the exchange open in April 1973, one month before the formula was published (above). The committee's text is the stronger source: it is written, tier 2 and specific, and the lecture is spoken and tier 3.\n\n")
p.line_after("- **The hedge is approximate.**",
    "- **Normal distributions.** Shiller says the formula " + qt(SH, "1:08:50", "assumes normality of distributions, and so, it's not always reliable") + " " + sh("1:08:50") + ". Engle's figures on how often extreme returns occur are on [[volatility]].")
p.replace_line("- What an option is worth at expiry for each basic position",
    "- A worked payoff table for combinations of options. The value of a single call and put on the last day is now under \"What an option is\".")
p.sub("Buffett's letters add criticism and one dealer's losses, a Swiss circular adds the federal tax treatment, and Engle's lecture the volatility input.",
      "Buffett's letters add criticism and one dealer's losses, a Swiss circular adds the federal tax treatment, Engle's lecture the volatility input, and a Yale lecture by Shiller the value at expiry.")
p.save()

# ------------------------------------------------------------ volatility
p = Page("concepts/volatility.md")
p.sub("and not a test).\n\n## How it works",
      "and not a test). A course lecture by Robert Shiller of 2011 adds how the VIX is built and two of its readings (tier 3).\n\n## How it works")
p.line_after("- **Implied volatility and the VIX.**",
    "- **In Shiller's words:** " + qt(SH, "56:50", "implied volatility is the options market's opinion as to how variable the stock market will be between now and the exercise date") + " " + sh("56:50–57:24") + ". The VIX is built from options close to expiry and gives the expected standard deviation of the S&P 500 over the next month, multiplied up to a yearly figure in percent " + sh("58:00–1:00:15") + ".\n"
    "- **Two readings.** From a chart he reads the VIX at about 20% in 1986; it " + qt(SH, "1:00:15", "shot way up to 60%") + " in the crash of 1987 and peaked again in the autumn of 2008 " + sh("1:00:15–1:00:47, 1:02:25") + ". The chart is not in the capture and the figures are spoken.")
p.save()

# ------------------------------------------------------------ investor-behaviour
p = Page("concepts/investor-behaviour.md")
p.before("- The interview's host offers two anecdotes of his own.",
    "- A named study, still second-hand. Swensen tells students of a Morningstar study of US equity funds over ten years in which the return investors earned, weighted by when their money was in the fund, was below the fund's own return in all 17 categories " + sw("32:52") + ". He adds the ten largest internet funds around the bubble of 2000: they returned 1.5% a year over six years, while their investors lost $9.9 billion of the $13.7 billion they put in " + sw("34:30") + ". Tier 2 for his words; the study is not named by title or year and has not been read.\n"
    "- Chasing past returns, measured. At one US discount broker from 1991 to 1996, households that sold one fund and bought another within three weeks bought funds that had beaten the market by 8.25% in the year before and sold funds that had beaten it by 0.55% " + bz("p. 22") + ". Tier 2. It shows what they chased and not what they then earned.\n")
p.replace_line("| Fund investors earn less than their funds |",
    "| Fund investors earn less than their funds | A name (Fidelity) with no document, and a Morningstar study as Swensen retells it. Not yet read first-hand |")
p.save()

# ------------------------------------------------------------ value-investing
p = Page("concepts/value-investing.md")
p.line_after('- "Defining your circle of competence',
    "- In writing, in the letter for 1996: " + q(L96, 114, "The size of that circle is not very important; knowing its boundaries, however, is vital.") + " " + c96("para. 114") + ". The aim is " + q(L96, 116, "to purchase, at a rational price, a part interest in an easily-understandable business whose earnings are virtually certain to be materially higher five, ten and twenty years from now") + " " + c96("para. 116") + ". And price still matters for the best of them: " + q(L96, 110, "You can, of course, pay too much for even the best of businesses") + " " + c96("para. 110") + ".")
p.line_after("- With stocks the inclination is not to sell",
    "- A case between the two sides of the conflict above: in the letter for 1996 he writes that the risk of overpaying may be high for nearly all shares, his own favourites included " + c96("para. 110") + ", and in the same letter reports little change in the portfolio " + c96("para. 98") + " and calls doing nothing intelligent behaviour: " + q(L96, 99, "Inactivity strikes us as intelligent behavior.") + " " + c96("para. 99") + ".")
p.save()

# ------------------------------------------------------------ leverage
p = Page("concepts/leverage.md")
p.line_after("- In the letter for 2005:",
    "- In the letter for 1996 he gives the reason as a rule of avoiding any outcome Berkshire could not bear, however unlikely: " + q(L96, 60, "That is why we don't borrow big amounts") + " " + c96("para. 60") + ".")
p.save()

# ------------------------------------------------------------ entities
p = Page("entities/warren-buffett.md")
p.sub("Seven of Berkshire's yearly letters are read, for 1987, 1992, 1993, 2011, 2013, 2016 and 2017,",
      "Eleven of Berkshire's yearly letters are read, for 1987, 1992, 1993, 1996, 2002, 2005, 2008, 2011, 2013, 2016 and 2017,")
p.sub("Three letters are read: 2013, 2016 and 2017.", "Eleven letters are read; they are listed above.")
p.save()

p = Page("entities/berkshire-hathaway.md")
p.sub("Figures Buffett reports in the letters for 1992, 2011, 2013 and 2017 and in the owner's manual",
      "Figures Buffett reports in the letters for 1992, 1996, 2002, 2005, 2008, 2011, 2013 and 2017 and in the owner's manual")
p.line_after("| The share price fell 59.1%",
    "| Book value per share grew from $19 to $19,011 over 32 years, 23.8% a year compounded | Letter dated February 1997 | [[berkshire-letter-1996\\|Buffett letter 1996]], para. 4 |\n"
    "| In 2002 book value per share rose 10.0% while the S&P 500 with dividends lost 22.1% | Letter dated February 2003 | [[berkshire-letter-2002\\|Buffett letter 2002]], p. 1 |\n"
    "| In 2005 book value per share rose 6.4%; from 1965 to 2005 it grew 21.5% a year against 10.3% for the S&P 500 with dividends | Letter dated February 2006 | [[berkshire-letter-2005\\|Buffett letter 2005]], p. 1 |\n"
    "| In 2008 book value per share fell 9.6% while the S&P 500 with dividends lost 37.0%; from 1965 to 2008 the rates are 20.3% and 8.9% a year | Letter dated February 2009 | [[berkshire-letter-2008\\|Buffett letter 2008]], p. 1 |")
p.save()

# ------------------------------------------------------------ index
p = Page("index.md")
p.line_after("- [[engle-nobel-lecture-2003]]:",
    "- [[berkshire-letter-1996]]: Buffett's letter for 1996: an index fund with minimal fees for most investors, the circle of competence, and paying too much for a good business.\n"
    "- [[barber-odean-zheng-out-of-sight-fund-expenses-2005]]: Barber, Odean and Zheng on US mutual funds, 1970 to 1999: buyers avoid the sales charge they can see and overlook yearly expenses; marketing draws money.\n"
    "- [[yale-swensen-guest-lecture-2011]]: David Swensen's guest lecture at Yale, 2011: asset allocation as the main source of return, why timing and selection lose, and index funds for individuals. Tier 2 for his own account.")
lines = p.text.split("\n")
i4 = lines.index("### Tier 4")
j = i4 - 1
while lines[j].strip() == "":
    j -= 1
lines[j + 1:j + 1] = [
    "- [[yale-shiller-options-markets-2011]]: Robert Shiller's Yale course lecture on options, 2011: payoffs at expiry, put-call parity, implied volatility and the VIX.",
    "- [[booth-review-fama-thaler-are-markets-efficient]]: Eugene Fama and Richard Thaler in a filmed conversation, 2016: where they agree (funds do not beat the market) and where they do not (bubbles, why cheap shares return more).",
]
p.text = "\n".join(lines)
p.save()

# ------------------------------------------------------------ suggestions page
p = Page("analyses/source-suggestions-2026-12.md")
p.line_after("| Myron Scholes, prize lecture of 1997 |",
    "| [[berkshire-letter-1996]] | Berkshire Hathaway's own site | Read in the sixth batch, tier 2 | [[index-funds]], [[value-investing]] |\n"
    "| [[barber-odean-zheng-out-of-sight-fund-expenses-2005]] | The author's page at his university | Read in the sixth batch, tier 2 | [[index-funds]], [[investment-industry-incentives]], [[investor-behaviour]] |\n"
    "| [[yale-swensen-guest-lecture-2011]], [[yale-shiller-options-markets-2011]] | YouTube, the university's own channel | Read in the sixth batch, tier 2 for Swensen's own account and tier 3 for the course lecture | [[asset-allocation]], [[index-funds]], [[options]], [[volatility]] |\n"
    "| [[booth-review-fama-thaler-are-markets-efficient]] | YouTube, the business school's own channel | Read in the sixth batch, tier 3 | [[market-efficiency-and-return-predictability]], [[market-bubbles]] |")
p.sub("(seven are read: 1987, 1992, 1993, 2011, 2013, 2016, 2017)", "(eleven are read: 1987, 1992, 1993, 1996, 2002, 2005, 2008, 2011, 2013, 2016, 2017)")
p.sub("| Robert Shiller's Yale course \"Financial Markets\", recorded lectures | YouTube, reachable | Not captured |",
      "| Robert Shiller's Yale course \"Financial Markets\", recorded lectures | YouTube, reachable | Two of the lectures are read, on options and Swensen's guest lecture; the rest are not captured |")
p.save()

# ------------------------------------------------------------ overview
p = Page("overview.md")
p.sub("The wiki rests on 93 sources: one chairman's letter, ten of Warren Buffett's letters", "The wiki rests on 98 sources: one chairman's letter, eleven of Warren Buffett's letters")
p.sub("eight research papers of which three are working drafts", "nine research papers of which three are working drafts")
p.sub("31 YouTube videos", "34 YouTube videos")
p.sub("| 2, rigorous secondary | 32 | A Warren Buffett lecture, for his own words only, ten of his shareholder letters",
      "| 2, rigorous secondary | 35 | A Warren Buffett lecture, for his own words only, eleven of his shareholder letters")
p.sub("All but the Buffett lecture were read on 17 December 2026 |",
      "A study of which fees US fund buyers respond to. A recorded guest lecture by David Swensen, for his own account of running Yale's endowment. All but the Buffett lecture were read on 17 December 2026 |")
p.sub("| 3, informed commentary | 12 | The Fink letter,", "| 3, informed commentary | 14 | The Fink letter,")
p.sub("five of them with result tables |", "five of them with result tables. A Yale course lecture by Robert Shiller on options, and a filmed conversation between Fama and Thaler |")
p.sub("Thirty-two tier 2 sources, most of them American.", "Thirty-five tier 2 sources, most of them American.")
p.save()

# ------------------------------------------------------------ log
p = Page("log.md")
p.text = p.text.rstrip("\n") + """

## [2026-12-17] ingest | Sixth research batch (five sources)

Second research stretch, continued. Filed without the per-source note, under "Research stretches".

- Sources: [[berkshire-letter-1996]], [[barber-odean-zheng-out-of-sight-fund-expenses-2005]] and [[yale-swensen-guest-lecture-2011]] (tier 2), [[yale-shiller-options-markets-2011]] and [[booth-review-fama-thaler-are-markets-efficient]] (tier 3). One PDF is in the Drive folder; the letter was a web page and three are video transcripts with manual captions.
- Changed: [[index-funds]] (the 1996 advice, a study of fund fees, Swensen, Fama and Thaler), [[asset-allocation]] (Swensen's account), [[investment-industry-incentives]], [[market-efficiency-and-return-predictability]] (Fama and Thaler in conversation), [[market-bubbles]], [[options]] (value at expiry), [[volatility]] (the VIX in Shiller's words), [[investor-behaviour]], [[value-investing]], [[leverage]], [[warren-buffett]], [[berkshire-hathaway]], [[source-suggestions-2026-12]], [[overview]], [[index]].
- Judgment calls. Swensen's lecture is tier 2 for his own account, as a genuine recording on the university's channel of an investor with a long record; the studies he retells stay second-hand and are marked so. Shiller's course lecture is tier 3 and not tier 2: it is teaching from memory and not a prize lecture. The Fama and Thaler conversation is tier 3; its captions have no speaker labels, and the source page grades each attribution.
- New conflicts. On [[index-funds]]: Buffett's advice of index funds for large and small investors alike against Swensen's of active management for the few institutions with the staff; neither rated stronger, and for a private investor they agree. On [[options]]: Shiller's spoken dating of the option formula against the Nobel committee's text; the written text is rated stronger.
- A tension recorded without a callout: Fama's spoken "very quick but not complete" on earnings news against his lecture of 2013.
- Corroboration. Low-cost index funds for most investors is now said by Buffett (1993, 1996, 2013, 2016), Sharpe's arithmetic, Swensen, Fama and Thaler, beside the creators. Recorded as widely held, with the strongest support being the arithmetic and the ten-year bet; the fund studies themselves are still not read.
- Left out: the 1996 letter on float and on the Class B shares; the fund study's regressions beyond their direction; Shiller's worked option quotation of 2002.
"""
DONE.append(p)
for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print("pages written:", len(DONE))
