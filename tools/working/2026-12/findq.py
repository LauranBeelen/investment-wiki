import re, sys
def pages(path):
    t = open(path, encoding="utf-8").read()
    parts = re.split(r"\n\[p\. (\d+)\]\n", t)
    out = {}
    for i in range(1, len(parts), 2):
        out[int(parts[i])] = re.sub(r"\s+", " ", parts[i+1])
    return out
path = sys.argv[1]
pg = pages(path)
for q in sys.argv[2:]:
    hits = [(n, m.start()) for n, txt in pg.items() for m in re.finditer(re.escape(q), txt)]
    if not hits:
        print("NOT FOUND:", q); continue
    for n, s in hits[:3]:
        print(f"p.{n}: ...{pg[n][max(0,s-200):s+len(q)+260]}...")
    print()
