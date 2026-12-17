import re
from pathlib import Path
ROOT=Path("/home/user/investment-wiki")
SRC={"sif-luxembourg-treaty-effects-2022":"SIF Luxembourg sheet 2022","sif-ireland-treaty-effects-2022":"SIF Ireland sheet 2022","sif-japan-treaty-effects-2023":"SIF Japan sheet 2023","sif-netherlands-treaty-effects-2022":"SIF Netherlands sheet 2022","sif-france-treaty-effects-2022":"SIF France sheet 2022","sif-uk-treaty-effects-2025":"SIF UK sheet 2025","sif-germany-treaty-effects-2023":"Germany sheet and leaflet","estv-circular-24-collective-investment-schemes-2017":"ESTV circular 24","interactive-brokers-website-2026-12":"IBKR website 2026","estv-leaflet-da-m-foreign-tax-credit-2020":"ESTV leaflet DA-M","sif-treaty-limits-foreign-taxes-2026":"SIF treaty limits 2026","sif-usa-treaty-effects-2020":"SIF USA overview 2020","swiss-foreign-tax-credit-ordinance-2024":"Foreign Tax Credit Ordinance 2024"}
def norm(s):
    s=s.lower()
    for a,b in (("’","'"),("‘","'"),("“",'"'),("”",'"'),("„",'"'),("«",'"'),("»",'"'),('\\"','"'),("[",""),("]",""),("*","")):
        s=s.replace(a,b)
    s=re.sub(r"\{\d+\}","",s)
    s=s.replace('"',"")
    return re.sub(r"\s+"," ",s).strip()
def nums(spec):
    out=[]
    for part in re.split(r",\s*|\s+and\s+",spec.strip()):
        m=re.fullmatch(r"(\d+)(?:–(\d+))?",part.strip())
        if not m: continue
        a=int(m.group(1)); b=int(m.group(2) or a); out.extend(range(a,b+1))
    return out
NUM=r"([0-9][0-9–, and]*[0-9]|[0-9])"
OTHER=re.compile(r"\[\[[a-z0-9-]+\\?\|[^\]]*\]\], paras?\. "+NUM)
tot=bad=cites=0
for slug,short in SRC.items():
    rp=ROOT/f"raw/filings/{slug}-raw.md"
    if not rp.exists(): rp=ROOT/f"raw/articles/{slug}-raw.md"
    raw=rp.read_text(encoding="utf-8")
    body=raw.split("\n---\n",1)[1]
    paras={}; cur=None
    for line in body.split("\n"):
        m=re.match(r"^\[(\d+)\] (.*)$",line)
        if m: cur=int(m.group(1)); paras[cur]=m.group(2)
        elif cur is not None and not line.startswith("#") and not line.startswith("[Capture note"): paras[cur]+=" "+line
    full=norm(" ".join(paras[k] for k in sorted(paras)))
    CIT=re.compile(r"\[\["+slug+r"\\?\|"+re.escape(short)+r"\]\], paras?\. "+NUM)
    BARE=re.compile(r"(?<!\]\], )paras?\. "+NUM)
    ANY=re.compile(r"\(\[\[[^\]]+\]\][^)]*\)|\((?:Art\. [^)]*?\)?[^)]*?)?paras?\. [^)]*\)")
    for f in sorted((ROOT/"wiki").rglob("*.md")):
        if f.name=="log.md": continue
        own=f.stem==slug
        pat=BARE if own else CIT
        for ln,line in enumerate(f.read_text(encoding="utf-8").split("\n"),1):
            pos=0
            for m in pat.finditer(line):
                cites+=1
                ks=nums(m.group(1))
                if not ks or any(k not in paras for k in ks):
                    print("MISSING PARA",f.name,ln,m.group(1)); bad+=1
                seg=line[pos:m.start()]; pos=m.end()
                # keep only the text after the previous citation of any source
                last=None
                for o in OTHER.finditer(seg): last=o
                if last: seg=seg[last.end():]
                seg=re.sub(r"\(in English:[^)]*(?:\([^)]*\)[^)]*)*\)","",seg)
                seg=seg.replace('\\"',"'")
                joined=norm(" ".join(paras.get(k,"") for k in ks))
                for q in re.findall(r'"([^"]{4,})"',seg):
                    tot+=1
                    pieces=[norm(x).rstrip(".,") for x in q.split("...")]
                    if all(p in joined for p in pieces if p): continue
                    bad+=1
                    print(("ELSEWHERE" if all(p in full for p in pieces if p) else "NOT IN RAW"),f"{slug[:12]} {f.name}:{ln}: \"{q[:90]}\" @ {m.group(1)}")
print(cites,"citations,",tot,"quotes checked,",bad,"to look at")
