import re
from pathlib import Path
ROOT=Path("/home/user/investment-wiki")
SRC={"estv-circular-36-securities-trading-2012":"ESTV circular 36","estv-circular-12-transfer-duty-2011":"ESTV circular 12"}
def norm(s):
    s=s.lower()
    for a,b in (("’","'"),("‘","'"),("“",'"'),("”",'"'),("„",'"'),("«",'"'),("»",'"'),('\\"','"'),("[",""),("]",""),("*","")):
        s=s.replace(a,b)
    s=s.replace('"',"")
    return re.sub(r"\s+"," ",s).strip()
def nums(spec):
    out=[]
    for part in re.split(r",\s*|\s+and\s+",spec.strip()):
        m=re.fullmatch(r"(\d+)(?:–(\d+))?",part.strip())
        if not m: continue
        a=int(m.group(1)); b=int(m.group(2) or a); out.extend(range(a,b+1))
    return out
tot=bad=cites=0
for slug,short in SRC.items():
    raw=(ROOT/f"raw/filings/{slug}-raw.md").read_text(encoding="utf-8")
    body=raw.split("\n---\n",1)[1]
    paras={}; cur=None
    for line in body.split("\n"):
        m=re.match(r"^\[(\d+)\] (.*)$",line)
        if m: cur=int(m.group(1)); paras[cur]=m.group(2)
        elif cur is not None and not line.startswith("#"): paras[cur]+=" "+line
    full=norm(" ".join(paras[k] for k in sorted(paras)))
    CIT=re.compile(r"\[\["+slug+r"\\?\|"+re.escape(short)+r"\]\], paras?\. ([0-9][0-9–, and]*[0-9]|[0-9])")
    BARE=re.compile(r"paras?\. ([0-9][0-9–, and]*[0-9]|[0-9])")
    ANY=re.compile(r"\(\[\[[^\]]+\]\][^)]*\)|\(paras?\. [^)]*\)")
    for f in sorted((ROOT/"wiki").rglob("*.md")):
        if f.name=="log.md": continue
        own=f.stem==slug
        if not own and f.stem in SRC: continue
        pat=BARE if own else CIT
        for ln,line in enumerate(f.read_text(encoding="utf-8").split("\n"),1):
            pos=0
            for m in pat.finditer(line):
                cites+=1
                ks=nums(m.group(1))
                if not ks or any(k not in paras for k in ks):
                    print("MISSING PARA",f.name,ln,m.group(1)); bad+=1
                seg=line[pos:m.start()]; pos=m.end()
                seg=ANY.split(seg)[-1]
                seg=re.sub(r"\(in English:[^)]*\)","",seg)
                seg=seg.replace('\\"',"'")
                joined=norm(" ".join(paras.get(k,"") for k in ks))
                for q in re.findall(r'"([^"]{4,})"',seg):
                    tot+=1
                    pieces=[norm(x).rstrip(".,") for x in q.split("...")]
                    if all(p in joined for p in pieces if p): continue
                    bad+=1
                    print(("ELSEWHERE" if all(p in full for p in pieces if p) else "NOT IN RAW"),f"{f.name}:{ln}: \"{q}\" @ {m.group(1)}")
print(cites,"citations,",tot,"quotes checked,",bad,"to look at")
