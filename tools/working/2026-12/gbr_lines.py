import pdfplumber, collections
def lines_of(pg):
    rows=collections.defaultdict(list)
    for c in pg.chars:
        rows[round(c["bottom"]*2)/2].append(c)
    keys=sorted(rows); merged=[]
    for k in keys:
        if merged and k-merged[-1][0] < 1.6: merged[-1][1].extend(rows[k])
        else: merged.append([k, list(rows[k])])
    out=[]
    for k,cs in merged:
        cs.sort(key=lambda c:c["x0"])
        segs=[]; cur=None
        for c in cs:
            if cur is None or c["x0"]-cur["x1"]>5.5:
                cur={"x0":c["x0"],"x1":c["x1"],"t":c["text"],"size":round(c["size"],1),"bold":"Bold" in c["fontname"]}; segs.append(cur)
            else:
                cur["t"]+=c["text"]; cur["x1"]=c["x1"]
        for s in segs: s["t"]=" ".join(s["t"].split())
        segs=[s for s in segs if s["t"]]
        if segs: out.append((k,segs))
    return out
