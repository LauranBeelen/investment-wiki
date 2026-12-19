import sys; sys.path.insert(0, "/tmp/claude-0/s/731405281177/scratchpad/scripts")
from lint_lib2 import *
B14 = pages("berkshire-letter-2014"); check("21.6%" in B14[1] and "9.9%" in B14[1], "2014 p1")
for s in ("berkshire-letter-1987", "berkshire-letter-1993", "berkshire-letter-1996", "berkshire-letter-2002", "berkshire-letter-2005", "berkshire-letter-2008", "berkshire-letter-2011", "berkshire-letter-2013", "berkshire-letter-2014", "berkshire-letter-2016", "berkshire-letter-2017", "berkshire-owners-manual"):
    check(whole(s).lower().count("margin of safety") == 0, "mos " + s)
check("margin of safety" in para("berkshire-letter-1992", 85), "1992 p85")
check("Mr. Market" in para("berkshire-letter-1987", 88) and "Mr. Market is there to serve you" in para("berkshire-letter-1987", 90) and "Ben Graham" in para("berkshire-letter-1987", 87), "1987 mr market")
BO = pages("barber-odean-trading-is-hazardous-2000"); check("Of the 78,000 sampled households, 66,465 have positions in common stocks" in BO[6], "66,465")
B2 = pages("barber-odean-online-investors-2002"); check("78,000" in B2[8] and "3.6% annually" in B2[23], "2002")
B9 = pages("barber-lee-liu-odean-how-much-do-investors-lose-2009"); check("3.8 percentage point annual reduction in the return on the aggregate portfolio of individual investors" in B9[3], "2009")
check("3.8 pps below market returns" in pages("barber-odean-behavior-of-individual-investors")[9], "survey")
L02 = pages("berkshire-letter-2002"); check("make a joke of margin requirements" in L02[14] and "financial weapons of mass destruction" in L02[14], "2002 p14")
check("$404 million" in pages("berkshire-letter-2005")[9], "2005")
L08 = pages("berkshire-letter-2008"); check("$37.1 billion" in L08[17] and "$4.9 billion" in L08[17], "2008")
L13 = pages("berkshire-letter-2013"); check("I have a son who loves farming" in L13[16] and "would manage the property" in L13[17], "2013 farm")
B14L = "([[berkshire-letter-2014|Buffett letter 2014]], p. 1)"

f = "entities/berkshire-hathaway.md"
sub(f, "The company [[warren-buffett|Warren Buffett]] runs.", "The company [[warren-buffett|Warren Buffett]] ran in every source read here, the latest of them his letter for 2017.")
sub(f, "It holds three of his letters to shareholders and the owner's manual, which are the company describing itself.", "It holds twelve of his letters to shareholders, nine of which supply figures below, and the owner's manual, which are the company describing itself.")
sub(f, "The creator's figure of 20% a year for the share, in the next table, is a different measure and still has no source.",
    "The creator's figure of 20% a year, in the next table, is for the share and not for book value. The letter for 2014 gives the share itself: 21.6% a year compounded from 1965 to 2014, against 9.9% for the S&P 500 with dividends " + B14L + ". The creator's totals and his end date still have no source.")
sub(f, "- The long-run return of the share, as opposed to book value, against the S&P 500, to check the 20% a year figure.", "- The return of the share against the S&P 500 after 2014. The letter for 2014 gives 21.6% a year for 1965 to 2014; see the table above.")
sub(f, "- Tickers and share classes. No ingested source gives them.", "- Tickers. No ingested source gives them. The two share classes are in the table above.")
after(f, "| Two classes of share, A and B; the B shares were first sold in 1996 | 1996 |",
    "| Winding down the derivatives dealer that came with General Re had cost $404 million by the end of 2005. At the end of 2008 Berkshire had sold put options on four share indices for $4.9 billion in premiums, on contracts totalling $37.1 billion. See [[options]] | 2005, 2008 | [[berkshire-letter-2005\\|Buffett letter 2005]], p. 9; [[berkshire-letter-2008\\|Buffett letter 2008]], p. 17 |\n")

f = "entities/warren-buffett.md"
sub(f, "An investor and the head of [[berkshire-hathaway|Berkshire Hathaway]].", "An investor who headed [[berkshire-hathaway|Berkshire Hathaway]] in every source read here, the latest of them his letter for 2017.")
sub(f, "The wiki also holds his own writing: three letters to Berkshire's shareholders and the owner's manual.", "The wiki also holds his own writing: twelve letters to Berkshire's shareholders and the owner's manual.")
after(f, "- **On bonds, cash and gold.** In February 2012 he calls currency-based investments",
    "- **On derivatives.** He calls them \"financial weapons of mass destruction\" ([[berkshire-letter-2002|Buffett letter 2002]], p. 14), and the letters for 2005 and 2008 report what Berkshire lost in closing a derivatives dealer and the index options it sold itself. See [[options]].\n")
sub("concepts/margin-of-safety.md", "A search of the captures of the other six letters read and of the owner's manual does not find the phrase.", "A search of the captures of the other eleven letters read and of the owner's manual does not find the phrase.")

f = "concepts/value-investing.md"
sub(f, "This page records the method as Warren Buffett states it in one talk to business students in the early 2000s, which is the wiki's only higher-tier source on the subject, and then what lower-tier sources add.",
    "This page records the method as Warren Buffett states it in one talk to business students in the early 2000s and in his shareholder letters and owner's manual, and then what lower-tier sources add.")
sub(f, "Every point in this section is from the lecture, with its timestamp.", "The points in this section are from the lecture, with timestamps, unless a letter or the owner's manual is cited. The parts headed In writing are from those.")
sub(f, "Both purchases are successes he chose to tell, and in both he had a partner or a relative who ran the asset.",
    "Both purchases are successes he chose to tell. In both he leaned on someone who knew the asset: a son who farms told him what the farm would produce, and a partner's family managed the property ([[berkshire-letter-2013|Buffett letter 2013]], pp. 16–17).")
sub(f, "It gives no return figure for the method. The only such figure in the wiki is a creator's unsourced statement that Berkshire stock averaged 20% a year from 1965 ([[fintek-buffett-advice-2026|Fin Tek 2025]], 00:00).",
    "It gives no return figure for the method. The wiki's one sourced figure for the share is the company's own: 21.6% a year from 1965 to 2014, against 9.9% for the S&P 500 with dividends " + B14L + ". A creator gives 20% a year from 1965 with no source ([[fintek-buffett-advice-2026|Fin Tek 2025]], 00:00).")
sub(f, "- **Margin of safety** reaches the wiki only through those clips. See [[margin-of-safety]].",
    "- **Margin of safety** first reached the wiki through those clips. Buffett's own statement is in the letter for 1992 ([[berkshire-letter-1992|Buffett letter 1992]], para. 85). See [[margin-of-safety]].")
sub(f, "The letters for 2013, 2016 and 2017 and the owner's manual are read.", "Twelve letters, for years from 1987 to 2017, and the owner's manual are read; they are listed on [[warren-buffett]].")
sub("concepts/intrinsic-value.md", "He refers listeners to Berkshire's annual reports, which are not in the wiki.",
    "He refers listeners to Berkshire's annual reports. The full reports are not in the wiki; the owner's manual and the letter for 1992, which state the definition, are (see The definition above)." if "## The definition" in get("concepts/intrinsic-value.md") or "### The definition" in get("concepts/intrinsic-value.md") else "He refers listeners to Berkshire's annual reports. The full reports are not in the wiki; the owner's manual and the letter for 1992, which state the definition, are (see above).")

f = "concepts/investor-behaviour.md"
sub(f, "Three academic sources measure neighbouring things: what frequent trading cost households at one broker, which shares investors sell, and, in a survey of the research, how private investors fare in several countries.",
    "Academic sources, all tier 2, measure neighbouring things: what trading cost households at one US broker and all individual investors in Taiwan, which shares investors sell and how the shares they buy do afterwards, and, in a survey of the research, how private investors fare in several countries.")
sub(f, "found among the 78,000 households of the study above ([[barber-odean-online-investors-2002|Barber and Odean 2002]], p. 8).",
    "found among the 78,000 households in the broker's data ([[barber-odean-online-investors-2002|Barber and Odean 2002]], p. 8). The study above uses the 66,465 of them that held common stocks ([[barber-odean-trading-is-hazardous-2000|Barber and Odean 2000]], p. 6).")
sub(f, "individuals as a group earned 3.8 percentage points less than the market, a loss equal to 2.2% of Taiwan's GDP ([[barber-odean-behavior-of-individual-investors|Barber and Odean 2013]], p. 9).",
    "individuals as a group earned 3.8 percentage points less than the market, a loss equal to 2.2% of Taiwan's GDP ([[barber-odean-behavior-of-individual-investors|Barber and Odean 2013]], p. 9). The survey words the 3.8 points as a shortfall against the market; the paper itself measures a reduction in the return on what individuals held, and is the first-hand source (see the Taiwan study below).")
sub(f, "- **Country.** The price histories and both household studies are American. The December pattern in the study of selling comes from US tax rules; nothing else here depends on account or tax rules.",
    "- **Country.** The price histories and the studies of one US discount broker's customers are American; the one market-wide study is from Taiwan. The December pattern in the study of selling comes from US tax rules, and about a third of the Taiwan loss is that country's tax on sales. Nothing here is measured on Swiss investors.")
sub(f, "| A name (Fidelity) with no document, and a Morningstar study as Swensen retells it. Not yet read first-hand |",
    "| A name (Fidelity) with no document; a Morningstar study as Swensen retells it, DALBAR's figures as Malkiel retells them and one unnamed fund from Greenblatt; and a study of which funds households bought, not of what they earned. No study of the gap read first-hand |")
sub(f, "For trading too much there is one measurement, at one US broker from 1991 to 1996: 2.3 points a year between the average household's return before and after trading costs ([[barber-odean-trading-is-hazardous-2000|Barber and Odean 2000]], p. 14; this page's arithmetic).",
    "For trading too much there are three measurements. At one US broker from 1991 to 1996 there were 2.3 points a year between the average household's return before and after trading costs ([[barber-odean-trading-is-hazardous-2000|Barber and Odean 2000]], p. 14; this page's arithmetic). Households there that moved to trading by computer lost 3.6% a year against the portfolios they held at the start of each year ([[barber-odean-online-investors-2002|Barber and Odean 2002]], p. 23). In Taiwan from 1995 to 1999 individuals as a group lost 3.8 points a year off the return on what they held ([[barber-lee-liu-odean-how-much-do-investors-lose-2009|Barber et al. 2009]], p. 3).")
sub(f, "The usual references are Morningstar's \"Mind the Gap\" and Dalbar's annual study (unsourced). Neither is in the wiki.",
    "The usual references are Morningstar's \"Mind the Gap\" and Dalbar's annual study (unsourced). Both are cited here only as others retell them; neither has been read.")
sub(f, "- The studies the survey names, read directly, for other countries and periods;", "- The other studies the survey names, read directly (two are read, above), for other countries and periods;")

f = "concepts/leverage.md"
sub(f, "The sources here mention leverage in passing. None studies it.", "Most sources here mention leverage in passing. Buffett's letters argue against it and Miller's prize lecture treats company debt in theory. None measures how investors who borrow have fared.")
sub(f, "- **Tier.** Apart from the Buffett lecture (tier 2), one remark by Grantham (tier 3) and one sentence from a regulator's complaint (tier 1, as allegation) and one broker's own margin terms (tier 1 for those terms), every statement is from a tier 4 source.",
    "- **Tier.** Buffett's lecture, six of his letters (for 1996, 2002, 2005, 2008, 2014 and 2017) and Miller's prize lecture are tier 2. One remark by Grantham is tier 3. One sentence from a regulator's complaint (as allegation), one broker's own margin terms, a Swiss federal circular and the tax act are tier 1. Every other statement is from a tier 4 source.")
sub(f, "and IBKR website 2026 for one broker's terms.", "IBKR website 2026 for one broker's terms, and Miller's lecture of 1990 for the theory of company debt.")

f = "concepts/options.md"
sub(f, "This page rests on one source: the Royal Swedish Academy of Sciences' background text for the 1997 prize to Robert Merton and Myron Scholes (tier 2). It is theory and history as of October 1997. It says nothing about what buyers and sellers of options have earned, what options cost to trade, or how a private investor buys one.",
    "The pricing logic rests on one source: the Royal Swedish Academy of Sciences' background text for the 1997 prize to Robert Merton and Myron Scholes (tier 2), which is theory and history as of October 1997. A Yale lecture by Shiller, Buffett's letters for 2002, 2005 and 2008, Engle's prize lecture and two Swiss circulars add the value at expiry, one dealer's losses, the volatility input and the federal tax treatment. No source here says what buyers and sellers of options have earned, what options cost to trade, or how a private investor buys one.")
sub(f, "which makes it a form of borrowing power; no source in the wiki yet describes that or its risks (unsourced). See [[leverage]].",
    "which makes it a form of borrowing power (unsourced). Buffett describes leverage through another derivative, the total-return swap, which he says makes \"a joke of margin requirements\" ([[berkshire-letter-2002|Buffett letter 2002]], p. 14). No source in the wiki describes it for options. See [[leverage]].")
sub(f, "The source is silent on outcomes, costs and risks to the user, and it was written before the events that later tested the method.",
    "That source is silent on outcomes, costs and risks to the user, and it was written before the events that later tested the method. Buffett's letters add one dealer's losses and his warnings. No source gives outcomes for private buyers or sellers.")
add_related(f, "- [[warren-buffett]] and [[berkshire-hathaway]]: the investor whose letters report one derivatives dealer's losses, and his company.")

f = "indicators/s-and-p-500-pe-ratio.md"
sub(f, 'aliases: ["S&P 500 P/E", "market P/E", "price-earnings ratio", "PE ratio", "earnings multiple"]', 'aliases: ["S&P 500 P/E", "market P/E", "price-earnings ratio", "PE ratio", "earnings multiple", "CAPE", "cyclically adjusted price-earnings ratio"]')
sub(f, "- No source says which earnings it means: the last twelve months, a forecast or an average of several years. Grantham says",
    "- Grantham and Fin Tek do not say which earnings they mean: the last twelve months, a forecast or an average of several years. The one defined version is below. Grantham says")
sub(f, "These are the only readings on this page whose measure is stated.", "These and Faber's, below, are the only readings on this page whose measure is stated.")
sub(f, "- **Against its own history.** Both sources that give readings compare them with a \"normal\" level: 17 for Grantham, 16 to 20 for Fin Tek.",
    "- **Against its own history.** Grantham and Fin Tek compare their readings with a \"normal\" level, 17 and 16 to 20, and Faber with a long-run average of 16 to 17.")
sub(f, "A company growing its earnings 30% a year can reasonably trade on a higher multiple (", "Tilbury says a company growing its earnings 30% a year can reasonably trade on a higher multiple (")
sub(f, "- **No definition and no series.** Readings from different sources cannot be compared, and Grantham's figure",
    "- **One definition and no series.** Only the cyclically adjusted readings (Lansing, Faber) state their measure. Grantham's and Fin Tek's cannot be compared with them or with each other, and Grantham's figure")
sub(f, "- **Second-hand.** The link between the ratio and later returns reaches the wiki through a creator's summary of someone else's chart.",
    "- **Second-hand.** The link between the ratio and later returns reaches the wiki through one sentence in a Federal Reserve letter, a fund seller's own count and a creator's summary of someone else's chart. The study itself is not read.")

f = "concepts/market-bubbles.md"
sub(f, "Every measure offered comes without a definition.", "Only one measure, the cyclically adjusted price-earnings ratio, comes with a definition; see [[s-and-p-500-pe-ratio]].")
sub(f, "- A source for the cyclically adjusted price-earnings ratio. Shiller's prize lecture does not mention it.",
    "- Campbell and Shiller's own paper on the cyclically adjusted price-earnings ratio. A Federal Reserve letter of 2017 defines the measure and gives three readings (see [[s-and-p-500-pe-ratio]]); Shiller's prize lecture does not mention it.")

f = "concepts/market-efficiency-and-return-predictability.md"
sub(f, "This page records what one academic survey says the research has found. The survey is", "This page starts from what one academic survey says the research has found, and adds two of the laureates' own lectures, a second committee text and practitioners' replies. The survey is")
sub(f, "Fama himself is less sure in his lecture; see the next section but one.", "Fama himself is less sure in his lecture; see the section on the laureates in their own words, below.")
sub(f, "Rests on [[nobel-2013-understanding-asset-prices|Nobel committee 2013]] alone for the research, with [[sharpe-arithmetic-of-active-management-1991|Sharpe 1991]] for the arithmetic.",
    "Rests on [[nobel-2013-understanding-asset-prices|Nobel committee 2013]] for the research, with the Fama and Shiller lectures and [[nobel-2017-thaler-background|Nobel committee 2017]] beside it, all of them survey or argument, and on [[sharpe-arithmetic-of-active-management-1991|Sharpe 1991]] for the arithmetic.")
sub(f, "Buffett's is above and Swensen's is on [[asset-allocation]].", "Buffett's, Marks's, Malkiel's and Swensen's are above.")

f = "analyses/buffett-videos-compared.md"
sub(f, "and every reading of the 2025 market. These may well be genuine Buffett material from elsewhere; this wiki has no source for them yet. See [[margin-of-safety]] and [[buffett-indicator]].",
    "and every reading of the 2025 market. See [[margin-of-safety]] and [[buffett-indicator]].\n- Three of those now have his own text in the wiki: the margin of safety ([[berkshire-letter-1992|Buffett letter 1992]], para. 85), Mr. Market ([[berkshire-letter-1987|Buffett letter 1987]], paras. 87–90) and the share's return from 1965 to 2014 " + B14L + ". The bridge analogy, the 1998 warning, the 2001 remark and the 1983 quotation may well be genuine Buffett material from elsewhere; this wiki has no source for them yet.")
sub(f, "- Berkshire Hathaway's shareholder letters and annual reports, which are", "- The rest of Berkshire Hathaway's shareholder letters and its annual reports (twelve letters are read; see [[warren-buffett]]), which are")

f = "concepts/stock-return-skew.md"
sub(f, "- In the 1980s the largest companies were General Motors", "- Shah says that in the 1980s the largest companies were General Motors")
sub(f, "- An index handles this by itself: a company that does poorly can be removed from the S&P 500 ([[tilbury-68k-month-stocks|Tilbury 2023]], 08:44).",
    "- Tilbury's answer is that an index handles this by itself: he says a company that does poorly can be removed from the S&P 500 ([[tilbury-68k-month-stocks|Tilbury 2023]], 08:44). Tier 4; the index's own methodology is not in the wiki.")
finish()
