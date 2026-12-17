"""Rewrite the "Feeds into" section of each ingested source page from the pages that actually cite it."""
import pathlib, re, sys

root = pathlib.Path(sys.argv[1])
wiki = root / "wiki"
GROUPS = [("concepts", "Concepts"), ("entities", "Entities"), ("strategies", "Strategies"),
          ("indicators", "Indicators"), ("analyses", "Analyses")]
NOT_YET = {
 "buffett-lecture-investor-center": "central banks, Japan and the dollar; corporate tax avoidance against evasion; philanthropy.",
 "fintek-buffett-advice-2026": "Mr. Market; the VIX and margin debt as series; defensive stocks.",
 "doac-cathie-wood-interview": "Tesla, robotaxis and humanoid robots as company topics; US tariffs in 2025. Bitcoin and other digital assets are out of scope.",
 "doac-grantham-bubble-warning": "market efficiency against behavioural pricing as a topic of its own.",
 "doac-nischa-shah-interview": "money in couples; car buying; AI tools as money advisers. Crypto is out of scope.",
 "tilbury-40-years-investing-knowledge": "REITs, dividend investing and commodities. Crypto is out of scope.",
 "tilbury-changing-investing-ai": "small and mid-cap equities; central bank gold buying.",
 "tilbury-next-recession": "short selling.",
 "call-to-leap-starting-from-zero": "covered calls.",
 "hormozi-4-paths-to-wealth": "private equity and venture capital fund terms; business ownership as a route to wealth.",
 "wealth-rebuilds-6-assets-better-than-cash": "commodities and mining shares; safe-haven currencies; collectibles.",
 "karpathy-deep-dive-into-llms": "the training pipeline in detail; thinking models; model evaluation.",
 "karpathy-how-i-use-llms": "prompting technique; reading long documents alongside a model.",
 "karpathy-intro-to-llms": "jailbreaks and data poisoning beyond the summary on the prompt-injection page; scaling.",
 "herk-claude-24-7-trader": "the scheduling and memory-file design as a pattern for the tracker.",
}
pages = {}
for folder, _ in GROUPS:
    for p in sorted((wiki / folder).glob("*.md")):
        pages[p.stem] = (folder, p.read_text())
overview = (wiki / "overview.md").read_text()

changed = 0
for src in sorted((wiki / "sources").glob("*.md")):
    text = src.read_text()
    if not re.search(r"^status: ingested", text, re.M):
        continue
    slug = src.stem
    pat = re.compile(r"\[\[" + re.escape(slug) + r"(\\?\||#|\]\])")
    lines = []
    for folder, label in GROUPS:
        hits = [name for name, (f, body) in pages.items() if f == folder and pat.search(body)]
        if hits:
            lines.append(f"- {label}: " + ", ".join(f"[[{h}]]" for h in sorted(hits)))
    if pat.search(overview):
        lines.append("- [[overview]]")
    if slug in NOT_YET:
        lines.append(f"- Not yet on any page: {NOT_YET[slug]}")
    if not lines:
        lines = ["- Nothing yet."]
    m = re.search(r"^## Feeds into\s*\n", text, re.M)
    if not m:
        print("NO SECTION", slug); continue
    rest = text[m.end():]
    nxt = re.search(r"^## ", rest, re.M)
    tail = rest[nxt.start():] if nxt else ""
    new = text[:m.start()] + "## Feeds into\n\n" + "\n".join(lines) + "\n" + (("\n" + tail) if tail else "")
    if new != text:
        src.write_text(new); changed += 1
    print(slug, sum(l.count("[[") for l in lines))
print("changed", changed)
