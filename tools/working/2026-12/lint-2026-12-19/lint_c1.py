import pathlib, re, sys
ROOT = pathlib.Path("/home/user/investment-wiki")
W, RAW = ROOT / "wiki", ROOT / "raw"
TODAY = "2026-12-19"
DRY = "--write" not in sys.argv
def nrm(s):
    for a in "\u2019\u2018\u201c\u201d\"": s = s.replace(a, "'")
    return re.sub(r"\s+", " ", s)
def pages(rel):
    t = (RAW / rel).read_text(encoding="utf-8")
    parts = re.split(r"(?m)^\[p\. (\d+)\]\s*$", t)
    return {int(parts[i]): nrm(parts[i + 1]) for i in range(1, len(parts) - 1, 2)}
def whole(rel): return nrm(re.sub(r"(?m)^> ?", "", (RAW / rel).read_text(encoding="utf-8")))
def block(rel, ts):
    for line in (RAW / rel).read_text(encoding="utf-8").split("\n"):
        if line.startswith(f"[{ts}] "): return nrm(line)
    raise AssertionError(ts)
cache = {}
def sub(rel, old, new, count=1):
    t = cache.get(rel) or (W / rel).read_text(encoding="utf-8")
    assert t.count(old) == count, (rel, t.count(old), old[:70])
    cache[rel] = t.replace(old, new)
def add_related(rel, line):
    t = cache.get(rel) or (W / rel).read_text(encoding="utf-8")
    i = t.index("\n## Related")
    assert "\n## " not in t[i + 5:], rel + ": Related is not the last section"
    cache[rel] = t.rstrip("\n") + "\n" + line + "\n"

# --- evidence
BO00 = pages("papers/barber-odean-trading-is-hazardous-2000-raw.md")
BO02 = pages("papers/barber-odean-online-investors-2002-raw.md")
assert "about one percent for the bid-ask spread" in BO00[8]
assert "average round-trip spreads drop from 1.1% to 0.9%" in BO02[11]
FTC = whole("filings/ftc-v-warrior-trading-2022-raw.md")
for s in ["Day trading is hard", "not because trading is hard", "December 15, 2020 Warrior Trading Free Day Trading Webinar",
          "recorded on September 15, 2020", "create certain records for 10 years after entry of the Order, and retain each such record for 5 years",
          "resulted in more than $2.4 million in refunds", "totaling more than $2.9 million to 20,402 people", "17,121 payments totaling over $410,000"]:
    assert nrm(s) in FTC, s
L = pages("papers/barber-lee-liu-odean-day-traders-learn-raw.md")
assert "more than 19% of the total dollar value" in L[10] and "95.3% probability" in L[4] and "95.3% probability" in L[17]
O = pages("papers/odean-reluctant-to-realize-losses-1998-raw.md")
assert "PLPA 5 0.135 and PGPA 5 0.094" in O[20]
G = "transcripts/rayner-adam-grimes-interview-raw.md"
assert "day trading the British pound when the Asian financial crisis hit" in block(G, "24:36")
assert "went back to day trading about a year ago" in block(G, "36:36") and "good reasons that I chose not to do that" in block(G, "37:06")
assert "a few days to a few weeks" in block(G, "33:29")
RD = "transcripts/cameron-biggest-red-day-raw.md"
assert "I had them set it at $10,000" in block(RD, "49:43") and "down what is now 100,000 or so on the month" in block(RD, "06:31")
AB = "transcripts/cameron-how-to-day-trade-audiobook-raw.md"
assert "I would have made $20,000" in block(AB, "1:04:51"); block(AB, "1:04:19"); block(AB, "1:07:23")

GR = "[[rayner-adam-grimes-interview|Grimes 2023]]"
FC = "[[ftc-v-warrior-trading-2022|FTC complaint 2022]]"
# --- order-book
f = "concepts/order-book.md"
sub(f, "No source in the wiki measures a spread, a routing outcome or the predictive value of anything in the order book.",
    "No source in the wiki measures a routing outcome or the predictive value of anything in the order book. The spread is measured for one group and period: households at a US discount broker from 1991 to 1996 paid about 1% for the spread on a round trip ([[barber-odean-trading-is-hazardous-2000|Barber and Odean 2000]], p. 8; [[barber-odean-online-investors-2002|Barber and Odean 2002]], p. 11). Nothing measures it for later years or for the thinly traded shares this page describes.")
sub(f, "- **Measurement.** Research on what spreads cost investors, and on whether",
    "- **Measurement.** Research on what spreads cost investors since 1996 and in thinly traded shares, and on whether")
sub(f, "- US shares were quoted in fractions until 2001, when an eighth was 12.5 cents.", "- By his account US shares were quoted in fractions until 2001, when an eighth was 12.5 cents.")
sub(f, "- A dark pool is a venue whose orders are not displayed. Most routes do not check them,", "- A dark pool, as he describes it, is a venue whose orders are not displayed. He says most routes do not check them,")
# --- day-trading
f = "concepts/day-trading.md"
sub(f, "The one definition in the wiki is a course seller's: \"you buy and sell on the same day. You do not carry any positions over to the next day\" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 08:25).",
    "A course seller defines it so: \"you buy and sell on the same day. You do not carry any positions over to the next day\" ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 08:25). The Taiwan studies below count a day trade the same way.")
sub(f, "It holds one practitioner's judgment, several unsupported remarks, a US regulator's case against a seller of day-trading courses and that seller's own later account. The case supplies the page's first figures, and they are allegations.",
    "It holds two working papers that measure every day trader on one exchange, a US regulator's cases against three sellers of trading courses, which are allegations, one practitioner's judgment, one seller's own account and several unsupported remarks.")
sub(f, "Adam Grimes day traded at the start of his career and went back to it about a year before the interview. He trades mainly on daily charts. See [[adam-grimes]].",
    f"Adam Grimes day traded early on, at the time of the Asian financial crisis, and went back to it for most of a year before the interview, which he says reminded him why he had chosen not to ({GR}, 24:36, 36:36–37:06). On the daily chart he holds a trade for a few days to a few weeks ({GR}, 33:29). See [[adam-grimes]].")
sub(f, "- US brokers, he says, offer four times leverage within the day and two times overnight ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:21:38). See [[leverage]].",
    "- In his book of 2024 he says US brokers offer four times leverage within the day and two times overnight ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 2:21:38). The planned broker's pages of December 2026 say the day-trading margin rules are being replaced; see the conflict below. See [[leverage]].")
sub(f, "| About 360,000 individuals a year made at least one day trade, about 17% of all volume |",
    "| About 360,000 individuals a year made at least one day trade, about 17% of all volume by this draft. The second draft puts day trading at more than 19% of the value traded over the same years ([[barber-lee-liu-odean-day-traders-learn\\|Barber et al. learning 2017]], p. 10), and the study of 2009 at 23% for 1995 to 1999 (below). The papers do not explain the difference |")
sub(f, "The seller's small print, \"fewer than 3%\", matches", "The seller's small print, less than 3% of day traders on an average day (above), matches")
sub(f, "- **A seller of swing-trading courses is saying swing trading is better.** Grimes teaches the daily-chart patterns he favours here.",
    f"- **A seller of trading courses is saying which kind of trading is better.** Grimes sells courses through his own company, one of them presented at length in the interview ({GR}, 1:42:34–1:52:33). Whether they teach the daily-chart trading he favours here was not checked. See [[adam-grimes]].")
sub(f, "- **One cost figure, and no taxes.** The one figure is a seller's own:", "- **Few cost figures, and no taxes.** One figure is a seller's own:")
sub(f, "That reverses his line of 2020 and moves him toward Grimes on this one point.",
    f"That reverses his welcome video of September 2020 and moves him toward Grimes on this one point. It was not new: the spoken disclaimer of his webinar of 15 December 2020 began \"Day trading is hard\" ({FC}, para. 60), so both lines were in use in 2020.")
sub(f, "- Rayner Teo, who sells trading courses,", "- [[rayner-teo|Rayner Teo]], who sells trading courses,")
# --- ross-cameron
f = "entities/ross-cameron.md"
sub(f, "Every advertisement kept for ten years (", "A copy of every advertisement to be made for ten years after the order, and each kept for five (")
sub(f, "- **Refunds.** About $2.9 million to 20,402 people in January 2023, and a second round of over $410,000 in November 2024 (",
    "- **Refunds.** In January 2023 the FTC sent more than $2.9 million to 20,402 people, which by its later account \"resulted in more than $2.4 million in refunds\", and in November 2024 a second round of 17,121 payments totalling over $410,000 (")
sub(f, "and in two recordings of 2024, after it. They are a video of September, [[cameron-why-i-make-youtube-videos]], and his book read aloud in April, [[cameron-how-to-day-trade-audiobook]]. Both are tier 4, and every result in them is his own.",
    "and in four recordings of his own, two made before the order (December 2016 and January 2021) and two after it, in 2024. The two of 2024 are a video of September, [[cameron-why-i-make-youtube-videos]], and his book read aloud in April, [[cameron-how-to-day-trade-audiobook]]. All four are tier 4, and every result in them is his own.")
sub(f, "he says day trading is risky, most people lose money,", "he says day trading is hard and risky, most people lose money,")
sub(f, "and the only one read so far that was made before the order of 2022.", "and one of two made before the order of 2022; the other is the video of January 2021 below.")
sub(f, "with the month already about $100,000 down (", "which left the month about $100,000 down (")
sub(f, "After this loss he had his broker set a new limit. See [[position-sizing]].",
    "After this loss he had his broker set a maximum loss of $10,000 on the account ([[cameron-biggest-red-day|Cameron Jan 2021]], 49:43). See [[position-sizing]].")
sub(f, "made $20,000 in a 30-day backtest and failed with real orders. See [[backtesting-pitfalls]].",
    "made $20,000 in a 30-day backtest and failed with real orders ([[cameron-how-to-day-trade-audiobook|Cameron book 2024]], 1:04:19–1:07:23). See [[backtesting-pitfalls]].")
sub(f, "In 2020 he said traders lose \"not because trading is hard\". See [[day-trading]].",
    f"In September 2020 he said traders lose \"not because trading is hard\"; the spoken disclaimer of his webinar that December said \"Day trading is hard\" ({FC}, paras. 54 and 60). See [[day-trading]].")
# --- order-types
f = "concepts/order-types.md"
sub(f, "US-listed stocks trade 9:30 a.m. to 4:00 p.m. Eastern time, UK-listed stocks 8:00 a.m. to 4:30 p.m. UK time (",
    "Tilbury gives the hours as 9:30 a.m. to 4:00 p.m. Eastern time for US-listed stocks and 8:00 a.m. to 4:30 p.m. UK time for UK-listed ones (")
sub(f, "- **Costs.** No commission in money terms. The only statements are", "- **Costs in the demonstrations.** None of the app videos gives a commission in money terms. Their only statements are")
sub(f, "- A creator's beginner course on trading sets four orders side by side,", "- [[rayner-teo|Rayner Teo]]'s beginner course on trading sets four orders side by side,")
add_related(f, "- [[cameron-rules-against-practice]]: one day trader's halt and stops on his worst day, set beside his rules.")
# --- cameron-rules-against-practice
f = "analyses/cameron-rules-against-practice.md"
sub(f, "and that with real money and large positions he could not ([[cameron-biggest-red-day|Cameron Jan 2021]], 45:01). See [[backtesting-pitfalls]].",
    "and that with real money and large positions he could not ([[cameron-biggest-red-day|Cameron Jan 2021]], 45:01). See [[paper-trading]] and [[backtesting-pitfalls]]. The halts are on [[order-types]] and the large sell orders on [[order-book]].")
sub(f, "- Research on what traders do after a loss, and on whether limits set in advance are kept. Titles are suggested in [[source-suggestions-2026-12]].",
    "- Research on whether limits set in advance are kept, and on professional traders after a losing morning. Titles are suggested in [[source-suggestions-2026-12]]. Two studies now in the wiki bear on trading after a loss. Investors at a US discount broker added to positions held at a loss more often than to positions held at a gain; the paper's proportions are 0.135 and 0.094 ([[odean-reluctant-to-realize-losses-1998|Odean 1998]], p. 20). Taiwan day traders with a losing record and 50 or more days of day trading traded again within twelve months 95.3% of the time, against 96.4% with a winning record ([[barber-lee-liu-odean-day-traders-learn|Barber et al. learning 2017]], pp. 4 and 17). Neither is about loss limits. See [[investor-behaviour]].")
sub(f, "Thirty pages of its website, read on 9 December 2026, show none. See [[interactive-brokers]].",
    "The 56 pages of its website and support material read in December 2026 show none, only warnings on single orders that can be confirmed past ([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], paras. 104–105 and 108–109). See [[position-sizing]] and [[interactive-brokers]].")
# --- risk-reward-ratio, short-selling, paper-trading, low-float, trend-pullback, rayner-teo, ftc source
f = "concepts/risk-reward-ratio.md"
sub(f, "- The studies of retail day traders listed in [[source-suggestions-2026-12]], which would show what ratios and win rates real accounts reach.",
    "- A study that reports win rates and ratios per trade for real accounts. The two Taiwan drafts on [[day-trading]] give the share of day traders who profit after costs and their returns per day, and no win rate or ratio per trade. The two US studies named in [[source-suggestions-2026-12]], Garvey and Murphy (2005) and Jordan and Diltz (2003), are not read.")
sub(f, "Rayner Teo's beginner course calls the same unit", "[[rayner-teo|Rayner Teo]]'s beginner course calls the same unit")
f = "concepts/short-selling.md"
sub(f, "Rayner Teo's beginner course is the one source", "[[rayner-teo|Rayner Teo]]'s beginner course is the one source")
sub(f, "do not involve borrowing shares, and have risks of their own. See [[volatility-funds]].", "do not involve borrowing shares, and have risks of their own (unsourced). See [[volatility-funds]].")
add_related("concepts/paper-trading.md", "- [[rayner-teo]]: the beginner course that says to trade on paper first.\n- [[cameron-rules-against-practice]]: what the same seller says a simulator hid from him.")
sub("strategies/low-float-momentum-pullback.md", "- [[pullback-to-broken-swing-level]]: the other pullback setup with a page.",
    "- [[pullback-to-broken-swing-level]] and [[trend-pullback-with-candle-trigger]]: the other two pullback setups with a page.")
add_related("strategies/trend-pullback-with-candle-trigger.md", "- [[low-float-momentum-pullback]]: a day trader's pullback entry in small news stocks.")
add_related("entities/rayner-teo.md", "- [[day-trading]], [[order-types]], [[short-selling]], [[risk-reward-ratio]], [[paper-trading]]: pages that use his beginner course.")
sub("sources/ftc-v-warrior-trading-2022.md", "Records kept for ten years, including", "Records to be made for ten years and each kept for five, including")

for rel, t in cache.items():
    t, n = re.subn(r"(?m)^updated: .*$", f"updated: {TODAY}", t, count=1)
    assert n == 1, rel
    if not DRY: (W / rel).write_text(t, encoding="utf-8")
print("pages:", len(cache), "dry run" if DRY else "written")
