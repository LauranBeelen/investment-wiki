import pathlib, re
W = pathlib.Path("/home/user/investment-wiki/wiki")
TODAY = "2026-12-18"
cache = {}
def P(rel):
    if rel not in cache:
        cache[rel] = (W / rel).read_text(encoding="utf-8")
    return cache[rel]
def sub(rel, old, new):
    t = P(rel)
    assert t.count(old) == 1, (rel, t.count(old), old[:60])
    cache[rel] = t.replace(old, new)

# 1 moving-averages: "buy signal" is not in the capture; cite where the two names stand
sub("concepts/moving-averages.md",
    'The 50-day average falling below the 200-day, a "death cross", warns of a bear market; the reverse, a "golden cross", is the buy signal ([[grimes-death-cross\\|Grimes Sep 2014a]], paras. 3–4) |',
    'The 50-day average falling below the 200-day, a "death cross", is said to signal that a bear market may be coming; the reverse crossing is the "golden cross" ([[grimes-death-cross\\|Grimes Sep 2014a]], paras. 1, 3–4 and 11). Grimes quotes no media claim for the golden cross |')
# 2, 5 precautionary settings: the name is the heading in para. 104
sub("concepts/position-sizing.md",
    '([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], paras. 105 and 108–109)',
    '([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], paras. 104–105 and 108–109)')
sub("entities/interactive-brokers.md",
    '([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], paras. 105, 109 and 284)',
    '([[interactive-brokers-support-pages-2026-12|IBKR support 2026]], paras. 104–105, 109 and 284)')
# 3, 4 technical-analysis: the two names are terms here, not quotations from para. 3
sub("concepts/technical-analysis.md",
    'the "death cross" and the "golden cross". Over 56 events',
    'the death cross and the golden cross (the terms are on [[moving-averages]]). Over 56 events')
# 6 cameron: the heading quoted the video and stood before a citation to the complaint
sub("sources/cameron-level-2-market-data.md",
    '- **"Actually look at their trades."** The regulator later used',
    '- **What the company could see of its students\' trades.** In the simulator he can "actually look at their trades" (51:30). The regulator later used')
# 7 circular 12: the title is in the title block, not in para. 1
sub("sources/estv-circular-12-transfer-duty-2011.md",
    'in the series on stamp duties. It replaces the edition of 20 December 2005 and took effect on publication (para. 1).',
    'in the series on stamp duties.\n- It replaces the edition of 20 December 2005 and took effect on publication (para. 1).')
# 8, 9 circular 36: nested quotation marks
sub("sources/estv-circular-36-securities-trading-2012.md",
    '"Eine \\"dynamische\\" private Vermögensverwaltung soll nach wie vor möglich sein" (in English: a "dynamic" private management of assets is to remain possible)',
    '"Eine \'dynamische\' private Vermögensverwaltung soll nach wie vor möglich sein" (in English: a \'dynamic\' private management of assets is to remain possible; the inner quotation marks are the circular\'s own)')
# 10-12 FTC: the press release's words and the complaint's words on separate lines
sub("sources/ftc-v-warrior-trading-2022.md",
    'and losses "on top of the thousands they paid", where the complaint says "the hundreds they pay" (press release of 19 April 2022; para. 2).',
    'and losses "on top of the thousands they paid" (press release of 19 April 2022).\n- For the last of these the complaint has "the hundreds they pay" (para. 2).')
# 13 grimes 200-day: the label is in the figure's caption, which is an image
sub("sources/grimes-200-day-moving-average.md",
    'He labels this "quasi out of sample" (figure after para. 16).',
    'The figure\'s caption calls the stretch quasi out of sample; the caption is part of the image and not of the text capture, and was read from the image on 18 December 2026 (figure after para. 16).')
# 14 grimes 200-day: a heading in this page's words, not a quotation
sub("sources/grimes-200-day-moving-average.md",
    '- **"Not significant" is not "no effect".**',
    '- **Not significant is not the same as no effect.**')
# 15 IBKR website: the plan's name is in para. 447
sub("sources/interactive-brokers-website-2026-12.md",
    '"Tiered" has lower rates that fall with volume, plus "Direct pass-through of exchange, regulatory, and clearing fees" (para. 448)',
    '"Tiered" has lower rates that fall with volume, plus "Direct pass-through of exchange, regulatory, and clearing fees" (paras. 447–448)')

for rel, t in cache.items():
    t, n = re.subn(r"(?m)^updated: .*$", f"updated: {TODAY}", t, count=1)
    assert n == 1, rel
    (W / rel).write_text(t, encoding="utf-8")
print("written", len(cache))
