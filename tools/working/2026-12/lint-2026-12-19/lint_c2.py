import sys; sys.path.insert(0, "/tmp/claude-0/s/731405281177/scratchpad/scripts")
from lint_lib import *
FAB = "google-talk-meb-faber-global-asset-allocation"
assert "Historically, that doesn't add to returns." in block(FAB, "57:44")
assert "vastly reduces the" in block(FAB, "57:44", 2)
ALV = "rayner-cesar-alvarez-interview"
assert "futures" in block(ALV, "1:09:55")
assert "The market data covers 10 years beginning in 2001." in para("grimes-testing-fibonacci-part-1", 2)
assert "600 stocks over the past 10 years" in para("grimes-moving-averages-digging-deeper", 14)
BR = "rayner-peter-brandt-interview"
assert "despise" in block(BR, "1:11:41", 3); block(BR, "1:12:14"); block("rayner-adam-grimes-interview", "1:08:21")
dev = "develop" in block(ALV, "03:05", 2)
print("developer at 03:05:", dev)

f = "concepts/technical-analysis.md"
sub(f, "- Statements that most short-term traders lose are just as unsupported. One creator says", "- Two creators say most short-term traders lose and name no source. One says")
sub(f, "Another says \"90% of traders lose money\", with no source ([[fintek-buffett-advice-2026|Fin Tek 2025]], 15:58).",
    "Another says \"90% of traders lose money\", with no source ([[fintek-buffett-advice-2026|Fin Tek 2025]], 15:58). Measured outcomes are on [[day-trading]]: in two studies of every day trader in Taiwan from 1992 to 2006, 87% of the more active ones lost in a year after costs.")
sub(f, "Six of his posts have been read and do show tables: four on moving averages, gathered on [[moving-averages]], and two on Fibonacci ratios, on [[fibonacci-levels]].",
    "Six of his posts have been read and five show tables: four on moving averages, gathered on [[moving-averages]], and one on Fibonacci ratios, with a second post of conclusions, on [[fibonacci-levels]].")
sub(f, "They differ on trend lines, which Brandt rejects and Grimes uses for entries ([[rayner-adam-grimes-interview|Grimes 2023]], 1:08:21). Grimes tested and published; Brandt reports practice. Neither supports the glossary's presentation of every tool as usable.",
    "They differ on trend lines; see the conflict below. Grimes tested and published; Brandt reports practice. Neither supports the glossary's presentation of every tool as usable.\n\n> [!warning] Conflict\n> Brandt says he despises trend lines and enters only on horizontal boundaries ([[rayner-peter-brandt-interview|Brandt 2024]], 1:11:41–1:12:14). Grimes enters pullbacks on the break of a small trend line ([[rayner-adam-grimes-interview|Grimes 2023]], 1:08:21).\n>\n> Neither is stronger. Both are tier 3 and neither shows a test of trend lines. They also use them differently: Brandt for the boundary of a pattern weeks long, Grimes for a trigger inside a pullback.")
sub(f, "- Measured outcomes for retail day traders. Studies of brokerage account data would be tier 2 sources.",
    "- Measured outcomes for retail traders outside Taiwan, and for trades held days to weeks. The Taiwan day-trader studies are on [[day-trading]].")
f = "concepts/systematic-investing.md"
sub(f, "The wiki holds two very different pictures of it: an asset manager describing a product line, and one individual who writes and tests trading rules for a living.",
    "The wiki holds four pictures of it: an asset manager describing a product line, one individual who writes and tests trading rules for a living, and two fund managers describing their own tests.")
sub(f, "Grimes's tables on [[moving-averages]] are the wiki's only published test of a rule of this kind.",
    "The wiki holds no test of a rule of this kind. Grimes's table on [[moving-averages]] sorts S&P 500 days by whether the index was above its 200-day average and does not simulate the rule; on volatility it points the way Faber describes.")
sub(f, "- **Both sources sell what they describe.** BlackRock gives money raised and no performance. Alvarez sells signals, gives a few figures from memory, and withholds every rule.",
    "- **Every source sells what it describes.** BlackRock gives money raised and no performance. Alvarez sells signals, gives a few figures from memory, and withholds every rule. Faber and Greenblatt sell funds built on the rules they describe.")
sub(f, "- **Nothing here can be tested.** No source in the wiki states a strategy exactly or shows a result.",
    "- **Nothing here can be reproduced.** No source on this page states a strategy exactly together with its results. The only result tables in the wiki are Grimes's tests of chart tools, on [[moving-averages]] and [[fibonacci-levels]].")
sub(f, "- **Research is missing.** Nothing has been ingested on factors, on measured returns to any rule, or on trading costs.",
    "- **Research is thin.** One survey covers momentum, on [[market-efficiency-and-return-predictability]], and one study gives trading costs for US retail accounts from 1991 to 1996, on [[day-trading]]. Nothing has been ingested on factors or on measured returns to a trend or value rule.")
sub("concepts/trend-following-and-breakouts.md", "- **Chart tools without tests.** New highs and moving averages are among the tools on [[technical-analysis]], where the wiki holds no test of any of them. Alvarez says he tests everything and shows nothing.",
    "- **Chart tools with one set of tests.** The only tests of moving averages in the wiki are Grimes's, on [[moving-averages]], and they find nothing for the average as a level or as a crossover. No source tests a new-high rule. Alvarez says he tests everything and shows nothing.")
f = "concepts/backtesting-pitfalls.md"
sub(f, "(unsourced; the one source here uses the word without defining it)", "(unsourced; no source here defines the word)")
sub(f, "The page rests on one source: an interview with Cesar Alvarez, who has tested strategies for about twenty years and sells testing as a service. See [[cesar-alvarez]].",
    "The first sections rest on one interview with Cesar Alvarez, who has tested strategies for about twenty years and sells testing as a service. See [[cesar-alvarez]]. Later sections add a chart trader's published tests, examples from course sellers, a regulator's case, and notes from Sharpe and Mauboussin.")
sub(f, "- [[technical-analysis]]: chart tools, none of which the wiki holds a test for.", "- [[technical-analysis]]: chart tools; the wiki holds one author's tests of two of them, on [[moving-averages]] and [[fibonacci-levels]].")
f = "concepts/mean-reversion-trading.md"
sub(f, "This agrees with Alvarez on stocks and on currencies, where he has not seen mean reversion work. It differs on futures, where Alvarez says he has seen it work in tests for clients and Grimes's one rule shows nothing. The two are not testing the same rule, and neither shows enough to say more.",
    "This agrees with Alvarez on stocks and on currencies, where he has not seen mean reversion work. On futures the two differ.\n\n> [!warning] Conflict\n> Alvarez says he has seen mean reversion work in futures in tests for clients ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 1:09:55). Grimes's one rule shows almost nothing in futures ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], para. 14).\n>\n> Neither is stronger. Both are tier 3. Grimes shows a table for one simple rule; Alvarez shows nothing. They are not testing the same rule, and neither shows enough to say more.")
sub(f, "One blog post, one simple rule, ten undated years, no failed companies and no costs.",
    "One blog post, one simple rule, ten years that the post does not date, no failed companies and no costs. His Fibonacci post describes a universe of the same size as ten years from 2001 ([[grimes-testing-fibonacci-part-1|Grimes Nov 2013a]], para. 2), so the sample may be that one (this page's reading). The table is an image in the post; its figures were read from the image on 8 December 2026 and are not in the text capture.")
f = "concepts/strategy-decay.md"
sub(f, "The page rests mainly on one source, an interview with Cesar Alvarez, with one worked example from a blog post by Adam Grimes. He sells trading signals and keeps their rules secret, which bears on several claims below.",
    "The page rests mainly on one source, an interview with Cesar Alvarez, with one worked example from a blog post by Adam Grimes and shorter accounts from Joel Greenblatt, Peter Brandt and Ross Cameron. Alvarez sells trading signals and keeps their rules secret, which bears on several claims below.")
sub(f, "He is a discretionary trader with no signals of this kind to protect, so the remark does not carry Alvarez's conflict of interest, but it is no more than a remark.",
    "He trades by judgment and sells courses, not a signal service whose rules he must keep secret, though he says he once sold algorithmic signals to hedge funds (see [[adam-grimes]]). The remark carries less of Alvarez's conflict of interest, and it is no more than a remark.")
f = "concepts/moving-averages.md"
sub(f, "Whether lower volatility is worth a possibly lower return is a different question from whether the average predicts returns.",
    "Whether lower volatility is worth a possibly lower return is a different question from whether the average predicts returns.\n- **A fund manager states the same split.** Mebane Faber says of buying above the long-term trend and selling below: \"Historically, that doesn't add to returns.\" He says it does cut drawdown and volatility ([[google-talk-meb-faber-global-asset-allocation|Faber Google talk]], 57:44). He names no average length, his tests were on slides that are not in the capture, and he sells funds; tier 3. See [[systematic-investing]].")
sub(f, "- **Samples end in 2014**, and the stock sample covers about ten years that he does not date.",
    "- **The stock sample is not dated in the post.** It is 600 stocks over \"the past 10 years\" ([[grimes-moving-averages-digging-deeper|Grimes Oct 2014b]], para. 14). His Fibonacci post describes a universe of the same size as ten years from 2001 ([[grimes-testing-fibonacci-part-1|Grimes Nov 2013a]], para. 2), so the sample may end about 2011 and not in 2014 (this page's reading). The index tests end in 2014.\n- **The tables are images.** Their figures were read from the images in the posts on 8 December 2026 and are not in the text captures; the source pages say which.")
sub(f, "The 50-day and 200-day averages are the ones most often quoted.", "The 50-day and 200-day averages are the ones most often quoted (unsourced).")
sub("concepts/classical-chart-patterns.md", "books of the 1930s and 1940s", "books from the 1930s on")
sub("concepts/discretionary-trading.md", "This page records what one discretionary trader says about the difference, and how it compares with the wiki's one systematic trader.",
    "This page records what two discretionary traders say about the difference, and how their accounts compare with the wiki's one systematic trader.")
f = "entities/rayner-teo.md"
sub(f, "Alvarez is his paid developer, and the episode sends viewers to Alvarez's sites and to his own products.",
    "Alvarez is his paid developer, and the episode sends viewers to Alvarez's sites and to his own products" + (" ([[rayner-cesar-alvarez-interview|Alvarez 2024]], 03:05–03:36, and the video's description)." if dev else " (this page's reading of the episode and its description)."))
sub(f, "- **He does not challenge.** No claim is questioned and no evidence is asked for.", "- **He rarely challenges.** In the three episodes read no guest is asked for evidence of a result (this page's reading).")
f = "concepts/volatility-funds.md"
sub(f, "- **The two funds.** VIXY is long the VIX.", "- **The two funds, as he described them in February 2024.** VIXY is long the VIX.")
sub(f, "- Whether a Swiss resident can buy these US-listed funds at all. No source says.",
    "- Whether a Swiss resident can buy these US-listed funds. The planned broker blocks US-listed funds for retail clients in the EEA and the UK and does not say where a Swiss resident stands; see [[etfs-for-european-investors]].")
sub("entities/adam-grimes.md", "- **Fibonacci ratios, with tables.** Two posts from 2013 measure where pullbacks end and find no clustering at the ratios.",
    "- **Fibonacci ratios, with tables.** Two posts from 2013: the first measures where pullbacks end and finds no clustering at the ratios, and the second draws conclusions and shows no data.")
t = get("concepts/fibonacci-levels.md")
m = re.search(r"\n## Criticisms and limits\n\n", t); assert m
cache["concepts/fibonacci-levels.md"] = t[:m.end()] + "- **The tables are images.** Their figures were read from the images in the post on 8 December 2026 and are not in the text capture; the source page says which.\n" + t[m.end():]
finish()
