"""Second research wave of 2026-12-17, part 3: the survey of private investors, overview, suggestions, log."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
B = "[[barber-odean-behavior-of-individual-investors|Barber and Odean 2013]]"

# ------------------------------------------------------------ investor-behaviour
p = Page("concepts/investor-behaviour.md")
p.sub(
    "Most of the support for that claim is assertion. One academic study measures a neighbouring thing, what frequent trading cost households at one broker.",
    "Most of the support for that claim is assertion. Three academic sources measure neighbouring things: what frequent trading cost households at one broker, which shares investors sell, and, in a survey of the research, how private investors fare in several countries. For single shares the measured habit runs against the claim on the selling side: investors sell what has risen and keep what has fallen.",
)
p.sub(
    "After costs the average household trailed the portfolio it held at the start of each year, left untouched, by 0.194% a month ([[barber-odean-trading-is-hazardous-2000|Barber and Odean 2000]], p. 15).",
    "After costs the average household trailed the portfolio it held at the start of each year, left untouched, by 0.194% a month ([[barber-odean-trading-is-hazardous-2000|Barber and Odean 2000]], p. 15). That holds for this sample; other samples differ, and the conflict note under the survey below sets them side by side.",
)
p.before(
    "### Panic selling, as each creator describes it\n",
    f"""### What a survey of the research adds

The same two authors reviewed the research on private investors in a handbook chapter of 2013 ({B}). It is second-hand, covers single shares and not funds, counts every return before tax, and uses no sample later than 2009.

- **The verdict.** The average private investor in shares does worse than the market both before and after costs ({B}, p. 3). Individuals as a group "would be better off had they invested in a low-cost index fund" ({B}, p. 15).
- **Not only costs.** At a US discount broker from 1987 to 1993 the shares individuals bought trailed the shares they sold by 23 basis points a month over the following twelve months, before costs ({B}, p. 8). In Taiwan from 1995 to 1999 a portfolio that copied individuals' trades lost 75 basis points a month before costs. After commissions and the tax on sales, individuals as a group earned 3.8 percentage points less than the market, a loss equal to 2.2% of Taiwan's GDP ({B}, p. 9).
- **Selling winners, in other samples.** At a US broker from 1991 to 1996 a share up 18% to 22% since it was bought was sold at 1.77 times the rate of a share down by as much ({B}, pp. 21–22). In Taiwan from 1995 to 1999 individuals were nearly four times as likely to sell a winner as a loser ({B}, p. 24).
- **More trading than any need explains.** Yearly turnover was 250% for the most active fifth at the US broker, 300% in Taiwan and 500% in China, which the authors find hard to square with trading for any purpose but speculation ({B}, p. 15).
- **Few holdings.** Investors at the US broker held four stocks on average ({B}, p. 29). Why that matters is on [[asset-allocation]].

> [!warning] Conflict
> The household study above found that heavy and light traders earned the same before costs, so that costs and not the choice of shares made the difference ([[barber-odean-trading-is-hazardous-2000|Barber and Odean 2000]], pp. 21–22). The survey reports other samples, in the United States and in Taiwan, in which the shares individuals chose lost before costs as well ({B}, pp. 8–9), and it calls costs one component of the shortfall ({B}, p. 15). The statements are about different samples and both stand. For the general claim the survey is the stronger source, because it draws on several studies and countries: costs explain part of what private investors lose, and in some samples their choices explain part too.

""",
)
p.sub(
    "Before costs heavy and light traders earned the same; costs made the difference. One country, one period, tax not counted |",
    "Before costs heavy and light traders earned the same; costs made the difference. One country, one period, tax not counted. In other samples, in the US and in Taiwan, individuals' choices lost before costs as well (a survey, tier 2) |\n| Private investors in shares as a group trail the market | A survey of the research (tier 2): studies from the United States, Taiwan and Finland among others. Before tax, single shares only, no sample after 2009 |",
)
p.replace_line(
    "- The same measurement for another country, another period and today's commissions, and with tax counted.",
    "- The studies the survey names, read directly, for other countries and periods; the same measurement at today's commissions; and any of it with tax counted.",
)
p.save()

# ------------------------------------------------------------ index-funds
p = Page("concepts/index-funds.md")
p.line_after(
    "- **Households that pick their own shares.**",
    f"""- **The same question across several countries.** The authors' later survey of the research concludes that the average private investor in shares trails the market before and after costs, and that individuals as a group "would be better off had they invested in a low-cost index fund" ({B}, pp. 3 and 15). The studies behind it include Taiwan and Finland as well as the United States ({B}, pp. 8–9).""",
)
p.sub(
    "None of them confirms the creators' percentages, and the data are American.",
    "None of them confirms the creators' percentages, and the data are American apart from the survey's studies of private investors in Taiwan and Finland.",
)
p.save()

# ------------------------------------------------------------ day-trading
p = Page("concepts/day-trading.md")
p.line_after(
    "- **Limits.** Taiwan only, ending in 2006.",
    f"- **No second market yet.** The authors' survey of the research on private investors repeats the Taiwan findings and holds nothing on day traders in the United States ({B}, pp. 4 and 13; the absence is the source page's finding from the whole text). What it reports on private investors in general is on [[investor-behaviour]].",
)
p.save()

# ------------------------------------------------------------ overview
p = Page("overview.md")
p.sub(
    "The wiki rests on 70 sources: one chairman's letter, three of Warren Buffett's letters to Berkshire Hathaway's shareholders, one journal article, four research papers of which three are working drafts, one survey of research by the Nobel committee, 31 YouTube videos,",
    "The wiki rests on 77 sources: one chairman's letter, three of Warren Buffett's letters to Berkshire Hathaway's shareholders and the owner's manual he wrote for them, one journal article, six research papers of which three are working drafts, two background papers by the Nobel committee, three Nobel lectures, 31 YouTube videos,",
)
p.sub(
    "| 2, rigorous secondary | 10 | A Warren Buffett lecture, for his own words only, and three of his shareholder letters.",
    "| 2, rigorous secondary | 17 | A Warren Buffett lecture, for his own words only, three of his shareholder letters and Berkshire's owner's manual. A survey of the research on private investors and a study of which shares they sell. The prize lectures of Fama, Shiller and Markowitz. The Academy's background text on option pricing.",
)
p.sub(
    "The research is American or Taiwanese for the most part, three of the papers are working drafts, and no study of funds sold in Europe has been read.",
    "The research is American or Taiwanese for the most part, three of the papers are working drafts, and no study of funds sold in Europe has been read.\n\nA second batch on the same day added what research says about how private investors behave, both sides of the academic dispute over bubbles, the reasoning behind diversification, and a first source on options.",
)
p.sub(
    "See [[market-efficiency-and-return-predictability]], [[long-run-asset-returns]], and the sections they feed on [[index-funds]], [[investor-behaviour]], [[day-trading]] and [[housing-as-an-investment]].",
    "See [[market-efficiency-and-return-predictability]], [[long-run-asset-returns]], and the sections they feed on [[index-funds]], [[investor-behaviour]], [[day-trading]] and [[housing-as-an-investment]]. From the second batch: a survey of research on private investors and a study showing that they sell winners sooner than losers ([[investor-behaviour]]); the prize lectures of Fama and Shiller, who disagree on bubbles and agree that active funds trail ([[market-bubbles]]); Markowitz on why to diversify ([[asset-allocation]]); what an option is and what decides its value ([[options]]); and Berkshire's owner's manual ([[value-investing]], [[intrinsic-value]]).",
)
p.line_after(
    "- **Is the US market dangerously expensive?**",
    "- **Do bubbles exist at all?** Shiller defines them and shows the US market swinging far more than later dividends justify. Fama says the word has no content and that nobody has shown falls to be predictable. Neither claims that the date of a fall can be forecast. See [[market-bubbles]].",
)
p.sub(
    "Ten tier 2 sources, eight of them American or Taiwanese.",
    "Seventeen tier 2 sources, most of them American.",
)
p.replace_line(
    "- **Options and derivatives.** In scope and empty,",
    "- **Options and derivatives.** One source on what an option is and how it is valued ([[options]]), and a short page on [[volatility-funds]]. Nothing on outcomes, costs or contract terms, and one condition of Swiss tax practice.",
)
p.save()

# ------------------------------------------------------------ suggestions
p = Page("analyses/source-suggestions-2026-12.md")
p.line_after(
    "| [[nobel-2013-understanding-asset-prices]] | The Nobel Prize's own site |",
    """| [[barber-odean-behavior-of-individual-investors]], [[odean-reluctant-to-realize-losses-1998]] | The authors' copies on a Berkeley faculty page | Read in the second batch, tier 2 | [[investor-behaviour]], [[index-funds]], [[order-types]] |
| [[fama-nobel-lecture-2013]], [[shiller-nobel-lecture-2013]], [[markowitz-nobel-lecture-1990]] | The Nobel Prize's own site | Read in the second batch, tier 2 | [[market-bubbles]], [[market-efficiency-and-return-predictability]], [[asset-allocation]] |
| [[nobel-1997-derivatives-background]] | The Nobel Prize's own site | Read in the second batch, tier 2 | [[options]] |
| [[berkshire-owners-manual]] | Berkshire Hathaway's own site | Read in the second batch, tier 2 | [[value-investing]], [[intrinsic-value]] |
| Shiller, "Irrational Exuberance" (book), or Campbell and Shiller's paper of 1988 | A book for the Drive folder; no open copy from the author or publisher looked for yet | Not read | [[s-and-p-500-pe-ratio]], [[market-bubbles]]: the cyclically adjusted price-earnings ratio, which his prize lecture does not mention |
| Fama and French, "Luck versus Skill in the Cross-Section of Mutual Fund Returns", Journal of Finance, 2010 | Not looked for yet | Not read | [[index-funds]]: the size of the shortfall, which neither the survey nor Fama's lecture gives |
| A source on what buyers and sellers of options have earned, and a broker's or exchange's description of contract terms | Not looked for yet | Not read | [[options]] |""",
)
p.save()

# ------------------------------------------------------------ log
p = Page("log.md")
p.text = p.text.rstrip("\n") + f"""

## [2026-12-17] ingest | Second research batch: private investors, the Fama and Shiller lectures, portfolio theory, options, the owner's manual

- Read as a batch under the same direction as the first. No takeaways note was sent before filing; the owner is told. Committed in two steps, a checkpoint and this entry, because the owner asked during the work that nothing collected stay unpushed.
- Tier 2, seven sources: [[barber-odean-behavior-of-individual-investors]], [[odean-reluctant-to-realize-losses-1998]], [[fama-nobel-lecture-2013]], [[shiller-nobel-lecture-2013]], [[markowitz-nobel-lecture-1990]], [[nobel-1997-derivatives-background]], [[berkshire-owners-manual]]. Six are PDFs kept in the Drive folder with their ids on the source pages; the seventh is a web page captured with numbered paragraphs.
- How: seven readers in parallel wrote the source pages. Topic pages were written afterwards from their reports, with each quotation checked against the capture.
- New concept page: [[options]], the wiki's first on a subject that was in scope and empty. It rests on one source of 1997 and says so.
- Changed: [[investor-behaviour]] (selling winners and keeping losers; what the survey adds), [[market-bubbles]] and [[market-efficiency-and-return-predictability]] (the two laureates set against each other), [[asset-allocation]] (why diversify at all), [[index-funds]], [[day-trading]], [[housing-as-an-investment]], [[value-investing]], [[intrinsic-value]], [[leverage]], [[volatility-funds]], [[order-types]], [[position-sizing]], [[s-and-p-500-pe-ratio]], [[warren-buffett]], [[berkshire-hathaway]], [[source-suggestions-2026-12]].
- Conflicts marked: on [[market-bubbles]], Shiller against Fama on whether bubbles exist, with neither rated the stronger; on [[investor-behaviour]], the household study's finding that costs alone made the difference against the survey's other samples in which the choice of shares lost as well.
- What the sources did not contain, against expectation: Fama's lecture gives no fund results and no sizes for any pattern; Shiller's lecture never mentions the cyclically adjusted price-earnings ratio; the owner's manual never uses the word dividend. Each is listed as a gap.
- Judgment calls. The two lectures are rated tier 2 as each laureate's account of his own research, with their ties recorded: Fama's to a fund company, Shiller's to firms built on his indices. The owner's manual is rated tier 2, like the letters, as the company describing itself. Statements on the options page about Swiss tax and the planned broker come from sources already in the wiki.
- Overview and index updated: 77 sources, tier 2 at 17, 3 videos still queued. `tools/source_stats.py` gives the same counts.
"""
DONE.append(p)

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
