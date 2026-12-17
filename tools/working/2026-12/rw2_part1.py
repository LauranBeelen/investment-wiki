"""Second research wave of 2026-12-17, part 1: Odean 1998, Markowitz, the 1997 background, Fama on funds, the owner's manual."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
O = "[[odean-reluctant-to-realize-losses-1998|Odean 1998]]"
M = "[[markowitz-nobel-lecture-1990|Markowitz lecture 1990]]"
N97 = "[[nobel-1997-derivatives-background|Nobel committee 1997]]"
FA = "[[fama-nobel-lecture-2013|Fama lecture 2013]]"
OM = "[[berkshire-owners-manual|Berkshire owner's manual]]"
OMT = "[[berkshire-owners-manual\\|Berkshire owner's manual]]"

# ------------------------------------------------------------ investor-behaviour
p = Page("concepts/investor-behaviour.md")
p.before(
    "### Panic selling, as each creator describes it\n",
    f"""### Selling winners and keeping losers

One study measures what investors do with shares that are up and shares that are down ({O}). The data are 10,000 accounts drawn at random at one nationwide discount broker, with all their trades from January 1987 to December 1993 ({O}, p. 6). The paper does not name the broker's country; the taxes, account types and exchanges it describes are American.

- **The measure.** On each day an account sold something, the gains it took are set against all the gains it could have taken, and the same for losses ({O}, pp. 7–8).
- **The result.** Over the year investors took 14.8% of the gains open to them and 9.8% of the losses ({O}, p. 9). A share that was up was more than 50% more likely to be sold than one that was down ({O}, p. 12).
- **December is the exception.** In that month 12.8% of losses and 10.8% of gains were taken, which the author reads as selling for US tax reasons ({O}, p. 9).
- **What happened next.** The winners sold went on to beat the market by 2.35% over the following 252 trading days, and the losers kept trailed it by 1.06%, a gap of 3.41 points ({O}, p. 18).
- **Explanations tested.** Rebalancing does not explain it: the pattern holds when only sales of a whole position are counted ({O}, p. 16). Nor does avoiding the cost of trading low-priced shares: investors also bought more of the shares they held at a loss than of those held at a gain ({O}, p. 20). The paper cannot tell reluctance to take a loss from a mistaken belief that the losers will come back ({O}, p. 21).

Limits. One broker, 1987 to 1993. Accounts that closed are missing, and taxed and tax-sheltered accounts cannot be told apart ({O}, p. 6). It tests no rule for selling, so it does not show that a stop-loss or any other rule would have done better. The December pattern follows US tax law of the time. For Swiss direct federal tax, gains on private assets are tax-free, so that motive does not carry over as it stands (this page's reading; see [[professional-securities-trading-switzerland]]).

""",
)
p.sub(
    "The statement treats a fall in market value as no loss. It holds only if the price comes back.",
    f"The statement treats a fall in market value as no loss. It holds only if the price comes back. At one US broker from 1987 to 1993 the losing shares that investors kept went on to trail the winning shares they sold ({O}, p. 18).",
)
p.replace_line(
    "- **Country.** The price histories are American. Nothing here depends on account or tax rules.",
    "- **Country.** The price histories and both household studies are American. The December pattern in the study of selling comes from US tax rules; nothing else here depends on account or tax rules.",
)
p.line_after(
    "| Households that trade more keep less |",
    "| Investors sell winners sooner than losers | One study of 10,000 accounts at one discount broker, 1987 to 1993 (tier 2). The winners sold then beat the losers kept by 3.4 points over a year. No selling rule is tested |",
)
p.save()

# ------------------------------------------------------------ order-types, position-sizing
p = Page("concepts/order-types.md")
p.sub(
    "No source measures what an order type costs or saves, and no source cites a study or an exchange's rules.",
    f"No source measures what an order type costs or saves, and no source cites a study or an exchange's rules. One study bears on why stops are used at all: left to themselves, investors at a discount broker from 1987 to 1993 sold shares that were up far more readily than shares that were down ({O}, pp. 9 and 12). It tests no stop order and no selling rule. See [[investor-behaviour]].",
)
p.save()

p = Page("concepts/position-sizing.md")
p.sub(
    "Teo's case for 1% is an invented sequence of ten trades.",
    f"Teo's case for 1% is an invented sequence of ten trades. One measured fact on adding to losers: investors at a discount broker from 1987 to 1993 bought more of shares they held at a loss than of shares they held at a gain, 0.135 against 0.094 of the chances to do so ({O}, p. 20). The study tests no sizing rule.",
)
p.save()

# ------------------------------------------------------------ asset-allocation
p = Page("concepts/asset-allocation.md")
p.before(
    "### Stock and bond mix by age and by time horizon\n",
    f"""### Why spread at all: the founding argument

The sources below give mixes. The reasoning for holding a mix at all comes from Harry Markowitz, here in his own account of it. It is theory, with no return data and no recommended mix ({M}; tier 2).

- An investor who looked only at expected return would put everything into the one security with the highest. Spreading is "a common and reasonable investment practice" ({M}, pp. 1–2), so a rule built on expected return alone "must be rejected as descriptive of actual or rational investment behavior" ({M}, p. 2).
- Investors care about risk as well as return, and both "should be measured for the portfolio as a whole" ({M}, p. 2). His measure of risk is how widely the portfolio's return varies.
- The risk of a portfolio depends on how its holdings move together and not only on how much each moves alone, because its variance has a term for every pair of holdings ({M}, p. 2; the plain wording is the source page's reading of one sentence).
- For each level of risk there is a highest expected return that can be reached. Those portfolios form what is "now known as the efficient frontier", and the investor's task is to pick a point on it ({M}, p. 2).
- The inputs are estimates and beliefs: "none of us know probability distributions of security returns" ({M}, p. 2).
- He presents the method as an approximation. In a study he co-wrote, choosing by average and variability came very close to the exact answer for 149 mutual funds over 1958 to 1967, and less close for single shares held for a year ({M}, pp. 4–5).
- A measure that counts only shortfalls "seems more plausible than variance as a measure of risk, since it is concerned only with adverse deviations", but "to date no one has determined" whether it does better ({M}, p. 8).

How the returns on shares, housing and bonds have in fact moved together is on [[long-run-asset-returns]].

""",
)
p.sub(
    "- [[bonds]]: how the bond part works.",
    "- [[bonds]]: how the bond part works.\n- [[long-run-asset-returns]]: what each kind of asset returned and how the returns moved together.",
)
p.save()

# ------------------------------------------------------------ leverage, volatility-funds
p = Page("concepts/leverage.md")
p.replace_line(
    "- Leverage through options and other derivatives, which are in the wiki's scope and which no source yet explains.",
    "- Leverage through options and other derivatives. What an option is and what decides its value is now on [[options]]. The one source read presents options as a way to pass risk on and says nothing about using them to magnify it.",
)
p.save()

p = Page("concepts/volatility-funds.md")
p.sub(
    "No ingested source explains what the VIX measures or how these funds are built.",
    f"No ingested source explains what the VIX measures or how these funds are built. One source read since explains that the price of an option reveals the market's own estimate of how much a share will swing ({N97}, para. 18); it does not mention the VIX. See [[options]].",
)
p.save()

# ------------------------------------------------------------ index-funds
p = Page("concepts/index-funds.md")
p.line_after(
    "- **Fund studies.**",
    f"""- **One of the researchers, in his own words.** Eugene Fama, co-author of the fund study of 2010, sums up "four decades of evidence (from Jensen 1968 to Fama and French 2010) that active management is a bad deal for investors" and finds it puzzling that active managers still "attract far more funds than passive managers" ({FA}, p. 18). The lecture gives no figure for the shortfall. He states that he is a consultant to, a board member of and a shareholder in a fund company, Dimensional Fund Advisors ({FA}, p. 20).""",
)
p.save()

# ------------------------------------------------------------ value-investing
p = Page("concepts/value-investing.md")
p.before(
    "### In writing: two purchases, from the letter for 2013\n",
    f"""### In writing: the owner's manual

A booklet Buffett issued to Berkshire's shareholders in June 1996 to explain the company's "broad economic principles of operation", read in an updated version that the company publishes without a date ({OM}, p. 1). It is probably the section the lecture points to. It describes how he runs one company; it is not a method for picking shares.

- **Value is cash, discounted.** Intrinsic value "is the discounted value of the cash that can be taken out of a business during its remaining life", and it is an estimate that moves with interest rates and forecasts ({OM}, p. 5). See [[intrinsic-value]].
- **Book value is a rough gauge of change, not of level.** As a level, "book value is meaningless as an indicator of intrinsic value" ({OM}, p. 5).
- **Little debt.** "We use debt sparingly", at the cost of passing up some opportunities ({OM}, p. 2). See [[leverage]].
- **Keeping earnings has to pay.** His test of 1983 was at least a dollar of market value for each dollar kept. He later withdrew that wording, saying it had been failed in 1971 to 1975, and replaced it with two questions about book value against the S&P 500 and the share price against book value ({OM}, p. 3).
- **Businesses are kept.** Good businesses that Berkshire controls are not sold whatever the price offered; the rule does not cover the shares it holds in other companies ({OM}, pp. 3–4).
- **Lower returns ahead, in his words.** "We are certain that the rate of per-share progress will diminish in the future", because the capital is so much larger ({OM}, p. 1).

""",
)
p.replace_line(
    "- The rest of Berkshire's shareholder letters and its annual reports,",
    "- The rest of Berkshire's shareholder letters and its annual reports, including the report with the Aesop passage (20:53). The letters for 2013, 2016 and 2017 and the owner's manual are read. The manual is probably the \"economic principles\" he points to (30:19); the version read is later than the lecture.",
)
p.save()

# ------------------------------------------------------------ intrinsic-value
p = Page("concepts/intrinsic-value.md")
p.line_after(
    "- Asked whether he uses formulas, he agrees that it is the present value of future cash,",
    f"""- In writing, in the manual for Berkshire's shareholders: intrinsic value "is the discounted value of the cash that can be taken out of a business during its remaining life" ({OM}, p. 5). He calls it an estimate, to be changed when interest rates or the forecasts of cash change, and says Berkshire does not publish its own figure ({OM}, p. 5). His example has no numbers: a college education, whose book value is what it cost and whose intrinsic value is the extra earnings it brings over a lifetime, discounted back ({OM}, p. 5). The discount rate is left as an appropriate interest rate, with no figure.""",
)
p.save()

# ------------------------------------------------------------ berkshire-hathaway
p = Page("entities/berkshire-hathaway.md")
p.sub(
    "The wiki holds no filing or annual report for it. Every fact below is either Buffett speaking from memory in the early 2000s or a later claim by a ti",
    "The wiki holds no filing or annual report for it. It holds three of his letters to shareholders and the owner's manual, which are the company describing itself. Every other fact below is either Buffett speaking from memory in the early 2000s or a later claim by a ti",
)
p.sub(
    "### From the shareholder letters\n\nFigures Buffett reports in the letters for 2013 and 2017 (tier 2; the company reporting on itself).",
    "### From the shareholder letters and the owner's manual\n\nFigures Buffett reports in the letters for 2013 and 2017 and in the owner's manual (tier 2; the company reporting on itself). The version of the manual that was read carries no date; the latest year it names is 2016.",
)
p.line_after(
    "| The stake of his ten-year bet was moved from Treasury bonds into 11,200 Berkshire B shares in 2012 |",
    f"""| Book value per share was $19.46 in 1964, when the company was an unprofitable textile business | 1964 | {OMT}, p. 5 |
| About 377,000 employees, 26 of them at headquarters | Undated update of the manual | {OMT}, p. 5 |
| Deferred taxes and insurance float, money held that belongs to others, come to about $170 billion and do the work that borrowing does elsewhere | Undated update of the manual | {OMT}, p. 3 |
| Two classes of share, A and B; the B shares were first sold in 1996 | 1996 | {OMT}, pp. 1 and 3 |""",
)
p.replace_line(
    "- The \"economic principles\" section Buffett refers to.",
    "- The date of the owner's manual as read, and the annual report it is printed in. The manual itself, probably the \"economic principles\" section Buffett refers to, is read.",
)
p.save()

# ------------------------------------------------------------ warren-buffett
p = Page("entities/warren-buffett.md")
p.sub(
    "That talk is the only source in the wiki in which he speaks at length. Everything else here is other people quoting him, clipping him or writing in his name. The wiki holds none of his own writing yet.",
    "That talk is the only recording in the wiki in which he speaks at length. The wiki also holds his own writing: three letters to Berkshire's shareholders and the owner's manual. Everything else here is other people quoting him, clipping him or writing in his name.",
)
p.sub(
    "Three of Berkshire's yearly letters are read, for 2013, 2016 and 2017 (tier 2). They are his own writing, dated, and published by the company.",
    "Three of Berkshire's yearly letters are read, for 2013, 2016 and 2017, and the owner's manual he wrote for shareholders in 1996, in a later undated version (all tier 2). They are his own writing, published by the company.",
)
p.line_after(
    "- **On his own method.** Two purchases outside the stock market,",
    f"""- **On value.** Intrinsic value "is the discounted value of the cash that can be taken out of a business during its remaining life" ({OM}, p. 5). See [[intrinsic-value]].
- **On his own stake.** He has more than 98% of his net worth in Berkshire shares, as of the undated update of the manual ({OM}, p. 1).""",
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
