import re, pathlib

src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
RAW = pathlib.Path("/home/user/investment-wiki/raw")


def paras(rel):
    d = {}
    for line in (RAW / rel).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"\[(\d+)\] (.*)", line)
        if m:
            d[int(m.group(1))] = m.group(2)
    return d


L87 = paras("articles/berkshire-letter-1987-raw.md")
L92 = paras("articles/berkshire-letter-1992-raw.md")
L93 = paras("articles/berkshire-letter-1993-raw.md")


def q(d, n, s):
    """A quotation, checked to be verbatim in paragraph n of the capture."""
    assert s in d[n], (n, s)
    return '"' + s + '"'


def c87(loc): return f"([[berkshire-letter-1987|Buffett letter 1987]], {loc})"
def c92(loc): return f"([[berkshire-letter-1992|Buffett letter 1992]], {loc})"
def c93(loc): return f"([[berkshire-letter-1993|Buffett letter 1993]], {loc})"
def c11(loc): return f"([[berkshire-letter-2011|Buffett letter 2011]], {loc})"
def nc(loc): return f"([[nobel-2017-thaler-background|Nobel committee 2017]], {loc})"


# the phrase appears in no other Berkshire capture (whitespace-normalised search)
for f in list((RAW / "articles").glob("berkshire-letter-*-raw.md")) + list((RAW / "letters").glob("berkshire-letter-*-raw.md")) + list((RAW / "reports").glob("berkshire-*-raw.md")):
    t = re.sub(r"\s+", " ", f.read_text(encoding="utf-8")).lower()
    has = ("margin of safety" in t) or ("margin-of-safety" in t)
    assert has == ("1992" in f.name), f.name
assert "The Theory of Investment Value" in L92[81]
assert "Ben Graham" in L87[87] and "Mr. Market" in L87[87]

# ------------------------------------------------------------ margin-of-safety
p = Page("concepts/margin-of-safety.md")
p.sub("The wiki has no primary source on the idea. This page records exactly how thin the support is.",
      "Since 17 December 2026 the wiki also has the principle in Warren Buffett's own writing, in his letter to shareholders for 1992, where he credits it to Benjamin Graham " + c92("para. 85") + ". Graham's own text has not been read, and no source says how large a margin should be.")
p.sub("## How it works\n\nThe idea reaches the wiki through two short clips",
      "## How it works\n\n### In Buffett's own writing\n\n"
      "The letter for 1992 sets out how he chooses shares (tier 2; his reasoning, with no worked example).\n\n"
      "- **The statement.** " + q(L92, 85, "we insist on a margin of safety in our purchase price. If we calculate the value of a common stock to be only slightly higher than its price, we're not interested in buying.") + " " + c92("para. 85") + ".\n"
      "- **Whose idea.** He calls it a principle " + q(L92, 85, "so strongly emphasized by Ben Graham") + " and holds it " + q(L92, 85, "to be the cornerstone of investment success") + " " + c92("para. 85") + ".\n"
      "- **What it guards against.** The value of a share is an estimate of cash to come, and even an experienced analyst can easily get that estimate wrong. He names two safeguards. The first is to keep to businesses " + q(L92, 84, "we believe we understand") + ", which must be " + q(L92, 84, "relatively simple and stable in character") + " " + c92("para. 84") + ". The second is the margin " + c92("para. 85") + ".\n"
      "- **What it is measured against.** A value worked out from the cash the business will produce, discounted " + c92("para. 81") + ". See [[intrinsic-value]]. It is not cheapness by a ratio: a low price against book value or earnings is " + q(L92, 78, "far from determinative") + " " + c92("para. 78") + ".\n"
      "- **No size.** The letter gives no figure. A value only slightly above the price is not enough, and nothing more is said " + c92("para. 85") + ".\n\n"
      "### In two clips inside a creator's video\n\nThe idea first reached the wiki through two short clips")
p.replace_line("- **Nothing else.**",
               "- **One primary statement.** The letter for 1992 is the only ingested source in which an investor states the principle in his own writing " + c92("para. 85") + ". A search of the captures of the other six letters read and of the owner's manual does not find the phrase. No ingested source says how large a margin should be.")
p.sub("The term is usually credited to Benjamin Graham, Buffett's teacher (unsourced).",
      "Buffett himself credits the principle to Ben Graham " + c92("para. 85") + ", whom he calls " + q(L87, 87, "my friend and teacher") + " " + c87("para. 87") + ". Nothing read for the wiki ties it to Munger.")
p.sub("- **No numbers.** Neither clip says how big a margin is, or how it is worked out.",
      "- **No numbers.** Neither clip says how big a margin is, or how it is worked out. The letter for 1992 gives no figure either.")
p.sub("This rests on the two Fin Tek clips and the Buffett lecture.",
      "This rests on the two Fin Tek clips, the Buffett lecture and his letters for 1987 and 1992.")
p.sub("How he squares that with a margin of safety is a question for a primary source.",
      "The letters give his answer in outline. The margin is measured against a value worked out from future cash, and a low price against book value or earnings does not settle whether there is one " + c92("para. 78") + ". The goal, in the letter for 1987, is " + q(L87, 100, "an outstanding business at a sensible price, not a mediocre business at a bargain price") + " " + c87("para. 100") + ".")
p.replace_line("- Berkshire Hathaway's shareholder letters",
               "- How large a margin should be, and how Graham argues for it. The letter for 1992 credits him and gives neither " + c92("para. 85") + ".")
p.save()

# ------------------------------------------------------------ value-investing
p = Page("concepts/value-investing.md")
block = (
    "### In writing: value against growth, from the letter for 1992\n\n"
    "The letter for 1992 sets out how he chooses shares ([[berkshire-letter-1992|Buffett letter 1992]]; tier 2). It is reasoning, with no worked valuation and no test against an index.\n\n"
    "- **Value and growth are not opposites.** In his words " + q(L92, 76, "the two approaches are joined at the hip: Growth is always a component in the calculation of value") + " " + c92("para. 76") + ". Growth can add to value or take from it.\n"
    "- **The label.** He calls the term value investing redundant, since all investing is a search for value that at least justifies the price. Paying more than the calculated value in the hope of selling soon for more " + q(L92, 77, "should be labeled speculation") + " " + c92("para. 77") + ".\n"
    "- **Ratios do not settle it.** A low price against book value or earnings, or a high dividend yield, is " + q(L92, 78, "far from determinative") + " as to whether the buyer gets value " + c92("para. 78") + ".\n"
    "- **When growth helps.** Only when " + q(L92, 80, "each dollar used to finance the growth creates over a dollar of long-term market value") + " " + c92("para. 80") + ".\n"
    "- **The yardstick** is discounted cash, which he takes from John Burr Williams " + c92("para. 81") + ". See [[intrinsic-value]].\n"
    "- **Shares or bonds.** The investment that the calculation shows to be cheapest is the one to buy, whether or not the business grows. " + q(L92, 82, "When bonds are calculated to be the more attractive investment, they should be bought.") + " " + c92("para. 82") + ".\n"
    "- **Two safeguards** against a wrong estimate: keeping to businesses he believes he understands " + c92("para. 84") + ", and a margin of safety in the price " + c92("para. 85") + ". See [[margin-of-safety]].\n"
    "- **Mr. Market.** The letter for 1987 retells Graham's image of the market as a moody partner whose prices are there to be used and not followed " + c87("paras. 87–90") + ". See [[investor-behaviour]].\n"
    "- **Concentration.** The letter for 1993 argues for holding a few businesses the investor understands, and tells the investor who does not understand businesses to buy an index fund at intervals " + c93("paras. 84 and 102") + ". See [[asset-allocation]].\n\n"
    "**Against the research on cheap shares.** Studies find that shares with a low price-to-book ratio have had higher average returns as a group ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], pp. 40–41). Buffett's sentence is about a single purchase: the ratio does not show whether that share is worth its price. In this page's reading the two do not conflict. One is an average over many shares, the other a judgement on one.\n\n"
)
p.before("## Evidence\n", block)
p.sub("### When he sells and when he does not\n",
      "### When he sells and when he does not\n\n"
      "> [!warning] Conflict\n"
      "> In the lecture he says he does not sell a stock because its price looks too high ([[buffett-lecture-investor-center|Buffett lecture]], 31:23). In the letter for 1987 he writes that when the market judges a business to be worth more than the facts indicate, " + q(L87, 94, "we will sell our holdings") + " " + c87("para. 94") + ", and excepts three holdings he would keep even if far overpriced " + c87("para. 96") + ". The letter is the stronger source for his policy at its date, early 1988: it is his own signed text, and the lecture is an edited recording from more than a decade later. The two may describe a change over time. No source read says so.\n")
p.save()

# ------------------------------------------------------------ intrinsic-value
p = Page("concepts/intrinsic-value.md")
p.line_after("- In writing, in the manual for Berkshire's shareholders",
             "- Where the formula comes from, by his own account: John Burr Williams's book The Theory of Investment Value. The value of any stock, bond or business is the cash it will take in and pay out over its remaining life, " + q(L92, 81, "discounted at an appropriate interest rate") + " " + c92("para. 81") + ". The formula is the same for shares and bonds. A bond states its coupons, and the analyst of a share has to estimate them " + c92("para. 81") + ". He names no rate. The investment that the calculation shows to be cheapest is the one to buy, bonds included " + c92("para. 82") + ".")
p.save()

# ------------------------------------------------------------ investor-behaviour
p = Page("concepts/investor-behaviour.md")
block = (
    "### Mr. Market\n\n"
    "Buffett's written account of how to treat prices, from his letters (tier 2; an investor's reasoning, not a measurement).\n\n"
    "- **The image, which he credits to Graham.** Think of the day's quotations as coming from a partner in a private business, Mr. Market, who " + q(L87, 87, "appears daily and names a price at which he will either buy your interest or sell you his") + " " + c87("para. 87") + ". His mood swings between euphoria and gloom while the business stays the same " + c87("para. 88") + ", and he does not mind being ignored " + c87("para. 89") + ".\n"
    "- **The rule.** " + q(L87, 90, "Mr. Market is there to serve you, not to guide you. It is his pocketbook, not his wisdom, that you will find useful.") + " " + c87("para. 90") + ".\n"
    "- **The condition.** In his words " + q(L87, 90, "if you aren't certain that you understand and can value your business far better than Mr. Market, you don't belong in the game") + " " + c87("para. 90") + ".\n"
    "- **What success takes.** Not formulas or price signals but " + q(L87, 92, "coupling good business judgment with an ability to insulate his thoughts and behavior from the super-contagious emotions that swirl about the marketplace") + " " + c87("para. 92") + ".\n"
    "- **The scorecard.** He judges his shares by what the businesses earn and not by their quotations, and quotes Graham: " + q(L87, 93, "In the short run, the market is a voting machine but in the long run it is a weighing machine.") + " " + c87("para. 93") + ".\n"
    "- **Falling prices.** An investor is hurt by swings in price only if he is " + q(L87, 123, "forced, by either financial or psychological pressures, to sell at untoward times") + " " + c87("para. 123") + ". In the letter for 1993: " + q(L93, 87, "the true investor welcomes volatility") + " " + c93("para. 87") + ". And in February 2012, to anyone who will be a net buyer of shares in the years ahead: \"You benefit when stocks swoon.\" " + c11("p. 6") + ".\n\n"
    "How private investors have in fact behaved is measured under Evidence below.\n\n"
)
p.before("### Looking in the rear-view mirror\n", block)
block = (
    "### What the committee's survey of Thaler's work adds\n\n"
    "The Nobel committee's background paper of 2017 surveys Richard Thaler's research ([[nobel-2017-thaler-background|Nobel committee 2017]]; tier 2, a literature survey with no data of its own). Three of its 24 pages of text concern financial markets.\n\n"
    "- **Loss aversion.** People judge outcomes as gains and losses against a reference point and are more sensitive to losses " + nc("p. 6") + ".\n"
    "- **Owning raises the price asked.** In experiments with real stakes the median selling price of mugs and pens was \"about twice as high as the median buying price\" " + nc("p. 8") + ". At a sports-card market, professional dealers did not show the effect and other visitors did " + nc("p. 8") + ".\n"
    "- **Selling winners and keeping losers** is explained by mental accounting: a purchase opens an account with the purchase price as its reference point, and closing it at a loss is painful. The paper names Odean's study as the confirmation " + nc("p. 11") + ". See the section on selling winners above.\n"
    "- **After a win and after a loss.** People take more risk with money they have just won, and more after a loss when a bet could bring them back to even. Both were confirmed at high stakes in data from a television game show " + nc("p. 12") + ". This is the research counterpart to the section on chasing a loss within a day, below.\n"
    "- **The taxi drivers.** The study of New York taxi drivers who drove less on busy days, as if they had a daily income target, is by Camerer and others, 1997. It was challenged with other data and later found support again " + nc("p. 12") + ".\n"
    "- **Judging results too often.** Shares have returned more than bonds by a margin that standard models find too large. One explanation is that loss-averse investors who judge their results over about a year demand that much " + nc("p. 25") + ". The paper gives no figure for the margin, and says the idea \"has received some support from subsequent lab experiments\" " + nc("p. 25") + ".\n"
    "- **Not settled.** On what explains return premia, \"there is no general consensus among financial economists\" " + nc("p. 25") + ".\n\n"
)
p.before("### Panic selling, as each creator describes it\n", block)
p.save()

# ------------------------------------------------------------ asset-allocation
p = Page("concepts/asset-allocation.md")
block = (
    "### The opposite case: Buffett on concentration and on what risk is\n\n"
    "Buffett's letters argue the other side for an investor who can judge businesses (tier 2; his reasoning and his own practice, with no return data on the point).\n\n"
    "- **Few holdings.** " + q(L93, 84, "The strategy we've adopted precludes our following standard diversification dogma.") + " " + c93("para. 84") + ". He holds that concentration " + q(L93, 84, "may well decrease risk") + " if it makes the investor think harder about a business and be surer of its economics before buying " + c93("para. 84") + ".\n"
    "- **Risk is not volatility.** He takes the dictionary's meaning, " + q(L93, 84, "the possibility of loss or injury") + " " + c93("para. 84") + ", against the academic measure, beta, which is how much a share has moved against the market " + c93("para. 85") + ". His verdict: " + q(L93, 98, "equating beta with investment risk also makes no sense") + " " + c93("para. 98") + ". In the letter for 2011, risk is \"the probability – the reasoned probability – of that investment causing its owner a loss of purchasing-power over his contemplated holding period\" " + c11("p. 16") + ".\n"
    "- **What he looks at instead:** how surely the long-term economics of the business can be judged, the ability of its managers and how they treat shareholders, the purchase price, and the tax and inflation to come " + c93("paras. 90–94") + ".\n"
    "- **Who should spread widely, in his view.** Anyone whose single positions can each well lose, as in arbitrage, needs many unrelated ones " + c93("para. 101") + ". So does the investor who does not understand the economics of particular businesses: " + q(L93, 102, "That investor should both own a large number of equities and space out his purchases.") + " " + c93("para. 102") + ". By buying an index fund at intervals such an investor can do better than most professionals, he writes " + c93("para. 102") + ". He gives no evidence there. The measured evidence is on [[index-funds]], and buying at intervals is on [[dollar-cost-averaging]].\n\n"
    "> [!warning] Conflict\n"
    "> Markowitz measures risk by how widely a portfolio's return varies and argues for spreading ([[markowitz-nobel-lecture-1990|Markowitz lecture 1990]], p. 2). Buffett rejects volatility as the measure and holds that concentration in businesses the investor understands can lower risk " + c93("para. 84") + ". Both are tier 2 and neither brings return data to the point: one is theory, the other an investor's account of his own practice. Neither is rated stronger here. They are closer than they look. Buffett attacks beta and never names Markowitz. He prescribes wide spreading for the investor who cannot judge businesses " + c93("para. 102") + ". And Markowitz himself calls a measure that counts only shortfalls more plausible than variance ([[markowitz-nobel-lecture-1990|Markowitz lecture 1990]], p. 8). Which of the two cases a private investor resembles is a question of evidence: see [[investor-behaviour]] for how private investors who pick shares have done.\n\n"
)
p.before("### Stock and bond mix by age and by time horizon\n", block)
p.line_after("- Yang lists gold and silver among the alternatives",
             "- **Buffett, February 2012:** gold's faults are \"being neither of much use nor procreative\" " + c11("p. 17") + ". His comparison: all the world's gold, about 170,000 metric tons and worth $9.6 trillion at $1,750 an ounce, against all US cropland and 16 companies the size of Exxon Mobil for the same money. The second pile yields crops and profits every year and the first yields nothing " + c11("p. 18") + ". He grants that the fear of paper money behind gold buying is justified " + c11("p. 17") + ". This is a thought experiment about the century ahead, with no past return for gold. It is the one tier 2 statement in this list, and it agrees with Tilbury's point that gold produces nothing.")
p.save()

# ------------------------------------------------------------ bonds
p = Page("concepts/bonds.md")
p.before("## Criticisms and limits\n",
         "**Buffett on bonds in early 2012.** He counts bonds, money-market funds, mortgages and bank deposits as investments denominated in a currency. They are thought safe and are \"among the most dangerous of assets\" " + c11("p. 16") + ", because inflation and tax can take more than the interest pays. High interest rates can pay for that risk, and did in the early 1980s. Of the rates of early 2012 he writes \"Right now bonds should come with a warning label.\" " + c11("p. 17") + ". In early 1988 he had put it in one line: " + q(L87, 127, "Bonds are no better than the currency in which they are denominated") + " " + c87("para. 127") + ". He does not say bonds are always the poorer holding: when the calculation of value shows bonds to be the more attractive investment, they should be bought " + c92("para. 82") + ". The figures behind the argument of 2012 are on [[inflation-and-cash]]. The wiki has no source for what bonds returned after 2012.\n\n")
p.save()

# ------------------------------------------------------------ inflation-and-cash
p = Page("concepts/inflation-and-cash.md")
p.before("## Criticisms and limits\n",
         "### What inflation and tax left of the interest: US Treasury bills, 1965 to 2011\n\n"
         "From Buffett's letter for 2011 ([[berkshire-letter-2011|Buffett letter 2011]]; tier 2). The figures are his, for the United States, given with no named price index.\n\n"
         "- In his words \"the dollar has fallen a staggering 86% in value since 1965\" " + c11("p. 16") + ". An institution that pays no tax would have needed 4.3% interest a year over the period only to keep its buying power " + c11("p. 16") + ".\n"
         "- Rolling US Treasury bills returned 5.7% a year over the 47 years. At an income tax rate of 25%, which is his assumption, tax took 1.4 points and inflation the other 4.3, which left no real income " + c11("p. 17") + ".\n"
         "- He defines the risk of an investment as the probability that it loses purchasing power over the time it is held, and concludes that \"a non-fluctuating asset can be laden with risk\" " + c11("p. 16") + ".\n"
         "- He still holds cash. Berkshire keeps mainly US Treasury bills, \"the only investment that can be counted on for liquidity under the most chaotic of economic conditions\" " + c11("p. 17") + ".\n"
         "- An 86% fall over 47 years is 4.3% a year, and 25% of 5.7 is 1.4 (this page's arithmetic). The figures agree with one another.\n\n"
         "This is the first source in the wiki that puts a measured period behind the creators' point that cash loses to inflation. It is American and ends in 2011. For what bills returned after inflation in 16 countries, see [[long-run-asset-returns]].\n\n")
p.save()

# ------------------------------------------------------------ tax-advantaged-accounts
p = Page("concepts/tax-advantaged-accounts.md")
p.before("## Criticisms and limits\n",
         "### How much the default decides (United States, United Kingdom, Denmark)\n\n"
         "From the Nobel committee's survey of Richard Thaler's work ([[nobel-2017-thaler-background|Nobel committee 2017]]; tier 2, a survey that reports other studies' results).\n\n"
         "- **Automatic enrolment.** In one US 401(k) plan, enrolling workers by default raised participation \"from 49% to 86%\" " + nc("p. 17") + ". The firm and the dates are not given. A US law of 2006, the Pension Protection Act, encouraged plans to enrol automatically " + nc("p. 17") + ", so the statement elsewhere on this page that a US worker must ask to be enrolled does not hold for every plan.\n"
         "- **The menu.** Savers tend to split contributions equally across the funds offered, so a menu with more bond funds leads to more in bonds " + nc("pp. 16–17") + ".\n"
         "- **Save More Tomorrow.** The employee commits in advance to raise the saving rate at each pay rise, up to a maximum, and can leave at any time " + nc("p. 17") + ". About 4.1 million people in the United States were in a plan with automatic increases by 2011 " + nc("p. 17") + ".\n"
         "- **United Kingdom.** A national plan with automatic enrolment has had an opt-out rate of about 12%; no date is given " + nc("p. 17") + ".\n"
         "- **Denmark.** Automatic-enrolment plans \"neither crowd-out other savings nor increase debt\" " + nc("p. 17") + ".\n"
         "- **Switzerland.** The paper says nothing about it.\n\n")
p.save()

# ------------------------------------------------------------ market-efficiency
p = Page("concepts/market-efficiency-and-return-predictability.md")
p.before("### Two of the laureates in their own words\n",
         "### Behavioural findings, and one investor's reply\n\n"
         "- **Losers then winners.** Shares that had recently fallen went on to outperform shares that had recently risen, in studies of 1985 and 1987 by De Bondt and Thaler. Later work confirms the pattern, but \"their interpretation has been disputed\" " + nc("p. 25") + ": higher risk would explain it too. The paper gives no sample, period or size.\n"
         "- **Prices that arbitrage did not correct.** Shares of closed-end funds typically trade at a value different from the assets they hold. And in six cases studied, a parent company was worth unambiguously less than its stake in a subsidiary it had partly listed, which the authors put down to the difficulty of selling the subsidiary's shares short " + nc("pp. 25–26") + ". The reading of the fund discounts as investor mood has been answered with a model of rational investors " + nc("p. 26") + ".\n"
         "- **The committee's own verdict** on what explains return premia: \"there is no general consensus among financial economists\" " + nc("p. 25") + ".\n"
         "- **An investor's reply.** Buffett dismisses the apparatus. Talk of efficient markets, dynamic hedging and betas has value " + q(L87, 91, "to the purveyor of investment advice") + " " + c87("para. 91") + ", and success comes from business judgement and from standing apart from the market's emotions " + c87("para. 92") + ". This is assertion backed by his own record, not a test. The measured record of professional managers as a group is above.\n\n")
p.save()

# ------------------------------------------------------------ entities
p = Page("entities/warren-buffett.md")
p.sub("Three of Berkshire's yearly letters are read, for 2013, 2016 and 2017,",
      "Seven of Berkshire's yearly letters are read, for 1987, 1992, 1993, 2011, 2013, 2016 and 2017,")
p.line_after("- **On his own stake.**",
             "- **On the margin of safety.** He insists on one in the purchase price and credits the principle to Ben Graham " + c92("para. 85") + ". See [[margin-of-safety]].\n"
             "- **On Mr. Market.** Graham's image of the market as a moody partner: " + q(L87, 90, "Mr. Market is there to serve you, not to guide you.") + " " + c87("para. 90") + ". See [[investor-behaviour]].\n"
             "- **On risk and diversification.** Risk is " + q(L93, 84, "the possibility of loss or injury") + " and not volatility; he concentrates, and tells investors who do not understand businesses to hold many shares through an index fund " + c93("paras. 84 and 102") + ". See [[asset-allocation]].\n"
             "- **On bonds, cash and gold.** In February 2012 he calls currency-based investments \"among the most dangerous of assets\" " + c11("p. 16") + " and prefers productive assets to gold " + c11("p. 18") + ". See [[inflation-and-cash]] and [[bonds]].")
p.save()

p = Page("entities/berkshire-hathaway.md")
p.sub("Figures Buffett reports in the letters for 2013 and 2017 and in the owner's manual",
      "Figures Buffett reports in the letters for 1992, 2011, 2013 and 2017 and in the owner's manual")
assert "20.3%" in L92[3] and "23.6%" in L92[3]
p.line_after("| Two classes of share, A and B;",
             "| Book value per share rose 20.3% in 1992, and 23.6% a year compounded over 28 years | End of 1992 | [[berkshire-letter-1992\\|Buffett letter 1992]], para. 3 |\n"
             "| Book value per share rose 4.6% in 2011; from 1965 to 2011 it rose 19.8% a year, against 9.2% for the S&P 500 with dividends | End of 2011 | [[berkshire-letter-2011\\|Buffett letter 2011]], p. 1 |\n"
             "| A working level of $20 billion of cash equivalents, with $10 billion as the absolute minimum | February 2012 | [[berkshire-letter-2011\\|Buffett letter 2011]], p. 17 |")
p.save()

# ------------------------------------------------------------ suggestions, index, overview
p = Page("analyses/source-suggestions-2026-12.md")
p.line_after("| [[berkshire-owners-manual]] |",
             "| [[berkshire-letter-1987]], [[berkshire-letter-1992]], [[berkshire-letter-1993]], [[berkshire-letter-2011]] | Berkshire Hathaway's own site | Read in the third batch, tier 2 | [[margin-of-safety]], [[value-investing]], [[asset-allocation]], [[inflation-and-cash]], [[investor-behaviour]] |\n"
             "| [[nobel-2017-thaler-background]] | The Nobel Prize's own site | Read in the third batch, tier 2 | [[investor-behaviour]], [[tax-advantaged-accounts]], [[market-efficiency-and-return-predictability]] |")
p.sub("| Other Berkshire Hathaway chairman's letters, 1977 to 2025 |",
      "| Other Berkshire Hathaway chairman's letters, 1977 to 2025 (seven are read: 1987, 1992, 1993, 2011, 2013, 2016, 2017) |")
p.save()

p = Page("index.md")
p.replace_line("- [[margin-of-safety]]:",
               "- [[margin-of-safety]]: A buffer between value and price. Stated in Buffett's letter for 1992 and credited there to Graham, whose own text is still unread. No source gives its size.")
p.save()

p = Page("overview.md")
p.sub("The wiki rests on 77 sources:", "The wiki rests on 82 sources:")
p.sub("three of Warren Buffett's letters to Berkshire Hathaway's shareholders", "seven of Warren Buffett's letters to Berkshire Hathaway's shareholders")
p.sub("two background papers by the Nobel committee", "three background papers by the Nobel committee")
p.sub("| 2, rigorous secondary | 17 |", "| 2, rigorous secondary | 22 |")
p.sub("three of his shareholder letters and Berkshire's owner's manual.", "seven of his shareholder letters and Berkshire's owner's manual.")
p.sub("The Nobel committee's survey of the research on asset prices. All but the lecture", "The Nobel committee's survey of the research on asset prices, and its survey of Richard Thaler's work on how people decide. All but the lecture")
p.sub("Seventeen tier 2 sources", "Twenty-two tier 2 sources")
p.line_after("- **Do bubbles exist at all?**",
             "- **Spread widely or hold a few?** Markowitz measures risk by how much returns vary and argues for spreading. Buffett rejects that measure and holds a few businesses he understands, while telling investors who cannot judge businesses to buy an index fund at intervals. Neither brings return data to the point. See [[asset-allocation]].")
p.save()

# ------------------------------------------------------------ log
p = Page("log.md")
p.text = p.text.rstrip("\n") + """

## [2026-12-17] ingest | Third research batch: four Buffett letters and the Nobel committee's paper on Thaler

- Sources, all tier 2: [[berkshire-letter-1987]], [[berkshire-letter-1992]], [[berkshire-letter-1993]] (web pages, cited by paragraph), [[berkshire-letter-2011]] and [[nobel-2017-thaler-background]] (PDFs in the Drive folder, cited by page). One reader per source wrote the source page; the topic pages were then updated once. Quotations from the three older letters were checked by script against the cited paragraph, because the quotation tool covers page captures only.
- [[margin-of-safety]] now has a primary statement: Buffett's own, in the letter for 1992, credited there to Graham. The size of a margin is still given by no source, and Graham's text is still unread.
- New sections: value against growth on [[value-investing]]; Mr. Market and the committee's survey on [[investor-behaviour]]; Buffett on concentration and risk, and on gold, on [[asset-allocation]]; US Treasury bills against inflation and tax, 1965 to 2011, on [[inflation-and-cash]]; his view of bonds in 2012 on [[bonds]]; pension defaults on [[tax-advantaged-accounts]]; behavioural findings and his reply on [[market-efficiency-and-return-predictability]]. Also changed: [[intrinsic-value]], [[warren-buffett]], [[berkshire-hathaway]], [[source-suggestions-2026-12]], [[overview]], [[index]].
- Conflicts marked: Markowitz against Buffett on what risk is and whether to spread (neither rated stronger; both tier 2, neither with return data on the point), on [[asset-allocation]]; the lecture against the letter for 1987 on whether he sells a share that has become overpriced (the letter rated stronger for its date), on [[value-investing]].
- Not a conflict, in the wiki's reading: his sentence that a low price-to-book ratio does not settle value, against the research finding that such shares earned more on average. One is about a single purchase, the other about a group.
- Judgment calls: as with the first two batches, no note was sent to the owner before filing, under the owner's direction of 2026-12-17; the rules file is unchanged. The letters are tier 2 as letters from an investor with a long audited record, each reporting on his own company. Not done in this batch: [[funded-pensions]], [[dollar-cost-averaging]], [[index-funds]], [[stock-return-skew]] and [[long-run-asset-returns]], for which the readers reported relevant passages (the Danish and Swedish pension findings, the research on commitment, the index-fund advice of 1993 with its condition, and the US figures for 1965 to 2011).
- The wiki now rests on 82 sources, 22 of them tier 2.
"""
DONE.append(p)

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print("pages written:", len(DONE))
