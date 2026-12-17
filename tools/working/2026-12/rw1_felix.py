"""Batch of 2026-12-17: Felix's 5% rule on the housing page and on Yang's pages."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"
F = "[[felix-renting-vs-buying-5-percent-rule|Felix 2019]]"
FT = "[[felix-renting-vs-buying-5-percent-rule\\|Felix 2019]]"
Y = "[[yang-renting-vs-buying|Yang May 2023]]"

p = Page("concepts/housing-as-an-investment.md")
p.sub("are five creator videos (tier 4) and two tier 3 sources", "are six creator videos (tier 4) and two tier 3 sources")
p.sub("### Rent against buy: the 8.71% rule\n\nYang sets", "### Rent against buy: the 5% rule and the 8.71% rule\n\nTwo creator videos state the same rule with different inputs. The later one is taken first because it is worked through below. Yang sets")
p.replace_line(
    "- **Where it comes from.** A video by Ben Felix on a 5% rule",
    f"- **Where it comes from.** A video by Ben Felix of May 2019, made for Canada when mortgages cost about 3% ({Y}, 00:31, description; {F}, 02:37).\n"
    f"- **The original.** Felix counts property tax at 1% of the home's value, maintenance at 1% and a cost of capital of 3%, together 5% a year, or $2,083 a month on a $500,000 home ({F}, 01:35–02:06, 06:15–06:47). His cost of capital is the mortgage rate on the borrowed part, about 3%, and on the owner's own money the expected return on shares less that on property: 6.57% less 3%, rounded down to 3% ({F}, 02:37, 05:44–06:15).\n"
    f"- **Felix names a source and Yang does not.** Felix takes his long-run figures from the Credit Suisse Global Investment Returns Yearbook 2018: worldwide from 1900 to 2017, 1.3% a year after inflation for real estate and 5.2% for shares ({F}, 03:39). The yearbook is not in the wiki. He lowers the share figure to his own firm's estimate, and argues against using a single country's recent returns ({F}, 04:11–05:44).\n"
    f"- **Felix's own qualification.** The rule is \"an oversimplification\". For an investor who pays tax on returns or holds fewer shares he would use about 4%, because their cost of equity is lower ({F}, 07:21–07:51, 09:23).",
)
p.sub(
    "**What the rule leaves out (this page's arithmetic).** The rule sets the home's rise in value against the down payment only.",
    "**What the rule leaves out (this page's arithmetic).** In both versions the rule sets the home's rise in value against the down payment only.",
)
p.sub(
    "How far the omitted costs close the gap the wiki cannot say. Nothing here is tested against data, because the two returns are Yang's unsourced figures.",
    "How far the omitted costs close the gap the wiki cannot say. Nothing here is tested against data, because the two returns are Yang's unsourced figures.\n\n"
    f"The same step applied to Felix's inputs: his mortgage rate and his expected rise in the home's value are both 3%, so with the rise counted the borrowed part costs nothing, and the total falls from 5% to about 2.7% of the home's value, 1% tax, 1% maintenance and 3.57% on the fifth that is the owner's money ({F}, 02:37, 05:44–06:15; this page's arithmetic). Neither creator discusses the step. Whether economists' own formula for the cost of owning counts the whole home's expected rise, as this page does, needs a source; one is named under Gaps.",
)
p.line_after(
    "| [[yang-renting-vs-buying\\|Yang May 2023]], 03:38–04:09 |",
    f"| {FT}, 03:39 | Worldwide from 1900 to 2017, real estate returned 1.3% a year after inflation and shares 5.2% | Read from the Credit Suisse Global Investment Returns Yearbook 2018, which the wiki has not read; said in May 2019 |",
)
p.replace_line(
    "- Ben Felix's video on the 5% rule, which Yang names as the model for his own, is not captured.",
    "- A source for the cost of owning as economists write it, the \"user cost\" of housing, to confirm or correct this page's arithmetic on the two rules. A candidate is Himmelberg, Mayer and Sinai, \"Assessing High House Prices\", Journal of Economic Perspectives, 2005 (unsourced; not located or read).\n"
    "- The Credit Suisse yearbook that Felix cites, and his firm's three articles on renting.",
)
p.save()

p = Page("entities/humphrey-yang.md")
p.sub(
    f"- The method is Ben Felix's 5% rule, redone for mortgage rates of 6.5% to 7.5% ({Y}, 00:31).",
    f"- The method is Ben Felix's 5% rule, redone for mortgage rates of 6.5% to 7.5% ({Y}, 00:31). Felix's video is read: it names a source for its returns, which Yang's does not, and leaves out the same step ({F}, 03:39).",
)
p.save()

p = Page("sources/yang-renting-vs-buying.md")
p.sub(
    "- The method is another creator's. Felix's video has not been read, so the wiki cannot say what Yang changed beyond what he says himself.",
    "- The method is another creator's. Felix's video was read on 2026-12-17 and is on [[felix-renting-vs-buying-5-percent-rule]]. Yang keeps its three parts and its 20% down payment, raises the mortgage rate from about 3% to 7%, replaces Felix's worldwide returns from a named yearbook with American figures that have no source, and drops Felix's adjustment for tax.",
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
