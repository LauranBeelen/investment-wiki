"""Second research wave of 2026-12-17, part 2: the Fama and Shiller lectures."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
O = "[[odean-reluctant-to-realize-losses-1998|Odean 1998]]"
FA = "[[fama-nobel-lecture-2013|Fama lecture 2013]]"
SH = "[[shiller-nobel-lecture-2013|Shiller lecture 2013]]"

# ------------------------------------------------------------ order-types: own paragraph
p = Page("concepts/order-types.md")
p.sub(
    f" One study bears on why stops are used at all: left to themselves, investors at a discount broker from 1987 to 1993 sold shares that were up far more readily than shares that were down ({O}, pp. 9 and 12). It tests no stop order and no selling rule. See [[investor-behaviour]].",
    f"\n\nOne study bears on why stops are used at all: left to themselves, investors at a discount broker from 1987 to 1993 sold shares that were up far more readily than shares that were down ({O}, pp. 9 and 12). It tests no stop order and no selling rule. See [[investor-behaviour]].",
)
p.save()

# ------------------------------------------------------------ market-bubbles
p = Page("concepts/market-bubbles.md")
p.sub(
    "It ends in a large fall. The sources agree on that outline. They disagree on whether the US market of 2025–2026 is one.",
    "In the practitioners' and creators' accounts it ends in a large fall, and they disagree on whether the US market of 2025–2026 is one. Two academics who shared a prize in 2013 do not accept even the outline: one says a bubble need not burst for good, the other that the word has no content. Their statements are under the heading on the two laureates below.",
)
p.before(
    "## Criticisms and limits\n",
    f"""### What the two laureates say

Robert Shiller and Eugene Fama shared the 2013 prize in economics and disagree about bubbles. Both statements are from their prize lectures of December 2013. Each lecture is its author's account of his own side (tier 2).

- **Shiller's definition.** A bubble is "A situation in which news of price increases spurs investor enthusiasm which spreads by psychological contagion from person to person" ({SH}, p. 2), drawing in more and more investors in spite of their doubts about what the investment is worth ({SH}, pp. 2–3). He adds: "Bubbles are not, in my mind, about craziness of investors" ({SH}, p. 3).
- **A bubble need not burst for good.** The booms that ended in 1929, 2000 and 2007 were each followed by new rises, and he says a sudden burst that cannot be undone is not part of what the word means ({SH}, p. 3).
- **His evidence.** For 1871 to 2013 he sets the level of the US share index after inflation against the value of the dividends that were later paid, discounted at a constant 7.6% a year ({SH}, p. 10). The dividend value is close to a smooth trend, and the market "oscillates a great deal around it" ({SH}, p. 11). In a study he cites of US returns after the Second World War, surprises in returns varied two or three times as much as surprises in later dividend growth ({SH}, p. 15).
- **Fama's reply.** He says "the available research provides no reliable evidence that stock market price declines are ever predictable", so that confident statements about bubbles are "based on beliefs, not reliable evidence" ({FA}, p. 11). He reads the large falls of the US market as prices responding to recessions, and concludes that the word bubble, "at least as commonly used, has no content" ({FA}, p. 12).
- **His check of one warning.** The US index with dividends stood at 1518 on 3 December 1996, the date he gives for Shiller's warning that prices were too high. At its low on 11 March 2003 it stood at 1739, about 15% higher ({FA}, p. 13).
- **Where they meet.** Shiller accepts that returns over short periods are close to unpredictable and calls the efficient-markets model "a useful approximation of reality for individual firms" ({SH}, p. 20). Fama accepts that returns are partly predictable over several years, reads that as pay for risk that changes with the economy, and concedes: "No available empirical evidence resolves this issue in a way that convinces both sides" ({FA}, p. 10).

> [!warning] Conflict
> Shiller says the market as a whole moves far more than later dividends justify, and calls it a bubble when enthusiasm for rising prices spreads from person to person ({SH}, pp. 2 and 11). Fama says nobody has shown that falls can be predicted and that the word has no content ({FA}, pp. 11–12). Neither is the stronger source. Both are tier 2, each is one side's own account, and the committee honoured both in the same year. What the two share is that neither offers a way to tell when a fall will come. The practitioners on this page who name a level or a date for one go beyond what either laureate supports (this page's reading).

""",
)
p.replace_line(
    "- No source names a data series for any figure on this page.",
    "- No practitioner or creator names a data series for any figure on this page. The two lectures name theirs, and both series are American.",
)
p.line_after(
    "- A high valuation says little about when.",
    "- Among the academics the dispute is over whether prices are wrong, not over timing. Neither Shiller nor Fama claims that the date of a fall can be forecast.",
)
p.replace_line(
    "- Cases of expensive markets that did not crash.",
    "- Cases of expensive markets that did not crash.\n- A source for the cyclically adjusted price-earnings ratio. Shiller's prize lecture does not mention it.",
)
p.save()

# ------------------------------------------------------------ market-efficiency
p = Page("concepts/market-efficiency-and-return-predictability.md")
p.before(
    "## Criticisms and limits\n",
    f"""### Two of the laureates in their own words

The prize lectures of Fama and Shiller, read after the survey. Each is one side's account, and neither gives sizes for the patterns.

- **Fama's definition.** The question is "whether asset prices reflect all available information" ({FA}, p. 1).
- **Why the question cannot be settled by one test.** Any test needs a model of what returns ought to be. When a test fails, "we don't know whether the problem is an inefficient market or a bad model of market equilibrium" ({FA}, p. 2).
- **On the patterns across shares.** The size and value patterns were found in US data after 1962 and then, he says, in data back to 1927 and in other countries, with similar results; he gives no figures ({FA}, p. 17). The survey's remark that the size premium has largely disappeared is not taken up in the lecture. Asked whether the value premium is pay for risk or a mistake by investors, he answers "We don't know" ({FA}, p. 19). His three-factor model does not explain momentum, "which in my view is the biggest challenge to market efficiency" ({FA}, p. 18).
- **On long horizons.** The dividend yield explains more of returns over four years than over a month, but the errors of the forecast grow as well, so he does not count long-horizon returns as more predictable in the sense that matters to an investor ({FA}, p. 9).
- **Shiller's view.** He rejects the simplest model, in which "there is never a good time or bad time to enter the market" ({SH}, p. 5), and calls market efficiency "a half-truth" ({SH}, p. 34). He agrees that short-run returns are hard to predict and argues that this cannot tell an efficient market from one moved by fads ({SH}, pp. 6–7).
- **The split he draws.** For single companies the model is "a useful approximation of reality for individual firms"; it is for the market as a whole that he finds prices moving too much ({SH}, p. 20).
- **On funds, the two agree.** Fama calls active management "a bad deal for investors" ({FA}, p. 18). Shiller lists "The dominance of mutual funds that charge fees but consistently underperform the market" among the facts to be explained ({SH}, p. 24). See [[index-funds]].

Their dispute over bubbles is set out, with a conflict note, on [[market-bubbles]].

""",
)
p.sub(
    "The committee's own summary is that the higher returns \"come with higher risk\" ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], pp. 42, 44).",
    "The committee's own summary is that the higher returns \"come with higher risk\" ([[nobel-2013-understanding-asset-prices|Nobel committee 2013]], pp. 42, 44). Fama himself is less sure in his lecture; see the next section but one.",
)
p.line_after(
    "- **One survey, second-hand.**",
    f"- **Two lectures by interested parties.** Each laureate argues his own side. Fama states that he is a consultant to, a board member of and a shareholder in a fund company ({FA}, p. 20). Shiller co-founded firms that built products on his house price indices ({SH}, pp. 21, 23 and 33).",
)
p.save()

# ------------------------------------------------------------ housing
p = Page("concepts/housing-as-an-investment.md")
p.line_after(
    "- **More than half of the housing return is rent.**",
    f"""- **Prices alone, after inflation.** Shiller says of US single-family homes that "over the last century the gains overall have been only nominal and hence illusory", pointing to his own book and giving no figure ({SH}, p. 34). That is a statement about prices. The paper's return counts rent as well, so the two do not collide (this page's reading). He also finds that US home prices move in long runs, up for years and then down for years: "the random walk model of home price behavior is just not even close to being true for home prices" ({SH}, p. 22).""",
)
p.save()

# ------------------------------------------------------------ index-funds
p = Page("concepts/index-funds.md")
p.line_after(
    "- **One of the researchers, in his own words.**",
    f"""- **The other side of the efficiency debate agrees on this point.** Robert Shiller, who disputes that markets are efficient, lists "The dominance of mutual funds that charge fees but consistently underperform the market" among the facts that need explaining ({SH}, p. 24). That the two laureates disagree about bubbles and agree about funds is worth more than the agreement of creators who copy one another (this page's reading).""",
)
p.save()

# ------------------------------------------------------------ pe-ratio indicator
p = Page("indicators/s-and-p-500-pe-ratio.md")
p.replace_line(
    "- A study of how well the starting ratio has predicted returns over 5, 10 and 20 years.",
    "- A study of how well the starting ratio has predicted returns over 5, 10 and 20 years. Shiller's prize lecture, read on 17 December 2026, does not mention any price-earnings ratio; the cyclically adjusted ratio needs another source.",
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
