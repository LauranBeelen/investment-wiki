"""Cross-references from older pages to the long-run returns page (after the first research batch)."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
J = "[[jorda-rate-of-return-on-everything-2017|Jordà et al. 2017]]"

p = Page("concepts/compounding.md")
p.sub(
    "Every illustration depends on its rate, and every creator quotes the rate without a source.",
    f"Every illustration depends on its rate, and every creator quotes the rate without a source. A measured record is on [[long-run-asset-returns]]: across 16 countries from 1870 to 2015 shares returned 6.89% a year after inflation as a simple average and 4.64% as a compound rate, and 10.81% a year before inflation ({J}, pp. 15 and 26). The creators' 8% to 10% is close to the figure before inflation; what a sum grows to in today's money follows the compound rate after inflation, which is less than half of it (this page's reading).",
)
p.save()

p = Page("strategies/monthly-index-fund-investing.md")
p.sub(
    "The creators quote 7 to 12% a year without a source. See [[compounding]].",
    "The creators quote 7 to 12% a year without a source. See [[compounding]], and [[long-run-asset-returns]] for a measured record of 16 countries from 1870 to 2015.",
)
p.sub(
    "See [[compounding]] and [[s-and-p-500]].",
    "See [[compounding]] and [[s-and-p-500]]. One working paper's figures for 16 countries, after inflation, are on [[long-run-asset-returns]].",
)
p.save()

p = Page("analyses/beginner-investing-videos-compared.md")
p.sub(
    "The advice may be sound, but these videos do not establish it.",
    "The advice may be sound, but these videos do not establish it. Since 17 December 2026 the wiki holds tier 2 sources that support the direction of the index-fund advice and none of the videos' figures; see [[index-funds]] and [[long-run-asset-returns]].",
)
p.replace_line(
    "- Primary evidence for the shared claims:",
    "- Primary evidence for the shared claims. Read on 17 December 2026: the arithmetic and two studies on index funds against active management ([[index-funds]]), and long-run return data with its basis stated ([[long-run-asset-returns]]). Still unread: the SPIVA and Morningstar reports themselves, and the research on how few stocks drive market returns.",
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
