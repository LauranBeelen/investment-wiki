import re,sys
page=open('wiki/sources/google-talk-meb-faber-global-asset-allocation.md').read()
raw=open('raw/transcripts/google-talk-meb-faber-global-asset-allocation-raw.md').read()
body=raw.split('---',1)[1] if False else raw[raw.index('Everything below this line'):]
blocks={}
order=[]
for m in re.finditer(r'(?m)^\[(\d{1,2}:\d{2}(?::\d{2})?)\] (.*)$',body):
    blocks[m.group(1)]=m.group(2); order.append(m.group(1))
def norm(s): return re.sub(r'\s+',' ',s).strip().lower()
bad=0
for ln,line in enumerate(page.split('\n'),1):
    if line.startswith(('title:','aliases:','authors:','publisher:')): continue
    for q in re.finditer(r'"([^"]*)"',line):
        rest=line[q.end():]
        t=re.search(r'\((\d{1,2}:\d{2})(?:–(\d{1,2}:\d{2}))?\)',rest)
        if not t: print('NO LOCATOR',ln,q.group(1)); bad+=1; continue
        a=t.group(1); b=t.group(2) or a
        if a not in blocks or b not in blocks: print('BAD TS',ln,a,b); bad+=1; continue
        text=' '.join(blocks[x] for x in order[order.index(a):order.index(b)+1])
        if norm(q.group(1)) not in norm(text): print('NOT FOUND',ln,a,b,q.group(1)); bad+=1
for t in re.finditer(r'\((\d{1,2}:\d{2})(?:–(\d{1,2}:\d{2}))?\)',page):
    for x in t.groups():
        if x and x not in blocks: print('TS missing',x); bad+=1
print('problems:',bad, 'words:',len(page.split()))
