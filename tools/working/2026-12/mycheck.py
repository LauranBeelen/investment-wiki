import re, sys, os
root = "/home/user/investment-wiki"
pages = ["concepts/index-funds","concepts/etfs-for-european-investors","concepts/asset-allocation","concepts/bonds","concepts/global-diversification","concepts/stock-return-skew","concepts/time-in-the-market","concepts/order-types","entities/trading-212","entities/interactive-brokers"]
cache = {}
def starts(slug):
    if slug in cache: return cache[slug]
    p = f"{root}/raw/transcripts/{slug}-raw.md"
    if not os.path.exists(p):
        cache[slug] = None; return None
    s = set()
    for line in open(p, encoding="utf-8"):
        m = re.match(r"\[(\d{1,2}(?::\d{2}){1,2})\]", line)
        if m: s.add(m.group(1))
        m = re.match(r"- (\d{1,2}(?::\d{2}){1,2}) ", line)
        if m: s.add(m.group(1))
    cache[slug] = s; return s
tok = re.compile(r"\[\[([a-z0-9-]+)(?:\\?\|[^\]]*)?\]\]|(?<![\d:])(\d{1,2}(?::\d{2}){1,2})(?![\d:])")
bad = 0; total = 0; unattr = 0
for pg in pages:
    path = f"{root}/wiki/{pg}.md"
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        cur = None
        for m in tok.finditer(line):
            if m.group(1):
                if os.path.exists(f"{root}/wiki/sources/{m.group(1)}.md"):
                    cur = m.group(1)
                continue
            ts = m.group(2)
            total += 1
            if cur is None:
                unattr += 1
                print(f"UNATTR {pg}:{n}: {ts} :: {line.strip()[:140]}")
                continue
            s = starts(cur)
            if s is None:
                print(f"NORAW {pg}:{n}: {ts} for {cur}")
                continue
            if ts not in s:
                bad += 1
                print(f"BAD {pg}:{n}: {ts} not a block start in {cur}")
print("total", total, "bad", bad, "unattributed", unattr)
