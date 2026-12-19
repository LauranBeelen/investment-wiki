import sys; sys.path.insert(0, "/tmp/claude-0/s/731405281177/scratchpad/scripts")
from lint_lib2 import *
f = "analyses/source-suggestions-2026-12.md"
sub(f, "\n## Gaps\n", "\n**Added by the lint of 19 December 2026.** What the pages named in the last column now say they lack.\n\n"
"| Source | Tier | Fills |\n|---|---|---|\n"
"| The Federal Act on Direct Federal Tax in its version of 1 January 2027, Art. 33 and 36, on Fedlex | 1 | [[professional-securities-trading-switzerland]]: the page says this version was not captured |\n"
"| The federal ordinance on tax-favoured retirement saving, pillar 3a (BVV 3), on Fedlex | 1 | [[tax-advantaged-accounts]], [[funded-pensions]]: what stands in Switzerland for the tax-sheltered account of the creator videos |\n"
"| Berkshire Hathaway's latest annual report, on the company's own site | 1 | [[berkshire-hathaway]], [[warren-buffett]]: who runs the company now, and the share's return since 2014 |\n"
"| Interactive Brokers' own pages on listed options: contract terms, commissions and the permissions an account needs | 1 | [[options]], [[interactive-brokers]]: how a private investor buys an option and what it costs |\n"
"| Dalbar's yearly study of investor returns, read first-hand with its method | 3 | [[investor-behaviour]]: the gap between a fund's return and its investors', known here only as Malkiel retells it |\n"
"| Research on the yearly cost of owning a home, which economists call the user cost of housing | 2 | [[housing-as-an-investment]]: whether the creators' 5% and 8.71% rules count what the research counts |\n"
"| Research on how large a cash reserve households have needed, and on repaying debt before investing | 2 | [[financial-order-of-operations]]: the page rests on tier 4 videos and one letter with a stake |\n"
"\n## Gaps\n")
finish()
