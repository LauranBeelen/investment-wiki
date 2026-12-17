"""Batch of 2026-12-17, part 2: Barber and Odean 2000, Buffett's 2013 letter, the Nobel committee's survey."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
SH = "[[sharpe-arithmetic-of-active-management-1991|Sharpe 1991]]"
B = "[[barber-odean-trading-is-hazardous-2000|Barber and Odean 2000]]"
L = "[[berkshire-letter-2013|Buffett letter 2013]]"
N = "[[nobel-2013-understanding-asset-prices|Nobel committee 2013]]"
ME = "[[market-efficiency-and-return-predictability]]"

# ------------------------------------------------------------ index-funds
p = Page("concepts/index-funds.md")
p.line_after(
    "- Crosshill says Jack Bogle launched the first index fund in 1976",
    "\n> [!warning] Conflict\n"
    f"> Crosshill dates the first index fund to Jack Bogle in 1976. A survey by the committee for the economics prize says the first index fund was started by Wells Fargo in 1971 and that Vanguard's first index fund for retail investors came in 1975 ({N}, p. 45). The survey is the stronger source, tier 2 against tier 4. The two may be counting different things, a fund for institutions and a fund open to the public (this page's reading). Neither source says so.\n",
)
p.sub(
    "No source quotes a broker fee, a spread or a currency conversion charge.",
    f"No creator quotes a broker fee, a spread or a currency conversion charge. One study measures the first two, for shares and not for funds: at a US discount broker from 1991 to 1996 the average trade over $1,000 cost 1.58% in commission to buy and 1.45% to sell, plus a spread of 0.31% and 0.69%, about 4% for the round trip ({B}, p. 8). Those are the commissions of that time and place.",
)
p.sub(
    "The wiki's one first-hand Buffett source does not mention index funds",
    "Buffett's letter to shareholders for 2013 now supplies the words, under \"Active against passive\" below. The lecture in the wiki does not mention index funds",
)
p.line_after(
    "- **Why comparisons of funds with an index mislead.**",
    f"- **Fund studies.** Studies of mutual funds since 1968 generally find no positive risk-adjusted return after fees. In a study of 2010 by Fama and French, active funds taken together were close to the market portfolio, so that their investors as a group got less than the market after costs ({N}, p. 45). The survey gives no percentage. See {ME}.\n"
    f"- **Households that pick their own shares.** 66,465 households at one US discount broker earned 18.7% a year before trading costs and 16.4% after, from February 1991 to January 1997. The market index returned 17.9% and Vanguard's S&P 500 index fund 17.8% ({B}, pp. 14, 23). The fifth of households that traded most earned 11.4% a year after costs and the fifth that traded least 18.5% ({B}, pp. 21–22). See [[investor-behaviour]].\n"
    f"- **Buffett in writing.** For the investor who is not a professional: \"A low-cost S&P 500 index fund will achieve this goal\" ({L}, p. 19). His instruction to the trustee of what he leaves his wife: \"Put 10% of the cash in short-term government bonds and 90% in a very low-cost S&P 500 index fund. (I suggest Vanguard's.)\" ({L}, p. 19). The costs of advice and trading \"can be huge and, for investors in aggregate, devoid of benefit\" ({L}, p. 19). He gives reasoning and no data on funds, and everything he names is American: the index, the fund company and the bonds. Dated February 2014.",
)
p.sub(
    "The performance claim, that index funds beat most active managers, rests in the wiki on one unread report and one unsourced \"2%\".",
    "The performance claim, that index funds beat most active managers, rested until 17 December 2026 on one unread report and one unsourced \"2%\". It now has tier 2 support of three different kinds: Sharpe's arithmetic for the average active dollar, a survey's summary of decades of fund studies, and one study of households at a US broker. Buffett's letters add the view of an investor with a long record. These agree with the creators on direction, so the creators' advice is both widely held and supported. None of them confirms the creators' percentages, and the data are American.",
)
p.line_after(
    "- The Morningstar Active/Passive Barometer itself",
    "- The fund studies the survey names, above all Fama and French's of 2010, for the size of the shortfall, and a study of funds sold in Europe.\n"
    "- The published reply to Sharpe's arithmetic, which starts from the trading that passive investors must do. It is listed on [[source-suggestions-2026-12]].",
)
p.line_after(
    "- [[stock-return-skew]]: the argument for owning every stock.",
    f"- {ME}: what the research says about beating the market.",
)
p.save()

# ------------------------------------------------------------ investor-behaviour
p = Page("concepts/investor-behaviour.md")
p.sub(
    "Most of the support for that claim is assertion.",
    "Most of the support for that claim is assertion. One academic study measures a neighbouring thing, what frequent trading cost households at one broker.",
)
p.before(
    "### Panic selling, as each creator describes it\n",
    f"""### What trading cost households at one broker

The wiki's first measured figures on this page, from a study of 66,465 households with accounts at one large US discount broker, February 1991 to January 1997 ({B}):

- **The average household.** It earned 18.7% a year before trading costs and 16.4% after, against 17.9% for the market index ({B}, p. 14).
- **By how much they traded.** Before costs the five groups, sorted by turnover, all earned between 18.5% and 18.7% a year. After costs the fifth that traded most, turning over 21.49% of the portfolio a month, earned 11.4%, and the fifth that traded least, 0.19% a month, earned 18.5% ({B}, pp. 21–22).
- **What was picked was not the problem.** The shortfall came from the cost and the frequency of trading. After costs the average household trailed the portfolio it held at the start of each year, left untouched, by 0.194% a month ({B}, p. 15).
- **How much they traded.** The average household turned over more than 75% of its shares a year ({B}, p. 9).
- **How many beat the index.** After costs 43.4% of 62,439 households did, against 49.3% before costs, from 1991 to 1996 ({B}, p. 19).
- **The authors' explanation.** Overconfidence, which they say explains it "at least partly": "People are overconfident, and overconfidence leads to too much trading." ({B}, p. 28). It is inferred from the trading and not measured.

Three limits. It is one broker in one country in a market that rose about 18% a year, so the heavy traders trailed and still gained. Commissions were those of the early 1990s. Tax is not counted. The study says nothing on selling in a panic.

""",
)
p.sub(
    "The size of any effect is not established by anything in the wiki.",
    f"For buying high and selling in a fall, the size of any effect is not established by anything in the wiki. For trading too much there is one measurement, at one US broker from 1991 to 1996: 2.3 points a year between the average household's return before and after trading costs ({B}, p. 14; this page's arithmetic).",
)
p.line_after(
    "| Share prices can go nowhere for decades while the economy grows |",
    f"| Households that trade more keep less | One study of 66,465 US households at one broker, 1991 to 1996 (tier 2). Before costs heavy and light traders earned the same; costs made the difference. One country, one period, tax not counted |",
)
p.line_after(
    "- Academic work on extrapolation, momentum and career risk.",
    "- The same measurement for another country, another period and today's commissions, and with tax counted.",
)
p.save()

# ------------------------------------------------------------ value-investing
p = Page("concepts/value-investing.md")
p.before(
    "## Evidence\n",
    f"""### In writing: two purchases, from the letter for 2013

Buffett's letter to Berkshire's shareholders for 2013, dated February 2014, sets out the same method on paper ({L}):

- **Two purchases.** A 400-acre farm in Nebraska in 1986 for $280,000, and a share of a retail property in New York in 1993. He bought each after a bust, at an estimated yield of about 10% on the price, and says the earnings of both had tripled by 2014 ({L}, pp. 16–17).
- **Look at what the asset earns.** "If you instead focus on the prospective price change of a contemplated purchase, you are speculating" ({L}, p. 17).
- **Forecasts.** "Forming macro opinions or listening to the macro or market predictions of others is a waste of time" ({L}, p. 17).
- **Daily prices.** A farm has no daily quotation and shares do. For owners who react to the quotations, "liquidity is transformed from the unqualified benefit it should be to a curse" ({L}, p. 18).
- **When he buys.** He and Munger buy only where they can estimate earnings five or more years ahead, and the price is reasonable against "the bottom boundary of our estimate". He says they usually cannot make the estimate ({L}, p. 18).
- **For everyone else** he recommends an index fund. See [[index-funds]].
- **Where he learned it.** From Graham's book The Intelligent Investor, chiefly its chapters 8 and 20 ({L}, p. 19). The book is not in the wiki.

Both purchases are successes he chose to tell, and in both he had a partner or a relative who ran the asset.

""",
)
p.sub(
    "See [[berkshire-hathaway]].\n\n### What lower-tier sources add or repeat",
    f"See [[berkshire-hathaway]].\n\nBerkshire's own letter gives a different measure. Book value per share compounded at 19.7% a year from 1965 to 2013, against 9.8% for the S&P 500 with dividends; Berkshire's figure is after tax and the index's before ({L}, p. 1). That is book value and not the share price, it is the company's own yardstick, and the letter is not audited. Berkshire trailed the index in ten of those 49 years, four of them between 2009 and 2013 ({L}, pp. 1–2).\n\n"
    f"On cheap shares in general, a survey of the research reports that shares with a low price against book value have had higher average returns, in US data and elsewhere, and names the studies. It gives no size and leaves open whether the extra return is pay for risk ({N}, pp. 40–42). See {ME}.\n\n### What lower-tier sources add or repeat",
)
p.replace_line(
    "- Returns: Berkshire's audited record, and studies of value strategies against an index.",
    "- Returns: Berkshire's audited accounts, and the studies of value strategies themselves. A beginner trading course asserts that stocks with a low price-to-book ratio are \"proven\" to outperform the market and names no study ([[rayner-stock-trading-course|Teo course 2019]], 39:12). "
    f"A survey of the research supports the direction, names the studies, gives no size and does not call it proven ({N}, pp. 40–42). The studies are not read.",
)
p.replace_line("- Buffett's statements on index funds, from a primary source.", None)
p.save()

# ------------------------------------------------------------ intrinsic-value
p = Page("concepts/intrinsic-value.md")
p.line_after(
    "- **It needs knowledge nobody has.**",
    f"- **He says so in writing.** In his letter for 2013 he calls it \"a subjective figure\" that cannot be stated precisely for Berkshire \"nor, in fact, for any other stock\", and reports book value per share as a rough stand-in ({L}, pp. 2 and 6).",
)
p.line_after(
    "- Where the cash cannot be estimated, he does not buy",
    f"- The same test in the letter for 2013: he and Munger buy only where they can estimate earnings five or more years ahead and the price is reasonable against \"the bottom boundary of our estimate\" ({L}, p. 18).",
)
p.save()

# ------------------------------------------------------------ margin-of-safety
p = Page("concepts/margin-of-safety.md")
p.line_after(
    "- **Nothing else.** No other ingested source defines the term",
    f"- **The letter for 2013 does not use the phrase either.** It says he learned most of what he thinks about investing from Graham's book The Intelligent Investor, chiefly chapters 8 and 20, and does not say what they contain ({L}, p. 19). The nearest thing in the letter is his test of price: reasonable against \"the bottom boundary of our estimate\" of future earnings ({L}, p. 18).",
)
p.save()

# ------------------------------------------------------------ technical-analysis
p = Page("concepts/technical-analysis.md")
p.replace_line(
    "- **No costs.** No source mentions spreads, commissions or taxes on frequent trading.",
    f"- **No costs.** No chart source mentions spreads, commissions or taxes on frequent trading. Two academic sources do. A survey of the research finds short-term returns slightly predictable, but \"hardly any unexploited trading profits remain\" once costs are counted ({N}, p. 16). At one US broker from 1991 to 1996 a round trip in shares cost about 4% in commission and spread ({B}, p. 8).",
)
p.before(
    "## Criticisms and limits\n",
    f"**What the research says about price history.** A survey by the committee for the 2013 economics prize separates horizons. Over days and weeks returns are close to unpredictable, and an early test of trading rules found nothing that survived costs ({N}, pp. 13, 16). Over 3 to 12 months, shares that have risen most go on to do better over the following year ({N}, p. 43). So past prices are not empty of information, which qualifies the flat dismissals above, but the survey tests no moving average, chart pattern or candle shape. See {ME}.\n\n",
)
p.line_after(
    "- Tests of chart rules on data, with costs:",
    "- The momentum studies the survey names, first of all Jegadeesh and Titman 1993, for sizes, costs and what happened after publication.",
)
p.save()

# ------------------------------------------------------------ trend-following
p = Page("concepts/trend-following-and-breakouts.md")
p.before(
    "## Criticisms and limits\n",
    f"**An academic relative.** A survey of the research reports that winners of the past 3 to 12 months outperform over the following year, a pattern the standard three-factor model does not capture, while single shares tend to reverse from one day to the next ({N}, pp. 16, 43). Both can hold at once because the horizons differ. The survey tests no breakout rule and no 200-day rule, and gives no size or cost. See {ME}.\n\n",
)
p.save()

# ------------------------------------------------------------ time-in-the-market
p = Page("concepts/time-in-the-market.md")
p.before(
    "## Criticisms and limits\n",
    f"**Can anything be predicted?** A survey of the research draws a line the creators do not. Over short horizons returns are close to unpredictable. Over several years they are partly predictable from valuation: when prices are high against dividends, later returns have tended to be lower ({N}, pp. 16, 20). That supports the statement that nobody can time the next month, and qualifies the wider one that nothing can be known. The survey gives no rule for acting on it. See {ME}.\n\n",
)
p.save()

# ------------------------------------------------------------ market-bubbles
p = Page("concepts/market-bubbles.md")
p.before(
    "## Criticisms and limits\n",
    f"**Why a bubble can last.** A survey of the research gives the academic account. Share prices have varied far more than later dividends can justify, in Shiller's study of the S&P index from 1871 to 1979 ({N}, pp. 18–19). Those who bet against a mispricing lose capital when it widens and can be forced out before it closes, and some ride it: hedge funds held technology shares in the late 1990s ({N}, pp. 34–37). The other reading of high prices, which the survey keeps open, is that investors at times accept lower returns ({N}, p. 31). See {ME}.\n\n",
)
p.save()

# ------------------------------------------------------------ stock-return-skew
p = Page("concepts/stock-return-skew.md")
p.replace_line(
    "- A first-hand source for Buffett's advice on index funds.",
    "- The study behind the claim that a few stocks make most of the gain. A candidate is listed on [[source-suggestions-2026-12]]. Buffett's advice on index funds is now sourced, on [[index-funds]].",
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
