"""Batch of 2026-12-17, part 1: Sharpe on index-funds, the research wave on the suggestions page."""
src = open("/tmp/claude-0/s/731405281177/scratchpad/scripts/ibkr_updates.py", encoding="utf-8").read()
exec(src.split("# ---------------------------------------------------------------- order-types")[0])
TODAY = "2026-12-17"

SH = "[[sharpe-arithmetic-of-active-management-1991|Sharpe 1991]]"

p = Page("concepts/index-funds.md")
p.after(
    "### Active against passive\n\n",
    f"- **The arithmetic.** Before costs the average actively managed dollar earns the market's return, because passive holders earn it and the two groups together are the market. Active management costs more, so after costs the average active dollar earns less. This holds for any market and any period and needs no data ({SH}, paras. 4–6, 10–13). The article gives no figure for the gap.\n"
    f"- **What the arithmetic leaves open.** It is about the average dollar. Some managers can beat the passive alternative after costs, and they \"must, of course, manage a minority share of the actively managed dollars\" ({SH}, para. 21). Professionals as a group can also come out ahead if individual investors pay for it through worse results ({SH}, para. 18).\n"
    f"- **Why comparisons of funds with an index mislead.** Funds that closed drop out of the count, a simple average or a median stands in for an average weighted by money, funds hold cash beside their shares, and some index funds are not truly passive ({SH}, paras. 17–19).\n",
)
p.sub(
    "which looks backward and covers US large-cap funds only. Neither side is settled from what the wiki holds.",
    "which looks backward and covers US large-cap funds only. Neither side is settled from what the wiki holds.\n>\n"
    f"> Sharpe's article (tier 2) settles one part by logic and is the strongest source here: active investors as a group cannot beat the market they make up once costs are counted ({SH}, paras. 10–13, 20). It does not answer Wood. Her claim is about particular stocks outside the benchmarks, and the arithmetic allows a minority of active money to win ({SH}, para. 21). It says only that such wins are matched by other active money that loses more (this page's reading).",
)
p.save()

p = Page("analyses/source-suggestions-2026-12.md")
wave = open("/tmp/claude-0/s/731405281177/scratchpad/wave_section.md", encoding="utf-8").read()
wave = wave.replace(
    "| Pedersen, \"Sharpening the Arithmetic of Active Management\", Financial Analysts Journal, 2018 | AQR's page gives only the abstract;",
    "| Pedersen, \"Sharpening the Arithmetic of Active Management\", Financial Analysts Journal, 2018 | `www.aqr.com` is allowed, but its PDF links give only an abstract, for this paper and for its papers on trend following and on value and momentum;",
)
p.before("### Suggested sources (unsourced)\n", wave)
p.sub(
    "- The network of this cloud environment allows only YouTube and package registries. Papers and official sites have to come through the Drive folder, or their hosts have to be added to the allowed list.",
    "- The network of this cloud environment reaches only the hosts the owner has allowed: on 2026-12-17 YouTube, one trader's blog, the sites of two regulators, one broker, the Swiss federal administration, and nine sites of authors and publishers of research. Anything else comes through the Drive folder or needs its host added.",
)
p.save()

for page in DONE:
    page.path.write_text(page.text if page.text.endswith("\n") else page.text + "\n", encoding="utf-8")
print(len(DONE), "pages written")
