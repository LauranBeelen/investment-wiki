---
type: analysis
title: Source suggestions, December 2026
question: "Which videos from the five channels are worth reading, and which sources should the wiki ingest next?"
tags: [sources, reading-list, gaps]
created: 2026-12-08
updated: 2026-12-25
---

# Source suggestions, December 2026

## Question

The owner asked two things while the first batch was being ingested: what to take from five trading and finance channels, and which sources Claude would suggest ingesting. A third question, about Andrej Karpathy's channel and people with related ideas, concerns how the knowledge base is built and is answered in `docs/method/`, outside the wiki.

## Answer

- **Channels.** The five channels hold about 4,200 videos and 1,270 hours. Ingesting them whole would fill the wiki with tier 4 material. Eighteen videos were shortlisted and 13 captured. All 13 have since been read, the last three on 25 December 2026.
- **What to ingest next.** The first batch gave the wiki its vocabulary and almost no evidence: 17 of its 20 videos are tier 4. The most useful additions are primary and tier 2 sources for the claims the videos repeat, and Swiss sources, where the wiki is empty.
- **After the research stretch of 25 December 2026.** 81 more sources are read, none of them tier 4. What is still wanted, which hosts would open the most, and what to read next are in the last section before the gaps.

Everything in the lists below that is not an ingested source comes from Claude's general knowledge and is marked as such. A title on this page is a suggestion to read it, not a claim about what it says.

## Reasoning and evidence

### Where the wiki stands after the first batch

| Area | What it has | Best tier | Missing |
|---|---|---|---|
| Beginner checklist, index funds | Eleven creator videos that repeat each other. See [[beginner-investing-videos-compared]] | 4 | Any evidence for the return, cost and active-versus-passive figures |
| Value investing | One genuine Buffett talk. See [[value-investing]] | 2 | Graham; Berkshire's own letters and reports |
| Valuation and bubbles | Two conflicted interviews. See [[grantham-versus-wood-on-valuation]] | 3 | Data series; research on valuation and later returns |
| Systematic and quant | One paragraph from the Fink letter. See [[systematic-investing]] | 3 | Everything |
| Options and derivatives | Nothing | none | Everything |
| Short-term trading | A glossary of chart tools. See [[technical-analysis]] | 4 | Any test of any tool; outcomes for retail traders |
| Switzerland | One sentence. See [[etfs-for-european-investors]] | 4 | Tax, pensions, fund domicile, brokers, currency |
| Automated trading | One creator tutorial. See [[llm-trading-agents]] | 4 | Any track record; broker documentation |

### The five channels

Inventory on 2026-12-07 and 2026-12-08:

| Channel | Videos | Hours | What it is |
|---|---|---|---|
| The Trading Channel | 374 | 124 | Chart-trading lessons, much of it forex |
| Humphrey Yang | 456 | 102 | US personal finance |
| Nischa | 177 | 32 | UK personal finance |
| Rayner Teo (Trading with Rayner) | 786 | 195 | Chart-trading lessons and trader interviews |
| Ross Cameron (Warrior Trading) | 2,386 | 813 | Day trading of small US stocks; sells courses |

Queued, with transcripts captured:

| Source page | Length | Why this one |
|---|---|---|
| [[rayner-cesar-alvarez-interview]] | 2:00 | A system tester on which rules survive testing; closest to the systematic approach. Read on 2026-12-08 |
| [[rayner-adam-grimes-interview]] | 2:06 | A trader who writes about the statistics behind chart patterns. Read on 2026-12-08 |
| [[rayner-peter-brandt-interview]] | 2:16 | A veteran chart trader on risk and on how often he is wrong. Read on 2026-12-08 |
| [[rayner-stock-trading-course]] | 1:37 | The channel's full beginner course, as a statement of what is taught. Read on 2026-12-11: a framework of trend, pullback and candle trigger with 1% at risk per trade and no exit, on charts the author says he picked. Kept as the idea page [[trend-pullback-with-candle-trigger]] |
| [[trading-channel-day-trading-strategy]] | 0:45 | One complete rule set, which could become a strategy page to test. Read on 2026-12-08: the rule set is not complete, and it is kept as the idea page [[pullback-to-broken-swing-level]]. Nothing further from this channel is queued |
| [[cameron-how-to-day-trade-audiobook]] | 4:31 | His whole method in one place, as a book reading. Read on 2026-12-08: a stock screen and risk rules with no entry, stop or target. The trading plan is kept for members |
| [[cameron-level-2-market-data]] | 0:55 | Order-book mechanics; relevant to how orders fill. Read on 2026-12-09: a partial lesson by his own account. The mechanics are on [[order-book]], and its entry and stop are on the idea page [[low-float-momentum-pullback]] |
| [[cameron-biggest-red-day]] | 1:02 | A loss, described by the trader; rare in this genre. Read on 2026-12-09: about $65,000 in a day, with his own rules set aside. Compared with those rules on [[cameron-rules-against-practice]] |
| [[cameron-why-i-make-youtube-videos]] | 1:00 | His own account of the conflict of interest. Read on 2026-12-08: he says advertising pays little and memberships fund the company, and gives no figure for what they earn |
| [[yang-stock-market-for-beginners]] | 0:52 | The channel's main guide; probably repeats what is already here. Read on 2026-12-25: it does, as the earlier and longer form of his November 2025 guide. New are US tax on gains, five company measures and his holding of Robinhood shares |
| [[yang-renting-vs-buying]] | 0:15 | One explicit rule for [[housing-as-an-investment]]. Read on 2026-12-17: 8.71% of the price a year, from American figures of May 2023 with no source. Worked through there, the rule overstates the cost of owning on its own inputs. It reworks a video by Ben Felix that is not captured |
| [[nischa-financial-literacy-54-minutes]] | 0:55 | Her summary of the checklist; probably repeats what is already here. Read on 2026-12-25: a walk through her paid toolkit. New are two ways to repay debt, a 50/30/20 split, a bond rule by age, two car rules and a rent-or-buy example |
| [[nischa-how-to-invest-for-beginners]] | 0:19 | Her October 2026 guide; a check on whether her advice moved. Read on 2026-12-25: close to July 2026. The 8% debt line is back and the emergency fund is one, three, then six months. She names Vanguard and J.P. Morgan for two figures |

Added on 2026-12-08, after the owner allowed the host `www.adamhgrimes.com`: six articles from Adam Grimes's blog. In [[rayner-adam-grimes-interview]] he says that the tests behind his statements are published there. The blog's own list of posts held 896 entries on that day. These six cover the two statements that bear most on the wiki, on moving averages and on Fibonacci levels. Their text is captured. Their charts and tables are images on a second host, `storage.ghost.io`, which was allowed the same day; the images are read from there at ingest and not stored.

| Source page | Words, about | Why this one |
|---|---|---|
| [[grimes-200-day-moving-average]] | 1,200 | His own test of the 200-day moving average, which the Alvarez interview uses as a switch for the whole market (see [[trend-following-and-breakouts]]). Read on 2026-12-08 |
| [[grimes-moving-averages-digging-deeper]] | 1,800 | The follow-up to [[grimes-200-day-moving-average]], written to give more detail on the same tests. Read on 2026-12-08 |
| [[grimes-death-cross]] | 1,300 | A test of the "death cross" signal, prompted by one approaching in the Russell 2000 index. Read on 2026-12-08 |
| [[grimes-death-and-golden-crosses]] | 1,400 | The follow-up to [[grimes-death-cross]]; its opening says the first post found a short-term signal for the death cross and none for the golden cross, so it may show where he did find something. Read on 2026-12-08 |
| [[grimes-testing-fibonacci-part-1]] | 1,200 | The data and charts of his test of Fibonacci retracement ratios; the wiki's only statement on Fibonacci so far is an untested one from a tier 4 glossary video (see [[technical-analysis]]). Read on 2026-12-08 |
| [[grimes-fibonacci-conclusions-part-2]] | 1,300 | The conclusions he draws from the test in [[grimes-testing-fibonacci-part-1]]. Read on 2026-12-08 |

Also on the blog and not queued: "Reader question: what's wrong with Fibonacci?" (2016), "When is a human better than a machine? Using human discretion in quantitative testing." (2019), "Two Statistical Studies" (2011), "Market Myths: Data-Driven Insights on the Bearish Engulfing Pattern" (2024) and "The Breadth Myth: What Market Data Really Says" (2026).

Shortlisted but not captured, because YouTube returned no captions for them: The Trading Channel's technical-analysis course, candlestick guide and chart-pattern guide; Rayner Teo's technical-analysis course; Ross Cameron's technical-analysis guide.

Left out on purpose: forex courses (outside the wiki's scope), daily trade recaps, "how I turned $X into $Y" challenge videos, and equipment and platform reviews.

**Warrior Trading: now read.** The US Federal Trade Commission's complaint and order of 2022 against Warrior Trading and Ross Cameron were ingested on 2026-12-08 as [[ftc-v-warrior-trading-2022]], with the company's own letter about the settlement as [[warrior-trading-ftc-settlement-statement]]. See [[ross-cameron]]. Two pointers from web searches on 2026-12-08 remain unread and are not wiki facts. Other pages of the company's website name an accounting firm, SingerLewak, as having reviewed Cameron's results, and give totals that differ from page to page. The FTC also published a consumer alert and a business-guidance post about the case in April 2022.

**A note on Peter Brandt's record.** A web search on 2026-12-08 found the following. His website, which the interview's description links, sells a yearly "Factor" membership; an undated checkout page listed it at $247 a year. The same site gives an annual compounded return of 41.6% for his trading. A press piece repeats 41% "at last audit" and names no auditor. Jack Schwager's book "Unknown Market Wizards" is reported to give 58% a year over 27 years, with very high volatility. These are pointers, not wiki facts: none of them has been read, the figures disagree, and no audit has been seen. Until one of the sources listed under "Sixth" below is read, the record on [[peter-brandt]] stays a claim and [[rayner-peter-brandt-interview]] stays tier 3.

Added on 2026-12-17, after the owner asked for research across credible sources of every kind and allowed nine hosts: the first wave of papers and primary sources that Claude looked for itself. Each was found by web search and taken only from its author, publisher or institution. "Read" means filed on that day; the reasons for the choice are the gaps named on the pages in the last column.

| Source | Where it was found | Status | Bears on |
|---|---|---|---|
| [[sharpe-arithmetic-of-active-management-1991]] | The author's page at Stanford, reprinted with permission | Read, tier 2 | [[index-funds]] |
| [[barber-odean-trading-is-hazardous-2000]] | The authors' copy on a Berkeley faculty page | Read, tier 2 | [[investor-behaviour]], [[index-funds]], [[day-trading]] |
| [[barber-lee-liu-odean-day-trading-skill]] | Draft on the same faculty page | Read, tier 2 | [[day-trading]] |
| [[barber-lee-liu-odean-day-traders-learn]] | Draft on the same faculty page | Read, tier 2 | [[day-trading]], [[investor-behaviour]] |
| [[jorda-rate-of-return-on-everything-2017]] | Federal Reserve Bank of San Francisco, working paper | Read, tier 2 | [[housing-as-an-investment]], [[long-run-asset-returns]] |
| [[berkshire-letter-2013]], [[berkshire-letter-2016]], [[berkshire-letter-2017]] | Berkshire Hathaway's own site | Read, tier 2 | [[value-investing]], [[index-funds]] |
| [[nobel-2013-understanding-asset-prices]] | The Nobel Prize's own site | Read, tier 2 | [[market-efficiency-and-return-predictability]], [[technical-analysis]], [[value-investing]] |
| [[barber-odean-behavior-of-individual-investors]], [[odean-reluctant-to-realize-losses-1998]] | The authors' copies on a Berkeley faculty page | Read in the second batch, tier 2 | [[investor-behaviour]], [[index-funds]], [[order-types]] |
| [[fama-nobel-lecture-2013]], [[shiller-nobel-lecture-2013]], [[markowitz-nobel-lecture-1990]] | The Nobel Prize's own site | Read in the second batch, tier 2 | [[market-bubbles]], [[market-efficiency-and-return-predictability]], [[asset-allocation]] |
| [[nobel-1997-derivatives-background]] | The Nobel Prize's own site | Read in the second batch, tier 2 | [[options]] |
| [[berkshire-owners-manual]] | Berkshire Hathaway's own site | Read in the second batch, tier 2 | [[value-investing]], [[intrinsic-value]] |
| [[berkshire-letter-1987]], [[berkshire-letter-1992]], [[berkshire-letter-1993]], [[berkshire-letter-2011]] | Berkshire Hathaway's own site | Read in the third batch, tier 2 | [[margin-of-safety]], [[value-investing]], [[asset-allocation]], [[inflation-and-cash]], [[investor-behaviour]] |
| [[nobel-2017-thaler-background]] | The Nobel Prize's own site | Read in the third batch, tier 2 | [[investor-behaviour]], [[tax-advantaged-accounts]], [[market-efficiency-and-return-predictability]] |
| [[odean-do-investors-trade-too-much-1999]], [[barber-lee-liu-odean-how-much-do-investors-lose-2009]] | The author's page at his university | Read in the fourth batch, tier 2 | [[investor-behaviour]], [[day-trading]], [[index-funds]] |
| [[sharpe-the-sharpe-ratio-1994]], [[sharpe-nobel-lecture-1990]], [[kahneman-nobel-lecture-2002]] | The author's page at his university; the Nobel Prize's own site | Read in the fourth batch, tier 2 | [[sharpe-ratio]], [[asset-allocation]], [[backtesting-pitfalls]], [[investor-behaviour]], [[position-sizing]] |
| [[berkshire-letter-2005]] | Berkshire Hathaway's own site | Read in the fourth batch, tier 2 | [[index-funds]], [[investment-industry-incentives]] |
| [[berkshire-letter-2002]], [[berkshire-letter-2008]] | Berkshire Hathaway's own site | Read in the fifth batch, tier 2 | [[options]], [[leverage]], [[bonds]], [[market-bubbles]], [[housing-as-an-investment]] |
| [[miller-nobel-lecture-1990]], [[engle-nobel-lecture-2003]] | The Nobel Prize's own site | Read in the fifth batch, tier 2 | [[leverage]], [[bonds]], [[volatility]], [[volatility-funds]] |
| [[estv-circular-15-bonds-and-derivatives-2017]] | The Swiss Federal Tax Administration's own site | Read in the fifth batch, tier 1 | [[options]], [[bonds]], [[swiss-securities-transfer-duty]], [[withholding-tax]] |
| Myron Scholes, prize lecture of 1997 | The Nobel Prize's own site | Not read: the file is a scan with no text | [[options]] |
| [[berkshire-letter-1996]] | Berkshire Hathaway's own site | Read in the sixth batch, tier 2 | [[index-funds]], [[value-investing]] |
| [[barber-odean-zheng-out-of-sight-fund-expenses-2005]] | The author's page at his university | Read in the sixth batch, tier 2 | [[index-funds]], [[investment-industry-incentives]], [[investor-behaviour]] |
| [[yale-swensen-guest-lecture-2011]], [[yale-shiller-options-markets-2011]] | YouTube, the university's own channel | Read in the sixth batch, tier 2 for Swensen's own account and tier 3 for the course lecture | [[asset-allocation]], [[index-funds]], [[options]], [[volatility]] |
| [[booth-review-fama-thaler-are-markets-efficient]] | YouTube, the business school's own channel | Read in the sixth batch, tier 3 | [[market-efficiency-and-return-predictability]], [[market-bubbles]] |
| [[frbsf-lansing-stock-market-valuation-2017]] | The Federal Reserve Bank of San Francisco's own site | Read in the seventh batch, tier 2 | [[s-and-p-500-pe-ratio]], [[market-bubbles]] |
| [[modigliani-nobel-lecture-1985]] | The Nobel Prize's own site | Read in the seventh batch, tier 2 | [[funded-pensions]] |
| [[google-talk-damodaran-valuation-four-lessons]], [[google-talk-howard-marks-most-important-thing]] | YouTube, the series' own channel | Read in the seventh batch, tier 3 | [[intrinsic-value]], [[margin-of-safety]], [[market-efficiency-and-return-predictability]], [[asset-allocation]] |
| [[barber-odean-online-investors-2002]] | The author's page at his university | Read in the eighth batch, tier 2 | [[investor-behaviour]] |
| [[google-talk-andrew-lo-adaptive-markets]], [[motley-fool-bogle-index-funds-interview]] | YouTube | Read in the eighth batch, tier 3 | [[market-efficiency-and-return-predictability]], [[index-funds]], [[investment-industry-incentives]] |
| [[berkshire-letter-2014]] | Berkshire Hathaway's own site | Read in the ninth batch, tier 2 | [[time-in-the-market]], [[asset-allocation]], [[leverage]] |
| [[google-talk-greenblatt-little-book]] | YouTube | Read in the tenth batch, tier 3. The ranking rule of his book is not in the talk; the book itself would be needed for a strategy page | [[systematic-investing]], [[strategy-decay]] |
| [[ftc-online-trading-academy-2020]], [[ftc-raging-bull-2022]] | The Federal Trade Commission's own site | Read in the eleventh batch, tier 1, from press releases. The complaints and orders themselves are linked from the releases and have not been read | [[day-trading]], [[finance-video-red-flags]] |
| [[google-talk-malkiel-random-walk]], [[wharton-siegel-stocks-for-the-long-run-interview]], [[google-talk-mauboussin-success-equation]], [[google-talk-meb-faber-global-asset-allocation]] | YouTube | Read in the ninth batch, tier 3 | [[index-funds]], [[s-and-p-500-pe-ratio]], [[backtesting-pitfalls]], [[systematic-investing]], [[global-diversification]] |
| Jeremy Siegel, "The Shiller CAPE Ratio: A New Look", Financial Analysts Journal, 2016 | Not looked for yet | Not read; he names it in the interview as his case against the ratio | [[s-and-p-500-pe-ratio]] |
| Edward Thorp interviewed by Tim Ferriss | YouTube | Not read: no captions could be downloaded | [[position-sizing]] |
| Fama and French, "Luck versus Skill in the Cross-Section of Mutual Fund Returns", 2010 | Not found on an allowed host | Wanted in the Drive folder: the fund study behind the advice on [[index-funds]] | [[index-funds]] |
| Robert Merton, prize lecture of 1997 | The Nobel Prize's own site | Not read: the file is a scan with no text | [[options]] |
| John Bogle in the series "In Pursuit of the Perfect Portfolio" of MIT's Laboratory for Financial Engineering; Cliff Asness on factor investing at the Hoover Institution | YouTube | Not read: no captions could be downloaded | [[index-funds]], [[systematic-investing]] |
| Campbell and Shiller, "Valuation Ratios and the Long-Run Stock Market Outlook", 1998 | Not looked for yet | Not read; the Federal Reserve letter reports its finding in one sentence | [[s-and-p-500-pe-ratio]] |
| Shiller, "Irrational Exuberance" (book), or Campbell and Shiller's paper of 1988 | A book for the Drive folder; no open copy from the author or publisher looked for yet | Not read | [[s-and-p-500-pe-ratio]], [[market-bubbles]]: the cyclically adjusted price-earnings ratio, which his prize lecture does not mention |
| Fama and French, "Luck versus Skill in the Cross-Section of Mutual Fund Returns", Journal of Finance, 2010 | Not found on an allowed host; wanted in the Drive folder, as in the table above | Not read | [[index-funds]]: the size of the shortfall, which neither the survey nor Fama's lecture gives |
| A source on what buyers and sellers of options have earned, and a broker's or exchange's description of contract terms | Not looked for yet | Not read | [[options]] |
| Bailey, Borwein, López de Prado and Zhu, "Pseudo-Mathematics and Financial Charlatanism", Notices of the American Mathematical Society, May 2014 | `www.ams.org`, allowed | Not read: the site refuses a download by script. Wanted in the Drive folder | [[backtesting-pitfalls]] |
| US Securities and Exchange Commission, "Day Trading: Your Dollars at Risk" and "Margin Rules for Day Trading" | `www.sec.gov`, allowed | Not read: the site refuses a download by script. Wanted in the Drive folder, saved as PDF | [[day-trading]] |
| Dimson, Marsh and Staunton, UBS Global Investment Returns Yearbook 2026, public summary edition | `www.ubs.com`, allowed | Not read: the site refuses a download by script. Wanted in the Drive folder | [[long-run-asset-returns]], [[global-diversification]] |
| Pedersen, "Sharpening the Arithmetic of Active Management", Financial Analysts Journal, 2018 | `www.aqr.com` is allowed, but its PDF links give only an abstract, for this paper and for its papers on trend following and on value and momentum; the publisher's version is on Copenhagen Business School's repository, a host not yet allowed | Not read | [[index-funds]]: the reply to Sharpe |
| Other Berkshire Hathaway chairman's letters, 1977 to 2025 (twelve are read: 1987, 1992, 1993, 1996, 2002, 2005, 2008, 2011, 2013, 2014, 2016, 2017) | Berkshire Hathaway's own site, reachable | Not captured | [[value-investing]], [[intrinsic-value]], [[margin-of-safety]] |
| Bessembinder, "Do Stocks Outperform Treasury Bills?", Journal of Financial Economics, 2018 | The journal is behind a paywall; his school has a summary page | Not read | [[stock-return-skew]] |
| McLean and Pontiff, "Does Academic Research Destroy Stock Return Predictability?", Journal of Finance, 2016 | Drafts on university seminar pages; no copy from the authors' own pages found | Not read | [[strategy-decay]] |
| Fama and French, "The Cross-Section of Expected Stock Returns", Journal of Finance, 1992 | No copy from the authors or the publisher found outside the paywall | Not read; its result is summarized in the Nobel committee's survey | [[value-investing]] |
| [[felix-renting-vs-buying-5-percent-rule]] | YouTube | Read, tier 4 | [[housing-as-an-investment]] |
| Robert Shiller's Yale course "Financial Markets", recorded lectures | YouTube, reachable | Two of the lectures are read, on options and Swensen's guest lecture; the rest are not captured | Most concept pages; a university course by a recognized academic |

Three things this wave showed about the pipeline:

- Sites of regulators, banks and societies often refuse a script even when their host is allowed. For those, the route is the Drive folder.
- Journal articles are best taken from the author's own page or from the working-paper series of a central bank or university. Where neither exists the article waits for a copy the owner supplies.
- Books are not fetched from sites that share them without the rights holder's permission. A book comes from the Drive folder, from its publisher's or author's open edition, or from the public domain.

### Suggested sources (unsourced)

Ordered by how much each would repair. Tier is the tier the source would probably get. "Free" means published openly by its author or institution; books would go into the Drive folder.

**First: Switzerland.** Nothing in the wiki covers the owner's own case.

| Source | Tier | Fills |
|---|---|---|
| Federal Tax Administration (ESTV). Read on 2026-12-09: circular no. 36 on when private trading counts as a business ([[estv-circular-36-securities-trading-2012]]) and circular no. 12 on the securities transfer duty ([[estv-circular-12-transfer-duty-2011]]). Read on 2026-12-10: circular no. 25 on funds and their investors ([[estv-circular-25-collective-investment-schemes-2018]]). Also read on 2026-12-10, in part: circular no. 24 of 2017 on funds under the withholding tax and the stamp duties ([[estv-circular-24-collective-investment-schemes-2017]]). Still to read: circular no. 15 on bonds and derivatives, cited by nos. 12 and 24; and the administration's price list (*Kursliste HB*), in which the taxable income of funds is published | 1 | [[etfs-for-european-investors]], [[tax-advantaged-accounts]], [[professional-securities-trading-switzerland]], [[swiss-securities-transfer-duty]] |
| Federal Social Insurance Office: the three-pillar pension system and pillar 3a limits | 1 | [[tax-advantaged-accounts]], [[funded-pensions]] |
| The Federal Act on Stamp Duties. Read on 2026-12-09 in its version of 1 January 2024 ([[swiss-stamp-duties-act-2024]]). Still to read for the question on a broker abroad: the ordinance on stamp duties (SR 641.101), the Banking Act's definition of a bank, and any publication of the administration on the transfer duty later than circular no. 12 of 2011 | 1 | [[swiss-securities-transfer-duty]]: a source that says outright what the statute's wording implies |
| The Federal Act on Direct Federal Tax. Read in part on 2026-12-10 in its version of 2 September 2026 ([[swiss-direct-federal-tax-act-2026]]). Still to read: the Federal Council's ordinance on tied self-provision, for forms and amounts; the federal act that harmonises cantonal taxes, for wealth tax and cantonal income tax; and what the administration publishes on the 2029 change to debt interest | 1 | [[tax-advantaged-accounts]], [[etfs-for-european-investors]], [[leverage]], [[housing-as-an-investment]] |
| Withholding tax, which the owner named on 2026-12-10 as a topic to cover for the most common markets. Read on 2026-12-10: the Federal Act on Withholding Tax, in part ([[swiss-withholding-tax-act-2025]]); the federal overview of treaty limits on foreign taxes, status 1 January 2026 ([[sif-treaty-limits-foreign-taxes-2026]]); the Federal Council's ordinance on crediting foreign taxes at source, version of 1 January 2024 ([[swiss-foreign-tax-credit-ordinance-2024]]); the federal sheet on the effects of the agreement with the United States, status 1 January 2020 ([[sif-usa-treaty-effects-2020]]); Interactive Brokers' pages on tax for customers outside the United States ([[interactive-brokers-tax-pages-2026-12]]); the tax administration's leaflet on the credit, version of October 2020 ([[estv-leaflet-da-m-foreign-tax-credit-2020]]); and the federal sheet on the agreement with Germany, status 1 December 2023, with the leaflet on relief from German tax, of February 2024 ([[sif-germany-treaty-effects-2023]]); the federal sheet on the agreement with the United Kingdom, status 1 January 2025 ([[sif-uk-treaty-effects-2025]]); the federal sheet on the agreement with France, status 1 January 2022 ([[sif-france-treaty-effects-2022]]); the federal sheet on the agreement with the Netherlands, status 1 January 2022 ([[sif-netherlands-treaty-effects-2022]]); the federal sheet on the agreement with Japan, status 1 June 2023 ([[sif-japan-treaty-effects-2023]]); the federal sheet on the agreement with Ireland, status 1 January 2022 ([[sif-ireland-treaty-effects-2022]]); and the federal sheet on the agreement with Luxembourg, status 1 January 2022 ([[sif-luxembourg-treaty-effects-2022]]). With these the owner's list of markets is read for shares held directly. Open, and put to the owner on 2026-12-10 without a fund being named: a source on the fund question itself, which the sheets on Ireland and Luxembourg do not cover: what a fund set up in Ireland or Luxembourg loses to tax at source on the dividends it receives, and whether its own distributions carry a tax there. The audited annual report of one fund set up in Ireland would show the tax withheld on its dividends as a figure; it needs the fund's name and its provider's website allowed in the environment, or the report in the Drive folder. Also open: for Luxembourg, a Luxembourg source on the tax on dividends and the form 901bis (the Luxembourg tax authority, impotsdirects.public.lu, which is not yet allowed in the environment); for Ireland, an Irish source on the dividend withholding tax, on what a non-resident lodges for the exemption and on the time limit for a refund (the Irish tax authority, www.revenue.ie, which is not yet allowed in the environment); for Japan, a Japanese source on which dividends of listed companies carry 15.315 percent, on the surcharge and on the time limit for a refund (the Japanese tax authority, www.nta.go.jp, which is not yet allowed in the environment); for the Netherlands, a Dutch source on the dividend tax and the form IB 92 Universeel (the Dutch tax authority, www.belastingdienst.nl, which is not yet allowed in the environment); for France, a French source on what is deducted from a non-resident individual's dividends with and without the certificate of residence, on the forms and on the addresses (the French tax authority, www.impots.gouv.fr and bofip.impots.gouv.fr, which are not yet allowed in the environment), and the additional agreement in force since 24 July 2025 (on Fedlex); for the United Kingdom, the British tax authority's own guidance on the tax deducted from property companies' distributions, the forms and the time limits, and a source on British stamp duty on share purchases (www.gov.uk); for Germany, a German source on the capital income tax, the reclaim and whether the change announced for 2025 took place (the Federal Central Tax Office, www.bzst.de), and the consultation agreement of 19 December 2022 on the relief procedure, which the administration's page for Germany lists; the Finance Department's Ordinance 1 on the credit with its list of states and rates (SR 672.201.1, on Fedlex); the canton's form DA-1 and its guidance, once the owner names the canton; the leaflet on the additional retention (S-02.142); the agreement with the United States itself (SR 0.672.933.61, on Fedlex) and an American source for the 30 percent, the form and the refund; the Withholding Tax Ordinance (SR 642.211, on Fedlex); and a source on what Ireland and Luxembourg deduct and on what funds set up there lose on the dividends they receive, which would have to come from those states or from fund documents. Updated 2026-12-10 | 1 | [[withholding-tax]], [[etfs-for-european-investors]], [[monthly-index-fund-investing]] |
| Federal Supreme Court decisions on professional securities trading since 2011, starting from those the circular cites (2C_868/2008, 2C_766/2010, 2C_385/2011). Added 2026-12-09 | 1 | [[professional-securities-trading-switzerland]]: whether practice has moved since 2012 |
| The tax administration of the owner's canton: its guidance on professional securities trading and on tax on investment income and wealth. Added 2026-12-09 | 1 | [[professional-securities-trading-switzerland]], [[tax-advantaged-accounts]]: cantonal taxes, which the federal circular does not cover |
| A Swiss broker's price list and tax information, for how the transfer duty reaches a client's statement. Added 2026-12-09 | 1 for its own terms | [[swiss-securities-transfer-duty]] |
| Key information documents and annual reports of the Ireland-domiciled funds the videos name; the US–Switzerland tax treaty summary | 1 | Fund domicile and withholding tax |
| Swiss National Bank data portal; Federal Statistical Office inflation data | 1 | [[inflation-and-cash]] in francs; the tracker |
| SIX: index rules for the Swiss indices and its list of ETFs | 1 | Home-market funds; [[global-diversification]] |
| FINMA: list of authorized institutions; deposit protection rules | 1 | [[interactive-brokers]], [[trading-212]] and broker safety |
| Interactive Brokers. Its website pages and a follow-up set of guides and support answers were read on 2026-12-09 ([[interactive-brokers-website-2026-12]], [[interactive-brokers-support-pages-2026-12]]). Still to read: the customer agreements; the pages per exchange on which order types an exchange handles itself; how a second username for a program is set up and limited; its pages on borrowing shares and on option and futures commissions; the routing reports it files | 1 | [[interactive-brokers]], [[paper-trading]], [[llm-trading-agents]], [[order-book]] |
| The UK Financial Conduct Authority's register entry for Interactive Brokers (U.K.) Limited, and the US regulators' public records of Interactive Brokers LLC. Added 2026-12-09 | 1 | [[interactive-brokers]]: the firm's statements about who regulates and protects an account, checked at the regulator |
| The European rule on key information documents for packaged products, and the Swiss rules on offering foreign funds to private clients. Added 2026-12-09 | 1 | [[etfs-for-european-investors]]: whether a Swiss resident can buy US-listed funds |
| Established Swiss practitioner blogs and comparison sites | 3 | Practical detail, to be checked against the above |

**Second: evidence for what the videos assert.**

| Source | Tier | Fills |
|---|---|---|
| S&P's SPIVA scorecards, including the Europe edition; Morningstar's Active/Passive Barometer (the report Crosshill cites) | 1–2 | [[index-funds]] |
| William Sharpe, "The Arithmetic of Active Management" (1991), free | 2 | [[index-funds]] |
| Hendrik Bessembinder, "Do Stocks Outperform Treasury Bills?" (2018) | 2 | [[stock-return-skew]]: likely the origin of Crosshill's unsourced figures |
| UBS Global Investment Returns Yearbook (Dimson, Marsh and Staunton), summary edition, free | 2 | [[compounding]], [[time-in-the-market]], [[global-diversification]]; includes Switzerland |
| Robert Shiller's online data | 1–2 | [[s-and-p-500-pe-ratio]], [[market-bubbles]] |
| Vanguard research on lump-sum versus regular investing. Shah quotes a result from it in October 2026, without a title ([[nischa-how-to-invest-for-beginners]]) | 2 | [[dollar-cost-averaging]] |
| J.P. Morgan's figures on returns in the year after the S&P 500 closes at a record high, from 1988. Shah quotes them in October 2026 without a title, so the publication has still to be identified ([[nischa-how-to-invest-for-beginners]]). Added 2026-12-25, as the owner agreed | 2–3 | [[time-in-the-market]] |
| Nick Maggiulli, "Just Keep Buying" and his articles. Yang links the article in the description of his January 2025 video ([[yang-stock-market-for-beginners]]); its host is not yet allowed | 3 | The one named and linked source in the beginner videos |
| Morningstar's "Mind the Gap" studies | 2 | [[investor-behaviour]]: fund returns against investor returns |
| Barber and Odean, "Trading Is Hazardous to Your Wealth" (2000), and the studies of day traders' results | 2 | [[technical-analysis]]: the "most traders lose" claims |
| Fama and French, "The Cross-Section of Expected Stock Returns" (1992), and later work on whether the effect has lasted. Added 2026-12-11, as the owner agreed | 2 | [[value-investing]]: the claim in [[rayner-stock-trading-course]] that stocks with a low price-to-book ratio are proven to outperform. No ingested source supports or tests it |
| A published test of candlestick patterns with exact definitions. One candidate, title from memory and to be checked: Marshall, Young and Rose, "Candlestick Technical Trading Strategies: Can They Create Value for Investors?" (2006). Added 2026-12-11 | 2 | [[technical-analysis]] and [[trend-pullback-with-candle-trigger]]: the candle shapes two creators teach as entry triggers, which nothing in the wiki tests |
| John Bogle, "The Little Book of Common Sense Investing"; Burton Malkiel, "A Random Walk Down Wall Street" | 2 | [[index-funds]] |
| William Bernstein, "The Four Pillars of Investing"; David Swensen, "Unconventional Success" | 2 | [[asset-allocation]], [[bonds]] |

**Third: fundamental investing from the primary record.**

| Source | Tier | Fills |
|---|---|---|
| Berkshire Hathaway's shareholder letters and annual reports, free | 1–2 | [[warren-buffett]], [[berkshire-hathaway]], [[value-investing]]; everything Fin Tek attributes to him |
| Benjamin Graham, "The Intelligent Investor", chapters 8 and 20 first | 2 | [[margin-of-safety]] and Mr. Market, which reach the wiki only second-hand |
| Aswath Damodaran's valuation material and data, free | 2 | [[intrinsic-value]] |
| Howard Marks's memos, free | 2–3 | Cycles and risk; a second experienced voice next to Buffett and Grantham |
| GMO's published asset-class forecasts and Grantham's letters | 3 | [[jeremy-grantham]]: his calls in writing, with dates |
| ARK's fund factsheets, prospectus and annual reports | 1 | [[ark-invest]]: the returns, fees and drawdowns the interview leaves out |

**Fourth: systematic and quantitative.** The trader needs this before any strategy page can reach `backtested`.

| Source | Tier | Fills |
|---|---|---|
| Fama and French (1992, 1993); Jegadeesh and Titman (1993); Carhart (1997) | 2 | Factor premia |
| Brock, Lakonishok and LeBaron, "Simple Technical Trading Rules and the Stochastic Properties of Stock Returns" (1992), the paper whose moving-average rule Grimes repeats, and later studies of whether its rules kept working. Added 2026-12-08 | 2 | [[moving-averages]], [[strategy-decay]] |
| Asness, Moskowitz and Pedersen, "Value and Momentum Everywhere" (2013); Hurst, Ooi and Pedersen on a century of trend following | 2 | Momentum and trend, with tests |
| Antti Ilmanen, "Expected Returns" | 2 | Return sources across asset classes |
| Harvey, Liu and Zhu on the multiplicity of published factors; Bailey and López de Prado, "The Deflated Sharpe Ratio" | 2 | How backtests mislead |
| Robert Carver, "Systematic Trading"; Ernest Chan, "Quantitative Trading" | 2 | Building and sizing a rule-based system as an individual |
| Kenneth French's data library, free | 1–2 | Data for testing |

**Fifth: options and derivatives.**

| Source | Tier | Fills |
|---|---|---|
| The options clearing house's risk disclosure document; exchange education material from Cboe and Eurex | 1 | Contract mechanics and risks |
| Sheldon Natenberg, "Option Volatility and Pricing"; John Hull, "Options, Futures, and Other Derivatives" | 2 | Pricing and volatility |
| Euan Sinclair, "Volatility Trading" | 2 | Whether and how option strategies earn a premium |

**Sixth: short-term trading, tested.**

| Source | Tier | Fills |
|---|---|---|
| Lo, Mamaysky and Wang, "Foundations of Technical Analysis" (2000); Park and Irwin's survey of technical-analysis studies (2007) | 2 | [[technical-analysis]]; the first is the candidate test of the shapes on [[classical-chart-patterns]] |
| Adam Grimes, "The Art and Science of Technical Analysis" | 2 | The book behind one ingested interview |
| Jack Schwager, "Unknown Market Wizards", the chapter on Peter Brandt. Added 2026-12-08 | 2 | [[peter-brandt]]'s record as reported by an author who is not a trading creator. It would decide whether his interview can move to tier 2 |
| Peter Brandt, "Diary of a Professional Commodity Trader". Added 2026-12-08 | 2–3 | His own account of his trades over a period, and the rules he withholds in the interview. See [[classical-chart-patterns]] |
| Edwards and Magee, "Technical Analysis of Stock Trends"; Richard Schabacker, "Technical Analysis and Stock Market Profits". Added 2026-12-08 | 2 | The books the classical chart patterns come from |
| European regulators' required disclosures of the share of retail accounts that lose money on leveraged products | 1 | Retail outcomes |
| FTC v. Warrior Trading: complaint and order (2022). Read 2026-12-08: [[ftc-v-warrior-trading-2022]] | 1 | How trading courses are sold. See [[finance-video-red-flags]] and [[ross-cameron]] |
| Barber, Lee, Liu and Odean, "Do Day Traders Rationally Learn About Their Ability?" (2014); Garvey and Murphy, "The Profitability of Active Stock Traders" (2005); Jordan and Diltz, "The Profitability of Day Traders" (2003). Added 2026-12-08 | 2 | [[day-trading]]: the three studies of day traders' results that Warrior Trading's own disclaimer cites, as quoted in the FTC's complaint |
| The study of New York taxi drivers' daily earnings goals that Cameron's book retells from Annie Duke's "Quit". The book does not name it, so it has to be identified first. Added 2026-12-08 | 2 | [[investor-behaviour]]: daily targets and when people stop |
| Research on what traders do after a loss: Odean, "Are Investors Reluctant to Realize Their Losses?" (1998); Coval and Shumway, "Do Behavioral Biases Affect Prices?" (2005), on professional traders' risk-taking after a losing morning. Added 2026-12-09 | 2 | [[investor-behaviour]]: chasing a loss within a day, measured instead of told |
| US exchange and regulator rules on trading halts, including the "limit up limit down" mechanism Cameron describes. Added 2026-12-08 | 1 | [[order-types]]: why a stop does not hold through a halt |
| US regulator material on how orders are routed and executed: investor guidance on trade execution, the rule on best prices across venues, and the routing reports brokers must publish. Added 2026-12-09 | 1 | [[order-book]], [[investment-industry-incentives]]: Cameron's claims about routing and about what a broker gains from it |
| Larry Harris, "Trading and Exchanges: Market Microstructure for Practitioners" (2003). Added 2026-12-09 | 2 | [[order-book]]: spreads, market makers, routing and hidden orders from a textbook instead of a course seller |
| SEC, "Day Trading: Your Dollars at Risk" (2005); FINRA's day-trading risk disclosure statement (Rule 2270) and its pattern day trading rule. Added 2026-12-08 | 1 | [[day-trading]]: the regulators' statements the FTC's complaint quotes, at first hand |
| FINRA's regulatory notice and rule text on replacing the day-trading margin requirements with intraday margin standards, with the dates of the transition. Added 2026-12-09 | 1 | [[day-trading]], [[leverage]]: the rule itself in place of one broker's summary of it |

**Seventh: data for the tracker.**

| Source | Tier | Fills |
|---|---|---|
| FRED, the ECB data portal, the SNB data portal, the BIS | 1 | Rates, inflation, credit: the tracker's macro series |
| S&P index methodology and factsheets; Cboe's VIX methodology; FINRA margin statistics | 1 | [[s-and-p-500-top-10-weight]], [[buffett-indicator]], [[leverage]] |

**Added by the lint of 19 December 2026.** What the pages named in the last column now say they lack.

| Source | Tier | Fills |
|---|---|---|
| The Federal Act on Direct Federal Tax in its version of 1 January 2027, Art. 33 and 36, on Fedlex | 1 | [[professional-securities-trading-switzerland]]: the page says this version was not captured |
| The federal ordinance on tax-favoured retirement saving, pillar 3a (BVV 3), on Fedlex | 1 | [[tax-advantaged-accounts]], [[funded-pensions]]: what stands in Switzerland for the tax-sheltered account of the creator videos |
| Berkshire Hathaway's latest annual report, on the company's own site | 1 | [[berkshire-hathaway]], [[warren-buffett]]: who runs the company now, and the share's return since 2014 |
| Interactive Brokers' own pages on listed options: contract terms, commissions and the permissions an account needs | 1 | [[options]], [[interactive-brokers]]: how a private investor buys an option and what it costs |
| Dalbar's yearly study of investor returns, read first-hand with its method | 3 | [[investor-behaviour]]: the gap between a fund's return and its investors', known here only as Malkiel retells it |
| Research on the yearly cost of owning a home, which economists call the user cost of housing | 2 | [[housing-as-an-investment]]: whether the creators' 5% and 8.71% rules count what the research counts |
| Research on how large a cash reserve households have needed, and on repaying debt before investing | 2 | [[financial-order-of-operations]]: the page rests on tier 4 videos and one letter with a stake |

### After the research stretch of 25 December 2026

The stretch read 81 sources; the log lists them wave by wave. Of the suggestions above it filled these: the Swiss rules of pension saving and the pillar 3a ceilings, the frame for cantonal taxes with an overview of the wealth tax, research on factors and trend following, first sources on futures, on deposit protection and on spending in retirement, and tested versions of buying after a fall. The lists below are what is left. Titles that are not ingested sources are suggestions from general knowledge (unsourced), as on the rest of this page.

**Wanted in the Drive folder.** Sources that could not be obtained by script from a lawful copy. Each would be read once a copy is in the folder.

| Source | Why it was not obtained | Fills |
|---|---|---|
| Merton's and Scholes's prize lectures of 1997 | The copies on the prize site are scans without text | [[options]] |
| Sharpe, "Mutual Fund Performance", 1966 | The copy on his Stanford site is a scan without text | [[index-funds]]: a fund study at first hand |
| Sharpe, "The Arithmetic of Investment Expenses", 2013 | Its host is not allowed | [[index-funds]], [[compounding]] |
| Frazzini, Kabiller and Pedersen, "Buffett's Alpha"; Asness, Moskowitz and Pedersen, "Value and Momentum Everywhere"; Moskowitz, Ooi and Pedersen, "Time Series Momentum" | The publisher's site returns a two-page summary only | [[factor-premia]], [[trend-following-and-breakouts]], [[berkshire-hathaway]] |
| Harvey, Liu and Zhu, "… and the Cross-Section of Expected Returns"; Bailey and López de Prado, "The Deflated Sharpe Ratio"; McLean and Pontiff, "Does Academic Research Destroy Stock Return Predictability?" | Not found on an allowed host | [[backtesting-pitfalls]], [[strategy-decay]] |
| Bengen, "Determining Withdrawal Rates Using Historical Data", 1994; Cooley, Hubbard and Walz, the Trinity study, 1998 | Not found on an allowed host | [[retirement-withdrawal-rates]]: the origin of the 4% rule |
| Greenwood and Shleifer, "Expectations of Returns and Expected Returns", 2014 | Not found on an allowed host | [[market-efficiency-and-return-predictability]] |
| Tetlock, "Expert Political Judgment", the book | A book | [[expert-forecasts]]: the figures behind the talk |
| Siegel, "Stocks for the Long Run"; Dimson, Marsh and Staunton, "Triumph of the Optimists" | Books | [[long-run-asset-returns]]: a second long-run dataset |
| Interviews with Charles Ellis, Edward Thorp, Antti Ilmanen and Kenneth French; Taleb's second talk at Google | No captions could be downloaded | [[index-funds]], [[position-sizing]], [[factor-premia]] |
| The US regulator's complaints against two further sellers of trading courses | The addresses found returned errors; the regulator's case pages were not tried | [[investment-industry-incentives]] |
| Berkshire Hathaway's annual report for 2025, as a PDF | Read and captured as text; the file is larger than the Drive connector accepts | The original beside [[berkshire-annual-report-2025]] |

**Swiss texts still to read.** On hosts already allowed unless noted: the ordinance to the vested benefits act; the banking ordinance; Art. 17 to 19 of the Intermediated Securities Act; the Financial Institutions Act; the ordinance to the fund act; Art. 21 of the old-age insurance act for the reference age; Art. 331d and 331e of the Code of Obligations; the ordinance to the Withholding Tax Act; other overviews of the tax authorities' series (income tax, tax rates and multipliers, withholding tax, stamp duties) with its canton sheets; and the owner's canton's tax act once the canton is known. On hosts not yet allowed: the supervisor's list of foreign funds approved for offer in Switzerland, the deposit insurance scheme's own rules, and the Federal Social Insurance Office's pages on the three pillars.

**Hosts that would open the most** (which hosts are allowed is the owner's decision): `www.nber.org` and `arxiv.org` for working papers; `www.federalreserve.gov`, `www.newyorkfed.org`, `www.bis.org`, `www.snb.ch` and `www.ecb.europa.eu` for central bank research and data notes; `www.finma.ch` and `www.bsv.admin.ch` for Swiss supervision and pensions; `www.esma.europa.eu` for European fund costs and retail loss statistics; `images.aqr.com` for the full text of AQR's journal articles; `www.gutenberg.org` for books in the public domain.

**What to read next, by gap** (unsourced suggestions):

| Gap | Sources | Tier |
|---|---|---|
| No study of funds sold in Europe | The European securities regulator's yearly report on the costs and performance of retail investment products; the SPIVA Europe scorecard | 1 and 3 |
| What private buyers of options earn | Bryzgalova, Pavlova and Sikorskaya on retail option trading; de Silva, Smith and So, "Losing is Optional"; the clearing house's disclosure document on the risks of standardised options | 2 and 1 |
| Day trading outside Taiwan | Chague, De-Losso and Giovannetti, "Day Trading for a Living?" (Brazil); the European regulator's figures on retail losses in contracts for difference | 2 and 1 |
| The original factor studies | Fama and French 1993; Jegadeesh and Titman 1993; Carhart 1997; Kenneth French's data library and its notes | 2 |
| Data definitions for the tracker's five indicators | The series notes of the sources that publish Treasury yields, Shiller's own data page and its description, and the Swiss National Bank's data portal. Where price data comes from stays the owner's decision | 1 |
| Forecasts investors meet | Studies of strategists' year-end index targets, analysts' earnings forecasts and economists' recession forecasts | 2 |
| Swiss housing and banks | The Swiss National Bank's financial stability report; the statistical office's rent and price series; the supervisor's report on the events of March 2023 | 1 |
| Books, through the Drive folder | Graham, "The Intelligent Investor"; Bogle, "Common Sense on Mutual Funds"; Ellis, "Winning the Loser's Game"; Swensen, "Unconventional Success"; Ilmanen, "Expected Returns"; Pedersen, "Efficiently Inefficient"; Carver, "Systematic Trading"; Natenberg, "Option Volatility and Pricing"; Thorp, "A Man for All Markets" | 2 and 3 |

## Gaps

- This page is a reading list from general knowledge. Each item needs to be located and ingested before anything it says enters the wiki.
- The network of this cloud environment reaches only the hosts the owner has allowed: on 2026-12-17 YouTube, one trader's blog, the sites of two regulators, one broker, the Swiss federal administration, and nine sites of authors and publishers of research. Anything else comes through the Drive folder or needs its host added.
- The order above is Claude's judgment of what repairs the most. The owner's priorities may differ.
