import re, os
root='/home/user/investment-wiki'
def starts(slug):
    return set(re.findall(r'^\[(\d{1,2}:\d{2}(?::\d{2})?)\]',open(f'{root}/raw/transcripts/{slug}-raw.md').read(),re.M))
S={'2023':starts('tilbury-68k-month-stocks'),'2024':starts('tilbury-next-recession'),'2025':starts('tilbury-manage-money-like-1-percent'),'Mar':starts('tilbury-changing-investing-ai'),'Sep':starts('tilbury-40-years-investing-knowledge')}
ts=r'\d{1,2}:\d{2}(?::\d{2})?'
text=open(f'{root}/wiki/entities/mark-tilbury.md').read().split('\n')
for i,line in enumerate(text,1):
    if not line.startswith('| ') or '[[' in line: 
        continue
    cells=[c.strip() for c in line.strip('|').split('|')]
    if len(cells)!=4: continue
    # col1 -> 2023
    for t in re.findall(ts,cells[1]):
        if t not in S['2023']: print(i,'2023',t)
    for c in cells[2:]:
        for m in re.finditer(r'\((2024|2025|Mar|Sep), ([^)]*)\)',c):
            for t in re.findall(ts,m.group(2)):
                if t not in S[m.group(1)]: print(i,m.group(1),t)
        # any timestamps outside labelled parens
        stripped=re.sub(r'\((2024|2025|Mar|Sep), [^)]*\)','',c)
        for t in re.findall(ts,stripped): print(i,'unlabelled',t,c[:60])
# first table rows: source link in first cell
for i,line in enumerate(text,1):
    m=re.match(r'\| \[\[([a-z0-9-]+)\\\|',line)
    if m and not line.startswith('| Topic'):
        st=starts(m.group(1))
        for t in re.findall(ts,line):
            if t not in st: print(i,m.group(1),t)
print('ok')
