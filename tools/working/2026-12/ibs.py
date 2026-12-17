import re, sys, pathlib
RAW = pathlib.Path("/home/user/investment-wiki/raw/articles/interactive-brokers-support-pages-2026-12-raw.md").read_text(encoding="utf-8")
PARAS = {int(m.group(1)): m.group(2) for m in re.finditer(r"(?m)^\[(\d+)\] (.*)$", RAW)}
def clean(t): return re.sub(r"\]\((?:https?:|javascript:|mailto:|/|#)[^)]*\)", "]", t)
mode = sys.argv[1]
if mode == "find":
    width = 260
    for pat in sys.argv[2:]:
        rx = re.compile(pat, re.I)
        for n, t in PARAS.items():
            if rx.search(t):
                print(f"[{n}] {clean(t)[:width]}")
        print("--")
elif mode == "show":
    for arg in sys.argv[2:]:
        a, _, b = arg.partition("-")
        for n in range(int(a), int(b or a) + 1):
            if n in PARAS:
                print(f"[{n}] {clean(PARAS[n])}")
        print("--")
