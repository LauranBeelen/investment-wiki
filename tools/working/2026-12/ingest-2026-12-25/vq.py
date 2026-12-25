import re, sys, pathlib
ROOT = pathlib.Path('/home/user/investment-wiki')
SL = {'nischa-financial-literacy-54-minutes','nischa-how-to-invest-for-beginners','yang-stock-market-for-beginners'}
def nrm(s):
    s = s.lower().replace('’',"'").replace('“','"').replace('”','"')
    s = re.sub(r'[^a-z0-9%$£./ ]+',' ', s)
    return re.sub(r'\s+',' ', s).strip(' .')
caps = {}
def cap(slug):
    if slug not in caps:
        t = (ROOT/f'raw/transcripts/{slug}-raw.md').read_text()
        head, body = t.split('Everything below this line is the caption text, unedited.',1)
        blocks = re.findall(r'^\[(\d{1,2}:\d{2}(?::\d{2})?)\] (.*)$', body, re.M)
        caps[slug] = (head, blocks)
    return caps[slug]
def ts_ok(slug, ts): return any(b[0]==ts for b in cap(slug)[1])
def span(slug, a, b):
    bl = cap(slug)[1]; idx=[i for i,x in enumerate(bl) if x[0]==a]; jdx=[i for i,x in enumerate(bl) if x[0]==b]
    if not idx or not jdx: return ''
    return ' '.join(x[1] for x in bl[idx[0]:jdx[0]+1])
TS = r'\d{1,2}:\d{2}(?::\d{2})?'
bad = 0
def check_line(slug, line, where):
    global bad
    # parenthesised locators containing timestamps
    for m in re.finditer(r'\(([^()]*)\)', line):
        for ts in re.findall(TS, m.group(1)):
            if not ts_ok(slug, ts): print(f'NO-TS  {where}: {ts}'); bad += 1
    for q in re.finditer(r'"([^"]{6,})"', line):
        rest = line[q.end():]
        m = re.search(r'\(([^()]*?'+TS+r'[^()]*)\)', rest)
        if not m: 
            # maybe description quote
            if nrm(q.group(1)) in nrm(cap(slug)[0]): continue
            print(f'NO-LOC {where}: "{q.group(1)[:70]}"'); continue
        tss = re.findall(TS, m.group(1))
        ok = False
        for ts in tss:
            if nrm(q.group(1)) in nrm(span(slug, ts, ts)): ok = True
        if not ok and ' to ' in m.group(1) and len(tss)>=2 and nrm(q.group(1)) in nrm(span(slug, tss[0], tss[-1])): ok = 'range'
        if not ok:
            if nrm(q.group(1)) in nrm(cap(slug)[0]): continue
            print(f'MISS   {where}: "{q.group(1)[:80]}" @ {tss}'); bad += 1
mode = sys.argv[1]
if mode == 'sources':
    for slug in SL:
        for n, line in enumerate((ROOT/f'wiki/sources/{slug}.md').read_text().split('\n'), 1):
            check_line(slug, line, f'{slug}:{n}')
else:
    # other pages: segments citing one of the three slugs: text up to and including the citation
    for p in sorted((ROOT/'wiki').rglob('*.md')):
        if p.parent.name == 'sources' and p.stem in SL: continue
        for n, line in enumerate(p.read_text().split('\n'), 1):
            for m in re.finditer(r'\(?\[\[('+'|'.join(SL)+r')(?:\\?\|[^\]]*)?\]\]([^()\[\]|]*)', line):
                slug = m.group(1); loc = m.group(2)
                for ts in re.findall(TS, loc):
                    if not ts_ok(slug, ts): print(f'NO-TS  {p.name}:{n}: {ts}'); bad += 1
                # quotes in the sentence segment before this citation (since previous citation or line start)
                pre = line[:m.start()]
                k = max(pre.rfind(']]'), pre.rfind('|')) if '|' in pre and p.name and False else pre.rfind(']]')
                seg = pre[k+2 if k>=0 else 0:]
                tss = re.findall(TS, loc)
                for q in re.finditer(r'"([^"]{6,})"', seg):
                    ok = any(nrm(q.group(1)) in nrm(span(slug, ts, ts)) for ts in tss) or nrm(q.group(1)) in nrm(cap(slug)[0])
                    if not ok and len(tss)>=2 and nrm(q.group(1)) in nrm(span(slug, tss[0], tss[-1])): ok = True
                    if not ok: print(f'MISS   {p.name}:{n}: "{q.group(1)[:80]}" @ {slug} {tss}'); bad += 1
print('problems:', bad)
