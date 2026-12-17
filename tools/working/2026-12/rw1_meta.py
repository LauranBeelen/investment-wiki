"""Batch of 2026-12-17: index, overview and log."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"

# ------------------------------------------------------------ index
p = Page("index.md")
p.line_after(
    "- [[buffett-lecture-investor-center]]:",
    """- [[sharpe-arithmetic-of-active-management-1991]]: William Sharpe's short article of 1991: before costs the average actively managed dollar earns the market return, after costs less. Logic, no data.
- [[barber-odean-trading-is-hazardous-2000]]: Barber and Odean's study of 66,465 households at a US discount broker, 1991 to 1996. The more they traded, the less they kept.
- [[barber-lee-liu-odean-day-trading-skill]]: Working draft on every day trader in Taiwan, 1992 to 2006: most lose after costs, fewer than 1% stay profitable.
- [[barber-lee-liu-odean-day-traders-learn]]: Working draft on the same data, dated 2017: day traders who lose go on trading. Visibly unfinished.
- [[jorda-rate-of-return-on-everything-2017]]: Working paper with yearly returns on shares, housing, bonds and bills for 16 countries, 1870 to 2015, Switzerland included.
- [[nobel-2013-understanding-asset-prices]]: The Nobel committee's survey of the research on whether asset prices can be predicted, written for the 2013 prize to Fama, Hansen and Shiller.
- [[berkshire-letter-2013]]: Buffett's letter for 2013: two purchases as worked examples, and his advice to buy a low-cost S&P 500 index fund.
- [[berkshire-letter-2016]]: Buffett's letter for 2016: the ten-year bet of an index fund against five funds-of-funds after nine years, and what the fees took.
- [[berkshire-letter-2017]]: Buffett's letter for 2017: the bet's final result, shares against bonds over long horizons, and four falls in Berkshire's own shares.""",
)
p.line_after(
    "- [[yang-renting-vs-buying]]:",
    "- [[felix-renting-vs-buying-5-percent-rule]]: Ben Felix's rent-or-buy rule, 5% of a home's price a year, 2019. Canadian, names its return source; like Yang's rule it leaves out the rise in value of the part bought with the loan.",
)
p.line_after(
    "- [[compounding]]:",
    "- [[long-run-asset-returns]]: What shares, housing, bonds and bills returned in 16 countries from 1870 to 2015, with the Swiss figures, set beside the return figures the creators use.",
)
p.line_after(
    "- [[time-in-the-market]]:",
    "- [[market-efficiency-and-return-predictability]]: What research finds about predicting prices: little at short horizons after costs, more at long ones, and the value, size and momentum patterns.",
)
p.replace_line(
    "- [[index-funds]]:",
    "- [[index-funds]]: What they are, costs, active against passive with the arithmetic, the fund studies and Buffett's ten-year bet, market-cap against equal weight, funds named by source.",
)
p.replace_line(
    "- [[housing-as-an-investment]]:",
    "- [[housing-as-an-investment]]: Rent against buy with two rules of thumb worked through, property against shares with long-run data for 16 countries, price to income.",
)
p.replace_line(
    "- [[investor-behaviour]]:",
    "- [[investor-behaviour]]: Temperament, panic selling, extrapolation, what trading cost households at one broker, the gap between fund and investor returns.",
)
p.replace_line(
    "- [[day-trading]]:",
    "- [[day-trading]]: The shortest time frame. What practitioners and sellers say, and what two studies of every day trader in Taiwan measured.",
)
p.replace_line(
    "- [[warren-buffett]]:",
    "- [[warren-buffett]]: What he says in the lecture and in three shareholder letters, and how other videos use his name.",
)
p.replace_line(
    "- [[berkshire-hathaway]]:",
    "- [[berkshire-hathaway]]: Facts Buffett states in the lecture and in his letters, and later unverified figures.",
)
p.replace_line(
    "- [[source-suggestions-2026-12]]:",
    "- [[source-suggestions-2026-12]]: Where the wiki stands, the channel shortlists, the first research wave of 17 December 2026, and what to read next.",
)
p.save()

# ------------------------------------------------------------ overview
p = Page("overview.md")
p.sub(
    "The wiki rests on 60 sources: one chairman's letter, 30 YouTube videos, six blog articles,",
    "The wiki rests on 70 sources: one chairman's letter, three of Warren Buffett's letters to Berkshire Hathaway's shareholders, one journal article, four research papers of which three are working drafts, one survey of research by the Nobel committee, 31 YouTube videos, six blog articles,",
)
p.sub(
    "| 2, rigorous secondary | 1 | A Warren Buffett lecture, for his own words only |",
    "| 2, rigorous secondary | 10 | A Warren Buffett lecture, for his own words only, and three of his shareholder letters. William Sharpe's article on the arithmetic of active management. A published study of households at a US broker and two working drafts on day traders in Taiwan. A central bank working paper with returns for 16 countries from 1870 to 2015. The Nobel committee's survey of the research on asset prices. All but the lecture were read on 17 December 2026 |",
)
p.sub(
    "| 4, unverified or promotional | 25 |",
    "| 4, unverified or promotional | 26 |",
)
p.sub(
    "Most of what the wiki says about investing is therefore a record of what popular creators tell beginners, with their conflicts of interest noted, and not yet established fact. The creator videos repeat one another, so their agreement is not independent confirmation. How to read them is on [[finance-video-red-flags]].",
    "Most pages are still a record of what popular creators and practitioners say, with their conflicts of interest noted. The creator videos repeat one another, so their agreement is not independent confirmation. How to read them is on [[finance-video-red-flags]].\n\nSince 17 December 2026 four of the central questions have tier 2 sources beside the creators: index funds against active management, what trading costs households and day traders, what shares, housing and bonds returned over the long run, and whether prices can be predicted. On the first two the research supports the direction of the creators' advice and none of their percentages. The research is American or Taiwanese for the most part, three of the papers are working drafts, and no study of funds sold in Europe has been read.",
)
p.sub(
    "**Staying invested and behaviour.** The \"missing the best days\" figures",
    "**Research and long-run data.** What the tier 2 sources add: the arithmetic by which active investors as a group trail the market after costs; a survey of decades of research on predicting prices; one study in which the households that traded most kept least; two studies in which day traders as a group lost after costs in every year; and returns on shares, housing, bonds and bills for 16 countries since 1870, Switzerland among them. See [[market-efficiency-and-return-predictability]], [[long-run-asset-returns]], and the sections they feed on [[index-funds]], [[investor-behaviour]], [[day-trading]] and [[housing-as-an-investment]].\n\n**Staying invested and behaviour.** The \"missing the best days\" figures",
)
p.sub(
    "**Value investing.** Buffett's method in his own words: value a business by the cash it will pay, stay inside what you understand, make few decisions.",
    "**Value investing.** Buffett's method in his own words, from a lecture and three shareholder letters: value a business by the cash it will pay, stay inside what you understand, make few decisions. In the letters he also tells investors who are not professionals to buy a low-cost index fund.",
)
p.replace_line(
    "- **Does price history tell you anything?**",
    "- **Does price history tell you anything?** Chart traders build on it; Buffett leaves it out. The Nobel committee's survey says short-term returns are close to unpredictable once costs are counted, and that some patterns across shares, momentum among them, are documented. See [[technical-analysis]] and [[market-efficiency-and-return-predictability]].",
)
p.replace_line(
    "- **Property or shares?**",
    "- **Property or shares?** One creator says they returned about the same, another that her property did far worse. A working paper with data for 16 countries finds about the same return from 1870 to 2015 once rent is counted, with housing the steadier as a national total, and shares ahead in every country since 1980. In Switzerland shares were ahead over the whole record. Two creators give rent-or-buy rules, 5% and 8.71% of the price a year; by this wiki's arithmetic both overstate the cost of owning. See [[housing-as-an-investment]] and [[long-run-asset-returns]].",
)
p.replace_line(
    "- **Why do day traders lose?**",
    "- **Why do day traders lose?** Two sellers of trading courses say for want of a strategy. One of them later adds want of discipline, and in his book says day trading is very hard. A chart trader says day trading is the hardest kind in itself. A regulator alleges that one of those sellers' customers mostly lost even in practice trading. Two studies of every day trader in Taiwan from 1992 to 2006 measure the outcome and not the reason: 87% of the more active ones lost in a year after costs, and fewer than 1% stayed profitable from one year to the next. See [[day-trading]].",
)
p.replace_line(
    "- **Passive or active?**",
    "- **Passive or active?** Most sources favour index funds; Wood says passive work will be replaced. Sharpe's arithmetic, a survey of fund studies, one study of households and Buffett's letters with his ten-year bet support the creators' direction. None of them tests Wood's claim about particular stocks. See [[index-funds]].",
)
p.replace_line(
    "- **Evidence.** Two primary records:",
    "- **Evidence.** Better than before 17 December 2026 and still thin. Ten tier 2 sources, eight of them American or Taiwanese. No market data of the wiki's own, no books, no study of funds sold in Europe, no second long-run dataset. On the older pages most numbers are still quoted from memory by a speaker with something to sell. Three sites refused the download of sources that were wanted; they are listed on [[source-suggestions-2026-12]].",
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
