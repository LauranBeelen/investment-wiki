"""Batch of 2026-12-17, part 3: the Taiwan day-trading drafts on day-trading and investor-behaviour."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
B = "[[barber-odean-trading-is-hazardous-2000|Barber and Odean 2000]]"
S = "[[barber-lee-liu-odean-day-trading-skill|Barber et al. skill 2011]]"
T = "[[barber-lee-liu-odean-day-traders-learn|Barber et al. learning 2017]]"
ST = "[[barber-lee-liu-odean-day-trading-skill\\|Barber et al. skill 2011]]"
TT = "[[barber-lee-liu-odean-day-traders-learn\\|Barber et al. learning 2017]]"

p = Page("concepts/day-trading.md")
p.sub(
    "These are the company's summaries, quoted by the regulator. None of the studies has been read for the wiki.",
    "These are the company's summaries, quoted by the regulator. The Taiwan study has since been read in two drafts, under \"What the Taiwan studies measured\" below. The two US studies are not read.",
)
p.sub(
    "The measurement would be in the three studies that small print names, which are not yet read. See [[technical-analysis]] for the same gap.",
    "For one market the measurement is now in the wiki.",
)
p.before(
    "## Criticisms and limits\n",
    f"""### What the Taiwan studies measured

Two working papers by Barber, Lee, Liu and Odean, the second with Zhang, use every trade by individuals on the Taiwan Stock Exchange from 1992 to 2006. A day trade is the same share bought and sold by the same person on the same day. Costs are an assumed commission plus Taiwan's tax of 0.3% on every sale, together 5 basis points on a purchase and 35 on a sale ({S}, pp. 9 and 29). Both are drafts from an author's university page, the second visibly unfinished.

| Question | Finding | Source |
|---|---|---|
| How many day traded | About 360,000 individuals a year made at least one day trade, about 17% of all volume | {ST}, pp. 8 and 10 |
| All day traders together | Lost 7.0 basis points a day before costs and 23.9 after, and lost after costs in every year | {TT}, pp. 4 and 27 |
| Profitable over a year, after costs | 13% of day traders with at least NT$600,000 of day trading; 87% lost. The draft's introduction and conclusion say 15% | {ST}, pp. 4, 21, 22 and 25 |
| Profitable from one year to the next | Fewer than 1%, about 1,000 of 360,000 | {ST}, pp. 5 and 15 |
| The previous year's best 500 | Earned 28.1 basis points a day after costs in the following year | {ST}, p. 32 |
| The 500 most active | Earned 13.1 basis points a day before costs and lost 6.8 after | {ST}, pp. 14 and 31 |
| Who beat their costs on a given day | Only traders with a profit over the past year and more than 40 days of day trading: under 3% of that day's day traders | {TT}, pp. 19 and 29 |
| How long they went on | Of those who reached ten days of day trading, 44% were still active after one year, 24% after two and 15% after three | {TT}, p. 12 |
| Going on after losses | With 50 or more days of day trading and a losing record, 95.3% traded again within twelve months, against 96.4% with a winning record. Traders with a losing record did 72% of day-trading volume | {TT}, pp. 4 and 17 |

- **What predicted profit.** Past profit, more than anything else the authors measured. Even so, a trader at the 75th percentile on every measure had a 25% chance of a profitable year ({S}, pp. 23 and 35).
- **A few do have skill.** The best 500 of one year went on earning after costs in the next, so their results were not luck alone. They were 500 among about 360,000 (this page's reading).
- **Against the other figures on this page.** The regulator's 74% is one US seller's customers in a practice simulator over five months. The 87% is real money on a whole exchange over a year, after a tax on sales. They are not the same measure and both point the same way. The seller's small print, "fewer than 3%", matches the second draft's count of traders who beat their costs on a given day; the first draft's fewer than 1% is the stricter count of those who stay profitable from year to year. Cameron's unsourced "90% will fail" of 2016 is close to 87%, and nothing shows that it comes from this study.
- **Limits.** Taiwan only, ending in 2006. The 0.3% tax on each sale is that market's; for a Swiss resident's costs see [[swiss-securities-transfer-duty]] and [[interactive-brokers]]. Returns are per unit of money put to work that day and not returns on an account. The after-cost figures rest on one assumed commission. Why people went on after losing is argued, with overconfidence offered as the reason, and not tested. Nothing in either draft is about the United States or Switzerland.

""",
)
p.sub(
    "No source measures what frequent trading costs in commissions, in the gap between buying and selling prices, or in tax.",
    f"Two studies measure costs for their own markets and times: about 4% for a round trip in shares at a US discount broker from 1991 to 1996, commission and spread together ({B}, p. 8), and in Taiwan a commission capped at 0.1425% a trade and a tax of 0.3% on each sale ({S}, p. 9). Neither is a present-day price and neither counts tax on gains.",
)
p.sub(
    "\n\n## Gaps\n",
    "\n>\n"
    f"> The Taiwan studies are tier 2 and the strongest source on this page. After costs, day traders as a group lost in every year from 1992 to 2006, and fewer than 1% stayed profitable from one year to the next ({T}, pp. 4 and 27; {S}, pp. 5 and 15). That is nearer to Grimes's view, that day trading is hard in itself, than to the sellers' view that a strategy is what is missing. The studies do not observe strategies or training, so they cannot say what the losers lacked, and they do show that a few winners persist, which is the part of the sellers' case that has support.\n\n## Gaps\n",
)
p.replace_line(
    "- Studies of retail day traders' results from brokerage or exchange records.",
    f"- The two US studies the seller's disclaimer names, Garvey and Murphy (2005) and Jordan and Diltz (2003), and the published version of the Taiwan study. The first Taiwan draft warns that Garvey and Murphy counted round trips only ({S}, p. 7). Also wanted: a study of day traders in a market without a tax on sales, and after commissions fell.",
)
p.save()

p = Page("concepts/investor-behaviour.md")
p.before(
    "### Panic selling, as each creator describes it\n",
    f"**Day traders who lose go on trading.** On the Taiwan Stock Exchange from 1992 to 2006, traders with 50 or more days of day trading and a losing record traded again within twelve months 95.3% of the time, against 96.4% of those with a winning record, and traders with a losing record did 72% of all day-trading volume ({T}, pp. 4 and 17). The authors offer overconfidence as the reason and do not test it. One course seller presents refusing to give up as a virtue; see [[day-trading]] and [[cameron-rules-against-practice]].\n\n",
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
