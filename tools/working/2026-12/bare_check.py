import re, os, sys
root='/home/user/investment-wiki'
pages=['wiki/concepts/financial-order-of-operations.md','wiki/concepts/budget-rules.md','wiki/concepts/compounding.md','wiki/concepts/inflation-and-cash.md','wiki/concepts/tax-advantaged-accounts.md','wiki/concepts/housing-as-an-investment.md','wiki/concepts/dollar-cost-averaging.md','wiki/strategies/monthly-index-fund-investing.md','wiki/entities/mark-tilbury.md','wiki/entities/nischa-shah.md','wiki/entities/humphrey-yang.md']
ts_re=re.compile(r'(?<![\d:$£.,])(\d{1,2}:\d{2}(?::\d{2})?)(?![\d:])')
link_re=re.compile(r'\[\[([a-z0-9-]+)(?:\\?\|[^\]]*)?\]\]')
cache={}
def starts(slug):
    if slug in cache: return cache[slug]
    p=None
    for d in os.listdir(os.path.join(root,'raw')):
        q=os.path.join(root,'raw',d,slug+'-raw.md')
        if os.path.exists(q): p=q
    s=None
    if p and '/transcripts/' in p:
        s=set(re.findall(r'^\[(\d{1,2}:\d{2}(?::\d{2})?)\]',open(p).read(),re.M))
    cache[slug]=s
    return s
for pg in pages:
    text=open(os.path.join(root,pg)).read()
    page_slugs=[s for s in set(link_re.findall(text)) if starts(s)]
    for i,line in enumerate(text.split('\n'),1):
        tss=ts_re.findall(line)
        if not tss: continue
        slugs=[s for s in link_re.findall(line) if starts(s)]
        scope='line'
        if not slugs:
            slugs=page_slugs; scope='page'
        union=set().union(*[starts(s) for s in slugs]) if slugs else set()
        for t in tss:
            if t not in union:
                print(f'{pg}:{i}: {t} not found ({scope} scope) :: {line[:110]}')
print('done')
