import re
from pathlib import Path
ROOT=Path("/home/user/investment-wiki")
raw=(ROOT/"raw/articles/interactive-brokers-support-pages-2026-12-raw.md").read_text(encoding="utf-8")
paras={int(n):t for n,t in re.findall(r"^\[(\d+)\] (.*)$",raw,re.M)}
def norm(s):
    s=s.lower()
    for a,b in (("’","'"),("‘","'"),("“",'"'),("”",'"'),("[",""),("]","")):
        s=s.replace(a,b)
    s=re.sub(r"\(https?://[^)]*\)","",s)
    return re.sub(r"\s+"," ",s).strip()
def nums(spec):
    out=[]
    for part in re.split(r",\s*|\s+and\s+",spec.strip()):
        m=re.fullmatch(r"(\d+)(?:–(\d+))?",part.strip())
        if not m: continue
        a=int(m.group(1)); b=int(m.group(2) or a)
        out.extend(range(a,b+1))
    return out
full=norm(" ".join(paras[k] for k in sorted(paras)))
CIT=re.compile(r"\[\[interactive-brokers-support-pages-2026-12\\?\|IBKR support 2026\]\], paras?\. ([0-9–, and]+)")
BARE=re.compile(r"paras?\. ([0-9][0-9–, and]*[0-9]|[0-9])")
ANYCIT=re.compile(r"\(\[\[[^\]]+\]\][^)]*\)|\(paras?\. [^)]*\)")
n=bad=cites=0
for f in sorted((ROOT/"wiki").rglob("*.md")):
    own=f.name=="interactive-brokers-support-pages-2026-12.md"
    if f.name=="log.md": continue
    pat=BARE if own else CIT
    for ln,line in enumerate(f.read_text(encoding="utf-8").split("\n"),1):
        pos=0
        for m in pat.finditer(line):
            cites+=1
            ks=nums(m.group(1))
            miss=[k for k in ks if k not in paras]
            if miss or not ks: print("MISSING PARA",f.name,ln,m.group(1)); bad+=1
            seg=line[pos:m.start()]; pos=m.end()
            parts=ANYCIT.split(seg)
            seg=parts[-1]
            quotes=re.findall(r'"([^"]{6,})"',seg)
            joined=norm(" ".join(paras.get(k,"") for k in ks))
            for q in quotes:
                n+=1
                qn=norm(q).rstrip(".,")
                if qn in joined: continue
                bad+=1
                print(("ELSEWHERE" if qn in full else "NOT IN RAW"),f"{f.name}:{ln}: \"{q}\" @ {m.group(1)}")
print(cites,"citations,",n,"quotes checked,",bad,"to look at")
