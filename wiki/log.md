---
type: meta
title: Log
created: 2026-12-07
updated: 2026-12-10
---

# Log

## [2026-12-07] setup | Wiki scaffold created

Schema (`CLAUDE.md`), page templates, index, overview and the lint tool. No sources ingested yet.

## [2026-12-07] schema | Swiss tax residence and raw file names

- The owner is tax resident in Switzerland. Pages note where a source assumes another country, and Swiss rules are listed as gaps until a source covers them.
- Raw captures are named `<source-slug>-raw.md` so they never share a name with their source page.

## [2026-12-07] ingest | Larry Fink's 2026 Annual Chairman's Letter to Investors

- Source: [[fink-2026-chairmans-letter]], tier 3, strong conflict of interest. PDF in Drive, full text in `raw/letters/`.
- New concepts: [[time-in-the-market]], [[capital-market-participation]], [[funded-pensions]], [[tokenization]], [[systematic-investing]], [[ai-infrastructure-buildout]], [[economic-self-reliance]].
- New entities: [[blackrock]], [[s-and-p-500]].
- [[overview]] rewritten around this first source.
- No strategy or indicator pages: the letter states no testable rules and defines no series to track.
- No contradictions, since this is the first source.

## [2026-12-07] schema | Video sources, batch ingest, method scope

- Scope now includes method and tooling: the LLM wiki pattern, what language models can be trusted with, and LLM agents.
- Credibility rules for video and podcast sources: creator content is tier 4; titles and descriptions belong to the uploader; a script in someone's voice is never cited as that person; videos that repeat one another count once.
- Batch ingest workflow added. Whole channels are listed, shortlisted and queued, not ingested.
- Fetching: every route out of the container is limited to the allowed hosts. `tools/youtube_capture.py` added for YouTube captions.
- Lint reading pass now also looks for pages that should link to each other and for claims resting on tier 4 sources alone.

## [2026-12-08] ingest | First video batch: 23 YouTube videos and Karpathy's LLM wiki note

- Sources: a 19-video playlist supplied by the owner, three talks from Andrej Karpathy's channel, one trading glossary video, and Karpathy's "LLM Wiki" gist. Captions and the gist text are in `raw/`.
- Tiers: one tier 2 ([[buffett-lecture-investor-center]], for Buffett's own words), six tier 3 ([[doac-grantham-bubble-warning]], [[doac-cathie-wood-interview]], [[karpathy-llm-wiki]] and Karpathy's three talks), seventeen tier 4.
- One video is not what its title says: [[insider-whales-buffett-portfolio-2026]] is a script in Buffett's voice, not a recording. See [[buffett-videos-compared]].
- New concepts, foundations: [[financial-order-of-operations]], [[budget-rules]], [[inflation-and-cash]], [[compounding]], [[tax-advantaged-accounts]], [[index-funds]], [[etfs-for-european-investors]], [[dollar-cost-averaging]], [[asset-allocation]], [[bonds]], [[order-types]], [[housing-as-an-investment]].
- New concepts, markets: [[investor-behaviour]], [[global-diversification]], [[stock-return-skew]], [[market-bubbles]], [[disruptive-innovation-investing]], [[investment-industry-incentives]].
- New concepts, fundamental and trading: [[value-investing]], [[intrinsic-value]], [[margin-of-safety]], [[leverage]], [[technical-analysis]].
- New concepts, method: [[llm-wiki-pattern]], [[llm-capabilities-and-limits]], [[prompt-injection]], [[llm-trading-agents]], [[finance-video-red-flags]].
- New entities: [[warren-buffett]], [[berkshire-hathaway]], [[jeremy-grantham]], [[cathie-wood]], [[ark-invest]], [[andrej-karpathy]], [[mark-tilbury]], [[nischa-shah]], [[humphrey-yang]], [[interactive-brokers]], [[trading-212]], [[diary-of-a-ceo]].
- First strategy page: [[monthly-index-fund-investing]], status `idea`.
- First indicator pages: [[s-and-p-500-pe-ratio]], [[buffett-indicator]], [[s-and-p-500-top-10-weight]]. None has a data source yet.
- Analyses: [[beginner-investing-videos-compared]], [[grantham-versus-wood-on-valuation]], [[buffett-videos-compared]].
- Extended: [[time-in-the-market]], [[s-and-p-500]], [[ai-infrastructure-buildout]]. [[overview]] rewritten.
- Contradictions with what the wiki said before: [[time-in-the-market]] rested on the Fink letter's "missing the best days" figure. Buffett's lecture and the Grantham interview describe long periods with no price gain, which the page now sets against it.
- Conflicts marked between new sources: Grantham against Wood on valuation; creators against Buffett and Grantham on whether long holding periods always pay; chart tools against Buffett's method; Crosshill against Shah on property returns.
- Crypto claims in the Wood, Tilbury and Shah videos stay on the source pages, as crypto is out of scope.

## [2026-12-08] query | Which sources next, and what to take from five channels

- Filed as [[source-suggestions-2026-12]].
- Karpathy's channel: three of 17 videos are relevant; all three ingested.
- Five channels inventoried (about 4,200 videos, 1,270 hours). Eighteen videos shortlisted; 13 captured and queued; five returned no captions.
- A web search found a 2022 FTC settlement with Warrior Trading over earnings claims. Recorded as a pointer to a tier 1 source, not as a wiki fact.
- Reading list of suggested sources by priority, all from general knowledge and marked as such. Switzerland first.

## [2026-12-08] schema | Method notes moved out of the wiki

- The owner pointed out that Karpathy's note and talks were meant to guide how the wiki is built, not to be filed in it. The first batch had filed them as four source pages, three concept pages and an entity page, and had added "method and tooling" to the scope without proposing it.
- Moved to `docs/method/`, with their raw captures: the notes on Karpathy's gist and three talks, `llm-wiki-pattern`, `llm-capabilities-and-limits`, `prompt-injection` and `andrej-karpathy`. A new `method-notes` page lists them and holds the list of Karpathy's videos and of people with related ideas. Links to those pages in earlier log entries now lead there.
- `CLAUDE.md`: the "method and tooling" scope line is removed. Material about building the knowledge base is stated to be outside the wiki, and `docs/method/` is in the layout table.
- `tools/wiki_lint.py` now reports any wiki page that links to a docs note, and checks docs notes for broken links only.
- The wiki now rests on 21 sources: one tier 2, three tier 3, seventeen tier 4.
- [[ai-infrastructure-buildout]]: Karpathy's asides on GPU demand, training costs and Nvidia's value are removed, since his lectures are no longer wiki sources. The page lists training cost as a gap.
- [[llm-trading-agents]] stays in the wiki, resting on its one creator tutorial. Two points that came from the method notes are now marked `(unsourced)`. It is listed under Trading in [[index]].
- [[finance-video-red-flags]] stays in the wiki. [[source-suggestions-2026-12]] keeps only the questions about investing sources.
- Closing the first batch: every ingested source page's "Feeds into" list is rebuilt from the pages that cite it. Two wordings the transcripts do not support are corrected, on [[nischa-changing-how-i-invest]] and [[monthly-index-fund-investing]].

## [2026-12-08] schema | Ingest one source at a time, with a note to the owner first

- Agreed with the owner: each source is read on its own, and the owner gets a note on its takeaways, proposed tier, conflicts of interest and contradictions before any page is filed. Batches only on request.
- `CLAUDE.md`, "Ingest": the note is now step 3. A confirmed shortlist is read one source at a time.
- The owner chose the first three queued sources to read: [[rayner-cesar-alvarez-interview]], [[rayner-adam-grimes-interview]], [[rayner-peter-brandt-interview]]. The other ten stay queued.

## [2026-12-08] ingest | Trading Strategies That Work (With Cesar Alvarez)

- Source: [[rayner-cesar-alvarez-interview]], a two-hour interview by Rayner Teo, uploaded 2024-02-19. Tier 3 for the guest's own statements. First source read under the one-at-a-time process; the owner saw a takeaways note first and confirmed the tier, the emphasis and a short page on volatility funds.
- Emphasis, as agreed: testing discipline and strategy decay. The guest's named products are recorded as descriptions only, since he withholds their rules.
- New concepts: [[backtesting-pitfalls]], [[strategy-decay]], [[mean-reversion-trading]], [[trend-following-and-breakouts]], [[position-sizing]], [[short-selling]], [[volatility-funds]].
- New entities: [[cesar-alvarez]], [[larry-connors]], [[rayner-teo]].
- New strategy page: [[strategy-rotation-by-recent-performance]], status `idea`.
- Extended: [[systematic-investing]] (now two pictures: an asset manager and one trader), [[technical-analysis]], [[order-types]], [[llm-trading-agents]], [[time-in-the-market]], [[finance-video-red-flags]], [[investment-industry-incentives]], [[overview]].
- Contradictions with what the wiki said before, both marked with conflict callouts: on [[order-types]], a stop on every position (Herk) against stops that hurt mean reversion (Alvarez); on [[time-in-the-market]], "timing fails" (Fink, creators) against timing that helps if "halfway right" (Alvarez).
- Conflicts of interest recorded: the guest sells signals for the strategies discussed and tests strategies for pay; the host is his client. No result is shown anywhere in the interview.
- Twelve sources remain queued. Next: [[rayner-adam-grimes-interview]].

## [2026-12-08] ingest | Queued: six articles from Adam Grimes's blog

- The owner allowed the host `www.adamhgrimes.com`. The address without `www` is not allowed and is not needed.
- Captured with the new `tools/article_capture.py` and queued: [[grimes-200-day-moving-average]], [[grimes-moving-averages-digging-deeper]], [[grimes-death-cross]], [[grimes-death-and-golden-crosses]], [[grimes-testing-fibonacci-part-1]], [[grimes-fibonacci-conclusions-part-2]]. Reasons are in [[source-suggestions-2026-12]].
- Not captured: the 24 chart and table images in these articles. They sit on `storage.ghost.io`, which the environment does not allow.
- Nothing read or filed yet. [[rayner-adam-grimes-interview]] is read and waits for the owner's reply to the takeaways note.
- Eighteen sources are now queued.

## [2026-12-08] setup | Image host for the Grimes articles allowed

- `storage.ghost.io` is now on the environment's allowed hosts, so the 24 chart and table images in the six queued Grimes articles can be opened when each article is read. Checked with one table image from [[grimes-200-day-moving-average]], which was legible.
- The images stay on their host. Binaries are not committed; figures taken from an image are written onto the source page at ingest.

## [2026-12-08] ingest | The Art And Science Of Technical Analysis (With Adam Grimes)

- Source: [[rayner-adam-grimes-interview]], a two-hour interview by Rayner Teo, recorded 2023-11-14 and uploaded 2023-12-06. Tier 3 for the guest's own statements. The owner saw a takeaways note first and confirmed the tier and the scope.
- Scope, as agreed: the four patterns go on one descriptive page and get no strategy pages, because the guest says exact rules cannot be given. His course is recorded as a conflict of interest, with a few sentences on its card drill.
- New concepts: [[price-action-patterns]], [[discretionary-trading]], [[day-trading]].
- New entity: [[adam-grimes]].
- Extended: [[technical-analysis]] (a table of the tools he says failed his tests), [[trend-following-and-breakouts]], [[order-types]], [[position-sizing]], [[systematic-investing]], [[strategy-decay]], [[backtesting-pitfalls]], [[finance-video-red-flags]], [[investment-industry-incentives]], [[larry-connors]], [[rayner-teo]], [[overview]].
- Contradictions marked with conflict callouts: on [[technical-analysis]], creator videos that teach moving averages and Fibonacci levels against his statement that his tests found no edge in either; on [[discretionary-trading]], judgment (Grimes) against coded rules (Alvarez). The existing callout on [[order-types]] gained him as a third voice on stops.
- Not a contradiction, and recorded as a distinction: Alvarez's 200-day average is a switch for the whole market, where Grimes speaks of a level to buy at.
- Conflicts of interest recorded: he sells courses and price levels and presents a course during the interview; the host names him as an influence. No test or record is shown.
- A correction to the takeaways note: the course presentation runs about ten minutes, not nine.
- Seventeen sources remain queued. Next: the six articles from his blog, read as two groups at the owner's request, moving averages first.

## [2026-12-08] ingest | Four articles on moving averages from Adam Grimes's blog

- Sources, read as one group at the owner's request: [[grimes-death-cross]], [[grimes-death-and-golden-crosses]], [[grimes-200-day-moving-average]], [[grimes-moving-averages-digging-deeper]]. All tier 3, as confirmed by the owner after a takeaways note. Their tables are images; the figures were read from the image host on this date and written onto the source pages.
- New concept: [[moving-averages]], which gathers the uses of the tool and these tests, with a synthesis.
- Extended: [[technical-analysis]], [[trend-following-and-breakouts]], [[mean-reversion-trading]] (the wiki's first numbers for a trading rule), [[backtesting-pitfalls]] (method lessons), [[strategy-decay]] (a published rule before and after), [[adam-grimes]], [[price-action-patterns]], [[overview]].
- Contradictions marked: on [[moving-averages]], Alvarez's 200-day switch against Grimes's "no strong effect", left open because Grimes's table does not test the switch and leans its way; on [[trend-following-and-breakouts]], whether trend rules work on single stocks. The conflict on [[technical-analysis]] over averages as levels now has tests behind one side.
- The wiki's own reading is kept under a "Synthesis" heading on [[moving-averages]]: "not statistically significant" is not "no effect", and the table's volatility gap is not discussed by its author.
- The alias "200-day moving average" moved from [[trend-following-and-breakouts]] to [[moving-averages]].
- Added to the suggested sources: the 1992 paper by Brock, Lakonishok and LeBaron that one post repeats a rule from.
- Tool: `tools/check_locators.py` now also checks paragraph numbers cited from captured articles.
- Thirteen sources remain queued. Next: the two Fibonacci articles from the same blog.

## [2026-12-08] schema | Capture tool leaves out images embedded as data

- One image in [[grimes-testing-fibonacci-part-1]] is embedded in the page as text (a data address), and the first capture copied its 117,000 characters into the raw file. `tools/article_capture.py` now writes a one-line marker for such an image instead.
- The raw file for that article was captured again with the corrected tool. This is the one case so far of a raw capture being replaced: the article text and its paragraph numbers are unchanged, and the earlier file held image data that should never have been committed.
- The embedded chart was read from the page for the takeaways note. It is not stored.

## [2026-12-08] ingest | Two articles on Fibonacci ratios from Adam Grimes's blog

- Sources, read as one group at the owner's request: [[grimes-testing-fibonacci-part-1]] and [[grimes-fibonacci-conclusions-part-2]]. Both tier 3, as confirmed by the owner after a takeaways note. Part 1 holds the data; part 2 is commentary. Figures were read from the post's images on this date.
- New concept: [[fibonacci-levels]], a short page, as the owner chose.
- Extended: [[technical-analysis]], [[backtesting-pitfalls]] (comparison with random data, joint tests, open use of hindsight), [[adam-grimes]], [[overview]].
- The conflict between the creator glossary's "most common level where price tends to reverse" and Grimes's finding now has data behind one side. It is marked on [[fibonacci-levels]] and on [[technical-analysis]].
- Recorded as limits: the posts contain no statistical test; they measure where pullbacks end and do not test a trading rule; the intraday tests he mentions in the interview are not in them.
- All six queued articles from the blog are now read. Eleven videos remain queued. Next: [[rayner-peter-brandt-interview]].

## [2026-12-08] ingest | Trading For A Living (With Peter Brandt)

- Source: [[rayner-peter-brandt-interview]], a 2:16 interview by Rayner Teo, uploaded 14 March 2024. Tier 3, as confirmed by the owner after a takeaways note: an identifiable professional on his own trading, with no record shown.
- New pages: [[peter-brandt]] and [[classical-chart-patterns]]. The second is a concept page that sets what he specifies beside what he withholds. There is no strategy page, as the owner chose: finding the pattern is his judgment and two rules are not given.
- Extended: [[position-sizing]] (0.6% to 0.8% of capital at risk per trade), [[order-types]] (resting and attached orders, break-even stops, the Friday exit), [[technical-analysis]], [[moving-averages]], [[trend-following-and-breakouts]], [[strategy-decay]], [[discretionary-trading]], [[day-trading]], [[investment-industry-incentives]] (firms that charge traders to be tested, as a section, as the owner chose), [[rayner-teo]], [[overview]].
- Contradictions marked: on [[order-types]], Brandt's quick move to break-even against Grimes's refusal of break-even stops, neither stronger; on [[classical-chart-patterns]], Brandt's preference for obvious patterns against Grimes's sort of his own trades, Grimes slightly stronger. On [[discretionary-trading]] Brandt is added as a third voice: he would trade by rules if he started now.
- Recorded as limits: no record is shown; his statement that risking 4% a trade means ruin has no derivation; he rejects probability for patterns and then makes a probability claim about Friday losers; he trades futures only.
- His remarks on Bitcoin stay on the source page, since crypto is out of scope.
- A web search found a paid membership on his website and several differing figures for his long-term return. They are recorded on [[source-suggestions-2026-12]] as pointers, not as wiki facts. Added to the suggested sources: Schwager's "Unknown Market Wizards", Brandt's own book, and the two books the patterns come from.
- All three Rayner Teo interviews are now read. Ten videos remain queued.

## [2026-12-08] ingest | The Only Day Trading Strategy You Will Ever Need (The Trading Channel)

- Source: [[trading-channel-day-trading-strategy]], a 45-minute tutorial by Steven Hart, uploaded 16 June 2021. Tier 4, as confirmed by the owner after a takeaways note: creator content from a seller of trading mentorship, with three chosen examples and no test.
- It was queued as "one complete rule set" and is not one. Entry, stop and target are stated; the trend and the level they depend on are judgment, by the author's own repeated statement.
- New strategy page, as the owner chose: [[pullback-to-broken-swing-level]], status `idea`. It lists what the source specifies, what it leaves open and what a test would need. It is framed for stocks and funds. The source's currency and Litecoin examples stay on the source page.
- Extended: [[day-trading]], [[price-action-patterns]], [[technical-analysis]], [[backtesting-pitfalls]] (examples in place of a test), [[finance-video-red-flags]], [[investment-industry-incentives]], [[order-types]], [[position-sizing]], [[classical-chart-patterns]], [[overview]].
- Contradiction marked on [[day-trading]]: why day traders fail, Hart against Grimes, Grimes stronger.
- Recorded as limits: the claimed result of about 50% winners at two to one has no sample; the one "live" trade is shown after an edit; no costs; the stop differs between examples; one example is not a day trade.
- No further videos from this channel are queued, as the owner chose. Nine videos remain queued.

## [2026-12-08] schema | locator check covers captured filings

- `tools/check_locators.py` now reads numbered paragraphs from `raw/filings/` as well as `raw/articles/`, so a citation of a court filing by paragraph number is checked the same way as one of an article.

## [2026-12-08] ingest | queue: FTC v. Warrior Trading (complaint and stipulated order, 2022)

- Captured at the owner's request, before the four queued videos from the same company: [[ftc-v-warrior-trading-2022]], status queued. The capture holds the complaint with its own paragraph numbers, the 20 pages of the stipulated order, and the agency's two press releases, refund page, case page and status-report entry.
- The two PDFs are in the Drive folder. `www.ftc.gov` was added to the environment's allowed hosts with the owner's approval; the site answers only requests that carry a browser's full set of headers.
- Not captured: the complaint's five screenshots, its cover sheet and summonses, and the order's attachment, a reprint of the Telemarketing Sales Rule. One page of the complaint has no text layer and was typed from the page image.
- Nothing is filed on topic pages yet. The takeaways note goes to the owner first. Nine videos and this filing are queued.

## [2026-12-08] schema | article capture downloads with curl

- `tools/article_capture.py` now downloads with curl when it is installed and sends a browser's headers. Python's own client stays as the fallback. Reason: `www.warriortrading.com` refuses requests over HTTP/1.1, which is all Python's client speaks, and `www.ftc.gov` refuses requests without a browser's headers.

## [2026-12-08] ingest | FTC v. Warrior Trading, Inc. (complaint and stipulated order, 2022)

- Source: [[ftc-v-warrior-trading-2022]], the US Federal Trade Commission's complaint of 19 April 2022 against Warrior Trading and Ross Cameron, the agreed order entered on 25 May 2022, and the agency's announcements. Tier 1 in two halves, as the owner confirmed after a takeaways note: the complaint is cited as allegation, the order's terms, the payment and the refunds as fact. It is the wiki's first primary record.
- Second source, at the owner's request: [[warrior-trading-ftc-settlement-statement]], the company's letter to its customers dated 18 April 2022. Tier 4, kept as the defendants' side. `www.warriortrading.com` was added to the environment's allowed hosts with the owner's approval.
- New entity page, covering the founder and the company together as the owner chose: [[ross-cameron]].
- Extended: [[day-trading]] (the case, the simulator and broker findings, a US rule for small accounts), [[finance-video-red-flags]] (disclaimers that work as part of the pitch; challenges, clubs and "verified" profits), [[investment-industry-incentives]] (a course seller's revenue, advertising and recurring charges), [[backtesting-pitfalls]] (practice in a simulator is not a record), [[source-suggestions-2026-12]], [[index]], [[overview]].
- Contradiction marked on [[ross-cameron]]: the company says the settlement is about disclaimers; the order has no section on disclaimers and consists of a bar on unsubstantiated earnings claims, a bar on four named claims and a payment of $3,000,000. The order is the stronger source. On [[day-trading]] the existing conflict over why day traders lose gained Cameron's statement and the regulator's allegations.
- Found on reading and not in the note: the company's letter does not mention the payment or the allegation about customers' results; its page was last modified in December 2023 and has moved to a new address; the capture's "Author" line is a tool error and is flagged on the source page.
- Added to the suggested sources: the three studies of day traders that the company's disclaimer cites, and the SEC and FINRA documents the complaint quotes.
- Nine videos remain queued, four of them Cameron's.

## [2026-12-08] schema | video checklist asks whose results are shown

- `CLAUDE.md`, under video and podcast sources: when a seller shows results, record whose they are, the seller's own or the buyers'. Approved by the owner after the ingest of [[ftc-v-warrior-trading-2022]]. The same question is now the seventh on [[finance-video-red-flags]].

## [2026-12-08] ingest | If I'm REALLY a Profitable Day Trader...Why do I Make YouTube Videos? (Ross Cameron)

- Source: [[cameron-why-i-make-youtube-videos]], a 60-minute video of 11 September 2024. Tier 4, as the owner confirmed after a takeaways note. Every result in it is the seller's own.
- Extended: [[ross-cameron]] (his account of how the business began and what pays, his results as he states them, what the video shows against the order of 2022), [[day-trading]], [[position-sizing]], [[investment-industry-incentives]], [[finance-video-red-flags]], [[investor-behaviour]], [[leverage]], [[source-suggestions-2026-12]], [[index]], [[overview]].
- His sizing rule of 2024 is on [[position-sizing]] as one trader's untested rule, with no strategy page, as the owner chose.
- On [[investment-industry-incentives]] the regulator's alleged course revenue stands beside his stated trading profit, as the owner chose. It is labelled as the page's own reading, with three caveats: revenue is not profit, both figures are unverified, and the periods overlap only in part.
- Contradiction marked on [[ross-cameron]]: the first million took "almost two years" in a webinar of December 2020 and "a little over 3 years" in this video. Both are his own statements and neither is stronger. On [[day-trading]] the conflict over why day traders lose gained his second reason, lack of discipline.
- Found on filing and not in the note: the description's sentence that customers perform no "better or worse than traders as a whole", read beside its statement that most traders lose; the synthesis on [[leverage]] had to change, because he is the first source there who describes borrowing to buy shares.
- Eight videos remain queued, three of them Cameron's.

## [2026-12-08] ingest | How to Day Trade: The Plain Truth by Ross Cameron (Full Audiobook)

- Source: [[cameron-how-to-day-trade-audiobook]], a recording of 4:31 uploaded on 25 April 2024. Tier 4, as the owner confirmed after a takeaways note. Read as four chapter groups in parallel, with the quotations checked against the captions.
- New concept page, as the owner approved: [[risk-reward-ratio]].
- No strategy page, as the owner chose. The book gives a stock screen and risk rules and no entry, stop or target. The screen is on [[day-trading]] and the risk rules are on [[position-sizing]].
- Extended: [[ross-cameron]], [[day-trading]], [[position-sizing]], [[order-types]] (halts, slippage, unfilled orders), [[backtesting-pitfalls]] (his failed automation; simulated weeks as the gate to real money), [[investor-behaviour]], [[leverage]], [[short-selling]], [[technical-analysis]] (candlesticks), [[price-action-patterns]], [[moving-averages]], [[discretionary-trading]], [[finance-video-red-flags]], [[investment-industry-incentives]], [[source-suggestions-2026-12]], [[index]], [[overview]].
- Corrected on [[position-sizing]]: the page said he applies his limits himself, by discipline. The book says his broker also holds a maximum position size and a maximum daily loss on the account.
- Contradictions: on [[ross-cameron]] the book's date for the first million, 2019, joins the video against the "almost two years" of the 2020 webinar. On [[day-trading]] the conflict over why day traders lose gained the book's statement that day trading is very hard. Differences between the book and the video on giving back profit and on his accuracy are on [[position-sizing]] and [[ross-cameron]].
- Added to the suggested sources: the taxi-driver study he retells at third hand, and the US rules on trading halts.
- Seven videos remain queued, two of them Cameron's.

## [2026-12-08] setup | Obsidian settings file saved the way Obsidian writes it

- `.obsidian/app.json` no longer ends with a newline. Obsidian rewrites the file without one, which made the owner's copy differ from the repo's and blocked a pull. The settings themselves are unchanged. The file should stay without a final newline.

## [2026-12-09] ingest | How to use Level 2 market data for Day Trading (Ross Cameron)

- Source: [[cameron-level-2-market-data]], a video of 55 minutes uploaded on 14 December 2016. Tier 4, as the owner confirmed after a takeaways note.
- New concept page, as the owner approved: [[order-book]]. It holds the bid, ask and spread, depth, market makers, routing, dark pools and the list of trades from this video and from the basics chapter of his book. One seller's description, with the broker's own documentation listed as the gap.
- New strategy page with status `idea`, as the owner chose: [[low-float-momentum-pullback]]. It joins the book's stock screen to this video's entry and stop. This reverses the decision taken for the book alone, which gave no entry or exit. The join is the wiki's own step and is marked as such.
- Extended: [[ross-cameron]], [[day-trading]], [[order-types]] (halts in more detail, limit orders, where his stop goes), [[backtesting-pitfalls]] (signals that price bars do not hold; the simulator gate of 2016), [[investment-industry-incentives]] (his routing claim; a free lesson that holds back), [[finance-video-red-flags]], [[risk-reward-ratio]], [[position-sizing]], [[short-selling]], [[price-action-patterns]], [[technical-analysis]], [[interactive-brokers]], [[source-suggestions-2026-12]], [[index]], [[overview]].
- Contradictions: on [[ross-cameron]] a new conflict note on his first years, a loss of over $30,000 in 18 months here against a gain of about $30,000 in the first year in the book. His float limit differs between 2016 and 2024, recorded on [[day-trading]] and on the strategy page. The description's later disclaimer against the unchanged audio is on [[finance-video-red-flags]].
- Added to the suggested sources: a market-structure textbook, US regulator material on order routing, and Interactive Brokers' documentation on market data and routing.
- Six videos remain queued, one of them Cameron's.

## [2026-12-09] schema | Daily loss limit covers all accounts and cannot be lifted in a session

- `CLAUDE.md`, trader rules: the rule on limits gained one sentence. "The daily loss limit covers all accounts together and cannot be lifted during a session." As the owner decided.
- Reason: Ross Cameron's video of January 2021, read today and filed in the next entry. He describes reaching the maximum loss in one account and carrying on in another, and a share limit he could override himself.
- The two wiki pages that restate the rule, [[position-sizing]] and [[llm-trading-agents]], were brought into line.

## [2026-12-09] ingest | Biggest Red Day of My Career (to date) -$65k (Ross Cameron)

- Source: [[cameron-biggest-red-day]], a video of 61 minutes uploaded on 13 January 2021. Tier 4, as the owner confirmed after a takeaways note.
- New analysis page, as the owner approved: [[cameron-rules-against-practice]]. It sets the rules from his book and his videos of 2016 and 2024 beside what he says he did on 12 January 2021.
- Extended: [[ross-cameron]], [[position-sizing]], [[investor-behaviour]], [[order-types]] (a halt on the way down; slippage that grows with size), [[backtesting-pitfalls]] (his own statement of how a simulator differs), [[day-trading]] (the wiki's first cost figure), [[low-float-momentum-pullback]], [[risk-reward-ratio]], [[finance-video-red-flags]], [[investment-industry-incentives]], [[strategy-decay]], [[interactive-brokers]], [[source-suggestions-2026-12]], [[index]], [[overview]].
- Contradictions: the book of 2024 presents limits held by his broker as a working safeguard, and this video describes going round one in 2020 by changing accounts. The dates do not conflict; the book leaves the failure out. On [[day-trading]] the conflict note gained "Trading is not easy", said four months after "not because trading is hard".
- A correction to the takeaways note: it dated "not because trading is hard" to December 2020. The complaint dates that welcome video to 15 September 2020.
- Added to the suggested sources: two papers on what traders do after a loss.
- All four of Cameron's captured recordings are now read. Five videos remain queued.

## [2026-12-09] schema | article capture: several pages in one file, sections by id, badly nested pages

- `tools/article_capture.py --into slug URL [URL ...]` writes several pages of one site to a single capture as numbered parts, with paragraph numbers that run on, so that one source page can cite all of them. `CLAUDE.md` names the new form under "Where sources come from".
- A URL that ends in `#name` captures only the element with that id. It is for a long reference page of which a few sections are wanted.
- The capture now ends at the end tag that matches the article body, where it used to count every tag. One fee page of the broker's site is badly nested, and the old count stopped halfway down it. A table row with empty cells no longer gets a paragraph number. Four earlier captures were run again as a test and came out the same.

## [2026-12-09] ingest | queue: Interactive Brokers website (December 2026)

- Captured as the owner approved, after the last Cameron recording: [[interactive-brokers-website-2026-12]], status queued. Thirty pages as 39 parts, about 51,000 words: the pages on who serves a Swiss resident and how assets are protected, commissions on stocks and currencies, other fees, market data prices, margin and interest rates, funds a retail client may not buy, order routing, nine order types, paper trading and the programming interfaces.
- `www.interactivebrokers.com`, `www.interactivebrokers.co.uk` and `ibkb.interactivebrokers.com` were added to the environment's allowed hosts with the owner's approval. The third, the knowledge base, redirects to `www.ibkr.info`, which is not allowed, so nothing from it is captured.
- Not captured: the commission pages for options, futures, bonds and funds; the rest of the order type catalogue (about 100 entries); the reference documentation of the programming interfaces; the client agreements, which are PDFs; the pages' images, among them the table of ticks that compares the three interfaces.
- Nothing is filed on topic pages yet. The takeaways note goes to the owner first. Five videos and this capture are queued.

## [2026-12-09] ingest | Interactive Brokers website pages (December 2026)

- Source: [[interactive-brokers-website-2026-12]], thirty pages of the broker's own website captured on 9 December 2026 as 39 parts. Tier 1 with a split, as the owner confirmed after a takeaways note: the firm's terms, prices and policies on that date are a primary record; its promotional claims (awards, comparisons with rivals, its own execution figure) are recorded as the firm's claims only.
- New concept page, as the owner approved: [[paper-trading]]. It brings together the broker's own list of how its simulator differs from the market, Cameron's remarks of 2016 and 2021, and the regulator's figure from a course seller's simulator.
- Rewritten: [[interactive-brokers]], which until now held two sentences from creator videos.
- Extended: [[order-types]] (the broker's definitions; a stop has no guaranteed price and may be held on the broker's books), [[order-book]] (routing in the broker's words, data prices and limits on depth), [[leverage]] (forced sales without a margin call), [[backtesting-pitfalls]], [[llm-trading-agents]] (orders by program are blocked by default; paper and live are kept apart), [[position-sizing]], [[low-float-momentum-pullback]], [[etfs-for-european-investors]] (why US-listed funds are blocked for European retail clients), [[investment-industry-incentives]] (where a broker's income around an order comes from), [[day-trading]], [[short-selling]], [[pullback-to-broken-swing-level]], [[cameron-rules-against-practice]], [[source-suggestions-2026-12]], [[index]], [[overview]].
- Contradictions marked. On [[order-book]]: Cameron's claim of 2016 that automatic routing may serve the broker, against the broker's statement that its routing serves the customer; its own footnote shows it can keep part of a venue's rebate. On [[leverage]]: a creator's margin call with time to repay, against "We usually do not issue margin calls". On [[interactive-brokers]]: a creator's "sophisticated investors with large portfolios" against the broker's "No added spreads, account minimums, or hidden fees"; and five places where the broker's own pages disagree with each other, listed on the source page.
- A correction to the takeaways note. The note said the broker routes retail orders on total cost by default. That sentence is from the UK company's order execution policy, and the policy says it "does not cover trading in any product carried in accounts held at IBKR UK's U.S. affiliate Interactive Brokers LLC" (para. 2768). Shares and funds are held there. For them the wiki now cites only the routing page and the fee footnotes.
- A second difference from the note: one footnote on a cap of 0.5% on tiered commissions could not be tied to a market, because the capture holds the footnotes without their numbers. It is left out.
- Still open, listed as gaps and not filled in: whether a Swiss resident under the UK company is blocked from US-listed funds; Swiss taxes and duties; the US day-trading rule for small accounts; the default stop trigger; how the interfaces sign in; a loss limit held by the broker; the contract; the regulators' own records.
- Added to the suggested sources: the regulators' records of the two companies, and the rules on key information documents and on offering foreign funds in Switzerland.
- Five videos remain queued.

## [2026-12-09] ingest | queue Interactive Brokers support pages (December 2026)

- The owner approved two more hosts for a short follow-up, `www.ibkr.info` and `www.ibkrguides.com`. They were added to the environment's allowed hosts after the first broker source was filed.
- Captured: [[interactive-brokers-support-pages-2026-12]], 26 pages as 26 parts, about 12,000 words and 539 numbered paragraphs: the desktop program's guide pages on order presets, interface settings and automatic restart; support answers on stop orders, the US day-trading rule and the rule change that replaces it, cash accounts, signing in by program and sessions; the interface documentation on trigger methods, order precautions and maintenance; the system status page.
- `www.ibkr.info` now redirects to the search and support pages of the main site, so the support answers were taken from `www.interactivebrokers.com`. The guide pages are from `www.ibkrguides.com`.
- A first capture of 17 pages was discarded before it was committed: one glossary page came through as 400 paragraphs of menus, and the answers on the rule change were found only while reading. Nothing cited it.
- In some support answers the capture also holds a list of related questions with the first lines of their answers, cut off with "…". Those lines are teasers. Only full answers will be cited.
- Read in full. Not filed: the takeaways note is with the owner.

## [2026-12-09] ingest | Interactive Brokers support pages (December 2026)

- Source: [[interactive-brokers-support-pages-2026-12]], 26 pages of the broker's guides, support answers and interface documentation, captured on 9 December 2026. Tier 1 with the same split as the first broker source, as the owner confirmed after a takeaways note. Where the pages summarise a regulator's rule they are recorded as a broker's summary.
- No new pages. Extended: [[interactive-brokers]] (stop triggers, a section on day trading, signing in, and the gaps rewritten), [[order-types]] (what triggers a stop the broker holds; regular hours only in US shares; delay during the nightly reset), [[day-trading]], [[leverage]], [[llm-trading-agents]], [[position-sizing]], [[paper-trading]], [[low-float-momentum-pullback]], [[etfs-for-european-investors]], [[order-book]], [[source-suggestions-2026-12]], [[index]], [[overview]].
- Contradiction marked on [[day-trading]], as the owner approved: the complaint of 2022 and Cameron's book of 2024 describe the $25,000 minimum as in force; the broker says a FINRA rule change has removed it, with a transition and no dates. Both can be right at their dates. FINRA's own text is not read and is added to the suggested sources.
- Recorded on [[llm-trading-agents]], as the owner approved: an open design question. An individual's sign-in at this broker is manual with a second factor and cannot be scripted, so the planned trader cannot sign itself in. `CLAUDE.md` is unchanged.
- Settled from the list of gaps: the default stop trigger for shares; that the broker's "precautionary settings" are warnings on single orders and not a loss limit; that the US day-trading rule reaches accounts carried by the US or UK company; how an individual signs in.
- Still open: a daily loss limit held by the broker (none found in 56 pages); how the simulator triggers stops; which exchanges handle a stop themselves; a Swiss resident's access to US-listed funds; the contract.
- Three places where these pages disagree with each other are listed on the source page: the default trigger for shares, the start of regular hours, and whether the $25,000 rule is in force.
- Five videos remain queued.

## [2026-12-09] ingest | queue two circulars of the Swiss Federal Tax Administration

- The owner approved reading the Swiss Federal Tax Administration's circulars no. 36 (when trading one's own securities counts as a business) and no. 12 (the securities transfer duty), and two hosts for them, `www.estv.admin.ch` and `www.estv2.admin.ch`. Both were added to the environment's allowed hosts.
- Both circulars stood on the administration's lists of circulars on the day: no. 36 of 27 July 2012 under direct federal tax, no. 12 of 10 March 2011 under stamp duties, the second with a one-page schema on derivatives. The copies on the two hosts are the same files, byte for byte.
- The three PDFs are in the Drive folder. Captured: [[estv-circular-36-securities-trading-2012]], 8 pages, about 2,600 words, 53 paragraphs numbered at capture; [[estv-circular-12-transfer-duty-2011]], 34 pages and the schema, about 7,700 words, under the circular's own 117 marginal numbers, with 118 to 121 added for the schema's four footnotes.
- Both texts are German and are captured as they are. How a German source is quoted on a wiki page is not yet a convention; the question goes to the owner with the takeaways note.
- The captures were checked against the extracted text of the PDFs: letter for letter, nothing is missing or added outside the numbers, headings and capture notes. The two tables and the diagram of circular no. 12 keep the layout of the extracted text. The flow chart of the schema is captured as labels and footnotes only, since its arrows are not text.
- Read in full. Not filed: the takeaways note is with the owner.

## [2026-12-09] schema | Quoting sources in another language

- The two circulars of the Swiss Federal Tax Administration are the first sources that are not in English. As the owner approved, `CLAUDE.md` now says how they are quoted: the original words in quotation marks, checked against the capture, then an English rendering in brackets that begins "in English:" and has no quotation marks. The rendering is this wiki's translation and not the source. A term of art keeps the original beside the English at its first use on a page.

## [2026-12-09] ingest | Two circulars of the Swiss Federal Tax Administration (no. 36 of 2012 and no. 12 of 2011)

- Filed as the owner approved: both tier 1, with the limits stated on each source page and repeated where the circulars are cited. They are the administration's guidance and neither the statute nor a court ruling; no. 36 covers direct federal tax only and rests on case law up to the end of 2011; no. 12 is dated March 2011.
- Source pages: [[estv-circular-36-securities-trading-2012]] and [[estv-circular-12-transfer-duty-2011]]. New concept pages: [[professional-securities-trading-switzerland]] and [[swiss-securities-transfer-duty]].
- Updated: [[day-trading]], [[leverage]], [[interactive-brokers]], [[etfs-for-european-investors]], [[tax-advantaged-accounts]], [[llm-trading-agents]], [[low-float-momentum-pullback]], [[pullback-to-broken-swing-level]], [[monthly-index-fund-investing]], [[backtesting-pitfalls]], [[short-selling]], [[systematic-investing]], the overview, the index and [[source-suggestions-2026-12]].
- These are the first sources that are not in English. They are quoted under the convention added to `CLAUDE.md` the same day: the German words in quotation marks, then an English rendering in brackets.
- As the owner agreed, the point about a broker abroad is recorded as this wiki's reading and not as a fact: by the circular's wording the transfer duty needs a Swiss securities dealer taking part in the trade, and the circular has no sentence on a resident who trades through a foreign broker. The gap stays open on [[swiss-securities-transfer-duty]]. The wiki records the tests of circular no. 36 and gives no verdict on anyone's own trading.
- Found while filing and not in the takeaways note: the list of dealers in circular no. 12 skips two letters, and the 2010 change for foreign members of a Swiss exchange that its introduction mentions is not explained, which is a second reason the gap stays open; the same circular names pillar 3a bank foundations among pension institutions without describing pillar 3a, recorded on [[tax-advantaged-accounts]]; circular no. 36 does not mention short sales.
- No conflict callout was needed. A creator's line that capital gains tax is usually due in most countries is hedged and does not collide with the Swiss federal rule; the difference is noted on [[etfs-for-european-investors]] and in the overview.
- Still open for Switzerland: cantonal taxes, tax on dividends and fund income, wealth tax, what else follows from being classed as self-employed, case law since 2011, today's stamp duty law, and pension pillars.
- Five videos remain queued.

## [2026-12-09] ingest | queue the Swiss Federal Act on Stamp Duties

- The owner approved reading the Federal Act on Stamp Duties as in force today, and two hosts for it: `www.fedlex.admin.ch` and `fedlex.data.admin.ch`, the federal law portal and its data service. Both were added to the environment's allowed hosts.
- Fedlex's data service listed the consolidated versions of the act (SR 641.10). The newest on the day is dated 1 January 2024. Its files exist in German, French and Italian and not in English.
- Captured: [[swiss-stamp-duties-act-2024]], the German text of that version, 61 articles, about 10,100 words, in 299 paragraphs numbered at capture, footnotes included. The capture was made from the web version and checked against it: the letters and the digits are the same, in order.
- The current text shows three provisions on foreign members of a Swiss exchange only as repealed with effect from 1 July 2010. How they read before was taken from the version of 1 January 2010 and added to the capture as paragraphs 300 to 306. This goes one step beyond "as in force today" and is put to the owner in the takeaways note.
- Both PDFs, the 2024 version and the 2010 version, are in the Drive folder.
- Read in full. Not filed: the takeaways note is with the owner.

## [2026-12-09] ingest | Swiss Federal Act on Stamp Duties (version of 1 January 2024)

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is the statute and not the administration's practice; the version is that of 1 January 2024, the newest Fedlex listed on the day; the ordinance and the Banking Act were not read.
- Source page: [[swiss-stamp-duties-act-2024]]. No new topic page. [[swiss-securities-transfer-duty]] was rewritten to rest on the act and the circular together.
- Updated: [[estv-circular-12-transfer-duty-2011]], [[etfs-for-european-investors]], [[tax-advantaged-accounts]], [[interactive-brokers]], [[llm-trading-agents]], [[low-float-momentum-pullback]], [[monthly-index-fund-investing]], [[professional-securities-trading-switzerland]], the overview, the index and [[source-suggestions-2026-12]].
- Settled by the act: the two rates, 1.5 and 3 per mille, unchanged since 1978; the list of securities dealers as it stands; that only the dealer is liable; and what the change of 1 July 2010 did. As the owner agreed, the three provisions repealed then are cited from the version of 1 January 2010: foreign members of a Swiss exchange were dealers for the Swiss securities traded there, and the exchange paid for them.
- As the owner agreed, the point about a broker abroad stays labelled as the wiki's reading, now resting on the statute's wording, and the wiki gives no verdict on anyone's own trades. The gap is narrowed to a source that says it outright, the Banking Act's definition of a bank, the ordinance, and practice since 2011.
- No conflict callout was needed. The act and circular no. 12 agree on rates and on the list of dealers. Differences are recorded in a table on the source page: the act's wording of 2016 on banks, central counterparties and foreign counterparties; Liechtenstein, which only the circular mentions; and options, which the circular names among the exceptions and the act does not name at all.
- Found while filing and not in the takeaways note: the circular's first letter of the list names banks and the National Bank, while the act's present wording adds bank-like finance companies; a resident adviser or asset manager who arranges trades is a dealer under the list, which limits the reading on a broker abroad to trades the account holder places directly.
- Five videos remain queued.


## [2026-12-09] ingest | queue the Swiss Federal Act on Direct Federal Tax

- The owner approved reading the Federal Act on Direct Federal Tax for the articles on income from securities. No new host was needed: the act is on Fedlex.
- Fedlex's data service listed the consolidated versions of the act (SR 642.11). The newest whose date has passed is that of 2 September 2026. Versions dated 1 January 2027, 2028 and 2029 are already published ahead of their dates. The files exist in German, French and Italian and not in English.
- Captured: [[swiss-direct-federal-tax-act-2026]], the German text of the version of 2 September 2026, whole: 240 articles, about 35,400 words, in 974 paragraphs numbered at capture, footnotes included. The capture was made from the web version and checked against it: the letters and the digits are the same, in order. The two formulas that Art. 22 prints as images are not captured.
- The four versions were compared article by article. 2027 changes only indexed franc amounts and one procedural paragraph. 2028 lengthens the carry-forward of business losses from seven years to ten. 2029 ends the taxation of the rental value of a home one lives in and rewrites the deduction for private debt interest. Eight articles of the 2028 and 2029 versions were added to the capture as paragraphs 975 to 1018. They are not in force; whether and how to cite them is put to the owner in the takeaways note.
- The three PDFs, the versions of 2 September 2026, 1 January 2028 and 1 January 2029, are in the Drive folder.
- Read in part: the articles on the income tax of natural persons in full; the parts on companies, on tax withheld at source, on procedure and on penalties only where they touch securities. Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | Swiss Federal Act on Direct Federal Tax (version of 2 September 2026)

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is the statute and not the administration's practice; it was read in part, for the income tax of individuals; it is the federal income tax only.
- Source page: [[swiss-direct-federal-tax-act-2026]]. No new topic page. [[housing-as-an-investment]] has a new Switzerland section.
- Updated: [[professional-securities-trading-switzerland]], [[leverage]], [[etfs-for-european-investors]], [[tax-advantaged-accounts]], [[funded-pensions]], [[housing-as-an-investment]], [[monthly-index-fund-investing]], [[interactive-brokers]], [[estv-circular-36-securities-trading-2012]], the overview, the index and [[source-suggestions-2026-12]].
- Settled by the act for direct federal tax: capital gains on private assets are tax-free by statute; dividends, interest and fund income are taxable; what is deductible for private securities; the cap on private debt interest; the seven-year carry-forward of business losses; pension contributions, payouts and lump sums; the tariff for 2026.
- As the owner agreed, the eight articles of the versions published for 2028 and 2029 are cited, each time marked as not in force on 9 December 2026: losses carried forward ten years from 2028; from 2029 no taxed rental value for one's own home and a new rule for private debt interest.
- As the owner agreed, two points are recorded as the wiki's readings and not as facts, with no verdict on anyone's own situation: that a fund's income is the investor's whether or not it is paid out, and that under the 2029 wording a person without let Swiss property could deduct no private debt interest, margin interest included.
- No conflict callout was needed. The act and circular no. 36 agree on every point checked; the comparison is a table on the source page. The act puts an end date on the circular's 50,000 francs.
- Found while filing and not in the takeaways note: [[funded-pensions]] and the source page of circular no. 36 were updated as well; the act names options only as something an employer grants to staff and has nothing on traded options, futures or short sales; it does not say whether a broker's commission or a custody fee is deductible; securities held at a broker abroad are not among the exceptions to unlimited liability; savings interest is deductible within a small capped amount; and the act never uses the word pillar.
- Five videos remain queued.


## [2026-12-10] ingest | queue ESTV circular no. 25 on collective investment schemes

- The owner approved reading the tax administration's circular no. 24 on collective investment schemes, recommended as the document on how the income kept in a fund is taxed with the investor.
- The administration's lists of circulars show two documents on funds. No. 24 of 20 November 2017 treats funds under the withholding tax and the stamp duties. No. 25 of 23 February 2018 treats funds and their investors for direct federal tax. The recommendation had named the wrong number for its own purpose.
- Captured and read: [[estv-circular-25-collective-investment-schemes-2018]], circular no. 25, 19 pages in German, in 161 paragraphs numbered at capture. The capture has the same letters and digits as the PDF's text from section 1 on. The decision tree of annex V is a graphic whose arrows are not in the text. The PDF is in the Drive folder.
- Circular no. 24 was downloaded to see what it is, 43 pages with eight annexes, and was not captured or read. Whether to read it next is put to the owner.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | ESTV circular no. 25 on collective investment schemes and their investors (2018)

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is the administration's guidance and not the statute; it covers direct federal tax only; it is dated February 2018; and it leans on circular no. 24 and its annexes, which were not read.
- Source page: [[estv-circular-25-collective-investment-schemes-2018]]. No new topic page.
- Updated: [[etfs-for-european-investors]], [[monthly-index-fund-investing]], [[professional-securities-trading-switzerland]], [[index-funds]], [[swiss-direct-federal-tax-act-2026]], the overview, the index and [[source-suggestions-2026-12]].
- As the owner agreed, the point on accumulating funds is no longer labelled the wiki's reading. The circular says outright that a fund's income is the investors' for distributing and accumulating funds alike, and that accumulated income is taxed when the fund credits it. It is cited as the administration's position.
- Also from the circular: capital gains inside a fund stay tax-free when shown separately; the gain on selling units is tax-free and a loss not deductible; the taxable income is published in the administration's price list; foreign funds are treated like Swiss ones under four rules; a fund's own trading is not counted as the investor's.
- No conflict callout was needed. The circular agrees with the act and confirms, for federal tax, a creator's sentence that accumulating ETFs do not shield a Swiss resident from dividend tax.
- Found while filing and not in the takeaways note: the outcome boxes of the decision tree say that buying new units of a foreign fund is subject to the transfer duty, which matches circular no. 12; an individual cannot claim the partial taxation for large stakes on fund income; and the complete redemption of a foreign fund's units counts as a winding-up for Swiss income tax.
- Still open: what happens when a foreign fund does not report its income, the price list itself, and the lists that decide which foreign funds qualify. As the owner confirmed, circular no. 24 is the next source.
- Five videos remain queued.

## [2026-12-10] ingest | queue ESTV circular no. 24 on collective investment schemes

- As the owner approved, the tax administration's circular no. 24 is the next source after circular no. 25.
- Captured: [[estv-circular-24-collective-investment-schemes-2017]], Kreisschreiben Nr. 24 of 20 November 2017, 43 pages in German with its annexes, in 354 paragraphs numbered at capture. The capture has the same letters and digits as the PDF's text. Paragraph breaks come from the position of the lines in the PDF. Two charts are graphics whose arrows are not in the text. The PDF is in the Drive folder.
- The list of countries of annex V is inside the circular's PDF. The file the list page offers separately as annex V is the same list in French, dated November 2017; no later list was found.
- Read in full: sections 1, 2.1.1, 2.1.2, 2.1.7 to 2.1.10, 2.6, 2.7, 2.9 to 2.12, 2.14 to 2.16, all of section 3, and annexes V and VI. Skimmed: the procedural sections addressed to fund managers (2.1.3 to 2.1.6, 2.2 to 2.5, 2.8, 2.13) and the forms and treaty tables of annexes IA to IV.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | ESTV circular no. 24 on collective investment schemes under the withholding tax and the stamp duties (2017)

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is the administration's guidance and not the statute; it is dated November 2017 and its lists are as at 2017; it is written mainly for fund managers; and it was read in part.
- Source page: [[estv-circular-24-collective-investment-schemes-2017]].
- New topic page: [[withholding-tax]]. The takeaways note recommended waiting with it until the Withholding Tax Act is read. The owner replied that withholding tax is an important topic to look into for the most common markets, so the page was made now. It collects what the sources say, so far for funds only, has a table of markets in which most cells are gaps, and records the owner's remark under My view.
- Updated: [[etfs-for-european-investors]], [[swiss-securities-transfer-duty]], [[monthly-index-fund-investing]], [[professional-securities-trading-switzerland]], [[estv-circular-25-collective-investment-schemes-2018]], the overview, the index and [[source-suggestions-2026-12]].
- As the owner agreed, the wiki records that Ireland and Luxembourg were on the administration's list of accepted fund supervision as printed in November 2017, with the date and with no statement about any particular fund.
- Closed by this source: what happens when a foreign fund's figures cannot be established (assessment at discretion on a market return); which annex holds the list of countries (annex V; the reference to annex VI in circular no. 25 is a slip); the withholding tax on fund income.
- No conflict callout was needed.
- Found while filing and not in the takeaways note: the callout at the top of [[etfs-for-european-investors]] still said that every claim on the page came from creator videos, which stopped being true when the Switzerland section gained official sources; it now says so only for the rest of the page. Also added from the circular: the value of a foreign fund's unit for the tax on wealth is its net asset value on 31 December, and Luxembourg's subscription tax counts as a fee within the 1.5 percent cap.
- Still open: the Withholding Tax Act; tax withheld abroad on a Swiss resident's dividends, market by market, and treaty relief; the price list itself; whether the 2017 rules on admitting foreign funds for distribution still stand. A row for these sources was added to [[source-suggestions-2026-12]].
- Five videos remain queued.

## [2026-12-10] ingest | queue the Swiss Federal Act on Withholding Tax

- The owner named withholding tax on 10 December 2026 as a topic to look into for the most common markets. The Withholding Tax Act is the first source for it: the first gap on [[withholding-tax]] and the first item of the withholding-tax row in [[source-suggestions-2026-12]].
- Captured: [[swiss-withholding-tax-act-2025]], the Bundesgesetz über die Verrechnungssteuer of 13 October 1965 in its version of 1 January 2025, the newest that Fedlex listed on the retrieval date, 83 articles in German, in 376 paragraphs numbered at capture. The capture has the same letters and digits, in order, as the web version's text. The PDF is in the Drive folder.
- This act's web version sets its marginal headings in another way than the two acts captured before, and the conversion script first dropped them; the check caught it, and the script was extended before the capture was written.
- Read in full: Art. 1 to 5, 9 to 16, 21 to 33 and 48 to 56 (what is taxed, the rates, the refund and how it is claimed). Skimmed: insurance benefits and gaming winnings, the notification procedure, authorities and the collection procedure, the settlement between Confederation and cantons, the penalties and the final provisions.
- Not captured: the ordinance that carries the act out, to which the act leaves several points.
- Looked for on the tax administration's site and not found on the pages reached: an overview, country by country, of the tax other states withhold and of treaty relief. The search continues with the next source.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | Swiss Federal Act on Withholding Tax (VStG), version of 1 January 2025

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is the statute in one version; it was read in full for what is taxed, the rate and the refund and skimmed for the rest; its ordinance was not read; and cantonal practice is not in it.
- Source page: [[swiss-withholding-tax-act-2025]].
- [[withholding-tax]] rewritten around the act: what is taxed, the rate, the deduction by the payer, and the refund to a resident (declaration, canton, earliest date, no interest, three years). The row for Swiss shares, bonds and bank deposits in its table of markets is filled.
- The table of markets now follows the list the owner set: Switzerland, the United States, Germany, the United Kingdom, France, the Netherlands and Japan, with Ireland and Luxembourg as fund domiciles. The list is recorded on that page under the owner's heading.
- Updated: [[estv-circular-24-collective-investment-schemes-2017]], [[swiss-direct-federal-tax-act-2026]], [[professional-securities-trading-switzerland]], [[etfs-for-european-investors]], the overview, the index and [[source-suggestions-2026-12]].
- No conflict callout was needed. The act agrees with circular no. 24 on the rate, on fund income and on the refund path. The circular adds a latest date for accumulating funds that the act does not have.
- Recorded as this wiki's reading and not as a statement of the act: that the dividend of a Swiss share arrives net of 35 percent wherever the share is held, and that dividends of foreign companies carry no Swiss withholding tax.
- Still open: the ordinance; tax withheld abroad, market by market, and treaty relief; the credit for foreign tax; what the broker withholds; cantonal practice.
- Next, as the owner agreed: the federal overview of treaty limits on foreign taxes, status 1 January 2026, found on the tax administration's site.
- Five videos remain queued.

## [2026-12-10] ingest | queue the federal overview of treaty limits on foreign taxes

- As the owner approved, the next source after the Withholding Tax Act is the overview of treaty limits on foreign taxes.
- Captured: [[sif-treaty-limits-foreign-taxes-2026]], "Vertragliche Begrenzungen der ausländischen Steuern", status 1 January 2026, seven pages in German by the State Secretariat for International Finance, from the Federal Tax Administration's website. The table is captured row by row, 98 states and territories, with its 79 notes. The capture has the same letters and digits as the PDF's text, counted per character, less the repeated table headings and the footers. The PDF is in the Drive folder.
- Captured with it, as Parts B and C: the text of the tax administration's page that lists the document, and of its page on the forms for reclaiming foreign tax at source, which says in three sentences how the table's rates are used. The takeaways note tells the owner that these two pages were added.
- A first build of the capture lost the last two notes, because a note's line that begins with the word "Quellenstaat" was taken for a repeated table heading. A check against the whole PDF text was added and now passes.
- Read in full.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | Federal overview of treaty limits on foreign taxes (SIF), status 1 January 2026

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is a summary of the agreements and not the agreements; it gives ceilings and not what a state deducts; its notes are short; and it states the position on one date.
- Source page: [[sif-treaty-limits-foreign-taxes-2026]]. As the owner agreed, the two pages of the tax administration's website stay part of this source.
- As the owner decided, only the eight markets on the owner's list were carried to [[withholding-tax]], for dividends and interest: the United States, Germany, the United Kingdom, France, the Netherlands, Japan, Ireland and Luxembourg. The other 90 rows are on the source page in summary and in the capture.
- [[withholding-tax]]: the section on tax withheld by other countries now starts from the overview (what a treaty permits, the reclaim of the excess in the other state, the credit in Switzerland), and each market has its own row.
- Updated: [[etfs-for-european-investors]], the overview, the index and [[source-suggestions-2026-12]].
- No conflict callout was needed. The wiki carried no rates for these markets before.
- Recorded as the overview's statement and no more: that Ireland and the United Kingdom levy no tax at source. What Irish law does is listed as a gap.
- Recorded as this wiki's reading: that the general rate is the one for a private investor, and the three layers of a foreign dividend (deducted, permitted, credited).
- Found while filing: the forms page does not name the Netherlands. The capture's header lists one mark printed with a stray space; the row of Spain has a second.
- Still open: what each state deducts under its own law; the agreements; the rules on the Swiss credit; the broker's part; funds set up in Ireland and Luxembourg.
- Next, as the owner agreed: the Federal Council's ordinance on crediting foreign taxes at source.
- Five videos remain queued.

## [2026-12-10] ingest | queue the ordinance on crediting foreign taxes at source

- As the owner approved, the next source after the overview of treaty limits is the Federal Council's ordinance on crediting foreign taxes at source.
- Captured: [[swiss-foreign-tax-credit-ordinance-2024]], the Verordnung über die Anrechnung ausländischer Quellensteuern of 22 August 1967 in its version of 1 January 2024, the newest that Fedlex listed on the retrieval date, 26 articles in German, in 126 paragraphs numbered at capture. The capture has the same letters and digits, in order, as the web version's text. The PDF is in the Drive folder.
- Not captured: the Federal Department of Finance's own ordinance on the same subject (SR 672.201.1), to which this one points for the rules of procedure and the list of rates.
- Read in full.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | Ordinance on crediting foreign taxes at source (SR 672.201), version of 1 January 2024

- Filed as the owner approved: tier 1, with the limits stated on the source page. It is the version of 1 January 2024, the newest that Fedlex listed; the Federal Department of Finance's own ordinance on the procedure was not read; and the cantons' forms and tariffs are not in it.
- Source page: [[swiss-foreign-tax-credit-ordinance-2024]]. Read in full.
- [[withholding-tax]]: a new section on the Swiss credit for tax kept abroad (who can claim, the amount and its maximum, debt interest, the 100 francs, the deduction instead, where and by when to apply), and the gap on the credit is narrowed to its practice.
- As the owner agreed, one point is recorded as the wiki's reading and not as the ordinance's statement: the credit can fall short of the foreign tax when the Swiss tax on that income is low, at a low tax rate or when debt interest such as a mortgage is set against the income.
- Also recorded as the wiki's reading: that the 100 francs are per year, that tax above the agreed rate is outside the credit, and an illustration with invented figures.
- Updated: [[sif-treaty-limits-foreign-taxes-2026]] and [[swiss-direct-federal-tax-act-2026]] (pointers), the overview, the index and [[source-suggestions-2026-12]].
- No conflict callout was needed. One difference of wording is noted on the source page: the Federal Act on Direct Federal Tax gives its deduction for tax that can be neither reclaimed nor credited, and the ordinance gives a deduction to a person who does not apply for the credit as well.
- Found while filing: Art. 24(2) of the ordinance points to Art. 9(2) for the cantonal tariffs, which are in Art. 9(3) in this version.
- Still open: the department's ordinance on the procedure, the canton's form and tariff, how the share of debt interest is worked out, what becomes of foreign tax above the maximum amount; and, as before, what each state deducts, the agreements, the broker's part and funds set up abroad.
- Next, as the owner agreed: the tax administration's overview of the effects of the agreement with the United States.
- Five videos remain queued.

## [2026-12-10] ingest | queue the federal overview of the effects of the tax agreement with the United States

- As the owner approved, the next source after the ordinance on the credit is the tax administration's overview of the effects of the agreement with the United States.
- Captured: [[sif-usa-treaty-effects-2020]], the State Secretariat for International Finance's sheet "Vereinigte Staaten von Amerika", status 1 January 2020, 3 pages in German, with the Federal Tax Administration's page for the United States that lists it with the date 19 September 2022: 83 paragraphs numbered at capture, 35 for the sheet and 48 for the page. The capture of the sheet has the same letters and digits, in order, as the PDF's text. The PDF is in the Drive folder.
- Not captured: the agreement and its protocol of 2009, the leaflet on the additional tax retention, the leaflet on the credit to which the sheet points, and the forms.
- Read in full.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | Federal sheet on the effects of the tax agreement with the United States (SIF), status 1 January 2020

- Filed as the owner approved: tier 1, with the limits stated on the source page. It states the position on 1 January 2020; its own footnote disclaims any guarantee and sends the reader to the American authorities for American law; it is a three-page summary and not the agreement; and the leaflet and forms in its contents list are not in the file.
- Source page: [[sif-usa-treaty-effects-2020]], with the tax administration's page for the United States as its second part.
- [[withholding-tax]]: a new section on the United States (30 percent under American law, 15 under the agreement, the W-8BEN before the first payment, the additional Swiss retention at Swiss intermediaries, the refund in the United States, the Swiss credit), a fuller row for the United States, and the three layers for an American dividend.
- [[interactive-brokers]]: a gap line on tax withheld on dividends.
- As the owner agreed, two points are recorded as the wiki's reading and not as the sheet's statement: that the Swiss retention and the American tax add up to 30 percent, and that an account at Interactive Brokers, held with its UK company and its American company, is not at a Swiss intermediary, so that the Swiss retention does not arise by the sheet's wording. Whether such an account gets 15 percent at payment or has 30 deducted stays open.
- Found while filing, in a source already ingested: the broker's price page lists fees for a withholding tax voucher request for dividends on the shares of nine states and for a reclaim request for French and Spanish shares ([[interactive-brokers-website-2026-12]]). Carried to [[interactive-brokers]] and [[withholding-tax]].
- Also noted: the page lists a separate agreement of 1951 on estate and inheritance taxes, on which nothing was read.
- Updated: [[sif-treaty-limits-foreign-taxes-2026]] (pointer), the overview, the index and [[source-suggestions-2026-12]].
- No conflict callout was needed. The sheet's rates match the overview of 2026.
- Still open: what the broker does; anything after 1 January 2020 and any American source; American funds; the two leaflets; the agreement itself.
- Next, as the owner agreed: Interactive Brokers' own pages on the W-8BEN and on tax withheld from American dividends.
- Five videos remain queued.

## [2026-12-10] ingest | queue Interactive Brokers' pages on tax for non-US persons

- As the owner approved, the next source after the sheet on the agreement with the United States is the broker's own pages on the W-8BEN and on tax withheld from American dividends.
- Captured: [[interactive-brokers-tax-pages-2026-12]], nine pages as they stood on 10 December 2026, in 247 paragraphs numbered at capture: four pages of the UK company's site (the W-8 forms, year-end tax forms, year-end reports, tax residency) and five support answers (tax withheld on American dividends, the table of dividend rates, withholding for non-US residents, renewing the W-8BEN, depository receipts).
- How the four pages of the UK site were taken: by the id of their content section. A first attempt without it wrote the site's menu and not the content; that file was deleted before anything was committed.
- Not captured: two lessons on the broker's education site, which refused the request; the page on corporations for the W-8BEN-E; the customer agreement.
- Read in full.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | Interactive Brokers pages on tax for non-US persons (December 2026)

- Filed as the owner approved: tier 1 with the same split as the two earlier sources from the broker. What the firm says it asks of customers, withholds and reports is the record of its statement on 10 December 2026; what it says about American tax law is a broker's summary. Limits on the source page: the pages are undated, their examples are from 2018 and their table of rates is headed 2012; each says it is not tax advice; Switzerland appears as one table row; and they are not the contract.
- Source page: [[interactive-brokers-tax-pages-2026-12]]. Read in full.
- [[withholding-tax]]: the section on the United States now has the broker's part (the W-8 at opening, 30 percent or the treaty rate, 15 percent for Switzerland in its table, the form's validity, what happens without a valid form, Form 1042-S and the dividend report, depository receipts), and the row for the United States is filled in.
- [[interactive-brokers]]: five lines under "For a Swiss resident", and the gap narrowed to the dividends of other countries' shares.
- As the owner agreed, two points are recorded as the wiki's reading: that these pages, which speak of customers outside the United States in general, apply to a Swiss resident's account with the UK company; and that after a lapsed form the extra tax comes back only through an American tax return and is outside the Swiss credit, which combines this source with the federal sheet and the ordinance.
- As the owner agreed, the disagreement inside the pages is recorded without a choice: without a valid form one page says 30 percent as a non-US person, another 28 percent as a US person. It is on the source page under "Where the pages disagree with each other". No conflict callout between sources was needed; the rates match the two federal sources.
- Updated: [[sif-usa-treaty-effects-2020]] (pointer), the overview, the index and [[source-suggestions-2026-12]].
- Not captured: two lessons on the broker's education site, which refused the request.
- Still open: what the broker deducts from the dividends of shares outside the United States and Canada; which of its papers a Swiss tax office accepts; any American source.
- Next, as the owner agreed: the tax administration's leaflet on the credit for foreign taxes at source.
- Five videos remain queued.

## [2026-12-10] ingest | queue the tax administration's leaflet on the credit for foreign taxes at source (DA-M)

- As the owner approved, the next source after the broker's pages on tax is the leaflet to which the federal sheet on the agreement with the United States points for the Swiss credit.
- Captured: [[estv-leaflet-da-m-foreign-tax-credit-2020]], 4 pages in German with the version mark October 2020, in 73 paragraphs numbered at capture. The PDF is in the Drive folder.
- Found on the tax administration's page of leaflets on withholding tax, which lists it with the date 9 October 2023. The address that the federal sheet gives for the leaflets no longer exists.
- How the text was taken: pages 1 to 3 are printed in two columns, so the lines were taken with their positions and read column by column. The capture has the same letters and digits as the PDF, counted character by character, less the page feet; the annex's table was compared by eye with an image of the page.
- Read in full.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | Leaflet DA-M of the Federal Tax Administration on the credit for foreign taxes at source (October 2020)

- Filed as the owner approved: tier 1 as the administration's own guidance, with limits. It is not law, its version mark is October 2020 and so it is older than the version of the ordinance the wiki read, its example uses invented figures, and it says nothing on any canton's form or tariff.
- Source page: [[estv-leaflet-da-m-foreign-tax-credit-2020]]. Read in full.
- [[withholding-tax]]: the section on the Swiss credit now has the form DA-1, how debt interest and costs are shared out, and the administration's example, in which CHF 140.10 is credited of CHF 361.50 of Dutch tax.
- As the owner agreed, the wiki's own reading that the credit can fall short where debt interest is set against the income is replaced by the leaflet's example. The illustration with invented figures is gone from [[withholding-tax]]. What the example means for a mortgage stays labelled as the page's reading: the leaflet speaks of debt interest and total assets and names no kind of debt.
- As the owner agreed, one difference is marked as a conflict on [[withholding-tax]], on the leaflet's page and on [[swiss-foreign-tax-credit-ordinance-2024]]: the leaflet states a flat 5 percent for other expenses on dividends and interest without saying for whom, and the ordinance limits it to companies and business assets. The ordinance is named as the stronger source.
- The source page checks the example's arithmetic and records that its figures are rounded in ways the leaflet does not explain, by a few rappen.
- Updated: [[swiss-foreign-tax-credit-ordinance-2024]] (four pointers and the conflict note), [[sif-usa-treaty-effects-2020]] (pointer), the overview, the index and [[source-suggestions-2026-12]].
- Still open: what becomes of foreign tax above the maximum amount; how the tax rates are taken from a real assessment; which papers prove the foreign tax; the Finance Department's ordinance; the canton's form and tariff.
- Next, as the owner agreed: the federal sheet on the agreement with Germany.
- Five videos remain queued.

## [2026-12-10] ingest | queue the federal sheet on the agreement with Germany, with the leaflet R-D-M

- As the owner approved, the next source after the leaflet on the credit is the federal sheet on the agreement with Germany.
- The sheet turned out to be one page, status 1 December 2023, that says nothing on German dividends itself and points to a leaflet of the Federal Tax Administration, which its contents list names as its third item. The leaflet (R-D-M, February 2024, 4 pages) was therefore captured with it, as one source in three parts: the sheet, the leaflet, and the tax administration's page for Germany.
- Captured: [[sif-germany-treaty-effects-2023]], in 183 paragraphs numbered at capture. Both PDFs are in the Drive folder.
- How the text was taken: the sheet from its layout text; the leaflet, which is printed in two columns, from its lines with their positions. Both have the same letters and digits as their PDFs, less the page feet; the leaflet's table was compared by eye with an image of the page.
- Recorded as printed: one item of the leaflet is headed as being about a seat in Germany and carries the wording of the item on abuse.
- Read in full.
- Not filed: the takeaways note is with the owner, who is asked to confirm that the sheet and the leaflet are filed as one source.

## [2026-12-10] ingest | federal sheet on the agreement with Germany, with the leaflet on relief from German tax (R-D-M)

- Filed [[sif-germany-treaty-effects-2023]] at tier 1, as the owner confirmed: the sheet of 1 December 2023, the leaflet of February 2024 and the tax administration's page for Germany as one source, with its limits (two dates and neither recent, a disclaimer, a Swiss account of German law, a slip in the print).
- [[withholding-tax]]: a new section on Germany (26.375 percent deducted, 15 left to Germany, relief by refund or exemption from the German Federal Central Tax Office, online, within four years, with a certificate of residence and the German custodian's tax certificate; who gets no relief; German funds); the Germany row of the table by market filled in; the exception for Germany added to the rules of the credit; three readings under "In practice"; gaps and criticisms rewritten.
- The 11.375 points: the takeaways note called this the wiki's own reading. While filing, the figure turned up in a source already held, a footnote in circular no. 24's annex for Swiss funds as at 1 January 2017. It is now cited from there, and only its application to an individual's dividend is labelled as the wiki's reading.
- [[interactive-brokers]]: the broker's voucher for German shares put beside the tax certificate that the leaflet asks for, with the statement that neither source says the one is the other, as the owner agreed.
- Pointers on the source pages of the credit leaflet, the treaty overview, the broker's website and circular no. 24. Overview, index and suggestions updated.
- Nothing in the source contradicts the wiki. Next, as the owner agreed: the federal sheet on the agreement with the United Kingdom.

## [2026-12-10] ingest | queue the federal sheet on the agreement with the United Kingdom

- As the owner approved, the next source after the one on Germany is the federal sheet on the agreement with the United Kingdom.
- Captured: [[sif-uk-treaty-effects-2025]], the sheet of four pages, status 1 January 2025, and the tax administration's page for the United Kingdom, in 144 paragraphs numbered at capture. The PDF is in the Drive folder.
- How the text was taken: from the PDF's characters with their positions, because the usual extraction of this file puts spaces inside words. The capture has the same letters and digits as the PDF, less the page feet, and the table was compared by eye with an image of the page.
- Recorded as printed: the table's remarks column points to three numbered remarks on dividends and the text has two.
- Read in full.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | federal sheet on the effects of the agreement with the United Kingdom (status 1 January 2025)

- Filed [[sif-uk-treaty-effects-2025]] at tier 1, as the owner confirmed, with its limits: one date, a disclaimer, a Swiss account of British law, no time limits, and a table that counts a remark the text does not have.
- [[withholding-tax]]: a new section on the United Kingdom (no British tax at source on the dividends of UK-resident companies; 20 percent on what UK property companies pay out of exempt profits, relieved to 15 by refund only, on a form that passes through the canton and the Federal Tax Administration; 20 percent on interest with many exceptions); the United Kingdom's row of the table by market rewritten; one reading under "In practice"; gaps and criticisms updated; British stamp duty listed as a gap.
- Conflict recorded, as the owner agreed: the treaty overview of 2026 says in one note that the United Kingdom levies no tax at source, and the sheet has 20 percent on property companies' distributions and on interest. The callout stands on [[withholding-tax]], on the sheet's page and on [[sif-treaty-limits-foreign-taxes-2026]], and names the sheet as the stronger source on this point.
- Pointers on [[interactive-brokers]] and on the page of circular no. 24, whose table for funds has six years for Great Britain. Overview, index and suggestions updated.
- Next, as the owner agreed: the federal sheet on the agreement with France.

## [2026-12-10] ingest | queue the federal sheet on the agreement with France

- As the owner approved, the next source after the one on the United Kingdom is the federal sheet on the agreement with France.
- Captured: [[sif-france-treaty-effects-2022]], the sheet of five pages, status 1 January 2022, and the tax administration's page for France, in 148 paragraphs numbered at capture. The PDF is in the Drive folder.
- How the text was taken: from the PDF's characters with their positions, as for the sheet on the United Kingdom. The capture has the same letters and digits as the PDF, less the page feet, and the table was compared by eye with images of the two pages it stands on.
- Recorded as printed: the contents on page 1 do not match the sheet's headings word for word, and a title in section II names paragraph 1 of an article where the text under it names paragraph 2.
- Read in full.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | federal sheet on the effects of the agreement with France (status 1 January 2022)

- Filed [[sif-france-treaty-effects-2022]] at tier 1, as the owner confirmed, with its limits: an old date, a disclaimer, a Swiss account of French law, no rate for a natural person who has handed in no form, an additional agreement in force since 2025 that it cannot reflect, and loose editing.
- [[withholding-tax]]: a new section on France (12.8 percent of French tax on a natural person's dividend where a certificate of residence on form 5000, confirmed by the canton, was handed in before the due date; otherwise a higher deduction and a refund down to 12.8 with forms 5000 and 5001; the route through the canton; the limit of 31 December of the second year; the papers); France's row of the table by market rewritten; one reading under "In practice"; gaps and criticisms updated; a French tax on share purchases listed as a gap.
- The comparison with the broker's prices is carried as the wiki's own reading, as the owner approved: on the assumption that 25 percent is deducted, which is the sheet's rate for legal persons, the excess is 12.2 points, and the broker's EUR 125 and EUR 50.00 equal that excess on dividends of about EUR 1,025 and EUR 410.
- Conflict recorded, which the takeaways note did not name: the tax administration's page on the reclaim forms limits a refund to the part of the tax above the agreed maximum, 15 percent for France, and the sheet has a refund down to 12.8 percent. The callout stands on [[withholding-tax]], on the sheet's page and on [[sif-treaty-limits-foreign-taxes-2026]], and names the sheet as the stronger source for France.
- Pointers on [[interactive-brokers]], on the page of circular no. 24, whose table for funds has 30 percent, the same forms and two years for France, and on the page of the broker's website. Overview, index and suggestions updated.
- Next, as the owner agreed: the federal sheet on the agreement with the Netherlands.

## [2026-12-10] ingest | queue the federal sheet on the agreement with the Netherlands

- As the owner approved, the next source after the one on France is the federal sheet on the agreement with the Netherlands.
- Captured: [[sif-netherlands-treaty-effects-2022]], the sheet of two pages, status 1 January 2022, and the tax administration's page for the Netherlands, in 60 paragraphs numbered at capture. The PDF is in the Drive folder.
- How the text was taken: from the PDF's characters with their positions, as for the sheets on the United Kingdom and France. The capture has the same letters and digits as the PDF, less the page feet, and the table was compared by eye with an image of the page.
- Recorded as printed: the contents name two forms that the file does not contain.
- Read in full.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | federal sheet on the effects of the agreement with the Netherlands (status 1 January 2022)

- Filed [[sif-netherlands-treaty-effects-2022]] at tier 1, as the owner confirmed, with its limits: an old date, a disclaimer, a Swiss account of Dutch law, no sentence on private shareholders and loose editing.
- [[withholding-tax]]: a new section on the Netherlands (a Dutch dividend tax of 15 percent; relief in full for companies with holdings from 10 percent and for pension institutions and social insurance, none for others; no tax at source on interest; the Dutch form IB 92 Universeel and five years for a refund); the Netherlands' row of the table by market rewritten; one reading under "In practice"; gaps and criticisms updated.
- Carried as the wiki's own reading, as the owner approved: an individual has nothing to reclaim in the Netherlands, because the Dutch tax equals what the agreement allows. It rests on the sheet's row for other recipients and on the credit leaflet's example, which has 15 percent of Dutch tax that cannot be reclaimed.
- No conflict: the sheet agrees with the treaty overview, with the credit leaflet's example and with the table for funds in circular no. 24.
- Pointers on [[interactive-brokers]], whose fee lists for vouchers and reclaims do not name Dutch shares, and on the pages of the credit leaflet, of circular no. 24 and of the treaty overview. Overview, index and suggestions updated.
- Next, as the owner agreed: the federal sheet on the agreement with Japan.

## [2026-12-10] ingest | queue the federal sheet on the agreement with Japan

- As the owner approved, the next source after the one on the Netherlands is the federal sheet on the agreement with Japan.
- Captured: [[sif-japan-treaty-effects-2023]], the sheet of three pages, status 1 June 2023, and the tax administration's page for Japan, in 72 paragraphs numbered at capture. The PDF is in the Drive folder.
- How the text was taken: from the PDF's characters with their positions, as for the sheets on the United Kingdom, France and the Netherlands. The capture has the same letters and digits as the PDF, less the page feet, and the table was compared by eye with an image of the page.
- Recorded as printed: the contents name pages 4 to 10 with translations of forms, which the file of three pages does not contain; three web addresses are divided at a line end with a hyphen, which is kept.
- Read in full.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | federal sheet on the effects of the agreement with Japan (status 1 June 2023)

- Filed [[sif-japan-treaty-effects-2023]] at tier 1, as the owner confirmed, with its limits: a date of 2023, a disclaimer, a Swiss account of Japanese law, a rate for listed shares that is only half-stated, no time limit for a refund and loose editing.
- [[withholding-tax]]: a new section on Japan (a Japanese tax of 20 percent in the table and 15.315 percent on certain dividends of listed companies; 10 percent left by the agreement for an ordinary shareholder; relief as a rule at source, on an application on form 1 handed to the Japanese company or its paying agent before the due date; a refund on form 11 otherwise); Japan's row of the table by market rewritten; one reading under "In practice"; gaps and criticisms updated. With this the page has, for each of the seven markets the owner chose, what is deducted there.
- Carried as the wiki's own reading, as the owner approved: on a listed share from which 15.315 percent was deducted, 5.315 points are above what the agreement leaves Japan. The sheet has both figures and not the sum.
- No conflict: the sheet agrees with the treaty overview of 2026 on dividends, holdings, pension institutions, interest and royalties, and with the reclaim-forms page on what is refunded.
- Pointers on [[interactive-brokers]], whose lists of voucher and reclaim requests do not name Japanese shares, and on the treaty overview's page. Overview, index and suggestions updated.
- Next, as the owner agreed: the federal sheet on the agreement with Ireland.

## [2026-12-10] ingest | queue the federal sheet on the agreement with Ireland

- As the owner approved, the next source after the one on Japan is the federal sheet on the agreement with Ireland.
- Captured: [[sif-ireland-treaty-effects-2022]], the sheet of two pages, status 1 January 2022, and the tax administration's page for Ireland, in 47 paragraphs numbered at capture. The PDF is in the Drive folder.
- How the text was taken: from the PDF's characters with their positions, as for the sheets on the United Kingdom, France, the Netherlands and Japan. The capture has the same letters and digits as the PDF, less the page feet, and the table was compared by eye with an image of the page.
- Recorded as printed: a garbled sentence on the rate in the first remark, and one web address divided at a line end after a hyphen, which is kept.
- Read in full.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | federal sheet on the effects of the agreement with Ireland (status 1 January 2022)

- Filed [[sif-ireland-treaty-effects-2022]] at tier 1, as the owner confirmed, with its limits: an old date, a disclaimer, a Swiss account of Irish law, a main point that is hedged with no exception named, nothing on funds and loose editing.
- [[withholding-tax]]: a new section on Ireland (an Irish tax on dividends of 25 percent that Irish law does not levy where the recipient is resident in a treaty state; as a rule nothing from a Swiss resident and then no Swiss credit; 15 under the agreement where the tax is levied; Irish forms, no time limit given); the row for Ireland and Luxembourg split in two and Ireland's rewritten; one reading under "In practice"; gaps and criticisms updated.
- Conflict recorded, as the owner agreed, on [[withholding-tax]], on the sheet's page and on the treaty overview's page: the overview's note for eight states says Ireland levies no tax at source, and the sheet has a tax of 25 percent that is not levied on residents of treaty states. The sheet is named the stronger source on the detail; the overview is the newer. For the ordinary dividend to a Swiss resident the two agree.
- Carried as the wiki's own reading: what the table's pairs of figures mean, and that where 25 percent was deducted 10 points are for a refund in Ireland and 15 for the Swiss credit.
- The fund question stays a gap: the sheet has nothing on funds set up in Ireland.
- Pointer on [[interactive-brokers]]. Overview, index and suggestions updated.
- Next, as the owner agreed: the federal sheet on the agreement with Luxembourg.

## [2026-12-10] ingest | queue the federal sheet on the agreement with Luxembourg

- As the owner approved, the next source after the one on Ireland is the federal sheet on the agreement with Luxembourg.
- Captured: [[sif-luxembourg-treaty-effects-2022]], the sheet of two pages, status 1 January 2022, and the tax administration's page for Luxembourg, in 45 paragraphs numbered at capture. The PDF is in the Drive folder.
- How the text was taken: from the PDF's characters with their positions, as for the other sheets of the series. The capture has the same letters and digits as the PDF, less the page feet, and the table was compared by eye with an image of the page.
- Recorded as printed: the contents name a form that the file does not contain, and two words in the table's column for the procedure stand on the lines of two rows.
- Read in full.
- Not filed: the takeaways note is with the owner.

## [2026-12-10] ingest | federal sheet on the effects of the agreement with Luxembourg (status 1 January 2022)

- Filed [[sif-luxembourg-treaty-effects-2022]] at tier 1 with its limits: an old date, a disclaimer, a Swiss account of Luxembourg law, no sentence on private shareholders, nothing on funds and loose editing. The tier, the limits and the reading below were put to the owner in the takeaways note; the owner's reply was to move on.
- [[withholding-tax]]: a new section on Luxembourg (a Luxembourg tax on dividends of 15 percent; relief in full for companies with a holding of 10 percent held for two years and for pension institutions, none for others; no Luxembourg tax named on interest from bonds and bank deposits; the Luxembourg form 901bis; a relief application before the year's first distribution and a refund application by 31 December of the following year); Luxembourg's row of the table by market rewritten; one reading under "In practice"; gaps and criticisms updated.
- Carried as the wiki's own reading: an individual has nothing to reclaim in Luxembourg, because the Luxembourg tax equals what the agreement allows. It rests on the sheet's row for other recipients and on the ordinance's rule for the credit. The same position as for the Netherlands.
- No conflict: the sheet agrees with the treaty overview on dividends, holdings, pension institutions and interest.
- The fund question stays a gap: the sheet has nothing on funds set up in Luxembourg.
- Pointers on [[interactive-brokers]] and on the treaty overview's page. Overview, index and suggestions updated.
- With this, each state on the owner's list is read for shares held directly. A source on funds was proposed to the owner and is open; no fund was named.

## [2026-12-11] ingest | Rayner Teo, "The Ultimate Stock Trading Course (for Beginners)" (April 2019)

- Filed as tier 4, as the owner approved: creator content from a seller of trading courses, with no test and no record. 97 minutes of automatic captions; slides and charts are not in the capture.
- [[rayner-stock-trading-course]] written from the queued stub: terms and four orders, fundamentals in outline, a framework of trend (200-period moving average), area of value (support, trend line or moving average) and entry trigger (reversal candle), a size rule of 1% of the account at risk, a worked example and three styles of trading. The author says his charts are picked; there is no rule for selling.
- New strategy page [[trend-pullback-with-candle-trigger]], status `idea`, as the owner approved. Its trend test, market filter, entry and size rule are exact; the area, the trigger shapes, the stop distance and the exit are open. Compared there with [[pullback-to-broken-swing-level]].
- Conflicts marked. On [[order-types]]: the course states the loss at a stop as a fixed sum and calls a market order guaranteed; the planned broker's own definitions say neither is. The broker is the stronger source. On [[technical-analysis]] and [[moving-averages]]: the course teaches the 50-period average as a place to buy and the 200 as a trend test; it is added to the existing callouts as a tier 4 voice that changes nothing in the weighing.
- Also updated: [[rayner-teo]] (what he teaches, what he sold in 2019, the contrast with a guest he credits), [[position-sizing]], [[risk-reward-ratio]], [[short-selling]] (the first outline of the steps in the wiki, tier 4), [[day-trading]], [[trend-following-and-breakouts]], [[backtesting-pitfalls]], [[paper-trading]], [[finance-video-red-flags]], [[value-investing]].
- The course's claim that stocks with a low price-to-book ratio are proven to outperform is recorded as unsupported and put on [[source-suggestions-2026-12]] as a gap, as the owner agreed, with a candidate source for candle shapes beside it.
- Overview, index and suggestions updated: 59 sources, 4 videos queued, five strategy pages, all with status `idea`.

## [2026-12-17] ingest | Humphrey Yang, "Renting vs. Buying a Home: The 8.71% Rule" (May 2023)

- Filed as tier 4: creator content with affiliate links and no source for any figure. Filed without waiting for a reply to the note, under the owner's direction of 2026-12-17 to keep building for a set time; the tier and the scope are as the note proposed.
- [[yang-renting-vs-buying]] written from the queued stub: the rule's three parts on a $500,000 home (property tax 1.11%, maintenance 1%, cost of capital 6.6%), the rule itself, the flaws he lists and his conclusion.
- [[housing-as-an-investment]]: new section on the rule. The wiki's own arithmetic, labelled as such, shows that the rule credits the rise in value against the down payment only; with the whole home counted, his figures give a break-even rent of 7.18% of the price with no inflation, 5.58% at 2% and 4.78% at 3%, before the insurance and transaction costs he also leaves out. A judgment call: the correction is this page's, not a source's, and stays marked that way until a source confirms or corrects it.
- His two return figures added to the table of property against shares and to its Conflict callout as an unsourced tier 4 voice.
- Also updated: [[humphrey-yang]] (two videos read, one queued), [[finance-video-red-flags]] (a misstated sum, and a rule to two decimals from rounded inputs).
- Gaps recorded: Ben Felix's video on the 5% rule, and sourced figures for the two returns.
- Overview, index and suggestions updated: 60 sources, 3 videos queued.

## [2026-12-17] setup | PDF capture, page-number check and quotation check

- New tool `tools/pdf_capture.py`: takes a PDF from an address or from disk and writes its text to `raw/<kind>/<slug>-raw.md` (kinds: papers, books, reports, letters, filings), with the address, retrieval date, size, SHA-256 and page count in the header and every page under a line `[p. N]`. N is the page's position in the file. A scanned PDF is refused. The PDF itself stays outside the repository and goes to the Drive folder. Tested on a federal circular already in the wiki: same SHA-256 as recorded at its ingest.
- `tools/check_locators.py` now also checks cited pages (`p. 12`, `pp. 12–14`) against page-marked captures, and with `--all` the page numbers a source page gives for its own capture.
- New tool `tools/check_quotes.py`: a quotation followed by a page locator must stand on the cited pages of the capture. It covers page-marked captures only; transcripts and numbered articles are still checked by hand.
- Built under the owner's direction of 2026-12-17 to build the pipeline for papers and books. The layout table in `CLAUDE.md` does not list these tools or `raw/papers/` yet; adding them is proposed to the owner and left to them.

## [2026-12-17] ingest | First research batch: ten sources on active management, trading costs, long-run returns and Buffett's letters

- Read as a batch under the owner's direction of 2026-12-17 to research credible sources widely and to keep building for 90 minutes. No takeaways note was sent before filing, which the ingest steps in `CLAUDE.md` still ask for; the owner is told, and the rules file is unchanged.
- Tier 2, nine sources: [[sharpe-arithmetic-of-active-management-1991]], [[barber-odean-trading-is-hazardous-2000]], [[barber-lee-liu-odean-day-trading-skill]], [[barber-lee-liu-odean-day-traders-learn]], [[jorda-rate-of-return-on-everything-2017]], [[nobel-2013-understanding-asset-prices]], [[berkshire-letter-2013]], [[berkshire-letter-2016]], [[berkshire-letter-2017]]. Tier 4, one: [[felix-renting-vs-buying-5-percent-rule]], the video the Yang ingest had listed as a gap.
- How: the eight PDFs were captured with `tools/pdf_capture.py` and put in the Drive folder, with the file ids on the source pages. Six readers worked in parallel and wrote only those eight source pages. The Sharpe and Felix pages and every topic page were written afterwards, once for the whole batch.
- New concept pages: [[market-efficiency-and-return-predictability]] and [[long-run-asset-returns]].
- Changed: [[index-funds]] (the arithmetic, the fund studies, households, Buffett in writing and his ten-year bet), [[investor-behaviour]] (what trading cost households; losing day traders who go on), [[day-trading]] (what the Taiwan studies measured), [[housing-as-an-investment]] (long-run data for 16 countries, the 5% rule), [[value-investing]], [[intrinsic-value]], [[margin-of-safety]], [[technical-analysis]], [[trend-following-and-breakouts]], [[time-in-the-market]], [[market-bubbles]], [[stock-return-skew]], [[global-diversification]], [[bonds]], [[leverage]], [[investment-industry-incentives]], [[warren-buffett]], [[berkshire-hathaway]], [[humphrey-yang]], [[yang-renting-vs-buying]], [[source-suggestions-2026-12]].
- Conflicts marked: on [[index-funds]], the date of the first index fund (a creator's 1976 against the survey's 1971 and 1975); on [[long-run-asset-returns]], a yearbook figure of 1.3% a year for real estate as a creator reports it against the paper's 7.05% for housing. Existing callouts on [[index-funds]], [[housing-as-an-investment]] and [[day-trading]] gained the new sources.
- Judgment calls. Tier 2 for the two Taiwan drafts and the returns paper although they are working versions; each source page says so, and the second draft is visibly unfinished and dated October 2017. Tier 4 for Felix despite his profession, as the rule on creator content requires. The finding that both rent-or-buy rules leave out the rise in value of the part bought with the loan is this wiki's arithmetic and stays marked as such until a source confirms it. The owner's point that a claim made by many voices deserves attention is handled on the pages by saying where a claim is widely held and then checking it against the strongest source; repetition by creators who copy one another still counts once. No rule was changed for this.
- Not obtained: three sites refused the download (the American Mathematical Society's Notices, the US Securities and Exchange Commission and UBS) and were left alone; one firm's paper links returned abstracts only. The sources wanted from them are listed on [[source-suggestions-2026-12]] for the Drive folder. No book was taken from a site that shares books without the rights holders' permission.
- Not created: entity pages for the academics and for Ben Felix. Their names appear on the source pages only.
- Overview and index updated: 70 sources, tier 2 from 1 to 10, 3 videos still queued.

## [2026-12-17] setup | Source count tool, and links from older pages to the long-run returns page

- New tool `tools/source_stats.py`: counts the source pages by status, tier and kind from their frontmatter, and names any PDF capture whose source page has no Drive id. It changes nothing. Run against the overview after the first research batch it gives the same figures: 70 ingested, 3 queued; tier 1: 22, tier 2: 10, tier 3: 12, tier 4: 26.
- [[compounding]], [[monthly-index-fund-investing]] and [[beginner-investing-videos-compared]] said that every long-run return figure in the wiki lacked a source. Each now points to [[long-run-asset-returns]] and, for the index-fund claim, to [[index-funds]].
- [[source-suggestions-2026-12]]: the row for Ben Felix's video corrected to read as filed.
- As with the tools added earlier today, the layout table in `CLAUDE.md` does not list this tool; that is left to the owner.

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

## [2026-12-17] setup | Article capture handles pages published as preformatted text

- `tools/article_capture.py` took a page whose whole text sits in one preformatted block as a single paragraph, which left nothing to cite. Berkshire Hathaway's letters for 1977 to 1997 are published that way. The tool now treats a blank line inside such a block as a paragraph break: the letter for 1992 comes out as 160 numbered paragraphs instead of 2. Pages built from ordinary paragraph tags are captured as before.
- Captured with it for a third batch, not yet read at this entry: the letters for 1987, 1992 and 1993. Captured as PDFs: the letter for 2011 and the Nobel committee's background paper of 2017 on Richard Thaler's work.

## [2026-12-17] ingest | Third research batch: four Buffett letters and the Nobel committee's paper on Thaler

- Sources, all tier 2: [[berkshire-letter-1987]], [[berkshire-letter-1992]], [[berkshire-letter-1993]] (web pages, cited by paragraph), [[berkshire-letter-2011]] and [[nobel-2017-thaler-background]] (PDFs in the Drive folder, cited by page). One reader per source wrote the source page; the topic pages were then updated once. Quotations from the three older letters were checked by script against the cited paragraph, because the quotation tool covers page captures only.
- [[margin-of-safety]] now has a primary statement: Buffett's own, in the letter for 1992, credited there to Graham. The size of a margin is still given by no source, and Graham's text is still unread.
- New sections: value against growth on [[value-investing]]; Mr. Market and the committee's survey on [[investor-behaviour]]; Buffett on concentration and risk, and on gold, on [[asset-allocation]]; US Treasury bills against inflation and tax, 1965 to 2011, on [[inflation-and-cash]]; his view of bonds in 2012 on [[bonds]]; pension defaults on [[tax-advantaged-accounts]]; behavioural findings and his reply on [[market-efficiency-and-return-predictability]]. Also changed: [[intrinsic-value]], [[warren-buffett]], [[berkshire-hathaway]], [[source-suggestions-2026-12]], [[overview]], [[index]].
- Conflicts marked: Markowitz against Buffett on what risk is and whether to spread (neither rated stronger; both tier 2, neither with return data on the point), on [[asset-allocation]]; the lecture against the letter for 1987 on whether he sells a share that has become overpriced (the letter rated stronger for its date), on [[value-investing]].
- Not a conflict, in the wiki's reading: his sentence that a low price-to-book ratio does not settle value, against the research finding that such shares earned more on average. One is about a single purchase, the other about a group.
- Judgment calls: as with the first two batches, no note was sent to the owner before filing, under the owner's direction of 2026-12-17; the rules file is unchanged. The letters are tier 2 as letters from an investor with a long audited record, each reporting on his own company. Not done in this batch: [[funded-pensions]], [[dollar-cost-averaging]], [[index-funds]], [[stock-return-skew]] and [[long-run-asset-returns]], for which the readers reported relevant passages (the Danish and Swedish pension findings, the research on commitment, the index-fund advice of 1993 with its condition, and the US figures for 1965 to 2011).
- The wiki now rests on 82 sources, 22 of them tier 2.

## [2026-12-17] ingest | Third research batch, follow-up on five more pages

- The pages the previous entry listed as not done are now updated from the same five sources: [[index-funds]] (the advice of 1993 to the investor who does not understand businesses, with its other half for the one who does), [[stock-return-skew]] (the conflict callout now has its first-hand source, which carries both rules), [[funded-pensions]] (compulsory and automatic saving in the research), [[dollar-cost-averaging]] (buying over time, and the research on committing in advance) and [[long-run-asset-returns]] (two US figures for 1965 to 2011 in the table of other return figures).
- No new source and no new conflict.

## [2026-12-17] setup | Quotation check can read paragraph-cited sources

- `tools/check_quotes.py --paras` now also checks a quotation against the numbered paragraph it is cited to, for captures made by the article tool. Without the option the tool works as before, on page captures only, and reports 0 not found for 610 quotations.
- With the option it checks 1,612 quotations and flags 60. None is in the pages of the third research batch. Half concern the court filings in [[ftc-v-warrior-trading-2022]]; the rest are spread over the broker's pages, the Grimes articles, two tax circulars and one background text. They have not been gone through one by one. Some will be the tool misreading a term in quotation marks, a figure label or a quotation inside a quotation, and some may be real misquotations. That is work for the next lint pass, after which the option can become the default.
- Later the same day: the tool now ignores the block-quotation marks that the capture puts at the start of each line of a quoted passage. That cleared 24 of the 60, all of them the tool's misreading. 36 remain open across 13 sources and are still not gone through one by one.
- A second fix compares single and double quotation marks as one, for a quotation inside a quotation. What is left after it was looked at by search, not yet by reading. About a dozen quotations cannot be found anywhere in their capture: in [[ftc-v-warrior-trading-2022]] (three, cited from Ross Cameron source pages), the Grimes articles (seven, some of them labels in charts, which the capture does not hold), [[interactive-brokers-support-pages-2026-12]] (one), [[warrior-trading-ftc-settlement-statement]] (one) and two terms on [[volatility-funds]]. Each is either wording that differs slightly from the source, text read from an image, or a misquotation, and each needs a check by hand against the original. The others stand in the capture, in a paragraph other than the one cited or as a term in quotation marks. The list is printed by `python3 tools/check_quotes.py --paras`.
- Correction to the bullet above, after reading the lines: the three flags on the court filing, and the ones on the company statement and the broker's support pages, were the tool's misreading and not misquotations. In the first case the quoted words are the creator's, cited by timestamp, with the filing cited later in the same line; in the others the capture holds a link inside the quoted sentence. The tool now handles both, and the two terms on [[volatility-funds]] lost their quotation marks. 24 flags remain. Eight quotations on the Grimes source pages and two topic pages cannot be found anywhere in the captures and still need a check by hand; some are labels in charts and tables, which the capture does not hold.
- Six of the remaining flags were then read against the captures and were real, small slips in pages filed earlier: words of the wiki's own inside quotation marks on [[backtesting-pitfalls]], and five quotations on [[moving-averages]], [[grimes-death-cross]], [[grimes-fibonacci-conclusions-part-2]] and [[grimes-200-day-moving-average]] that gave the sense and not the exact words (a dropped comma, a shortened phrase, a corrected slip of the author's). All six now give the source's words. No meaning changed. The flags that remain are terms in quotation marks, headings, a chart label and quotations the tool pairs with the wrong citation; they are still to be gone through.
- State at the end of the day: without the option, 610 quotations on page captures, 0 not found. With it, 1,605 quotations, 15 not found: terms of art in quotation marks whose paragraph is not the one cited, two headings, a chart label, and a source page that cites a part of the court filing by its own paragraph numbers. None has been found to change a meaning. They are the next lint pass's first job, and the option stays off by default until they are settled.

## [2026-12-17] schema | Research stretches, "widely held", and the tools built for them

- Approved by the owner on 2026-12-17. `CLAUDE.md` now has:
- **Research stretches** under "Operations": only when the owner asks, for a stated time or number of sources. Claude finds the sources, files them as batches without the note before filing, pushes each batch and each capture as it goes, logs the judgment calls, and reports at the end what the notes would have said. Outside a stretch the note before filing applies as before.
- **What stays with the owner in every case:** where price data comes from, anything that costs money, which hosts are allowed, scheduled or recurring work, changes to the rules file, and the trader rules.
- **Sources Claude finds** under "Where sources come from": only lawfully offered copies; a site that refuses a download by script is left alone; what cannot be had is listed as wanted in the Drive folder.
- **How widely a claim is held** under "Source credibility": recorded on the page apart from the tier, a reason to check against the strongest source, never a reason to raise a tier; voices that go back to one origin count once.
- **Layout and checks:** rows for `tools/pdf_capture.py`, `tools/check_quotes.py` and `tools/source_stats.py`, the capture folders by kind, page locators for PDF captures, the rule that words in quotation marks before a citation are the source's exact words, and the quotation check in the ingest and lint steps.
- Not written in, because it was not put to the owner: which tier a prize lecture or a working draft gets. Both were filed as tier 2 with their ties recorded on the source pages.

## [2026-12-17] schema | Tier of prize lectures and working drafts

- Approved by the owner on 2026-12-17. `CLAUDE.md`, under "Source credibility", now says that a working draft by identifiable academic authors and a prize lecture are tier 2, that the source page says which of the two it is, and that the author's ties go on the source page as conflicts of interest. This is how today's batches were already filed; no page changes.

## [2026-12-17] ingest | Fourth research batch (six sources)

Second research stretch, asked for by the owner on 17 December 2026 for 90 minutes. Filed without the per-source note, under "Research stretches".

- Sources, all tier 2: [[odean-do-investors-trade-too-much-1999]], [[barber-lee-liu-odean-how-much-do-investors-lose-2009]], [[kahneman-nobel-lecture-2002]], [[sharpe-nobel-lecture-1990]], [[sharpe-the-sharpe-ratio-1994]], [[berkshire-letter-2005]]. Five PDFs are in the Drive folder; the Sharpe article was a web page.
- New page: [[sharpe-ratio]]. Changed: [[investor-behaviour]] (two studies read first-hand, Kahneman on loss aversion), [[day-trading]], [[position-sizing]], [[index-funds]], [[investment-industry-incentives]], [[asset-allocation]] (the pricing model in Sharpe's account), [[market-efficiency-and-return-predictability]], [[backtesting-pitfalls]], [[source-suggestions-2026-12]], [[overview]], [[index]].
- Judgment calls. Tiers: the two published studies are tier 2 as journal articles; the two prize lectures are tier 2 under the rule for prize lectures, and each page says they are argument and no test; Sharpe's article is tier 2 although the capture does not show peer review; the letter is tier 2 for Buffett's reasoning, and its figure of 20% for costs is recorded as a guess.
- Independence. Odean's study of 1999 uses the data of his study of 1998, and the households of 2000 are other customers of the same broker: recorded as one broker and not three samples. Kahneman's lecture and the Nobel committee's paper of 2017 go back to the same work and count once on loss aversion.
- Conflicts. No new callout. The callout on [[investor-behaviour]] (costs or choice of shares) now cites both studies first-hand, and the one on [[asset-allocation]] (Markowitz against Buffett) now says how Sharpe's beta differs from the one Buffett attacks.
- A correction to a source page: the survey of 2013 gives Odean's result with p-values of about 0.07. In the study itself those numbers are standard errors of estimates marked as significant. The survey's page now says so.
- Against the wiki's earlier wording: Taiwan's equity funds earned more than their benchmark after expenses in 1995 to 2005, with weak support. It is recorded on [[index-funds]] and [[market-efficiency-and-return-predictability]] beside the US fund studies, as a different market and not as a conflict.
- Left out: the letter's derivatives and debt passages wait for the fifth batch, which has two more letters on the subject. No page for the capital asset pricing model of its own; it is a section of [[asset-allocation]]. The equations of Sharpe's article are images and were not read.

## [2026-12-17] ingest | Fifth research batch (five sources)

Second research stretch, continued. Filed without the per-source note, under "Research stretches".

- Sources: [[estv-circular-15-bonds-and-derivatives-2017]] (tier 1), [[berkshire-letter-2002]], [[berkshire-letter-2008]], [[miller-nobel-lecture-1990]], [[engle-nobel-lecture-2003]] (all tier 2). The five PDFs are in the Drive folder. The derivatives and debt passages of [[berkshire-letter-2005]], held back from the fourth batch, are filed here.
- New page: [[volatility]]. Changed: [[options]], [[leverage]], [[bonds]], [[volatility-funds]], [[market-bubbles]], [[housing-as-an-investment]], [[market-efficiency-and-return-predictability]], [[investment-industry-incentives]], [[professional-securities-trading-switzerland]], [[swiss-securities-transfer-duty]], [[withholding-tax]], [[source-suggestions-2026-12]], [[overview]], [[index]].
- Judgment calls. Tiers: the circular is tier 1 as the administration's own guidance, and the page says it is guidance and not the statute; the two lectures are tier 2 under the rule for prize lectures; the letters are tier 2 for Buffett's reasoning and Berkshire's own unaudited figures.
- New conflict, on [[options]]: the Nobel committee's text of 1997 (derivatives move risk to those able to carry it) against Buffett's letters (true for one firm, dangerous for the system). The pricing account is left to the committee's text; on whether derivatives lower risk overall the letters are rated stronger, as later and first-hand, with Buffett's own stake stated.
- Not a conflict: Miller on company debt against Buffett's refusal to borrow. They answer different questions; recorded in the synthesis of [[leverage]].
- Two "(unsourced)" marks on the VIX are replaced by a citation to Engle's lecture.
- Swiss gaps closed for direct federal tax: gains and losses on options and futures held privately, option premiums, and how bond interest and discount bonds are taxed. Still open: the cantons, and contracts held at a broker abroad.
- Left out: Engle's lecture on [[position-sizing]] and [[asset-allocation]]; the 2008 letter's remark on cash on [[inflation-and-cash]]; the circular's rules for combined and structured products beyond one line; Myron Scholes's prize lecture, whose file is a scan with no text.

## [2026-12-17] ingest | Sixth research batch (five sources)

Second research stretch, continued. Filed without the per-source note, under "Research stretches".

- Sources: [[berkshire-letter-1996]], [[barber-odean-zheng-out-of-sight-fund-expenses-2005]] and [[yale-swensen-guest-lecture-2011]] (tier 2), [[yale-shiller-options-markets-2011]] and [[booth-review-fama-thaler-are-markets-efficient]] (tier 3). One PDF is in the Drive folder; the letter was a web page and three are video transcripts with manual captions.
- Changed: [[index-funds]] (the 1996 advice, a study of fund fees, Swensen, Fama and Thaler), [[asset-allocation]] (Swensen's account), [[investment-industry-incentives]], [[market-efficiency-and-return-predictability]] (Fama and Thaler in conversation), [[market-bubbles]], [[options]] (value at expiry), [[volatility]] (the VIX in Shiller's words), [[investor-behaviour]], [[value-investing]], [[leverage]], [[warren-buffett]], [[berkshire-hathaway]], [[source-suggestions-2026-12]], [[overview]], [[index]].
- Judgment calls. Swensen's lecture is tier 2 for his own account, as a genuine recording on the university's channel of an investor with a long record; the studies he retells stay second-hand and are marked so. Shiller's course lecture is tier 3 and not tier 2: it is teaching from memory and not a prize lecture. The Fama and Thaler conversation is tier 3; its captions have no speaker labels, and the source page grades each attribution.
- New conflicts. On [[index-funds]]: Buffett's advice of index funds for large and small investors alike against Swensen's of active management for the few institutions with the staff; neither rated stronger, and for a private investor they agree. On [[options]]: Shiller's spoken dating of the option formula against the Nobel committee's text; the written text is rated stronger.
- A tension recorded without a callout: Fama's spoken "very quick but not complete" on earnings news against his lecture of 2013.
- Corroboration. Low-cost index funds for most investors is now said by Buffett (1993, 1996, 2013, 2016), Sharpe's arithmetic, Swensen, Fama and Thaler, beside the creators. Recorded as widely held, with the strongest support being the arithmetic and the ten-year bet; the fund studies themselves are still not read.
- Left out: the 1996 letter on float and on the Class B shares; the fund study's regressions beyond their direction; Shiller's worked option quotation of 2002.

## [2026-12-17] ingest | Seventh research batch (four sources)

Second research stretch, continued. Filed without the per-source note, under "Research stretches".

- Sources: [[frbsf-lansing-stock-market-valuation-2017]] and [[modigliani-nobel-lecture-1985]] (tier 2), [[google-talk-damodaran-valuation-four-lessons]] and [[google-talk-howard-marks-most-important-thing]] (tier 3). One PDF is in the Drive folder.
- Changed: [[s-and-p-500-pe-ratio]] (a defined measure and three readings), [[market-bubbles]], [[market-efficiency-and-return-predictability]], [[intrinsic-value]] (Damodaran's account), [[margin-of-safety]], [[asset-allocation]], [[investor-behaviour]], [[funded-pensions]] (the life-cycle account), [[tax-advantaged-accounts]], [[source-suggestions-2026-12]], [[overview]], [[index]].
- Judgment calls. The Federal Reserve letter is tier 2 as a research note from a central bank by a named economist; the page says it is short, not peer-reviewed, and a fit after the fact. Its statement that the ratio predicts returns is recorded as second-hand. The two talks are tier 3: Damodaran as an academic in an unreviewed talk, Marks as a professional investor whose record is not shown, promoting his book.
- New conflicts. On [[intrinsic-value]]: Buffett stays away from what he cannot estimate, Damodaran says to estimate anyway; Buffett's source rated stronger for practice, and neither shows results. On [[funded-pensions]]: Modigliani's denial that savers are short-sighted against the later research surveyed by the Nobel committee; the later research rated stronger.
- Not obtained: Robert Merton's prize lecture (a scan), and two recordings with no captions to download (John Bogle at MIT, Cliff Asness at the Hoover Institution). Listed on [[source-suggestions-2026-12]].
- Left out: Marks on yield-chasing private investors and his firm's stated returns, which the reader could not reconcile; Modigliani's macroeconomics.

## [2026-12-17] ingest | Eighth research batch (three sources)

Second research stretch, continued. Filed without the per-source note, under "Research stretches".

- Sources: [[barber-odean-online-investors-2002]] (tier 2), [[google-talk-andrew-lo-adaptive-markets]] and [[motley-fool-bogle-index-funds-interview]] (tier 3). One PDF is in the Drive folder.
- Changed: [[investor-behaviour]] (the online-trading study, two bullets from Lo), [[order-types]] (a measured spread), [[day-trading]], [[market-efficiency-and-return-predictability]] (Lo's position), [[time-in-the-market]], [[volatility]], [[asset-allocation]] (Bogle on risk and on bonds by age), [[investment-industry-incentives]] (who owns the fund company), [[index-funds]] (Bogle; a new section on how widely the advice is held and what the check found), [[source-suggestions-2026-12]], [[overview]], [[index]].
- Judgment calls. The online-trading study is tier 2 as a journal article, and is recorded as part of the sample of Barber and Odean 2000 and not as an independent one. Its table lost its decimal points in the capture, so only figures stated in the paper's prose are used. Lo is tier 3: an academic in an unreviewed talk that promotes his book, with no test. Bogle is tier 3: a long interview with an identifiable professional, the founder of Vanguard, with every figure spoken and unsourced; automatic captions.
- Widely held. On [[index-funds]] the advice is recorded as widely held, with the voices named by kind, creators counted once, and the result of the check: the arithmetic holds, the fund studies are still second-hand, and no source tests it for a Swiss resident.
- No new conflict. Lo's call for changing policies is recorded as a dissent without data on [[time-in-the-market]].
- Not obtained: an interview with Edward Thorp (no captions to download). Wanted: Fama and French 2010.
- Left out: Lo's retold studies and evolutionary examples; Bogle's remarks on Social Security sums, a balanced fund's bond share and a rival's fees, which the captions garble.

## [2026-12-17] ingest | Ninth research batch (five sources)

Second research stretch, last batch. Filed without the per-source note, under "Research stretches".

- Sources: [[berkshire-letter-2014]] (tier 2), and four tier 3 recordings: [[google-talk-malkiel-random-walk]], [[wharton-siegel-stocks-for-the-long-run-interview]], [[google-talk-mauboussin-success-equation]] and [[google-talk-meb-faber-global-asset-allocation]]. One PDF is in the Drive folder.
- Changed: [[time-in-the-market]] (Buffett's written case, Siegel's long-run figure, Malkiel's best-days version and his concession on the worst days), [[s-and-p-500-pe-ratio]] (Faber's readings, a new conflict on the levels, Siegel's criticism), [[index-funds]], [[asset-allocation]], [[volatility]], [[leverage]], [[bonds]], [[market-bubbles]], [[market-efficiency-and-return-predictability]], [[global-diversification]] (home bias now has sources), [[systematic-investing]], [[backtesting-pitfalls]] (judging a record where luck is large), [[investor-behaviour]], [[investment-industry-incentives]], [[warren-buffett]], [[berkshire-hathaway]], [[source-suggestions-2026-12]], [[overview]], [[index]].
- Judgment calls. The four recordings are tier 3: academics and professionals speaking at length, unreviewed, each promoting a book. Faber's figures are a fund seller's own tests, spoken from slides, and are recorded as supporting nothing by themselves; the uploader's title promises big returns and the talk forecasts about 5% a year for US shares. Malkiel's ties to Vanguard and to a seller of China funds are recorded from the capture. In the Siegel interview the captions do not show who speaks, and the 75/25 mix is recorded with that caveat.
- New conflict. On [[s-and-p-500-pe-ratio]]: the peak readings of the valuation ratio differ between Grantham, Lansing and Faber; Lansing's letter is rated strongest, and Grantham's undefined figures may be another ratio.
- Corrections to earlier statements. [[time-in-the-market]] no longer says that only an asset manager argues the claim above tier 4, and its unsourced remark on the worst days now has a source. [[global-diversification]] no longer says that no source uses the term home bias.
- Not obtained: an interview with Edward Thorp (no captions). Wanted: Siegel's article on the valuation ratio, Campbell and Shiller 1998, Fama and French 2010.
- Left out: Malkiel's recommendations of particular China funds, Faber's remarks on dividends and on the largest company, Siegel's forecasts for 2023, and Munger's essay on what he calls the Berkshire system.

## [2026-12-17] ingest | Tenth research batch (one source), and the overview

End of the second research stretch.

- Source: [[google-talk-greenblatt-little-book]] (tier 3: a professional investor in an unreviewed talk, who sells funds built on the method and wrote the books; every figure is his spoken summary of his own tests).
- Changed: [[strategy-decay]] (a view that a known method lasts because its bad years are hard to bear), [[systematic-investing]], [[index-funds]], [[investor-behaviour]], [[margin-of-safety]], [[asset-allocation]], [[source-suggestions-2026-12]], [[index]].
- [[overview]]: a paragraph on options, volatility and leverage under what the wiki holds, and seven entries under where the sources disagree, for the conflicts recorded during the stretch.
- Judgment calls. No strategy page was made: the talk does not state the ranking rule of his book, so nothing could be specified. His figures are recorded as a seller's results. His account is set beside Alvarez's on [[strategy-decay]] as a difference of subject and not marked as a conflict.
- Left out: his remarks on the level of the S&P 500 by his own measure, and the details of his long-short funds.

## [2026-12-17] ingest | Eleventh research batch (two sources)

Last batch of the second research stretch.

- Sources: [[ftc-online-trading-academy-2020]] and [[ftc-raging-bull-2022]], each a set of three press releases of the US Federal Trade Commission, captured from its own site.
- Changed: [[day-trading]] (two more cases by the same regulator), [[investment-industry-incentives]], [[finance-video-red-flags]], [[source-suggestions-2026-12]], [[overview]], [[index]].
- Judgment calls. Tier 1 as the agency's own statements of what it alleged, what the orders require and what was paid, with the limits written on each page: a release is a summary and not the complaint or the order, the allegations were not tried, and the agency is a party. The three cases are recorded as one agency's choice of sellers and not as evidence of how common the pattern is.
- Left out: the staff names, the agency's remarks on its own powers, and the temporary orders, which were not captured.
- Not read: the complaints and orders that the releases link to.

## [2026-12-17] setup | Close of the session: working files saved, open items

- **Saved in the repo.** The one-off scripts behind the captures and the page updates of 7 to 17 December are now in `tools/working/2026-12/`, with a note on what they are. The brief given to reader agents is in `docs/method/reader-brief.md`. Until now both existed only in the container's temporary folder. Neither is listed in `CLAUDE.md` yet; listing them is the owner's decision.
- **Checked.** Every capture under `raw/` has a source page. The Drive folder holds the 30 PDFs uploaded on 17 December, one for each id recorded that day. Lint, locators and quotations pass.
- **Open for the next lint pass.** The 15 quotations that `check_quotes.py --paras` cannot find, all on pages older than 17 December (the Grimes, Interactive Brokers, Cameron, circular no. 12 and no. 36 and FTC v. Warrior Trading pages).
- **Open with the owner.** Whether to allow the host `manifest.googlevideo.com`, without which three recordings have no captions (Thorp, Bogle at MIT, Asness). Which Irish fund's annual report to read. The canton, if cantonal tax is to be covered.
- **Next sources in view.** The Swiss ordinance on pillar 3a (BVV 3) from Fedlex; the option contract terms and margin rules of the planned broker; the wanted list on [[source-suggestions-2026-12]]. Three videos stay queued.

## [2026-12-18] schema | Working scripts folder and reader brief listed in CLAUDE.md

- The layout table in `CLAUDE.md` now has a row for `tools/working/` and one for `docs/method/reader-brief.md`. The owner asked for both on 18 December, in answer to the question left open in the entry above.
- No rule changed. The scripts stay a record and are not maintained; where the brief and `CLAUDE.md` differ, `CLAUDE.md` holds.


## [2026-12-19] lint | Full pass begun 18 December: checks clean, six readers, three groups fixed, three left open

The owner asked for a lint pass on 18 December, paused it, restarted it on 19 December with a limit of 45 minutes, and then asked to round up. The pass is not complete. What was done and what is open:

**Checks by script (all clean at the end).**
- `wiki_lint.py`: 207 pages, no problems; 3 sources queued.
- `check_locators.py --all`: 3939 timestamps, 1926 paragraphs and 4265 pages cited, 0 not found.
- `check_quotes.py`: 1162 quotations, 0 not found. `check_quotes.py --paras`: 2320 quotations, 0 not found. The 15 flags open since 17 December are cleared (commit `02966dd`). Their true breakdown, which that commit's message gets wrong: 9 were locators or quotation marks the checker could not place, 4 were quotations cited to the wrong capture or part, 1 was a figure caption present only in an image and confirmed by viewing it, and 1 was a real overstatement (a page said the golden cross "is the buy signal", which the capture does not say).
- Source pages against the template: 89 pages had the heading "Limits" and now have "Limits and open questions" like the other 24 (commit `a3131ec`); two FTC source pages gained the `drive_id` key. 34 source pages have no "Evidence and method" section because legal texts, press releases and some videos use other headings; left as it is. Every raw capture has a source page.

**Checks by reading.** Six readers each read one group of topic pages in full and opened captures for the citations they doubted: day trading; Swiss tax, pensions and the broker; chart and systematic trading; passive investing; valuation and investor behaviour; personal finance, industry and creators, with the whole overview. Not read by anyone: the 116 source pages, `withholding-tax` from the section on Germany to the one on Japan, and the index line by line. `source-suggestions-2026-12` was read for its status lines only.

**Fixed.**
- Day trading group (commit `ec10aa8`): eleven topic pages and one source page. Stale statements, missing attributions and missing links.
- Swiss group (this commit): `funded-pensions`, `swiss-securities-transfer-duty`, `etfs-for-european-investors`, `tax-advantaged-accounts`, `professional-securities-trading-switzerland`, `withholding-tax`, `interactive-brokers`. An uncited claim replaced by a gap, editions and dates of circulars and captures stated, one reading marked as the page's own. The reader checked about 100 cited figures against the captures and found no mismatch.
- Chart and systematic group (this commit, in part): 13 pages. Statements that the wiki holds no test of chart tools or no result tables were out of date and are corrected; the count of Grimes's posts with tables is five, not six; two `Conflict` callouts added (mean reversion in futures, Alvarez against Grimes; trend lines, Brandt against Grimes; in both neither source is stronger); Faber's statement that a trend rule does not add to returns is on `moving-averages`; the pages that use Grimes's tables now say the figures were read from images; the 600-stock sample is no longer called undated without the note that a sister post dates a universe of the same size to ten years from 2001.

**Open: found and not fixed.** The three remaining reports and the rest of the third are saved as delivered in `tools/working/2026-12/lint-2026-12-19/`, with a `STATUS.txt` that says which were applied. Each proposed fix still has to be checked against page and capture before it is written. The main items:
- *Overview.* Line 17 counts two US-broker studies where three are read; line 33 describes the two Taiwan drafts loosely; lines 47 and 49 are behind on systematic trading (Faber, Greenblatt, Mauboussin) and say six Grimes posts show data; line 53 should say 9 and 10 December; line 55 still lists `funded-pensions` as resting on the Fink letter alone; line 70 "Which index?" is behind; line 76 lacks Faber; line 92 says "no books" although an audiobook is read. `rayner-teo` and `larry-connors` are the only topic pages the overview does not link. A new open question is due: do bonds cushion shares (Tilbury, Swensen, Jordà and Siegel differ).
- *Passive investing (nothing applied).* Leads and gaps written before 17 December now contradict newer sections of the same pages: `bonds`, `asset-allocation`, `compounding`, `global-diversification`, `inflation-and-cash`, `monthly-index-fund-investing`, `dollar-cost-averaging`. `time-in-the-market` counts four sources where five apply and points to the wrong page for long-run returns. `volatility` counts Marks as rejecting volatility as risk while `asset-allocation` says he cannot be cited so. `index-funds` needs a `Conflict` callout: Barber, Odean and Zheng find no clear link between expenses and performance for most funds, Malkiel shows the cheapest quarter ahead of the dearest. The entity page `s-and-p-500` was last updated on 7 December and lacks the figures from Buffett's letters. Several sentences resting on tier 4 alone are in the wiki's voice and need attributing to the speaker.
- *Valuation and behaviour (nothing applied).* `berkshire-hathaway` and `value-investing` say the share's return has no source although the letter for 2014 gives 21.6% a year for 1965 to 2014. Counts of Buffett letters other than twelve remain on `warren-buffett` (line 17), `berkshire-hathaway` (line 17), `margin-of-safety` (line 39) and `value-investing` (line 169). `investor-behaviour` says there is one measurement of the cost of trading where the page now holds three, gives two sizes for one study (78,000 households in the data, 66,465 used) without saying why, and gives two bases for the same 3.8 points. `leverage`, `options`, `market-efficiency-and-return-predictability`, `market-bubbles` and `s-and-p-500-pe-ratio` have leads or gaps that ignore their newer sections; the last says no source defines the ratio although the page defines the cyclically adjusted one. Both Buffett pages say he "runs" Berkshire in the present tense on sources that end in February 2018. `options` and the two Buffett pages do not link to each other although the letters' account of derivative losses is on `options`.
- *Personal finance, industry and creators (nothing applied).* `mark-tilbury` and `trading-212` name different sets of four videos for the sponsor line that the captures show in all five. `financial-order-of-operations` line 75 says the videos differ only in numbers, which the page's own table contradicts, and three of its steps and one line of `housing-as-an-investment` are imperatives in the wiki's voice resting on tier 4 alone. `housing-as-an-investment` line 69 applies a paper whose data end in 2015 to a flat bought in 2017. `investment-industry-incentives` still says the wiki has no disinterested voice on valuation. `finance-video-red-flags` says 23 videos where it cites 28, and lists as an arithmetic slip a figure ($475 on $1,000 at 4.7% for ten years) that is right to within $5 without compounding. `trading-212` dates a savings rate to May 2025 that comes from a description captured in December 2026. `source-suggestions-2026-12` has stale counts.
- *Chart group, the rest.* One sentence on `technical-analysis` ("cannot settle this until it holds a source that tests the tools on data"), one uncited sentence on `pullback-to-broken-swing-level`, and "What he sells" on `cesar-alvarez` and `adam-grimes` without a date.
- *Links.* A script found 68 first mentions of another page's subject without a link. Not applied.

**Tier 4 alone.** Apart from the items above, the readers found no claim that rests on tier 4 without saying so. No page tells the owner what to buy or sell apart from the imperatives named above; no page has a "My view" section.

**Sources still queued.** Three videos: `nischa-financial-literacy-54-minutes`, `nischa-how-to-invest-for-beginners`, `yang-stock-market-for-beginners`.

**Needs a new source, and where to look.**
- The Direct Federal Tax Act in its version of 1 January 2027 (Art. 33 and 36): Fedlex.
- The US rule on pattern day trading and the notice of its replacement: FINRA's rule text and regulatory notice. Trading halts: the exchanges' limit up, limit down plan and the SEC's page.
- Day traders outside Taiwan: Garvey and Murphy 2005, Jordan and Diltz 2003. Momentum and factors: Jegadeesh and Titman 1993, Fama and French 1992 and 2010. A test of chart rules: Brock, Lakonishok and LeBaron 1992. The cyclically adjusted ratio: Campbell and Shiller 1998.
- Whether fund investors earn less than their funds: Morningstar's "Mind the Gap" and Dalbar's study, first-hand.
- Who runs Berkshire now and what the share has returned since 2014: its latest annual report.
- How a company leaves the S&P 500: the index provider's methodology.
- Pillar 3a: the federal ordinance (BVV 3). The broker's option contract terms.

**Pages proposed and not created** (each needs sources first, or the owner's word): trading halts; the pattern day trading rule; trading costs; dividends; momentum; drawdown; rebalancing; average true range; candlestick patterns; the cyclically adjusted price-earnings ratio (at least as an alias); the Swiss credit for foreign tax at source; the Kursliste; entity pages for the Swiss Federal Tax Administration, Vanguard, John Bogle, Burton Malkiel, David Swensen, Benjamin Graham, Robert Shiller, Eugene Fama, Terrance Odean and Brad Barber, Tom Crosshill.

**Questions worth asking next** (from the readers).
- Do bonds cushion a fall in shares, and over which periods?
- What do private buyers and sellers of listed options earn?
- How large an emergency fund have households needed, and does research support repaying debt before investing? That page rests on tier 4 and one conflicted letter.
- How do economists write the yearly cost of owning a home?
- For Switzerland: what stands in for the employer match and the tax-sheltered account, and what are current mortgage terms and rents, from official sources?
- What do Graham's chapters on Mr. Market and the margin of safety say?

**For the owner to decide.** Whether to finish the open items above in a second pass; whether `check_quotes.py --paras` becomes a routine check in `CLAUDE.md` now that it stands at 0; which of the proposed pages to create.

## [2026-12-19] lint | Second pass: the open findings of the first pass applied

The owner asked for the open items of the entry above to be finished. They are: the three reports that had not been applied, the rest of the chart group, the overview, and the missing links. Every proposed fix was checked against the page and the capture before it was written.

**Applied.**
- *Passive investing, 13 pages.* Leads, evidence notes and gaps on `bonds`, `asset-allocation`, `compounding`, `global-diversification`, `inflation-and-cash`, `dollar-cost-averaging`, `time-in-the-market` and `monthly-index-fund-investing` now agree with the sections added on 17 December. Two `Conflict` callouts added: whether bonds cushion a fall in shares (Tilbury, Swensen, Jordà, Siegel; the paper is stronger) on `bonds`, and whether cheaper funds return more (Barber, Odean and Zheng against Malkiel; the paper is stronger) on `index-funds`. The entity page `s-and-p-500` gains four rows from Buffett's letters. Malkiel's example on averaging against a lump sum is on `dollar-cost-averaging`. `volatility` no longer counts Marks as rejecting volatility. Creator statements that stood in the wiki's voice are attributed to Yang, Tilbury, Crosshill and Shah.
- *Valuation and behaviour, 13 pages.* `berkshire-hathaway` and `value-investing` give the share's return from the letter for 2014, 21.6% a year for 1965 to 2014 against 9.9% for the index. Counts of letters are twelve everywhere. `investor-behaviour` names three measurements of the cost of trading, explains the two sample sizes (78,000 households in the data, 66,465 used) and the two bases of the 3.8 points in Taiwan. `leverage`, `options`, `market-efficiency-and-return-predictability`, `market-bubbles` and `s-and-p-500-pe-ratio` have leads, tier notes and gaps that match their contents; the last has the aliases CAPE and cyclically adjusted price-earnings ratio. Both Buffett pages say he headed Berkshire in the sources read, the latest the letter for 2017, in place of the present tense. `options` and the two Buffett pages link to each other, and Berkshire's derivative losses and index puts are in its table.
- *Personal finance, industry and creators, 8 pages.* The sponsor line is cited in all five Tilbury videos on `mark-tilbury` and `trading-212`. On `financial-order-of-operations` and `housing-as-an-investment` the steps written as instructions are attributed to their speakers, and the place to keep an emergency fund has a citation. The housing page no longer applies a paper that ends in 2015 to a flat bought in 2017. `investment-industry-incentives` no longer says that every source gains from being believed. `finance-video-red-flags` counts 28 videos and three regulator cases. `trading-212` dates the savings rate to the capture of the description. Three statements from general knowledge are marked `(unsourced)`.
- *Overview.* The tier 2 row counts three further studies of trades; the research paragraph describes the two Taiwan drafts; systematic trading names Faber, Greenblatt and Mauboussin; five Grimes posts with data, not six; the broker's tax pages dated 10 December; `funded-pensions` taken off the list of pages resting on the Fink letter; "Which index?" brought up to date; "no books" corrected. Four open questions added: bonds as a cushion, fund costs and returns, mean reversion in futures and trend lines, and one clause on the trend rule. `rayner-teo` and `larry-connors` are now linked.
- *Chart group, the rest.* One stale sentence in the conflict note on `technical-analysis`, one citation on `pullback-to-broken-swing-level`, dates on what Alvarez and Grimes sell, and circular no. 15 in the coverage note of `withholding-tax`.
- *Links.* 63 first mentions of another page's subject linked on 43 pages. Six pairs skipped as false matches, for example "margin" in "margin of safety", which is not leverage.
- *Wanted sources.* Seven rows added to `source-suggestions-2026-12`; its stale counts corrected.

**Changed or dropped on checking.** A reader's fix is a suggestion. These did not go in as proposed:
- The creator's "20% a year" for Berkshire's share was to be set against 19.7% from the letter for 2013. That figure is book value. The share's own figure from the letter for 2014 is used.
- Fama and Shiller were to be named as voices on valuation with nothing to sell. Fama's own lecture declares his ties to a fund company, so only the Federal Reserve letter is named.
- A remark that Switzerland levies no tax on sales like Taiwan's was left out. It came from no source.
- Grimes's interview was published in December 2023, not November.
- The locator for the turnover figures in Barber and Odean 2000 was left at pp. 21–22; the figures stand there as well as on p. 20.
- Siegel "argues for 20" as a normal price-earnings ratio was not written; it was not checked.
- Malkiel's cheap quarter of funds is also the one with the lowest turnover. That is now in the conflict note.

**Removed.** `finance-video-red-flags` listed "$1,000 at 4.7% for ten years stated as $475 of interest" under arithmetic that does not hold. Simple interest gives $470, so the host's figure is a rounding and not an error. The item is removed and `diary-of-a-ceo` says what the figure is. This was the wiki's own mistake, not a source's.

**Checks at the end.** `wiki_lint.py`: 207 pages, no problems, 3 sources queued. `check_locators.py --all`: 3957 timestamps, 1930 paragraphs and 4291 pages cited, 0 not found. `check_quotes.py`: 1166 quotations, 0 not found; with `--paras`, 2324, 0 not found. `source_stats.py`: 113 ingested, tiers 25, 39, 23 and 26, as the overview says.

**Still open.**
- Not read by anyone in either pass: the 116 source pages, `withholding-tax` from Germany to Japan, and the index line by line.
- The pages the readers proposed are not created. They are listed in the entry above; each needs sources first or the owner's word.
- The three queued videos.
- `CLAUDE.md` still says the `--paras` check has open flags and is not routine. It stands at 0. Changing that line is the owner's decision.
- A caution from one reader, from general knowledge and not from a source: in the Buffett lecture the captions give the Dow's close in 1964 as "8 864", and his published figure is 874. The source page already flags the caption reading.

Working record: `tools/working/2026-12/lint-2026-12-19/`.

## [2026-12-20] schema | The stricter quotation check is now a routine check

- `CLAUDE.md`: the ingest and lint steps now run `python3 tools/check_quotes.py --paras`, which checks quotations cited to a numbered paragraph as well as those cited to a page. The row for the tool in the layout table says so and no longer says the mode has open flags. The owner approved the change on 20 December, in answer to the question left open in the lint entry above.
- The mode stood at 0 flags after the lint of 19 December. `docs/method/reader-brief.md` and the note at the top of the tool are brought in line.
- No other rule changed.

## [2026-12-25] ingest | The three queued videos: two by Nischa Shah, one by Humphrey Yang

- Read in full and filed after the owner's go-ahead on the note: [[nischa-financial-literacy-54-minutes]] (28 April 2025), [[nischa-how-to-invest-for-beginners]] (18 October 2026) and [[yang-stock-market-for-beginners]] (31 January 2025). All three are tier 4 as creator content. No new pages, as agreed.
- Conflicts of interest recorded. Shah's April 2025 video is taught on her paid toolkit and pitches it four times, and its description links a savings platform and Trading 212. Her October 2026 video pitches her free workshop three times. Yang's video carries affiliate links, a nine-minute demonstration of M1 Finance and a pitch for a paid community that the description now marks discontinued. He says in it that he owns shares in Robinhood, one of the three brokers he recommends.
- New on existing pages: two ways to repay debt, and the reason Shah gives for her 8% line ([[financial-order-of-operations]]); a 50/30/20 split and two rules for buying a car ([[budget-rules]]); a bond share by age and Yang's 60/30/10 ([[asset-allocation]]); a worked rent-or-buy example and what it leaves out ([[housing-as-an-investment]]); five company measures ([[intrinsic-value]]).
- Conflict callouts added: Shah's budget split went from 50/30/20 to 65/20/15 within three months ([[budget-rules]]), and a ranking that puts real estate at 3% a year stands against the paper's 7.05% ([[long-run-asset-returns]]). Her 20-year claim, which names an exception to its own floor, joins the table on [[time-in-the-market]], where the claim already carries a callout.
- Counted as one voice: Yang's two guides; Shah's October 2026 video with her July one; and the 2012 example and the airport-code picture of a ticker, which Shah's October 2026 video shares with Yang's of January 2025.
- Leads and not findings: a Vanguard result on investing a sum at once, and J.P. Morgan figures on returns after record highs. Shah names both without a title. The second is added to the wanted list on [[source-suggestions-2026-12]]; the first and Maggiulli's article were on it already.
- Different from the note sent before filing. The ranking's 5.2% for shares equals the yearbook figure that Felix reports, which the wiki already held, so only its figure for real estate conflicts. Maggiulli's article was already on the wanted list. Shah's October 2026 description carries no statement on affiliate links. Three figures that look wrong as captioned ("4.4%", "$100", "425x") are flagged on the source pages and not called errors.
- Pages changed: the three source pages; [[nischa-shah]], [[humphrey-yang]], [[trading-212]] and [[s-and-p-500]]; 17 concept pages; [[beginner-investing-videos-compared]] and [[source-suggestions-2026-12]]; the overview (116 sources, none queued, 29 at tier 4) and the index.
- Checks: `wiki_lint.py` 207 pages, no problems; `check_locators.py --all` 4177 timestamps, 1930 paragraphs and 4291 pages, 0 not found; `check_quotes.py --paras` 2324 quotations, 0 not found; `source_stats.py` 116 ingested, 0 queued. Quotations from the three captions were checked against the caption block at each cited timestamp by a script kept in `tools/working/2026-12/ingest-2026-12-25/`.

## [2026-12-25] ingest | Research stretch, first wave: 30 sources on behaviour, market structure, allocation, banking, Swiss rules and Buffett's letters

A three-hour research stretch the owner asked for, begun at 00:19 UTC. Claude chose the sources. This entry covers the first 30; the second wave follows in its own entry.

- Read: three papers by Sharpe and co-authors and two by Barber and Odean; two studies of algorithmic and high-frequency trading and one note on index changes; two Federal Reserve Bank of San Francisco letters on the yield curve; three prize lectures and two Nobel committee surveys (2003 time series, 2017 behavioural economics, 2022 banking); five Berkshire letters (1984, 1988, 2012, 2018, 2024); four Swiss federal texts in German (BVV 3, BVV 2, FIDLEG, StHG); six of Shiller's Yale lectures of 2011.
- Tiers and why. Tier 1 for the four Swiss texts as law in force, two of them read in part and marked so. Tier 2 for the papers, the lectures of laureates on their own fields, the committee surveys, the letters of central bank staff and Buffett's letters. The working draft on the 4% rule is tier 2 as a draft. The note on index changes went from tier 2 to tier 3 on its reader's advice: BlackRock paid for it and it is not reviewed. The Yale lectures are tier 3: an identifiable expert speaking, manual captions, no data of his own.
- One voice, not two: Barber and Odean's study by gender uses the households of their 2000 study. The two yield-curve letters share authors and data.
- Conflicts marked: Sharpe co-founded an advisory firm that two of the papers' authors are tied to; NASDAQ supplied the high-frequency data and chose the firms; Bernanke writes about crises he helped manage; Shiller created house price futures and index products; Buffett argues for his own company's dividend policy.
- New pages: [[high-frequency-trading]], [[trading-costs]], [[rebalancing]], [[retirement-withdrawal-rates]], [[bank-runs-and-deposit-insurance]], [[dividends-and-buybacks]], [[futures]], [[swiss-pillar-3a]], [[swiss-cantonal-taxes]], [[swiss-financial-services-rules]] and the indicator [[yield-curve-spread]].
- Conflict notes added: Cameron's claim that algorithms withdraw in fast markets against the NASDAQ study (the study is stronger, for its sample); Siegel's shares for the long run against the working draft on fixed spending; Miller on debt against Bernanke and the 2022 survey; Buffett's lecture remark that Berkshire never paid a dividend against his letter for 2024, which records one in 1967; a lecture's simple view of a stop order against the broker's own definition.
- Statements brought up to date: Berkshire's creator-quoted totals now have their source in the letter for 2024; pillar 3a and the cantonal frame are no longer gaps; the question whether a Swiss resident may buy US-listed funds is narrowed and still open.
- Left out: third-party re-uploads of talks by Lynch, Munger and Simons; two interviews whose captions could not be downloaded (Ilmanen, French); the tax administration's yearly pillar 3a amounts, which could not be fetched by script. The franc ceilings on [[swiss-pillar-3a]] are therefore marked as this wiki's arithmetic on its own reading.
- Not sent to Drive: the PDF of Berkshire's annual report for 2025 is over the connector's size limit. Its capture is in the repository.
- Checks at this commit: locators 0 not found; quotations 0 not found. The lint still lists twelve second-wave source pages as not yet linked from a topic page.

## [2026-12-25] ingest | Research stretch, second wave: 16 sources on testing, options, housing, expected returns and Berkshire's accounts

The second batch of the same stretch.

- Read: Berkshire Hathaway's annual report for 2025 (in part, 96 of 154 pages); three notes from the asset manager AQR (selling index options, expected returns for 2026, buying after a fall); four more Federal Reserve Bank of San Francisco letters (two on house prices against rents, one on bubbles and investors' expectations, one of November 2026 on inflation expectations); Sharpe's talk of 2002 on indexing and his fable of 1976; talks by Campbell Harvey and Marcos López de Prado on false findings in backtests; two MIT lectures (value at risk, portfolio management); Shiller's Yale lecture on real estate; Ray Dalio's video on the debt cycle.
- Tiers and why. Tier 1 for the annual report's audited accounts; the page marks the letter and the management discussion as the company's own account. Tier 2 for the central bank letters and for Sharpe's two pieces, the fable being recorded as supporting no fact. Tier 3 for the three AQR notes, each at the lower edge: the firm sells what two of them argue for, and the documents call themselves not research and, in one region, a marketing communication. Their stated rules and figures are used; their recommendations and the section on the firm's own strategies are not. Tier 3 for the talks and lectures: identifiable experts, captions, no data shown, and in two cases the speaker's own remedies.
- Conflicts marked: AQR as seller; central bank staff writing on their own institution's credibility; Harvey and López de Prado each presenting their own methods; Dalio's description promoting his books; a new chief executive writing about the predecessor who chairs his board.
- New pages: [[value-at-risk]], [[risk-parity]] and the indicator [[house-price-to-rent-ratio]].
- Conflict notes added: a creator's claim for buying the dip against AQR's test of 196 such rules (the test is stronger, and is still a backtest by an interested firm); the central bank's letter of 2004, which saw no housing bubble, against its letter of 2012 on the same boom.
- Statements brought up to date: who runs Berkshire (Greg Abel from 1 January 2026, Buffett chairman) and its cash, debt and holdings from audited figures, which contradict two tier 4 statements; the Federal Reserve's 2% target now has a source, against a creator's range of 2 to 3%; the many-tries problem in backtests is no longer a silence; options now have one set of measured results; the wiki holds a first tested timing rule.
- Judgment calls on wording: the franc and currency points from AQR's note are one clause and are recorded as such; the estimate that about 65% of a global share portfolio is in dollars is this wiki's arithmetic on a stated assumption; decimal figures in the two talks were restored by their readers from the speakers' arithmetic and are flagged on the source pages.
- Left out: AQR's assumptions for its own strategies; every chart value that could only be read by eye.
- Checks: `wiki_lint.py` 267 pages, no problems; `check_locators.py --all` 4392 timestamps, 2171 paragraphs and 8274 pages, 0 not found; `check_quotes.py --paras` 3862 quotations, 0 not found; quotations from the six new captions on topic pages checked against the captions, 0 problems.

## [2026-12-25] ingest | Research stretch, third wave: 15 sources on Swiss fund and pension law, factors, trend following and behaviour

The third batch of the same stretch.

- Read: three Swiss legal texts from Fedlex, each in part (the ordinance to the Financial Services Act, the fund act and the occupational pensions act); four AQR-hosted journal articles (a trend rule simulated over 1880 to 2016, two articles answering objections to momentum and to value, and a factor reading of four famous investors); three more papers from Barber and Odean's group (fund flows, repurchases, investment clubs); Buffett's letters for 2000 and 2023; three more of Shiller's Yale lectures (behavioural finance, money managers, the theory of debt).
- Tiers and why. Tier 1 for the legal texts. Tier 2 for the Barber and Odean papers and the two letters. Tier 2 for the trend paper and the two factor articles as far as their own calculations go, on stated rules and, for the factor articles, public data; what they say on costs, taxes and other countries is second-hand and treated as tier 3 on the pages. Tier 3 for the article on famous investors: a practitioner journal, no robustness test, the firm's own factors. Tier 3 for the lectures.
- Conflicts marked: all four AQR pieces are by principals or employees of a firm that sells factor and trend strategies, and the pages say so each time a figure is used; the three new household papers reuse the 1991 to 1996 broker records and are counted as the same voice as the earlier studies.
- New page: [[factor-premia]].
- Settled by this batch: the pillar 3a ceiling in francs (the act gives the upper limit amount; the tax administration's notices, captured in the next batch, give 7,258 and 36,288 francs for 2026 and 7,373 and 36,864 for 2027); which foreign document Switzerland accepts in place of its key information document (the EU's only); that a foreign fund offered to non-qualified investors needs approval and that the penalty meets the offeror; the Aesop passage Buffett refers to in his lecture.
- Still open and said so: whether a Swiss resident may buy a US-listed fund through a foreign broker. The texts address the offeror and turn on facts no source records.
- Conflict notes added: the survey's and Fama's statements on the size and value premia against figures in the two factor articles; Shiller's remark on overconfidence and sex against the measured difference in trading.
- Judgment calls on wording: the ordinance's Annexes 8 and 9 are not cited, since the capture differs from the official text there; a figure for the size premium after 1991 was taken from the table on the source page and checked there; the reading that the lecture dates from about 2001 is marked as the page's own.
- Left out: readings of charts by eye; the lectures' unnamed studies as evidence; one claim on automatic enrolment for which the reader gave no locator.
- Not captured in this batch and wanted: two prize lectures of 1997 (the files are scans without text), the UBS yearbook summary, two SEC bulletins and a mathematics-society paper on backtest overfitting (their sites refuse downloads by script), an interview with Edward Thorp (no captions), and two AQR articles whose addresses return only a summary.
- Checks: `check_locators.py --all` 4434 timestamps, 2248 paragraphs and 10345 pages, 0 not found; `check_quotes.py --paras` 4578 quotations, 0 not found; quotations from the three new lectures on topic pages checked against the captions, 0 problems. `wiki_lint.py` reports one link to a source page that a reader of the next batch is still writing.

## [2026-12-25] ingest | Research stretch of 25 December, fourth wave: six sources

- Read: three pieces of the Federal Reserve Bank of San Francisco on a demographic forecast of the US price-earnings ratio (two letters of 2011 and 2014 and the authors' own check of 2018, kept as one source); the Swiss Federal Tax Administration's circular no. 18a on pillar 3a with two of its notices on the ceilings in francs; two lectures of Andrew Lo's MIT course from late 2008; and five more pages of the planned broker's website, on what options and futures cost.
- Tiers and why. Tier 1 for the circular and the notices (the administration's own guidance and figures; not law, and federal tax only) and for the broker's pages as far as its own prices on the day of capture go. Tier 2 for the two economic letters, tier 3 for the 2018 blog post that checks them. Tier 3 for Lo's lectures: an identifiable academic teaching his own hypothesis, with the slides and his one chart not captured; they count as one voice with his talk already in the wiki.
- Conflicts marked: the broker sells the service its pages describe, and its slogans, awards and a comparison with a rival are recorded as promotion. None known for the others.
- What changed on the pages. The pillar 3a page has the administration's application of the rules: four conditions for a buy-in where the ordinance's bullet counted three (the fourth sits in a separate paragraph of the same article, so no conflict note), the deadline by credit date, no splitting of a balance, a partial old-age withdrawal closing the account, and the age of 70. The ceiling of 7,257.60 francs from this wiki's arithmetic is now beside the published 7,258. The valuation indicator page has a dated forecast by a careful source that failed, with the authors' own verdict that the relation could be spurious; it is also used on the pages on backtests, bubbles, efficiency and long-run returns as a caution. The broker page has commissions for options and futures, which qualifies its earlier statement that the fixed plan includes exchange fees.
- Still open and said so: the broker's margin requirements (its pages show no figure until a country and product are chosen), which year's 8 percent caps a pillar 3a buy-in, staggered withdrawals, and cantonal tax on payouts.
- Judgment calls on wording: Lo's figure that the standard theory describes 80 to 90% of markets is given as his statement without a basis; his forecast about hedge funds is dated and marked as unchecked; the fee tables of the broker were flattened at capture and only figures the reader could assign to a column are used.
- Left out: Lo's retelling of neuroscience studies; the broker's worked examples that do not agree with one another; the circular's rules on helping spouses, tax at source and certificates, which stay on the source page.
- Not captured and wanted: two interviews with Charles Ellis and a second talk by Nassim Taleb (no captions could be downloaded). A second capture of an interview with Jeremy Siegel that was already in the wiki was made by mistake and removed.
- Checks: `check_locators.py --all` 4446 timestamps, 2292 paragraphs and 10543 pages, 0 not found; `check_quotes.py --paras` 4678 quotations, 0 not found; quotations from the two lectures on topic pages checked against the captions, 0 problems. `wiki_lint.py` reports only a source page that a reader of the next wave is still writing.

## [2026-12-25] ingest | Research stretch of 25 December, fifth wave: fourteen sources

- Read: two talks at Google (Philip Tetlock on his study of expert forecasts, Nassim Taleb on his book Antifragile); seven economic letters of the Federal Reserve Bank of San Francisco (recession odds in November 2006; bubbles, credit and their consequences; mortgage lending since 1870; interest rates and house prices; a one-month return predictor; valuation ratios in January 2018; a 2007 letter defining bubbles); two Swiss acts from Fedlex (the vested benefits act, version of 1 January 2024, and the Banking Act, version of 1 October 2026); and three overviews from the Swiss Tax Conference's series, written by the Federal Tax Administration (wealth tax, status 1 January 2026; bonds and derivatives, status 1 January 2023; imputed rental value, edition of February 2026).
- Tiers and why. Tier 1 for the two acts and for the three overviews: official texts of the tax authorities, which disclaim being binding and are not the cantonal statutes. Tier 2 for the seven letters: identifiable research economists of a central bank on stated data, short and without tables. Tier 3 for both talks: an academic retelling his own study from memory with automatic captions, and an author arguing from his book without data.
- Conflicts marked: Taleb sells the book; Tetlock presents his own study and book; the letters by Jordà, Schularick and Taylor are one voice with the long-run returns paper already in the wiki, and Lansing's letters are one voice with his earlier ones; the overview on bonds and derivatives rests on a circular the wiki already holds and is not independent of it.
- New page: [[expert-forecasts]], with a table of the dated forecasts the wiki holds. Its statement that a recession began about a year after November 2006 is marked unsourced.
- Conflict note added on [[market-bubbles]]: one letter says credit booms with rising asset prices are almost always followed by stress, another that many booms end without a crisis; the second is judged stronger because it rests on a dataset.
- Settled by this wave: the Swiss ceiling for privileged deposits (100,000 francs per creditor, with pension foundation money counted apart); what happens to second-pillar money when a job ends and when it may be taken in cash; that all cantons value listed securities for wealth tax by the federal price list; that gains on privately held options and futures are tax-free in the cantons as well.
- Still open and said so: who runs the Swiss deposit insurance and how cash at a foreign broker is treated; wealth tax tariffs and allowances, which the overview does not print; the date on which the taxation of imputed rent ends, for which the overview gives none and the act's published text has 1 January 2029.
- Judgment calls on wording: Tetlock's finding on simple rules is paraphrased because the captions garble the sentence; one reader's statement that two cantons value low-yield securities differently was not found on the source page and is left out; a letter's remark that Japan's collapse fell in the mid-1980s is left on the source page; whether the 1996 valuation forecast of a 4% decline is per year or in total is not stated in the letter, so no difference is computed.
- Removed: three captures made a second time by mistake (two yield-curve letters and the paper on the 4% rule, all filed in the first wave under other slugs) and their copies in the Drive folder; nothing was filed twice.
- Not captured and wanted: Sharpe's 1966 study of mutual fund performance (the copy on his site is a scan without text), his article on the arithmetic of investment expenses (its host is not allowed), two interviews with Charles Ellis and a second talk by Taleb (no captions).
- The session's machine restarted twice during this wave. Captures had been pushed before reading and the fourteen source pages were committed as soon as it came back; the readers' reports were recovered from their logs.
- Checks: `wiki_lint.py` 304 pages, no problems; `check_locators.py --all` 4478 timestamps, 2397 paragraphs and 11986 pages, 0 not found; `check_quotes.py --paras` 5154 quotations, 0 not found; quotations from the two talks on topic pages checked against the captions, 0 problems in the new text.

## [2026-12-25] ingest | Research stretch of 25 December: overview and reading list brought up to date

- [[overview]]: source counts by tier set to 41, 80, 47 and 29 (197 ingested, checked with `source_stats.py`); a paragraph on what the stretch added and how concentrated the new voices are; the sixteen new pages listed; three disagreements added (whether credit booms end in crises, whether the size and value premia are real, whether a valuation ratio forecasts); the sections on what is missing rewritten for evidence, Switzerland, systematic investing, options and indicators.
- [[source-suggestions-2026-12]]: a section on what is still wanted in the Drive folder and why each item could not be obtained, the Swiss texts still to read, the hosts that would open the most, and what to read next by gap. The suggestions there are from general knowledge and marked so.
- The stretch ended at the time the owner gave. After the machine's restarts no new source was captured; the time was used to file what had been read.
- Checks: `wiki_lint.py` 304 pages, no problems; `check_locators.py --all` and `check_quotes.py --paras`, 0 not found.
