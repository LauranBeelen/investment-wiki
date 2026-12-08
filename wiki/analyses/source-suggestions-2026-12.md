---
type: analysis
title: Source suggestions, December 2026
question: "Which of Karpathy's videos are relevant, who else has ideas like his, which videos from the five channels are worth reading, and which sources should the wiki ingest next?"
tags: [sources, reading-list, method, gaps]
created: 2026-12-08
updated: 2026-12-08
---

# Source suggestions, December 2026

## Question

The owner asked four things while the first batch was being ingested: which videos on Andrej Karpathy's channel matter for this wiki, who else works with similar ideas, what to take from five trading and finance channels, and which sources Claude would suggest ingesting.

## Answer

- **Karpathy.** Three of his 17 videos are relevant and all three are ingested. The method itself is in his written note, not in any video.
- **Channels.** The five channels hold about 4,200 videos and 1,270 hours. Ingesting them whole would fill the wiki with tier 4 material. Eighteen videos were shortlisted; 13 have transcripts and are queued, waiting for the owner to confirm or trim the list.
- **What to ingest next.** The first batch gave the wiki its vocabulary and almost no evidence: 17 of its 23 videos are tier 4. The most useful additions are primary and tier 2 sources for the claims the videos repeat, and Swiss sources, where the wiki is empty.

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
| Method | Karpathy's note and three talks. See [[llm-wiki-pattern]] | 3 | Current security guidance; measured error rates |

### Karpathy's channel

Listed on 2026-12-07: 17 videos.

| Video | Length | Status |
|---|---|---|
| "[1hr Talk] Intro to Large Language Models" (2023-11-23) | 0:59 | Ingested: [[karpathy-intro-to-llms]] |
| "Deep Dive into LLMs like ChatGPT" (2025-02-05) | 3:31 | Ingested: [[karpathy-deep-dive-into-llms]] |
| "How I use LLMs" (2025-02-27) | 2:11 | Ingested: [[karpathy-how-i-use-llms]] |
| The other 14: code-along lessons on building neural networks and language models, and a few image-generation clips | | Not relevant: they teach how to build models, not how to use one for research |

His recommendations for a wiki like this one are in the note [[karpathy-llm-wiki]]. How this wiki follows it, and what it adds, is on [[llm-wiki-pattern]].

### People with related ideas (unsourced)

None of these is ingested. They are pointers from general knowledge, for the owner to pick from.

| Who or what | The idea | Why it is relevant here |
|---|---|---|
| Vannevar Bush, "As We May Think" (1945) | The Memex: a private store of documents joined by trails of links | Karpathy names it as the ancestor of his pattern |
| Niklas Luhmann's Zettelkasten; Sönke Ahrens, "How to Take Smart Notes" | Small notes, each on one idea, densely linked | The human-maintained version of concept pages |
| Andy Matuschak, "evergreen notes" | Notes written to be revised and reused over years | The standard for a page that improves with each source |
| Tiago Forte, "Building a Second Brain" | Capture, organize, distill, express | A popular workflow for the same goal, without a model |
| Steph Ango, "File over app" | Keep knowledge in plain files you own | Why the wiki is Markdown in git and not a hosted tool |
| Simon Willison's blog | Working notes in public; much of the plain-language writing on prompt injection | Directly relevant to [[prompt-injection]] and the trader |
| qmd by Tobi Lütke | Local search over Markdown | The search tool Karpathy suggests once the index is not enough |
| Microsoft's GraphRAG | A model builds a knowledge graph from documents and answers from it | The "knowledge graph" variant; heavier machinery for larger collections |
| Google's NotebookLM | Upload sources and question them | The retrieval approach that Karpathy contrasts his pattern with |
| Wikipedia's content policies (verifiability, no original research) | Every claim traceable; synthesis kept apart | The discipline behind this wiki's citation and "three voices" rules |
| Gwern Branwen's site | Long-lived essays with stated confidence and dated revisions | A model for marking how sure a page is |

Community write-ups of Karpathy's note that a web search turned up, not read: a tooling collection at github.com/ScrapingArt/Karpathy-LLM-Wiki-Stack, notes at ronancodes.github.io/llm-wiki, and an article on dev.to.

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
| [[rayner-cesar-alvarez-interview]] | 2:00 | A system tester on which rules survive testing; closest to the systematic approach |
| [[rayner-adam-grimes-interview]] | 2:06 | A trader who writes about the statistics behind chart patterns |
| [[rayner-peter-brandt-interview]] | 2:16 | A veteran chart trader on risk and on how often he is wrong |
| [[rayner-stock-trading-course]] | 1:37 | The channel's full beginner course, as a statement of what is taught |
| [[trading-channel-day-trading-strategy]] | 0:45 | One complete rule set, which could become a strategy page to test |
| [[cameron-how-to-day-trade-audiobook]] | 4:31 | His whole method in one place, as a book reading |
| [[cameron-level-2-market-data]] | 0:55 | Order-book mechanics; relevant to how orders fill |
| [[cameron-biggest-red-day]] | 1:02 | A loss, described by the trader; rare in this genre |
| [[cameron-why-i-make-youtube-videos]] | 1:00 | His own account of the conflict of interest |
| [[yang-stock-market-for-beginners]] | 0:52 | The channel's main guide; probably repeats what is already here |
| [[yang-renting-vs-buying]] | 0:15 | One explicit rule for [[housing-as-an-investment]] |
| [[nischa-financial-literacy-54-minutes]] | 0:55 | Her summary of the checklist; probably repeats what is already here |
| [[nischa-how-to-invest-for-beginners]] | 0:19 | Her October 2026 guide; a check on whether her advice moved |

Shortlisted but not captured, because YouTube returned no captions for them: The Trading Channel's technical-analysis course, candlestick guide and chart-pattern guide; Rayner Teo's technical-analysis course; Ross Cameron's technical-analysis guide.

Left out on purpose: forex courses (outside the wiki's scope), daily trade recaps, "how I turned $X into $Y" challenge videos, and equipment and platform reviews.

**A caution on Warrior Trading.** A web search on 2026-12-08 found that the US Federal Trade Commission settled with Warrior Trading and Ross Cameron in April 2022. The FTC alleged that the company's earnings claims were misleading and that most customers lost money; the settlement included a $3 million judgment and a bar on unsubstantiated earnings claims. The company's own statement says the settlement concerns disclaimers and that the truth of Cameron's results was not in question. These are search results, not an ingested source: the FTC's complaint and order are public and would be a tier 1 source worth ingesting before the channel's videos are read (ftc.gov, "FTC v. Warrior Trading"). Until then the channel's result claims should be read with that in mind.

### Suggested sources (unsourced)

Ordered by how much each would repair. Tier is the tier the source would probably get. "Free" means published openly by its author or institution; books would go into the Drive folder.

**First: Switzerland.** Nothing in the wiki covers the owner's own case.

| Source | Tier | Fills |
|---|---|---|
| Federal Tax Administration (ESTV): circulars on the taxation of collective investment schemes and on when private trading counts as a business; the official price list of taxable values | 1 | [[etfs-for-european-investors]], [[tax-advantaged-accounts]], and the tax position of an automated trader |
| Federal Social Insurance Office: the three-pillar pension system and pillar 3a limits | 1 | [[tax-advantaged-accounts]], [[funded-pensions]] |
| Federal act and guidance on stamp duty on securities transactions | 1 | Trading costs for a Swiss resident |
| Key information documents and annual reports of the Ireland-domiciled funds the videos name; the US–Switzerland tax treaty summary | 1 | Fund domicile and withholding tax |
| Swiss National Bank data portal; Federal Statistical Office inflation data | 1 | [[inflation-and-cash]] in francs; the tracker |
| SIX: index rules for the Swiss indices and its list of ETFs | 1 | Home-market funds; [[global-diversification]] |
| FINMA: list of authorized institutions; deposit protection rules | 1 | [[interactive-brokers]], [[trading-212]] and broker safety |
| Interactive Brokers: fee schedule, the entity that serves Swiss residents, API and paper-trading documentation | 1 | [[interactive-brokers]], [[llm-trading-agents]] |
| Established Swiss practitioner blogs and comparison sites | 3 | Practical detail, to be checked against the above |

**Second: evidence for what the videos assert.**

| Source | Tier | Fills |
|---|---|---|
| S&P's SPIVA scorecards, including the Europe edition; Morningstar's Active/Passive Barometer (the report Crosshill cites) | 1–2 | [[index-funds]] |
| William Sharpe, "The Arithmetic of Active Management" (1991), free | 2 | [[index-funds]] |
| Hendrik Bessembinder, "Do Stocks Outperform Treasury Bills?" (2018) | 2 | [[stock-return-skew]]: likely the origin of Crosshill's unsourced figures |
| UBS Global Investment Returns Yearbook (Dimson, Marsh and Staunton), summary edition, free | 2 | [[compounding]], [[time-in-the-market]], [[global-diversification]]; includes Switzerland |
| Robert Shiller's online data | 1–2 | [[s-and-p-500-pe-ratio]], [[market-bubbles]] |
| Vanguard research on lump-sum versus regular investing | 2 | [[dollar-cost-averaging]] |
| Nick Maggiulli, "Just Keep Buying" and his articles | 3 | The one named source in the beginner videos |
| Morningstar's "Mind the Gap" studies | 2 | [[investor-behaviour]]: fund returns against investor returns |
| Barber and Odean, "Trading Is Hazardous to Your Wealth" (2000), and the studies of day traders' results | 2 | [[technical-analysis]]: the "most traders lose" claims |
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
| Lo, Mamaysky and Wang, "Foundations of Technical Analysis" (2000); Park and Irwin's survey of technical-analysis studies (2007) | 2 | [[technical-analysis]] |
| Adam Grimes, "The Art and Science of Technical Analysis" | 2 | The book behind one queued interview |
| European regulators' required disclosures of the share of retail accounts that lose money on leveraged products | 1 | Retail outcomes |
| FTC v. Warrior Trading: complaint and order (2022) | 1 | How trading courses are sold. See [[finance-video-red-flags]] |

**Seventh: data for the tracker and method sources.**

| Source | Tier | Fills |
|---|---|---|
| FRED, the ECB data portal, the SNB data portal, the BIS | 1 | Rates, inflation, credit: the tracker's macro series |
| S&P index methodology and factsheets; Cboe's VIX methodology; FINRA margin statistics | 1 | [[s-and-p-500-top-10-weight]], [[buffett-indicator]], [[leverage]] |
| Vendor documentation on agent security and prompt injection; the OWASP list of risks for LLM applications | 1–2 | [[prompt-injection]], [[llm-trading-agents]] |

## Gaps

- This page is a reading list from general knowledge. Each item needs to be located and ingested before anything it says enters the wiki.
- The network of this cloud environment allows only YouTube and package registries. Papers and official sites have to come through the Drive folder, or their hosts have to be added to the allowed list.
- The order above is Claude's judgment of what repairs the most. The owner's priorities may differ.
