"""Check that timestamps cited next to a source link exist in that source's raw transcript."""
import pathlib, re, sys
root = pathlib.Path(sys.argv[1])
raw_dir = root / "raw" / "transcripts"
valid = {}
def norm(t):
    parts = [int(x) for x in t.split(":")]
    while len(parts) < 3: parts.insert(0, 0)
    return parts[0]*3600 + parts[1]*60 + parts[2]
for p in raw_dir.glob("*-raw.md"):
    slug = p.stem[:-4]
    stamps = set()
    for m in re.finditer(r"^\[(\d{1,2}:\d{2}(?::\d{2})?)\]", p.read_text(), re.M):
        stamps.add(norm(m.group(1)))
    for m in re.finditer(r"^- (\d{1,2}:\d{2}(?::\d{2})?) ", p.read_text(), re.M):
        stamps.add(norm(m.group(1)))
    valid[slug] = stamps
cite = re.compile(r"\[\[([a-z0-9-]+)(?:\\?\|[^\]]*)?\]\]\s*,\s*((?:\d{1,2}:\d{2}(?::\d{2})?(?:\s*[–-]\s*|\s*,\s*|\s+and\s+)?)+)")
bad = 0; total = 0
for p in sorted((root / "wiki").rglob("*.md")):
    if "/sources/" in str(p) and "--all" not in sys.argv: continue
    text = p.read_text()
    for m in cite.finditer(text):
        slug = m.group(1)
        if slug not in valid: continue
        for t in re.findall(r"\d{1,2}:\d{2}(?::\d{2})?", m.group(2)):
            total += 1
            if norm(t) not in valid[slug]:
                bad += 1
                print(f"{p.relative_to(root)}: {slug} {t}")
print("checked", total, "bad", bad)
