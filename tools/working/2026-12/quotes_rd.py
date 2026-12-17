import re, sys
from pathlib import Path
ROOT=Path("/home/user/investment-wiki")
raw=(ROOT/"raw/transcripts/cameron-biggest-red-day-raw.md").read_text(encoding="utf-8")
pairs=re.findall(r"^\[([0-9:]+)\] (.*)$",raw,re.M); keys=[k for k,_ in pairs]; blocks=dict(pairs)
def norm(s):
    s=s.lower().replace("’","'")
    s=re.sub(r"\b(uh|um)\b"," ",s)
    return re.sub(r"\s+"," ",s).strip()
def span(locs):
    out=[]
    for part in re.split(r",\s*",locs):
        part=part.strip()
        m=re.fullmatch(r"([0-9:]+)(?:–([0-9:]+))?",part)
        if not m: continue
        a=m.group(1); b=m.group(2) or a
        if a not in blocks or b not in blocks: out.append(None); continue
        i,j=keys.index(a),keys.index(b)
        out.append(" ".join(blocks[k] for k in keys[i:j+1]))
    return out
full=norm(" ".join(blocks[k] for k in keys))
bad=0; n=0
CIT=re.compile(r"\(\[\[cameron-biggest-red-day\\?\|Cameron Jan 2021\]\], ([0-9:–, ]+)\)")
BARE=re.compile(r"\(((?:(?:[0-9]:)?[0-9]{2}:[0-9]{2})(?:[–, ]+(?:[0-9]:)?[0-9]{2}:[0-9]{2})*)\)")
for f in sorted((ROOT/"wiki").rglob("*.md")):
    text=f.read_text(encoding="utf-8")
    own = f.name=="cameron-biggest-red-day.md"
    pat = BARE if own else CIT
    for line in text.split("\n"):
        pos=0
        for m in pat.finditer(line):
            seg=line[pos:m.start()]; pos=m.end()
            # only the part after the previous citation of any kind
            seg=re.split(r"\(\[\[[^\]]+\]\][^)]*\)",seg)[-1]
            quotes=re.findall(r'"([^"]{6,})"',seg)
            texts=[norm(t) for t in span(m.group(1)) if t]
            joined=" ".join(texts)
            for q in quotes:
                n+=1
                qn=norm(q)
                if qn in joined: continue
                bad+=1
                where="ELSEWHERE" if qn in full else "NOT IN CAPTIONS"
                print(f"{where}: {f.name}: \"{q}\" @ {m.group(1)}")
print(n,"quotes checked,",bad,"to look at")
