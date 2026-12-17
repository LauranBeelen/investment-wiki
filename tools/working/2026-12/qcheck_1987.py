import re, sys, pathlib
page = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
raw = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")
paras = {int(m.group(1)): m.group(2) for m in re.finditer(r"^\[(\d+)\] (.*)$", raw, re.M)}
body = page.split("---", 2)[2]
bad = 0
for line in body.splitlines():
    for m in re.finditer(r'"([^"]+)"', line):
        q = m.group(1)
        rest = line[m.end():]
        loc = re.search(r"\(paras?\.\s*([\d–, and]+)\)", rest)
        nums = []
        if loc:
            s = loc.group(1)
            for a, b in re.findall(r"(\d+)(?:–(\d+))?", s):
                nums += list(range(int(a), int(b or a) + 1))
        hit = [n for n in nums if q in paras.get(n, "")]
        status = "OK" if hit else ("IN-RAW-OTHER-PARA" if q in raw else "NOT FOUND")
        if not hit: bad += 1
        print(status, nums[:4], "|", q[:90])
print("bad:", bad)
# non-ascii quote characters
for ch in "“”‘’":
    print(repr(ch), page.count(ch))
