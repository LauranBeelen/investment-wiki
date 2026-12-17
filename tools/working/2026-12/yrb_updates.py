"""Topic-page updates for the ingest of yang-renting-vs-buying."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"

C = "[[yang-renting-vs-buying|Yang May 2023]]"
CT = "[[yang-renting-vs-buying\\|Yang May 2023]]"

# ------------------------------------------------------------ housing
p = Page("concepts/housing-as-an-investment.md")
p.sub("are four creator videos (tier 4) and two tier 3 sources", "are five creator videos (tier 4) and two tier 3 sources")
p.sub(
    "Fink also lists \"a means of forced savings\" among a home's benefits ([[fink-2026-chairmans-letter|Fink 2026]], p. 5).",
    "Fink also lists \"a means of forced savings\" among a home's benefits ([[fink-2026-chairmans-letter|Fink 2026]], p. 5). "
    f"Yang calls a mortgage payment \"almost a forced savings method\", and says that many renters who mean to invest the difference do not ({C}, 08:21–08:51).",
)
p.line_after(
    "| [[tilbury-68k-month-stocks\\|Tilbury 2023]], 13:59 |",
    f"| {CT}, 03:38–04:09 | Over the past 30 years the S&P 500 returned 7.19% a year after inflation and median home prices in the United States rose 1.97% a year after inflation | \"according to the data\", no source named, as of May 2023. The home figure is the price alone, without the rent an owner saves |",
)
p.sub(
    "It leans Shah's way but gives no number, and BlackRock gains when savings move from housing into markets.",
    "It leans Shah's way but gives no number, and BlackRock gains when savings move from housing into markets. "
    f"Yang's two figures, 7.19% a year for US shares against 1.97% for median home prices, both after inflation ({C}, 03:38–04:09), lean the same way on prices. They are tier 4 and unsourced, and a price series leaves out the rent a home saves or earns, so they do not measure the return on property either.",
)
p.before(
    "### Price to income\n",
    f"""### Rent against buy: the 8.71% rule

Yang sets the rent of a comparable home against what an owner pays and never gets back. His example is a $500,000 home in the United States, bought in May 2023 with 20% down and a 30-year loan ({C}, 01:34–06:15):

| Part | Per year | Share of the price |
|---|---|---|
| Property tax | $5,550 (he says $5,500) | 1.11% |
| Maintenance | $5,000 | 1% |
| Interest on the $400,000 loan | $28,000 | 5.6% |
| What the $100,000 down payment gives up: 5 points, shares less home prices | $5,000 | 1% |
| Total | $43,550 | 8.71% |

He states the last two parts together as a cost of capital of 6.6%; the split and the total in dollars are this page's arithmetic.

- **The rule.** Multiply the price by 8.71% and divide by twelve. If a comparable home rents for less, that favours renting. On a $400,000 home the line is $2,903 a month ({C}, 06:48–07:20).
- **His conclusion.** At the rates of May 2023 renting looked better for a short stay, and buying for a stay of "more than 5 to 8 years". He shows no working for the years ({C}, 14:30–15:00).
- **Where it comes from.** A video by Ben Felix on a 5% rule, made when mortgage rates were about 3% ({C}, 00:31, description). That video is not in the wiki.

**What the rule leaves out (this page's arithmetic).** The rule sets the home's rise in value against the down payment only. The owner holds the whole house, so the part bought with the loan rises in value too, and the rule counts all the interest on that loan without it. Yang names the asset the owner ends up with and the help of inflation among the rule's flaws and the reasons for owning, and does not put them into the sum ({C}, 09:53–10:24, 11:56–12:58). With them in, on his own figures:

- Costs never recovered: tax $5,550, maintenance $5,000 and interest $28,000, together $38,550 a year.
- To that is added what the down payment would have earned in shares, and from it is taken the rise in value of the whole home. His two returns are after inflation and his interest rate is not, so the result depends on inflation:

| Inflation | Shares on $100,000 | Rise of the $500,000 home | Break-even rent per year | Share of the price |
|---|---|---|---|---|
| 0% | $7,190 | $9,850 | $35,890 | 7.18% |
| 2% | $9,190 | $19,850 | $27,890 | 5.58% |
| 3% | $10,190 | $24,850 | $23,890 | 4.78% |

The table adds inflation to both of his after-inflation returns, which is an approximation. It is for the first year only: later the interest falls as the loan is repaid, and the rent and the home's value both move. It leaves out what Yang leaves out, the owner's insurance and the costs of buying and selling, which push the other way, and all tax. So on its own inputs the rule's 8.71% is too high, by a margin that depends on inflation. How far the omitted costs close the gap the wiki cannot say. Nothing here is tested against data, because the two returns are Yang's unsourced figures.

""",
)
p.line_after(
    "- **Crosshill's 7 to 11%**",
    f"- **The 8.71% rule is less exact than it looks.** It is a sum of inputs rounded by eye, it charges all the interest and credits the rise in value on a fifth of the house, and it leaves out insurance and the costs of buying and selling ({C}, Limits). In his own example the yearly cost is given as \"$34,320\", where the rule gives $34,840 ({C}, 06:48; this page's arithmetic).",
)
p.sub(
    "Yang's example, Fink's footnote and Hormozi's remark are American.",
    "Yang's example and his rent-or-buy rule, Fink's footnote and Hormozi's remark are American.",
)
p.sub(
    "both change with the 2029 version (this page's reading). No source works the comparison out for Switzerland.",
    "both change with the 2029 version (this page's reading). No source works the comparison out for Switzerland. "
    f"Yang's rule is built from an American property tax, an American 30-year fixed-rate loan and American return figures, and he tells viewers elsewhere to put in their own ({C}, 02:06, 07:51). A Swiss version would need the taxed rental value, the interest deduction, Swiss mortgage terms and Swiss returns, and no source in the wiki gives the last two (this page's reading).",
)
p.sub(
    "The creators' claims point both ways and rest on one flat and one unsourced average.",
    "The creators' claims point both ways and rest on one flat and one unsourced average. One creator turns rent against buy into a single percentage of the price; worked through on its own inputs it overstates the cost of owning, because it leaves out the rise in value of the part of the home bought with the loan, and its inputs are unsourced and American.",
)
p.sub(
    "[[fink-2026-chairmans-letter|Fink 2026]] and [[doac-grantham-bubble-warning|Grantham 2026]].\n\n## Gaps",
    f"[[fink-2026-chairmans-letter|Fink 2026]], [[doac-grantham-bubble-warning|Grantham 2026]] and {C}.\n\n## Gaps",
)
p.replace_line(
    "- A video by Humphrey Yang on renting against buying is captured but not yet ingested",
    "- Ben Felix's video on the 5% rule, which Yang names as the model for his own, is not captured. It would show what the original counts and whether it treats the rise in value differently.\n"
    "- Sourced figures for the two returns the 8.71% rule uses, and a rent-or-buy calculation that counts insurance, the costs of buying and selling, and tax.",
)
p.line_after(
    "- [[nischa-shah]]: her portfolio and the interview title.",
    "- [[humphrey-yang]]: the 8.71% rule and what it leaves out.",
)
p.save()

# ------------------------------------------------------------ humphrey-yang
p = Page("entities/humphrey-yang.md")
p.sub(
    "One of his videos is ingested, a 26 minute beginner's guide uploaded on 28 November 2025. It is tier 4: creator content with affiliate links.",
    "Two of his videos are ingested: a 26 minute beginner's guide uploaded on 28 November 2025 and a 15 minute video on renting against buying a home uploaded on 31 May 2023. Both are tier 4: creator content with affiliate links.",
)
p.line_after(
    "- Affiliate links: the description links",
    f"- In May 2023 the description of the renting video listed links to two investing apps and a bank under \"FREE STOCKS\", said that some of its links pay him a commission, and said \"I am not a Financial Advisor\" ({C}, description).",
)
p.sub("What the one ingested video argues (", "What the beginner's guide argues (")
p.sub(
    "Two more of his videos are captured and queued, not yet read: \"Stock Market for Beginners 2026/2027 – The Ultimate Investing Guide\" (uploaded 31 January 2025) and \"Renting vs. Buying a Home: The 8.71% Rule\" (uploaded 31 May 2023). Nothing on this page comes from them.",
    f"""What the renting video argues:

- An owner's yearly cost that is never recovered can be stated as one share of the home's price, 8.71% on his figures of May 2023, and set against the rent of a comparable home ({C}, 06:15–07:20).
- The method is Ben Felix's 5% rule, redone for mortgage rates of 6.5% to 7.5% ({C}, 00:31).
- He lists the rule's flaws himself: renters may not invest the difference, a mortgage forces saving, the interest falls as the loan is repaid, the owner ends with an asset, and conditions change ({C}, 08:21–10:24).
- He concludes that renting looked better for a short stay at those rates, and buying for a stay of more than five to eight years ({C}, 14:30–15:00).

Points to treat with care in it:

- The rule credits the rise in the home's value against the down payment only. With the whole home counted, his own figures give a lower break-even rent. The working is on [[housing-as-an-investment]] and is that page's arithmetic.
- No figure has a source, and one sum is misstated: "$34,320" for 8.71% of $400,000 ({C}, 06:48).
- The alternative to buying in the rule is to put the down payment into shares, and the description carries paid links to investing apps ({C}, 03:38, description).

One more of his videos is captured and queued, not yet read: "Stock Market for Beginners 2026/2027 – The Ultimate Investing Guide" (uploaded 31 January 2025). Nothing on this page comes from it.""",
)
p.line_after(
    "- [[monthly-index-fund-investing]]: the strategy his video describes.",
    "- [[housing-as-an-investment]]: his rent-or-buy rule, set out and checked.",
)
p.save()

# ------------------------------------------------------------ red flags
p = Page("concepts/finance-video-red-flags.md")
p.line_after(
    "- $7.93 billion of a company worth $793 billion",
    f"- The yearly cost of a $400,000 home under a rule of 8.71% given as \"$34,320\". The rule gives $34,840, which is what his own monthly figure of $2,903 comes from ({C}, 06:48; this page's arithmetic).\n"
    f"- A rule stated to two decimals, 8.71%, that is a sum of inputs rounded by eye: 5 points from 5.22, 1% from a range of 1% to 2%, and a loan rate of 7% from a range of 6.5% to 7.5% ({C}, 00:31, 02:06–02:36, 04:40, 06:15). See [[housing-as-an-investment]].",
)
p.save()

# ------------------------------------------------------------ suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.replace_line(
    "| [[yang-renting-vs-buying]] | 0:15 |",
    "| [[yang-renting-vs-buying]] | 0:15 | One explicit rule for [[housing-as-an-investment]]. Read on 2026-12-17: 8.71% of the price a year, from American figures of May 2023 with no source. Worked through there, the rule overstates the cost of owning on its own inputs. It reworks a video by Ben Felix that is not captured |",
)
p.save()

# ------------------------------------------------------------ overview
p = Page("overview.md")
p.sub("The wiki rests on 59 sources: one chairman's letter, 29 YouTube videos,", "The wiki rests on 60 sources: one chairman's letter, 30 YouTube videos,")
p.sub("Another 4 videos are captured and queued.", "Another 3 videos are captured and queued.")
p.sub("| 4, unverified or promotional | 24 |", "| 4, unverified or promotional | 25 |")
p.sub(
    "- **Property or shares?** One creator says they returned about the same, another that her property did far worse. See [[housing-as-an-investment]].",
    "- **Property or shares?** One creator says they returned about the same, another that her property did far worse. A third gives a rent-or-buy rule, 8.71% of the price a year, which on its own inputs overstates the cost of owning. None has a sourced return figure. See [[housing-as-an-investment]].",
)
p.save()

# ------------------------------------------------------------ index
p = Page("index.md")
p.replace_line("- [[yang-renting-vs-buying]]: Humphrey Yang's rent-or-buy rule, 2023.", None)
p.line_after(
    "- [[rayner-stock-trading-course]]:",
    "- [[yang-renting-vs-buying]]: Humphrey Yang's rent-or-buy rule, 8.71% of a home's price a year, May 2023. American inputs with no source; the rise in value of the part bought with the loan is left out.",
)
p.sub(
    "- [[housing-as-an-investment]]: Rent against buy, property against shares, price to income.",
    "- [[housing-as-an-investment]]: Rent against buy with one rule of thumb worked through, property against shares, price to income.",
)
p.sub(
    "- [[humphrey-yang]]: Finance creator; affiliate links and what the one ingested video argues.",
    "- [[humphrey-yang]]: Finance creator; affiliate links and what his two ingested videos argue.",
)
p.save()

# ------------------------------------------------------------ log
p = Page("log.md")
p.text = p.text.rstrip("\n") + f"""

## [2026-12-17] ingest | Humphrey Yang, "Renting vs. Buying a Home: The 8.71% Rule" (May 2023)

- Filed as tier 4: creator content with affiliate links and no source for any figure. Filed without waiting for a reply to the note, under the owner's direction of 2026-12-17 to keep building for a set time; the tier and the scope are as the note proposed.
- [[yang-renting-vs-buying]] written from the queued stub: the rule's three parts on a $500,000 home (property tax 1.11%, maintenance 1%, cost of capital 6.6%), the rule itself, the flaws he lists and his conclusion.
- [[housing-as-an-investment]]: new section on the rule. The wiki's own arithmetic, labelled as such, shows that the rule credits the rise in value against the down payment only; with the whole home counted, his figures give a break-even rent of 7.18% of the price with no inflation, 5.58% at 2% and 4.78% at 3%, before the insurance and transaction costs he also leaves out. A judgment call: the correction is this page's, not a source's, and stays marked that way until a source confirms or corrects it.
- His two return figures added to the table of property against shares and to its Conflict callout as an unsourced tier 4 voice.
- Also updated: [[humphrey-yang]] (two videos read, one queued), [[finance-video-red-flags]] (a misstated sum, and a rule to two decimals from rounded inputs).
- Gaps recorded: Ben Felix's video on the 5% rule, and sourced figures for the two returns.
- Overview, index and suggestions updated: 60 sources, 3 videos queued.
"""
DONE.append(p)

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
