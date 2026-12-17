import re, sys, pathlib
t = pathlib.Path(sys.argv[1]).read_text()
width = int(sys.argv[2])
blocks = re.findall(r"^\[(\d+:\d\d(?::\d\d)?)\] (.*)$", t, re.M)
for phrase in sys.argv[3:]:
    hits = [(ts, b) for ts, b in blocks if re.search(phrase, b, re.I)]
    if not hits:
        print(f"## {phrase}: NOT FOUND"); continue
    for ts, b in hits[:3]:
        m = re.search(phrase, b, re.I)
        a = max(0, m.start() - width); z = min(len(b), m.end() + width)
        print(f"## {phrase} [{ts}] ...{b[a:z]}...")
