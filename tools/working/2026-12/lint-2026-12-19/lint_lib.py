import pathlib, re, sys
ROOT = pathlib.Path("/home/user/investment-wiki")
W, RAW = ROOT / "wiki", ROOT / "raw"
TODAY = "2026-12-19"
DRY = "--write" not in sys.argv
def nrm(s):
    for a in "\u2019\u2018\u201c\u201d\"": s = s.replace(a, "'")
    return re.sub(r"\s+", " ", s)
def rawfile(slug):
    import glob
    g = glob.glob(str(RAW / "*" / f"{slug}-raw.md")); assert len(g) == 1, slug
    return pathlib.Path(g[0]).read_text(encoding="utf-8")
def pages(slug):
    parts = re.split(r"(?m)^\[p\. (\d+)\]\s*$", rawfile(slug))
    return {int(parts[i]): nrm(parts[i + 1]) for i in range(1, len(parts) - 1, 2)}
def whole(slug): return nrm(re.sub(r"(?m)^> ?", "", rawfile(slug)))
def block(slug, ts, span=1):
    lines = [l for l in rawfile(slug).split("\n") if re.match(r"\[\d{1,2}(:\d{2}){1,2}\] ", l)]
    for i, l in enumerate(lines):
        if l.startswith(f"[{ts}] "): return nrm(" ".join(lines[i:i + span]))
    raise AssertionError((slug, ts))
def para(slug, n):
    for l in rawfile(slug).split("\n"):
        if l.startswith(f"[{n}] "): return nrm(l)
    raise AssertionError((slug, n))
cache = {}
def get(rel):
    if rel not in cache: cache[rel] = (W / rel).read_text(encoding="utf-8")
    return cache[rel]
def sub(rel, old, new, count=1):
    t = get(rel)
    assert t.count(old) == count, (rel, t.count(old), old[:80])
    cache[rel] = t.replace(old, new)
def add_related(rel, line):
    t = get(rel); i = t.index("\n## Related")
    assert "\n## " not in t[i + 5:], rel
    cache[rel] = t.rstrip("\n") + "\n" + line + "\n"
def finish():
    for rel, t in cache.items():
        if rel != "overview.md" or True:
            t, n = re.subn(r"(?m)^updated: .*$", f"updated: {TODAY}", t, count=1)
            assert n == 1, rel
        if not DRY: (W / rel).write_text(t, encoding="utf-8")
    print("pages:", len(cache), "dry run" if DRY else "written")
