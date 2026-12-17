import re, pathlib

src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
RAW = pathlib.Path("/home/user/investment-wiki/raw")
WIKI = pathlib.Path("/home/user/investment-wiki/wiki")


def nrm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", "'").replace("\u201d", "'").replace('"', "'")
    return re.sub(r"\s+", " ", s)


def pages(rel):
    t = (RAW / rel).read_text(encoding="utf-8")
    parts = re.split(r"(?m)^\[p\. (\d+)\]\s*$", t)
    return {int(parts[i]): nrm(parts[i + 1]) for i in range(1, len(parts) - 1, 2)}


def q(d, n, s):
    assert nrm(s) in d[n], (n, s)
    return '"' + s + '"'


B02 = pages("letters/berkshire-letter-2002-raw.md")
B05 = pages("letters/berkshire-letter-2005-raw.md")
B08 = pages("letters/berkshire-letter-2008-raw.md")
MI = pages("papers/miller-nobel-lecture-1990-raw.md")
EN = pages("papers/engle-nobel-lecture-2003-raw.md")
KS = pages("filings/estv-circular-15-bonds-and-derivatives-2017-raw.md")


def b02(loc): return f"([[berkshire-letter-2002|Buffett letter 2002]], {loc})"
def b05(loc): return f"([[berkshire-letter-2005|Buffett letter 2005]], {loc})"
def b08(loc): return f"([[berkshire-letter-2008|Buffett letter 2008]], {loc})"
def mi(loc): return f"([[miller-nobel-lecture-1990|Miller lecture 1990]], {loc})"
def en(loc): return f"([[engle-nobel-lecture-2003|Engle lecture 2003]], {loc})"
def ks(loc): return f"([[estv-circular-15-bonds-and-derivatives-2017|ESTV circular 15]], {loc})"
NOB97 = "[[nobel-1997-derivatives-background|Nobel committee 1997]]"

for d, n, s in [(B02, 12, "14,384"), (B02, 12, "$173 million"), (B02, 13, "672"), (B05, 9, "741"), (B05, 9, "23,218"), (B05, 9, "$404 million"),
                (B08, 16, "884"), (B08, 17, "$37.1 billion"), (B08, 17, "$4.9 billion"), (B08, 17, "$10 billion"), (B08, 17, "$5.1 billion"),
                (B08, 19, "$2.5 million"), (B08, 19, "903"), (B08, 1, "37.0"), (B02, 15, "$8.3 billion"),
                (EN, 12, ".941"), (EN, 12, ".055"), (EN, 11, "41"), (EN, 17, "1.77"), (EN, 18, "6.5"), (KS, 17, "60.60"), (MI, 7, "30")]:
    assert s in d[n], (n, s)

# ------------------------------------------------------------ Drive ids
for slug, did in [("miller-nobel-lecture-1990", "16zKcLSvLTmFRCNyu9tgHQnfchiY5aRJg"),
                  ("berkshire-letter-2008", "1loJof2rHXDDzG9FtfmkrFBQ6HLEY2_oJ"),
                  ("berkshire-letter-2002", "1WX43SRcgSlTWGsvykeo0UlReQkpGeyRt"),
                  ("estv-circular-15-bonds-and-derivatives-2017", "1uQil_zgrKjJA2Tdm7wbxuK541RcYFatX"),
                  ("engle-nobel-lecture-2003", "1aLwOCA9_HGGW-IHmLN56D_lg6HUoSSJl")]:
    f = WIKI / "sources" / f"{slug}.md"
    t = f.read_text(encoding="utf-8")
    assert t.count("\ndrive_id:\n") == 1, slug
    f.write_text(t.replace("\ndrive_id:\n", f"\ndrive_id: {did}\n"), encoding="utf-8")

# ------------------------------------------------------------ options
p = Page("concepts/options.md")
p.before("### What decides an option's value\n",
    "> [!warning] Conflict\n"
    "> The Nobel committee's text of 1997 presents derivatives as a way to move risk to those willing and able to carry it (" + NOB97 + ", para. 7). Buffett, writing in February 2003, grants the point for a single firm, " + q(B02, 13, "on a micro level, what they say is often true") + ", and denies it for the system: " + q(B02, 13, "the macro picture is dangerous and getting more so") + " " + b02("p. 13") + ". His reasons are that the risk ends up with a few dealers, that contracts with no market are valued by the holder's own model, and that a fall in a firm's credit rating brings demands for collateral just when it can least meet them " + b02("pp. 12–13") + ". Both sources are tier 2 and neither brings data. The committee's text was written to honour the pricing work, before the failures the letters describe. The letters are one participant's account: Buffett was closing a derivatives dealer at a loss and by 2008 was himself a large seller of such contracts. For how an option is valued the committee's text stands. On whether derivatives lower risk overall the letters are the stronger source, because they are later and report losses at first hand.\n\n")
p.sub("The index behind the funds on [[volatility-funds]] is a measure of this kind (unsourced; the text does not discuss it).",
      "The index behind the funds on [[volatility-funds]], the VIX, is a measure of this kind: the Chicago Board Options Exchange computes it from the prices of options on the S&P 500 " + en("p. 14") + ". See [[volatility]].")
p.before("## Criticisms and limits\n",
    "### Losses and dangers: Buffett's letters for 2002, 2005 and 2008\n\n"
    "Tier 2 for his reasoning and for Berkshire's own figures, which are unaudited in the letters. He writes as an owner of a derivatives dealer he could not sell and, in 2008, as a seller of options.\n\n"
    "- **His verdict.** " + q(B02, 14, "derivatives are financial weapons of mass destruction, carrying dangers that, while now latent, are potentially lethal") + " " + b02("p. 14") + ". Six years later: " + q(B08, 15, "Derivatives are dangerous.") + " " + b08("p. 15") + ".\n"
    "- **Valued by the holder's own model.** Where a contract has no market its value comes from a model, and traders are paid on the result: " + q(B02, 12, "In extreme cases, mark-to-model degenerates into what I would call mark-to-myth.") + " " + b02("p. 12") + ".\n"
    "- **Collateral on a downgrade.** Many contracts make a company whose credit rating falls put up collateral at once. " + q(B02, 13, "It all becomes a spiral that can lead to a corporate meltdown.") + " " + b02("p. 13") + ".\n"
    "- **One dealer's figures.** Berkshire's dealer, General Re Securities, lost $173 million before tax in 2002 and after ten months of winding down still had 14,384 contracts " + b02("p. 12") + " with 672 counterparties " + b02("p. 13") + ". At the end of 2005, 741 of the original 23,218 contracts remained, and the losses so far were $404 million " + b05("p. 9") + ". The obligations worried him because " + q(B05, 10, "their potential to explode could not be measured") + " " + b05("p. 10") + ".\n"
    "- **He sells options himself.** At the end of 2008 Berkshire had sold puts on four share indices, the S&P 500, the FTSE 100, the Euro Stoxx 50 and the Nikkei 225. It had received $4.9 billion in premiums and stood to pay up to $37.1 billion. The contracts ran 15 or 20 years and could be exercised only at the end: " + q(B08, 17, "it's only the price on the final day that counts") + " " + b08("p. 17") + ". By the Black–Scholes formula the liability was $10 billion, a loss on paper of $5.1 billion with nothing paid out " + b08("p. 17") + ". His reason for selling them: " + q(B08, 17, "I believe each contract we own was mispriced at inception, sometimes dramatically so.") + " " + b08("p. 17") + ". The letter cannot say how the contracts ended.\n"
    "- **His objection to the formula for long terms.** By the formula a 100-year put on $1 billion of the S&P 500, struck at 903, is worth $2.5 million. He sets his own odds against it: even at a 1% chance that the index has halved after a century, the expected loss is $5 million, which the premium would cover if invested at 0.7% a year " + b08("p. 19") + ". He blames the use of past price swings as the volatility input, and grants that it is " + q(B08, 20, "a useful – but far from foolproof – concept in valuing short-term options") + " " + b08("p. 20") + ". The committee's text says that two people need not agree on a share's expected return to agree on an option's value (above). For very long terms Buffett values the option from his own view of the outcome, which is a disagreement with that reading and not with the arithmetic (this page's reading).\n"
    "- **Leverage without margin.** See [[leverage]].\n\n")
p.replace_line("- **One source.**",
    "- **Few sources.** The pricing logic rests on the committee's text alone. Buffett's letters add criticism and one dealer's losses, a Swiss circular adds the federal tax treatment, and Engle's lecture the volatility input. None reports what buyers or sellers of listed options have earned. One creator says that most options traders lose, with no figure; see [[day-trading]].")
p.line_after("- **Tax status.**",
    "- **Swiss federal tax on options held as private assets.** The tax administration's circular no. 15 of 3 October 2017: \"Kapitalgewinne aus Termingeschäften (Futures und Optionen) sind im Privatvermögen steuerfrei\" (in English: capital gains from forward transactions, that is futures and options, are tax-free in private assets), and \"Entsprechende Verluste im Privatvermögen sind steuerlich unbeachtlich.\" (in English: corresponding losses in private assets are disregarded for tax) " + ks("p. 8") + ". \"Optionsprämien sind grundsätzlich einkommenssteuerlich nicht relevant.\" (in English: option premiums are in principle not relevant for income tax) " + ks("p. 9") + ". Gains from dealing in forwards and options carry no withholding tax, and options and futures are not taxable securities for the stamp duties; the transfer duty is owed only where the exercise of an option or the settlement of a future delivers taxable securities " + ks("p. 9") + ". Exercise with delivery counts as an ordinary purchase or sale " + ks("p. 5") + ". All of this presupposes that the holdings are private assets, which the bullet above decides. It is guidance for direct federal tax, with no rates, nothing cantonal and nothing on a broker abroad.")
p.replace_line("- Cases in which hedging by formula failed",
    "- Cases in which hedging by formula failed. One dealer's losses and Buffett's criticism are above; no source describes a hedge that broke down.")
p.replace_line("- Swiss tax on options beyond the condition above",
    "- Swiss tax on options at cantonal level and for contracts held at a broker abroad. The federal treatment for private assets is under \"In practice\".")
for s in ["Kapitalgewinne aus Termingeschäften (Futures und Optionen) sind im Privatvermögen steuerfrei", "Entsprechende Verluste im Privatvermögen sind steuerlich unbeachtlich."]:
    assert nrm(s) in KS[8], s
assert nrm("Optionsprämien sind grundsätzlich einkommenssteuerlich nicht relevant.") in KS[9]
p.save()

# ------------------------------------------------------------ leverage
p = Page("concepts/leverage.md")
p.line_after("- In writing, in the letter for 2017:",
    "- In the letter for 2005: " + q(B05, 18, "Except for token amounts, we shun debt") + ". He names three exceptions, among them short-term financing of holdings of US government securities " + b05("pp. 18–19") + ".\n"
    "- On leverage hidden in derivatives, in the letter for 2002: contracts called total-return swaps let a party hold a share position with no money down, and " + q(B02, 14, "make a joke of margin requirements") + ". Derivatives " + q(B02, 14, "severely curtail the ability of regulators to curb leverage") + " " + b02("p. 14") + ". In 2008 he reports that only a small part of Berkshire's own contracts can require it to post collateral " + b08("p. 17") + ". See [[options]].")
p.before("### Margin debt as a market signal\n",
    "### A company's debt: Miller's account\n\n"
    "Merton Miller's prize lecture of 1990 is about the debt of companies and what it costs society, and only in passing about an investor's own borrowing (tier 2 for his account of his own field; argument with no data, and one side of a policy dispute of 1990).\n\n"
    "- **The proposition.** He gives the central message of the work he shared the prize for as " + q(MI, 1, "the value of the firm was independent of its capital structure") + " " + mi("p. 1") + ". Investors pay nothing extra for a company's borrowing " + q(MI, 1, "because they could always leverage up their own holdings by borrowing on personal account") + " " + mi("p. 1") + ".\n"
    "- **What borrowing does to the shares.** In his example a company financed half by debt has assets earning 20% and bonds paying 10%, so the shares earn 30%. If the assets earn a quarter less, 15%, the return on the shares falls by a third " + mi("p. 4") + ". Borrowing serves " + q(MI, 4, "merely to partition that risk among the firm's security holders") + " " + mi("p. 4") + ": the total risk is the same and the shares carry more of it, for which their higher expected return is the pay " + mi("p. 5") + ".\n"
    "- **Default.** It means " + q(MI, 6, "that the stockholders have now lost their entire stake in the firm") + " " + mi("p. 6") + ". He counts the costs of distress as mainly private and not social " + mi("p. 2") + ".\n"
    "- **Where the gain in buyouts came from.** The tax deduction for interest cannot explain the premiums of more than 40% paid in the buyouts of the 1980s, which he credits to reorganising the businesses " + mi("pp. 1–2") + ". He gives no source for the figure.\n"
    "- **Limits.** His premise that an investor can borrow on personal account as a company can leaves out the forced sale, which the rest of this page documents (this page's reading).\n\n")
p.replace_line("- Leverage through options and other derivatives.",
    "- Leverage through options and other derivatives, from data. Buffett's letters describe it and one dealer's losses; see [[options]]. No source measures what private investors who use options or futures for leverage have earned.")
p.after("- Keeping a mortgage while investing is leverage in effect, though Shah does not call it that.\n",
    "- Miller and Buffett answer different questions and do not conflict. Miller argues that a company's borrowing leaves the total risk unchanged and that its costs fall on private parties; he grants that it makes the shares riskier and that default wipes the shareholders out " + mi("pp. 4 and 6") + ". Those private costs are the ones Buffett declines to bear.\n")
p.save()

# ------------------------------------------------------------ bonds
p = Page("concepts/bonds.md")
p.line_after("- Companies issue bonds as well as governments",
    "- **Why the weaker borrower pays more.** Miller, writing in 1990 after a wave of defaults on high-yield bonds: " + q(MI, 3, "The high nominal yields, in short, were essentially risk premiums.") + " " + mi("p. 3") + ". The yield promised is more than the holder can expect once defaults are counted, and debt that ranks behind other debt carries more of the company's risk and pays more " + mi("pp. 3–5") + ". He concedes that the record was too short in 1990 to say whether buyers had judged the odds correctly " + mi("pp. 3–4") + ". Tier 2, argument with no default rates.\n"
    "- **One investor in such bonds.** During 2002 Berkshire's holdings of high-yield bonds " + q(B02, 15, "sextupled, reaching $8.3 billion by yearend") + ", and Buffett says he expects occasional large losses in them " + b02("p. 15") + ". Of 2008 he writes that the year was " + q(B08, 2, "devastating as well for corporate and municipal bonds") + " " + b08("p. 2") + ", while US government bonds rose so far that he speaks of " + q(B08, 15, "the U.S. Treasury bond bubble of late 2008") + " " + b08("p. 15") + ".")
p.before("## Synthesis\n",
    "### Swiss federal tax on bonds held as private assets\n\n"
    "From the tax administration's circular no. 15 of 3 October 2017 (tier 1; guidance for direct federal tax, withholding tax and stamp duties, with no rates and nothing cantonal).\n\n"
    "- **Interest is income.** Periodic interest is taxable investment income when it falls due. A discount at issue or a premium at redemption is taxed at redemption " + ks("p. 7") + ".\n"
    "- **Accrued interest** (*Marchzinsen*) received on selling a bond between two interest dates is not taxable income " + ks("p. 7") + ".\n"
    "- **Bonds that pay mostly through a discount.** Where most of the yield at issue is a discount or a redemption premium, which is always so for a zero-coupon bond, each holder is taxed on the whole difference between what was paid and what the sale or redemption brings, in francs. Changes in interest rates and in the exchange rate then become taxable income " + ks("pp. 4 and 8") + ". Losses on such bonds can be set only against gains on other such bonds in the same tax period " + ks("p. 8") + ".\n"
    "- **A dollar example.** In the circular's third example a holder ends with a loss of 60.60 francs on such a bond although it rose in dollars " + ks("p. 17") + ".\n"
    "- The Swiss tax term for a bond is wider than this page's opening definition: it includes zero-coupon bonds and Treasury bills " + ks("pp. 3–4") + ".\n\n")
p.replace_line("- Why corporate bonds yield more than government bonds",
    "- How credit ratings work, and default rates and returns of corporate bonds from data. Why they yield more is argued, without figures, under \"Government and corporate\".")
p.sub("how bond interest is taxed, and what holding dollar bonds means",
      "how bond interest is taxed by the cantons (the federal rules are under \"In practice\"), and what holding dollar bonds means")
p.save()

# ------------------------------------------------------------ volatility-funds
p = Page("concepts/volatility-funds.md")
p.sub("an index of expected stock market volatility (unsourced), either upward",
      "an index of expected stock market volatility that the Chicago Board Options Exchange computes from the prices of options on the S&P 500 " + en("p. 14") + ", either upward")
p.sub("No ingested source explains what the VIX measures or how these funds are built.",
      "What the index measures is on [[volatility]]. No ingested source explains how these funds are built.")
p.save()

# ------------------------------------------------------------ new concept page: volatility
f = WIKI / "concepts" / "volatility.md"
assert not f.exists()
f.write_text(
    "---\ntype: concept\ntitle: Volatility\naliases: [\"implied volatility\", \"VIX\", \"GARCH\", \"value at risk\", \"volatility skew\"]\ntags: [risk, options, systematic, tracker]\ncreated: 2026-12-17\nupdated: 2026-12-17\n---\n\n"
    "# Volatility\n\n"
    "Volatility is how widely an asset's returns vary, measured as the square root of the variance of returns " + en("p. 2") + ". It is the measure of risk in portfolio theory, the one input to the option formula that cannot be observed, and what the VIX index reports. The wiki has it from Robert Engle's prize lecture of 2003, his account of the models he was honoured for (tier 2; an illustration on one US index, fitted to the same data it describes, and not a test).\n\n"
    "## How it works\n\n"
    "- **It is never observed.** It has to be estimated, and estimates from the last five days, the last year and the last five years differ widely " + en("p. 12") + ".\n"
    "- **What returns look like.** " + q(EN, 5, "Returns are almost unpredictable, they have surprisingly large numbers of extreme values and both the extremes and quiet periods are clustered in time") + " " + en("p. 5") + ". The direction of the next move cannot be forecast; its likely size can.\n"
    "- **A forecast.** In his GARCH model tomorrow's variance is a weighted average of the long-run average, yesterday's forecast and the latest squared return " + en("p. 4") + ". Fitted to daily returns of the S&P 500 from 1963 to November 2003 the weights were .004, .941 and .055 " + en("p. 12") + ": yesterday's forecast carries nearly all of it.\n"
    "- **Falls count for more.** In a version that treats the two directions apart, " + q(EN, 13, "negative returns in this model have more than 3 times the effect of positive returns on future variances") + " " + en("p. 13") + ".\n"
    "- **Implied volatility and the VIX.** The price of an option implies a volatility; see [[options]]. The VIX is the Chicago Board Options Exchange's calculation of the option market's estimate of the S&P 500's volatility over the coming month. From 1990 to 2003 it moved with his model's one-month forecast, the model being a little lower " + en("p. 14") + ". Funds built on the index are on [[volatility-funds]].\n"
    "- **The skew.** Options that pay after a large fall are priced as if volatility were higher. His model produces part of that: " + q(EN, 21, "The actual options skew is generally somewhat steeper than that generated by asymmetric ARCH models") + ". His explanation is that investors pay extra to avoid large losses " + en("p. 21") + ".\n\n"
    "## Evidence\n\n"
    "- **One index.** On daily S&P 500 returns from 1963 to November 2003 volatility was 15% a year, and 17% from 1990. Kurtosis, a measure of how often extreme values occur, was 41 against 3 for a normal distribution " + en("p. 11") + ".\n"
    "- **Value at risk, worked.** For a portfolio of the S&P 500 on 24 November 2003 the loss that one day in a hundred would exceed was 1.77% if returns were normal and 2% with the distribution as it was. Over ten days it was 5.6% by the usual square-root rule " + en("p. 17") + " and 6.5% when the asymmetry and the extreme values were simulated " + en("p. 18") + ".\n"
    "- **Does more volatility pay more?** He says the evidence " + q(EN, 7, "has been mixed") + " " + en("p. 7") + ".\n\n"
    "## Criticisms and limits\n\n"
    "- **Value at risk is one number.** It is " + q(EN, 16, "just one quantile of the predictive distribution and therefore it has limited information on the probabilities of loss") + " " + en("p. 16") + ".\n"
    "- **Many assets at once.** For the correlations among a large number of assets, " + q(EN, 22, "the best method to do this has not yet been discovered") + " " + en("p. 22") + ".\n"
    "- **Whether volatility is risk at all** is disputed. Buffett rejects it as the measure ([[berkshire-letter-1993|Buffett letter 1993]], para. 84), and Markowitz calls a measure that counts only shortfalls more plausible ([[markowitz-nobel-lecture-1990|Markowitz lecture 1990]], p. 8). See [[asset-allocation]].\n"
    "- **The source.** Engle judges his own models. The data are one US index and end in November 2003, with no dividends, costs or taxes.\n\n"
    "## In practice\n\n"
    "- Volatility is the denominator of the [[sharpe-ratio]] and one way to set the size of a position; see [[position-sizing]].\n"
    "- A forecast of volatility is not a forecast of direction (this page's reading of p. 5).\n\n"
    "## Gaps\n\n"
    "- The exchange's own description of how the VIX is calculated.\n"
    "- Whether sizing positions by forecast volatility improves results after costs.\n"
    "- Volatility of markets other than the United States, the Swiss market among them.\n\n"
    "## Related\n\n"
    "- [[options]]\n- [[volatility-funds]]\n- [[sharpe-ratio]]\n- [[asset-allocation]]\n- [[position-sizing]]\n- [[market-efficiency-and-return-predictability]]\n", encoding="utf-8")

# ------------------------------------------------------------ market-efficiency
p = Page("concepts/market-efficiency-and-return-predictability.md")
p.before("### Professional managers\n",
    "- **Size, not direction.** Engle's prize lecture agrees that returns over days are almost unpredictable and adds that the size of the moves is not: quiet and violent periods cluster " + en("p. 5") + ". See [[volatility]].\n\n")
p.save()

# ------------------------------------------------------------ market-bubbles
p = Page("concepts/market-bubbles.md")
p.before("## Criticisms and limits\n",
    "### Three statements made close to the events\n\n"
    "- **February 2003, three weeks before the low.** Buffett found shares still not cheap after three years of falls: " + q(B02, 15, "the hangover may prove to be proportional to the binge") + " " + b02("p. 15") + ".\n"
    "- **February 2009.** The S&P 500 with dividends had lost 37.0% in the calendar year 2008 " + b08("p. 1") + ". He expected the economy to be " + q(B08, 3, "in shambles throughout 2009") + " and added " + q(B08, 3, "that conclusion does not tell us whether the stock market will rise or fall") + " " + b08("p. 3") + ". In the same letter he calls the rush into government bonds a bubble " + b08("p. 15") + ".\n"
    "- **A dissent on debt and crashes.** Miller, in 1990, denies that company debt brought on the Depression: the US money supply fell 30% between 1930 and 1932, and " + q(MI, 7, "bankruptcies did not bring on the Great Depression") + " " + mi("p. 7") + ". That is in tension with the sign \"borrowing to buy shares\" above, and not a contradiction: he writes about the debt of companies and the sources above about investors' borrowing.\n\n")
p.save()

# ------------------------------------------------------------ housing
p = Page("concepts/housing-as-an-investment.md")
p.before("### Rent against buy: the 5% rule and the 8.71% rule\n",
    "### Buying a home: Buffett's letter for 2008\n\n"
    "- Written during the US housing collapse (tier 2 for his view; Berkshire owns a maker of manufactured homes that also lends to their buyers). A home should be bought for " + q(B08, 11, "enjoyment and utility") + " and not for profit, and should fit the buyer's income " + b08("p. 11") + ".\n"
    "- His rule for lending: " + q(B08, 11, "an honest-to-God down payment of at least 10%") + " and monthly payments the borrower's income can comfortably carry " + b08("p. 11") + ".\n"
    "- People seldom give up a home because it is worth less than the loan. They do so when they cannot make the payments " + b08("p. 11") + ". His evidence is his own lender's book: 198,888 borrowers with a median credit score of 644 against 723 nationally, and 3.6% of loans behind on payments at the end of 2008 " + b08("p. 10") + ".\n"
    "- Nothing in the letter compares the return on a home with that on shares, or renting with buying.\n\n")
assert "198,888" in B08[10] and "644" in B08[10] and "3.6%" in B08[10]
p.save()

# ------------------------------------------------------------ Swiss pages
p = Page("concepts/professional-securities-trading-switzerland.md")
p.before("## Gaps\n",
    "**Futures and options on the private side.** The administration's circular no. 15 of 2017 states the rule for private assets: gains from futures and options are tax-free and the corresponding losses are disregarded " + ks("p. 8") + ". It does not mention professional securities trading, business assets or circular no. 36. Whether a person's assets are private is decided by the test on this page and not by that circular.\n\n")
p.save()

p = Page("concepts/swiss-securities-transfer-duty.md")
p.line_after("- **Options.**",
    "- **The administration's circular on derivatives says the same.** Options and futures are not taxable securities for the stamp duties, and the transfer duty is owed only where the exercise of an option or the settlement of a future delivers taxable securities " + ks("p. 9") + ". Some packaged products on shares are taxable in the secondary market, among them options with a strike price below half the share's value at issue and a term of more than a year " + ks("p. 22") + ".")
p.sub("on derivatives and on collective investment schemes, which were not read (",
      "on derivatives and on collective investment schemes. The first has since been read in its version of 2017 ([[estv-circular-15-bonds-and-derivatives-2017|ESTV circular 15]], p. 9), and the second was not read (")
p.save()

p = Page("concepts/withholding-tax.md")
p.line_after("- **When.** The tax claim arises when the payment falls due",
    "- **Derivatives.** Gains from dealing in forwards and options are not subject to the withholding tax " + ks("p. 9") + ". For a bond issued at a discount the tax is levied at maturity on the original discount " + ks("pp. 8 and 18") + ".")
p.save()

# ------------------------------------------------------------ investment-industry-incentives
p = Page("concepts/investment-industry-incentives.md")
p.sub("- For the arithmetic behind it see [[index-funds]].",
      "- **Fund boards.** In the letter for 2002 he writes of mutual fund directors' two main jobs, choosing the manager and bargaining over the fee: " + q(B02, 16, "their record has been absolutely pathetic") + " " + b02("p. 16") + ". In the same letter, traders in derivatives are paid on profits that a model reports " + b02("p. 12") + ".\n"
      "- For the arithmetic behind it see [[index-funds]].")
p.save()

# ------------------------------------------------------------ index
p = Page("index.md")
lines = p.text.split("\n")
last = max(i for i, l in enumerate(lines) if l.startswith("- [[estv-circular-"))
lines.insert(last + 1, "- [[estv-circular-15-bonds-and-derivatives-2017]]: Circular no. 15 of the Swiss Federal Tax Administration, 2017, in German: how bonds, options, futures and combined products held privately are treated for direct federal tax, withholding tax and stamp duties.")
p.text = "\n".join(lines)
p.line_after("- [[berkshire-letter-2005]]:",
    "- [[berkshire-letter-2002]]: Buffett's letter for 2002: derivatives as he saw them while closing a dealer, junk bonds, and mutual fund boards.\n"
    "- [[berkshire-letter-2008]]: Buffett's letter for 2008: the index puts Berkshire sold, his objection to the option formula for long terms, and lessons from the housing collapse.\n"
    "- [[miller-nobel-lecture-1990]]: Merton Miller's prize lecture: a company's debt divides its risk and does not add to it; junk bonds and the costs of default. Argument, no data.\n"
    "- [[engle-nobel-lecture-2003]]: Robert Engle's prize lecture: volatility clusters and can be forecast, value at risk, the VIX and the options skew, shown on the S&P 500.")
p.line_after("- [[sharpe-ratio]]:",
    "- [[volatility]]: How widely returns vary: why it can be forecast when direction cannot, the VIX, value at risk and the skew in option prices. One source, one index.")
p.save()

# ------------------------------------------------------------ suggestions page
p = Page("analyses/source-suggestions-2026-12.md")
p.line_after("| [[berkshire-letter-2005]] | Berkshire Hathaway's own site",
    "| [[berkshire-letter-2002]], [[berkshire-letter-2008]] | Berkshire Hathaway's own site | Read in the fifth batch, tier 2 | [[options]], [[leverage]], [[bonds]], [[market-bubbles]], [[housing-as-an-investment]] |\n"
    "| [[miller-nobel-lecture-1990]], [[engle-nobel-lecture-2003]] | The Nobel Prize's own site | Read in the fifth batch, tier 2 | [[leverage]], [[bonds]], [[volatility]], [[volatility-funds]] |\n"
    "| [[estv-circular-15-bonds-and-derivatives-2017]] | The Swiss Federal Tax Administration's own site | Read in the fifth batch, tier 1 | [[options]], [[bonds]], [[swiss-securities-transfer-duty]], [[withholding-tax]] |\n"
    "| Myron Scholes, prize lecture of 1997 | The Nobel Prize's own site | Not read: the file is a scan with no text | [[options]] |")
p.save()

# ------------------------------------------------------------ overview
p = Page("overview.md")
p.sub("The wiki rests on 88 sources: one chairman's letter, eight of Warren Buffett's letters", "The wiki rests on 93 sources: one chairman's letter, ten of Warren Buffett's letters")
p.sub("five Nobel lectures,", "seven Nobel lectures,")
p.sub("four circulars and one leaflet of the Swiss Federal Tax Administration", "five circulars and one leaflet of the Swiss Federal Tax Administration")
p.sub("| 1, primary records | 22 |", "| 1, primary records | 23 |")
p.sub("And four circulars of the Swiss Federal Tax Administration, in German, on when trading one's own securities counts as a business, on the securities transfer duty, on funds and their investors, and on funds under the withholding tax and the stamp duties: the administration's own guidance, from 2012, 2011, 2018 and 2017, and not the statute.",
      "And five circulars of the Swiss Federal Tax Administration, in German, on when trading one's own securities counts as a business, on the securities transfer duty, on funds and their investors, on funds under the withholding tax and the stamp duties, and on bonds and derivatives held privately: the administration's own guidance, from 2012, 2011, 2018, 2017 and 2017, and not the statute.")
p.sub("| 2, rigorous secondary | 28 | A Warren Buffett lecture, for his own words only, eight of his shareholder letters",
      "| 2, rigorous secondary | 32 | A Warren Buffett lecture, for his own words only, ten of his shareholder letters")
p.sub("The prize lectures of Sharpe and Kahneman, and Sharpe's article on the ratio named after him.",
      "The prize lectures of Sharpe, Kahneman, Miller and Engle, and Sharpe's article on the ratio named after him.")
p.sub("Twenty-eight tier 2 sources, most of them American.", "Thirty-two tier 2 sources, most of them American.")
p.save()

# ------------------------------------------------------------ log
p = Page("log.md")
p.text = p.text.rstrip("\n") + """

## [2026-12-17] ingest | Fifth research batch (five sources)

Second research stretch, continued. Filed without the per-source note, under "Research stretches".

- Sources: [[estv-circular-15-bonds-and-derivatives-2017]] (tier 1), [[berkshire-letter-2002]], [[berkshire-letter-2008]], [[miller-nobel-lecture-1990]], [[engle-nobel-lecture-2003]] (all tier 2). The five PDFs are in the Drive folder. The derivatives and debt passages of [[berkshire-letter-2005]], held back from the fourth batch, are filed here.
- New page: [[volatility]]. Changed: [[options]], [[leverage]], [[bonds]], [[volatility-funds]], [[market-bubbles]], [[housing-as-an-investment]], [[market-efficiency-and-return-predictability]], [[investment-industry-incentives]], [[professional-securities-trading-switzerland]], [[swiss-securities-transfer-duty]], [[withholding-tax]], [[source-suggestions-2026-12]], [[overview]], [[index]].
- Judgment calls. Tiers: the circular is tier 1 as the administration's own guidance, and the page says it is guidance and not the statute; the two lectures are tier 2 under the rule for prize lectures; the letters are tier 2 for Buffett's reasoning and Berkshire's own unaudited figures.
- New conflict, on [[options]]: the Nobel committee's text of 1997 (derivatives move risk to those able to carry it) against Buffett's letters (true for one firm, dangerous for the system). The pricing account is left to the committee's text; on whether derivatives lower risk overall the letters are rated stronger, as later and first-hand, with Buffett's own stake stated.
- Not a conflict: Miller on company debt against Buffett's refusal to borrow. They answer different questions; recorded in the synthesis of [[leverage]].
- Two "(unsourced)" marks on the VIX are replaced by a citation to Engle's lecture.
- Swiss gaps closed for direct federal tax: gains and losses on options and futures held privately, option premiums, and how bond interest and discount bonds are taxed. Still open: the cantons, and contracts held at a broker abroad.
- Left out: Engle's lecture on [[position-sizing]] and [[asset-allocation]]; the 2008 letter's remark on cash on [[inflation-and-cash]]; the circular's rules for combined and structured products beyond one line; Myron Scholes's prize lecture, whose file is a scan with no text.
"""
DONE.append(p)
for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print("pages written:", len(DONE))
