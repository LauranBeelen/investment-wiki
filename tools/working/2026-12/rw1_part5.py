"""Batch of 2026-12-17, part 5: Buffett's letters for 2016 and 2017, and the Buffett pages."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
B13 = "[[berkshire-letter-2013|Buffett letter 2013]]"
B16 = "[[berkshire-letter-2016|Buffett letter 2016]]"
B17 = "[[berkshire-letter-2017|Buffett letter 2017]]"
B17T = "[[berkshire-letter-2017\\|Buffett letter 2017]]"
B13T = "[[berkshire-letter-2013\\|Buffett letter 2013]]"

# ------------------------------------------------------------ index-funds
p = Page("concepts/index-funds.md")
p.line_after(
    "- **Buffett in writing.** For the investor who is not a professional:",
    f"""- **Buffett's ten-year bet.** He offered to bet $500,000 that no professional could choose at least five hedge funds that would match a low-cost S&P 500 index fund over ten years after fees. One manager took the bet, Ted Seides of Protégé Partners, and chose five funds-of-funds, whose names were never published ({B16}, p. 21). From 2008 to 2017 the index fund gained 125.8%, which is 8.5% a year. The five gained 21.7%, 42.3%, 87.7%, 2.8% and 27.0%; the fourth was wound up after nine years. All five were ahead in 2008, when the index fund fell 37.0%, and behind in each year after ({B17}, p. 11). He puts the hedge funds' fees at a little under 2% of assets a year plus 20% of profits, with the funds-of-funds charging on top, and estimates that "roughly 60%" of the gains of the first nine years went to the two layers of managers ({B16}, p. 22). His conclusion: "Both large and small investors should stick with low-cost index funds" ({B16}, p. 23). He allows exceptions, having identified early "only ten or so professionals" he expected to beat the index over long stretches ({B16}, p. 23). The limits: he is a party to the bet and its only reporter here, it is one decade, one index and five funds chosen by the other side, all with two layers of fees, and the 60% is his estimate with no working shown.""",
)
p.sub(
    "The only checkable evidence on either side is the Morningstar report that Crosshill names, which looks backward and covers US large-cap funds only. Neither side is settled from what the wiki holds.",
    "Until 17 December 2026 the only checkable evidence the wiki could name on either side was the Morningstar report that Crosshill cites, which is unread, looks backward and covers US large-cap funds only. The tier 2 sources read since then are set out under Evidence and in the next paragraph. They bear on the creators' claim. None of them tests Wood's.",
)
p.sub(
    "Buffett's letters add the view of an investor with a long record.",
    "Buffett's letters add the view of an investor with a long record and one measured case, his ten-year bet against five funds-of-funds.",
)
p.save()

# ------------------------------------------------------------ leverage
p = Page("concepts/leverage.md")
p.line_after(
    "- In an undated clip inside a creator's video: \"Anything can happen in markets\"",
    f"""- In writing, in the letter for 2017: Berkshire's own shares fell 59.1% in 1973 to 1975, 37.1% in October 1987, 48.9% from 1998 to 2000 and 50.7% in 2008 to 2009. He calls the table "the strongest argument I can muster against ever using borrowed money to own stocks" ({B17}, p. 9). His reasons: nobody can tell how far shares can fall in a short time, and a borrower's judgement suffers in a fall even when the loan itself is not under threat ({B17}, p. 9). This is the dated, written statement that the clip above lacks.""",
)
p.save()

# ------------------------------------------------------------ bonds
p = Page("concepts/bonds.md")
p.line_after(
    "**Long-run returns.** Across 16 countries from 1870 to 2015,",
    f"""
**One case, from Buffett's letter for 2017.** The two sides of his ten-year bet put their stakes into US Treasury bonds that pay no interest and were bought at a discount, to return 4.56% a year if held to the end ({B17}, p. 11). By November 2012 the price had risen so far that the five years left would return 0.88% a year. The two sides sold the bonds and bought Berkshire shares, and the winning charity received $2,222,279 instead of $1 million ({B17}, p. 12). The case shows the mechanism under "Price against face value": a bond that has risen has less left to give. He draws a wider claim from it. Over a day, a week or a year shares are far riskier than short-term US bonds, but as the horizon lengthens a diversified holding of US shares becomes "progressively less risky than bonds", provided the shares are bought at a sensible multiple of earnings relative to interest rates ({B17}, p. 12). It is one case, told by the winner, and the shares were his own company's. The long-run averages above point the same way and say nothing about one investor's horizon (this page's reading).""",
)
p.save()

# ------------------------------------------------------------ incentives
p = Page("concepts/investment-industry-incentives.md")
p.line_after(
    "- **Institutions follow the crowd as well.** Warren Buffett says pension funds",
    f"""- **Fees in layers, in Buffett's letter for 2016.** In his ten-year bet the hedge funds charged, by his estimate, a little under the usual 2% of assets a year plus 20% of profits, and the funds-of-funds that picked them charged on top. He estimates that "roughly 60%" of the gains over nine years went to the two layers of managers ({B16}, p. 22). He gives a reason advisers do not suggest the cheap alternative: for a consultant, telling clients year after year to keep adding to an S&P 500 index fund "would be career suicide", while fees flow for recommending small changes of manager ({B16}, p. 24). His estimate that wealthy investors and institutions wasted more than $100 billion in a decade looking for better advice is, in his words, "admittedly very rough" ({B16}, p. 24). He is a party to the bet. Nothing in the letters shows him being paid for recommending index funds (this page's reading). See [[index-funds]] and "Career risk" above.""",
)
p.save()

# ------------------------------------------------------------ value-investing gap
p = Page("concepts/value-investing.md")
p.replace_line(
    "- Berkshire's annual reports and shareholder letters, including the \"economic principles\" he points to (30:19) and the report with the Aesop passage (20:53).",
    "- The rest of Berkshire's shareholder letters and its annual reports, including the \"economic principles\" he points to (30:19) and the report with the Aesop passage (20:53). The letters for 2013, 2016 and 2017 are read.",
)
p.save()

# ------------------------------------------------------------ warren-buffett
p = Page("entities/warren-buffett.md")
p.before(
    "### How he is used in other sources\n",
    f"""### In his shareholder letters

Three of Berkshire's yearly letters are read, for 2013, 2016 and 2017 (tier 2). They are his own writing, dated, and published by the company.

- **On index funds.** For the investor who is not a professional he recommends a low-cost S&P 500 index fund, and gives the same instruction for what he leaves his wife ({B13}, p. 19). Three years later: "Both large and small investors should stick with low-cost index funds" ({B16}, p. 23). These are the primary source for what the creator videos attribute to him. See [[index-funds]].
- **The ten-year bet.** Against five funds-of-funds chosen by Ted Seides of Protégé Partners, an S&P 500 index fund gained 125.8% from 2008 to 2017 and the five between 2.8% and 87.7% ({B17}, p. 11).
- **On exceptions.** He says he has identified early "only ten or so professionals" whom he expected to beat the S&P over long stretches, and that "the great majority of managers who attempt to over-perform will fail" ({B16}, p. 23).
- **On borrowing.** Berkshire's own shares have fallen by 37% to 59% four times, which he calls his strongest argument against owning shares with borrowed money ({B17}, p. 9). See [[leverage]].
- **On shares against bonds.** Over long horizons he holds that US shares bought at a sensible price are less risky than bonds ({B17}, p. 12). See [[bonds]].
- **On his own method.** Two purchases outside the stock market, a farm and a share of a retail property, told as worked examples of buying on expected income ({B13}, pp. 16–17). See [[value-investing]].
- **Berkshire's record as he reports it** is on [[berkshire-hathaway]].

Each letter also promotes Berkshire, whose shares he owns. On index funds he argues against his own trade, which is this page's reading of why those passages carry weight.

""",
)
p.sub(
    "Neither gives a reference, and the lecture does not mention index funds. See [[index-funds]].",
    "Neither gives a reference, and the lecture does not mention index funds. His letters do; see \"In his shareholder letters\" above and [[index-funds]].",
)
p.replace_line(
    "- Berkshire's annual reports and his shareholder letters, which he names in the lecture",
    "- The rest of his shareholder letters and Berkshire's annual reports, which he names in the lecture as where his thinking is written down ([[buffett-lecture-investor-center|Buffett lecture]], 20:53, 30:19). Three letters are read: 2013, 2016 and 2017.",
)
p.replace_line(
    "- A primary source for what he has said about index funds, about market value against GDP,",
    "- A primary source for what he has said about market value against GDP, and for the 1998 and 1983 statements the Fin Tek host quotes. His words on index funds are now read in the letters.",
)
p.save()

# ------------------------------------------------------------ berkshire-hathaway
p = Page("entities/berkshire-hathaway.md")
p.before(
    "### Later figures, from tier 4 sources\n",
    f"""### From the shareholder letters

Figures Buffett reports in the letters for 2013 and 2017 (tier 2; the company reporting on itself).

| Claim | As of | Source |
|---|---|---|
| Book value per share grew from $19 to $134,973 in the 49 years since present management took over, 19.7% a year compounded | End of 2013 | {B13T}, p. 2 |
| Over the same years, 1965 to 2013, the S&P 500 with dividends included returned 9.8% a year compounded | End of 2013 | {B13T}, p. 1 |
| The share price fell 59.1% from March 1973 to January 1975, 37.1% in October 1987, 48.9% from June 1998 to March 2000 and 50.7% from September 2008 to March 2009 | Letter dated February 2018 | {B17T}, p. 9 |
| The stake of his ten-year bet was moved from Treasury bonds into 11,200 Berkshire B shares in 2012 | 2012 | {B17T}, p. 12 |

The 19.7% is the growth of book value, an accounting figure, and not the return on the share. The creator's figure of 20% a year for the share, in the next table, is a different measure and still has no source. Buffett says of his own yardstick that what counts is intrinsic value and that book value is a rough stand-in for it ({B13}, p. 2; the second half is this page's reading of that passage).

""",
)
p.replace_line(
    "- The long-run return of the stock against the S&P 500, to check the 20% a year figure.",
    "- The long-run return of the share, as opposed to book value, against the S&P 500, to check the 20% a year figure.",
)
p.replace_line(
    "- Book value and the price-to-book ratio.",
    "- Book value today and the price-to-book ratio. Book value per share at the end of 2013 is in the table above.",
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
