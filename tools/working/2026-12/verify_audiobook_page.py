import re, sys
ROOT="/home/user/investment-wiki/"
raw=open(ROOT+"raw/transcripts/cameron-how-to-day-trade-audiobook-raw.md",encoding="utf-8").read()
head,body=raw.split("## Transcript",1)
blocks=re.findall(r"^\[([0-9:]+)\] (.*)$",body,re.M)
ts=[b[0] for b in blocks]; idx={t:i for i,t in enumerate(ts)}
# joined text with offsets
offs=[];joined=""
for t,x in blocks:
    offs.append(len(joined)); joined+=x+" "
def block_of(pos):
    import bisect
    return bisect.bisect_right(offs,pos)-1
page=open(ROOT+"wiki/sources/cameron-how-to-day-trade-audiobook.md",encoding="utf-8").read()
page=page.split("\n---\n",1)[1] if page.startswith("---") else page
STAMP=r"\d{1,2}:\d{2}(?::\d{2})?"
LINK=re.compile(r"\[\[([a-z0-9-]+)(?:\\?\|[^\]]*)?\]\]\s*,\s*((?:"+STAMP+r"(?:\s*[–-]\s*|\s*,\s*|\s+and\s+)?)+)")
bad=0
for n,line in enumerate(page.split("\n"),1):
    own=LINK.sub("",line)
    own=re.sub(r"\b7:30\b|\b11:30\b","",own)
    stamps=re.findall(STAMP,own)
    for s in stamps:
        if s not in idx: print(f"L{n}: NOT A BLOCK START {s}"); bad+=1
    # ranges cited on the line
    cited=set()
    for m in re.finditer(r"("+STAMP+r")(?:–("+STAMP+r"))?",own):
        a,b=m.group(1),m.group(2) or m.group(1)
        if a in idx and b in idx:
            if idx[b]<idx[a]: print(f"L{n}: range backwards {a}–{b}"); bad+=1
            cited|=set(range(idx[a],idx[b]+1))
    for q in re.findall(r'"([^"]+)"',line):
        qs=q.rstrip(".,")
        pos=joined.find(q); used=q
        if pos<0: pos=joined.find(qs); used=qs
        if pos<0:
            if q in head or qs in head: print(f"L{n}: (description) {q!r}")
            else: print(f"L{n}: QUOTE NOT IN CAPTURE {q!r}"); bad+=1
            continue
        # all occurrences
        occ=[]; p=pos
        while p>=0:
            b0=block_of(p); b1=block_of(p+len(used)-1); occ.append((b0,b1)); p=joined.find(used,p+1)
        if not any(set(range(b0,b1+1))<=cited for b0,b1 in occ):
            where="; ".join(f"{ts[b0]}" + (f"–{ts[b1]}" if b1!=b0 else "") for b0,b1 in occ[:4])
            print(f"L{n}: quote outside cited blocks {q!r} -> found at {where}; cited {sorted(ts[i] for i in cited)[:6]}"); bad+=1
print("problems:",bad)
