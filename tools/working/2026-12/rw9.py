hdr = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/rw7.py").read().split("LA = paras(")[0]
exec(hdr)
exec(open("/tmp/claude-0/s/731405281177/scratchpad/scripts/rw9_cfg.py").read())

CACHE = {}


def P(rel):
    if rel not in CACHE:
        CACHE[rel] = Page(rel)
    return CACHE[rel]


MKC = "([[google-talk-howard-marks-most-important-thing|Marks Google talk]], 10:41)"

# ============================================================ Mauboussin
if "mauboussin" in ON:
    MB = transcript("transcripts/google-talk-mauboussin-success-equation-raw.md")

    def mb(loc): return f"([[google-talk-mauboussin-success-equation|Mauboussin Google talk]], {loc})"

    qt(MB, "53:44", "diversity of the underlying agents", span=1)
    qt(MB, "54:15", "rewards for being right", span=1)
    P("concepts/index-funds.md").line_after("- Why professional managers might lag is a separate question.",
        "- **One reason offered: skill that is high and even.** Michael Mauboussin calls it the paradox of skill: " + qt(MB, "08:22", "as skill increases-- skill improves-- luck becomes more important") + " " + mb("08:22") + ". Of fund managers he says " + qt(MB, "48:31", "most professional institutional investors are very skillful") + " and that they all do the same thing, so that " + qt(MB, "49:34", "The skill is very high but very uniform") + " " + mb("48:31–49:34") + ". What is left over is chance: " + qt(MB, "40:42", "Most of money management performance can be explained by luck.") + " " + mb("40:42") + ". He gives no figures, and the talk never mentions index funds or fees. Tier 3; the talk promotes his book.")
    P("concepts/backtesting-pitfalls.md").before("## Evidence\n",
        "## Judging a record where luck is large\n\n"
        "Michael Mauboussin, an investment strategist, in a talk on his book about skill and luck (tier 3; the examples are mostly from sport and business, and the slides are not in the capture).\n\n"
        "- **A test for whether skill is involved at all.** " + qt(MB, "04:45", "ask if you can lose on purpose") + " " + mb("04:45") + ". Where one can, there is skill; where one cannot, as in a lottery, there is none.\n"
        "- **Where investing sits.** " + qt(MB, "48:01", "I would put investing way over on the luck side") + " " + mb("48:01") + ". He adds that this is not for want of skill among professionals; see [[index-funds]].\n"
        "- **What that does to a record.** " + qt(MB, "07:20", "where you lie on the luck/skill continuum defines the rate of reversion to the mean") + " " + mb("07:20") + ". The more luck, the faster an unusual result falls back.\n"
        "- **What to judge instead.** " + qt(MB, "43:17", "as you have more luck, you need to focus more on process") + " " + mb("43:17") + ". Howard Marks says the same of single decisions " + MKC + ".\n"
        "- For a trading rule this means that a short run of gains, in a test or in a paper account, says little about the rule (this page's reading). The talk gives no number for how long a record must be.\n\n")
    P("concepts/market-efficiency-and-return-predictability.md").line_after("- **A second investor, closer to the theory.**",
        "- **When a crowd prices well and when it does not.** Michael Mauboussin names three conditions, which he credits to James Surowiecki's book: differing views among those taking part, a working way of bringing them together, and rewards for being right " + mb("53:44–54:15") + ". When all believe the same thing the first is lost and prices can go far wrong, but " + qt(MB, "54:45", "this doesn't happen all that much") + " " + mb("54:45") + ". Tier 3, an answer to a question from the audience.")

exec(open("/tmp/claude-0/s/731405281177/scratchpad/scripts/rw9_rest.py").read())

for rel, page in CACHE.items():
    page.save()
DONE.append(LOGPAGE)
if DRY:
    print("dry run ok:", len(DONE), "pages")
else:
    for page in DONE:
        page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
    if "DRIVE" in globals():
        DRIVE[0].write_text(DRIVE[1], encoding="utf-8")
    print("pages written:", len(DONE))
