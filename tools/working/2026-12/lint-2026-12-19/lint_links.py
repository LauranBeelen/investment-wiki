"""Link the first plain mention of another page's subject. Dry run unless --write."""
import re, pathlib, sys
W = pathlib.Path("/home/user/investment-wiki/wiki")
WRITE = "--write" in sys.argv
MIN = 3
SKIP_PAIRS = set()   # (a, b) pairs judged wrong on review
skipfile = pathlib.Path("/tmp/claude-0/s/731405281177/scratchpad/scripts/lint_links_skip.txt")
if skipfile.exists():
    for l in skipfile.read_text().split("\n"):
        if l.strip() and not l.startswith("#"):
            a, b = l.split()[:2]; SKIP_PAIRS.add((a, b))
topic = {}
for d in ["concepts", "entities", "indicators", "strategies", "analyses"]:
    for p in (W / d).glob("*.md"):
        if p.stem.startswith("source-suggestions"): continue
        t = p.read_text(encoding="utf-8")
        head, body = t.split("\n---\n", 1)
        m = re.search(r"(?m)^title: *(.*)$", head)
        title = m.group(1).strip().strip('"') if m else p.stem
        al = re.search(r"(?m)^aliases: *\[(.*)\]", head)
        aliases = [a.strip().strip("\"'") for a in al.group(1).split(",")] if al else []
        topic[p.stem] = dict(path=p, head=head, body=body, title=title, aliases=aliases,
                             links=set(re.findall(r"\[\[([^\]|\\#]+)", t)))
def phrases(b):
    B = topic[b]
    ph = {b.replace("-", " "), B["title"]} | {a for a in B["aliases"] if len(a) > 5}
    return sorted({p for p in ph if len(p) > 5}, key=len, reverse=True)
done = 0
for a in sorted(topic):
    A = topic[a]
    changed = False
    for b in sorted(topic):
        if a == b or b in A["links"] or (a, b) in SKIP_PAIRS: continue
        ph = phrases(b)
        pat = re.compile(r"\b(" + "|".join(re.escape(p) for p in ph) + r")\b", re.I)
        plain = re.sub(r"\[\[[^\]]*\]\]", " ", A["body"])
        if len(pat.findall(plain)) < MIN: continue
        lines = A["body"].split("\n")
        hit = None
        for i, line in enumerate(lines):
            if line.startswith("#") or line.startswith("|") or line.startswith(">") or line.strip().startswith("```"): continue
            for m in pat.finditer(line):
                pre = line[:m.start()]
                if pre.count("[[") > pre.count("]]"): continue          # inside a link
                if pre.count('"') % 2 == 1: continue                      # inside a quotation
                if pre.count("`") % 2 == 1: continue
                if pre.count("**") % 2 == 1: continue                     # inside a bold lead-in
                hit = (i, m); break
            if hit: break
        if not hit:
            print(f"NOPLACE {a} -> {b}"); continue
        i, m = hit
        new = lines[i][:m.start()] + f"[[{b}|{m.group(1)}]]" + lines[i][m.end():]
        ctx = lines[i][max(0, m.start() - 70): m.end() + 50].replace("\n", " ")
        print(f"{a} -> {b} | line {i} | ...{ctx}...")
        lines[i] = new
        A["body"] = "\n".join(lines); A["links"].add(b); changed = True; done += 1
    if changed and WRITE:
        head = re.sub(r"(?m)^updated: .*$", "updated: 2026-12-18", A["head"], count=1)
        A["path"].write_text(head + "\n---\n" + A["body"], encoding="utf-8")
print("links:", done, "written" if WRITE else "(dry run)")
