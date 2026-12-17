"""Batch of 2026-12-17, part 4: the long-run returns paper on housing, diversification and bonds."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
J = "[[jorda-rate-of-return-on-everything-2017|Jordà et al. 2017]]"
JT = "[[jorda-rate-of-return-on-everything-2017\\|Jordà et al. 2017]]"
LR = "[[long-run-asset-returns]]"

# ------------------------------------------------------------ housing
p = Page("concepts/housing-as-an-investment.md")
p.sub(
    "are six creator videos (tier 4) and two tier 3 sources, the BlackRock chairman's letter and an interview clip with Jeremy Grantham. All of their figures are for the UK or the US.",
    "are six creator videos (tier 4), two tier 3 sources, the BlackRock chairman's letter and an interview clip with Jeremy Grantham, and one working paper with yearly data for 16 countries from 1870 to 2015, Switzerland among them (tier 2). The creators' and the tier 3 figures are for the UK, the US or Canada.",
)
p.after(
    "### Property against shares\n\n",
    f"""**Long-run data.** One working paper measures the return on a whole country's housing, the rise in prices plus rent after upkeep, against shares, for 16 countries ({J}). All figures are a year, after inflation, simple averages, before tax, without a mortgage:

| | Shares | Housing | Period | Locator |
|---|---|---|---|---|
| 16 countries pooled | 6.89% | 7.05% | 1870 to 2015 | {JT}, p. 15 |
| The same, compound | 4.64% | 6.61% | 1870 to 2015 | {JT}, p. 15 |
| 16 countries, average | 10.68% | 6.42% | After 1980 | {JT}, p. 24 |
| United States | 8.39% | 6.03% | From 1891 | {JT}, pp. 8, 24 |
| United States | 9.09% | 5.66% | After 1980 | {JT}, p. 24 |
| Switzerland | 6.71% | 5.63% | From 1902 | {JT}, pp. 8, 24 |
| Switzerland | 10.06% | 6.19% | After 1980 | {JT}, p. 24 |

- **About level over a century and a half, with housing the steadier.** The yearly swings of housing were less than half those of shares, standard deviations of 9.98 against 21.94, which is why its compound return is higher ({J}, p. 15).
- **Shares ahead since 1980,** in every one of the 16 countries ({J}, p. 24; counted from that table).
- **More than half of the housing return is rent.** Before inflation, US house prices rose 3.54% a year and rent added 5.33%; in Switzerland 3.85% and 4.64% ({J}, p. 27). A comparison of prices alone leaves out the larger half.
- **It is not one owner's return.** The figures are for the national stock of housing. In the United States the swings of housing in a single postcode area are about twice those of the national figure, which the authors say "would about equalize risk-adjusted returns to equity and housing if investors owned one undiversified house" ({J}, p. 41).
- **Costs and tax are not taken off.** Buying and selling cost about 7.7% of a property's value for the round trip, on average in 13 of the countries in 2012. The authors put that at about 0.77 points a year over a ten-year holding and tax at less than a point ({J}, pp. 39–40).
- **The weak point** is the rental yield: one recent figure per country, carried back with price and rent indices. Changing it moves the pooled housing return between 6.26% and 7.89% ({J}, p. 35).

What the creators and commentators say:

""",
)
p.sub(
    "They are tier 4 and unsourced, and a price series leaves out the rent a home saves or earns, so they do not measure the return on property either.",
    "They are tier 4 and unsourced, and a price series leaves out the rent a home saves or earns, so they do not measure the return on property either.\n>\n"
    f"> The working paper by Jordà and others is tier 2 and the strongest source here. It shows that both creators can be right about their own period and neither about property in general. With rent counted, a country's housing and its shares returned about the same over 1870 to 2015, which is Crosshill's tie; his \"7 to 11%\" is close to the paper's figures before inflation, 10.81% for shares and 11.22% for housing ({J}, pp. 15, 26). Since 1980, the period of Shah's flat, shares have been ahead in all 16 countries ({J}, p. 24). For the United States and for Switzerland shares were ahead in every period the paper shows. The paper does not confirm Shah's own result: hers is one flat with a mortgage and no rent counted, the paper's a national average without one.",
)
p.sub(
    "Nothing here is tested against data, because the two returns are Yang's unsourced figures.",
    "Nothing here is tested against data, because the two returns are Yang's unsourced figures. "
    f"The one sourced series in the wiki cannot be dropped into the rule as it stands: its housing return includes rent, and the rule needs the rise in price alone. What it does give, before inflation and over each country's whole sample, is a rise in house prices of 3.54% a year in the United States and 3.85% in Switzerland ({J}, p. 27). After inflation and with rent counted, the gap between shares and housing since 1980 is 3.4 points a year in the United States and 3.9 in Switzerland, where Yang's price-only gap is 5.2 ({J}, p. 24; this page's arithmetic).",
)
p.sub(
    "No source says anything about Swiss house prices, rents or mortgage terms.",
    "One source gives long-run returns on Swiss housing; none gives present Swiss prices, rents or mortgage terms.",
)
p.line_after(
    "- **For rent against buy.**",
    f"- **Returns, from one working paper.** Swiss housing returned 5.63% a year after inflation from 1902 to 2015, and Swiss shares 6.71%. After 1950 the figures are 5.64% and 8.73%, and after 1980 6.19% and 10.06% ({J}, pp. 8, 24). Before inflation the housing return was 8.49% a year, of which 3.85 points were the rise in prices and 4.64 points rent ({J}, p. 27). These are simple averages for the national stock, before tax and without a mortgage; the early data are for cities.\n"
    f"- **A caution on the Swiss series.** It rests on a rental yield of 4.0% of the price for 2013. The independent estimates the authors chart for Switzerland lie below their series, and they call them \"somewhat below, but within a reasonable error margin\" ({J}, pp. 92–93). If the lower estimates are nearer the truth, the Swiss housing return is overstated ([[jorda-rate-of-return-on-everything-2017]], this reading is the source page's).",
)
p.sub(
    "cantonal and communal taxes on a home, the tax on wealth, tax on the gain when a home is sold, and Swiss prices, rents and mortgage terms.",
    "cantonal and communal taxes on a home, the tax on wealth, tax on the gain when a home is sold, and present Swiss prices, rents and mortgage terms.",
)
p.sub(
    "No source in the wiki compares property and shares with data over a common period, after costs, tax and borrowing.",
    "One tier 2 source compares property and shares with data over a common period: a working paper on 16 countries from 1870 to 2015. Counting rent, housing and shares returned about the same over the whole period, housing with smaller swings, and shares have led since 1980, in Switzerland and the United States by three to four points a year. That is before tax, before the costs of buying and selling, without a mortgage and for a national average, so no source yet compares the two for one owner after costs, tax and borrowing.",
)
p.replace_line(
    "- Long-run returns on housing against shares from a primary or academic source, by country, with rent and costs counted.",
    "- The published version of the long-run returns paper, and the two earlier studies of house prices and rents it is built on, above all for the Swiss series.\n"
    "- Returns on housing for an owner: after tax, the costs of buying and selling and a mortgage, and for a single home in place of a national average.",
)
p.line_after(
    "- [[leverage]]: a mortgage multiplies gains and losses.",
    f"- {LR}: housing, shares, bonds and bills over 145 years, by country.",
)
p.save()

# ------------------------------------------------------------ global-diversification
p = Page("concepts/global-diversification.md")
p.before(
    "## Criticisms and limits\n",
    f"**Long-run data by country.** A working paper with yearly returns for 16 rich countries gives the first sourced figures on this page ({J}). Over each country's own sample, to 2015, shares returned between 3.25% a year after inflation in France and 9.98% in Finland; the United States is at 8.39% and Switzerland at 6.71% ({J}, p. 24). That supports the argument that no country can be counted on to lead. It also qualifies the case for a world fund: over the two decades to 2015 share returns in different countries came to move together, and \"A well-diversified global equity portfolio has become less of a hedge against country-specific risk\" ({J}, p. 23). Housing returns in different countries did not converge in the same way. See {LR}.\n\n",
)
p.replace_line(
    "- Long-run returns by country, including the source of the 1900 chart.",
    "- The source of the 1900 chart, and long-run returns for countries outside the 16 in the one paper read, which are all rich countries that survived as markets.",
)
p.replace_line(
    "- The Swiss home market: no source covers it.",
    f"- The Swiss home market today: its companies, its weight in a world index and its valuation. Long-run Swiss returns are on {LR}.",
)
p.save()

# ------------------------------------------------------------ bonds
p = Page("concepts/bonds.md")
p.before(
    "## Criticisms and limits\n",
    f"**Long-run returns.** Across 16 countries from 1870 to 2015, government bonds returned 2.50% a year after inflation and bills 0.98%, against 6.89% for shares ({J}, p. 15). Swiss bonds returned 2.41% a year from 1900 and 3.35% after 1980 ({J}, pp. 8, 19). Safe did not mean steady in buying power: the average of bonds and bills lost 0.82% a year after inflation from 1950 to 1980 ({J}, p. 45). Through most of the period the returns on safe and risky assets rose and fell together, and only from the 1990s did they move in opposite directions ({J}, p. 46), which qualifies the statement that bonds cushion a fall in shares. See {LR}.\n\n",
)
p.replace_line(
    "- What inflation and rising interest rates have done to bondholders.",
    "- What inflation and rising interest rates have done to bondholders, year by year. One paper gives period averages only.",
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
