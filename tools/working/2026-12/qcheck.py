import re,sys
t=open("/home/user/investment-wiki/raw/transcripts/cameron-how-to-day-trade-audiobook-raw.md",encoding="utf-8").read()
pairs=re.findall(r"^\[([0-9:]+)\] (.*)$",t,re.M); keys=[k for k,_ in pairs]; blocks=dict(pairs)
def find(ph):
    return [k for k in keys if ph.lower() in blocks[k].lower()]
for line in open(sys.argv[1],encoding="utf-8"):
    line=line.rstrip("\n")
    if not line.strip(): continue
    ts,ph=line.split("|",1); ts=ts.strip(); ph=ph.strip()
    if ts in blocks and ph.lower() in blocks[ts].lower(): print("ok   ",ts,"|",ph[:70])
    else:
        hits=find(ph)
        if hits: print("MOVED",ts,"->",",".join(hits[:4]),"|",ph[:70])
        else:
            # try across block joins
            j=None
            for i in range(len(keys)-1):
                if ph.lower() in (blocks[keys[i]]+" "+blocks[keys[i+1]]).lower(): j=keys[i]+"–"+keys[i+1]; break
            print(("SPANS "+ts+" -> "+j) if j else ("MISS  "+ts),"|",ph[:70])
