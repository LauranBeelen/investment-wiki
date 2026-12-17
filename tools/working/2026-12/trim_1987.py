import pathlib, sys
p = pathlib.Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:60])
    t = t.replace(old, new)

rep("It is the page the company publishes on its own site, headed *Chairman's Letter - 1987*: about 12,500 words in 181 numbered paragraphs, with no version label. The annual report pages it points to are not part of it (paras. 8 and 19).",
    "It is the page the company publishes on its own site, headed *Chairman's Letter - 1987*: about 12,500 words in 181 numbered paragraphs, with no version label.")
rep("""Buffett reports that Berkshire's net worth rose 19.5% in 1987 and that book value per share had compounded at 23.1% a year over 23 years. Seven non-financial businesses that Berkshire owns earned about 57% on their equity in 1987, which he sets against a Fortune study of 1,000 large companies. He argues that the best returns come from strong businesses that change little and borrow little.""",
    """Buffett reports that Berkshire's net worth rose 19.5% in 1987 and that book value per share had compounded at 23.1% a year over 23 years. Seven businesses it owns earned about 57% on their equity in 1987. He sets that against a Fortune study of 1,000 large companies and argues that the best returns come from strong businesses that change little and borrow little.""")
rep(" The aim is an outstanding business at a sensible price.\n", "\n")
rep("""On 1987 itself, the Dow ended the year up 2.3% after a crash in October. He blames money managers who watch one another, and portfolio insurance in particular, and says such swings help any investor who is not forced to sell. Berkshire's spare money sat in medium-term tax-exempt bonds; he fears long-term bonds because he expects inflation.""",
    """He blames the crash of October 1987 on money managers who watch one another, and on portfolio insurance in particular, and says such swings help any investor who is not forced to sell. He fears long-term bonds because he expects inflation.""")
rep("- What counts is the gain in business value per share, not book value. At Berkshire, he says, business value grew moderately faster than book value over the decade to 1987 (paras. 4–5).",
    "- What counts, he says, is the gain in business value per share, not book value (para. 4).")
rep("- Berkshire's own return on them is lower, because it paid about $222 million more than the accounting value of their assets (para. 11).\n", "")
rep("- His benchmark: Fortune's 1988 Investor's Guide reported that of the 500 largest industrial and 500 largest service companies, six had averaged a return on equity above 30% in the previous decade. The best, Commerce Clearing House, averaged 40.2% (para. 10).",
    "- His benchmark: Fortune's 1988 Investor's Guide reported that of the 500 largest industrial and 500 largest service companies, six had averaged a return on equity above 30% in the previous decade, the best 40.2% (para. 10).")
rep("- What he asks of a business offered for sale: at least $10 million of after-tax earnings, consistent earning power, good returns on equity with little or no debt, management in place, a simple business and a stated price (paras. 159–164).",
    "- What he asks of a business offered to Berkshire: at least $10 million of after-tax earnings, consistent earning power, good returns on equity with little or no debt, management in place, simplicity and a stated price (paras. 159–164).")
rep("- On management he stresses capital allocation. A chief executive whose company retains earnings equal to 10% of net worth each year will, after ten years, have deployed more than 60% of the capital in the business (para. 106).",
    "- In managers he wants competence and honesty (para. 95). He says many chief executives lack skill at allocating capital, though one who retains earnings equal to 10% of net worth a year has deployed more than 60% of the company's capital after ten years (para. 106).")
rep("""| Permanent holding | Shares | Cost | Market value |
|---|---|---|---|
| Capital Cities/ABC | 3,000,000 | $517.5 million | $1,035.0 million |
| GEICO | 6,850,000 | $45.7 million | $756.9 million |
| The Washington Post Company | 1,727,765 | $9.7 million | $323.1 million |

As listed in the letter for 1987; the table carries no date of its own (para. 99).""",
    """| Permanent holding | Cost | Market value |
|---|---|---|
| Capital Cities/ABC | $517.5 million | $1,035.0 million |
| GEICO | $45.7 million | $756.9 million |
| The Washington Post Company | $9.7 million | $323.1 million |

As listed in the letter for 1987; the table carries no date of its own (para. 99).""")
rep("- The Washington Post shares were bought in 1973 at $5.63 each, and operating earnings after tax were $10.30 a share in 1987. GEICO was bought in 1976, 1979 and 1980 at an average of $6.67, and earned $9.01 a share in 1987 (para. 110).",
    "- The Washington Post shares cost $5.63 each in 1973 and had operating earnings after tax of $10.30 a share in 1987. GEICO cost an average of $6.67 in 1976, 1979 and 1980 and earned $9.01 a share in 1987 (para. 110).")
rep("""- The Dow rose 2.3% in 1987. Mr. Market "was on a manic rampage until October and then experienced a sudden, massive seizure" (para. 118).
- He blames professional managers who think about what other managers will do in the days ahead (para. 119).""",
    """- The Dow rose 2.3% in 1987. Mr. Market "was on a manic rampage until October and then experienced a sudden, massive seizure" (para. 118). He blames managers who think about what other managers will do in the days ahead (para. 119).""")
rep("- Salomon: $700 million of 9% preferred stock bought in 1987, convertible after three years at $38 a share (para. 138).\n", "")
rep("- Mr. Market is an allegory. No work of Graham's is named (para. 87).\n", "")
rep("- **Own company, own yardstick.** Book value is his measure, and business value is never put in figures.\n", "")
rep("- **Capture.** The tables are loose text. The earnings and insurance tables (paras. 20 and 57) are not used here. The holdings table was read in the order of its column heads; its market values sum to about $2.1 billion (this page's arithmetic), matching his \"over $2 billion\" (para. 111).",
    "- **Capture.** The tables are loose text. The earnings and insurance tables (paras. 20 and 57) are not used. The holdings table was read in the order of its column heads; its market values sum to about $2.1 billion (this page's arithmetic), matching his \"over $2 billion\" (para. 111).")
rep("- **Mr. Market comes with a condition.** The letter does not say how an investor would know that he values a business better than the market does.",
    "- **Mr. Market comes with a condition.** The letter names no work of Graham's, and does not say how an investor would know that he values a business better than the market does.")
p.write_text(t, encoding="utf-8")
