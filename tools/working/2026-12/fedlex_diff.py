import re,difflib,sys
def load(p):
    arts={}; cur='pre'
    for line in open(p,encoding='utf-8'):
        line=line.rstrip('\n')
        if not line: continue
        if line.startswith('###### '):
            cur=re.sub(r'\{\d+\}','',line[7:]).strip(); arts.setdefault(cur,[]); continue
        if line.startswith('#'): continue
        if re.match(r'^\[\d+\] Fussnote',line): continue
        line=re.sub(r'^\[\d+\] ','',line); line=re.sub(r'\{\d+\}','',line)
        arts.setdefault(cur,[]).append(line)
    return arts
a=load(sys.argv[1]); b=load(sys.argv[2])
skip=set(sys.argv[3].split('|')) if len(sys.argv)>3 else set()
changed=[k for k in sorted(set(a)|set(b), key=lambda s:(len(s),s)) if a.get(k)!=b.get(k)]
print(len(changed),'articles differ:',changed)
for k in changed:
    if any(k.startswith(s) for s in skip): continue
    print('=====',k)
    for d in difflib.unified_diff(a.get(k,[]),b.get(k,[]),lineterm='',n=0):
        if d.startswith(('---','+++','@@')): continue
        print(d[:420])
